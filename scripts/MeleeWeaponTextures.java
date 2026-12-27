import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Текстуры оружия ближнего боя.
 * Мечевые клинки, копья, косы и тонфа — перекраска ванильных текстур;
 * перчатки и когти — пиксель-арт 16x16.
 */
public class MeleeWeaponTextures {
    public static void main(String[] args) throws Exception {
        String sword = args[0], trident = args[1], hoe = args[2], stick = args[3];
        String out = args[4];

        // --- Great Sword / Ninjato / Tachi / Short Sword / Dagger (мечевая форма) ---
        recolor(sword, out + "/rushing_thunder_sword.png", pal(30, 40, 70, 90, 140, 200, 170, 210, 255));
        recolor(sword, out + "/burial_blossoms.png", pal(90, 30, 60, 200, 110, 160, 255, 190, 220));
        recolor(sword, out + "/flame_shadow.png", pal(80, 30, 10, 200, 90, 40, 255, 190, 120));
        recolor(sword, out + "/sixteen_leaves.png", pal(20, 60, 30, 90, 160, 90, 180, 235, 170));
        recolor(sword, out + "/sixteen_nights.png", pal(20, 25, 60, 70, 85, 160, 150, 170, 235));
        recolor(sword, out + "/snow_stripe.png", pal(70, 90, 110, 160, 200, 225, 240, 250, 255));
        recolor(sword, out + "/four_heavenly_wheels.png", pal(80, 60, 20, 180, 140, 60, 250, 215, 130));
        recolor(sword, out + "/ghost_killer_seal.png", pal(20, 50, 50, 60, 120, 120, 150, 210, 200));
        recolor(sword, out + "/heavenly_crimson_lotus.png", pal(70, 10, 20, 170, 40, 60, 240, 120, 140));
        recolor(sword, out + "/divine_chain.png", pal(90, 80, 50, 190, 180, 140, 250, 245, 220));
        recolor(sword, out + "/silent_roar.png", pal(30, 30, 35, 100, 100, 110, 190, 190, 200));

        // --- Battle Lance (копьё) ---
        recolor(trident, out + "/dancing_fire_flowing_flame.png", pal(90, 40, 10, 220, 120, 40, 255, 200, 130));
        recolor(trident, out + "/evil_annihilation.png", pal(50, 15, 60, 130, 50, 170, 200, 140, 240));

        // --- Scythe (коса) ---
        recolor(hoe, out + "/death_savvy.png", pal(35, 30, 45, 110, 95, 130, 190, 170, 215));

        // --- Tonfa (дубинка) ---
        recolor(stick, out + "/flying_drops_tonfa.png", pal(70, 50, 30, 150, 115, 70, 220, 185, 130));

        // --- Glove / Claw (рисуем) ---
        write(glove(pal(70, 80, 110, 150, 170, 210, 220, 235, 255)), out + "/mirrored_moon.png");
        write(glove(pal(80, 35, 15, 200, 100, 50, 255, 190, 130)), out + "/flame_fists.png");
        write(claw(pal(50, 20, 70, 120, 70, 170, 190, 150, 235)), out + "/night_beyond_borders.png");
        write(claw(pal(80, 15, 20, 180, 50, 55, 240, 120, 125)), out + "/blood_vanishing_soul.png");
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

    /** Перчатка (кулак). */
    static BufferedImage glove(int[][] pal) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        for (int y = 4; y <= 11; y++) {
            for (int x = 4; x <= 11; x++) {
                boolean edge = (x == 4 || x == 11 || y == 4 || y == 11);
                int[] c = edge ? pal[2] : (y < 6 ? pal[1] : pal[0]);
                put(img, x, y, c);
            }
        }
        // большой палец
        for (int y = 6; y <= 8; y++) {
            for (int x = 12; x <= 13; x++) {
                put(img, x, y, y == 6 ? pal[2] : pal[1]);
            }
        }
        // манжета
        for (int x = 5; x <= 10; x++) {
            put(img, x, 12, pal[1]);
            put(img, x, 13, pal[0]);
        }
        // костяшки
        for (int x = 5; x <= 10; x++) {
            put(img, x, 5, pal[1]);
        }
        return img;
    }

    /** Когти — три изогнутых лезвия. */
    static BufferedImage claw(int[][] pal) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        // основание
        for (int y = 11; y <= 14; y++) {
            for (int x = 2; x <= 7; x++) {
                put(img, x, y, pal[0]);
            }
        }
        // лезвия (диагонали)
        for (int blade = 0; blade < 3; blade++) {
            for (int i = 0; i < 7; i++) {
                int x = 4 + blade * 3 + i;
                int y = 12 - i;
                put(img, x, y, i < 2 ? pal[1] : pal[2]);
            }
        }
        // блики на кончиках
        put(img, 13, 4, pal[2]);
        put(img, 14, 5, pal[2]);
        return img;
    }

    static void write(BufferedImage img, String path) throws Exception {
        ImageIO.write(img, "png", new File(path));
        System.out.println("OK " + path);
    }
}
