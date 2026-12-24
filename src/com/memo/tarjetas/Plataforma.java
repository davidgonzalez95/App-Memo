package com.memo.tarjetas;

import android.app.Activity;

/** Lo que cambia entre el móvil y el ordenador. Esta es la versión del móvil; la del ordenador está en ordenador/src/. */
final class Plataforma {
    static final boolean ORDENADOR = false;

    /** Ancho de la barra lateral de pestañas (solo en el ordenador; en el móvil van abajo). */
    static int lateral(Activity a) { return 0; }

    /** Que la pantalla ocupe toda la ventana del ordenador. En el móvil ya la ocupa. */
    static void ventanaEntera(Activity a) { }

    /** Ancho de una hoja: en el móvil, el de la pantalla. */
    static int anchoHoja(Activity a) { return a.getResources().getDisplayMetrics().widthPixels; }

    /** En la sincronización, el móvil espera y el ordenador lo busca. */
    static final boolean ESPERA = true;
}
