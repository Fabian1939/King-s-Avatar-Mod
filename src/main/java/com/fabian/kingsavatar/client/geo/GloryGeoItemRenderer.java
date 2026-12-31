package com.fabian.kingsavatar.client.geo;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.Item;
import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.renderer.GeoItemRenderer;

/**
 * GeckoLib-рендерер предметов Glory (стволы и прочее). Модель/текстура/анимации
 * берутся из {@link GloryGeoModels#item(String)} по id предмета.
 */
public class GloryGeoItemRenderer<I extends Item & GeoAnimatable> extends GeoItemRenderer<I> {
    public GloryGeoItemRenderer(I item) {
        this(item, BuiltInRegistries.ITEM.getKey(item).getPath());
    }

    /** Модель по имени geo-файла (например форма зонта {@code mmu_<form>}). */
    public GloryGeoItemRenderer(I item, String modelName) {
        super(GloryGeoModels.item(modelName));
    }
}
