package com.fabian.kingsavatar.client.anim;

import com.fabian.kingsavatar.client.geo.GeoAssets;
import com.fabian.kingsavatar.item.FirearmType;
import dev.kosmx.playerAnim.api.IPlayable;
import dev.kosmx.playerAnim.api.layered.IActualAnimation;
import dev.kosmx.playerAnim.api.layered.IAnimation;
import dev.kosmx.playerAnim.api.layered.ModifierLayer;
import dev.kosmx.playerAnim.api.layered.modifier.AbstractFadeModifier;
import dev.kosmx.playerAnim.core.util.Ease;
import dev.kosmx.playerAnim.minecraftApi.PlayerAnimationAccess;
import dev.kosmx.playerAnim.minecraftApi.PlayerAnimationRegistry;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.resources.ResourceLocation;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * Менеджер анимаций игрока через PlayerAnimator (KosmX).
 *
 * <p>Анимации лежат в {@code assets/kingsavatar/player_animation/<name>.json}
 * (формат Blockbench/Emotecraft для PlayerAnimator). Пока файла нет — вызовы
 * {@link #play} тихо ничего не делают, так что триггеры можно держать включёнными
 * заранее; как только анимации присланы, они начинают проигрываться без правок кода.</p>
 */
public final class GloryPlayerAnimations {
    /** Приоритеты слоёв: чем выше, тем важнее (перебивает нижние). */
    public static final int PRIORITY_MELEE = 19;
    public static final int PRIORITY_FIREARM = 20;
    public static final int PRIORITY_ADS = 21;
    public static final int PRIORITY_UMBRELLA = 22;

    private static final Map<UUID, Map<Integer, ModifierLayer<IAnimation>>> LAYERS = new HashMap<>();

    /** Проигрывает анимацию игрока в заданном слое с плавным входом. */
    public static void play(AbstractClientPlayer player, String name, int priority, int fadeInTicks) {
        if (player == null) {
            return;
        }
        IPlayable playable = PlayerAnimationRegistry
                .getAnimationOptional(GeoAssets.playerAnimationId(name))
                .orElse(null);
        if (playable == null) {
            return; // ассет ещё не прислан — тихо пропускаем
        }
        IActualAnimation<?> animation = playable.playAnimation();
        ModifierLayer<IAnimation> layer = new ModifierLayer<>(animation,
                AbstractFadeModifier.standardFadeIn(Math.max(0, fadeInTicks), Ease.INOUTSINE));
        stop(player, priority);
        try {
            PlayerAnimationAccess.getPlayerAnimLayer(player).addAnimLayer(priority, layer);
            LAYERS.computeIfAbsent(player.getUUID(), k -> new HashMap<>()).put(priority, layer);
        } catch (IllegalArgumentException ignored) {
            // игрок ещё не hooked PlayerAnimator'ом (ранний тик) — пропускаем
        }
    }

    /** Анимация выстрела игрока по типу ствола (пак gloryanim). */
    public static String fireAnim(FirearmType type) {
        return switch (type) {
            case HAND_CANNON -> "attack_cannon";
            case AUTOMATIC_PISTOL, REVOLVER -> "attack_pistol";
            default -> "attack_rifle";
        };
    }

    /** Снимает слой анимации (например, выход из ADS). */
    public static void stop(AbstractClientPlayer player, int priority) {
        if (player == null) {
            return;
        }
        Map<Integer, ModifierLayer<IAnimation>> byPriority = LAYERS.get(player.getUUID());
        if (byPriority == null) {
            return;
        }
        ModifierLayer<IAnimation> layer = byPriority.remove(priority);
        if (layer != null) {
            try {
                PlayerAnimationAccess.getPlayerAnimLayer(player).removeLayer(layer);
            } catch (IllegalArgumentException ignored) {
            }
        }
    }

    /** Забывает слои игрока (выход из мира/смерть). */
    public static void forget(UUID playerId) {
        LAYERS.remove(playerId);
    }

    private GloryPlayerAnimations() {}
}
