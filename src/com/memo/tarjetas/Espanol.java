package com.memo.tarjetas;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Formato único del lado español (mazos de alemán y de inglés), según las reglas del lingüista:
 * sin artículo en sustantivos, sin plurales ni género doble, sinónimos como alternativas,
 * marcas gramaticales fuera, aclaración final como nota, minúsculas (salvo nombres propios y siglas)
 * y frases con mayúscula y signos ¿? ¡! emparejados.
 */
public class Espanol {

    public static class R {
        public String principal = "", nota, articulo;
        public List<String> alternativas = new ArrayList<>();
    }

    static final String W = "[\\p{L}\\p{N}_]";
    static final String L = "[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]";
    static final String ARTS = "(?:el|la|los|las|un|una|unos|unas)";
    static final String MARCAS = "(?:singular|plural|sing\\.?|pl\\.?|m\\.?|f\\.?|masculino|femenino|abreviado:?[^)]*|abrev\\.?[^)]*|sustantivo|verbo|adjetivo|adverbio)";
    static final String PREP = "(?:a|al|de|del|en|con|por|para|sobre|como|contra|hacia|entre|en contra de)";

    static final Map<String, String> TILDES = new HashMap<>();
    static final Set<String> MINUSC = new HashSet<>(), SIGLAS = new HashSet<>();
    static final Set<String> AMBIGUAS = new HashSet<>(Arrays.asList((
            "el tu mi si se te de mas solo aun como que quien cual cuando donde adonde cuanto cuantos cuanta cuantas "
            + "esta este esto estas estos ese esa eso esas esos aquel aquella sera seras esta estan publico practico critico "
            + "ultimo continuo transito deposito limite calculo animo titulo intimo liquido valido rapido solido termino "
            + "habito medico tecnico cientifico politico logico halago ultima ultimo numero practica practicas critica medica "
            + "cortes limites envio envia guia guio matricula lastima frio rio rie publica continua continuo varia varias "
            + "deposito transito termino valido liquido titulo solido calculo animo intimo cambio paso hablo esta estas").split(" ")));
    static final Set<String> NO_ESDRUJ = new HashSet<>(Arrays.asList("abanico", "abanicos", "acerico", "borrico", "perico", "rustico", "rustica"));
    static final Set<String> NO_AGUDA = new HashSet<>(Arrays.asList("canon", "dolmen", "simon", "nylon", "maraton", "byron", "chiffon", "gordon"));
    static final Pattern ESDRUJ = Pattern.compile("([aeiou])((?:t|n|g|f|st|m|s|r|ut)ic[oa]s?)$");
    static final Pattern AGUDA_ON = Pattern.compile("(?:z|j|ch|t|ll|ñ|ss|mb|rr|nt|st|d|g|p|c)on$");
    static boolean cargado;

    /** Diccionarios (tildes, siglas, palabras en minúscula) sacados de los mazos: res/raw/espanol.txt. */
    public static synchronized void carga(android.content.Context c) {
        if (cargado) return;
        int id = c.getResources().getIdentifier("espanol", "raw", c.getPackageName());
        if (id == 0) return;
        try (InputStream in = c.getResources().openRawResource(id)) { lee(in); } catch (Exception e) { /* sin diccionario */ }
        cargado = true;
    }

    static void lee(InputStream in) throws Exception {
        BufferedReader r = new BufferedReader(new InputStreamReader(in, "UTF-8"));
        String l, sec = "";
        while ((l = r.readLine()) != null) {
            if (l.startsWith("#")) { sec = l; continue; }
            if (l.isEmpty()) continue;
            if (sec.equals("#T")) { int i = l.indexOf('='); if (i > 0) TILDES.put(l.substring(0, i), l.substring(i + 1)); }
            else if (sec.equals("#S")) SIGLAS.add(l);
            else if (sec.equals("#M")) MINUSC.add(l);
        }
    }

    public static String sinTildes(String s) {
        StringBuilder b = new StringBuilder();
        for (char ch : s.toCharArray()) {
            switch (ch) {
                case 'á': b.append('a'); break; case 'é': b.append('e'); break; case 'í': b.append('i'); break;
                case 'ó': b.append('o'); break; case 'ú': case 'ü': b.append('u'); break;
                case 'Á': b.append('A'); break; case 'É': b.append('E'); break; case 'Í': b.append('I'); break;
                case 'Ó': b.append('O'); break; case 'Ú': case 'Ü': b.append('U'); break;
                default: b.append(ch);
            }
        }
        return b.toString();
    }

