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

    private static Item register(String name, Item item) {
        return Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), item);
    }

    private ModItems() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию — предметы зарегистрируются.
    }
}
