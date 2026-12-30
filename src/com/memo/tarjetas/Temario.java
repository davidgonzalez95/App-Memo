package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.graphics.Typeface;
import android.text.SpannableStringBuilder;
import android.text.Spanned;
import android.text.style.ForegroundColorSpan;
import android.text.style.StyleSpan;
import android.text.style.TypefaceSpan;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.InputStream;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/**
 * Temarios por días (Gramática › Por días): la gramática alemana y Databricks, un día por hoja.
 * Los datos salen de los PDF de David con herramientas/temario/construye.py y van en
 * res/raw/temario_de.json y res/raw/temario_db.json. Cada día: fecha (f), grupo (g: «Kap. 1»,
 * «3.2»…), tema (t), subtítulo (s), bloques (b) y soluciones (sol).
 * Bloques: p (párrafo), h (titulillo), li (punto de lista), tabla (filas), codigo, aviso y nota
 * (caja con párrafos; nota lleva etiqueta «Examen»), img (dibujo en res/drawable-nodpi).
 * Dentro del texto: \u0001 abre/cierra negrita, \u0002 cursiva, \u0003 código.
 * Lo leído se guarda en el ajuste «temarioLeido» (f|t separados por \n).
 */
public class Temario {

    public static final String[] IDS = {"de", "db"};
    public static final String[] NOMBRES = {"Alemán", "Databricks"};

    public static class Dia {
        public String f, g, t, s, clave, id, tid;
        public JSONArray b, sol;
        public int nej;                        // ejercicios del día (10 × 10 frases)
        public String[] rel = new String[0];   // temas de Gramática › Temas relacionados
        public int anio, mes, dia;
        public String resumen;
    }

    static final java.util.Map<String, List<Dia>> cache = new java.util.HashMap<>();

    public static synchronized List<Dia> dias(Context c, String id) {
        List<Dia> l = cache.get(id);
        if (l != null) return l;
        l = new ArrayList<>();
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("temario_" + id, "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            in.close();
            JSONArray a = new JSONObject(new String(bo.toByteArray(), "UTF-8")).getJSONArray("dias");
            for (int i = 0; i < a.length(); i++) {
                JSONObject o = a.getJSONObject(i);
                Dia d = new Dia();
                d.f = o.getString("f");
                d.g = o.optString("g");
                d.t = o.getString("t");
                d.s = o.optString("s");
                d.b = o.getJSONArray("b");
                d.sol = o.optJSONArray("sol");
                d.clave = id + ":" + d.f + "|" + d.t;
                d.tid = id;
                d.id = o.optString("id", d.f);
                d.nej = o.optInt("nej", 0);
                JSONArray r = o.optJSONArray("rel");
                if (r != null) { d.rel = new String[r.length()]; for (int k = 0; k < r.length(); k++) d.rel[k] = r.getString(k); }
                String[] p = d.f.split("-");
                d.anio = Integer.parseInt(p[0]);
                d.mes = Integer.parseInt(p[1]);
                d.dia = Integer.parseInt(p[2]);
                d.resumen = resumen(d);
                l.add(d);
            }
        } catch (Exception e) { /* sin temario */ }
        cache.put(id, l);
        return l;
    }

    /** La primera frase del primer párrafo, sin marcas: lo que se ve debajo del título en la lista. */
    static String resumen(Dia d) {
        for (int i = 0; i < d.b.length(); i++) {
            JSONObject o = d.b.optJSONObject(i);
            if (o == null) continue;
            String tipo = o.optString("t");
            if (!tipo.equals("p")) continue;
            String x = plano(o.optString("x"));
            int k = x.indexOf(". ");
            if (k > 20) x = x.substring(0, k + 1);
            return x;
        }
        return d.s;
    }

    static String plano(String x) { return x.replace("\u0001", "").replace("\u0002", "").replace("\u0003", ""); }

    // ---------------- Leído ----------------

    public static Set<String> leidos(Ajustes aj) {
        Set<String> s = new HashSet<>();
        for (String k : aj.texto("temarioLeido", "").split("\n")) if (!k.isEmpty()) s.add(k);
        return s;
    }

    public static void marca(Ajustes aj, String clave, boolean leido) {
        Set<String> s = leidos(aj);
        if (leido) s.add(clave); else s.remove(clave);
        StringBuilder b = new StringBuilder();
        for (String k : s) b.append(k).append('\n');
        aj.pon("temarioLeido", b.toString());
    }

    // ---------------- Fechas ----------------

    static final String[] MESES = {"ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"};
    static final String[] SEMANA = {"dom", "lun", "mar", "mié", "jue", "vie", "sáb"};

    public static Calendar cal(Dia d) {
        Calendar c = Calendar.getInstance();
        c.clear();
        c.set(d.anio, d.mes - 1, d.dia);
        return c;
    }

    public static boolean esHoy(Dia d) {
        Calendar h = Calendar.getInstance();
        return h.get(Calendar.YEAR) == d.anio && h.get(Calendar.MONTH) == d.mes - 1 && h.get(Calendar.DAY_OF_MONTH) == d.dia;
    }

    public static boolean futuro(Dia d) {
        Calendar h = Calendar.getInstance();
        Calendar c = cal(d);
        return c.get(Calendar.YEAR) * 400 + c.get(Calendar.DAY_OF_YEAR) > h.get(Calendar.YEAR) * 400 + h.get(Calendar.DAY_OF_YEAR);
    }

    /** «LUN 19 OCT · KAP. 1» */
    public static String rango(Dia d) {
        String r = SEMANA[cal(d).get(Calendar.DAY_OF_WEEK) - 1] + " " + d.dia + " " + MESES[d.mes - 1];
        if (!d.g.isEmpty()) r += " \u00b7 " + d.g;
        return r.toUpperCase(new Locale("es", "ES"));
    }

    /** Lunes de la semana del día (para agrupar la lista por semanas). */
    public static String semana(Dia d) {
        Calendar c = cal(d);
        int dow = (c.get(Calendar.DAY_OF_WEEK) + 5) % 7;   // lunes = 0
        c.add(Calendar.DAY_OF_MONTH, -dow);
        return "Semana del " + c.get(Calendar.DAY_OF_MONTH) + " " + MESES[c.get(Calendar.MONTH)];
    }

    // ---------------- Texto con marcas ----------------

    public static CharSequence rico(Context c, String x) {
        x = parejas(x);
        SpannableStringBuilder sb = new SpannableStringBuilder();
        int bIni = -1, iIni = -1, cIni = -1;
        for (int k = 0; k < x.length(); k++) {
            char ch = x.charAt(k);
            if (ch == '\u0001') {
                if (bIni < 0) bIni = sb.length();
                else { if (sb.length() > bIni) sb.setSpan(new StyleSpan(Typeface.BOLD), bIni, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE); bIni = -1; }
            } else if (ch == '\u0002') {
                if (iIni < 0) iIni = sb.length();
                else { if (sb.length() > iIni) sb.setSpan(new StyleSpan(Typeface.ITALIC), iIni, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE); iIni = -1; }
            } else if (ch == '\u0003') {
                if (cIni < 0) cIni = sb.length();
                else {
                    if (sb.length() > cIni) mono(sb, cIni, acento());
                    cIni = -1;
                }
            } else sb.append(ch);
        }
        return sb;
    }

