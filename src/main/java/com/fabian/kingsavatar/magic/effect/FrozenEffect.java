package com.fabian.kingsavatar.magic.effect;

import net.minecraft.world.effect.MobEffectCategory;
import net.spell_engine.api.effect.ActionImpairing;
import net.spell_engine.api.effect.CustomStatusEffect;
import net.spell_engine.api.effect.EntityActionsAllowed;
import net.spell_engine.api.effect.RemoveOnHit;

/**
 * «Frozen» (Заморожен) — полностью обездвиживает цель (блокирует движение, прыжки, ИИ мобов и каст),
 * снимается при получении любого урона и повышает уязвимость к магии мороза (+25%, в {@link ModEffects}).
 */
public class FrozenEffect extends CustomStatusEffect implements ActionImpairing, RemoveOnHit {
    private static final EntityActionsAllowed ALLOWED = new EntityActionsAllowed(
            false,
            false,
            new EntityActionsAllowed.PlayersAllowed(true, true, false),
            new EntityActionsAllowed.MobsAllowed(false),
            EntityActionsAllowed.SemanticType.INCAPACITATE);

    private RemoveOnHit.Args removalArgs =
            new RemoveOnHit.Args(RemoveOnHit.Trigger.ANY_HIT, 1, 1.0F);

    public FrozenEffect() {
        super(MobEffectCategory.HARMFUL, 0x5DADE2);
    }

    @Override
    public EntityActionsAllowed actionsAllowed() {
        return ALLOWED;
    }

    @Override
    public void setAllowedEntityActions(EntityActionsAllowed allowed) {
        // Фиксированная конфигурация обездвиживания.
    }

    @Override
    public RemoveOnHit.Args getRemovalOnHit() {
        return removalArgs;
    }

    @Override
    public FrozenEffect setRemovalOnHit(RemoveOnHit.Args args) {
        this.removalArgs = args;
        return this;
    }
}
