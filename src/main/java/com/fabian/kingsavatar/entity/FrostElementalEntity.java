package com.fabian.kingsavatar.entity;

import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;
import net.spell_engine.entity.SummonedEntity;

/**
 * Призванная сущность «Frost Elemental» (Морозный элементаль) для заклинания Frost Elemental.
 * Поведение (следование за владельцем, телепортация, каст {@code kingsavatar:frostbolt} и {@code kingsavatar:frost_nova})
 * задаётся JSON-конфигурацией {@code behaviour} через Spell Engine.
 */
public class FrostElementalEntity extends GlorySummonedEntity {
    public FrostElementalEntity(EntityType<? extends SummonedEntity> entityType, Level level) {
        super(entityType, level);
    }
}
