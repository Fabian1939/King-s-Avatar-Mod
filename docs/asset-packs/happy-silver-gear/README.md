# Happy Silver Equipment — 3D-модели с текстурами для Minecraft (Fabric 1.21.1)

Фан-комплект из **9 предметов** серебряного снаряжения команды **Happy** из «Аватара короля»
(The King's Avatar) — раздел **Silver Equipment → Happy** фандомной вики:
<https://the-kings-avatar.fandom.com/wiki/Silver_Equipment>.

На вики у этих предметов есть **только названия и типы** (картинок и моделей там нет),
поэтому все 9 моделей и текстур сделаны с нуля в ванильном воксельном стиле и палитрах
персонажей:
- **Windward Formation** (Wei Chen, Warlock) — тёмно-фиолетовый + призрачно-бирюзовый, серебро;
- **Lord Grim** (Ye Xiu, Unspecialized) — серебро/белый, алый, золото (по официальным артам).

## Состав комплекта

| # | id | Название | Владелец | Тип на вики | Куда вешать | Trinkets (ориентир) |
|---|----|----------|----------|-------------|-------------|---------------------|
| 01 | `hood_of_sins` | Hood of Sins | Windward Formation | Headwear | `head` (шлем/шляпа) | `head/hat` |
| 02 | `endless_sorrows` | Endless Sorrows | Windward Formation | Cloak | `back` (спина) | `back/cape` |
| 03 | `soulful_short_boots` | Soulful Short Boots | Windward Formation | Shoe | `feet` (ботинки) | `feet/boots` |
| 04 | `ghost_spirit_armor` | Ghost Spirit Armor | Lord Grim | Upper Body | `chest` (нагрудник) | `chest/body` |
| 05 | `folding_cloud_boots` | Folding Cloud Boots | Lord Grim | Shoe | `feet` (ботинки) | `feet/boots` |
| 06 | `continuous_thunder` | Continuous Thunder | Lord Grim | Waist | `legs` / пояс | `legs/belt` |
| 07 | `dust_dawn` | Dust Dawn | Lord Grim | Cloak | `back` (спина) | `back/cape` |
| 08 | `shattered_divinity` | Shattered Divinity | Lord Grim | Badge | `charm` / значок | `charm` |
| 09 | `hurricane_ring` | Hurricane Ring | Lord Grim | Left-hand Ring | `hand` / кольцо | `hand/ring` |

Машиночитаемый каталог — `items.json` (id, владельцы, слоты, пути к файлам, lang-ключи).

## Структура

```
happy-silver-gear/
├── assets/happygear/              ← кладём в src/main/resources/assets/<modid>/
│   ├── models/item/<id>.json      9 моделей (elements, как Java Block/Item в Blockbench)
│   ├── textures/item/<id>.png     9 атласов (80–192 px, nearest, RGB)
│   └── lang/en_us.json, ru_ru.json
├── items.json                     каталог предметов
├── preview/
│   ├── sheet.png                  контактный лист 3×3
│   ├── lookbook.html              лукбук с описаниями (открывается в браузере)
│   └── raw/<id>_{iso,front,back}.png
└── tools/                         генераторы (см. «Пересборка»)
```

## Подключение в Fabric 1.21.1

1. Скопируйте `assets/happygear/` в `src/main/resources/assets/<ваш_modid>/`.
   Если ваш mod id не `happygear`, переименуйте namespace в JSON-моделях:
   ```bash
   grep -rl happygear assets | xargs sed -i 's/happygear/yourmodid/g'
   ```
   (в `textures`/`particle` моделей, в путях lang-ключей — тоже).
2. Зарегистрируйте предметы с id `happygear:<id>` — модель `models/item/<id>.json`
   подхватится ванильным загрузчиком автоматически (ItemRenderer/`item/generated`-совместимо):
   ```java
   Registry.register(Registries.ITEM, Identifier.of("happygear", "hood_of_sins"),
           new Item(new Item.Settings()));
   ```
3. Языковые ключи `item.happygear.<id>` уже лежат в `lang/en_us.json` и `lang/ru_ru.json`
   (при смене namespace — замените и там).

### Trinkets / рендер на игроке

- Все 9 предметов — **отдельные 3D-аксессуары**, каждый со своей моделью (как вы и просили).
- Модели — обычные ванильные item-модели (`elements`), поэтому рендерятся штатным
  `ItemRenderer` — в том числе из `TrinketRenderer.render(...)` (предмет в руке/на земле/GUI
  тоже работает без кода).
- Модели нарисованы в **item-масштабе** (1 юнит = 1/16 блока, модель ~14–19 юнитов).
  Для показа на теле масштабируйте примерно до `0.0625` (1/16) и позиционируйте к нужной части
  тела: голова (Hood of Sins), спина (Endless Sorrows, Dust Dawn), пояс (Continuous Thunder),
  левая кисть (Hurricane Ring), грудь/пояс-слева (Shattered Divinity).
- Для **GeckoLib** (`.geo.json` / `.bbmodel` + анимации) — скажите, сконвертирую.

## Технические детали

- Формат: item model JSON 1.21.1 — `textures` (`0` + `particle`), `elements`, `display`
  (трансформы как у `item/generated`: GUI, рука, земля, fixed).
- Координаты — в пикселях модели (1/16 блока); все элементы в допустимом диапазоне −16…32.
- UV: `0…16` на весь атлас; плотность **4 px на юнит**; видимые грани пакуются в атлас,
  полностью закрытые грани автоматически уводятся в filler-область (экономия текстуры).
- Текстуры: PNG без альфа-канала, размеры 80–192 px (не power-of-two — для item-текстур это ок),
  фильтрация nearest.
- Повороты элементов — только ванильные ±22.5°/±45° (хвост капюшона, отколовшийся осколок).
- Проверка целостности: `python3 tools/validate.py` → `ALL OK`.

## Пересборка / правка

Скрипты на Python 3 (нужны `pillow`, `numpy`):

```bash
python3 tools/build.py            # собрать все 9 моделей + текстуры
python3 tools/build.py dust_dawn  # только выбранные
python3 tools/preview.py          # изометрические рендеры в preview/raw
python3 tools/sheet.py            # sheet.png + lookbook.html + items.json
python3 tools/validate.py         # проверки
```

- `tools/mcgen.py` — ядро: боксы, отсечение скрытых граней, упаковка атласа, экспорт JSON/PNG.
- `tools/paintlib.py` — набор пиксель-арт «материалов» (пластины, ткань, кожа, свечение, гемы).
- `tools/designs_windward.py`, `tools/designs_lordgrim.py` — сами модели (боксы + художники граней).
- `tools/render.py` — мини-рендерер (орфографическая камера, z-буфер) для превью.
- `tools/catalog.py` — названия, описания, слоты, палитры.

## Дисклеймер

Фан-работа по мотивам «Аватара короля» (The King's Avatar, 蝴蝶蓝 / Butterfly Blue);
названия предметов взяты с фан-вики, внешний вид моделей — оригинальный.
