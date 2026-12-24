package com.memo.tarjetas;

import java.util.ArrayList;
import java.util.List;

/**
 * Baremo de Schreiben de cada examen, nivel y Teil. Gemini solo elige el escalón de cada criterio; los puntos y las
 * reglas de «cero puntos» los pone la app. Las descripciones son un resumen propio de los criterios publicados en los
 * modelos de examen: Goethe A1 (Start Deutsch 1), A2, B1, B2 y C1 (modular); telc A1/A2 (Start Deutsch), B1 (Zertifikat
 * Deutsch), B2 y C1 Hochschule. El reparto de puntos de Goethe B1–C1 por Teil se ha contrastado con fuentes no oficiales.
 */
final class Baremo {
    static final class Criterio {
        /** id en el JSON; nombre en pantalla (el alemán es el que sale en el examen). */
        final String id, nombre;
        /** {escalón, qué significa}, del mejor al peor, y sus puntos. */
        final String[][] escalones;
        final float[] puntos;
        /** Con el escalón más bajo aquí, todo el texto vale 0. */
        final boolean anula;
        Criterio(String id, String nombre, boolean anula, float[] puntos, String[][] escalones) {
            this.id = id; this.nombre = nombre; this.anula = anula; this.puntos = puntos; this.escalones = escalones;
        }
        float puntos(String escalon) {
            for (int i = 0; i < escalones.length; i++) if (escalones[i][0].equals(escalon)) return puntos[i];
            return -1;
        }
        String peor() { return escalones[escalones.length - 1][0]; }
    }

    final String nombre;
    final List<Criterio> criterios = new ArrayList<>();
    /** Particularidades que Gemini debe tener en cuenta. */
    String notas = "";
    /** Palabras por debajo de las cuales el primer criterio cae al escalón más bajo (0 = sin regla). */
    int minimo;
    /** Un texto que no trata del tema vale 0 entero. */
    boolean temaAnula;

    private Baremo(String nombre) { this.nombre = nombre; }

    float maximo() { float s = 0; for (Criterio c : criterios) s += c.puntos[0]; return s; }

    /** teil empieza en 1. */
    static Baremo de(Examen.Modelo m, int teil, Examen.Escribir w) {
        if (m.examen.startsWith("telc")) switch (m.nivel) {
            case "A1": return inicial("telc Deutsch A1", w);
            case "A2": return inicial("telc Deutsch A2", w);
            case "B1": return telcB1();
            case "B2": return telcB2();
            default: return telcC1();
        }
        switch (m.nivel) {
            case "A1": return inicial("Goethe-Zertifikat A1", w);
            case "A2": return goetheA2(w);
            default: return goethe(m.nivel, teil, w);
        }
    }

    static float[] p(float... x) { return x; }

    /** Start Deutsch 1 y 2 (Goethe A1, telc A1 y A2): tres puntos de contenido de 3 y la forma, 1. */
    static Baremo inicial(String nombre, Examen.Escribir w) {
        Baremo b = new Baremo(nombre);
        String[][] punto = {{"completo", "resuelto del todo y se entiende"}, {"parcial", "resuelto solo en parte, por fallos de lengua o de contenido"}, {"no", "no resuelto o no se entiende"}};
        int n = w.puntos == null ? 0 : w.puntos.length;
        for (int i = 1; i <= 3; i++)
            b.criterios.add(new Criterio("punto" + i, n == 3 ? w.puntos[i - 1] : "Punto " + i, false, p(3, 1.5f, 0), punto));
        b.criterios.add(new Criterio("forma", "Forma de carta o mensaje", false, p(1, 0.5f, 0), new String[][]{
            {"adecuada", "saludo, despedida y tratamiento propios del tipo de texto"}, {"mejorable", "fórmulas poco habituales o falta alguna, por ejemplo el saludo"}, {"falta", "ninguna fórmula propia del tipo de texto"}}));
        b.notas = "La ortografía y la gramática solo bajan la puntuación si dificultan entender el texto; aun así, apunta todos los errores en la lista de errores."
            + (n == 3 ? " punto1, punto2 y punto3 son los puntos de la tarea, en su orden." : n > 3 ? " El alumno elige tres de los puntos: punto1, punto2 y punto3 son los tres que mejor haya tratado, y no se le baja por dejar el otro." : "");
        return b;
    }

