package com.fabian.kingsavatar.block;

import com.fabian.kingsavatar.item.MyriadManifestationUmbrellaItem;
import com.fabian.kingsavatar.network.ModNetworking;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;

/**
 * Стол механика: открывает экран настройки зонта Lord Grim
 * (назначение клавиш на формы и отключение форм).
 */
public class MechanicsTableBlock extends Block {
    public MechanicsTableBlock(Properties properties) {
        super(properties);
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level,
                                              BlockPos pos, Player player, InteractionHand hand,
                                              BlockHitResult hit) {
        if (stack.getItem() instanceof MyriadManifestationUmbrellaItem) {
            if (!level.isClientSide) {
                ModNetworking.sendOpenTable((ServerPlayer) player);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        return ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos,
                                               Player player, BlockHitResult hit) {
        if (!level.isClientSide) {
            player.displayClientMessage(
                    Component.translatable("message.kingsavatar.mechanics_table.hold_umbrella"), true);
        }
        return InteractionResult.sidedSuccess(level.isClientSide);
    }
}
