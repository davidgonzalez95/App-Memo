package com.memo.tarjetas;

import android.content.res.ColorStateList;
import android.graphics.Typeface;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

import java.util.List;

/** Las hojas de la sincronización: el código que enseña el móvil, dónde se escribe en el ordenador y cómo va. */
class SincroPantalla {
    final MainActivity a;
    private Sincro.Servidor servidor;
    private Hoja marcha, hojaCodigo;
    private TextView estado, codigo;

    SincroPantalla(MainActivity a) { this.a = a; }

    // ---------------- Móvil ----------------

    /** Con Memo abierto en la pantalla principal y ya enlazado (o enseñando el código), el ordenador puede encontrar el móvil. */
    void vuelve() {
        if (!Plataforma.ESPERA) return;
        if (servidor == null) servidor = new Sincro.Servidor(a, oyente());
        if (Sincro.enlazado(a) || servidor.codigo != null) servidor.arranca();
    }

    void sale() { if (servidor != null) servidor.para(); }

    void espera() {
        vuelve();
        if (servidor == null) return;
        if (Sincro.enlazado(a)) {
            Hoja h = new Hoja(a, "Sincronizar con el ordenador");
            texto(h, "Enlazado con " + Sincro.enlace(a).optString("nombre") + ", " + Sincro.cuando(a) + ".\n\nDeja Memo abierto aquí, en la pantalla principal, y pulsa Sincronizar en el ordenador. Los dos tienen que estar en la misma Wi-Fi." + donde(), 0);
            h.opcion("Enlazar otro ordenador", "deja de estar enlazado con este", new Runnable() { @Override public void run() { ensenaCodigo(); } });
            h.opcion("Quitar el enlace", null, new Runnable() { @Override public void run() { Sincro.desenlaza(a); servidor.para(); a.pinta(); } });
            h.muestra();
        } else ensenaCodigo();
    }

    private static String donde() {
        List<String> d = Sincro.direcciones();
        return d.isEmpty() ? "\n\nAhora mismo este móvil no está en ninguna Wi-Fi." : "\n\nDirección de este móvil: " + d.get(0);
    }

    private void ensenaCodigo() {
        servidor.codigo = Sincro.codigoNuevo();
        servidor.arranca();
        final Hoja h = hojaCodigo = new Hoja(a, "Enlazar con el ordenador");
        texto(h, "En Memo del ordenador, entra en Ajustes › Datos y copias › Sincronizar con el móvil y escribe este código:", 0);
        codigo = UI.texto(a, bonito(servidor.codigo), 24, UI.TINTA);
        codigo.setTypeface(Typeface.MONOSPACE);
        codigo.setTextIsSelectable(true);
        codigo.setGravity(Gravity.CENTER);
        ancho(h, codigo, 18);
        texto(h, "Los dos tienen que estar en la misma Wi-Fi. Los datos van cifrados de uno a otro, sin pasar por internet." + donde(), 18);
        h.d.setOnDismissListener(new android.content.DialogInterface.OnDismissListener() {
            @Override public void onDismiss(android.content.DialogInterface d) {
                hojaCodigo = null;
                servidor.codigo = null;
                if (!Sincro.enlazado(a)) servidor.para();
            }
        });
        h.muestra();
    }

    private static String bonito(String c) { return c.substring(0, 4) + " " + c.substring(4); }

