package com.fabian.kingsavatar;

import com.fabian.kingsavatar.client.FirearmClientHandler;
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
import com.fabian.kingsavatar.entity.ModEntities;
import com.fabian.kingsavatar.item.ModItems;
import dev.emi.trinkets.api.client.TrinketRendererRegistry;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.renderer.entity.ThrownItemRenderer;

/** Клиентская инициализация: регистрация рендереров аксессуаров, снарядов, призванных существ и клавиш зонта. */
public class KingsAvatarClient implements ClientModInitializer {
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

        EntityRendererRegistry.register(ModEntities.ARCANE_EMITTER,
                ctx -> new MagicSummonRenderer<>(ctx,
                        new ArcaneEmitterModel(ctx.bakeLayer(ArcaneEmitterModel.LAYER_LOCATION)),
                        "arcane_emitter", 0.25F));
        EntityRendererRegistry.register(ModEntities.FIRE_HYDRA,
                ctx -> new MagicSummonRenderer<>(ctx,
                        new FireHydraModel(ctx.bakeLayer(FireHydraModel.LAYER_LOCATION)),
                        "fire_hydra", 0.4F));
        EntityRendererRegistry.register(ModEntities.FROST_ELEMENTAL,
                ctx -> new MagicSummonRenderer<>(ctx,
                        new FrostElementalModel(ctx.bakeLayer(FrostElementalModel.LAYER_LOCATION)),
                        "frost_elemental", 0.4F));

        // Зонт Lord Grim: клавиша цикла, конфиг форм и обработчик тика.
        UmbrellaKeybinds.init();
        UmbrellaConfig.load();
        UmbrellaClientHandler.init();

        // Огнестрельное оружие в стиле TAC/TACZ: клавиши, ввод/отдача и HUD.
        FirearmKeybinds.init();
        FirearmClientHandler.init();
        HudRenderCallback.EVENT.register((graphics, deltaTracker) -> FirearmHud.render(graphics));
    }
}
