package com.fabian.kingsavatar.client.geo;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.packs.resources.ResourceManager;

/**
 * Проверка наличия geo/анимационных ассетов в ресурсах (мод/ресурспак).
 *
 * <p>Паки ассетов живут в собственных неймспейсах: {@code glorygeo} (geo-модели,
 * текстуры и анимации предметов/блоков), {@code gloryanim} (анимации игрока
 * PlayerAnimator). Собственные ассеты мода остаются в {@code kingsavatar}
 * (например geo-модели призванных существ). Если файла нет — проверка возвращает
 * false и мод работает на запечённых моделях паков (silvergear/happygear/...).</p>
 */
public final class GeoAssets {
    public static final String GEO_NAMESPACE = "glorygeo";
    public static final String ANIM_NAMESPACE = "gloryanim";

    public static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, path);
    }

    public static ResourceLocation geoId(String path) {
        return ResourceLocation.fromNamespaceAndPath(GEO_NAMESPACE, path);
    }

    public static ResourceLocation animId(String path) {
        return ResourceLocation.fromNamespaceAndPath(ANIM_NAMESPACE, path);
    }

    private static boolean has(ResourceLocation id) {
        ResourceManager manager = Minecraft.getInstance().getResourceManager();
        return manager.getResource(id).isPresent();
    }

    /** {@code assets/kingsavatar/geo/entity/<name>.geo.json} */
    public static boolean hasEntityModel(String name) {
        return has(id("geo/entity/" + name + ".geo.json"));
    }

    /** {@code assets/glorygeo/geo/item/<name>.geo.json} (или kingsavatar как fallback). */
    public static boolean hasItemModel(String name) {
        return has(itemModelId(name));
    }

    /** Неймспейс/путь geo-модели предмета: сначала glorygeo, затем kingsavatar. */
    public static ResourceLocation itemModelId(String name) {
        ResourceLocation pack = geoId("geo/item/" + name + ".geo.json");
        return has(pack) ? pack : id("geo/item/" + name + ".geo.json");
    }

    /** {@code assets/gloryanim/player_animation/<name>.json} (PlayerAnimator). */
    public static boolean hasPlayerAnimation(String name) {
        return has(playerAnimationId(name));
    }

    /** Неймспейс/путь анимации игрока: сначала gloryanim, затем kingsavatar. */
    public static ResourceLocation playerAnimationId(String name) {
        ResourceLocation pack = animId("player_animation/" + name + ".json");
        return has(pack) ? pack : id("player_animation/" + name + ".json");
    }

    private GeoAssets() {}
}
