package android.widget;

import android.content.Context; import android.view.*;
public class LinearLayout extends ViewGroup {
    public static final int HORIZONTAL = 0, VERTICAL = 1; int or, gr = 51, total;
    public static class LayoutParams extends ViewGroup.MarginLayoutParams { public float weight; public int gravity = -1; public LayoutParams(int w, int h) { super(w, h); } public LayoutParams(int w, int h, float p) { super(w, h); weight = p; } }
    public LinearLayout(Context c) { super(c); } public void setOrientation(int o) { or = o; requestLayout(); } public int getOrientation() { return or; }
    public void setGravity(int g) { if ((g & 7) == 0) g |= 3; if ((g & 112) == 0) g |= 48; gr = g; requestLayout(); }
    public int getGravedad() { return gr; }
    @Override protected ViewGroup.LayoutParams defecto() { return or == VERTICAL ? new LayoutParams(-1, -2) : new LayoutParams(-2, -2); }
    @Override protected ViewGroup.LayoutParams adapta(ViewGroup.LayoutParams p) { if (p instanceof LayoutParams) return p; LayoutParams n = new LayoutParams(p.width, p.height); margenes(p, n); return n; }
    static LayoutParams lp(View v) { return (LayoutParams) v.getLayoutParams(); }
    @Override protected void onMeasure(int w, int h) { if (or == VERTICAL) vertical(w, h); else horizontal(w, h); }
    void vertical(int we, int he) {
        int hm = MeasureSpec.getMode(he), wm = MeasureSpec.getMode(we), mw = 0, alt = 0; float peso = 0; total = 0; boolean iguala = false, todosMp = true; int n = getChildCount(), usadoExceso = 0; float pw = 0;
        for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); peso += p.weight; boolean ex = p.height == 0 && p.weight > 0;
            if (hm == MeasureSpec.EXACTLY && ex) total += p.topMargin + p.bottomMargin;
            else { if (ex) p.height = -2; measureChildWithMargins(v, we, 0, he, peso == 0 ? total : 0); int k = v.getMeasuredHeight(); if (ex) { p.height = 0; usadoExceso += k; } total += k + p.topMargin + p.bottomMargin; }
            boolean mp = wm != MeasureSpec.EXACTLY && p.width == -1; if (mp) iguala = true; int mg = p.leftMargin + p.rightMargin, x = v.getMeasuredWidth() + mg; mw = Math.max(mw, x); todosMp &= p.width == -1; if (p.weight > 0) pw = Math.max(pw, mp ? mg : x); else alt = Math.max(alt, mp ? mg : x); }
        total += getPaddingTop() + getPaddingBottom(); int H = resolveSize(Math.max(total, getSuggestedMinimumHeight()), he), queda = H - total + usadoExceso;
        if (peso > 0 && (queda != 0 || usadoExceso > 0)) { float s = peso; total = getPaddingTop() + getPaddingBottom(); 
            for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v);
                if (p.weight > 0) { int share = (int) (p.weight * queda / s); queda -= share; s -= p.weight; int k = p.height == 0 ? share : v.getMeasuredHeight() + share; v.measure(getChildMeasureSpec(we, getPaddingLeft() + getPaddingRight() + p.leftMargin + p.rightMargin, p.width), MeasureSpec.makeMeasureSpec(Math.max(0, k), MeasureSpec.EXACTLY)); }
                int mg = p.leftMargin + p.rightMargin; mw = Math.max(mw, v.getMeasuredWidth() + mg); alt = Math.max(alt, wm != MeasureSpec.EXACTLY && p.width == -1 ? mg : v.getMeasuredWidth() + mg); total += v.getMeasuredHeight() + p.topMargin + p.bottomMargin; } }
        else alt = Math.max(alt, (int) pw);
        if (!todosMp && wm != MeasureSpec.EXACTLY) mw = alt;
        setMeasuredDimension(resolveSize(Math.max(mw + getPaddingLeft() + getPaddingRight(), getSuggestedMinimumWidth()), we), H);
        if (iguala) for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); if (p.width == -1) v.measure(MeasureSpec.makeMeasureSpec(Math.max(0, getMeasuredWidth() - getPaddingLeft() - getPaddingRight() - p.leftMargin - p.rightMargin), MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(v.getMeasuredHeight(), MeasureSpec.EXACTLY)); }
    }
    int asc;
    int linea(View v, LayoutParams p) { if ((gr & 112) != 48 && p.gravity == -1 || p.gravity != -1 && (p.gravity & 112) != 48 && (p.gravity & 112) != 0 || p.height == -1) return -1; return v.getBaseline(); }
    void horizontal(int we, int he) {
        int wm = MeasureSpec.getMode(we), hm = MeasureSpec.getMode(he), n = getChildCount(), mh = 0, alt = 0, exceso = 0; float peso = 0; total = 0; boolean iguala = false, todosMp = true;
        for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); peso += p.weight; boolean ex = p.width == 0 && p.weight > 0;
            if (wm == MeasureSpec.EXACTLY && ex) { total += p.leftMargin + p.rightMargin; v.measure(getChildMeasureSpec(MeasureSpec.makeMeasureSpec(MeasureSpec.getSize(we), MeasureSpec.UNSPECIFIED), 0, -2), getChildMeasureSpec(he, getPaddingTop() + getPaddingBottom() + p.topMargin + p.bottomMargin, p.height)); }
            else { if (ex) p.width = -2; measureChildWithMargins(v, we, peso == 0 ? total : 0, he, 0); int k = v.getMeasuredWidth(); if (ex) { p.width = 0; exceso += k; } total += k + p.leftMargin + p.rightMargin; } }
        total += getPaddingLeft() + getPaddingRight(); int W = resolveSize(Math.max(total, getSuggestedMinimumWidth()), we), queda = W - total + exceso; float s = peso; total = getPaddingLeft() + getPaddingRight(); asc = -1; int desc = -1;
        for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v);
            if (p.weight > 0) { int share = (int) (p.weight * queda / s); queda -= share; s -= p.weight; int k = p.width == 0 ? share : v.getMeasuredWidth() + share; v.measure(MeasureSpec.makeMeasureSpec(Math.max(0, k), MeasureSpec.EXACTLY), getChildMeasureSpec(he, getPaddingTop() + getPaddingBottom() + p.topMargin + p.bottomMargin, p.height)); }
            total += v.getMeasuredWidth() + p.leftMargin + p.rightMargin; boolean mp = hm != MeasureSpec.EXACTLY && p.height == -1; if (mp) iguala = true; int mg = p.topMargin + p.bottomMargin, k = v.getMeasuredHeight() + mg; mh = Math.max(mh, k); alt = Math.max(alt, mp ? mg : k); todosMp &= p.height == -1; int bl = linea(v, p); if (bl >= 0) { asc = Math.max(asc, bl + p.topMargin); desc = Math.max(desc, k - bl - p.topMargin); } }
        if (asc >= 0) { mh = Math.max(mh, asc + desc); alt = Math.max(alt, asc + desc); } if (!todosMp && hm != MeasureSpec.EXACTLY) mh = alt;
        setMeasuredDimension(W, resolveSize(Math.max(mh + getPaddingTop() + getPaddingBottom(), getSuggestedMinimumHeight()), he));
        if (iguala) for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); if (p.height == -1) v.measure(MeasureSpec.makeMeasureSpec(v.getMeasuredWidth(), MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(Math.max(0, getMeasuredHeight() - getPaddingTop() - getPaddingBottom() - p.topMargin - p.bottomMargin), MeasureSpec.EXACTLY)); }
    }
    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        int W = c - a, H = d - b, L = getPaddingLeft(), T = getPaddingTop(), iw = W - L - getPaddingRight(), ih = H - T - getPaddingBottom(), n = getChildCount();
        if (or == VERTICAL) { int y = T; switch (gr & 112) { case 16: y = T + (H - total) / 2; break; case 80: y = T + H - total; }
            for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); int g = p.gravity == -1 ? gr : p.gravity, w = v.getMeasuredWidth(), x; switch (g & 7) { case 1: x = L + (iw - w) / 2 + p.leftMargin - p.rightMargin; break; case 5: x = L + iw - w - p.rightMargin; break; default: x = L + p.leftMargin; } y += p.topMargin; v.layout(x, y, x + w, y + v.getMeasuredHeight()); y += v.getMeasuredHeight() + p.bottomMargin; }
        } else { int x = L; switch (gr & 7) { case 1: x = L + (W - total) / 2; break; case 5: x = L + W - total; }
            for (int i = 0; i < n; i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = lp(v); int g = p.gravity == -1 ? gr : p.gravity, h = v.getMeasuredHeight(), y; switch (g & 112) { case 16: y = T + (ih - h) / 2 + p.topMargin - p.bottomMargin; break; case 80: y = T + ih - h - p.bottomMargin; break; default: { int bl = linea(v, p); y = T + p.topMargin; if (bl >= 0) y += asc - bl - p.topMargin; } } x += p.leftMargin; v.layout(x, y, x + v.getMeasuredWidth(), y + h); x += v.getMeasuredWidth() + p.rightMargin; } }
    }
    @Override public int getBaseline() { if (or == HORIZONTAL || getChildCount() == 0) return -1; View v = getChildAt(0); int k = v.getBaseline(); return k < 0 ? -1 : k + getPaddingTop() + lp(v).topMargin; }
}
