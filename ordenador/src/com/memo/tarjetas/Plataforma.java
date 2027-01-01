package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;

/** Lo que cambia entre el móvil y el ordenador. Esta es la versión del ordenador; la del móvil está en src/. */
final class Plataforma {
    static final boolean ORDENADOR = true;

    /** Las pestañas van arriba; si la ventana es estrecha, abajo como en el móvil. */
    static boolean pestanasArriba(Activity a) { return escritorio.Ventana.pestanasArriba(); }

    /** La pantalla ocupa toda la ventana (las demás van en una columna centrada). */
    static void ventanaEntera(Activity a) { a.getWindow().completo = true; }

    /** Los archivos de una carpeta: nombre → {tamaño, fecha}. Windows lo da todo con la propia lista; preguntarlo archivo por archivo son tres consultas por cada uno. */
    static java.util.Map<String, long[]> archivos(java.io.File dir) {
        final java.util.Map<String, long[]> r = new java.util.HashMap<>();
        try {
            java.nio.file.Files.walkFileTree(dir.toPath(), java.util.EnumSet.noneOf(java.nio.file.FileVisitOption.class), 1, new java.nio.file.SimpleFileVisitor<java.nio.file.Path>() {
                @Override public java.nio.file.FileVisitResult visitFile(java.nio.file.Path f, java.nio.file.attribute.BasicFileAttributes a) {
                    if (a.isRegularFile()) r.put(f.getFileName().toString(), new long[]{a.size(), a.lastModifiedTime().toMillis()});
                    return java.nio.file.FileVisitResult.CONTINUE;
                }
                @Override public java.nio.file.FileVisitResult visitFileFailed(java.nio.file.Path f, java.io.IOException e) { return java.nio.file.FileVisitResult.CONTINUE; }
            });
        } catch (java.io.IOException e) { /* no hay carpeta */ }
        return r;
    }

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

    /** Dos paneles que se desplazan por separado. Cada uno, con su peso. */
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

    /** Un documento con su índice, que se ensancha, se estrecha y se quita. */
    static LinearLayout conIndice(Context c, String titulo, View indice, View doc) { return new Indice(c, titulo, indice, doc); }

    /** Piezas en fila, centradas, que pasan a otra línea si no caben (el resumen de tareas del examen). */
    static LinearLayout partes(Context c) {
        LinearLayout l = new LinearLayout(c) {
            int[] px, py;
            @Override protected void onMeasure(int we, int he) {
                int W = MeasureSpec.getSize(we), n = getChildCount(), libre = MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED), sep = UI.dp(getContext(), 18), y = 0, i = 0;
                px = new int[n];
                py = new int[n];
                for (int k = 0; k < n; k++) getChildAt(k).measure(libre, libre);
                while (i < n) {
                    int j = i, w = 0, h = 0;
                    while (j < n && (j == i || w + sep + getChildAt(j).getMeasuredWidth() <= W)) { w += (j > i ? sep : 0) + getChildAt(j).getMeasuredWidth(); h = Math.max(h, getChildAt(j).getMeasuredHeight()); j++; }
                    for (int x = Math.max(0, (W - w) / 2); i < j; i++) { px[i] = x; py[i] = y; x += getChildAt(i).getMeasuredWidth() + sep; }
                    y += h + UI.dp(getContext(), 4);
                }
                setMeasuredDimension(W, y);
            }
            @Override protected void onLayout(boolean ch, int a, int b, int c, int d) {
                for (int i = 0; i < getChildCount(); i++) { View v = getChildAt(i); v.layout(px[i], py[i], px[i] + v.getMeasuredWidth(), py[i] + v.getMeasuredHeight()); }
            }
        };
        return l;
    }

    /** Un documento en hojas, como un PDF (la teoría de Gramática y el Temario). */
    static LinearLayout hojas(Context c) { return ancho(c) ? new Hojas(c) : UI.columna(c); }
    /** El documento en su lector: hojas enteras, de una en una o de dos en dos. */
    static View lector(Context c, LinearLayout hojas) { return hojas instanceof Hojas ? new Lector(c, (Hojas) hojas) : null; }
    /** Hasta dónde hay que desplazarse para ver la hoja donde está esa pieza. */
    static int hojaDe(LinearLayout hojas, View v) { return hojas instanceof Hojas ? ((Hojas) hojas).ve(v) : v.getTop(); }
    /** En un documento: aquí empieza otra parte, en hoja nueva. */
    static void salto(LinearLayout l) { if (l instanceof Hojas) l.addView(new Hojas.Salto(l.getContext()), new LinearLayout.LayoutParams(0, 0)); }

    /** En el ordenador se sincroniza al cerrar la ventana (Teclado.cierra). */
    static void empieza(Activity a) { }

    /** La animación del logo al abrir la hace el ordenador por su cuenta (en el móvil, MainActivity.entrada). */
    static boolean entrada(Runnable alAcabar) { return escritorio.Entrada.pon(alAcabar); }
    /** Lo que se prepara en segundo plano al abrir: en el ordenador, cuando ya ha acabado la animación, para no cortarla. */
    static void esperaEntrada() { escritorio.Entrada.espera(); }
}
