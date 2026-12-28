package com.memo.tarjetas;

import android.content.Context;
import android.database.Cursor;
import android.graphics.Color;
import android.graphics.Typeface;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

import java.util.ArrayList;
import java.util.Calendar;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Pantalla de estadisticas: todo se calcula de tu coleccion y cambia con los periodos. */
public class Estadisticas {

    public interface Elige { void k(int i); }


    final Context c;
    final float z;   // letra algo mayor cuando las gráficas van a todo el ancho del ordenador
    final Col col;
    final LinearLayout raiz;
    Col.Deck mazo;   // null = coleccion entera
    int pPron = 0, pRep = 0, pIvl = 0, pHora = 2, pBot = 2, pAna = 0;
    boolean tiempo = false;
    int anio = Calendar.getInstance().get(Calendar.YEAR);
    final Runnable eligeMazo;
    public boolean selector = true;   // el desplegable de mazo, si no lo pone la página

    static final String[] P3 = {"1 mes", "3 meses", "1 año"};
    static final int[] DIAS = {31, 91, 365};

    public Estadisticas(Context c, Col col, LinearLayout raiz, Col.Deck mazo, Runnable eligeMazo) {
        this.c = c; z = Plataforma.ancho(c) ? 1.2f : 1f; this.col = col; this.raiz = raiz; this.mazo = mazo; this.eligeMazo = eligeMazo;
    }

    /** Para Progreso › Gramática: otra base (las tarjetas de teoría, ver Temario.baseStats) y sus mazos. */
    public android.database.sqlite.SQLiteDatabase otraDb;
    public List<Long> dids;

    android.database.sqlite.SQLiteDatabase db() { return otraDb != null ? otraDb : col.db; }

    List<Long> idsMazo() { return dids != null ? dids : mazo == null ? null : col.idsSubarbol(mazo); }

    String filtroCartas() {
        List<Long> l = idsMazo();
        return l == null ? "" : " AND did IN " + Col.enLista(l);
    }

    String filtroLog() {
        // type 4 = cambios manuales (reiniciar, cambiar fecha, importar): no son repasos de verdad.
        String real = " AND type<4 AND ease>0";
        List<Long> l = idsMazo();
        return l == null ? real : real + " AND cid IN (SELECT id FROM cards WHERE did IN " + Col.enLista(l) + ")";
    }

