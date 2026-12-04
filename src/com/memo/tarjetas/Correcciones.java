package com.memo.tarjetas;

/**
 * Erratas de los mazos de David, corregidas en su sitio. Solo se toca el campo si sigue
 * diciendo exactamente lo de antes, así que una edición suya nunca se pisa.
 */
public class Correcciones {

    // {nota, campo, antes, después}
    static final Object[][] LISTA = {
            // Alemán
            {1754499210126L, 1, "dias de la semana", "días de la semana"},
            {1754499210379L, 1, "por la tarde (despues de comer)", "por la tarde (después de comer)"},
            {1754499211675L, 1, "VERDADERO", "verdadero"},
            {1754499211924L, 1, "la nostalgia / el &quot;añorar el hogar&quot;", "la nostalgia / añorar el hogar"},
            {1754499211944L, 1, "Excursiones", "las excursiones"},
            {1754499291020L, 0, "der Sieger,", "der Sieger, -"},
            {1754499291020L, 1, "el ganador, ____", "el ganador"},
            {1754499291033L, 0, "der Schatten,", "der Schatten, -"},
            {1754499291033L, 1, "la sombra,", "la sombra"},
            {1754499291072L, 0, "die Familienleben", "das Familienleben"},
            {1754499291072L, 1, "Vida familiar", "la vida familiar"},
            // Inglés
            {1708345065533L, 2, "PRIMERA IMPRESSION", "PRIMERA IMPRESIÓN"},
            {1708345065534L, 2, "HABLAMOS ATRAVES DE", "HABLAMOS A TRAVÉS DE"},
            {1708345065546L, 3, "ADJECTIVE", "NOUN"},
            {1708514400727L, 4, "CREEME", "CRÉEME"},
            {1708514401843L, 4, "CREEME", "CRÉEME"},
            {1708514401430L, 4, "DE LO CONTRARIO / LO CONTRATIO", "DE LO CONTRARIO"},
            {1708514402097L, 4, "ESTAR COMPLETAMENTE EN CONTRAR DE QUE", "ESTAR COMPLETAMENTE EN CONTRA DE QUE"},
            {1708514402311L, 4, "TENDRAS QUE", "TENDRÁS QUE"},
            {1709915723753L, 2, "ABSTENICO", "ABSTEMIO"},
            {1712757704046L, 3, "VERN", "VERB"},
            {1712757691161L, 2, "ESPECTÁCULOS", "GAFAS"},
    };

    /** Devuelve cuántos campos ha corregido. */
    public static int aplica(Col col) {
        int n = 0;
        if (col.db == null) return 0;
        for (Object[] c : LISTA) {
            long nid = (Long) c[0];
            int i = (Integer) c[1];
            try {
                String[] f = col.campos(nid);
                if (f == null || i >= f.length || !f[i].trim().equals(c[2])) continue;
                f[i] = (String) c[3];
                col.guardaCampos(nid, f);
                n++;
            } catch (Exception e) { /* esa nota no está */ }
        }
        return n;
    }
}
