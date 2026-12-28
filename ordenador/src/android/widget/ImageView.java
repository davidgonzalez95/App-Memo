package android.widget;

import android.content.Context; import android.graphics.*; import android.graphics.drawable.*; import android.view.*; import java.awt.geom.*;
public class ImageView extends View {
    public enum ScaleType { FIT_XY, FIT_CENTER, CENTER_CROP, CENTER_INSIDE, CENTER, FIT_START, FIT_END } Drawable d; ScaleType e = ScaleType.FIT_CENTER; boolean ajusta; Integer tinte;
    public ImageView(Context c) { super(c); } public void setImageBitmap(Bitmap b) { setImageDrawable(b == null ? null : new BitmapDrawable(b, 1)); } public void setImageDrawable(Drawable x) { d = x; requestLayout(); } public void setImageResource(int id) { setImageDrawable(id == 0 ? null : getResources().dibujo(id)); } public Drawable getDrawable() { return d; } public void setScaleType(ScaleType s) { e = s; invalidate(); } public void setAdjustViewBounds(boolean b) { ajusta = b; if (b) e = ScaleType.FIT_CENTER; requestLayout(); } public void setColorFilter(int c) { tinte = c; invalidate(); }
    @Override protected void onMeasure(int we, int he) {
        int ph = getPaddingLeft() + getPaddingRight(), pv = getPaddingTop() + getPaddingBottom(), dw = d == null ? 0 : Math.max(0, d.getIntrinsicWidth()), dh = d == null ? 0 : Math.max(0, d.getIntrinsicHeight()), w = resolveSize(Math.max(dw + ph, getSuggestedMinimumWidth()), we), h = resolveSize(Math.max(dh + pv, getSuggestedMinimumHeight()), he);
        if (ajusta && dw > 0 && dh > 0) { boolean fw = MeasureSpec.getMode(we) != MeasureSpec.EXACTLY, fh = MeasureSpec.getMode(he) != MeasureSpec.EXACTLY; float r = dw / (float) dh; if (fw) { int nw = Math.round((h - pv) * r) + ph; if (!fh) w = resolveSize(nw, we); else if (nw <= w) w = nw; } if (fh) h = Math.min(h, Math.round((w - ph) / r) + pv); if (!fw && fh) h = resolveSize(Math.round((w - ph) / r) + pv, he); }
        setMeasuredDimension(w, h);
    }
    @Override protected boolean recortaSola() { return d instanceof BitmapDrawable && getBackground() == null; }
    @Override protected void onDraw(Canvas c) {
        if (d == null) return; int x = getPaddingLeft(), y = getPaddingTop(), w = getWidth() - x - getPaddingRight(), h = getHeight() - y - getPaddingBottom(), dw = d.getIntrinsicWidth(), dh = d.getIntrinsicHeight(); if (w <= 0 || h <= 0) return; float fw = w, fh = h;
        if (dw > 0 && dh > 0 && e != ScaleType.FIT_XY) { float s = e == ScaleType.CENTER_CROP ? Math.max(w / (float) dw, h / (float) dh) : Math.min(w / (float) dw, h / (float) dh); if (e == ScaleType.CENTER_INSIDE) s = Math.min(1, s); if (e == ScaleType.CENTER) s = 1; fw = dw * s; fh = dh * s; }
        int iw = Math.round(fw), ih = Math.round(fh), ix = x + (w - iw) / 2, iy = y + (h - ih) / 2;
        if (d instanceof BitmapDrawable) {
            java.awt.image.BufferedImage b = ((BitmapDrawable) d).getBitmap().a(iw, ih); float ra = recorta() ? radio() : -1; Rectangle2D v = new Rectangle2D.Float(Math.max(x, ix), Math.max(y, iy), Math.min(w, iw), Math.min(h, ih));
            if (tinte != null) { java.awt.image.BufferedImage t = new java.awt.image.BufferedImage(b.getWidth(), b.getHeight(), 3); java.awt.Graphics2D g = t.createGraphics(); g.drawImage(b, 0, 0, null); g.setComposite(java.awt.AlphaComposite.SrcAtop); g.setColor(Canvas.col(tinte)); g.fillRect(0, 0, t.getWidth(), t.getHeight()); g.dispose(); b = t; }
            c.g.setPaint(new java.awt.TexturePaint(b, new Rectangle2D.Float(ix, iy, iw, ih))); c.g.fill(ra > 0 ? new RoundRectangle2D.Double(v.getX(), v.getY(), v.getWidth(), v.getHeight(), 2 * ra, 2 * ra) : v);
        } else { if (d instanceof escritorio.Vector.Dib) ((escritorio.Vector.Dib) d).tinte = tinte; d.setBounds(ix, iy, ix + iw, iy + ih); d.draw(c); }
    }
    boolean rec; @Override public void setClipToOutline(boolean b) { rec = b; super.setClipToOutline(b); } boolean recorta() { return rec; }
}