    public void pinta() {
        // Al cambiar de año o de periodo te quedas donde estabas.
        android.view.ViewParent vp = raiz.getParent();
        while (vp != null && !(vp instanceof android.widget.ScrollView)) vp = vp.getParent();
        final android.widget.ScrollView sv = (android.widget.ScrollView) vp;
        final int y = sv == null ? 0 : sv.getScrollY();
        if (sv != null) sv.post(new Runnable() { @Override public void run() { sv.scrollTo(0, y); } });
        raiz.removeAllViews();
        // Selector de mazo
        if (selector) {
        LinearLayout sel = UI.fila(c);
        TextView chip = UI.chipColor(c, (mazo == null ? "Toda la colección" : col.nombreLargo(mazo)) + "  ▾", UI.VERDE, UI.VERDE_SUAVE);
        chip.setTextSize(14);
        chip.setPadding(UI.dp(c, 14), UI.dp(c, 9), UI.dp(c, 14), UI.dp(c, 9));
        UI.pulsable(chip);
        chip.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { eligeMazo.run(); } });
        sel.addView(chip);
        raiz.addView(sel);
        UI.margen(sel, c, 0, 0, 0, 6);
        }

        // Lo que de verdad sirve para estudiar; el resto, plegado.
        calendario();
        conteo();
        pronostico();
        repasos();
        intervalos();
        if (col.aj.si("statsAvanzadas", false)) {
            hoy();
            retencion();
            facilidad();
            horas();
            botones();
            anadidas();
        }
    }


    /** Primer año con repasos (en el mazo elegido). */
    int anioMin() {
        try (android.database.Cursor q = db().rawQuery("SELECT min(id) FROM revlog WHERE 1=1" + filtroLog(), null)) {
            if (q.moveToFirst() && !q.isNull(0)) {
                Calendar k = Calendar.getInstance();
                k.setTimeInMillis(q.getLong(0));
                return k.get(Calendar.YEAR);
            }
        }
        return Calendar.getInstance().get(Calendar.YEAR);
    }

    // ---------- piezas ----------

    /** Fondo de cada gráfica, el de AnkiDroid. */
    static int TARJ = 0;
    LinearLayout seccion(String titulo, String explica) {
        TARJ = UI.azul ? 0xFF3666B0 : UI.oscuro ? 0xFF2F2F31 : 0xFFFFFFFF;
        // Cada gráfica en su tarjeta, como en AnkiDroid: título grande a la izquierda y explicación centrada.
        LinearLayout s = UI.columna(c);
        s.setPadding(UI.dp(c, 18), UI.dp(c, 16), UI.dp(c, 18), UI.dp(c, 18));
        android.graphics.drawable.GradientDrawable g = new android.graphics.drawable.GradientDrawable();
        // Plana, con borde fino y esquinas apenas redondeadas (la sombra solo salía por abajo en el tema claro).
        g.setColor(TARJ);
        g.setCornerRadius(UI.dp(c, 4));
        g.setStroke(Math.max(1, UI.dp(c, 1)), UI.azul ? 0xFF4A78C0 : UI.oscuro ? 0xFF3A3B42 : 0xFFDDDCD8);
        s.setBackground(g);
        TextView t = UI.texto(c, titulo, 27, UI.TINTA);
        s.addView(t);
        View raya = new View(c);
        raya.setBackgroundColor(UI.azul ? 0xFF6189CB : UI.oscuro ? 0xFF55565A : 0xFFD6D6D6);
        s.addView(raya, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, Math.max(1, UI.dp(c, 1))));
        UI.margen(raya, c, 0, 10, 0, 0);
        if (explica != null) {
            TextView e = UI.texto(c, explica, 13.5f * z, UI.TINTA);
            e.setGravity(Gravity.CENTER);
            s.addView(e);
            UI.margen(e, c, 0, 12, 0, 0);
            ((LinearLayout.LayoutParams) e.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
        raiz.addView(s);
        UI.margen(s, c, 0, 6, 0, 12);
        return s;
    }

    View segmentos(String[] ops, int actual, final Elige al) {
        LinearLayout f = UI.fila(c);
        f.setGravity(Gravity.CENTER);
        int azul = UI.azul ? 0xFFD2E2FF : UI.oscuro ? 0xFF9CC4FF : 0xFF1A73E8;
        for (int i = 0; i < ops.length; i++) {
            final int k = i;
            LinearLayout op = UI.fila(c);
            op.setGravity(Gravity.CENTER_VERTICAL);
            op.setPadding(UI.dp(c, 3), UI.dp(c, 6), UI.dp(c, 3), UI.dp(c, 6));
            View circ = new View(c);
            android.graphics.drawable.GradientDrawable d = new android.graphics.drawable.GradientDrawable();
            d.setShape(android.graphics.drawable.GradientDrawable.OVAL);
            if (i == actual) { d.setColor(azul); d.setStroke(UI.dp(c, 3), mezcla(azul, TARJ, 0.45f)); }
            else { d.setColor(0); d.setStroke(Math.max(1, UI.dp(c, 1.5f)), UI.GRIS); }
            circ.setBackground(d);
            op.addView(circ, new LinearLayout.LayoutParams(UI.dp(c, 16), UI.dp(c, 16)));
            TextView b = UI.texto(c, ops[i], 13.5f * z, UI.TINTA);
            b.setMaxLines(1);
            try {   // con letra grande, el texto se encoge para que quepan todas las opciones en la fila
                TextView.class.getMethod("setAutoSizeTextTypeUniformWithConfiguration", int.class, int.class, int.class, int.class)
                        .invoke(b, 9, Math.round(13.5f * UI.ESCALA), 1, android.util.TypedValue.COMPLEX_UNIT_SP);
            } catch (Exception e) { b.setEllipsize(android.text.TextUtils.TruncateAt.END); }
            op.addView(b, new LinearLayout.LayoutParams(0, Math.round(UI.dp(c, 24) * z), 1));
            UI.margen(b, c, 5, 0, 0, 0);
            b.setGravity(Gravity.CENTER_VERTICAL);
            UI.pulsable(op);
            op.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { al.k(k); pinta(); } });
            f.addView(op, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, ops[i].length() + 4));
        }
        return f;
    }

    static int mezcla(int a, int b, float f) { return Graficos.mezcla(a, b, f); }

    void pon(LinearLayout s, View v, int arriba) {
        s.addView(v);
        UI.margen(v, c, 0, arriba, 0, 0);
        ViewGroup.LayoutParams lp = v.getLayoutParams();
        lp.width = ViewGroup.LayoutParams.MATCH_PARENT;
        v.setLayoutParams(lp);
    }

    /** Como en AnkiDroid: la etiqueta acaba en el centro y el valor empieza ahí, así todos los números quedan en columna. */
    void dato(LinearLayout s, String k, String v) {
        LinearLayout f = UI.fila(c);
        TextView a = UI.texto(c, k + ":", 13.5f * z, UI.GRIS);
        a.setGravity(Gravity.END);
        TextView b = UI.texto(c, v, 13.5f * z, UI.TINTA);
        b.setGravity(Gravity.START);
        for (TextView x : new TextView[]{a, b}) {
            x.setMaxLines(1);
            try {   // API 26: el texto se encoge para caber en una línea
                TextView.class.getMethod("setAutoSizeTextTypeUniformWithConfiguration", int.class, int.class, int.class, int.class)
                        .invoke(x, 9, 14, 1, android.util.TypedValue.COMPLEX_UNIT_SP);
            } catch (Exception e) { x.setEllipsize(android.text.TextUtils.TruncateAt.END); }
        }
        f.addView(a, new LinearLayout.LayoutParams(0, Math.round(UI.dp(c, 22) * z), 1.35f));
        f.addView(b, new LinearLayout.LayoutParams(0, Math.round(UI.dp(c, 22) * z), 0.65f));
        UI.margen(b, c, 8, 0, 0, 0);
        pon(s, f, 4);
    }

    /** Tabla centrada: color, nombre, número y porcentaje, cada uno en su columna. */
    void leyenda(LinearLayout s, String[] nombres, int[] colores, String[] valores) { leyenda(s, nombres, colores, valores, null); }

    void leyenda(LinearLayout s, String[] nombres, int[] colores, String[] valores, String[] pcts) {
        for (int i = 0; i < nombres.length; i++) {
            LinearLayout f = UI.fila(c);
            f.setGravity(Gravity.CENTER);
            View punto = new View(c);
            if (colores != null && i < colores.length) punto.setBackground(UI.redondo(colores[i], 2, c));
            f.addView(punto, new LinearLayout.LayoutParams(UI.dp(c, 10), UI.dp(c, 10)));
            TextView n = UI.texto(c, nombres[i], 14 * z, UI.TINTA);
            n.setSingleLine(true);
            f.addView(n, new LinearLayout.LayoutParams(UI.dp(c, 128 * z), ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(n, c, 10, 0, 0, 0);
            TextView v = UI.texto(c, valores == null ? "" : valores[i], 14 * z, UI.TINTA);
            v.setGravity(Gravity.END);
            f.addView(v, new LinearLayout.LayoutParams(UI.dp(c, 70 * z), ViewGroup.LayoutParams.WRAP_CONTENT));
            TextView pc = UI.texto(c, pcts == null ? "" : pcts[i], 14 * z, UI.TINTA);
            pc.setGravity(Gravity.END);
            f.addView(pc, new LinearLayout.LayoutParams(UI.dp(c, 70 * z), ViewGroup.LayoutParams.WRAP_CONTENT));
            pon(s, f, 7);
        }
    }

    interface Titulo { String de(int i); }

    static String fecha(int offDias) {
        Calendar k = Calendar.getInstance();
        k.add(Calendar.DAY_OF_MONTH, offDias);
        return new java.text.SimpleDateFormat("EEE d MMM", new Locale("es", "ES")).format(k.getTime()).replace(".", "");
    }

    static String n0(float v) { return String.format(new Locale("es", "ES"), "%,d", Math.round(v)); }

    /** Debajo de la grafica: al tocar una barra se ve que hay en ella. Cada parte va en su fila, con los números en columna;
     *  salen todas, también las que están a cero, para que el recuadro no cambie de alto de una barra a otra. */
    void tocable(LinearLayout s, final Graficos.Barras b, final String[] seg, final Titulo t, final String unidad) {
        final LinearLayout det = UI.columna(c);
        det.setBackground(UI.redondo(UI.PIEDRA, 10, c));
        det.setPadding(UI.dp(c, 11), UI.dp(c, 9), UI.dp(c, 11), UI.dp(c, 9));
        final TextView tit = UI.texto(c, "Toca una barra para ver el detalle.", 13 * z, UI.GRIS);
        pon(det, tit, 0);
        final LinearLayout filas = UI.columna(c);
        pon(det, filas, 0);
        b.oyente = new Graficos.Barras.Oyente() {
            @Override public void toca(int i) {
                float[] v = b.datos[i];
                float tot = 0;
                for (float x : v) tot += x;
                tit.setTextColor(UI.TINTA);
                tit.setText(android.text.Html.fromHtml("<b>" + t.de(i) + "</b> · " + n0(tot) + " " + unidad));
                filas.removeAllViews();
                if (seg == null || v.length < 2) return;
                for (int j = 0; j < v.length && j < seg.length; j++) pon(filas, parte(b.colores[j], seg[j], n0(v[j])), j == 0 ? 6 : 4);
            }
        };
        pon(s, det, 6);
    }

    /** Una fila del detalle: color de la gráfica, nombre y número. */
    LinearLayout parte(int color, String nombre, String valor) {
        LinearLayout f = UI.fila(c);
        f.setGravity(Gravity.CENTER_VERTICAL);
        View punto = new View(c);
        punto.setBackground(UI.redondo(color, 2, c));
        f.addView(punto, new LinearLayout.LayoutParams(UI.dp(c, 10), UI.dp(c, 10)));
        TextView n = UI.texto(c, nombre, 13 * z, UI.TINTA);
        n.setSingleLine(true);
        f.addView(n, new LinearLayout.LayoutParams(UI.dp(c, 134 * z), ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(n, c, 10, 0, 0, 0);
        TextView v = UI.negrita(c, valor, 13 * z, UI.TINTA);
        v.setSingleLine(true);
        v.setGravity(Gravity.END);
        f.addView(v, new LinearLayout.LayoutParams(UI.dp(c, 48 * z), ViewGroup.LayoutParams.WRAP_CONTENT));
        return f;
    }

    Titulo futuro(final int grupo) {
        return new Titulo() { public String de(int i) {
            if (grupo == 1) return i == 0 ? "Hoy" : i == 1 ? "Mañana" : fecha(i);
            return "Del " + fecha(i * grupo) + " al " + fecha(i * grupo + grupo - 1);
        } };
    }

    Titulo pasado(final int nb, final int grupo) {
        return new Titulo() { public String de(int i) {
            int hace = (nb - 1 - i) * grupo;
            if (grupo == 1) return hace == 0 ? "Hoy" : hace == 1 ? "Ayer" : fecha(-hace);
            return "Del " + fecha(-(hace + grupo - 1)) + " al " + fecha(-hace);
        } };
    }

    int entero(String sql) {
        try (Cursor k = db().rawQuery(sql, null)) { return k.moveToFirst() ? k.getInt(0) : 0; }
    }

    static String pct(double v) { return String.format(Locale.US, "%.1f", v).replace('.', ',') + " %"; }

    // ---------- secciones ----------

    void hoy() {
        LinearLayout s = seccion("Hoy", null);
        long ini = col.inicioDia();
        try (Cursor k = db().rawQuery("SELECT count(), coalesce(sum(time),0), sum(ease=1), sum(type=0), sum(type=1), sum(type=2) FROM revlog WHERE id>" + ini + filtroLog(), null)) {
            k.moveToFirst();
            int n = k.getInt(0);
            if (n == 0) {
                pon(s, UI.texto(c, "Hoy no has estudiado ninguna tarjeta.", 15 * z, UI.TINTA), 8);
                return;
            }
            long seg = k.getLong(1) / 1000;
            dato(s, "Tarjetas", String.valueOf(n));
            dato(s, "Tiempo", (seg < 60 ? seg + " s" : Math.round(seg / 60.0) + " min") + " (" + (seg / Math.max(1, n)) + " s/tarjeta)");
            int otra = k.getInt(2);
            dato(s, "Acertadas", pct(100.0 * (n - otra) / n));
            dato(s, "Otra vez", String.valueOf(otra));
            dato(s, "Aprendiendo", String.valueOf(k.getInt(3)));
            dato(s, "Repasos", String.valueOf(k.getInt(4)));
            dato(s, "Reaprendiendo", String.valueOf(k.getInt(5)));
        }
    }

    void pronostico() {
        LinearLayout s = seccion("Pronóstico", "El número de repasos programados en el futuro.");
        pon(s, segmentos(P3, pPron, new Elige() { public void k(int i) { pPron = i; } }), 12);
        int dias = DIAS[pPron];
        int hoy = col.hoyCol();
        int grupo = pPron == 2 ? 7 : 1;
        int nb = (dias + grupo - 1) / grupo;
        float[][] d = new float[nb][2];
        int total = 0, manana = 0;
        try (Cursor k = db().rawQuery("SELECT due-" + hoy + ", ivl>=21, count() FROM cards WHERE queue IN (2,3) AND due<" + (hoy + dias) + filtroCartas() + " GROUP BY 1,2", null)) {
            while (k.moveToNext()) {
                int dia = Math.max(0, k.getInt(0));
                int n = k.getInt(2);
                d[dia / grupo][k.getInt(1)] += n;
                total += n;
                if (dia == 1) manana += n;
            }
        }
        int apr = entero("SELECT count() FROM cards WHERE queue=1" + filtroCartas());
        d[0][0] += apr;
        total += apr;
        Graficos.Barras b = new Graficos.Barras(c);
        b.pon(d, new int[]{UI.G_JOVEN, UI.G_MADURA}, etiquetasDias(nb, grupo, false), true);
        pon(s, b, 12);
        tocable(s, b, new String[]{"Jóvenes", "Maduras"}, futuro(grupo), "repasos");
        leyendaCorta(s, new String[]{"Jóvenes", "Maduras"}, new int[]{UI.G_JOVEN, UI.G_MADURA});
        double carga = 0;
        try (Cursor k = db().rawQuery("SELECT sum(1.0/max(1,ivl)) FROM cards WHERE queue=2" + filtroCartas(), null)) {
            if (k.moveToFirst()) carga = k.getDouble(0);
        }
        dato(s, "Total", total + " repasos");
        dato(s, "Promedio", Math.round(total / (double) dias) + " revisiones/día");
        dato(s, "Programadas para mañana", manana + " repasos");
        dato(s, "Carga diaria", Math.round(carga) + " revisiones/día");
    }

    /** Leyenda centrada en rejilla de dos columnas de ancho fijo: los cuadritos quedan en columna. */
    void leyendaCorta(LinearLayout s, String[] n, int[] col) {
        if (true) return;   // AnkiDroid no pone leyenda en estas gráficas
        LinearLayout g = UI.columna(c);
        g.setGravity(Gravity.CENTER_HORIZONTAL);
        LinearLayout f = null;
        for (int i = 0; i < n.length; i++) {
            if (i % 2 == 0) { f = UI.fila(c); g.addView(f); if (i > 0) UI.margen(f, c, 0, 6, 0, 0); }
            LinearLayout celda = UI.fila(c);
            celda.setGravity(Gravity.CENTER_VERTICAL);
            View p = new View(c);
            p.setBackground(UI.redondo(col[i], 2, c));
            celda.addView(p, new LinearLayout.LayoutParams(UI.dp(c, 10), UI.dp(c, 10)));
            TextView t = UI.texto(c, n[i], 13 * z, UI.GRIS);
            t.setSingleLine(true);
            celda.addView(t);
            UI.margen(t, c, 8, 0, 0, 0);
            f.addView(celda, new LinearLayout.LayoutParams(UI.dp(c, 132), ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        pon(s, g, 8);
        ((LinearLayout.LayoutParams) g.getLayoutParams()).gravity = Gravity.CENTER_HORIZONTAL;
    }

    String[] etiquetasDias(int nb, int grupo, boolean pasado) {
        String[] e = new String[nb];
        int cada = nb <= 31 ? 5 : nb <= 60 ? 10 : 15;
        for (int i = 0; i < nb; i++) {
            int dia = pasado ? -(nb - 1 - i) * grupo : i * grupo;
            if (i % cada == 0 || i == nb - 1) e[i] = grupo == 7 ? (dia / 7) + " sem" : String.valueOf(dia);
        }
        return e;
    }

    void calendario() {
        LinearLayout s = seccion("Calendario", null);
        LinearLayout f = UI.fila(c);
        f.setGravity(Gravity.CENTER);
        // Botones cuadrados ◄ ► como en Anki.
        TextView ant = UI.texto(c, "◄", 12 * z, UI.TINTA), sig = UI.texto(c, "►", 12 * z, UI.TINTA);
        for (TextView x : new TextView[]{ant, sig}) {
            x.setGravity(Gravity.CENTER);
            x.setBackground(UI.borde(UI.azul ? 0xFF3A6BB6 : UI.oscuro ? 0xFF242426 : 0xFFF2F2F2, UI.azul ? 0xFF6189CB : UI.oscuro ? 0xFF55565A : 0xFFCCCCCC, 5, c));
            UI.pulsable(x);
        }
        TextView a = UI.texto(c, String.valueOf(anio), 14 * z, UI.TINTA);
        a.setPadding(UI.dp(c, 22), 0, UI.dp(c, 22), 0);
        // Solo los años en los que has estudiado.
        final int min = anioMin(), max = Calendar.getInstance().get(Calendar.YEAR);
        if (anio < min) anio = min;
        if (anio > max) anio = max;
        ant.setEnabled(anio > min); ant.setAlpha(anio > min ? 1f : 0.25f);
        sig.setEnabled(anio < max); sig.setAlpha(anio < max ? 1f : 0.25f);
        ant.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (anio > min) { anio--; pinta(); } } });
        sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (anio < max) { anio++; pinta(); } } });
        f.addView(ant, new LinearLayout.LayoutParams(UI.dp(c, 34), UI.dp(c, 28)));
        f.addView(a);
        f.addView(sig, new LinearLayout.LayoutParams(UI.dp(c, 34), UI.dp(c, 28)));
        pon(s, f, 14);
        Calendar i0 = Calendar.getInstance(); i0.clear(); i0.set(anio, 0, 1);
        Calendar i1 = Calendar.getInstance(); i1.clear(); i1.set(anio + 1, 0, 1);
        long corte = col.aj.horaCorte() * 3600000L;
        Map<Integer, Integer> m = new HashMap<>();
        int dias = 0, total = 0;
        try (Cursor k = db().rawQuery("SELECT id FROM revlog WHERE id>=" + (i0.getTimeInMillis() + corte) + " AND id<" + (i1.getTimeInMillis() + corte) + filtroLog(), null)) {
            Calendar d = Calendar.getInstance(java.util.TimeZone.getTimeZone("UTC"));
            while (k.moveToNext()) {
                d.setTimeInMillis(col.diaEstudio(k.getLong(0)) * 86400000L);
                int clave = d.get(Calendar.YEAR) * 10000 + (d.get(Calendar.MONTH) + 1) * 100 + d.get(Calendar.DAY_OF_MONTH);
                Integer v = m.get(clave);
                if (v == null) dias++;
                m.put(clave, v == null ? 1 : v + 1);
                total++;
            }
        }
        Graficos.Calendario cal = new Graficos.Calendario(c);
        cal.pon(anio, m);
        pon(s, cal, 12);
        // Al tocar un día sale el detalle, como el globo de Anki.
        final LinearLayout det = UI.columna(c);
        det.setBackground(UI.redondo(UI.azul ? 0xFF3A6BB6 : UI.oscuro ? 0xFF232325 : 0xFFF3F3F3, 8, c));
        det.setPadding(UI.dp(c, 12), UI.dp(c, 10), UI.dp(c, 12), UI.dp(c, 12));
        det.setVisibility(View.GONE);
        cal.oyente = new Graficos.Calendario.OyenteDia() {
            @Override public void toca(int clave) { det.setVisibility(View.VISIBLE); dia(det, clave); }
        };
        pon(s, det, 10);
    }

    /** Lo que hiciste un dia concreto del calendario. */
    void dia(LinearLayout det, int clave) {
        det.removeAllViews();
        Calendar d = Calendar.getInstance();
        d.clear();
        d.set(clave / 10000, (clave / 100) % 100 - 1, clave % 100, col.aj.horaCorte(), 0);
        long a = d.getTimeInMillis();
        Calendar sig = (Calendar) d.clone();
        sig.add(Calendar.DAY_OF_MONTH, 1);
        long b = sig.getTimeInMillis();
        String t = new java.text.SimpleDateFormat("EEEE, d 'de' MMMM", new Locale("es", "ES")).format(d.getTime());
        TextView tit = UI.negrita(c, t.substring(0, 1).toUpperCase() + t.substring(1), 14.5f * z, UI.TINTA);
        tit.setGravity(Gravity.CENTER);
        pon(det, tit, 0);
        try (Cursor k = db().rawQuery("SELECT count(), coalesce(sum(time),0), sum(ease=1), sum(type=0), sum(type=1 AND lastIvl<21), sum(type=1 AND lastIvl>=21), sum(type=2) FROM revlog WHERE id>=" + a + " AND id<" + b + filtroLog(), null)) {
            k.moveToFirst();
            int n = k.getInt(0);
            if (n == 0) { dato(det, "Repasos", "ese día no estudiaste"); return; }
            dato(det, "Repasos", n0(n));
            dato(det, "Tiempo", Math.max(1, Math.round(k.getLong(1) / 60000.0)) + " min");
            dato(det, "Acertadas", Math.round(100.0 * (n - k.getInt(2)) / n) + " %");
            String[] nom = {"Aprendiendo", "Jóvenes", "Maduras", "Reaprendiendo", "Otra vez"};
            int[] v = {k.getInt(3), k.getInt(4), k.getInt(5), k.getInt(6), k.getInt(2)};
            for (int i = 0; i < 5; i++) dato(det, nom[i], n0(v[i]));
        }
    }

    void repasos() {
        LinearLayout s = seccion("Repasos", "El número de preguntas que has respondido.");
        pon(s, segmentos(P3, pRep, new Elige() { public void k(int i) { pRep = i; } }), 12);
        tiempo = false;
        int dias = DIAS[pRep];
        int grupo = pRep == 2 ? 7 : 1;
        int nb = (dias + grupo - 1) / grupo;
        float[][] d = new float[nb][4];
        long ini = col.inicioDia();
        long desde = col.inicioDia(dias - 1);
        int hoy = col.diaEstudio(ini);
        boolean[] estudiado = new boolean[dias];
        float total = 0;
        try (Cursor k = db().rawQuery("SELECT id, type, lastIvl, time FROM revlog WHERE id>=" + desde + filtroLog(), null)) {
            while (k.moveToNext()) {
                int hace = Math.max(0, hoy - col.diaEstudio(k.getLong(0)));
                if (hace < 0 || hace >= dias) continue;
                estudiado[hace] = true;
                int tipo = k.getInt(1), parte;
                if (tipo == 0 || tipo == 3) parte = 3;
                else if (tipo == 2) parte = 2;
                else parte = k.getInt(2) >= 21 ? 0 : 1;
                float v = tiempo ? k.getInt(3) / 60000f : 1;
                d[nb - 1 - hace / grupo][parte] += v;
                total += v;
            }
        }
        int nEst = 0;
        for (boolean e : estudiado) if (e) nEst++;
        Graficos.Barras b = new Graficos.Barras(c);
        int[] cols = {UI.G_MADURA, UI.G_JOVEN, UI.G_REAP, UI.G_APR};
        String[] partes = {"Maduras", "Jóvenes", "Reaprendiendo", "Aprendiendo"};
        b.pon(d, cols, etiquetasDias(nb, grupo, true), true);
        pon(s, b, 16);
        tocable(s, b, partes, pasado(nb, grupo), "repasos");
        leyendaCorta(s, partes, cols);
        dato(s, "Días estudiados", nEst + " de " + dias + " (" + pct(100.0 * nEst / dias) + ")");
        dato(s, "Total", Math.round(total) + " repasos");
        dato(s, "Si hubieses estudiado todos los días", Math.round(total / dias) + " revisiones/día");
        dato(s, "Promedio en los días estudiados", Math.round(total / Math.max(1, nEst)) + " revisiones/día");
    }

    void conteo() {
        String f = filtroCartas();
        int nuevas = entero("SELECT count() FROM cards WHERE queue=0" + f);
        int apr = entero("SELECT count() FROM cards WHERE queue IN (1,3) AND type<>3" + f);
        int reap = entero("SELECT count() FROM cards WHERE queue IN (1,3) AND type=3" + f);
        int jov = entero("SELECT count() FROM cards WHERE queue=2 AND ivl<21" + f);
        int mad = entero("SELECT count() FROM cards WHERE queue=2 AND ivl>=21" + f);
        int tot = nuevas + apr + reap + jov + mad;
        int vistas = tot - nuevas;
        LinearLayout s = seccion("Tarjetas", null);
        // Lo aprendido primero y en color; las nuevas, en gris al final, para que no tapen el progreso.
        int[] v = {nuevas, apr, reap, jov, mad};
        int[] cols = {UI.G_NUEVA, UI.G_APR, UI.G_REAP, UI.G_JOVEN, UI.G_MADURA};
        String[] n = {"Nuevas", "Aprendiendo", "Reaprendiendo", "Jóvenes", "Maduras"};
        Graficos.Tarta d = new Graficos.Tarta(c);
        float[] fv = new float[v.length];
        for (int i = 0; i < v.length; i++) fv[i] = v[i];
        d.pon(fv, cols);
        pon(s, d, 10);
        String[] val = new String[v.length + 1], pc = new String[v.length + 1], nn = new String[v.length + 1];
        for (int i = 0; i < v.length; i++) { nn[i] = n[i]; val[i] = n0(v[i]); pc[i] = pct(tot == 0 ? 0 : 100.0 * v[i] / tot); }
        nn[v.length] = "Tarjetas totales"; val[v.length] = n0(tot); pc[v.length] = "";
        leyenda(s, nn, cols, val, pc);
    }

    void intervalos() {
        LinearLayout s = seccion("Intervalos", "Días hasta que vuelvan a aparecer las tarjetas en repaso.");
        String[] ops = {"1 mes", "3 meses", "1 año", "Todo"};
        pon(s, segmentos(ops, pIvl, new Elige() { public void k(int i) { pIvl = i; } }), 12);
        int tope = pIvl == 0 ? 31 : pIvl == 1 ? 91 : pIvl == 2 ? 365 : Math.max(31, entero("SELECT max(ivl) FROM cards WHERE queue=2" + filtroCartas()));
        int grupo = Math.max(1, (int) Math.ceil(tope / 60.0));
        int nb = tope / grupo + 1;
        float[][] d = new float[nb][1];
        List<Integer> todos = new ArrayList<>();
        try (Cursor k = db().rawQuery("SELECT ivl FROM cards WHERE queue=2" + filtroCartas() + " ORDER BY ivl", null)) {
            while (k.moveToNext()) {
                int iv = k.getInt(0);
                todos.add(iv);
                if (iv <= tope) d[iv / grupo][0]++;
            }
        }
        Graficos.Barras b = new Graficos.Barras(c);
        String[] et = new String[nb];
        for (int i = 0; i < nb; i++) if (i % Math.max(1, nb / 6) == 0) et[i] = String.valueOf(i * grupo);
        b.pon(d, new int[]{UI.G_NUEVA}, et, true);
        pon(s, b, 12);
        final int gI = grupo;
        tocable(s, b, null, new Titulo() { public String de(int i) { return gI == 1 ? i + " días" : "De " + (i * gI) + " a " + (i * gI + gI - 1) + " días"; } }, "tarjetas");
        int med = todos.isEmpty() ? 0 : todos.get(todos.size() / 2);
        dato(s, "Intervalo mediano", med < 31 ? med + " días" : String.format(Locale.US, "%.2f", med / 30.0).replace('.', ',') + " meses");
    }

    void facilidad() {
        LinearLayout s = seccion("Facilidad de la tarjeta", "Cuanto más baja sea la facilidad, más a menudo aparecerá la tarjeta.");
        int nb = 18; // 130% .. 300%+
        float[][] d = new float[nb][1];
        List<Integer> todos = new ArrayList<>();
        try (Cursor k = db().rawQuery("SELECT factor FROM cards WHERE queue=2 AND factor>0" + filtroCartas() + " ORDER BY factor", null)) {
            while (k.moveToNext()) {
                int f = k.getInt(0);
                todos.add(f);
                d[Math.max(0, Math.min(nb - 1, (f - 1300) / 100))][0]++;
            }
        }
        String[] et = new String[nb];
        for (int i = 0; i < nb; i += 4) et[i] = (130 + i * 10) + "%";
        Graficos.Barras b = new Graficos.Barras(c);
        b.pon(d, new int[]{UI.G_MADURA}, et, false);
        pon(s, b, 12);
        tocable(s, b, null, new Titulo() { public String de(int i) { return i == 17 ? "300 % o más" : (130 + i * 10) + "–" + (139 + i * 10) + " %"; } }, "tarjetas");
        dato(s, "Facilidad mediana", todos.isEmpty() ? "—" : (todos.get(todos.size() / 2) / 10) + " %");
    }

    void retencion() {
        LinearLayout s = seccion("Retención actual", "Tasa de tarjetas acertadas que tengan un intervalo de 1 día o más.");
        long ini = col.inicioDia();
        String[] filas = {"Hoy", "Ayer", "La semana pasada", "El mes pasado", "El año pasado"};
        long[][] rango = {{ini, Long.MAX_VALUE}, {col.inicioDia(1), ini}, {col.inicioDia(7), ini}, {col.inicioDia(30), ini}, {col.inicioDia(365), ini}};
        LinearLayout cab = filaTabla("", "Jóvenes", "Maduras", "Total", "Recuento", true);
        pon(s, cab, 10);
        for (int i = 0; i < filas.length; i++) {
            try (Cursor k = db().rawQuery("SELECT sum(lastIvl<21), sum(lastIvl<21 AND ease>1), sum(lastIvl>=21), sum(lastIvl>=21 AND ease>1) FROM revlog WHERE type=1 AND lastIvl>=1 AND id>=" + rango[i][0] + " AND id<" + rango[i][1] + filtroLog(), null)) {
                k.moveToFirst();
                int jy = k.getInt(0), jo = k.getInt(1), my = k.getInt(2), mo = k.getInt(3);
                pon(s, UI.linea(c), 6);
                pon(s, filaTabla(filas[i], jy == 0 ? "N/A" : pct(100.0 * jo / jy), my == 0 ? "N/A" : pct(100.0 * mo / my),
                        jy + my == 0 ? "N/A" : pct(100.0 * (jo + mo) / (jy + my)), String.valueOf(jy + my), false), 6);
            }
        }
    }

    LinearLayout filaTabla(String a, String b, String d, String e, String f, boolean cabecera) {
        LinearLayout fila = UI.fila(c);
        String[] v = {a, b, d, e, f};
        float[] pesos = {1.5f, 1, 1, 1, 1};
        for (int i = 0; i < v.length; i++) {
            TextView t = cabecera ? UI.negrita(c, v[i], 12 * z, UI.GRIS) : UI.texto(c, v[i], 13.5f * z, i == 4 ? UI.GRIS : UI.TINTA);
            t.setGravity(i == 0 ? Gravity.START : Gravity.END);
            fila.addView(t, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, pesos[i]));
        }
        return fila;
    }

    void horas() {
        LinearLayout s = seccion("Distribución horaria", "Repasos según la hora del día.");
        pon(s, segmentos(P3, pHora, new Elige() { public void k(int i) { pHora = i; } }), 12);
        long desde = col.inicioDia(DIAS[pHora]);
        float[][] d = new float[24][1];
        int[] cols = new int[24];
        int[] bien = new int[24], tot = new int[24];
        try (Cursor k = db().rawQuery("SELECT id, ease FROM revlog WHERE id>=" + desde + filtroLog(), null)) {
            Calendar cal = Calendar.getInstance();
            while (k.moveToNext()) {
                cal.setTimeInMillis(k.getLong(0));
                int h = cal.get(Calendar.HOUR_OF_DAY);
                d[h][0]++;
                tot[h]++;
                if (k.getInt(1) > 1) bien[h]++;
            }
        }
        for (int h = 0; h < 24; h++) cols[h] = tot[h] == 0 ? UI.BORDE : Graficos.mezcla(0xFFFFFFFF, UI.G_NUEVA, Math.max(0.3f, bien[h] / (float) tot[h]));
        String[] et = new String[24];
        for (int h = 0; h < 24; h += 4) et[h] = String.valueOf(h);
        Graficos.Barras b = new Graficos.Barras(c);
        b.pon(d, cols, et, false);
        pon(s, b, 12);
        final int[] bienH = bien, totH = tot;
        tocable(s, b, null, new Titulo() { public String de(int h) { return "De " + h + ":00 a " + h + ":59" + (totH[h] > 0 ? " (" + Math.round(100.0 * bienH[h] / totH[h]) + " % acertadas)" : ""); } }, "repasos");
        TextView nota = UI.texto(c, "Cuanto más oscura la barra, más aciertos a esa hora.", 12.5f * z, UI.GRIS);
        nota.setGravity(Gravity.CENTER);
        pon(s, nota, 6);
    }

    void botones() {
        LinearLayout s = seccion("Botones de respuesta", "El número de veces que has presionado cada botón.");
        pon(s, segmentos(P3, pBot, new Elige() { public void k(int i) { pBot = i; } }), 12);
        long desde = col.inicioDia(DIAS[pBot]);
        float[][] d = new float[12][1];
        try (Cursor k = db().rawQuery("SELECT CASE WHEN type IN (0,2,3) THEN 0 WHEN lastIvl<21 THEN 1 ELSE 2 END, ease, count() FROM revlog WHERE id>=" + desde + filtroLog() + " GROUP BY 1,2", null)) {
            while (k.moveToNext()) {
                int g = k.getInt(0), e = Math.max(1, Math.min(4, k.getInt(1)));
                d[g * 4 + e - 1][0] += k.getInt(2);
            }
        }
        int[] base = {UI.G_REAP, UI.G_APR, UI.G_JOVEN, UI.G_MADURA};
        int[] cols = new int[12];
        for (int i = 0; i < 12; i++) cols[i] = base[i % 4];
        String[] et = new String[12];
        et[1] = "Aprendiendo"; et[5] = "Jóvenes"; et[9] = "Maduras";
        Graficos.Barras b = new Graficos.Barras(c);
        b.degradado = false;
        b.pon(d, cols, et, false);
        pon(s, b, 12);
        final float[][] dB = d;
        tocable(s, b, null, new Titulo() { public String de(int i) {
            int g = i / 4; float t = dB[g * 4][0] + dB[g * 4 + 1][0] + dB[g * 4 + 2][0] + dB[g * 4 + 3][0];
            return new String[]{"Aprendiendo", "Jóvenes", "Maduras"}[g] + " · " + new String[]{"Otra vez", "Difícil", "Bien", "Fácil"}[i % 4]
                    + (t > 0 ? " (" + Math.round(100.0 * dB[i][0] / t) + " %)" : "");
        } }, "veces");
        leyendaCorta(s, new String[]{"Otra vez", "Difícil", "Bien", "Fácil"}, base);
        for (int g = 0; g < 3; g++) {
            float t = d[g * 4][0] + d[g * 4 + 1][0] + d[g * 4 + 2][0] + d[g * 4 + 3][0];
            if (t > 0) dato(s, new String[]{"Aprendiendo", "Jóvenes", "Maduras"}[g] + ", acertadas", pct(100.0 * (t - d[g * 4][0]) / t));
        }
    }

    void anadidas() {
        LinearLayout s = seccion("Añadidas", "El número de tarjetas nuevas que has añadido.");
        pon(s, segmentos(P3, pAna, new Elige() { public void k(int i) { pAna = i; } }), 12);
        int dias = DIAS[pAna];
        int grupo = pAna == 2 ? 7 : 1;
        int nb = (dias + grupo - 1) / grupo;
        float[][] d = new float[nb][1];
        int hoy = col.diaEstudio(col.inicioDia());
        int total = 0;
        try (Cursor k = db().rawQuery("SELECT id FROM cards WHERE id>=" + col.inicioDia(dias - 1) + filtroCartas(), null)) {
            while (k.moveToNext()) {
                long id = k.getLong(0);
                int hace = Math.max(0, hoy - col.diaEstudio(id));
                if (hace >= dias) continue;
                d[nb - 1 - hace / grupo][0]++;
                total++;
            }
        }
        if (total == 0) {
            TextView t = UI.texto(c, "Sin datos en este periodo", 13 * z, UI.GRIS);
            t.setGravity(Gravity.CENTER);
            t.setPadding(0, UI.dp(c, 24), 0, UI.dp(c, 24));
            pon(s, t, 8);
            return;
        }
        Graficos.Barras b = new Graficos.Barras(c);
        b.pon(d, new int[]{UI.G_NUEVA}, etiquetasDias(nb, grupo, true), false);
        pon(s, b, 12);
        tocable(s, b, null, pasado(nb, grupo), "tarjetas añadidas");
        dato(s, "Total", total + " tarjetas");
    }
}
