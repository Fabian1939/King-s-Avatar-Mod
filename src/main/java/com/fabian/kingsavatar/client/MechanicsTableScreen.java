package com.fabian.kingsavatar.client;

import com.fabian.kingsavatar.item.UmbrellaForm;
import com.mojang.blaze3d.platform.InputConstants;
import net.minecraft.ChatFormatting;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import org.lwjgl.glfw.GLFW;

/**
 * Экран стола механика: включение/отключение форм зонта
 * и назначение клавиш прямого вызова форм.
 */
public class MechanicsTableScreen extends Screen {
    private static final int LEFT_ROWS = 7;
    private static final int ROW_HEIGHT = 20;

    /** Форма, для которой ожидается нажатие клавиши, или -1. */
    private int listeningForm = -1;

    public MechanicsTableScreen() {
        super(Component.translatable("screen.kingsavatar.mechanics_table"));
    }

    @Override
    protected void init() {
        int colWidth = this.width / 2 - 12;
        for (int i = 0; i < UmbrellaForm.count(); i++) {
            final int formIndex = i;
            UmbrellaForm form = UmbrellaForm.byIndex(i);
            boolean left = i < LEFT_ROWS;
            int row = left ? i : i - LEFT_ROWS;
            int x = left ? 8 : this.width / 2 + 4;
            int y = 46 + row * ROW_HEIGHT;

            // Вкл/выкл формы.
            addRenderableWidget(Button.builder(toggleLabel(formIndex), button -> {
                        UmbrellaConfig.toggleForm(formIndex);
                        button.setMessage(toggleLabel(formIndex));
                    })
                    .bounds(x, y, 36, 18)
                    .build());

            // Клавиша прямого вызова.
            addRenderableWidget(Button.builder(keyLabel(formIndex), button -> {
                        listeningForm = formIndex;
                        button.setMessage(Component.translatable("screen.kingsavatar.mechanics_table.listening"));
                    })
                    .bounds(x + colWidth - 70, y, 70, 18)
                    .build());
        }
    }

    @Override
    public void render(GuiGraphics graphics, int mouseX, int mouseY, float partialTick) {
        renderBackground(graphics, mouseX, mouseY, partialTick);
        super.render(graphics, mouseX, mouseY, partialTick);

        graphics.drawCenteredString(this.font, this.title, this.width / 2, 16, 0xFFFFFF);

        int colWidth = this.width / 2 - 12;
        for (int i = 0; i < UmbrellaForm.count(); i++) {
            UmbrellaForm form = UmbrellaForm.byIndex(i);
            boolean left = i < LEFT_ROWS;
            int row = left ? i : i - LEFT_ROWS;
            int x = left ? 8 : this.width / 2 + 4;
            int y = 46 + row * ROW_HEIGHT;

            Component name = Component.translatable(form.translationKey());
            int color = UmbrellaConfig.isDisabled(i) ? 0x777777 : 0xFFFFFF;
            graphics.drawString(this.font, name, x + 42, y + 5, color);
            // Галочка у текущей формы-подсказка.
            if (UmbrellaConfig.keyOf(i) > 0) {
                graphics.drawString(this.font, "*", x + colWidth - 76, y + 5, 0x55FF55);
            }
        }

        graphics.drawCenteredString(this.font,
                Component.translatable("screen.kingsavatar.mechanics_table.hint"),
                this.width / 2, this.height - 28, 0xAAAAAA);
        graphics.drawCenteredString(this.font,
                Component.translatable("screen.kingsavatar.mechanics_table.hint2"),
                this.width / 2, this.height - 18, 0xAAAAAA);
    }

    @Override
    public boolean keyPressed(int keyCode, int scanCode, int modifiers) {
        if (listeningForm >= 0) {
            if (keyCode != GLFW.GLFW_KEY_ESCAPE) {
                UmbrellaConfig.setKey(listeningForm, keyCode);
            }
            listeningForm = -1;
            rebuildWidgets();
            return true;
        }
        return super.keyPressed(keyCode, scanCode, modifiers);
    }

    @Override
    public void onClose() {
        UmbrellaConfig.save();
        super.onClose();
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }

    private Component toggleLabel(int form) {
        return Component.translatable(UmbrellaConfig.isDisabled(form)
                ? "screen.kingsavatar.mechanics_table.disabled"
                : "screen.kingsavatar.mechanics_table.enabled");
    }

    private Component keyLabel(int form) {
        int key = UmbrellaConfig.keyOf(form);
        if (key <= 0) {
            return Component.translatable("screen.kingsavatar.mechanics_table.no_key");
        }
        String name = InputConstants.Type.KEYSYM.getOrCreate(key).getDisplayName().getString();
        return Component.translatable("screen.kingsavatar.mechanics_table.key", name);
    }
}
