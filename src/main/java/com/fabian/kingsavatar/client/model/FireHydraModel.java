package com.fabian.kingsavatar.client.model;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.entity.FireHydraEntity;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.resources.ResourceLocation;

/**
 * 3D-модель призванной «Fire Hydra» (Огненная гидра — парящее пламенное существо с тремя головами).
 */
public class FireHydraModel extends EntityModel<FireHydraEntity> {
    public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "fire_hydra"), "main");

    private final ModelPart root;
    private final ModelPart body;
    private final ModelPart centerHead;
    private final ModelPart leftHead;
    private final ModelPart rightHead;

    public FireHydraModel(ModelPart root) {
        this.root = root;
        this.body = root.getChild("body");
        this.centerHead = root.getChild("center_head");
        this.leftHead = root.getChild("left_head");
        this.rightHead = root.getChild("right_head");
    }

    public static LayerDefinition createBodyLayer() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        root.addOrReplaceChild("body",
                CubeListBuilder.create()
                        .texOffs(0, 0).addBox(-4.0F, -4.0F, -4.0F, 8.0F, 8.0F, 8.0F)
                        .texOffs(0, 16).addBox(-2.5F, 4.0F, -2.5F, 5.0F, 4.0F, 5.0F),
                PartPose.offset(0.0F, 14.0F, 0.0F));
        root.addOrReplaceChild("center_head",
                CubeListBuilder.create()
                        .texOffs(24, 0).addBox(-1.5F, -5.0F, -1.5F, 3.0F, 5.0F, 3.0F)
                        .texOffs(24, 8).addBox(-2.5F, -9.0F, -3.5F, 5.0F, 4.0F, 6.0F),
                PartPose.offset(0.0F, 10.0F, -2.0F));
        root.addOrReplaceChild("left_head",
                CubeListBuilder.create()
                        .texOffs(24, 0).addBox(-1.5F, -5.0F, -1.5F, 3.0F, 5.0F, 3.0F)
                        .texOffs(24, 8).addBox(-2.5F, -9.0F, -3.5F, 5.0F, 4.0F, 6.0F),
                PartPose.offsetAndRotation(-5.0F, 11.0F, -1.0F, 0.0F, 0.35F, -0.25F));
        root.addOrReplaceChild("right_head",
                CubeListBuilder.create()
                        .texOffs(24, 0).addBox(-1.5F, -5.0F, -1.5F, 3.0F, 5.0F, 3.0F)
                        .texOffs(24, 8).addBox(-2.5F, -9.0F, -3.5F, 5.0F, 4.0F, 6.0F),
                PartPose.offsetAndRotation(5.0F, 11.0F, -1.0F, 0.0F, -0.35F, 0.25F));
        return LayerDefinition.create(mesh, 64, 32);
    }

    @Override
    public void setupAnim(FireHydraEntity entity, float limbSwing, float limbSwingAmount,
                          float ageInTicks, float netHeadYaw, float headPitch) {
        float bob = (float) Math.sin(ageInTicks * 0.14F) * 0.8F;
        this.body.y = 14.0F + bob;
        float sway = (float) Math.sin(ageInTicks * 0.2F) * 0.12F;
        this.centerHead.y = 10.0F + bob;
        this.centerHead.xRot = sway;
        this.leftHead.y = 11.0F + bob;
        this.leftHead.xRot = -sway;
        this.rightHead.y = 11.0F + bob;
        this.rightHead.xRot = sway;
    }

    @Override
    public void renderToBuffer(PoseStack poseStack, VertexConsumer buffer, int packedLight, int packedOverlay, int color) {
        this.root.render(poseStack, buffer, packedLight, packedOverlay, color);
    }
}
