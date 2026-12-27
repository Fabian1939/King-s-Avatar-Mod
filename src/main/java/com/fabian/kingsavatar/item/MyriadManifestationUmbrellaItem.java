package com.fabian.kingsavatar.item;

import net.minecraft.ChatFormatting;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.component.CustomModelData;

import java.util.List;

/**
 * «Myriad Manifestation Umbrella» (Lord Grim) — одно оружие с 14 формами (включая закрытый зонт).
 * Текущая форма хранится в custom_model_data (0 / отсутствует = закрытый зонт, 1..13 = формы),
 * благодаря чему иконка предмета переключается моделью.
 */
public class MyriadManifestationUmbrellaItem extends SwordItem {
    /** Индекс режима закрытого зонта (стартовое состояние, как в креативном инвентаре). */
    public static final int CLOSED_FORM = UmbrellaForm.CLOSED.ordinal();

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
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        int form = getForm(stack);
        Component formName = Component.translatable(UmbrellaForm.byIndex(form).translationKey());
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.form", formName)
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.hint")
                .withStyle(ChatFormatting.DARK_GRAY));
    }
}
