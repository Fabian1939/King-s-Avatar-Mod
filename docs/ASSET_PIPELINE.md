# Пайплайн ассетов King's Avatar (GeckoLib + PlayerAnimator)

Актуально после интеграции паков из `assets/` (коммит `89953a8`).

## Паки и неймспейсы

Паки лежат в `assets/` (исходники) и копируются в `src/main/resources/assets/` при интеграции:

| Пак | Неймспейс | Содержимое |
|---|---|---|
| `glorygeo` | `glorygeo` | geo-модели предметов/блоков (`geo/item|block/<name>.geo.json`), текстуры (`textures/item|block/<name>.png`), анимации (`animations/item|block/<name>.animation.json`) |
| `gloryanim` | `gloryanim` | анимации игрока PlayerAnimator; при копировании каталог `player_animations` переименован в `player_animation` (конвенция PlayerAnimator) |
| `silvergear` | `silvergear` | запечённые item-модели серебряного оружия + текстуры |
| `happygear` | `happygear` | item-модели брони/колец Happy + текстуры + lang |
| `glorybooks` | `glorybooks` | item-модели 25 книг классов + текстуры + lang |
| `glorygear` | `glorygear` | item-модели патронов/карты/стола механика, blockstates, текстуры, lang |

## Отображение предметов

- **Запечённые модели паков**: модели `assets/kingsavatar/models/item/<name>.json` стали
  parent-редиректами на модели паков (`silvergear:item/<name>`, `happygear:item/<name>`,
  `glorygear:item/<name>`; алиасы: `account_card → glorygear:item/character_card`,
  `gatling_ammo → glorygear:item/machine_gun_ammo`). Книги:
  `kingsavatar:item/spell_book/<class> → glorybooks:item/<class>_spell_book`.
  Стол механика: blockstates + block-модель редиректятся на `glorygear:block/mechanics_table`.
- **Анимированные geo-предметы** (стволы, магическое оружие с geo-моделью, зонт):
  их kingsavatar-модели имеют `parent: minecraft:builtin/entity`, поэтому ванильный
  рендер уходит в GeckoLib BEWLR. Клиентский миксин `ItemGeoRendererMixin` (на `Item`)
  отдаёт `GloryGeoItemRenderer`, если в ресурсах есть geo-модель; для зонта —
  `GloryGeoUmbrellaRenderer` с моделью по текущей форме.
- **Зонт**: форма `CLOSED` → `myriad_manifestation_umbrella.geo.json`, остальные →
  `mmu_<form>.geo.json` (`mmu_tonfa`, `mmu_gatling_gun`, `mmu_broadsword`, …).
- **Призванные существа**: geo-модели ищутся в `kingsavatar:geo/entity/<name>.geo.json`
  (в паках их пока нет) — иначе старые запечённые модели. Код готов принять файлы без правок.

## Анимации GeckoLib (предметы)

Имена анимаций в паке `glorygeo`: **`idle`, `attack`, `cast`**. Контроллер `handle`:

| Предмет | idle | attack | cast |
|---|---|---|---|
| Стволы (`FirearmItem`) | цикл в покое | импульс выстрела (ЛКМ) | перезарядка (R) |
| Магическое оружие (`MagicWeaponItem`) | цикл | импульс удара (ЛКМ) | — |
| Зонт (`MyriadManifestationUmbrellaItem`) | цикл | импульс удара | смена формы |

ADS отдельной анимации в паке не имеет — зум/руки работают через клиентский handler.

## Анимации игрока (PlayerAnimator, пак `gloryanim`)

Файлы: `assets/gloryanim/player_animation/<name>.json` (формат emote PlayerAnimator).
Триггеры (`GloryPlayerAnimations`, слои с приоритетами и fade):

| Триггер | Анимация | Приоритет |
|---|---|---|
| Выстрел: RIFLE / GATLING | `attack_rifle` | 20 |
| Выстрел: PISTOL / REVOLVER | `attack_pistol` | 20 |
| Выстрел: HAND_CANNON | `attack_cannon` | 20 |
| Удар ближнего боя | `attack_sword` / `attack_greatsword` / `attack_dagger` / `attack_scythe` / `attack_spear` / `attack_dual` / `attack_fist` / `attack_shield` (таблица `GloryClientAnimHandler.MELEE_ANIMS`) | 19 |
| Удар зонтом | `attack_umbrella` | 19 |
| Магическое оружие (удар) | `attack_staff` | 19 |
| Пустая рука | `attack_fist` | 19 |

