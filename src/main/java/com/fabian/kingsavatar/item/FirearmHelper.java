package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.entity.BulletEntity;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.stats.Stats;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;

/**
 * Общая логика стрельбы (по аналогии с луком Minecraft) для огнестрельного оружия
 * и формы Gatling Gun зонта Lord Grim.
 */
public final class FirearmHelper {
    public static final int MAX_USE_DURATION = 72000;

    /** Проверяет, является ли предмет в стеке огнестрельным (включая зонт в форме Gatling Gun). */
    public static boolean isFirearm(ItemStack stack) {
        if (stack.isEmpty()) {
            return false;
        }
        if (stack.getItem() instanceof FirearmItem) {
            return true;
        }
        return stack.getItem() instanceof MyriadManifestationUmbrellaItem
                && MyriadManifestationUmbrellaItem.isGunForm(stack);
    }

    /** Проверяет, держит ли игрок огнестрельное оружие в основной руке (для блокировки ближнего боя). */
    public static boolean isFirearmInMainHand(Player player) {
        return player != null && isFirearm(player.getMainHandItem());
    }

    /** Поиск нужного патрона: сначала во второй руке, затем в инвентаре игрока. */
    public static ItemStack findAmmo(Player player, Item ammoItem) {
        ItemStack offhand = player.getOffhandItem();
        if (offhand.is(ammoItem)) {
            return offhand;
        }
        for (int i = 0; i < player.getInventory().getContainerSize(); i++) {
            ItemStack slot = player.getInventory().getItem(i);
            if (slot.is(ammoItem)) {
                return slot;
            }
        }
        return ItemStack.EMPTY;
    }

    /** Начало зарядки выстрела (ПКМ), если есть нужный патрон или включён креатив. */
    public static InteractionResultHolder<ItemStack> use(
            ItemStack stack, Level level, Player player, InteractionHand hand, FirearmType type) {
        boolean hasAmmo = !findAmmo(player, type.ammoItem()).isEmpty();
        if (player.hasInfiniteMaterials() || hasAmmo) {
            player.startUsingItem(hand);
            return InteractionResultHolder.consume(stack);
        }
        return InteractionResultHolder.fail(stack);
    }

    /**
     * Расчёт силы выстрела (0..1) по времени удержания ПКМ в тиках,
     * аналогично BowItem.getPowerForTime, но с настраиваемым временем полной зарядки.
     */
    public static float getPowerForTime(int chargeTicks, int maxChargeTicks) {
        float f = (float) chargeTicks / (float) maxChargeTicks;
        f = (f * f + f * f * f) / 2.0F;
        return f >= 1.0F ? 1.0F : f;
    }

    /** Однократный звук готовности при достижении полной зарядки. */
    public static void onUseTick(Level level, LivingEntity entity, ItemStack stack,
                                 int remainingUseTicks, FirearmType type) {
        int elapsed = stack.getUseDuration(entity) - remainingUseTicks;
        if (elapsed == type.chargeTicks() && !level.isClientSide) {
            level.playSound(
                    null,
                    entity.getX(), entity.getY(), entity.getZ(),
                    SoundEvents.CROSSBOW_LOADING_END.value(),
                    SoundSource.PLAYERS,
                    0.45F,
                    1.0F / (level.getRandom().nextFloat() * 0.25F + 0.9F)
            );
        }
    }

    /** Выстрел при отпускании ПКМ. */
    public static void releaseUsing(ItemStack stack, Level level, LivingEntity entity,
                                    int timeLeft, FirearmType type) {
        if (!(entity instanceof Player player)) {
            return;
        }
        Item ammoItem = type.ammoItem();
        ItemStack ammo = findAmmo(player, ammoItem);
        if (ammo.isEmpty() && !player.hasInfiniteMaterials()) {
            return;
        }

        int chargeTicks = stack.getUseDuration(entity) - timeLeft;
        float power = getPowerForTime(chargeTicks, type.chargeTicks());
        if (power < 0.1F) {
            return;
        }

        if (!level.isClientSide && level instanceof ServerLevel serverLevel) {
            boolean creative = player.hasInfiniteMaterials();
            ItemStack bulletVisual = ammo.isEmpty() ? new ItemStack(ammoItem) : ammo.copyWithCount(1);
            BulletEntity bullet = new BulletEntity(serverLevel, player, bulletVisual, stack);
            bullet.setBaseDamage(type.baseDamage());
            bullet.setCritArrow(power >= 1.0F);
            bullet.shootFromRotation(
                    player,
                    player.getXRot(),
                    player.getYRot(),
                    0.0F,
                    type.velocity() * power,
                    type.inaccuracy()
            );
            serverLevel.addFreshEntity(bullet);

            if (!creative) {
                ammo.consume(1, player);
                EquipmentSlot slot = player.getUsedItemHand() == InteractionHand.MAIN_HAND
                        ? EquipmentSlot.MAINHAND
                        : EquipmentSlot.OFFHAND;
                stack.hurtAndBreak(1, player, slot);
            }
        }

        float pitch = type.shootPitch() / (level.getRandom().nextFloat() * 0.25F + 0.9F);
        level.playSound(
                null,
                player.getX(), player.getY(), player.getZ(),
                SoundEvents.FIREWORK_ROCKET_BLAST,
                SoundSource.PLAYERS,
                0.65F,
                pitch
        );
        player.awardStat(Stats.ITEM_USED.get(stack.getItem()));
    }

    private FirearmHelper() {}
}
