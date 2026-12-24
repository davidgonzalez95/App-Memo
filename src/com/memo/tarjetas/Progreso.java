package com.memo.tarjetas;

import android.content.Context;
import android.content.SharedPreferences;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.TreeSet;

/**
 * El progreso que no está en la colección de tarjetas: gramática, temarios, notas y textos de los exámenes, y los
 * ajustes de estudio. Va dentro de «Exportar copia de todo» (memo.json, que Anki no mira) y en la sincronización.
 * Lo propio de cada aparato (tema, sonidos, pantalla abierta…) y la clave de Gemini se quedan donde están.
 */
public class Progreso {

    static final String ENTRADA = "memo.json";

    static final java.util.Set<String> CLAVES = new java.util.HashSet<>(Arrays.asList(
            "exHist", "dbHist", "gramHist", "gramSRS", "temarioSRS", "temarioLeido", "temarioFallos",
            "ordenEstudio", "modoEstudiar", "nuevas", "repasos", "pasos", "pasosRe", "graduar", "facil", "corte",
            "minLapso", "multLapso", "ordenCola", "separarHermanas"));
    static final String[] PREFIJOS = {"exNota_", "exVeces_", "exTexto_", "gramNota_", "gramVeces_", "gramLeido_",
            "dbExNota_", "temLimN_", "temLimR_", "limN_", "limR_", "alias_", "sinImg_"};

    static boolean va(String k) {
        if (CLAVES.contains(k)) return true;
        for (String p : PREFIJOS) if (k.startsWith(p)) return true;
        return false;
    }

    private static SharedPreferences prefs(Context c) { return c.getSharedPreferences("memo", Context.MODE_PRIVATE); }
    private static File registro(Context c) { return new File(c.getFilesDir(), "temario_log.txt"); }
    private static File textos(Context c) { return new File(c.getFilesDir(), "schreiben"); }

    // ---------------- Leer y guardar ----------------

    /** {"prefs": {clave: [tipo, valor]}, "registro": "líneas", "schreiben": {archivo: contenido}}, siempre en el mismo orden. */
    static JSONObject lee(Context c) throws Exception {
        JSONObject r = new JSONObject(), p = new JSONObject(), s = new JSONObject();
        for (Map.Entry<String, ?> e : new TreeMap<String, Object>(prefs(c).getAll()).entrySet()) {
            Object v = e.getValue();
            if (!va(e.getKey()) || v == null) continue;
            String t = v instanceof Integer ? "i" : v instanceof Long ? "l" : v instanceof Boolean ? "b" : v instanceof String ? "s" : null;
            if (t != null) p.put(e.getKey(), new JSONArray().put(t).put(v));
        }
        File[] fs = textos(c).listFiles();
        if (fs != null) {
            Arrays.sort(fs);
            for (File f : fs) if (f.isFile() && f.getName().endsWith(".json")) s.put(f.getName(), texto(f));
        }
        r.put("v", 1);
        r.put("prefs", p);
        r.put("registro", registro(c).isFile() ? texto(registro(c)) : "");
        r.put("schreiben", s);
        return r;
    }

    /** Deja este aparato exactamente con ese progreso (lo que no esté en él se quita). */
    static void guarda(Context c, JSONObject j) throws Exception {
        JSONObject p = j.getJSONObject("prefs"), s = j.getJSONObject("schreiben");
        SharedPreferences sp = prefs(c);
        SharedPreferences.Editor e = sp.edit();
        for (String k : new ArrayList<String>(sp.getAll().keySet())) if (va(k) && !p.has(k)) e.remove(k);
        Iterator<String> it = p.keys();
        while (it.hasNext()) {
            String k = it.next();
            if (!va(k)) continue;
            JSONArray v = p.getJSONArray(k);
            char t = v.getString(0).charAt(0);
            // Si aquí la clave estaba con otro tipo, putX lo cambia sin problema.
            if (t == 'i') e.putInt(k, v.getInt(1));
            else if (t == 'l') e.putLong(k, v.getLong(1));
            else if (t == 'b') e.putBoolean(k, v.getBoolean(1));
            else e.putString(k, v.getString(1));
        }
        if (!e.commit()) throw new Exception("No he podido guardar el progreso.");
        escribe(registro(c), j.optString("registro"));
        File dir = textos(c);
        dir.mkdirs();
        File[] fs = dir.listFiles();
        if (fs != null) for (File f : fs) if (f.getName().endsWith(".json") && !s.has(f.getName())) f.delete();
        it = s.keys();
        while (it.hasNext()) {
            String n = it.next();
            if (n.endsWith(".json") && Sincro.nombreSano(n)) escribe(new File(dir, n), s.getString(n));
        }
    }