    /** Código dentro de una frase: letra de máquina en su color, sin fondo (al partirse la línea, el fondo quedaba cortado). */
    static void mono(SpannableStringBuilder sb, int ini, int color) {
        sb.setSpan(new TypefaceSpan("monospace"), ini, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        sb.setSpan(new android.text.style.RelativeSizeSpan(0.92f), ini, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        sb.setSpan(new ForegroundColorSpan(color), ini, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
    }

    static final java.util.regex.Pattern PAREJA = java.util.regex.Pattern.compile("(?<=^|[·,(] )([^\\s·,()]{1,11}) → ([^\\s·,()]{1,11})(?=$| ·|[,.)])");

    /** «du → dich» no se parte entre dos líneas. */
    static String parejas(String x) { return x.indexOf('→') < 0 ? x : PAREJA.matcher(x).replaceAll("$1\u00A0→\u00A0$2"); }

    /** ¿Todo el texto en negrita? Entonces es un titulillo. */
    static boolean todoNegrita(String x) {
        return x.length() > 2 && x.charAt(0) == '\u0001' && x.charAt(x.length() - 1) == '\u0001' && x.indexOf('\u0001', 1) == x.length() - 1;
    }

    // ---------------- Pintar un día ----------------

    /** Pinta los bloques de un día (o de sus soluciones) en la columna. */
    /** Color del día que se está pintando (titulillos, cajas, código); por defecto el verde de Memo. */
    static int acento = 0;
    /** Letra de los párrafos y listas: 15,5 en la hoja del día; en las tarjetas, la de la respuesta. */
    static float letra = 15.5f;
    static int acento() { return acento != 0 ? acento : UI.VERDE; }

    public static void pinta(Activity a, LinearLayout caja, JSONArray bl, int color) {
        acento = color;
        try { pinta(a, caja, bl); } finally { acento = 0; }
    }

    /** Los bloques del día en el reverso de una tarjeta, con la letra de la respuesta. */
    static void pintaTarjeta(Activity a, LinearLayout caja, JSONArray bl, int color, float sp) {
        letra = sp;
        try { pinta(a, caja, bl, color); } finally { letra = 15.5f; }
    }

    public static void pinta(Activity a, LinearLayout caja, JSONArray bl) {
        boolean primero = true;
        for (int i = 0; i < bl.length(); i++) {
            JSONObject o = bl.optJSONObject(i);
            if (o == null) continue;
            String t = o.optString("t");
            View v;
            int arriba = 10;
            String x = o.optString("x");
            if (t.equals("h") || (t.equals("p") && todoNegrita(x))) {
                TextView tv = UI.texto(a, plano(x).toUpperCase(new Locale("es", "ES")), 11.5f, acento());
                tv.setLetterSpacing(0.08f);
                tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                v = tv;
                arriba = primero ? 14 : 26;
            } else if (t.equals("p")) {
                TextView tv = UI.texto(a, "", letra, UI.TINTA);
                tv.setText(rico(a, x));
                tv.setLineSpacing(UI.dp(a, 5), 1.1f);
                v = tv;
            } else if (t.equals("li")) {
                v = punto(a, x);
                arriba = letra > 15.5f ? primero ? 18 : 12 : 6;
            } else if (t.equals("tabla")) {
                v = letra > 15.5f ? tablaTarjeta(a, o.optJSONArray("filas")) : tabla(a, o.optJSONArray("filas"));
                arriba = 14;
            } else if (t.equals("codigo")) {
                v = codigo(a, x);
                arriba = 12;
            } else if (t.equals("aviso") || t.equals("nota")) {
                v = caja(a, o.optString("et", ""), o.optJSONArray("b"));
                arriba = 16;
            } else if (t.equals("img")) {
                int id = a.getResources().getIdentifier("temario_dibujo_p" + o.optInt("pag"), "drawable", a.getPackageName());
                if (id == 0) continue;
                ImageView im = new ImageView(a);
                im.setImageResource(id);
                im.setAdjustViewBounds(true);
                im.setBackground(UI.redondo(android.graphics.Color.WHITE, 12, a));
                im.setPadding(UI.dp(a, 6), UI.dp(a, 8), UI.dp(a, 6), UI.dp(a, 8));
                v = im;
                arriba = 14;
            } else continue;
            caja.addView(v);
            UI.margen(v, a, 0, arriba, 0, 0);
            if (!(v instanceof TextView)) {
                LinearLayout.LayoutParams lp = (LinearLayout.LayoutParams) v.getLayoutParams();
                lp.width = ViewGroup.LayoutParams.MATCH_PARENT;
                v.setLayoutParams(lp);
            }
            primero = false;
        }
    }

    static final java.util.regex.Pattern MARCA = java.util.regex.Pattern.compile("^(•|[a-zA-Z]\\)|\\d+\\.|\\d+\\)|[A-D]\\))\\s+");

    /** Punto de lista: la marca (•, a), 1., A)…) en su columna y el texto con sangría. */
    static View punto(Activity a, String x) {
        String p = plano(x);
        java.util.regex.Matcher m = MARCA.matcher(p);
        String marca = "";
        String resto = x;
        if (m.find()) {
            marca = m.group(1);
            // quita la marca del texto con sus marcas de estilo (que pueden ir delante)
            int quitar = m.end(), k = 0, vistos = 0;
            StringBuilder antes = new StringBuilder();
            while (k < x.length() && vistos < quitar) {
                char ch = x.charAt(k);
                if (ch <= '\u0003') antes.append(ch); else vistos++;
                k++;
            }
            resto = antes + x.substring(k);
        }
        boolean negrita = resto.startsWith("\u0001\u0001");
        if (negrita) resto = resto.substring(2);
        LinearLayout f = UI.fila(a);
        f.setGravity(Gravity.TOP);
        TextView mk = UI.texto(a, marca.equals("•") ? "\u2022" : marca, letra, marca.equals("•") ? acento() : UI.GRIS);
        if (marca.length() > 1) mk.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        f.addView(mk, new LinearLayout.LayoutParams(UI.dp(a, marca.length() > 2 ? 30 : 24), ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView tv = UI.texto(a, "", letra, UI.TINTA);
        tv.setText(rico(a, resto));
        tv.setLineSpacing(UI.dp(a, 4), 1.1f);
        f.addView(tv, UI.lpPeso(1f));
        return f;
    }

    /**
     * Las líneas de código que no caben en `max` letras: el comentario del final baja a su propia línea, sin los
     * espacios que lo alineaban, y lo que siga sin caber se parte por un espacio, con sangría (y con su «--» o «#»
     * si es un comentario). Así no salta un «--» a un lado y su texto al otro.
     */
    static String encaja(String x, int max) {
        StringBuilder r = new StringBuilder();
        for (String l : x.split("\n", -1)) {
            if (l.length() > max) {
                java.util.regex.Matcher m = java.util.regex.Pattern.compile("^(\\s*)(\\S.*?)\\s+((?:--|#|→|←) .*)$").matcher(l);
                if (m.find() && !m.group(2).startsWith("--") && !m.group(2).startsWith("#")) {
                    parte(r, m.group(1) + m.group(2), max);
                    l = m.group(1) + m.group(3);
                }
            }
            parte(r, l, max);
        }
        return r.length() > 0 ? r.substring(0, r.length() - 1) : "";
    }

    private static void parte(StringBuilder r, String l, int max) {
        int s = 0;
        while (s < l.length() && l.charAt(s) == ' ') s++;
        String t = l.substring(s), marca = t.startsWith("-- ") ? "-- " : t.startsWith("# ") ? "# " : "";
        String sangria = l.substring(0, Math.min(s, max / 3)) + (marca.isEmpty() ? "    " : marca);
        while (l.length() > max) {
            int c = l.lastIndexOf(' ', max);
            int ini = 0;
            while (ini < l.length() && l.charAt(ini) == ' ') ini++;
            if (c <= ini + marca.length()) break;   // una palabra más larga que la línea: la parte el propio texto
            r.append(l.substring(0, c).replaceAll("\\s+$", "")).append('\n');
            l = sangria + l.substring(c + 1).trim();
        }
        r.append(l).append('\n');
    }

    /** Código sin deslizar de lado: la letra se encoge (12,5 → 11 sp) hasta que cabe la línea más larga; si aún no cabe, se parten las líneas (`encaja`).
     *  Los dibujos con líneas y las tablas en comentarios no se pueden partir: ahí la letra baja lo que haga falta, hasta 9. */
    static View codigo(Activity a, String x) {
        LinearLayout f = UI.fila(a);
        f.setBackground(UI.redondo(UI.PAPEL, 10, a));
        View barra = new View(a);
        barra.setBackgroundColor(acento());
        f.addView(barra, new LinearLayout.LayoutParams(UI.dp(a, 3), ViewGroup.LayoutParams.MATCH_PARENT));
        TextView tv = UI.texto(a, x, 12.5f, UI.TINTA);
        tv.setTypeface(Typeface.MONOSPACE);
        tv.setLineSpacing(UI.dp(a, 2), 1.05f);
        tv.setPadding(UI.dp(a, 12), UI.dp(a, 10), UI.dp(a, 12), UI.dp(a, 10));
        // Ancho libre: la pantalla menos los márgenes de la hoja o de la tarjeta, la raya y el relleno.
        float libre = Plataforma.anchoHoja(a) - UI.dp(a, 48 + 3 + 24);
        android.graphics.Paint pt = new android.graphics.Paint(tv.getPaint());
        float ancho = 0;
        for (String l : x.split("\n")) ancho = Math.max(ancho, pt.measureText(l));
        if (ancho > libre) {
            boolean dibujo = x.indexOf('│') >= 0 || x.indexOf('├') >= 0 || x.indexOf('─') >= 0 || x.contains(" | ");
            float sp = Math.max(dibujo ? 9f : 11f, 12.5f * libre / ancho * 0.995f);
            pt.setTextSize(tv.getPaint().getTextSize() * sp / 12.5f);
            tv.setText(encaja(x, Math.max(12, (int) (libre / pt.measureText("0")))));
            tv.setTextSize(sp * UI.ESCALA);
        }
        f.addView(tv, UI.lpPeso(1f));
        return f;
    }

    /** Caja de aviso («Trampa», «Apunta», «Respuestas») o nota («Examen»), como el «En corto» de Foco. */
    static View caja(Activity a, String etiqueta, JSONArray bl) {
        LinearLayout c = UI.columna(a);
        c.setBackground(UI.redondo(acento == 0 ? UI.VERDE_FONDO : suave(acento), 14, a));
        c.setPadding(UI.dp(a, 16), UI.dp(a, 12), UI.dp(a, 16), UI.dp(a, 14));
        boolean primero = true;
        if (etiqueta != null && !etiqueta.isEmpty() && !etiqueta.equals("null")) {
            c.addView(rotulo(a, etiqueta));
        }
        if (bl != null) for (int i = 0; i < bl.length(); i++) {
            JSONObject o = bl.optJSONObject(i);
            if (o == null) continue;
            String x = o.optString("x");
            // «**Trampa:** texto» → rótulo TRAMPA y el texto debajo.
            java.util.regex.Matcher m = java.util.regex.Pattern.compile("^\u0001([^\u0001]{1,25}?)[:.]\\s*\u0001\\s*").matcher(x);
            if (m.find()) {
                View r = rotulo(a, m.group(1));
                c.addView(r);
                if (!primero) UI.margen(r, a, 0, 12, 0, 0);
                x = x.substring(m.end());
            }
            TextView tv = UI.texto(a, "", 15, UI.TINTA);
            tv.setText(rico(a, x));
            tv.setLineSpacing(UI.dp(a, 4), 1.1f);
            c.addView(tv);
            UI.margen(tv, a, 0, 4, 0, 0);
            primero = false;
        }
        return c;
    }

    static TextView rotulo(Activity a, String t) {
        TextView e = UI.texto(a, t.toUpperCase(new Locale("es", "ES")), 10.5f, acento());
        e.setLetterSpacing(0.1f);
        e.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        return e;
    }

    /**
     * Tabla sin deslizar de lado: todas las columnas caben y el texto de cada celda se parte.
     * Fondo suave del color del día, cabecera en el color con raya debajo y, en las tablas de
     * declinación, la terminación resaltada cuando las palabras de una fila o columna comparten raíz.
     */
    static View tabla(Activity a, JSONArray filas) {
        int nc = 0, nf = filas.length();
        for (int i = 0; i < nf; i++) nc = Math.max(nc, filas.optJSONArray(i).length());
        String[][] cel = new String[nf][nc];
        for (int i = 0; i < nf; i++) for (int j = 0; j < nc; j++) {
            JSONArray fi = filas.optJSONArray(i);
            cel[i][j] = j < fi.length() ? fi.optString(j) : "";
        }
        // En una tarjeta, «palabra // traducción»: la segunda parte va debajo, en gris y más pequeña.
        String[][] sub = new String[nf][nc];
        int largo = 0;
        if (enTarjeta) for (int i = 0; i < nf; i++) for (int j = 0; j < nc; j++) {
            int q = cel[i][j].indexOf(" // ");
            if (q >= 0) { sub[i][j] = cel[i][j].substring(q + 4); cel[i][j] = cel[i][j].substring(0, q); largo = 99; }
            if (i > 0) largo = Math.max(largo, cel[i][j].length());
        }
        int[][] fin = terminaciones(cel);
        // En una tarjeta: ¿hay algo resaltado? Las marcas puestas a mano mandan sobre las terminaciones automáticas.
        boolean marcada = false, resaltada = false;
        if (enTarjeta) {
            for (int i = 1; i < nf; i++) for (int j = 1; j < nc; j++) {
                if (cel[i][j].indexOf('\u0001') >= 0) marcada = true;
                if (cel[i][j].indexOf('\u0003') >= 0 || fin[i][j] > 0) resaltada = true;
            }
            if (marcada) fin = new int[nf][nc];
            resaltada |= marcada;
            for (int i = 1; i < nf; i++) if (cel[i][0].indexOf('\u0003') >= 0) resaltada = true;
        }
        int ac = acento();
        LinearLayout caja = UI.columna(a);
        caja.setBackground(UI.redondo(suave(ac), 14, a));
        caja.setPadding(UI.dp(a, 8), UI.dp(a, 4), UI.dp(a, 8), UI.dp(a, 6));
        // Las tablas de dos columnas de una tarjeta (palabra y significado) tienen sitio para una letra mayor.
        // También las que llevan un dibujo por fila («[in]», ver DibujoLugar).
        boolean dibujos = false;
        for (int j = 0; j < nc && nf > 1; j++) dibujos |= DibujoLugar.es(cel[1][j]);
        final boolean lista = enTarjeta && (nc == 2 || dibujos);
        final float grande = largo > 44 ? 16f : 17f;   // con frases, algo menor que con palabras sueltas
        Rejilla tl = new Rejilla(a, nc, new Tam() { @Override public float sp(int f) { return lista ? (f == 0 ? 14f : grande) : f == 0 ? 13f : 14.5f; } });
        tl.lista = lista && nc == 2;
        int raya = mezcla(ac, suave(ac), 0.86f);
        for (int i = 0; i < nf; i++) {
            if (i > 1) tl.raya(raya, Math.max(1, UI.dp(a, 1)));
            TextView[] fila = new TextView[nc];
            for (int j = 0; j < nc; j++) {
                String x = cel[i][j];
                if (i > 0 && DibujoLugar.es(x)) { fila[j] = new DibujoLugar(a, x.substring(1, x.length() - 1), ac); continue; }
                TextView tv = UI.texto(a, "", i == 0 ? 13 : 14.5f, i == 0 ? ac : UI.TINTA);
                if (i == 0) {
                    tv.setText(plano(x));
                    tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
                } else if (x.length() > 2 && x.charAt(0) == '\u0001' && x.indexOf('\u0001', 1) == x.length() - 1) {
                    tv.setText(plano(x));
                    tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
                } else if (fin[i][j] > 0) {
                    SpannableStringBuilder sb = new SpannableStringBuilder(x);
                    sb.setSpan(new ForegroundColorSpan(ac), fin[i][j], x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    sb.setSpan(new StyleSpan(Typeface.BOLD), fin[i][j], x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    tv.setText(sb);
                } else tv.setText(rico(a, x));
                if (enTarjeta && i > 0) {
                    if (j == 0) { if (!resaltada || todoNegrita(x)) tv.setTextColor(ac); else if (x.indexOf('\u0001') >= 0) tv.setText(enColor(rico(a, x), ac)); }
                    else if (x.length() > 2 && x.charAt(0) == '\u0001' && x.indexOf('\u0001', 1) == x.length() - 1) tv.setTextColor(ac);
                    else if (x.indexOf('\u0001') >= 0) tv.setText(enColor(rico(a, x), ac));
                }
                if (sub[i][j] != null) {
                    SpannableStringBuilder sb = new SpannableStringBuilder(tv.getText()).append("\n");
                    int q = sb.length();
                    sb.append(plano(sub[i][j]));
                    // Letra normal aunque la celda vaya en negrita.
                    if (i == 0 || todoNegrita(x)) { sb.setSpan(new StyleSpan(Typeface.BOLD), 0, q, Spanned.SPAN_EXCLUSIVE_EXCLUSIVE); tv.setTypeface(Typeface.DEFAULT); }
                    sb.setSpan(new android.text.style.RelativeSizeSpan(0.88f), q, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    sb.setSpan(new ForegroundColorSpan(UI.GRIS), q, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    tv.setText(sb);
                }
                tv.setPadding(UI.dp(a, 5), UI.dp(a, 8), UI.dp(a, 5), UI.dp(a, 8));
                fila[j] = tv;
            }
            tl.fila(fila);
            if (i == 0) tl.raya(ac, UI.dp(a, 2));
        }
        caja.addView(tl, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return caja;
    }

    /** Las negritas, además, en color. */
    static CharSequence enColor(CharSequence x, int color) {
        SpannableStringBuilder sb = new SpannableStringBuilder(x);
        for (StyleSpan s : sb.getSpans(0, sb.length(), StyleSpan.class))
            if (s.getStyle() == Typeface.BOLD) sb.setSpan(new ForegroundColorSpan(color), sb.getSpanStart(s), sb.getSpanEnd(s), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        return sb;
    }

    static boolean enTarjeta;

    /**
     * La tabla de una tarjeta. Todas llevan el azul de la de sein y haben, sea cual sea el color del día (4.58), y
     * lo que hay que aprender (las negritas y las terminaciones) va en azul. Si no hay nada resaltado, la primera columna.
     */
    static View tablaTarjeta(Activity a, JSONArray filas) {
        int antes = acento;
        acento = legible(claro(android.graphics.Color.parseColor("#3A72D8")));
        enTarjeta = true;
        try { return tabla(a, filas); } finally { acento = antes; enTarjeta = false; }
    }

    interface Tam { float sp(int fila); }

    /**
     * Tabla que siempre cabe a lo ancho sin partir palabras: cada columna mide al menos su palabra más larga.
     * Si no caben todas, baja la letra de toda la tabla (hasta 9 sp); el sitio que sobra se reparte según
     * lo que ocupa cada columna en una sola línea, así las filas no se estiran.
     */
    static class Rejilla extends LinearLayout {
        final int nc;
        final Tam tam;
        final List<TextView[]> filas = new ArrayList<>();
        int anchoHecho = -1;
        boolean lista;       // tabla de dos columnas de una tarjeta
        float escala = 1f;   // letra mayor con una sola hoja (ordenador)

        Rejilla(Context c, int nc, Tam tam) {
            super(c);
            setOrientation(VERTICAL);
            this.nc = nc;
            this.tam = tam;
        }

        void raya(int color, int alto) {
            View l = new View(getContext());
            l.setBackgroundColor(color);
            addView(l, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, alto));
        }

        void fila(TextView[] f) {
            LinearLayout r = new LinearLayout(getContext());
            r.setOrientation(HORIZONTAL);
            for (TextView t : f) if (t instanceof DibujoLugar) r.setGravity(Gravity.CENTER_VERTICAL);
            for (TextView t : f) r.addView(t, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT));
            filas.add(f);
            addView(r, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }

        /** Ancho de la palabra más larga (min) y de todo el texto en una línea (nat) de cada columna, con la letra a escala k. */
        float[][] mide(float k) {
            float[] min = new float[nc], nat = new float[nc];
            android.text.TextPaint p = new android.text.TextPaint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            Typeface tf = Typeface.create("sans-serif-medium", Typeface.BOLD);
            for (int i = 0; i < filas.size(); i++) {
                p.setTextSize(android.util.TypedValue.applyDimension(android.util.TypedValue.COMPLEX_UNIT_SP, tam.sp(i) * k, getResources().getDisplayMetrics()));
                TextView[] f = filas.get(i);
                for (int j = 0; j < nc; j++) {
                    String x = f[j].getText().toString();
                    // Las letras de máquina (nombres de código) son más anchas.
                    CharSequence cs = f[j].getText();
                    p.setTypeface(cs instanceof Spanned && ((Spanned) cs).getSpans(0, cs.length(), TypefaceSpan.class).length > 0 ? Typeface.MONOSPACE : tf);
                    float pad = f[j].getPaddingLeft() + f[j].getPaddingRight() + 1;
                    for (String w : x.split("\\s+")) min[j] = Math.max(min[j], p.measureText(w) + pad);
                    for (String l : x.split("\n")) nat[j] = Math.max(nat[j], p.measureText(l) + pad);
                }
            }
            return new float[][]{min, nat};
        }

        @Override protected void onMeasure(int wSpec, int hSpec) {
            int w = MeasureSpec.getSize(wSpec) - getPaddingLeft() - getPaddingRight();
            if (w > 0 && w != anchoHecho && nc > 0) {
                anchoHecho = w;
                float k = escala, minK = 9f / 14.5f;
                float[][] m = mide(k);
                while (k > minK && suma(m[0]) > w) { k = Math.max(minK, k - 0.04f); m = mide(k); }
                float[] min = m[0], nat = m[1], an = new float[nc];
                float sMin = suma(min), sNat = suma(nat);
                if (sNat <= w) for (int j = 0; j < nc; j++) an[j] = nat[j] + (w - sNat) * nat[j] / sNat;
                // Palabra y significado: la palabra, entera en una línea si no pasa de media tabla.
                else if (lista && nat[0] <= w * 0.5f && min[1] <= w - nat[0]) { an[0] = nat[0]; an[1] = w - nat[0]; }
                // Si no, hasta un 42 % para la palabra y su aclaración, y el resto para el texto.
                else if (lista && Math.max(min[0], w * 0.42f) + min[1] <= w && nat[0] > w * 0.42f && nat[1] > w * 0.58f) { an[0] = Math.max(min[0], w * 0.42f); an[1] = w - an[0]; }
                else if (sMin >= w) for (int j = 0; j < nc; j++) an[j] = w * min[j] / sMin;
                else for (int j = 0; j < nc; j++) an[j] = min[j] + (w - sMin) * (nat[j] - min[j]) / (sNat - sMin);
                for (int i = 0; i < filas.size(); i++)
                    for (int j = 0; j < nc; j++) {
                        TextView t = filas.get(i)[j];
                        t.setTextSize(android.util.TypedValue.COMPLEX_UNIT_SP, tam.sp(i) * k);
                        t.getLayoutParams().width = (int) an[j];
                    }
            }
            super.onMeasure(wSpec, hSpec);
        }

        static float suma(float[] v) { float s = 0; for (float x : v) s += x; return s; }
    }

    /** Celda con el dibujo de una preposición de lugar: una caja y una pelota dentro, encima, detrás… Con los colores del tema. */
    static class DibujoLugar extends TextView {
        static final List<String> CUALES = java.util.Arrays.asList("[in]", "[an]", "[auf]", "[über]", "[unter]", "[vor]", "[hinter]", "[neben]", "[zwischen]");
        static boolean es(String x) { return CUALES.contains(x); }

        final String cual;
        final int ac;
        final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);

        DibujoLugar(Context c, String cual, int ac) {
            super(c);
            this.cual = cual;
            this.ac = ac;
            setPadding(UI.dp(c, 30), 0, UI.dp(c, 30), 0);   // el ancho del dibujo, para el reparto de columnas
            setMinimumHeight(UI.dp(c, 48));
            setContentDescription(cual);
        }

        /** Cara de la caja, con su borde. */
        void cara(android.graphics.Canvas k, float mezcla, float... xy) {
            android.graphics.Path q = new android.graphics.Path();
            q.moveTo(xy[0], xy[1]);
            for (int i = 2; i < xy.length; i += 2) q.lineTo(xy[i], xy[i + 1]);
            q.close();
            p.setStyle(android.graphics.Paint.Style.FILL);
            p.setColor(mezcla(UI.GRIS, suave(ac), mezcla));
            k.drawPath(q, p);
            borde();
            k.drawPath(q, p);
        }

        void borde() {
            p.setStyle(android.graphics.Paint.Style.STROKE);
            p.setStrokeWidth(1.2f);
            p.setColor(UI.GRIS);
        }

        /** Caja con la esquina de arriba a la izquierda de su frente en (x, y). */
        void caja(android.graphics.Canvas k, float x, float y, float w, float h, float d) {
            cara(k, 0.55f, x, y, x + d, y - d, x + w + d, y - d, x + w, y);
            cara(k, 0.85f, x + w, y, x + w + d, y - d, x + w + d, y + h - d, x + w, y + h);
            cara(k, 0.70f, x, y, x + w, y, x + w, y + h, x, y + h);
        }

        void bola(android.graphics.Canvas k, float x, float y) {
            p.setStyle(android.graphics.Paint.Style.FILL);
            p.setColor(ac);
            k.drawCircle(x, y, 5.5f, p);
        }

        @Override protected void onDraw(android.graphics.Canvas k) {
            float e = getResources().getDisplayMetrics().density;
            k.save();
            k.translate((getWidth() - 60 * e) / 2, (getHeight() - 44 * e) / 2);
            k.scale(e, e);   // desde aquí, un lienzo de 60 × 44
            if (cual.equals("in")) {
                // Caja abierta por arriba: la pared de atrás, la pelota y las líneas de delante.
                cara(k, 0.85f, 22, 14, 44, 14, 44, 30, 22, 30);
                cara(k, 0.70f, 16, 20, 22, 14, 22, 30, 16, 36);
                cara(k, 0.70f, 38, 20, 44, 14, 44, 30, 38, 36);
                cara(k, 0.55f, 16, 36, 22, 30, 44, 30, 38, 36);
                bola(k, 29, 28);
                borde();
                k.drawRect(16, 20, 38, 36, p);
            } else if (cual.equals("an")) {
                caja(k, 10, 20, 22, 16, 6);
                bola(k, 44.2f, 28);
            } else if (cual.equals("neben")) {
                caja(k, 4, 20, 22, 16, 6);
                bola(k, 48, 30.5f);
            } else if (cual.equals("auf")) {
                caja(k, 16, 22, 22, 16, 6);
                bola(k, 30, 13.5f);
            } else if (cual.equals("über")) {
                caja(k, 16, 25, 22, 14, 6);
                bola(k, 30, 7);
            } else if (cual.equals("unter")) {
                borde();
                k.drawLine(16, 18, 16, 38, p);
                k.drawLine(44, 18, 44, 38, p);
                cara(k, 0.70f, 13, 12, 47, 12, 47, 18, 13, 18);
                bola(k, 30, 32.5f);
            } else if (cual.equals("vor")) {
                caja(k, 18, 14, 22, 16, 6);
                bola(k, 25, 33);
            } else if (cual.equals("hinter")) {
                bola(k, 33, 12);
                caja(k, 16, 20, 22, 16, 6);
            } else {
                caja(k, 5, 18, 11, 18, 5);
                caja(k, 40, 18, 11, 18, 5);
                bola(k, 30.5f, 30.5f);
            }
            k.restore();
        }
    }

    static boolean palabra(String c) { return c.matches("[A-Za-zÄÖÜäöüß]+"); }

    /** La raíz común (sin una «e» final, para que la «e» cuente como terminación); vacía si son menos de 3. */
    static String raiz(List<String> l) {
        if (l.size() < 3) return "";
        String p = l.get(0);
        for (String x : l) while (!p.isEmpty() && !x.startsWith(p)) p = p.substring(0, p.length() - 1);
        while (p.length() > 3 && p.endsWith("e")) p = p.substring(0, p.length() - 1);
        return p;
    }

    /** Por celda, dónde empieza la terminación que se resalta (0: nada). Primero por filas y luego por columnas. */
    static int[][] terminaciones(String[][] f) {
        int nf = f.length, nc = nf == 0 ? 0 : f[0].length;
        int[][] fin = new int[nf][nc];
        for (int i = 1; i < nf; i++) {
            List<String> w = new ArrayList<>();
            List<Integer> js = new ArrayList<>();
            for (int j = 0; j < nc; j++) if (palabra(f[i][j])) { w.add(f[i][j]); js.add(j); }
            String p = raiz(w);
            if (p.length() >= 3) for (int k = 0; k < w.size(); k++) if (w.get(k).length() > p.length()) fin[i][js.get(k)] = p.length();
        }
        for (int j = 0; j < nc; j++) {
            List<String> w = new ArrayList<>();
            List<Integer> is = new ArrayList<>();
            for (int i = 1; i < nf; i++) if (palabra(f[i][j]) && fin[i][j] == 0) { w.add(f[i][j]); is.add(i); }
            String p = raiz(w);
            if (p.length() >= 3) for (int k = 0; k < w.size(); k++) if (w.get(k).length() > p.length()) fin[is.get(k)][j] = p.length();
        }
        return fin;
    }

    // ---------------- Ejercicios del día (res/raw/temario_<id>_ej.json) ----------------

    /** Un ejercicio del día: consigna y sus frases, como un tema de Gramática para GramaticaActivity. */
    static final java.util.Map<String, JSONObject> ejCache = new java.util.HashMap<>();

    static synchronized JSONObject ejDe(Context c, String tid) {
        JSONObject j = ejCache.get(tid);
        if (j != null) return j;
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("temario_" + tid + "_ej", "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            in.close();
            j = new JSONObject(new String(bo.toByteArray(), "UTF-8"));
        } catch (Exception e) { j = new JSONObject(); }
        ejCache.put(tid, j);
        return j;
    }

    /** Las consignas de los ejercicios del día, en orden. */
    public static List<String> consignas(Context c, Dia d) {
        List<String> l = new ArrayList<>();
        JSONArray a = ejDe(c, d.tid).optJSONArray(d.id);
        if (a != null) for (int i = 0; i < a.length(); i++) l.add(a.optJSONObject(i).optString("n"));
        return l;
    }

    /** Id del ejercicio i del día para GramaticaActivity y su nota (gramNota_<id>); i = -1: los 100 juntos. */
    public static String idEj(Dia d, int i) { return "dia:" + d.tid + ":" + d.id + "#" + (i < 0 ? "todo" : String.valueOf(i)); }

    /** El ejercicio como tema de Gramática (o null si el id no es de un día). */
    public static Lecciones.Tema tema(Context c, String id) {
        if (id == null || !id.startsWith("dia:")) return null;
        try {
            String[] p = id.substring(4).split(":", 2);
            String tid = p[0];
            String dia = p[1].substring(0, p[1].lastIndexOf('#'));
            String cual = p[1].substring(p[1].lastIndexOf('#') + 1);
            Dia d = null;
            for (Dia x : dias(c, tid)) if (x.id.equals(dia)) d = x;
            JSONArray a = ejDe(c, tid).optJSONArray(dia);
            if (d == null || a == null) return null;
            Lecciones.Tema t = new Lecciones.Tema();
            t.id = id;
            t.nivel = d.dia + " " + MESES[d.mes - 1];
            t.cat = d.g;
            t.para = d.t;
            int desde = 0, hasta = a.length();
            if (!cual.equals("todo")) { desde = Integer.parseInt(cual); hasta = desde + 1; }
            t.titulo = cual.equals("todo") ? d.t : a.optJSONObject(desde).optString("n");
            for (int i = desde; i < hasta; i++) {
                JSONObject ej = a.optJSONObject(i);
                JSONArray es = ej.optJSONArray("e");
                for (int k = 0; k < es.length(); k++) {
                    JSONObject q = es.optJSONObject(k);
                    Lecciones.Ejercicio e = new Lecciones.Ejercicio();
                    e.frase = q.optString("f");
                    e.explicacion = q.optString("x");
                    JSONArray o = q.optJSONArray("o");
                    e.opciones = new String[o.length()];
                    for (int m = 0; m < o.length(); m++) e.opciones[m] = o.optString(m);
                    e.correcta = q.optInt("c");
                    t.ej.add(e);
                }
                if (cual.equals("todo")) t.titulo = d.t;
            }
            return t;
        } catch (Exception e) { return null; }
    }

    /** {ejercicios hechos, media de las mejores notas (0–100)} del día. */
    public static int[] progreso(Ajustes aj, Dia d) {
        int hechos = 0, suma = 0;
        for (int i = 0; i < d.nej; i++) {
            int n = aj.entero("gramNota_" + idEj(d, i), -1);
            if (n >= 0) { hechos++; suma += n; }
        }
        int todo = aj.entero("gramNota_" + idEj(d, -1), -1);
        int media = d.nej == 0 ? 0 : suma / d.nej;
        if (todo > media) media = todo;
        if (todo >= 0 && hechos < d.nej) hechos = d.nej;   // los 100 seguidos cuentan como todos
        return new int[]{hechos, media};
    }

    /** Lo que se ve lleno en la marca del día: leer cuenta un 20 %, los ejercicios el 80 %. */
    public static float avance(Ajustes aj, Dia d, boolean leido) {
        int[] p = progreso(aj, d);
        float ej = d.nej == 0 ? (leido ? 1f : 0f) : p[1] / 100f;
        return d.nej == 0 ? ej : (leido ? 0.2f : 0f) + 0.8f * ej;
    }

    /** Día hecho: leído y, si tiene ejercicios, todos hechos con media de 80 % o más. */
    public static boolean hecho(Ajustes aj, Dia d, boolean leido) {
        if (!leido) return false;
        if (d.nej == 0) return true;
        int[] p = progreso(aj, d);
        return p[0] >= d.nej && p[1] >= 80;
    }

    // ---------------- Colores por capítulo o sección ----------------

    static final String[] PALETA = {"#2E7D5B", "#2F6FA8", "#8A4FA8", "#B5532A", "#A07812", "#23898A",
            "#B23A60", "#5E7A1E", "#5458C8", "#C2680F", "#3B83A8", "#7A5A3A"};

    /** Color del capítulo (Kap. N), del repaso o de la sección de Databricks. */
    public static int color(Dia d) {
        String g = d.g;
        String hex;
        java.util.regex.Matcher m;
        if ((m = java.util.regex.Pattern.compile("Kap\\. (\\d+)").matcher(g)).find()) hex = PALETA[(Integer.parseInt(m.group(1)) - 1) % PALETA.length];
        else if (g.startsWith("Repaso A1")) hex = "#3A72D8";
        else if (g.startsWith("Repaso")) hex = "#C0392B";
        else if ((m = java.util.regex.Pattern.compile("^(\\d+)\\.").matcher(g)).find()) hex = new String[]{"#B08A10", "#2F6FA8", "#2E7D5B", "#8A4FA8", "#C2680F", "#23898A", "#B23A60"}[Math.min(6, Integer.parseInt(m.group(1)) - 1)];
        else if ((m = java.util.regex.Pattern.compile("S(\\d+)").matcher(d.t)).find()) hex = new String[]{"#B08A10", "#2F6FA8", "#2E7D5B", "#8A4FA8", "#C2680F", "#23898A", "#B23A60"}[Math.min(6, Integer.parseInt(m.group(1)) - 1)];
        else hex = "#3A72D8";
        int c = android.graphics.Color.parseColor(hex);
        return claro(c);
    }

    /** En oscuro, el color algo más claro; en azul, mucho más (sobre el fondo azul los tonos medios no se leen). */
    public static int claro(int c) {
        return UI.azul ? mezcla(c, android.graphics.Color.WHITE, 0.6f) : UI.oscuro ? mezcla(c, android.graphics.Color.WHITE, 0.3f) : c;
    }

    public static int mezcla(int a, int b, float t) {
        int r = (int) (android.graphics.Color.red(a) * (1 - t) + android.graphics.Color.red(b) * t);
        int g = (int) (android.graphics.Color.green(a) * (1 - t) + android.graphics.Color.green(b) * t);
        int bl = (int) (android.graphics.Color.blue(a) * (1 - t) + android.graphics.Color.blue(b) * t);
        return android.graphics.Color.rgb(r, g, bl);
    }

    /** El color muy suave para fondos (la caja «En corto»). */
    public static int suave(int c) { return mezcla(c, UI.BLANCO, UI.oscuro ? 0.82f : 0.9f); }

    /**
     * El color del día, aclarado (en oscuro) u oscurecido (en claro) lo justo para leerse bien como letra,
     * tanto sobre el fondo de la pantalla como sobre su propia caja suave. Primero se le sube el brillo sin
     * quitarle color, y solo si no basta se acerca al blanco.
     */
    public static int legible(int c) {
        double fondo = UI.azul ? 4.6 : UI.oscuro ? 9 : 5.5, caja = UI.azul ? 3 : UI.oscuro ? 6.5 : 4.6;
        int max = Math.max(android.graphics.Color.red(c), Math.max(android.graphics.Color.green(c), android.graphics.Color.blue(c)));
        float k = 255f / Math.max(1, max);
        int vivo = android.graphics.Color.rgb((int) (android.graphics.Color.red(c) * k), (int) (android.graphics.Color.green(c) * k), (int) (android.graphics.Color.blue(c) * k));
        int r = c;
        for (int i = 1; i <= 40 && (contraste(r, UI.BLANCO) < fondo || contraste(r, suave(r)) < caja); i++)
            r = !UI.oscuro ? mezcla(c, android.graphics.Color.BLACK, i / 40f)
                : i <= 20 ? mezcla(c, vivo, i / 20f) : mezcla(vivo, android.graphics.Color.WHITE, (i - 20) / 20f);
        return r;
    }

    /** Contraste entre dos colores según las WCAG (de 1 a 21). */
    static double contraste(int a, int b) {
        double x = luminancia(a), y = luminancia(b);
        return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
    }

    static double luminancia(int c) {
        return 0.2126 * lineal(android.graphics.Color.red(c)) + 0.7152 * lineal(android.graphics.Color.green(c)) + 0.0722 * lineal(android.graphics.Color.blue(c));
    }

    static double lineal(int v) {
        double x = v / 255.0;
        return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4);
    }

    // ---------------- Marca del día (como la planta de los logros de Foco) ----------------

    /** Un aro que se llena con lo hecho del día, el número del día dentro; lleno del todo cuando está hecho. */
    public static class Marca extends View {
        final int color; final float lleno; final boolean hecho; final String num;
        final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
        float mostrado;
        public Marca(Context c, int color, float lleno, boolean hecho, String num) {
            super(c); this.color = color; this.lleno = Math.max(0, Math.min(1, lleno)); this.hecho = hecho; this.num = num;
            mostrado = this.lleno;
        }
        /** Crece desde cero al aparecer (la ficha del día). */
        public void crece() {
            android.animation.ValueAnimator an = android.animation.ValueAnimator.ofFloat(0, lleno);
            an.setDuration(700);
            an.setInterpolator(new android.view.animation.DecelerateInterpolator());
            an.addUpdateListener(new android.animation.ValueAnimator.AnimatorUpdateListener() {
                @Override public void onAnimationUpdate(android.animation.ValueAnimator a) { mostrado = (float) a.getAnimatedValue(); invalidate(); }
            });
            an.start();
        }
        @Override protected void onDraw(android.graphics.Canvas cv) {
            float w = getWidth(), h = getHeight(), r = Math.min(w, h) / 2f;
            float g = r * 0.16f;
            android.graphics.RectF o = new android.graphics.RectF(w / 2 - r + g / 2, h / 2 - r + g / 2, w / 2 + r - g / 2, h / 2 + r - g / 2);
            p.setStyle(android.graphics.Paint.Style.FILL);
            if (hecho) {
                p.setColor(color);
                cv.drawCircle(w / 2, h / 2, r - 0.5f, p);
            } else {
                p.setColor(suave(color));
                cv.drawCircle(w / 2, h / 2, r - g, p);
                p.setStyle(android.graphics.Paint.Style.STROKE);
                p.setStrokeWidth(g);
                p.setColor(UI.LINEA);
                cv.drawArc(o, 0, 360, false, p);
                p.setColor(color);
                p.setStrokeCap(android.graphics.Paint.Cap.ROUND);
                if (mostrado > 0.005f) cv.drawArc(o, -90, 360 * mostrado, false, p);
            }
            p.setStyle(android.graphics.Paint.Style.FILL);
            p.setColor(hecho ? android.graphics.Color.WHITE : color);
            p.setTextAlign(android.graphics.Paint.Align.CENTER);
            p.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            p.setTextSize(r * (num.length() > 2 ? 0.62f : 0.78f));
            android.graphics.Paint.FontMetrics fm = p.getFontMetrics();
            cv.drawText(num, w / 2, h / 2 - (fm.ascent + fm.descent) / 2, p);
        }
    }

    // ---------------- «En corto»: la idea que se lee primero ----------------

    /** {texto con marcas, índice del bloque del que sale (para no repetirlo), índice del párrafo dentro de la caja o -1}. */
    public static Object[] enCorto(Dia d) {
        // Databricks: el «Apunta:» de la caja final. Alemán: el primer párrafo de teoría.
        for (int i = 0; i < d.b.length(); i++) {
            JSONObject o = d.b.optJSONObject(i);
            if (o == null || !o.optString("t").equals("aviso")) continue;
            JSONArray bl = o.optJSONArray("b");
            if (bl == null) continue;
            for (int k = 0; k < bl.length(); k++) {
                String x = bl.optJSONObject(k).optString("x");
                if (plano(x).startsWith("Apunta")) return new Object[]{x.replaceFirst("^\u0001[^\u0001]*\u0001\\s*", ""), i, k};
            }
        }
        for (int i = 0; i < d.b.length(); i++) {
            JSONObject o = d.b.optJSONObject(i);
            if (o != null && o.optString("t").equals("p") && !todoNegrita(o.optString("x"))) return new Object[]{o.optString("x"), i, -1};
            if (o != null && !o.optString("t").equals("p")) break;
        }
        return null;
    }

    /** Una frase de «En corto» con más contraste: lo que va en negrita (las formas que hay que saber) en el color
     *  del día, las flechas también, y lo que va entre paréntesis (ejemplos y traducciones) en gris, para que la
     *  regla se lea primero. El texto es el mismo, solo cambia cómo se ve. */
    public static CharSequence claro(Context c, String x, int color) {
        SpannableStringBuilder sb = (SpannableStringBuilder) rico(c, x);
        for (StyleSpan st : sb.getSpans(0, sb.length(), StyleSpan.class))
            if (st.getStyle() == Typeface.BOLD) sb.setSpan(new ForegroundColorSpan(color), sb.getSpanStart(st), sb.getSpanEnd(st), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        int par = 0, ini = -1;
        for (int k = 0; k < sb.length(); k++) {
            char ch = sb.charAt(k);
            if (ch == '(') { if (par++ == 0) ini = k; }
            else if (ch == ')' && par > 0 && --par == 0) sb.setSpan(new ForegroundColorSpan(UI.GRIS), ini, k + 1, Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            else if (ch == '\u2192' && par == 0) sb.setSpan(new ForegroundColorSpan(color), k, k + 1, Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        }
        return sb;
    }

    /** «En corto» partido en frases, para leerlo como una lista y no como un bloque: corta tras «. » fuera de
     *  paréntesis y con la negrita y la cursiva cerradas, y no antes de un número («Kap. 1»). */
    public static List<String> frasesCortas(String x) {
        List<String> r = new ArrayList<>();
        int ini = 0, par = 0;
        boolean b = false, it = false;
        for (int k = 0; k < x.length(); k++) {
            char ch = x.charAt(k);
            if (ch == '\u0001') b = !b;
            else if (ch == '\u0002') it = !it;
            else if (ch == '(') par++;
            else if (ch == ')') par = Math.max(0, par - 1);
            else if (ch == '.' && par == 0) {
                int j = k + 1;
                boolean b2 = b, i2 = it;
                while (j < x.length() && x.charAt(j) <= '\u0003') { if (x.charAt(j) == '\u0001') b2 = !b2; else if (x.charAt(j) == '\u0002') i2 = !i2; j++; }
                if (j >= x.length() || x.charAt(j) != ' ' || b2 || i2) continue;
                int m = j;
                while (m < x.length() && (x.charAt(m) == ' ' || x.charAt(m) <= '\u0003')) m++;
                if (m >= x.length() || Character.isDigit(x.charAt(m))) continue;
                if (plano(x.substring(ini, j)).trim().length() < 12) continue;
                r.add(x.substring(ini, j).trim());
                b = b2; it = i2;
                ini = j + 1;
                k = j;
            }
        }
        if (ini < x.length() && !plano(x.substring(ini)).trim().isEmpty()) r.add(x.substring(ini).trim());
        return r;
    }

    /** Los bloques del día sin el que ya salió en «En corto». */
    public static JSONArray sinEnCorto(Dia d, Object[] ec) {
        if (ec == null) return d.b;
        int i = (Integer) ec[1], k = (Integer) ec[2];
        JSONArray r = new JSONArray();
        try {
            for (int j = 0; j < d.b.length(); j++) {
                JSONObject o = d.b.getJSONObject(j);
                if (j != i) { r.put(o); continue; }
                if (k < 0) continue;
                JSONObject c = new JSONObject(o.toString());
                JSONArray bl = c.getJSONArray("b");
                JSONArray nb = new JSONArray();
                for (int m = 0; m < bl.length(); m++) if (m != k) nb.put(bl.get(m));
                if (nb.length() == 0) continue;
                c.put("b", nb);
                r.put(c);
            }
        } catch (Exception e) { return d.b; }
        return r;
    }

    // ---------------- Tarjetas de teoría (Gramática › Mazos) ----------------
    // Cara: un título corto como los de la gramática («Posesivos en dativo») y la fecha del día.
    // Reverso: la respuesta corta y los bloques del día a los que remite (tabla, código, caja).
    // Escritas a mano por día en herramientas/temario/tarjetas/<id>/<fecha>.txt → res/raw/temario_<id>_tarj.json.

    public static class Carta {
        public String cid, q;
        public Dia d;
        public String[] b, x;
    }

    static final java.util.Map<String, JSONObject> tarjCache = new java.util.HashMap<>();

    static JSONObject crudo(Context c, String nombre) {
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier(nombre, "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            in.close();
            return new JSONObject(new String(bo.toByteArray(), "UTF-8"));
        } catch (Exception e) { return new JSONObject(); }
    }

    /** Las tarjetas de teoría de los días que ya han llegado (no las de días futuros). */
    public static synchronized List<Carta> cartas(Context c, String tid) {
        JSONObject j = tarjCache.get(tid);
        if (j == null) { j = crudo(c, "temario_" + tid + "_tarj"); tarjCache.put(tid, j); }
        List<Carta> l = new ArrayList<>();
        for (Dia d : dias(c, tid)) {
            if (futuro(d)) continue;
            JSONArray a = j.optJSONArray(d.id);
            if (a == null) continue;
            for (int i = 0; i < a.length(); i++) {
                JSONObject o = a.optJSONObject(i);
                Carta k = new Carta();
                k.cid = tid + ":" + d.id + ":" + i;
                k.d = d;
                k.q = o.optString("q");
                k.b = lista(o.optJSONArray("b"));
                k.x = lista(o.optJSONArray("x"));
                l.add(k);
            }
        }
        return l;
    }

    static String[] lista(JSONArray a) {
        if (a == null) return new String[0];
        String[] r = new String[a.length()];
        for (int i = 0; i < r.length; i++) r[i] = a.optString(i);
        return r;
    }

    /** Los bloques del reverso: «N» es el bloque N del día; «aN:k», solo el párrafo k de la caja N. */
    public static JSONArray reverso(Carta k) {
        JSONArray r = new JSONArray();
        for (String ref : k.b) {
            try {
                if (ref.startsWith("a")) {
                    String[] p = ref.substring(1).split(":");
                    JSONObject o = new JSONObject(k.d.b.getJSONObject(Integer.parseInt(p[0])).toString());
                    JSONArray bl = o.getJSONArray("b");
                    o.put("b", new JSONArray().put(bl.get(Integer.parseInt(p[1]))));
                    r.put(o);
                } else r.put(k.d.b.getJSONObject(Integer.parseInt(ref)));
            } catch (Exception e) { /* referencia rota: se salta */ }
        }
        return r;
    }

    /** Texto con **negrita** y `código` de las tarjetas. */
    public static CharSequence negritas(String x, int color) {
        SpannableStringBuilder sb = new SpannableStringBuilder();
        x = parejas(x);
        // Guion que no se separa de su terminación al partir la línea (-em, -er).
        x = x.replaceAll("(^|[\\s*(])-(?=\\p{L})", "$1\u2011");
        String[] p = x.split("\\*\\*", -1);
        for (int i = 0; i < p.length; i++) {
            int ini = sb.length();
            String[] q = p[i].split("`", -1);
            for (int k = 0; k < q.length; k++) {
                int m = sb.length();
                sb.append(q[k]);
                if (k % 2 == 1 && sb.length() > m) mono(sb, m, color != 0 ? color : acento());
            }
            if (i % 2 == 1) {
                sb.setSpan(new StyleSpan(Typeface.BOLD), ini, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                if (color != 0) sb.setSpan(new ForegroundColorSpan(color), ini, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            }
        }
        return sb;
    }

    /** Un ejemplo de una tarjeta («= frase | traducción»): la frase y, debajo y en gris, lo que significa, con una raya fina a la izquierda. */
    static View ejemplo(Activity a, String x, float sp, int color) {
        String[] p = x.substring(1).split("\\|", 2);
        LinearLayout f = UI.fila(a);
        View raya = new View(a);
        raya.setBackgroundColor(mezcla(color, UI.BLANCO, 0.55f));
        f.addView(raya, new LinearLayout.LayoutParams(UI.dp(a, 2), ViewGroup.LayoutParams.MATCH_PARENT));
        LinearLayout c = UI.columna(a);
        c.setPadding(UI.dp(a, 12), 0, 0, 0);
        TextView t = UI.texto(a, "", sp, UI.TINTA);
        t.setText(negritas(p[0].trim(), color));
        t.setLineSpacing(UI.dp(a, 2), 1.05f);
        c.addView(t);
        if (p.length > 1 && !p[1].trim().isEmpty()) {
            TextView s = UI.texto(a, "", sp * 0.86f, UI.GRIS);
            s.setText(negritas(p[1].trim(), UI.GRIS));
            c.addView(s);
            UI.margen(s, a, 0, 2, 0, 0);
        }
        f.addView(c, UI.lpPeso(1));
        return f;
    }

    /** Lista de dos columnas de una tarjeta («~ palabra | significado»): la palabra en negrita y su color, el significado al lado, una fila por palabra.
     *  El ancho sale de todas las listas de la tarjeta, para que sus columnas queden alineadas. */
    static View listaDoble(Activity a, List<String> filas, List<String> todas, float sp, int color) {
        LinearLayout caja = UI.columna(a);
        Typeface tf = Typeface.create("sans-serif-medium", Typeface.BOLD);
        TextView m = UI.texto(a, "", sp, color);
        m.setTypeface(tf);
        float ancho = 0;
        for (String x : todas) if (x.startsWith("~") && x.contains("|")) ancho = Math.max(ancho, m.getPaint().measureText(x.substring(1, x.indexOf('|')).trim()));
        // La primera columna mide lo que su palabra más larga; si pasa del 60 % del ancho, se encoge su letra para no partir palabras.
        float tope = Plataforma.anchoHoja(a) * 0.6f - UI.dp(a, 16), spIzq = ancho > tope ? sp * tope / ancho * 0.98f : sp;
        int w = (int) Math.ceil(Math.min(ancho, tope)) + UI.dp(a, 18);
        // Si las palabras ocupan casi media pantalla y algún significado no cabe al lado en una línea, va debajo de su palabra.
        float hoja = Plataforma.anchoHoja(a) - UI.dp(a, 48);
        boolean debajo = false;
        if (ancho > hoja * 0.42f) for (String x : todas) if (x.startsWith("~") && x.contains("|")) {
            m.setTypeface(Typeface.DEFAULT);
            if (m.getPaint().measureText(x.substring(x.indexOf('|') + 1).trim().replaceAll("[*`]", "")) > hoja - w) debajo = true;
        }
        for (String x : filas) {
            String[] p = x.substring(1).split("\\|", 2);
            if (debajo) {
                TextView t = UI.texto(a, p[0].trim(), sp, color), s = UI.texto(a, "", sp, UI.TINTA);
                t.setTypeface(tf);
                s.setText(negritas(p[1].trim(), color));
                caja.addView(t);
                if (caja.getChildCount() > 1) UI.margen(t, a, 0, 10, 0, 0);
                caja.addView(s);
                continue;
            }
            TextView t = UI.texto(a, p[0].trim(), spIzq, color);
            t.setTypeface(tf);
            TextView s = UI.texto(a, "", sp, UI.TINTA);
            s.setText(negritas(p[1].trim(), color));
            LinearLayout f = UI.fila(a);
            f.setGravity(Gravity.TOP);
            f.setPadding(0, UI.dp(a, 3), 0, UI.dp(a, 3));
            f.addView(t, new LinearLayout.LayoutParams(w, ViewGroup.LayoutParams.WRAP_CONTENT));
            f.addView(s, UI.lpPeso(1));
            caja.addView(f);
        }
        return caja;
    }

    /** Los mazos de teoría: Deutsch (Grammatik A1 = repaso de A1, Grammatik A2 = el resto) y Databricks (Data Engineer). */
    public static final String[] MAZOS = {"Deutsch", "Databricks"};
    public static final String[] IDIOMA = {"DE", "EN"};
    public static final String[][] HIJOS = {{"Grammatik A1", "Grammatik A2"}, {"Data Engineer"}};

    /** Las tarjetas del mazo pad (0 Deutsch, 1 Databricks) y, si hijo ≥ 0, solo las de ese submazo. */
    public static List<Carta> cartasMazo(Context c, int pad, int hijo) {
        List<Carta> r = new ArrayList<>();
        for (Carta k : cartas(c, pad == 0 ? "de" : "db")) {
            if (pad == 0 && hijo >= 0 && k.d.g.startsWith("Repaso A1") != (hijo == 0)) continue;
            r.add(k);
        }
        return r;
    }

    // Repetición espaciada en el ajuste «temarioSRS» (formato en `tipo`), con el planificador de los mazos de vocabulario.

    /** Los días de los que ya se ha empezado alguna tarjeta de teoría en Mazos: su id y, en Databricks, su fecha (la de las preguntas). */
    public static Set<String> repasando(Context c, Ajustes aj, String tid) {
        Set<String> r = new HashSet<>();
        JSONObject s = srs(aj);
        for (Carta k : cartas(c, tid)) if (s.has(k.cid)) r.add(tid.equals("db") ? k.d.f : k.d.id);
        return r;
    }

    /** Las preguntas de una sección (todas si es -1) que son de los días dados; con null, todas. */
    public static List<Pregunta> preguntasTema(Context c, int sec, Set<String> dias) {
        List<Pregunta> l = preguntasTema(c, sec);
        if (dias == null) return l;
        List<Pregunta> r = new ArrayList<>();
        for (Pregunta p : l) if (dias.contains(p.d)) r.add(p);
        return r;
    }

    public static JSONObject srs(Ajustes aj) {
        try { return new JSONObject(aj.texto("temarioSRS", "{}")); } catch (Exception e) { return new JSONObject(); }
    }

    public static long inicioHoy() {
        Calendar k = Calendar.getInstance();
        k.set(Calendar.HOUR_OF_DAY, 0); k.set(Calendar.MINUTE, 0); k.set(Calendar.SECOND, 0); k.set(Calendar.MILLISECOND, 0);
        return k.getTimeInMillis();
    }

    /** Nuevas y repasos al día de un mazo de teoría (hijo -1 = el mazo padre). Sin valor propio, el general de Ajustes, como en Mazos. */
    public static int limite(Ajustes aj, int pad, int hijo, boolean nuevas) {
        return aj.entero((nuevas ? "temLimN_" : "temLimR_") + pad + "_" + hijo, nuevas ? aj.nuevasDia() : aj.repasosDia());
    }

    public static void ponLimite(Ajustes aj, int pad, int hijo, boolean nuevas, int v) {
        aj.pon((nuevas ? "temLimN_" : "temLimR_") + pad + "_" + hijo, Math.max(0, v));
    }

    // Lo respondido hoy por tarjeta (cid → {repasos, respuestas, ms}), leído del historial; se relee solo si el archivo cambia.
    private static java.util.Map<String, int[]> logHoy;
    private static String logDe;

    private static synchronized java.util.Map<String, int[]> logHoy(Context c, long ini) {
        java.io.File f = new java.io.File(c.getFilesDir(), "temario_log.txt");
        String de = ini + "|" + f.length() + "|" + f.lastModified();
        if (de.equals(logDe)) return logHoy;
        java.util.Map<String, int[]> m = new java.util.HashMap<>();
        if (f.exists()) try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(new java.io.FileInputStream(f), "UTF-8"))) {
            for (String l; (l = r.readLine()) != null; ) {
                String[] x = l.split("\\|");
                if (x.length < 7) continue;
                try {
                    if (Long.parseLong(x[0]) < ini) continue;
                    int ms = Integer.parseInt(x[6]);
                    int[] n = m.get(x[1]);
                    if (n == null) m.put(x[1], n = new int[3]);
                    if (x[3].equals("1")) n[0]++;
                    n[1]++;
                    n[2] += ms;
                } catch (NumberFormatException e) { /* línea dañada */ }
            }
        } catch (java.io.IOException e) { /* sin historial no se descuenta nada */ }
        logHoy = m;
        logDe = de;
        return m;
    }

    /** Lo hecho hoy en un mazo de teoría (pad -1 = en todos), como `Col.hechoHoy`: {tarjetas distintas, respuestas, ms}. */
    public static int[] hechoHoy(Context c, int pad, int hijo) {
        java.util.Map<String, int[]> hoy = logHoy(c, Col.get(c).inicioDia());
        int[] r = new int[3];
        for (int p = 0; p < MAZOS.length; p++) {
            if (pad >= 0 && p != pad) continue;
            for (Carta k : cartasMazo(c, p, hijo)) {
                int[] x = hoy.get(k.cid);
                if (x != null) { r[0]++; r[1] += x[1]; r[2] += x[2]; }
            }
        }
        return r;
    }

    /** {nuevas, repasos} que aún caben hoy en el mazo. Cada mazo descuenta solo lo hecho con sus tarjetas de su propio
     *  límite, como `Col.cuentaNodo`: lo que se hace en un submazo no gasta el cupo de otro. */
    public static int[] topes(Context c, Ajustes aj, JSONObject s, int pad, int hijo) {
        long ini = Col.get(c).inicioDia();
        java.util.Map<String, int[]> rep = logHoy(c, ini);
        int n = limite(aj, pad, hijo, true), r = limite(aj, pad, hijo, false);
        for (Carta k : cartasMazo(c, pad, hijo)) {
            JSONArray v = s.optJSONArray(k.cid);
            if (v != null && v.optLong(2) >= ini) n--;
            int[] x = rep.get(k.cid);
            if (x != null) r -= x[0];
        }
        return new int[]{Math.max(0, n), Math.max(0, r)};
    }

    /** Las tarjetas que cuentan hoy al estudiar un mazo. En un mazo padre no entran las nuevas ni los repasos que
     *  pasan del límite de su submazo; en un submazo, todas las suyas. */
    public static List<Carta> disponibles(Context c, Ajustes aj, JSONObject s, int pad, int hijo) {
        if (hijo >= 0) return cartasMazo(c, pad, hijo);
        Set<String> fuera = new HashSet<>();
        for (int h = 0; h < HIJOS[pad].length; h++) {
            int[] t = topes(c, aj, s, pad, h);
            List<Carta> l = cartasMazo(c, pad, h), re = repasos(c, s, l);
            int n = 0;
            for (Carta k : l) if (tipo(s.optJSONArray(k.cid)) == 0 && ++n > t[0]) fuera.add(k.cid);
            for (int i = t[1]; i < re.size(); i++) fuera.add(re.get(i).cid);
        }
        List<Carta> r = new ArrayList<>();
        for (Carta k : cartasMazo(c, pad, -1)) if (!fuera.contains(k.cid)) r.add(k);
        return r;
    }

    /** Los repasos que ya tocan: por día de vencimiento y, dentro del día, en un orden al azar que cambia cada día (como `Col.azar`). */
    static List<Carta> repasos(Context c, final JSONObject s, List<Carta> l) {
        final long ahora = System.currentTimeMillis(), semilla = (Col.get(c).inicioDia() / 86400000L) * 7919L % 99989L + 1;
        List<Carta> r = new ArrayList<>();
        for (Carta k : l) {
            JSONArray v = s.optJSONArray(k.cid);
            if (tipo(v) == 2 && v.optLong(1) <= ahora) r.add(k);
        }
        java.util.Collections.sort(r, new java.util.Comparator<Carta>() {
            long azar(Carta k) { return ((k.cid.hashCode() & 0x7fffffffL) % 99991) * semilla % 99991; }
            @Override public int compare(Carta a, Carta b) {
                int d = Long.compare(s.optJSONArray(a.cid).optLong(1), s.optJSONArray(b.cid).optLong(1));
                return d != 0 ? d : Long.compare(azar(a), azar(b));
            }
        });
        return r;
    }

    /** {nuevas que tocan hoy, aprendiendo, para repasar} de un mazo de teoría, como las columnas de Mazos. */
    public static int[] cuentas(Context c, Ajustes aj, JSONObject s, int pad, int hijo) {
        int[] k = cuentas(s, disponibles(c, aj, s, pad, hijo)), t = topes(c, aj, s, pad, hijo);
        return new int[]{Math.min(k[0], t[0]), k[1], Math.min(k[2], t[1])};
    }

    /** El siguiente submazo con tarjetas para hoy que no sea el actual ni esté dentro de él: {pad, hijo, pendientes}, o null. */
    public static int[] siguienteMazo(Context c, Ajustes aj, JSONObject s, int pad, int hijo) {
        for (int p = 0; p < MAZOS.length; p++) for (int h = 0; h < HIJOS[p].length; h++) {
            if (p == pad && (hijo < 0 || h == hijo)) continue;
            int[] k = cuentas(c, aj, s, p, h);
            if (k[0] + k[1] + k[2] > 0) return new int[]{p, h, k[0] + k[1] + k[2]};
        }
        return null;
    }

    /** Como en Mazos: aprendiendo = las que ya han cumplido su hora o la cumplen en 20 minutos; para repasar = las que vencen hoy. */
    public static int[] cuentas(JSONObject s, List<Carta> l) {
        long ahora = System.currentTimeMillis();
        int n = 0, ap = 0, re = 0;
        for (Carta k : l) {
            JSONArray v = s.optJSONArray(k.cid);
            int t = tipo(v);
            if (t == 0) n++;
            else if (v.optLong(1) > (t == 2 ? ahora : ahora + 20 * 60000L)) continue;
            else if (t == 2) re++;
            else ap++;
        }
        return new int[]{n, ap, re};
    }

    /** {maduras, jóvenes, aprendiendo, total} para la barra fina bajo el submazo. */
    public static int[] composicion(JSONObject s, List<Carta> l) {
        int m = 0, j = 0, a = 0;
        for (Carta k : l) {
            JSONArray v = s.optJSONArray(k.cid);
            int t = tipo(v);
            if (t == 0) continue;
            if (t != 2) a++;
            else if (v.optDouble(0) >= 21) m++;
            else j++;
        }
        return new int[]{m, j, a, l.size()};
    }

    /** Lo que toca ahora, en el mismo orden que un mazo de vocabulario (`Col.siguiente`): primero las que se están
     *  aprendiendo y ya han cumplido su hora; luego nuevas y repasos según «Orden» de Ajustes › Diario; y al final,
     *  solo si no queda nada más, las que se aprenden y vuelven en menos de 20 minutos. Así «Otra vez» no repite
     *  la misma tarjeta enseguida: vuelve cuando toca su paso (con los pasos de Ajustes, igual que el vocabulario). */
    public static List<Carta> cola(Context c, JSONObject s, List<Carta> l, int[] topes, int orden) {
        final long ahora = System.currentTimeMillis();
        List<Carta> ya = new ArrayList<>(), re = repasos(c, s, l), nu = new ArrayList<>(), luego = new ArrayList<>();
        for (Carta k : l) {
            JSONArray v = s.optJSONArray(k.cid);
            int t = tipo(v);
            if (t == 0) { if (nu.size() < topes[0]) nu.add(k); continue; }
            long due = v.optLong(1);
            if (t == 2) continue;
            if (due <= ahora) ya.add(k);
            else if (due <= ahora + 20 * 60000L) luego.add(k);
        }
        while (re.size() > topes[1]) re.remove(re.size() - 1);
        final JSONObject fs = s;
        java.util.Comparator<Carta> porHora = new java.util.Comparator<Carta>() {
            @Override public int compare(Carta a, Carta b) { return Long.compare(fs.optJSONArray(a.cid).optLong(1), fs.optJSONArray(b.cid).optLong(1)); }
        };
        java.util.Collections.sort(ya, porHora);
        java.util.Collections.sort(luego, porHora);
        List<Carta> r = new ArrayList<>(ya);
        // Mezclado: una nueva de cada tres veces, mientras no queden muchos más repasos que nuevas.
        boolean nueva = orden == 1 || (orden == 0 && nu.size() * 3 >= re.size() && ahora % 3 == 0);
        if (nueva) { r.addAll(nu); r.addAll(re); } else { r.addAll(re); r.addAll(nu); }
        r.addAll(luego);
        return r;
    }

    // Estado de una tarjeta de teoría en «temarioSRS»: [intervalo (días), vence (ms), primera vez (ms), tipo, pasos que quedan, facilidad].
    // tipo como en Anki: 1 aprendiendo, 2 repaso, 3 reaprendiendo (0 = nueva, sin entrada). Hasta la 4.30 solo había
    // las tres primeras posiciones: intervalo 0 = aprendiendo, > 0 = repaso.

    public static int tipo(JSONArray v) {
        if (v == null) return 0;
        if (v.length() >= 4) return v.optInt(3);
        return v.optDouble(0) > 0 ? 2 : 1;
    }

    /** La tarjeta de teoría como una carta de la colección, para calcularla con el mismo planificador que el vocabulario. */
    static Col.Card carta(Col col, JSONArray v) {
        Col.Card c = new Col.Card();
        int t = tipo(v);
        c.type = t;
        c.factor = 2500;
        if (t == 0) { c.queue = 0; return c; }
        c.ivl = (int) Math.round(v.optDouble(0));
        c.factor = v.length() >= 6 ? v.optInt(5, 2500) : 2500;
        c.left = v.length() >= 5 ? v.optInt(4) : col.aj.pasosAprender().length;
        long due = v.optLong(1), ini = col.inicioDia();
        int dia = col.hoyCol() + (int) Math.round((due - ini) / 86400000.0);
        if (t == 2) { c.queue = 2; c.due = dia; }
        else if (due >= ini + 86400000L) { c.queue = 3; c.due = dia; }
        else { c.queue = 1; c.due = due / 1000; }
        if (v.length() < 5 && t == 1) c.queue = 0;   // de antes de la 4.31: vuelve a empezar los pasos
        return c;
    }

    /** Lo que haría cada botón (0 Otra vez, 1 Difícil, 2 Bien, 3 Fácil): el mismo cálculo que los mazos de vocabulario. */
    public static Col.Paso paso(Col col, JSONObject s, Carta k, int boton) {
        return col.calcula(carta(col, s.optJSONArray(k.cid)), boton + 1);
    }

    public static void responde(Context c, Col col, JSONObject s, Carta k, int boton, long ms) {
        try {
            JSONArray v = s.optJSONArray(k.cid);
            Col.Paso p = paso(col, s, k, boton);
            limpiaPila(col);
            PILA.add(new String[]{k.cid, v == null ? null : v.toString(), anota(c, k.cid, boton, v, p, ms)});
            long ini = v == null ? System.currentTimeMillis() : v.optLong(2);
            long vence = p.queue == 1 ? p.due * 1000L : col.inicioDia((int) (col.hoyCol() - p.due));
            JSONArray n = new JSONArray();
            n.put(p.type == 1 ? 0 : p.ivl);
            n.put(vence);
            n.put(ini);
            n.put(p.type);
            n.put(p.left);
            n.put(p.factor);
            s.put(k.cid, n);
            col.aj.pon("temarioSRS", s.toString());
        } catch (Exception e) { /* nada */ }
    }

    /** Respuestas de hoy que se pueden deshacer, como en el vocabulario: {cid, cómo estaba la tarjeta (null = nueva), línea del historial}. */
    static final List<String[]> PILA = new ArrayList<>();
    static long diaPila;

    static void limpiaPila(Col col) { if (diaPila != col.inicioDia()) { PILA.clear(); diaPila = col.inicioDia(); } }

    /** Dónde está en la pila la última respuesta a una tarjeta de este mazo; -1 si no hay. */
    static int ultima(Col col, List<Carta> l) {
        limpiaPila(col);
        java.util.Set<String> ids = new HashSet<>();
        for (Carta k : l) ids.add(k.cid);
        for (int i = PILA.size() - 1; i >= 0; i--) if (ids.contains(PILA.get(i)[0])) return i;
        return -1;
    }

    /** Cuántas respuestas de hoy de este mazo se pueden deshacer. */
    static int cuantas(Col col, List<Carta> l) {
        limpiaPila(col);
        java.util.Set<String> ids = new HashSet<>();
        for (Carta k : l) ids.add(k.cid);
        int n = 0;
        for (String[] x : PILA) if (ids.contains(x[0])) n++;
        return n;
    }

    /** Quita la última respuesta: la tarjeta vuelve a estar como antes y el repaso deja de contar. Devuelve su cid. */
    static String deshace(Context c, Col col, JSONObject s, List<Carta> l) {
        int i = ultima(col, l);
        if (i < 0) return null;
        String[] x = PILA.remove(i);
        try {
            if (x[1] == null) s.remove(x[0]); else s.put(x[0], new JSONArray(x[1]));
            col.aj.pon("temarioSRS", s.toString());
            if (x[2] != null) {
                java.io.File f = new java.io.File(c.getFilesDir(), "temario_log.txt");
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                try (java.io.FileInputStream in = new java.io.FileInputStream(f)) {
                    byte[] b = new byte[16384];
                    for (int n; (n = in.read(b)) > 0; ) o.write(b, 0, n);
                }
                String t = o.toString("UTF-8");
                int p = t.lastIndexOf(x[2]);
                if (p >= 0) try (java.io.FileOutputStream w = new java.io.FileOutputStream(f)) {
                    w.write((t.substring(0, p) + t.substring(p + x[2].length())).getBytes("UTF-8"));
                }
            }
        } catch (Exception e) { /* la tarjeta ya ha vuelto; como mucho queda el repaso en las gráficas */ }
        return x[0];
    }


    // ---------------- Historial de repasos de las tarjetas de teoría (desde la 4.24) ----------------
    // files/temario_log.txt, una línea por respuesta: ms|cid|botón 1-4|tipo (0 aprendiendo, 1 repaso, 2 reaprendiendo)|intervalo antes|intervalo nuevo|ms pensando.
    // Los intervalos van como en el revlog de Anki: días si es positivo, segundos en negativo.

    /** Devuelve la línea escrita (para poder deshacerla) o null. */
    static String anota(Context c, String cid, int boton, JSONArray antes, Col.Paso p, long ms) {
        int t = tipo(antes);
        double ivl = t == 2 ? antes.optDouble(0) : 0;
        int tipo = t == 2 ? 1 : t == 3 ? 2 : 0;
        long ni = p.queue == 2 ? p.ivl : -p.segundos;
        String l = System.currentTimeMillis() + "|" + cid + "|" + (boton + 1) + "|" + tipo + "|" + Math.round(ivl) + "|" + ni + "|" + Math.max(0, Math.min(ms, 60000)) + "\n";
        try (java.io.FileOutputStream o = new java.io.FileOutputStream(new java.io.File(c.getFilesDir(), "temario_log.txt"), true)) {
            o.write(l.getBytes("UTF-8"));
            return l;
        } catch (Exception e) { return null; /* sin historial, la tarjeta sigue igual */ }
    }

    /** Mazo de teoría para las estadísticas (did en la base de memoria): Deutsch 1 (A1 2, A2 3), Databricks 11 (Data Engineer 12). */
    public static long didStats(int pad, int hijo) { return pad * 10 + 1 + (hijo + 1); }

    /** Los dids de un mazo de teoría y sus submazos (pad -1 = toda la gramática). */
    public static List<Long> didsStats(int pad, int hijo) {
        List<Long> r = new ArrayList<>();
        for (int p = 0; p < MAZOS.length; p++) {
            if (pad >= 0 && p != pad) continue;
            for (int h = -1; h < HIJOS[p].length; h++) if (hijo < 0 || h == hijo) r.add(didStats(p, h));
        }
        return r;
    }

    /** Las tarjetas de teoría y sus repasos como una colección de Anki en memoria (tablas cards y revlog),
     *  para que Progreso › Gramática use las mismas gráficas que Progreso › Tarjetas.
     *  Antes de la 4.24 no se guardaba cada respuesta: de entonces solo se sabe el día en que viste cada tarjeta
     *  por primera vez, y cuenta como un repaso de aprendizaje con «Bien» ese día, sin tiempo. */
    public static android.database.sqlite.SQLiteDatabase baseStats(Context c, Ajustes aj, int hoyCol) {
        android.database.sqlite.SQLiteDatabase db = android.database.sqlite.SQLiteDatabase.create(null);
        db.execSQL("CREATE TABLE cards (id INTEGER PRIMARY KEY, did INTEGER, queue INTEGER, type INTEGER, ivl INTEGER, due INTEGER, factor INTEGER)");
        db.execSQL("CREATE TABLE revlog (id INTEGER PRIMARY KEY, cid INTEGER, ease INTEGER, ivl INTEGER, lastIvl INTEGER, factor INTEGER, time INTEGER, type INTEGER)");
        JSONObject s = srs(aj);
        java.util.Map<String, Long> ids = new java.util.HashMap<>();
        long hoy = inicioHoy(), n = 0;
        db.beginTransaction();
        try {
            for (int p = 0; p < MAZOS.length; p++) for (Carta k : cartasMazo(c, p, -1)) {
                if (ids.containsKey(k.cid)) continue;
                long id = ++n;
                ids.put(k.cid, id);
                int h = p == 0 ? (k.d.g.startsWith("Repaso A1") ? 0 : 1) : 0;
                JSONArray v = s.optJSONArray(k.cid);
                int queue = 0, type = 0, ivl = 0, due = 0;
                int t = tipo(v);
                if (t == 2) { queue = 2; type = 2; ivl = (int) Math.round(v.optDouble(0)); due = hoyCol + (int) Math.round((v.optLong(1) - hoy) / 86400000.0); }
                else if (t != 0) { queue = 1; type = t; ivl = (int) Math.round(v.optDouble(0)); }
                db.execSQL("INSERT INTO cards VALUES (" + id + "," + didStats(p, h) + "," + queue + "," + type + "," + ivl + "," + due + ",2500)");
            }
            // Repasos anotados desde la 4.24.
            java.util.Set<String> conLog = new HashSet<>();
            long primero = Long.MAX_VALUE;
            java.io.File f = new java.io.File(c.getFilesDir(), "temario_log.txt");
            if (f.exists()) {
                java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(new java.io.FileInputStream(f), "UTF-8"));
                String l;
                long ultimo = 0;
                while ((l = r.readLine()) != null) {
                    String[] x = l.split("\\|");
                    if (x.length < 7 || !ids.containsKey(x[1])) continue;
                    long t = Long.parseLong(x[0]);
                    if (t <= ultimo) t = ultimo + 1;   // id único, como en Anki
                    ultimo = t;
                    primero = Math.min(primero, t);
                    conLog.add(x[1]);
                    db.execSQL("INSERT INTO revlog VALUES (" + t + "," + ids.get(x[1]) + "," + x[2] + "," + x[5] + "," + x[4] + ",2500," + x[6] + "," + x[3] + ")");
                }
                r.close();
            }
            // Antes de la 4.24: el primer día de cada tarjeta (como «Bien», sin tiempo).
            java.util.Iterator<String> it = s.keys();
            java.util.Set<Long> usados = new HashSet<>();
            while (it.hasNext()) {
                String cid = it.next();
                JSONArray v = s.optJSONArray(cid);
                if (v == null || !ids.containsKey(cid) || v.optLong(2) >= primero) continue;
                long t = v.optLong(2);
                while (!usados.add(t)) t++;
                db.execSQL("INSERT OR IGNORE INTO revlog VALUES (" + t + "," + ids.get(cid) + ",3,0,0,2500,0,0)");
            }
            db.setTransactionSuccessful();
        } catch (Exception e) { /* lo que se haya podido leer */ }
        finally { db.endTransaction(); }
        return db;
    }

    // ---------------- Ejercicios escribiendo (alemán) ----------------

    /** Una frase con su hueco: escribes la respuesta y «Mostrar» la corrige. */
    public static class Frase {
        public String f, sol, x, n, clave;
        public String[] o;      // opciones: las frases sin hueco se contestan eligiendo
        public Dia d;
    }

    /** Las 100 frases del día (10 ejercicios de 10), con la consigna de su ejercicio. */
    public static List<Frase> frases(Context c, Dia d) {
        List<Frase> l = new ArrayList<>();
        JSONArray a = ejDe(c, d.tid).optJSONArray(d.id);
        if (a == null) return l;
        for (int i = 0; i < a.length(); i++) {
            JSONObject e = a.optJSONObject(i);
            JSONArray es = e.optJSONArray("e");
            for (int k = 0; k < es.length(); k++) {
                JSONObject q = es.optJSONObject(k);
                Frase fr = new Frase();
                fr.f = q.optString("f");
                fr.sol = q.optJSONArray("o").optString(q.optInt("c"));
                fr.o = lista(q.optJSONArray("o"));
                fr.x = q.optString("x");
                fr.n = e.optString("n");
                fr.d = d;
                fr.clave = d.id + "#" + i + "#" + k;
                l.add(fr);
            }
        }
        return l;
    }

    /** Las frases que fallaste la última vez (salen primero en «Al azar de todos»). */
    public static Set<String> fallos(Ajustes aj) {
        Set<String> s = new HashSet<>();
        for (String k : aj.texto("temarioFallos", "").split("\n")) if (!k.isEmpty()) s.add(k);
        return s;
    }

    public static void fallo(Ajustes aj, String clave, boolean mal) {
        Set<String> s = fallos(aj);
        if (mal ? !s.add(clave) : !s.remove(clave)) return;
        StringBuilder b = new StringBuilder();
        for (String k : s) b.append(k).append('\n');
        aj.pon("temarioFallos", b.toString());
    }

    /** Para comparar lo escrito: sin mayúsculas, signos ni espacios de más. */
    public static String norma(String x) {
        return x.toLowerCase(Locale.GERMAN).replaceAll("[.,!?¿¡;:«»\"“”…()–-]", " ").replaceAll("\\s+", " ").trim();
    }

    static String esc(String s) { return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"); }

    // ---------------- Exámenes de Databricks (res/raw/db_examenes.json) ----------------

    static JSONArray examenes;

    public static synchronized JSONArray examenes(Context c) {
        if (examenes != null) return examenes;
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("db_examenes", "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            in.close();
            examenes = new JSONArray(new String(bo.toByteArray(), "UTF-8"));
        } catch (Exception e) { examenes = new JSONArray(); }
        return examenes;
    }

    static JSONArray banco;

    /** Preguntas sueltas por tema (res/raw/db_banco.json): no forman simulacro, solo cuentan en «Por temas». */
    public static synchronized JSONArray banco(Context c) {
        if (banco != null) return banco;
        try {
            InputStream in = c.getResources().openRawResource(c.getResources().getIdentifier("db_banco", "raw", c.getPackageName()));
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            in.close();
            banco = new JSONArray(new String(bo.toByteArray(), "UTF-8"));
        } catch (Exception e) { banco = new JSONArray(); }
        return banco;
    }

    /** Las secciones del examen oficial (guía de agosto de 2026) y su peso. */
    public static final String[] SECCIONES = {"Plataforma", "Ingesta y carga", "Transformación y modelado", "Lakeflow Jobs", "CI/CD", "Problemas y optimización", "Gobierno y seguridad"};
    public static final int[] PESOS = {6, 21, 22, 16, 10, 10, 15};
    /** Nota para aprobar el examen de Databricks, en %. */
    public static final int APROBADO_DB = 80;

    /** Sección del examen (0–6) de una pregunta, por el día en que se vio o por su «s<N>». */
    static final java.util.Map<String, Integer> secCache = new java.util.HashMap<>();

    public static synchronized int seccion(Context c, String d) {
        if (d.startsWith("s")) return Integer.parseInt(d.substring(1)) - 1;
        Integer k = secCache.get(d);
        if (k != null) return k;
        int r = seccion0(c, d);
        secCache.put(d, r);
        return r;
    }

    static int seccion0(Context c, String d) {
        for (Dia x : dias(c, "db")) if (x.f.equals(d)) {
            java.util.regex.Matcher m = java.util.regex.Pattern.compile("^(\\d+)\\.").matcher(x.g);
            if (m.find()) return Integer.parseInt(m.group(1)) - 1;
            m = java.util.regex.Pattern.compile("S(\\d+)").matcher(x.t);
            if (m.find()) return Integer.parseInt(m.group(1)) - 1;
        }
        return 0;
    }

    /** El día del temario de Databricks con esa fecha, o null. */
    public static Dia diaDb(Context c, String f) {
        for (Dia x : dias(c, "db")) if (x.f.equals(f)) return x;
        return null;
    }

    // ---------------- Preguntas tipo examen (Databricks) ----------------

    /** Una pregunta de opción única: enunciado, opciones, la correcta, la explicación y el día en que se vio (o «sN»). */
    public static class Pregunta {
        public String f, x, d;
        public String[] o;
        public int c, ex;
    }

    /** Las preguntas del simulacro n (0…). */
    public static List<Pregunta> preguntas(Context c, int n) {
        List<Pregunta> l = new ArrayList<>();
        JSONArray q;
        if (n < 0) q = banco(c);
        else {
            JSONObject e = examenes(c).optJSONObject(n);
            if (e == null) return l;
            q = e.optJSONArray("q");
        }
        for (int i = 0; q != null && i < q.length(); i++) {
            JSONObject o = q.optJSONObject(i);
            Pregunta p = new Pregunta();
            p.f = o.optString("f");
            p.x = o.optString("x");
            p.d = o.optString("d");
            p.o = lista(o.optJSONArray("o"));
            p.c = o.optInt("c");
            p.ex = n;
            l.add(p);
        }
        return l;
    }

    /** Todas las preguntas de una sección del examen (0–6), de todos los simulacros. */
    public static List<Pregunta> preguntasTema(Context c, int sec) {
        List<Pregunta> l = new ArrayList<>();
        for (int n = 0; n < examenes(c).length(); n++)
            for (Pregunta p : preguntas(c, n)) if (sec < 0 || seccion(c, p.d) == sec) l.add(p);
        for (Pregunta p : preguntas(c, -1)) if (sec < 0 || seccion(c, p.d) == sec) l.add(p);
        return l;
    }

    /** Los días del temario de Databricks que caen en la sección sec del examen. */
    public static List<Dia> diasTema(Context c, int sec) {
        List<Dia> l = new ArrayList<>();
        for (Dia d : dias(c, "db")) if (seccion(c, d.f) == sec) l.add(d);
        return l;
    }

    /** Nombres cortos de los apartados del temario de Databricks («3.2 Joins»). */
    public static final String[][] APARTADOS = {
            {"1.1", "Arquitectura"}, {"1.2", "Delta Lake"}, {"1.3", "Unity Catalog"}, {"1.4", "Cómputo"},
            {"1.5", "Elegir el cómputo"}, {"2.1", "Patrones de ingesta"}, {"2.2", "Ficheros y conectores"}, {"2.3", "COPY INTO"},
            {"2.4", "Auto Loader y esquema"}, {"2.5", "Schema evolution"}, {"2.6", "Listing o notificaciones"}, {"2.7", "Lakeflow Connect"},
            {"2.8", "JDBC, ODBC y REST"}, {"2.9", "Elegir la ingesta"}, {"2.10", "Arrays y JSON"}, {"3.1", "Bronze a silver"}, {"3.2", "Joins"}, {"3.3", "Cross join y union"},
            {"3.4", "Columnas y filas"}, {"3.5", "Funciones de arrays y listas"}, {"3.6", "Deduplicar"}, {"3.7", "Agregaciones"},
            {"3.8", "Tuning"}, {"3.9", "Capa gold"}, {"3.10", "Calidad de datos"}, {"4.1", "Lakeflow Jobs y el DAG"},
            {"4.2", "Control de flujo"}, {"4.3", "Triggers"}, {"4.4", "Triggers y parámetros"}, {"5.1", "Git Folders"},
            {"5.2", "Asset Bundles"}, {"5.3", "Desplegar bundles"}, {"5.4", "Databricks CLI"}, {"6.1", "Historial de ejecuciones"},
            {"6.2", "Salud del pipeline"}, {"6.3", "Spark UI"}, {"6.4", "Liquid Clustering"}, {"6.5", "Clusters y memoria"},
            {"7.1", "Managed y external"}, {"7.2", "Privilegios"}, {"7.3", "Máscaras y filtros"}, {"7.4", "Políticas ABAC"}};

    public static String apartado(String g) {
        for (String[] a : APARTADOS) if (a[0].equals(g)) return a[1];
        return "";
    }

    /** Color de cada sección del examen. */
    public static int colorSeccion(int sec) {
        int c = android.graphics.Color.parseColor(new String[]{"#B08A10", "#2F6FA8", "#2E7D5B", "#8A4FA8", "#C2680F", "#23898A", "#B23A60"}[Math.max(0, Math.min(6, sec))]);
        return claro(c);
    }

    /** «Se vio el lun 10 nov · Joins» o null si aún no está en el temario. */
    public static Dia dondeSeVio(Context c, Pregunta p) { return diaDb(c, p.d); }

    public static String corta(Dia d) { return d.dia + " " + MESES[d.mes - 1]; }
}
