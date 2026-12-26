import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Текстуры сета Lord Grim.
 * Броня: перекраска алмазных текстур в тёмно-стальной синий (сохраняет альфу и светотень).
 * Аксессуары: пиксель-арт 16x16 (пояс, плащ, ожерелье, кольцо).
 */
public class LordGrimTextures {
    static final int[] SHADOW = {26, 32, 48};
    static final int[] BASE = {52, 64, 92};
    static final int[] LIGHT = {96, 112, 148};
    static final int[] HIGHLIGHT = {150, 166, 202};
    static final int[] GOLD = {214, 176, 84};
    static final int[] GOLD_LIGHT = {244, 214, 120};
    static final int[] GOLD_DARK = {150, 116, 44};
    static final int[] GEM = {92, 188, 222};
    static final int[] GEM_LIGHT = {176, 238, 252};

    public static void main(String[] args) throws Exception {
        String inItem = args[0], inArmor = args[1], outItem = args[2], outArmor = args[3];

        recolor(inItem + "/diamond_chestplate.png", outItem + "/ghost_spirit_armor.png");
        recolor(inItem + "/diamond_boots.png", outItem + "/folding_cloud_boots.png");
        recolor(inArmor + "/diamond_layer_1.png", outArmor + "/lord_grim_layer_1.png");
        recolor(inArmor + "/diamond_layer_2.png", outArmor + "/lord_grim_layer_2.png");

        write(belt(), outItem + "/continuous_thunder.png");
        write(cape(), outItem + "/dust_dawn.png");
        write(necklace(), outItem + "/shattered_divinity.png");
        write(ring(), outItem + "/hurricane_ring.png");
    }

    // --- перекраска -------------------------------------------------------------

    static void recolor(String in, String out) throws Exception {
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
                int[] c = gradient(lum);
                res.setRGB(x, y, (a << 24) | (c[0] << 16) | (c[1] << 8) | c[2]);
            }
        }
        write(res, out);
    }

    static int[] gradient(double lum) {
        if (lum < 0.30) return mix(SHADOW, BASE, lum / 0.30);
        if (lum < 0.65) return mix(BASE, LIGHT, (lum - 0.30) / 0.35);
        return mix(LIGHT, HIGHLIGHT, (lum - 0.65) / 0.35);
    }

    static int[] mix(int[] a, int[] b, double t) {
        int[] r = new int[3];
        for (int i = 0; i < 3; i++) {
            r[i] = Math.max(0, Math.min(255, (int) (a[i] + (b[i] - a[i]) * t)));
        }
        return r;
    }

    // --- рисование иконок -------------------------------------------------------

    static BufferedImage blank() {
        return new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
    }

    static void put(BufferedImage img, int x, int y, int[] c) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16) return;
        img.setRGB(x, y, 0xFF000000 | (c[0] << 16) | (c[1] << 8) | c[2]);
    }

    static void clear(BufferedImage img, int x, int y) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16) return;
        img.setRGB(x, y, 0);
    }

    static void rect(BufferedImage img, int x0, int y0, int x1, int y1, int[] c) {
        for (int y = y0; y <= y1; y++) {
            for (int x = x0; x <= x1; x++) put(img, x, y, c);
        }
    }

    /** Пояс «Continuous Thunder». */
    static BufferedImage belt() {
        BufferedImage img = blank();
        for (int y = 6; y <= 10; y++) {
            for (int x = 1; x <= 14; x++) {
                if ((y == 6 || y == 10) && (x == 1 || x == 14)) continue;
                int[] c = (y == 6) ? LIGHT : (y == 10 ? SHADOW : BASE);
                put(img, x, y, c);
            }
        }
        // золотая пряжка
        rect(img, 6, 5, 9, 11, GOLD);
        rect(img, 7, 6, 8, 10, SHADOW);
        put(img, 7, 6, GOLD_LIGHT);
        put(img, 8, 6, GOLD_LIGHT);
        // заклёпки
        put(img, 3, 8, GOLD_LIGHT);
        put(img, 12, 8, GOLD_LIGHT);
        return img;
    }

    /** Плащ «Dust Dawn». */
    static BufferedImage cape() {
        BufferedImage img = blank();
        // застёжка
        put(img, 7, 1, GOLD);
        put(img, 8, 1, GOLD);
        put(img, 7, 2, GOLD_LIGHT);
        put(img, 8, 2, GOLD_LIGHT);
        // полотнище
        for (int y = 3; y <= 12; y++) {
            int x0 = (y <= 4) ? 4 : (y <= 7 ? 3 : 2);
            int x1 = 15 - x0;
            for (int x = x0; x <= x1; x++) {
                int[] c;
                if (y == 3 || x == x0) c = LIGHT;
                else if (x == x1) c = SHADOW;
                else c = BASE;
                put(img, x, y, c);
            }
        }
        // золотая кайма по низу
        for (int x = 3; x <= 12; x++) put(img, x, 12, GOLD_DARK);
        // зубчатый низ
        for (int x = 2; x <= 13; x += 2) clear(img, x, 12);
        return img;
    }

    /** Ожерелье «Shattered Divinity». */
    static BufferedImage necklace() {
        BufferedImage img = blank();
        // цепь
        for (int i = 0; i <= 5; i++) {
            put(img, 2 + i, 2 + i, LIGHT);
            put(img, 13 - i, 2 + i, LIGHT);
        }
        // соединение с кулоном
        put(img, 7, 7, LIGHT);
        put(img, 8, 7, LIGHT);
        // кулон
        rect(img, 6, 8, 9, 11, GOLD);
        rect(img, 7, 9, 8, 10, GEM);
        put(img, 7, 9, GEM_LIGHT);
        return img;
    }

    /** Кольцо «Hurricane Ring». */
    static BufferedImage ring() {
        BufferedImage img = blank();
        for (int x = 6; x <= 9; x++) put(img, x, 4, GOLD);
        for (int x = 6; x <= 9; x++) put(img, x, 11, GOLD_DARK);
        for (int y = 5; y <= 10; y++) {
            put(img, 5, y, GOLD);
            put(img, 10, y, GOLD_DARK);
        }
        // блики
        put(img, 6, 4, GOLD_LIGHT);
        put(img, 7, 4, GOLD_LIGHT);
        // камень
        put(img, 7, 2, GEM_LIGHT);
        put(img, 8, 2, GEM);
        put(img, 7, 3, GEM);
        put(img, 8, 3, GEM);
        return img;
    }

    static void write(BufferedImage img, String path) throws Exception {
        ImageIO.write(img, "png", new File(path));
        System.out.println("OK " + path);
    }
}
