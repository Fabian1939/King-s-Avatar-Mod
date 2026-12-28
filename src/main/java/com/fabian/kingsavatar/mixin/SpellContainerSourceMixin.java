package com.fabian.kingsavatar.mixin;

import com.fabian.kingsavatar.magic.KingsAvatarMagic;
import net.spell_engine.api.spell.container.SpellContainer;
import net.spell_engine.internals.container.SpellContainerSource;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/**
 * Делает каст заклинаний независимым от оружия.
 *
 * <p>В Spell Engine активные заклинания собираются только тогда, когда предмет в основной
 * руке несёт контейнер-«резолвер» ({@code SpellContainerSource.update(PlayerEntity)}:
 * {@code mainHandContainer != null && mainHandContainer.isResolver()}). Из-за этого экипированная
 * книга сама по себе не давала кастовать без магического оружия в руке.</p>
 *
 * <p>Мы подменяем локальную переменную {@code mainHandContainer} (первая сохраняемая переменная
 * типа {@link SpellContainer} в методе {@code update}, ordinal = 0) на универсальный резолвер
 * {@link KingsAvatarMagic#UNARMED_RESOLVER}, если в руке нет собственного резолвера. Тогда
 * заклинания из книги (слот Trinkets {@code spell/book}, оффхенд и т.д.) становятся активными
 * с любым предметом или пустыми руками. Собственные резолверы других модов сохраняются.</p>
 *
 * <p>Миксин не ссылается на классы Minecraft, поэтому refmap не требуется.</p>
 */
@Mixin(SpellContainerSource.class)
public abstract class SpellContainerSourceMixin {

    @ModifyVariable(method = "update", at = @At("STORE"), ordinal = 0)
    private static SpellContainer kingsavatar$unarmedCasting(SpellContainer mainHandContainer) {
        if (mainHandContainer == null || !mainHandContainer.isResolver()) {
            return KingsAvatarMagic.UNARMED_RESOLVER;
        }
        return mainHandContainer;
    }
}
