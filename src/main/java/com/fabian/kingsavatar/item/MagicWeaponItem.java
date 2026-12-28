package com.fabian.kingsavatar.item;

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
public class MagicWeaponItem extends Item {
    public MagicWeaponItem(Properties properties) {
        super(properties);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.kingsavatar.magic_weapon.hint")
                .withStyle(ChatFormatting.GRAY));
        super.appendHoverText(stack, context, tooltip, flag);
    }
}
