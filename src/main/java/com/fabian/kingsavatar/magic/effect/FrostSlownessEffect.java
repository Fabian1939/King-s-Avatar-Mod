package com.fabian.kingsavatar.magic.effect;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.spell_engine.api.effect.CustomStatusEffect;

/**
 * «Frost Slowness» (Замедление) — снижает скорость передвижения цели.
 */
public class FrostSlownessEffect extends CustomStatusEffect {
    private static final ResourceLocation SLOWDOWN_MODIFIER_ID =
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "effect.frost_slowness");

    public FrostSlownessEffect() {
        super(MobEffectCategory.HARMFUL, 0x6BB8E8);
        this.addAttributeModifier(
                Attributes.MOVEMENT_SPEED,
                SLOWDOWN_MODIFIER_ID,
                -0.30D,
                AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    }
}
