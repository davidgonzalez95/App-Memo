package android.widget;

import android.content.Context; import android.view.*;
public class HorizontalScrollView extends FrameLayout {
    float x0; int s0; boolean va;
    public HorizontalScrollView(Context c) { super(c); }
    int tope() { return getChildCount() == 0 ? 0 : Math.max(0, getChildAt(0).getWidth() - getWidth() + getPaddingLeft() + getPaddingRight()); }
    @Override protected void measureChildWithMargins(View v, int we, int wu, int he, int hu) { MarginLayoutParams p = (MarginLayoutParams) v.getLayoutParams(); v.measure(MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED), getChildMeasureSpec(he, getPaddingTop() + getPaddingBottom() + p.topMargin + p.bottomMargin, p.height)); }
    @Override public void scrollTo(int x, int y) { super.scrollTo(Math.max(0, Math.min(x, tope())), 0); }
    @Override public boolean rueda(float dy, float dx) { float d = dx; if (d == 0 || tope() == 0) return false; int a = getScrollX(); scrollTo(Math.round(a + d), 0); return a != getScrollX(); }
    @Override public boolean onInterceptTouchEvent(MotionEvent e) { if (e.a == MotionEvent.ACTION_DOWN) { x0 = e.x; s0 = getScrollX(); va = false; } else if (e.a == MotionEvent.ACTION_MOVE && tope() > 0 && Math.abs(e.x - x0) > ViewConfiguration.get(null).getScaledTouchSlop()) va = true; return va; }
    @Override public boolean onTouchEvent(MotionEvent e) { if (tope() == 0) return super.onTouchEvent(e); if (e.a == MotionEvent.ACTION_MOVE) scrollTo(Math.round(s0 + x0 - e.x), 0); return true; }
}
