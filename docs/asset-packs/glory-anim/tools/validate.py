#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Glory anim · валидатор пака.

Проверяет:
  A. GeckoLib-часть (index.json → geo / textures / animations для всех 96 моделей)
     * файлы существуют, JSON парсится
     * format_version, identifier = geometry.glorygeo.<id>, кости root → main, у main есть cubes
     * description.texture_width/height совпадают с размером PNG
     * .animation.json: format_version 1.8.0, animations{idle,attack,cast}, loop, длина
     * время keyframe'ов (в секундах) не убывает, значения конечные
  B. PlayerAnimator-часть (player_anims.json → 20 файлов)
     * файлы существуют, JSON парсится, name == имя файла, version == 3
     * beginTick/endTick/stopTick/returnTick согласованы
     * degrees == false (радианы), easing ∈ Ease enum
     * части только head/torso/rightArm/leftArm/rightLeg/leftLeg/rightItem/leftItem
     * по каждому каналу тики не повторяются, значения конечные, |угол| ≤ π (+ допуск 2π при turn)
     * позиции не анимируются для torso (иначе корпус отрывается от рук на 1.21.1)
Запуск: python3 tools/validate.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)

EASES = {"LINEAR", "CONSTANT", "INSINE", "OUTSINE", "INOUTSINE", "INCUBIC", "OUTCUBIC", "INOUTCUBIC",
         "INQUAD", "OUTQUAD", "INOUTQUAD", "INQUART", "OUTQUART", "INOUTQUART", "INQUINT", "OUTQUINT",
         "INOUTQUINT", "INEXPO", "OUTEXPO", "INOUTEXPO", "INCIRC", "OUTCIRC", "INOUTCIRC", "INBACK",
         "OUTBACK", "INOUTBACK", "INELASTIC", "OUTELASTIC", "INOUTELASTIC", "INBOUNCE", "OUTBOUNCE",
         "INOUTBOUNCE", "CATMULLROM", "STEP"}
PARTS = {"head", "torso", "rightArm", "leftArm", "rightLeg", "leftLeg", "rightItem", "leftItem"}
AXES = {"x", "y", "z", "pitch", "yaw", "roll", "scaleX", "scaleY", "scaleZ", "bend", "axis"}

errors = []
warns = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warns.append(msg)


