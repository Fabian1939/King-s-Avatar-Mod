#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Glory Anim · шаг 3: анимации игрока для PlayerAnimator (1.21.x, KosmX).

Файлы: assets/gloryanim/player_animations/<name>.json
       20 анимаций: 13 атак (по типам оружия наших моделей) + 7 кастов заклинаний.

Формат (emote-JSON PlayerAnimator, «degrees»: false → радианы):
  {"name": ..., "author": ..., "description": ...,
   "emote": {"isLoop": bool, "returnTick": int, "beginTick": 0, "endTick": int, "stopTick": int,
             "degrees": false, "moves": [ {"tick": 0, "easing": "EASEINOUTQUAD", "turn": 0,
                                           "<part>": {"<axis>": <float>, ...}}, ... ]}}

Части: head, torso, rightArm, leftArm, rightLeg, leftLeg, rightItem, leftItem
       (в файле обязателен "version": 3 — иначе PlayerAnimator переименует "torso" в "body"
        и торс анимироваться не будет: PlayerModelMixin читает именно "torso").
Оси:   pitch (X), yaw (Y), roll (Z) — радианы; x/y/z — абсолютная позиция части в «пикселях» модели
       (1 = 1/16 блока): rightArm (-5, 2, 0), leftArm (5, 2, 0), rightLeg (-1.9, 12, 0.1),
       leftLeg (1.9, 12, 0.1), head (0, 0, 0), body (0, 0, 0).

Конвенции модели (как в ванильном HumanoidModel, порядок применения X→Y→Z):
  * фронт персонажа — сторона -Z;  «право» — -X, «лево» — +X
  * pitch < 0 — рука/нога идёт вперёд-вверх (подъём), pitch > 0 — назад
  * pitch > 0 у body — наклон корпуса вперёд (таз уходит назад, голова вперёд)
  * yaw > 0 — поворот влево
  * roll > 0 у rightArm — рука отводится вправо; roll < 0 у leftArm — влево

Значения ниже заданы в ГРАДУСАХ в «java-конвенции» (pitch/yaw/roll) и позиции в пикселях;
скрипт сам переводит их в радианы и раскладывает по keyframes (канал = часть+ось).
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
NS = "gloryanim"
OUT = os.path.join(PROJ, "assets", NS, "player_animations")

AUTHOR = "Glory anim pack (fan-made, The King's Avatar)"

# ------------------------------------------------------------------ хелперы поз
def arm(pitch=0, yaw=0, roll=0):
    return {"pitch": pitch, "yaw": yaw, "roll": roll}


# ------------------------------------------------------------------ анимации
# frames: (tick, {part: {...}}); easing — на сегмент ПОСЛЕ кейфрейма (по умолчанию EASEINOUTQUAD)
D = "EASEINOUTQUAD"
EOUT = "EASEOUTQUAD"
EIN = "EASEINQUAD"
EOUTS = "EASEOUTSINE"
EINS = "EASEINSINE"

ANIMS = []


def add(name, desc, length, stop=None, loop=False, return_tick=0, frames=()):
    ANIMS.append(dict(name=name, desc=desc, length=length,
                      stop=stop if stop is not None else length + 2,
                      loop=loop, return_tick=return_tick, frames=frames))


# ================================================================== КОНВЕНЦИИ (проверено)
#  * rightArm: roll > 0 — рука отводится вправо (в сторону), roll < 0 — уходит по диагонали влево (через корпус)
#    leftArm:  roll > 0 — рука уходит вправо (к центру), roll < 0 — влево (в сторону)
#  * pitch < 0 — рука поднимается вперёд (−90 = вперёд горизонтально, −180 = вверх), pitch > 0 — назад
#  * yaw:  при поднятой вперёд руке  yaw > 0 — вправо (в сторону персонажа), yaw < 0 — влево
#  * ноги: pitch < 0 — шаг вперёд, pitch > 0 — назад; правая нога roll > 0 — носок наружу (вправо), левая roll < 0 — наружу
#  * torso: pitch > 0 — наклон корпуса вперёд (таз назад), yaw > 0 — поворот вправо, yaw < 0 — влево
#  * 1.21.1: иерархия частей плоская (torso не тянет руки/голову) → торс используем умеренно (≈ ±20°),
#    позиции torso не анимируем вовсе (иначе корпус «отрывается» от рук); «выпад» делаем шагом ног и наклоном кисти/корпуса.
# ================================================================== АТАКИ

