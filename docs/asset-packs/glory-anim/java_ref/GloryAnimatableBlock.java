// Glory anim · Java-референс (Fabric 1.21.1, GeckoLib 4.7.x)
// ============================================================================
// Блок с GeckoLib-моделью: mechanics_table (id из index.json, kind = "block").
//
// Пути (DefaultedBlockGeoModel, subtype "block"):
//     assets/glorygeo/geo/block/mechanics_table.geo.json
//     assets/glorygeo/textures/block/mechanics_table.png
//     assets/glorygeo/animations/block/mechanics_table.animation.json
// ============================================================================
package glory;

import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.level.block.BaseEntityBlock;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import software.bernie.geckolib.animatable.GeoBlockEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.renderer.GeoBlockRenderer;
import software.bernie.geckolib.model.DefaultedBlockGeoModel;
import software.bernie.geckolib.util.GeckoLibUtil;

public class MechanicsTableBlockEntity extends BlockEntity implements GeoBlockEntity {

    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("idle");
    private static final RawAnimation ATTACK = RawAnimation.begin().thenPlay("attack");
    private static final RawAnimation CAST = RawAnimation.begin().thenPlay("cast");

    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    public MechanicsTableBlockEntity(BlockPos pos, BlockState state) {
        super(ModBlockEntities.MECHANICS_TABLE, pos, state);
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "main", 0, state -> state.setAndContinue(IDLE))
                .triggerableAnim("attack", ATTACK)
                .triggerableAnim("cast", CAST));
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }
}

// --- рендерер -----------------------------------------------------------------
// (клиентская сторона)
class MechanicsTableRenderer extends GeoBlockRenderer<MechanicsTableBlockEntity> {
    public MechanicsTableRenderer(net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider.Context ctx) {
        super(new DefaultedBlockGeoModel<>(
                ResourceLocation.fromNamespaceAndPath("glorygeo", "mechanics_table")));
    }
}
//
// Регистрация рендерера (client init):
//     BlockEntityRendererFactories.register(ModBlockEntities.MECHANICS_TABLE, MechanicsTableRenderer::new);
//
// ВАЖНО: блок должен быть BaseEntityBlock с getRenderShape(...) == RenderShape.ENTITYBLOCK_ANIMATED
// (иначе ванильный рендер нарисует ещё и пустой блок поверх).
//
// Для запуска анимации с сервера:
//     blockEntity.triggerAnim(null, "main", "attack");
// (GeoBlockEntity#triggerAnim(@Nullable Entity, String controllerName, String animName))
