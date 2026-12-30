# Glory anim · GeckoLib + PlayerAnimator пак

Фанатский пак к The King's Avatar. Две части:

| часть | что внутри | пространство имён | куда кладётся |
|---|---|---|---|
| **GeckoLib** | 96 моделей: `*.geo.json` + PNG + `*.animation.json` (idle/attack/cast) | `glorygeo` | `assets/glorygeo/{geo,textures,animations}/{item,block}/` |
| **PlayerAnimator** (KosmX, 1.21.x) | 20 анимаций игрока: 13 атак по типам оружия + 7 кастов | `gloryanim` | `assets/gloryanim/player_animations/` |

Minecraft: **Java Edition 1.21.1, Fabric, внутри мода** (не ресурс-пак). Язык описаний — английский (как в остальных частях пака).

---

## 1. Структура

```
glory-anim/
├── assets/
│   ├── glorygeo/
│   │   ├── geo/item/<id>.geo.json          95 шт.
│   │   ├── geo/block/<id>.geo.json          1 шт. (mechanics_table)
│   │   ├── textures/item/<id>.png          95 шт. (копии исходных текстур)
│   │   ├── textures/block/<id>.png          1 шт.
│   │   ├── animations/item/<id>.animation.json
│   │   └── animations/block/<id>.animation.json
│   └── gloryanim/
│       └── player_animations/<name>.json   20 шт.
├── index.json            96 моделей: id, title, title_ru, project, kind, category, geo, texture, animations, cubes, tex_size
├── player_anims.json     20 анимаций: name, kind, length_ticks, stop_tick, description, file
├── java_ref/             Java-референс: GeoItem/GeoBlockEntity/GeoArmorRenderer + PlayerAnimator
├── preview/
│   ├── lookbook.html     все 20 анимаций GIF-ками (вшиты в файл, интернет не нужен)
│   ├── attacks.png, casts.png   раскадровки
│   └── gif/<name>.gif
└── tools/                geo_convert.py, geo_anim.py, pa_anims.py, preview_poses.py,
                          analyze_pa.py, validate.py, build_lookbook.py
```

`index.json`: `id` уникален (96 шт.), `project` — исходный набор (`happy-silver-gear` 9, `silver-weapons` 56,
`glory-extras` 6 + блок, `glory-books` 25), `kind` = `item` (95) / `block` (1), `category` — 18 категорий
(book 25, sword 19, armor 9, staff 9, fist 7, pistol 4, ammo 4, greatsword 3, spear 3, shield 2, umbrella 2,
dual 2, rifle 2, scythe/dagger/cannon/card/table по 1).

---

## 2. GeckoLib

### 2.1 Формат моделей

* `format_version: "1.12.0"`, `identifier: "geometry.glorygeo.<id>"`.
* Кости: `root` (без кубов) → `main` (все кубы). Такой скелет даёт `geo_anim.py` 3 процедурные анимации;
  при желании кубы можно разложить по костям (тогда правьте и `animations`).
* `description.texture_width/height` = размеры PNG в пикселях (64…192, книги 16×16).
* UV: per-face, `uv` + `uv_size` в **пикселях** текстуры. Боковые грани — как в Java-модели
  (`u,v` + `w,h`), верх/низ — `uv = (u+w, v+h), uv_size = (-w, -h)` (стандартный bedrock-флип).
* Конверсия из Java-моделей (`tools/geo_convert.py`):
  `cshift (8,8,8)` для item / `(8,0,8)` для block; `origin = [cx−tx, fy−cy, fz−cz]`, `size = [dx,dy,dz]`,
  `pivot = [cx−ox, oy−cy, oz−cz]`; поворот `x→[−a,0,0]`, `y→[0,−a,0]`, `z→[0,0,a]`.
* Книги (25 моделей без `elements`) → 1 куб `origin [-8,−8,−0.5]`, `size [16,16,1]`, боковины = прозрачный пиксель (0,0).
* `visible_bounds`: width 3.0, height 3.5, offset `[0,1.5,0]` (block: `[0,1,0]`).

