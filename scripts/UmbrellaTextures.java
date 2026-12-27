import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Текстуры зонта Lord Grim: закрытый зонт + 13 форм,
 * а также текстура блока «стол механика».
 */
public class UmbrellaTextures {
    public static void main(String[] args) throws Exception {
        String sword = args[0], trident = args[1], hoe = args[2];
        String stick = args[3], rod = args[4], crossbow = args[5];
        String itemOut = args[6];
        String blockOut = args[7];

        // --- Формы: перекраска ванильных текстур ---
        recolor(sword, itemOut + "/umbrella_claw.png", pal(50, 20, 60, 110, 60, 140, 180, 140, 220));
        recolor(stick, itemOut + "/umbrella_tonfa.png", pal(70, 50, 30, 150, 115, 70, 220, 185, 130));
        recolor(crossbow, itemOut + "/umbrella_gatling_gun.png", pal(35, 35, 40, 95, 95, 105, 175, 175, 190));
        recolor(rod, itemOut + "/umbrella_magic_staff.png", pal(40, 25, 90, 100, 70, 190, 175, 150, 245));
        recolor(trident, itemOut + "/umbrella_battle_lance.png", pal(60, 65, 75, 140, 150, 165, 215, 225, 240));
        recolor(sword, itemOut + "/umbrella_ninjato.png", pal(25, 25, 30, 80, 80, 90, 145, 145, 160));
        recolor(hoe, itemOut + "/umbrella_war_scythe.png", pal(40, 25, 50, 105, 65, 130, 175, 130, 205));
        recolor(sword, itemOut + "/umbrella_knights_sword.png", pal(85, 65, 25, 185, 145, 65, 250, 220, 140));
        recolor(sword, itemOut + "/umbrella_tachi.png", pal(75, 15, 25, 175, 45, 65, 245, 125, 145));
        recolor(sword, itemOut + "/umbrella_broadsword.png", pal(60, 65, 75, 140, 150, 165, 215, 225, 240));

        // --- Рисованные текстуры ---
        write(dualSwords(), itemOut + "/umbrella_dual_swords.png");
        write(mechanicalBox(), itemOut + "/umbrella_mechanical_box.png");
        write(shieldIcon(), itemOut + "/umbrella_shield.png");
        write(umbrellaIcon(), itemOut + "/umbrella.png");
        write(mechanicsTable(), blockOut + "/mechanics_table.png");
    }

    // --- утилиты ---------------------------------------------------------------

    static int[][] pal(int... rgb) {
        return new int[][]{
                {rgb[0], rgb[1], rgb[2]},
                {rgb[3], rgb[4], rgb[5]},
                {rgb[6], rgb[7], rgb[8]}
        };
    }

