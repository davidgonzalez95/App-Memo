package com.memo.tarjetas;

import android.content.Context;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;

/**
 * Pestaña Gramática: temas de A1 a C1 con teoría y ejercicios, en res/raw/gramatica.json
 * (lo genera herramientas/gramatica/gramatica.py). No confundir con {@link Gramatica}, que saca
 * artículo y plural de Wiktionary.
 */
public class Lecciones {
    /** Un bloque de teoría: párrafo (p), tabla (filas, la primera es la cabecera) o ejemplo (de, es). */
    public static class Bloque { public String p, k, de, es; public String[][] tabla; }
    public static class Ejercicio { public String frase, explicacion; public String[] opciones; public int correcta; }
    public static class Tema {
        public String id, nivel, cat, titulo, para, resumen;   // para: qué es, en palabras sencillas
        public List<Bloque> teoria = new ArrayList<>();
        public List<Ejercicio> ej = new ArrayList<>();
    }

    public static List<String> niveles = new ArrayList<>();
    public static List<String> categorias = new ArrayList<>();
    public static List<Tema> temas = new ArrayList<>();
    static boolean cargado;

    public static synchronized void carga(Context c) {
        if (cargado) return;
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("gramatica", "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream b = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) b.write(buf, 0, n);
            in.close();
            JSONObject j = new JSONObject(new String(b.toByteArray(), "UTF-8"));
            JSONArray nv = j.getJSONArray("niveles");
            for (int i = 0; i < nv.length(); i++) niveles.add(nv.getString(i));
            JSONArray cs = j.optJSONArray("categorias");
            if (cs != null) for (int i = 0; i < cs.length(); i++) categorias.add(cs.getString(i));
            JSONArray ts = j.getJSONArray("temas");
            for (int i = 0; i < ts.length(); i++) {
                JSONObject o = ts.getJSONObject(i);
                Tema t = new Tema();
                t.id = o.getString("id");
                t.nivel = o.getString("nivel");
                t.titulo = o.getString("titulo");
                t.cat = o.optString("cat", "");
                t.resumen = o.optString("resumen", "");
                t.para = o.optString("para", "");
                JSONArray te = o.getJSONArray("teoria");
                for (int k = 0; k < te.length(); k++) {
                    JSONObject x = te.getJSONObject(k);
                    Bloque bl = new Bloque();
                    if (x.has("p")) bl.p = x.getString("p");
                    else if (x.has("k")) bl.k = x.getString("k");
                    else if (x.has("e")) { bl.de = x.getJSONArray("e").getString(0); bl.es = x.getJSONArray("e").getString(1); }
                    else if (x.has("t")) {
                        JSONArray filas = x.getJSONArray("t");
                        bl.tabla = new String[filas.length()][];
                        for (int f = 0; f < filas.length(); f++) {
                            JSONArray cel = filas.getJSONArray(f);
                            bl.tabla[f] = new String[cel.length()];
                            for (int q = 0; q < cel.length(); q++) bl.tabla[f][q] = cel.getString(q);
                        }
                    } else continue;
                    t.teoria.add(bl);
                }
                JSONArray ej = o.getJSONArray("ej");
                for (int k = 0; k < ej.length(); k++) {
                    JSONObject x = ej.getJSONObject(k);
                    Ejercicio e = new Ejercicio();
                    e.frase = x.getString("f");
                    e.explicacion = x.optString("x", "");
                    JSONArray op = x.getJSONArray("o");
                    e.opciones = new String[op.length()];
                    for (int q = 0; q < op.length(); q++) e.opciones[q] = op.getString(q);
                    e.correcta = x.getInt("c");
                    t.ej.add(e);
                }
                temas.add(t);
            }
            cargado = true;
        } catch (Exception e) {
            android.util.Log.e("Memo", "gramatica.json", e);
        }
    }

    public static List<Tema> de(String nivel) {
        List<Tema> r = new ArrayList<>();
        for (Tema t : temas) if (t.nivel.equals(nivel)) r.add(t);
        return r;
    }

    public static Tema tema(String id) {
        for (Tema t : temas) if (t.id.equals(id)) return t;
        return null;
    }

    /** Mejor porcentaje en los ejercicios del tema, o -1 si nunca se han terminado. */
    public static int nota(Ajustes aj, String id) { return aj.entero("gramNota_" + id, -1); }
    public static boolean leido(Ajustes aj, String id) { return aj.si("gramLeido_" + id, false); }

