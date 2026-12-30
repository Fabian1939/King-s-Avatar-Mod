"""
render.py — tiny software rasteriser for Minecraft element-models (preview only).
Orthographic camera, z-buffer, nearest-neighbour texture sampling.
"""
from __future__ import annotations

import json
import math

import numpy as np
from PIL import Image

FACE_ORDER = ["north", "south", "west", "east", "up", "down"]
FACE_NORMALS = {
    "north": (0, 0, -1), "south": (0, 0, 1),
    "west": (-1, 0, 0), "east": (1, 0, 0),
    "up": (0, 1, 0), "down": (0, -1, 0),
}


def _face_quad(fr, to, face):
    """returns P(s,t) helper -> 4 corners [P00, P10, P01, P11]"""
    (x1, y1, z1), (x2, y2, z2) = fr, to
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1

    def P(s, t):
        if face == "north":
            return np.array([x2 - s * dx, y2 - t * dy, z1])
        if face == "south":
            return np.array([x1 + s * dx, y2 - t * dy, z2])
        if face == "west":
            return np.array([x1, y2 - t * dy, z1 + s * dz])
        if face == "east":
            return np.array([x2, y2 - t * dy, z2 - s * dz])
        if face == "up":
            return np.array([x1 + s * dx, y2, z1 + t * dz])
        return np.array([x1 + s * dx, y1, z2 - t * dz])  # down

    return P


def _rot_matrix(rot):
    if not rot:
        return None
    axis, ang = rot["axis"], math.radians(rot["angle"])
    c, s = math.cos(ang), math.sin(ang)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def _basis(cam):
    d = np.array(cam, dtype=float)
    d /= np.linalg.norm(d)
    f = -d
    wup = np.array([0.0, 1.0, 0.0])
    r = np.cross(f, wup)
    if np.linalg.norm(r) < 1e-6:
        r = np.array([1.0, 0.0, 0.0])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    return d, r, u


def render_model(model_path, tex_path, size=512, cam=(0.9, 0.8, 1.1), ss=3,
                 zoom=1.0, bg=None, light=(0.35, 0.85, 0.45)):
    with open(model_path, "r", encoding="utf-8") as fh:
        model = json.load(fh)
    tex = np.asarray(Image.open(tex_path).convert("RGB")).astype(np.float32)
    S = tex.shape[0]

    d, r, u = _basis(cam)
    L = np.array(light, dtype=float)
    L /= np.linalg.norm(L)

    # gather visible faces
    faces = []
    for el in model.get("elements", []):
        fr, to = np.array(el["from"], float), np.array(el["to"], float)
        rot = el.get("rotation")
        R = _rot_matrix(rot)
        org = np.array(rot["origin"], float) if rot else None

        def xf(p):
            return (R @ (p - org) + org) if R is not None else p

        for face in FACE_ORDER:
            if face not in el.get("faces", {}):
                continue
            n = np.array(FACE_NORMALS[face], float)
            n2 = (R @ n) if R is not None else n
            if float(np.dot(n2, d)) <= 1e-6:
                continue
            fdata = el["faces"][face]
            uv = fdata.get("uv", [0, 0, 16, 16])
            P = _face_quad(fr, to, face)
            c00, c10, c01, c11 = xf(P(0, 0)), xf(P(1, 0)), xf(P(0, 1)), xf(P(1, 1))
            faces.append((n2, uv, c00, c10, c01, c11))

    # project to screen (2d) & compute fit
    def proj(p):
        return np.array([np.dot(p, r), -np.dot(p, u)])

    pts = []
    for _, _, *corners in faces:
        for c in corners:
            pts.append(proj(c))
    pts = np.array(pts)
    mn, mx = pts.min(0), pts.max(0)
    span = max(mx[0] - mn[0], mx[1] - mn[1]) * 1.0
    scale = (size * ss) * 0.84 * zoom / max(span, 1e-6)
    center = (mn + mx) / 2

    W = H = size * ss
    img = np.zeros((H, W, 4), dtype=np.float32)
    if bg is not None:
        img[:, :, :3] = np.array(bg, dtype=np.float32)[:3]
        img[:, :, 3] = 255.0
    zbuf = np.full((H, W), -1e18, dtype=np.float32)

    for n, uv, c00, c10, c01, c11 in faces:
        # 2d
        p00, p10, p01, p11 = proj(c00), proj(c10), proj(c01), proj(c11)
        # screen coords: screen = (p - center) * scale + W/2
        q00 = (p00 - center) * scale + np.array([W / 2, H / 2])
        q10 = (p10 - center) * scale + np.array([W / 2, H / 2])
        q01 = (p01 - center) * scale + np.array([W / 2, H / 2])
        q11 = (p11 - center) * scale + np.array([W / 2, H / 2])
        B = q10 - q00
        Cv = q01 - q00
        det = B[0] * Cv[1] - B[1] * Cv[0]
        if abs(det) < 1e-9:
            continue
        xs = [q00[0], q10[0], q01[0], q11[0]]
        ys = [q00[1], q10[1], q01[1], q11[1]]
        x0 = max(0, int(math.floor(min(xs))) - 1)
        x1 = min(W, int(math.ceil(max(xs))) + 1)
        y0 = max(0, int(math.floor(min(ys))) - 1)
        y1 = min(H, int(math.ceil(max(ys))) + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        dx_ = xx - q00[0]
        dy_ = yy - q00[1]
        # solve [B C] (s,t)^T = d
        s = (dx_ * Cv[1] - dy_ * Cv[0]) / det
        t = (B[0] * dy_ - B[1] * dx_) / det
        m = (s >= -1e-4) & (s <= 1 + 1e-4) & (t >= -1e-4) & (t <= 1 + 1e-4)

        # depth (affine in s,t)
        dep00, dep10, dep01 = np.dot(c00, d), np.dot(c10, d), np.dot(c01, d)
        depth = dep00 + s * (dep10 - dep00) + t * (dep01 - dep00)

        # texture sample
        u0, v0, u1, v1 = uv
        tx = np.clip((u0 + s * (u1 - u0)) / 16.0 * S, 0, S - 1).astype(np.int32)
        ty = np.clip((v0 + t * (v1 - v0)) / 16.0 * S, 0, S - 1).astype(np.int32)
        col = tex[ty, tx]

        # shading
        sh = 0.70 + 0.30 * max(0.0, float(np.dot(n, L)))
        col = col * sh

        sub_z = zbuf[y0:y1, x0:x1]
        sub_img = img[y0:y1, x0:x1]
        upd = m & (depth > sub_z)
        sub_z[upd] = depth[upd]
        sub_img[upd, :3] = col[upd]
        sub_img[upd, 3] = 255.0

    out = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8), "RGBA")
    if ss != 1:
        out = out.resize((size, size), Image.LANCZOS)
    return out


def render_views(model_path, tex_path, size=512, views=None, ss=3, zoom=1.0):
    """returns list of PIL images for a few standard cameras"""
    if views is None:
        views = {"front": (0.95, 0.72, 1.15), "back": (-0.95, 0.72, -1.15)}
    return {k: render_model(model_path, tex_path, size=size, cam=v, ss=ss, zoom=zoom)
            for k, v in views.items()}
