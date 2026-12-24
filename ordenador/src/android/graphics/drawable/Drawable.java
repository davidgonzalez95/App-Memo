package android.graphics.drawable;

import android.graphics.*;
public abstract class Drawable {
    protected final Rect lim = new Rect();
    public abstract void draw(Canvas c); public abstract void setAlpha(int a); public abstract void setColorFilter(ColorFilter f); public abstract int getOpacity();
    public final Rect getBounds() { return lim; } public void setBounds(int l, int t, int r, int b) { lim.set(l, t, r, b); }
    public int getIntrinsicWidth() { return -1; } public int getIntrinsicHeight() { return -1; }
    public void invalidateSelf() { escritorio.Ventana.repinta(); }
    public Drawable mutate() { return this; }
    /** Radio de las esquinas para recortar por la forma (−1: ninguna). */
    public float radio() { return -1; }
}
