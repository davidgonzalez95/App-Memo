package com.memo.tarjetas;

import android.content.Context;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

/**
 * Un documento con su índice a la izquierda. El índice se ensancha arrastrando la raya que los separa y se quita con
 * «Ocultar» (o arrastrándola hasta el borde); entonces queda una tira estrecha para volver a sacarlo.
 */
final class Indice extends LinearLayout {
    static final int MIN = 200, MAX = 560, NORMAL = 290;
    final LinearLayout izq, tira;
    final View raya;
    int ancho;   // del índice, en dp
    boolean fuera;

    Indice(Context c, String titulo, View indice, View doc) {
        super(c);
        setOrientation(HORIZONTAL);
        setGravity(Gravity.TOP);
        Ajustes aj = Col.get(c).aj;
        ancho = Math.max(MIN, Math.min(MAX, aj.entero("indiceAncho", NORMAL)));
        fuera = aj.si("indiceFuera", false);

        izq = UI.columna(c);
        LinearLayout cab = UI.fila(c);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.setPadding(UI.dp(c, 24), 0, UI.dp(c, 4), 0);
        TextView t = UI.texto(c, titulo, 14, UI.GRIS);
        t.setSingleLine(true);
        cab.addView(t, UI.lpPeso(1));
        cab.addView(pieza("‹  Ocultar", v -> pon(true)));
        izq.addView(cab, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(c, 40)));
        izq.addView(UI.linea(c));
        izq.addView(indice, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        addView(izq, new LayoutParams(UI.dp(c, ancho), ViewGroup.LayoutParams.MATCH_PARENT));

        tira = UI.columna(c);
        TextView saca = pieza("›", v -> pon(false));
        saca.setTextSize(20);
        saca.setGravity(Gravity.CENTER);
        saca.setPadding(0, 0, 0, 0);
        saca.setContentDescription("Mostrar los días");
        saca.setTextColor(UI.TINTA);
        tira.addView(saca, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(c, 40)));   // donde estaba «Ocultar»
        tira.addView(UI.linea(c));
        addView(tira, new LayoutParams(UI.dp(c, 32), ViewGroup.LayoutParams.MATCH_PARENT));

        raya = new escritorio.Tirador(c, UI.LINEA, UI.ACENTO);
        raya.setOnTouchListener(new OnTouchListener() {
            float x0;
            int a0;
            @Override public boolean onTouch(View v, MotionEvent e) {
                float d = getResources().getDisplayMetrics().density;
                if (e.getAction() == MotionEvent.ACTION_DOWN) { x0 = e.getRawX(); a0 = fuera ? 32 : ancho; }
                else if (e.getAction() == MotionEvent.ACTION_MOVE) {
                    int a = Math.round(a0 + (e.getRawX() - x0) / d);
                    if (Math.abs(a - a0) < 3 && !fuera) return true;
                    boolean f = a < MIN - 70;   // empujada hasta el borde: se quita
                    int n = Math.max(MIN, Math.min(MAX, a));
                    if (f == fuera && n == ancho) return true;
                    if (!f) ancho = n;
                    fuera = f;
                    coloca();
                } else guarda();
                return true;
            }
        });
        addView(raya, new LayoutParams(UI.dp(c, 7), ViewGroup.LayoutParams.MATCH_PARENT));
        addView(doc, new LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1));
        coloca();
    }

    private TextView pieza(String t, OnClickListener al) {
        TextView v = UI.texto(getContext(), t, 13.5f, UI.GRIS);
        v.setSingleLine(true);
        v.setPadding(UI.dp(getContext(), 10), UI.dp(getContext(), 8), UI.dp(getContext(), 10), UI.dp(getContext(), 8));
        UI.pulsable(v);
        v.setOnClickListener(al);
        return v;
    }

    void pon(boolean f) {
        fuera = f;
        coloca();
        guarda();
    }

    private void guarda() {
        Ajustes aj = Col.get(getContext()).aj;
        aj.pon("indiceAncho", ancho);
        aj.pon("indiceFuera", fuera);
    }

    private void coloca() {
        izq.setVisibility(fuera ? GONE : VISIBLE);
        tira.setVisibility(fuera ? VISIBLE : GONE);
        izq.getLayoutParams().width = UI.dp(getContext(), ancho);
        requestLayout();
        izq.requestLayout();
    }
}
