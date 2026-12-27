package com.fabian.kingsavatar.item;

import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;

/**
 * Базовый класс оружия ближнего боя серебряного уровня
 * (Great Sword, Battle Lance, Glove, Ninjato, Tachi, Short Sword, Scythe,
 * Dagger, Tonfa, Claw). Характеристики уточняются позже.
 */
public class MeleeWeaponItem extends SwordItem {
    public MeleeWeaponItem(Tier tier, Properties properties) {
        super(tier, properties);
    }
}
