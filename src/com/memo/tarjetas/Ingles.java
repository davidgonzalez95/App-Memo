package com.memo.tarjetas;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Las tarjetas de inglés vienen de tres formatos distintos (C1_GRAMMAR, English Vocab y
 * 4000 Essential English Words), cada uno con sus mayúsculas y su sitio para la traducción.
 * Aquí se leen todas igual para pintarlas con un único diseño.
 */
public class Ingles {

    public String palabra = "", enRaw = "", espRaw = "", tipoRaw = "", sentido, tipo, nivel, fonetica, espanol, definicion, imagen, audio;
    public List<String> ejemplos = new ArrayList<>();

    static int idx(Col.Model m, String... nombres) {
        for (String n : nombres)
            for (int i = 0; i < m.campos.size(); i++) if (m.campos.get(i).equalsIgnoreCase(n)) return i;
        return -1;
    }

    static String f(String[] c, int i) { return i < 0 || i >= c.length ? "" : c[i]; }

    /** null si la nota no es de inglés. */
    /** Traducciones al español que faltaban en el mazo (res/raw/traducciones.txt): nota -> español. */
    static final java.util.Map<Long, String> TRAD = new java.util.HashMap<>();
    /** Formato único de inglés C1/C2 (res/raw/ingles_c.txt): nota -> {nivel, definición, ejemplo, ejemplo}.
     *  C1_GRAMMAR solo traía palabra, español y tipo; English Vocab traía los ejemplos pegados en un bloque. */
    static final java.util.Map<Long, String[]> FORMATO = new java.util.HashMap<>();
    static boolean cargado;

