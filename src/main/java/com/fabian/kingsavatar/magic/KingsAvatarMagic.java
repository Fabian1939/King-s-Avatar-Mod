package com.fabian.kingsavatar.magic;

import net.spell_engine.api.spell.container.SpellContainer;

import java.util.List;

/**
 * Общая точка для магической системы мода.
 *
 * <p>{@link #UNARMED_RESOLVER} — универсальный «резолвер» Spell Engine
 * ({@link SpellContainer.ContentType#ANY} подходит к любому заклинанию). Он подставляется
 * в основной руке, когда там нет собственного резолвера, чтобы заклинания из экипированной
 * книги применялись независимо от оружия (см. {@code SpellContainerSourceMixin}).</p>
 */
public final class KingsAvatarMagic {
    /** Универсальный резолвер: каст из экипированной книги с любым предметом или пустыми руками. */
    public static final SpellContainer UNARMED_RESOLVER =
            new SpellContainer(SpellContainer.ContentType.ANY, "", "", 0, List.of());

    private KingsAvatarMagic() {}
}
