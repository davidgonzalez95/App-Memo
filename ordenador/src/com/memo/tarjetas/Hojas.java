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
 * Un documento que se lee como un PDF: hojas blancas numeradas sobre fondo gris. Cada hoja mide lo que el lector (`Lector`),
 * así que se ve entera, y se pasan de una en una o de dos en dos. Con una sola, la letra es mayor.
 * Las piezas que se le añaden van llenando las hojas una detrás de otra; la que no cabe en una alarga la suya.
 */
final class Hojas extends LinearLayout {
    /** Marca sin tamaño: lo que sigue empieza hoja. */
    static final class Salto extends View { Salto(Context c) { super(c); } }

    int[] px, py;
    Lector lector;
    int zoom = 125, cols = 1, ventana, fila;   // tamaño de la letra en %; hojas a la vez; alto del lector; por dónde se va
    final List<Integer> filas = new ArrayList<>();   // dónde empieza cada vista (una o dos hojas)
    private View sitio;                        // lo que se estaba leyendo antes de repartir otra vez las hojas
    private final java.util.Map<android.widget.TextView, Float> letra = new java.util.WeakHashMap<>();
    private final java.util.Map<View, Integer> anchos = new java.util.WeakHashMap<>();
    private long pasada;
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
        int W = MeasureSpec.getSize(we), n = getChildCount(), aire = UI.dp(c, 14), sep = UI.dp(c, 16);
        cols = zoom <= 100 && caben(W) ? 2 : 1;   // al alejar hasta el 100 % aparecen dos
        agranda(this, zoom / 100f);
        int hw = Math.min(UI.dp(c, cols == 2 ? 1000 : Math.max(1500, 1500 * zoom / 125)), (W - 2 * aire - sep * (cols - 1)) / cols);
        int borde = Math.min(UI.dp(c, cols == 2 ? 48 : 72), hw / 13), alto = UI.dp(c, 34), cw = hw - 2 * borde;
        int hoja = Math.max(UI.dp(c, 420), (ventana > 0 ? ventana : MeasureSpec.getSize(he)) - 2 * aire), limite = hoja - 2 * alto;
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
                if (y > 0) lleno.add(0);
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
        // Colocación: cada vista (una o dos hojas) ocupa justo el lector; si algo no cabe en una hoja, esa vista es más alta.
        hojas.clear();
        filas.clear();
        int y = 0, x0 = (W - hw * cols - sep * (cols - 1)) / 2;
        for (int h = 0; h < lleno.size(); h += cols) {
            int a = hoja;
            for (int k = h; k < Math.min(lleno.size(), h + cols); k++) a = Math.max(a, lleno.get(k) + 2 * alto);
            for (int k = h; k < Math.min(lleno.size(), h + cols); k++) hojas.add(lleno.get(k) < 0 ? new int[]{0} : new int[]{x0 + (k - h) * (hw + sep), y + aire, hw, a});
            filas.add(y);
            y += a + 2 * aire;
        }
        for (int i = 0; i < n; i++) {
            View v = getChildAt(i);
            if (v.getVisibility() == GONE || v instanceof Salto) continue;
            if (en[i] < 0) { px[i] = -99999; continue; }
            int[] q = hojas.get(en[i]);
            px[i] = q[0] + borde + lp(v).leftMargin;
            py[i] += q[1] + alto;
        }
        setMeasuredDimension(W, MeasureSpec.getMode(he) == MeasureSpec.EXACTLY ? Math.max(y, MeasureSpec.getSize(he)) : y);
    }

    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
        for (int i = 0; i < getChildCount(); i++) {
            View v = getChildAt(i);
            if (v.getVisibility() != GONE) v.layout(px[i], py[i], px[i] + v.getMeasuredWidth(), py[i] + v.getMeasuredHeight());
        }
        if (sitio != null) {
            final View s = sitio;
            sitio = null;
            post(() -> ((View) getParent()).scrollTo(0, inicio(s)));
        }
        if (lector != null) post(this::cuenta);
    }

    /** ¿Hay ancho para dos hojas? Con la letra más pequeña hace falta menos. */
    boolean caben(int W) { return W >= UI.dp(getContext(), 7.2f * zoom); }

    /** El zoom: cambia la letra y las hojas se vuelven a repartir, así siempre ocupan la ventana. */
    private void agranda(ViewGroup g, float f) {
        for (int i = 0; i < g.getChildCount(); i++) {
            View v = g.getChildAt(i);
            if (v instanceof Temario.Rejilla) {   // las tablas ajustan ellas mismas su letra
                Temario.Rejilla r = (Temario.Rejilla) v;
                if (r.escala != f) { r.escala = f; r.anchoHecho = -1; r.requestLayout(); }
            } else if (v instanceof ViewGroup) agranda((ViewGroup) v, f);
            else if (v instanceof android.widget.TextView) {
                android.widget.TextView t = (android.widget.TextView) v;
                Float de = letra.get(t);
                if (de == null) letra.put(t, de = t.getTextSize());
                if (Math.abs(t.getTextSize() - de * f) > .1f) t.setTextSize(android.util.TypedValue.COMPLEX_UNIT_PX, de * f);
                ViewGroup.LayoutParams l = t.getLayoutParams();   // los topos y las letras a), b)… tienen un ancho fijo
                if (l != null && l.width > 0) {
                    Integer w = anchos.get(t);
                    if (w == null) anchos.put(t, w = l.width);
                    l.width = Math.round(w * f);
                }
            }
        }
    }

    /** Cambia el zoom sin perder el sitio. */
    void cambia(int n) {
        guardaSitio();
        zoom = n;
        requestLayout();
    }

    /** Recuerda la primera pieza que se está viendo. */
    void guardaSitio() {
        if (px == null || filas.isEmpty() || sitio != null) return;
        int y = ((View) getParent()).getScrollY();
        for (int i = 0; i < getChildCount(); i++) {
            View v = getChildAt(i);
            if (v.getVisibility() != GONE && !(v instanceof Salto) && v.getLeft() >= 0 && v.getTop() >= y) { sitio = v; return; }
        }
    }

    /** Dónde empieza la vista en la que está esa pieza. */
    int ve(View v) { sitio = null; return inicio(v); }   // se va a otra parte: lo de antes ya no cuenta

    int inicio(View v) {
        int r = 0;
        for (int f : filas) if (f <= v.getTop()) r = f;
        return r;
    }

    int alto(int f) { return (f + 1 < filas.size() ? filas.get(f + 1) : getHeight()) - filas.get(f); }

    /** Por qué vista se va. */
    void cuenta() {
        int y = ((View) getParent()).getScrollY(), h = ((View) getParent()).getHeight();
        fila = 0;
        for (int i = 0; i < filas.size(); i++) if (filas.get(i) <= y + h / 2) fila = i;
        if (lector != null) lector.actualiza();
    }

    void pasa(int d) {
        sitio = null;
        cuenta();
        int f = Math.max(0, Math.min(filas.size() - 1, fila + d));
        ((android.widget.ScrollView) getParent()).ve(filas.get(f));
    }

    String rotulo() {
        int num = 0, a = 0, b = 0;
        for (int i = 0; i < hojas.size(); i++) {
            if (hojas.get(i).length < 4) continue;
            num++;
            if (i / cols == fila) { if (a == 0) a = num; b = num; }
        }
        return a == b ? a + " de " + num : a + "-" + b + " de " + num;
    }

    /** Con la rueda se pasa de hoja; si la hoja es más alta que la ventana, antes se recorre. */
    @Override public boolean rueda(float dy, float dx) {
        if (dy == 0 || filas.isEmpty()) return false;
        cuenta();
        View p = (View) getParent();
        int y = p.getScrollY(), ini = filas.get(fila), fin = ini + alto(fila) - p.getHeight();
        if (fin > ini + 2 && (dy > 0 ? y < fin : y > ini)) { p.scrollTo(0, Math.max(ini, Math.min(fin, Math.round(y + dy)))); return true; }
        long t = System.currentTimeMillis();
        if (t - pasada < 220) return true;   // un gesto, una hoja (también con panel táctil)
        pasada = t;
        pasa(dy > 0 ? 1 : -1);
        return true;
    }

    @Override protected void onDraw(Canvas cv) {
        final int antes = fila;
        post(() -> { if (!filas.isEmpty() && getParent() != null) { int y = ((View) getParent()).getScrollY(), h = ((View) getParent()).getHeight(), f = 0; for (int i = 0; i < filas.size(); i++) if (filas.get(i) <= y + h / 2) f = i; if (f != antes) cuenta(); } });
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
            cv.drawText(String.valueOf(++num), h[0] + h[2] / 2f, h[1] + h[3] - UI.dp(getContext(), 13), t);
        }
    }
}
