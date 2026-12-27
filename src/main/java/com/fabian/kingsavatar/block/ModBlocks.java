package com.fabian.kingsavatar.block;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;

public final class ModBlocks {
    /** Стол механика — настройка форм зонта. */
    public static final Block MECHANICS_TABLE = registerBlock("mechanics_table",
            new MechanicsTableBlock(BlockBehaviour.Properties.of()
                    .mapColor(MapColor.WOOD)
                    .strength(2.5F)
                    .sound(SoundType.WOOD)));

    public static final Item MECHANICS_TABLE_ITEM = registerBlockItem("mechanics_table", MECHANICS_TABLE);

    private static Block registerBlock(String name, Block block) {
        return Registry.register(BuiltInRegistries.BLOCK,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), block);
    }

    private static Item registerBlockItem(String name, Block block) {
        return Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name),
                new BlockItem(block, new Item.Properties()));
    }

    private ModBlocks() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию.
    }
}