    static String texto(File f) throws Exception {
        try (InputStream in = new FileInputStream(f)) { return new String(Importa.lee(in), "UTF-8"); }
    }

    /** Primero a un lado y luego en su sitio: si se corta, queda el de antes. */
    static void escribe(File f, String s) throws Exception {
        File t = new File(f.getPath() + ".tmp");
        try (OutputStream o = new FileOutputStream(t)) { o.write(s.getBytes("UTF-8")); }
        if (!t.renameTo(f)) { f.delete(); if (!t.renameTo(f)) throw new Exception("No he podido guardar " + f.getName() + "."); }
    }

    // ---------------- Juntar ----------------

    /**
     * Junta el progreso de aquí (a) con el del otro (o). b es como quedaron los dos la última vez (null si no se sabe):
     * lo que solo ha cambiado en un lado se toma de ese lado; lo que ha cambiado en los dos se junta según lo que sea.
     * mandaOtro decide los ajustes sueltos que no se pueden juntar.
     */
    static JSONObject junta(JSONObject a, JSONObject o, JSONObject b, boolean mandaOtro) throws Exception {
        JSONObject r = new JSONObject();
        r.put("v", 1);
        String la = a.optString("registro"), lo = o.optString("registro"), lb = b == null ? null : b.optString("registro");
        r.put("registro", lineas(la, lo, lb, 1, 0));
        Map<String, Long> ua = ultimas(la), uo = ultimas(lo);

        JSONObject pa = a.getJSONObject("prefs"), po = o.getJSONObject("prefs"), pb = b == null ? null : b.getJSONObject("prefs");
        JSONObject p = new JSONObject();
        for (String k : claves(pa, po)) {
            JSONArray va = pa.optJSONArray(k), vo = po.optJSONArray(k), vb = pb == null ? null : pb.optJSONArray(k);
            JSONArray v = decide(va, vo, vb, pb != null);
            if (v == null && (va == null || vo == null) && (igual(va, vb) || igual(vo, vb)) && pb != null) continue;   // quitada en un lado
            if (v == null) v = va == null ? vo : vo == null ? va : choque(k, va, vo, vb, mandaOtro, ua, uo);
            p.put(k, v);
        }
        r.put("prefs", p);

        JSONObject sa = a.getJSONObject("schreiben"), so = o.getJSONObject("schreiben"), sb = b == null ? null : b.getJSONObject("schreiben");
        JSONObject s = new JSONObject();
        for (String k : claves(sa, so)) {
            String x = sa.has(k) ? sa.getString(k) : null, y = so.has(k) ? so.getString(k) : null, z = sb != null && sb.has(k) ? sb.getString(k) : null;
            String v;
            if (x != null && x.equals(y)) v = x;
            else if (sb != null && igual(x, z)) v = y;
            else if (sb != null && igual(y, z)) v = x;
            else v = x == null ? y : y == null ? x : mandaOtro ? y : x;
            if (v != null) s.put(k, v);
        }
        r.put("schreiben", s);
        return r;
    }

