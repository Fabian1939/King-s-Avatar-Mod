package com.fabian.kingsavatar.entity;

import com.fabian.kingsavatar.item.FirearmType;
import com.fabian.kingsavatar.item.ModItems;
import com.fabian.kingsavatar.network.ModNetworking;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.entity.projectile.ItemSupplier;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.EntityHitResult;
import net.minecraft.world.phys.Vec3;

import java.util.HashSet;
import java.util.Set;

/**
 * Пуля огнестрельного оружия в стиле TAC/TACZ: летит с высокой скоростью и небольшой
 * гравитацией, пробивает несколько целей, урон падает с дистанцией (damage_adjust),
 * хедшот умножает урон, часть урона игнорирует броню (armor_ignore).
 */
public class BulletEntity extends AbstractArrow implements ItemSupplier {
    private ItemStack displayAmmo = ItemStack.EMPTY;
    private FirearmType type = FirearmType.AUTOMATIC_PISTOL;
    private Vec3 shootOrigin = Vec3.ZERO;
    private int pierceLeft = 0;
    private final Set<Integer> hitEntities = new HashSet<>();

    public BulletEntity(EntityType<? extends BulletEntity> entityType, Level level) {
        super(entityType, level);
        this.pickup = Pickup.DISALLOWED;
    }

    public BulletEntity(Level level, LivingEntity shooter, ItemStack ammoStack, ItemStack weaponStack,
                        FirearmType type, Vec3 shootOrigin) {
        super(ModEntities.BULLET, shooter, level,
                ammoStack.isEmpty() ? new ItemStack(ModItems.PISTOL_AMMO) : ammoStack, weaponStack);
        this.displayAmmo = (ammoStack.isEmpty() ? new ItemStack(ModItems.PISTOL_AMMO) : ammoStack).copyWithCount(1);
        this.type = type;
        this.shootOrigin = shootOrigin;
        this.pierceLeft = type.stats().pierce();
        this.pickup = Pickup.DISALLOWED;
    }

    public void setBallistics(FirearmType type, Vec3 origin) {
        this.type = type;
        this.shootOrigin = origin;
        this.pierceLeft = type.stats().pierce();
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        super.defineSynchedData(builder);
    }

    @Override
    public ItemStack getItem() {
        return this.displayAmmo;
    }

    @Override
    protected ItemStack getDefaultPickupItem() {
        return ItemStack.EMPTY;
    }

    @Override
    protected SoundEvent getDefaultHitGroundSoundEvent() {
        return SoundEvents.CROSSBOW_HIT;
    }

    @Override
    protected double getDefaultGravity() {
        return type.stats().gravity();
    }

    @Override
    protected void onHitEntity(EntityHitResult result) {
        if (this.level().isClientSide) {
            return;
        }
        Entity target = result.getEntity();
        if (target == this.getOwner() || this.hitEntities.contains(target.getId())) {
            return;
        }
        this.hitEntities.add(target.getId());

        Vec3 hit = result.getLocation();
        double distance = hit.distanceTo(this.shootOrigin);
        double damage = type.damageAt(distance);

        boolean headshot = false;
        if (target instanceof LivingEntity living) {
            double headLine = living.getY() + living.getBbHeight() * 0.85D;
            if (hit.y >= headLine) {
                damage *= type.stats().headshotMultiplier();
                headshot = true;
            }
        }

        if (target instanceof LivingEntity living) {
            double armorIgnore = type.stats().armorIgnore();
            DamageSource normal = this.level().damageSources().arrow(this, this.getOwner());
            if (armorIgnore <= 0.0D) {
                living.hurt(normal, (float) damage);
            } else if (armorIgnore >= 1.0D) {
                living.hurt(this.level().damageSources().magic(), (float) damage);
            } else {
                // Часть урона проходит сквозь броню: сбрасываем неуязвимость между ударами.
                living.invulnerableTime = 0;
                living.hurt(normal, (float) (damage * (1.0D - armorIgnore)));
                living.invulnerableTime = 0;
                living.hurt(this.level().damageSources().magic(), (float) (damage * armorIgnore));
            }
            Vec3 delta = this.getDeltaMovement();
            double horiz = Math.sqrt(delta.x * delta.x + delta.z * delta.z);
            if (horiz > 0.0D) {
                living.knockback(0.35D, delta.x / horiz, delta.z / horiz);
            }
            if (this.getOwner() instanceof ServerPlayer shooter) {
                ModNetworking.sendHitmarker(shooter, headshot);
            }
        } else {
            target.hurt(this.level().damageSources().arrow(this, this.getOwner()), (float) damage);
        }

        this.level().broadcastEntityEvent(this, (byte) 3);
        if (this.pierceLeft > 0) {
            this.pierceLeft--;
        } else {
            this.discard();
        }
    }

    @Override
    protected void onHitBlock(BlockHitResult result) {
        super.onHitBlock(result);
        if (!this.level().isClientSide) {
            this.level().broadcastEntityEvent(this, (byte) 3);
            this.discard();
        }
    }

    @Override
    public void addAdditionalSaveData(CompoundTag tag) {
        super.addAdditionalSaveData(tag);
        if (!this.displayAmmo.isEmpty()) {
            tag.putString("AmmoId", BuiltInRegistries.ITEM.getKey(this.displayAmmo.getItem()).toString());
        }
        tag.putString("GunType", type.id());
        tag.putDouble("OriginX", shootOrigin.x);
        tag.putDouble("OriginY", shootOrigin.y);
        tag.putDouble("OriginZ", shootOrigin.z);
        tag.putInt("PierceLeft", pierceLeft);
    }

    @Override
    public void readAdditionalSaveData(CompoundTag tag) {
        super.readAdditionalSaveData(tag);
        if (tag.contains("AmmoId")) {
            ResourceLocation id = ResourceLocation.tryParse(tag.getString("AmmoId"));
            if (id != null) {
                Item item = BuiltInRegistries.ITEM.get(id);
                if (item != null && item != net.minecraft.world.item.Items.AIR) {
                    this.displayAmmo = new ItemStack(item);
                }
            }
        }
        if (tag.contains("GunType")) {
            for (FirearmType t : FirearmType.values()) {
                if (t.id().equals(tag.getString("GunType"))) {
                    this.type = t;
                    break;
                }
            }
        }
        this.shootOrigin = new Vec3(tag.getDouble("OriginX"), tag.getDouble("OriginY"), tag.getDouble("OriginZ"));
        this.pierceLeft = tag.getInt("PierceLeft");
    }
}
