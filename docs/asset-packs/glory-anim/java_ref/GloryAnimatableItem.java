// Glory anim · Java-референс (Fabric 1.21.1, GeckoLib 4.7.x)
// ============================================================================
// 1. Предмет с GeckoLib-моделью (все 95 item-моделей пака: оружие, броня-предметы,
//    книги заклинаний, MMU, мех-бокс, меха-стол-предмет).
//
// Пути (DefaultedItemGeoModel сам подставляет subtype "item"):
//     assets/glorygeo/geo/item/<id>.geo.json
//     assets/glorygeo/textures/item/<id>.png
//     assets/glorygeo/animations/item/<id>.animation.json
// где <id> — поле "id" из glory-anim/index.json (напр. "wall_of_sigh").
//
// ВАЖНО: пути строятся от пространства имён модели — он должен быть "glorygeo",
// а не пространство имён вашего мода (иначе GeckoLib не найдёт файлы).
// ============================================================================
package glory;

import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Level;
import software.bernie.geckolib.animatable.GeoItem;
import software.bernie.geckolib.animatable.client.GeoRenderProvider;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.animation.PlayState;
import software.bernie.geckolib.renderer.GeoItemRenderer;
import software.bernie.geckolib.model.DefaultedItemGeoModel;
import software.bernie.geckolib.util.GeckoLibUtil;

import java.util.function.Consumer;

public class GloryAnimatableItem extends Item implements GeoItem {

    /** id из glory-anim/index.json — он же имя geo/anim/png */
    private final String modelId;

    // три анимации есть у КАЖДОЙ модели пака
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("idle");
    private static final RawAnimation ATTACK = RawAnimation.begin().thenPlay("attack");
    private static final RawAnimation CAST = RawAnimation.begin().thenPlay("cast");

    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    public GloryAnimatableItem(Properties properties, String modelId) {
        super(properties);
        this.modelId = modelId;
    }

    public String modelId() {
        return modelId;
    }

    public ResourceLocation modelLocation() {
        return ResourceLocation.fromNamespaceAndPath("glorygeo", modelId);
    }

    // ---------------------------------------------------------------- анимации
    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "main", 2, state -> state.setAndContinue(IDLE))
                // триггеры, которые можно дёргать с сервера: triggerAnim(entity, instanceId, "main", "attack")
                .triggerableAnim("attack", ATTACK)
                .triggerableAnim("cast", CAST));
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }

    /** Пример: удар — дёрнуть с сервера/клиента. instanceId = GeoItem.getOrAssignId(stack, level) */
    public static void playAttack(GloryAnimatableItem item, ItemStack stack, Level level, Entity entity) {
        long id = GeoItem.getId(stack);                  // или GeoItem.getOrAssignId(stack, serverLevel)
        if (id != Long.MAX_VALUE) {
            item.triggerAnim(entity, id, "main", "attack");
        }
    }

    // ---------------------------------------------------------------- рендер
    @Override
    public void createGeoRenderer(Consumer<GeoRenderProvider> consumer) {
        consumer.accept(new GeoRenderProvider() {
            private GeoItemRenderer<GloryAnimatableItem> renderer;

            @Override
            public net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer getGeoItemRenderer() {
                if (this.renderer == null) {
                    this.renderer = new GeoItemRenderer<>(new DefaultedItemGeoModel<>(modelLocation()));
                    // если нужен авто-глоу по _glow.png: this.renderer.addRenderLayer(new AutoGlowingGeoLayer<>(this.renderer));
                }
                return this.renderer;
            }
        });
    }
}

// ============================================================================
// 2. Регистрация (пример):
//
//   public static final Item WALL_OF_SIGH = Registry.register(BuiltInRegistries.ITEM,
//           ResourceLocation.fromNamespaceAndPath("glory", "wall_of_sigh"),
//           new GloryAnimatableItem(new Item.Properties().stacksTo(1), "wall_of_sigh"));
//
//   // клиент: GeckoLib сам подхватит BEWLR через GeoRenderProvider,
//   // но предмет всё равно должен быть GeoItem (как выше) — иначе рендера не будет.
//
// 3. Замечания по модели:
//   * в geo-файле все кубы лежат в кости "main" (у "root" кубов нет) — этого достаточно
//     для idle/attack/cast, т.к. анимации трекают только "main";
//   * .animation.json: animations{ idle, attack, cast }, loop: true/false — GeckoLib 1.21.1
//     понимает и bool, и строки ("loop" / "hold_on_last_frame" / "play_once");
//   * GeckoLib сам центрирует модель по её bounding box (visible_bounds), поэтому
//     item-модели с "нестандартным" сдвигом (dancing_fire, sixteen_leaves) нормально
//     встают в руку/на землю.
// ============================================================================
