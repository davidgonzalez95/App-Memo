package com.memo.tarjetas;

import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.res.ColorStateList;
import android.graphics.Typeface;
import android.net.Uri;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

/** La sincronización con la nube vista desde la pantalla principal: entrar con la cuenta, sincronizar a mano y sola. */
class NubePantalla {
    private static final long CADA = 5 * 60000;   // con Memo abierto, cada cuánto mira si hay algo del otro aparato

    final MainActivity a;
    private boolean delante, enMarcha;
    private boolean aMano;   // la que se ha pedido con «Sincronizar», también cuando ya sigue sin ventana
    private long ultima;
    private volatile Hoja marcha;   // también la miran los hilos de la sincronización
    private TextView estado, nota;
    private long avanza;   // cuándo se supo algo por última vez
    private static final String NOTA = "La primera vez puede tardar varios minutos si hay muchas fotos y audios. No cierres Memo.";

    /** Con la ventana de sincronizar abierta, avisa si lleva un rato sin moverse. */
    private final Runnable vigila = new Runnable() { @Override public void run() {
        if (marcha == null || nota == null) return;
        long s = (System.currentTimeMillis() - avanza) / 1000;
        nota.setText(s < 20 ? NOTA : "Lleva " + s + " segundos sin avanzar. Memo lo sigue intentando y, si no puede, te lo dirá.");
        a.hueco.postDelayed(this, 1000);
    } };

    NubePantalla(MainActivity a) { this.a = a; }

    private final Runnable sola = new Runnable() { @Override public void run() { automatica(); } };

    /** La pantalla principal se ve otra vez: al abrir Memo o al volver de estudiar. */
    void vuelve() {
        delante = true;
        cita(a.enEntrada ? 2500 : 400);
    }

    void sale() {
        delante = false;
        a.hueco.removeCallbacks(sola);
    }

    private void cita(long ms) {
        a.hueco.removeCallbacks(sola);
        if (delante && Nube.disponible() && Nube.conectada(a)) a.hueco.postDelayed(sola, ms);
    }

    /** ¿Se puede poner lo nuevo sin molestar? No si se está estudiando, hay una hoja abierta o tarjetas elegidas. */
    private boolean libre() { return delante && UI.viva(a) && !a.enEntrada && a.hasWindowFocus() && a.seleccion == null && marcha == null; }

    /** Ha pulsado «Sincronizar» con esta ya en marcha: mira la ventana y no toca nada, así que se puede terminar. */
    private boolean esperando() { return delante && UI.viva(a) && marcha != null; }

    private void automatica() {
        if (enMarcha || aMano || !delante || !Nube.conectada(a)) return;
        long falta = ultima + 15000 - System.currentTimeMillis();
        if (falta > 0) { cita(falta); return; }
        if (!libre()) { cita(a.enEntrada ? 1500 : 20000); return; }
        enMarcha = true;
        a.pintaNavegacion();
        final Context c = a.getApplicationContext();
        final boolean wifi = conWifi(c);
        new Thread(new Runnable() { @Override public void run() {
            boolean cambio = false, luego = false;
            try {
                cambio = Nube.sincroniza(c, wifi, new Nube.Pregunta() {
                    @Override public boolean borrar(int n) throws Exception { if (!libre()) throw new Nube.Luego(); return pregunta(n); }
                }, new Nube.Permiso() { @Override public boolean ahora() { return libre() || esperando(); } }, new Nube.Avance() { @Override public void paso(String que) { } }).cambio;
            } catch (Nube.Luego e) { luego = true; }
            catch (Throwable e) { /* apuntado: se ve en Ajustes */ }
            final boolean fc = cambio, fl = luego;
            ui(new Runnable() { @Override public void run() {
                enMarcha = false;
                ultima = System.currentTimeMillis();
                if (fc) recarga(); else a.pintaNavegacion();
                cita(fl ? 30000 : CADA);
            } });
        } }, "memo-nube").start();
    }

    /** Con datos móviles solo van las tarjetas y el progreso (unos pocos MB); las fotos y los audios esperan a la Wi-Fi. */
    static boolean conWifi(Context c) {
        android.net.ConnectivityManager m = (android.net.ConnectivityManager) c.getSystemService(Context.CONNECTIVITY_SERVICE);
        return m == null || !m.isActiveNetworkMetered();
    }

    boolean ocupada() { return enMarcha || aMano; }

    // ---------------- En Ajustes ----------------

    String detalle() {
        if (!Nube.conectada(a)) return "En el móvil y en el ordenador, con tu cuenta de Google";
        String q = Nube.cuenta(a).optString("correo");
        return (q.isEmpty() ? "" : q + ", ") + Nube.estado(a);
    }

