package com.fabian.kingsavatar.magic;

import com.fabian.kingsavatar.KingsAvatarMod;
import net.minecraft.core.Holder;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.spell_engine.api.spell.Spell;
import net.spell_engine.api.spell.SpellDataComponents;
import net.spell_engine.api.spell.container.SpellContainer;
import net.spell_engine.api.spell.container.SpellContainerHelper;
import net.spell_engine.api.spell.container.SpellContainerTemplates;
import net.spell_engine.api.spell.registry.SpellRegistry;
import net.spell_engine.item.UniversalSpellBookItem;

/**
 * Фабрика ItemStack-книг заклинаний Spell Engine для 24 классов Glory и 1 бесклассового.
 * Каждая книга использует универсальный предмет {@code spell_engine:spell_book} с компонентами:
 * <ul>
 *     <li>{@link SpellDataComponents#SPELL_CONTAINER} — пул заклинаний {@code kingsavatar:spell_book/<class>};</li>
 *     <li>{@link SpellDataComponents#ITEM_MODEL} — модель {@code kingsavatar:item/spell_book/<class>};</li>
 *     <li>{@link DataComponents#ITEM_NAME} — перевод {@code item.kingsavatar.spell_book/<class>}.</li>
 * </ul>
 * Экипируются в слот Trinkets {@code spell/book} и привязываются к заклинаниям за Столом привязки заклинаний.
 */
public final class KingsAvatarSpellBooks {
    private static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, path);
    }

    /** Идентификатор тега/пула книги заклинаний класса. */
    public static ResourceLocation bookPoolId(GloryClass gloryClass) {
        return id("spell_book/" + gloryClass.id());
    }

    /** Идентификатор тега/пула свитков заклинаний класса. */
    public static ResourceLocation scrollPoolId(GloryClass gloryClass) {
        return id("spell_scroll/" + gloryClass.id());
    }

    /** Возвращает универсальный предмет книги Spell Engine ({@code spell_engine:spell_book}). */
    public static Item universalSpellBookItem() {
        return BuiltInRegistries.ITEM.get(UniversalSpellBookItem.ID);
    }

    /**
     * Создаёт готовый ItemStack классовой книги заклинаний (аналогично созданию в Столе привязки Spell Engine).
     */
    public static ItemStack createBookStack(GloryClass gloryClass) {
        Item bookItem = universalSpellBookItem();
        ItemStack stack = new ItemStack(bookItem);
        ResourceLocation poolId = bookPoolId(gloryClass);

        SpellContainer template = SpellContainerTemplates.config.safeValue().spell_book;
        if (template == null) {
            template = SpellContainerTemplates.defaults().spell_book;
        }
        stack.set(SpellDataComponents.SPELL_CONTAINER, template.withBindingPool(poolId));
        stack.set(SpellDataComponents.ITEM_MODEL, UniversalSpellBookItem.modelIdForPool(poolId));

        String translationKey = UniversalSpellBookItem.translationKeyForPool(poolId);
        stack.set(DataComponents.ITEM_NAME, Component.translatable(translationKey));
        return stack;
    }

    /** Префикс пула классовой книги заклинаний. */
    public static final String BOOK_POOL_PREFIX = "kingsavatar:spell_book/";
    /** Класс бесклассовой книги: принимает любые заклинания. */
    public static final String UNSPECIALIZED = "unspecialized";

    /**
     * Пул классовой книги в стеке, либо null, если стек не книга Glory
     * или это бесклассовая книга (ей можно любые заклинания).
     */
    public static String classBookPool(ItemStack stack) {
        if (stack.isEmpty()) {
            return null;
        }
        SpellContainer container = SpellContainerHelper.containerFromItemStack(stack);
        if (container == null) {
            return null;
        }
        String pool = container.pool();
        if (pool == null || !pool.startsWith(BOOK_POOL_PREFIX)) {
            return null;
        }
        String gloryClass = pool.substring(BOOK_POOL_PREFIX.length());
        return gloryClass.equals(UNSPECIALIZED) ? null : pool;
    }

    /** Разрешено ли заклинание классовому пулу книги (тег {@code spell_book/<class>}). */
    public static boolean allowsSpell(Level level, String pool, ResourceLocation spellId) {
        for (Holder<Spell> holder : SpellRegistry.entries(level, pool)) {
            if (holder.is(spellId)) {
                return true;
            }
        }
        return false;
    }

    /** Добавляет все 25 книг заклинаний Glory (24 класса + 1 бесклассовая) во вкладку креатива. */
    public static void addCreativeBooks(CreativeModeTab.Output entries) {
        for (GloryClass gloryClass : GloryClass.values()) {
            entries.accept(createBookStack(gloryClass));
        }
    }

    private KingsAvatarSpellBooks() {}
}
