package com.fabian.kingsavatar.network;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import com.fabian.kingsavatar.item.UmbrellaForm;
import io.netty.buffer.ByteBuf;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.ChatFormatting;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.chat.Component;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.item.ItemStack;

public final class ModNetworking {

    /** Клиент просит сервер переключить зонт на конкретную форму. */
    public record SetUmbrellaFormPayload(int form) implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<SetUmbrellaFormPayload> TYPE =
                new CustomPacketPayload.Type<>(id("set_umbrella_form"));
        public static final StreamCodec<ByteBuf, SetUmbrellaFormPayload> CODEC =
                ByteBufCodecs.INT.map(SetUmbrellaFormPayload::new, SetUmbrellaFormPayload::form);

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Сервер просит клиента открыть экран стола механика. */
    public record OpenMechanicsTablePayload() implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<OpenMechanicsTablePayload> TYPE =
                new CustomPacketPayload.Type<>(id("open_mechanics_table"));
        public static final StreamCodec<RegistryFriendlyByteBuf, OpenMechanicsTablePayload> CODEC =
                StreamCodec.unit(new OpenMechanicsTablePayload());

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    private static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, path);
    }

    public static void init() {
        PayloadTypeRegistry.playC2S().register(SetUmbrellaFormPayload.TYPE, SetUmbrellaFormPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(OpenMechanicsTablePayload.TYPE, OpenMechanicsTablePayload.CODEC);

        ServerPlayNetworking.registerGlobalReceiver(SetUmbrellaFormPayload.TYPE, (payload, context) ->
                context.server().execute(() -> handleSetForm(context.player(), payload.form())));
    }

    private static void handleSetForm(ServerPlayer player, int form) {
        if (form < 0 || form >= UmbrellaForm.count()) {
            return;
        }
        for (InteractionHand hand : InteractionHand.values()) {
            ItemStack stack = player.getItemInHand(hand);
            if (stack.getItem() instanceof MyriadManifestationUmbrellaItem) {
                MyriadManifestationUmbrellaItem.setForm(stack, form);
                player.displayClientMessage(
                        Component.translatable(UmbrellaForm.byIndex(form).translationKey())
                                .withStyle(ChatFormatting.AQUA), true);
                return;
            }
        }
    }

    public static void sendOpenTable(ServerPlayer player) {
        ServerPlayNetworking.send(player, new OpenMechanicsTablePayload());
    }

    private ModNetworking() {}
}
