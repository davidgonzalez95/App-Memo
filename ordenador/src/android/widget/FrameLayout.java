package android.widget;

import android.content.Context; import android.view.*;
public class FrameLayout extends ViewGroup {
    public static class LayoutParams extends ViewGroup.MarginLayoutParams { public int gravity = -1; public LayoutParams(int w, int h) { super(w, h); } public LayoutParams(int w, int h, int g) { super(w, h); gravity = g; } }
    public FrameLayout(Context c) { super(c); } @Override protected ViewGroup.LayoutParams defecto() { return new LayoutParams(-1, -1); }
    @Override protected ViewGroup.LayoutParams adapta(ViewGroup.LayoutParams p) { if (p instanceof LayoutParams) return p; LayoutParams n = new LayoutParams(p.width, p.height); margenes(p, n); return n; }
    @Override protected void onMeasure(int w, int h) {
        int mw = 0, mh = 0; boolean ex = MeasureSpec.getMode(w) == MeasureSpec.EXACTLY && MeasureSpec.getMode(h) == MeasureSpec.EXACTLY; java.util.List<View> m = new java.util.ArrayList<>();
        for (int i = 0; i < getChildCount(); i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; MarginLayoutParams p = (MarginLayoutParams) v.getLayoutParams(); measureChildWithMargins(v, w, 0, h, 0); mw = Math.max(mw, v.getMeasuredWidth() + p.leftMargin + p.rightMargin); mh = Math.max(mh, v.getMeasuredHeight() + p.topMargin + p.bottomMargin); if (!ex && (p.width == -1 || p.height == -1)) m.add(v); }
        int ph = getPaddingLeft() + getPaddingRight(), pv = getPaddingTop() + getPaddingBottom(); setMeasuredDimension(resolveSize(Math.max(mw + ph, getSuggestedMinimumWidth()), w), resolveSize(Math.max(mh + pv, getSuggestedMinimumHeight()), h));
        if (m.size() > 1) for (View v : m) { MarginLayoutParams p = (MarginLayoutParams) v.getLayoutParams(); v.measure(p.width == -1 ? MeasureSpec.makeMeasureSpec(Math.max(0, getMeasuredWidth() - ph - p.leftMargin - p.rightMargin), MeasureSpec.EXACTLY) : getChildMeasureSpec(w, ph + p.leftMargin + p.rightMargin, p.width), p.height == -1 ? MeasureSpec.makeMeasureSpec(Math.max(0, getMeasuredHeight() - pv - p.topMargin - p.bottomMargin), MeasureSpec.EXACTLY) : getChildMeasureSpec(h, pv + p.topMargin + p.bottomMargin, p.height)); }
    }
    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        int L = getPaddingLeft(), T = getPaddingTop(), R = c - a - getPaddingRight(), B = d - b - getPaddingBottom();
        for (int i = 0; i < getChildCount(); i++) { View v = getChildAt(i); if (v.getVisibility() == GONE) continue; LayoutParams p = (LayoutParams) v.getLayoutParams(); int w = v.getMeasuredWidth(), h = v.getMeasuredHeight(), g = p.gravity == -1 ? 51 : p.gravity, x, y;
            switch (g & 7) { case 1: x = L + (R - L - w) / 2 + p.leftMargin - p.rightMargin; break; case 5: x = R - w - p.rightMargin; break; default: x = L + p.leftMargin; }
            switch (g & 112) { case 16: y = T + (B - T - h) / 2 + p.topMargin - p.bottomMargin; break; case 80: y = B - h - p.bottomMargin; break; default: y = T + p.topMargin; }
            v.layout(x, y, x + w, y + h); }
    }
}
