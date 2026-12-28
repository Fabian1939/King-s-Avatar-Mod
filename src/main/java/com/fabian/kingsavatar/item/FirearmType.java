package com.fabian.kingsavatar.item;

import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;

/**
 * Типы огнестрельного оружия с баллистикой и обращением в стиле TAC / TACZ:
 * скорострельность (RPM), магазин, скорость и гравитация пули, пробитие,
 * множитель хедшота, игнор брони, падение урона по дистанции, режимы огня,
 * разброс по стойкам, отдача, прицеливание (ADS) и перезарядка.
 */
public enum FirearmType {
    GATLING_GUN(stats("gatling_gun", 1200, 100, 12.0F, 0.05F, 4.0D, 1, 1.5D, 0.20D,
            tiers(new double[][]{{25, 4.0}, {50, 3.0}, {Double.MAX_VALUE, 2.0}}),
            new FireMode[]{FireMode.AUTO}, 3.0F, 0.35F, 1.6F, 0.6F, 0.35F, 6.0F, 0.25F,
            0.5F, 0.30F, 0.75F, 6, 60, 50, false, 1.40F), "tooltip.kingsavatar.ammo.gatling"),
    AUTOMATIC_PISTOL(stats("automatic_pistol", 400, 15, 10.0F, 0.05F, 5.0D, 0, 1.5D, 0.10D,
            tiers(new double[][]{{20, 5.0}, {40, 4.0}, {Double.MAX_VALUE, 3.0}}),
            new FireMode[]{FireMode.SEMI, FireMode.AUTO}, 2.0F, 0.30F, 1.5F, 0.6F, 0.5F, 4.0F, 0.30F,
            0.6F, 0.25F, 0.70F, 5, 30, 40, true, 1.30F), "tooltip.kingsavatar.ammo.pistol"),
    REVOLVER(stats("revolver", 150, 6, 11.0F, 0.05F, 8.0D, 0, 2.0D, 0.25D,
            tiers(new double[][]{{25, 8.0}, {50, 6.5}, {Double.MAX_VALUE, 5.0}}),
            new FireMode[]{FireMode.SEMI}, 1.6F, 0.25F, 1.5F, 0.6F, 0.6F, 3.0F, 0.35F,
            1.5F, 0.40F, 0.70F, 5, 35, 40, true, 1.15F), "tooltip.kingsavatar.ammo.pistol"),
    RIFLE(stats("rifle", 600, 30, 14.0F, 0.05F, 7.0D, 1, 1.5D, 0.25D,
            tiers(new double[][]{{30, 7.0}, {60, 5.5}, {Double.MAX_VALUE, 4.0}}),
            new FireMode[]{FireMode.SEMI, FireMode.AUTO, FireMode.BURST}, 1.5F, 0.25F, 1.5F, 0.6F, 0.4F, 4.0F, 0.30F,
            0.8F, 0.30F, 0.55F, 5, 35, 45, true, 0.95F), "tooltip.kingsavatar.ammo.rifle"),
    HAND_CANNON(stats("hand_cannon", 100, 5, 13.0F, 0.06F, 12.0D, 1, 2.0D, 0.50D,
            tiers(new double[][]{{25, 12.0}, {50, 9.0}, {Double.MAX_VALUE, 7.0}}),
            new FireMode[]{FireMode.SEMI}, 1.8F, 0.25F, 1.5F, 0.6F, 0.8F, 3.0F, 0.40F,
            2.5F, 0.60F, 0.65F, 5, 40, 50, true, 0.70F), "tooltip.kingsavatar.ammo.hand_cannon");

    /** Баллистика и обращение одного ствола (аналог gun_data.json в TACZ). */
    public record GunStats(
            String id, int rpm, int magSize, float bulletSpeed, float gravity, double baseDamage,
            int pierce, double headshotMultiplier, double armorIgnore, double[][] damageTiers,
            FireMode[] modes, float hipSpread, float adsSpreadMult, float moveSpreadMult,
            float sneakSpreadMult, float bloomPerShot, float bloomMax, float bloomDecayPerTick,
            float recoilPitch, float recoilYaw, float adsZoom, int adsTimeTicks,
            int reloadTacticalTicks, int reloadEmptyTicks, boolean closedBolt, float shootPitch) {}

    private final GunStats s;
    private final String ammoTooltipKey;

    FirearmType(GunStats s, String ammoTooltipKey) {
        this.s = s;
        this.ammoTooltipKey = ammoTooltipKey;
    }

    private static GunStats stats(String id, int rpm, int magSize, float bulletSpeed, float gravity,
                                  double baseDamage, int pierce, double headshot, double armorIgnore,
                                  double[][] tiers, FireMode[] modes, float hipSpread, float adsMult,
                                  float moveMult, float sneakMult, float bloomPerShot, float bloomMax,
                                  float bloomDecay, float recoilPitch, float recoilYaw, float adsZoom,
                                  int adsTime, int reloadTac, int reloadEmpty, boolean closedBolt,
                                  float shootPitch) {
        return new GunStats(id, rpm, magSize, bulletSpeed, gravity, baseDamage, pierce, headshot,
                armorIgnore, tiers, modes, hipSpread, adsMult, moveMult, sneakMult, bloomPerShot,
                bloomMax, bloomDecay, recoilPitch, recoilYaw, adsZoom, adsTime, reloadTac, reloadEmpty,
                closedBolt, shootPitch);
    }

    private static double[][] tiers(double[][] t) {
        return t;
    }

    public GunStats stats() {
        return s;
    }

    public String id() {
        return s.id();
    }

    /** Задержка между выстрелами в тиках (из RPM). */
    public int fireDelayTicks() {
        return Math.max(1, Math.round(1200.0F / s.rpm()));
    }

    public int magSize() {
        return s.magSize();
    }

    /** Ёмкость магазина с учётом патрона в патроннике (closed bolt +1). */
    public int capacity() {
        return s.magSize() + (s.closedBolt() ? 1 : 0);
    }

    public FireMode[] modes() {
        return s.modes();
    }

    public FireMode defaultMode() {
        return s.modes()[0];
    }

    public boolean supports(FireMode mode) {
        for (FireMode m : s.modes()) {
            if (m == mode) {
                return true;
            }
        }
        return false;
    }

    /** Урон пули на дистанции (кусочные тиры как damage_adjust в TACZ). */
    public double damageAt(double distance) {
        double dmg = s.baseDamage();
        for (double[] tier : s.damageTiers()) {
            if (distance <= tier[0]) {
                return tier[1];
            }
            dmg = tier[1];
        }
        return dmg;
    }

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

    public String ammoTooltipKey() {
        return ammoTooltipKey;
    }
}
