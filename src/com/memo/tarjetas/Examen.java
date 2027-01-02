package com.memo.tarjetas;

import android.content.Context;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;

/**
 * Exámenes oficiales (Goethe, telc…) con modelos de examen propios en res/raw/examenes.json.
 * Cada modelo es un módulo entero (Lesen, Hören, Schreiben…) con sus Teile, como en el examen real.
 */
public class Examen {
    public static final String[] NIVELES = {"A1", "A2", "B1", "B2", "C1"};

    public static class Modulo { public String id, nombre, sub; public int minutos; }
    public static class Nivel { public List<Modulo> modulos = new ArrayList<>(); }
    public static class Tipo { public String id, nombre; public int aprobado; public java.util.Map<String, Nivel> niveles = new java.util.HashMap<>(); }
    public static class Audio { public String id, titulo; public int veces; public List<String[]> lineas = new ArrayList<>(); }
    public static class Item {
        public String p, exp; public String[] o, r; public int c; public boolean img; public Audio audio;
        /** Respuesta escrita (formularios): vale si coincide con alguna de r, sin mayúsculas ni espacios de más. */
        public boolean vale(String x) {
            if (r == null || x == null) return false;
            String a = x.trim().toLowerCase(java.util.Locale.GERMAN).replaceAll("\\s+", " ").replaceAll("[.!]$", "");
            for (String b : r) if (a.equals(b.trim().toLowerCase(java.util.Locale.GERMAN))) return true;
            return false;
        }
    }
    public static class Escribir { public String[] puntos, revision; public int min, max; public String modelo; }
    public static class Teil {
        public String titulo, consigna, texto;
        public Audio audio;
        public String[] bilder;
        public Item beispiel;
        public List<Item> items = new ArrayList<>();
        public Escribir escribir;
    }
    public static class Modelo {
        public String id, examen, nivel, modulo, titulo;
        public int minutos;
        /** Práctica de un solo Teil (ejercicios distintos de los exámenes completos). */
        public boolean practica;
        public int teil;
        public List<Teil> teile = new ArrayList<>();
        public int numItems() { int n = 0; for (Teil t : teile) n += t.items.size(); return n; }
        /** Número de la primera tarea. Una práctica de un solo Teil sigue la numeración del examen, la que dicen su consigna y su texto («Aufgaben 11 bis 15», «(10) ___»). */
        public int primera() {
            if (!practica || teile.isEmpty() || teile.get(0).items.isEmpty()) return 1;
            Teil t = teile.get(0);
            java.util.regex.Matcher h = java.util.regex.Pattern.compile("\\((\\d+)\\)|Lücke (\\d+)").matcher(t.items.get(0).p);
            if (h.matches()) return Integer.parseInt(h.group(1) != null ? h.group(1) : h.group(2));
            java.util.regex.Matcher c = java.util.regex.Pattern.compile("(\\d+)(?: bis |[–-])(\\d+)").matcher(t.consigna);
            while (c.find()) if (Integer.parseInt(c.group(2)) - Integer.parseInt(c.group(1)) + 1 == numItems()) return Integer.parseInt(c.group(1));
            return 1;
        }
        public boolean escribir() { for (Teil t : teile) if (t.escribir != null) return true; return false; }
    }

    public static List<Tipo> tipos = new ArrayList<>();
    public static List<Modelo> modelos = new ArrayList<>();
    static boolean cargado;

