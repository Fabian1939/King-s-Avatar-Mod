package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.entity.BulletEntity;
import com.fabian.kingsavatar.network.ModNetworking;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * Общая серверная логика стрельбы в стиле TAC / TACZ для огнестрельного оружия
 * и формы Gatling Gun зонта Lord Grim.
 *
 * <p>ЛКМ — спуск (semi: один выстрел, auto: очередь пока удерживается, burst: фиксированная
 * очередь), ПКМ — прицеливание (ADS), R — перезарядка (тактическая/пустая), B — режим огня.
 * Патроны хранятся в магазине ствола (компонент), резерв берётся из инвентаря.</p>
 */
public final class FirearmHelper {
    private static final ResourceLocation ADS_SLOW_ID =
            ResourceLocation.fromNamespaceAndPath("kingsavatar", "ads_slow");
    private static final Map<UUID, GunState> STATES = new HashMap<>();
    private static final java.util.Set<ServerPlayer> ONLINE = java.util.concurrent.ConcurrentHashMap.newKeySet();

    /** Игроки онлайн, чьё состояние стрельбы тикается сервером. */
    public static void track(ServerPlayer player) {
        ONLINE.add(player);
    }

    public static Iterable<ServerPlayer> online() {
        return ONLINE;
    }

    /** Состояние обращения со стволом конкретного игрока (сервер). */
    public static final class GunState {
        public boolean triggerHeld;
        public boolean ads;
        public int cooldown;
        public int reloadTicks;
        public int reloadTotal;
        public boolean reloadTactical;
        public boolean fed;
        public int burstLeft;
        public float bloom;
    }

    public record HeldGun(ItemStack stack, FirearmType type) {}

    public static GunState state(Player player) {
        return STATES.computeIfAbsent(player.getUUID(), k -> new GunState());
    }

    /** Ствол в основной руке (огнестрел или зонт в форме Gatling Gun), иначе null. */
    public static HeldGun heldGun(Player player) {
        if (player == null) {
            return null;
        }
        ItemStack stack = player.getMainHandItem();
        if (stack.getItem() instanceof FirearmItem firearm) {
            return new HeldGun(stack, firearm.getType());
        }
        if (stack.getItem() instanceof MyriadManifestationUmbrellaItem
                && MyriadManifestationUmbrellaItem.isGunForm(stack)) {
            return new HeldGun(stack, FirearmType.GATLING_GUN);
        }
        return null;
    }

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

    public static boolean isFirearmInMainHand(Player player) {
        return heldGun(player) != null;
    }

    // ---------- магазин / режим / резерв ----------

    public static int getMag(ItemStack stack) {
        return stack.getOrDefault(ModDataComponents.MAG_AMMO, 0);
    }

    public static void setMag(ItemStack stack, int value) {
        stack.set(ModDataComponents.MAG_AMMO, value);
    }

    /**
     * Немедленно отправляет клиенту изменённый стак ствола (магазин/режим живут в компонентах):
     * иначе HUD увидел бы новый магазин только после посторонней синхронизации инвентаря.
     */
    private static void syncHeld(ServerPlayer player, ItemStack stack) {
        int slot = 36 + player.getInventory().selected;
        player.connection.send(new ClientboundContainerSetSlotPacket(
                player.inventoryMenu.containerId, player.inventoryMenu.incrementStateId(), slot, stack.copy()));
    }

    public static FireMode getMode(ItemStack stack, FirearmType type) {
        FireMode mode = FireMode.byId(stack.getOrDefault(ModDataComponents.FIRE_MODE, type.defaultMode().id()));
        return type.supports(mode) ? mode : type.defaultMode();
    }

    public static void setMode(ItemStack stack, FireMode mode) {
        stack.set(ModDataComponents.FIRE_MODE, mode.id());
    }

    /** Суммарный резерв патронов в инвентаре и второй руке. */
    public static int countReserve(Player player, Item ammoItem) {
        int total = 0;
        if (player.getOffhandItem().is(ammoItem)) {
            total += player.getOffhandItem().getCount();
        }
        for (int i = 0; i < player.getInventory().getContainerSize(); i++) {
            ItemStack slot = player.getInventory().getItem(i);
            if (slot.is(ammoItem)) {
                total += slot.getCount();
            }
        }
        return total;
    }