    public static synchronized void carga(android.content.Context ctx) {
        if (cargado) return;
        cargado = true;
        int id = ctx.getResources().getIdentifier("traducciones", "raw", ctx.getPackageName());
        if (id == 0) return;
        try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(ctx.getResources().openRawResource(id), "UTF-8"))) {
            String l;
            while ((l = r.readLine()) != null) {
                int i = l.indexOf('\t');
                if (i > 0) try { TRAD.put(Long.parseLong(l.substring(0, i)), l.substring(i + 1)); } catch (NumberFormatException e) { /* nada */ }
            }
        } catch (Exception e) { /* sin traducciones */ }
        int idf = ctx.getResources().getIdentifier("ingles_c", "raw", ctx.getPackageName());
        if (idf == 0) return;
        try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(ctx.getResources().openRawResource(idf), "UTF-8"))) {
            String l;
            while ((l = r.readLine()) != null) {
                if (l.startsWith("#")) continue;
                String[] t = l.split("\t", -1);
                if (t.length >= 5) try { FORMATO.put(Long.parseLong(t[0]), new String[]{t[1], t[2], t[3], t[4]}); } catch (NumberFormatException e) { /* nada */ }
            }
        } catch (Exception e) { /* sin formato */ }
    }

    public static Ingles de(Col.Model m, String[] c, long nid) {
        Ingles e = de(m, c);
        if (e != null && e.espRaw.isEmpty() && TRAD.containsKey(nid)) { e.espRaw = TRAD.get(nid); e.espanol = e.espRaw; }
        String[] fo = e == null ? null : FORMATO.get(nid);
        if (fo != null) {
            if (!fo[0].isEmpty()) e.nivel = fo[0];
            if (!fo[1].isEmpty()) e.definicion = mayus1(fo[1]);
            e.ejemplos.clear();
            for (int i = 2; i < 4; i++) if (!fo[i].isEmpty()) e.ejemplos.add(fo[i]);
        }
        return e;
    }

    static final Pattern P_SENTIDO = Pattern.compile("^(.*?)\\s*\\(([^)]*)\\)\\s*$");
    static final Pattern P_TRAD = Pattern.compile("(?:<br\\s*/?>)?\\s*\\(([^()]*)\\)\\s*$");
    static final Pattern P_IMG = Pattern.compile("<img[^>]+src=[\"']?([^\"'>]+)");
    static final Pattern P_SONIDO = Pattern.compile("\\[sound:([^\\]]+)\\]");

    public static Ingles de(Col.Model m, String[] c) {
        if (m == null) return null;
        int iEn = idx(m, "ENGLISH", "Name", "Word"), iEs = idx(m, "SPANISH", "Spanish"), iTipo = idx(m, "TYPE", "Type", "Part of Speech");
        if (iEn < 0 || iTipo < 0) return null;
        if (idx(m, "SPANISH", "Spanish", "Definition") < 0) return null;
        Ingles e = new Ingles();
        String w = Texto.plano(f(c, iEn));
        e.enRaw = w;
        e.tipoRaw = Texto.plano(f(c, iTipo));
        Matcher s = P_SENTIDO.matcher(w);
        if (s.find() && !s.group(1).isEmpty()) { w = s.group(1); e.sentido = minus(s.group(2)); }
        e.palabra = minus(w);
        e.tipo = tipo(Texto.plano(f(c, iTipo)));
        String nv = Texto.plano(f(c, idx(m, "Level")));
        e.nivel = nv.isEmpty() ? null : nv.toUpperCase(Locale.ROOT);
        String fo = Texto.plano(f(c, idx(m, "Transcription"))).replaceAll("[:/]+$", "").trim();
        e.fonetica = fo.isEmpty() ? null : "/" + fo + "/";
        String def = f(c, idx(m, "Definition"));
        String es = Texto.plano(f(c, iEs));
        // 4000 Essential: la traducción va metida en la definición, "(COMPASION / LASTIMA)".
        Matcher t = P_TRAD.matcher(def);
        if (es.isEmpty() && iEs < 0 && t.find() && Texto.todoMayus(t.group(1))) {
            es = t.group(1);
            def = def.substring(0, t.start());
        }
        e.espRaw = es;
        e.espanol = es.isEmpty() ? null : minus(es);
        String d = Texto.plano(def);
        e.definicion = d.isEmpty() ? null : mayus1(d);
        Matcher im = P_IMG.matcher(f(c, idx(m, "Image")));
        if (im.find()) e.imagen = im.group(1);
        else for (String x : c) { Matcher k = P_IMG.matcher(x); if (k.find()) { e.imagen = k.group(1); break; } }
        Matcher au = P_SONIDO.matcher(f(c, idx(m, "Word Audio")));
        if (au.find()) e.audio = au.group(1);
        String ej = f(c, idx(m, "EXAMPLE", "Examples", "Example")).replaceAll("(?i)<br\\s*/?>", "\n");
        for (String x : Texto.plano(ej.replace("\n", " \u0002 ")).split("\\s*\u0002\\s*|\\s{2,}")) {
            x = x.trim();
            if (x.length() < 3) continue;
            if (Texto.todoMayus(x)) x = mayus1(x.toLowerCase(Locale.ROOT));
            e.ejemplos.add(x);
            if (e.ejemplos.size() == 2) break;
        }
        return e;
    }

    static String minus(String s) {
        s = s.trim();
        if (!Texto.todoMayus(s)) return s;
        String r = s.toLowerCase(new Locale("es", "ES"));
        return r.replaceAll("\\bi\\b", "I");
    }

    static String mayus1(String s) {
        return s.isEmpty() ? s : Character.toUpperCase(s.charAt(0)) + s.substring(1);
    }

    static String tipo(String t) {
        String x = t.trim().toLowerCase(Locale.ROOT);
        if (x.isEmpty()) return null;
        if (x.startsWith("noun")) return "Sustantivo";
        if (x.startsWith("phrasal")) return "Phrasal verb";
        if (x.startsWith("verb")) return "Verbo";
        if (x.startsWith("adj")) return "Adjetivo";
        if (x.startsWith("adv")) return "Adverbio";
        if (x.startsWith("prep")) return "Preposición";
        if (x.startsWith("conj")) return "Conjunción";
        if (x.startsWith("pron")) return "Pronombre";
        if (x.startsWith("det")) return "Determinante";
        if (x.startsWith("exclam") || x.startsWith("interj")) return "Exclamación";
        if (x.startsWith("express") || x.startsWith("idiom") || x.startsWith("phrase")) return "Expresión";
        return mayus1(x);
    }

    /** Lo que lee la voz en inglés: sin paréntesis y con "/" como "or". */
    public static String voz(String s) {
        String t = Texto.plano(s);
        if (Texto.todoMayus(t)) t = t.toLowerCase(Locale.ROOT);
        return t.replaceAll("\\s*\\([^)]*\\)", "").replaceAll("\\s*/\\s*", " or ").replaceAll("\\s*\\.\\.\\.\\s*", " ").trim();
    }
}