# 1. Клинок — горизонтальный рубящий удар справа налево (одноручный)
add("attack_sword", "One-handed horizontal slash, right to left (sword / tachi / saber).", 14, frames=[
    (0,  {"torso": {"yaw": 12}, "head": {"yaw": -8},
          "rightArm": arm(-28, 0, 30), "leftArm": arm(-22, 0, -12),
          "rightLeg": {"pitch": 6}, "leftLeg": {"pitch": -6}}),
    (4,  {"torso": {"yaw": 22, "pitch": 2}, "head": {"yaw": -12},
          "rightArm": arm(-50, 6, 72), "leftArm": arm(-30, 0, -26),
          "rightLeg": {"pitch": 10}, "leftLeg": {"pitch": -10}}),
    (8,  {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(-84, 0, 14), "leftArm": arm(-26, 0, -34),
          "rightLeg": {"pitch": -10}, "leftLeg": {"pitch": 8}}),
    (11, {"torso": {"yaw": -22}, "head": {"yaw": 14},
          "rightArm": arm(-76, -24, -26), "leftArm": arm(-18, 0, -44),
          "rightLeg": {"pitch": -16}, "leftLeg": {"pitch": 10}}),
    (14, {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 2. Тяжёлый меч — двуручный замах сверху с шагом
add("attack_greatsword", "Two-handed overhead chop with a heavy blade and a step.", 18, frames=[
    (0,  {"torso": {"pitch": 4}, "head": {"pitch": 0},
          "rightArm": arm(-46, 0, -6), "leftArm": arm(-46, 0, 6)}),
    (5,  {"torso": {"pitch": -10}, "head": {"pitch": -8},
          "rightArm": arm(-164, 0, -10), "leftArm": arm(-158, 0, 10),
          "rightLeg": {"pitch": 10}, "leftLeg": {"pitch": -8}}),
    (9,  {"torso": {"pitch": 16}, "head": {"pitch": 8},
          "rightArm": arm(-62, 0, -6), "leftArm": arm(-66, 0, 6),
          "rightLeg": {"pitch": -20}, "leftLeg": {"pitch": 12}}),
    (12, {"torso": {"pitch": 20}, "head": {"pitch": 6},
          "rightArm": arm(-26, 0, -4), "leftArm": arm(-30, 0, 4),
          "rightLeg": {"pitch": -22}, "leftLeg": {"pitch": 12}}),
    (18, {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 3. Парные клинки — крестовый удар: правая рука, затем левая
add("attack_dual", "Dual blades cross slash: right blade then left blade.", 16, frames=[
    (0,  {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(-30, 0, 62), "leftArm": arm(-30, 0, -62)}),
    (3,  {"torso": {"yaw": 16}, "head": {"yaw": -10},
          "rightArm": arm(-58, 6, 78), "leftArm": arm(-42, 0, -70)}),
    (6,  {"torso": {"yaw": -18}, "head": {"yaw": 12},
          "rightArm": arm(-84, -18, -12), "leftArm": arm(-44, 0, -66)}),
    (9,  {"torso": {"yaw": 18}, "head": {"yaw": -12},
          "rightArm": arm(-44, 0, 56), "leftArm": arm(-84, 18, 12)}),
    (12, {"torso": {"yaw": -6}, "head": {"yaw": 4},
          "rightArm": arm(-36, 0, 34), "leftArm": arm(-36, 0, -34)}),
    (16, {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
])

# 4. Копьё — выпад с шагом (как у Боевого мага)
add("attack_spear", "Spear lunge: pull back, thrust with a step (Battle Mage style).", 16, frames=[
    (0,  {"torso": {"yaw": 14}, "head": {"yaw": -10},
          "rightArm": arm(-32, 0, 24), "leftArm": arm(-56, 0, -22),
          "rightLeg": {"pitch": 4}, "leftLeg": {"pitch": -4}}),
    (4,  {"torso": {"yaw": 20, "pitch": 2}, "head": {"yaw": -14},
          "rightArm": arm(-14, 0, 40), "leftArm": arm(-50, 0, -18),
          "rightLeg": {"pitch": 10}, "leftLeg": {"pitch": -8}}),
    (8,  {"torso": {"yaw": -4, "pitch": 10}, "head": {"yaw": 2, "pitch": 4},
          "rightArm": arm(-88, 0, 4), "leftArm": arm(-82, 0, -8),
          "rightLeg": {"pitch": -24}, "leftLeg": {"pitch": 16}}),
    (11, {"torso": {"yaw": -2, "pitch": 9}, "head": {"yaw": 0, "pitch": 3},
          "rightArm": arm(-84, 0, 6), "leftArm": arm(-78, 0, -10),
          "rightLeg": {"pitch": -22}, "leftLeg": {"pitch": 15}}),
    (16, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0, "pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 5. Коса — широкий низкий взмах
add("attack_scythe", "Wide low sweep with a scythe.", 18, frames=[
    (0,  {"torso": {"yaw": 14}, "head": {"yaw": -10},
          "rightArm": arm(-26, 0, 52), "leftArm": arm(-36, 0, 22)}),
    (4,  {"torso": {"yaw": 24, "pitch": 4}, "head": {"yaw": -16},
          "rightArm": arm(-42, 8, 80), "leftArm": arm(-42, 0, 30),
          "rightLeg": {"pitch": 8}, "leftLeg": {"pitch": -8}}),
    (9,  {"torso": {"yaw": -22, "pitch": 14}, "head": {"yaw": 14, "pitch": 4},
          "rightArm": arm(-58, -18, -22), "leftArm": arm(-46, 0, -6),
          "rightLeg": {"pitch": -18}, "leftLeg": {"pitch": 10}}),
    (13, {"torso": {"yaw": -26, "pitch": 12}, "head": {"yaw": 18, "pitch": 4},
          "rightArm": arm(-46, -22, -40), "leftArm": arm(-36, 0, 10),
          "rightLeg": {"pitch": -14}, "leftLeg": {"pitch": 8}}),
    (18, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0, "pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 6. Щит — удар кромкой щита (левая рука)
add("attack_shield", "Shield bash: the shield (left arm) driven forward with the shoulder.", 14, frames=[
    (0,  {"torso": {"yaw": 8}, "head": {"yaw": -6},
          "leftArm": arm(-58, 8, 30), "rightArm": arm(-16, 0, 22),
          "rightLeg": {"pitch": 4}, "leftLeg": {"pitch": -4}}),
    (3,  {"torso": {"yaw": 18, "pitch": 4}, "head": {"yaw": -10},
          "leftArm": arm(-50, 10, 40), "rightArm": arm(-8, 0, 28),
          "rightLeg": {"pitch": 8}, "leftLeg": {"pitch": -8}}),
    (6,  {"torso": {"yaw": -6, "pitch": 10}, "head": {"yaw": 4},
          "leftArm": arm(-92, 0, 4), "rightArm": arm(-4, 0, 40),
          "rightLeg": {"pitch": -20}, "leftLeg": {"pitch": 14}}),
    (9,  {"torso": {"yaw": -2, "pitch": 8}, "head": {"yaw": 2},
          "leftArm": arm(-82, 4, 8), "rightArm": arm(-6, 0, 34),
          "rightLeg": {"pitch": -14}, "leftLeg": {"pitch": 10}}),
    (14, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0},
          "leftArm": arm(0, 0, 0), "rightArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 7. Пистолет — подъём, прицел, отдача
add("attack_pistol", "One-handed pistol: raise, aim, recoil.", 12, frames=[
    (0,  {"torso": {"yaw": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
    (3,  {"torso": {"yaw": 4}, "head": {"pitch": -2},
          "rightArm": arm(-88, 0, 4), "leftArm": arm(-18, 0, -14)}),
    (5,  {"torso": {"yaw": 4, "pitch": -4}, "head": {"pitch": -4},
          "rightArm": arm(-100, 0, 2), "leftArm": arm(-16, 0, -16)}),
    (7,  {"torso": {"yaw": 4, "pitch": -1}, "head": {"pitch": -3},
          "rightArm": arm(-92, 0, 3), "leftArm": arm(-16, 0, -16)}),
    (9,  {"torso": {"yaw": 4, "pitch": -4}, "head": {"pitch": -4},
          "rightArm": arm(-99, 0, 2), "leftArm": arm(-16, 0, -16)}),
    (12, {"torso": {"yaw": 0, "pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
])

# 8. Винтовка — в плечо, очередь с отдачей
add("attack_rifle", "Two-handed rifle: shoulder the stock, burst fire with recoil.", 14, frames=[
    (0,  {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
    (3,  {"torso": {"yaw": 14}, "head": {"yaw": -12, "pitch": 2},
          "rightArm": arm(-82, 8, 16), "leftArm": arm(-94, 14, -22)}),
    (5,  {"torso": {"yaw": 16, "pitch": -3}, "head": {"yaw": -12, "pitch": -2},
          "rightArm": arm(-74, 8, 14), "leftArm": arm(-88, 14, -20)}),
    (7,  {"torso": {"yaw": 14, "pitch": 0}, "head": {"yaw": -12, "pitch": 1},
          "rightArm": arm(-81, 8, 16), "leftArm": arm(-93, 14, -22)}),
    (9,  {"torso": {"yaw": 16, "pitch": -3}, "head": {"yaw": -12, "pitch": -2},
          "rightArm": arm(-73, 8, 14), "leftArm": arm(-87, 14, -20)}),
    (14, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0, "pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
])

# 9. Пушка — тяжёлый выстрел с отдачей
add("attack_cannon", "Heavy hand cannon: lift, brace, fire, recoil.", 20, frames=[
    (0,  {"torso": {"yaw": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0, "roll": 0}, "leftLeg": {"pitch": 0, "roll": 0}}),
    (5,  {"torso": {"yaw": 8, "pitch": -6}, "head": {"pitch": -4},
          "rightArm": arm(-70, 0, 14), "leftArm": arm(-62, 0, -16),
          "rightLeg": {"pitch": 10, "roll": 0}, "leftLeg": {"pitch": -8, "roll": 0}}),
    (9,  {"torso": {"yaw": 12, "pitch": 6}, "head": {"pitch": 2},
          "rightArm": arm(-80, 0, 12), "leftArm": arm(-74, 0, -14),
          "rightLeg": {"pitch": 18, "roll": 5}, "leftLeg": {"pitch": -16, "roll": -5}}),
    (11, {"torso": {"yaw": 10, "pitch": -14}, "head": {"pitch": -8},
          "rightArm": arm(-100, 0, 10), "leftArm": arm(-92, 0, -12),
          "rightLeg": {"pitch": 24, "roll": 5}, "leftLeg": {"pitch": -12, "roll": -5}}),
    (14, {"torso": {"yaw": 6, "pitch": -4}, "head": {"pitch": -2},
          "rightArm": arm(-84, 0, 12), "leftArm": arm(-78, 0, -14),
          "rightLeg": {"pitch": 14, "roll": 3}, "leftLeg": {"pitch": -6, "roll": -3}}),
    (20, {"torso": {"yaw": 0, "pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0, "roll": 0}, "leftLeg": {"pitch": 0, "roll": 0}}),
])

# 10. Зонт — укол, затем круговой взмах (Зонт Множества Проявлений)
add("attack_umbrella", "Myriad Manifestation Umbrella: forward thrust, then a spinning sweep as it opens.", 18, frames=[
    (0,  {"torso": {"yaw": 8}, "head": {"yaw": -6},
          "rightArm": arm(-24, 0, 28), "leftArm": arm(-20, 0, -14)}),
    (4,  {"torso": {"yaw": 18, "pitch": 2}, "head": {"yaw": -12},
          "rightArm": arm(-30, 6, 46), "leftArm": arm(-44, 0, -24),
          "rightLeg": {"pitch": 8}, "leftLeg": {"pitch": -8}}),
    (8,  {"torso": {"yaw": -2, "pitch": 10}, "head": {"yaw": 0},
          "rightArm": arm(-90, 0, 4), "leftArm": arm(-70, 0, -16),
          "rightLeg": {"pitch": -22}, "leftLeg": {"pitch": 16}}),
    (12, {"torso": {"yaw": -22, "pitch": 6}, "head": {"yaw": 14},
          "rightArm": arm(-92, -18, -18), "leftArm": arm(-40, 0, -30),
          "rightLeg": {"pitch": -16}, "leftLeg": {"pitch": 12}}),
    (15, {"torso": {"yaw": -10, "pitch": 4}, "head": {"yaw": 6},
          "rightArm": arm(-66, -8, -8), "leftArm": arm(-26, 0, -20),
          "rightLeg": {"pitch": -8}, "leftLeg": {"pitch": 6}}),
    (18, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 11. Кулак — боксёрская серия: правый джеб, левый джеб, правый хук
add("attack_fist", "Bare-hand / gauntlet combo: right jab, left jab, right hook.", 16, frames=[
    (0,  {"torso": {"yaw": 4, "pitch": 2}, "head": {"pitch": 2},
          "rightArm": arm(-50, 0, -16), "leftArm": arm(-50, 0, 16),
          "rightLeg": {"pitch": 8, "yaw": 24}, "leftLeg": {"pitch": -8, "yaw": 2}}),
    (3,  {"torso": {"yaw": -12, "pitch": 4}, "head": {"yaw": 8},
          "rightArm": arm(-90, 0, -6), "leftArm": arm(-54, 0, -20),
          "rightLeg": {"pitch": 4, "yaw": 20}, "leftLeg": {"pitch": -14, "yaw": 0}}),
    (6,  {"torso": {"yaw": 14, "pitch": 4}, "head": {"yaw": -8},
          "rightArm": arm(-54, 0, 18), "leftArm": arm(-90, 0, 6),
          "rightLeg": {"pitch": 10, "yaw": 24}, "leftLeg": {"pitch": -6, "yaw": 0}}),
    (8,  {"torso": {"yaw": -6, "pitch": 4}, "head": {"yaw": 6},
          "rightArm": arm(-84, 6, 46), "leftArm": arm(-50, 0, -18),
          "rightLeg": {"pitch": 8, "yaw": 22}, "leftLeg": {"pitch": -8, "yaw": 0}}),
    (10, {"torso": {"yaw": -18, "pitch": 6}, "head": {"yaw": 12},
          "rightArm": arm(-82, -8, -14), "leftArm": arm(-52, 0, -22),
          "rightLeg": {"pitch": 4, "yaw": 18}, "leftLeg": {"pitch": -12, "yaw": 0}}),
    (13, {"torso": {"yaw": -6, "pitch": 2}, "head": {"yaw": 4},
          "rightArm": arm(-40, 0, 6), "leftArm": arm(-34, 0, 10),
          "rightLeg": {"pitch": 6, "yaw": 20}, "leftLeg": {"pitch": -8, "yaw": 0}}),
    (16, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0, "yaw": 0}, "leftLeg": {"pitch": 0, "yaw": 0}}),
])

# 12. Посох / скипетр / крест — круговой взмах
add("attack_staff", "Staff / sceptre / cross: circular sweep.", 16, frames=[
    (0,  {"torso": {"yaw": 8}, "head": {"yaw": -6},
          "rightArm": arm(-20, 0, 24), "leftArm": arm(-40, 0, -24)}),
    (4,  {"torso": {"yaw": 18}, "head": {"yaw": -12},
          "rightArm": arm(-64, 8, 32), "leftArm": arm(-48, 0, -30)}),
    (8,  {"torso": {"yaw": -20}, "head": {"yaw": 12},
          "rightArm": arm(-86, -16, -16), "leftArm": arm(-40, 0, -36)}),
    (11, {"torso": {"yaw": -26}, "head": {"yaw": 16},
          "rightArm": arm(-78, -24, -32), "leftArm": arm(-30, 0, -30)}),
    (16, {"torso": {"yaw": 0}, "head": {"yaw": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
])

# 13. Кинжал — быстрый колющий удар из низкой стойки
add("attack_dagger", "Quick dagger stab from a low guard.", 12, frames=[
    (0,  {"torso": {"yaw": 14, "pitch": 6}, "head": {"yaw": -10, "pitch": 4},
          "rightArm": arm(-30, 0, 30), "leftArm": arm(-44, 0, -22),
          "rightLeg": {"pitch": -12}, "leftLeg": {"pitch": 10}}),
    (3,  {"torso": {"yaw": 20, "pitch": 8}, "head": {"yaw": -14, "pitch": 4},
          "rightArm": arm(-20, 0, 42), "leftArm": arm(-46, 0, -26),
          "rightLeg": {"pitch": -8}, "leftLeg": {"pitch": 8}}),
    (6,  {"torso": {"yaw": -8, "pitch": 14}, "head": {"yaw": 6, "pitch": 6},
          "rightArm": arm(-88, 0, -2), "leftArm": arm(-40, 0, -30),
          "rightLeg": {"pitch": -24}, "leftLeg": {"pitch": 18}}),
    (8,  {"torso": {"yaw": -6, "pitch": 12}, "head": {"yaw": 4, "pitch": 6},
          "rightArm": arm(-82, 0, 0), "leftArm": arm(-38, 0, -28),
          "rightLeg": {"pitch": -20}, "leftLeg": {"pitch": 15}}),
    (12, {"torso": {"yaw": 0, "pitch": 0}, "head": {"yaw": 0, "pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# ================================================================== КАСТ ЗАКЛИНАНИЙ
# 14. Накопление (петля)
add("cast_charge", "Spell charge loop: one arm raised, palm open, energy gathering.", 24, loop=True, return_tick=0, frames=[
    (0,  {"torso": {"pitch": -4}, "head": {"pitch": -8},
          "rightArm": arm(-104, 0, 10), "leftArm": arm(-34, 0, -22),
          "rightLeg": {"pitch": -6, "yaw": 6}, "leftLeg": {"pitch": 6, "yaw": -6}}),
    (6,  {"torso": {"pitch": -5, "yaw": -3}, "head": {"pitch": -9},
          "rightArm": arm(-108, 0, 14), "leftArm": arm(-32, 0, -24)}),
    (12, {"torso": {"pitch": -4}, "head": {"pitch": -8},
          "rightArm": arm(-104, 0, 10), "leftArm": arm(-34, 0, -22)}),
    (18, {"torso": {"pitch": -5, "yaw": 3}, "head": {"pitch": -9},
          "rightArm": arm(-100, 0, 6), "leftArm": arm(-36, 0, -20)}),
    (24, {"torso": {"pitch": -4}, "head": {"pitch": -8},
          "rightArm": arm(-104, 0, 10), "leftArm": arm(-34, 0, -22)}),
])

# 15. Выпуск из заряда
add("cast_release", "Spell release: palm thrust forward from the charged pose.", 12, frames=[
    (0,  {"torso": {"pitch": -4}, "head": {"pitch": -8},
          "rightArm": arm(-104, 0, 10), "leftArm": arm(-34, 0, -22)}),
    (3,  {"torso": {"pitch": -8}, "head": {"pitch": -4},
          "rightArm": arm(-112, 0, 14), "leftArm": arm(-40, 0, -26)}),
    (6,  {"torso": {"pitch": 12}, "head": {"pitch": 4},
          "rightArm": arm(-86, 0, 2), "leftArm": arm(-56, 0, -24),
          "rightLeg": {"pitch": -14}, "leftLeg": {"pitch": 12}}),
    (8,  {"torso": {"pitch": 10}, "head": {"pitch": 2},
          "rightArm": arm(-82, 0, 2), "leftArm": arm(-52, 0, -22),
          "rightLeg": {"pitch": -12}, "leftLeg": {"pitch": 10}}),
    (12, {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 16. Поддержание (петля): обе руки вперёд
add("cast_channel", "Channel loop: both hands pushed forward, steady beam.", 16, loop=True, return_tick=0, frames=[
    (0,  {"torso": {"pitch": 6}, "head": {"pitch": 2},
          "rightArm": arm(-88, 0, 10), "leftArm": arm(-88, 0, -10),
          "rightLeg": {"pitch": -8}, "leftLeg": {"pitch": 10}}),
    (4,  {"torso": {"pitch": 7}, "head": {"pitch": 2},
          "rightArm": arm(-90, 0, 8), "leftArm": arm(-90, 0, -8)}),
    (8,  {"torso": {"pitch": 6}, "head": {"pitch": 2},
          "rightArm": arm(-88, 0, 10), "leftArm": arm(-88, 0, -10)}),
    (12, {"torso": {"pitch": 5}, "head": {"pitch": 2},
          "rightArm": arm(-86, 0, 12), "leftArm": arm(-86, 0, -12)}),
    (16, {"torso": {"pitch": 6}, "head": {"pitch": 2},
          "rightArm": arm(-88, 0, 10), "leftArm": arm(-88, 0, -10)}),
])

# 17. Призыв (summoner)
add("cast_summon", "Summon: arms raised wide, then brought down in a sweep.", 20, frames=[
    (0,  {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
    (4,  {"torso": {"pitch": -8}, "head": {"pitch": -10},
          "rightArm": arm(-124, 0, 60), "leftArm": arm(-124, 0, -60)}),
    (8,  {"torso": {"pitch": -12}, "head": {"pitch": -12},
          "rightArm": arm(-152, 0, 72), "leftArm": arm(-152, 0, -72)}),
    (12, {"torso": {"pitch": 14}, "head": {"pitch": 6},
          "rightArm": arm(-44, 0, 12), "leftArm": arm(-44, 0, -12),
          "rightLeg": {"pitch": -12}, "leftLeg": {"pitch": 12}}),
    (16, {"torso": {"pitch": 6}, "head": {"pitch": 2},
          "rightArm": arm(-24, 0, 8), "leftArm": arm(-24, 0, -8),
          "rightLeg": {"pitch": -6}, "leftLeg": {"pitch": 6}}),
    (20, {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])

# 18. Лечение (priest)
add("cast_heal", "Heal: hands drawn to the chest, then opened outward.", 18, frames=[
    (0,  {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
    (4,  {"torso": {"pitch": 4}, "head": {"pitch": 10},
          "rightArm": arm(-76, 0, -34), "leftArm": arm(-76, 0, 34)}),
    (8,  {"torso": {"pitch": 4}, "head": {"pitch": 11},
          "rightArm": arm(-78, 0, -36), "leftArm": arm(-78, 0, 36)}),
    (12, {"torso": {"pitch": -2}, "head": {"pitch": -4},
          "rightArm": arm(-70, 0, 26), "leftArm": arm(-70, 0, -26)}),
    (18, {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
])

# 19. Каст из книги заклинаний (петля): книга в левой руке, правая ведёт
add("cast_book", "Spell book loop: book held up in the left hand, right hand tracing the spell.", 24, loop=True, return_tick=0, frames=[
    (0,  {"torso": {"pitch": 2}, "head": {"pitch": 8},
          "leftArm": arm(-82, 0, 16), "rightArm": arm(-78, 0, -22)}),
    (8,  {"torso": {"pitch": 2, "yaw": -3}, "head": {"pitch": 8, "yaw": 4},
          "leftArm": arm(-84, 0, 14), "rightArm": arm(-84, 0, -8)}),
    (16, {"torso": {"pitch": 2, "yaw": 3}, "head": {"pitch": 9, "yaw": -4},
          "leftArm": arm(-82, 0, 18), "rightArm": arm(-74, 0, -32)}),
    (24, {"torso": {"pitch": 2}, "head": {"pitch": 8},
          "leftArm": arm(-82, 0, 16), "rightArm": arm(-78, 0, -22)}),
])

# 20. Ультимативный каст: подъём обеих рук над головой, замах, удар вниз
add("cast_ult", "Ultimate cast: raise both hands overhead, hold, then slam down.", 28, frames=[
    (0,  {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0)}),
    (5,  {"torso": {"pitch": -10}, "head": {"pitch": -12},
          "rightArm": arm(-168, 0, 10), "leftArm": arm(-160, 0, -12)}),
    (10, {"torso": {"pitch": -12}, "head": {"pitch": -12},
          "rightArm": arm(-172, 0, 12), "leftArm": arm(-164, 0, -14),
          "rightLeg": {"pitch": 6}, "leftLeg": {"pitch": -6}}),
    (14, {"torso": {"pitch": -8}, "head": {"pitch": -10},
          "rightArm": arm(-168, 0, 8), "leftArm": arm(-158, 0, -10),
          "rightLeg": {"pitch": 8}, "leftLeg": {"pitch": -8}}),
    (18, {"torso": {"pitch": 22}, "head": {"pitch": 12},
          "rightArm": arm(-66, 0, 6), "leftArm": arm(-72, 0, -6),
          "rightLeg": {"pitch": -26}, "leftLeg": {"pitch": 18}}),
    (22, {"torso": {"pitch": 24}, "head": {"pitch": 14},
          "rightArm": arm(-46, 0, 6), "leftArm": arm(-52, 0, -6),
          "rightLeg": {"pitch": -26}, "leftLeg": {"pitch": 18}}),
    (28, {"torso": {"pitch": 0}, "head": {"pitch": 0},
          "rightArm": arm(0, 0, 0), "leftArm": arm(0, 0, 0),
          "rightLeg": {"pitch": 0}, "leftLeg": {"pitch": 0}}),
])


# ------------------------------------------------------------------ сборка JSON
ROT_CHANNELS = ("pitch", "yaw", "roll")


def collect_channels(anim):
    """{(part, axis): [(tick, value, easing), ...]} — значения уже в радианах (для углов)."""
    ch = {}
    for frame in anim["frames"]:
        tick, pose = frame[0], frame[1]
        ease = frame[2] if len(frame) > 2 else D
        for part, axes in pose.items():
            for axis, val in axes.items():
                v = math.radians(val) if axis in ROT_CHANNELS else float(val)
                ch.setdefault((part, axis), []).append((tick, v, ease))
    # нормализация: сортировка по тику, уникальность тиков
    out = {}
    for key, lst in ch.items():
        lst = sorted(lst, key=lambda x: x[0])
        seen = {}
        for t, v, e in lst:
            seen[t] = (v, e)
        out[key] = [(t, seen[t][0], seen[t][1]) for t in sorted(seen)]
    return out


def build_emote(anim):
    ch = collect_channels(anim)
    # группируем в moves: (tick, easing) -> {part: {axis: val}}
    moves = {}
    for (part, axis), lst in ch.items():
        for tick, val, ease in lst:
            key = (tick, ease)
            moves.setdefault(key, {"tick": tick, "easing": ease, "turn": 0})
            moves[key].setdefault(part, {})[axis] = round(val, 5)
    mv = [moves[k] for k in sorted(moves, key=lambda k: (k[0], k[1]))]
    return {
        "name": anim["name"],
        "author": AUTHOR,
        "description": anim["desc"],
        "version": 3,
        "emote": {
            "isLoop": anim["loop"],
            "returnTick": anim["return_tick"],
            "beginTick": 0,
            "endTick": anim["length"],
            "stopTick": anim["stop"],
            "degrees": False,
            "easeBeforeKeyframe": False,
            "moves": mv,
        },
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    index = []
    for a in ANIMS:
        doc = build_emote(a)
        path = os.path.join(OUT, a["name"] + ".json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
        index.append({
            "name": a["name"],
            "kind": "loop" if a["loop"] else "attack" if a["name"].startswith("attack_") else "cast",
            "length_ticks": a["length"],
            "stop_tick": a["stop"],
            "description": a["desc"],
            "file": "assets/%s/player_animations/%s.json" % (NS, a["name"]),
        })
    with open(os.path.join(PROJ, "player_anims.json"), "w", encoding="utf-8") as f:
        json.dump({"pack": "Glory Anim", "namespace": NS,
                   "playeranimator": "PlayerAnimator (KosmX) 1.21.x",
                   "note": "путь ресурсов: assets/gloryanim/player_animations/<name>.json",
                   "animations": index}, f, ensure_ascii=False, indent=1)
    print("player animations:", len(index))
    print("  attacks:", sum(1 for x in index if x["kind"] == "attack"),
          "casts:", sum(1 for x in index if x["kind"] == "cast"),
          "loops:", sum(1 for x in index if x["kind"] == "loop"))


if __name__ == "__main__":
    main()
