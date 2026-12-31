package com.fabian.kingsavatar.item;

import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.util.GeckoLibUtil;
import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.CustomModelData;
import net.minecraft.world.item.component.ItemAttributeModifiers;
import net.minecraft.world.level.Level;

import java.util.List;

/**
 * «Myriad Manifestation Umbrella» (Lord Grim) — одно оружие с 14 формами (включая закрытый зонт).
 * Текущая форма хранится в custom_model_data (0 / отсутствует = закрытый зонт, 1..13 = формы),
 * благодаря чему иконка предмета переключается моделью.
 * В форме {@link UmbrellaForm#GATLING_GUN} ближний бой отключён и работает стрельба (как из лука, 4 тика).
 * В форме {@link UmbrellaForm#MAGIC_STAFF} ближний бой также отключён (магическая форма). Каст заклинаний
 * идёт из экипированной книги Spell Engine и не зависит от формы зонта (см. SpellContainerSourceMixin).
 */
public class MyriadManifestationUmbrellaItem extends SwordItem implements GeoAnimatable {
    private final AnimatableInstanceCache geoCache = GeckoLibUtil.createInstanceCache(this);

    /** Индекс режима закрытого зонта (стартовое состояние, как в креативном инвентаре). */
    public static final int CLOSED_FORM = UmbrellaForm.CLOSED.ordinal();
    private static final int GUN_FORM = UmbrellaForm.GATLING_GUN.ordinal();
    private static final int MAGIC_STAFF_FORM = UmbrellaForm.MAGIC_STAFF.ordinal();

    public MyriadManifestationUmbrellaItem(Tier tier, Properties properties) {
        super(tier, properties);
    }

    /** Индекс текущей формы (0 = закрытый зонт, 1..13 = формы оружия). */
    public static int getForm(ItemStack stack) {
        CustomModelData data = stack.get(DataComponents.CUSTOM_MODEL_DATA);
        if (data == null || data.value() <= 0) {
            return CLOSED_FORM;
        }
        return Math.floorMod(data.value(), UmbrellaForm.count());
    }

    public static void setForm(ItemStack stack, int form) {
        int normalized = Math.floorMod(form, UmbrellaForm.count());
        if (normalized == CLOSED_FORM) {
            stack.remove(DataComponents.CUSTOM_MODEL_DATA);
        } else {
            stack.set(DataComponents.CUSTOM_MODEL_DATA, new CustomModelData(normalized));
        }
        if (stack.getItem() instanceof MyriadManifestationUmbrellaItem umbrella) {
            umbrella.syncFormComponents(stack, normalized);
        }
    }

    /** Возвращает true, если зонт сейчас находится в стрелковой форме Gatling Gun. */
    public static boolean isGunForm(ItemStack stack) {
        return getForm(stack) == GUN_FORM;
    }

    /** Возвращает true, если зонт сейчас находится в магической форме Magic Staff. */
    public static boolean isMagicStaffForm(ItemStack stack) {
        return getForm(stack) == MAGIC_STAFF_FORM;
    }

    /**
     * Синхронизирует атрибуты ближнего боя: они отключены в стрелковой форме Gatling Gun
     * и в магической форме Magic Staff. SpellContainer больше не выдаётся — каст заклинаний
     * обеспечивается экипированной книгой независимо от формы зонта.
     */
    private void syncFormComponents(ItemStack stack, int form) {
        boolean noMelee = form == GUN_FORM || form == MAGIC_STAFF_FORM;
        ItemAttributeModifiers current = stack.get(DataComponents.ATTRIBUTE_MODIFIERS);
        if (noMelee) {
            if (current != ItemAttributeModifiers.EMPTY) {
                stack.set(DataComponents.ATTRIBUTE_MODIFIERS, ItemAttributeModifiers.EMPTY);
            }
        } else if (current != null) {
            stack.remove(DataComponents.ATTRIBUTE_MODIFIERS);
        }
    }

    @Override
    public void inventoryTick(ItemStack stack, Level level, Entity entity, int slotId, boolean isSelected) {
        super.inventoryTick(stack, level, entity, slotId, isSelected);
        syncFormComponents(stack, getForm(stack));
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (isGunForm(stack)) {
            // Спуск/ADS/перезарядка формы Gatling Gun обрабатываются общей логикой TACZ-стиля.
            return InteractionResultHolder.pass(stack);
        }
        return super.use(level, player, hand);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        int form = getForm(stack);
        Component formName = Component.translatable(UmbrellaForm.byIndex(form).translationKey());
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.form", formName)
                .withStyle(ChatFormatting.GRAY));
        if (form == GUN_FORM) {
            tooltip.add(Component.translatable("item.kingsavatar.firearm.mag",
                            FirearmHelper.getMag(stack), FirearmType.GATLING_GUN.capacity())
                    .withStyle(ChatFormatting.GRAY));
            tooltip.add(Component.translatable("item.kingsavatar.firearm.ammo",
                            FirearmType.GATLING_GUN.ammoName())
                    .withStyle(ChatFormatting.GRAY));
        } else if (form == MAGIC_STAFF_FORM) {
            tooltip.add(Component.translatable("item.kingsavatar.umbrella.magic_staff_hint")
                    .withStyle(ChatFormatting.AQUA));
        }
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.hint")
                .withStyle(ChatFormatting.DARK_GRAY));
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar registrar) {
        registrar.add(new AnimationController<>(this, "handle", 4, state -> {
            if (com.fabian.kingsavatar.client.UmbrellaClientHandler.formChangePulseActive()) {
                return state.setAndContinue(RawAnimation.begin().thenPlay("cast"));
            }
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
}