    private static TreeSet<String> claves(JSONObject a, JSONObject b) {
        TreeSet<String> r = new TreeSet<>();
        Iterator<String> it = a.keys();
        while (it.hasNext()) r.add(it.next());
        it = b.keys();
        while (it.hasNext()) r.add(it.next());
        return r;
    }

    static boolean igual(Object x, Object y) { return x == null ? y == null : y != null && x.toString().equals(y.toString()); }

    /** El valor bueno si no hay nada que juntar; null si hay choque (o si la clave se ha quitado). */
    private static JSONArray decide(JSONArray a, JSONArray o, JSONArray b, boolean hayBase) {
        if (igual(a, o)) return a;
        if (!hayBase) return null;
        if (igual(a, b)) return o;
        if (igual(o, b)) return a;
        return null;
    }

    private static JSONArray choque(String k, JSONArray a, JSONArray o, JSONArray b, boolean mandaOtro, Map<String, Long> ua, Map<String, Long> uo) throws Exception {
        if (k.startsWith("exNota_") || k.startsWith("gramNota_") || k.startsWith("dbExNota_"))   // la mejor nota
            return a.optInt(1) >= o.optInt(1) ? a : o;
        if (k.startsWith("exVeces_") || k.startsWith("gramVeces_"))
            return new JSONArray().put("i").put(b == null ? Math.max(a.optInt(1), o.optInt(1)) : a.optInt(1) + o.optInt(1) - b.optInt(1));
        if (k.startsWith("exTexto_")) return a.optString(1).length() > o.optString(1).length() ? a : o;   // el texto más avanzado
        String x = a.optString(1), y = o.optString(1), z = b == null ? null : b.optString(1);
        if (k.equals("exHist") || k.equals("dbHist")) return dato(lineas(x, y, z, -1, 300));
        if (k.equals("gramHist")) return dato(lineas(x, y, z, 1, 2000));
        if (k.equals("temarioLeido") || k.equals("temarioFallos")) return dato(lineas(x, y, z, 0, 0));
        if (k.equals("gramSRS")) return dato(cajas(x, y, z));
        if (k.equals("temarioSRS")) return dato(teoria(x, y, z, ua, uo));
        return mandaOtro ? o : a;
    }

    private static JSONArray dato(String s) { return new JSONArray().put("s").put(s); }

    private static List<String> parte(String s) {
        List<String> r = new ArrayList<>();
        if (s != null) for (String l : s.split("\n")) if (!l.isEmpty()) r.add(l);
        return r;
    }

    private static Map<String, Integer> veces(List<String> l) {
        Map<String, Integer> m = new HashMap<>();
        for (String x : l) m.put(x, m.containsKey(x) ? m.get(x) + 1 : 1);
        return m;
    }

    private static int n(Map<String, Integer> m, String k) { Integer v = m.get(k); return v == null ? 0 : v; }

    /** Une dos listas de líneas contando las repetidas (dos prácticas iguales el mismo día son dos líneas iguales).
     *  orden: 1 por el número del principio de menor a mayor, -1 al revés, 0 alfabético. tope: las más recientes (0 = todas). */
    static String lineas(String a, String o, String b, int orden, int tope) {
        if (a.equals(o)) return a;
        Map<String, Integer> ma = veces(parte(a)), mo = veces(parte(o)), mb = veces(parte(b));
        TreeSet<String> todas = new TreeSet<>(ma.keySet());
        todas.addAll(mo.keySet());
        List<String> r = new ArrayList<>();
        for (String l : todas) {
            int k = b == null ? Math.max(n(ma, l), n(mo, l)) : Math.max(0, n(ma, l) + n(mo, l) - n(mb, l));
            // Una línea que en la última sincronización estaba y ya no cabía en un lado (tope) no cuenta como borrada.
            for (int i = 0; i < k; i++) r.add(l);
        }
        final int s = orden;
        if (orden != 0) Collections.sort(r, new Comparator<String>() {
            @Override public int compare(String x, String y) { return s * Long.compare(numero(x), numero(y)); }
        });
        if (tope > 0 && r.size() > tope) r = new ArrayList<>(orden < 0 ? r.subList(0, tope) : r.subList(r.size() - tope, r.size()));
        StringBuilder sb = new StringBuilder();
        for (String l : r) sb.append(l).append('\n');
        return sb.toString();
    }

