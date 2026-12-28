package com.fabian.kingsavatar.network;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.item.FirearmHelper;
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

    /** Клиент нажал спуск (ЛКМ). */
    public record FireStartPayload() implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<FireStartPayload> TYPE =
                new CustomPacketPayload.Type<>(id("fire_start"));
        public static final StreamCodec<ByteBuf, FireStartPayload> CODEC =
                StreamCodec.unit(new FireStartPayload());

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Клиент отпустил спуск. */
    public record FireStopPayload() implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<FireStopPayload> TYPE =
                new CustomPacketPayload.Type<>(id("fire_stop"));
        public static final StreamCodec<ByteBuf, FireStopPayload> CODEC =
                StreamCodec.unit(new FireStopPayload());

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Клиент начал/закончил прицеливание (ПКМ). */
    public record AdsPayload(boolean aiming) implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<AdsPayload> TYPE =
                new CustomPacketPayload.Type<>(id("ads"));
        public static final StreamCodec<ByteBuf, AdsPayload> CODEC =
                ByteBufCodecs.BOOL.map(AdsPayload::new, AdsPayload::aiming);

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Клиент просит перезарядку (R). */
    public record ReloadPayload() implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<ReloadPayload> TYPE =
                new CustomPacketPayload.Type<>(id("reload"));
        public static final StreamCodec<ByteBuf, ReloadPayload> CODEC =
                StreamCodec.unit(new ReloadPayload());

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Клиент просит сменить режим огня (B). */
    public record SwitchFireModePayload() implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<SwitchFireModePayload> TYPE =
                new CustomPacketPayload.Type<>(id("switch_fire_mode"));
        public static final StreamCodec<ByteBuf, SwitchFireModePayload> CODEC =
                StreamCodec.unit(new SwitchFireModePayload());

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Сервер сообщает клиенту кик отдачи (градусы). */
    public record RecoilPayload(float pitch, float yaw) implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<RecoilPayload> TYPE =
                new CustomPacketPayload.Type<>(id("recoil"));
        public static final StreamCodec<ByteBuf, RecoilPayload> CODEC =
                StreamCodec.composite(
                        ByteBufCodecs.FLOAT, RecoilPayload::pitch,
                        ByteBufCodecs.FLOAT, RecoilPayload::yaw,
                        RecoilPayload::new);

        @Override
        public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
            return TYPE;
        }
    }

    /** Сервер сообщает клиенту о попадании (хитмаркер, headshot). */
    public record HitmarkerPayload(boolean headshot) implements CustomPacketPayload {
        public static final CustomPacketPayload.Type<HitmarkerPayload> TYPE =
                new CustomPacketPayload.Type<>(id("hitmarker"));
        public static final StreamCodec<ByteBuf, HitmarkerPayload> CODEC =
                ByteBufCodecs.BOOL.map(HitmarkerPayload::new, HitmarkerPayload::headshot);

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
        PayloadTypeRegistry.playC2S().register(FireStartPayload.TYPE, FireStartPayload.CODEC);
        PayloadTypeRegistry.playC2S().register(FireStopPayload.TYPE, FireStopPayload.CODEC);
        PayloadTypeRegistry.playC2S().register(AdsPayload.TYPE, AdsPayload.CODEC);
        PayloadTypeRegistry.playC2S().register(ReloadPayload.TYPE, ReloadPayload.CODEC);
        PayloadTypeRegistry.playC2S().register(SwitchFireModePayload.TYPE, SwitchFireModePayload.CODEC);
        PayloadTypeRegistry.playS2C().register(OpenMechanicsTablePayload.TYPE, OpenMechanicsTablePayload.CODEC);
        PayloadTypeRegistry.playS2C().register(RecoilPayload.TYPE, RecoilPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(HitmarkerPayload.TYPE, HitmarkerPayload.CODEC);

        ServerPlayNetworking.registerGlobalReceiver(SetUmbrellaFormPayload.TYPE, (payload, context) ->
                context.server().execute(() -> handleSetForm(context.player(), payload.form())));
        ServerPlayNetworking.registerGlobalReceiver(FireStartPayload.TYPE, (payload, context) ->
                context.server().execute(() -> FirearmHelper.onTriggerStart(context.player())));
        ServerPlayNetworking.registerGlobalReceiver(FireStopPayload.TYPE, (payload, context) ->
                context.server().execute(() -> FirearmHelper.onTriggerStop(context.player())));
        ServerPlayNetworking.registerGlobalReceiver(AdsPayload.TYPE, (payload, context) ->
                context.server().execute(() -> FirearmHelper.setAds(context.player(), payload.aiming())));
        ServerPlayNetworking.registerGlobalReceiver(ReloadPayload.TYPE, (payload, context) ->
                context.server().execute(() -> FirearmHelper.startReload(context.player())));
        ServerPlayNetworking.registerGlobalReceiver(SwitchFireModePayload.TYPE, (payload, context) ->
                context.server().execute(() -> FirearmHelper.switchMode(context.player())));
    }

    public static void sendRecoil(ServerPlayer player, float pitch, float yaw) {
        ServerPlayNetworking.send(player, new RecoilPayload(pitch, yaw));
    }

    public static void sendHitmarker(ServerPlayer player, boolean headshot) {
        ServerPlayNetworking.send(player, new HitmarkerPayload(headshot));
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