### 2.2 Анимации

`*.animation.json`: `format_version: "1.8.0"`, три анимации на модель — `idle`, `attack`, `cast`,
в каждой анимируется только кость `main` (rotation/position/scale), длина в секундах.

* `loop: true/false` — GeckoLib 1.21.1 принимает и bool, и строки
  (`Animation.LoopType.fromJson`: `true` → `LOOP`, `false` → `PLAY_ONCE`, `"hold_on_last_frame"`, `"play_once"`).
* GeckoLib сам переводит секунды в тики (×20); градусы JSON → радианы, при этом **X → −X, Y → −Y, Z → +Z**;
  `rotation` складывается с начальной позой кости, `position`/`scale` — перезаписывают.
* `tools/geo_anim.py` — шаблоны по категориям: 18 наборов поз `idle/attack/cast`
  (клинок, тяжёлый меч, посох, кулак, пистолет, винтовка, пушка, копьё, коса, щит, зонт, парные, кинжал,
  аммо, карта, стол, броня, книга).

### 2.3 Подключение в коде

Смотри `java_ref/GloryAnimatableItem.java`, `java_ref/GloryAnimatableBlock.java`, `java_ref/GloryArmorRenderer.java`.

```java
// предмет: implements GeoItem
createGeoRenderer(c -> c.accept(new GeoRenderProvider() {
    @Override public BlockEntityWithoutLevelRenderer getGeoItemRenderer() {
        return new GeoItemRenderer<>(new DefaultedItemGeoModel<>(
                ResourceLocation.fromNamespaceAndPath("glorygeo", "wall_of_sigh")));
    }
}));
// пути, которые ищет DefaultedItemGeoModel: geo/item/<id>.geo.json, textures/item/<id>.png, animations/item/<id>.animation.json
```

Блок — `GeoBlockEntity` + `GeoBlockRenderer` + `DefaultedBlockGeoModel` (subtype `block`).
Триггеры анимаций: `controller.triggerableAnim("attack", RawAnimation.begin().thenPlay("attack"))`
и `animatable.triggerAnim(entity, instanceId, "main", "attack")`.

**Броня**: 9 моделей лежат как `kind: "item"` и работают как предметы через `GeoItemRenderer`.
Чтобы надевать их на игрока через `GeoArmorRenderer`, разложите кубы по ванильным костям
(`head` / `body` / `right_arm` / `left_arm` / `right_leg` / `left_leg`) и перенесите файлы в `geo/armor/`,
`textures/armor/`, `animations/armor/` (subtype `armor`). Подробнее — в `java_ref/GloryArmorRenderer.java`.

---

## 3. PlayerAnimator (игрок)

### 3.1 Формат

`assets/gloryanim/player_animations/<name>.json`, id = `gloryanim:<name>`.

```json
{"name":"attack_sword","author":"...","description":"...","version":3,
 "emote":{"isLoop":false,"returnTick":0,"beginTick":0,"endTick":14,"stopTick":16,
          "degrees":false,"easeBeforeKeyframe":false,
          "moves":[{"tick":0,"easing":"EASEINOUTQUAD","turn":0,
                    "torso":{"yaw":-0.20944,"pitch":0.06981},"head":{"yaw":-0.13963}, ...}]}}
```

* `version: 3` — **обязательно**. В `AnimationJson` есть `if (version < 3 && name.equals("torso")) name = "body"`,
  а `PlayerModelMixin` читает именно `torso` → без `version: 3` торс не анимируется.
* `degrees: false` — все углы в радианах. Если поле `degrees` отсутствует, PA считает его `true` (градусы) —
  поэтому оно прописано всегда.
* `easing` — на сегмент **после** кейфрейма (`easeBeforeKeyframe: false`): `EASE` + `Ease` enum
  (LINEAR, CONSTANT, INSINE…INOUTBOUNCE, CATMULLROM, STEP).
