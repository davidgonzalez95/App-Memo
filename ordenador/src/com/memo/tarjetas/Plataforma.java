package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;

import java.util.ArrayList;
import java.util.List;

/** Lo que cambia entre el móvil y el ordenador. Esta es la versión del ordenador; la del móvil está en src/. */
final class Plataforma {
    static final boolean ORDENADOR = true;

    /** Ancho de la barra lateral, o 0 si la ventana es estrecha y las pestañas van abajo como en el móvil. */
    static int lateral(Activity a) { return escritorio.Ventana.lateral(); }

    /** La pantalla ocupa toda la ventana (las demás van en una columna centrada). */
    static void ventanaEntera(Activity a) { a.getWindow().completo = true; }

    /** Ancho de una hoja (diálogo). */
    static int anchoHoja(Activity a) { return escritorio.Ventana.anchoHoja(); }

    /** ¿Hay sitio para repartir la pantalla a lo ancho? Si no, se ve como en el móvil. */
    static boolean ancho(Context c) { return escritorio.Ventana.anchoUtil() >= UI.dp(c, 720); }

    /** Todo el ancho de la ventana (para lo que se coloca en la pantalla, como la traducción de una palabra). */
    static int anchoVentana(Activity a) { return escritorio.Ventana.ancho(); }

    /** Dónde sale la ventanita de la traducción: a la altura de la palabra tocada, sin salirse. */
    static int xFlotante(Activity a, View ancla, int ancho) {
        int[] p = new int[2];
        ancla.getLocationOnScreen(p);
        int m = UI.dp(a, 12);
        return Math.max(m, Math.min(anchoVentana(a) - ancho - m, p[0] + ancla.getWidth() / 2 - ancho / 2));
    }

    static LinearLayout cabecera(Context c) { return ancho(c) ? new Cabecera(c) : UI.columna(c); }
    static LinearLayout muro(Context c, int min, int max) { return ancho(c) ? new Columnas(c, Columnas.MURO, min, max, 20) : UI.columna(c); }
    static LinearLayout rejilla(Context c, int min) { return ancho(c) ? new Columnas(c, Columnas.REJILLA, min, 8, 12) : UI.columna(c); }
    static LinearLayout seguido(Context c, int min) { return ancho(c) ? new Columnas(c, Columnas.SEGUIDO, min, 4, 44) : UI.columna(c); }

    /** Columna que no pasa de un ancho y va centrada (los botones de abajo). */
    static LinearLayout tope(Context c, final int dp) {
        if (!ancho(c)) return UI.columna(c);
        LinearLayout l = new LinearLayout(c) {
            @Override protected void onMeasure(int w, int h) {
                int t = MeasureSpec.getSize(w), m = Math.max(UI.dp(getContext(), 16), (t - UI.dp(getContext(), dp)) / 2);
                setPadding(m, getPaddingTop(), m, getPaddingBottom());
                super.onMeasure(w, h);
            }
        };
        l.setOrientation(LinearLayout.VERTICAL);
        return l;
    }

    /** Parte en dos una pantalla de ejercicio: lo que ya hay (desde esa pieza) queda a la izquierda y se devuelve el lado derecho. */
    static LinearLayout derecha(LinearLayout c, int desde) {
        Context x = c.getContext();
        if (!ancho(x)) return c;
        List<View> l = new ArrayList<>();
        while (c.getChildCount() > desde) { View v = c.getChildAt(desde); l.add(v); c.removeView(v); }
        LinearLayout izq = UI.columna(x), der = UI.columna(x), f = UI.fila(x);
        izq.setGravity(c.getGravedad());
        f.setGravity(Gravity.TOP);
        for (View v : l) izq.addView(v);
        f.addView(izq, UI.lpPeso(1));
        f.addView(der, UI.lpPeso(1));
        UI.margen(der, x, 56, 14, 0, 0);
        c.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return der;
    }

    /** Dos paneles que se desplazan por separado. {fila, izquierda, derecha}; el izquierdo, de un ancho fijo o con peso. */
    static LinearLayout paneles(Context c, View izq, View der, float pesoIzq, float pesoDer) {
        LinearLayout f = UI.fila(c);
        f.setGravity(Gravity.TOP);
        f.addView(izq, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, pesoIzq));
        View r = new View(c);
        r.setBackgroundColor(UI.LINEA);
        f.addView(r, new LinearLayout.LayoutParams(Math.max(1, UI.dp(c, 1)), ViewGroup.LayoutParams.MATCH_PARENT));
        f.addView(der, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, pesoDer));
        return f;
    }

    /** Hueco de la foto en el estudio: la foto, lo más grande que quepa. */
    static FrameLayout foto(Context c) { return ancho(c) ? new Foto(c) : null; }

    /** En el ordenador se sincroniza al cerrar la ventana (Teclado.cierra). */
    static void empieza(Activity a) { }
}
