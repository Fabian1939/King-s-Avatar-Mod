package com.fabian.kingsavatar.item;

import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.UseAnim;
import net.minecraft.world.item.component.CustomModelData;
import net.minecraft.world.item.component.ItemAttributeModifiers;
import net.minecraft.world.level.Level;
import net.spell_engine.api.spell.SpellDataComponents;
import net.spell_engine.api.spell.container.SpellContainers;

import java.util.List;

/**
 * «Myriad Manifestation Umbrella» (Lord Grim) — одно оружие с 14 формами (включая закрытый зонт).
 * Текущая форма хранится в custom_model_data (0 / отсутствует = закрытый зонт, 1..13 = формы),
 * благодаря чему иконка предмета переключается моделью.
 * В форме {@link UmbrellaForm#GATLING_GUN} ближний бой отключён и работает стрельба (как из лука, 4 тика).
 * В форме {@link UmbrellaForm#MAGIC_STAFF} активируется магический контейнер Spell Engine (каст из экипированной книги).
 */
public class MyriadManifestationUmbrellaItem extends SwordItem {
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

    /** Синхронизирует атрибуты ближнего боя (отключены в Gatling Gun) и SpellContainer (активен в Magic Staff). */
    private void syncFormComponents(ItemStack stack, int form) {
        boolean gunMode = form == GUN_FORM;
        ItemAttributeModifiers current = stack.get(DataComponents.ATTRIBUTE_MODIFIERS);
        if (gunMode) {
            if (current != ItemAttributeModifiers.EMPTY) {
                stack.set(DataComponents.ATTRIBUTE_MODIFIERS, ItemAttributeModifiers.EMPTY);
            }
        } else if (current != null) {
            stack.remove(DataComponents.ATTRIBUTE_MODIFIERS);
        }

        boolean magicStaffMode = form == MAGIC_STAFF_FORM;
        if (magicStaffMode) {
            if (stack.get(SpellDataComponents.SPELL_CONTAINER) == null) {
                stack.set(SpellDataComponents.SPELL_CONTAINER, SpellContainers.forMagicWeapon());
            }
        } else if (stack.get(SpellDataComponents.SPELL_CONTAINER) != null) {
            stack.remove(SpellDataComponents.SPELL_CONTAINER);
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
            return FirearmHelper.use(stack, level, player, hand, FirearmType.GATLING_GUN);
        }
        return super.use(level, player, hand);
    }

    @Override
    public void onUseTick(Level level, LivingEntity entity, ItemStack stack, int remainingUseTicks) {
        if (isGunForm(stack)) {
            FirearmHelper.onUseTick(level, entity, stack, remainingUseTicks, FirearmType.GATLING_GUN);
        }
    }

    @Override
    public void releaseUsing(ItemStack stack, Level level, LivingEntity entity, int timeLeft) {
        if (isGunForm(stack)) {
            FirearmHelper.releaseUsing(stack, level, entity, timeLeft, FirearmType.GATLING_GUN);
        }
    }

    @Override
    public int getUseDuration(ItemStack stack, LivingEntity entity) {
        return isGunForm(stack) ? FirearmHelper.MAX_USE_DURATION : super.getUseDuration(stack, entity);
    }

    @Override
    public UseAnim getUseAnimation(ItemStack stack) {
        return isGunForm(stack) ? UseAnim.BOW : super.getUseAnimation(stack);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        int form = getForm(stack);
        Component formName = Component.translatable(UmbrellaForm.byIndex(form).translationKey());
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.form", formName)
                .withStyle(ChatFormatting.GRAY));
        if (form == GUN_FORM) {
            tooltip.add(Component.translatable("item.kingsavatar.firearm.ammo",
                            FirearmType.GATLING_GUN.ammoName())
                    .withStyle(ChatFormatting.GRAY));
            tooltip.add(Component.translatable("item.kingsavatar.firearm.charge_time",
                            String.format("%.1f", FirearmType.GATLING_GUN.chargeTicks() / 20.0F))
                    .withStyle(ChatFormatting.DARK_GRAY));
        } else if (form == MAGIC_STAFF_FORM) {
            tooltip.add(Component.translatable("item.kingsavatar.umbrella.magic_staff_hint")
                    .withStyle(ChatFormatting.AQUA));
        }
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.hint")
                .withStyle(ChatFormatting.DARK_GRAY));
    }
}
