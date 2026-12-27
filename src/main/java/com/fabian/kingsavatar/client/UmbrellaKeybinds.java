package com.fabian.kingsavatar.client;

import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.client.KeyMapping;
import org.lwjgl.glfw.GLFW;

/** Клавиши, связанные с зонтом Lord Grim. */
public final class UmbrellaKeybinds {
    /** Циклическая смена формы (по умолчанию G), переназначается в Настройки → Управление. */
    public static final KeyMapping CYCLE_FORM = new KeyMapping(
            "key.kingsavatar.umbrella.cycle_form", GLFW.GLFW_KEY_G, "category.kingsavatar");

    public static void init() {
        KeyBindingHelper.registerKeyBinding(CYCLE_FORM);
    }

    private UmbrellaKeybinds() {}
}
