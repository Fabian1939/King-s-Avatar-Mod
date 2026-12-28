package com.fabian.kingsavatar.magic;

import java.util.List;

/**
 * 24 специализированных класса Glory + 1 бесклассовый (Без специализации).
 * Каждому классу соответствует ровно одна книга заклинаний Spell Engine
 * (data/kingsavatar/tags/spell/spell_book/&lt;id&gt;.json) и пул свитков.
 * Пока заклинания взяты из набора Wizards RPG Series и распределены по тематике классов;
 * позже их можно будет индивидуально заменить в JSON-тегах соответствующих книг.
 */
public enum GloryClass {
    // === Маги (Mage) ===
    BATTLE_MAGE("battle_mage", Category.MAGE, 0xB83227,
            List.of("fire_scorch", "fire_slash", "fire_breath", "frost_shard", "frost_spikes",
                    "frost_shield", "arcane_blast", "arcane_barrage", "arcane_blink")),
    ELEMENTALIST("elementalist", Category.MAGE, 0x3B7DD8,
            List.of("fireball", "frostbolt", "arcane_bolt", "fire_blast", "fire_meteor", "fire_storm",
                    "frost_nova", "frost_lance", "frost_blizzard", "arcane_explosion", "arcane_missile", "arcane_beam")),
    SUMMONER("summoner", Category.MAGE, 0x2E8B57,
            List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_barrage", "arcane_evocation",
                    "fire_hydra", "frost_elemental", "frost_shield")),
    WITCH("witch", Category.MAGE, 0x8E3A9E,
            List.of("fire_scorch", "fire_blast", "fire_breath", "frost_nova", "frost_spikes",
                    "arcane_missile", "arcane_explosion", "arcane_blink")),

    // === Мечники (Swordsman) ===
    BLADE_MASTER("blade_master", Category.SWORDSMAN, 0x4A90B8,
            List.of("arcane_bolt", "arcane_blast", "arcane_blink", "fire_slash", "frost_shard", "frost_spikes")),
    GHOSTBLADE("ghostblade", Category.SWORDSMAN, 0x5B3FA8,
            List.of("arcane_bolt", "arcane_missile", "arcane_barrage", "arcane_blink", "arcane_beam",
                    "arcane_evocation", "frost_nova", "frost_blizzard")),
    BERSERKER("berserker", Category.SWORDSMAN, 0x9E1B1B,
            List.of("fireball", "fire_scorch", "fire_blast", "fire_slash", "fire_breath", "fire_storm", "arcane_blast")),
    SPELLBLADE("spellblade", Category.SWORDSMAN, 0x6A5ACD,
            List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion", "arcane_blink",
                    "fire_slash", "frost_shard", "frost_lance", "frost_shield")),

    // === Стрелки (Gunner) ===
    SHARPSHOOTER("sharpshooter", Category.GUNNER, 0xC49A2C,
            List.of("arcane_bolt", "arcane_missile", "arcane_beam", "frostbolt", "frost_lance", "frost_shard")),
    LAUNCHER("launcher", Category.GUNNER, 0xD96B27,
            List.of("fireball", "fire_blast", "fire_meteor", "fire_storm", "fire_breath", "fire_wall",
                    "arcane_explosion", "arcane_barrage")),
    MECHANIC("mechanic", Category.GUNNER, 0x3C8D99,
            List.of("arcane_bolt", "arcane_blast", "arcane_barrage", "arcane_beam", "fire_blast",
                    "fire_hydra", "frost_elemental")),
    SPITFIRE("spitfire", Category.GUNNER, 0xCC4422,
            List.of("fireball", "fire_scorch", "fire_blast", "fire_breath", "fire_slash", "fire_storm",
                    "fire_wall", "fire_meteor", "frost_nova")),

    // === Бойцы (Fighter) ===
    STRIKER("striker", Category.FIGHTER, 0xB85D19,
            List.of("fire_scorch", "fire_blast", "fire_slash", "fire_breath", "arcane_blast", "arcane_blink")),
    GRAPPLER("grappler", Category.FIGHTER, 0x4F6D7A,
            List.of("frost_nova", "frost_spikes", "frost_shield", "fire_slash", "arcane_blast", "arcane_explosion")),
    BRAWLER("brawler", Category.FIGHTER, 0x8B4513,
            List.of("fireball", "fire_scorch", "fire_blast", "fire_slash", "fire_storm", "frost_shard", "arcane_blast")),
    QI_MASTER("qi_master", Category.FIGHTER, 0x2B9E8F,
            List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_beam", "arcane_barrage",
                    "arcane_explosion", "arcane_evocation", "arcane_blink", "frost_shield")),

    // === Ночные охотники (Night Walker) ===
    ASSASSIN("assassin", Category.NIGHT_WALKER, 0x3D2C4D,
            List.of("arcane_bolt", "arcane_blink", "arcane_blast", "frost_shard", "frost_lance", "fire_slash")),
    NINJA("ninja", Category.NIGHT_WALKER, 0x7A2848,
            List.of("fireball", "fire_blast", "fire_breath", "fire_slash", "fire_wall", "frost_shard",
                    "frost_spikes", "arcane_blink", "arcane_missile")),
    THIEF("thief", Category.NIGHT_WALKER, 0x4B535E,
            List.of("arcane_bolt", "arcane_blink", "arcane_missile", "frost_shard", "frost_nova", "fire_scorch")),
    WARLOCK("warlock", Category.NIGHT_WALKER, 0x6B1D7A,
            List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion", "arcane_beam",
                    "arcane_evocation", "fire_wall", "fire_hydra", "frost_nova", "frost_blizzard", "frost_elemental")),

    // === Священники (Priest) ===
    CLERIC("cleric", Category.PRIEST, 0xD4AF37,
            List.of("arcane_bolt", "arcane_blast", "arcane_blink", "arcane_evocation",
                    "frost_shield", "frost_nova", "fire_wall")),
    KNIGHT("knight", Category.PRIEST, 0x3B6EA5,
            List.of("frost_shard", "frost_nova", "frost_spikes", "frost_shield", "arcane_blast", "fire_wall")),
    PALADIN("paladin", Category.PRIEST, 0xC9A227,
            List.of("arcane_bolt", "arcane_blast", "arcane_beam", "arcane_barrage", "arcane_evocation",
                    "frost_shield", "fire_slash", "fire_storm")),
    EXORCIST("exorcist", Category.PRIEST, 0xA63A50,
            List.of("arcane_bolt", "arcane_blast", "arcane_explosion", "arcane_beam", "arcane_evocation",
                    "fire_breath", "fire_meteor", "fire_storm", "fire_wall", "fire_hydra", "frost_nova")),

    // === Без специализации (Unspecialized / Бесклассовый) ===
    UNSPECIALIZED("unspecialized", Category.UNSPECIALIZED, 0xD8B44C,
            List.of(
                    // Arcane (8)
                    "arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion",
                    "arcane_barrage", "arcane_beam", "arcane_blink", "arcane_evocation",
                    // Fire (9)
                    "fireball", "fire_scorch", "fire_blast", "fire_breath", "fire_slash",
                    "fire_meteor", "fire_storm", "fire_wall", "fire_hydra",
                    // Frost (8)
                    "frost_shard", "frostbolt", "frost_nova", "frost_spikes",
                    "frost_lance", "frost_shield", "frost_blizzard", "frost_elemental"
            ));

    public enum Category {
        MAGE,
        SWORDSMAN,
        GUNNER,
        FIGHTER,
        NIGHT_WALKER,
        PRIEST,
        UNSPECIALIZED
    }

    private final String id;
    private final Category category;
    private final int coverColor;
    private final List<String> spells;

    GloryClass(String id, Category category, int coverColor, List<String> spells) {
        this.id = id;
        this.category = category;
        this.coverColor = coverColor;
        this.spells = spells;
    }

    public String id() {
        return id;
    }

    public Category category() {
        return category;
    }

    public int coverColor() {
        return coverColor;
    }

    /** Имена заклинаний без префикса namespace (все принадлежат пространству имён kingsavatar). */
    public List<String> spells() {
        return spells;
    }

    /** Полные идентификаторы заклинаний вида {@code kingsavatar:<spell>}. */
    public List<String> qualifiedSpells(String namespace) {
        return spells.stream().map(s -> namespace + ":" + s).toList();
    }
}
