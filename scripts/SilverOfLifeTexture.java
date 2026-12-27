import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/** Иконка щита «Silver of Life» 16x16: серебро, золотая кайма, зелёный «живой» камень. */
public class SilverOfLifeTexture {
    static final int[] EDGE = {232, 238, 246};
    static final int[] STEEL = {92, 106, 132};
    static final int[] STEEL_DARK = {58, 68, 90};
    static final int[] GOLD = {214, 176, 84};
    static final int[] GOLD_DARK = {150, 116, 44};
    static final int[] GEM = {110, 214, 150};
    static final int[] GEM_LIGHT = {176, 240, 196};
    static final int[] GEM_DARK = {60, 150, 100};

    public static void main(String[] args) throws Exception {
        BufferedImage img = new BufferedImage(16, 16, BufferedImage.TYPE_INT_ARGB);
        // форма щита (сверху широкая, снизу заострённая)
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
        // золотая кайма внутри серебряной окантовки
        for (int y = 2; y <= 12; y++) {
            int x0 = (y <= 3) ? 4 : (y <= 9 ? 3 : 4);
            int x1 = 15 - x0;
            if (y == 2) {
                for (int x = x0; x <= x1; x++) put(img, x, y, GOLD);
            } else {
                put(img, x0, y, GOLD_DARK);
                put(img, x1, y, GOLD_DARK);
            }
        }
        // зелёный камень «жизни» в центре
        put(img, 7, 5, GEM_LIGHT);
        put(img, 8, 5, GEM_LIGHT);
        put(img, 6, 6, GEM);
        put(img, 7, 6, GEM_LIGHT);
        put(img, 8, 6, GEM);
        put(img, 9, 6, GEM);
        put(img, 6, 7, GEM);
        put(img, 7, 7, GEM_LIGHT);
        put(img, 8, 7, GEM);
        put(img, 9, 7, GEM);
        put(img, 6, 8, GEM);
        put(img, 7, 8, GEM);
        put(img, 8, 8, GEM);
        put(img, 9, 8, GEM);
        put(img, 7, 9, GEM_DARK);
        put(img, 8, 9, GEM_DARK);

        ImageIO.write(img, "png", new File(args[0]));
        System.out.println("OK " + args[0]);
    }

    static void put(BufferedImage img, int x, int y, int[] c) {
        if (x < 0 || x >= 16 || y < 0 || y >= 16) return;
        img.setRGB(x, y, 0xFF000000 | (c[0] << 16) | (c[1] << 8) | c[2]);
    }
}
