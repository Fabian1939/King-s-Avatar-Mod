package com.fabian.kingsavatar.entity;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.spell_engine.api.spell.summon.SummonedEntities;
import net.spell_engine.api.spell.summon.SummonedEntityConfig;

/** Регистрация сущностей мода: снаряды огнестрельного оружия и призванные магические существа Spell Engine. */
public final class ModEntities {
    public static final ResourceLocation BULLET_ID = id("bullet");
    public static final ResourceLocation ARCANE_EMITTER_ID = id("arcane_emitter");
    public static final ResourceLocation FIRE_HYDRA_ID = id("fire_hydra");
    public static final ResourceLocation FROST_ELEMENTAL_ID = id("frost_elemental");

    public static final EntityType<BulletEntity> BULLET = Registry.register(
            BuiltInRegistries.ENTITY_TYPE,
            BULLET_ID,
            EntityType.Builder.<BulletEntity>of(BulletEntity::new, MobCategory.MISC)
                    .sized(0.25F, 0.25F)
                    .clientTrackingRange(8)
                    .updateInterval(10)
                    .build("bullet"));

    public static final EntityType<ArcaneEmitterEntity> ARCANE_EMITTER = Registry.register(
            BuiltInRegistries.ENTITY_TYPE,
            ARCANE_EMITTER_ID,
            EntityType.Builder.<ArcaneEmitterEntity>of(ArcaneEmitterEntity::new, MobCategory.MISC)
                    .sized(0.5F, 0.6F)
                    .fireImmune()
                    .clientTrackingRange(8)
                    .build("arcane_emitter"));

    public static final EntityType<FireHydraEntity> FIRE_HYDRA = Registry.register(
            BuiltInRegistries.ENTITY_TYPE,
            FIRE_HYDRA_ID,
            EntityType.Builder.<FireHydraEntity>of(FireHydraEntity::new, MobCategory.MISC)
                    .sized(0.9F, 1.1F)
                    .fireImmune()
                    .clientTrackingRange(8)
                    .build("fire_hydra"));

    public static final EntityType<FrostElementalEntity> FROST_ELEMENTAL = Registry.register(
            BuiltInRegistries.ENTITY_TYPE,
            FROST_ELEMENTAL_ID,
            EntityType.Builder.<FrostElementalEntity>of(FrostElementalEntity::new, MobCategory.MISC)
                    .sized(0.8F, 1.6F)
                    .clientTrackingRange(8)
                    .build("frost_elemental"));

    private static ResourceLocation id(String name) {
        return ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name);
    }

    private ModEntities() {}

    public static void init() {
        // Регистрация базовых атрибутов призванных существ в Spell Engine (SummonedEntities).
        SummonedEntities.registerAttributes(ARCANE_EMITTER_ID, ARCANE_EMITTER, id -> createSummonAttributes(10.0D, 0.0D, 2.0D, 32.0D));
        SummonedEntities.registerAttributes(FIRE_HYDRA_ID, FIRE_HYDRA, id -> createSummonAttributes(20.0D, 0.0D, 4.0D, 48.0D));
        SummonedEntities.registerAttributes(FROST_ELEMENTAL_ID, FROST_ELEMENTAL, id -> createSummonAttributes(30.0D, 0.25D, 3.0D, 32.0D));
    }

    private static SummonedEntityConfig.Entry createSummonAttributes(
            double maxHealth, double movementSpeed, double attackDamage, double followRange) {
        SummonedEntityConfig.Entry entry = new SummonedEntityConfig.Entry();
        entry.common = new SummonedEntityConfig.CommonAttributes(maxHealth, movementSpeed, attackDamage);
        entry.common.follow_range = followRange;
        return entry;
    }
}
