package com.fabian.kingsavatar;

import com.fabian.kingsavatar.item.ModCreativeTabs;
import com.fabian.kingsavatar.item.ModItems;
import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class KingsAvatarMod implements ModInitializer {
    public static final String MOD_ID = "kingsavatar";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        ModItems.init();
        ModCreativeTabs.init();

        LOGGER.info("[King's Avatar] Mod initialized. Glory!");
    }
}