Таблица ближнего боя (id предмета → анимация): щиты `silver_of_life`, `wall_of_sigh`;
парные `dancing_shadows`; кулаки/тонфа `flame_fists`, `flying_drops_tonfa`;
копьё `heavenly_crimson_lotus`; коса `death_savvy`; двуручные `endless_sorrows`,
`shattered_divinity`; кинжалы `sixteen_leaves`, `sixteen_nights`, `blood_vanishing_soul`,
`silent_roar`, `ghost_killer_seal`, `divine_chain`; остальное — `attack_sword`.

## Анимации кастов заклинаний

В JSON заклинаний (`data/kingsavatar/spell/*.json`) поля `active.cast.animation.id` и
`release.animation.id` указывают на пак `gloryanim`:

| Группа заклинаний | cast | release |
|---|---|---|
| Призывы (`fire_hydra`, `frost_elemental`, `arcane_evocation`) | `cast_summon` | `cast_release` |
| Каналы (`arcane_beam`, `fire_breath`, `frost_blizzard`) | `cast_channel` | `cast_release` |
| Ульты (`arcane_explosion`, `fire_meteor`, `fire_storm`, `frost_nova`, `arcane_barrage`) | `cast_ult` | `cast_release` |
| Щиты/blink (`frost_shield`, `arcane_blink`) | `cast_book` | `cast_book` |
| Остальные | `cast_charge` | `cast_release` |

## Надетая броня (layer-текстуры)

Сеты используют собственные материалы `ModArmorMaterials` (`windward_formation`,
`lord_grim`) с layer-текстурами `assets/kingsavatar/textures/models/armor/<set>_layer_1|2.png`
(формат 64×32, раскладка UV ванильной брони). Текстуры сгенерированы по палитрам
инвентарных моделей паков, чтобы надетая броня совпадала с предметами в инвентаре:

| Сет | Части | Палитра из |
|---|---|---|
| Windward Formation | шлем `hood_of_sins`, ботинки `soulful_short_boots` | `happygear:textures/item/hood_of_sins.png`, `soulful_short_boots.png` |
| Lord Grim | нагрудник `ghost_spirit_armor`, ботинки `folding_cloud_boots` | `happygear:textures/item/ghost_spirit_armor.png`, `folding_cloud_boots.png` |

Неиспользуемые регионы (нагрудник/руки у Windward, шлем у Lord Grim, layer_2 обоих
сетов — поножей нет) прозрачные. Раскладка: шлем (0,0)-(32,16); торс (16,16)-(40,32);
руки (40,16)-(56,32); ботинки/ноги (0,16)-(16,32).

## Трансформации geo-оружия в руке

GeckoLib 4.7 применяет display-трансформации только для GUI. Чтобы оружие от третьего
и первого лица не рисовалось «картошкой» у тела, `GloryGeoItemRenderer.renderByItem`
сам применяет трансформации пака (thirdperson: scale 0.55, translate (0,3,1)/16;
firstperson: rotate (0,∓90,±25), translate (1.13,3.2,1.13)/16, scale 0.68; ground/fixed/head).
Зонт наследует это поведение через `GloryGeoUmbrellaRenderer`.

## Access widener

`src/main/resources/kingsavatar.accesswidener` (named, для Loom) открывает
`CreativeModeTabs.FUNCTIONAL_BLOCKS`. При упаковке тестового jar он транслируется в
intermediary; в репозитории остаётся named-версия.

## Чек-лист при добавлении новых ассетов

1. Положить файлы в `assets/<пак>/…` и скопировать в `src/main/resources/assets/<пак>/…`
   (для анимаций игрока — каталог `player_animation`).
2. Для нового анимированного предмета: geo+текстура+анимации в `glorygeo`, kingsavatar
   item-модель с `parent: minecraft:builtin/entity`, предмет реализует `GeoAnimatable`
   (контроллер `handle`, анимации `idle/attack/cast`).
3. Для нового предмета с запечённой моделью: parent-редирект kingsavatar-модели на пак.
4. Новые анимации игрока: добавить триггер в `GloryPlayerAnimations`/`GloryClientAnimHandler`.
5. Проверить: компиляция, запуск сервера, валидность JSON, паритет lang.
