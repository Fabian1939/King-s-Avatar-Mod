package com.fabian.kingsavatar.magic.effect;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.spell_engine.api.effect.CustomStatusEffect;
import net.spell_power.api.SpellSchools;

/**
 * «Arcane Charge» (Мистический заряд) — повышает урон заклинаний школы Тайной магии (Arcane).
 * Накладывается заклинанием Arcane Blast и усиливает Arcane Beam.
 */
public class ArcaneChargeEffect extends CustomStatusEffect {
    private static final ResourceLocation MODIFIER_ID =
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "effect.arcane_charge");

    public ArcaneChargeEffect() {
        super(MobEffectCategory.BENEFICIAL, 0xC864FF);
        this.addAttributeModifier(
                SpellSchools.ARCANE.getAttributeEntry(),
                MODIFIER_ID,
                0.15D,
                AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
    }
}
