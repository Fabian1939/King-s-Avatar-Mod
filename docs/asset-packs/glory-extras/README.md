# Glory extras — 6 ассетов по «Аватару короля»

Пятый пакет моделей для Minecraft **Java Edition 1.21.1 (Fabric)**: карточка персонажа Glory,
четыре вида патронов и **стол механика** (полноценный блок). Namespace — `glorygear`.

Все модели — воксельные (`elements`), текстуры — процедурные PNG-атласы (`textures/item/*.png`,
`textures/block/mechanics_table.png`), собранные скриптами `tools/mcgen.py` + `tools/designs_extras.py`.

## Что внутри

| № | id | Название | Русское название | Тип | Кол-во боксов | Атлас |
|---|----|----------|------------------|-----|---------------|-------|
| 1 | `character_card` | Glory Account Card | Карточка персонажа Glory | item | 6 | 80 px |
| 2 | `pistol_ammo` | Pistol Ammo | Патроны для пистолета | item | 6 | 64 px |
| 3 | `rifle_ammo` | Rifle Ammo | Патроны для винтовки | item | 6 | 64 px |
| 4 | `machine_gun_ammo` | Machine Gun Ammo | Патроны для пулемёта | item (цинк + лента) | 11 | 80 px |
| 5 | `hand_cannon_ammo` | Hand Cannon Ammo | Патроны для ручной пушки | item (открытый ящик + снаряды) | 8 | 80 px |
| 6 | `mechanics_table` | Mechanic's Table | Стол механика | **block** 16×16×16 + item | 42 | 192 px |

### Карточка персонажа Glory (`character_card`)
Сине-фиолетовая пластиковая карта с серебряной рамкой и голубым свечением кромки:
сверху — пиксельная надпись **GLORY**, золотой чип (выступает над лицевой стороной),
силуэт скрещённых клинков, панель **ID 07** и штрихкод; на обороте — надпись **ACCOUNT**,
круговая эмблема с литерой **G** и код **G001**. По бокам — два светящихся контакта-пина.

### Патроны
| | коробка | этикетка | патроны |
|---|---|---|---|
| `pistol_ammo` | стальная `#3a4454` | янтарная **9MM** | 4 коротких в отверстиях крышки + 1 рядом |
| `rifle_ammo` | бирюзовая `#2f4a52` | **RIFLE** | 3 длинных в стальной обойме-клипе + 1 рядом |
| `machine_gun_ammo` | оливковый цинк `#3e4c34` | трафарет **500** + красная полоса | лента из 5 патронов с красными носиками сверху + свисающее звено сбоку + 1 на столе |
| `hand_cannon_ammo` | открытый ящик с жёлтой предупреждающей полосой | — | 2 толстых снаряда (латунное донце, коричневый корпус, оранжевый носик) стоймя + 1 лежит рядом |

### Стол механика (`mechanics_table`)
Блок 16×16×16 (фронт — **север**):

* стальной верстак на четырёх ножках с латунными пятками;
* передний apron с двумя ящиками и латунными ручками;
* нижняя полка: оливковый ящик с латунными стяжками, стопка стальных пластин, медная катушка;
* на столешнице: **тиски**, **робот-помощник** (тёмный корпус, голубые глаза-полосы, антенна-болт),
  **гаечный ключ** и **отвёртка** с красной ручкой, **чертёж-синька** с компас-розой, **свёрнутый чертёж**,
  две **шестерни** (латунь на стали), **настольная лампа** с голубым свечением (`down`-грань + светящийся кант),
  три рассыпанных латунных болта.

## Структура

```
glory-extras/
├─ assets/glorygear/
│  ├─ models/item/character_card.json
│  ├─ models/item/pistol_ammo.json
│  ├─ models/item/rifle_ammo.json
│  ├─ models/item/machine_gun_ammo.json
│  ├─ models/item/hand_cannon_ammo.json
│  ├─ models/item/mechanics_table.json      ← parent: glorygear:block/mechanics_table
│  ├─ models/block/mechanics_table.json     ← 42 элемента, parent: minecraft:block/block
│  ├─ blockstates/mechanics_table.json      ← facing=north/east/south/west (y = 0/90/180/270)
│  ├─ textures/item/{character_card,pistol_ammo,rifle_ammo,machine_gun_ammo,hand_cannon_ammo}.png
│  ├─ textures/block/mechanics_table.png
│  └─ lang/{en_us,ru_ru}.json               ← 7 ключей (item.* + block.glorygear.mechanics_table)
├─ preview/
│  ├─ raw/<id>_{iso,front,back}.png         ← 18 рендеров 640×640
│  ├─ sheet.png                             ← контактный лист 3×2
│  └─ lookbook.html                         ← интерактивный каталог с рендерами (data-URI)
├─ tools/
│  ├─ mcgen.py, paintlib.py, render.py      ← общий генератор / палитры / рендерер
│  ├─ designs_extras.py                     ← 6 build_* функций (геометрия + палитры)
│  ├─ build.py                              ← REGISTRY (5 item + 1 block) → assets/
│  ├─ preview.py                            ← рендеры (block берёт модели/текстуры из block/)
│  ├─ catalog.py, sheet.py                  ← метаданные, sheet.png, lookbook.html, items.json
│  └─ validate.py                           ← проверка ссылок, blockstate, lang, items.json
├─ items.json                               ← машинный список 6 ассетов
└─ README.md
```

## Подключение к моду (Fabric 1.21.1)

1. Скопировать `assets/glorygear/**` в `src/main/resources/assets/glorygear/` (или переименовать
   namespace под свой modid — тогда нужно поправить его в `models/*.json`, `blockstates/*.json`
   и в `tools/build.py → NS`).
2. 5 предметов: `Registry.register(Items.REGISTRY_KEY, new Identifier("glorygear","pistol_ammo"), new Item(...))`
   и т.п. — item-модели уже лежат по стандартному пути `models/item/<id>.json`.
3. Стол: блок с `BooleanProperty FACING` (horizontal), `BlockStateModelGenerator` подхватит
   `blockstates/mechanics_table.json`; для block-item используйте модель по умолчанию
   (`models/item/mechanics_table.json` → parent на block-модель).

## Пересборка

```bash
python3 tools/build.py                 # все 6 ассетов (или: build.py pistol_ammo rifle_ammo)
python3 tools/preview.py               # 18 рендеров в preview/raw
python3 tools/sheet.py                 # preview/sheet.png + lookbook.html + items.json
python3 tools/validate.py              # → ALL OK
```

`build.py` для `mechanics_table` после `bake()` дописывает: `parent = minecraft:block/block`,
`textures = {"0": "glorygear:block/mechanics_table", "particle": …}`, удаляет `display` (наследуется
от block/block), создаёт item-модель-наследник и blockstate на 4 фейсинга.

## Примечания

* Текстуры-атласы: 64 px (2 предмета), 80 px (карточка, пулемётные, ручная пушка), 192 px (стол).
* UV-развёртка: 1 uv-юнит = 1/16 блока; при рисовании в `designs_extras.py` размеры граней берутся
  из `p.w`/`p.h` (холст грани в пикселях атласа).
* «Фронт» у предметов — грань `south` (+Z); у блока — `north` (−Z), как в blockstate.
* Фан-арт по мотивам «Аватара короля» (The King's Avatar); геометрия и текстуры оригинальные.
