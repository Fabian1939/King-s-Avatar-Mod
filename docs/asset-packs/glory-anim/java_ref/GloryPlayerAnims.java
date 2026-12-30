// Glory anim · Java-референс (Fabric 1.21.1, PlayerAnimator (KosmX) 1.21.x)
// ============================================================================
// Проигрывание 20 анимаций игрока (атаки + касты) — ТОЛЬКО клиент.
//
// Файлы: assets/gloryanim/player_animations/<name>.json
// id  :  gloryanim:<name>   (namespace = имя папки, name = поле "name" в JSON)
//        напр. new ResourceLocation("gloryanim", "attack_sword")
//        -> PlayerAnimationRegistry.getAnimation(id)  (тип: KeyframeAnimation)
//
// Механика: у игрока есть AnimationStack (слои с приоритетами). Слой — любой
// IAnimation; для наших KeyframeAnimation это KeyframeAnimationPlayer.
// Анимация сама проигрывается по тикам: beginTick(0) -> endTick -> stopTick,
// затем isActive() == false; незаданные части не трогаются, поэтому анимация
// накладывается поверх ходьбы/прыжка (нижние слои остаются).
// ============================================================================
package glory.client;

import dev.kosmx.playerAnim.api.layered.AnimationStack;
import dev.kosmx.playerAnim.api.layered.IAnimation;
import dev.kosmx.playerAnim.core.data.KeyframeAnimation;
import dev.kosmx.playerAnim.minecraftApi.PlayerAnimationAccess;
import dev.kosmx.playerAnim.minecraftApi.PlayerAnimationRegistry;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.resources.ResourceLocation;

import java.util.HashMap;
import java.util.Map;

public final class GloryPlayerAnims {

    public static final String NS = "gloryanim";

    /** приоритет нашего слоя: выше — важнее (у PlayerAnimator слои с большим числом перекрывают нижние) */
    public static final int PRIORITY_ATTACK = 1000;
    public static final int PRIORITY_CAST = 900;

    // слой на игрока (чтобы можно было остановить/заменить)
    private static final Map<Integer, KeyframeAnimationPlayer> ACTIVE = new HashMap<>();

    private GloryPlayerAnims() {}

    // ---------------------------------------------------------------- API
    /**
     * Проиграть анимацию игроку.
     * @param player  клиентский игрок (AbstractClientPlayer)
     * @param name    имя из glory-anim/player_anims.json (напр. "attack_sword")
     * @param priority PRIORITY_ATTACK / PRIORITY_CAST
     */
    public static void play(AbstractClientPlayer player, String name, int priority) {
        ResourceLocation id = ResourceLocation.fromNamespaceAndPath(NS, name);
        if (!(PlayerAnimationRegistry.getAnimation(id) instanceof KeyframeAnimation anim)) return;

        AnimationStack stack = PlayerAnimationAccess.getPlayerAnimLayer(player);
        stop(player);                                   // перезапуск: снять предыдущую

        KeyframeAnimationPlayer layer = new KeyframeAnimationPlayer(anim);
        stack.addAnimLayer(priority, layer);
        ACTIVE.put(player.getId(), layer);

        // если хочется, чтобы анимация не крутила камеру от первого лица:
        // layer.getFirstPersonMode? — PlayerAnimator сам умеет first-person pass;
        // при желании: layer.setFirstPersonMode(...) (см. IAnimation#getFirstPersonMode)
    }

    /** Прервать нашу анимацию (например, при получении урона или новом свапе). */
    public static void stop(AbstractClientPlayer player) {
        KeyframeAnimationPlayer old = ACTIVE.remove(player.getId());
        if (old != null) {
            old.stop();
            PlayerAnimationAccess.getPlayerAnimLayer(player).removeLayer(old);
        }
    }

