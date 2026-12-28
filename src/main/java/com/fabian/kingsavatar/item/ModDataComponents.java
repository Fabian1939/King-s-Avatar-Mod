package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.mojang.serialization.Codec;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponentType;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.resources.ResourceLocation;

/**
 * Компоненты данных огнестрельного оружия (магазин и режим огня), аналог NBT пушек TAC/TACZ.
 */
public final class ModDataComponents {
    /** Патронов в магазине текущего ствола. */
    public static final DataComponentType<Integer> MAG_AMMO = register("mag_ammo",
            DataComponentType.<Integer>builder()
                    .persistent(Codec.INT)
                    .networkSynchronized(ByteBufCodecs.VAR_INT)
                    .build());

    /** Текущий режим огня (semi / auto / burst). */
    public static final DataComponentType<String> FIRE_MODE = register("fire_mode",
            DataComponentType.<String>builder()
                    .persistent(Codec.STRING)
                    .networkSynchronized(ByteBufCodecs.STRING_UTF8)
                    .build());

    private static <T> DataComponentType<T> register(String name, DataComponentType<T> type) {
        return Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name), type);
    }

    public static void init() {
        // Статическая инициализация регистрирует компоненты.
    }

    private ModDataComponents() {}
}
