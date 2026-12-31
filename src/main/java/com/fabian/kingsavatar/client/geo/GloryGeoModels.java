package com.fabian.kingsavatar.client.geo;

import net.minecraft.resources.ResourceLocation;
import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;
import software.bernie.geckolib.model.DefaultedItemGeoModel;

/**
 * Фабрики geo-моделей GeckoLib с конвенционными путями King's Avatar:
 * <ul>
 *     <li>модель: {@code assets/kingsavatar/geo/<entity|item>/<name>.geo.json};</li>
 *     <li>текстура: {@code assets/kingsavatar/textures/<entity|item>/<name>.png};</li>
 *     <li>анимации: {@code assets/kingsavatar/animations/<entity|item>/<name>.animation.json}.</li>
 * </ul>
 * Форматы — Bedrock (Blockbench): geo 1.12.0+, animation 1.8.0+.
 */
public final class GloryGeoModels {
    public static <T extends GeoAnimatable> DefaultedEntityGeoModel<T> entity(String name) {
        return new DefaultedEntityGeoModel<>(GeoAssets.id(name));
    }

    public static <T extends GeoAnimatable> DefaultedItemGeoModel<T> item(String name) {
        // Пак glorygeo несёт geo/текстуры/анимации предметов; kingsavatar — fallback.
        ResourceLocation base = GeoAssets.hasItemModel(name)
                ? GeoAssets.geoId(name) : GeoAssets.id(name);
        return new DefaultedItemGeoModel<>(base);
    }

    private GloryGeoModels() {}
}