    static Baremo goetheA2(Examen.Escribir w) {
        Baremo b = new Baremo("Goethe-Zertifikat A2");
        float[] q = p(5, 3.5f, 2, 0.5f, 0);
        b.criterios.add(new Criterio("erfuellung", "Aufgabenerfüllung · cumplir la tarea", true, q, new String[][]{
            {"A", "los tres puntos tratados de forma adecuada en contenido y extensión, y tono adecuado a la situación y a la persona"},
            {"B", "dos puntos adecuados, o tono en general adecuado"},
            {"C", "un punto adecuado y otros a medias, o tono adecuado solo en parte"},
            {"D", "solo algún punto y a medias, o tono apenas adecuado"},
            {"E", "menos de la mitad de las palabras pedidas, tema equivocado o tono inadecuado en todo el texto"}}));
        b.criterios.add(new Criterio("sprache", "Sprache · lengua", false, q, new String[][]{
            {"A", "conectores, vocabulario y estructuras variados y adecuados al nivel; los fallos no estorban para entender"},
            {"B", "en su mayoría adecuados; varios fallos que no estorban para entender"},
            {"C", "adecuados en parte; los fallos estorban a veces para entender"},
            {"D", "apenas adecuados; los fallos estorban mucho para entender"},
            {"E", "inadecuados en todo el texto"}}));
        b.minimo = w.min / 2;
        b.temaAnula = true;
        return b;
    }

    /** Goethe B1, B2 y C1: los mismos cuatro criterios con distinto peso en cada Teil. */
    static Baremo goethe(String nivel, int teil, Examen.Escribir w) {
        Baremo b = new Baremo("Goethe-Zertifikat " + nivel);
        float e = 10, k = 10, wo = 10, st = 10;
        int pedidas = w.min;
        if (nivel.equals("B1")) {
            pedidas = teil == 3 ? 40 : 80;
            if (teil == 3) { e = k = 4; wo = st = 6; }
        } else {
            boolean b2 = nivel.equals("B2");
            pedidas = teil == 1 ? (b2 ? 150 : 230) : (b2 ? 100 : 120);
            if (teil == 1) { e = k = 14; wo = st = 16; }
        }
        b.criterios.add(new Criterio("erfuellung", "Erfüllung · cumplir la tarea", true, quintos(e), new String[][]{
            {"A", "todos los puntos tratados de forma adecuada en contenido y extensión; tipo de texto y tono adecuados"},
            {"B", "la mayoría de los puntos adecuados y el resto a medias; tono en general adecuado"},
            {"C", "algún punto adecuado y los demás a medias o vagos; tono adecuado solo en parte"},
            {"D", "apenas se reconocen los puntos; tono apenas adecuado"},
            {"E", "menos de la mitad de las palabras pedidas, tema equivocado o texto inadecuado en conjunto"}}));
        b.criterios.add(new Criterio("kohaerenz", "Kohärenz · orden y conectores", false, quintos(k), new String[][]{
            {"A", "estructura (introducción, orden, cierre) y unión de frases adecuadas y eficaces en todo el texto"},
            {"B", "adecuadas en su mayor parte"}, {"C", "adecuadas en parte"}, {"D", "apenas adecuadas"}, {"E", "inadecuadas en todo el texto"}}));
        b.criterios.add(new Criterio("wortschatz", "Wortschatz · vocabulario", false, quintos(wo), new String[][]{
            {"A", "variado para el nivel; algún fallo suelto que no estorba para entender"},
            {"B", "adecuado en su mayor parte; varios fallos que no estorban para entender"},
            {"C", "adecuado en parte o limitado; los fallos estorban a veces"},
            {"D", "apenas adecuado; los fallos estorban mucho"}, {"E", "inadecuado en todo el texto"}}));
        b.criterios.add(new Criterio("strukturen", "Strukturen · gramática y ortografía", false, quintos(st), new String[][]{
            {"A", "variadas para el nivel (formas, orden de la frase, ortografía); algún fallo suelto que no estorba para entender"},
            {"B", "adecuadas en su mayor parte; varios fallos que no estorban para entender"},
            {"C", "adecuadas en parte o limitadas; los fallos estorban a veces"},
            {"D", "apenas adecuadas; los fallos estorban mucho"}, {"E", "inadecuadas en todo el texto"}}));
        b.minimo = pedidas / 2;
        b.temaAnula = true;
        return b;
    }

