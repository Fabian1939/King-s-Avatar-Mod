package com.fabian.kingsavatar.entity;

import com.fabian.kingsavatar.item.ModItems;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.entity.projectile.ItemSupplier;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.EntityHitResult;

/**
 * Снаряд-пуля для всех видов огнестрельного оружия и формы Gatling Gun.
 * Наследуется от AbstractArrow для стандартной физики полёта, урона и отбрасывания,
 * но визуально отображается текстурой выпущенного патрона и не застревает в блоках.
 */
public class BulletEntity extends AbstractArrow implements ItemSupplier {
    private ItemStack displayAmmo = ItemStack.EMPTY;

    public BulletEntity(EntityType<? extends BulletEntity> entityType, Level level) {
        super(entityType, level);
        this.pickup = Pickup.DISALLOWED;
    }

    public BulletEntity(Level level, LivingEntity shooter, ItemStack ammoStack, ItemStack weaponStack) {
        super(
                ModEntities.BULLET,
                shooter,
                level,
                ammoStack.isEmpty() ? new ItemStack(ModItems.PISTOL_AMMO) : ammoStack,
                weaponStack
        );
        this.displayAmmo = (ammoStack.isEmpty()
                ? new ItemStack(ModItems.PISTOL_AMMO)
                : ammoStack).copyWithCount(1);
        this.pickup = Pickup.DISALLOWED;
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
        return 0.025D;
    }

    @Override
    protected void onHitEntity(EntityHitResult result) {
        super.onHitEntity(result);
        if (!this.level().isClientSide) {
            this.level().broadcastEntityEvent(this, (byte) 3);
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
            ResourceLocation id = BuiltInRegistries.ITEM.getKey(this.displayAmmo.getItem());
            tag.putString("AmmoId", id.toString());
        }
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
    }
}
