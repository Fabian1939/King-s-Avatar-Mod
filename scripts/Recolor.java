import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

/** Перекраска текстур брони в холодное серебро (сохраняет альфу и светотень). */
public class Recolor {
    public static void main(String[] args) throws Exception {
        for (int i = 0; i < args.length; i += 2) {
            BufferedImage src = ImageIO.read(new File(args[i]));
            int w = src.getWidth(), h = src.getHeight();
            BufferedImage out = new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB);
            for (int y = 0; y < h; y++) {
                for (int x = 0; x < w; x++) {
                    int argb = src.getRGB(x, y);
                    int a = (argb >>> 24) & 0xFF;
                    if (a == 0) continue;
                    int r = (argb >> 16) & 0xFF, g = (argb >> 8) & 0xFF, b = argb & 0xFF;
                    double lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0;
                    int nr = clamp(38 + (int) (lum * 217));
                    int ng = clamp(42 + (int) (lum * 219));
                    int nb = clamp(52 + (int) (lum * 223));
                    out.setRGB(x, y, (a << 24) | (nr << 16) | (ng << 8) | nb);
                }
            }
            ImageIO.write(out, "png", new File(args[i + 1]));
            System.out.println("OK " + args[i + 1]);
        }
    }

    private static int clamp(int v) {
        return Math.max(0, Math.min(255, v));
    }
}
