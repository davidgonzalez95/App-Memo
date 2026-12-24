package com.memo.tarjetas;

import android.app.Activity;
import android.view.View;

/** Lo que cambia entre el móvil y el ordenador. Esta es la versión del ordenador; la del móvil está en src/. */
final class Plataforma {
    static final boolean ORDENADOR = true;

    /** Ancho de la barra lateral, o 0 si la ventana es estrecha y las pestañas van abajo como en el móvil. */
    static int lateral(Activity a) { return escritorio.Ventana.lateral(); }

    /** La pantalla ocupa toda la ventana (las demás van en una columna centrada). */
    static void ventanaEntera(Activity a) { a.getWindow().completo = true; }

    /** Ancho de una hoja (diálogo). */
    static int anchoHoja(Activity a) { return escritorio.Ventana.anchoHoja(); }

    /** En la sincronización, el móvil espera y el ordenador lo busca. memo.movil=true hace que este espere como si fuera el móvil (para probar con dos ventanas). */
    static final boolean ESPERA = Boolean.getBoolean("memo.movil");
}