    private static int consumeReserve(Player player, Item ammoItem, int amount) {
        int taken = 0;
        ItemStack offhand = player.getOffhandItem();
        if (offhand.is(ammoItem) && taken < amount) {
            int n = Math.min(offhand.getCount(), amount - taken);
            offhand.shrink(n);
            taken += n;
        }
        for (int i = 0; i < player.getInventory().getContainerSize() && taken < amount; i++) {
            ItemStack slot = player.getInventory().getItem(i);
            if (slot.is(ammoItem)) {
                int n = Math.min(slot.getCount(), amount - taken);
                slot.shrink(n);
                taken += n;
            }
        }
        return taken;
    }

    // ---------- ввод (вызывается из сетевых пакетов) ----------

    public static void onTriggerStart(ServerPlayer player) {
        HeldGun gun = heldGun(player);
        if (gun == null) {
            return;
        }
        GunState st = state(player);
        st.triggerHeld = true;
        FireMode mode = getMode(gun.stack(), gun.type());
        if (mode == FireMode.BURST) {
            st.burstLeft = mode.burstCount();
        } else if (mode == FireMode.SEMI) {
            tryFire(player, gun, st);
        }
        // AUTO стреляет в tick() пока удерживается спуск.
    }

    public static void onTriggerStop(ServerPlayer player) {
        GunState st = state(player);
        st.triggerHeld = false;
        st.burstLeft = 0;
    }

    public static void setAds(ServerPlayer player, boolean ads) {
        GunState st = state(player);
        if (st.ads == ads) {
            return;
        }
        st.ads = ads;
        AttributeInstance speed = player.getAttribute(Attributes.MOVEMENT_SPEED);
        if (speed != null) {
            if (ads) {
                if (!speed.hasModifier(ADS_SLOW_ID)) {
                    speed.addTransientModifier(new AttributeModifier(ADS_SLOW_ID, -0.35D,
                            AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL));
                }
            } else {
                speed.removeModifier(ADS_SLOW_ID);
            }
        }
    }

    public static void startReload(ServerPlayer player) {
        HeldGun gun = heldGun(player);
        if (gun == null) {
            return;
        }
        GunState st = state(player);
        if (st.reloadTicks > 0) {
            return;
        }
        int mag = getMag(gun.stack());
        if (mag >= gun.type().capacity()) {
            return;
        }
        boolean creative = player.hasInfiniteMaterials();
        if (!creative && countReserve(player, gun.type().ammoItem()) <= 0) {
            return;
        }
        st.reloadTactical = mag > 0;
        st.reloadTotal = st.reloadTactical ? gun.type().stats().reloadTacticalTicks()
                : gun.type().stats().reloadEmptyTicks();
        st.reloadTicks = st.reloadTotal;
        st.fed = false;
        st.burstLeft = 0;
        player.level().playSound(null, player.getX(), player.getY(), player.getZ(),
                SoundEvents.CROSSBOW_LOADING_START, SoundSource.PLAYERS, 0.6F, 1.0F);
    }

    public static void switchMode(ServerPlayer player) {
        HeldGun gun = heldGun(player);
        if (gun == null) {
            return;
        }
        FireMode[] modes = gun.type().modes();
        FireMode current = getMode(gun.stack(), gun.type());
        FireMode next = modes[0];
        for (int i = 0; i < modes.length; i++) {
            if (modes[i] == current) {
                next = modes[(i + 1) % modes.length];
                break;
            }
        }
        setMode(gun.stack(), next);
        syncHeld(player, gun.stack());
        player.displayClientMessage(next.displayName(), true);
    }

    // ---------- серверный тик ----------

    public static void tick(ServerPlayer player) {
        HeldGun gun = heldGun(player);
        GunState st = state(player);
        if (gun == null) {
            st.triggerHeld = false;
            st.burstLeft = 0;
            if (st.ads) {
                setAds(player, false);
            }
            st.bloom = 0;
            return;
        }
        if (st.cooldown > 0) {
            st.cooldown--;
        }
        st.bloom = Math.max(0, st.bloom - gun.type().stats().bloomDecayPerTick());

        if (st.reloadTicks > 0) {
            st.reloadTicks--;
            int elapsed = st.reloadTotal - st.reloadTicks;
            // Патроны попадают в магазин в момент feed (~60% анимации), как в TACZ.
            if (!st.fed && elapsed >= (int) (st.reloadTotal * 0.6F)) {
                st.fed = true;
                feedMagazine(player, gun);
            }
            if (st.reloadTicks <= 0) {
                player.level().playSound(null, player.getX(), player.getY(), player.getZ(),
                        SoundEvents.CROSSBOW_LOADING_END, SoundSource.PLAYERS, 0.6F, 1.0F);
            }
            return;
        }

        boolean wantFire = st.burstLeft > 0 || (st.triggerHeld && getMode(gun.stack(), gun.type()) == FireMode.AUTO);
        if (wantFire && st.cooldown <= 0) {
            tryFire(player, gun, st);
        }
    }