* Части: `head`, `torso`, `rightArm`, `leftArm`, `rightLeg`, `leftLeg`, `rightItem`, `leftItem`
  (плюс `bend`/`axis`, `scaleX/Y/Z`). Оси: `pitch`, `yaw`, `roll` (радианы) и `x`, `y`, `z` — **абсолютные**
  позиции части в «пикселях» модели.
* Слои: `AnimationStack.addAnimLayer(priority, layer)`; наша анимация — `new KeyframeAnimationPlayer(anim)`.
  Анимация сама гаснет по `stopTick` (`isActive() == false`), незаданные части не трогает → можно накладывать
  поверх ходьбы.

### 3.2 Конвенции (проверены по коду и по рендеру)

Модель 1.21.1: **фронт −Z**, «право» = −X, Y направлен вниз.

| что | знак |
|---|---|
| `pitch` руки/ноги | `< 0` — вперёд-вверх (−90° = горизонтально вперёд, −180° = вверх), `> 0` — назад |
| `roll` rightArm | `> 0` — рука отводится вправо (в сторону); `< 0` — уходит через корпус влево |
| `roll` leftArm | `> 0` — рука идёт вправо (к центру); `< 0` — влево (в сторону) |
| `yaw` поднятой вперёд руки | `> 0` — вправо, `< 0` — влево |
| `pitch` ноги | `< 0` — шаг вперёд, `> 0` — назад |
| `roll` ног | правая `> 0` — носок наружу, левая `< 0` — носок наружу |
| `pitch` torso | `> 0` — наклон корпуса вперёд (таз назад), `< 0` — назад |
| `yaw` torso | `> 0` — поворот вправо, `< 0` — влево |

**Иерархия частей на 1.21.1 плоская**: `head`, `torso`, `rightArm`, `leftArm`, `rightLeg`, `leftLeg` —
все дети `root`, и `torso` **не тянет** за собой руки и голову (PlayerAnimator `updatePart` задаёт части
независимо, `ModelPart`-дерево ванильное). Что из этого следует для авторинга:

* `torso.yaw/pitch` — только «скрутка/наклон грудной клетки», держим в пределах ±25°;
* позиции `torso.x/y/z` не анимируем вовсе (иначе корпус уезжает от рук) — выпад делается шагом ног;
* `head.yaw` подбираем так, чтобы взгляд оставался на цели: `head.yaw ≈ −0.6 · torso.yaw`.

### 3.3 Состав (20 файлов)

| анимация | тиков | что делает |
|---|---|---|
| `attack_sword` | 14 | одноручный горизонтальный удар справа налево |
| `attack_greatsword` | 18 | двуручный замах сверху с шагом |
| `attack_dual` | 16 | парные клинки: правая рука, затем левая (крест) |
| `attack_spear` | 16 | копьё: отвод назад → выпад с шагом (Боевой маг) |
| `attack_scythe` | 18 | коса: широкий низкий взмах |
| `attack_shield` | 14 | удар щитом (левая рука) с шагом |
| `attack_pistol` | 12 | пистолет: подъём → прицел → отдача ×2 |
| `attack_rifle` | 14 | винтовка в плечо → очередь с отдачей |
| `attack_cannon` | 20 | пушка: подъём, упор, выстрел, сильная отдача |
| `attack_umbrella` | 18 | зонт (MMU): укол → круговой взмах |
| `attack_fist` | 16 | кулак: правый джеб, левый джеб, правый хук (стойка) |
| `attack_staff` | 16 | посох/скипетр/крест: круговой взмах |
| `attack_dagger` | 12 | кинжал: быстрый колющий удар из низкой стойки |
| `cast_charge` | 24 loop | накопление: одна рука поднята, «собирает» энергию |
| `cast_release` | 12 | выпуск: толчок ладонью из заряженной позы |
| `cast_channel` | 16 loop | поддержание: обе руки вперёд |
| `cast_summon` | 20 | призыв: руки широко вверх → сведение вниз |
| `cast_heal` | 18 | лечение: руки к груди → раскрытие |
| `cast_book` | 24 loop | каст из книги: книга в левой, правая «ведёт» |
| `cast_ult` | 28 | ультимейт: обе руки над головой → удар вниз |

