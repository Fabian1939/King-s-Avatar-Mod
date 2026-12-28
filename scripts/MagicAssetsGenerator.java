import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Генератор ресурсов и данных магической системы King's Avatar Mod:
 * <ul>
 *     <li>25 JSON-заклинаний в {@code data/kingsavatar/spell/} на базе механик Spell Engine;</li>
 *     <li>25 тегов книг ({@code data/kingsavatar/tags/spell/spell_book/}) и 25 тегов свитков ({@code spell_scroll/});</li>
 *     <li>25 моделей и текстур книг + 25 моделей и текстур свитков (по 1 на каждый класс Glory + 1 бесклассовая);</li>
 *     <li>12 3D-моделей и текстур магических снарядов/эффектов Spell Engine;</li>
 *     <li>3 текстуры призванных существ (Arcane Emitter, Fire Hydra, Frost Elemental);</li>
 *     <li>5 иконок статус-эффектов;</li>
 *     <li>теги магического оружия ({@code rpg_series:weapon_type/*}, {@code spell_engine:enchantable/spell_infinity});</li>
 *     <li>полная EN/RU локализация (с сохранением всех существующих ключей).</li>
 * </ul>
 */
public class MagicAssetsGenerator {
    private static final Path RES = Path.of("src/main/resources");
    private static final Path DATA = RES.resolve("data/kingsavatar");
    private static final Path ASSETS = RES.resolve("assets/kingsavatar");

    private record ClassDef(String id, String enName, String ruName, String categoryRu, int colorRgb, List<String> spells) {}

    private static final List<ClassDef> CLASSES = List.of(
            // Mage (Маги)
            new ClassDef("battle_mage", "Tome of the Battle Mage", "Книга Боевого мага", "Боевой маг", 0xB83227,
                    List.of("fire_scorch", "fire_slash", "fire_breath", "frost_shard", "frost_spikes",
                            "frost_shield", "arcane_blast", "arcane_barrage", "arcane_blink")),
            new ClassDef("elementalist", "Tome of the Elementalist", "Книга Элементалиста", "Элементалист", 0x3B7DD8,
                    List.of("fireball", "frostbolt", "arcane_bolt", "fire_blast", "fire_meteor", "fire_storm",
                            "frost_nova", "frost_lance", "frost_blizzard", "arcane_explosion", "arcane_missile", "arcane_beam")),
            new ClassDef("summoner", "Tome of the Summoner", "Книга Призывателя", "Призыватель", 0x2E8B57,
                    List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_barrage", "arcane_evocation",
                            "fire_hydra", "frost_elemental", "frost_shield")),
            new ClassDef("witch", "Tome of the Witch", "Книга Ведьмы", "Ведьма", 0x8E3A9E,
                    List.of("fire_scorch", "fire_blast", "fire_breath", "frost_nova", "frost_spikes",
                            "arcane_missile", "arcane_explosion", "arcane_blink")),

            // Swordsman (Мечники)
            new ClassDef("blade_master", "Tome of the Blade Master", "Книга Мастера клинка", "Мастер клинка", 0x4A90B8,
                    List.of("arcane_bolt", "arcane_blast", "arcane_blink", "fire_slash", "frost_shard", "frost_spikes")),
            new ClassDef("ghostblade", "Tome of the Ghostblade", "Книга Призрачного клинка", "Призрачный клинок", 0x5B3FA8,
                    List.of("arcane_bolt", "arcane_missile", "arcane_barrage", "arcane_blink", "arcane_beam",
                            "arcane_evocation", "frost_nova", "frost_blizzard")),
            new ClassDef("berserker", "Tome of the Berserker", "Книга Берсерка", "Берсерк", 0x9E1B1B,
                    List.of("fireball", "fire_scorch", "fire_blast", "fire_slash", "fire_breath", "fire_storm", "arcane_blast")),
            new ClassDef("spellblade", "Tome of the Spellblade", "Книга Мечника-мага", "Мечник-маг", 0x6A5ACD,
                    List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion", "arcane_blink",
                            "fire_slash", "frost_shard", "frost_lance", "frost_shield")),

            // Gunner (Стрелки)
            new ClassDef("sharpshooter", "Tome of the Sharpshooter", "Книга Снайпера", "Снайпер", 0xC49A2C,
                    List.of("arcane_bolt", "arcane_missile", "arcane_beam", "frostbolt", "frost_lance", "frost_shard")),
            new ClassDef("launcher", "Tome of the Launcher", "Книга Артиллериста", "Артиллерист", 0xD96B27,
                    List.of("fireball", "fire_blast", "fire_meteor", "fire_storm", "fire_breath", "fire_wall",
                            "arcane_explosion", "arcane_barrage")),
            new ClassDef("mechanic", "Tome of the Mechanic", "Книга Механика", "Механик", 0x3C8D99,
                    List.of("arcane_bolt", "arcane_blast", "arcane_barrage", "arcane_beam", "fire_blast",
                            "fire_hydra", "frost_elemental")),
            new ClassDef("spitfire", "Tome of the Spitfire", "Книга Спитфайра", "Спитфайр", 0xCC4422,
                    List.of("fireball", "fire_scorch", "fire_blast", "fire_breath", "fire_slash", "fire_storm",
                            "fire_wall", "fire_meteor", "frost_nova")),

            // Fighter (Бойцы)
            new ClassDef("striker", "Tome of the Striker", "Книга Страйкера", "Страйкер", 0xB85D19,
                    List.of("fire_scorch", "fire_blast", "fire_slash", "fire_breath", "arcane_blast", "arcane_blink")),
            new ClassDef("grappler", "Tome of the Grappler", "Книга Борца", "Борец", 0x4F6D7A,
                    List.of("frost_nova", "frost_spikes", "frost_shield", "fire_slash", "arcane_blast", "arcane_explosion")),
            new ClassDef("brawler", "Tome of the Brawler", "Книга Уличного бойца", "Уличный боец", 0x8B4513,
                    List.of("fireball", "fire_scorch", "fire_blast", "fire_slash", "fire_storm", "frost_shard", "arcane_blast")),
            new ClassDef("qi_master", "Tome of the Qi Master", "Книга Мастера Ци", "Мастер Ци", 0x2B9E8F,
                    List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_beam", "arcane_barrage",
                            "arcane_explosion", "arcane_evocation", "arcane_blink", "frost_shield")),

            // Night Walker (Ночные охотники)
            new ClassDef("assassin", "Tome of the Assassin", "Книга Убийцы", "Убийца", 0x3D2C4D,
                    List.of("arcane_bolt", "arcane_blink", "arcane_blast", "frost_shard", "frost_lance", "fire_slash")),
            new ClassDef("ninja", "Tome of the Ninja", "Книга Ниндзя", "Ниндзя", 0x7A2848,
                    List.of("fireball", "fire_blast", "fire_breath", "fire_slash", "fire_wall", "frost_shard",
                            "frost_spikes", "arcane_blink", "arcane_missile")),
            new ClassDef("thief", "Tome of the Thief", "Книга Вора", "Вор", 0x4B535E,
                    List.of("arcane_bolt", "arcane_blink", "arcane_missile", "frost_shard", "frost_nova", "fire_scorch")),
            new ClassDef("warlock", "Tome of the Warlock", "Книга Чернокнижника", "Чернокнижник", 0x6B1D7A,
                    List.of("arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion", "arcane_beam",
                            "arcane_evocation", "fire_wall", "fire_hydra", "frost_nova", "frost_blizzard", "frost_elemental")),

            // Priest (Священники)
            new ClassDef("cleric", "Tome of the Cleric", "Книга Клерика", "Клерик", 0xD4AF37,
                    List.of("arcane_bolt", "arcane_blast", "arcane_blink", "arcane_evocation",
                            "frost_shield", "frost_nova", "fire_wall")),
            new ClassDef("knight", "Tome of the Knight", "Книга Рыцаря", "Рыцарь", 0x3B6EA5,
                    List.of("frost_shard", "frost_nova", "frost_spikes", "frost_shield", "arcane_blast", "fire_wall")),
            new ClassDef("paladin", "Tome of the Paladin", "Книга Паладина", "Паладин", 0xC9A227,
                    List.of("arcane_bolt", "arcane_blast", "arcane_beam", "arcane_barrage", "arcane_evocation",
                            "frost_shield", "fire_slash", "fire_storm")),
            new ClassDef("exorcist", "Tome of the Exorcist", "Книга Экзорциста", "Экзорцист", 0xA63A50,
                    List.of("arcane_bolt", "arcane_blast", "arcane_explosion", "arcane_beam", "arcane_evocation",
                            "fire_breath", "fire_meteor", "fire_storm", "fire_wall", "fire_hydra", "frost_nova")),

            // Unspecialized (Без специализации / Бесклассовый)
            new ClassDef("unspecialized", "Tome of the Unspecialized", "Бесклассовая книга заклинаний", "Без специализации", 0xD8B44C,
                    List.of(
                            "arcane_bolt", "arcane_blast", "arcane_missile", "arcane_explosion",
                            "arcane_barrage", "arcane_beam", "arcane_blink", "arcane_evocation",
                            "fireball", "fire_scorch", "fire_blast", "fire_breath", "fire_slash",
                            "fire_meteor", "fire_storm", "fire_wall", "fire_hydra",
                            "frost_shard", "frostbolt", "frost_nova", "frost_spikes",
                            "frost_lance", "frost_shield", "frost_blizzard", "frost_elemental"
                    ))
    );

    /** Полное соответствие звуков Wizards -> встроенные звуки Spell Engine / Minecraft (без копирования ARR-ассетов). */
    private static final Map<String, String> SOUND_MAP = Map.ofEntries(
            Map.entry("wizards:arcane_barrage_release", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_beam_casting", "spell_engine:generic_arcane_casting"),
            Map.entry("wizards:arcane_beam_impact", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_beam_release", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_beam_start", "spell_engine:signal_instant_cast"),
            Map.entry("wizards:arcane_blast_impact", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_missile_impact", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_missile_release", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:arcane_emitter_spawn", "spell_engine:bind_spell"),
            Map.entry("wizards:arcane_emitter_despawn", "spell_engine:unbind_spell"),
            Map.entry("wizards:arcane_evocation_casting", "spell_engine:generic_arcane_casting"),
            Map.entry("wizards:arcane_evocation_release", "spell_engine:signal_spell_crit"),
            Map.entry("wizards:arcane_evocation_start", "spell_engine:signal_instant_cast"),
            Map.entry("wizards:arcane_explosion_release", "spell_engine:generic_arcane_release"),
            Map.entry("wizards:fire_breath_casting", "spell_engine:generic_fire_casting"),
            Map.entry("wizards:fire_breath_impact", "spell_engine:generic_fire_impact_1"),
            Map.entry("wizards:fire_breath_release", "spell_engine:generic_fire_release"),
            Map.entry("wizards:fire_breath_start", "spell_engine:generic_fire_ignite"),
            Map.entry("wizards:fire_hydra_ambient", "spell_engine:generic_fire_ignite"),
            Map.entry("wizards:fire_hydra_despawn", "spell_engine:unbind_spell"),
            Map.entry("wizards:fire_hydra_group_spawn", "spell_engine:generic_fire_ignite"),
            Map.entry("wizards:fire_hydra_spawn", "spell_engine:generic_fire_ignite"),
            Map.entry("wizards:fire_meteor_impact", "spell_engine:generic_fire_impact_2"),
            Map.entry("wizards:fire_meteor_release", "spell_engine:generic_fire_release"),
            Map.entry("wizards:fire_scorch_impact", "spell_engine:generic_fire_impact_3"),
            Map.entry("wizards:fire_slash_impact", "spell_engine:generic_fire_impact_1"),
            Map.entry("wizards:fire_slash_release", "spell_engine:generic_fire_release"),
            Map.entry("wizards:fire_slash_travel", "spell_engine:generic_fire_casting"),
            Map.entry("wizards:fire_storm_release", "spell_engine:generic_fire_release"),
            Map.entry("wizards:fire_wall_ignite", "spell_engine:generic_fire_ignite"),
            Map.entry("wizards:fireball_impact", "spell_engine:generic_fire_impact_3"),
            Map.entry("wizards:frost_blizzard_casting", "spell_engine:generic_frost_casting"),
            Map.entry("wizards:frost_elemental_attack", "spell_engine:generic_frost_release"),
            Map.entry("wizards:frost_elemental_death", "spell_engine:unbind_spell"),
            Map.entry("wizards:frost_elemental_despawn", "spell_engine:unbind_spell"),
            Map.entry("wizards:frost_elemental_hurt", "minecraft:entity.blaze.hurt"),
            Map.entry("wizards:frost_elemental_idle", "spell_engine:generic_frost_casting"),
            Map.entry("wizards:frost_elemental_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_elemental_spawn", "spell_engine:generic_frost_casting"),
            Map.entry("wizards:frost_elemental_step", "minecraft:block.glass.step"),
            Map.entry("wizards:frost_lance_casting", "spell_engine:generic_frost_casting"),
            Map.entry("wizards:frost_lance_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_lance_release", "spell_engine:generic_frost_release"),
            Map.entry("wizards:frost_nova_damage_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_nova_effect_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_nova_release", "spell_engine:generic_frost_release"),
            Map.entry("wizards:frost_shard_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_shield_release", "spell_engine:generic_frost_release"),
            Map.entry("wizards:frost_spike_impact", "spell_engine:generic_frost_impact"),
            Map.entry("wizards:frost_spike_release", "spell_engine:generic_frost_release"),
            Map.entry("wizards:frost_spike_spawn", "spell_engine:generic_frost_casting")
    );

    public static void main(String[] args) throws Exception {
        Path refSpellDir = args.length > 0 ? Path.of(args[0]) : Path.of("/tmp/wizards_ref/spell");
        Path refLangDir = args.length > 1 ? Path.of(args[1]) : Path.of("/tmp/wizards_ref");

        generateSpellJsons(refSpellDir);
        generateBookAndScrollTags();
        generateBookAndScrollModelsAndTextures();
        generateProjectileAndEffectModelsAndTextures();
        generateSummonEntityTextures();
        generateMobEffectIcons();
        generateWeaponTags();
        mergeTranslations(refLangDir);

        System.out.println("Magic assets and data generation complete!");
    }

    private static void generateSpellJsons(Path refSpellDir) throws IOException {
        Path outDir = DATA.resolve("spell");
        Files.createDirectories(outDir);

        Pattern wizardsToken = Pattern.compile("wizards:[a-zA-Z0-9_/.-]+");
        Set<String> uniqueSpells = new LinkedHashSet<>();
        for (ClassDef c : CLASSES) {
            uniqueSpells.addAll(c.spells());
        }
        int count = 0;
        for (String spell : uniqueSpells) {
            Path src = refSpellDir.resolve(spell + ".json");
            if (!Files.exists(src)) {
                throw new IllegalStateException("Missing spell source: " + src);
            }
            String raw = Files.readString(src, StandardCharsets.UTF_8);
            Matcher m = wizardsToken.matcher(raw);
            StringBuilder sb = new StringBuilder();
            while (m.find()) {
                String token = m.group();
                String replacement = SOUND_MAP.getOrDefault(token, token.replace("wizards:", "kingsavatar:"));
                m.appendReplacement(sb, Matcher.quoteReplacement(replacement));
            }
            m.appendTail(sb);
            String transformed = sb.toString();
            if (transformed.contains("wizards:")) {
                throw new IllegalStateException("Unreplaced wizards reference in " + spell);
            }
            Files.writeString(outDir.resolve(spell + ".json"), transformed, StandardCharsets.UTF_8);
            count++;
        }
        System.out.println("Generated " + count + " spell JSONs in data/kingsavatar/spell/");
    }

    private static void generateBookAndScrollTags() throws IOException {
        Path bookDir = DATA.resolve("tags/spell/spell_book");
        Path scrollDir = DATA.resolve("tags/spell/spell_scroll");
        Files.createDirectories(bookDir);
        Files.createDirectories(scrollDir);

        for (ClassDef c : CLASSES) {
            String json = buildSpellTagJson(c.spells());
            Files.writeString(bookDir.resolve(c.id() + ".json"), json, StandardCharsets.UTF_8);
            Files.writeString(scrollDir.resolve(c.id() + ".json"), json, StandardCharsets.UTF_8);
        }
        System.out.println("Generated " + CLASSES.size() + " spell_book and spell_scroll tags.");
    }

    private static String buildSpellTagJson(List<String> spells) {
        StringBuilder sb = new StringBuilder();
        sb.append("{\n  \"values\": [\n");
        for (int i = 0; i < spells.size(); i++) {
            sb.append("    {\n      \"id\": \"kingsavatar:").append(spells.get(i))
                    .append("\",\n      \"required\": false\n    }");
            if (i < spells.size() - 1) sb.append(",");
            sb.append("\n");
        }
        sb.append("  ]\n}\n");
        return sb.toString();
    }

    private static void generateBookAndScrollModelsAndTextures() throws IOException {
        Path bookModelDir = ASSETS.resolve("models/item/spell_book");
        Path bookTexDir = ASSETS.resolve("textures/item/spell_book");
        Path scrollModelDir = ASSETS.resolve("models/item/spell_scroll");
        Path scrollTexDir = ASSETS.resolve("textures/item/spell_scroll");
        Files.createDirectories(bookModelDir);
        Files.createDirectories(bookTexDir);
        Files.createDirectories(scrollModelDir);
        Files.createDirectories(scrollTexDir);

        for (ClassDef c : CLASSES) {
            String modelJson = "{\n  \"parent\": \"minecraft:item/generated\",\n  \"textures\": {\n    \"layer0\": \"kingsavatar:item/spell_book/"
                    + c.id() + "\"\n  }\n}\n";
            Files.writeString(bookModelDir.resolve(c.id() + ".json"), modelJson, StandardCharsets.UTF_8);
            ImageIO.write(drawSpellBookIcon(c), "PNG", bookTexDir.resolve(c.id() + ".png").toFile());

            String scrollJson = "{\n  \"parent\": \"minecraft:item/generated\",\n  \"textures\": {\n    \"layer0\": \"kingsavatar:item/spell_scroll/"
                    + c.id() + "\"\n  }\n}\n";
            Files.writeString(scrollModelDir.resolve(c.id() + ".json"), scrollJson, StandardCharsets.UTF_8);
            ImageIO.write(drawSpellScrollIcon(c), "PNG", scrollTexDir.resolve(c.id() + ".png").toFile());
        }
        System.out.println("Generated " + CLASSES.size() + " spell book & scroll models + textures.");
    }

    /** Рисует 16x16 иконку магического гримуара (книги заклинаний) с уникальной палитрой и эмблемой категории. */
    private static BufferedImage drawSpellBookIcon(ClassDef c) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int base = c.colorRgb();
        int dark = darken(base, 0.52);
        int light = lighten(base, 1.35);
        int trim = (c.id().equals("unspecialized")) ? 0xFFE878 : 0xE6C365;
        int trimDark = 0x8F6F28;
        int page = 0xF2EAD3;
        int pageShadow = 0xC9BC9C;
        int outline = 0x1A1418;

        // Страницы (видны справа и снизу под обложкой)
        for (int y = 3; y <= 13; y++) {
            setPx(img, 12, y, (y % 2 == 0) ? page : pageShadow);
        }
        for (int x = 4; x <= 12; x++) {
            setPx(img, x, 14, (x % 2 == 0) ? page : pageShadow);
        }

        // Корешок и основная обложка
        for (int y = 1; y <= 13; y++) {
            for (int x = 2; x <= 11; x++) {
                if (x == 2 || x == 11 || y == 1 || y == 13) {
                    setPx(img, x, y, outline);
                } else if (x == 3) {
                    setPx(img, x, y, dark); // корешок
                } else if (x == 4) {
                    setPx(img, x, y, light); // блик сгиба
                } else {
                    setPx(img, x, y, (y < 4) ? light : ((y > 10) ? dark : base));
                }
            }
        }
        // Внешний контур страниц справа/снизу
        for (int y = 2; y <= 14; y++) setPx(img, 13, y, outline);
        for (int x = 3; x <= 13; x++) setPx(img, x, 15, outline);

        // Золотые уголки обложки и застёжка
        setPx(img, 10, 2, trim);
        setPx(img, 10, 12, trim);
        setPx(img, 5, 2, trim);
        setPx(img, 5, 12, trim);
        // Корешковые полоски
        setPx(img, 3, 3, trimDark);
        setPx(img, 3, 7, trim);
        setPx(img, 3, 11, trimDark);

        // Радужный перелив для бесклассовой книги (UnsPECIALIZED — отсылка к Всеобщему/Тысяче зонтов)
        if (c.id().equals("unspecialized")) {
            int[] rainbow = {0xFF4B4B, 0xFFA534, 0xFFE84D, 0x4BD964, 0x4DB8FF, 0x9B5CFF};
            for (int i = 0; i < rainbow.length; i++) {
                setPx(img, 3, 2 + i * 2, rainbow[i]);
            }
        }

        // Центральный символ категории Glory (x=6..9, y=5..10)
        drawCategoryEmblem(img, c, 6, 5, trim, 0xFFFFFF);
        return img;
    }

    private static void drawCategoryEmblem(BufferedImage img, ClassDef c, int ox, int oy, int gold, int bright) {
        int classIdx = CLASSES.indexOf(c);
        int cat = (classIdx < 4) ? 0 : (classIdx < 8) ? 1 : (classIdx < 12) ? 2
                : (classIdx < 16) ? 3 : (classIdx < 20) ? 4 : (classIdx < 24) ? 5 : 6;
        String[] pattern = switch (cat) {
            case 0 -> new String[]{ // Mage
                    "..X.",
                    ".XXX",
                    "..X.",
                    ".X..",
                    "X..."
            };
            case 1 -> new String[]{ // Swordsman
                    "...B",
                    "..XB",
                    ".XX.",
                    "GX..",
                    "G..."
            };
            case 2 -> new String[]{ // Gunner
                    ".XX.",
                    "X..X",
                    "X.BX",
                    "X..X",
                    ".XX."
            };
            case 3 -> new String[]{ // Fighter
                    ".XX.",
                    "XXXX",
                    "XXXX",
                    ".XX.",
                    ".XX."
            };
            case 4 -> new String[]{ // Night Walker
                    ".XX.",
                    "XX..",
                    "X.B.",
                    "XX..",
                    ".XX."
            };
            case 5 -> new String[]{ // Priest
                    ".BB.",
                    "GGGG",
                    ".BB.",
                    ".GG.",
                    ".GG."
            };
            default -> new String[]{ // Unspecialized
                    "..B.",
                    ".BGB",
                    "BGGG",
                    ".BGB",
                    "..B."
            };
        };
        for (int dy = 0; dy < pattern.length; dy++) {
            for (int dx = 0; dx < pattern[dy].length(); dx++) {
                char ch = pattern[dy].charAt(dx);
                if (ch == 'G') setPx(img, ox + dx, oy + dy, gold);
                else if (ch == 'B') setPx(img, ox + dx, oy + dy, bright);
                else if (ch == 'X') setPx(img, ox + dx, oy + dy, (dy == 0 || dx == 0) ? bright : gold);
            }
        }
    }

    /** Рисует 16x16 иконку свитка заклинаний с цветной лентой и печатью класса. */
    private static BufferedImage drawSpellScrollIcon(ClassDef c) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int ribbon = c.colorRgb();
        int ribbonDark = darken(ribbon, 0.65);
        int parch = 0xF3E5AB;
        int parchDark = 0xD2BA78;
        int wood = 0x8C5A32;
        int woodDark = 0x523218;
        int outline = 0x241A14;

        // Диагональный/вертикальный пергамент
        for (int y = 2; y <= 13; y++) {
            for (int x = 4; x <= 11; x++) {
                if (x == 4 || x == 11 || y == 2 || y == 13) setPx(img, x, y, outline);
                else if (y <= 3 || y >= 12) setPx(img, x, y, wood);
                else if (x == 5 || x == 10) setPx(img, x, y, parchDark);
                else setPx(img, x, y, parch);
            }
        }
        // Валики свитка
        for (int x = 3; x <= 12; x++) {
            setPx(img, x, 2, woodDark);
            setPx(img, x, 13, woodDark);
        }
        // Цветная лента и сургучная печать по центру
        for (int y = 6; y <= 9; y++) {
            setPx(img, 5, y, ribbonDark);
            setPx(img, 6, y, ribbon);
            setPx(img, 7, y, ribbon);
            setPx(img, 8, y, ribbon);
            setPx(img, 9, y, ribbon);
            setPx(img, 10, y, ribbonDark);
        }
        setPx(img, 7, 7, 0xFFF2A8);
        setPx(img, 8, 8, ribbonDark);
        return img;
    }

    private static void generateProjectileAndEffectModelsAndTextures() throws IOException {
        Path projModelDir = ASSETS.resolve("models/spell_projectile");
        Path projTexDir = ASSETS.resolve("textures/spell_projectile");
        Path effModelDir = ASSETS.resolve("models/spell_effect");
        Path effTexDir = ASSETS.resolve("textures/spell_effect");
        Files.createDirectories(projModelDir);
        Files.createDirectories(projTexDir);
        Files.createDirectories(effModelDir);
        Files.createDirectories(effTexDir);

        // 1. Arcane Bolt & Arcane Missile (кристаллические снаряды тайной магии)
        writeModel(projModelDir, "arcane_bolt", singleBoxModel("kingsavatar:spell_projectile/arcane_bolt", 5, 5, 2, 11, 11, 14));
        ImageIO.write(drawGradientTex(16, 16, 0x7A2BE2, 0xF5B8FF), "PNG", projTexDir.resolve("arcane_bolt.png").toFile());

        writeModel(projModelDir, "arcane_missile", layeredDiamondModel("kingsavatar:spell_projectile/arcane_missile"));
        ImageIO.write(drawGradientTex(16, 16, 0x9B30FF, 0xFFFFFF), "PNG", projTexDir.resolve("arcane_missile.png").toFile());

        // 2. Fireball, Fire Blast, Fire Meteor, Fire Slash
        writeModel(projModelDir, "fireball", fireballModel("kingsavatar:spell_projectile/fireball"));
        ImageIO.write(drawGradientTex(16, 16, 0xCC2200, 0xFFE066), "PNG", projTexDir.resolve("fireball.png").toFile());

        writeModel(projModelDir, "fire_blast", fireballModel("kingsavatar:spell_projectile/fire_blast"));
        ImageIO.write(drawGradientTex(16, 16, 0xE63900, 0xFFF3B0), "PNG", projTexDir.resolve("fire_blast.png").toFile());

        writeModel(projModelDir, "fire_meteor", meteorModel("kingsavatar:spell_projectile/fire_meteor"));
        ImageIO.write(drawGradientTex(16, 16, 0x59160B, 0xFF7B1C), "PNG", projTexDir.resolve("fire_meteor.png").toFile());

        writeModel(projModelDir, "fire_slash", crescentModel("kingsavatar:spell_projectile/fire_slash"));
        ImageIO.write(drawGradientTex(16, 16, 0xFF4500, 0xFFEA70), "PNG", projTexDir.resolve("fire_slash.png").toFile());

        // 3. Frostbolt (inner + outer), Frost Shard, Ice Lance
        writeModel(projModelDir, "frostbolt_inner", singleBoxModel("kingsavatar:spell_projectile/frostbolt_inner", 6, 6, 3, 10, 10, 13));
        ImageIO.write(drawGradientTex(16, 16, 0x2B8AE2, 0xE6FAFF), "PNG", projTexDir.resolve("frostbolt_inner.png").toFile());

        writeModel(projModelDir, "frostbolt_outer", singleBoxModel("kingsavatar:spell_projectile/frostbolt_outer", 4, 4, 1, 12, 12, 15));
        ImageIO.write(drawGradientTex(16, 16, 0x66C2FF, 0xC8F0FF), "PNG", projTexDir.resolve("frostbolt_outer.png").toFile());

        writeModel(projModelDir, "frost_shard", crystalShardModel("kingsavatar:spell_projectile/frost_shard"));
        ImageIO.write(drawGradientTex(16, 16, 0x3A9BDC, 0xEEFBFF), "PNG", projTexDir.resolve("frost_shard.png").toFile());

        writeModel(projModelDir, "ice_lance", iceLanceModel("kingsavatar:spell_projectile/ice_lance"));
        ImageIO.write(drawGradientTex(16, 16, 0x2E86C1, 0xE0F7FF), "PNG", projTexDir.resolve("ice_lance.png").toFile());

        // 4. Frost Spikes (spell_effect)
        writeModel(effModelDir, "frost_spike_1", frostSpikeModel("kingsavatar:spell_effect/frost_spikes", 1.0F));
        writeModel(effModelDir, "frost_spike_2", frostSpikeModel("kingsavatar:spell_effect/frost_spikes", 0.85F));
        ImageIO.write(drawGradientTex(16, 16, 0x4FA8E0, 0xEAF9FF), "PNG", effTexDir.resolve("frost_spikes.png").toFile());

        System.out.println("Generated 12 spell projectile/effect models + textures.");
    }

    private static void generateSummonEntityTextures() throws IOException {
        Path entityTexDir = ASSETS.resolve("textures/entity");
        Files.createDirectories(entityTexDir);

        // Arcane Emitter (48x32): фиолетово-золотой парящий кристалл
        BufferedImage emitter = new BufferedImage(48, 32, BufferedImage.TYPE_INT_ARGB);
        fillRect(emitter, 0, 0, 24, 16, 0x8F3DFF);
        fillRect(emitter, 4, 4, 16, 8, 0xE8B8FF);
        fillRect(emitter, 0, 12, 16, 22, 0xB565FF);
        fillRect(emitter, 16, 0, 48, 24, 0xE6C365);
        fillRect(emitter, 18, 2, 46, 22, 0xFFF2B2);
        ImageIO.write(emitter, "PNG", entityTexDir.resolve("arcane_emitter.png").toFile());

        // Fire Hydra (64x32): огненно-чешуйчатая гидра с яркими глазами
        BufferedImage hydra = new BufferedImage(64, 32, BufferedImage.TYPE_INT_ARGB);
        fillRect(hydra, 0, 0, 24, 16, 0xB8250F);
        fillRect(hydra, 2, 2, 22, 14, 0xE85D1A);
        fillRect(hydra, 0, 16, 20, 26, 0x7A160B);
        fillRect(hydra, 24, 0, 38, 8, 0xCC2E12);
        fillRect(hydra, 24, 8, 44, 18, 0xE84C18);
        // Глаза на головах
        fillRect(hydra, 26, 10, 29, 13, 0xFFF059);
        fillRect(hydra, 39, 10, 42, 13, 0xFFF059);
        ImageIO.write(hydra, "PNG", entityTexDir.resolve("fire_hydra.png").toFile());

        // Frost Elemental (64x32): полупрозрачный ледяной кристаллический дух
        BufferedImage frost = new BufferedImage(64, 32, BufferedImage.TYPE_INT_ARGB);
        fillRect(frost, 0, 0, 28, 18, 0x5BB8F0);
        fillRect(frost, 3, 3, 25, 15, 0xB3ECFF);
        fillRect(frost, 0, 18, 20, 28, 0x3D93CC);
        fillRect(frost, 32, 0, 56, 14, 0x80D4FF);
        // Светящиеся ледяные глаза
        fillRect(frost, 35, 5, 39, 8, 0xFFFFFF);
        fillRect(frost, 49, 5, 53, 8, 0xFFFFFF);
        fillRect(frost, 32, 16, 48, 28, 0x4CA6E0);
        ImageIO.write(frost, "PNG", entityTexDir.resolve("frost_elemental.png").toFile());

        System.out.println("Generated 3 summoned entity textures.");
    }

    private static void generateMobEffectIcons() throws IOException {
        Path dir = ASSETS.resolve("textures/mob_effect");
        Files.createDirectories(dir);

        ImageIO.write(drawEffectIcon(0x9B30FF, 0xF0C4FF, "star"), "PNG", dir.resolve("arcane_charge.png").toFile());
        ImageIO.write(drawEffectIcon(0x7B2CBF, 0xFFD166, "flame_star"), "PNG", dir.resolve("arcane_evocation.png").toFile());
        ImageIO.write(drawEffectIcon(0x2980B9, 0xD6F5FF, "shield"), "PNG", dir.resolve("frost_shield.png").toFile());
        ImageIO.write(drawEffectIcon(0x3498DB, 0xA9E2FF, "snowflake"), "PNG", dir.resolve("frost_slowness.png").toFile());
        ImageIO.write(drawEffectIcon(0x1F618D, 0xE8FAFF, "ice_block"), "PNG", dir.resolve("frozen.png").toFile());

        System.out.println("Generated 5 status effect icons.");
    }

    private static BufferedImage drawEffectIcon(int primary, int accent, String shape) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int dark = darken(primary, 0.55);
        for (int y = 0; y < 16; y++) {
            for (int x = 0; x < 16; x++) {
                double dist = Math.hypot(x - 7.5, y - 7.5);
                if (dist <= 7.2) {
                    setPx(img, x, y, dist > 6.1 ? dark : primary);
                }
            }
        }
        switch (shape) {
            case "shield" -> {
                for (int y = 3; y <= 12; y++) {
                    int half = y <= 7 ? 4 : Math.max(1, 12 - y);
                    for (int x = 8 - half; x <= 7 + half; x++) {
                        setPx(img, x, y, (y <= 5 || x == 8 - half) ? accent : lighten(primary, 1.3));
                    }
                }
            }
            case "snowflake" -> {
                for (int i = 3; i <= 12; i++) {
                    setPx(img, i, 7, accent);
                    setPx(img, i, 8, accent);
                    setPx(img, 7, i, accent);
                    setPx(img, 8, i, accent);
                }
                for (int i = 4; i <= 11; i++) {
                    setPx(img, i, i, accent);
                    setPx(img, 15 - i, i, accent);
                }
            }
            case "ice_block" -> {
                for (int y = 3; y <= 12; y++) {
                    for (int x = 3; x <= 12; x++) {
                        boolean border = (x == 3 || x == 12 || y == 3 || y == 12);
                        setPx(img, x, y, border ? accent : lighten(primary, 1.4));
                    }
                }
                for (int i = 5; i <= 9; i++) setPx(img, i, 14 - i, 0xFFFFFF);
            }
            case "flame_star" -> {
                for (int y = 2; y <= 13; y++) {
                    int half = Math.max(1, (y - 1) / 2);
                    if (y > 10) half = Math.max(1, 14 - y);
                    for (int x = 8 - half; x <= 7 + half; x++) {
                        setPx(img, x, y, (x >= 7 && x <= 8 && y >= 6 && y <= 10) ? 0xFFFFFF : accent);
                    }
                }
            }
            default -> { // star
                for (int i = 2; i <= 13; i++) {
                    setPx(img, i, 7, accent);
                    setPx(img, 7, i, accent);
                }
                for (int d = -2; d <= 2; d++) {
                    setPx(img, 7 + d, 7 + d, accent);
                    setPx(img, 7 + d, 7 - d, accent);
                }
                fillRect(img, 6, 6, 10, 10, 0xFFFFFF);
            }
        }
        return img;
    }

    private static void generateWeaponTags() throws IOException {
        Path staffTag = RES.resolve("data/rpg_series/tags/item/weapon_type/damage_staff.json");
        Path wandTag = RES.resolve("data/rpg_series/tags/item/weapon_type/damage_wand.json");
        Path infinityTag = DATA.resolve("tags/item/enchantable/spell_infinity.json");
        Files.createDirectories(staffTag.getParent());
        Files.createDirectories(wandTag.getParent());
        Files.createDirectories(infinityTag.getParent());

        Files.writeString(staffTag, """
                {
                  "replace": false,
                  "values": [
                    "kingsavatar:ravaging_wind",
                    "kingsavatar:blue_river_staff"
                  ]
                }
                """, StandardCharsets.UTF_8);

        Files.writeString(wandTag, """
                {
                  "replace": false,
                  "values": [
                    "kingsavatar:morning_dew",
                    "kingsavatar:stardust_extermination",
                    "kingsavatar:deaths_hand",
                    "kingsavatar:deaths_hand_windward",
                    "kingsavatar:curse_of_destruction"
                  ]
                }
                """, StandardCharsets.UTF_8);

        Files.writeString(infinityTag, """
                {
                  "replace": false,
                  "values": [
                    "kingsavatar:ravaging_wind",
                    "kingsavatar:blue_river_staff",
                    "kingsavatar:morning_dew",
                    "kingsavatar:stardust_extermination",
                    "kingsavatar:deaths_hand",
                    "kingsavatar:deaths_hand_windward",
                    "kingsavatar:curse_of_destruction",
                    "kingsavatar:myriad_manifestation_umbrella"
                  ]
                }
                """, StandardCharsets.UTF_8);

        System.out.println("Generated rpg_series weapon type & spell_infinity item tags.");
    }

    private static void mergeTranslations(Path refLangDir) throws IOException {
        Path enPath = ASSETS.resolve("lang/en_us.json");
        Path ruPath = ASSETS.resolve("lang/ru_ru.json");

        Map<String, String> en = parseFlatJson(Files.readString(enPath, StandardCharsets.UTF_8));
        Map<String, String> ru = parseFlatJson(Files.readString(ruPath, StandardCharsets.UTF_8));

        Map<String, String> wizEn = parseFlatJson(Files.readString(refLangDir.resolve("en_us.json"), StandardCharsets.UTF_8));
        Map<String, String> wizRu = parseFlatJson(Files.readString(refLangDir.resolve("ru_ru.json"), StandardCharsets.UTF_8));

        // 1. Заклинания (25 шт.)
        for (ClassDef c : CLASSES) {
            for (String spell : c.spells()) {
                String enNameKey = "spell.wizards." + spell + ".name";
                String enDescKey = "spell.wizards." + spell + ".description";
                en.put("spell.kingsavatar." + spell + ".name",
                        wizEn.getOrDefault(enNameKey, humanize(spell)));
                en.put("spell.kingsavatar." + spell + ".description",
                        wizEn.getOrDefault(enDescKey, "").replace("wizards:", "kingsavatar:"));
                ru.put("spell.kingsavatar." + spell + ".name",
                        wizRu.getOrDefault(enNameKey, wizEn.getOrDefault(enNameKey, humanize(spell))));
                ru.put("spell.kingsavatar." + spell + ".description",
                        wizRu.getOrDefault(enDescKey, wizEn.getOrDefault(enDescKey, "")).replace("wizards:", "kingsavatar:"));
            }
        }

        // 2. Книги и свитки (25 классовых + 1 бесклассовая = 25 книг, 25 свитков)
        for (ClassDef c : CLASSES) {
            String bookKey = "item.kingsavatar.spell_book/" + c.id();
            String bookDescKey = bookKey + ".spell_binding.description";
            String scrollKey = "item.kingsavatar.spell_scroll/" + c.id();

            en.put(bookKey, c.enName());
            ru.put(bookKey, c.ruName());

            if (c.id().equals("unspecialized")) {
                en.put(bookDescKey,
                        "Unspecialized Spell Book containing all 25 Arcane, Fire, and Frost spells. Bind spells at a Spell Binding Table and equip in the Spell Book trinket slot.");
                ru.put(bookDescKey,
                        "Бесклассовая книга заклинаний, содержащая все 25 заклинаний Тайной магии, Огня и Льда. Привяжите заклинания за Столом привязки и наденьте в слот книги Trinkets.");
            } else {
                en.put(bookDescKey,
                        "Spell Book of the " + c.categoryRu() + " class (" + c.enName().replace("Tome of the ", "")
                                + "). Bind up to " + c.spells().size() + " class spells at a Spell Binding Table and equip in the Spell Book trinket slot.");
                ru.put(bookDescKey,
                        "Книга заклинаний класса «" + c.categoryRu() + "». Привяжите до " + c.spells().size()
                                + " классовых заклинаний за Столом привязки и наденьте в слот книги Trinkets.");
            }

            en.put(scrollKey, c.enName().replace("Tome of the ", "") + " Spell Scroll");
            ru.put(scrollKey, "Свиток заклинаний: " + c.categoryRu());
        }

        // 3. Статус-эффекты (5 шт.)
        Map<String, String[]> effects = new LinkedHashMap<>();
        effects.put("arcane_charge", new String[]{
                "Arcane Charge", "Increases Arcane spell damage dealt.",
                "Мистический заряд", "Повышает урон заклинаний Тайной магии."});
        effects.put("arcane_evocation", new String[]{
                "Evocation", "Increases spell critical strike chance and haste, but increases damage taken by 20%.",
                "Воззвание", "Повышает шанс критического удара и скорость заклинаний, но увеличивает получаемый урон на 20%."});
        effects.put("frost_shield", new String[]{
                "Frost Shield", "Absorbs incoming attacks while active, but reduces movement speed by 35%.",
                "Морозный щит", "Поглощает входящие атаки во время действия, но замедляет передвижение на 35%."});
        effects.put("frost_slowness", new String[]{
                "Frost Slowness", "Reduces movement speed.",
                "Морозное замедление", "Снижает скорость передвижения."});
        effects.put("frozen", new String[]{
                "Frozen", "Prevents movement, is removed upon taking damage, and increases vulnerability to Frost magic.",
                "Заморожен", "Блокирует передвижение, снимается при получении урона и повышает уязвимость к магии мороза."});

        for (var entry : effects.entrySet()) {
            String k = entry.getKey();
            String[] v = entry.getValue();
            en.put("effect.kingsavatar." + k, v[0]);
            en.put("effect.kingsavatar." + k + ".description", v[1]);
            ru.put("effect.kingsavatar." + k, v[2]);
            ru.put("effect.kingsavatar." + k + ".description", v[3]);
        }

        // 4. Призванные существа (3 шт.)
        en.put("entity.kingsavatar.arcane_emitter", "Arcane Emitter");
        ru.put("entity.kingsavatar.arcane_emitter", "Мистический излучатель");
        en.put("entity.kingsavatar.fire_hydra", "Fire Hydra");
        ru.put("entity.kingsavatar.fire_hydra", "Огненная гидра");
        en.put("entity.kingsavatar.frost_elemental", "Frost Elemental");
        ru.put("entity.kingsavatar.frost_elemental", "Морозный элементаль");

        // 5. Подсказка формы Magic Staff у зонта
        en.put("item.kingsavatar.umbrella.magic_staff_hint", "Magic Staff: casts spells from equipped Spell Book");
        ru.put("item.kingsavatar.umbrella.magic_staff_hint", "Магический посох: применяет заклинания из экипированной книги");

        Files.writeString(enPath, writeFlatJson(en), StandardCharsets.UTF_8);
        Files.writeString(ruPath, writeFlatJson(ru), StandardCharsets.UTF_8);
        System.out.println("Merged translations: en_us=" + en.size() + " keys, ru_ru=" + ru.size() + " keys.");
    }

    // ==================== ВСПОМОГАТЕЛЬНЫЕ ГЕНЕРАТОРЫ 3D JSON-МОДЕЛЕЙ ====================

    private static void writeModel(Path dir, String name, String json) throws IOException {
        Files.writeString(dir.resolve(name + ".json"), json, StandardCharsets.UTF_8);
    }

    private static String boxElement(String texKey, int x0, int y0, int z0, int x1, int y1, int z1, String texRef) {
        return """
                {
                  "from": [%d, %d, %d],
                  "to": [%d, %d, %d],
                  "faces": {
                    "north": {"uv": [0, 0, 16, 16], "texture": "%s"},
                    "east":  {"uv": [0, 0, 16, 16], "texture": "%s"},
                    "south": {"uv": [0, 0, 16, 16], "texture": "%s"},
                    "west":  {"uv": [0, 0, 16, 16], "texture": "%s"},
                    "up":    {"uv": [0, 0, 16, 16], "texture": "%s"},
                    "down":  {"uv": [0, 0, 16, 16], "texture": "%s"}
                  }
                }""".formatted(x0, y0, z0, x1, y1, z1, texRef, texRef, texRef, texRef, texRef, texRef);
    }

    private static String wrapModel(String texPath, String... elements) {
        return "{\n  \"textures\": {\n    \"0\": \"" + texPath + "\"\n  },\n  \"elements\": [\n"
                + String.join(",\n", elements)
                + "\n  ]\n}\n";
    }

    private static String singleBoxModel(String texPath, int x0, int y0, int z0, int x1, int y1, int z1) {
        return wrapModel(texPath, boxElement("0", x0, y0, z0, x1, y1, z1, "#0"));
    }

    private static String layeredDiamondModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 6, 4, 4, 10, 12, 12, "#0"),
                boxElement("0", 4, 6, 4, 12, 10, 12, "#0"),
                boxElement("0", 6, 6, 1, 10, 10, 15, "#0"));
    }

    private static String fireballModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 4, 4, 3, 12, 12, 11, "#0"),
                boxElement("0", 5, 5, 11, 11, 11, 15, "#0"));
    }

    private static String meteorModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 3, 3, 2, 13, 13, 11, "#0"),
                boxElement("0", 4, 4, 11, 12, 12, 15, "#0"),
                boxElement("0", 6, 6, 14, 10, 10, 16, "#0"));
    }

    private static String crescentModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 1, 3, 6, 15, 13, 9, "#0"),
                boxElement("0", 3, 1, 7, 13, 15, 8, "#0"));
    }

    private static String crystalShardModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 6, 6, 1, 10, 10, 15, "#0"),
                boxElement("0", 5, 5, 4, 11, 11, 12, "#0"));
    }

    private static String iceLanceModel(String texPath) {
        return wrapModel(texPath,
                boxElement("0", 7, 7, 0, 9, 9, 16, "#0"),
                boxElement("0", 5, 5, 2, 11, 11, 11, "#0"),
                boxElement("0", 6, 6, 11, 10, 10, 15, "#0"));
    }

    private static String frostSpikeModel(String texPath, float scale) {
        int pad = Math.round((1.0F - scale) * 2.0F);
        return wrapModel(texPath,
                boxElement("0", 6 + pad, 0, 6 + pad, 10 - pad, 16, 10 - pad, "#0"),
                boxElement("0", 4 + pad, 0, 6 + pad, 7, 10, 9 - pad, "#0"),
                boxElement("0", 9 - pad, 0, 7, 12 - pad, 11, 10 - pad, "#0"),
                boxElement("0", 7, 0, 3 + pad, 9, 9, 6, "#0"),
                boxElement("0", 7, 0, 10 - pad, 9, 9, 13 - pad, "#0"));
    }

    // ==================== ВСПОМОГАТЕЛЬНЫЕ ГРАФИЧЕСКИЕ И JSON ФУНКЦИИ ====================

    private static BufferedImage drawGradientTex(int w, int h, int darkRgb, int lightRgb) {
        BufferedImage img = new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB);
        for (int y = 0; y < h; y++) {
            for (int x = 0; x < w; x++) {
                double d = Math.hypot((x - w / 2.0) / (w / 2.0), (y - h / 2.0) / (h / 2.0));
                double t = Math.max(0.0, Math.min(1.0, 1.0 - d * 0.85));
                setPx(img, x, y, lerpColor(darkRgb, lightRgb, t));
            }
        }
        return img;
    }

    private static void setPx(BufferedImage img, int x, int y, int rgb) {
        if (x >= 0 && x < img.getWidth() && y >= 0 && y < img.getHeight()) {
            img.setRGB(x, y, 0xFF000000 | (rgb & 0xFFFFFF));
        }
    }

    private static void fillRect(BufferedImage img, int x0, int y0, int x1, int y1, int rgb) {
        for (int y = y0; y < y1; y++) {
            for (int x = x0; x < x1; x++) {
                setPx(img, x, y, rgb);
            }
        }
    }

    private static int lerpColor(int a, int b, double t) {
        int r = (int) Math.round(((a >> 16) & 0xFF) * (1 - t) + ((b >> 16) & 0xFF) * t);
        int g = (int) Math.round(((a >> 8) & 0xFF) * (1 - t) + ((b >> 8) & 0xFF) * t);
        int bl = (int) Math.round((a & 0xFF) * (1 - t) + (b & 0xFF) * t);
        return ((r & 0xFF) << 16) | ((g & 0xFF) << 8) | (bl & 0xFF);
    }

    private static int darken(int rgb, double factor) {
        int r = (int) Math.max(0, Math.min(255, ((rgb >> 16) & 0xFF) * factor));
        int g = (int) Math.max(0, Math.min(255, ((rgb >> 8) & 0xFF) * factor));
        int b = (int) Math.max(0, Math.min(255, (rgb & 0xFF) * factor));
        return (r << 16) | (g << 8) | b;
    }

    private static int lighten(int rgb, double factor) {
        return darken(rgb, factor);
    }

    private static String humanize(String snake) {
        String[] parts = snake.split("_");
        StringBuilder sb = new StringBuilder();
        for (String p : parts) {
            if (!p.isEmpty()) {
                if (!sb.isEmpty()) sb.append(' ');
                sb.append(Character.toUpperCase(p.charAt(0))).append(p.substring(1));
            }
        }
        return sb.toString();
    }

    private static Map<String, String> parseFlatJson(String json) {
        Map<String, String> map = new LinkedHashMap<>();
        Pattern entry = Pattern.compile("\"((?:[^\"\\\\]|\\\\.)*)\"\\s*:\\s*\"((?:[^\"\\\\]|\\\\.)*)\"");
        Matcher m = entry.matcher(json);
        while (m.find()) {
            map.put(unescapeJson(m.group(1)), unescapeJson(m.group(2)));
        }
        return map;
    }

    private static String unescapeJson(String s) {
        return s.replace("\\\"", "\"").replace("\\n", "\n").replace("\\\\", "\\");
    }

    private static String escapeJson(String s) {
        return s.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n");
    }

    private static String writeFlatJson(Map<String, String> map) {
        StringBuilder sb = new StringBuilder();
        sb.append("{\n");
        int i = 0;
        for (var e : map.entrySet()) {
            sb.append("  \"").append(escapeJson(e.getKey())).append("\": \"")
                    .append(escapeJson(e.getValue())).append("\"");
            if (i < map.size() - 1) sb.append(",");
            sb.append("\n");
            i++;
        }
        sb.append("}\n");
        return sb.toString();
    }
}
