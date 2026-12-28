package com.fabian.kingsavatar.magic.effect;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.spell_engine.api.effect.CustomStatusEffect;
import net.spell_power.api.SpellPowerMechanics;

/**
 * «Evocation» (Воззвание) — повышает шанс критического удара и скорость заклинаний,
 * но увеличивает получаемый урон (+20%, обрабатывается в {@link ModEffects}).
 */
public class ArcaneEvocationEffect extends CustomStatusEffect {
    private static final ResourceLocation CRIT_MODIFIER_ID =
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "effect.arcane_evocation_crit");
    private static final ResourceLocation HASTE_MODIFIER_ID =
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "effect.arcane_evocation_haste");

    public ArcaneEvocationEffect() {
        super(MobEffectCategory.NEUTRAL, 0xA64DFF);
        this.addAttributeModifier(
                SpellPowerMechanics.CRITICAL_CHANCE.attributeEntry,
                CRIT_MODIFIER_ID,
                0.10D,
                AttributeModifier.Operation.ADD_VALUE);
        this.addAttributeModifier(
                SpellPowerMechanics.HASTE.attributeEntry,
                HASTE_MODIFIER_ID,
                0.20D,
                AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
    }
}
