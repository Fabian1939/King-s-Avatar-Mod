package com.fabian.kingsavatar.client.geo;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemDisplayContext;
import net.minecraft.world.item.ItemStack;
import software.bernie.geckolib.animatable.GeoAnimatable;
import software.bernie.geckolib.renderer.GeoItemRenderer;

/**
 * GeckoLib-рендерер предметов Glory (стволы и прочее). Модель/текстура/анимации
 * берутся из {@link GloryGeoModels#item(String)} по id предмета.
 */
public class GloryGeoItemRenderer<I extends Item & GeoAnimatable> extends GeoItemRenderer<I> {
    public GloryGeoItemRenderer(I item) {
        this(item, BuiltInRegistries.ITEM.getKey(item).getPath());
    }

    /** Модель по имени geo-файла (например форма зонта {@code mmu_<form>}). */
    public GloryGeoItemRenderer(I item, String modelName) {
        super(GloryGeoModels.item(modelName));
    }

    /**
     * GeckoLib 4.7 применяет трансформации только для GUI; в руке/на земле модель
     * рисовалась бы «как есть» (плоская картошка у тела). Применяем display-трансформации
     * пака silvergear (thirdperson/firstperson/ground/fixed/head) сами.
     */
    @Override
    public void renderByItem(ItemStack stack, ItemDisplayContext context, PoseStack pose,
                             MultiBufferSource buffers, int light, int overlay) {
        if (context == ItemDisplayContext.GUI) {
            super.renderByItem(stack, context, pose, buffers, light, overlay);
            return;
        }
        pose.pushPose();
        applyDisplayTransform(context, pose);
        super.renderByItem(stack, context, pose, buffers, light, overlay);
        pose.popPose();
    }

    private static void applyDisplayTransform(ItemDisplayContext context, PoseStack pose) {
        float tx = 0, ty = 0, tz = 0, rx = 0, ry = 0, rz = 0, s = 1;
        switch (context) {
            case THIRD_PERSON_RIGHT_HAND, THIRD_PERSON_LEFT_HAND -> {
                tx = 0; ty = 3; tz = 1; s = 0.55F;
            }
            case FIRST_PERSON_RIGHT_HAND -> {
                tx = 1.13F; ty = 3.2F; tz = 1.13F; ry = -90; rz = 25; s = 0.68F;
            }
            case FIRST_PERSON_LEFT_HAND -> {
                tx = 1.13F; ty = 3.2F; tz = 1.13F; ry = 90; rz = -25; s = 0.68F;
            }
            case GROUND -> {
                ty = 2; s = 0.5F;
            }
            case FIXED -> {
                s = 0.5F;
            }
            case HEAD -> {
                ty = 13; tz = 7; ry = 180; s = 1;
            }
            default -> { }
        }
        pose.translate(tx / 16.0F, ty / 16.0F, tz / 16.0F);
        pose.mulPose(Axis.ZP.rotationDegrees(rz));
        pose.mulPose(Axis.YP.rotationDegrees(ry));
        pose.mulPose(Axis.XP.rotationDegrees(rx));
        pose.scale(s, s, s);
    }
}
