"""
mcgen.py — core toolkit for building Minecraft Java (1.21.x) 3D item models
with automatically packed pixel-art textures.

Model space: x right, y up, z toward the viewer ("front" face = south / +z).
Texture atlas: S x S px, uv [0..16] spans the whole atlas, texel density 4 px/unit.
"""
from __future__ import annotations

import json
import math
import random
from dataclasses import dataclass, field
from typing import Callable, Iterable

import numpy as np

# --------------------------------------------------------------------------- #
#  colours
# --------------------------------------------------------------------------- #

def C(c) -> np.ndarray:
    """hex '#rrggbb' | (r,g,b) | tuple -> uint8[3]"""
    if isinstance(c, np.ndarray):
        return c
    if isinstance(c, str):
        c = c.lstrip('#')
        return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.uint8)
    return np.array(c, dtype=np.uint8)


def mix(a, b, t: float) -> np.ndarray:
    a, b = C(a).astype(float), C(b).astype(float)
    return np.clip(a * (1 - t) + b * t + 0.5, 0, 255).astype(np.uint8)


def shade(c, f: float) -> np.ndarray:
    """multiply brightness"""
    return np.clip(C(c).astype(float) * f + 0.5, 0, 255).astype(np.uint8)


# 4x4 ordered dither (Bayer)
_BAYER = np.array([
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
], dtype=float) / 16.0


# --------------------------------------------------------------------------- #
#  painter canvas
# --------------------------------------------------------------------------- #

