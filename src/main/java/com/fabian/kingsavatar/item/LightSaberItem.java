package com.fabian.kingsavatar.item;

import net.minecraft.world.item.Item;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;

/**
 * Базовый световой меч (Light Saber) — оружие класса Blade Master / Spellblade.
 * Характеристики берутся из переданного уровня (Tier).
 */
public class LightSaberItem extends SwordItem {
    public LightSaberItem(Tier tier, Properties properties) {
        super(tier, properties);
    }
}
