package com.fabian.kingsavatar.client.anim;

import com.fabian.kingsavatar.item.FirearmItem;
import com.fabian.kingsavatar.item.MagicWeaponItem;
import com.fabian.kingsavatar.item.MeleeWeaponItem;
import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.ItemStack;

import java.util.Map;

/**
 * Анимации игрока из пака {@code gloryanim} (PlayerAnimator): удары ближнего боя,
 * зонт и магическое оружие. Выстрелы стволов триггерит {@code FirearmClientHandler}.
 * Импульс удара также питает geo-анимацию предмета "attack".
 */
public final class GloryClientAnimHandler {
    private static boolean wasAttack;
    private static int lastSwingTick = -100;

    /** Соответствие предмета и анимации удара (пак gloryanim). */
    private static final Map<String, String> MELEE_ANIMS = Map.ofEntries(
            Map.entry("silver_of_life", "attack_shield"),
            Map.entry("wall_of_sigh", "attack_shield"),
            Map.entry("dancing_shadows", "attack_dual"),
            Map.entry("flame_fists", "attack_fist"),
            Map.entry("flying_drops_tonfa", "attack_fist"),
            Map.entry("heavenly_crimson_lotus", "attack_spear"),
            Map.entry("death_savvy", "attack_scythe"),
            Map.entry("endless_sorrows", "attack_greatsword"),
            Map.entry("shattered_divinity", "attack_greatsword"),
            Map.entry("sixteen_leaves", "attack_dagger"),
            Map.entry("sixteen_nights", "attack_dagger"),
            Map.entry("blood_vanishing_soul", "attack_dagger"),
            Map.entry("silent_roar", "attack_dagger"),
            Map.entry("ghost_killer_seal", "attack_dagger"),
            Map.entry("divine_chain", "attack_dagger"));

    public static void init() {
        ClientTickEvents.END_CLIENT_TICK.register(GloryClientAnimHandler::onEndTick);
    }

    private static void onEndTick(Minecraft client) {
        LocalPlayer player = client.player;
        if (player == null || client.screen != null) {
            wasAttack = false;
            return;
        }
        boolean attack = client.options.keyAttack.isDown();
        if (attack && !wasAttack) {
            ItemStack main = player.getMainHandItem();
            String anim = swingAnim(main);
            if (anim != null) {
                lastSwingTick = player.tickCount;
                GloryPlayerAnimations.play(player, anim, GloryPlayerAnimations.PRIORITY_MELEE, 2);
            }
        }
        wasAttack = attack;
    }

    private static String swingAnim(ItemStack stack) {
        if (stack.isEmpty()) {
            return "attack_fist";
        }
        if (stack.getItem() instanceof MyriadManifestationUmbrellaItem) {
            return "attack_umbrella";
        }
        if (stack.getItem() instanceof MagicWeaponItem) {
            return "attack_staff";
        }
        if (stack.getItem() instanceof FirearmItem) {
            return null; // выстрел анимирует FirearmClientHandler
        }
        if (stack.getItem() instanceof MeleeWeaponItem) {
            String id = BuiltInRegistries.ITEM.getKey(stack.getItem()).getPath();
            return MELEE_ANIMS.getOrDefault(id, "attack_sword");
        }
        return null;
    }

    /** Импульс удара — для geo-анимаций предметов "attack". */
    public static boolean swingPulseActive() {
        Minecraft client = Minecraft.getInstance();
        return client.player != null && client.player.tickCount - lastSwingTick < 6;
    }

    private GloryClientAnimHandler() {}
}