class P:
    """Pixel canvas over a face rectangle (h, w, 3 uint8).  All coords in px."""

    def __init__(self, arr: np.ndarray, rng: random.Random, unit: int = 4):
        self.a = arr
        self.h, self.w = arr.shape[:2]
        self.rng = rng
        self.unit = unit  # px per model unit (4)

    # ---- primitives ------------------------------------------------------ #
    def fill(self, c):
        self.a[:, :] = C(c)

    def rect(self, x0, y0, x1, y1, c):
        x0, y0, x1, y1 = (int(round(v)) for v in (x0, y0, x1, y1))
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(self.w, x1), min(self.h, y1)
        if x1 > x0 and y1 > y0:
            self.a[y0:y1, x0:x1] = C(c)

    def px(self, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.a[y, x] = C(c)

    def hline(self, x0, x1, y, c, t=1):
        self.rect(x0, y, x1, y + t, c)

    def vline(self, x, y0, y1, c, t=1):
        self.rect(x, y0, x + t, y1, c)

    def border(self, c, t=1, sides="all"):
        m = {"all": "tblr"}.get(sides, sides)
        if "t" in m:
            self.rect(0, 0, self.w, t, c)
        if "b" in m:
            self.rect(0, self.h - t, self.w, self.h, c)
        if "l" in m:
            self.rect(0, 0, t, self.h, c)
        if "r" in m:
            self.rect(self.w - t, 0, self.w, self.h, c)

    # ---- effects --------------------------------------------------------- #
    def noise(self, amount=10, density=0.45):
        """subtle brightness jitter (pixel-art grain)"""
        n = self.a.astype(np.int16)
        m = np.random.default_rng(self.rng.randrange(1 << 30)).random((self.h, self.w)) < density
        d = np.random.default_rng(self.rng.randrange(1 << 30)).integers(-amount, amount + 1, (self.h, self.w))
        n[m] += d[m][:, None]
        self.a[:, :] = np.clip(n, 0, 255).astype(np.uint8)

    def speckle(self, c, density=0.08, amount=0.6):
        """random tiny specks of colour c"""
        rng = np.random.default_rng(self.rng.randrange(1 << 30))
        m = rng.random((self.h, self.w)) < density
        base = self.a.astype(np.int16)
        col = C(c).astype(np.int16)
        a = rng.uniform(0.3, amount, (self.h, self.w))[:, :, None]
        n = (base * (1 - a) + col * a).astype(np.uint8)
        self.a[m] = n[m]

    def vgrad(self, top, bottom, dither=True):
        """vertical gradient with ordered dithering (keeps pixel-art feel)"""
        t = np.linspace(0, 1, self.h)[:, None]
        if dither:
            bx = (_BAYER[np.arange(self.h)[:, None] % 4, np.arange(self.w)[None, :] % 4] - 0.5) / self.h
            t = np.clip(t + bx, 0, 1)
        ct, cb = C(top).astype(float), C(bottom).astype(float)
        col = ct[None, None, :] * (1 - t[:, :, None]) + cb[None, None, :] * t[:, :, None]
        self.a[:, :] = np.clip(col + 0.5, 0, 255).astype(np.uint8)

    def bevel(self, hi, lo, t=1):
        """top/left highlight, bottom/right shadow"""
        self.rect(0, 0, self.w, t, hi)
        self.rect(0, 0, t, self.h, hi)
        self.rect(0, self.h - t, self.w, self.h, lo)
        self.rect(self.w - t, 0, self.w, self.h, lo)

    def inner_shadow(self, c, t=1):
        self.rect(t, t, self.w - t, t + 1, c)
        self.rect(t, t, t + 1, self.h - t, c)

    # ---- ascii pixel art -------------------------------------------------- #
    def stamp(self, art, pal, cx=None, cy=None, scale=None, align="center"):
        """
        Paste ascii pixel art.  '.'/' ' = transparent.
        art: list[str], pal: {char: '#hex'}
        scale: int cell size; None -> largest integer scale that fits if needed (min 1)
        """
        ah, aw = len(art), len(art[0])
        if scale is None:
            scale = max(1, min(self.w // aw, self.h // ah))
        pw, ph = aw * scale, ah * scale
        if align == "center":
            ox = (self.w - pw) // 2 if cx is None else cx - pw // 2
            oy = (self.h - ph) // 2 if cy is None else cy - ph // 2
        elif align == "left":
            ox, oy = 0 if cx is None else cx, 0 if cy is None else cy
        else:  # explicit top-left
            ox, oy = (0 if cx is None else cx), (0 if cy is None else cy)
        for j, row in enumerate(art):
            for i, ch in enumerate(row):
                if ch in pal:
                    self.rect(ox + i * scale, oy + j * scale,
                              ox + (i + 1) * scale, oy + (j + 1) * scale, pal[ch])
        return ox, oy, pw, ph

    def scaled_ascii_h(self, art, pal, height_px, center_x=None, top=None):
        """Paste ascii art scaled to a pixel height (nearest neighbour, non-integer ok)."""
        ah, aw = len(art), len(art[0])
        scale = height_px / ah
        pw, ph = int(round(aw * scale)), int(round(ah * scale))
        ox = (self.w - pw) // 2 if center_x is None else center_x - pw // 2
        oy = (self.h - ph) // 2 if top is None else top
        for j in range(ph):
            for i in range(pw):
                ch = art[min(ah - 1, int(j / scale))][min(aw - 1, int(i / scale))]
                if ch in pal:
                    self.px(ox + i, oy + j, pal[ch])
        return ox, oy, pw, ph


# --------------------------------------------------------------------------- #
#  geometry
# --------------------------------------------------------------------------- #

def _face_dim(box, face):
    (x1, y1, z1), (x2, y2, z2) = box
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1
    if face in ("north", "south"):
        return dx, dy
    if face in ("west", "east"):
        return dz, dy
    return dx, dz  # up / down


def _face_point(box, face, s, t):
    """
    3D point on a face for (s,t) in [0,1]^2 where s = u (left->right as seen
    from outside) and t = v (top->bottom).  Matches Minecraft uv orientation.
    """
    (x1, y1, z1), (x2, y2, z2) = box
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1
    if face == "north":
        return (x2 - s * dx, y2 - t * dy, z1)
    if face == "south":
        return (x1 + s * dx, y2 - t * dy, z2)
    if face == "west":
        return (x1, y2 - t * dy, z1 + s * dz)
    if face == "east":
        return (x2, y2 - t * dy, z2 - s * dz)
    if face == "up":
        return (x1 + s * dx, y2, z1 + t * dz)
    if face == "down":
        return (x1 + s * dx, y1, z2 - t * dz)
    raise ValueError(face)


FACE_NORMALS = {
    "north": (0, 0, -1), "south": (0, 0, 1),
    "west": (-1, 0, 0), "east": (1, 0, 0),
    "up": (0, 1, 0), "down": (0, -1, 0),
}


def _rot_matrix(rotation):
    """element rotation -> 3x3 matrix"""
    if not rotation:
        return np.eye(3)
    axis, ang = rotation["axis"], math.radians(rotation["angle"])
    c, s = math.cos(ang), math.sin(ang)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


# --------------------------------------------------------------------------- #
#  model container
# --------------------------------------------------------------------------- #

@dataclass
class Box:
    fr: tuple
    to: tuple
    faces: dict = field(default_factory=dict)   # face -> callable(P)
    rotation: dict | None = None
    material: object = None                      # fallback painter
    hidden_override: set = field(default_factory=set)

    def as_tuple(self):
        return self.fr, self.to


@dataclass
class FaceJob:
    box_i: int
    face: str
    w_unit: float
    h_unit: float
    painter: Callable
    hidden: bool = False
    rect: tuple | None = None    # x0,y0,x1,y1 in px
    w_px: int = 0
    h_px: int = 0


class ItemDef:
    """Collects boxes for one item, then bakes texture + model json."""

    UNIT = 4  # px per model unit (fixed texel density)

    def __init__(self, name: str, namespace: str = "silvergear", seed: int | None = None):
        self.name = name
        self.ns = namespace
        self.boxes: list[Box] = []
        self.seed = seed if seed is not None else sum(map(ord, name)) * 7919
        self.extra_checks: list[str] = []
        self.disp_scale = 1.0

    # ---- authoring ------------------------------------------------------- #
    def box(self, fr, to, faces: dict | None = None, mat=None, rotation=None):
        assert len(fr) == 3 and len(to) == 3
        for i in range(3):
            assert fr[i] < to[i], f"{self.name}: bad box {fr}..{to} (axis {i})"
        b = Box(tuple(float(v) for v in fr), tuple(float(v) for v in to),
                dict(faces or {}), rotation, mat)
        self.boxes.append(b)
        return b

    def mirror_x(self, box_l: Box, cx: float = 8.0):
        """add an x-mirrored copy of box_l"""
        (x1, y1, z1), (x2, y2, z2) = box_l.fr, box_l.to
        faces = {}
        for f, p in box_l.faces.items():
            faces[f] = p
        fr = (2 * cx - x2, y1, z1)
        to = (2 * cx - x1, y2, z2)
        # mirror face keys east<->west
        newfaces = {}
        for f, p in faces.items():
            nf = {"east": "west", "west": "east"}.get(f, f)
            newfaces[nf] = p
        b = Box(tuple(fr), tuple(to), newfaces, None, box_l.material)
        self.boxes.append(b)
        return b

    def translate(self, dx=0.0, dy=0.0, dz=0.0):
        """shift every box together with its rotation origin"""
        for b in self.boxes:
            b.fr = (b.fr[0] + dx, b.fr[1] + dy, b.fr[2] + dz)
            b.to = (b.to[0] + dx, b.to[1] + dy, b.to[2] + dz)
            if b.rotation:
                o = b.rotation["origin"]
                b.rotation = dict(b.rotation, origin=[o[0] + dx, o[1] + dy, o[2] + dz])
        return self

    def bounds(self):
        x1 = min(b.fr[0] for b in self.boxes); x2 = max(b.to[0] for b in self.boxes)
        y1 = min(b.fr[1] for b in self.boxes); y2 = max(b.to[1] for b in self.boxes)
        z1 = min(b.fr[2] for b in self.boxes); z2 = max(b.to[2] for b in self.boxes)
        return (x1, y1, z1), (x2, y2, z2)

    def center_on(self, cx=8.0, cy=8.0, cz=None):
        """translate the whole model so its bounding-box centre sits on (cx, cy, cz)"""
        (x1, y1, z1), (x2, y2, z2) = self.bounds()
        dx = 0.0 if cx is None else cx - (x1 + x2) / 2.0
        dy = 0.0 if cy is None else cy - (y1 + y2) / 2.0
        dz = 0.0 if cz is None else cz - (z1 + z2) / 2.0
        return self.translate(dx, dy, dz)

    def display_scale(self, f: float):
        """uniformly shrink display transforms (long weapons that would overflow the slot)"""
        self.disp_scale = f
        return self

    # ---- occlusion -------------------------------------------------------- #
    def _occluded(self, i: int, face: str) -> bool:
        """sample the face just outside the box; hidden if fully inside other boxes"""
        box = self.boxes[i].as_tuple()
        w, h = _face_dim(box, face)
        nx, ny, nz = FACE_NORMALS[face]
        eps = 0.02
        steps_s = max(2, int(round(w / 0.25)))
        steps_t = max(2, int(round(h / 0.25)))
        for si in range(steps_s):
            s = (si + 0.5) / steps_s
            for ti in range(steps_t):
                t = (ti + 0.5) / steps_t
                x, y, z = _face_point(box, face, s, t)
                x += nx * eps
                y += ny * eps
                z += nz * eps
                covered = False
                for j, ob in enumerate(self.boxes):
                    if j == i:
                        continue
                    (a1, b1, c1), (a2, b2, c2) = ob.as_tuple()
                    if (a1 + 0.01 < x < a2 - 0.01 and
                            b1 + 0.01 < y < b2 - 0.01 and
                            c1 + 0.01 < z < c2 - 0.01):
                        covered = True
                        break
                if not covered:
                    return False
        return True

    # ---- baking ----------------------------------------------------------- #
    def bake(self, out_dir: str, out_json_dir: str | None = None, verbose=True):
        import os
        # 1) collect jobs
        jobs: list[FaceJob] = []
        for i, b in enumerate(self.boxes):
            for face in FACE_NORMALS:
                w_u, h_u = _face_dim(b.as_tuple(), face)
                painter = b.faces.get(face) or b.material
                if painter is None:
                    raise ValueError(f"{self.name}: box {i} face {face} has no material")
                hidden = (not b.rotation) and self._occluded(i, face) and face not in b.hidden_override
                jobs.append(FaceJob(i, face, w_u, h_u, painter, hidden))

        # 2) atlas sizing: constant texel density (4 px/unit), smallest workable atlas
        area = sum(j.w_unit * j.h_unit for j in jobs if not j.hidden)
        unit_px = 4.0
        for j in jobs:
            j.w_px = max(1, int(round(j.w_unit * unit_px)))
            j.h_px = max(1, int(round(j.h_unit * unit_px)))

        # 3) shelf pack (hidden faces -> filler patch); grow atlas by 16px on overflow
        FILLER = 4  # px
        visible = [j for j in jobs if not j.hidden]
        visible.sort(key=lambda j: (-j.h_px, -j.w_px))
        S = max(64, 16 * int(math.ceil(64 * math.sqrt(max(area, 1) / (256 * 0.72)) / 16)))
        while True:
            placed = True
            x = FILLER + 1
            y = 0
            row_h = 0
            for j in visible:
                if x + j.w_px > S:
                    x = 0
                    y += row_h + 1
                    row_h = 0
                if y + j.h_px > S:
                    placed = False
                    break
                j.rect = (x, y, x + j.w_px, y + j.h_px)
                x += j.w_px + 1
                row_h = max(row_h, j.h_px)
            if placed:
                break
            S += 16
            if S > 1024:
                raise RuntimeError(f"{self.name}: cannot pack atlas (area={area:.0f})")
        q = S / 64.0  # uv units per model unit = 1/q  (density stays 4 px/unit)

        atlas = np.zeros((S, S, 3), dtype=np.uint8)
        atlas[:, :] = C("#1a1820")
        filler_patch = atlas[0:FILLER, 0:FILLER]
        filler_patch[:, :] = C("#14121a")

        # 4) paint
        rng = random.Random(self.seed)
        for k, j in enumerate(visible):
            x0, y0, x1, y1 = j.rect
            sub = atlas[y0:y1, x0:x1]
            canvas = P(sub, random.Random(rng.randrange(1 << 30)))
            j.painter(canvas)

        # 5) emit
        S_f = float(S)
        elements = []
        for i, b in enumerate(self.boxes):
            faces_json = {}
            for face in FACE_NORMALS:
                j = next(j for j in jobs if j.box_i == i and j.face == face)
                if j.hidden:
                    u0 = v0 = 0.0
                    u1 = v1 = FILLER * 16.0 / S_f
                else:
                    x0, y0, x1, y1 = j.rect
                    u0, v0 = x0 * 16.0 / S_f, y0 * 16.0 / S_f
                    u1, v1 = x1 * 16.0 / S_f, y1 * 16.0 / S_f
                faces_json[face] = {"uv": [round(u0, 4), round(v0, 4), round(u1, 4), round(v1, 4)],
                                    "texture": "#0"}
            el = {
                "from": [round(v, 3) for v in b.fr],
                "to": [round(v, 3) for v in b.to],
                "faces": faces_json,
            }
            if b.rotation:
                el["rotation"] = b.rotation
            elements.append(el)

        import copy
        disp = copy.deepcopy(DISPLAY_GENERATED)
        if self.disp_scale != 1.0:
            for ctx in ("gui", "firstperson_righthand", "firstperson_lefthand",
                        "thirdperson_righthand", "thirdperson_lefthand", "fixed"):
                disp[ctx]["scale"] = [round(v * self.disp_scale, 4) for v in disp[ctx]["scale"]]

        model = {
            "credit": "Silver Weapons — fan-made Minecraft adaptation (The King's Avatar wiki)",
            "textures": {
                "0": f"{self.ns}:item/{self.name}",
                "particle": f"{self.ns}:item/{self.name}",
            },
            "elements": elements,
            "display": disp,
        }

        os.makedirs(out_dir, exist_ok=True)
        os.makedirs(out_json_dir or out_dir, exist_ok=True)
        tex_path = os.path.join(out_dir, f"{self.name}.png")
        json_path = os.path.join(out_json_dir or out_dir, f"{self.name}.json")
        from PIL import Image
        Image.fromarray(atlas, "RGB").save(tex_path)
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(model, f, ensure_ascii=False, indent=2)

        if verbose:
            print(f"  {self.name:22s} boxes={len(self.boxes):3d} faces={len(visible):3d} "
                  f"area={area:6.0f}u² q={q} atlas={S}px texels={len(visible)}")
        return {"name": self.name, "atlas": S, "q": q, "boxes": len(self.boxes),
                "visible_faces": len(visible), "tex": tex_path, "json": json_path}


# vanilla item/generated display transforms (1.21.x)
DISPLAY_GENERATED = {
    "ground": {"rotation": [0, 0, 0], "translation": [0, 2, 0], "scale": [0.5, 0.5, 0.5]},
    "head": {"rotation": [0, 180, 0], "translation": [0, 13, 7], "scale": [1, 1, 1]},
    "thirdperson_righthand": {"rotation": [0, 0, 0], "translation": [0, 3, 1], "scale": [0.55, 0.55, 0.55]},
    "thirdperson_lefthand": {"rotation": [0, 0, 0], "translation": [0, 3, 1], "scale": [0.55, 0.55, 0.55]},
    "firstperson_righthand": {"rotation": [0, -90, 25], "translation": [1.13, 3.2, 1.13], "scale": [0.68, 0.68, 0.68]},
    "firstperson_lefthand": {"rotation": [0, 90, -25], "translation": [1.13, 3.2, 1.13], "scale": [0.68, 0.68, 0.68]},
    "gui": {"rotation": [30, 225, 0], "translation": [0, 0, 0], "scale": [0.625, 0.625, 0.625]},
    "fixed": {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [0.5, 0.5, 0.5]},
}
