# Пайплайн моделей, текстур и анимаций (GeckoLib + PlayerAnimator)

Мод поддерживает два агрегатора ассетов:

- **GeckoLib 4.7+** — geo-модели (Bedrock/Blockbench), текстуры и анимации предметов и сущностей.
- **PlayerAnimator 2.0+ (KosmX)** — анимации игрока (стойки, стрельба, перезарядка, ADS, формы зонта).

Оба подключены как зависимости (`build.gradle`, `fabric.mod.json`). Код уже содержит
рендереры, контроллеры и триггеры; **пока ассетов нет, всё работает на старых запечённых
моделях и без анимаций игрока**. Как только файлы ниже появляются в ресурсах — пайплайн
включается сам, без правок Java-кода (кроме одного переключателя моделей предметов, см. §4).

## 1. GeckoLib: сущности (призванные существа, будущие NPC)

Кладём в `src/main/resources/assets/kingsavatar/`:

| Что | Путь | Формат |
|---|---|---|
| Модель | `geo/entity/<name>.geo.json` | Bedrock geo, `format_version` 1.12.0+ |
| Текстура | `textures/entity/<name>.png` | PNG |
| Анимации | `animations/entity/<name>.animation.json` | Bedrock animation, `format_version` 1.8.0+ |

Имена (`<name>`) и ожидаемые анимации:

| `<name>` | Сущность | Анимации контроллера `core` |
|---|---|---|
| `arcane_emitter` | Arcane Emitter | `idle` (loop), `move` (loop) |
| `fire_hydra` | Fire Hydra | `idle`, `move` |
| `frost_elemental` | Frost Elemental | `idle`, `move` |

Рендерер выбирается автоматически при bake рендереров (`KingsAvatarClient.summonRenderer`):
есть `geo/entity/<name>.geo.json` → `GloryGeoEntityRenderer`, иначе legacy-модель.
Новые сущности: наследуем `GlorySummonedEntity` (или реализуем `GeoAnimatable`) и
регистрируем тем же `summonRenderer(...)`.

## 2. GeckoLib: предметы (стволы и прочее)

| Что | Путь |
|---|---|
| Модель | `geo/item/<name>.geo.json` |
| Текстура | `textures/item/<name>.png` |
| Анимации | `animations/item/<name>.animation.json` |

`<name>` = id ствола: `gatling_gun`, `automatic_pistol`, `revolver`, `rifle`, `hand_cannon`.
Анимации контроллера `handle`: `idle` (loop), `ads` (loop), `reload` (play).

`FirearmItem` реализует `GeoAnimatable` + `GeoRenderProvider`: при наличии geo-модели
`getGeoItemRenderer()` отдаёт `GloryGeoItemRenderer`. **Важно:** чтобы GeckoLib-рендерер
предмета вызывался, модель предмета в `models/item/<name>.json` должна иметь
`"parent": "minecraft:builtin/entity"` (сейчас там обычная generated-модель). Когда
пришлёте geo-модели стволов — я переключу parent у этих пяти файлов (одна строка на файл);
до этого geo-модель просто не активируется и ничего не ломает.

## 3. PlayerAnimator: анимации игрока

Кладём в `src/main/resources/assets/kingsavatar/player_animation/<name>.json`
(формат Blockbench «Player Animation» / Emotecraft, который читает PlayerAnimator).

Триггеры уже подключены (`GloryPlayerAnimations`):

| `<name>` | Когда проигрывается | Слой |
|---|---|---|
| `firearm_fire` | нажатие спуска (ЛКМ) | 20 |
| `firearm_reload` | перезарядка (R) | 20 |
| `firearm_ads` | вход в ADS (ПКМ), снимается при выходе | 21 |
| `umbrella_<form>` | смена формы зонта | 22 |

`<form>` = id формы: `closed`, `claw`, `tonfa`, `gatling_gun`, `mechanical_box`,
`magic_staff`, `battle_lance`, `ninjato` (см. `UmbrellaForm`).

Пока файла нет — `play(...)` тихо ничего не делает. Свои анимации можно добавлять
вызовом `GloryPlayerAnimations.play(player, "<name>", priority, fadeInTicks)`.

## 4. Чек-лист внедрения присланных ассетов

1. Разложить файлы по путям выше (имена строго из таблиц).
2. Для стволов: переключить `models/item/<gun>.json` на `"parent": "minecraft:builtin/entity"`.
3. Пересобрать (`javac`/Loom) и проверить в клиенте: сущности и стволы рендерятся через
   GeckoLib, анимации игрока проигрываются на триггерах.
4. При необходимости добавить контроллеры/анимации (например `attack`, `death`) —
   в `GlorySummonedEntity.registerControllers` / `FirearmItem.registerControllers`.

## 5. Границы проверки

Серверная часть (регистрация, контроллеры, зависимости) проверяется компиляцией и
запуском выделенного сервера. Визуальный рендер и анимации требуют живого клиента —
они проверяются после появления ассетов.

## 6. Присланные ассеты (черновик, ждёт интеграции)

Ассеты лежат в корне репозитория, в `assets/` (namespace-папки не пересекаются):
`happygear`, `silvergear`, `glorygear`, `glorybooks` — ванильные item/block-модели и lang;
`glorygeo` — GeckoLib (geo + textures + animations, 96 моделей: `idle`/`attack`/`cast`);
`gloryanim` — PlayerAnimator (20 анимаций игрока: 13 атак по типам оружия + каст-циклы),
путь `assets/gloryanim/player_animations/<name>.json`.

Описание, каталоги (`items.json`, `index.json`, `player_anims.json`), референсный Java
(`java_ref/`) и генераторы (`tools/`) — в `docs/asset-packs/README.md`.
Чтобы ассеты заработали в моде, их нужно перенести в `src/main/resources/assets/kingsavatar/`
(см. §1–§4) и переименовать под существующие id/триггеры.
