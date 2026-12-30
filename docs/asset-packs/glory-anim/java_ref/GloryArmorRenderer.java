// Glory anim · Java-референс (Fabric 1.21.1, GeckoLib 4.7.x)
// ============================================================================
// БРОНЯ (9 предметов из happy-silver-gear).
//
// В паке броня лежит как обычные item-модели (geo/item/<id>.geo.json, kind="item") —
// они уже отлично работают как «предмет в руке / в инвентаре» через GloryAnimatableItem.
//
// Если нужно, чтобы броня надевалась на игрока и гнулась по ванильным костям:
//   GeoArmorRenderer ищет КОСТИ с именами ванильных частей HumanoidModel:
//       head / body / right_arm / left_arm / right_leg / left_leg
//   (плюс вложенные слои: hat, jacket, right_sleeve, left_sleeve, right_pants, left_pants).
//   Проще всего: взять <id>.geo.json, разложить кубы по этим костям
//   (обычно helmet -> head, chestplate -> body, leggings -> right_leg/left_leg,
//    boots -> right_leg/left_leg) и положить модель под subtype "armor":
//       assets/glorygeo/geo/armor/<id>.geo.json
//       assets/glorygeo/textures/armor/<id>.png
//       assets/glorygeo/animations/armor/<id>.animation.json
//   (то же содержимое, что и в geo/item, поменяется только каталог).
//
// Ниже — минимальный класс-рендерер и подключение.
// ============================================================================
package glory;

import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import software.bernie.geckolib.animatable.GeoItem;
import software.bernie.geckolib.animatable.client.GeoRenderProvider;
import software.bernie.geckolib.renderer.GeoArmorRenderer;
import software.bernie.geckolib.model.DefaultedGeoModel;

import java.util.function.Consumer;

public class GloryArmorItem extends net.minecraft.world.item.ArmorItem implements GeoItem {

    private final String modelId;
    private final software.bernie.geckolib.animatable.instance.AnimatableInstanceCache cache =
            software.bernie.geckolib.util.GeckoLibUtil.createInstanceCache(this);

    public GloryArmorItem(Properties properties, net.minecraft.world.item.ArmorMaterial material,
                          Type type, String modelId) {
        super(material, type, properties);
        this.modelId = modelId;
    }

    public String modelId() {
        return modelId;
    }

    @Override
    public void registerControllers(software.bernie.geckolib.animation.AnimatableManager.ControllerRegistrar controllers) {
        // Надетой броне обычно хватает idle; attack/cast — по триггеру
        controllers.add(new software.bernie.geckolib.animation.AnimationController<>(
                this, "main", 2, state -> state.setAndContinue(
                        software.bernie.geckolib.animation.RawAnimation.begin().thenLoop("idle"))));
    }

    @Override
    public software.bernie.geckolib.animatable.instance.AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }

    @Override
    public void createGeoRenderer(Consumer<GeoRenderProvider> consumer) {
        consumer.accept(new GeoRenderProvider() {
            private GloryArmorRenderer renderer;

            @Override
            public <T extends LivingEntity> HumanoidModel<?> getGeoArmorRenderer(T entity, ItemStack stack,
                                                                                EquipmentSlot slot,
                                                                                HumanoidModel<T> original) {
                if (this.renderer == null) {
                    this.renderer = new GloryArmorRenderer(modelId);
                }
                return this.renderer;
            }
        });
    }
}

/** GeoArmorRenderer с subtype "armor" (geo/armor, textures/armor, animations/armor). */
class GloryArmorRenderer extends GeoArmorRenderer<GloryArmorItem> {

    public GloryArmorRenderer(String modelId) {
        super(new DefaultedGeoModel<GloryArmorItem>(
                net.minecraft.resources.ResourceLocation.fromNamespaceAndPath("glorygeo", modelId)) {
            @Override
            protected String subtype() {
                return "armor";
            }
        });
    }

    // Если в geo-файле кости названы не по-ванильному, сопоставление делается здесь:
    // @Override
    // public void applyBoneVisibilityBySlot(EquipmentSlot currentSlot) { ... }
    //
    // и позиция:
    // @Override
    // protected void applyBoneVisibilityByPart(EquipmentSlot currentSlot, ModelPart currentPart, HumanoidModel<?> model) { ... }
}
