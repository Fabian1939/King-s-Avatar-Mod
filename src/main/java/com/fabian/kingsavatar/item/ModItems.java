package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.Item;

public final class ModItems {
    // Карта аккаунта Glory — первый тестовый предмет.
    // Новые предметы добавляйте по образцу этой строки.
    public static final Item ACCOUNT_CARD = register("account_card",
            new Item(new Item.Properties().stacksTo(16)));

    // Серебряное снаряжение Windward Formation (названия по Fandom Wiki).
    public static final Item HOOD_OF_SINS = register("hood_of_sins",
            new ArmorItem(ModArmorMaterials.WINDWARD_FORMATION, ArmorItem.Type.HELMET,
                    new Item.Properties().durability(ArmorItem.Type.HELMET.getDurability(25))));

    public static final Item ENDLESS_SORROWS = register("endless_sorrows",
            new ArmorItem(ModArmorMaterials.WINDWARD_FORMATION, ArmorItem.Type.CHESTPLATE,
                    new Item.Properties().durability(ArmorItem.Type.CHESTPLATE.getDurability(25))));

    public static final Item SOULFUL_SHORT_BOOTS = register("soulful_short_boots",
            new ArmorItem(ModArmorMaterials.WINDWARD_FORMATION, ArmorItem.Type.BOOTS,
                    new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(25))));

    private static Item register(String name, Item item) {
        return Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), item);
    }

    private ModItems() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию — предметы зарегистрируются.
    }
}
