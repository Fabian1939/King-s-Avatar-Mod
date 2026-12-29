package com.fabian.kingsavatar.client;

import com.fabian.kingsavatar.item.FirearmHelper;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;

/**
 * HUD огнестрельного оружия в стиле TAC/TACZ: динамический прицел (разброс),
 * хитмаркер, счётчик магазина/резерва и текущий режим огня.
 */
public final class FirearmHud {
    private static final int WHITE = 0xAAFFFFFF;
    private static final int HIT = 0xFFEEEEEE;
    private static final int HEAD = 0xFFE05545;

    public static void render(GuiGraphics g) {
        Minecraft client = Minecraft.getInstance();
        if (client.player == null || client.options.hideGui) {
            return;
        }
        FirearmHelper.HeldGun gun = FirearmHelper.heldGun(client.player);
        if (gun == null) {
            return;
        }
        int w = client.getWindow().getGuiScaledWidth();
        int h = client.getWindow().getGuiScaledHeight();
        int cx = w / 2;
        int cy = h / 2;

        // Динамический прицел: зазор растёт с разбросом.
        float spread = FirearmClientHandler.clientSpread(client.player, gun.type());
        int gap = 4 + Math.round(spread * 3.0F);
        int len = 4;
        g.fill(cx - gap - len, cy, cx - gap, cy + 1, WHITE);
        g.fill(cx + gap, cy, cx + gap + len, cy + 1, WHITE);
        g.fill(cx, cy - gap - len, cx + 1, cy - gap, WHITE);
        g.fill(cx, cy + gap, cx + 1, cy + gap + len, WHITE);

        // Хитмаркер.
        if (FirearmClientHandler.hitmarkerTicks() > 0) {
            int c = FirearmClientHandler.hitmarkerHeadshot() ? HEAD : HIT;
            int o = 3;
            int l = 6;
            g.fill(cx - o - l, cy - o - l, cx - o, cy - o + 1, c);
            g.fill(cx + o, cy - o - l, cx + o + l, cy - o + 1, c);
            g.fill(cx - o - l, cy + o, cx - o, cy + o + 1, c);
            g.fill(cx + o, cy + o, cx + o + l, cy + o + 1, c);
        }

        // Магазин / резерв и режим огня справа внизу.
        int mag = FirearmHelper.getMag(gun.stack());
        int reserve = FirearmHelper.countReserve(client.player, gun.type().ammoItem());
        String ammo = mag + " / " + reserve;
        Component mode = FirearmHelper.getMode(gun.stack(), gun.type()).displayName();
        int x = w - 8;
        int y = h - 24;
        g.drawString(client.font, ammo, x - client.font.width(ammo), y, 0xFFFFFF, true);
        String modeStr = mode.getString();
        g.drawString(client.font, modeStr, x - client.font.width(modeStr), y - 10, 0xBBBBBB, true);

        // Прогресс перезарядки (R): полоса + подпись, без необходимости что-то ещё нажимать.
        int rl = FirearmClientHandler.reloadTicksLeft();
        if (rl > 0) {
            int total = Math.max(1, FirearmClientHandler.reloadTotalClient());
            int bw = 40;
            int bx = x - bw;
            int by = y - 22;
            g.fill(bx, by, bx + bw, by + 3, 0x66000000);
            int done = Math.round((1.0F - rl / (float) total) * bw);
            g.fill(bx, by, bx + done, by + 3, 0xFFE8C15A);
            Component rlTxt = Component.translatable("hud.kingsavatar.firearm.reloading");
            g.drawString(client.font, rlTxt, x - client.font.width(rlTxt), by - 10, 0xE8C15A, true);
        }
    }

    private FirearmHud() {}
}
