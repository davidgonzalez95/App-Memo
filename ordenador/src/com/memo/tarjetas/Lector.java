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

/** Lector de un documento en hojas: se ven enteras, de una en una o de dos en dos, y debajo está la barra para pasarlas. */
final class Lector extends LinearLayout {
    final Hojas hojas;
    final ScrollView sv;
    final LinearLayout barra;
    final TextView antes, donde, despues, una, dos;

    Lector(Context c, Hojas h) {
        super(c);
        setOrientation(VERTICAL);
        hojas = h;
        h.lector = this;
        h.quiere = Col.get(c).aj.entero("hojasVista", 2) == 1 ? 1 : 2;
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
        una = pieza("1 página", v -> vista(1));
        dos = pieza("2 páginas", v -> vista(2));
        barra.addView(antes);
        barra.addView(donde, new LayoutParams(UI.dp(c, 130), ViewGroup.LayoutParams.WRAP_CONTENT));
        barra.addView(despues);
        barra.addView(new View(c), new LayoutParams(0, 1, 1));
        barra.addView(una);
        barra.addView(dos);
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

    void vista(int n) {
        if (n == hojas.quiere) return;
        Col.get(getContext()).aj.pon("hojasVista", n);
        hojas.cambia(n);
        marca();
    }

    void marca() {
        una.setTextColor(hojas.quiere == 1 ? UI.ACENTO : UI.GRIS);
        dos.setTextColor(hojas.quiere == 2 ? UI.ACENTO : UI.GRIS);
    }

    /** Las hojas ocupan el alto que queda: hay que saberlo antes de repartirlas. */
    @Override protected void onMeasure(int w, int h) {
        int alto = MeasureSpec.getSize(h) - UI.dp(getContext(), 44) - Math.max(1, UI.dp(getContext(), 1));
        if (alto != hojas.ventana) { hojas.guardaSitio(); hojas.ventana = alto; hojas.requestLayout(); }
        boolean caben = hojas.caben(MeasureSpec.getSize(w));
        una.setVisibility(caben ? VISIBLE : GONE);
        dos.setVisibility(caben ? VISIBLE : GONE);
        super.onMeasure(w, h);
    }

    void actualiza() {
        int a = hojas.fila, n = hojas.filas.size();
        donde.setText(hojas.rotulo());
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
