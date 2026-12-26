package com.fabian.kingsavatar.item;

import com.fabian.kingsavatar.KingsAvatarMod;
import com.google.common.collect.Multimap;
import dev.emi.trinkets.api.SlotReference;
import dev.emi.trinkets.api.TrinketItem;
import net.minecraft.core.Holder;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.item.ItemStack;

import java.util.function.Consumer;

/**
 * Базовый предмет-аксессуар Trinkets для сета Lord Grim.
 * Бонусы задаются при регистрации предмета через {@link #attribute}.
 */
public class LordGrimTrinketItem extends TrinketItem {
    private final Consumer<Multimap<Holder<Attribute>, AttributeModifier>> modifiers;

    public LordGrimTrinketItem(Properties settings,
                               Consumer<Multimap<Holder<Attribute>, AttributeModifier>> modifiers) {
        super(settings);
        this.modifiers = modifiers;
    }

    @Override
    public boolean canEquipFromUse(ItemStack stack, LivingEntity entity) {
        return true;
    }

    @Override
    public Multimap<Holder<Attribute>, AttributeModifier> getModifiers(
            ItemStack stack, SlotReference slot, LivingEntity entity, ResourceLocation slotIdentifier) {
        Multimap<Holder<Attribute>, AttributeModifier> map = super.getModifiers(stack, slot, entity, slotIdentifier);
        modifiers.accept(map);
        return map;
    }

    /** Создаёт функцию, добавляющую модификатор атрибута к предмету. */
    public static Consumer<Multimap<Holder<Attribute>, AttributeModifier>> attribute(
            Holder<Attribute> attribute, String path, double amount) {
        return map -> map.put(attribute, new AttributeModifier(
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, path),
                amount, AttributeModifier.Operation.ADD_VALUE));
    }
}
