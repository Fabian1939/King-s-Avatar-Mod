# Glory — книги заклинаний классов (25 шт., 16×16)

Пакет пиксель-арт текстур для Minecraft **Java Edition 1.21.1 (Fabric)**, namespace `glorybooks`:
**24 книги классов Glory** (6 базовых классов × 4 подкласса) и одна книга **бесклассового
персонажа** (Unspecialized / 散人 — как у Дилина).

Стиль — по книгам заклинаний модов серии **RPG Series** (Daedalus: Wizards, Paladins & Priests,
Archers, Rogues, Berserker, Forcemaster, Elemental Wizards, Witcher): 16×16, ромбовидный
том «вид сверху», обложка в цвете класса, светящийся сигил по центру, книжный блок страниц
снизу, металлические наугольники на четырёх вершинах.

## Колода

| Базовый класс | Подклассы (id предмета) |
|---|---|
| **Mage** / Маг | `battle_mage` Боевой маг · `elementalist` Элементалист · `witch` Ведьма · `summoner` Призыватель |
| **Swordsman** / Мечник | `blade_master` Мастер клинка · `ghostblade` Призрачный клинок · `berserker` Берсерк · `spellblade` Магический клинок |
| **Gunner** / Стрелок | `sharpshooter` Снайпер · `launcher` Гренадёр · `mechanic` Механик · `spitfire` Огнемётчик |
| **Fighter** / Боец | `striker` Боец · `grappler` Захватчик · `brawler` Уличный боец · `qi_master` Мастер ци |
| **Night Walker** / Ночной странник | `assassin` Убийца · `ninja` Ниндзя · `thief` Вор · `warlock` Чернокнижник |
| **Priest** / Жрец | `cleric` Жрец · `knight` Рыцарь · `exorcist` Экзорцист · `paladin` Паладин |
| **Unspecialized** / Бесклассовый | `unspecialized` — бесклассовый персонаж |

Идентификатор предмета: `<class>_spell_book` (например `battle_mage_spell_book`).
Ключ перевода: `item.glorybooks.<class>_spell_book`.
EN: «Battle Mage Spell Book», RU: «Книга заклинаний: Боевой маг».

## Сигилы (5×5, по центру обложки)

| класс | сигил | класс | сигил | класс | сигил |
|---|---|---|---|---|---|
| battle_mage | копьё | ghostblade | призрак | striker | кулак |
| elementalist | молния | berserker | топор | grappler | коготь |
| witch | полумесяц | spellblade | клинок с искрой | brawler | бутылка |
| summoner | портал | sharpshooter | прицел | qi_master | спираль |
| blade_master | скрещённые клинки | launcher | ракета | assassin | кинжал |
| mechanic | шестерня | ninja | сюрикен | thief | ключ |
| warlock | череп | cleric | крест | knight | щит |
| exorcist | колокол | paladin | солнце | unspecialized | зонт |

Палитры: у каждого базового класса своя гамма (маг — фиолетовый, мечник — красный,
стрелок — сталь/синь, боец — тёплые охры, ночной странник — полночь, жрец — свет/золото,
бесклассовый — серый с бирюзой), подклассы различаются оттенком обложки, цветом сигила
и металлом наугольников (gold / silver / brass / iron / bronze / bone / obsidian).

## Файлы

```
glory-books/
├─ assets/glorybooks/
│  ├─ textures/item/<class>_spell_book.png     ×25  (16×16 RGBA)
│  ├─ models/item/<class>_spell_book.json      ×25  (parent minecraft:item/generated, layer0)
│  └─ lang/en_us.json, ru_ru.json              ×25 ключей
├─ tools/
│  ├─ booklib.py         ← отрисовка тома: силуэт, обложка, страницы, наугольники, сигил
│  ├─ designs_books.py   ← 25 палитр + 25 сигилов (5×5) + список классов
│  ├─ build.py           ← PNG + модели + lang + items.json
│  ├─ sheet.py           ← preview/sheet.png + preview/lookbook.html
│  └─ validate.py        ← проверка (16×16, модели, lang, items.json) → ALL OK
├─ preview/sheet.png      ← контактный лист по базовым классам
├─ preview/lookbook.html  ← каталог с зумом 10× и русскими названиями
├─ items.json            ← машинный список 25 книг
└─ refs/                 ← 16 референсов: книги заклинаний RPG Series (для сверки стиля)
```

## Анатомия спрайта (booklib.py)

1. силуэт — строки-«ромба» `MASK` (тот же контур, что у книг RPG Series): 3-6-9-12-15-16…;
2. градиент обложки от светлого (верх-лево) к тёмному (низ-право);
3. кромка корешка по верхне-левой границе (`spine`);
4. линия тени под обложкой (`PAGE_Y-1`) и **блок страниц** с `y >= 11` (светлые/тёмные полосы);
5. наугольники `CAPS` — 4 площадки в вершинах (верх, лево, право, низ);
6. сигил 5×5 в центре обложки + тень 1 px (для светлых обложек — тёмный `ink`, для тёмных — яркий `accent`);
7. опционально `glow=True` — светящаяся кромка по контуру (в финале выключено: чище пиксель-арт).

## Пересборка

```bash
python3 tools/build.py        # 25 PNG + 25 моделей + lang + items.json
python3 tools/sheet.py        # sheet.png + lookbook.html
python3 tools/validate.py     # → ALL OK
```

## Подключение к моду

1. Скопировать `assets/glorybooks/**` в `src/main/resources/assets/glorybooks/`
   (или переименовать namespace — тогда поправить `NS` в `tools/build.py` и пересобрать).
2. Предметы: `new Item(new Item.Settings())` c `Registry.register(...)` для каждого
   `<class>_spell_book`; item-модели уже лежат по стандартному пути `models/item/`.
3. Для правильного «пиксельного» вида в GUI ничего настраивать не нужно (`item/generated`).

## Примечания

* Формат спрайтов — ровно 16×16, как у книг заклинаний RPG Series; апскейл только для превью.
* «Фронт» книги — нижняя часть (блок страниц); сигил — на обложке.
* Фан-арт по мотивам «Аватара короля» (The King's Avatar); пиксель-арт оригинальный.
