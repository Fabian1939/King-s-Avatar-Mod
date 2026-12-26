package com.fabian.kingsavatar;

import com.fabian.kingsavatar.client.KingsAvatarTrinketRenderer;
import com.fabian.kingsavatar.item.ModItems;
import dev.emi.trinkets.api.client.TrinketRendererRegistry;
import net.fabricmc.api.ClientModInitializer;

/** Клиентская инициализация: регистрация рендереров аксессуаров. */
public class KingsAvatarClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        KingsAvatarTrinketRenderer renderer = new KingsAvatarTrinketRenderer();
        TrinketRendererRegistry.registerRenderer(ModItems.ENDLESS_SORROWS, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.CONTINUOUS_THUNDER, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.DUST_DAWN, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.SHATTERED_DIVINITY, renderer);
        TrinketRendererRegistry.registerRenderer(ModItems.HURRICANE_RING, renderer);
    }
}