    static boolean esMayus(String s) {
        int n = 0;
        for (char ch : s.toCharArray()) if (Character.isLetter(ch)) { if (!Character.isUpperCase(ch)) return false; n++; }
        return n >= 2;
    }

    interface F { String de(Matcher m); }
    static String rep(String re, String t, F f) {
        Matcher m = Pattern.compile(re).matcher(t);
        StringBuffer sb = new StringBuffer();
        while (m.find()) m.appendReplacement(sb, Matcher.quoteReplacement(f.de(m)));
        m.appendTail(sb);
        return sb.toString();
    }

    static String restauraTildes(String t) {
        return rep(L + "+", t, new F() { public String de(Matcher m) {
            String w = m.group(), lw = w.toLowerCase(), r;
            if (!lw.equals(sinTildes(lw)) || AMBIGUAS.contains(lw)) return w;
            if (TILDES.containsKey(lw)) r = TILDES.get(lw);
            else if (lw.matches(".*[cs]ion$")) r = lw.substring(0, lw.length() - 3) + "ión";
            else if (lw.endsWith("mente") && TILDES.containsKey(lw.substring(0, lw.length() - 5))) r = TILDES.get(lw.substring(0, lw.length() - 5)) + "mente";
            else if (ESDRUJ.matcher(lw).find() && !NO_ESDRUJ.contains(lw)) {
                Matcher k = ESDRUJ.matcher(lw); k.find();
                String a = k.group(1);
                String ac = a.equals("a") ? "á" : a.equals("e") ? "é" : a.equals("i") ? "í" : a.equals("o") ? "ó" : "ú";
                r = lw.substring(0, k.start()) + ac + k.group(2);
            }
            else if (lw.length() >= 5 && AGUDA_ON.matcher(lw).find() && !NO_AGUDA.contains(lw)) r = lw.endsWith("on") ? lw.substring(0, lw.length() - 2) + "ón" : lw;
            else return w;
            if (r.equals(lw)) return w;
            if (w.equals(w.toUpperCase()) && w.length() > 1) return r.toUpperCase();
            return Character.isUpperCase(w.charAt(0)) ? Character.toUpperCase(r.charAt(0)) + r.substring(1) : r;
        } });
    }

    static String minusculas(String t) {
        StringBuilder b = new StringBuilder();
        for (String w : t.split("(?<=\\s)(?=\\S)|(?<=\\S)(?=\\s)")) {
            String core = w.replaceAll("[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", "");
            b.append(SIGLAS.contains(core) ? w : w.toLowerCase());
        }
        return b.toString();
    }

    static String bajaInicial(String t) {
        Matcher m = Pattern.compile("^([¿¡(]*)([A-ZÁÉÍÓÚÑ])([\\p{L}\\p{N}_áéíóúñü]*)").matcher(t);
        if (!m.find()) return t;
        String w = m.group(2) + m.group(3);
        if (w.equals(w.toUpperCase()) && w.length() > 1) return t;
        if (!MINUSC.contains(w.toLowerCase())) return t;
        return m.group(1) + w.toLowerCase() + t.substring(m.end());
    }

    static String subeInicial(String t) {
        Matcher m = Pattern.compile("^([¿¡\"“(]*)(" + W + ")").matcher(t);
        return !m.find() ? t : t.substring(0, m.start(2)) + m.group(2).toUpperCase() + t.substring(m.end(2));
    }

    static List<String> parte(String t, String sep) {
        String prot = rep("\\([^()]*\\)", t, new F() { public String de(Matcher m) { return m.group().replace('/', '\u0001').replace(',', '\u0002'); } });
        List<String> r = new ArrayList<>();
        for (String x : prot.split(sep)) {
            x = x.replace('\u0001', '/').replace('\u0002', ',').trim();
            if (!x.isEmpty()) r.add(x);
        }
        return r;
    }

    static String primera(String s) { String[] p = s.trim().split("\\s+"); return p.length == 0 ? "" : p[0]; }
    static int palabras(String s) { s = s.trim(); return s.isEmpty() ? 0 : s.split("\\s+").length; }

