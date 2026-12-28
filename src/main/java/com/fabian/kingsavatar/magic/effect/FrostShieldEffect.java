package com.fabian.kingsavatar.magic.effect;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.spell_engine.api.effect.CustomStatusEffect;

/**
 * «Frost Shield» (Морозный щит) — поглощает входящие атаки во время действия эффекта
 * (ёмкость щита рассчитывается и отслеживается в {@link ModEffects}), но замедляет передвижение на 35%.
 */
public class FrostShieldEffect extends CustomStatusEffect {
    private static final ResourceLocation SLOWDOWN_MODIFIER_ID =
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "effect.frost_shield_slowdown");

    public FrostShieldEffect() {
        super(MobEffectCategory.BENEFICIAL, 0x73C2FB);
        this.addAttributeModifier(
                Attributes.MOVEMENT_SPEED,
                SLOWDOWN_MODIFIER_ID,
                -0.35D,
                AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    }
}
