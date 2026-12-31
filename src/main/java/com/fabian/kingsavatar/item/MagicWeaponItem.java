package com.fabian.kingsavatar.item;

import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.util.GeckoLibUtil;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;

import java.util.List;

/**
 * Магическое оружие Glory (трость, жезл, крест, метла, посох).
 *
 * <p>Не имеет характеристик ближнего боя (урон/скорость атаки как у меча убраны):
 * заклинания применяются из экипированной книги Spell Engine независимо от того,
 * что находится в руке (см. {@code SpellContainerSourceMixin}). В будущем сюда можно
 * добавить магические бонусы (spell power и т.п.) — пока их нет.</p>
 */
public class MagicWeaponItem extends Item implements GeoAnimatable {
    private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);

    public MagicWeaponItem(Properties properties) {
        super(properties);
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar registrar) {
        registrar.add(new AnimationController<>(this, "handle", 4, state -> {
            if (com.fabian.kingsavatar.client.anim.GloryClientAnimHandler.swingPulseActive()) {
                return state.setAndContinue(RawAnimation.begin().thenPlay("attack"));
            }
            return state.setAndContinue(RawAnimation.begin().thenLoop("idle"));
        }));
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return geoCache;
    }

    @Override
    public double getTick(Object object) {
        net.minecraft.client.Minecraft client = net.minecraft.client.Minecraft.getInstance();
        return client.level != null ? client.level.getGameTime() : 0;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.kingsavatar.magic_weapon.hint")
                .withStyle(ChatFormatting.GRAY));
        super.appendHoverText(stack, context, tooltip, flag);
    }
}
