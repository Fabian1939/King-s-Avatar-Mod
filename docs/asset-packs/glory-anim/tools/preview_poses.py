#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Glory Anim · превью анимаций PlayerAnimator: раскадровка (PNG) и анимированные GIF.

Собственный мини-рендер «коробочного» персонажа:
  * иерархия частей как в ванильном HumanoidModel 1.21.1 (FLAT): все части — дети root,
    torso не тянет за собой руки/голову (PlayerAnimator updatePart задаёт части независимо)
  * поворот части: R = Rz(roll) · Ry(yaw) · Rx(pitch) вокруг pivot (порядок применения X → Y → Z, как в ModelPart)
  * координаты модели: Y вниз, фронт — сторона −Z; при отрисовке Y инвертируется
  * ортографическая камера, плоская заливка граней с простым освещением, painter-sort

Запуск:  python3 tools/preview_poses.py            → preview/attacks.png, preview/casts.png, preview/anim_*.gif
         python3 tools/preview_poses.py <name>     → preview/_dbg_<name>.png (одиночная раскадровка)
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
ANIM_DIR = os.path.join(PROJ, "assets", "gloryanim", "player_animations")
PREV = os.path.join(PROJ, "preview")

# ------------------------------------------------------------------ геометрия частей
# (имя, pivot(x,y,z), родитель, бокс (x0,x1,y0,y1,z0,z1) в координатах модели, цвет)
PARTS = [
    ("torso", (0.0, 0.0, 0.0), None, (-4, 4, 0, 12, -2, 2), (70, 104, 160)),
    ("head", (0.0, 0.0, 0.0), None, (-4, 4, -8, 0, -4, 4), (216, 163, 124)),
    ("rightArm", (-5.0, 2.0, 0.0), None, (-8, -4, 0, 12, -2, 2), (206, 152, 114)),
    ("leftArm", (5.0, 2.0, 0.0), None, (4, 8, 0, 12, -2, 2), (206, 152, 114)),
    ("rightLeg", (-1.9, 12.0, 0.1), None, (-3.9, 0.1, 12, 24, -1.9, 2.1), (48, 60, 92)),
    ("leftLeg", (1.9, 12.0, 0.1), None, (-0.1, 3.9, 12, 24, -1.9, 2.1), (48, 60, 92)),
]

# условное «оружие» в правой руке: тонкий бокс, привязанный к rightArm
WEAPON_BOX = (-5.9, -4.3, -13, 11, -1.0, 1.0)
WEAPON_COLOR = (198, 205, 218)


# ------------------------------------------------------------------ easing (как в PlayerAnimator/Ease)
def _ease(kind, t):
    k = kind
    if k.startswith("EASE"):
        k = k[4:]
    k = k.upper()
    if k in ("LINEAR",):
        return t
    if k == "CONSTANT":
        return 0.0
    if k == "STEP":
        return 1.0 if t >= 1 else 0.0
    table = {
        "SINE": (1 - math.cos(t * math.pi / 2), math.sin(t * math.pi / 2)),
        "QUAD": (t * t, 1 - (1 - t) ** 2),
        "CUBIC": (t ** 3, 1 - (1 - t) ** 3),
        "QUART": (t ** 4, 1 - (1 - t) ** 4),
        "QUINT": (t ** 5, 1 - (1 - t) ** 5),
        "EXPO": (0 if t == 0 else 2 ** (10 * t - 10), 1 if t == 1 else 1 - 2 ** (-10 * t)),
        "CIRC": (1 - math.sqrt(1 - t * t), math.sqrt(1 - (t - 1) ** 2)),
    }
    if k.startswith("INOUT"):
        fam = k[5:]
        if fam in table:
            i, o = table[fam]
            return 2 * (t * t if fam == "QUAD" else i) if t < 0.5 else 1 - (1 - t) ** 2 * 2 if fam == "QUAD" else 1 - o
        return t
    if k.startswith("IN"):
        fam = k[2:]
        if fam in table:
            return table[fam][0]
    if k.startswith("OUT"):
        fam = k[2:]
        if fam in table:
            return table[fam][1]
    return t


def ease_value(kind, t):
    """INOUTQUAD корректно, остальное — через общую таблицу."""
    k = kind.upper()
    if k.startswith("EASE"):
        k = k[4:]
    if k.startswith("INOUT"):
        fam = k[5:]
        if fam == "QUAD":
            return 2 * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 2 / 2
        if fam == "SINE":
            return -(math.cos(math.pi * t) - 1) / 2
        if fam == "CUBIC":
            return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
    return _ease(kind, t)


