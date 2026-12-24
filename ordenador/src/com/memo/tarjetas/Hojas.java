package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;

import java.util.ArrayList;
import java.util.List;

/**
 * Un documento que se lee como un PDF: hojas blancas numeradas sobre fondo gris, de dos en dos si la ventana es ancha,
 * y todo seguido hacia abajo. Las piezas que se le añaden van llenando las hojas (proporción A4) una detrás de otra.
 */
final class Hojas extends LinearLayout {
    /** Marca sin tamaño: lo que sigue empieza hoja, y a la izquierda si no le basta con una. */
    static final class Salto extends View { Salto(Context c) { super(c); } }

    int[] px, py;
    final List<int[]> hojas = new ArrayList<>();   // x, y, ancho, alto de cada hoja; {0} si se queda el hueco vacío
    final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), t = new Paint(Paint.ANTI_ALIAS_FLAG);

    Hojas(Context c) {
        super(c);
        setOrientation(VERTICAL);
        setBackgroundColor(UI.oscuro ? 0xFF0E0F12 : UI.azul ? UI.PIEDRA : 0xFFE3E2DF);
    }

    static LayoutParams lp(View v) { return (LayoutParams) v.getLayoutParams(); }
    static int alto(View v) { return v.getMeasuredHeight() + lp(v).topMargin + lp(v).bottomMargin; }

    /** Un rótulo no se queda solo al final de una hoja: va con lo que sigue. */
    boolean conSiguiente(View v) {
        return v instanceof android.widget.TextView && !v.isClickable() && ((android.widget.TextView) v).getText().length() < 90 || v.getMeasuredHeight() <= UI.dp(getContext(), 2);
    }

    @Override protected void onMeasure(int we, int he) {
        Context c = getContext();
        int W = MeasureSpec.getSize(we), n = getChildCount(), aire = UI.dp(c, 24), sep = UI.dp(c, 16);
        int cols = W >= UI.dp(c, 1060) ? 2 : 1;
        int hw = Math.min(UI.dp(c, cols == 2 ? 1000 : 900), (W - 2 * aire - sep * (cols - 1)) / cols);
        int borde = Math.min(UI.dp(c, 56), hw / 13), cw = hw - 2 * borde, limite = Math.round(hw * 1.414f) - 2 * borde;
        px = new int[n];
        py = new int[n];
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE) continue;
            if (v instanceof Salto) { v.measure(MeasureSpec.makeMeasureSpec(0, MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(0, MeasureSpec.EXACTLY)); continue; }
            LayoutParams l = lp(v);
            int libre = cw - l.leftMargin - l.rightMargin;
            v.measure(MeasureSpec.makeMeasureSpec(l.width >= 0 ? Math.min(l.width, libre) : libre, MeasureSpec.EXACTLY),
                    ViewGroup.getChildMeasureSpec(MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED), 0, l.height));
        }
        // Reparto: en qué hoja cae cada pieza y a qué altura.
        int[] en = new int[n];
        List<Integer> lleno = new ArrayList<>();   // lo que ocupa cada hoja; -1 = hueco sin hoja
        lleno.add(0);
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE) continue;
            int h = lleno.size() - 1, y = lleno.get(h);
            if (v instanceof Salto) {
                int todo = 0;
                for (int k = i + 1; k < n && !(getChildAt(k) instanceof Salto); k++) if (getChildAt(k).getVisibility() != GONE) todo += alto(getChildAt(k));
                if (y > 0) { lleno.add(0); h++; }
                if (todo > limite && cols == 2 && h % 2 == 1) { lleno.set(h, -1); lleno.add(0); }
                continue;
            }
            int junto = alto(v);
            for (int k = i; k + 1 < n && k < i + 6 && conSiguiente(getChildAt(k)) && !(getChildAt(k + 1) instanceof Salto); k++)
                if (getChildAt(k + 1).getVisibility() != GONE) junto += alto(getChildAt(k + 1));
            if (y > 0 && y + (junto <= limite ? junto : alto(v)) > limite) { lleno.add(0); h++; y = 0; }
            int arriba = y == 0 ? 0 : lp(v).topMargin;
            if (y == 0 && v.getMeasuredHeight() <= UI.dp(c, 2)) { en[i] = -1; continue; }   // ni una raya suelta arriba
            en[i] = h;
            py[i] = y + arriba;
            lleno.set(h, y + arriba + v.getMeasuredHeight() + lp(v).bottomMargin);
        }
        if (lleno.size() > 1 && lleno.get(lleno.size() - 1) == 0) lleno.remove(lleno.size() - 1);
        // Colocación: cada fila de hojas, tan alta como la que más lleva y nunca más baja que media A4.
        hojas.clear();
        int y = aire, x0 = (W - hw * (lleno.size() == 1 ? 1 : cols) - (lleno.size() == 1 ? 0 : sep * (cols - 1))) / 2;
        for (int h = 0; h < lleno.size(); h += cols) {
            int a = Math.round(hw * .75f);
            for (int k = h; k < Math.min(lleno.size(), h + cols); k++) a = Math.max(a, lleno.get(k) + 2 * borde);
            for (int k = h; k < Math.min(lleno.size(), h + cols); k++) hojas.add(lleno.get(k) < 0 ? new int[]{0} : new int[]{x0 + (k - h) * (hw + sep), y, hw, a});
            y += a + sep;
        }
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE || v instanceof Salto) continue;
            if (en[i] < 0) { px[i] = -99999; continue; }
            int[] q = hojas.get(en[i]);
            px[i] = q[0] + borde + lp(v).leftMargin;
            py[i] += q[1] + borde;
        }
        int alto = y - sep + aire;
        setMeasuredDimension(W, MeasureSpec.getMode(he) == MeasureSpec.EXACTLY ? Math.max(alto, MeasureSpec.getSize(he)) : alto);
    }

    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        for (int i = 0; i < getChildCount(); i++) {
            View v = getChildAt(i);
            if (v.getVisibility() != GONE) v.layout(px[i], py[i], px[i] + v.getMeasuredWidth(), py[i] + v.getMeasuredHeight());
        }
    }

    @Override protected void onDraw(Canvas cv) {
        t.setColor(UI.GRIS);
        t.setTextSize(UI.dp(getContext(), 11));
        t.setTextAlign(Paint.Align.CENTER);
        int num = 0, raya = Math.max(1, UI.dp(getContext(), 1));
        for (int[] h : hojas) {
            if (h.length < 4) continue;
            p.setColor(UI.BORDE);
            cv.drawRect(h[0] - raya, h[1] - raya, h[0] + h[2] + raya, h[1] + h[3] + raya, p);
            p.setColor(UI.BLANCO);
            cv.drawRect(h[0], h[1], h[0] + h[2], h[1] + h[3], p);
            cv.drawText(String.valueOf(++num), h[0] + h[2] / 2f, h[1] + h[3] - UI.dp(getContext(), 16), t);
        }
    }
}
