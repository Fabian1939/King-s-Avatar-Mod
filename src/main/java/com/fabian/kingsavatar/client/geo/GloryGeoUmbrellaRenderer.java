package com.fabian.kingsavatar.client.geo;

import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import com.fabian.kingsavatar.item.UmbrellaForm;
import net.minecraft.world.item.ItemStack;
import software.bernie.geckolib.model.GeoModel;
import software.bernie.geckolib.renderer.GeoItemRenderer;

import java.util.HashMap;
import java.util.Map;

/**
 * Geo-рендерер зонта Lord Grim: модель выбирается по текущей форме предмета
 * ({@code mmu_<form>.geo.json} из пака glorygeo; закрытая форма —
 * {@code myriad_manifestation_umbrella.geo.json}).
 */
public class GloryGeoUmbrellaRenderer extends GeoItemRenderer<MyriadManifestationUmbrellaItem> {
    private final Map<String, GeoModel<MyriadManifestationUmbrellaItem>> models = new HashMap<>();

    public GloryGeoUmbrellaRenderer(MyriadManifestationUmbrellaItem item) {
        super(GloryGeoModels.item("myriad_manifestation_umbrella"));
    }

    public static String modelName(int form) {
        UmbrellaForm f = UmbrellaForm.byIndex(form);
        return f == UmbrellaForm.CLOSED ? "myriad_manifestation_umbrella" : "mmu_" + f.id();
    }

    @Override
    public GeoModel<MyriadManifestationUmbrellaItem> getGeoModel() {
        ItemStack stack = getCurrentItemStack();
        int form = stack == null ? UmbrellaForm.CLOSED.ordinal()
                : MyriadManifestationUmbrellaItem.getForm(stack);
        String name = modelName(form);
        return models.computeIfAbsent(name, GloryGeoModels::item);
    }
}