# ------------------------------------------------------------------ интерполяция каналов
def channel_value(frames, tick, default=0.0):
    """frames: [(tick, value, easing)] отсортированные."""
    if not frames:
        return default
    if tick <= frames[0][0]:
        return frames[0][1]
    if tick >= frames[-1][0]:
        return frames[-1][1]
    for i in range(len(frames) - 1):
        t0, v0, e0 = frames[i]
        t1, v1, _ = frames[i + 1]
        if t0 <= tick <= t1:
            if t1 == t0:
                return v1
            u = (tick - t0) / (t1 - t0)
            return v0 + (v1 - v0) * ease_value(e0, u)
    return frames[-1][1]


def load_channels(doc):
    ch = {}
    for mv in doc["emote"]["moves"]:
        tick = mv["tick"]
        ease = mv.get("easing", "LINEAR")
        for part, axes in mv.items():
            if part in ("tick", "easing", "turn", "easingArg", "comment"):
                continue
            for axis, val in axes.items():
                ch.setdefault((part, axis), []).append((tick, float(val), ease))
    for k in ch:
        ch[k].sort(key=lambda x: x[0])
    return ch


# ------------------------------------------------------------------ матрицы 3x4 (numpy-free)
def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def mat_id():
    return [[1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]


def mat_translate(x, y, z):
    m = mat_id()
    m[0][3], m[1][3], m[2][3] = x, y, z
    return m


def mat_rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]]


def mat_ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]]


def mat_rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def mat_apply(m, p):
    x, y, z = p
    return (m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3],
            m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3],
            m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3])


def pose_matrix(ch, part, pivot, tick):
    """M_local = T(p) · Rz · Ry · Rx · T(-p)  (порядок применения X→Y→Z)."""
    px, py, pz = pivot
    # позиционные каналы: абсолютные, если заданы
    x = channel_value(ch.get((part, "x")), tick, px)
    y = channel_value(ch.get((part, "y")), tick, py)
    z = channel_value(ch.get((part, "z")), tick, pz)
    pitch = channel_value(ch.get((part, "pitch")), tick, 0.0)
    yaw = channel_value(ch.get((part, "yaw")), tick, 0.0)
    roll = channel_value(ch.get((part, "roll")), tick, 0.0)
    m = mat_translate(x, y, z)
    m = mat_mul(m, mat_rz(roll))
    m = mat_mul(m, mat_ry(yaw))
    m = mat_mul(m, mat_rx(pitch))
    m = mat_mul(m, mat_translate(-x, -y, -z))
    return m


FACES = [
    ((0, 0, -1), [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]),  # -z (фронт)
    ((0, 0, 1), [(1, 0, 1), (0, 0, 1), (0, 1, 1), (1, 1, 1)]),
    ((-1, 0, 0), [(0, 0, 1), (0, 0, 0), (0, 1, 0), (0, 1, 1)]),
    ((1, 0, 0), [(1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0)]),
    ((0, 1, 0), [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)]),   # низ (y+)
    ((0, -1, 0), [(0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 0)]),   # верх (y-)
]


def box_faces(box, color, world_m, cam_rot, light, face_colors=None):
    x0, x1, y0, y1, z0, z1 = box
    sx, sy, sz = x1 - x0, y1 - y0, z1 - z0
    quads = []
    for fi, (normal, corners) in enumerate(FACES):
        col_base = color if face_colors is None else face_colors.get(fi, color)
        pts = []
        for (cx, cy, cz) in corners:
            p = (x0 + cx * sx, y0 + cy * sy, z0 + cz * sz)
            p = mat_apply(world_m, p)
            p = (p[0], -p[1], p[2])            # y вверх для отрисовки
            p = mat_apply(cam_rot, p)
            pts.append(p)
        n = mat_apply(cam_rot, (normal[0], -normal[1], normal[2]))
        # backface culling: камера смотрит вдоль -Z (в экранных координатах z — глубина)
        if n[2] * 1.0 < -0.02:      # нормаль наружу, камера на +Z → видимой считаем грань с n.z > 0
            continue
        depth = sum(p[2] for p in pts) / 4.0
        shade = 0.55 + 0.45 * max(0.0, n[0] * light[0] + n[1] * light[1] + n[2] * light[2])
        col = tuple(int(min(255, c * shade)) for c in col_base)
        quads.append((depth, [(p[0], p[1]) for p in pts], col))
    return quads


