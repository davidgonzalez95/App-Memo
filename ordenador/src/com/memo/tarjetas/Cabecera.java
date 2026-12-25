package com.memo.tarjetas;

import android.content.Context;
import android.view.View;
import android.widget.EditText;
import android.widget.LinearLayout;

/**
 * Cabecera de una pantalla ancha: el título a la izquierda, los iconos a la derecha y, entre medias y en la misma línea,
 * los filtros (en el móvil van debajo del título). Lo primero que se añade es la fila del título con sus iconos.
 */
final class Cabecera extends LinearLayout {
    int[] px, py;

    Cabecera(Context c) { super(c); setOrientation(VERTICAL); }

    /** Lo que ocupa el título: todo menos el último hijo de su fila, que son los iconos. */
    @Override protected void onMeasure(int we, int he) {
        Context c = getContext();
        int W = MeasureSpec.getSize(we), dentro = W - getPaddingLeft() - getPaddingRight(), n = getChildCount(), linea = UI.dp(c, 44), sep = UI.dp(c, 12);
        px = new int[n];
        py = new int[n];
        int titulo = 0, iconos = 0;
        if (n > 0) {
            LinearLayout f = (LinearLayout) getChildAt(0);
            int libre = MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED);
            boolean trasTitulo = false;
            for (int i = 0; i < f.getChildCount(); i++) {
                View v = f.getChildAt(i);
                LayoutParams p = (LayoutParams) v.getLayoutParams();
                v.measure(p.width > 0 ? MeasureSpec.makeMeasureSpec(p.width, MeasureSpec.EXACTLY) : libre, libre);
                int w = v.getMeasuredWidth() + p.leftMargin + p.rightMargin;
                if (trasTitulo) iconos += w; else titulo += w;
                if (p.weight > 0) trasTitulo = true;
            }
            f.measure(MeasureSpec.makeMeasureSpec(dentro, MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(linea, MeasureSpec.EXACTLY));
        }
        int x0 = titulo == 0 ? 0 : titulo + UI.dp(c, 32), x = x0, y = 0, tope = iconos == 0 ? dentro : dentro - iconos - UI.dp(c, 16);
        int[] ws = new int[n], fs = new int[n];
        int f = 0;
        for (int i = 1; i < n; i++) {
            View v = getChildAt(i);
            int quiere = UI.dp(c, v instanceof EditText ? 260 : v instanceof LinearLayout && ((LinearLayout) v).getChildCount() == 3 ? 330 : n <= 3 ? 400 : 320);
            if (x > x0 && (x + quiere > tope && x + UI.dp(c, 230) > tope || "linea".equals(v.getTag()))) { x = x0; y += linea + sep; f++; }
            ws[i] = Math.max(UI.dp(c, 160), Math.min(quiere, tope - x));
            fs[i] = f;
            x += ws[i] + sep;
        }
        // Cada línea de filtros se estira hasta ocupar todo el ancho, en proporción.
        for (int i = 1, de = 1; i < n; i++) {
            if (fs[i] != fs[de]) de = i;
            int suma = 0, k = de;
            for (; k < n && fs[k] == fs[de]; k++) suma += ws[k];
            if (i == de) x = x0;
            View v = getChildAt(i);
            int w = Math.round(ws[i] * Math.max(1f, (tope - x0 - sep * (k - de - 1)) / (float) suma));
            v.measure(MeasureSpec.makeMeasureSpec(w, MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED));
            px[i] = x;
            py[i] = fs[i] * (linea + sep) + (linea - v.getMeasuredHeight()) / 2;
            x += w + sep;
        }
        setMeasuredDimension(W, y + linea + getPaddingTop() + getPaddingBottom());
    }

    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        for (int i = 0; i < getChildCount(); i++) {
            View v = getChildAt(i);
            int x = getPaddingLeft() + px[i], y = getPaddingTop() + py[i];
            v.layout(x, y, x + v.getMeasuredWidth(), y + v.getMeasuredHeight());
        }
    }
}