    private static void feedMagazine(ServerPlayer player, HeldGun gun) {
        int mag = getMag(gun.stack());
        int need = gun.type().capacity() - mag;
        if (need <= 0) {
            return;
        }
        if (player.hasInfiniteMaterials()) {
            setMag(gun.stack(), gun.type().capacity());
            syncHeld(player, gun.stack());
            return;
        }
        int taken = consumeReserve(player, gun.type().ammoItem(), need);
        setMag(gun.stack(), mag + taken);
        syncHeld(player, gun.stack());
    }

    /** Разброс в градусах: стойка + движение + ADS + bloom (как stance spread в TACZ). */
    public static float computeSpread(Player player, FirearmType type, GunState st) {
        float spread = type.stats().hipSpread();
        if (player.isShiftKeyDown()) {
            spread *= type.stats().sneakSpreadMult();
        } else {
            Vec3 delta = player.getDeltaMovement();
            boolean moving = player.isSprinting() || (delta.x * delta.x + delta.z * delta.z) > 0.003D;
            if (moving) {
                spread *= type.stats().moveSpreadMult();
            }
        }
        if (st.ads) {
            spread *= type.stats().adsSpreadMult();
        }
        return spread + st.bloom;
    }

    private static void tryFire(ServerPlayer player, HeldGun gun, GunState st) {
        if (st.reloadTicks > 0) {
            return;
        }
        int mag = getMag(gun.stack());
        if (mag <= 0) {
            if (st.burstLeft > 0) {
                st.burstLeft = 0;
            }
            st.cooldown = gun.type().fireDelayTicks();
            player.level().playSound(null, player.getX(), player.getY(), player.getZ(),
                    SoundEvents.DISPENSER_FAIL, SoundSource.PLAYERS, 0.5F, 1.4F);
            return;
        }
        if (st.burstLeft > 0) {
            st.burstLeft--;
        }
        setMag(gun.stack(), mag - 1);
        syncHeld(player, gun.stack());
        st.cooldown = gun.type().fireDelayTicks();
        st.bloom = Math.min(gun.type().stats().bloomMax(), st.bloom + gun.type().stats().bloomPerShot());

        Level level = player.level();
        if (level instanceof ServerLevel serverLevel) {
            float spread = computeSpread(player, gun.type(), st);
            Vec3 origin = player.getEyePosition();
            BulletEntity bullet = new BulletEntity(serverLevel, player,
                    new ItemStack(gun.type().ammoItem()), gun.stack(), gun.type(), origin);
            bullet.shootFromRotation(player, player.getXRot(), player.getYRot(), 0.0F,
                    gun.type().stats().bulletSpeed(), spread);
            serverLevel.addFreshEntity(bullet);

            Vec3 look = player.getLookAngle();
            serverLevel.sendParticles(ParticleTypes.SMOKE,
                    origin.x + look.x, origin.y + look.y * 0.5, origin.z + look.z,
                    4, 0.05, 0.05, 0.05, 0.01);
            serverLevel.sendParticles(ParticleTypes.CRIT,
                    origin.x + look.x, origin.y + look.y * 0.5, origin.z + look.z,
                    2, 0.05, 0.05, 0.05, 0.05);

            if (!player.hasInfiniteMaterials()) {
                EquipmentSlot slot = EquipmentSlot.MAINHAND;
                gun.stack().hurtAndBreak(1, player, slot);
            }
        }

        float pitch = gun.type().stats().shootPitch() / (level.getRandom().nextFloat() * 0.25F + 0.9F);
        level.playSound(null, player.getX(), player.getY(), player.getZ(),
                SoundEvents.FIREWORK_ROCKET_BLAST, SoundSource.PLAYERS, 0.65F, pitch);

        // Отдача: клиент получает кик камеры и сам восстанавливает часть отдачи.
        float yawKick = (level.getRandom().nextFloat() * 2 - 1) * gun.type().stats().recoilYaw();
        ModNetworking.sendRecoil(player, gun.type().stats().recoilPitch(), yawKick);
    }

    /** Сброс состояния при выходе игрока. */
    public static void forget(Player player) {
        STATES.remove(player.getUUID());
        ONLINE.remove(player);
    }

    private FirearmHelper() {}
}
