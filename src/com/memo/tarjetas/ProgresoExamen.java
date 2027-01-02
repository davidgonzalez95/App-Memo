package com.memo.tarjetas;

import android.app.Activity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;

import java.util.ArrayList;
import java.util.Calendar;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Progreso › Exámenes: las mismas tarjetas de gráficas que Progreso › Tarjetas (estilo AnkiDroid),
 * para los modelos de Goethe/telc (historial «exHist») y los simulacros de Databricks («dbHist», desde la 4.24).
 * Secciones: Calendario, Notas (cada intento, verde aprobado y rojo suspenso), Por módulo o por sección,
 * Modelos hechos y Últimos intentos. Nada inventado: todo sale de los intentos guardados.
 */
public class ProgresoExamen {

    /** Un intento: cuándo (s), qué (nombre corto), dónde (módulo o "" en Databricks), nota y si aprobó. */
    static class Intento { long s; String nombre, grupo; int pct; boolean ok, prueba; int[][] secciones; }

    static int anio = Calendar.getInstance().get(Calendar.YEAR);

    // ---------------- Goethe y telc ----------------

    public static void aleman(final Activity a, Col col, LinearLayout c, Examen.Tipo tipo, String nivel) {
        Examen.Nivel nv = tipo == null ? null : tipo.niveles.get(nivel);
        if (nv == null || Examen.de(tipo.id, nivel, null).isEmpty()) {
            c.addView(UI.texto(a, "Todavía no hay modelos de examen para este nivel.", 14, UI.GRIS));
            return;
        }
        List<Intento> l = new ArrayList<>();
        for (String[] h : Examen.historial(col.aj)) {
            Examen.Modelo m = Examen.modelo(h[1]);
            if (m == null || !m.examen.equals(tipo.id) || !m.nivel.equals(nivel)) continue;
            Examen.Modulo mo = Examen.modulo(m.examen, m.nivel, m.modulo);
            Intento i = new Intento();
            i.s = Long.parseLong(h[0]);
            i.grupo = mo == null ? m.modulo : mo.nombre;
            i.nombre = i.grupo + " · " + m.titulo + (m.practica ? " (práctica)" : "");
            i.pct = Integer.parseInt(h[2]);
            i.ok = i.pct >= tipo.aprobado;
            i.prueba = m.practica;
            l.add(i);
        }
        Estadisticas e = new Estadisticas(a, col, c, null, null);
        calendario(a, e, l, new Runnable() { @Override public void run() { } });
        notas(a, e, l, tipo.aprobado);
        // Por módulo: la media de cada módulo en barras y sus cifras debajo.
        LinearLayout s = e.seccion("Por módulo", "Nota media de los modelos completos de cada módulo (sin las prácticas de un Teil).");
        int n = nv.modulos.size();
        float[][] d = new float[n][1];
        String[] et = new String[n];
        int[] cols = new int[n];
        List<String[]> filas = new ArrayList<>();
        for (int k = 0; k < n; k++) {
            Examen.Modulo mo = nv.modulos.get(k);
            int vec = 0, suma = 0, mejor = -1;
            for (Intento i : l) if (!i.prueba && i.grupo.equals(mo.nombre)) { vec++; suma += i.pct; mejor = Math.max(mejor, i.pct); }
            int media = vec == 0 ? 0 : Math.round(suma / (float) vec);
            d[k][0] = media;
            et[k] = mo.nombre;
            cols[k] = vec == 0 ? UI.G_NUEVA : media >= tipo.aprobado ? UI.G_MADURA : UI.ROJO;
            filas.add(new String[]{mo.nombre, vec == 0 ? "sin intentos" : vec + (vec == 1 ? " intento" : " intentos") + " · mejor " + mejor + " % · media " + media + " %"});
        }
        Graficos.Barras b = new Graficos.Barras(a);
        b.degradado = false;
        b.pon(d, cols, et, false);
        e.pon(s, b, 12);
        for (String[] f : filas) e.dato(s, f[0], f[1]);
        // Modelos hechos de este nivel.
        LinearLayout m = e.seccion("Modelos hechos", null);
        for (Examen.Modulo mo : nv.modulos) {
            List<Examen.Modelo> ms = Examen.de(tipo.id, nivel, mo.id);
            int hechos = 0, aprob = 0, total = 0;
            for (Examen.Modelo x : ms) {
                if (x.practica) continue;
                total++;
                int nota = Examen.nota(col.aj, x.id);
                if (nota >= 0) hechos++;
                if (nota >= tipo.aprobado) aprob++;
            }
            e.dato(m, mo.nombre, hechos + " de " + total + " · " + aprob + " aprobados");
        }
        ultimos(a, e, l);
    }

