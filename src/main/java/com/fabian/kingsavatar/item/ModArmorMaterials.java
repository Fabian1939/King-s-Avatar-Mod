package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ArmorMaterial;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.crafting.Ingredient;

import java.util.List;
import java.util.Map;

public final class ModArmorMaterials {
    public static final ResourceKey<ArmorMaterial> WINDWARD_FORMATION_KEY = ResourceKey.create(
            Registries.ARMOR_MATERIAL,
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "windward_formation"));

    // Серебряный уровень: защита на уровне алмазной брони,
    // прочность выше железной, но ниже алмазной.
    public static final Holder<ArmorMaterial> WINDWARD_FORMATION = Registry.registerForHolder(
            BuiltInRegistries.ARMOR_MATERIAL,
            WINDWARD_FORMATION_KEY,
            new ArmorMaterial(
                    Map.of(
                            ArmorItem.Type.HELMET, 3,
                            ArmorItem.Type.BOOTS, 3),
                    15,
                    SoundEvents.ARMOR_EQUIP_IRON,
                    () -> Ingredient.of(Items.IRON_INGOT),
                    List.of(new ArmorMaterial.Layer(
                            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "windward_formation"))),
                    2.0F,
                    0.05F));

    public static final ResourceKey<ArmorMaterial> LORD_GRIM_KEY = ResourceKey.create(
            Registries.ARMOR_MATERIAL,
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "lord_grim"));

    // Сет Lord Grim: та же серебряная ступень, тёмно-стальной оттенок текстур.
    public static final Holder<ArmorMaterial> LORD_GRIM = Registry.registerForHolder(
            BuiltInRegistries.ARMOR_MATERIAL,
            LORD_GRIM_KEY,
            new ArmorMaterial(
                    Map.of(
                            ArmorItem.Type.CHESTPLATE, 8,
                            ArmorItem.Type.BOOTS, 3),
                    15,
                    SoundEvents.ARMOR_EQUIP_IRON,
                    () -> Ingredient.of(Items.IRON_INGOT),
                    List.of(new ArmorMaterial.Layer(
                            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "lord_grim"))),
                    2.0F,
                    0.05F));

    private ModArmorMaterials() {}

    public static void init() {
        // Регистрация происходит при обращении к полю WINDWARD_FORMATION.
    }
}
