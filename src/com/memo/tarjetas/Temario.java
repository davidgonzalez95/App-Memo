package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.graphics.Typeface;
import android.text.SpannableStringBuilder;
import android.text.Spanned;
import android.text.style.BackgroundColorSpan;
import android.text.style.ForegroundColorSpan;
import android.text.style.StyleSpan;
import android.text.style.TypefaceSpan;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.HorizontalScrollView;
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
    public static final String[] NOMBRES = {"Gramática alemana", "Databricks"};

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
                if (cIni < 0) { cIni = sb.length(); sb.append('\u2009'); }
                else {
                    sb.append('\u2009');
                    if (sb.length() > cIni) {
                        sb.setSpan(new TypefaceSpan("monospace"), cIni, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                        sb.setSpan(new BackgroundColorSpan(UI.PIEDRA), cIni, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                        sb.setSpan(new ForegroundColorSpan(UI.VERDE), cIni, sb.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    }
                    cIni = -1;
                }
            } else sb.append(ch);
        }
        return sb;
    }

    /** ¿Todo el texto en negrita? Entonces es un titulillo. */
    static boolean todoNegrita(String x) {
        return x.length() > 2 && x.charAt(0) == '\u0001' && x.charAt(x.length() - 1) == '\u0001' && x.indexOf('\u0001', 1) == x.length() - 1;
    }

    // ---------------- Pintar un día ----------------

    /** Pinta los bloques de un día (o de sus soluciones) en la columna. */
    /** Color del día que se está pintando (titulillos, cajas, código); por defecto el verde de Memo. */
    static int acento = 0;
    static int acento() { return acento != 0 ? acento : UI.VERDE; }

    public static void pinta(Activity a, LinearLayout caja, JSONArray bl, int color) {
        acento = color;
        try { pinta(a, caja, bl); } finally { acento = 0; }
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
                TextView tv = UI.texto(a, "", 15.5f, UI.TINTA);
                tv.setText(rico(a, x));
                tv.setLineSpacing(UI.dp(a, 5), 1.1f);
                v = tv;
            } else if (t.equals("li")) {
                v = punto(a, x);
                arriba = 6;
            } else if (t.equals("tabla")) {
                v = tabla(a, o.optJSONArray("filas"));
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
        TextView mk = UI.texto(a, marca.equals("•") ? "\u2022" : marca, 15.5f, marca.equals("•") ? acento() : UI.GRIS);
        if (marca.length() > 1) mk.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        f.addView(mk, new LinearLayout.LayoutParams(UI.dp(a, marca.length() > 2 ? 30 : 24), ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView tv = UI.texto(a, "", 15.5f, UI.TINTA);
        tv.setText(rico(a, resto));
        tv.setLineSpacing(UI.dp(a, 4), 1.1f);
        f.addView(tv, UI.lpPeso(1f));
        return f;
    }

    static View codigo(Activity a, String x) {
        LinearLayout f = UI.fila(a);
        f.setBackground(UI.redondo(UI.PAPEL, 10, a));
        View barra = new View(a);
        barra.setBackgroundColor(acento());
        f.addView(barra, new LinearLayout.LayoutParams(UI.dp(a, 3), ViewGroup.LayoutParams.MATCH_PARENT));
        HorizontalScrollView hs = new HorizontalScrollView(a);
        hs.setHorizontalScrollBarEnabled(false);
        TextView tv = UI.texto(a, x, 12.5f, UI.TINTA);
        tv.setTypeface(Typeface.MONOSPACE);
        tv.setLineSpacing(UI.dp(a, 2), 1.05f);
        tv.setPadding(UI.dp(a, 12), UI.dp(a, 10), UI.dp(a, 14), UI.dp(a, 10));
        hs.addView(tv);
        f.addView(hs, UI.lpPeso(1f));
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

    /** Tabla: cabecera en gris claro, filas separadas por una raya; si no cabe, se desliza de lado. */
    static View tabla(Activity a, JSONArray filas) {
        int nc = 0;
        for (int i = 0; i < filas.length(); i++) nc = Math.max(nc, filas.optJSONArray(i).length());
        int ancho = a.getResources().getDisplayMetrics().widthPixels - UI.dp(a, 44);
        // Columnas estrechas si caben; si no, cada una con un máximo y la tabla se desliza.
        int maxCol = nc <= 2 ? ancho : Math.max(UI.dp(a, 110), Math.min(UI.dp(a, 190), ancho / Math.max(1, nc - 1)));
        android.widget.TableLayout tl = new android.widget.TableLayout(a);
        boolean cabe = nc <= 3;
        if (cabe) { tl.setShrinkAllColumns(true); tl.setStretchAllColumns(false); }
        for (int i = 0; i < filas.length(); i++) {
            JSONArray fi = filas.optJSONArray(i);
            android.widget.TableRow tr = new android.widget.TableRow(a);
            if (i == 0) tr.setBackgroundColor(UI.PAPEL);
            for (int j = 0; j < nc; j++) {
                String x = j < fi.length() ? fi.optString(j) : "";
                TextView tv = UI.texto(a, "", 13.5f, i == 0 ? UI.GRIS : UI.TINTA);
                tv.setText(rico(a, i == 0 ? plano(x) : x));
                if (i == 0) tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                tv.setPadding(UI.dp(a, j == 0 ? 8 : 6), UI.dp(a, 7), UI.dp(a, 8), UI.dp(a, 7));
                if (!cabe) tv.setMaxWidth(maxCol);
                tr.addView(tv);
            }
            tl.addView(tr);
            View l = new View(a);
            l.setBackgroundColor(UI.LINEA);
            tl.addView(l, new android.widget.TableLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, Math.max(1, UI.dp(a, 1))));
        }
        if (cabe) return tl;
        HorizontalScrollView hs = new HorizontalScrollView(a);
        hs.setHorizontalScrollBarEnabled(false);
        hs.addView(tl);
        return hs;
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
        else if (g.startsWith("Repaso A1")) hex = "#5F6F86";
        else if (g.startsWith("Repaso")) hex = "#C0392B";
        else if ((m = java.util.regex.Pattern.compile("^(\\d+)\\.").matcher(g)).find()) hex = new String[]{"#5F6F86", "#2F6FA8", "#2E7D5B", "#8A4FA8", "#C2680F", "#23898A", "#B23A60"}[Math.min(6, Integer.parseInt(m.group(1)) - 1)];
        else if ((m = java.util.regex.Pattern.compile("S(\\d+)").matcher(d.t)).find()) hex = new String[]{"#5F6F86", "#2F6FA8", "#2E7D5B", "#8A4FA8", "#C2680F", "#23898A", "#B23A60"}[Math.min(6, Integer.parseInt(m.group(1)) - 1)];
        else hex = "#5F6F86";
        int c = android.graphics.Color.parseColor(hex);
        return UI.oscuro ? mezcla(c, android.graphics.Color.WHITE, 0.3f) : c;
    }

    public static int mezcla(int a, int b, float t) {
        int r = (int) (android.graphics.Color.red(a) * (1 - t) + android.graphics.Color.red(b) * t);
        int g = (int) (android.graphics.Color.green(a) * (1 - t) + android.graphics.Color.green(b) * t);
        int bl = (int) (android.graphics.Color.blue(a) * (1 - t) + android.graphics.Color.blue(b) * t);
        return android.graphics.Color.rgb(r, g, bl);
    }

    /** El color muy suave para fondos (la caja «En corto»). */
    public static int suave(int c) { return mezcla(c, UI.BLANCO, UI.oscuro ? 0.82f : 0.9f); }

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

    // ---------------- Mapa del temario (como el calendario de Foco) ----------------

    public interface AlTocar { void dia(Dia d); }

    /** Cuadrícula por semanas (columnas) y días (filas, lunes arriba): cada día del color de su capítulo, más intenso cuanto más hecho. */
    public static class Mapa extends View {
        final List<Dia> dias; final Ajustes aj; final java.util.Set<String> leidos; final AlTocar al;
        final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
        final Calendar lunes0;
        final int semanas;
        public Mapa(Context c, List<Dia> dias, Ajustes aj, java.util.Set<String> leidos, AlTocar al) {
            super(c); this.dias = dias; this.aj = aj; this.leidos = leidos; this.al = al;
            lunes0 = cal(dias.get(0));
            lunes0.add(Calendar.DAY_OF_MONTH, -((lunes0.get(Calendar.DAY_OF_WEEK) + 5) % 7));
            semanas = (int) (diasDesde(cal(dias.get(dias.size() - 1))) / 7) + 1;
        }
        long diasDesde(Calendar x) { return Math.round((x.getTimeInMillis() - lunes0.getTimeInMillis()) / 86400000.0); }
        float lado() { return Math.min((getWidth() - UI.dp(getContext(), 22)) / (float) semanas, UI.dp(getContext(), 22)); }
        @Override protected void onMeasure(int wm, int hm) {
            int w = MeasureSpec.getSize(wm);
            float l = Math.min((w - UI.dp(getContext(), 22)) / (float) semanas, UI.dp(getContext(), 22));
            setMeasuredDimension(w, (int) (l * 7 + UI.dp(getContext(), 16)));
        }
        @Override protected void onDraw(android.graphics.Canvas cv) {
            float l = lado(), x0 = UI.dp(getContext(), 18), y0 = UI.dp(getContext(), 14), gap = l * 0.14f;
            // Letras de los días a la izquierda (L, X, V) y meses arriba.
            p.setColor(UI.GRIS);
            p.setTextSize(UI.dp(getContext(), 9));
            p.setTextAlign(android.graphics.Paint.Align.LEFT);
            String[] letras = {"L", "", "X", "", "V", "", "D"};
            for (int r = 0; r < 7; r++) if (!letras[r].isEmpty()) cv.drawText(letras[r], 0, y0 + r * l + l * 0.72f, p);
            int mesAntes = -1;
            for (int s = 0; s < semanas; s++) {
                Calendar c = (Calendar) lunes0.clone();
                c.add(Calendar.DAY_OF_MONTH, s * 7);
                if (c.get(Calendar.MONTH) != mesAntes) {
                    mesAntes = c.get(Calendar.MONTH);
                    cv.drawText(MESES[mesAntes], x0 + s * l, y0 - UI.dp(getContext(), 4), p);
                }
            }
            android.graphics.RectF rr = new android.graphics.RectF();
            for (Dia d : dias) {
                long k = diasDesde(cal(d));
                int s = (int) (k / 7), r = (int) (k % 7);
                boolean le = leidos.contains(d.clave);
                float av = avance(aj, d, le);
                int col = color(d);
                rr.set(x0 + s * l + gap / 2, y0 + r * l + gap / 2, x0 + (s + 1) * l - gap / 2, y0 + (r + 1) * l - gap / 2);
                p.setStyle(android.graphics.Paint.Style.FILL);
                p.setColor(av <= 0 ? suave(col) : mezcla(suave(col), col, 0.35f + 0.65f * av));
                cv.drawRoundRect(rr, l * 0.18f, l * 0.18f, p);
                if (esHoy(d)) {
                    p.setStyle(android.graphics.Paint.Style.STROKE);
                    p.setStrokeWidth(UI.dp(getContext(), 1.5f));
                    p.setColor(UI.TINTA);
                    cv.drawRoundRect(rr, l * 0.18f, l * 0.18f, p);
                }
            }
        }
        @Override public boolean onTouchEvent(android.view.MotionEvent e) {
            if (e.getAction() == android.view.MotionEvent.ACTION_DOWN) return true;
            if (e.getAction() != android.view.MotionEvent.ACTION_UP) return false;
            float l = lado();
            int s = (int) ((e.getX() - UI.dp(getContext(), 18)) / l), r = (int) ((e.getY() - UI.dp(getContext(), 14)) / l);
            if (s < 0 || r < 0 || r > 6) return false;
            for (Dia d : dias) if (diasDesde(cal(d)) == s * 7L + r) { al.dia(d); return true; }
            return false;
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

    // ---------------- Tarjetas de repaso (mazos «Temario alemán» y «Databricks») ----------------

    public static String nombreMazo(String tid) { return tid.equals("db") ? "Databricks" : "Temario alemán"; }

    /** Un tipo de nota sencillo (anverso/reverso sin voz) de la colección. */
    public static Col.Model modeloSimple(Col col) {
        Col.Model mejor = null;
        for (Col.Model m : col.modelos.values()) {
            if (m.cloze || m.campos.size() < 2 || m.plantillas.isEmpty()) continue;
            String q = m.plantillas.get(0)[1] + m.plantillas.get(0)[2];
            if (q.contains("tts") || q.contains("{{" + (m.campos.size() > 2 ? m.campos.get(2) : "\u0000") + "}}")) continue;
            boolean basico = m.name.toLowerCase(Locale.ROOT).matches(".*(basic|básic|basico|básico|einfach).*");
            if (mejor == null || (basico && !mejor.name.toLowerCase(Locale.ROOT).matches(".*(basic|básic|basico|básico|einfach).*"))) mejor = m;
        }
        return mejor != null ? mejor : col.primerModelo();
    }

    /** Cuántas frases faltan por pasar a tarjetas. */
    public static int pendientesMazo(Context c, Ajustes aj, String tid) {
        Set<String> hechos = new HashSet<>(java.util.Arrays.asList(aj.texto("temarioMazo_" + tid, "").split(",")));
        int n = 0;
        JSONObject ej = ejDe(c, tid);
        for (Dia d : dias(c, tid)) {
            if (hechos.contains(d.id)) continue;
            JSONArray a = ej.optJSONArray(d.id);
            if (a != null) for (int i = 0; i < a.length(); i++) n += a.optJSONObject(i).optJSONArray("e").length();
        }
        return n;
    }

    public interface Avance { void va(int hechas, int total); }

    /** Pasa a tarjetas las frases de los días que aún no están: un submazo por semana. Devuelve cuántas añade. */
    public static int creaMazo(Context c, Col col, String tid, Avance av) {
        Ajustes aj = col.aj;
        Set<String> hechos = new HashSet<>(java.util.Arrays.asList(aj.texto("temarioMazo_" + tid, "").split(",")));
        Col.Model m = modeloSimple(col);
        if (m == null) return 0;
        JSONObject ej = ejDe(c, tid);
        int total = pendientesMazo(c, aj, tid), hechas = 0;
        StringBuilder lista = new StringBuilder(aj.texto("temarioMazo_" + tid, ""));
        for (Dia d : dias(c, tid)) {
            if (hechos.contains(d.id)) continue;
            JSONArray a = ej.optJSONArray(d.id);
            if (a == null) continue;
            long did = col.creaMazo(nombreMazo(tid) + "::" + semana(d));
            if (did == 0) continue;
            List<String[]> notas = new ArrayList<>();
            String pie = "<div style=\"color:#888;font-size:80%;margin-top:14px\">" + esc(rango(d).charAt(0) + rango(d).substring(1).toLowerCase(new Locale("es", "ES"))) + " · " + esc(d.t) + "</div>";
            for (int i = 0; i < a.length(); i++) {
                JSONObject e = a.optJSONObject(i);
                JSONArray es = e.optJSONArray("e");
                for (int k = 0; k < es.length(); k++) {
                    JSONObject q = es.optJSONObject(k);
                    JSONArray o = q.optJSONArray("o");
                    StringBuilder ops = new StringBuilder();
                    for (int x = 0; x < o.length(); x++) ops.append(x == 0 ? "" : "<br>").append((char) ('a' + x)).append(") ").append(esc(o.optString(x)));
                    String frase = esc(q.optString("f")).replace("___", "______").replace("\n", "<br>");
                    String anverso = "<div style=\"color:#888;font-size:80%\">" + esc(e.optString("n")) + "</div><div style=\"margin-top:8px\">" + frase
                            + "</div><div style=\"font-size:85%;margin-top:12px;color:#666\">" + ops + "</div>";
                    String reverso = "<b>" + esc(o.optString(q.optInt("c"))) + "</b><div style=\"margin-top:8px\">" + esc(q.optString("x")) + "</div>" + pie;
                    notas.add(new String[]{anverso, reverso});
                }
            }
            col.anadeVarias(did, m, notas);
            hechas += notas.size();
            if (lista.length() > 0) lista.append(',');
            lista.append(d.id);
            aj.pon("temarioMazo_" + tid, lista.toString());
            if (av != null) av.va(hechas, total);
        }
        return hechas;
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

    /** Las secciones del examen oficial (guía de agosto de 2026) y su peso. */
    public static final String[] SECCIONES = {"Plataforma", "Ingesta y carga", "Transformación y modelado", "Lakeflow Jobs", "CI/CD", "Problemas y optimización", "Gobierno y seguridad"};
    public static final int[] PESOS = {6, 21, 22, 16, 10, 10, 15};

    /** Sección del examen (0–6) de una pregunta, por el día en que se vio o por su «s<N>». */
    public static int seccion(Context c, String d) {
        if (d.startsWith("s")) return Integer.parseInt(d.substring(1)) - 1;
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
}
