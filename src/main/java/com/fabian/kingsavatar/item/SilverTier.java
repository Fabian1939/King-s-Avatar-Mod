package com.fabian.kingsavatar.item;

import net.minecraft.tags.BlockTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.crafting.Ingredient;
import net.minecraft.world.level.block.Block;

/**
 * Серебряный уровень оружия (Light Saber и другие серебряные клинки):
 * прочность и урон выше алмазного клинка.
 */
public final class SilverTier implements Tier {
    public static final SilverTier INSTANCE = new SilverTier();
    public static final int DURABILITY = 2031;

    @Override
    public int getUses() {
        return DURABILITY;
    }

    @Override
    public float getSpeed() {
        return 8.0F;
    }

    @Override
    public float getAttackDamageBonus() {
        return 4.0F;
    }

    @Override
    public TagKey<Block> getIncorrectBlocksForDrops() {
        return BlockTags.INCORRECT_FOR_DIAMOND_TOOL;
    }

    @Override
    public int getEnchantmentValue() {
        return 18;
    }

    @Override
    public Ingredient getRepairIngredient() {
        return Ingredient.of(Items.IRON_INGOT);
    }
}
