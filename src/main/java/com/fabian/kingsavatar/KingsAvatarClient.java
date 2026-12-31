package com.fabian.kingsavatar;

import com.fabian.kingsavatar.client.FirearmClientHandler;
import com.fabian.kingsavatar.client.anim.GloryClientAnimHandler;
import com.fabian.kingsavatar.client.geo.GeoAssets;
import com.fabian.kingsavatar.client.geo.GloryGeoEntityRenderer;
import com.fabian.kingsavatar.client.geo.GloryGeoModels;
import com.fabian.kingsavatar.client.FirearmHud;
import com.fabian.kingsavatar.client.FirearmKeybinds;
import com.fabian.kingsavatar.client.KingsAvatarTrinketRenderer;
import com.fabian.kingsavatar.client.UmbrellaClientHandler;
import com.fabian.kingsavatar.client.UmbrellaConfig;
import com.fabian.kingsavatar.client.UmbrellaKeybinds;
import com.fabian.kingsavatar.client.model.ArcaneEmitterModel;
import com.fabian.kingsavatar.client.model.FireHydraModel;
import com.fabian.kingsavatar.client.model.FrostElementalModel;
import com.fabian.kingsavatar.client.renderer.MagicSummonRenderer;
import com.fabian.kingsavatar.entity.GlorySummonedEntity;
import com.fabian.kingsavatar.entity.ModEntities;
import com.fabian.kingsavatar.item.ModItems;
import dev.emi.trinkets.api.client.TrinketRendererRegistry;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.ThrownItemRenderer;
import net.minecraft.client.model.EntityModel;
import java.util.function.Function;

/** Клиентская инициализация: регистрация рендереров аксессуаров, снарядов, призванных существ и клавиш зонта. */
public class KingsAvatarClient implements ClientModInitializer {
    /**
     * Фабрика рендерера призванного существа: geo-модель GeckoLib при наличии ассетов,
     * иначе legacy-модель. Probe выполняется в момент bake рендереров (ресурсы уже загружены).
     */
    private static <T extends GlorySummonedEntity, M extends EntityModel<T>> EntityRendererProvider<T> summonRenderer(
            String name, float shadowRadius, Function<EntityRendererProvider.Context, M> legacyModel) {
        return ctx -> {
            if (GeoAssets.hasEntityModel(name)) {
                return new GloryGeoEntityRenderer<>(ctx, GloryGeoModels.<T>entity(name));
            }
            return new MagicSummonRenderer<>(ctx, legacyModel.apply(ctx), name, shadowRadius);
        };
    }

    @Override
    public void onInitializeClient() {
        KingsAvatarTrinketRenderer renderer = new KingsAvatarTrinketRenderer();
        TrinketRendererRegistry.registerRenderer(ModItems.ENDLESS_SORROWS, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.CONTINUOUS_THUNDER, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.DUST_DAWN, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.SHATTERED_DIVINITY, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.HURRICANE_RING, renderer);

        // Рендерер пуль огнестрельного оружия (отображает текстуру выпущенного патрона).
        EntityRendererRegistry.register(ModEntities.BULLET, ctx -> new ThrownItemRenderer<>(ctx, 0.5F, false));

        // Слои моделей и рендереры призванных магических существ (Arcane Emitter, Fire Hydra, Frost Elemental).
        EntityModelLayerRegistry.registerModelLayer(ArcaneEmitterModel.LAYER_LOCATION, ArcaneEmitterModel::createBodyLayer);
        EntityModelLayerRegistry.registerModelLayer(FireHydraModel.LAYER_LOCATION, FireHydraModel::createBodyLayer);
        EntityModelLayerRegistry.registerModelLayer(FrostElementalModel.LAYER_LOCATION, FrostElementalModel::createBodyLayer);

        // Призванные существа: GeckoLib-модель включается автоматически при наличии geo-ассетов,
        // иначе остаётся старая запечённая модель.
        EntityRendererRegistry.register(ModEntities.ARCANE_EMITTER,
                summonRenderer("arcane_emitter", 0.25F,
                        ctx -> new ArcaneEmitterModel(ctx.bakeLayer(ArcaneEmitterModel.LAYER_LOCATION))));
        EntityRendererRegistry.register(ModEntities.FIRE_HYDRA,
                summonRenderer("fire_hydra", 0.4F,
                        ctx -> new FireHydraModel(ctx.bakeLayer(FireHydraModel.LAYER_LOCATION))));
        EntityRendererRegistry.register(ModEntities.FROST_ELEMENTAL,
                summonRenderer("frost_elemental", 0.4F,
                        ctx -> new FrostElementalModel(ctx.bakeLayer(FrostElementalModel.LAYER_LOCATION))));

        // Зонт Lord Grim: клавиша цикла, конфиг форм и обработчик тика.
        UmbrellaKeybinds.init();
        UmbrellaConfig.load();
        UmbrellaClientHandler.init();

        // Огнестрельное оружие в стиле TAC/TACZ: клавиши, ввод/отдача и HUD.
        FirearmKeybinds.init();
        FirearmClientHandler.init();
        GloryClientAnimHandler.init();
        HudRenderCallback.EVENT.register((graphics, deltaTracker) -> FirearmHud.render(graphics));
    }
}
