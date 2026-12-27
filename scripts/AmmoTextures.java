import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Генератор текстур 16x16 для 4 видов патронов:
 * пистолетный, винтовочный, пулемётный и для ручной пушки.
 */
public class AmmoTextures {
    public static void main(String[] args) throws Exception {
        String out = args[0];
        write(pistolAmmo(), out + "/pistol_ammo.png");
        write(rifleAmmo(), out + "/rifle_ammo.png");
        write(gatlingAmmo(), out + "/gatling_ammo.png");
        write(handCannonAmmo(), out + "/hand_cannon_ammo.png");
    }

    static void put(BufferedImage img, int x, int y, int[] c) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16 || c == null) return;
        img.setRGB(x, y, 0xFF000000 | (c[0] << 16) | (c[1] << 8) | c[2]);
    }

    static void putOutline(BufferedImage img, int x, int y) {
        put(img, x, y, new int[]{35, 30, 28});
    }

    /** Пистолетный патрон: два компактных латунных патрона со скруглённой пулей. */
    static BufferedImage pistolAmmo() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[] tipDark = {120, 65, 35};
        int[] tipMid = {195, 115, 60};
        int[] tipHi = {240, 175, 110};
        int[] brassDark = {135, 100, 30};
        int[] brassMid = {210, 165, 55};
        int[] brassHi = {250, 220, 120};

        // Два компактных патрона (левый чуть ниже правого)
        int[][] offsets = {{3, 4}, {9, 2}};
        for (int[] off : offsets) {
            int ox = off[0], oy = off[1];
            // контур
            putOutline(img, ox + 1, oy - 1);
            putOutline(img, ox + 2, oy - 1);
            for (int y = oy; y <= oy + 9; y++) {
                putOutline(img, ox, y);
                putOutline(img, ox + 3, y);
            }
            for (int x = ox + 1; x <= ox + 2; x++) {
                putOutline(img, x, oy + 10);
            }

            // пуля (верхушка)
            put(img, ox + 1, oy, tipHi);
            put(img, ox + 2, oy, tipMid);
            put(img, ox + 1, oy + 1, tipHi);
            put(img, ox + 2, oy + 1, tipDark);

            // гильза
            for (int y = oy + 2; y <= oy + 8; y++) {
                put(img, ox + 1, y, brassHi);
                put(img, ox + 2, y, brassDark);
            }
            // донышко (фланец)
            put(img, ox + 1, oy + 9, brassMid);
            put(img, ox + 2, oy + 9, brassDark);
        }
        return img;
    }

    /** Винтовочный патрон: высокий заострённый патрон (острый стальной нос + длинная латунная гильза). */
    static BufferedImage rifleAmmo() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[] tipDark = {90, 95, 105};
        int[] tipMid = {165, 175, 190};
        int[] tipHi = {230, 238, 250};
        int[] brassDark = {130, 95, 28};
        int[] brassMid = {205, 160, 52};
        int[] brassHi = {250, 218, 118};

        // острый носик
        putOutline(img, 7, 0);
        putOutline(img, 8, 0);
        put(img, 7, 1, tipHi);
        put(img, 8, 1, tipDark);
        putOutline(img, 6, 1);
        putOutline(img, 9, 1);

        // конус пули
        for (int y = 2; y <= 4; y++) {
            putOutline(img, 6, y);
            putOutline(img, 9, y);
            put(img, 7, y, tipHi);
            put(img, 8, y, y == 4 ? tipDark : tipMid);
        }

        // длинная винтовочная гильза
        for (int y = 5; y <= 13; y++) {
            putOutline(img, 6, y);
            putOutline(img, 9, y);
            put(img, 7, y, y == 5 ? brassMid : brassHi);
            put(img, 8, y, y == 5 ? brassDark : brassMid);
        }
        // проточка и донце
        putOutline(img, 6, 14);
        putOutline(img, 9, 14);
        put(img, 7, 14, brassMid);
        put(img, 8, 14, brassDark);
        for (int x = 6; x <= 9; x++) {
            putOutline(img, x, 15);
        }
        return img;
    }

    /** Пулемётный патрон: пулемётная лента из трёх патронов со стальным звеном. */
    static BufferedImage gatlingAmmo() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[] tipDark = {110, 60, 30};
        int[] tipMid = {185, 105, 50};
        int[] tipHi = {235, 165, 95};
        int[] brassDark = {125, 90, 25};
        int[] brassMid = {200, 155, 48};
        int[] brassHi = {248, 212, 110};
        int[] linkDark = {45, 48, 55};
        int[] linkMid = {95, 100, 112};
        int[] linkHi = {155, 162, 175};

        int[] xs = {2, 6, 10};
        int[] ys = {3, 2, 3};
        for (int i = 0; i < 3; i++) {
            int ox = xs[i], oy = ys[i];
            // контур
            for (int y = oy; y <= oy + 10; y++) {
                putOutline(img, ox - 1, y);
                putOutline(img, ox + 2, y);
            }
            putOutline(img, ox, oy - 1);
            putOutline(img, ox + 1, oy - 1);
            putOutline(img, ox, oy + 11);
            putOutline(img, ox + 1, oy + 11);

            // пуля
            put(img, ox, oy, tipHi);
            put(img, ox + 1, oy, tipMid);
            put(img, ox, oy + 1, tipHi);
            put(img, ox + 1, oy + 1, tipDark);
            put(img, ox, oy + 2, tipMid);
            put(img, ox + 1, oy + 2, tipDark);

            // гильза
            for (int y = oy + 3; y <= oy + 9; y++) {
                put(img, ox, y, brassHi);
                put(img, ox + 1, y, brassDark);
            }
            put(img, ox, oy + 10, brassMid);
            put(img, ox + 1, oy + 10, brassDark);
        }

        // металлическая лента-звено поверх середины
        for (int x = 1; x <= 12; x++) {
            put(img, x, 8, linkHi);
            put(img, x, 9, linkMid);
            put(img, x, 10, linkDark);
        }
        putOutline(img, 0, 8);
        putOutline(img, 0, 9);
        putOutline(img, 0, 10);
        putOutline(img, 13, 8);
        putOutline(img, 13, 9);
        putOutline(img, 13, 10);
        return img;
    }

    /** Патрон для ручной пушки: крупный тяжёлый снаряд с тёмно-стальной гильзой и алым носом. */
    static BufferedImage handCannonAmmo() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        int[] warheadDark = {130, 25, 20};
        int[] warheadMid = {215, 55, 35};
        int[] warheadHi = {255, 145, 85};
        int[] steelDark = {50, 55, 65};
        int[] steelMid = {105, 115, 130};
        int[] steelHi = {185, 195, 212};
        int[] brassDark = {130, 95, 30};
        int[] brassMid = {210, 165, 60};
        int[] brassHi = {250, 222, 125};

        // массивный контур
        putOutline(img, 6, 0);
        putOutline(img, 7, 0);
        putOutline(img, 8, 0);
        putOutline(img, 9, 0);
        for (int y = 1; y <= 14; y++) {
            putOutline(img, 3, y);
            putOutline(img, 12, y);
        }
        for (int x = 3; x <= 12; x++) {
            putOutline(img, x, 15);
        }

        // боеголовка (красно-оранжевый наконечник)
        put(img, 6, 1, warheadHi);
        put(img, 7, 1, warheadHi);
        put(img, 8, 1, warheadMid);
        put(img, 9, 1, warheadDark);
        for (int y = 2; y <= 5; y++) {
            put(img, 4, y, warheadHi);
            put(img, 5, y, warheadHi);
            put(img, 6, y, warheadMid);
            put(img, 7, y, warheadMid);
            put(img, 8, y, warheadMid);
            put(img, 9, y, warheadDark);
            put(img, 10, y, warheadDark);
            put(img, 11, y, warheadDark);
        }

        // латунный поясок
        for (int x = 4; x <= 11; x++) {
            put(img, x, 6, x <= 6 ? brassHi : (x <= 9 ? brassMid : brassDark));
            put(img, x, 7, x <= 6 ? brassMid : (x <= 9 ? brassDark : steelDark));
        }

        // тяжёлый стальной корпус гильзы
        for (int y = 8; y <= 12; y++) {
            put(img, 4, y, steelHi);
            put(img, 5, y, steelHi);
            put(img, 6, y, steelMid);
            put(img, 7, y, steelMid);
            put(img, 8, y, steelMid);
            put(img, 9, y, steelDark);
            put(img, 10, y, steelDark);
            put(img, 11, y, steelDark);
        }

        // широкое латунное донце
        for (int y = 13; y <= 14; y++) {
            put(img, 4, y, brassHi);
            put(img, 5, y, brassHi);
            put(img, 6, y, brassMid);
            put(img, 7, y, brassMid);
            put(img, 8, y, brassMid);
            put(img, 9, y, brassDark);
            put(img, 10, y, brassDark);
            put(img, 11, y, brassDark);
        }
        return img;
    }

    static void write(BufferedImage img, String path) throws Exception {
        File f = new File(path);
        f.getParentFile().mkdirs();
        ImageIO.write(img, "png", f);
        System.out.println("OK " + path);
    }
}
