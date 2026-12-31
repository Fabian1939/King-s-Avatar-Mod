package com.fabian.kingsavatar.client;

import com.fabian.kingsavatar.client.MechanicsTableScreen;
import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import com.fabian.kingsavatar.item.UmbrellaForm;
import com.fabian.kingsavatar.network.ModNetworking;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.world.item.ItemStack;

import java.util.Map;

/** Обработка клавиш зонта на клиенте. */
public final class UmbrellaClientHandler {
    private static int lastFormChangeTick = -100;

    public static void init() {
        // Открытие экрана стола механика по запросу сервера.
        ClientPlayNetworking.registerGlobalReceiver(ModNetworking.OpenMechanicsTablePayload.TYPE,
                (payload, context) -> context.client().execute(() ->
                        context.client().setScreen(new MechanicsTableScreen())));

        ClientTickEvents.END_CLIENT_TICK.register(UmbrellaClientHandler::onEndTick);
    }

    private static void onEndTick(Minecraft client) {
        LocalPlayer player = client.player;
        if (player == null || client.screen != null) {
            return;
        }
        ItemStack main = player.getMainHandItem();
        ItemStack off = player.getOffhandItem();
        boolean holding = main.getItem() instanceof MyriadManifestationUmbrellaItem
                || off.getItem() instanceof MyriadManifestationUmbrellaItem;
        if (!holding) {
            return;
        }
        ItemStack stack = main.getItem() instanceof MyriadManifestationUmbrellaItem ? main : off;
        int current = MyriadManifestationUmbrellaItem.getForm(stack);

        // 1) Циклическая смена формы.
        while (UmbrellaKeybinds.CYCLE_FORM.consumeClick()) {
            int next = UmbrellaConfig.nextForm(current);
            if (next != current) {
                ClientPlayNetworking.send(new ModNetworking.SetUmbrellaFormPayload(next));
                lastFormChangeTick = player.tickCount;
                current = next;
            }
        }

        // 2) Прямой вызов конкретной формы своей клавишей.
        long window = client.getWindow().getWindow();
        for (Map.Entry<Integer, Integer> entry : UmbrellaConfig.formKeys.entrySet()) {
            int form = entry.getKey();
            boolean down = InputConstants.isKeyDown(window, entry.getValue());
            boolean was = UmbrellaConfig.wasDown(form);
            if (form >= 0 && form < UmbrellaForm.count()
                    && down && !was && !UmbrellaConfig.isDisabled(form) && form != current) {
                ClientPlayNetworking.send(new ModNetworking.SetUmbrellaFormPayload(form));
                lastFormChangeTick = player.tickCount;
                current = form;
            }
            UmbrellaConfig.setDown(form, down);
        }
    }

    private UmbrellaClientHandler() {}

    /** Импульс смены формы — для geo-анимации предмета "cast". */
    public static boolean formChangePulseActive() {
        net.minecraft.client.Minecraft client = net.minecraft.client.Minecraft.getInstance();
        return client.player != null && client.player.tickCount - lastFormChangeTick < 8;
    }
}