# --------------------------------------------------------------------- A. GeckoLib
def check_geo_pack():
    idx_path = os.path.join(PROJ, "index.json")
    idx = json.load(open(idx_path, encoding="utf-8"))
    models = idx["models"] if isinstance(idx, dict) and "models" in idx else idx
    print("geckolib models:", len(models))
    seen_ids = set()
    for m in models:
        mid = m["id"]
        if mid in seen_ids:
            err("index.json: дубль id %s" % mid)
        seen_ids.add(mid)
        for key in ("geo", "texture", "animations"):
            rel = m.get(key)
            if not rel:
                err("%s: в index.json нет поля %s" % (mid, key))
                continue
            path = os.path.join(PROJ, rel)
            if not os.path.exists(path):
                err("%s: файл не найден: %s" % (mid, rel))
        # geo
        gp = os.path.join(PROJ, m["geo"])
        if os.path.exists(gp):
            try:
                g = json.load(open(gp, encoding="utf-8"))
            except Exception as e:
                err("%s: geo JSON не парсится: %s" % (mid, e))
                g = None
            if g:
                fv = g.get("format_version")
                if fv != "1.12.0":
                    err("%s: geo format_version=%r (ожидается 1.12.0)" % (mid, fv))
                geo = g.get("minecraft:geometry")
                if not isinstance(geo, list) or not geo:
                    err("%s: нет minecraft:geometry[]" % mid)
                else:
                    g0 = geo[0]
                    ident = g0.get("description", {}).get("identifier", "")
                    if ident != "geometry.glorygeo." + mid:
                        err("%s: identifier=%r" % (mid, ident))
                    bones = {b["name"]: b for b in g0.get("bones", [])}
                    if "root" not in bones or "main" not in bones:
                        err("%s: нет костей root/main (%s)" % (mid, list(bones)))
                    else:
                        if bones["root"].get("cubes"):
                            warn("%s: у root есть cubes" % mid)
                        if not bones["main"].get("cubes"):
                            err("%s: у main нет cubes" % mid)
                    # размер текстуры
                    desc = g0.get("description", {})
                    tw, th = desc.get("texture_width"), desc.get("texture_height")
                    tp = os.path.join(PROJ, m["texture"])
                    if os.path.exists(tp):
                        with open(tp, "rb") as f:
                            head = f.read(24)
                        if head[:8] == b"\x89PNG\r\n\x1a\n":
                            w = int.from_bytes(head[16:20], "big")
                            h = int.from_bytes(head[20:24], "big")
                            if (tw, th) != (w, h):
                                err("%s: texture_width/height=%s/%s ≠ PNG %sx%s" % (mid, tw, th, w, h))
                        else:
                            err("%s: текстура не PNG" % mid)
                    if m.get("cubes") is not None:
                        n = sum(len(b.get("cubes", [])) for b in bones.values())
                        if n != m["cubes"]:
                            warn("%s: index.cubes=%s, фактически %s" % (mid, m["cubes"], n))
        # animations
        ap = os.path.join(PROJ, m["animations"])
        if os.path.exists(ap):
            try:
                a = json.load(open(ap, encoding="utf-8"))
            except Exception as e:
                err("%s: .animation.json не парсится: %s" % (mid, e))
                a = None
            if a:
                if a.get("format_version") != "1.8.0":
                    err("%s: animation format_version=%r" % (mid, a.get("format_version")))
                anims = a.get("animations", {})
                for need in ("idle", "attack", "cast"):
                    key = "%s.%s" % (mid, need)
                    if key not in anims and need not in anims:
                        err("%s: нет анимации %s" % (mid, need))
                for k, v in anims.items():
                    if v.get("loop") not in (True, False, "loop", "hold_on_last_frame", "once", "true", "false"):
                        err("%s: %s loop=%r" % (mid, k, v.get("loop")))
                    ln = v.get("animation_length")
                    if not isinstance(ln, (int, float)) or ln <= 0:
                        err("%s: %s animation_length=%r" % (mid, k, ln))
                    for bone, chans in (v.get("bones") or {}).items():
                        if bone != "main":
                            warn("%s/%s: анимируется кость %s" % (mid, k, bone))
                        for cname, tl in chans.items():
                            if isinstance(tl, dict):
                                keys = list(tl.keys())
                                try:
                                    ks = sorted(float(x) for x in keys)
                                except ValueError:
                                    err("%s/%s/%s: время не числа: %s" % (mid, k, bone, keys[:4]))
                                    continue
                                if ks != [float(x) for x in keys]:
                                    err("%s/%s/%s: ключи времени не отсортированы" % (mid, k, bone))
                                for kk, vv in tl.items():
                                    vals = vv if isinstance(vv, list) else [vv]
                                    for x in vals:
                                        if isinstance(x, (int, float)) and not math.isfinite(x):
                                            err("%s/%s/%s: нечисловое значение" % (mid, k, bone))
    return models


