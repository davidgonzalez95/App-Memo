package android.graphics;

import java.awt.*; import java.awt.image.*;
public class Bitmap {
    public enum Config { ARGB_8888, RGB_565 }
    public final BufferedImage b; BufferedImage esc;
    public Bitmap(BufferedImage b) { this.b = b; }
    public static BufferedImage argb(BufferedImage i) {
        if (i == null) return null;
        if (i.getType() == BufferedImage.TYPE_INT_ARGB_PRE || i.getType() == BufferedImage.TYPE_INT_RGB) return i;
        BufferedImage r = new BufferedImage(i.getWidth(), i.getHeight(), i.getColorModel().hasAlpha() ? BufferedImage.TYPE_INT_ARGB_PRE : BufferedImage.TYPE_INT_RGB);
        Graphics2D g = r.createGraphics(); g.drawImage(i, 0, 0, null); g.dispose(); return r;
    }
    public static Bitmap createBitmap(int w, int h, Config c) { return new Bitmap(new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB_PRE)); }
    public static Bitmap createBitmap(Bitmap s, int x, int y, int w, int h, Matrix m, boolean f) {
        Rectangle r = m.a.createTransformedShape(new Rectangle(0, 0, w, h)).getBounds();
        BufferedImage o = new BufferedImage(Math.max(1, r.width), Math.max(1, r.height), s.b.getType());
        Graphics2D g = o.createGraphics(); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC);
        g.translate(-r.x, -r.y); g.transform(m.a); g.drawImage(s.b.getSubimage(x, y, w, h), 0, 0, null); g.dispose(); return new Bitmap(o);
    }
    public void eraseColor(int c) { Graphics2D g = b.createGraphics(); g.setComposite(AlphaComposite.Src); g.setColor(new java.awt.Color(c, true)); g.fillRect(0, 0, b.getWidth(), b.getHeight()); g.dispose(); }
    public int getAllocationByteCount() { return b.getWidth() * b.getHeight() * 4; }
    public int getWidth() { return b.getWidth(); } public int getHeight() { return b.getHeight(); } public void recycle() { }
    /** La imagen reducida con calidad al tamaño en que se va a ver (a mitades, y se guarda). */
    public synchronized BufferedImage a(int w, int h) {
        if (w <= 0 || h <= 0 || w >= b.getWidth() || h >= b.getHeight()) return b;
        if (esc != null && esc.getWidth() == w && esc.getHeight() == h) return esc;
        BufferedImage i = b;
        while (i.getWidth() > w || i.getHeight() > h) {
            int nw = Math.max(w, (i.getWidth() + 1) / 2), nh = Math.max(h, (i.getHeight() + 1) / 2);
            BufferedImage o = new BufferedImage(nw, nh, b.getType()); Graphics2D g = o.createGraphics(); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
            g.drawImage(i, 0, 0, nw, nh, null); g.dispose(); i = o;
        }
        return esc = i;
    }
}
