package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.client.FirearmClientHandler;
import net.minecraft.client.player.AbstractClientPlayer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * Зум при прицеливании (ADS) как в TAC/TACZ: множитель FOV плавно уходит к adsZoom
 * пока удерживается ПКМ с огнестрельным оружием.
 */
@Mixin(AbstractClientPlayer.class)
public abstract class AbstractClientPlayerMixin {

    @Inject(method = "getFieldOfViewModifier", at = @At("RETURN"), cancellable = true)
    private void kingsavatar$adsZoom(CallbackInfoReturnable<Float> cir) {
        float zoom = FirearmClientHandler.adsZoomFactor();
        if (zoom != 1.0F) {
            cir.setReturnValue(cir.getReturnValueF() * zoom);
        }
    }
}
