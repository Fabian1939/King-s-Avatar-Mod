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
 * «Myriad Manifestation Umbrella» (Lord Grim) — одно оружие с 13 формами.
 * Текущая форма хранится в custom_model_data (0 = закрытый зонт, 1..13 = формы),
 * благодаря чему иконка предмета переключается моделью.
 */
public class MyriadManifestationUmbrellaItem extends SwordItem {
    /** Закрытый зонт — не входит в цикл, но является стартовым состоянием. */
    public static final int CLOSED_FORM = -1;

    public MyriadManifestationUmbrellaItem(Tier tier, Properties properties) {
        super(tier, properties);
    }

    /** Индекс текущей формы или CLOSED_FORM. */
    public static int getForm(ItemStack stack) {
        CustomModelData data = stack.get(DataComponents.CUSTOM_MODEL_DATA);
        return data == null ? CLOSED_FORM : data.value() - 1;
    }

    public static void setForm(ItemStack stack, int form) {
        stack.set(DataComponents.CUSTOM_MODEL_DATA, new CustomModelData(form + 1));
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        int form = getForm(stack);
        Component formName = form == CLOSED_FORM
                ? Component.translatable("form.kingsavatar.umbrella.closed")
                : Component.translatable(UmbrellaForm.byIndex(form).translationKey());
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.form", formName)
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.myriad_manifestation_umbrella.hint")
                .withStyle(ChatFormatting.DARK_GRAY));
    }
}
