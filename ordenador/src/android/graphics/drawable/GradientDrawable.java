package android.graphics.drawable;

import android.graphics.*; import android.graphics.Canvas; import android.graphics.Rect; import java.awt.Color; import java.awt.Shape; import java.awt.BasicStroke; import java.awt.Graphics2D; import java.awt.geom.*;
public class GradientDrawable extends Drawable {
    public static final int RECTANGLE = 0, OVAL = 1; int c, sc, sw, forma; float r; float[] rs;
    public void setColor(int c) { this.c = c; invalidateSelf(); } public void setCornerRadius(float r) { this.r = r; rs = null; } public void setCornerRadii(float[] r) { rs = r; } public void setShape(int s) { forma = s; }
    public void setStroke(int w, int c) { sw = w; sc = c; }
    @Override public float radio() { return forma == OVAL ? Math.min(lim.width(), lim.height()) / 2f : rs != null ? rs[0] : r; }
    Shape s(float in) {
        float x = lim.left + in, y = lim.top + in, w = lim.width() - 2 * in, h = lim.height() - 2 * in;
        if (forma == OVAL) return new Ellipse2D.Float(x, y, w, h);
        if (rs != null) { Path2D.Float p = new Path2D.Float(); float a = rs[0], b = rs[2], c = rs[4], d = rs[6];
            p.moveTo(x + a, y); p.lineTo(x + w - b, y); p.append(new Arc2D.Float(x + w - 2 * b, y, 2 * b, 2 * b, 90, -90, Arc2D.OPEN), true); p.lineTo(x + w, y + h - c); if (c > 0) p.append(new Arc2D.Float(x + w - 2 * c, y + h - 2 * c, 2 * c, 2 * c, 0, -90, Arc2D.OPEN), true);
            p.lineTo(x + d, y + h); if (d > 0) p.append(new Arc2D.Float(x, y + h - 2 * d, 2 * d, 2 * d, 270, -90, Arc2D.OPEN), true); p.lineTo(x, y + a); p.append(new Arc2D.Float(x, y, 2 * a, 2 * a, 180, -90, Arc2D.OPEN), true); p.closePath(); return p; }
        float q = Math.max(0, Math.min(r - in, Math.min(w, h) / 2)); return q == 0 ? new Rectangle2D.Float(x, y, w, h) : new RoundRectangle2D.Float(x, y, w, h, 2 * q, 2 * q);
    }
    @Override public void draw(Canvas k) {
        if (lim.width() <= 0 || lim.height() <= 0) return;
        if (c >>> 24 != 0) { k.g.setColor(Canvas.col(c)); k.g.fill(s(sw / 2f)); }
        if (sw > 0 && sc >>> 24 != 0) { k.g.setColor(Canvas.col(sc)); k.g.setStroke(new BasicStroke(sw)); k.g.draw(s(sw / 2f)); }
    }
    @Override public void setAlpha(int a) { } @Override public void setColorFilter(ColorFilter f) { } @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; }
}
