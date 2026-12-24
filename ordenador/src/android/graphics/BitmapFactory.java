package android.graphics;

import java.awt.image.BufferedImage; import java.io.*; import java.util.Iterator; import javax.imageio.*; import javax.imageio.stream.ImageInputStream;
public class BitmapFactory {
    public static class Options { public boolean inJustDecodeBounds; public int inSampleSize, outWidth = -1, outHeight = -1; public Bitmap.Config inPreferredConfig; }
    public static Bitmap decodeFile(String f) { return decodeFile(f, null); }
    public static Bitmap decodeFile(String f, Options o) { try (ImageInputStream i = ImageIO.createImageInputStream(new File(f))) { return lee(i, o); } catch (Exception e) { return null; } }
    public static Bitmap decodeByteArray(byte[] b, int a, int n) { try (ImageInputStream i = ImageIO.createImageInputStream(new ByteArrayInputStream(b, a, n))) { return lee(i, null); } catch (Exception e) { return null; } }
    static Bitmap lee(ImageInputStream in, Options o) throws IOException {
        if (in == null) return null;
        Iterator<ImageReader> it = ImageIO.getImageReaders(in); if (!it.hasNext()) return null;
        ImageReader r = it.next();
        try {
            r.setInput(in, false, true);
            int w = r.getWidth(0), h = r.getHeight(0);
            if (o != null) { o.outWidth = w; o.outHeight = h; if (o.inJustDecodeBounds) return null; }
            int s = o == null ? 1 : Math.max(1, o.inSampleSize);
            BufferedImage b;
            try { b = r.read(0); } catch (IOException e) { b = jpegCmyk(r); if (b == null) throw e; }
            Bitmap m = new Bitmap(Bitmap.argb(b));
            return s == 1 ? m : new Bitmap(m.a(Math.max(1, w / s), Math.max(1, h / s)));
        } finally { r.dispose(); }
    }
    /** JPEG en CMYK (algunas fotos de Commons): Java no lo abre solo. */
    static BufferedImage jpegCmyk(ImageReader r) throws IOException {
        if (!r.canReadRaster()) return null;
        java.awt.image.Raster t = r.readRaster(0, null); if (t.getNumBands() != 4) return null;
        BufferedImage b = new BufferedImage(t.getWidth(), t.getHeight(), BufferedImage.TYPE_INT_RGB); int[] p = new int[4];
        for (int y = 0; y < t.getHeight(); y++) for (int x = 0; x < t.getWidth(); x++) { t.getPixel(x, y, p); b.setRGB(x, y, p[0] * p[3] / 255 << 16 | p[1] * p[3] / 255 << 8 | p[2] * p[3] / 255); }
        return b;
    }
}
