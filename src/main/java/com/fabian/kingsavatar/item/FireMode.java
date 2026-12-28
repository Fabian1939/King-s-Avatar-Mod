package com.fabian.kingsavatar.item;

import net.minecraft.network.chat.Component;

/**
 * Режимы огня как в TAC/TACZ: одиночный, автоматический, очередь (burst).
 */
public enum FireMode {
    SEMI("semi", 1),
    AUTO("auto", 1),
    BURST("burst", 3);

    private final String id;
    private final int burstCount;

    FireMode(String id, int burstCount) {
        this.id = id;
        this.burstCount = burstCount;
    }

    public String id() {
        return id;
    }

    /** Сколько выстрелов делает одно нажатие спуска в этом режиме. */
    public int burstCount() {
        return burstCount;
    }

    public Component displayName() {
        return Component.translatable("fire_mode.kingsavatar." + id);
    }

    public static FireMode byId(String id) {
        for (FireMode m : values()) {
            if (m.id.equals(id)) {
                return m;
            }
        }
        return SEMI;
    }
}
