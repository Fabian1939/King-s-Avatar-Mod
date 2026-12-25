package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;

public final class ModItems {
    // Карта аккаунта Glory — первый тестовый предмет.
    // Новые предметы добавляйте по образцу этой строки.
    public static final Item ACCOUNT_CARD = register("account_card",
            new Item(new Item.Properties().stacksTo(16)));

    private static Item register(String name, Item item) {
        return Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), item);
    }

    private ModItems() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию — предметы зарегистрируются.
    }
}
