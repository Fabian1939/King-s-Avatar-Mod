package com.fabian.kingsavatar.item;

import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;

/**
 * Типы огнестрельного оружия с параметрами стрельбы (аналогично луку Minecraft).
 * Скорость зарядки (от самой быстрой к самой медленной):
 * Gatling Gun (4 тика) < Automatic Pistol (8) < Revolvers (12) < Rifle (16) < Hand Cannon (20, как лук).
 */
public enum FirearmType {
    GATLING_GUN("gatling_gun", 4, 3.0F, 1.5D, 1.2F, 1.40F, "tooltip.kingsavatar.ammo.gatling"),
    AUTOMATIC_PISTOL("automatic_pistol", 8, 2.8F, 1.8D, 0.8F, 1.30F, "tooltip.kingsavatar.ammo.pistol"),
    REVOLVER("revolver", 12, 3.0F, 2.0D, 0.4F, 1.15F, "tooltip.kingsavatar.ammo.pistol"),
    RIFLE("rifle", 16, 3.2F, 2.5D, 0.15F, 0.95F, "tooltip.kingsavatar.ammo.rifle"),
    HAND_CANNON("hand_cannon", 20, 2.8F, 3.5D, 0.6F, 0.70F, "tooltip.kingsavatar.ammo.hand_cannon");

    private final String id;
    /** Время полной зарядки в тиках (20 тиков = 1 секунда, как у ванильного лука). */
    private final int chargeTicks;
    /** Базовая скорость снаряда при полном заряде (множитель как у BowItem: velocity * power). */
    private final float velocity;
    /** Базовый урон пули (передаётся в AbstractArrow.setBaseDamage). */
    private final double baseDamage;
    /** Разброс (меньше = точнее). */
    private final float inaccuracy;
    /** Базовый тон звука выстрела. */
    private final float shootPitch;
    private final String ammoTooltipKey;

    FirearmType(String id, int chargeTicks, float velocity, double baseDamage,
                float inaccuracy, float shootPitch, String ammoTooltipKey) {
        this.id = id;
        this.chargeTicks = chargeTicks;
        this.velocity = velocity;
        this.baseDamage = baseDamage;
        this.inaccuracy = inaccuracy;
        this.shootPitch = shootPitch;
        this.ammoTooltipKey = ammoTooltipKey;
    }

    public String id() {
        return id;
    }

    public int chargeTicks() {
        return chargeTicks;
    }

    public float velocity() {
        return velocity;
    }

    public double baseDamage() {
        return baseDamage;
    }

    public float inaccuracy() {
        return inaccuracy;
    }

    public float shootPitch() {
        return shootPitch;
    }

    public String ammoTooltipKey() {
        return ammoTooltipKey;
    }

    /** Предмет патрона, используемый данным типом оружия. */
    public Item ammoItem() {
        return switch (this) {
            case GATLING_GUN -> ModItems.GATLING_AMMO;
            case AUTOMATIC_PISTOL, REVOLVER -> ModItems.PISTOL_AMMO;
            case RIFLE -> ModItems.RIFLE_AMMO;
            case HAND_CANNON -> ModItems.HAND_CANNON_AMMO;
        };
    }

    public Component ammoName() {
        return Component.translatable(ammoItem().getDescriptionId());
    }
}
