package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.client.geo.GeoAssets;
import com.fabian.kingsavatar.client.geo.GloryGeoItemRenderer;
import com.fabian.kingsavatar.client.geo.GloryGeoUmbrellaRenderer;
import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.animatable.client.GeoRenderProvider;

/**
 * Клиентская сторона GeckoLib для всех предметов мода: отдаёт geo-рендерер,
 * когда в ресурсах есть geo-модель (пак glorygeo). Вынесено в клиентский миксин
 * на {@link Item}, чтобы сервер не грузил клиентские классы из сигнатур
 * {@link GeoRenderProvider}. Зонт получает рендерер с моделью по текущей форме.
 */
@Mixin(Item.class)
public abstract class ItemGeoRendererMixin implements GeoRenderProvider {
    @Override
    public BlockEntityWithoutLevelRenderer getGeoItemRenderer() {
        Item self = (Item) (Object) this;
        if (self instanceof MyriadManifestationUmbrellaItem umbrella) {
            return GeoAssets.hasItemModel("myriad_manifestation_umbrella")
                    ? new GloryGeoUmbrellaRenderer(umbrella) : null;
        }
        if (self instanceof GeoAnimatable) {
            String name = BuiltInRegistries.ITEM.getKey(self).getPath();
            if (GeoAssets.hasItemModel(name)) {
                return renderer(self);
            }
        }
        return null;
    }

    @SuppressWarnings("unchecked")
    private static <I extends Item & GeoAnimatable> BlockEntityWithoutLevelRenderer renderer(Item item) {
        return new GloryGeoItemRenderer<>((I) item);
    }
}