    private void ui(final Runnable r) { a.runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(a)) r.run(); } }); }

    private Sincro.Oyente oyente() {
        return new Sincro.Oyente() {
            @Override public void codigo(final String nuevo) { ui(new Runnable() { @Override public void run() { if (codigo != null) codigo.setText(bonito(nuevo)); } }); }
            @Override public void enlazado(final String nombre) { ui(new Runnable() { @Override public void run() {
                if (hojaCodigo != null) hojaCodigo.cierra();
                servidor.arranca();
                a.pinta();
                android.widget.Toast.makeText(a, "Enlazado con " + nombre, android.widget.Toast.LENGTH_SHORT).show();
            } }); }
            @Override public void empieza() { ui(new Runnable() { @Override public void run() { abre("Sincronizando con el ordenador"); } }); }
            @Override public void paso(String que) { di(que); }
            @Override public void acaba(final String error, final String resumen, final boolean cambio) { ui(new Runnable() { @Override public void run() {
                cierra();
                if (cambio) recarga(); else a.pinta();
                if (error != null) aviso("No se ha terminado de sincronizar", error, true);
                else if (resumen != null && !resumen.isEmpty()) aviso("Sincronizado", resumen, false);
            } }); }
        };
    }

    // ---------------- Ordenador ----------------

    void opciones() {
        Hoja h = new Hoja(a, "Sincronizar con el móvil");
        texto(h, "Enlazado con " + Sincro.enlace(a).optString("nombre") + ", " + Sincro.cuando(a) + ".", 0);
        h.opcion("Sincronizar ahora", "con Memo abierto en el móvil", new Runnable() { @Override public void run() { sincroniza(); } });
        h.opcion("Enlazar otro móvil", null, new Runnable() { @Override public void run() { enlaza(); } });
        h.opcion("Quitar el enlace", null, new Runnable() { @Override public void run() { Sincro.desenlaza(a); a.pinta(); } });
        h.muestra();
    }

    void enlaza() {
        final Hoja h = new Hoja(a, "Enlazar con el móvil");
        texto(h, "En Memo del móvil, entra en Ajustes › Datos y copias › Sincronizar con el ordenador. Escribe aquí el código que sale. Los dos tienen que estar en la misma Wi-Fi.", 0);
        final EditText e = UI.campo(a, "Código del móvil");
        e.setInputType(android.text.InputType.TYPE_CLASS_TEXT | android.text.InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        ancho(h, e, 14);
        final EditText d = UI.campo(a, "Dirección del móvil (solo si no lo encuentra)");
        d.setInputType(android.text.InputType.TYPE_CLASS_TEXT | android.text.InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        ancho(h, d, 10);
        final TextView mal = UI.texto(a, "", 13.5f, UI.ROJO);
        mal.setVisibility(View.GONE);
        ancho(h, mal, 10);
        final TextView b = UI.boton(a, "Enlazar y sincronizar", true);
        final Runnable va = new Runnable() { @Override public void run() {
            if (!b.isEnabled()) return;
            mal.setVisibility(View.GONE);
            b.setEnabled(false);
            b.setText("Buscando el móvil…");
            final String cod = e.getText().toString(), dir = d.getText().toString();
            new Thread(new Runnable() { @Override public void run() {
                String x = null;
                try { Sincro.enlaza(a, cod, dir); }
                catch (Sincro.Fallo f) { x = f.getMessage(); }
                catch (Throwable f) { android.util.Log.e("Memo", "enlaza", f); x = "No se ha podido enlazar. Prueba otra vez."; }
                final String fin = x;
                ui(new Runnable() { @Override public void run() {
                    b.setEnabled(true);
                    b.setText("Enlazar y sincronizar");
                    if (fin != null) { mal.setText(fin); mal.setVisibility(View.VISIBLE); return; }
                    boolean abierta = h.d.isShowing();
                    h.cierra();
                    a.pinta();
                    if (abierta) sincroniza();
                } });
            } }, "memo-enlaza").start();
        } };
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { va.run(); } });
        TextView.OnEditorActionListener intro = new TextView.OnEditorActionListener() { @Override public boolean onEditorAction(TextView v, int id, android.view.KeyEvent k) { va.run(); return true; } };
        for (EditText x : new EditText[]{e, d}) { x.setImeOptions(android.view.inputmethod.EditorInfo.IME_ACTION_DONE); x.setOnEditorActionListener(intro); }
        ancho(h, b, 14);
        h.muestra();
        e.requestFocus();
    }

    void sincroniza() {
        if (marcha != null) return;
        abre("Sincronizando con el móvil");
        new Thread(new Runnable() { @Override public void run() {
            String r = null, x = null;
            try {
                r = Sincro.sincroniza(a, new Sincro.Pregunta() {
                    @Override public boolean borrar(int enMovil, int aqui) throws Exception { return pregunta(enMovil, aqui); }
                }, new Sincro.Avance() { @Override public void paso(String que) { di(que); } });
            } catch (Sincro.Fallo f) { x = f.getMessage(); }
            catch (Junta.Distintas f) { x = f.getMessage(); }
            catch (Throwable f) { android.util.Log.e("Memo", "sincro", f); x = "No se ha podido sincronizar (" + (f.getMessage() == null ? f.toString() : f.getMessage()) + ")."; }
            final String bien = r, mal = x;
            ui(new Runnable() { @Override public void run() {
                cierra();
                recarga();
                if (mal != null) aviso("No se ha podido sincronizar", mal, true); else aviso("Sincronizado", bien, false);
            } });
        } }, "memo-sincroniza").start();
    }

    /** Se pregunta desde el hilo de la sincronización, que espera la respuesta. */
    private boolean pregunta(final int enMovil, final int aqui) throws Exception {
        final Boolean[] r = {null};
        ui(new Runnable() { @Override public void run() {
            Hoja h = new Hoja(a, "¿Borrar también en el otro?");
            String que = (enMovil > 0 ? "En el móvil has borrado " + enMovil + (enMovil == 1 ? " nota. " : " notas. ") : "") + (aqui > 0 ? "En el ordenador has borrado " + aqui + (aqui == 1 ? " nota. " : " notas. ") : "");
            texto(h, que + "Si no recuerdas haberlo hecho, recupéralas.", 0);
            h.opcion("Recuperarlas en los dos", null, new Runnable() { @Override public void run() { pon(false); } });
            h.opcion("Borrarlas en los dos", null, new Runnable() { @Override public void run() { pon(true); } });
            h.d.setCancelable(false);
            h.muestra();
        }
            void pon(boolean v) { synchronized (r) { r[0] = v; r.notifyAll(); } }
        });
        synchronized (r) { while (r[0] == null) r.wait(); return r[0]; }
    }

    // ---------------- Común ----------------

    private void abre(String titulo) {
        if (marcha != null) marcha.cierra();
        marcha = new Hoja(a, titulo);
        estado = UI.texto(a, "Empezando…", 14.5f, UI.GRIS);
        marcha.anade(estado);
        ProgressBar pb = new ProgressBar(a, null, android.R.attr.progressBarStyleHorizontal);
        pb.setIndeterminate(true);
        pb.setIndeterminateTintList(ColorStateList.valueOf(UI.VERDE));
        ancho(marcha, pb, 12);
        texto(marcha, "Deja Memo abierto en los dos hasta que termine.", 8);
        marcha.d.setCancelable(false);
        marcha.muestra();
        a.getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }

    private void di(final String que) { ui(new Runnable() { @Override public void run() { if (estado != null) estado.setText(que); } }); }

    private void cierra() {
        a.getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (marcha != null) marcha.cierra();
        marcha = null;
        estado = null;
    }

    private void recarga() {
        a.col.desentierra();
        a.col.cuenta();
        a.pinta();
    }

    private void aviso(String titulo, String que, boolean mal) {
        Hoja h = new Hoja(a, titulo);
        h.anade(UI.texto(a, que, 14.5f, mal ? UI.ROJO : UI.TINTA));
        h.muestra();
    }

    private void texto(Hoja h, String s, int arriba) { TextView t = UI.texto(a, s, 14, UI.GRIS); h.anade(t); UI.margen(t, a, 0, arriba, 0, 0); }

    private void ancho(Hoja h, View v, int arriba) {
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.topMargin = UI.dp(a, arriba);
        h.cuerpo.addView(v, lp);
    }
}
