package com.memo.tarjetas;

import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Utilidades de texto: quitar HTML, plurales alemanes y lo que lee la voz. */
public class Texto {

    /** 4.13: texto para buscar: sin HTML ni [sound:], en minúsculas, sin tildes ni diéresis y ß como ss
     *  («nino» encuentra «niño», «mude» encuentra «müde»). Se usa igual con lo que se busca y con las notas. */
    public static String buscable(String s) {
        if (s == null) return "";
        String t = java.text.Normalizer.normalize(s.toLowerCase(java.util.Locale.ROOT).replace("ß", "ss"), java.text.Normalizer.Form.NFD);
        return t.replaceAll("\\p{M}+", "").replaceAll("\\s+", " ").trim();
    }

    public static String plano(String html) {
        if (html == null) return "";
        String s = html.replaceAll("(?is)<style.*?</style>", " ")
                .replaceAll("(?is)<script.*?</script>", " ")
                .replaceAll("(?i)<br\\s*/?>", " ")
                .replaceAll("(?i)</(div|p|li)>", " ")
                .replaceAll("<[^>]+>", "")
                .replaceAll("\\[sound:[^\\]]+\\]", "");
        s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", "\"").replace("&#39;", "'");
        if (s.contains("&#")) {
            Matcher m = Pattern.compile("&#(x[0-9a-fA-F]+|\\d+);").matcher(s);
            StringBuffer sb = new StringBuffer();
            while (m.find()) {
                String n = m.group(1);
                int cp;
                try { cp = n.startsWith("x") ? Integer.parseInt(n.substring(1), 16) : Integer.parseInt(n); } catch (Exception e) { cp = ' '; }
                m.appendReplacement(sb, Matcher.quoteReplacement(new String(Character.toChars(cp))));
            }
            m.appendTail(sb);
            s = sb.toString();
        }
        return s.replace('\u00a0', ' ').replaceAll("\\s+", " ").trim();
    }

    public static long csum(String s) {
        try {
            byte[] h = MessageDigest.getInstance("SHA-1").digest(s.getBytes("UTF-8"));
            long v = 0;
            for (int i = 0; i < 4; i++) v = (v << 8) | (h[i] & 0xff);
            return v;
        } catch (Exception e) { return 0; }
    }

    public static List<Integer> huecosCloze(String s) {
        TreeSet<Integer> t = new TreeSet<>();
        Matcher m = Pattern.compile("\\{\\{c(\\d+)::").matcher(s);
        while (m.find()) t.add(Integer.parseInt(m.group(1)));
        return new ArrayList<>(t);
    }


    /** Articulo y plural sacados de Wiktionary para palabras que en la tarjeta vienen sin ellos: palabra -> {articulo, plural sin articulo o ""}. */
    public static final java.util.Map<String, String[]> GRAM = new java.util.concurrent.ConcurrentHashMap<>();

    /** "Terminvereinbarung" o "der Schlaf" sin plural: la palabra si podria completarse con Wiktionary, si no null. */
    public static String palabraSuelta(String s) {
        Matcher m = Pattern.compile("^\\s*(?:(?:der|die|das|DER|DIE|DAS)\\s+)?([A-ZÄÖÜ][a-zäöüß][\\wäöüßÄÖÜ-]*)\\s*$").matcher(s);
        return m.find() ? m.group(1) : null;
    }

    static final String W = "[\\p{L}\\p{N}_]";
    static final String ART = "(?:der|die|das)";
    static final String PREPS = "an|auf|aus|bei|durch|für|gegen|hinter|in|mit|nach|neben|ohne|über|um|unter|von|vor|zu|zwischen|ab|bis|seit";
    static final String CASOS = "(?:A|D|G|Akk\\.?|Dat\\.?|Gen\\.?|Akkusativ|Dativ|Genitiv)";
    static final java.util.Set<String> FUNC = new java.util.HashSet<>(java.util.Arrays.asList((
            "null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn "
            + "siebzehn achtzehn neunzehn zwanzig dreißig hundert tausend alle ihr mein dein sein unser euer jemand niemand man alles nichts etwas "
            + "wessen wer was wie wo woher wohin denn obwohl weil dass und oder aber sondern auf um per pro contra entlang inklusive bisschen").split(" ")));
    static final java.util.Set<String> ADV = new java.util.HashSet<>(java.util.Arrays.asList((
            "da dann geradeaus rechts links heute gestern morgen jetzt morgens vormittags mittags nachmittags abends nachts draußen drinnen "
            + "zusammen hoffentlich immer vorbei bald besonders endlich nie niemals oft selten manchmal insgesamt sofort später deshalb deswegen so sehr gern gerne "
            + "mindestens zurück nachher vorher unterwegs überall zurzeit nirgends früher plötzlich außerdem übermorgen vorgestern übrigens trotzdem kaum "
            + "oben vorne unten hinten eigentlich neulich überhaupt eher nämlich schließlich eben damals möglichst ansonsten dabei ungefähr heutzutage "
            + "sonst sowieso daher offenbar miteinander bereits mittlerweile also doch schon noch auch hier dort dorthin hierher leider vielleicht "
            + "tatsächlich wirklich gleichzeitig selbstverständlich natürlich ziemlich fast etwa rund relativ wieder bisher inzwischen sogar nur").split(" ")));

    static boolean todoMayus(String s) { return s.equals(s.toUpperCase()) && !s.equals(s.toLowerCase()); }
    static boolean mayus0(String s) { return !s.isEmpty() && Character.isUpperCase(s.charAt(0)); }
    static boolean busca(String re, String s) { return Pattern.compile(re).matcher(s).find(); }
    static boolean entero(String re, String s) { return Pattern.compile(re).matcher(s).matches(); }

    static String sinTildes(String s) {
        return java.text.Normalizer.normalize(s, java.text.Normalizer.Form.NFD).replaceAll("\\p{Mn}+", "");
    }

    static String su(String w) { return sinUmlaut(w.toLowerCase()); }

    /** Palabra + marca de plural ("-en", "-¨e", "-", "--", "-flüge", "-innen") -> plural sin articulo. */
    static String pega(String pal, String marca) {
        String r = marca.replace(" ", "").replace('–', '-');
        if (r.matches("-+")) return pal;
        boolean um = r.contains("¨");
        String t = r.replace("-", "").replace("¨", "");
        String base = um ? umlaut(pal) : pal;
        if (t.isEmpty()) return base;
        String w = su(pal), tt = su(t);
        int best = 0, bi = -1;
        for (int i = 1; i < w.length(); i++) {
            int L = 0;
            while (i + L < w.length() && L < tt.length() && w.charAt(i + L) == tt.charAt(L)) L++;
            if ((L >= 3 || (L >= 2 && i + L == w.length())) && L >= best) { best = L; bi = i; }
        }
        if (bi > 0 && (t.length() >= 4 || bi + best == w.length())) return pal.substring(0, bi) + t;
        if (t.equals("en") && !pal.endsWith("on")) {
            Matcher m = Pattern.compile("^(.*?)(um|us|a|o)$").matcher(pal);
            if (m.find()) return m.group(1) + "en";
        }
        return base + t;
    }

    /** Lo que va tras la coma -> plurales sin articulo; lista vacia = sin plural; null = no se entiende. */
    static List<String> plurales(String pal, String resto) {
        resto = resto.trim();
        List<String> out = new ArrayList<>();
        if (resto.isEmpty()) return out;
        for (String p0 : resto.split("\\s*/\\s*")) {
            String p = p0.replaceFirst("(?i)^die\\s+", "");
            if (p.isEmpty()) return null;
            char c = p.charAt(0);
            if ((c == '-' || c == '–' || c == '¨') && (p.matches("[-–¨]+[a-zäöüß]*") || p.matches("¨?-?[a-zäöüß]+"))) out.add(pega(pal, p));
            else if (p.matches("[A-ZÄÖÜ]" + W + "*(?:-" + W + "+)*")) out.add(p);
            else return null;
        }
        return out;
    }

    /** {articulo, palabra, plurales separados por " / " o null, nota entre parentesis o null} */
    static String[] sustantivoUno(String s0) {
        String s = plano(s0);
        if (busca("[.!?]$", s) && !busca("\\([^()]*\\.\\)$", s)) return null;
        if (busca("^(Der|Die|Das)\\s", s) && busca("\\s(ist|sind|hat|war|gefällt|kostet)\\b", s)) return null;
        String nota = null;
        Matcher m = Pattern.compile("\\s*\\(([^()]*)\\)\\s*$").matcher(s);
        if (m.find() && !busca("(?i)^" + ART + "\\s*\\(", s)) { nota = m.group(1).trim(); s = s.substring(0, m.start()).trim(); }
        s = s.replaceAll(",\\s*$", ",");
        m = Pattern.compile("^((?:" + ART + ")(?:\\s*/\\s*" + ART + ")?)\\s+(.+?)\\s*(?:,\\s*(.*))?$", Pattern.CASE_INSENSITIVE).matcher(s);
        if (!m.find()) return null;
        if (mayus0(s) && m.group(3) == null && m.group(2).contains(" ")) return null;
        String art = m.group(1).replaceAll("\\s", "").toLowerCase(), pal = m.group(2).trim(), resto = m.group(3);
        Matcher vm = Pattern.compile("^([A-ZÄÖÜ]" + W + "*[-]?" + W + ")\\s*/\\s*([A-ZÄÖÜ][\\p{L}\\p{N}_-]*)$").matcher(pal);
        if (vm.find()) pal = vm.group(1);                                       // "Parfüm / Parfum"
        Matcher pr = Pattern.compile("^\\(([^)]*?)-?\\)\\s*([A-ZÄÖÜ][\\p{L}\\p{N}_-]*)$").matcher(pal);
        if (pr.find()) pal = pr.group(2);                                       // "(Reise-)Pass"
        String adj = null;
        Matcher am = Pattern.compile("^([a-zäöü]+e)\\s+([A-ZÄÖÜ][\\p{L}\\p{N}_-]*)$").matcher(pal);
        if (am.find()) { adj = am.group(1); pal = am.group(2); }                // "soziale Netzwerk"
        if (!pal.matches("[A-ZÄÖÜ][\\p{L}\\p{N}_-]*(?:-/[A-ZÄÖÜ]?[\\p{L}\\p{N}_-]*)?")
                && !pal.matches("[A-ZÄÖÜ]" + W + "*-/[A-ZÄÖÜa-zäöü][\\p{L}\\p{N}_-]*")) return null;
        List<String> pls = resto == null ? null : plurales(pal, resto);
        if (resto != null && pls == null) return null;
        if (adj != null) pal = adj + " " + pal;
        String plural = null;
        if (pls != null && !pls.isEmpty()) {
            StringBuilder b = new StringBuilder();
            for (String p : pls) {
                if (b.length() > 0) b.append(" / ");
                b.append("die ").append(adj != null ? adj + "n " + p : p);
            }
            plural = b.toString();
        }
        return new String[]{art, pal, plural, nota};
    }

    /** Varias entradas con su articulo: "der Pullover, - / der Pulli, -s". null si alguna no es sustantivo. */
    public static List<String[]> sustantivos(String s0) {
        String s = plano(s0);
        String[] partes = s.split("\\s+/\\s+(?=" + ART + "\\s)");
        List<String[]> r = new ArrayList<>();
        for (String p : partes) {
            String[] x = sustantivoUno(p);
            if (x == null) return null;
            r.add(x);
        }
        return r;
    }

    /**
     * Sustantivo aleman con su plural: "die Besprechung, -en", "der Stuhl, -¨e", "das Zimmer, -",
     * "der Raum, Räume", "die Pizza, -s/Pizzen". Devuelve {articulo, palabra, plural con articulo o null} o null.
     */
    public static String[] sustantivo(String s) {
        List<String[]> l = sustantivos(s);
        if (l != null) { String[] x = l.get(0); return new String[]{x[0], x[1], x[2]}; }
        String w = palabraSuelta(s);
        String[] g = w == null ? null : GRAM.get(w);
        if (g == null || g[0].isEmpty()) return null;
        Matcher a = Pattern.compile("^\\s*(der|die|das)\\s", Pattern.CASE_INSENSITIVE).matcher(s);
        String art = a.find() ? a.group(1).toLowerCase() : g[0];
        return new String[]{art, w, g[1].isEmpty() ? null : "die " + g[1]};
    }

    /**
     * Verbo reflexivo escrito de cualquier forma ("(sich) erinnern", "sich erinnern", "unterhalten (sich)",
     * "interessieren (sich für)", "SICH FREUEN", "sich an|melden"). Devuelve {verbo (puede llevar |), resto} o null.
     */
    public static String[] reflexivo(String t0) {
        String s = plano(t0);
        if (todoMayus(s)) s = s.toLowerCase();
        if (s.isEmpty() || busca("[.!?]$", s) || s.length() > 60) return null;
        String s2 = s.replaceAll("^([\\p{L}]+(?:\\|[\\p{L}]+)?)\\s*\\(\\s*sich\\s*([^)]*)\\)\\s*(.*)$", "sich $1 $2 $3").trim();
        Matcher m = Pattern.compile("^\\(?\\s*sich\\s*\\)?\\s+(?:\\(\\s*(?:D|A|Dat\\.?|Akk\\.?)\\s*\\)\\s+)?(.*)$").matcher(s2);
        if (!m.find()) return null;
        String resto = m.group(1).trim(), obj = null;
        Matcher om = Pattern.compile("^(etwas|etw\\.|jdm\\.|jdn\\.)\\s+(.*)$").matcher(resto);
        if (om.find()) { obj = om.group(1); resto = om.group(2); }
        Matcher pm = Pattern.compile("^([a-zäöüß]+(?:\\|[a-zäöüß]+)?)\\s*(?:\\(\\s*([^)]*)\\)|((?:" + PREPS + ")(?:\\s*\\+\\s*" + CASOS + ")?))?\\s*$").matcher(resto);
        if (!pm.find()) {
            Matcher p2 = Pattern.compile("^\\(([a-zäöü]+)\\)\\s+([a-zäöüß]+)$").matcher(resto);   // sich (beruflich) engagieren
            if (!p2.find()) return null;
            return new String[]{p2.group(2), "", "(" + p2.group(1) + ")"};
        }
        String verbo = pm.group(1), prep = pm.group(2) != null ? pm.group(2) : pm.group(3);
        prep = prep == null ? "" : prep.trim();
        if (!prep.isEmpty() && !prep.matches("(?:" + PREPS + ")(?:\\s*/\\s*(?:" + PREPS + "))*(?:\\s*\\+\\s*" + CASOS + ")?")) return null;
        if (!busca("(en|ern|eln|n)$", verbo)) return null;
        prep = prep.replaceAll("\\s*\\+\\s*" + CASOS, "").trim();
        String objv = obj == null ? "" : obj.equals("etw.") ? "etwas" : obj.equals("jdm.") ? "jemandem" : obj.equals("jdn.") ? "jemanden" : obj;
        return new String[]{verbo, prep, objv};
    }

    /** Forma unica para ver: "sich an|melden bei". */
    public static String reflexivoTexto(String[] r) {
        String c = r.length > 2 && !r[2].isEmpty() ? r[2].replaceAll("[()]", "") + " " : "";
        return "sich " + c + r[0] + (r[1].isEmpty() ? "" : " " + r[1]);
    }

    /** "an|sprechen", "ab|holen (von)": {prefijo, verbo sin |, resto} o null. */
    public static String[] separable(String t0) {
        String s = plano(t0);
        Matcher m = Pattern.compile("^(?:(?:jdm\\.|jdn\\.|jds\\.|etw\\.|jemandem|jemanden|etwas)\\s+)*([a-zäöü]+)\\|([a-zäöüß]+)(\\s*\\(?(?:" + PREPS + ")(?:\\s*/\\s*(?:" + PREPS + "))*(?:\\s*\\+\\s*" + CASOS + ")?\\)?)?$").matcher(s);
        if (!m.find()) return null;
        return new String[]{m.group(1), m.group(1) + m.group(2), m.group(3) == null ? "" : m.group(3).trim()};
    }

    static String sinUmlaut(String w) {
        return w.replace('ä', 'a').replace('ö', 'o').replace('ü', 'u');
    }

    static boolean infinitivoEs(String e1) {
        return busca("(ar|er|ir)(se|lo|la|le)?$", sinTildes(e1));
    }

    /**
     * Que tipo de palabra es la tarjeta, mirando el aleman y la traduccion: Sustantivo, Verbo, Verbo separable,
     * Verbo reflexivo, Adjetivo, Adverbio, Expresión o Frase. null si no se sabe.
     */
    public static String tipo(String de, String es) {
        String d = plano(de), e = sinTildes(plano(es).toLowerCase());
        if (d.isEmpty() || d.length() > 160) return null;
        // Haupt-, bio-, Lieblings-, -los: partes de palabra, no palabras sueltas.
        if (d.matches("[A-Za-zÄÖÜäöüß]+[-–]") || d.matches("[-–][a-zäöüß]+")) return "Prefijo";
        if (sustantivos(d) != null) return "Sustantivo";
        if (d.matches("(?:" + ART + "\\s+)?[A-ZÄÖÜ]" + W + "*(?:-/" + W + "+)?(?:\\s*\\([^)]*\\))?") && !todoMayus(d) && !busca("[.!?]$", d))
            return "Sustantivo";
        if (reflexivo(d) != null) return "Verbo reflexivo";
        String[] w = d.split("\\s+");
        if (d.matches("[a-zäöü]+\\|[a-zäöüß]+(?:\\s*\\(?(?:" + PREPS + ")(?:\\s*/\\s*(?:" + PREPS + "))*(?:\\s*\\+\\s*" + CASOS + ")?\\)?)?"))
            return "Verbo separable";
        String e1 = e.split("[ /,(;]")[0];
        String d2 = d.replaceAll("(?:^|\\s)(jdm\\.|jdn\\.|jds\\.|etw\\.|jemandem|jemanden|etwas)\\s*", " ").trim();
        if (!d2.equals(d) && d2.matches("[a-zäöüß|]+(?:en|ern|eln|n)")) return d2.contains("|") ? "Verbo separable" : "Verbo";
        if (!d2.isEmpty() && !d2.equals(d) && d2.split("\\s+").length > 1) d = d2;
        if (d.matches("[a-zäöüß]+(?:\\s*\\(?(?:" + PREPS + ")(?:\\s*/\\s*(?:" + PREPS + "))*(?:\\s*\\+\\s*" + CASOS + ")?\\)?)") && w[0].endsWith("n") && infinitivoEs(e1))
            return "Verbo";
        if (busca("[.!?]$", d)) return w.length >= 3 ? "Frase" : "Expresión";
        if (w.length >= 3 && busca("^(Der|Die|Das|Ich|Du|Er|Sie|Es|Wir|Ihr|Man|Mein|Meine|Dein|Unser|Hier|Dort|Heute|Morgen|Am|Im|Um)\\s", d)
                && !w[w.length - 1].matches("[a-zäöü]{2,}(en|ern|eln)|sein|tun")) return "Frase";
        if (w.length >= 2) return "Expresión";
        String x = d.toLowerCase();
        if (busca("[-–]$", d)) return null;
        if (FUNC.contains(x)) {
            // Palabras funcionales: cada una con su tipo, en vez de quedarse sin él.
            if (x.equals("sein") && infinitivoEs(e1)) return "Verbo";
            if (x.matches("null|eins|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|.*zehn|zwanzig|dreißig|hundert|tausend")) return "Número";
            if (x.matches("wie|wo|woher|wohin")) return "Adverbio";
            if (x.matches("denn|obwohl|weil|dass|und|oder|aber|sondern")) return "Conjunción";
            if (x.matches("auf|um|per|pro|contra|entlang|inklusive")) return "Preposición";
            return "Pronombre";
        }
        if (mayus0(d) && !todoMayus(d)) return "Sustantivo";
        if (x.endsWith("n") && infinitivoEs(e1)) return "Verbo";
        if (ADV.contains(x) || e1.endsWith("mente")) return "Adverbio";
        return "Adjetivo";
    }

    /** Termino espanol para buscar una foto ("el/la pariente" -> "pariente"); null si no merece foto. */
    public static String esBusqueda(String es, String tipo) {
        if (tipo == null || tipo.matches("Frase|Pronombre|Conjunción|Preposición|Número|Prefijo")) return null;
        String e = plano(es);
        e = e.replaceAll("(?i)\\s*\\((?:singular|plural|sing\\.?|pl\\.?|m\\.|f\\.|masculino|femenino|abreviado:[^)]*|=[^)]*|ej\\.[^)]*)\\)", "");
        e = e.replaceAll("(?i)\\b(el|la|los|las)/(el|la|los|las)\\b", "$1");
        e = e.replaceAll("(\\p{L})/(?:a|as|o|os)\\b", "$1");
        e = e.replaceAll("(\\p{L})\\((?:s|es)\\)", "$1");
        e = e.replaceAll("^\\s*\\([^)]*\\)\\s*", "");
        e = e.replaceAll("\\s*\\([^)]*\\)", "");
        e = e.split("\\s*[/;–]\\s*|,")[0];
        e = e.replaceAll("[“”\"„]", "").replaceAll("[¿?¡!…]|\\.\\.\\.", " ");
        e = e.trim().replaceAll("(?i)^(el|la|los|las|lo|un|una|unos|unas)\\s+", "");
        e = e.replaceAll("(?i)\\b(a alguien|alguien|algo)\\b", " ").replaceAll("\\s+", " ").trim();
        e = e.replaceAll("(?i)\\s+(a|de|en|con|por|para|sobre|del|al)$", "");
        if (todoMayus(e) && e.length() > 4) e = e.toLowerCase();
        return e.isEmpty() ? null : e;
    }

    /** Texto para ver en la tarjeta: la | de los separables no se pinta. */
    public static String pantalla(String s) {
        return s == null ? null : s.replace("|", "");
    }

    private static String umlaut(String w) {
        Matcher m = Pattern.compile("(?i)(au|a|o|u)([^aeiouäöü]*)$").matcher(w);
        // Ultima vocal "fuerte" de la palabra (Stuhl -> Stühle, Haus -> Häuser).
        int ultimo = -1; String vocal = null;
        Matcher todas = Pattern.compile("(?i)(au|a|o|u)").matcher(w);
        while (todas.find()) { ultimo = todas.start(); vocal = todas.group(1); }
        if (ultimo < 0) return w;
        String rep;
        switch (vocal) {
            case "au": rep = "äu"; break; case "Au": rep = "Äu"; break;
            case "a": rep = "ä"; break; case "A": rep = "Ä"; break;
            case "o": rep = "ö"; break; case "O": rep = "Ö"; break;
            case "u": rep = "ü"; break; case "U": rep = "Ü"; break;
            default: rep = vocal;
        }
        return w.substring(0, ultimo) + rep + w.substring(ultimo + vocal.length());
    }

    static String oLista(String m) {
        String[] xs = m.trim().split("\\s*/\\s*");
        if (xs.length == 1) return xs[0];
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < xs.length - 1; i++) { if (i > 0) b.append(", "); b.append(xs[i]); }
        return b.append(" oder ").append(xs[xs.length - 1]).toString();
    }

    static String reemplaza(String re, String t, int flags, Reemplazo f) {
        Matcher m = Pattern.compile(re, flags).matcher(t);
        StringBuffer sb = new StringBuffer();
        while (m.find()) m.appendReplacement(sb, Matcher.quoteReplacement(f.de(m)));
        m.appendTail(sb);
        return sb.toString();
    }
    interface Reemplazo { String de(Matcher m); }

    static String vozLibre(String t0) {
        String t = plano(t0);
        t = t.replace('’', '\'').replace("„", "").replace("“", "").replace("\"", "");
        if (todoMayus(t) && t.length() > 4) t = t.toLowerCase();
        t = t.replaceAll("\\s*\\(\\s*(?:=|kurz:)[^)]*\\)", "");
        t = t.replaceAll("\\s*\\((?:[A-ZÄÖÜ]{2,}|[A-Za-zÄÖÜ]+\\.|kg|g|l|km|m|cm|ml|ohne Artikel)\\)", "");
        t = reemplaza("(" + W + "+)\\s*\\((" + W + "+)\\)", t, 0, new Reemplazo() { public String de(Matcher m) {
            return m.group(1).toLowerCase().startsWith(m.group(2).toLowerCase()) ? m.group(1) : m.group(0); } });
        Matcher m = Pattern.compile("^([a-zäöüß|]+(?:en|ern|eln|n))\\s*\\(((?:ein|eine|einen|den|die|das|der)\\s[^)]*)\\)$").matcher(t);
        if (m.find()) t = m.group(2) + " " + m.group(1);
        t = t.replaceAll("\\s*\\+\\s*" + CASOS + "\\b\\.?", "");
        t = t.replaceAll("\\(\\s*" + CASOS + "\\s*\\)", "");
        t = t.replace("|", "").replace("¨", "");
        t = t.replaceAll("\\bjdn\\.", "jemanden").replaceAll("\\bjdm\\.", "jemandem").replaceAll("\\bjds\\.", "jemandes")
                .replaceAll("\\bjd\\.", "jemand").replaceAll("\\betw\\.", "etwas").replaceAll("\\bNr\\.", "Nummer")
                .replaceAll("\\bca\\.", "circa").replaceAll("\\bz\\.\\s?B\\.", "zum Beispiel").replaceAll("\\busw\\.", "und so weiter")
                .replaceAll("\\bbzw\\.", "beziehungsweise").replaceAll("\\bMwSt\\.", "Mehrwertsteuer")
                .replaceAll("(\\d)\\s*km\\b", "$1 Kilometer").replaceAll("(\\d)\\s*kg\\b", "$1 Kilogramm");
        t = reemplaza("\\b(\\d+)-mal\\b", t, 0, new Reemplazo() { public String de(Matcher m) {
            String[] n = {"", "ein", "zwei", "drei", "vier", "fünf"};
            int k = Integer.parseInt(m.group(1));
            return (k >= 1 && k <= 5 ? n[k] : m.group(1) + " ") + "mal"; } });
        t = t.replaceAll("(" + W + "+)-\\s*/\\s*(" + W + ")", "$1 oder $2");
        t = t.replaceAll("\\s*\\(\\s*\\d+\\s*/\\s*\\d+\\s*\\)", "");
        t = reemplaza("[\\p{L}]+(?:\\s*/\\s*[\\p{L}]+)+", t, 0, new Reemplazo() { public String de(Matcher m) { return oLista(m.group(0)); } });
        t = t.replaceAll("(\\S)\\s*/\\s*(\\S)", "$1, $2");
        t = t.replaceAll("\\(\\s*sich\\s*\\)", "sich");
        t = t.replaceAll("[()\\[\\]]", "");
        t = t.replaceAll(",\\s*-+[a-zäöüß]*(?=[\\s,]|$)", "");
        t = t.replaceAll("\\s*(\\.\\.\\.|…)\\s*", " ");
        t = t.replaceAll("([.?!])\\s*–\\s*", "$1 ");
        t = t.replaceAll("\\s+–\\s+", ", ").replace("–", "");
        t = t.replaceAll("\\s*=\\s*", ", ");
        t = t.replaceAll("\\s+([,.?!:])", "$1");
        t = t.replaceAll(",\\s*([.?!])", "$1");
        t = t.replaceAll(",\\s*$", "");
        t = t.replaceAll("\\s+", " ").replaceAll("^[ ,]+|[ ,]+$", "");
        return t;
    }

    /** Lo que debe decir la voz: sin simbolos, con los plurales enteros y los separables juntos. */
    public static String paraVoz(String texto, boolean pluralesEnteros) {
        String t = plano(texto);
        if (pluralesEnteros) {
            List<String[]> ns = sustantivos(t);
            if (ns != null) {
                StringBuilder b = new StringBuilder();
                for (String[] n : ns) {
                    if (b.length() > 0) b.append(" ");
                    String pal = n[1].contains("-/") ? vozLibre(n[1]) : n[1];
                    b.append(n[0].replace("/", " oder ")).append(" ").append(pal).append(".");
                    if (n[2] != null) b.append(" ").append(vozLibre(n[2].replace(" / ", " oder ").replace("-/", "- / ")).replace(" oder die", " oder die")).append(".");
                }
                return b.toString();
            }
            String[] n = sustantivo(t);
            if (n != null) return n[0] + " " + n[1] + "." + (n[2] == null ? "" : " " + n[2] + ".");
        }
        String[] rf = reflexivo(t);
        if (rf != null) {
            String v = "sich " + (rf.length > 2 && !rf[2].isEmpty() ? rf[2] + " " : "");
            if (rf.length > 2 && rf[2].startsWith("(")) return "sich " + rf[2].replaceAll("[()]", "") + " " + rf[0].replace("|", "");
            return v + rf[0].replace("|", "") + (rf[1].isEmpty() ? "" : " " + oLista(rf[1]));
        }
        return vozLibre(t);
    }
}
