"""build.py — bake weapon models for selected (or all) items into the mod asset tree."""
from __future__ import annotations

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ROOT = os.path.dirname(HERE)                      # .../silver-weapons
NS = "silvergear"
TEX_DIR = os.path.join(ROOT, "assets", NS, "textures", "item")
MDL_DIR = os.path.join(ROOT, "assets", NS, "models", "item")

REGISTRY = [
    ("wall_of_sigh",               "designs_weapons", "build_wall_of_sigh"),
    ("burial_blossoms",            "designs_weapons", "build_burial_blossoms"),
    ("dancing_fire_flowing_flame", "designs_weapons", "build_dancing_fire_flowing_flame"),
    ("mirrored_moon",              "designs_weapons", "build_mirrored_moon"),
    ("sixteen_leaves",             "designs_weapons", "build_sixteen_leaves"),
    ("ghost_killer_seal",          "designs_weapons", "build_ghost_killer_seal"),
    ("divine_chain",               "designs_weapons", "build_divine_chain"),
    ("death_savvy",                "designs_weapons", "build_death_savvy"),
    ("silent_roar",                "designs_weapons", "build_silent_roar"),
    ("flying_drops_tonfa",         "designs_weapons", "build_flying_drops_tonfa"),
    ("blood_vanishing_soul",       "designs_weapons", "build_blood_vanishing_soul"),
    # --- batch 2, part A (designs_weapons2) ---
    ("white_lightsaber",           "designs_weapons2", "build_white_lightsaber"),
    ("ice_rain",                   "designs_weapons2", "build_ice_rain"),
    ("aqua_lightning",             "designs_weapons2", "build_aqua_lightning"),
    ("lingering_ice",              "designs_weapons2", "build_lingering_ice"),
    ("chasing_spirits",            "designs_weapons2", "build_chasing_spirits"),
    ("snow_stripe",                "designs_weapons2", "build_snow_stripe"),
    ("four_heavenly_wheels",       "designs_weapons2", "build_four_heavenly_wheels"),
    ("heavenly_crimson_lotus",     "designs_weapons2", "build_heavenly_crimson_lotus"),
    ("holy_contract",              "designs_weapons2", "build_holy_contract"),
    ("angels_wings",               "designs_weapons2", "build_angels_wings"),
    ("backlight_cross",            "designs_weapons2", "build_backlight_cross"),
    ("deaths_hand",                "designs_weapons2", "build_deaths_hand"),
    ("devouring_sun",              "designs_weapons2", "build_devouring_sun"),
    ("myriad_manifestation_umbrella", "designs_weapons2", "build_myriad_manifestation_umbrella"),
    ("dancing_shadows",            "designs_weapons2", "build_dancing_shadows"),
    ("silver_of_life",             "designs_weapons2", "build_silver_of_life"),
    # --- batch 2, part B (designs_weapons3) ---
    ("flame_shadow",               "designs_weapons3", "build_flame_shadow"),
    ("rushing_thunder_sword",      "designs_weapons3", "build_rushing_thunder_sword"),
    ("hunting_seeker",             "designs_weapons3", "build_hunting_seeker"),
    ("bright_blossoms_pistol",     "designs_weapons3", "build_bright_blossoms_pistol"),
    ("drifting",                   "designs_weapons3", "build_drifting"),
    ("flashing_shadow",            "designs_weapons3", "build_flashing_shadow"),
    ("shattered_frost",            "designs_weapons3", "build_shattered_frost"),
    ("wildfire",                   "designs_weapons3", "build_wildfire"),
    ("evil_annihilation",          "designs_weapons3", "build_evil_annihilation"),
    ("curse_of_destruction",       "designs_weapons3", "build_curse_of_destruction"),
    ("ravaging_wind",              "designs_weapons3", "build_ravaging_wind"),
    ("morning_dew",                "designs_weapons3", "build_morning_dew"),
    ("stardust_extermination",     "designs_weapons3", "build_stardust_extermination"),
    ("sixteen_nights",             "designs_weapons3", "build_sixteen_nights"),
    ("flame_fists",                "designs_weapons3", "build_flame_fists"),
    ("night_beyond_borders",       "designs_weapons3", "build_night_beyond_borders"),
    # --- Myriad Manifestation Umbrella: 12 forms + Mechanical Box (designs_umbrella_forms) ---
    ("mmu_claw",                   "designs_umbrella_forms", "build_mmu_claw"),
    ("mmu_tonfa",                  "designs_umbrella_forms", "build_mmu_tonfa"),
    ("mmu_gatling_gun",            "designs_umbrella_forms", "build_mmu_gatling_gun"),
    ("mmu_magic_staff",            "designs_umbrella_forms", "build_mmu_magic_staff"),
    ("mmu_battle_lance",           "designs_umbrella_forms", "build_mmu_battle_lance"),
    ("mmu_ninjato",                "designs_umbrella_forms", "build_mmu_ninjato"),
    ("mmu_dual_swords",            "designs_umbrella_forms", "build_mmu_dual_swords"),
    ("mmu_war_scythe",             "designs_umbrella_forms", "build_mmu_war_scythe"),
    ("mmu_shield",                 "designs_umbrella_forms", "build_mmu_shield"),
    ("mmu_knights_sword",          "designs_umbrella_forms", "build_mmu_knights_sword"),
    ("mmu_tachi",                  "designs_umbrella_forms", "build_mmu_tachi"),
    ("mmu_broadsword",             "designs_umbrella_forms", "build_mmu_broadsword"),
    ("mmu_mechanical_box",         "designs_umbrella_forms", "build_mmu_mechanical_box"),
]


def main(names=None):
    ok = 0
    for key, modname, fn in REGISTRY:
        if names and key not in names:
            continue
        mod = importlib.import_module(modname)
        fn_obj = getattr(mod, fn)
        item = fn_obj()
        item.bake(out_dir=TEX_DIR, out_json_dir=MDL_DIR)
        ok += 1
    print(f"built {ok} item(s) -> {os.path.relpath(TEX_DIR, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