    // ---------------- Databricks ----------------

    public static void databricks(final Activity a, Col col, LinearLayout c) {
        org.json.JSONArray ex = Temario.examenes(a);
        Map<String, Integer> num = new HashMap<>();
        for (int k = 0; k < ex.length(); k++) num.put(ex.optJSONObject(k).optString("id"), k + 1);
        List<Intento> l = new ArrayList<>();
        for (String h : col.aj.texto("dbHist", "").split("\n")) {
            String[] x = h.split("\\|");
            if (x.length < 5) continue;
            Intento i = new Intento();
            i.s = Long.parseLong(x[0]);
            Integer nn = num.get(x[1]);
            i.prueba = x[3].equals("1");
            i.nombre = i.prueba ? "Preguntas de práctica" : "Examen " + (nn == null ? x[1] : String.valueOf(nn));
            i.grupo = "";
            i.pct = Integer.parseInt(x[2]);
            i.ok = i.pct >= Temario.APROBADO_DB;
            String[] ss = x[4].split(",");
            i.secciones = new int[ss.length][2];
            for (int k = 0; k < ss.length; k++) {
                String[] bt = ss[k].split("/");
                i.secciones[k][0] = Integer.parseInt(bt[0]);
                i.secciones[k][1] = Integer.parseInt(bt[1]);
            }
            l.add(i);
        }
        Estadisticas e = new Estadisticas(a, col, c, null, null);
        calendario(a, e, l, null);
        notas(a, e, l, Temario.APROBADO_DB);
        // Por sección del examen: acierto sumando todos los simulacros.
        LinearLayout s = e.seccion("Por sección", "Acierto en cada sección del examen, sumando los exámenes y las preguntas de práctica.");
        int n = Temario.SECCIONES.length;
        float[][] d = new float[n][1];
        String[] et = new String[n];
        int[] cols = new int[n];
        List<String[]> filas = new ArrayList<>();
        for (int k = 0; k < n; k++) {
            int bien = 0, tot = 0;
            for (Intento i : l) if (i.secciones != null && k < i.secciones.length) { bien += i.secciones[k][0]; tot += i.secciones[k][1]; }
            int p = tot == 0 ? 0 : Math.round(100f * bien / tot);
            d[k][0] = p;
            et[k] = String.valueOf(k + 1);
            cols[k] = tot == 0 ? UI.G_NUEVA : p >= Temario.APROBADO_DB ? UI.G_MADURA : UI.ROJO;
            filas.add(new String[]{(k + 1) + " · " + Temario.SECCIONES[k], tot == 0 ? "sin preguntas" : p + " % (" + bien + " de " + tot + ")"});
        }
        Graficos.Barras b = new Graficos.Barras(a);
        b.degradado = false;
        b.pon(d, cols, et, false);
        e.pon(s, b, 12);
        for (String[] f : filas) e.dato(s, f[0], f[1]);
        LinearLayout m = e.seccion("Exámenes hechos", null);
        int hechos = 0, aprob = 0;
        for (int k = 0; k < ex.length(); k++) {
            int nota = col.aj.entero("dbExNota_" + ex.optJSONObject(k).optString("id"), -1);
            if (nota >= 0) hechos++;
            if (nota >= Temario.APROBADO_DB) aprob++;
        }
        e.dato(m, "Hechos", hechos + " de " + ex.length());
        e.dato(m, "Con " + Temario.APROBADO_DB + " % o más", String.valueOf(aprob));
        ultimos(a, e, l);
    }

    // ---------------- piezas comunes ----------------