    public static void guardaNota(Ajustes aj, String id, int pct, int bien, int total) {
        if (pct > nota(aj, id)) aj.pon("gramNota_" + id, pct);
        aj.pon("gramVeces_" + id, aj.entero("gramVeces_" + id, 0) + 1);
        // Historial para Progreso › Gramática: "díaEpoch|id|bien|total" por línea (los últimos 2000).
        String h = aj.texto("gramHist", "");
        String linea = (System.currentTimeMillis() / 86400000L) + "|" + id + "|" + bien + "|" + total;
        h = h.isEmpty() ? linea : h + "\n" + linea;
        String[] ls = h.split("\n");
        if (ls.length > 2000) h = android.text.TextUtils.join("\n", java.util.Arrays.copyOfRange(ls, ls.length - 2000, ls.length));
        aj.pon("gramHist", h);
    }

    /** Historial: {día, bien, total} y el id en la posición paralela. */
    public static List<String[]> historial(Ajustes aj) {
        List<String[]> r = new ArrayList<>();
        for (String x : aj.texto("gramHist", "").split("\n")) { String[] p = x.split("\\|"); if (p.length == 4) r.add(p); }
        return r;
    }

    /** Línea de historial sin tocar la mejor nota (práctica mezclada de varios temas). */
    public static void anotaHist(Ajustes aj, String id, int bien, int total) {
        String h = aj.texto("gramHist", "");
        String linea = (System.currentTimeMillis() / 86400000L) + "|" + id + "|" + bien + "|" + total;
        h = h.isEmpty() ? linea : h + "\n" + linea;
        String[] ls = h.split("\n");
        if (ls.length > 2000) h = android.text.TextUtils.join("\n", java.util.Arrays.copyOfRange(ls, ls.length - 2000, ls.length));
        aj.pon("gramHist", h);
    }

    /** ¿Entra el tema en el filtro? nivel "Todos" o A1…; cat null = todas. */
    public static boolean entra(Tema t, String nivel, String cat) {
        return (nivel == null || nivel.equals("Todos") || nivel.equals(t.nivel)) && (cat == null || cat.equals(t.cat));
    }

    // ------------------------------------------------------------------ repaso espaciado (tarjetas de gramática)

    /**
     * Cada ejercicio es una tarjeta de gramática con su propia caja (0–6). Acertar la sube y la aleja
     * (1, 3, 7, 16, 35, 80 días); «Otra vez» la devuelve a la caja 0 y sale otra vez hoy.
     * Se guarda en el ajuste gramSRS: "tema#ejercicio|caja|díaQueToca" por línea.
     */
    public static final int[] DIAS = {0, 1, 3, 7, 16, 35, 80};
    public static final int NUEVAS = 15;   // nuevas por sesión

    public static int hoy() {
        long t = System.currentTimeMillis();
        return (int) ((t + java.util.TimeZone.getDefault().getOffset(t)) / 86400000L);
    }

    public static java.util.Map<String, int[]> srs(Ajustes aj) {
        java.util.Map<String, int[]> m = new java.util.HashMap<>();
        for (String l : aj.texto("gramSRS", "").split("\n")) {
            String[] x = l.split("\\|");
            if (x.length == 3) try { m.put(x[0], new int[]{Integer.parseInt(x[1]), Integer.parseInt(x[2])}); } catch (NumberFormatException e) { }
        }
        return m;
    }

    public static void guardaSrs(Ajustes aj, java.util.Map<String, int[]> m) {
        StringBuilder b = new StringBuilder();
        for (java.util.Map.Entry<String, int[]> e : m.entrySet())
            b.append(e.getKey()).append('|').append(e.getValue()[0]).append('|').append(e.getValue()[1]).append('\n');
        aj.pon("gramSRS", b.toString());
    }

    /** {temaIdx, ejIdx} de las tarjetas que tocan hoy y de las nuevas (todas), en orden de la lista. */
    public static List<int[]>[] repaso(Ajustes aj, String nivel, String cat) {
        java.util.Map<String, int[]> m = srs(aj);
        int h = hoy();
        List<int[]> toca = new ArrayList<>(), nuevas = new ArrayList<>();
        for (int ti = 0; ti < temas.size(); ti++) {
            Tema t = temas.get(ti);
            if (!entra(t, nivel, cat)) continue;
            for (int i = 0; i < t.ej.size(); i++) {
                int[] st = m.get(t.id + "#" + i);
                if (st == null) nuevas.add(new int[]{ti, i});
                else if (st[1] <= h) toca.add(new int[]{ti, i});
            }
        }
        @SuppressWarnings("unchecked") List<int[]>[] r = new List[]{toca, nuevas};
        return r;
    }

    /** Días hasta la próxima vez según la respuesta: 0 otra vez, 1 bien, 2 fácil. */
    public static int caja(int[] st, int respuesta) {
        int c = st == null ? 0 : st[0];
        return respuesta == 0 ? 0 : Math.min(DIAS.length - 1, c + respuesta);
    }

    public static String dias(int d) { return d <= 0 ? "hoy" : d == 1 ? "1 día" : d < 45 ? d + " días" : Math.round(d / 30f) + " meses"; }

    public static Tema temaPorId(String id) { return tema(id); }
}
