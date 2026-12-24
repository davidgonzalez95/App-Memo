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
        g.setCornerRadii(new float[]{r, r, r, r, Plataforma.ORDENADOR ? r : 0, Plataforma.ORDENADOR ? r : 0, Plataforma.ORDENADOR ? r : 0, Plataforma.ORDENADOR ? r : 0});
        raiz.setBackground(g);
        raiz.setPadding(UI.dp(a, 20), UI.dp(a, 4), UI.dp(a, 20), UI.dp(a, 22));
        // Cabecera (asa + título): se puede arrastrar hacia abajo para cerrar la hoja.
        LinearLayout cab = UI.columna(a);
        View asa = new View(a);
        asa.setBackground(UI.redondo(UI.BORDE, 3, a));
        LinearLayout.LayoutParams la = new LinearLayout.LayoutParams(UI.dp(a, 38), UI.dp(a, 4));
        la.gravity = Gravity.CENTER_HORIZONTAL;
        la.bottomMargin = UI.dp(a, 14);
        if (!Plataforma.ORDENADOR) cab.addView(asa, la); else cab.addView(new View(a), new LinearLayout.LayoutParams(1, UI.dp(a, 10)));
        if (titulo != null) {
            TextView t = UI.negrita(a, titulo, 17, UI.TINTA);
            cab.addView(t);
            UI.margen(t, a, 0, 0, 0, 10);
        }
        cab.setPadding(0, UI.dp(a, 6), 0, 0);
        raiz.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        final View hoja = raiz;
        if (!Plataforma.ORDENADOR) cab.setOnTouchListener(new View.OnTouchListener() {
            float y0; android.view.VelocityTracker vt;
            @Override public boolean onTouch(View v, android.view.MotionEvent e) {
                switch (e.getActionMasked()) {
                    case android.view.MotionEvent.ACTION_DOWN:
                        y0 = e.getRawY(); vt = android.view.VelocityTracker.obtain(); crudo(vt, e); return true;
                    case android.view.MotionEvent.ACTION_MOVE:
                        if (vt != null) crudo(vt, e);
                        hoja.setTranslationY(Math.max(0, e.getRawY() - y0)); return true;
                    case android.view.MotionEvent.ACTION_UP:
                    case android.view.MotionEvent.ACTION_CANCEL:
                        float vy = 0;
                        if (vt != null) { crudo(vt, e); vt.computeCurrentVelocity(1000); vy = vt.getYVelocity(); vt.recycle(); vt = null; }
                        float dy = hoja.getTranslationY();
                        if (dy > Math.min(hoja.getHeight() * 0.2f, UI.dp(Hoja.this.a, 140)) || vy > UI.dp(Hoja.this.a, 350)) {
                            hoja.animate().translationY(hoja.getHeight()).setDuration(160).withEndAction(new Runnable() { @Override public void run() { cierra(); } }).start();
                        } else hoja.animate().translationY(0).setDuration(160).start();
                        return true;
                }
                return false;
            }
        });
        cuerpo = UI.columna(a);
        ScrollView sv = new Cuadrada(a, cuerpo, hoja, this);
        sv.addView(cuerpo);
        if (Plataforma.ORDENADOR) { // sitio a la derecha para la barra de desplazamiento
            raiz.setPadding(UI.dp(a, 20), UI.dp(a, 4), UI.dp(a, 5), UI.dp(a, 22));
            cab.setPadding(0, UI.dp(a, 6), UI.dp(a, 15), 0);
            cuerpo.setPadding(0, 0, UI.dp(a, 15), 0);
        }
        raiz.addView(sv, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        d.setContentView(raiz);
        Window w = d.getWindow();
        w.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
        w.setGravity(Plataforma.ORDENADOR ? Gravity.CENTER : Gravity.BOTTOM);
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
        if (Plataforma.ORDENADOR) { // Intro guarda
            e.setImeOptions(android.view.inputmethod.EditorInfo.IME_ACTION_DONE);
            e.setOnEditorActionListener(new TextView.OnEditorActionListener() {
                @Override public boolean onEditorAction(TextView v, int id, android.view.KeyEvent k) { h.cierra(); al.listo(e.getText().toString().trim()); return true; }
            });
        }
        h.anade(b);
        UI.margen(b, a, 0, 14, 0, 0);
        ((LinearLayout.LayoutParams) b.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.muestra();
        e.requestFocus();
        h.d.getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_STATE_VISIBLE | WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);
    }

    /** La velocidad se mide con la posición en pantalla: la hoja baja con el dedo, y en coordenadas
     *  de la propia vista el dedo casi no se mueve (por eso antes costaba cerrarla deslizando). */
    static void crudo(android.view.VelocityTracker vt, android.view.MotionEvent e) {
        android.view.MotionEvent m = android.view.MotionEvent.obtain(e);
        m.setLocation(e.getRawX(), e.getRawY());
        vt.addMovement(m);
        m.recycle();
    }

    /** Cierra la hoja con animación hacia abajo, o la devuelve a su sitio. */
    void suelta(View hoja, float vy) {
        float dy = hoja.getTranslationY();
        if (dy > Math.min(hoja.getHeight() * 0.2f, UI.dp(a, 140)) || vy > UI.dp(a, 350)) {
            hoja.animate().translationY(hoja.getHeight()).setDuration(160).withEndAction(new Runnable() { @Override public void run() { cierra(); } }).start();
        } else hoja.animate().translationY(0).setDuration(160).start();
    }

    /**
     * El cuerpo de la hoja, como las listas de Foco:
     *  - su alto acaba siempre en el borde de una fila (nunca una fila cortada abajo al abrir);
     *  - al soltar, el scroll se para en el borde de una fila: arriba si subías, abajo si bajabas;
     *  - arriba del todo, arrastrar hacia abajo baja la hoja entera y la cierra, desde cualquier sitio.
     */
    static class Cuadrada extends ScrollView {
        final LinearLayout cuerpo;
        final View hoja;
        final Hoja h;
        final int slop;
        float y0, x0, yUlt;
        boolean bajando = false;
        int ultimoScroll = 0, dir = 0;
        android.view.VelocityTracker vt;
        final Runnable ajusta = new Runnable() { @Override public void run() { encaja(); } };

        Cuadrada(Activity a, LinearLayout cuerpo, View hoja, Hoja h) {
            super(a);
            this.cuerpo = cuerpo;
            this.hoja = hoja;
            this.h = h;
            slop = android.view.ViewConfiguration.get(a).getScaledTouchSlop();
            setOverScrollMode(OVER_SCROLL_NEVER);
            setVerticalScrollBarEnabled(false);
        }

        /** Bordes de fila: arriba y abajo de cada hijo del cuerpo (las rayas finas no cuentan como fila). */
        java.util.List<Integer> bordes() {
            java.util.List<Integer> b = new java.util.ArrayList<>();
            int y = cuerpo.getPaddingTop();
            b.add(0);
            for (int i = 0; i < cuerpo.getChildCount(); i++) {
                View v = cuerpo.getChildAt(i);
                if (v.getVisibility() == GONE) continue;
                LinearLayout.LayoutParams lp = (LinearLayout.LayoutParams) v.getLayoutParams();
                int arriba = y;
                y += lp.topMargin + v.getMeasuredHeight() + lp.bottomMargin;
                if (v.getMeasuredHeight() > UI.dp(getContext(), 3)) { b.add(arriba); b.add(y); }
            }
            b.add(y + cuerpo.getPaddingBottom());
            return b;
        }

        @Override protected void onMeasure(int wm, int hm) {
            super.onMeasure(wm, hm);
            int alto = getMeasuredHeight();
            if (cuerpo.getMeasuredHeight() <= alto) return;
            int mejor = 0;
            for (int b : bordes()) if (b <= alto && b > mejor) mejor = b;
            if (mejor > alto / 2) setMeasuredDimension(getMeasuredWidth(), mejor);
        }

        @Override public boolean onInterceptTouchEvent(android.view.MotionEvent e) {
            if (Plataforma.ORDENADOR) return super.onInterceptTouchEvent(e); // con el ratón la hoja no se arrastra para cerrarla
            switch (e.getActionMasked()) {
                case android.view.MotionEvent.ACTION_DOWN:
                    y0 = yUlt = e.getRawY(); x0 = e.getRawX(); bajando = false;
                    break;
                case android.view.MotionEvent.ACTION_MOVE:
                    float dy = e.getRawY() - y0, dx = Math.abs(e.getRawX() - x0);
                    if (!canScrollVertically(-1) && dy > slop && dy > dx * 0.7f) {
                        bajando = true;
                        y0 = e.getRawY();
                        vt = android.view.VelocityTracker.obtain();
                        return true;
                    }
                    break;
            }
            return super.onInterceptTouchEvent(e);
        }

        @Override public boolean onTouchEvent(android.view.MotionEvent e) {
            if (Plataforma.ORDENADOR) return super.onTouchEvent(e);
            if (bajando) {
                if (vt != null) crudo(vt, e);
                switch (e.getActionMasked()) {
                    case android.view.MotionEvent.ACTION_MOVE:
                        hoja.setTranslationY(Math.max(0, e.getRawY() - y0));
                        return true;
                    case android.view.MotionEvent.ACTION_UP:
                    case android.view.MotionEvent.ACTION_CANCEL:
                        float vy = 0;
                        if (vt != null) { vt.computeCurrentVelocity(1000); vy = vt.getYVelocity(); vt.recycle(); vt = null; }
                        bajando = false;
                        h.suelta(hoja, vy);
                        return true;
                }
                return true;
            }
            // Si el scroll ya tenía el dedo (o llegó arriba del todo mientras subías), seguir bajando baja la hoja.
            if (e.getActionMasked() == android.view.MotionEvent.ACTION_MOVE) {
                if (e.getRawY() > yUlt && !canScrollVertically(-1)) {
                    bajando = true;
                    y0 = e.getRawY();
                    vt = android.view.VelocityTracker.obtain();
                    crudo(vt, e);
                    yUlt = e.getRawY();
                    return true;
                }
                yUlt = e.getRawY();
            } else if (e.getActionMasked() == android.view.MotionEvent.ACTION_DOWN) yUlt = e.getRawY();
            boolean r = super.onTouchEvent(e);
            int ac = e.getActionMasked();
            if (ac == android.view.MotionEvent.ACTION_UP || ac == android.view.MotionEvent.ACTION_CANCEL) {
                removeCallbacks(ajusta);
                postDelayed(ajusta, 60);
            }
            return r;
        }

        @Override protected void onScrollChanged(int l, int t, int ol, int ot) {
            super.onScrollChanged(l, t, ol, ot);
            if (t != ot) dir = t > ot ? 1 : -1;
        }

        /** Cuando el scroll se para: arriba en el borde de una fila si subías; si bajabas, que la de abajo acabe entera. */
        void encaja() {
            int y = getScrollY();
            if (y != ultimoScroll) { ultimoScroll = y; postDelayed(ajusta, 60); return; }
            int alto = getHeight(), max = Math.max(0, cuerpo.getHeight() - alto);
            if (max == 0) return;
            int mejor = y, dist = Integer.MAX_VALUE;
            for (int b : bordes()) {
                int s = dir > 0 ? b - alto : b;
                if (s < 0 || s > max) continue;
                if (Math.abs(s - y) < dist) { dist = Math.abs(s - y); mejor = s; }
            }
            if (dir > 0 && y >= max - 2) mejor = max;
            // Solo se encaja si hay un borde cerca (una hoja con un bloque largo, como la de un día, se queda donde está).
            if (mejor != y && Math.abs(mejor - y) < alto * 0.3f) smoothScrollTo(0, mejor); else mejor = y;
            ultimoScroll = mejor;
        }
    }
}
