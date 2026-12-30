# Пакеты ассетов (модели, текстуры, анимации)

Здесь лежат пять присланных паков: содержимое их `assets/` сведено в один корень
`/assets/` репозитория (пространства имён не пересекаются), а документация,
каталоги и генераторы — в `docs/asset-packs/<пак>/`.

| Пакет | Namespace | Что внутри | Файлов в `assets/` |
|---|---|---|---|
| `happy-silver-gear` | `happygear` | 9 item-моделей + текстуры + lang (Happy Silver Gear) | 20 |
| `silver-weapons` | `silvergear` | 56 item-моделей + текстуры + lang (Silver Equipment) | 114 |
| `glory-extras` | `glorygear` | 6 item-моделей, блок `mechanics_table` (blockstate + модель + текстура) + lang | 16 |
| `glory-books` | `glorybooks` | 25 книг заклинаний: item-модели + 16×16 PNG + lang | 52 |
| `glory-anim` | `glorygeo` | GeckoLib: 96 geo-моделей, 96 текстур, 96 `.animation.json` (idle/attack/cast) | 288 |
| `glory-anim` | `gloryanim` | PlayerAnimator: 20 анимаций игрока (`player_animations/*.json`) | 20 |

Итого 510 файлов, 3.9 МБ.

## Структура

```
assets/
  happygear/    lang/ models/item/ textures/item/
  silvergear/   lang/ models/item/ textures/item/
  glorygear/    blockstates/ lang/ models/{block,item}/ textures/{block,item}/
  glorybooks/   lang/ models/item/ textures/item/
  glorygeo/     geo/{item,block}/  textures/{item,block}/  animations/{item,block}/
  gloryanim/    player_animations/
docs/asset-packs/
  <пакет>/README.md, items.json            — каталог предметов (id, title, тип, владелец)
  glory-anim/index.json                    — 96 моделей: id, title/title_ru, kind, category, geo, texture, animations, cubes, tex_size
  glory-anim/player_anims.json             — 20 PA-анимаций: имя, kind, длина, stopTick, описание
  glory-anim/java_ref/*.java               — референс: GeoItem, GeoBlockEntity, GeoArmorRenderer, триггер PA
  <пакет>/tools/*.py                       — генераторы и валидатор (см. ниже)
```

## Что куда подключать (кратко)

- `glorygeo/<id>` — GeckoLib-модель предмета: `DefaultedItemGeoModel` с id
  `glorygeo:<id>` ждёт `geo/item/<id>.geo.json`, `textures/item/<id>.png`,
  `animations/item/<id>.animation.json`; контроллер `main`, анимации `idle` (loop),
  `attack`, `cast`. Для блока: `GeoBlockEntity` + `GeoBlockRenderer` + subtype `block`.
- `gloryanim:<name>` — PlayerAnimator, файлы `assets/gloryanim/player_animations/<name>.json`
  (важно: `"version": 3`, `"degrees": false`). 13 атак по типам оружия, 4 каста-лупа
  (charge/channel/book), 3 одиночных каста (release/summon/heal/ult — см. player_anims.json).
- `happygear/`, `silvergear/`, `glorygear/`, `glorybooks/` — обычные ванильные
  item-модели (`models/item/*.json` → `textures/item/*.png`) и `lang` (en_us, ru_ru).

Подробности по каждому паку — в его `README.md` рядом.

## О генераторах (`tools/`)

Скрипты писались в исходной раскладке «пакет/`tools` + пакет/`assets`» и берут
пути относительно своей папки (`PROJ = dirname(HERE)`); после переноса в
`docs/asset-packs/<пак>/` пути к `assets/` нужно поправить (или запускать из
собранного пакета). Сами ассеты в репозитории уже сгенерированы и проверены
(`tools/validate.py` из `glory-anim` даёт 96 моделей + 20 анимаций, 0 ошибок).

Превью-альбомы (`lookbook.html`, `attacks.png`, `casts.png`, `gif/*.gif`) в
репозиторий не включены — это несколько мегабайт картинок; при необходимости
добавим.
