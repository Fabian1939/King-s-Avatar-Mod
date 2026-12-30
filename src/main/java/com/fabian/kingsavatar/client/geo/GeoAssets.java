package com.fabian.kingsavatar.client.geo;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;

/**
 * Проверка наличия geo-ассетов в ресурсах (мод/ресурспак).
 *
 * <p>Пока модели/текстуры/анимации не присланы, все проверки возвращают false и мод
 * работает на старых запечённых моделях. Как только файлы появляются в ресурсах —
 * включается GeckoLib-пайплайн без правок кода.</p>
 */
public final class GeoAssets {
    public static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, path);
    }

    private static boolean has(ResourceLocation id) {
        ResourceManager manager = Minecraft.getInstance().getResourceManager();
        return manager.getResource(id).isPresent();
    }

    /** {@code assets/kingsavatar/geo/entity/<name>.geo.json} */
    public static boolean hasEntityModel(String name) {
        return has(id("geo/entity/" + name + ".geo.json"));
    }

    /** {@code assets/kingsavatar/geo/item/<name>.geo.json} */
    public static boolean hasItemModel(String name) {
        return has(id("geo/item/" + name + ".geo.json"));
    }

    /** {@code assets/kingsavatar/player_animation/<name>.json} (PlayerAnimator). */
    public static boolean hasPlayerAnimation(String name) {
        return has(id("player_animation/" + name + ".json"));
    }

    private GeoAssets() {}
}
