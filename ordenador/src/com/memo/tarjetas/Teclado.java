package com.memo.tarjetas;

import android.app.Activity;
import android.net.Uri;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;
import android.widget.Toast;

import java.awt.event.KeyEvent;
import java.util.ArrayList;
import java.util.List;

/** Atajos de teclado y otros gestos propios del ordenador. */
public final class Teclado {
    /** Devuelve true si la tecla ha hecho algo. Solo llegan aquí si no se está escribiendo ni hay una hoja abierta. */
    public static boolean tecla(Activity a, KeyEvent e) {
        int k = e.getKeyCode();
        boolean ctrl = e.isControlDown() && !e.isAltDown();
        if (a instanceof StudyActivity) {
            StudyActivity s = (StudyActivity) a;
            if (ctrl && k == KeyEvent.VK_Z) { s.deshacer(); return true; }
            if (ctrl) return false;
            if (k == KeyEvent.VK_BACK_SPACE) { s.deshacer(); return true; }
            if (s.carta == null) {
                if (k == KeyEvent.VK_ENTER || k == KeyEvent.VK_SPACE) { if (s.abajo.getChildCount() > 0) s.abajo.getChildAt(0).performClick(); return true; }
                return false;
            }
            int n = k >= KeyEvent.VK_1 && k <= KeyEvent.VK_4 ? k - KeyEvent.VK_0 : k >= KeyEvent.VK_NUMPAD1 && k <= KeyEvent.VK_NUMPAD4 ? k - KeyEvent.VK_NUMPAD0 : 0;
            if (k == KeyEvent.VK_SPACE || k == KeyEvent.VK_ENTER) {
                if (!s.respuesta || s.vistaNid != 0) { s.respuesta = !s.respuesta; s.pinta(); } else s.responde(3);
                return true;
            }
            if (n > 0 && s.respuesta && s.vistaNid == 0) { s.responde(n); return true; }
            if (k == KeyEvent.VK_R) { if (s.leido != null) s.leer(s.leido); return true; }
            if (k == KeyEvent.VK_E && s.vistaNid == 0) { s.editaNota(); return true; }
            return false;
        }
        Lector le = Lector.abierto(a);
        if (le != null && ctrl) {
            if (k == KeyEvent.VK_PLUS || k == KeyEvent.VK_ADD || k == KeyEvent.VK_EQUALS) { le.acerca(1); return true; }
            if (k == KeyEvent.VK_MINUS || k == KeyEvent.VK_SUBTRACT) { le.acerca(-1); return true; }
            if (k == KeyEvent.VK_0 || k == KeyEvent.VK_NUMPAD0) { le.pon(Lector.NORMAL); return true; }
        }
        if (le != null && !ctrl) {   // la teoría en hojas: se pasan con las flechas, AvPág y RePág
            if (k == KeyEvent.VK_RIGHT || k == KeyEvent.VK_PAGE_DOWN) { le.hojas.pasa(1); return true; }
            if (k == KeyEvent.VK_LEFT || k == KeyEvent.VK_PAGE_UP) { le.hojas.pasa(-1); return true; }
            if (k == KeyEvent.VK_DOWN || k == KeyEvent.VK_UP) { le.hojas.rueda(UI.dp(a, k == KeyEvent.VK_DOWN ? 80 : -80), 0); return true; }
            if (k == KeyEvent.VK_HOME) { le.sv.ve(0); return true; }
            if (k == KeyEvent.VK_END) { le.sv.ve(9999999); return true; }
        }
        if (a instanceof MainActivity) {
            MainActivity m = (MainActivity) a;
            if (m.enEntrada || m.col.vacia()) return false;
            if (ctrl && k >= KeyEvent.VK_1 && k <= KeyEvent.VK_4) { m.vaA(k - KeyEvent.VK_1); return true; }
            if (ctrl && k == KeyEvent.VK_COMMA) { m.ajSec = -1; m.vaA(MainActivity.AJUSTES); return true; }
            if (ctrl && k == KeyEvent.VK_F) { m.mazoBusca = null; m.busqueda = ""; m.vaA(MainActivity.TARJETAS); return true; }
            return false;
        }
        if (a instanceof ExamenActivity) {   // las flechas pasan de Teil
            ExamenActivity x = (ExamenActivity) a;
            if (!x.ancha || x.m == null || x.pieEx.getVisibility() != View.VISIBLE) return false;
            if (k == KeyEvent.VK_RIGHT && x.visto + 1 < x.m.teile.size()) { x.veTeil(x.visto + 1, -1); return true; }
            if (k == KeyEvent.VK_LEFT && x.visto > 0) { x.veTeil(x.visto - 1, -1); return true; }
            return false;
        }
        if (a instanceof TemarioActivity || a instanceof GramaticaActivity) {
            boolean tem = a instanceof TemarioActivity;
            if (ctrl && k == KeyEvent.VK_Z || k == KeyEvent.VK_BACK_SPACE) {   // volver a la tarjeta anterior
                if (tem && "tarjetas".equals(((TemarioActivity) a).modo)) { ((TemarioActivity) a).deshacer(); return true; }
                if (!tem && ((GramaticaActivity) a).repaso) { ((GramaticaActivity) a).deshacer(); return true; }
                return false;
            }
            List<View> pie = botones(tem ? ((TemarioActivity) a).pie : ((GramaticaActivity) a).pie);
            int n = k >= KeyEvent.VK_1 && k <= KeyEvent.VK_9 ? k - KeyEvent.VK_0 : k >= KeyEvent.VK_NUMPAD1 && k <= KeyEvent.VK_NUMPAD9 ? k - KeyEvent.VK_NUMPAD0 : 0;
            if (tem && "examen".equals(((TemarioActivity) a).modo) && !((TemarioActivity) a).entregado) {   // simulacro: 1-4 marca la opción, flechas o Intro pasan de pregunta
                TemarioActivity t = (TemarioActivity) a;
                boolean sigue = k == KeyEvent.VK_ENTER || k == KeyEvent.VK_RIGHT;
                if (t.lista || !t.ancha) { if (t.lista) return false; }
                else if (n > 0 && n <= t.qs.get(t.pq).o.length && !(t.prueba && t.resp[t.pq] >= 0)) { t.resp[t.pq] = n - 1; t.preguntaAncha(); return true; }
                else if (sigue || k == KeyEvent.VK_LEFT && t.pq > 0) { if (sigue) { if (t.pq + 1 < t.qs.size()) t.pq++; else t.lista = true; } else t.pq--; t.preguntaAncha(); t.arriba(); return true; }
                else return false;
            }
            if (k == KeyEvent.VK_ENTER || k == KeyEvent.VK_SPACE) {
                if (pie.isEmpty()) return false;
                // Con los cuatro botones de repaso, «Bien»; si no, el principal, que es el último («Siguiente», «Mostrar respuesta»…).
                // Al terminar un mazo de teoría el principal va arriba, como en el vocabulario.
                View b = pie.size() == 4 ? pie.get(2) : tem && "tarjetas".equals(((TemarioActivity) a).modo) ? pie.get(0) : pie.get(pie.size() - 1);
                if (b instanceof TextView && ((TextView) b).getText().toString().startsWith("Entregar")) return true; // entregar, solo con el ratón
                b.performClick();
                return true;
            }
            if (n > 0) {
                List<View> l = pie.size() == 4 ? pie : new ArrayList<View>();
                if (l.isEmpty()) for (View v : botones(tem ? ((TemarioActivity) a).contenido : ((GramaticaActivity) a).contenido)) if (v.getBackground() != null) l.add(v);
                if (n <= l.size()) { l.get(n - 1).performClick(); return true; }
            }
        }
        return false;
    }

