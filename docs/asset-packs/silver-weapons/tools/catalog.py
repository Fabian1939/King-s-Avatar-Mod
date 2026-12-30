"""catalog.py — metadata for the 11 silver weapons (The King's Avatar wiki, Silver Weapons)."""
from __future__ import annotations

CATALOG = [
    dict(
        id="wall_of_sigh", title="Wall of Sigh", ru="Стена вздохов",
        wtype="Plate Shield", wtype_ru="Пластинчатый щит",
        owner="Angelica", cls="Knight", team="Tiny Herb",
        desc="Высокий башенный щит с арочным верхом: античное золото с филигранными "
             "завитками, выступающий бортик с клёпками, центральное ребро в виде меча "
             "с крестовиной и рубином под ней.",
        colors=["#b08c3c", "#e8c264", "#5a4318", "#b0203a"],
    ),
    dict(
        id="burial_blossoms", title="Burial Blossoms", ru="Погребальные цветы",
        wtype="Great Sword", wtype_ru="Двуручный меч",
        owner="Blossoming Chaos", cls="Berserker", team="Hundred Blossoms",
        desc="Двуручник: широкий стальной клинок с тёмным долом и цветочной гравировкой, "
             "гарда-соцветие из алых лепестков, рукоять в бордовой оплётке, золотое навершие "
             "с розой и парящие лепестки у клинка.",
        colors=["#b9bec9", "#c0506e", "#ee9ab2", "#c9982f"],
    ),
    dict(
        id="dancing_fire_flowing_flame", title="Dancing Fire Flowing Flame",
        ru="Танцующий огонь, текущее пламя",
        wtype="Battle Lance", wtype_ru="Боевое копьё",
        owner="Soft Mist", cls="Battle Mage", team="Happy",
        desc="Длинное красное копьё: лакированное древко с золотыми кольцами, «лента "
             "пламени», вьющаяся вокруг древка, листовидный наконечник с плавниками-барбами "
             "и полумесяц-противовес (рогаткою вверх) на пятке.",
        colors=["#b3232c", "#e2483c", "#ff8a3c", "#d9a83c"],
    ),
    dict(
        id="mirrored_moon", title="Mirrored Moon", ru="Зеркальная луна",
        wtype="Glove", wtype_ru="Перчатка",
        owner="Boundless Sea", cls="Qi Master", team="Happy",
        desc="Латная крага: фиолетовая ткань с серебряными кольцами-спиралями на запястье, "
             "серебряная пластина на тыльной стороне кисти с лунной эмблемой — полная луна "
             "и полумесяц-отражение, согнутые пальцы и большой палец.",
        colors=["#5b3f96", "#8a6fd0", "#cfd5e2", "#e6dcff"],
    ),
    dict(
        id="sixteen_leaves", title="Sixteen Leaves", ru="Шестнадцать листьев",
        wtype="Ninjato", wtype_ru="Ниндзято",
        owner="Deception", cls="Ninja", team="Happy",
        desc="Прямой ниндзято: тёмный клинок с зеленоватой кромкой и шестнадцатью листовыми "
             "насечками, квадратная цуба с золотым кантом, рукоять в тёмно-зелёной оплётке "
             "крест-накрест, кольцо-навершие и пара парящих листьев.",
        colors=["#454b58", "#7cc45c", "#2c3a2c", "#cfd6c0"],
    ),
    dict(
        id="ghost_killer_seal", title="Ghost Killer Seal", ru="Печать убийцы духов",
        wtype="Tachi", wtype_ru="Тати",
        owner="Crying Devil", cls="Ghostblade", team="Void",
        desc="Изогнутая тати: воронёный клинок с раскалённо-красной кромкой, круглая цуба "
             "с алым клеймом-печатью, рукоять в чёрной оплётке с багровыми витками; "
             "у клинка вьются два багровых огонька.",
        colors=["#23222b", "#ff5a3c", "#b3202c", "#7c2637"],
    ),
    dict(
        id="divine_chain", title="Divine Chain", ru="Божественная цепь",
        wtype="Short Sword", wtype_ru="Короткий меч",
        owner="Empty Waves", cls="Spellblade", team="Samsara",
        desc="Короткий меч из воронёной стали с зубчатым профилем и боковыми шипами, алым "
             "камнем в гарде и золотой цепью-подвеской на навершии; по долу — золотые "
             "рунные точки, кромка — светлая сталь.",
        colors=["#33343c", "#b9bfcc", "#c9a13f", "#c5232c"],
    ),
    dict(
        id="death_savvy", title="Death Savvy", ru="Смертельный расчёт",
        wtype="Scythe", wtype_ru="Коса",
        owner="Peaceful Hermit", cls="Exorcist", team="Royal Style",
        desc="Коса: длинное серебристо-белое древко с тёмной рукоятью, золотая голова "
             "с крыльями-остриями и голубым камнем, широкий серповидный клинок с зубьями "
             "на внутренней кромке.",
        colors=["#e6e9ef", "#d9a83c", "#5fc3dc", "#2c2833"],
    ),
    dict(
        id="silent_roar", title="Silent Roar", ru="Безмолвный рёв",
        wtype="Dagger", wtype_ru="Кинжал",
        owner="Cruel Silence", cls="Assassin", team="Samsara",
        desc="Кинжал убийцы: матово-тёмный клинок с дугами-волнами звука (бирюзовое "
             "свечение), фиолетовая оплётка рукояти, тёмная стража с загнутыми концами "
             "и шип на обухе.",
        colors=["#3b3947", "#7fe0e8", "#2a2233", "#cfd3df"],
    ),
    dict(
        id="flying_drops_tonfa", title="Flying Drops' Tonfa", ru="Тонфа (Flying Drops)",
        wtype="Tonfa", wtype_ru="Тонфа",
        owner="Flying Drops", cls="Grappler", team="Samsara",
        desc="Тонфа: стальная палица с золотыми кольцами и каплей-камнем в навершии, "
             "перпендикулярная рукоять в тёмной оплётке с серебряным кольцом; рядом с палицей "
             "парят капли воды. На вики оружие значится без имени («?»).",
        colors=["#6b7891", "#9fb0cc", "#d9a83c", "#6fd8e8"],
    ),
    dict(
        id="blood_vanishing_soul", title="Blood Vanishing Soul",
        ru="Кровь исчезающей души",
        wtype="Claw", wtype_ru="Коготь",
        owner="Demon Subduer", cls="Brawler", team="Wind Howl",
        desc="Коготь-кастет: тёмная рукоять со страховочными ремнями и алым камнем "
             "на накладке, три длинных чёрных лезвия с серебряной кромкой и багровой жилой, "
             "сужающихся к крюку на конце.",
        colors=["#1f1c24", "#b9bfcc", "#c5232c", "#3d2a26"],
    ),
    # ------------------------------ batch 2 (32) ------------------------------ #
    dict(
        id="white_lightsaber", title="White Lightsaber", ru="Белый световой клинок",
        wtype="Light Saber", wtype_ru="Световой клинок",
        owner="Stellar Sword", cls="Blade Master", team="301 Degrees",
        desc="Световой клинок: серебристая рукоять со звёздчатой гардой и золотым навершием, "
             "лезвие — белый луч с голубой каймой; вокруг сияют две звёздочки.",
        colors=["#c8cfda", "#d9b45c", "#8fc0ff", "#dcecff"],
    ),
    dict(
        id="ice_rain", title="Ice Rain", ru="Ледяной дождь",
        wtype="Light Saber", wtype_ru="Световой клинок",
        owner="Troubling Rain", cls="Blade Master", team="Blue Rain",
        desc="Световой клинок: тёмно-синяя рукоять, гарда-«сосульки» из серебра, ледяной "
             "голубой луч; рядом кружатся морозные осколки.",
        colors=["#2c4a78", "#cfd9ea", "#a8dcff", "#4a90e0"],
    ),
    dict(
        id="aqua_lightning", title="Aqua Lightning", ru="Аква-молния",
        wtype="Light Saber", wtype_ru="Световой клинок",
        owner="Go Forth", cls="Spellblade", team="Everlasting",
        desc="Световой клинок бирюзового оттенка: рукоять цвета морской волны, гарда-молния "
             "(ступенчатые крылья), бирюзовый луч и искры.",
        colors=["#2f6f6a", "#c8e8e2", "#8ff2e4", "#2fb8ac"],
    ),
    dict(
        id="lingering_ice", title="Lingering Ice", ru="Застывший лёд",
        wtype="Light Saber", wtype_ru="Световой клинок",
        owner="Moon-Luring Frost", cls="Blade Master", team="Samsara",
        desc="Световой клинок: сиреневато-ледяной луч, рукоять в тёмно-синих тонах, "
             "гарда-полумесяц (рога вверх), вокруг — клочья морозной дымки.",
        colors=["#3a3f6e", "#d8dcef", "#cdd4ff", "#8f9ae8"],
    ),
    dict(
        id="chasing_spirits", title="Chasing Spirits", ru="Погоня за духами",
        wtype="Light Saber", wtype_ru="Световой клинок",
        owner="Flying Sword", cls="Blade Master", team="Tiny Herb",
        desc="Световой клинок: зелёный луч, зелёная рукоять с золотым навершием, гарда "
             "с двумя парящими духами-огоньками по бокам.",
        colors=["#3a5c34", "#d9c46a", "#b8f0a0", "#5fae4a"],
    ),
    dict(
        id="snow_stripe", title="Snow Stripe", ru="Снежный штрих",
        wtype="Tachi", wtype_ru="Тати",
        owner="One Inch Ash", cls="Ghostblade", team="Happy",
        desc="Тати: бело-серебряный клинок с ледяной кромкой и снежинками-насечками, "
             "цуба-снежинка, рукоять в белой оплётке с синими ромбами; в воздухе — две снежинки.",
        colors=["#d8e0ec", "#9fc8f0", "#4a79b8", "#f6fbff"],
    ),
    dict(
        id="four_heavenly_wheels", title="Four Heavenly Wheels", ru="Четыре небесных колеса",
        wtype="Tachi", wtype_ru="Тати",
        owner="Crying Devil", cls="Ghostblade", team="Void",
        desc="Тати: воронёный клинок с янтарной кромкой, четыре золотых колеса-медальона "
             "(два на цубе, два на клинке), рукоять в чёрной оплётке с золотом.",
        colors=["#24222e", "#e0a83c", "#ffb84a", "#7c4a12"],
    ),
    dict(
        id="heavenly_crimson_lotus", title="Heavenly Crimson Lotus", ru="Небесный багровый лотос",
        wtype="Tachi", wtype_ru="Тати",
        owner="Carved Ghost", cls="Ghostblade", team="Void",
        desc="Тати: тёмный клинок с багровой кромкой и лотосами-клеймами, цуба с цветком "
             "лотоса, четыре лепестка вокруг гарды, алый камень и багровые огоньки.",
        colors=["#26202c", "#e8607a", "#ff4a5a", "#c9982f"],
    ),
    dict(
        id="holy_contract", title="Holy Contract", ru="Святой договор",
        wtype="Cross", wtype_ru="Крест",
        owner="Little Cold Hands", cls="Cleric", team="Happy",
        desc="Крест клирика: слоновая кость с золотой инкрустацией, золотое навершие-кольцо, "
             "голубой камень в центре и лёгкие световые мотыльки.",
        colors=["#e8e2d0", "#d9b45c", "#7fc8ff", "#fffaf0"],
    ),
    dict(
        id="angels_wings", title="Angel's Wings", ru="Крылья ангела",
        wtype="Cross", wtype_ru="Крест",
        owner="Laughing Song", cls="Cleric", team="Samsara",
        desc="Крест клирика: бело-золотой, с трёхступенчатыми перьевыми крыльями по обе "
             "стороны перекладины, тёплый золотистый камень и нимб-кольцо.",
        colors=["#f0ede4", "#d9b45c", "#fff0c8", "#b8b4a4"],
    ),
    dict(
        id="backlight_cross", title="Backlight Cross", ru="Крест контрсвета",
        wtype="Cross", wtype_ru="Крест",
        owner="Immovable Rock", cls="Cleric", team="Tyranny",
        desc="Тяжёлый крест клирика: тёмное железо с золотой окантовкой, массивные угловые "
             "блоки, янтарный камень и пять сияющих кубов-лучей (контрсвет).",
        colors=["#33343e", "#c9982f", "#ffc44a", "#5a5c6e"],
    ),
    dict(
        id="deaths_hand", title="Death's Hand", ru="Длань смерти",
        wtype="Sceptre", wtype_ru="Скипетр",
        owner="Windward Formation", cls="Warlock", team="Happy",
        desc="Скипетр чернокнижника: высокий индиго-посох с серебряными кольцами; навершие — "
             "«рука смерти» из трёх когтей, сжимающая бирюзовую сферу души; два огонька. "
             "Ранее принадлежал Swoksaar (Blue Rain).",
        colors=["#2a2350", "#6a4fb8", "#7fe6d8", "#c8d1e2"],
    ),
    dict(
        id="devouring_sun", title="Devouring Sun", ru="Пожирающее солнце",
        wtype="Hand Cannon", wtype_ru="Ручная пушка",
        owner="Dancing Rain", cls="Launcher", team="Happy",
        desc="Ручная пушка: толстый ствол с раскалёнными кольцами и эмблемой солнца, дульный "
             "блок с короной из четырёх раскалённых зубцов, рукоять в тёмной коже и спуск.",
        colors=["#3a3f4c", "#e88a2c", "#d9a83c", "#8a2a1c"],
    ),
    dict(
        id="myriad_manifestation_umbrella", title="Myriad Manifestation Umbrella",
        ru="Зонт тысячи проявлений",
        wtype="12 Forms + Mechanical Box", wtype_ru="12 форм и механический короб",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Сложенный механический зонт: золочёная рукоять-крюк, стержень, механический "
             "короб-муфта, ребристый свёрнутый купол с кожаными стяжками, серебряные диски и шпиль.",
        colors=["#3c4150", "#c8cfda", "#c9a13f", "#4a3626"],
    ),
    dict(
        id="dancing_shadows", title="Dancing Shadows", ru="Танцующие тени",
        wtype="Dual Swords", wtype_ru="Парные клинки",
        owner="Scene Killer", cls="Assassin", team="301 Degrees",
        desc="Парные серебряные клинки, скрещённые в «X»: изогнутые лезвия с долом, кольцевые "
             "навершия, крылатые гарды, тёмные рукояти с серебряной обмоткой и красный блик.",
        colors=["#d0d5e0", "#26242e", "#c5232c", "#f4f6fa"],
    ),
    dict(
        id="silver_of_life", title="Silver of Life", ru="Серебро жизни",
        wtype="Plate Shield", wtype_ru="Пластинчатый щит",
        owner="Tide", cls="Knight", team="301 Degrees",
        desc="Серебряный щит-кайт: арочный верх и остриё снизу, серебряная рама с золотыми "
             "клёпками, зелёная эмблема-лист в круге, водяной камень и растительные завитки.",
        colors=["#c8cfda", "#5fae5c", "#7fd6c8", "#d9b45c"],
    ),
    dict(
        id="flame_shadow", title="Flame Shadow", ru="Тень пламени",
        wtype="Great Sword", wtype_ru="Двуручный меч",
        owner="Flowing Cloud", cls="Blade Master", team="Blue Rain",
        desc="Двуручник: чёрный клинок с раскалённо-оранжевой кромкой и угольными трещинами, "
             "сине-стальная гарда с золотой вставкой и загнутыми рогами, зубчатое обух-лезвие, угли.",
        colors=["#2a2c33", "#ff7a2c", "#3e5a7a", "#c9a13f"],
    ),
    dict(
        id="rushing_thunder_sword", title="Rushing Thunder Sword", ru="Меч грянувшего грома",
        wtype="Great Sword", wtype_ru="Двуручный меч",
        owner="Brilliant Edge", cls="Berserker", team="Heavenly Sword",
        desc="Двуручник: стальной клинок с зигзагом молнии в дол (жёлто-голубой), золотая "
             "гарда с рогами, синий камень и синие искры.",
        colors=["#bcc2cf", "#ffe066", "#d9a83c", "#6fd0ff"],
    ),
    dict(
        id="hunting_seeker", title="Hunting Seeker", ru="Охотник-ищейка",
        wtype="Automatic Pistol", wtype_ru="Автоматический пистолет",
        owner="Dazzling Hundred Blossoms", cls="Spitfire", team="Tyranny",
        desc="Автоматический пистолет: тёмный затвор с бордовой полосой и насечками, верхняя "
             "планка, бордовый кожух, тёмная резиновая рукоять и магазин-основание.",
        colors=["#2e323c", "#7a2a34", "#565e70", "#a84a58"],
    ),
    dict(
        id="bright_blossoms_pistol", title="Bright Blossoms' Auto Pistol", ru="Пистолет Bright Blossoms",
        wtype="Automatic Pistol", wtype_ru="Автоматический пистолет",
        owner="Bright Blossoms", cls="Spitfire", team="Hundred Blossoms",
        desc="Автоматический пистолет: кремовый затвор с гравировкой цветов, розово-бордовая "
             "рукоять с ромбами, зелёная база магазина с золотом; в воздухе — лепесток. "
             "На вики оружие значится без имени («?»).",
        colors=["#e8e4d8", "#c9556f", "#6fae4f", "#c9a13f"],
    ),
    dict(
        id="drifting", title="Drifting", ru="Дрейф",
        wtype="Rifle", wtype_ru="Винтовка",
        owner="Bullet Rain", cls="Spitfire", team="Blue Rain",
        desc="Винтовка: сине-стальной ресивер, тёмный деревянный приклад и рукоять, длинный "
             "ствол, оптика с голубой линзой и магазин.",
        colors=["#3a4a66", "#7a5a3c", "#8a94a8", "#7fd0ff"],
    ),
    dict(
        id="flashing_shadow", title="Flashing Shadow", ru="Мелькающая тень",
        wtype="Rifle", wtype_ru="Винтовка",
        owner="Life Extinguisher", cls="Mechanic", team="Thunderclap",
        desc="Винтовка механика: оливковый корпус с латунными деталями, длинный тёмный ствол "
             "с дульным тормозом, крупная оптика с зелёной линзой, магазин-латунь, сошка.",
        colors=["#7c7a3a", "#2e323c", "#c9a13f", "#c8f06a"],
    ),
    dict(
        id="shattered_frost", title="Shattered Frost", ru="Расколотый иней",
        wtype="Left Revolver", wtype_ru="Левый револьвер",
        owner="Cloud Piercer", cls="Sharpshooter", team="Samsara",
        desc="Левый револьвер (зеркальный): ледяная сталь, голубой барабан с долами, синяя "
             "рукоять, морозные насечки на стволе; в воздухе — ледяной осколок.",
        colors=["#c4d6ea", "#9fc0dc", "#6fd0ff", "#28324a"],
    ),
    dict(
        id="wildfire", title="Wildfire", ru="Дикое пламя",
        wtype="Right Revolver", wtype_ru="Правый револьвер",
        owner="Cloud Piercer", cls="Sharpshooter", team="Samsara",
        desc="Правый револьвер: тёмная сталь с медным барабаном, языки пламени на стволе, "
             "коричневая рукоять; в воздухе — уголёк.",
        colors=["#4a3c3a", "#8a4a24", "#e8622c", "#ffc46a"],
    ),
    dict(
        id="evil_annihilation", title="Evil Annihilation", ru="Погибель зла",
        wtype="Battle Lance", wtype_ru="Боевое копьё",
        owner="One Autumn Leaf", cls="Battle Mage", team="Samsara",
        desc="Боевое копьё: тёмное древко с золотыми кольцами, багрово-оранжевый листовидный "
             "наконечник с золотой окантовкой, два косых шипа-барба, парящие осенние листья.",
        colors=["#2a1c1a", "#b3232c", "#e8862c", "#d9a83c"],
    ),
    dict(
        id="curse_of_destruction", title="Curse of Destruction", ru="Проклятие разрушения",
        wtype="Cane", wtype_ru="Трость",
        owner="Swoksaar", cls="Warlock", team="Blue Rain",
        desc="Трость чернокнижника: тонкий индиго-стержень с серебряными кольцами, "
             "навершие-крюк, обвивающий сиреневую сферу-проклятие, малый камень в кончике, огоньки.",
        colors=["#26224e", "#c9a6ff", "#c8d1e2", "#3a2a7a"],
    ),
    dict(
        id="ravaging_wind", title="Ravaging Wind", ru="Разрушающий ветер",
        wtype="Magic Staff", wtype_ru="Магический посох",
        owner="Windy Rain", cls="Elementalist", team="Misty Rain",
        desc="Магический посох: светлый стержень с бирюзовыми кольцами, бирюзовая сфера в "
             "оправе из трёх лопастей-вихрей (спиральный узор) и ветряные огоньки.",
        colors=["#d8d0b8", "#2f7c78", "#5fc8c0", "#d8fff8"],
    ),
    dict(
        id="morning_dew", title="Morning Dew", ru="Утренняя роса",
        wtype="Broom", wtype_ru="Метла",
        owner="Kind Tree", cls="Witch", team="Tiny Herb",
        desc="Метла ведьмы: деревянная рукоять с зелёными обмотками, зелёное навершие с каплей "
             "росы, пучок щетины с зелёными кончиками и две капли росы в воздухе.",
        colors=["#6b5a3c", "#4e8a44", "#6fd8e8", "#b8d878"],
    ),
    dict(
        id="stardust_extermination", title="Stardust Extermination", ru="Истребление звёздной пыли",
        wtype="Broom", wtype_ru="Метла",
        owner="Vaccaria", cls="Witch", team="Tiny Herb",
        desc="Метла ведьмы: фиолетово-синяя рукоять с золотыми кольцами, золотое навершие со "
             "звездой, тёмно-синяя щетина со звёздной пылью, жёлтые искры.",
        colors=["#3a3260", "#c9a13f", "#3b3f6e", "#ffe066"],
    ),
    dict(
        id="sixteen_nights", title="Sixteen Nights", ru="Шестнадцать ночей",
        wtype="Ninjato", wtype_ru="Ниндзято",
        owner="Dark Forest", cls="Ninja", team="Misty Rain",
        desc="Ниндзято: тёмный клинок с сиреневой кромкой и шестнадцатью звёздами-насечками "
             "(8+8), тёмная цуба с боковыми выступами, сиреневая оплётка, кольцевое навершие, огоньки.",
        colors=["#2e2c3e", "#8f84d8", "#2a2440", "#c8bfff"],
    ),
    dict(
        id="flame_fists", title="Flame Fists", ru="Пламенные кулаки",
        wtype="Glove", wtype_ru="Перчатка",
        owner="Desert Dust", cls="Striker", team="Tyranny",
        desc="Перчатка ударника: тёмно-бордовая кожа, железные кольца-манжеты, накладка с "
             "пламенем, четыре пальца в железных наконечниках с огненными кромками, большой палец, угольки.",
        colors=["#4a2a26", "#3a3238", "#ff8a3c", "#c5232c"],
    ),
    dict(
        id="night_beyond_borders", title="Night Beyond Borders", ru="Ночь за границами",
        wtype="Claw", wtype_ru="Коготь",
        owner="Dark Thunder", cls="Brawler", team="Tyranny",
        desc="Коготь-кастет: тёмная накладка с золотыми клёпками и фиолетовым камнем, ремни, "
             "три ночных лезвия с бледно-сиреневой кромкой и звёздами, изогнутых крюком.",
        colors=["#1c2030", "#9fb0e8", "#7f6fe0", "#c9a13f"],
    ),
    # --------------- Myriad Manifestation Umbrella: 12 forms + box --------------- #
    dict(
        id="mmu_claw", title="Umbrella · Claw Form", ru="Зонт — форма «Коготь»",
        wtype="Umbrella form · Claw", wtype_ru="Зонт · форма «Коготь»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Коготь»: наручная накладка-кастет из тёмной кожи с серебряной пластиной "
             "и золотыми клёпками, механическая муфта-короб у запястья, три ребристых лезвия "
             "с серебряной кромкой; янтарные искры.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_tonfa", title="Umbrella · Tonfa Form", ru="Зонт — форма «Тонфа»",
        wtype="Umbrella form · Tonfa", wtype_ru="Зонт · форма «Тонфа»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Тонфа»: ребристая угольная палица с серебряным кольцом-навершием, "
             "золотыми кольцами и колпачком с эмблемой зонта, перпендикулярная рукоять "
             "в коже с золотым наконечником.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_gatling_gun", title="Umbrella · Gatling Gun Form", ru="Зонт — форма «Гатлинг»",
        wtype="Umbrella form · Gatling Gun", wtype_ru="Зонт · форма «Гатлинг»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Гатлинг»: блок из четырёх стволов 2×2, серебряные кольца-обоймы, "
             "угольный ресивер с золотой рамкой и эмблемой зонта, барабан-магазин, "
             "кожаная рукоять и янтарное свечение дула.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_magic_staff", title="Umbrella · Magic Staff Form", ru="Зонт — форма «Посох»",
        wtype="Umbrella form · Magic Staff", wtype_ru="Зонт · форма «Посох»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Посох»: угольный стержень с серебряными кольцами, золотая муфта, "
             "янтарная сфера в обрамлении спиц-рёбер (раскрытый каркас зонта) и финиал.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_battle_lance", title="Umbrella · Battle Lance Form", ru="Зонт — форма «Копьё»",
        wtype="Umbrella form · Battle Lance", wtype_ru="Зонт · форма «Копьё»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Копьё»: длинное угольное древко с серебряными кольцами, золотая муфта, "
             "ребристый наконечник-«сложенный купол» с серебряной кромкой и два золотых крыла.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_ninjato", title="Umbrella · Ninjato Form", ru="Зонт — форма «Ниндзято»",
        wtype="Umbrella form · Ninjato", wtype_ru="Зонт · форма «Ниндзято»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Ниндзято»: прямой угольный клинок с серебряной кромкой и поперечными "
             "рёбрами, тёмная цуба с золотой рамкой и эмблемой зонта, кожаная оплётка, "
             "золотое навершие.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_dual_swords", title="Umbrella · Dual Swords Form", ru="Зонт — форма «Парные клинки»",
        wtype="Umbrella form · Dual Swords", wtype_ru="Зонт · форма «Парные клинки»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Парные клинки»: два серебряных клинка с угольными рёбрами, скрещённые "
             "в «X»; золотые кольцевые навершия, тёмные гарды с золотой рамкой, кожаные рукояти.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_war_scythe", title="Umbrella · War Scythe Form", ru="Зонт — форма «Боевая коса»",
        wtype="Umbrella form · War Scythe", wtype_ru="Зонт · форма «Боевая коса»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Боевая коса»: угольное древко с серебряными кольцами, золотая муфта, "
             "серебряный ребристый серп с крюком и золотыми зубцами; янтарные огоньки.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_shield", title="Umbrella · Shield Form", ru="Зонт — форма «Щит»",
        wtype="Umbrella form · Shield", wtype_ru="Зонт · форма «Щит»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Щит»: угольный щит с серебряной рамой и золотыми клёпками, "
             "гравированные рёбра-спицы, накладной диск с эмблемой зонта и янтарный камень.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_knights_sword", title="Umbrella · Knight's Sword Form", ru="Зонт — форма «Рыцарский меч»",
        wtype="Umbrella form · Knight's Sword", wtype_ru="Зонт · форма «Рыцарский меч»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Рыцарский меч»: серебряный клинок с угольными рёбрами и золотыми рунами, "
             "золочёная крестовина с рогами и янтарным камнем, кожаная рукоять.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_tachi", title="Umbrella · Tachi Form", ru="Зонт — форма «Тати»",
        wtype="Umbrella form · Tachi", wtype_ru="Зонт · форма «Тати»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Тати»: изогнутый угольный клинок с серебряной кромкой, круглая цуба "
             "с золотой рамкой и эмблемой зонта, кожаная оплётка, серебряное навершие.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_broadsword", title="Umbrella · Broadsword Form", ru="Зонт — форма «Двуручник»",
        wtype="Umbrella form · Broadsword", wtype_ru="Зонт · форма «Двуручник»",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Форма «Двуручник»: широкий серебряный клинок с угольным обухом, рёбрами и "
             "золотыми рунами в дол, тёмная гарда с золотой рамкой и рогами, янтарный камень.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
    dict(
        id="mmu_mechanical_box", title="Umbrella · Mechanical Box", ru="Зонт — механический короб",
        wtype="Umbrella form · Mechanical Box", wtype_ru="Зонт · механический короб",
        owner="Lord Grim", cls="Unspecialized", team="Happy",
        desc="Тринадцатая конфигурация — механический короб: угольный кейс с серебряной "
             "панелью, двумя шестернями, золотыми угловыми накладками, ручкой-дужкой, "
             "петлями и янтарной щелью-подсветкой.",
        colors=["#3f4553", "#c8cfda", "#c9a13f", "#ffd27a"],
    ),
]

BY_ID = {c["id"]: c for c in CATALOG}
