package com.memo.tarjetas;

import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Rellena las plantillas de Anki y las parte en bloques que la app pinta a su manera. */
public class Plantilla {

    public static final int TEXTO = 0, IMAGEN = 1, SONIDO = 2, VOZ = 3, SEPARADOR = 4;

    public static class Bloque {
        public int tipo;
        public String valor;   // html, fichero, o texto a leer
        public String idioma;  // para VOZ
        public Bloque(int t, String v, String i) { tipo = t; valor = v; idioma = i; }
    }

    public static String rellena(String tmpl, Col.Model m, String[] campos, int ord, boolean respuesta, String frente) {
        String s = tmpl == null ? "" : tmpl;
        s = s.replace("{{FrontSide}}", frente == null ? "" : frente);
        // Secciones condicionales, de dentro hacia fuera.
        Pattern sec = Pattern.compile("(?s)\\{\\{([#^])([^}]+)\\}\\}(.*?)\\{\\{/\\2\\}\\}");
        for (int vuelta = 0; vuelta < 10; vuelta++) {
            Matcher mt = sec.matcher(s);
            if (!mt.find()) break;
            StringBuffer sb = new StringBuffer();
            mt.reset();
            while (mt.find()) {
                String nombre = mt.group(2).trim();
                boolean lleno = !Texto.plano(valor(m, campos, nombre)).isEmpty()
                        || valor(m, campos, nombre).contains("<img");
                if (nombre.startsWith("cloze:")) lleno = true;
                boolean mostrar = mt.group(1).equals("#") ? lleno : !lleno;
                mt.appendReplacement(sb, Matcher.quoteReplacement(mostrar ? mt.group(3) : ""));
            }
            mt.appendTail(sb);
            s = sb.toString();
        }
        Matcher mt = Pattern.compile("\\{\\{([^}]+)\\}\\}").matcher(s);
        StringBuffer sb = new StringBuffer();
        while (mt.find()) {
            String tag = mt.group(1).trim();
            String rep;
            String[] partes = tag.split(":");
            String nombre = partes[partes.length - 1].trim();
            String mods = tag.contains(":") ? tag.substring(0, tag.lastIndexOf(':')).trim() : "";
            String v = valor(m, campos, nombre);
            if (mods.startsWith("tts")) {
                // {{tts de_DE voices=...:Campo}}
                String[] t = mods.split("\\s+");
                String idioma = t.length > 1 ? t[1] : "de_DE";
                rep = "\u0001V:" + idioma + ":" + Texto.plano(v).replace("\u0001", "") + "\u0001";
            } else if (mods.contains("type")) {
                rep = "";
            } else if (mods.contains("cloze")) {
                rep = cloze(v, ord + 1, respuesta);
            } else if (mods.contains("text")) {
                rep = Texto.plano(v);
            } else {
                rep = v;
            }
            mt.appendReplacement(sb, Matcher.quoteReplacement(rep));
        }
        mt.appendTail(sb);
        return sb.toString();
    }

    private static String valor(Col.Model m, String[] campos, String nombre) {
        if (m != null) {
            for (int i = 0; i < m.campos.size() && i < campos.length; i++) {
                if (m.campos.get(i).equals(nombre)) return campos[i];
            }
            for (int i = 0; i < m.campos.size() && i < campos.length; i++) {
                if (m.campos.get(i).equalsIgnoreCase(nombre)) return campos[i];
            }
        }
        return "";
    }

    static String cloze(String texto, int n, boolean respuesta) {
        Matcher mt = Pattern.compile("(?s)\\{\\{c(\\d+)::(.*?)(?:::(.*?))?\\}\\}").matcher(texto);
        StringBuffer sb = new StringBuffer();
        while (mt.find()) {
            int k = Integer.parseInt(mt.group(1));
            String r;
            if (k == n) {
                if (respuesta) r = "<b><font color=\"#2E6B52\">" + mt.group(2) + "</font></b>";
                else r = "<b><font color=\"#2E6B52\">[" + (mt.group(3) != null ? mt.group(3) : "...") + "]</font></b>";
            } else r = mt.group(2);
            mt.appendReplacement(sb, Matcher.quoteReplacement(r));
        }
        mt.appendTail(sb);
        return sb.toString();
    }

    /** Parte el HTML en bloques: textos, imagenes, sonidos, voz y la raya entre pregunta y respuesta. */
    public static List<Bloque> bloques(String html) {
        String s = html.replaceAll("(?is)<style.*?</style>", "")
                .replaceAll("(?is)<script.*?</script>", "")
                .replaceAll("(?i)<hr[^>]*id\\s*=\\s*[\"']?answer[\"']?[^>]*>", "\u0001H\u0001")
                .replaceAll("\\[sound:([^\\]]+)\\]", "\u0001S:$1\u0001")
                .replaceAll("(?i)<img[^>]*?src\\s*=\\s*[\"']([^\"']+)[\"'][^>]*>", "\u0001I:$1\u0001")
                .replaceAll("(?i)<img[^>]*?src\\s*=\\s*([^\\s>]+)[^>]*>", "\u0001I:$1\u0001");
        List<Bloque> r = new ArrayList<>();
        String[] trozos = s.split("\u0001");
        for (String t : trozos) {
            if (t.equals("H")) r.add(new Bloque(SEPARADOR, "", null));
            else if (t.startsWith("S:")) r.add(new Bloque(SONIDO, t.substring(2), null));
            else if (t.startsWith("I:")) r.add(new Bloque(IMAGEN, t.substring(2), null));
            else if (t.startsWith("V:")) {
                int k = t.indexOf(':', 2);
                if (k > 0) r.add(new Bloque(VOZ, t.substring(k + 1), t.substring(2, k)));
            } else if (!Texto.plano(t).isEmpty()) {
                // Cada linea visual separada, para poder darle a cada una su estilo.
                for (String linea : t.split("(?i)<br\\s*/?>|</div>\\s*<div[^>]*>|</?div[^>]*>|</p>\\s*<p[^>]*>|</?p>")) {
                    if (!Texto.plano(linea).isEmpty()) r.add(new Bloque(TEXTO, linea, null));
                }
            }
        }
        return r;
    }
}