    static float[] quintos(float max) { return p(max, max * 0.75f, max * 0.5f, max * 0.25f, 0); }

    static Baremo telcB1() {
        Baremo b = new Baremo("telc Deutsch B1");
        float[] q = p(15, 9, 3, 0);   // 5, 3, 1 y 0, por 3
        b.criterios.add(new Criterio("leitpunkte", "Leitpunkte · puntos de la tarea", true, q, new String[][]{
            {"A", "los cuatro puntos tratados de forma adecuada"}, {"B", "tres puntos adecuados"}, {"C", "dos puntos adecuados"}, {"D", "uno o ninguno"}}));
        b.criterios.add(gestaltung(q));
        b.criterios.add(new Criterio("richtigkeit", "Formale Richtigkeit · corrección", true, q, new String[][]{
            {"A", "sin errores o alguno suelto (orden de la frase, formas, ortografía)"}, {"B", "errores que no impiden entender"},
            {"C", "errores en sitios clave que dificultan mucho entender"}, {"D", "tantos errores que apenas se entiende"}}));
        return b;
    }

    static Baremo telcB2() {
        Baremo b = new Baremo("telc Deutsch B2");
        float[] q = p(15, 9, 3, 0);
        b.criterios.add(new Criterio("schreibanlass", "Schreibanlass · responder al encargo", false, q, new String[][]{
            {"A", "tipo de texto, tono y contenido del todo adecuados"}, {"B", "en general adecuados"}, {"C", "apenas aceptables"}, {"D", "insuficientes en conjunto"}}));
        b.criterios.add(gestaltung(q));
        b.criterios.add(new Criterio("richtigkeit", "Formale Richtigkeit · corrección", false, q, new String[][]{
            {"A", "sin errores o alguno suelto (orden de la frase, formas, ortografía)"}, {"B", "pocos errores, que no estorban en una primera lectura"},
            {"C", "errores que obligan a releer y ponen en peligro el propósito del texto"}, {"D", "tantos errores que el texto no cumple su propósito"}}));
        b.notas = "Bastan tres de los puntos, o dos y un aspecto propio: no bajes la puntuación por dejar los demás.";
        return b;
    }

    static Criterio gestaltung(float[] q) {
        return new Criterio("gestaltung", "Kommunikative Gestaltung · organización y estilo", false, q, new String[][]{
            {"A", "orden, unión de frases, expresión y tono (con saludo y despedida) del todo adecuados"}, {"B", "en general adecuados"}, {"C", "apenas aceptables"}, {"D", "insuficientes en conjunto"}});
    }

    static Baremo telcC1() {
        Baremo b = new Baremo("telc Deutsch C1 Hochschule");
        float[] q = p(12, 8, 4, 0);
        String[] id = {"aufgabe", "korrektheit", "repertoire", "gestaltung"};
        String[] n = {"Aufgabengerechtheit · cumplir la tarea", "Korrektheit · corrección", "Repertoire · riqueza de lengua", "Kommunikative Gestaltung · organización"};
        String[] que = {"cubre el tema con hilo claro y postura crítica", "formas, orden de la frase y ortografía casi sin errores, salvo alguno en frases complejas",
            "vocabulario amplio y preciso y frases complejas donde conviene", "texto bien estructurado, con conectores, pronombres y tiempos bien usados"};
        for (int i = 0; i < 4; i++) b.criterios.add(new Criterio(id[i], n[i], false, q, new String[][]{
            {"A", que[i] + ": en todo el texto"}, {"B", "lo mismo, en su mayor parte"}, {"C", "lo mismo, solo en parte"}, {"D", "lo mismo, casi nunca o nunca"}}));
        b.temaAnula = true;
        return b;
    }

    /** El baremo escrito para Gemini. */
    String texto() {
        StringBuilder sb = new StringBuilder();
        for (Criterio c : criterios) {
            sb.append("- ").append(c.id).append(" (").append(c.nombre).append("): ");
            for (int i = 0; i < c.escalones.length; i++) sb.append(i > 0 ? "; " : "").append(c.escalones[i][0]).append(" = ").append(c.escalones[i][1]);
            sb.append(".\n");
        }
        return sb.append(notas).toString().trim();
    }

    /** 3,5 · 10 */
    static String num(double x) {
        return x == Math.rint(x) ? String.valueOf((long) x) : String.valueOf(Math.round(x * 100) / 100.0).replace('.', ',');
    }
}
