import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Текстуры оружия:
 * - 5 световых мечей (Light Saber) — перекраска ванильного алмазного меча;
 * - щит «Wall of Sigh» — пиксель-арт 16x16.
 */
public class WeaponTextures {
    public static void main(String[] args) throws Exception {
        String swordSrc = args[0];
        String outDir = args[1];

        recolor(swordSrc, outDir + "/white_lightsaber.png",
                new int[][]{{60, 66, 80}, {150, 160, 180}, {250, 252, 255}});
        recolor(swordSrc, outDir + "/ice_rain.png",
                new int[][]{{30, 60, 100}, {100, 170, 220}, {180, 230, 255}});
        recolor(swordSrc, outDir + "/aqua_lightning.png",
                new int[][]{{20, 70, 90}, {70, 180, 210}, {150, 245, 255}});
        recolor(swordSrc, outDir + "/lingering_ice.png",
                new int[][]{{60, 90, 120}, {140, 190, 215}, {220, 245, 255}});
        recolor(swordSrc, outDir + "/chasing_spirits.png",
                new int[][]{{60, 40, 90}, {140, 110, 200}, {205, 170, 255}});

        write(wallOfSigh(), outDir + "/wall_of_sigh.png");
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

    // --- щит «Wall of Sigh» ------------------------------------------------------

    static final int[] EDGE = {198, 206, 222};
    static final int[] STEEL = {74, 84, 104};
    static final int[] STEEL_DARK = {44, 52, 68};
    static final int[] WAVE = {176, 214, 240};
    static final int[] WAVE_LIGHT = {222, 240, 252};

    static BufferedImage wallOfSigh() {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        for (int y = 1; y <= 13; y++) {
            int x0, x1;
            if (y <= 3) { x0 = 3; x1 = 12; }
            else if (y <= 9) { x0 = 2; x1 = 13; }
            else if (y <= 12) { x0 = 3; x1 = 12; }
            else { x0 = 5; x1 = 10; }
            for (int x = x0; x <= x1; x++) {
                int[] c = STEEL;
                if (x == x0 || x == x1 || y == 1 || y == 13) c = EDGE;
                else if (x > x1 - 3 || y > 10) c = STEEL_DARK;
                put(img, x, y, c);
            }
        }
        // «вздох» — светлая волна через щит
        put(img, 4, 7, WAVE_LIGHT);
        put(img, 5, 6, WAVE);
        put(img, 6, 6, WAVE_LIGHT);
        put(img, 7, 5, WAVE);
        put(img, 8, 6, WAVE_LIGHT);
        put(img, 9, 6, WAVE);
        put(img, 10, 7, WAVE_LIGHT);
        put(img, 11, 7, WAVE);
        put(img, 5, 8, WAVE);
        put(img, 6, 8, WAVE_LIGHT);
        put(img, 7, 8, WAVE);
        put(img, 8, 8, WAVE_LIGHT);
        put(img, 9, 8, WAVE);
        put(img, 10, 8, WAVE_LIGHT);
        return img;
    }

    static void put(BufferedImage img, int x, int y, int[] c) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16) return;
        img.setRGB(x, y, 0xFF000000 | (c[0] << 16) | (c[1] << 8) | c[2]);
    }

    static void write(BufferedImage img, String path) throws Exception {
        ImageIO.write(img, "png", new File(path));
        System.out.println("OK " + path);
    }
}
