package com.fabian.kingsavatar.entity;

import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;
import net.spell_engine.entity.SummonedEntity;

/**
 * Призванная сущность «Fire Hydra» (Огненная гидра) для заклинания Fire Hydra.
 * Поведение (автоматический выбор враждебных целей, залпы {@code kingsavatar:fireball}, время жизни)
 * задаётся JSON-конфигурацией {@code behaviour} через Spell Engine.
 */
public class FireHydraEntity extends GlorySummonedEntity {
    public FireHydraEntity(EntityType<? extends SummonedEntity> entityType, Level level) {
        super(entityType, level);
    }
}
