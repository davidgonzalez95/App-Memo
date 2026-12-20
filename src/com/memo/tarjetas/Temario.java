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
        public String f, g, t, s, clave;
        public JSONArray b, sol;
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
                TextView tv = UI.texto(a, plano(x).toUpperCase(new Locale("es", "ES")), 11.5f, UI.VERDE);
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
        TextView mk = UI.texto(a, marca.equals("•") ? "\u2022" : marca, 15.5f, marca.equals("•") ? UI.VERDE : UI.GRIS);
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
        barra.setBackgroundColor(UI.VERDE);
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
        c.setBackground(UI.redondo(UI.VERDE_FONDO, 14, a));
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
        TextView e = UI.texto(a, t.toUpperCase(new Locale("es", "ES")), 10.5f, UI.VERDE);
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
}
