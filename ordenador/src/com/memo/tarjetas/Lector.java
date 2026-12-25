package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

/** Lector de un documento en hojas: se ven enteras y debajo está la barra
 * para pasarlas y para el zoom. Alejando se pasa de una hoja con la letra grande a dos a la vez. */
final class Lector extends LinearLayout {
    final Hojas hojas;
    final ScrollView sv;
    final LinearLayout barra;
    final TextView antes, donde, despues, menos, cuanto, mas;
    static final int[] ZOOM = {80, 90, 100, 125, 150, 175, 200, 250};
    static final int NORMAL = 125;
    private int medido;
    private float rueda;
    private long ultimo;

    Lector(Context c, Hojas h) {
        super(c);
        setOrientation(VERTICAL);
        hojas = h;
        h.lector = this;
        h.zoom = Math.max(ZOOM[0], Math.min(ZOOM[ZOOM.length - 1], Col.get(c).aj.entero("hojasZoom", NORMAL)));
        sv = new ScrollView(c);
        sv.setFillViewport(true);
        sv.addView(h, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        addView(sv, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        addView(UI.linea(c));
        barra = UI.fila(c);
        barra.setGravity(Gravity.CENTER_VERTICAL);
        barra.setBackgroundColor(UI.BLANCO);
        barra.setPadding(UI.dp(c, 16), 0, UI.dp(c, 16), 0);
        antes = pieza("‹  Anterior", v -> hojas.pasa(-1));
        donde = UI.texto(c, "", 13.5f, UI.GRIS);
        donde.setSingleLine(true);
        donde.setGravity(Gravity.CENTER);
        despues = pieza("Siguiente  ›", v -> hojas.pasa(1));
        menos = pieza("−", v -> acerca(-1));
        mas = pieza("+", v -> acerca(1));
        menos.setTextSize(20);
        mas.setTextSize(20);
        menos.setContentDescription("Alejar");
        mas.setContentDescription("Acercar");
        cuanto = pieza("", v -> pon(NORMAL));   // tocar el número vuelve al tamaño normal
        cuanto.setGravity(Gravity.CENTER);
        barra.addView(antes);
        barra.addView(donde, new LayoutParams(UI.dp(c, 130), ViewGroup.LayoutParams.WRAP_CONTENT));
        barra.addView(despues);
        barra.addView(new View(c), new LayoutParams(0, 1, 1));
        barra.addView(menos);
        barra.addView(cuanto, new LayoutParams(UI.dp(c, 72), ViewGroup.LayoutParams.WRAP_CONTENT));
        barra.addView(mas);
        addView(barra, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(c, 44)));
        marca();
    }

    TextView pieza(String t, OnClickListener al) {
        TextView v = UI.texto(getContext(), t, 14, UI.TINTA);
        v.setSingleLine(true);
        v.setPadding(UI.dp(getContext(), 12), UI.dp(getContext(), 9), UI.dp(getContext(), 12), UI.dp(getContext(), 9));
        UI.pulsable(v);
        v.setOnClickListener(al);
        return v;
    }

    /** Un paso más cerca (1) o más lejos (-1). */
    void acerca(int d) {
        int z = hojas.zoom;
        if (d > 0) { for (int x : ZOOM) if (x > z) { pon(x); return; } }
        else for (int i = ZOOM.length - 1; i >= 0; i--) if (ZOOM[i] < z) { pon(ZOOM[i]); return; }
    }

    void pon(int z) {
        if (z == hojas.zoom) return;
        Col.get(getContext()).aj.pon("hojasZoom", z);
        hojas.cambia(z);
        marca();
    }

    /** Ctrl + rueda, o el pellizco del panel táctil (que Windows manda igual). */
    void rueda(float d) {
        long t = System.currentTimeMillis();
        if (t - ultimo > 400 || d * rueda < 0) rueda = 0;
        ultimo = t;
        rueda += d;
        if (Math.abs(rueda) >= .95f) { acerca(rueda < 0 ? 1 : -1); rueda = 0; }
    }

    void marca() {
        cuanto.setText(hojas.zoom + " %");
        menos.setAlpha(hojas.zoom > ZOOM[0] ? 1f : .3f);
        mas.setAlpha(hojas.zoom < ZOOM[ZOOM.length - 1] ? 1f : .3f);
    }

    /** Las hojas ocupan el alto que queda: hay que saberlo antes de repartirlas. */
    @Override protected void onMeasure(int w, int h) {
        int alto = MeasureSpec.getSize(h) - UI.dp(getContext(), 44) - Math.max(1, UI.dp(getContext(), 1));
        int ancho = MeasureSpec.getSize(w);
        if (ancho <= 0 || alto <= 0 || MeasureSpec.getMode(w) != MeasureSpec.EXACTLY || MeasureSpec.getMode(h) != MeasureSpec.EXACTLY) { super.onMeasure(w, h); return; }   // tanteo del panel, no la medida buena
        if (alto != hojas.ventana || ancho != medido) { hojas.guardaSitio(); hojas.ventana = alto; medido = ancho; hojas.requestLayout(); }
        super.onMeasure(w, h);
    }

    void actualiza() {
        int a = hojas.fila, n = hojas.filas.size();
        String t = hojas.rotulo();
        if (!t.contentEquals(donde.getText())) donde.setText(t);   // cambiar el texto pide otra colocación: solo si hace falta
        antes.setAlpha(a > 0 ? 1f : .3f);
        despues.setAlpha(a < n - 1 ? 1f : .3f);
    }

    /** El que hay en pantalla, si lo hay (para el teclado). */
    static Lector abierto(Activity a) {
        View r = escritorio.Ventana.raizActiva();
        final Lector[] l = {null};
        if (r instanceof ViewGroup) ((ViewGroup) r).todas(v -> { if (v instanceof Lector && v.getWidth() > 0) l[0] = (Lector) v; });
        return l[0];
    }
}
