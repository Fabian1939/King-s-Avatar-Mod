"""catalog.py — metadata for the 9 Happy silver equipment items."""
from __future__ import annotations

CATALOG = [
    dict(
        id="hood_of_sins", title="Hood of Sins", ru="Капюшон грехов",
        owner="Windward Formation", cls="Warlock", wiki_type="Headwear",
        slot="head (шлем / шляпа)", trinket="head/hat", slot_en="head / helmet",
        desc="Глубокий тёмно-фиолетовый капюшон с серебряной рунной окантовкой, "
             "светящимися глазами в прорези и длинным свисающим остриём сзади. "
             "На спине — вышитая серебряная печать с слезой.",
        colors=["#281d45", "#584590", "#c8d1e2", "#a678ff"],
    ),
    dict(
        id="endless_sorrows", title="Endless Sorrows", ru="Бесконечные скорби",
        owner="Windward Formation", cls="Warlock", wiki_type="Cloak",
        slot="back (спина / плащ)", trinket="back/cape", slot_en="back / cape",
        desc="Мантия с высоким воротником и длинным рваным плащом: градиент от фиолетового "
             "к призрачно-бирюзовому, эмблема «плачущего ока» на спине, серебряная застёжка "
             "с фиолетовым камнем и призрачные огоньки у подола.",
        colors=["#34245e", "#1b5a6c", "#7fe6d8", "#c8d1e2"],
    ),
    dict(
        id="soulful_short_boots", title="Soulful Short Boots", ru="Короткие сапоги души",
        owner="Windward Formation", cls="Warlock", wiki_type="Shoe",
        slot="feet (ботинки)", trinket="feet/boots", slot_en="feet / boots",
        desc="Пара коротких ботинок: иссиня-чёрная кожа, серебряные носки и пряжки, "
             "фиолетовые ремни с клёпками; над голенищем парят бирюзовые огоньки душ.",
        colors=["#211d38", "#4a2f86", "#c8d1e2", "#7fe6d8"],
    ),
    dict(
        id="ghost_spirit_armor", title="Ghost Spirit Armor", ru="Доспех духа-призрака",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Upper Body",
        slot="chest (нагрудник)", trinket="chest/body", slot_en="chest / body",
        desc="Кираса Lord Grim: бело-серебряные нагрудник и наплечники с алым ромбом "
             "в золотой оправе, стальные ламели живота, алый воротник, пояс с пряжкой "
             "и алые набедренные щитки.",
        colors=["#d8dde6", "#a3262f", "#d3a43f", "#2f3527"],
    ),
    dict(
        id="folding_cloud_boots", title="Folding Cloud Boots", ru="Сапоги складывающихся облаков",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Shoe",
        slot="feet (ботинки)", trinket="feet/boots", slot_en="feet / boots",
        desc="Белоснежные сапоги с облачными валиками-манжетами, голубыми носками с золотой "
             "кромкой, золотыми пряжками и голубым «крылышком» на щиколотке.",
        colors=["#e9eef7", "#8fb8e8", "#d3a43f", "#46587a"],
    ),
    dict(
        id="continuous_thunder", title="Continuous Thunder", ru="Непрерывный гром",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Waist",
        slot="legs / waist (пояс)", trinket="legs/belt", slot_en="waist / belt",
        desc="Широкий пояс с пряжкой-молнией, алым табардом с белой молнией, стальными "
             "ламелями-тассетами с голубыми молниями и парой электрических искр.",
        colors=["#232c45", "#d3a43f", "#a3262f", "#8fdcff"],
    ),
    dict(
        id="dust_dawn", title="Dust Dawn", ru="Пыльный рассвет",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Cloak",
        slot="back (спина / плащ)", trinket="back/cape", slot_en="back / cape",
        desc="Тёплый плащ-полумантия: градиент от сливового к янтарному, встающее солнце "
             "на спине, пыльные струи, терракотовые лацканы с золотыми заклёпками и "
             "золотая застёжка-солнце.",
        colors=["#5a3350", "#e89a54", "#f7cf8a", "#8a6a4f"],
    ),
    dict(
        id="shattered_divinity", title="Shattered Divinity", ru="Расколотое божество",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Badge",
        slot="charm / badge (значок)", trinket="charm", slot_en="charm / badge",
        desc="Золотой медальон на алой ленте: серебряный диск с гравировкой, золотая "
             "четырёхлучевая звезда с синим камнем в центре, трещина, отколовшийся "
             "осколок и парящие обломки.",
        colors=["#d3a43f", "#d8dde6", "#a3262f", "#9fd8ff"],
    ),
    dict(
        id="hurricane_ring", title="Hurricane Ring", ru="Кольцо урагана",
        owner="Lord Grim", cls="Unspecialized", wiki_type="Left-hand Ring",
        slot="hand / ring (кольцо)", trinket="hand/ring", slot_en="hand / ring",
        desc="Массивное серебряное кольцо с рунной гравировкой, бирюзовым камнем и "
             "гребнем-спиралью урагана с «глазом бури» сверху; рядом вьются два ветерка.",
        colors=["#d8dde6", "#5fc3dc", "#eaffff", "#7fb6d8"],
    ),
]

BY_ID = {c["id"]: c for c in CATALOG}
