package com.fabian.kingsavatar.entity;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;

/** Регистрация сущностей мода (снаряды огнестрельного оружия). */
public final class ModEntities {
    public static final EntityType<BulletEntity> BULLET = Registry.register(
            BuiltInRegistries.ENTITY_TYPE,
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "bullet"),
            EntityType.Builder.<BulletEntity>of(BulletEntity::new, MobCategory.MISC)
                    .sized(0.25F, 0.25F)
                    .clientTrackingRange(8)
                    .updateInterval(10)
                    .build("bullet"));

    private ModEntities() {}

    public static void init() {
        // Обращение к классу запустит статическую инициализацию — сущности зарегистрируются.
    }
}
