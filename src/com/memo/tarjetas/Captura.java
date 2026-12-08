package com.memo.tarjetas;

import android.app.Activity;
import android.content.Intent;

/** Entradas a CapturaActivity desde el + › Tarjeta. */
final class Captura {
    static void archivo(Activity a) { a.startActivity(new Intent(a, CapturaActivity.class).putExtra("modo", "archivo")); }
    static void camara(Activity a) { a.startActivity(new Intent(a, CapturaActivity.class).putExtra("modo", "camara")); }
}
