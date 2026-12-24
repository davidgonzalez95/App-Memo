package android.graphics.drawable;

import android.graphics.*;
public class BitmapDrawable extends Drawable { public final Bitmap b; final float esc;
    public BitmapDrawable(Bitmap b, float esc) { this.b = b; this.esc = esc; } public BitmapDrawable(android.content.res.Resources r, Bitmap b) { this(b, 1); }
    public Bitmap getBitmap() { return b; }
    @Override public int getIntrinsicWidth() { return Math.round(b.getWidth() * esc); } @Override public int getIntrinsicHeight() { return Math.round(b.getHeight() * esc); }
    @Override public void draw(Canvas k) { k.g.drawImage(b.a(lim.width(), lim.height()), lim.left, lim.top, lim.width(), lim.height(), null); }
    @Override public void setAlpha(int a) { } @Override public void setColorFilter(ColorFilter f) { } @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; } }
