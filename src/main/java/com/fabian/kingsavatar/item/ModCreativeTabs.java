package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;

public final class ModCreativeTabs {
    public static final ResourceKey<CreativeModeTab> MAIN_TAB_KEY = ResourceKey.create(
            Registries.CREATIVE_MODE_TAB,
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "main"));

    public static final CreativeModeTab MAIN_TAB = Registry.register(
            BuiltInRegistries.CREATIVE_MODE_TAB,
            MAIN_TAB_KEY,
            FabricItemGroup.builder()
                    .title(Component.translatable("itemGroup.kingsavatar.main"))
                    .icon(() -> new ItemStack(ModItems.ACCOUNT_CARD))
                    .build());

    public static void init() {
        // Здесь добавляйте все будущие предметы мода.
        ItemGroupEvents.modifyEntriesEvent(MAIN_TAB_KEY)
                .register(entries -> {
                    entries.accept(ModItems.ACCOUNT_CARD);
                    entries.accept(ModItems.WINDWARD_FORMATION_HELMET);
                    entries.accept(ModItems.WINDWARD_FORMATION_CHESTPLATE);
                    entries.accept(ModItems.WINDWARD_FORMATION_LEGGINGS);
                    entries.accept(ModItems.WINDWARD_FORMATION_BOOTS);
                });
    }

    private ModCreativeTabs() {}
}
