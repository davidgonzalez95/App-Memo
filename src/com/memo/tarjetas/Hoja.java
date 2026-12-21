package com.memo.tarjetas;

import android.app.Activity;
import android.app.Dialog;
import android.graphics.Color;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.GradientDrawable;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

/** Hoja inferior como en Foco: fondo blanco, esquinas de arriba redondas, se cierra tocando fuera. */
public class Hoja {

    public final Dialog d;
    public final LinearLayout cuerpo;
    final Activity a;

    public Hoja(Activity a, String titulo) {
        this.a = a;
        d = new Dialog(a);
        d.requestWindowFeature(Window.FEATURE_NO_TITLE);
        LinearLayout raiz = UI.columna(a);
        GradientDrawable g = new GradientDrawable();
        g.setColor(UI.BLANCO);
        float r = UI.dp(a, 22);
        g.setCornerRadii(new float[]{r, r, r, r, 0, 0, 0, 0});
        raiz.setBackground(g);
        raiz.setPadding(UI.dp(a, 20), UI.dp(a, 4), UI.dp(a, 20), UI.dp(a, 22));
        // Cabecera (asa + título): se puede arrastrar hacia abajo para cerrar la hoja.
        LinearLayout cab = UI.columna(a);
        View asa = new View(a);
        asa.setBackground(UI.redondo(UI.BORDE, 3, a));
        LinearLayout.LayoutParams la = new LinearLayout.LayoutParams(UI.dp(a, 38), UI.dp(a, 4));
        la.gravity = Gravity.CENTER_HORIZONTAL;
        la.bottomMargin = UI.dp(a, 14);
        cab.addView(asa, la);
        if (titulo != null) {
            TextView t = UI.negrita(a, titulo, 17, UI.TINTA);
            cab.addView(t);
            UI.margen(t, a, 0, 0, 0, 10);
        }
        cab.setPadding(0, UI.dp(a, 6), 0, 0);
        raiz.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        final View hoja = raiz;
        cab.setOnTouchListener(new View.OnTouchListener() {
            float y0; android.view.VelocityTracker vt;
            @Override public boolean onTouch(View v, android.view.MotionEvent e) {
                switch (e.getActionMasked()) {
                    case android.view.MotionEvent.ACTION_DOWN:
                        y0 = e.getRawY(); vt = android.view.VelocityTracker.obtain(); vt.addMovement(e); return true;
                    case android.view.MotionEvent.ACTION_MOVE:
                        if (vt != null) vt.addMovement(e);
                        hoja.setTranslationY(Math.max(0, e.getRawY() - y0)); return true;
                    case android.view.MotionEvent.ACTION_UP:
                    case android.view.MotionEvent.ACTION_CANCEL:
                        float vy = 0;
                        if (vt != null) { vt.addMovement(e); vt.computeCurrentVelocity(1000); vy = vt.getYVelocity(); vt.recycle(); vt = null; }
                        float dy = hoja.getTranslationY();
                        if (dy > hoja.getHeight() * 0.25f || vy > UI.dp(Hoja.this.a, 600)) {
                            hoja.animate().translationY(hoja.getHeight()).setDuration(160).withEndAction(new Runnable() { @Override public void run() { cierra(); } }).start();
                        } else hoja.animate().translationY(0).setDuration(160).start();
                        return true;
                }
                return false;
            }
        });
        cuerpo = UI.columna(a);
        ScrollView sv = new ScrollView(a);
        sv.addView(cuerpo);
        raiz.addView(sv, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        d.setContentView(raiz);
        Window w = d.getWindow();
        w.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
        w.setGravity(Gravity.BOTTOM);
        w.setLayout(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        w.addFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);
        w.setDimAmount(0.32f);
        w.setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);
        d.setCanceledOnTouchOutside(true);
    }

    public Hoja muestra() { if (UI.viva(a)) d.show(); return this; }
    public void cierra() {
        try { if (d.isShowing()) d.dismiss(); } catch (IllegalArgumentException e) { /* ventana ya retirada */ }
    }