    /** Ctrl + rueda: zoom si hay un documento abierto. */
    public static boolean zoom(Activity a, float d) {
        Lector l = Lector.abierto(a);
        if (l != null) l.rueda(d);
        return l != null;
    }

    /** Lo que se puede pulsar dentro de un grupo, en orden. */
    static List<View> botones(ViewGroup g) {
        List<View> l = new ArrayList<>();
        if (g == null || g.getVisibility() != View.VISIBLE) return l;
        for (int i = 0; i < g.getChildCount(); i++) {
            View v = g.getChildAt(i);
            if (v.getVisibility() != View.VISIBLE) continue;
            if (v.interesa()) l.add(v);
            else if (v instanceof ViewGroup) l.addAll(botones((ViewGroup) v));
        }
        return l;
    }

    /** ¿Esc tiene a dónde volver? En la pantalla de inicio no cierra el programa. */
    public static boolean puedeVolver(Activity a) { return a instanceof MainActivity && ((MainActivity) a).pantalla != 0; }

    /** La ventana ha cambiado de tamaño: se rehace lo que depende de sus medidas. */
    public static void cambiaTamano(Activity a) {
        if (a instanceof StudyActivity) {
            StudyActivity s = (StudyActivity) a;
            if (s.carta != null) { s.altoCid = -1; s.fotoCid = 0; s.fotoYCid = 0; s.callada = true; s.pinta(); s.callada = false; }
        } else if (a instanceof MainActivity && !((MainActivity) a).enEntrada) ((MainActivity) a).cambiaTamano();
        else if (a instanceof TemarioActivity && "examen".equals(((TemarioActivity) a).modo) && ((TemarioActivity) a).ancha && !((TemarioActivity) a).entregado) ((TemarioActivity) a).preguntaAncha();   // la tira de preguntas, en una fila o en dos
    }

