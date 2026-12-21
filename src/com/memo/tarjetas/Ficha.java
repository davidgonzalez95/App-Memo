package com.memo.tarjetas;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/** Lo que se enseña de una nota en la lista de Tarjetas: palabra, artículo, traducción y tipo. */
public class Ficha {
    public String articulo;   // der/die/das (alemán) o null
    public String palabra;
    public String espanol;
    public String tipo;       // Sustantivo, Verbo, Adjetivo… o null
    public String grupo;      // Sustantivos, Verbos, Adverbios, Frases… (GRUPOS, para el filtro)
    public String imagen;     // fichero de la carpeta de multimedia, o null
    public String texto;      // lo que se busca: campos sin HTML, en minúsculas y sin tildes (Texto.buscable)

    static final Map<Long, Ficha> CACHE = new ConcurrentHashMap<>();
    static final java.util.regex.Pattern IMG = java.util.regex.Pattern.compile("<img[^>]+src=[\"']?([^\"'>]+)");

    public static Ficha de(Col col, long nid, long mid, String flds) {
        Ficha f = CACHE.get(nid);
        if (f != null && flds.hashCode() == f.hash) return f;
        f = new Ficha();
        f.hash = flds.hashCode();
        String[] fs = flds.split("\u001f", -1);
        try {
            Ingles e = Ingles.de(col.modelos.get(mid), fs, nid);
            if (e != null) {
                f.palabra = e.palabra + (e.sentido != null ? " (" + e.sentido + ")" : "");
                f.tipo = e.tipo;
                String t = Espanol.tipoIngles(e.tipoRaw);
                f.espanol = e.espRaw.isEmpty() ? (e.definicion == null ? "" : e.definicion) : Espanol.enLinea(Espanol.canonico(e.espRaw, e.enRaw, t));
                f.imagen = e.imagen;
            } else {
                String de = Texto.plano(fs[0]);
                String es = fs.length > 1 ? Texto.plano(fs[1]) : "";
                f.tipo = de.length() < 160 ? Texto.tipo(de, es) : null;
                String[] s = de.length() < 70 ? Texto.sustantivo(de) : null;
                if (s != null) { f.articulo = s[0]; f.palabra = s[1]; }
                else f.palabra = Texto.pantalla(de);
                f.espanol = es.isEmpty() ? "" : Espanol.enLinea(Espanol.canonico(es, de, f.tipo));
            }
        } catch (Exception ex) {
            f.palabra = Texto.plano(fs[0]);
            f.espanol = fs.length > 1 ? Texto.plano(fs[1]) : "";
        }
        if (f.palabra == null || f.palabra.isEmpty()) f.palabra = Texto.plano(fs[0]);
        if (f.imagen == null) for (String x : fs) { java.util.regex.Matcher m = IMG.matcher(x); if (m.find()) { f.imagen = m.group(1); break; } }
        // Texto de búsqueda: los campos ya sin HTML y, en las de inglés, también cómo se ven en la lista.
        StringBuilder bs = new StringBuilder();
        for (String x : fs) bs.append(Texto.plano(x)).append(' ');
        bs.append(f.palabra).append(' ').append(f.espanol == null ? "" : f.espanol);
        f.texto = Texto.buscable(bs.toString());
        String t = f.tipo == null ? "" : f.tipo;
        f.grupo = grupo(t);
        CACHE.put(nid, f);
        return f;
    }

    int hash;

    /** Grupos del filtro de Tarjetas, en el orden en que se ofrecen. */
    public static final String[] GRUPOS = {"Sustantivos", "Verbos", "Phrasal verbs", "Adjetivos", "Adverbios", "Preposiciones",
            "Conjunciones", "Pronombres", "Determinantes", "Números", "Exclamaciones", "Expresiones", "Frases", "Prefijos y sufijos", "Sin tipo"};

    static String grupo(String t) {
        if (t.isEmpty()) return "Sin tipo";
        if (t.equals("Phrasal verb")) return "Phrasal verbs";
        if (t.startsWith("Verbo")) return "Verbos";
        switch (t) {
            case "Sustantivo": return "Sustantivos";
            case "Adjetivo": return "Adjetivos";
            case "Adverbio": return "Adverbios";
            case "Preposición": return "Preposiciones";
            case "Conjunción": return "Conjunciones";
            case "Pronombre": return "Pronombres";
            case "Determinante": return "Determinantes";
            case "Número": return "Números";
            case "Exclamación": return "Exclamaciones";
            case "Expresión": return "Expresiones";
            case "Frase": return "Frases";
            case "Prefijo": return "Prefijos y sufijos";
            default: return "Sin tipo";
        }
    }
}
