#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Числовая проверка анимаций: траектория кистей (угол в горизонтали: 0=вперёд, + = вправо, − = влево)
и подъём (− = рука выше горизонта) по тикам. Быстрый способ убедиться, что замах идёт в нужную сторону."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preview_poses import load_channels, channel_value

HERE = os.path.dirname(os.path.abspath(__file__))
ANIM_DIR = os.path.join(os.path.dirname(HERE), "assets", "gloryanim", "player_animations")


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]]


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]]


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def ap(m, v):
    return tuple(m[i][0] * v[0] + m[i][1] * v[1] + m[i][2] * v[2] + m[i][3] for i in range(3))


def part_m(ch, part, pivot, tick):
    x = channel_value(ch.get((part, "x")), tick, pivot[0])
    y = channel_value(ch.get((part, "y")), tick, pivot[1])
    z = channel_value(ch.get((part, "z")), tick, pivot[2])
    p = channel_value(ch.get((part, "pitch")), tick, 0.0)
    yw = channel_value(ch.get((part, "yaw")), tick, 0.0)
    r = channel_value(ch.get((part, "roll")), tick, 0.0)
    m = [[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, z], [0, 0, 0, 1]]
    m = matmul(m, rz(r)); m = matmul(m, ry(yw)); m = matmul(m, rx(p))
    m = matmul(m, [[1, 0, 0, -x], [0, 1, 0, -y], [0, 0, 1, -z], [0, 0, 0, 1]])
    return m


def describe(name, step=1):
    doc = json.load(open(os.path.join(ANIM_DIR, name + ".json"), encoding="utf-8"))
    ch = load_channels(doc)
    n = doc["emote"]["endTick"]
    print("==", name, "endTick", n, "loop", doc["emote"]["isLoop"])
    for t in range(0, n + 1, step):
        out = []
        for part, pivot in (("rightArm", (-5.0, 2.0, 0.0)), ("leftArm", (5.0, 2.0, 0.0))):
            m = part_m(ch, part, pivot, t)
            o = ap(m, (0, 0, 0))
            d1 = ap(m, (0, 1, 0))                 # направление руки (без переноса)
            d = tuple(d1[i] - o[i] for i in range(3))
            hand = ap(m, (0, 11, 0))              # точка кисти
            ang = math.degrees(math.atan2(-hand[0], -hand[2]))
            elev = math.degrees(math.asin(max(-1, min(1, -d[1]))))
            out.append(f"{part[0]}: ang={ang:6.1f} elev={elev:6.1f}")
        hb = math.degrees(channel_value(ch.get(("torso", "yaw")), t, 0.0))
        print(f"  t={t:2d} " + " | ".join(out) + f" | torso yaw {hb:5.1f}")


if __name__ == "__main__":
    names = sys.argv[1:] or ["attack_sword"]
    for nm in names:
        describe(nm, step=1)
