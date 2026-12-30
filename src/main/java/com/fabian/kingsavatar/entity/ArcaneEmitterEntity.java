package com.fabian.kingsavatar.entity;

import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;
import net.spell_engine.entity.SummonedEntity;

/**
 * Призванная сущность «Arcane Emitter» (Мистический излучатель) для заклинания Arcane Barrage.
 * Поведение (выстрелы {@code kingsavatar:arcane_bolt}, время жизни, отсутствие гравитации)
 * задаётся JSON-конфигурацией {@code behaviour} в самом заклинании через Spell Engine.
 */
public class ArcaneEmitterEntity extends GlorySummonedEntity {
    public ArcaneEmitterEntity(EntityType<? extends SummonedEntity> entityType, Level level) {
        super(entityType, level);
        this.noPhysics = true;
    }
}
