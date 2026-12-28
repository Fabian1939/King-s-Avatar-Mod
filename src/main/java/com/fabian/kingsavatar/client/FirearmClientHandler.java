package com.fabian.kingsavatar.client;

import com.fabian.kingsavatar.item.FirearmHelper;
import com.fabian.kingsavatar.item.FirearmType;
import com.fabian.kingsavatar.network.ModNetworking;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.util.Mth;
import org.lwjgl.glfw.GLFW;

/**
 * Клиентский ввод огнестрельного оружия в стиле TAC/TACZ: ЛКМ — спуск, ПКМ — ADS,
 * R — перезарядка, B — режим огня; плюс отдача камеры, bloom и хитмаркер.
 */
public final class FirearmClientHandler {
    private static boolean wasLeft;
    private static boolean wasRight;
    private static boolean ads;
    private static float adsProgress;
    private static float bloom;
    private static float recoverPitch;
    private static float recoverYaw;
    private static int hitmarkerTicks;
    private static boolean hitmarkerHeadshot;

    public static void init() {
        ClientPlayNetworking.registerGlobalReceiver(ModNetworking.RecoilPayload.TYPE, (payload, context) ->
                context.client().execute(() -> onRecoil(payload.pitch(), payload.yaw())));
        ClientPlayNetworking.registerGlobalReceiver(ModNetworking.HitmarkerPayload.TYPE, (payload, context) ->
                context.client().execute(() -> {
                    hitmarkerTicks = 8;
                    hitmarkerHeadshot = payload.headshot();
                }));
        ClientTickEvents.END_CLIENT_TICK.register(FirearmClientHandler::onEndTick);
    }

    private static void onRecoil(float pitch, float yaw) {
        Minecraft client = Minecraft.getInstance();
        LocalPlayer player = client.player;
        if (player == null) {
            return;
        }
        player.setXRot(player.getXRot() - pitch);
        player.setYRot(player.getYRot() + yaw);
        recoverPitch = pitch * 0.6F;
        recoverYaw = yaw * 0.6F;
        FirearmHelper.HeldGun gun = FirearmHelper.heldGun(player);
        if (gun != null) {
            bloom = Math.min(gun.type().stats().bloomMax(), bloom + gun.type().stats().bloomPerShot());
        }
    }

    private static void onEndTick(Minecraft client) {
        LocalPlayer player = client.player;
        if (player == null) {
            return;
        }
        if (hitmarkerTicks > 0) {
            hitmarkerTicks--;
        }
        // Постепенный возврат части отдачи.
        if (recoverPitch != 0 || recoverYaw != 0) {
            float sp = recoverPitch * 0.25F;
            float sy = recoverYaw * 0.25F;
            player.setXRot(player.getXRot() + sp);
            player.setYRot(player.getYRot() - sy);
            recoverPitch -= sp;
            recoverYaw -= sy;
        }

        FirearmHelper.HeldGun gun = FirearmHelper.heldGun(player);
        float adsRate = gun != null ? 1.0F / Math.max(1, gun.type().stats().adsTimeTicks()) : 0.2F;
        adsProgress = Mth.clamp(adsProgress + (ads ? adsRate : -adsRate), 0, 1);
        if (gun != null) {
            bloom = Math.max(0, bloom - gun.type().stats().bloomDecayPerTick());
        } else {
            bloom = 0;
        }

        if (client.screen != null || gun == null) {
            if (wasLeft) {
                ClientPlayNetworking.send(new ModNetworking.FireStopPayload());
            }
            if (wasRight) {
                ClientPlayNetworking.send(new ModNetworking.AdsPayload(false));
            }
            wasLeft = false;
            wasRight = false;
            ads = false;
            return;
        }

        long window = client.getWindow().getWindow();
        boolean left = InputConstants.isKeyDown(window, GLFW.GLFW_MOUSE_BUTTON_LEFT);
        boolean right = InputConstants.isKeyDown(window, GLFW.GLFW_MOUSE_BUTTON_RIGHT);
        if (left && !wasLeft) {
            ClientPlayNetworking.send(new ModNetworking.FireStartPayload());
        } else if (!left && wasLeft) {
            ClientPlayNetworking.send(new ModNetworking.FireStopPayload());
        }
        if (right != wasRight) {
            ads = right;
            ClientPlayNetworking.send(new ModNetworking.AdsPayload(right));
        }
        wasLeft = left;
        wasRight = right;

        while (FirearmKeybinds.RELOAD.consumeClick()) {
            ClientPlayNetworking.send(new ModNetworking.ReloadPayload());
        }
        while (FirearmKeybinds.SWITCH_MODE.consumeClick()) {
            ClientPlayNetworking.send(new ModNetworking.SwitchFireModePayload());
        }
    }

    /** Текущий множитель зума ADS для mixin FOV. */
    public static float adsZoomFactor() {
        Minecraft client = Minecraft.getInstance();
        if (client.player == null) {
            return 1.0F;
        }
        FirearmHelper.HeldGun gun = FirearmHelper.heldGun(client.player);
        if (gun == null) {
            return 1.0F;
        }
        return Mth.lerp(adsProgress, 1.0F, gun.type().stats().adsZoom());
    }

    public static boolean isAds() {
        return ads;
    }

    public static float adsProgress() {
        return adsProgress;
    }

    public static int hitmarkerTicks() {
        return hitmarkerTicks;
    }

    public static boolean hitmarkerHeadshot() {
        return hitmarkerHeadshot;
    }

    /** Оценка разброса для прицела (зеркалит серверную формулу). */
    public static float clientSpread(LocalPlayer player, FirearmType type) {
        FirearmHelper.GunState st = new FirearmHelper.GunState();
        st.ads = ads;
        st.bloom = bloom;
        return FirearmHelper.computeSpread(player, type, st);
    }

    private FirearmClientHandler() {}
}
