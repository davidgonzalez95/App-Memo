package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.content.SharedPreferences;

import org.json.JSONObject;

import java.net.URLEncoder;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Articulo y plural de un sustantivo aleman, desde la ficha de Wiktionary (se guardan para no volver a pedirlos). */
public class Gramatica {

    static final java.util.Set<String> pedidas = java.util.Collections.synchronizedSet(new java.util.HashSet<String>());

    static SharedPreferences prefs(Context c) { return c.getSharedPreferences("memo_gram", Context.MODE_PRIVATE); }

    /** Carga lo ya guardado en Texto.GRAM. */
    public static void carga(Context c) {
        for (Map.Entry<String, ?> e : prefs(c).getAll().entrySet()) {
            String[] v = String.valueOf(e.getValue()).split("\\|", -1);
            if (v.length == 2) Texto.GRAM.put(e.getKey(), v);
        }
    }

    static final java.util.Map<String, Long> fallo = new java.util.concurrent.ConcurrentHashMap<>();

    public static void busca(final Activity a, final String palabra, final Runnable hecho) {
        Long f = fallo.get(palabra);
        if (Texto.GRAM.containsKey(palabra) || Red.enPausa() || (f != null && System.currentTimeMillis() - f < 10 * 60000L)
                || !pedidas.add(palabra)) return;
        Red.POOL.execute(new Runnable() {
            @Override public void run() {
                String[] r = null;
                try { r = deWiktionary(palabra); }
                catch (Exception e) { fallo.put(palabra, System.currentTimeMillis()); pedidas.remove(palabra); return; }
                if (r == null) r = new String[]{"", ""};   // no esta: no se vuelve a pedir
                Texto.GRAM.put(palabra, r);
                prefs(a).edit().putString(palabra, r[0] + "|" + r[1]).apply();
                if (!r[0].isEmpty() && UI.viva(a)) a.runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(a)) hecho.run(); } });
            }
        });
    }

    /** {articulo, plural} o null si Wiktionary no tiene la palabra como sustantivo aleman. */
    static String[] deWiktionary(String palabra) throws Exception {
        String url = "https://de.wiktionary.org/w/api.php?action=query&format=json&redirects=1&prop=revisions&rvprop=content&rvslots=main&titles="
                + URLEncoder.encode(palabra, "UTF-8");
        JSONObject j = new JSONObject(new String(Imagenes.baja(url), "UTF-8"));
        JSONObject pags = j.optJSONObject("query") == null ? null : j.getJSONObject("query").optJSONObject("pages");
        if (pags == null) return null;
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            JSONObject p = pags.getJSONObject(it.next());
            if (p.has("missing") || p.optJSONArray("revisions") == null) continue;
            JSONObject rev = p.getJSONArray("revisions").getJSONObject(0);
            String txt = rev.has("slots") ? rev.getJSONObject("slots").getJSONObject("main").optString("*", rev.getJSONObject("slots").getJSONObject("main").optString("content"))
                    : rev.optString("*");
            int i = txt.indexOf("{{Deutsch Substantiv Übersicht");
            if (i < 0) return null;
            String t = txt.substring(i, Math.min(txt.length(), i + 3000));
            Matcher g = Pattern.compile("\\|\\s*Genus(?: 1)?\\s*=\\s*([mfn])").matcher(t);
            if (!g.find()) return null;
            String art = g.group(1).equals("m") ? "der" : g.group(1).equals("f") ? "die" : "das";
            String pl = "";
            Matcher m = Pattern.compile("\\|\\s*Nominativ Plural(?: 1)?\\s*=\\s*([^\\n|}]*)").matcher(t);
            if (m.find()) {
                pl = m.group(1).trim();
                if (pl.equals("—") || pl.equals("-") || pl.startsWith("<")) pl = "";
            }
            return new String[]{art, pl};
        }
        return null;
    }
}
