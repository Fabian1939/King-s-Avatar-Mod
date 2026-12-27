package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Rarity;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tiers;

public final class ModItems {
    // Карта аккаунта Glory — первый тестовый предмет.
    public static final Item ACCOUNT_CARD = register("account_card",
            new Item(new Item.Properties().stacksTo(16)));

    // Серебряное снаряжение Windward Formation (названия по Fandom Wiki).
    public static final Item HOOD_OF_SINS = register("hood_of_sins",
            new ArmorItem(ModArmorMaterials.WINDWARD_FORMATION, ArmorItem.Type.HELMET,
                    new Item.Properties().durability(ArmorItem.Type.HELMET.getDurability(25))));

    // Плащ «Endless Sorrows» — аксессуар Trinkets для слота cape.
    public static final Item ENDLESS_SORROWS = register("endless_sorrows",
            new EndlessSorrowsItem(new Item.Properties().stacksTo(1)));

    public static final Item SOULFUL_SHORT_BOOTS = register("soulful_short_boots",
            new ArmorItem(ModArmorMaterials.WINDWARD_FORMATION, ArmorItem.Type.BOOTS,
                    new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(25))));

    // Сет Lord Grim (названия по Fandom Wiki).
    public static final Item GHOST_SPIRIT_ARMOR = register("ghost_spirit_armor",
            new ArmorItem(ModArmorMaterials.LORD_GRIM, ArmorItem.Type.CHESTPLATE,
                    new Item.Properties().durability(ArmorItem.Type.CHESTPLATE.getDurability(25))));

    public static final Item FOLDING_CLOUD_BOOTS = register("folding_cloud_boots",
            new ArmorItem(ModArmorMaterials.LORD_GRIM, ArmorItem.Type.BOOTS,
                    new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(25))));

    // «Continuous Thunder» — аксессуар для слота legs/belt.
    public static final Item CONTINUOUS_THUNDER = register("continuous_thunder",
            new LordGrimTrinketItem(new Item.Properties().stacksTo(1),
                    LordGrimTrinketItem.attribute(Attributes.ARMOR, "continuous_thunder_armor", 4.0)
                            .andThen(LordGrimTrinketItem.attribute(Attributes.ARMOR_TOUGHNESS,
                                    "continuous_thunder_toughness", 1.0))));

    // «Dust Dawn» — аксессуар для слота chest/cape.
    public static final Item DUST_DAWN = register("dust_dawn",
            new LordGrimTrinketItem(new Item.Properties().stacksTo(1),
                    LordGrimTrinketItem.attribute(Attributes.ARMOR, "dust_dawn_armor", 6.0)
                            .andThen(LordGrimTrinketItem.attribute(Attributes.ARMOR_TOUGHNESS,
                                    "dust_dawn_toughness", 1.0))));

    // «Shattered Divinity» — аксессуар для слота chest/necklace.
    public static final Item SHATTERED_DIVINITY = register("shattered_divinity",
            new LordGrimTrinketItem(new Item.Properties().stacksTo(1),
                    LordGrimTrinketItem.attribute(Attributes.ARMOR, "shattered_divinity_armor", 3.0)
                            .andThen(LordGrimTrinketItem.attribute(Attributes.MAX_HEALTH,
                                    "shattered_divinity_health", 4.0))));

    // «Hurricane Ring» — аксессуар для слота offhand/ring.
    public static final Item HURRICANE_RING = register("hurricane_ring",
            new LordGrimTrinketItem(new Item.Properties().stacksTo(1),
                    LordGrimTrinketItem.attribute(Attributes.MOVEMENT_SPEED, "hurricane_ring_speed", 0.05)
                            .andThen(LordGrimTrinketItem.attribute(Attributes.ATTACK_SPEED,
                                    "hurricane_ring_attack_speed", 0.05))));

    // Оружие.
    // «Silver of Life» — серебряный щит-пластина Tide (301 Degrees).
    public static final Item SILVER_OF_LIFE = register("silver_of_life",
            new SilverOfLifeItem(new Item.Properties().durability(512).rarity(Rarity.RARE)));

    // «Wall of Sigh» — серебряный щит-пластина Angelica (Tiny Herb).
    public static final Item WALL_OF_SIGH = register("wall_of_sigh",
            new WallOfSighItem(new Item.Properties().durability(512).rarity(Rarity.RARE)));

    // Световые мечи (Light Saber) — серебряные клинки.
    public static final Item WHITE_LIGHTSABER = register("white_lightsaber",
        new LightSaberItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));

    public static final Item ICE_RAIN = register("ice_rain",
        new LightSaberItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));

    public static final Item AQUA_LIGHTNING = register("aqua_lightning",
        new LightSaberItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));

    public static final Item LINGERING_ICE = register("lingering_ice",
        new LightSaberItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));

    public static final Item CHASING_SPIRITS = register("chasing_spirits",
        new LightSaberItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));

    // --- Оружие ближнего боя серебряного уровня (MeleeWeaponItem) ---
    // Great Sword
    public static final Item RUSHING_THUNDER_SWORD = melee("rushing_thunder_sword");
    public static final Item BURIAL_BLOSSOMS = melee("burial_blossoms");
    public static final Item FLAME_SHADOW = melee("flame_shadow");
    // Battle Lance
    public static final Item DANCING_FIRE_FLOWING_FLAME = melee("dancing_fire_flowing_flame");
    public static final Item EVIL_ANNIHILATION = melee("evil_annihilation");
    // Glove
    public static final Item MIRRORED_MOON = melee("mirrored_moon");
    public static final Item FLAME_FISTS = melee("flame_fists");
    // Ninjato
    public static final Item SIXTEEN_LEAVES = melee("sixteen_leaves");
    public static final Item SIXTEEN_NIGHTS = melee("sixteen_nights");
    // Tachi
    public static final Item SNOW_STRIPE = melee("snow_stripe");
    public static final Item FOUR_HEAVENLY_WHEELS = melee("four_heavenly_wheels");
    public static final Item GHOST_KILLER_SEAL = melee("ghost_killer_seal");
    public static final Item HEAVENLY_CRIMSON_LOTUS = melee("heavenly_crimson_lotus");
    // Short Sword
    public static final Item DIVINE_CHAIN = melee("divine_chain");
    // Scythe
    public static final Item DEATH_SAVVY = melee("death_savvy");
    // Dagger
    public static final Item SILENT_ROAR = melee("silent_roar");
    // Tonfa
    public static final Item FLYING_DROPS_TONFA = melee("flying_drops_tonfa");
    // Claw
    public static final Item NIGHT_BEYOND_BORDERS = melee("night_beyond_borders");
    public static final Item BLOOD_VANISHING_SOUL = melee("blood_vanishing_soul");

    // --- Прочее оружие (пока ближний бой, характеристики железного меча) ---
    // Dual Swords (один предмет — пара клинков)
    public static final Item DANCING_SHADOWS = ironMelee("dancing_shadows");
    // Cane
    public static final Item CURSE_OF_DESTRUCTION = ironMelee("curse_of_destruction");
    // Sceptre
    public static final Item DEATHS_HAND = ironMelee("deaths_hand");
    public static final Item DEATHS_HAND_WINDWARD = ironMelee("deaths_hand_windward");
    // Rifle
    public static final Item DRIFTING = ironMelee("drifting");
    public static final Item FLASHING_SHADOW = ironMelee("flashing_shadow");
    // Hand Cannon
    public static final Item DEVOURING_SUN = ironMelee("devouring_sun");
    // Automatic Pistol
    public static final Item BRIGHT_BLOSSOMS_PISTOL = ironMelee("bright_blossoms_pistol");
    public static final Item HUNTING_SEEKER = ironMelee("hunting_seeker");
    // Magic Staff
    public static final Item RAVAGING_WIND = ironMelee("ravaging_wind");
    public static final Item BLUE_RIVER_STAFF = ironMelee("blue_river_staff");
    // Left Revolver
    public static final Item SHATTERED_FROST = ironMelee("shattered_frost");
    // Right Revolver
    public static final Item WILDFIRE = ironMelee("wildfire");
    // Broom
    public static final Item MORNING_DEW = ironMelee("morning_dew");
    public static final Item STARDUST_EXTERMINATION = ironMelee("stardust_extermination");

    // Зонт Lord Grim «Myriad Manifestation Umbrella» — 14 форм (включая закрытый зонт) в одном предмете.
    public static final Item MYRIAD_MANIFESTATION_UMBRELLA = register("myriad_manifestation_umbrella",
            new MyriadManifestationUmbrellaItem(SilverTier.INSTANCE, new Item.Properties()
                    .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))
                    .rarity(Rarity.RARE)));

    /** Ближний бой: урон/скорость как у светового меча SilverTier. */
    private static Item melee(String name) {
        return register(name, new MeleeWeaponItem(SilverTier.INSTANCE, new Item.Properties()
                .attributes(SwordItem.createAttributes(SilverTier.INSTANCE, 3, -2.4F))));
    }

    /** Ближний бой с характеристиками железного меча. */
    private static Item ironMelee(String name) {
        return register(name, new MeleeWeaponItem(Tiers.IRON, new Item.Properties()
                .attributes(SwordItem.createAttributes(Tiers.IRON, 3, -2.4F))));
    }

    private static Item register(String name, Item item) {
        return Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), item);
    }

    private ModItems() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию — предметы зарегистрируются.
    }
}
