package com.memo.tarjetas;

import android.graphics.Typeface;
import android.text.SpannableStringBuilder;
import android.text.Spanned;
import android.text.style.LeadingMarginSpan;
import android.text.style.StyleSpan;
import android.text.style.TabStopSpan;
import android.widget.TextView;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Da forma a los textos de los exámenes, que en examenes.json son texto seguido: títulos y rótulos en negrita, listas a)…
 * con sangría, el número de cada hueco pegado a su raya y sin renglones en blanco de más. No cambia ninguna palabra.
 */
class FormatoExamen {
    private static final Pattern HUECO = Pattern.compile("\\((\\d+)\\)[ \u00a0]_{2,}");
    /** «a  Café Mondschein», «a · Miriam, 38», «20 · Lena, 16», «Beispiel · Markus, 42», «§ 4 Fahrräder», «3. Gepäck». */
    private static final Pattern ROTULO = Pattern.compile("([a-zA-Z]|\\d{1,2}|Beispiel)( ·|  ) *\\S.*|§ .*|\\d{1,2}\\. \\S.*");
    /** «a  Trotzdem ist das Camp…»: letra de una lista. */
    private static final Pattern LETRA = Pattern.compile("[a-z]  +(?=\\S)");
    /** Directorios: «3. OG   Standesamt», «Erdgeschoss: Bürgerbüro». */
    private static final Pattern PLANTA = Pattern.compile("(?:\\d\\. (?:OG|UG|Stock)|[EU]G|KG|DG)(?:   +|: )|(?:Erd|Unter|Ober|Dach|Kellere?)geschoss: |\\d\\. (?:Stock|Etage|Obergeschoss): ");
    /** Caja de palabras: «a ALLERDINGS   b BEVOR   c DAFÜR». */
    private static final Pattern CAJA = Pattern.compile("a \\S+(?: \\S+)*   +b \\S.*", Pattern.DOTALL);

    /** Pone en t el texto con su formato. */
    static void pon(TextView t, String s) { t.setText(forma(t, s)); }

    static CharSequence forma(TextView t, String s) {
        SpannableStringBuilder b = new SpannableStringBuilder();
        String[] ps = HUECO.matcher(s.trim()).replaceAll("($1)\u00a0___").split("\\n[ \\t]*\\n\\s*");
        boolean trasTexto = true;   // al principio, o detrás de «Text 1»: ahí va el título
        for (String p : ps) {
            if (b.length() > 0) b.append("\n\n");
            boolean antes = trasTexto;
            trasTexto = false;
            if (CAJA.matcher(p).matches()) { caja(b, p); trasTexto = antes; continue; }
            if (p.startsWith("Von: ") && p.contains(" · An: ")) p = p.replace(" · An: ", "\nAn: ").replace(" · Betreff: ", "\nBetreff: ");
            String[] ls = p.split("\\n");
            int letras = 0;
            for (String l : ls) if (LETRA.matcher(l).lookingAt()) letras++;
            if (letras > 1) trasTexto = antes;   // las opciones van delante del texto: el título viene después
            for (int i = 0; i < ls.length; i++) {
                if (i > 0) b.append('\n');
                String l = ls[i].replace(" …", "\u00a0…");
                int a = b.length();
                Matcher letra = LETRA.matcher(l), planta = PLANTA.matcher(l);
                boolean unico = ls.length == 1, primero = i == 0, lista = letra.lookingAt() && (unico || letras > 1 || i > 0), dePlanta = planta.lookingAt();
                // Con tabulador: todos los textos de la lista empiezan en el mismo sitio, sea la letra ancha (m) o estrecha (i).
                b.append(lista ? l.charAt(0) + "\t" + l.substring(letra.end()) : dePlanta ? l.replaceFirst("   +", "\t").replace(" · ", "\u00a0· ") : l);
                if (l.matches("Text \\d+( ·.*)?")) { negrita(b, a, b.length()); if (unico) trasTexto = l.indexOf('·') < 0; }
                else if (l.matches("Überschriften|Aussagen") || primero && !unico && l.matches("\\d{1,2}|[a-z]")) negrita(b, a, b.length());
                else if (primero && l.matches("Teil \\d+\\b.*") && !unico) negrita(b, a, b.length());   // transcripción: «Teil 3 · Text 14»
                else if (l.matches("(Von|An|Betreff|Mujer|Hombre): .*")) negrita(b, a, a + l.indexOf(':') + 1);
                else if (dePlanta) {
                    int tab = b.toString().indexOf('\t', a), w = tab < 0 ? UI.dp(t.getContext(), 16) : mide(t, "3. OG    ");   // «3. OG» en su columna y las oficinas en otra
                    negrita(b, a, tab < 0 ? a + planta.end() : tab + 1);
                    if (tab >= 0) b.setSpan(new TabStopSpan.Standard(w), a, b.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    sangria(b, a, b.length(), 0, w);
                }
                else if (lista) {
                    int w = mide(t, "m  ");
                    negrita(b, a, a + 2);
                    b.setSpan(new TabStopSpan.Standard(w), a, b.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    sangria(b, a, b.length(), 0, w);
                }
                else if (primero && !unico && l.length() <= 90 && ROTULO.matcher(l).matches()) negrita(b, a, b.length());
                else if (primero && unico && antes && titulo(l)) negrita(b, a, b.length());
            }
        }
        // «(7) ___»: el número no se separa de su raya al cambiar de renglón.
        Matcher h = HUECO.matcher(b.toString());
        while (h.find()) negrita(b, h.start(), h.end(1) + 1);
        return b;
    }

    /** Un título va solo en su párrafo y no acaba como una frase ni como un saludo. */
    static boolean titulo(String l) {
        return l.length() <= 90 && !l.matches("(?s).*[.,:;!…]") && !l.contains("___") && !l.startsWith("„")
                && !l.matches("(Liebe|Lieber|Hallo|Hi|Sehr geehrte|Sehr geehrter|Guten Tag)\\b.*");
    }

    /** Las palabras para elegir, cada una con su letra, pegada a ella: así ninguna letra se queda sola al final del renglón. */
    private static void caja(SpannableStringBuilder b, String p) {
        String[] x = p.trim().split("\\s{2,}|\\n");
        for (int i = 0; i < x.length; i++) {
            if (i > 0) b.append("    ");
            int a = b.length();
            b.append(x[i].replace(' ', '\u00a0'));
            negrita(b, a, a + 1);
        }
    }

    static void negrita(SpannableStringBuilder b, int a, int z) { b.setSpan(new StyleSpan(Typeface.BOLD), a, z, Spanned.SPAN_EXCLUSIVE_EXCLUSIVE); }

    static void sangria(SpannableStringBuilder b, int a, int z, int primera, int resto) { b.setSpan(new LeadingMarginSpan.Standard(primera, resto), a, z, Spanned.SPAN_EXCLUSIVE_EXCLUSIVE); }

    static int mide(TextView t, String s) { return Math.round(t.getPaint().measureText(s)); }

    /** «12   Was kauft der Mann?»: si ocupa varios renglones, todos empiezan donde la primera palabra, no debajo del número. */
    static void colgado(TextView t, String marca, String texto) {
        SpannableStringBuilder b = new SpannableStringBuilder(marca).append(texto.replace(" …", "\u00a0…"));
        int w = mide(t, marca), a = 0;
        for (int i = 0; i <= b.length(); i++) if (i == b.length() || b.charAt(i) == '\n') {
            if (i > a) sangria(b, a, i, a == 0 ? 0 : w, w);
            a = i + 1;
        }
        t.setText(b);
    }
}
