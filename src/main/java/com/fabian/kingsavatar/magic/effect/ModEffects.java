package com.fabian.kingsavatar.magic.effect;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.entity.LivingEntity;
import net.spell_engine.api.effect.RemoveOnHit;
import net.spell_engine.api.effect.Synchronized;
import net.spell_power.api.SpellPower;
import net.spell_power.api.SpellSchools;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Регистрация и серверная логика магических статус-эффектов мода:
 * <ul>
 *     <li>{@code kingsavatar:arcane_charge} — усиление Тайной магии;</li>
 *     <li>{@code kingsavatar:arcane_evocation} — ускорение и криты ценой +20% получаемого урона;</li>
 *     <li>{@code kingsavatar:frost_shield} — морозный щит с ёмкостью от силы магии льда;</li>
 *     <li>{@code kingsavatar:frost_slowness} — замедление;</li>
 *     <li>{@code kingsavatar:frozen} — полная заморозка со снятием при ударе и +25% уязвимостью ко льду.</li>
 * </ul>
 */
public final class ModEffects {
    private static final float FROZEN_FROST_MULTIPLIER = 1.25F;
    private static final float EVOCATION_DAMAGE_TAKEN_MULTIPLIER = 1.20F;
    private static final double FROST_SHIELD_BASE_ABSORPTION = 16.0D;
    private static final double FROST_SHIELD_POWER_COEFF = 4.0D;

    public static final Holder<MobEffect> ARCANE_CHARGE = register("arcane_charge", new ArcaneChargeEffect());
    public static final Holder<MobEffect> ARCANE_EVOCATION = register("arcane_evocation", new ArcaneEvocationEffect());
    public static final Holder<MobEffect> FROST_SHIELD = register("frost_shield", new FrostShieldEffect());
    public static final Holder<MobEffect> FROST_SLOWNESS = register("frost_slowness", new FrostSlownessEffect());
    public static final Holder<MobEffect> FROZEN = register("frozen", new FrozenEffect());

    /** Остаточная прочность активного «Frost Shield» по UUID сущности. */
    private static final Map<UUID, Double> FROST_SHIELD_CAPACITY = new ConcurrentHashMap<>();

    private static Holder<MobEffect> register(String name, MobEffect effect) {
        return Registry.registerForHolder(
                BuiltInRegistries.MOB_EFFECT,
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, name),
                effect);
    }

    private ModEffects() {}

    public static void init() {
        Synchronized.configure(ARCANE_CHARGE.value(), true);
        Synchronized.configure(ARCANE_EVOCATION.value(), true);
        Synchronized.configure(FROST_SHIELD.value(), true);
        Synchronized.configure(FROST_SLOWNESS.value(), true);
        Synchronized.configure(FROZEN.value(), true);

        RemoveOnHit.configure(FROZEN.value(), RemoveOnHit.Trigger.ANY_HIT);

        // Уязвимость к магии мороза (+25%) пока цель заморожена.
        SpellPower.vulnerabilitySources.add(query -> {
            if (query.school() == SpellSchools.FROST && query.entity().hasEffect(FROZEN)) {
                return java.util.List.of(new SpellPower.Vulnerability(FROZEN_FROST_MULTIPLIER, 0.0F, 0.0F));
            }
            return java.util.List.of();
        });

        // Обработка «Frost Shield» (поглощение урона) и «Arcane Evocation» (+20% получаемого урона).
        ServerLivingEntityEvents.ALLOW_DAMAGE.register(ModEffects::onAllowDamage);
    }

    private static boolean onAllowDamage(LivingEntity entity, DamageSource source, float amount) {
        if (entity.level().isClientSide() || amount <= 0.0F) {
            return true;
        }

        // Не поглощаем урон от пустоты и голода.
        if (source.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            return true;
        }

        // 1. Повышенный получаемый урон при активном Arcane Evocation.
        float adjustedAmount = amount;
        if (entity.hasEffect(ARCANE_EVOCATION)) {
            adjustedAmount *= EVOCATION_DAMAGE_TAKEN_MULTIPLIER;
        }

        // 2. Поглощение урона Морозным щитом (Frost Shield).
        MobEffectInstance shieldInstance = entity.getEffect(FROST_SHIELD);
        if (shieldInstance != null) {
            UUID uuid = entity.getUUID();
            double remaining = FROST_SHIELD_CAPACITY.computeIfAbsent(uuid, id -> computeShieldCapacity(entity, shieldInstance));

            if (remaining > 0.0D) {
                double absorbed = Math.min(remaining, adjustedAmount);
                remaining -= absorbed;
                float leftover = (float) Math.max(0.0D, adjustedAmount - absorbed);

                spawnFrostShieldParticles(entity, remaining <= 0.0D);

                if (remaining <= 0.0D) {
                    FROST_SHIELD_CAPACITY.remove(uuid);
                    entity.removeEffect(FROST_SHIELD);
                } else {
                    FROST_SHIELD_CAPACITY.put(uuid, remaining);
                }

                return leftover > 0.0F;
            }
        } else {
            FROST_SHIELD_CAPACITY.remove(entity.getUUID());
        }

        return true;
    }

    private static double computeShieldCapacity(LivingEntity entity, MobEffectInstance instance) {
        double frostPower = SpellPower.getSpellPower(SpellSchools.FROST, entity).nonCriticalValue();
        int stacks = Math.max(1, instance.getAmplifier() + 1);
        return FROST_SHIELD_BASE_ABSORPTION * stacks + frostPower * FROST_SHIELD_POWER_COEFF;
    }

    private static void spawnFrostShieldParticles(LivingEntity entity, boolean shattered) {
        if (!(entity.level() instanceof ServerLevel serverLevel)) {
            return;
        }
        int count = shattered ? 36 : 12;
        serverLevel.sendParticles(ParticleTypes.SNOWFLAKE,
                entity.getX(), entity.getY(0.6D), entity.getZ(),
                count, 0.45D, 0.55D, 0.45D, 0.08D);
        if (shattered) {
            serverLevel.playSound(null, entity.getX(), entity.getY(), entity.getZ(),
                    BuiltInRegistries.SOUND_EVENT.get(ResourceLocation.fromNamespaceAndPath("spell_engine", "generic_frost_impact")),
                    SoundSource.PLAYERS, 1.0F, 1.0F);
        }
    }
}
