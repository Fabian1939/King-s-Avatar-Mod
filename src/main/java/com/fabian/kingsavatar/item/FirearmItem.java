package com.fabian.kingsavatar.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/**
 * Огнестрельное оружие (Rifle, Hand Cannon, Automatic Pistol, Left/Right Revolver).
 * Стрельба в стиле TAC/TACZ: ЛКМ — спуск, ПКМ — прицеливание, R — перезарядка,
 * B — режим огня. Ближний бой и добыча блоков стволом отключены.
 */
public class FirearmItem extends Item {
    public static final int DEFAULT_DURABILITY = 250;

    private final FirearmType type;

    public FirearmItem(FirearmType type, Properties properties) {
        super(properties);
        this.type = type;
    }

    public FirearmType getType() {
        return type;
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        // Прицеливание (ADS) обрабатывается на клиенте по удержанию ПКМ; зарядки нет.
        return InteractionResultHolder.pass(player.getItemInHand(hand));
    }

    @Override
    public boolean hurtEnemy(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        // Ближний бой отключён для огнестрельного оружия.
        return false;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.kingsavatar.firearm.mag",
                        FirearmHelper.getMag(stack), type.capacity())
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.firearm.mode",
                        FirearmHelper.getMode(stack, type).displayName())
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.firearm.ammo", type.ammoName())
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.firearm.damage",
                        String.format("%.1f", type.stats().baseDamage()))
                .withStyle(ChatFormatting.DARK_GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.firearm.rpm", type.stats().rpm())
                .withStyle(ChatFormatting.DARK_GRAY));
    }
}