    /** Días en los que hiciste algún intento, en el calendario del año como el de Tarjetas. */
    static void calendario(final Activity a, final Estadisticas e, final List<Intento> l, Runnable nada) {
        LinearLayout s = e.seccion("Calendario", null);
        Map<Integer, Integer> m = new HashMap<>();
        final Map<Integer, List<Intento>> porDia = new HashMap<>();
        Calendar k = Calendar.getInstance();
        for (Intento i : l) {
            k.setTimeInMillis(i.s * 1000);
            if (k.get(Calendar.YEAR) != anio) continue;
            int clave = k.get(Calendar.YEAR) * 10000 + (k.get(Calendar.MONTH) + 1) * 100 + k.get(Calendar.DAY_OF_MONTH);
            Integer v = m.get(clave);
            m.put(clave, v == null ? 1 : v + 1);
            if (!porDia.containsKey(clave)) porDia.put(clave, new ArrayList<Intento>());
            porDia.get(clave).add(i);
        }
        TextView t = UI.texto(a, String.valueOf(anio), 14, UI.TINTA);
        t.setGravity(android.view.Gravity.CENTER);
        e.pon(s, t, 14);
        Graficos.Calendario cal = new Graficos.Calendario(a);
        cal.pon(anio, m);
        e.pon(s, cal, 12);
        final LinearLayout det = UI.columna(a);
        det.setBackground(UI.redondo(UI.azul ? 0xFF3A6BB6 : UI.oscuro ? 0xFF232325 : 0xFFF3F3F3, 8, a));
        det.setPadding(UI.dp(a, 12), UI.dp(a, 10), UI.dp(a, 12), UI.dp(a, 12));
        det.setVisibility(View.GONE);
        cal.oyente = new Graficos.Calendario.OyenteDia() {
            @Override public void toca(int clave) {
                det.setVisibility(View.VISIBLE);
                det.removeAllViews();
                List<Intento> d = porDia.get(clave);
                det.addView(UI.texto(a, (clave % 100) + "/" + (clave / 100 % 100) + "/" + (clave / 10000), 13, UI.GRIS));
                if (d == null) { e.dato(det, "Intentos", "ese día no hiciste ninguno"); return; }
                for (Intento i : d) e.dato(det, i.nombre, i.pct + " %");
            }
        };
        e.pon(s, det, 10);
    }

    /** Cada intento en orden (los 30 últimos): altura = nota, verde si aprobó y rojo si no. */
    static void notas(Activity a, Estadisticas e, List<Intento> l, int aprobado) {
        LinearLayout s = e.seccion("Notas", "Tus últimos intentos, del más antiguo al más reciente. " + (aprobado == Temario.APROBADO_DB ? "Meta: " : "Se aprueba con ") + aprobado + " %.");
        int n = Math.min(30, l.size());
        float[][] d = new float[n][2];
        String[] et = new String[n];
        for (int k = 0; k < n; k++) {
            Intento i = l.get(n - 1 - k);   // el historial va del más reciente al más antiguo
            d[k][i.ok ? 0 : 1] = i.pct;
            if (k % 5 == 0 || k == n - 1) et[k] = String.valueOf(k + 1);
        }
        Graficos.Barras b = new Graficos.Barras(a);
        b.degradado = false;
        b.pon(d, new int[]{UI.G_MADURA, UI.ROJO}, et, false);
        e.pon(s, b, 12);
        int suma = 0, mejor = -1, ok = 0, sum5 = 0, n5 = 0;
        for (int k = 0; k < l.size(); k++) {
            Intento i = l.get(k);
            suma += i.pct; mejor = Math.max(mejor, i.pct);
            if (i.ok) ok++;
            if (k < 5) { sum5 += i.pct; n5++; }
        }
        e.dato(s, "Intentos", String.valueOf(l.size()));
        if (l.isEmpty()) return;
        e.dato(s, "Aprobados", ok + " de " + l.size() + " (" + Math.round(100f * ok / l.size()) + " %)");
        e.dato(s, "Media", Math.round(suma / (float) l.size()) + " %");
        e.dato(s, "Media de los 5 últimos", Math.round(sum5 / (float) n5) + " %");
        e.dato(s, "Mejor nota", mejor + " %");
    }

    static void ultimos(Activity a, Estadisticas e, List<Intento> l) {
        LinearLayout s = e.seccion("Últimos intentos", null);
        java.text.SimpleDateFormat df = new java.text.SimpleDateFormat("d MMM · HH:mm", new Locale("es", "ES"));
        if (l.isEmpty()) { e.pon(s, UI.texto(a, "Aún no has hecho ningún intento.", 14, UI.GRIS), 10); return; }
        for (int k = 0; k < l.size() && k < 15; k++) {
            Intento i = l.get(k);
            LinearLayout f = UI.fila(a);
            f.setPadding(0, UI.dp(a, 9), 0, UI.dp(a, 9));
            LinearLayout iz = UI.columna(a);
            iz.addView(UI.texto(a, i.nombre, 14.5f, UI.TINTA));
            iz.addView(UI.texto(a, df.format(new java.util.Date(i.s * 1000)).replace(".", ""), 12.5f, UI.GRIS));
            f.addView(iz, UI.lpPeso(1));
            f.addView(UI.texto(a, i.pct + " %", 15, i.ok ? UI.VERDE : UI.ROJO));
            if (k > 0) s.addView(UI.linea(a));
            s.addView(f);
        }
    }
}