    public static synchronized void carga(Context c) {
        if (cargado) return;
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("examenes", "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream b = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) b.write(buf, 0, n);
            in.close();
            JSONObject j = new JSONObject(new String(b.toByteArray(), "UTF-8"));
            JSONArray ex = j.getJSONArray("examenes");
            for (int i = 0; i < ex.length(); i++) {
                JSONObject o = ex.getJSONObject(i);
                Tipo t = new Tipo();
                t.id = o.getString("id");
                t.nombre = o.getString("nombre");
                t.aprobado = o.optInt("aprobado", 60);
                JSONObject nv = o.getJSONObject("niveles");
                java.util.Iterator<String> it = nv.keys();
                while (it.hasNext()) {
                    String k = it.next();
                    JSONArray ms = nv.getJSONObject(k).getJSONArray("modulos");
                    Nivel l = new Nivel();
                    for (int m = 0; m < ms.length(); m++) {
                        JSONObject x = ms.getJSONObject(m);
                        Modulo mo = new Modulo();
                        mo.id = x.getString("id");
                        mo.nombre = x.getString("nombre");
                        mo.sub = x.optString("sub", "");
                        mo.minutos = x.optInt("minutos", 30);
                        l.modulos.add(mo);
                    }
                    t.niveles.put(k, l);
                }
                tipos.add(t);
            }
            JSONArray ss = j.getJSONArray("sets");
            for (int i = 0; i < ss.length(); i++) {
                JSONObject o = ss.getJSONObject(i);
                Modelo s = new Modelo();
                s.id = o.getString("id");
                s.examen = o.getString("examen");
                s.nivel = o.getString("nivel");
                s.modulo = o.getString("modulo");
                s.titulo = o.getString("titulo");
                s.minutos = o.optInt("minutos", 30);
                s.practica = o.optBoolean("practica", false);
                s.teil = o.optInt("teil", 0);
                JSONArray ts = o.getJSONArray("teile");
                for (int k = 0; k < ts.length(); k++) {
                    JSONObject x = ts.getJSONObject(k);
                    Teil t = new Teil();
                    t.titulo = x.optString("titulo", "Teil " + (k + 1));
                    t.consigna = x.optString("consigna", "");
                    t.texto = x.has("texto") ? x.getString("texto") : null;
                    t.audio = audio(x.optJSONObject("audio"));
                    t.bilder = lista(x.optJSONArray("bilder"));
                    t.beispiel = x.has("beispiel") ? item(x.getJSONObject("beispiel")) : null;
                    JSONArray its = x.optJSONArray("items");
                    if (its != null) for (int m = 0; m < its.length(); m++) t.items.add(item(its.getJSONObject(m)));
                    JSONObject e = x.optJSONObject("escribir");
                    if (e != null) {
                        Escribir w = new Escribir();
                        w.puntos = lista(e.optJSONArray("puntos"));
                        w.revision = lista(e.optJSONArray("revision"));
                        w.modelo = e.optString("modelo", "");
                        JSONArray p = e.optJSONArray("palabras");
                        if (p != null) { w.min = p.optInt(0); w.max = p.optInt(1); }
                        t.escribir = w;
                    }
                    s.teile.add(t);
                }
                modelos.add(s);
            }
            cargado = true;
        } catch (Exception e) {
            android.util.Log.e("Memo", "examenes", e);
        }
    }

    static Item item(JSONObject o) throws org.json.JSONException {
        Item q = new Item();
        q.p = o.optString("p", "");
        q.o = lista(o.optJSONArray("o"));
        q.r = lista(o.optJSONArray("r"));
        if (q.o == null) q.o = new String[0];
        q.c = o.optInt("c", 0);
        q.exp = o.optString("exp", "");
        q.img = o.optBoolean("img", false);
        q.audio = audio(o.optJSONObject("audio"));
        return q;
    }

    static Audio audio(JSONObject o) throws org.json.JSONException {
        if (o == null) return null;
        Audio a = new Audio();
        a.id = o.getString("id");
        a.titulo = o.isNull("titulo") ? null : o.optString("titulo", null);
        a.veces = o.optInt("veces", 1);
        JSONArray l = o.getJSONArray("lineas");
        for (int i = 0; i < l.length(); i++) { JSONArray x = l.getJSONArray(i); a.lineas.add(new String[]{x.getString(0), x.getString(1)}); }
        return a;
    }

    static String[] lista(JSONArray a) {
        if (a == null) return null;
        String[] r = new String[a.length()];
        for (int i = 0; i < r.length; i++) r[i] = a.optString(i);
        return r;
    }

