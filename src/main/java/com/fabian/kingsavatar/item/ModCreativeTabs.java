package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.block.ModBlocks;
import com.fabian.kingsavatar.magic.KingsAvatarSpellBooks;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.CreativeModeTabs;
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
                    entries.accept(ModItems.HOOD_OF_SINS);
                    entries.accept(ModItems.ENDLESS_SORROWS);
                    entries.accept(ModItems.SOULFUL_SHORT_BOOTS);
                    entries.accept(ModItems.GHOST_SPIRIT_ARMOR);
                    entries.accept(ModItems.FOLDING_CLOUD_BOOTS);
                    entries.accept(ModItems.CONTINUOUS_THUNDER);
                    entries.accept(ModItems.DUST_DAWN);
                    entries.accept(ModItems.SHATTERED_DIVINITY);
                    entries.accept(ModItems.HURRICANE_RING);
                    entries.accept(ModItems.SILVER_OF_LIFE);
                    entries.accept(ModItems.WALL_OF_SIGH);
                    entries.accept(ModItems.WHITE_LIGHTSABER);
                    entries.accept(ModItems.ICE_RAIN);
                    entries.accept(ModItems.AQUA_LIGHTNING);
                    entries.accept(ModItems.LINGERING_ICE);
                    entries.accept(ModItems.CHASING_SPIRITS);
                    entries.accept(ModItems.RUSHING_THUNDER_SWORD);
                    entries.accept(ModItems.BURIAL_BLOSSOMS);
                    entries.accept(ModItems.FLAME_SHADOW);
                    entries.accept(ModItems.DANCING_FIRE_FLOWING_FLAME);
                    entries.accept(ModItems.EVIL_ANNIHILATION);
                    entries.accept(ModItems.MIRRORED_MOON);
                    entries.accept(ModItems.FLAME_FISTS);
                    entries.accept(ModItems.SIXTEEN_LEAVES);
                    entries.accept(ModItems.SIXTEEN_NIGHTS);
                    entries.accept(ModItems.SNOW_STRIPE);
                    entries.accept(ModItems.FOUR_HEAVENLY_WHEELS);
                    entries.accept(ModItems.GHOST_KILLER_SEAL);
                    entries.accept(ModItems.HEAVENLY_CRIMSON_LOTUS);
                    entries.accept(ModItems.DIVINE_CHAIN);
                    entries.accept(ModItems.DEATH_SAVVY);
                    entries.accept(ModItems.SILENT_ROAR);
                    entries.accept(ModItems.FLYING_DROPS_TONFA);
                    entries.accept(ModItems.NIGHT_BEYOND_BORDERS);
                    entries.accept(ModItems.BLOOD_VANISHING_SOUL);
                    entries.accept(ModItems.DANCING_SHADOWS);
                    entries.accept(ModItems.CURSE_OF_DESTRUCTION);
                    entries.accept(ModItems.DEATHS_HAND);
                    entries.accept(ModItems.DEATHS_HAND_WINDWARD);
                    entries.accept(ModItems.DRIFTING);
                    entries.accept(ModItems.FLASHING_SHADOW);
                    entries.accept(ModItems.DEVOURING_SUN);
                    entries.accept(ModItems.BRIGHT_BLOSSOMS_PISTOL);
                    entries.accept(ModItems.HUNTING_SEEKER);
                    entries.accept(ModItems.RAVAGING_WIND);
                    entries.accept(ModItems.BLUE_RIVER_STAFF);
                    entries.accept(ModItems.SHATTERED_FROST);
                    entries.accept(ModItems.WILDFIRE);
                    entries.accept(ModItems.PISTOL_AMMO);
                    entries.accept(ModItems.RIFLE_AMMO);
                    entries.accept(ModItems.GATLING_AMMO);
                    entries.accept(ModItems.HAND_CANNON_AMMO);
                    entries.accept(ModItems.MORNING_DEW);
                    entries.accept(ModItems.STARDUST_EXTERMINATION);
                    entries.accept(ModItems.CROSS);
                    entries.accept(ModItems.MYRIAD_MANIFESTATION_UMBRELLA);
                    entries.accept(ModBlocks.MECHANICS_TABLE_ITEM);
                    // Все 25 книг заклинаний Glory (24 класса + 1 бесклассовая).
                    KingsAvatarSpellBooks.addCreativeBooks(entries);
                });

        // Дублируем Стол механика в ванильную вкладку «Functional Blocks».
        ItemGroupEvents.modifyEntriesEvent(CreativeModeTabs.FUNCTIONAL_BLOCKS)
                .register(entries -> entries.accept(ModBlocks.MECHANICS_TABLE_ITEM));
    }

    private ModCreativeTabs() {}
}
