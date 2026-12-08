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
    public static class Bloque { public String p, de, es; public String[][] tabla; }
    public static class Ejercicio { public String frase, explicacion; public String[] opciones; public int correcta; }
    public static class Tema {
        public String id, nivel, titulo, resumen;
        public List<Bloque> teoria = new ArrayList<>();
        public List<Ejercicio> ej = new ArrayList<>();
    }

    public static List<String> niveles = new ArrayList<>();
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
            JSONArray ts = j.getJSONArray("temas");
            for (int i = 0; i < ts.length(); i++) {
                JSONObject o = ts.getJSONObject(i);
                Tema t = new Tema();
                t.id = o.getString("id");
                t.nivel = o.getString("nivel");
                t.titulo = o.getString("titulo");
                t.resumen = o.optString("resumen", "");
                JSONArray te = o.getJSONArray("teoria");
                for (int k = 0; k < te.length(); k++) {
                    JSONObject x = te.getJSONObject(k);
                    Bloque bl = new Bloque();
                    if (x.has("p")) bl.p = x.getString("p");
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

    public static void guardaNota(Ajustes aj, String id, int pct) {
        if (pct > nota(aj, id)) aj.pon("gramNota_" + id, pct);
    }
}