    /** Un archivo soltado en la ventana o abierto con Memo. */
    public static void archivo(Activity a, Uri u) {
        if (!(a instanceof MainActivity)) { Toast.makeText(a, "Vuelve al inicio para importar.", Toast.LENGTH_SHORT).show(); return; }
        MainActivity m = (MainActivity) a;
        String n = u.getLastPathSegment().toLowerCase(java.util.Locale.ROOT);
        if (Hoeren.esPaquete(n)) m.importaHoeren(u);
        else if (n.endsWith(".apkg") || n.endsWith(".colpkg")) m.preguntaImportar(u);
        else Toast.makeText(a, "Memo abre archivos .apkg y .colpkg.", Toast.LENGTH_SHORT).show();
    }

    /** Los audios grabados de los Hören que vengan junto al programa (hoeren/*.zip): se guardan con los datos al abrir y el paquete se borra. */
    public static void audios(final Activity a, final java.io.File programa) {
        new Thread(() -> {
            java.io.File[] fs = new java.io.File(programa, "hoeren").listFiles((d, n) -> n.endsWith(".zip"));
            if (fs == null || fs.length == 0) return;
            java.util.Arrays.sort(fs); escritorio.Entrada.espera();
            for (java.io.File f : fs) try { if (Hoeren.importa(a, Uri.fromFile(f), null) > 0) f.delete(); } catch (Throwable e) { android.util.Log.e("Memo", "audios " + f.getName(), e); }
            new java.io.File(programa, "hoeren").delete();   // solo si ha quedado vacía
            a.runOnUiThread(() -> { if (!UI.viva(a)) return; Toast.makeText(a, "Listas las voces grabadas de los Hören", Toast.LENGTH_LONG).show(); if (a instanceof MainActivity && !((MainActivity) a).enEntrada && ((MainActivity) a).pantalla == 2) ((MainActivity) a).pinta(); });
        }, "audios").start();
    }

    /** La ventana vuelve a estar delante: puede haber algo nuevo del móvil. */
    public static void despierta(Activity a) { if (a instanceof MainActivity) ((MainActivity) a).nube.vuelve(); }

    /** Con la ventana ya cerrada: manda a la nube lo que falte, sin esperar más de un minuto. */
    public static void despide() {
        final android.content.Context c = android.content.Context.app();
        if (!Nube.disponible() || !Nube.conectada(c)) return;
        Thread t = new Thread(() -> {
            try { Nube.sincroniza(c, true, null, null, que -> { }); } catch (Throwable e) { /* al abrir Memo se vuelve a intentar */ }
        }, "memo-nube");
        t.setDaemon(true);
        t.start();
        try { t.join(60000); } catch (InterruptedException e) { /* se sale */ }
    }

    /** Al salir: cierra la base de datos. */
    public static void cierra() { Col c = Col.get(android.content.Context.app()); if (!c.vacia()) c.cierra(); }
}
