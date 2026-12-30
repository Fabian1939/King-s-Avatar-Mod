package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.client.geo.GeoAssets;
import com.fabian.kingsavatar.client.geo.GloryGeoItemRenderer;
import com.fabian.kingsavatar.item.FirearmItem;
import net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer;
import org.spongepowered.asm.mixin.Mixin;
import software.bernie.geckolib.animatable.client.GeoRenderProvider;

/**
 * Клиентская сторона GeckoLib для стволов: отдаёт geo-рендерер, когда в ресурсах
 * есть geo-модель ствола. Вынесено в клиентский миксин, чтобы сервер не грузил
 * клиентские классы из сигнатур GeoRenderProvider.
 */
@Mixin(FirearmItem.class)
public abstract class FirearmItemGeoMixin implements GeoRenderProvider {
    @Override
    public BlockEntityWithoutLevelRenderer getGeoItemRenderer() {
        FirearmItem self = (FirearmItem) (Object) this;
        if (GeoAssets.hasItemModel(self.getType().id())) {
            return new GloryGeoItemRenderer<>(self);
        }
        return null;
    }
}