    /** Тик-обслуживание: подчистить завершившиеся слои (вызывать раз в тик на клиенте). */
    public static void tick(AbstractClientPlayer player) {
        KeyframeAnimationPlayer active = ACTIVE.get(player.getId());
        if (active != null && !active.isActive()) {
            PlayerAnimationAccess.getPlayerAnimLayer(player).removeLayer(active);
            ACTIVE.remove(player.getId());
        }
    }

    // ---------------------------------------------------------------- пример: удар
    /** Вызывать в момент удара (на клиенте — в своём Item#use / AttackEntityCallback). */
    public static void onAttackWith(AbstractClientPlayer player, ItemStack weapon) {
        String type = /* тип оружия из вашего items.json, напр. "sword" */ "sword";
        String anim = switch (type) {
            case "greatsword" -> "attack_greatsword";
            case "spear"      -> "attack_spear";
            case "scythe"     -> "attack_scythe";
            case "shield"     -> "attack_shield";
            case "pistol"     -> "attack_pistol";
            case "rifle"      -> "attack_rifle";
            case "cannon"     -> "attack_cannon";
            case "umbrella"   -> "attack_umbrella";
            case "fist"       -> "attack_fist";
            case "staff"      -> "attack_staff";
            case "dagger"     -> "attack_dagger";
            case "dual"       -> "attack_dual";
            default           -> "attack_sword";
        };
        play(player, anim, PRIORITY_ATTACK);
    }

    // ---------------------------------------------------------------- каст
    /** Зарядка (петля) → выпуск. */
    public static void onCastStart(AbstractClientPlayer player) { play(player, "cast_charge", PRIORITY_CAST); }
    public static void onCastRelease(AbstractClientPlayer player) { play(player, "cast_release", PRIORITY_CAST); }
    public static void onCastChannel(AbstractClientPlayer player) { play(player, "cast_channel", PRIORITY_CAST); }
    public static void onCastBook(AbstractClientPlayer player) { play(player, "cast_book", PRIORITY_CAST); }
    public static void onCastSummon(AbstractClientPlayer player) { play(player, "cast_summon", PRIORITY_CAST); }
    public static void onCastHeal(AbstractClientPlayer player) { play(player, "cast_heal", PRIORITY_CAST); }
    public static void onCastUlt(AbstractClientPlayer player) { play(player, "cast_ult", PRIORITY_CAST); }
}

// ============================================================================
// ТРИГГЕР С СЕРВЕРА (чтобы анимацию видели все)
// ----------------------------------------------------------------------------
// 1) Объявите payload (Fabric Networking API):
//
//    public record PlayPlayerAnimS2C(String anim, int priority) implements CustomPacketPayload {
//        public static final CustomPacketPayload.Type<PlayPlayerAnimS2C> TYPE =
//                new CustomPacketPayload.Type<>(ResourceLocation.fromNamespaceAndPath("glory", "play_anim"));
//        public static final StreamCodec<RegistryFriendlyByteBuf, PlayPlayerAnimS2C> CODEC = ...;
//        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() { return TYPE; }
//    }
//
// 2) Сервер при ударе/касте: send to all tracking that player.
// 3) Клиент:
//
//    ClientPlayNetworking.registerGlobalReceiver(PlayPlayerAnimS2C.TYPE, (payload, context) -> {
//        context.client().execute(() -> {
//            AbstractClientPlayer me = context.player();
//            GloryPlayerAnims.play(me, payload.anim(), payload.priority());
//        });
//    });
//
// Порядок вызова на клиенте: обработчик пакета приходит на потоке сети -> перебрасываем
// в главный поток (context.client().execute(...)), т.к. слой трогает клиентские модельки.
//
// АЛЬТЕРНАТИВА без своего пакета: PlayerAnimationAccess.REGISTER_ANIMATION_EVENT —
// событие вызывается для КАЖДОГО игрока при его создании (и при перезаходе мира);
// в нём можно зарегистрировать слой-заглушку с id и потом дёргать его через
// PlayerAnimationAccess.getPlayerAssociatedData(player).get(id) / .set(newAnim).
// ============================================================================
