package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.view.View;
import android.widget.LinearLayout;

/** Lo que cambia entre el móvil y el ordenador. Esta es la versión del móvil; la del ordenador está en ordenador/src/. */
final class Plataforma {
    static final boolean ORDENADOR = false;

    /** Las pestañas van arriba solo en el ordenador; en el móvil, abajo. */
    static boolean pestanasArriba(Activity a) { return false; }

    /** Que la pantalla ocupe toda la ventana del ordenador. En el móvil ya la ocupa. */
    static void ventanaEntera(Activity a) { }

    /** Ancho de una hoja: en el móvil, el de la pantalla. */
    static int anchoHoja(Activity a) { return a.getResources().getDisplayMetrics().widthPixels; }

    /** Lo de repartir la pantalla en columnas o en paneles es solo del ordenador: aquí todo va en una columna. */
    static boolean ancho(Context c) { return false; }
    static int anchoVentana(Activity a) { return a.getResources().getDisplayMetrics().widthPixels; }
    static int xFlotante(Activity a, View ancla, int ancho) { return (anchoVentana(a) - ancho) / 2; }
    static LinearLayout cabecera(Context c) { return UI.columna(c); }
    static LinearLayout muro(Context c, int min, int max) { return UI.columna(c); }
    static LinearLayout rejilla(Context c, int min) { return UI.columna(c); }
    static LinearLayout seguido(Context c, int min) { return UI.columna(c); }
    static LinearLayout tope(Context c, int dp) { return UI.columna(c); }
    static LinearLayout paneles(Context c, View izq, View der, float pesoIzq, float pesoDer) { return null; }
    static LinearLayout conIndice(Context c, String titulo, View indice, View doc) { return null; }
    static LinearLayout hojas(Context c) { return UI.columna(c); }
    static LinearLayout partes(Context c) { return UI.fila(c); }
    static void salto(LinearLayout l) { }
    static View lector(Context c, LinearLayout hojas) { return null; }
    static int hojaDe(LinearLayout hojas, View v) { return v.getTop(); }

    /** Los archivos de una carpeta: nombre → {tamaño, fecha}. */
    static java.util.Map<String, long[]> archivos(java.io.File dir) {
        java.util.Map<String, long[]> r = new java.util.HashMap<>();
        java.io.File[] fs = dir.listFiles();
        if (fs != null) for (java.io.File f : fs) if (f.isFile()) r.put(f.getName(), new long[]{f.length(), f.lastModified()});
        return r;
    }

    private static int abiertas = -1;
    /** Pantallas de estudio o de examen que siguen vivas aunque Memo no esté delante: no se les cambia la colección por debajo. */
    static volatile int aMedias = 0;

    /** Al abrir Memo: cuenta las pantallas a la vista para saber cuándo se sale de la app y mandar a la nube lo estudiado. */
    static void empieza(final Activity a) {
        if (abiertas >= 0) return;
        abiertas = 0;
        a.getApplication().registerActivityLifecycleCallbacks(new android.app.Application.ActivityLifecycleCallbacks() {
            @Override public void onActivityStarted(Activity x) { abiertas++; }
            @Override public void onActivityStopped(Activity x) { if (--abiertas <= 0) { abiertas = 0; if (!x.isChangingConfigurations()) TrabajoNube.programa(x.getApplicationContext()); } }
            @Override public void onActivityCreated(Activity x, android.os.Bundle b) { if (!(x instanceof MainActivity)) aMedias++; }
            @Override public void onActivityResumed(Activity x) { }
            @Override public void onActivityPaused(Activity x) { }
            @Override public void onActivitySaveInstanceState(Activity x, android.os.Bundle b) { }
            @Override public void onActivityDestroyed(Activity x) { if (!(x instanceof MainActivity)) aMedias--; }
        });
    }

    /** La animación del logo al abrir la hace el ordenador por su cuenta (en el móvil, MainActivity.entrada). */
    static boolean entrada(Runnable alAcabar) { return false; }
    /** Lo que se prepara en segundo plano al abrir: en el ordenador, cuando ya ha acabado la animación, para no cortarla. */
    static void esperaEntrada() { }
}
