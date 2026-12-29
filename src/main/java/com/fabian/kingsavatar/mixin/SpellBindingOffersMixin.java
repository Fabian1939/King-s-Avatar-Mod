package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.magic.KingsAvatarSpellBooks;
import net.minecraft.core.Holder;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.spell_engine.api.spell.Spell;
import net.spell_engine.api.spell.container.SpellContainer;
import net.spell_engine.api.spell.container.SpellContainerHelper;
import net.spell_engine.api.spell.registry.SpellRegistry;
import net.spell_engine.spellbinding.SpellBinding;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import java.util.List;

/**
 * Стол привязки заклинаний: классовая книга Glory не предлагает заклинания
 * чужого класса из свитка (список предложений пуст). Бесклассовая книга — любые.
 */
@Mixin(SpellBinding.class)
public abstract class SpellBindingOffersMixin {
    @Inject(method = "offersFor", at = @At("HEAD"), cancellable = true)
    private static void kingsavatar$classOffers(Level level, boolean creative, ItemStack first, ItemStack second,
                                                int lapis, CallbackInfoReturnable<SpellBinding.OfferResult> ci) {
        String poolFirst = KingsAvatarSpellBooks.classBookPool(first);
        String poolSecond = KingsAvatarSpellBooks.classBookPool(second);
        String pool;
        ItemStack other;
        if (poolFirst != null) {
            pool = poolFirst;
            other = second;
        } else if (poolSecond != null) {
            pool = poolSecond;
            other = first;
        } else {
            return;
        }
        if (other.isEmpty()) {
            return;
        }
        SpellContainer container = SpellContainerHelper.containerFromItemStack(other);
        if (container == null) {
            return;
        }
        List<Holder<Spell>> allowed = SpellRegistry.entries(level, pool);
        boolean foreign = false;
        List<String> ids = container.spell_ids();
        if (ids != null && !ids.isEmpty()) {
            for (String raw : ids) {
                if (!KingsAvatarSpellBooks.allowsSpell(level, pool, ResourceLocation.parse(raw))) {
                    foreign = true;
                    break;
                }
            }
        } else if (container.pool() != null && !container.pool().isEmpty()) {
            for (Holder<Spell> holder : SpellRegistry.entries(level, container.pool())) {
                if (!allowed.contains(holder)) {
                    foreign = true;
                    break;
                }
            }
        }
        if (foreign) {
            ci.setReturnValue(new SpellBinding.OfferResult(SpellBinding.Mode.SPELL, List.of()));
        }
    }
}
