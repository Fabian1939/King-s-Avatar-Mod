package com.fabian.kingsavatar.client.model;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.entity.ArcaneEmitterEntity;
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
 * 3D-модель призванного «Arcane Emitter» (парящий кристалл с орбитальным кольцом).
 */
public class ArcaneEmitterModel extends EntityModel<ArcaneEmitterEntity> {
    public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "arcane_emitter"), "main");

    private final ModelPart root;
    private final ModelPart core;
    private final ModelPart ring;

    public ArcaneEmitterModel(ModelPart root) {
        this.root = root;
        this.core = root.getChild("core");
        this.ring = root.getChild("ring");
    }

    public static LayerDefinition createBodyLayer() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        root.addOrReplaceChild("core",
                CubeListBuilder.create()
                        .texOffs(0, 0).addBox(-3.0F, -3.0F, -3.0F, 6.0F, 6.0F, 6.0F)
                        .texOffs(0, 12).addBox(-2.0F, -5.0F, -2.0F, 4.0F, 10.0F, 4.0F),
                PartPose.offset(0.0F, 8.0F, 0.0F));
        root.addOrReplaceChild("ring",
                CubeListBuilder.create()
                        .texOffs(16, 0).addBox(-5.5F, -1.0F, -5.5F, 11.0F, 2.0F, 2.0F)
                        .texOffs(16, 4).addBox(-5.5F, -1.0F, 3.5F, 11.0F, 2.0F, 2.0F)
                        .texOffs(16, 8).addBox(-5.5F, -1.0F, -3.5F, 2.0F, 2.0F, 7.0F)
                        .texOffs(16, 17).addBox(3.5F, -1.0F, -3.5F, 2.0F, 2.0F, 7.0F),
                PartPose.offset(0.0F, 8.0F, 0.0F));
        return LayerDefinition.create(mesh, 48, 32);
    }

    @Override
    public void setupAnim(ArcaneEmitterEntity entity, float limbSwing, float limbSwingAmount,
                          float ageInTicks, float netHeadYaw, float headPitch) {
        float bob = (float) Math.sin(ageInTicks * 0.18F) * 0.6F;
        this.core.y = 8.0F + bob;
        this.core.yRot = ageInTicks * 0.08F;
        this.ring.y = 8.0F + bob;
        this.ring.yRot = -ageInTicks * 0.12F;
        this.ring.xRot = 0.35F;
    }

    @Override
    public void renderToBuffer(PoseStack poseStack, VertexConsumer buffer, int packedLight, int packedOverlay, int color) {
        this.root.render(poseStack, buffer, packedLight, packedOverlay, color);
    }
}