    void abre() {
        if (!Nube.conectada(a)) { entra(); return; }
        Hoja h = new Hoja(a, "Sincronizar");
        String q = Nube.cuenta(a).optString("correo");
        texto(h, (q.isEmpty() ? "Cuenta conectada" : "Conectado con " + q) + ". " + mayuscula(Nube.estado(a)) + (Nube.estado(a).endsWith(".") ? "" : ".")
                + "\n\nMemo se sincroniza solo al abrirlo, al terminar de estudiar y al salir. Para que coincidan, entra con la misma cuenta en el otro aparato.", 0);
        h.opcion("Sincronizar ahora", null, new Runnable() { @Override public void run() { sincroniza(); } });
        h.opcion("Volver a entrar con Google", null, new Runnable() { @Override public void run() { entra(); } });
        h.opcion("Dejar de sincronizar aquí", "tus tarjetas se quedan en este aparato y en la nube", new Runnable() { @Override public void run() { Nube.sal(a); a.pinta(); } });
        h.muestra();
    }

    private static String mayuscula(String s) { return s.isEmpty() ? s : Character.toUpperCase(s.charAt(0)) + s.substring(1); }

    // ---------------- Entrar ----------------

    void entra() {
        final Hoja h = new Hoja(a, "Entrar con Google");
        texto(h, "Tus tarjetas, tu progreso, las fotos y los audios se guardan en tu Google Drive, en la carpeta «" + Nube.CARPETA + "». Memo no puede ver el resto de tus archivos.\n\nAbre la página de Google, entra con tu cuenta y escribe este código:", 0);
        final TextView cod = UI.texto(a, "Pidiendo el código…", 15, UI.GRIS);
        cod.setGravity(Gravity.CENTER);
        cod.setTextIsSelectable(true);
        ancho(h, cod, 18);
        final TextView b = UI.boton(a, "Copiar el código y abrir Google", true);
        b.setEnabled(false);
        ancho(h, b, 18);
        final TextView nota = UI.texto(a, "", 13.5f, UI.GRIS);
        ancho(h, nota, 12);
        h.muestra();
        new Thread(new Runnable() { @Override public void run() {
            String mal = null;
            try {
                final Nube.Entrada e = Nube.empiezaEntrada();
                ui(new Runnable() { @Override public void run() {
                    cod.setText(e.codigo);
                    cod.setTextSize(24);
                    cod.setTextColor(UI.TINTA);
                    cod.setTypeface(Typeface.MONOSPACE);
                    b.setEnabled(true);
                    nota.setText("O escribe " + e.web.replaceFirst("^https?://(www\\.)?", "") + " en cualquier navegador. Esto se cierra solo cuando termines.");
                    b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                        ((ClipboardManager) a.getSystemService(Context.CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("Código", e.codigo));
                        try { a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(e.web))); }
                        catch (Exception x) { android.widget.Toast.makeText(a, "Ábrela tú en el navegador: " + e.web, android.widget.Toast.LENGTH_LONG).show(); }
                    } });
                } });
                while (true) {
                    Thread.sleep(e.cada * 1000L);
                    if (!UI.viva(a) || !h.d.isShowing()) return;   // la ha cerrado
                    try { if (Nube.mira(a.getApplicationContext(), e)) break; }
                    catch (java.io.IOException x) { if (System.currentTimeMillis() > e.hasta) throw x; }   // sin red mientras está en el navegador: se sigue probando
                }
            } catch (Nube.Fallo f) { mal = f.getMessage(); }
            catch (java.io.IOException f) { android.util.Log.e("Memo", "entrar", f); mal = "No se ha podido hablar con Google. Revisa la conexión y prueba otra vez."; }
            catch (Throwable f) { android.util.Log.e("Memo", "entrar", f); mal = "No se ha podido entrar. Prueba otra vez."; }
            final String fin = mal;
            ui(new Runnable() { @Override public void run() {
                h.cierra();
                if (fin != null) { aviso("No se ha podido entrar", fin, true); return; }
                a.pinta();
                sincroniza();
            } });
        } }, "memo-entra").start();
    }

    // ---------------- A mano ----------------

    void sincroniza() {
        if (marcha != null) return;
        if (!Nube.conectada(a)) { entra(); return; }
        if (aMano) { dilo("Ya se está guardando en la nube. Puedes seguir usando Memo."); return; }
        aMano = true;
        marcha = new Hoja(a, "Sincronizando");
        estado = UI.texto(a, "Empezando…", 14.5f, UI.GRIS);
        marcha.anade(estado);
        ProgressBar pb = new ProgressBar(a, null, android.R.attr.progressBarStyleHorizontal);
        pb.setIndeterminate(true);
        pb.setIndeterminateTintList(ColorStateList.valueOf(UI.VERDE));
        ancho(marcha, pb, 12);
        nota = texto(marcha, NOTA, 8);
        avanza = System.currentTimeMillis();
        a.hueco.postDelayed(vigila, 1000);
        marcha.d.setCancelable(false);
        marcha.muestra();
        a.getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        final Context c = a.getApplicationContext();
        final boolean wifi = conWifi(c);
        new Thread(new Runnable() { @Override public void run() {
            Nube.Resultado r = null;
            Nube.Fallo x = null;
            boolean lg = false;
            try {
                r = Nube.sincroniza(c, wifi, new Nube.Pregunta() { @Override public boolean borrar(int n) throws Exception { if (marcha == null && !libre()) throw new Nube.Luego(); return pregunta(n); } },
                        new Nube.Permiso() { @Override public boolean ahora() { return marcha != null || libre(); } },
                        new Nube.Avance() { @Override public void paso(final String que) { ui(new Runnable() { @Override public void run() { avanza = System.currentTimeMillis(); if (estado != null && !que.contentEquals(estado.getText())) estado.setText(que); if (Nube.soloSube) suelta(); } }); } });
            } catch (Nube.Fallo f) { x = f; }
            catch (Nube.Luego f) { lg = true; x = new Nube.Fallo("Algo ha cambiado mientras se sincronizaba (por ejemplo, se estaban bajando fotos). Prueba otra vez en un momento."); }
            catch (Throwable f) { android.util.Log.e("Memo", "nube", f); x = new Nube.Fallo("No se ha podido sincronizar."); }
            final boolean luego = lg;
            final Nube.Resultado fr = r;
            final Nube.Fallo fx = x;
            a.runOnUiThread(new Runnable() { @Override public void run() {
                a.getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                boolean ventana = marcha != null;
                cierraMarcha();
                aMano = false;
                ultima = System.currentTimeMillis();
                if (!UI.viva(a)) return;
                if (delante) { if (ventana || fr != null && fr.cambio) recarga(); else a.pintaNavegacion(); }
                cita(luego && !ventana ? 30000 : CADA);
                if (!ventana && luego) return;   // se está estudiando: se termina sola al volver
                if (fx == null) { if (ventana) aviso("Sincronizado", fr.texto(), false); else dilo("Sincronizado: todo guardado en la nube"); }
                else if (!ventana && !libre()) dilo(fx.getMessage());   // sin tapar lo que se esté estudiando
                else if (fx.entrar) Hoja.confirma(a, "Hay que volver a entrar", fx.getMessage(), "Entrar con Google", false, new Runnable() { @Override public void run() { entra(); } });
                else aviso("No se ha podido sincronizar", fx.getMessage(), true);
            } });
        } }, "memo-nube").start();
    }

    private void cierraMarcha() {
        a.hueco.removeCallbacks(vigila);
        if (marcha != null) marcha.cierra();
        marcha = null;
        estado = nota = null;
    }

    /** Lo de los otros aparatos ya está aquí y solo queda subir lo de este: se quita la ventana y se sigue por detrás. */
    private void suelta() {
        if (marcha == null) return;
        cierraMarcha();
        recarga();   // vuelve a pintar también las pestañas, con «Sincronizando…»
        dilo("Guardando en la nube. Puedes seguir usando Memo.");
    }

    private void dilo(String s) { android.widget.Toast.makeText(a, s, android.widget.Toast.LENGTH_LONG).show(); }

    /** Se pregunta desde el hilo de la sincronización, que espera la respuesta. */
    private boolean pregunta(final int n) throws Exception {
        final Boolean[] r = {null};
        ui(new Runnable() { @Override public void run() {
            Hoja h = new Hoja(a, "¿Borrar también aquí?");
            texto(h, "En otro aparato has borrado " + n + " notas. Si no recuerdas haberlo hecho, recupéralas.", 0);
            h.opcion("Recuperarlas en todos", null, new Runnable() { @Override public void run() { responde(r, false); } });
            h.opcion("Borrarlas también aquí", null, new Runnable() { @Override public void run() { responde(r, true); } });
            h.d.setCancelable(false);
            h.muestra();
        } });
        synchronized (r) {
            while (r[0] == null) { r.wait(1000); if (!UI.viva(a)) throw new Nube.Luego(); }
            return r[0];
        }
    }

    private static void responde(Boolean[] r, boolean v) { synchronized (r) { r[0] = v; r.notifyAll(); } }

    // ---------------- Común ----------------

    private void ui(final Runnable r) { a.runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(a)) r.run(); } }); }

    private void recarga() {
        a.col.desentierra();
        a.col.cuenta();
        a.cambiaTamano();   // vuelve a pintar sin perder el sitio de la lista
    }

    private void aviso(String titulo, String que, boolean mal) {
        Hoja h = new Hoja(a, titulo);
        h.anade(UI.texto(a, que, 14.5f, mal ? UI.ROJO : UI.TINTA));
        h.muestra();
    }

    private TextView texto(Hoja h, String s, int arriba) { TextView t = UI.texto(a, s, 14, UI.GRIS); h.anade(t); UI.margen(t, a, 0, arriba, 0, 0); return t; }

    private void ancho(Hoja h, View v, int arriba) {
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.topMargin = UI.dp(a, arriba);
        h.cuerpo.addView(v, lp);
    }
}
