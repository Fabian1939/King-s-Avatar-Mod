package com.fabian.kingsavatar;

import com.fabian.kingsavatar.client.KingsAvatarTrinketRenderer;
import com.fabian.kingsavatar.client.UmbrellaClientHandler;
import com.fabian.kingsavatar.client.UmbrellaConfig;
import com.fabian.kingsavatar.client.UmbrellaKeybinds;
import com.fabian.kingsavatar.entity.ModEntities;
import com.fabian.kingsavatar.item.ModItems;
import dev.emi.trinkets.api.client.TrinketRendererRegistry;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.minecraft.client.renderer.entity.ThrownItemRenderer;

/** Клиентская инициализация: регистрация рендереров аксессуаров, снарядов и клавиш зонта. */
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

        // Зонт Lord Grim: клавиша цикла, конфиг форм и обработчик тика.
        UmbrellaKeybinds.init();
        UmbrellaConfig.load();
        UmbrellaClientHandler.init();
    }
}
