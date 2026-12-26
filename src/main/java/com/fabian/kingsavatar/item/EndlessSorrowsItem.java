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
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.item.ItemStack;

/**
 * «Endless Sorrows» — плащ Windward Formation.
 * Надевается в слот cape из Trinkets и сохраняет защиту, которую давал нагрудник.
 */
public class EndlessSorrowsItem extends TrinketItem {
    public EndlessSorrowsItem(Properties settings) {
        super(settings);
    }

    @Override
    public boolean canEquipFromUse(ItemStack stack, LivingEntity entity) {
        return true;
    }

    @Override
    public Multimap<Holder<Attribute>, AttributeModifier> getModifiers(
            ItemStack stack, SlotReference slot, LivingEntity entity, ResourceLocation slotIdentifier) {
        Multimap<Holder<Attribute>, AttributeModifier> modifiers =
                super.getModifiers(stack, slot, entity, slotIdentifier);

        modifiers.put(Attributes.ARMOR, new AttributeModifier(
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "endless_sorrows_armor"),
                8.0, AttributeModifier.Operation.ADD_VALUE));
        modifiers.put(Attributes.ARMOR_TOUGHNESS, new AttributeModifier(
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "endless_sorrows_toughness"),
                2.0, AttributeModifier.Operation.ADD_VALUE));
        modifiers.put(Attributes.KNOCKBACK_RESISTANCE, new AttributeModifier(
                ResourceLocation.fromNamespaceAndPath(KingsAvatarMod.MOD_ID, "endless_sorrows_knockback"),
                0.05, AttributeModifier.Operation.ADD_VALUE));

        return modifiers;
    }
}