    public static Tipo tipo(String id) {
        for (Tipo t : tipos) if (t.id.equals(id)) return t;
        return tipos.isEmpty() ? null : tipos.get(0);
    }

    public static Modelo modelo(String id) {
        for (Modelo s : modelos) if (s.id.equals(id)) return s;
        return null;
    }

    public static Modulo modulo(String examen, String nivel, String id) {
        Tipo t = tipo(examen);
        Nivel l = t == null ? null : t.niveles.get(nivel);
        if (l != null) for (Modulo m : l.modulos) if (m.id.equals(id)) return m;
        return null;
    }

    /** Modelos de examen completos (sin las prácticas por Teil). */
    public static List<Modelo> de(String examen, String nivel, String modulo) {
        List<Modelo> r = new ArrayList<>();
        for (Modelo s : modelos)
            if (!s.practica && s.examen.equals(examen) && s.nivel.equals(nivel) && (modulo == null || s.modulo.equals(modulo))) r.add(s);
        return r;
    }

    /** Prácticas de un Teil (teil 0 = todas las del módulo), en el orden del JSON. */
    public static List<Modelo> practicas(String examen, String nivel, String modulo, int teil) {
        List<Modelo> r = new ArrayList<>();
        for (Modelo s : modelos)
            if (s.practica && s.examen.equals(examen) && s.nivel.equals(nivel) && s.modulo.equals(modulo) && (teil == 0 || s.teil == teil)) r.add(s);
        return r;
    }

    // ---- Puntos y aprobado de cada examen (la app no tiene la parte oral) ----

    /** Goethe B1, B2 y C1 son modulares: cada módulo se aprueba solo, con 60 de 100. En los demás decide el conjunto. */
    public static boolean modular(String examen, String nivel) { return !examen.startsWith("telc") && !nivel.startsWith("A"); }

    /** Puntos por respuesta en un Teil (en telc B1, B2 y C1 no valen todas lo mismo). */
    static float valor(Modelo m, int ti) {
        if (!m.examen.startsWith("telc") || m.practica) return 1;
        if (m.nivel.equals("C1")) return m.modulo.equals("lesen") || (m.modulo.equals("hoeren") && ti > 0) ? 2 : 1;
        if (m.nivel.equals("B1") || m.nivel.equals("B2")) {
            if (m.modulo.equals("lesen")) return ti == 2 ? 2.5f : 5;
            if (m.modulo.equals("hoeren")) return ti == 1 ? 2.5f : 5;
        }
        return 1;
    }

    /** Puntos máximos de un módulo en el examen oficial. */
    static int puntosModulo(String examen, String nivel, String modulo) {
        if (examen.startsWith("telc")) {
            boolean lh = modulo.equals("lesen") || modulo.equals("hoeren");
            if (nivel.startsWith("A")) return 15;
            if (nivel.equals("C1")) return modulo.equals("sprach") ? 22 : 48;
            return lh ? 75 : modulo.equals("sprach") ? 30 : 45;
        }
        return nivel.startsWith("A") ? 25 : 100;
    }

    /** Resultado de un examen completo de los que se deciden en conjunto. pct: nota de cada módulo, en el orden de modulos. */
    public static class Conjunto { public float puntos; public int max; public boolean ok; public String texto; }

