package android.widget;

import android.content.Context; import android.view.*;
public class ScrollView extends FrameLayout implements escritorio.Barra.Dueno {
    boolean llena; final escritorio.Barra barra = new escritorio.Barra(this); float meta = -1;
    public ScrollView(Context c) { super(c); } public void setFillViewport(boolean b) { llena = b; }
    int alto() { View v = getChildAt(0); return v == null ? 0 : v.getHeight() + ((MarginLayoutParams) v.getLayoutParams()).topMargin + ((MarginLayoutParams) v.getLayoutParams()).bottomMargin + getPaddingTop() + getPaddingBottom(); }
    @Override public int tope() { return Math.max(0, alto() - getHeight()); } @Override public int total() { return alto(); } @Override public int pos() { return getScrollY(); } @Override public int visto() { return getHeight(); } @Override public void ve(int y) { meta = -1; scrollTo(0, y); }
    @Override protected void onMeasure(int w, int h) { super.onMeasure(w, h); if (llena && MeasureSpec.getMode(h) != MeasureSpec.UNSPECIFIED && getChildCount() > 0) { View v = getChildAt(0); int k = getMeasuredHeight() - getPaddingTop() - getPaddingBottom(); if (v.getMeasuredHeight() < k) v.measure(getChildMeasureSpec(w, getPaddingLeft() + getPaddingRight(), v.getLayoutParams().width), MeasureSpec.makeMeasureSpec(k, MeasureSpec.EXACTLY)); } }
    @Override protected void measureChildWithMargins(View v, int we, int wu, int he, int hu) { MarginLayoutParams p = (MarginLayoutParams) v.getLayoutParams(); v.measure(getChildMeasureSpec(we, getPaddingLeft() + getPaddingRight() + p.leftMargin + p.rightMargin, p.width), MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED)); }
    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) { super.onLayout(ch, a, b, c, d); scrollTo(0, getScrollY()); }
    @Override public void scrollTo(int x, int y) { super.scrollTo(0, Math.max(0, Math.min(y, tope()))); } public void scrollBy(int x, int y) { scrollTo(0, getScrollY() + y); }
    @Override public boolean canScrollVertically(int d) { return d < 0 ? getScrollY() > 0 : getScrollY() < tope(); }
    public void smoothScrollTo(int x, int y) { final boolean nuevo = meta < 0; meta = Math.max(0, Math.min(y, tope())); if (nuevo) escritorio.Reloj.pon(t -> { if (meta < 0) return false; float f = meta - getScrollY(); int p = Math.round(f * .28f); if (Math.abs(p) < 1) { scrollTo(0, Math.round(meta)); meta = -1; return false; } scrollTo(0, getScrollY() + p); return true; }); }
    @Override public boolean rueda(float dy, float dx) { if (dy == 0 || tope() == 0 || (dy < 0 ? getScrollY() <= 0 && meta <= 0 : getScrollY() >= tope())) return false; smoothScrollTo(0, Math.round((meta < 0 ? getScrollY() : meta) + dy)); return true; }
    @Override public boolean onInterceptTouchEvent(MotionEvent e) { return barra.coge(e, getWidth()); } @Override public boolean onTouchEvent(MotionEvent e) { return barra.mueve(e, getWidth()) || super.onTouchEvent(e); }
    @Override public void pinta(android.graphics.Canvas c) { super.pinta(c); barra.pinta(c, getWidth()); }
}
