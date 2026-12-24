package com.memo.tarjetas;

import android.content.Context;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;

/**
 * Reparte lo que lleva dentro en tantas columnas como quepan, para aprovechar el ancho del ordenador.
 *  - MURO: cada pieza va a la columna más corta (las gráficas de Progreso, los ajustes).
 *  - REJILLA: por filas, todas las piezas de una fila con el mismo alto (tarjetas, módulos de examen).
 *  - SEGUIDO: como un periódico, se lee la primera columna hasta abajo y se sigue en la segunda (teoría, listas largas).
 */
final class Columnas extends LinearLayout {
    static final int MURO = 0, REJILLA = 1, SEGUIDO = 2;
    final int modo, min, max, hueco;
    int[] px, py;

    Columnas(Context c, int modo, int minDp, int max, int huecoDp) {
        super(c);
        setOrientation(VERTICAL);
        this.modo = modo;
        this.min = UI.dp(c, minDp);
        this.max = max;
        this.hueco = UI.dp(c, huecoDp);
    }

    static LayoutParams lp(View v) { return (LayoutParams) v.getLayoutParams(); }
    static int alto(View v) { return v.getMeasuredHeight() + lp(v).topMargin + lp(v).bottomMargin; }

    /** Un rótulo de sección no se queda solo al final de una columna: va con lo que sigue. */
    boolean conSiguiente(int i) {
        View v = getChildAt(i);
        return v instanceof android.widget.TextView && !v.isClickable() && ((android.widget.TextView) v).getText().length() < 90 || v.getMeasuredHeight() <= UI.dp(getContext(), 2);
    }

    @Override protected void onMeasure(int we, int he) {
        int W = MeasureSpec.getSize(we) - getPaddingLeft() - getPaddingRight(), n = getChildCount();
        int cols = Math.max(1, Math.min(max, (W + hueco) / (min + hueco)));
        if (modo != SEGUIDO) cols = Math.max(1, Math.min(cols, Math.max(1, n)));
        int cw = (W - hueco * (cols - 1)) / cols;
        px = new int[n];
        py = new int[n];
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE) continue;
            LayoutParams p = lp(v);
            int libre = cw - p.leftMargin - p.rightMargin;
            v.measure(p.width >= 0 ? MeasureSpec.makeMeasureSpec(Math.min(p.width, libre), MeasureSpec.EXACTLY) : MeasureSpec.makeMeasureSpec(libre, MeasureSpec.EXACTLY),
                    ViewGroup.getChildMeasureSpec(MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED), 0, p.height));
        }
        int alto = 0;
        if (modo == MURO) {
            int[] y = new int[cols];
            for (int i = 0; i < n; i++) {
                View v = getChildAt(i);
                if (v.getVisibility() == GONE) continue;
                int c = 0;
                for (int k = 1; k < cols; k++) if (y[k] < y[c]) c = k;
                px[i] = c * (cw + hueco) + lp(v).leftMargin;
                py[i] = y[c] + lp(v).topMargin;
                y[c] += alto(v);
                alto = Math.max(alto, y[c]);
            }
        } else if (modo == REJILLA) {
            for (int i = 0; i < n; i += cols) {
                int fila = 0;
                for (int k = i; k < Math.min(n, i + cols); k++) fila = Math.max(fila, alto(getChildAt(k)));
                for (int k = i; k < Math.min(n, i + cols); k++) {
                    View v = getChildAt(k);
                    LayoutParams p = lp(v);
                    v.measure(MeasureSpec.makeMeasureSpec(v.getMeasuredWidth(), MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(fila - p.topMargin - p.bottomMargin, MeasureSpec.EXACTLY));
                    px[k] = (k - i) * (cw + hueco) + p.leftMargin;
                    py[k] = alto + p.topMargin;
                }
                alto += fila + (i + cols < n ? hueco : 0);
            }
        } else {
            int total = 0, mayor = 0;
            for (int i = 0; i < n; i++) { if (getChildAt(i).getVisibility() == GONE) continue; total += alto(getChildAt(i)); mayor = Math.max(mayor, alto(getChildAt(i))); }
            // El alto más pequeño con el que todo cabe en esas columnas.
            int a = Math.max(mayor, total / cols), b = Math.max(a, total);
            while (a < b) { int m = (a + b) / 2; if (reparte(m, cols, cw) <= cols) b = m; else a = m + 1; }
            reparte(b, cols, cw);
            for (int i = 0; i < n; i++) if (getChildAt(i).getVisibility() != GONE) alto = Math.max(alto, py[i] + getChildAt(i).getMeasuredHeight() + lp(getChildAt(i)).bottomMargin);
        }
        setMeasuredDimension(MeasureSpec.getSize(we), resolveSize(alto + getPaddingTop() + getPaddingBottom(), he));
    }

    /** Coloca las piezas seguidas en columnas de ese alto y devuelve cuántas columnas hacen falta. */
    int reparte(int limite, int cols, int cw) {
        int c = 0, y = 0, n = getChildCount();
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE) continue;
            int junto = alto(v);
            for (int k = i; k + 1 < n && conSiguiente(k) && k < i + 3; k++) junto += alto(getChildAt(k + 1));
            if (y > 0 && y + (junto <= limite ? junto : alto(v)) > limite) { c++; y = 0; }
            LayoutParams p = lp(v);
            if (y == 0 && c > 0 && v.getMeasuredHeight() <= UI.dp(getContext(), 2)) { px[i] = -99999; py[i] = 0; continue; }   // ni una raya suelta
            int arriba = y == 0 && c > 0 ? 0 : p.topMargin;   // la primera de cada columna, pegada arriba
            px[i] = c * (cw + hueco) + p.leftMargin;
            py[i] = y + arriba;
            y += arriba + v.getMeasuredHeight() + p.bottomMargin;
        }
        return c + 1;
    }

    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        for (int i = 0; i < getChildCount(); i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE) continue;
            int x = getPaddingLeft() + px[i], y = getPaddingTop() + py[i];
            v.layout(x, y, x + v.getMeasuredWidth(), y + v.getMeasuredHeight());
        }
    }
}