Соответствие «категория модели → анимация» — в `preview/lookbook.html` (низ страницы).

### 3.4 Запуск из кода

`java_ref/GloryPlayerAnims.java`:

```java
ResourceLocation id = ResourceLocation.fromNamespaceAndPath("gloryanim", "attack_spear");
KeyframeAnimation anim = (KeyframeAnimation) PlayerAnimationRegistry.getAnimation(id);
AnimationStack stack = PlayerAnimationAccess.getPlayerAnimLayer(player);
stack.addAnimLayer(1000, new KeyframeAnimationPlayer(anim));
```

Триггер с сервера — своим `CustomPacketPayload` (пример в комментариях файла) либо через
`PlayerAnimationAccess.REGISTER_ANIMATION_EVENT` / `PlayerAnimationFactory`.

---

## 4. Инструменты

| скрипт | что делает |
|---|---|
| `tools/geo_convert.py` | Java-модели из `silver-weapons/`, `happy-silver-gear/`, `glory-extras/`, `glory-books/` → `geo/*.geo.json` + `textures/*.png` + `index.json` |
| `tools/geo_anim.py` | процедурные `idle/attack/cast` по категориям (18 шаблонов) → `animations/*.animation.json` |
| `tools/pa_anims.py` | 20 PA-анимаций (градусы в исходнике → радианы), `player_anims.json` |
| `tools/preview_poses.py` | раскадровка `preview/attacks.png`, `casts.png` и `preview/gif/*.gif` (собственный «коробочный» человечек) |
| `tools/analyze_pa.py` | числовая проверка траектории кистей: угол (0° = вперёд, + вправо, − влево) и подъём по тикам |
| `tools/validate.py` | проверка всего пака: файлы, JSON, format_version, идентификаторы, размеры текстур, loop, тики/easing/части, запрет позиций torso |
| `tools/build_lookbook.py` | `preview/lookbook.html` |

Запуск (нужны pillow numpy: `python3 -m venv .venv && .venv/bin/pip install -q pillow numpy`):

```bash
.venv/bin/python tools/geo_convert.py
.venv/bin/python tools/geo_anim.py
.venv/bin/python tools/pa_anims.py
.venv/bin/python tools/preview_poses.py
.venv/bin/python tools/validate.py
.venv/bin/python tools/build_lookbook.py
```

---

## 5. Ограничения и заметки

* Превью-человечек — приближение (боксы, плоская заливка, ортокамера); оружие нарисовано условной полоской
  в кисти. Для суждения о движении смотрите `preview/lookbook.html` / `analyze_pa.py`, а не пиксели картинки.
* Ориентация оружия в кисти — ванильная (item display transform). Если в конкретной анимации нужен доворот
  предмета, PlayerAnimator умеет каналы `rightItem`/`leftItem` (`HeldItemMixin`: scale → translate → Z.roll → Y.yaw → X.pitch);
  в паке они не используются, чтобы не зависеть от display-трансформов конкретных моделей.
* `bend`/`axis` (плагин bendy-lib) не используются.
* Все 96 geo-моделей имеют одинаковый скелет `root → main`; для анимации по костям (например, вращение
  створок/лезвий) кубы надо разложить вручную и перегенерировать `animations`.
* `geo_anim.py` пишет `loop` булевым — GeckoLib 1.21.1 это принимает (см. 2.2); строковые значения
  (`"loop"`, `"hold_on_last_frame"`) тоже валидны, если понадобится ручная правка.
