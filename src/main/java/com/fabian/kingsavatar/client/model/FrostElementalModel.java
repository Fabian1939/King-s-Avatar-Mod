package com.fabian.kingsavatar.client.model;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.fabian.kingsavatar.entity.FrostElementalEntity;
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
 * 3D-модель призванного «Frost Elemental» (Морозный элементаль — парящий ледяной дух).
 */
public class FrostElementalModel extends EntityModel<FrostElementalEntity> {
    public static final ModelLayerLocation LAYER_LOCATION = new ModelLayerLocation(
            ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "frost_elemental"), "main");

    private final ModelPart root;
    private final ModelPart torso;
    private final ModelPart head;
    private final ModelPart leftArm;
    private final ModelPart rightArm;

    public FrostElementalModel(ModelPart root) {
        this.root = root;
        this.torso = root.getChild("torso");
        this.head = root.getChild("head");
        this.leftArm = root.getChild("left_arm");
        this.rightArm = root.getChild("right_arm");
    }

    public static LayerDefinition createBodyLayer() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        root.addOrReplaceChild("torso",
                CubeListBuilder.create()
                        .texOffs(0, 0).addBox(-5.0F, -8.0F, -3.0F, 10.0F, 12.0F, 6.0F)
                        .texOffs(0, 18).addBox(-3.0F, 4.0F, -2.0F, 6.0F, 6.0F, 4.0F),
                PartPose.offset(0.0F, 11.0F, 0.0F));
        root.addOrReplaceChild("head",
                CubeListBuilder.create()
                        .texOffs(32, 0).addBox(-3.5F, -7.0F, -3.5F, 7.0F, 7.0F, 7.0F),
                PartPose.offset(0.0F, 3.0F, 0.0F));
        root.addOrReplaceChild("left_arm",
                CubeListBuilder.create()
                        .texOffs(32, 16).addBox(-2.0F, -2.0F, -2.0F, 4.0F, 10.0F, 4.0F),
                PartPose.offsetAndRotation(-7.0F, 5.0F, 0.0F, 0.0F, 0.0F, 0.18F));
        root.addOrReplaceChild("right_arm",
                CubeListBuilder.create()
                        .texOffs(32, 16).addBox(-2.0F, -2.0F, -2.0F, 4.0F, 10.0F, 4.0F),
                PartPose.offsetAndRotation(7.0F, 5.0F, 0.0F, 0.0F, 0.0F, -0.18F));
        return LayerDefinition.create(mesh, 64, 32);
    }

    @Override
    public void setupAnim(FrostElementalEntity entity, float limbSwing, float limbSwingAmount,
                          float ageInTicks, float netHeadYaw, float headPitch) {
        float bob = (float) Math.sin(ageInTicks * 0.12F) * 0.7F;
        this.torso.y = 11.0F + bob;
        this.head.y = 3.0F + bob;
        this.head.yRot = netHeadYaw * ((float) Math.PI / 180.0F);
        this.head.xRot = headPitch * ((float) Math.PI / 180.0F);
        float swing = (float) Math.sin(ageInTicks * 0.15F) * 0.15F;
        this.leftArm.y = 5.0F + bob;
        this.leftArm.xRot = swing;
        this.rightArm.y = 5.0F + bob;
        this.rightArm.xRot = -swing;
    }

    @Override
    public void renderToBuffer(PoseStack poseStack, VertexConsumer buffer, int packedLight, int packedOverlay, int color) {
        this.root.render(poseStack, buffer, packedLight, packedOverlay, color);
    }
}
