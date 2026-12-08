package com.memo.tarjetas;

import android.app.Activity;
import android.content.Intent;

/** Entradas a CapturaActivity desde el + › Tarjeta. */
final class Captura {
    static void pdf(Activity a) { a.startActivity(new Intent(a, CapturaActivity.class).putExtra("modo", "pdf")); }
    static void camara(Activity a) { a.startActivity(new Intent(a, CapturaActivity.class).putExtra("modo", "camara")); }
}