    static boolean esPluralDe(String alt, String base) {
        String a = alt.replaceFirst("^(los|las|unos|unas)\\s+", ""), b = base.replaceFirst("^" + ARTS + "\\s+", "");
        if (alt.matches("^(los|las)\\s.*") && palabras(a) <= palabras(b) + 1) return true;
        String a0 = a.isEmpty() ? "" : sinTildes(primera(a)), b0 = b.isEmpty() ? "" : sinTildes(primera(b));
        if (a0.isEmpty() || b0.isEmpty()) return false;
        String bm = b0.substring(0, b0.length() - 1);
        return a0.equals(b0 + "s") || a0.equals(b0 + "es") || a0.equals(bm + "ces") || a0.equals(bm + "es")
                || (a0.equals(b0) && palabras(a) == 1 && b0.endsWith("s"));
    }

    static boolean busca(String re, String s) { return Pattern.compile(re).matcher(s).find(); }

    /** de: el lado alemán/inglés (para saber si es frase); tipo: Sustantivo, Verbo… o null. */
    public static R canonico(String es, String de, String tipo) {
        R r = new R();
        String t = Texto.plano(es);
        if (t.isEmpty()) return r;
        String deP = Texto.plano(de == null ? "" : de);
        if (esMayus(t)) t = restauraTildes(minusculas(t));
        t = t.replace('“', '"').replace('”', '"').replace('–', '-').replace("…", "...");
        boolean frase = "Frase".equals(tipo) || (tipo == null && busca("[.!?]$", deP) && palabras(t) >= 3)
                || busca("^[¿¡]", t) || (busca("[?!]$", t) && !t.contains(" / "))
                || (busca("\\.$", t) && !t.endsWith("...") && palabras(t) >= 3 && !t.contains(" / ") && Character.isUpperCase(t.charAt(0)));

        t = t.replaceAll("(?i)\\s*\\(\\s*" + MARCAS + "\\s*\\)", "");
        t = t.replaceAll("(" + W + ")\\((?:s|es)\\)", "$1");
        t = t.replaceAll(",\\s*-\\s*" + W + "*(?=\\s*(?:/|\\(|$))", "");
        t = t.replaceAll("(?i)\\b(el|la|los|las|un|una)\\s*/\\s*(el|la|los|las|un|una)\\b", "$1");
        t = t.replaceAll("(" + W + ")/(?:a|as|o|os)\\b", "$1");
        t = rep("(" + W + ")\\((se|s|es)\\)", t, new F() { public String de(Matcher m) { return m.group(1) + (m.group(2).equals("se") ? "(se)" : ""); } });
        t = rep("\\(\\s*(" + PREP + "(?:\\s*/\\s*" + PREP + ")*)\\s*\\)", t, new F() { public String de(Matcher m) { return m.group(1).replaceAll("\\s*/\\s*", "/"); } });
        List<String> altsEq = new ArrayList<>();
        Matcher q = Pattern.compile("\\(\\s*=\\s*([^)]*)\\)").matcher(t);
        while (q.find()) altsEq.add(q.group(1));
        t = t.replaceAll("\\s*\\(\\s*=[^)]*\\)", "");

        if (frase) {
            String p = t.trim().replaceAll("^\"(.*)\"$", "$1");
            Matcher m = Pattern.compile("\\s+\\(([^()]*)\\)([.!?]?)$").matcher(p);
            if (m.find() && !p.substring(0, m.start()).trim().isEmpty()) {
                r.nota = m.group(1).trim();
                String fin = m.group(2);
                p = p.substring(0, m.start()).replaceAll("\\s+$", "");
                if (!fin.isEmpty() && !busca("[.!?]$", p) && palabras(p) >= 2) p += fin;
            }
            if (palabras(p) >= 2 || busca("^[¿¡]", p)) p = subeInicial(p);
            boolean fin = busca("[.!?]$", deP);
            if (p.endsWith("?") && !p.contains("¿")) p = "¿" + p;
            if (p.endsWith("!") && !p.contains("¡")) p = "¡" + p;
            if (fin && palabras(p) >= 3 && !busca("[.!?]$", p) && !p.endsWith("...")) p += ".";
            List<String> ps = parte(p, "\\s+/\\s+");
            // "¿Tiene una cita hoy / mañana?": la barra está dentro de la pregunta, no separa alternativas.
            if (ps.isEmpty() || (ps.get(0).startsWith("¿") && !ps.get(0).endsWith("?")) || (ps.get(0).startsWith("¡") && !ps.get(0).endsWith("!"))) { ps.clear(); ps.add(p); }
            r.principal = ps.get(0);
            r.alternativas.addAll(ps.subList(1, ps.size()));
            return r;
        }

        t = t.replaceAll("\\s*;\\s*", " / ");
        if (!t.endsWith("...")) t = t.replaceAll("\\.$", "");
        List<String> partes = parte(t, "\\s+/\\s+|\\s*/\\s*(?=" + ARTS + "\\s)");
        if (tipo != null && tipo.matches("Sustantivo|Adjetivo|Verbo|Verbo separable|Verbo reflexivo|Adverbio")) {
            List<String> qq = new ArrayList<>();
            for (String x : partes) { if (x.contains("(")) qq.add(x); else qq.addAll(parte(x, ",")); }
            partes = qq;
        }
        List<String> limpias = new ArrayList<>();
        for (String x : partes) {
            Matcher m = Pattern.compile("\\s+\\(([^()]*)\\)\\s*$").matcher(x);
            if (m.find() && !x.substring(0, m.start()).trim().isEmpty()) {
                String n = m.group(1).trim();
                if (n.matches("(?:a|de|en|con|por|para|sobre)?\\s*(?:algo|alguien|a alguien)") || n.matches("a|de|en|con|por|para"))
                    x = x.substring(0, m.start()).trim() + " " + n;
                else {
                    r.nota = r.nota == null ? n : r.nota + "; " + n;
                    x = x.substring(0, m.start()).trim();
                }
            }
            limpias.add(x);
        }
        for (String a : altsEq) limpias.add(a.trim());

        List<String> out = new ArrayList<>();
        for (String x0 : limpias) {
            String x = x0.replaceAll("^[ .,]+|[ .,]+$", "").replaceAll("^\"([^\"]*)\"$", "$1");
            if (x.isEmpty()) continue;
            if ("Sustantivo".equals(tipo) || (tipo == null && x.matches("^" + ARTS + "\\s.*"))) {
                Matcher m = Pattern.compile("^(" + ARTS + ")\\s+(.+)$", Pattern.CASE_INSENSITIVE).matcher(x);
                boolean salta = false;
                if (m.find()) {
                    if (!out.isEmpty() && esPluralDe(x, out.get(0))) continue;
                    if (r.articulo == null) r.articulo = m.group(1).toLowerCase();
                    x = m.group(2).replaceAll("^\"([^\"]*)\"$", "$1");
                }
                if (!out.isEmpty() && esPluralDe(x, out.get(0))) salta = true;
                if (salta) continue;
            }
            x = bajaInicial(x);
            if (!out.contains(x)) out.add(x);
        }
        if (out.isEmpty()) out.add(Texto.plano(es));
        if (r.nota != null && !busca("\\s[A-ZÁÉÍÓÚ]", r.nota)) r.nota = bajaInicial(r.nota);
        r.principal = out.get(0);
        r.alternativas.addAll(out.subList(1, out.size()));
        return r;
    }

    public static String enLinea(R r) {
        StringBuilder b = new StringBuilder(r.principal);
        for (String a : r.alternativas) b.append("  ·  ").append(a);
        if (r.nota != null) b.append("  (").append(r.nota).append(")");
        return b.toString();
    }

    /** Tipo del mazo inglés tal como lo usa el formato (los demás, null). */
    public static String tipoIngles(String t) {
        String x = t == null ? "" : t.trim().toLowerCase();
        if (x.startsWith("noun")) return "Sustantivo";
        if (x.startsWith("verb") || x.startsWith("vern") || x.endsWith(" verb")) return "Verbo";
        if (x.startsWith("adj")) return "Adjetivo";
        if (x.startsWith("adv")) return "Adverbio";
        if (x.startsWith("express") || x.startsWith("idiom") || x.startsWith("phrase")) return "Expresión";
        if (x.startsWith("modal") || x.startsWith("auxiliary")) return "Verbo";
        return null;
    }
}
