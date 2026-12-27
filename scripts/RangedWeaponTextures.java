import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Текстуры прочего оружия (Dual Swords, Cane, Sceptre, Rifle, Hand Cannon,
 * Automatic Pistol, Magic Staff, Revolvers, Broom).
 * Жезлы/посохи — перекраска ванильных blaze_rod/bone, огнестрел — crossbow,
 * сдвоенные мечи и мётлы — пиксель-арт 16x16.
 */
public class RangedWeaponTextures {
    public static void main(String[] args) throws Exception {
        String rod = args[0], bone = args[1], crossbow = args[2];
        String out = args[3];

        // --- Cane / Magic Staff (посохи) ---
        recolor(rod, out + "/curse_of_destruction.png", pal(40, 20, 70, 110, 60, 160, 190, 150, 235));
        recolor(rod, out + "/ravaging_wind.png", pal(20, 60, 70, 70, 150, 165, 160, 225, 235));

        // --- Sceptre ---
        recolor(bone, out + "/deaths_hand.png", pal(60, 30, 35, 140, 80, 90, 220, 170, 180));
        recolor(bone, out + "/deaths_hand_windward.png", pal(35, 40, 65, 90, 105, 150, 175, 195, 235));

        // --- Rifle / Hand Cannon / Automatic Pistol / Revolvers ---
        recolor(crossbow, out + "/drifting.png", pal(45, 45, 50, 105, 105, 115, 180, 180, 190));
        recolor(crossbow, out + "/flashing_shadow.png", pal(35, 35, 40, 130, 120, 70, 235, 215, 130));
        recolor(crossbow, out + "/devouring_sun.png", pal(75, 25, 15, 185, 85, 45, 250, 190, 120));
        recolor(crossbow, out + "/bright_blossoms_pistol.png", pal(85, 35, 70, 200, 120, 170, 250, 200, 230));
        recolor(crossbow, out + "/hunting_seeker.png", pal(30, 55, 30, 90, 145, 90, 175, 220, 175));
        recolor(crossbow, out + "/shattered_frost.png", pal(55, 75, 95, 140, 185, 215, 235, 248, 255));
        recolor(crossbow, out + "/wildfire.png", pal(85, 35, 15, 210, 115, 50, 255, 200, 130));

        // --- Dual Swords / Broom (рисуем) ---
        write(dualSwords(), out + "/dancing_shadows.png");
        write(broom(pal(30, 70, 45, 90, 160, 110, 175, 230, 190)), out + "/morning_dew.png");
        write(broom(pal(45, 30, 80, 110, 85, 170, 195, 175, 245)), out + "/stardust_extermination.png");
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

    /** Два скрещённых клинка — светлый и тёмный. */
    static BufferedImage dualSwords() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[][] light = {{70, 80, 95}, {150, 170, 195}, {225, 240, 255}};
        int[][] dark = {{25, 25, 30}, {85, 85, 95}, {150, 150, 165}};
        for (int i = 0; i <= 10; i++) {
            // светлый клинок: сверху-слева вниз-вправо
            put(img, 2 + i, 2 + i, light[1]);
            put(img, 3 + i, 2 + i, light[2]);
            // тёмный клинок: сверху-справа вниз-влево
            put(img, 13 - i, 2 + i, dark[1]);
            put(img, 12 - i, 2 + i, dark[2]);
        }
        // гарды
        for (int i = 0; i <= 2; i++) {
            put(img, 11 + i, 12, light[0]);
            put(img, 12, 11 + i, light[0]);
            put(img, 3 - i, 12, dark[0]);
            put(img, 2, 11 + i, dark[0]);
        }
        // рукояти
        put(img, 13, 13, light[0]);
        put(img, 2, 13, dark[0]);
        return img;
    }

    /** Мётла: вертикальная ручка и веер щетины. */
    static BufferedImage broom(int[][] pal) {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        // ручка
        for (int y = 7; y <= 14; y++) {
            put(img, 7, y, pal[0]);
            put(img, 8, y, pal[1]);
        }
        // щетина
        for (int y = 2; y <= 6; y++) {
            int inset = (y == 2) ? 0 : (y == 3 ? 0 : (y == 4 ? 1 : (y == 5 ? 1 : 2)));
            for (int x = 4 + inset; x <= 11 - inset; x++) {
                boolean edge = (x == 4 + inset || x == 11 - inset);
                put(img, x, y, edge ? pal[1] : pal[2]);
            }
        }
        // связка
        for (int x = 5; x <= 10; x++) {
            put(img, x, 6, pal[0]);
        }
        return img;
    }

    static void write(BufferedImage img, String path) throws Exception {
        ImageIO.write(img, "png", new File(path));
        System.out.println("OK " + path);
    }
}