    public static Conjunto conjunto(String examen, String nivel, List<String> modulos, List<Integer> pct) {
        Conjunto r = new Conjunto();
        for (int i = 0; i < modulos.size(); i++) {
            int p = puntosModulo(examen, nivel, modulos.get(i));
            r.max += p;
            r.puntos += p * pct.get(i) / 100f;
        }
        r.puntos = Math.round(r.puntos * 2) / 2f;
        String tiene = "Parte escrita: " + num(r.puntos) + " de " + r.max + " puntos. ";
        if (nivel.equals("A1") || (examen.startsWith("telc") && nivel.equals("A2"))) {
            // Se aprueba con el 60 % de todo, también el oral (Goethe A1: 60 de 100; telc A1 y A2: 36 de 60).
            boolean telc = examen.startsWith("telc");
            int oral = telc ? 15 : 25, pasa = telc ? 36 : 60;
            float falta = Math.max(0, pasa - r.puntos);
            r.ok = r.puntos >= 0.6f * r.max;
            if (falta > oral) r.texto = tiene + "Se aprueba con " + pasa + " de " + (r.max + oral) + " contando el oral, que vale " + oral + ": con esta nota no llegarías.";
            else r.texto = tiene + "Se aprueba con " + pasa + " de " + (r.max + oral) + " contando el oral: te harían falta " + num(falta) + " de sus " + oral + " puntos.";
        } else {
            float pasa = Math.round(0.6f * r.max * 2) / 2f;
            r.ok = r.puntos >= pasa;
            r.texto = tiene + "Hacen falta " + num(pasa) + " en el conjunto, y aprobar aparte el oral.";
        }
        return r;
    }

    /** ¿Están todos los módulos escritos del nivel? */
    public static boolean nivelCompleto(String examen, String nivel, List<String> modulos) {
        for (Tipo t : tipos) if (t.id.equals(examen) && t.niveles.get(nivel) != null) {
            for (Modulo mo : t.niveles.get(nivel).modulos) if (!modulos.contains(mo.id)) return false;
            return true;
        }
        return false;
    }

    static String num(float x) { return x == Math.round(x) ? String.valueOf(Math.round(x)) : String.valueOf(x).replace('.', ','); }

    // ---- Resultados: mejor nota de cada modelo (0–100, -1 sin hacer) e historial de intentos ----

    public static int nota(Ajustes aj, String id) { return aj.entero("exNota_" + id, -1); }
    public static int veces(Ajustes aj, String id) { return aj.entero("exVeces_" + id, 0); }

    public static void guarda(Ajustes aj, String id, int pct) {
        if (pct > nota(aj, id)) aj.pon("exNota_" + id, pct);
        aj.pon("exVeces_" + id, veces(aj, id) + 1);
        String h = aj.texto("exHist", "");
        h = (System.currentTimeMillis() / 1000) + "|" + id + "|" + pct + "\n" + h;
        String[] l = h.split("\n");
        if (l.length > 300) { StringBuilder sb = new StringBuilder(); for (int i = 0; i < 300; i++) sb.append(l[i]).append('\n'); h = sb.toString(); }
        aj.pon("exHist", h);
    }

    /** Intentos guardados, del más reciente al más antiguo: {segundos, id, nota}. */
    public static List<String[]> historial(Ajustes aj) {
        List<String[]> r = new ArrayList<>();
        for (String s : aj.texto("exHist", "").split("\n")) { String[] x = s.split("\\|"); if (x.length == 3) r.add(x); }
        return r;
    }

    /** {modelos hechos, modelos totales, media de las mejores notas o -1}. */
    public static int[] resumen(Ajustes aj, String examen, String nivel, String modulo) {
        int hechos = 0, suma = 0;
        List<Modelo> l = de(examen, nivel, modulo);
        for (Modelo s : l) { int n = nota(aj, s.id); if (n >= 0) { hechos++; suma += n; } }
        return new int[]{hechos, l.size(), hechos == 0 ? -1 : Math.round(suma / (float) hechos)};
    }

    /** Examen completo: de cada módulo, el modelo que menos veces has hecho. */
    public static ArrayList<String> completo(Ajustes aj, String examen, String nivel) {
        ArrayList<String> r = new ArrayList<>();
        Tipo t = tipo(examen);
        Nivel l = t == null ? null : t.niveles.get(nivel);
        if (l == null) return r;
        for (Modulo m : l.modulos) {
            Modelo mejor = null;
            for (Modelo s : de(examen, nivel, m.id)) if (mejor == null || veces(aj, s.id) < veces(aj, mejor.id)) mejor = s;
            if (mejor != null) r.add(mejor.id);
        }
        return r;
    }

    public static int palabras(String s) {
        String t = s.trim();
        return t.isEmpty() ? 0 : t.split("\\s+").length;
    }
}