# --------------------------------------------------------------------- B. PlayerAnimator
def check_pa():
    pj = os.path.join(PROJ, "player_anims.json")
    if not os.path.exists(pj):
        err("нет player_anims.json")
        return
    meta = json.load(open(pj, encoding="utf-8"))
    items = meta["animations"]
    print("player animations:", len(items))
    for it in items:
        rel = it["file"]
        path = os.path.join(PROJ, rel)
        if not os.path.exists(path):
            err("PA: файл не найден %s" % rel)
            continue
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except Exception as e:
            err("PA %s: JSON не парсится: %s" % (rel, e))
            continue
        name = doc.get("name")
        stem = os.path.splitext(os.path.basename(rel))[0]
        if name != stem:
            err("PA %s: name=%r ≠ имя файла" % (rel, name))
        if doc.get("version") != 3:
            err("PA %s: version=%r (нужно 3, иначе torso переименуется в body)" % (rel, doc.get("version")))
        e = doc.get("emote", {})
        bt, et, st = e.get("beginTick", 0), e.get("endTick"), e.get("stopTick", e.get("endTick"))
        if not isinstance(et, int) or et <= 0:
            err("PA %s: endTick=%r" % (rel, et))
            continue
        if bt < 0 or bt >= et:
            err("PA %s: beginTick=%s endTick=%s" % (rel, bt, et))
        if st < et:
            err("PA %s: stopTick=%s < endTick=%s" % (rel, st, et))
        loop = e.get("isLoop")
        if loop not in (True, False, "true", "false"):
            err("PA %s: isLoop=%r" % (rel, loop))
        rt = e.get("returnTick", 0)
        if isinstance(rt, int) and rt > et:
            err("PA %s: returnTick=%s > endTick" % (rel, rt))
        if e.get("degrees") is not False:
            err("PA %s: degrees=%r (ожидается false — радианы)" % (rel, e.get("degrees")))
        moves = e.get("moves")
        if not isinstance(moves, list) or not moves:
            err("PA %s: нет moves" % rel)
            continue
        chan_ticks = {}
        for mv in moves:
            tick = mv.get("tick")
            if not isinstance(tick, int) or tick < 0:
                err("PA %s: bad tick %r" % (rel, tick))
                continue
            if tick > et:
                warn("PA %s: keyframe tick %s > endTick %s" % (rel, tick, et))
            eas = str(mv.get("easing", "linear")).upper()
            if eas.startswith("EASE"):
                eas = eas[4:]
            if eas not in EASES:
                err("PA %s: неизвестный easing %r (tick %s)" % (rel, mv.get("easing"), tick))
            turn = mv.get("turn", 0)
            for part, axes in mv.items():
                if part in ("tick", "easing", "turn", "comment", "easingArg"):
                    continue
                if part not in PARTS:
                    err("PA %s: неизвестная часть %r" % (rel, part))
                    continue
                for axis, val in axes.items():
                    if axis not in AXES:
                        err("PA %s: ось %r у %s" % (rel, axis, part))
                        continue
                    if not isinstance(val, (int, float)) or not math.isfinite(val):
                        err("PA %s tick %s: нечисловое %s.%s=%r" % (rel, tick, part, axis, val))
                        continue
                    if part == "torso" and axis in ("x", "y", "z"):
                        err("PA %s tick %s: позиция torso (%s) анимируется — на 1.21.1 корпус оторвётся от рук" % (rel, tick, axis))
                    if axis in ("pitch", "yaw", "roll"):
                        lim = math.pi * (abs(turn) + 1) + 0.01
                        if abs(val) > lim:
                            err("PA %s tick %s: %s.%s=%.3f рад вне |π|" % (rel, tick, part, axis, val))
                    chan_ticks.setdefault((part, axis), []).append(tick)
        for (part, axis), ticks in chan_ticks.items():
            if len(ticks) != len(set(ticks)):
                err("PA %s: повтор тика в канале %s.%s" % (rel, part, axis))
        # на всякий случай: у каждой анимации должен быть хотя бы один канал рук
        if not any(p.startswith(("rightArm", "leftArm")) for p, _ in chan_ticks):
            err("PA %s: нет анимации рук" % rel)


def main():
    check_geo_pack()
    check_pa()
    print()
    for w in warns[:40]:
        print("  warn:", w)
    if len(warns) > 40:
        print("  ... ещё %d warn" % (len(warns) - 40))
    if errors:
        print("ERRORS: %d" % len(errors))
        for e in errors[:60]:
            print("  ✗", e)
        if len(errors) > 60:
            print("  ... ещё %d" % (len(errors) - 60))
        sys.exit(1)
    print("ALL OK", "(%d warn)" % len(warns))


if __name__ == "__main__":
    main()
