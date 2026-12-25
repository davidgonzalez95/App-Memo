package android.graphics.drawable;

import android.graphics.*;
public class ColorDrawable extends Drawable { public int c; public ColorDrawable(int c) { this.c = c; }
    @Override public void draw(Canvas k) { if (c >>> 24 == 0) return; k.g.setColor(Canvas.col(c)); k.g.fillRect(lim.left, lim.top, lim.width(), lim.height()); }
    @Override public void setAlpha(int a) { } @Override public void setColorFilter(ColorFilter f) { } @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; } }