    /** Opcion de la lista. Cierra la hoja y ejecuta la accion. */
    public TextView opcion(String texto, String detalle, final Runnable accion) {
        LinearLayout f = UI.fila(a);
        f.setPadding(0, UI.dp(a, 14), 0, UI.dp(a, 14));
        TextView t = UI.texto(a, texto, 15.5f, UI.TINTA);
        if (detalle == null) f.addView(t, UI.lpPeso(1));
        else if (texto.length() + detalle.length() > 30 && !detalle.equals("✓") && !detalle.equals("›")) {
            // Detalle largo: debajo del título y entero, en vez de cortarlo con «…».
            LinearLayout col = UI.columna(a);
            col.addView(t);
            TextView d = UI.texto(a, detalle, 13.5f, UI.GRIS);
            col.addView(d);
            UI.margen(d, a, 0, 3, 0, 0);
            f.addView(col, UI.lpPeso(1));
        } else {
            // El título nunca se parte; el detalle ocupa lo que quede y se corta con "…".
            t.setSingleLine(true);
            f.addView(t);
            TextView d = UI.texto(a, detalle, 14, UI.GRIS);
            // maxLines en vez de singleLine: con singleLine + gravity END Android mide mal y corta la última letra.
            d.setMaxLines(1);
            d.setEllipsize(android.text.TextUtils.TruncateAt.END);
            d.setGravity(android.view.Gravity.END | android.view.Gravity.CENTER_VERTICAL);
            d.setPadding(0, 0, UI.dp(a, 2), 0);
            f.addView(d, UI.lpPeso(1));
            UI.margen(d, a, 16, 0, 0, 0);
        }
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { cierra(); if (accion != null) accion.run(); }
        });
        if (cuerpo.getChildCount() > 0) cuerpo.addView(UI.linea(a));
        cuerpo.addView(f);
        return t;
    }

    /**
     * Opciones grandes, como en Finanzas: icono, nombre y una línea de ayuda, de dos en dos.
     * Si son impares, la última ocupa todo el ancho y va en horizontal (más baja).
     */
    public void baldosas(String[] iconos, String[] nombres, String[] ayudas, final Runnable[] acciones) {
        int n = nombres.length;
        LinearLayout fila = null;
        for (int i = 0; i < n; i++) {
            boolean ancha = n % 2 == 1 && i == n - 1;
            if (fila == null || fila.getChildCount() == 2 || ancha) {
                fila = UI.fila(a);
                LinearLayout.LayoutParams lf = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
                if (cuerpo.getChildCount() > 0) lf.topMargin = UI.dp(a, 10);
                cuerpo.addView(fila, lf);
            }
            LinearLayout b = ancha ? UI.fila(a) : UI.columna(a);
            b.setGravity(Gravity.CENTER);
            b.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 14, a));
            int pv = UI.dp(a, ancha ? 14 : 20);
            b.setPadding(UI.dp(a, 10), pv, UI.dp(a, 10), pv);
            android.widget.ImageView ic = new android.widget.ImageView(a);
            ic.setImageResource(a.getResources().getIdentifier(iconos[i], "drawable", a.getPackageName()));
            ic.setColorFilter(UI.VERDE);
            int lado = UI.dp(a, ancha ? 22 : 28);
            b.addView(ic, new LinearLayout.LayoutParams(lado, lado));
            LinearLayout tx = UI.columna(a);
            tx.setGravity(ancha ? Gravity.START : Gravity.CENTER_HORIZONTAL);
            TextView t = UI.negrita(a, nombres[i], 15, UI.TINTA);
            t.setGravity(Gravity.CENTER);
            tx.addView(t);
            if (ayudas != null && ayudas[i] != null) {
                TextView s = UI.texto(a, ayudas[i], 12.5f, UI.GRIS);
                s.setGravity(Gravity.CENTER);
                tx.addView(s);
                UI.margen(s, a, 0, 2, 0, 0);
            }
            b.addView(tx);
            if (ancha) UI.margen(tx, a, 12, 0, 0, 0); else UI.margen(tx, a, 0, 8, 0, 0);
            UI.pulsable(b);
            final Runnable ac = acciones[i];
            b.setOnClickListener(new View.OnClickListener() {
                @Override public void onClick(View v) { cierra(); if (ac != null) ac.run(); }
            });
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f);
            if (fila.getChildCount() > 0) lp.leftMargin = UI.dp(a, 10);
            fila.addView(b, lp);
        }
    }

    public void anade(View v) { cuerpo.addView(v); }

    /** Pregunta de si o no con un boton de color para lo peligroso. */
    public static void confirma(Activity a, String titulo, String texto, String si, boolean peligro, final Runnable accion) {
        final Hoja h = new Hoja(a, titulo);
        TextView t = UI.texto(a, texto, 14.5f, UI.GRIS);
        h.anade(t);
        TextView b = UI.boton(a, si, true);
        if (peligro) b.setBackground(UI.redondo(UI.ROJO, 13, a));
        b.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { h.cierra(); accion.run(); }
        });
        h.anade(b);
        UI.margen(b, a, 0, 18, 0, 0);
        ((LinearLayout.LayoutParams) b.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        TextView no = UI.boton(a, "Cancelar", false);
        no.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { h.cierra(); } });
        h.anade(no);
        UI.margen(no, a, 0, 8, 0, 0);
        ((LinearLayout.LayoutParams) no.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.muestra();
    }

    public interface Valor { void listo(String v); }

    /** Pide un valor (numero o texto) y lo devuelve al guardar. */
    public static void pide(Activity a, String titulo, String explicacion, String actual, boolean numero, final Valor al) {
        final Hoja h = new Hoja(a, titulo);
        if (explicacion != null) {
            TextView t = UI.texto(a, explicacion, 13.5f, UI.GRIS);
            h.anade(t);
            UI.margen(t, a, 0, 0, 0, 12);
        }
        final android.widget.EditText e = UI.campo(a, "");
        e.setText(actual);
        e.setSelectAllOnFocus(true);
        if (numero) e.setInputType(android.text.InputType.TYPE_CLASS_NUMBER);
        h.anade(e);
        ((LinearLayout.LayoutParams) e.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        TextView b = UI.boton(a, "Guardar", true);
        b.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { h.cierra(); al.listo(e.getText().toString().trim()); }
        });
        h.anade(b);
        UI.margen(b, a, 0, 14, 0, 0);
        ((LinearLayout.LayoutParams) b.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.muestra();
        e.requestFocus();
        h.d.getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_STATE_VISIBLE | WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);
    }
}
