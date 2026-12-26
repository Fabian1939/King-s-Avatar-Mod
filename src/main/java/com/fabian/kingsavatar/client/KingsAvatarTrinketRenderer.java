package com.fabian.kingsavatar.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import dev.emi.trinkets.api.SlotReference;
import dev.emi.trinkets.api.client.TrinketRenderer;
import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.ItemRenderer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.client.resources.model.BakedModel;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemDisplayContext;
import net.minecraft.world.item.ItemStack;

/**
 * Универсальный рендерер аксессуаров Trinkets: рисует модель предмета
 * на соответствующей части тела игрока для каждого используемого слота.
 */
@Environment(EnvType.CLIENT)
public class KingsAvatarTrinketRenderer implements TrinketRenderer {

    @Override
    public void render(ItemStack stack, SlotReference slotReference, EntityModel<? extends LivingEntity> contextModel,
                       PoseStack matrices, MultiBufferSource vertexConsumers, int light, LivingEntity entity,
                       float limbAngle, float limbDistance, float tickDelta, float animationProgress,
                       float headYaw, float headPitch) {
        if (!(entity instanceof AbstractClientPlayer player)) return;
        if (!(contextModel instanceof PlayerModel<?> rawModel)) return;

        @SuppressWarnings("unchecked")
        PlayerModel<AbstractClientPlayer> model = (PlayerModel<AbstractClientPlayer>) rawModel;
        String slotId = slotReference.inventory().getSlotType().getId();

        matrices.pushPose();
        switch (slotId) {
            case "chest/cape" -> {
                // плащ на спине
                TrinketRenderer.translateToChest(matrices, model, player);
                matrices.mulPose(Axis.YP.rotationDegrees(180.0F));
                matrices.translate(0.0F, -0.32F, 0.28F);
                matrices.scale(0.85F, 0.85F, 0.85F);
            }
            case "chest/necklace" -> {
                // ожерелье на груди
                TrinketRenderer.translateToChest(matrices, model, player);
                matrices.translate(0.0F, -0.16F, -0.24F);
                matrices.scale(0.45F, 0.45F, 0.45F);
            }
            case "legs/belt" -> {
                // пояс на поясе
                matrices.mulPose(Axis.YP.rotation(model.body.yRot));
                matrices.translate(0.0F, 0.62F, -0.14F);
                matrices.scale(0.55F, 0.55F, 0.55F);
            }
            case "offhand/ring" -> {
                // кольцо на левой руке
                TrinketRenderer.translateToLeftArm(matrices, model, player);
                matrices.translate(0.0F, -0.16F, 0.0F);
                matrices.scale(0.32F, 0.32F, 0.32F);
            }
            default -> {
                matrices.popPose();
                return;
            }
        }

        ItemRenderer itemRenderer = Minecraft.getInstance().getItemRenderer();
        BakedModel bakedModel = itemRenderer.getModel(stack, player.level(), player, 0);
        itemRenderer.render(stack, ItemDisplayContext.FIXED, false, matrices, vertexConsumers,
                light, OverlayTexture.NO_OVERLAY, bakedModel);
        matrices.popPose();
    }
}