    private static long numero(String l) {
        int i = l.indexOf('|');
        try { return Long.parseLong(i < 0 ? l : l.substring(0, i)); } catch (NumberFormatException e) { return 0; }
    }

    /** Última vez que se respondió cada tarjeta de teoría, según el registro (ms|cid|…). */
    private static Map<String, Long> ultimas(String reg) {
        Map<String, Long> m = new HashMap<>();
        for (String l : parte(reg)) {
            String[] x = l.split("\\|");
            if (x.length < 2) continue;
            long t = numero(l);
            Long v = m.get(x[1]);
            if (v == null || v < t) m.put(x[1], t);
        }
        return m;
    }

    /** gramSRS: «tema#ejercicio|caja|día» por línea. Si un ejercicio se ha hecho en los dos, queda el que vence más tarde. */
    private static String cajas(String a, String o, String b) {
        Map<String, String> ma = mapa(a), mo = mapa(o), mb = b == null ? null : mapa(b);
        TreeSet<String> ks = new TreeSet<>(ma.keySet());
        ks.addAll(mo.keySet());
        StringBuilder r = new StringBuilder();
        for (String k : ks) {
            String x = ma.get(k), y = mo.get(k), z = mb == null ? null : mb.get(k), v;
            if (igual(x, y)) v = x;
            else if (mb != null && igual(x, z)) v = y;
            else if (mb != null && igual(y, z)) v = x;
            else if (x == null || y == null) v = x == null ? y : x;
            else v = dia(x) != dia(y) ? (dia(x) > dia(y) ? x : y) : (x.compareTo(y) >= 0 ? x : y);
            if (v != null) r.append(k).append('|').append(v).append('\n');
        }
        return r.toString();
    }

    private static long dia(String cajaDia) {
        try { return Long.parseLong(cajaDia.substring(cajaDia.indexOf('|') + 1)); } catch (Exception e) { return 0; }
    }

    private static Map<String, String> mapa(String s) {
        Map<String, String> m = new HashMap<>();
        for (String l : parte(s)) { int i = l.indexOf('|'); if (i > 0) m.put(l.substring(0, i), l.substring(i + 1)); }
        return m;
    }

    /** temarioSRS: manda la última respuesta de cada tarjeta de teoría. */
    private static String teoria(String a, String o, String b, Map<String, Long> ua, Map<String, Long> uo) throws Exception {
        JSONObject ja = new JSONObject(a.isEmpty() ? "{}" : a), jo = new JSONObject(o.isEmpty() ? "{}" : o), jb = b == null ? null : new JSONObject(b.isEmpty() ? "{}" : b);
        JSONObject r = new JSONObject();
        for (String k : claves(ja, jo)) {
            JSONArray x = ja.optJSONArray(k), y = jo.optJSONArray(k), z = jb == null ? null : jb.optJSONArray(k), v;
            if (igual(x, y)) v = x;
            else if (jb != null && igual(x, z)) v = y;
            else if (jb != null && igual(y, z)) v = x;
            else if (x == null || y == null) v = x == null ? y : x;
            else {
                long tx = ua.containsKey(k) ? ua.get(k) : 0, ty = uo.containsKey(k) ? uo.get(k) : 0;
                v = tx != ty ? (tx > ty ? x : y) : (x.optLong(1) >= y.optLong(1) ? x : y);
                if (x.length() > 2 && y.length() > 2) { v = new JSONArray(v.toString()); v.put(2, Math.min(x.optLong(2), y.optLong(2))); }
            }
            if (v != null) r.put(k, v);
        }
        return r.toString();
    }
}