    static void recolor(String in, String out, int[][] pal) throws Exception {
        BufferedImage src = ImageIO.read(new File(in));
        int w = src.getWidth(), h = src.getHeight();
        BufferedImage res = new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB);
        for (int y = 0; y < h; y++) {
            for (int x = 0; x < w; x++) {
                int argb = src.getRGB(x, y);
                int a = (argb >>> 24) & 0xFF;
                if (a == 0) continue;
                int r = (argb >> 16) & 0xFF, g = (argb >> 8) & 0xFF, b = argb & 0xFF;
                double lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0;
                int[] c = lum < 0.5
                        ? mix(pal[0], pal[1], lum / 0.5)
                        : mix(pal[1], pal[2], (lum - 0.5) / 0.5);
                res.setRGB(x, y, (a << 24) | (c[0] << 16) | (c[1] << 8) | c[2]);
            }
        }
        write(res, out);
    }

    static int[] mix(int[] a, int[] b, double t) {
        int[] r = new int[3];
        for (int i = 0; i < 3; i++) {
            r[i] = Math.max(0, Math.min(255, (int) (a[i] + (b[i] - a[i]) * t)));
        }
        return r;
    }

    static void put(BufferedImage img, int x, int y, int[] c) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16) return;
        img.setRGB(x, y, 0xFF000000 | (c[0] << 16) | (c[1] << 8) | c[2]);
    }

    /** Закрытый зонт: купол + ручка. */
    static BufferedImage umbrellaIcon() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] canopy = {{45, 35, 95}, {95, 80, 165}, {175, 160, 240}};
        int[] handle = {70, 55, 40};
        // купол
        int[][] rows = {{6, 9}, {5, 10}, {4, 11}, {3, 12}, {3, 12}, {2, 13}};
        for (int i = 0; i < rows.length; i++) {
            int y = 2 + i;
            for (int x = rows[i][0]; x <= rows[i][1]; x++) {
                boolean edge = (x == rows[i][0] || x == rows[i][1]);
                put(img, x, y, edge ? canopy[2] : canopy[1]);
            }
        }
        // спицы
        for (int x = 3; x <= 12; x += 3) {
            put(img, x, 7, canopy[0]);
        }
        // ручка
        for (int y = 8; y <= 13; y++) {
            put(img, 7, y, handle);
            put(img, 8, y, handle);
        }
        put(img, 7, 14, handle);
        put(img, 8, 14, handle);
        return img;
    }

    /** Два скрещённых клинка. */
    static BufferedImage dualSwords() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] light = {{70, 80, 95}, {150, 170, 195}, {225, 240, 255}};
        int[][] dark = {{25, 25, 30}, {85, 85, 95}, {150, 150, 165}};
        for (int i = 0; i <= 10; i++) {
            put(img, 2 + i, 2 + i, light[1]);
            put(img, 3 + i, 2 + i, light[2]);
            put(img, 13 - i, 2 + i, dark[1]);
            put(img, 12 - i, 2 + i, dark[2]);
        }
        for (int i = 0; i <= 2; i++) {
            put(img, 11 + i, 12, light[0]);
            put(img, 12, 11 + i, light[0]);
            put(img, 3 - i, 12, dark[0]);
            put(img, 2, 11 + i, dark[0]);
        }
        put(img, 13, 13, light[0]);
        put(img, 2, 13, dark[0]);
        return img;
    }

    /** Механическая коробка. */
    static BufferedImage mechanicalBox() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] box = {{45, 45, 55}, {100, 100, 115}, {175, 175, 190}};
        for (int y = 4; y <= 12; y++) {
            for (int x = 3; x <= 12; x++) {
                boolean edge = (x == 3 || x == 12 || y == 4 || y == 12);
                put(img, x, y, edge ? box[2] : box[1]);
            }
        }
        // болты
        put(img, 5, 6, box[0]);
        put(img, 10, 6, box[0]);
        put(img, 5, 10, box[0]);
        put(img, 10, 10, box[0]);
        // защёлка
        for (int x = 6; x <= 9; x++) {
            put(img, x, 8, box[0]);
        }
        return img;
    }

    /** Щит-пластина. */
    static BufferedImage shieldIcon() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] steel = {{50, 55, 70}, {115, 125, 145}, {195, 205, 225}};
        for (int y = 3; y <= 12; y++) {
            int inset = (y <= 5) ? 0 : (y - 5) / 2;
            for (int x = 4 + inset; x <= 11 - inset; x++) {
                boolean edge = (x == 4 + inset || x == 11 - inset || y == 3 || y == 12);
                put(img, x, y, edge ? steel[2] : steel[1]);
            }
        }
        // умбон
        for (int y = 7; y <= 8; y++) {
            for (int x = 7; x <= 8; x++) {
                put(img, x, y, steel[0]);
            }
        }
        return img;
    }

    /** Стол механика: деревянная столешница с железной шестернёй. */
    static BufferedImage mechanicsTable() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] wood = {{95, 65, 35}, {135, 95, 55}, {175, 130, 80}};
        int[][] iron = {{60, 60, 70}, {120, 120, 135}, {185, 185, 200}};
        // деревянный фон с досками
        for (int y = 0; y < 16; y++) {
            for (int x = 0; x < 16; x++) {
                int[] shade = ((y / 4) % 2 == 0) ? wood[1] : wood[0];
                put(img, x, y, shade);
            }
        }
        for (int y = 3; y < 16; y += 4) {
            for (int x = 0; x < 16; x++) {
                put(img, x, y, wood[2]);
            }
        }
        // шестерня в центре
        for (int y = 4; y <= 11; y++) {
            for (int x = 4; x <= 11; x++) {
                int dx = x - 7, dy = y - 7;
                int d2 = dx * dx + dy * dy;
                if (d2 <= 12) {
                    boolean tooth = (x == 4 || x == 11 || y == 4 || y == 11);
                    put(img, x, y, tooth ? iron[0] : iron[1]);
                }
            }
        }
        put(img, 7, 7, iron[2]);
        put(img, 8, 7, iron[2]);
        put(img, 7, 8, iron[2]);
        put(img, 8, 8, iron[2]);
        return img;
    }

    static void write(BufferedImage img, String path) throws Exception {
        ImageIO.write(img, "png", new File(path));
        System.out.println("OK " + path);
    }
}
