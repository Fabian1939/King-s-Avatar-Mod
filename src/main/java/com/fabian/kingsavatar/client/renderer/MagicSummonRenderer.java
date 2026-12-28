package com.fabian.kingsavatar.client.renderer;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.Mob;

/**
 * Универсальный рендерер для призванных магических существ (Arcane Emitter, Fire Hydra, Frost Elemental).
 */
public class MagicSummonRenderer<T extends Mob, M extends EntityModel<T>> extends MobRenderer<T, M> {
    private final ResourceLocation texture;

    public MagicSummonRenderer(EntityRendererProvider.Context context, M model, String textureName, float shadowRadius) {
        super(context, model, shadowRadius);
        this.texture = ResourceLocation.fromNamespaceAndPath(
                KingsAvatarMod.MOD_ID, "textures/entity/" + textureName + ".png");
    }

    @Override
    public ResourceLocation getTextureLocation(T entity) {
        return texture;
    }
}
