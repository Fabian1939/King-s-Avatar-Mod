package com.fabian.kingsavatar;

import com.fabian.kingsavatar.block.ModBlocks;
import com.fabian.kingsavatar.entity.ModEntities;
import com.fabian.kingsavatar.item.FirearmHelper;
import com.fabian.kingsavatar.item.ModCreativeTabs;
import com.fabian.kingsavatar.item.ModDataComponents;
import com.fabian.kingsavatar.item.ModItems;
import com.fabian.kingsavatar.magic.effect.ModEffects;
import com.fabian.kingsavatar.network.ModNetworking;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.player.AttackBlockCallback;
import net.fabricmc.fabric.api.event.player.AttackEntityCallback;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class KingsAvatarMod implements ModInitializer {
    public static final String MOD_ID = "kingsavatar";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        ModNetworking.init();
        ModDataComponents.init();
        ModEntities.init();
        ModEffects.init();
        ModBlocks.init();
        ModItems.init();
        ModCreativeTabs.init();

        // Запрещаем ближний бой при удержании огнестрельного оружия или зонта в форме Gatling Gun.
        AttackEntityCallback.EVENT.register((player, world, hand, entity, hitResult) -> {
            if (hand == InteractionHand.MAIN_HAND && FirearmHelper.isFirearmInMainHand(player)) {
                return InteractionResult.FAIL;
            }
            return InteractionResult.PASS;
        });

        // Стволом нельзя ломать блоки (ЛКМ = спуск, как в TAC/TACZ).
        AttackBlockCallback.EVENT.register((player, world, hand, pos, face) -> {
            if (hand == InteractionHand.MAIN_HAND && FirearmHelper.isFirearmInMainHand(player)) {
                return InteractionResult.FAIL;
            }
            return InteractionResult.PASS;
        });

        // Серверный тик стрельбы: спуск/очередь/перезарядка/разброс/отдача.
        ServerTickEvents.END_SERVER_TICK.register(server -> {
            for (ServerPlayer player : FirearmHelper.online()) {
                FirearmHelper.tick(player);
            }
        });

        ServerPlayConnectionEvents.JOIN.register((handler, sender, server) ->
                FirearmHelper.track(handler.player));
        ServerPlayConnectionEvents.DISCONNECT.register((handler, server) ->
                FirearmHelper.forget(handler.player));

        LOGGER.info("[King's Avatar] Mod initialized. Glory!");
    }
}
