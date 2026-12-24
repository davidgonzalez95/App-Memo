package android.view;

import android.content.Context; import android.graphics.Canvas; import java.util.*;
public abstract class ViewGroup extends View implements ViewParent {
    public static class LayoutParams { public static final int MATCH_PARENT = -1, WRAP_CONTENT = -2; public int width, height; public LayoutParams(int w, int h) { width = w; height = h; } }
    public static class MarginLayoutParams extends LayoutParams { public int leftMargin, topMargin, rightMargin, bottomMargin; public MarginLayoutParams(int w, int h) { super(w, h); } public void setMargins(int l, int t, int r, int b) { leftMargin = l; topMargin = t; rightMargin = r; bottomMargin = b; } }
    final ArrayList<View> hijos = new ArrayList<>(); boolean recortaHijos = true, recortaMargen = true, noIntercepta; View objetivo;
    public ViewGroup(Context c) { super(c); }
    /** Pasa un rectángulo de una vista de dentro (a cualquier profundidad) a las medidas de este grupo. */
    public final void offsetDescendantRectToMyCoords(View v, android.graphics.Rect r) { for (; v != null && v != this; v = (View) v.getParent()) { ViewGroup p = (ViewGroup) v.getParent(); int x = v.getLeft() - (p == null || p == this ? 0 : p.getScrollX()), y = v.getTop() - (p == null || p == this ? 0 : p.getScrollY()); r.set(r.left + x, r.top + y, r.right + x, r.bottom + y); } }
    public int getChildCount() { return hijos.size(); } public View getChildAt(int i) { return i < 0 || i >= hijos.size() ? null : hijos.get(i); } public int indexOfChild(View v) { return hijos.indexOf(v); }
    public void addView(View v) { addView(v, -1); } public void addView(View v, int i) { addView(v, i, v.lp == null ? defecto() : v.lp); } public void addView(View v, LayoutParams p) { addView(v, -1, p); }
    public void addView(View v, int i, LayoutParams p) { if (v.padre != null) throw new IllegalStateException("La vista ya tiene padre"); v.lp = adapta(p); v.padre = this; if (i < 0) hijos.add(v); else hijos.add(i, v); v.fuerza = true; requestLayout(); }
    public void removeView(View v) { if (hijos.remove(v)) { v.padre = null; if (objetivo == v) objetivo = null; escritorio.Ventana.quitada(v); requestLayout(); } }
    public void removeAllViews() { for (View v : hijos) { v.padre = null; escritorio.Ventana.quitada(v); } hijos.clear(); objetivo = null; requestLayout(); }
    protected LayoutParams defecto() { return new LayoutParams(-2, -2); } protected LayoutParams adapta(LayoutParams p) { return p; }
    protected static void margenes(LayoutParams p, MarginLayoutParams n) { if (p instanceof MarginLayoutParams) { MarginLayoutParams m = (MarginLayoutParams) p; n.setMargins(m.leftMargin, m.topMargin, m.rightMargin, m.bottomMargin); } }
    public void setClipChildren(boolean b) { recortaHijos = b; } public void setClipToPadding(boolean b) { recortaMargen = b; }
    public static int getChildMeasureSpec(int e, int pad, int d) { int m = MeasureSpec.getMode(e), s = Math.max(0, MeasureSpec.getSize(e) - pad); if (d >= 0) return MeasureSpec.makeMeasureSpec(d, MeasureSpec.EXACTLY); if (m == MeasureSpec.UNSPECIFIED) return MeasureSpec.makeMeasureSpec(s, m); if (d == -1) return MeasureSpec.makeMeasureSpec(s, m); return MeasureSpec.makeMeasureSpec(s, MeasureSpec.AT_MOST); }
    protected void measureChildWithMargins(View v, int we, int wu, int he, int hu) { MarginLayoutParams p = (MarginLayoutParams) v.lp; v.measure(getChildMeasureSpec(we, pl + pr + p.leftMargin + p.rightMargin + wu, p.width), getChildMeasureSpec(he, pt + pb + p.topMargin + p.bottomMargin + hu, p.height)); }
    @Override protected abstract void onLayout(boolean ch, int a, int b, int c, int d);
    @Override protected void dispatchDraw(Canvas c) { java.awt.Shape k = null; if (recortaHijos && (sx != 0 || sy != 0 || desborda())) { k = c.g.getClip(); c.g.clipRect(sx, sy, getWidth(), getHeight()); } for (int i = 0; i < hijos.size(); i++) hijos.get(i).pintaEn(c, recortaHijos); if (k != null) c.g.setClip(k); }
    boolean desborda() { for (View v : hijos) if (v.vis == VISIBLE && (v.l < 0 || v.t < 0 || v.r > getWidth() || v.b > getHeight() || v.tx != 0 || v.ty != 0)) return true; return false; }
    @Override boolean capa() { return !hijos.isEmpty() && recortaHijos; }
    public boolean onInterceptTouchEvent(MotionEvent e) { return false; }
    @Override public void requestDisallowInterceptTouchEvent(boolean b) { noIntercepta = b; if (padre != null) padre.requestDisallowInterceptTouchEvent(b); }
    static boolean dentro(View v, float x, float y) { return v.vis == VISIBLE && x >= v.l + v.tx && x < v.r + v.tx && y >= v.t + v.ty && y < v.b + v.ty; }
    MotionEvent para(View v, MotionEvent e) { return e.en(v.l + v.tx - sx, v.t + v.ty - sy); }
    @Override public boolean dispatchTouchEvent(MotionEvent e) {
        if (e.a == MotionEvent.ACTION_DOWN) { objetivo = null; noIntercepta = false; }
        boolean mia = e.a == MotionEvent.ACTION_DOWN || objetivo != null ? !noIntercepta && onInterceptTouchEvent(e) : true;
        if (e.a == MotionEvent.ACTION_DOWN && !mia) for (int i = hijos.size() - 1; i >= 0; i--) { View v = hijos.get(i); if (dentro(v, e.x + sx, e.y + sy) && v.dispatchTouchEvent(para(v, e))) { objetivo = v; break; } }
        if (objetivo != null && mia) { MotionEvent c = para(objetivo, e); c.a = MotionEvent.ACTION_CANCEL; objetivo.dispatchTouchEvent(c); objetivo = null; return true; }
        if (objetivo != null) { if (e.a == MotionEvent.ACTION_DOWN) return true; View o = objetivo; if (e.a == MotionEvent.ACTION_UP || e.a == MotionEvent.ACTION_CANCEL) objetivo = null; return o.dispatchTouchEvent(para(o, e)); }
        return super.dispatchTouchEvent(e);
    }
    /** La vista más profunda en ese punto (coordenadas propias) que cumple la condición. */
    public View busca(float x, float y, java.util.function.Predicate<View> f) { for (int i = hijos.size() - 1; i >= 0; i--) { View v = hijos.get(i); if (!dentro(v, x + sx, y + sy)) continue; float a = x + sx - v.l - v.tx, b = y + sy - v.t - v.ty; if (v instanceof ViewGroup) { View q = ((ViewGroup) v).busca(a, b, f); if (q != null) return q; } if (f.test(v)) return v; } return null; }
    public void todas(java.util.function.Consumer<View> f) { for (View v : new ArrayList<>(hijos)) { f.accept(v); if (v instanceof ViewGroup) ((ViewGroup) v).todas(f); } }
}
