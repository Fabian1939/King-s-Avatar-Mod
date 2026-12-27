package com.fabian.kingsavatar.client;

import com.fabian.kingsavatar.item.UmbrellaForm;
import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.reflect.TypeToken;
import net.fabricmc.loader.api.FabricLoader;

import java.lang.reflect.Type;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/**
 * Клиентская настройка зонта: отключённые формы и клавиши прямого вызова форм.
 * Хранится в config/kingsavatar-umbrella.json.
 */
public final class UmbrellaConfig {
    private static final Gson GSON = new GsonBuilder().setPrettyPrinting().create();
    private static final Path PATH = FabricLoader.getInstance().getConfigDir()
            .resolve("kingsavatar-umbrella.json");

    public static Set<Integer> disabledForms = new HashSet<>();
    public static Map<Integer, Integer> formKeys = new HashMap<>();

    /** Состояние клавиш прямого вызова на прошлом тике (для отслеживания нажатия). */
    private static final Map<Integer, Boolean> KEY_DOWN = new HashMap<>();

    public static void load() {
        try {
            if (Files.exists(PATH)) {
                String json = Files.readString(PATH);
                Data data = GSON.fromJson(json, Data.class);
                if (data != null) {
                    disabledForms = data.disabledForms == null ? new HashSet<>() : new HashSet<>(data.disabledForms);
                    formKeys = data.formKeys == null ? new HashMap<>() : new HashMap<>(data.formKeys);
                }
            }
        } catch (Exception e) {
            com.fabian.kingsavatar.KingsAvatarMod.LOGGER.warn("Failed to load umbrella config", e);
        }
    }

    public static void save() {
        try {
            Data data = new Data();
            data.disabledForms = disabledForms;
            data.formKeys = formKeys;
            Files.createDirectories(PATH.getParent());
            Files.writeString(PATH, GSON.toJson(data));
        } catch (Exception e) {
            com.fabian.kingsavatar.KingsAvatarMod.LOGGER.warn("Failed to save umbrella config", e);
        }
    }

    public static boolean isDisabled(int form) {
        return disabledForms.contains(form);
    }

    public static void toggleForm(int form) {
        if (!disabledForms.remove(form)) {
            disabledForms.add(form);
        }
        save();
    }

    public static void setKey(int form, int key) {
        if (key <= 0) {
            formKeys.remove(form);
        } else {
            formKeys.put(form, key);
        }
        save();
    }

    public static int keyOf(int form) {
        Integer key = formKeys.get(form);
        return key == null ? -1 : key;
    }

    /** Следующая форма цикла с учётом отключённых (0 = закрытый зонт, 1..13 = формы оружия). */
    public static int nextForm(int current) {
        int count = UmbrellaForm.count();
        for (int i = 1; i <= count; i++) {
            int candidate = Math.floorMod(current + i, count);
            if (!isDisabled(candidate)) {
                return candidate;
            }
        }
        return current;
    }

    public static boolean wasDown(int form) {
        return Boolean.TRUE.equals(KEY_DOWN.get(form));
    }

    public static void setDown(int form, boolean down) {
        KEY_DOWN.put(form, down);
    }

    private static final class Data {
        Set<Integer> disabledForms;
        Map<Integer, Integer> formKeys;
    }

    private UmbrellaConfig() {}
}
