package com.fabian.kingsavatar.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;

import java.util.List;

/**
 * Патроны для огнестрельного оружия (пистолетный, винтовочный,
 * пулемётный, для ручной пушки).
 */
public class AmmoItem extends Item {
    private final String weaponHintKey;

    public AmmoItem(Properties properties, String weaponHintKey) {
        super(properties);
        this.weaponHintKey = weaponHintKey;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable(weaponHintKey).withStyle(ChatFormatting.DARK_GRAY));
    }
}
