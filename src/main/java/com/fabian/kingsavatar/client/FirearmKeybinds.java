package com.fabian.kingsavatar.client;

import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.client.KeyMapping;
import org.lwjgl.glfw.GLFW;

/** Клавиши огнестрельного оружия в стиле TAC/TACZ: R — перезарядка, B — режим огня. */
public final class FirearmKeybinds {
    public static final KeyMapping RELOAD = new KeyMapping(
            "key.kingsavatar.firearm.reload", GLFW.GLFW_KEY_R, "category.kingsavatar");
    public static final KeyMapping SWITCH_MODE = new KeyMapping(
            "key.kingsavatar.firearm.switch_mode", GLFW.GLFW_KEY_B, "category.kingsavatar");

    public static void init() {
        KeyBindingHelper.registerKeyBinding(RELOAD);
        KeyBindingHelper.registerKeyBinding(SWITCH_MODE);
    }

    private FirearmKeybinds() {}
}
