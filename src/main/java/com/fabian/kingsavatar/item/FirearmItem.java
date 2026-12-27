package com.fabian.kingsavatar.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.ProjectileWeaponItem;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.UseAnim;
import net.minecraft.world.level.Level;

import java.util.List;
import java.util.function.Predicate;

/**
 * Огнестрельное оружие (Rifle, Hand Cannon, Automatic Pistol, Left/Right Revolver).
 * Не поддерживает ближний бой; стрельба реализована по аналогии с луком Minecraft,
 * со скоростью зарядки и типом патронов, заданными через {@link FirearmType}.
 */
public class FirearmItem extends ProjectileWeaponItem {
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
        return FirearmHelper.use(player.getItemInHand(hand), level, player, hand, type);
    }

    @Override
    public void onUseTick(Level level, LivingEntity entity, ItemStack stack, int remainingUseTicks) {
        FirearmHelper.onUseTick(level, entity, stack, remainingUseTicks, type);
    }

    @Override
    public void releaseUsing(ItemStack stack, Level level, LivingEntity entity, int timeLeft) {
        FirearmHelper.releaseUsing(stack, level, entity, timeLeft, type);
    }

    @Override
    public int getUseDuration(ItemStack stack, LivingEntity entity) {
        return FirearmHelper.MAX_USE_DURATION;
    }

    @Override
    public UseAnim getUseAnimation(ItemStack stack) {
        return UseAnim.BOW;
    }

    @Override
    public boolean hurtEnemy(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        // Ближний бой отключён для огнестрельного оружия.
        return false;
    }

    @Override
    protected void shootProjectile(LivingEntity shooter, Projectile projectile, int index,
                                   float power, float uncertainty, float angle, LivingEntity target) {
        projectile.shootFromRotation(shooter, shooter.getXRot(), shooter.getYRot() + angle,
                0.0F, power, uncertainty);
    }

    @Override
    public Predicate<ItemStack> getAllSupportedProjectiles() {
        return stack -> stack.is(type.ammoItem());
    }

    @Override
    public int getDefaultProjectileRange() {
        return 15;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.kingsavatar.firearm.ammo", type.ammoName())
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.kingsavatar.firearm.charge_time",
                        String.format("%.1f", type.chargeTicks() / 20.0F))
                .withStyle(ChatFormatting.DARK_GRAY));
    }
}
