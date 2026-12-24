package com.memo.tarjetas;

import android.content.Context;
import android.view.View;
import android.widget.FrameLayout;

/** La foto de la tarjeta en la mitad izquierda de la ventana: entera, centrada y lo más grande que quepa. */
final class Foto extends FrameLayout {
    Foto(Context c) { super(c); }

    @Override protected void onMeasure(int we, int he) {
        int W = MeasureSpec.getSize(we), H = MeasureSpec.getSize(he);
        if (getChildCount() > 0) {
            View v = getChildAt(0);
            LayoutParams p = (LayoutParams) v.getLayoutParams();
            // p.width y p.height traen las medidas de la foto; no se amplía más del doble, para que no se vea borrosa.
            float dw = W - getPaddingLeft() - getPaddingRight(), dh = H - getPaddingTop() - getPaddingBottom();
            float e = Math.min(2f * getResources().getDisplayMetrics().density, Math.min(dw / p.width, dh / p.height));
            v.measure(MeasureSpec.makeMeasureSpec(Math.max(1, Math.round(p.width * e)), MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(Math.max(1, Math.round(p.height * e)), MeasureSpec.EXACTLY));
        }
        setMeasuredDimension(W, H);
    }

    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        if (getChildCount() == 0) return;
        View v = getChildAt(0);
        int x = getPaddingLeft() + (c - a - getPaddingLeft() - getPaddingRight() - v.getMeasuredWidth()) / 2, y = (d - b - v.getMeasuredHeight()) / 2;
        v.layout(x, y, x + v.getMeasuredWidth(), y + v.getMeasuredHeight());
    }
}