def render_frame(doc, ch, tick, size=(150, 175), zoom=4.0, yaw_deg=148.0, pitch_deg=12.0):
    w, h = size
    img = Image.new("RGB", size, (26, 28, 36))
    d = ImageDraw.Draw(img)

    yaw = math.radians(yaw_deg)
    pitch = math.radians(pitch_deg)
    cam = mat_mul(mat_rx(pitch), mat_ry(yaw))
    light = (-0.35, 0.80, 0.48)

    mats = {}
    for name, pivot, parent, box, color in PARTS:
        m = pose_matrix(ch, name, pivot, tick)
        if parent:
            m = mat_mul(mats[parent], m)
        mats[name] = m

    quads = []
    for name, pivot, parent, box, color in PARTS:
        fc = None
        if name == "head":
            fc = {0: (236, 188, 150), 1: (62, 46, 36), 2: (62, 46, 36), 3: (62, 46, 36), 4: (62, 46, 36), 5: (62, 46, 36)}
        quads += box_faces(box, color, mats[name], cam, light, fc)
    quads += box_faces(WEAPON_BOX, WEAPON_COLOR, mats["rightArm"], cam, light)

    quads.sort(key=lambda q: q[0])
    cx, cy = w * 0.5, h - 6 - 24.0 * zoom
    for depth, pts, col in quads:
        poly = [(cx + p[0] * zoom, cy - p[1] * zoom) for p in pts]
        d.polygon(poly, fill=col)

    return img


# ------------------------------------------------------------------ раскадровка / GIF
def sample_ticks(length, n=7):
    if length <= 0:
        return [0]
    step = max(1, round(length / (n - 1)))
    t = list(range(0, length + 1, step))
    if t[-1] != length:
        t.append(length)
    return t


def sheet_for(names, out_path, n_frames=7, title=None, tile=(150, 175), zoom=4.0):
    from PIL import ImageFont
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
        font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except Exception:
        font = font_s = ImageFont.load_default()
    fw, fh = tile
    lab = 178
    rows = len(names)
    W = lab + fw * n_frames + 12
    H = 40 + rows * (fh + 26)
    img = Image.new("RGB", (W, H), (18, 20, 26))
    d = ImageDraw.Draw(img)
    d.text((12, 10), title or "Glory anim", fill=(236, 240, 250), font=font)
    for r, name in enumerate(names):
        doc = json.load(open(os.path.join(ANIM_DIR, name + ".json"), encoding="utf-8"))
        ch = load_channels(doc)
        length = doc["emote"]["endTick"]
        y = 40 + r * (fh + 26)
        d.text((12, y + 6), name, fill=(255, 214, 102), font=font)
        d.text((12, y + 26), ("loop · %d t" % length) if doc["emote"]["isLoop"] else ("%d ticks" % length),
               fill=(150, 160, 180), font=font_s)
        for i, t in enumerate(sample_ticks(length, n_frames)):
            fr = render_frame(doc, ch, t, (fw, fh), zoom=zoom)
            img.paste(fr, (lab + i * fw, y))
            d.text((lab + i * fw + 6, y + 4), "t=%d" % t, fill=(190, 200, 215), font=font_s)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    img.save(out_path)
    return out_path


def gif_for(name, out_path, size=(120, 140), zoom=3.2):
    doc = json.load(open(os.path.join(ANIM_DIR, name + ".json"), encoding="utf-8"))
    ch = load_channels(doc)
    length = doc["emote"]["endTick"]
    ticks = list(range(0, length + 1))
    frames = [render_frame(doc, ch, t, size, zoom=zoom) for t in ticks]
    dur = 50
    frames[0].save(out_path, save_all=True, append_images=frames[1:], duration=dur, loop=0, optimize=True)
    return out_path


def main():
    names_att = [n["name"] for n in json.load(open(os.path.join(PROJ, "player_anims.json"), encoding="utf-8"))["animations"]
                 if n["kind"] == "attack"]
    names_cast = [n["name"] for n in json.load(open(os.path.join(PROJ, "player_anims.json"), encoding="utf-8"))["animations"]
                  if n["kind"] in ("cast", "loop")]
    if len(sys.argv) > 1:
        name = sys.argv[1]
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
        out = sheet_for([name], os.path.join(PREV, "_dbg_%s.png" % name), n_frames=n,
                        title="debug", tile=(300, 330), zoom=8.0)
        print(out)
        return
    os.makedirs(PREV, exist_ok=True)
    print(sheet_for(names_att, os.path.join(PREV, "attacks.png"), title="Glory · attack animations (PlayerAnimator)"))
    print(sheet_for(names_cast, os.path.join(PREV, "casts.png"), title="Glory · spell cast animations (PlayerAnimator)"))
    gd = os.path.join(PREV, "gif")
    os.makedirs(gd, exist_ok=True)
    for n in names_att + names_cast:
        gif_for(n, os.path.join(gd, n + ".gif"))
    print("gifs:", len(names_att) + len(names_cast))


if __name__ == "__main__":
    main()
