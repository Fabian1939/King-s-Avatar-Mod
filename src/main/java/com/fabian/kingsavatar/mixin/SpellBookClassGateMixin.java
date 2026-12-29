package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.magic.KingsAvatarSpellBooks;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.spell_engine.api.spell.container.SpellContainerHelper;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Жёсткий серверный запрет: в классовую книгу Glory нельзя добавить заклинание
 * чужого класса (в том числе из свитка). Бесклассовая книга принимает любые.
 */
@Mixin(SpellContainerHelper.class)
public abstract class SpellBookClassGateMixin {
    @Inject(
            method = "addSpell(Lnet/minecraft/world/level/Level;Lnet/minecraft/resources/ResourceLocation;Lnet/minecraft/world/item/ItemStack;)V",
            at = @At("HEAD"),
            cancellable = true)
    private static void kingsavatar$classGate(Level level, ResourceLocation spellId, ItemStack stack, CallbackInfo ci) {
        String pool = KingsAvatarSpellBooks.classBookPool(stack);
        if (pool != null && !KingsAvatarSpellBooks.allowsSpell(level, pool, spellId)) {
            ci.cancel();
        }
    }
}
