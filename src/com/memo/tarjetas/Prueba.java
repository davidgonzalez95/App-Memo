package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.graphics.Typeface;
import android.text.Spannable;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import org.json.JSONArray;

import java.net.URLEncoder;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Modo prueba de los exámenes: tocar una palabra (o mantener pulsado y elegir una frase) para ver su
 * traducción, si ya está en tus mazos, su nivel y añadirla como tarjeta nueva con foto.
 *
 * Traducción: Google Translate (el mismo servicio que la web, sin clave) y, si falla, MyMemory.
 * Forma base (ging → gehen): formas de la lista B1 de Goethe y, si no, Wiktionary («Grundformverweis»).
 * Nivel: listas oficiales Goethe A1–B1 (res/raw/niveles_de.txt); por encima, aproximado por frecuencia.
 */
public class Prueba {

    public interface Voz { void di(String aleman); }

    static final String[] ORDEN = {"A1", "A2", "B1", "B2", "C1", "C2"};
    static final Map<String, String[]> NIVEL = new HashMap<>();   // palabra → {nivel, g|f}
    static final Map<String, String> LEMA = new HashMap<>();       // forma → lema (verbos de la lista B1)
    static boolean cargado;
    static final java.util.concurrent.ExecutorService HILO = java.util.concurrent.Executors.newSingleThreadExecutor();
    static final Map<String, Resultado> CACHE = new java.util.concurrent.ConcurrentHashMap<>();

    static synchronized void carga(Context c) {
        if (cargado) return;
        cargado = true;
        try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(
                c.getResources().openRawResource(c.getResources().getIdentifier("niveles_de", "raw", c.getPackageName())), "UTF-8"))) {
            String l;
            while ((l = r.readLine()) != null) {
                if (l.startsWith("#")) continue;
                String[] x = l.split("\t");
                if (x.length == 2 && x[1].startsWith("=")) LEMA.put(x[0], x[1].substring(1));
                else if (x.length == 3) NIVEL.put(x[0], new String[]{x[1], x[2]});
            }
        } catch (Exception e) { android.util.Log.e("Memo", "niveles", e); }
    }

    /** Lo que se sabe de lo seleccionado. */
    static class Resultado {
        String texto, lema, articulo, plural, traduccion, tradLema, nivel;
        boolean palabra, oficial, sustantivo, error, propio;   // propio: nombre de lugar o persona (Kleinbrunn)
        final List<String[]> sentidos = new ArrayList<>();   // {tipo, "ir · andar · caminar"}
        final List<String[]> enMazos = new ArrayList<>();    // {mazo, traducción}
        String aleman() {
            if (!palabra) return texto;
            if (sustantivo && articulo != null) return articulo + " " + lema + (plural != null && !plural.isEmpty() ? ", " + plural : "");
            return lema;
        }
    }

    // ------------------------------------------------------------------ texto tocable

    /**
     * Prepara un texto del examen. Tocar una palabra la traduce. Mantener pulsado marca la frase entera
     * (de punto a punto); si además arrastras, la selección va de la palabra pulsada a la del dedo.
     * Sin la selección del sistema (Copiar · Seleccionar todo): todo sale en la tarjeta flotante.
     */
    static void traducible(final Activity a, final TextView t, final Voz voz) {
        t.setTextIsSelectable(false);
        t.setText(t.getText(), TextView.BufferType.SPANNABLE);
        t.setClickable(true);   // así el ScrollView manda CANCEL al desplazar
        final int slop = android.view.ViewConfiguration.get(a).getScaledTouchSlop();
        final int espera = android.view.ViewConfiguration.getLongPressTimeout();
        t.setOnTouchListener(new View.OnTouchListener() {
            float x0, y0;
            boolean movido, largo, arrastrado;
            int ini = -1, fin = -1;          // selección actual
            int[] base;                      // palabra donde empezó el toque largo
            final Runnable alLargo = new Runnable() { @Override public void run() {
                int[] p = palabraEn(t.getText(), offset(t, x0, y0));
                if (p == null) return;
                largo = true;
                base = p;
                int[] f = frase(t.getText(), p[0]);
                ini = f[0]; fin = f[1];
                marca(t, ini, fin);
                t.performHapticFeedback(android.view.HapticFeedbackConstants.LONG_PRESS);
                if (t.getParent() != null) t.getParent().requestDisallowInterceptTouchEvent(true);
            } };
            @Override public boolean onTouch(View v, MotionEvent e) {
                switch (e.getActionMasked()) {
                    case MotionEvent.ACTION_DOWN:
                        x0 = e.getX(); y0 = e.getY(); movido = largo = arrastrado = false; ini = fin = -1;
                        t.postDelayed(alLargo, espera);
                        return true;
                    case MotionEvent.ACTION_MOVE:
                        if (!largo) {
                            if (Math.abs(e.getX() - x0) > slop || Math.abs(e.getY() - y0) > slop) { movido = true; t.removeCallbacks(alLargo); }
                            return true;
                        }
                        int[] p = palabraEn(t.getText(), offset(t, e.getX(), e.getY()));
                        if (p != null && (p[0] != base[0] || arrastrado)) {
                            arrastrado = true;
                            ini = Math.min(base[0], p[0]); fin = Math.max(base[1], p[1]);
                            marca(t, ini, fin);
                        }
                        return true;
                    case MotionEvent.ACTION_UP:
                        t.removeCallbacks(alLargo);
                        if (largo && fin > ini) {
                            muestra(a, t.getText().subSequence(ini, fin).toString(), voz, t, ini, fin);
                        } else if (!largo && !movido) {
                            int[] q = palabraEn(t.getText(), offset(t, e.getX(), e.getY()));
                            if (q != null) { marca(t, q[0], q[1]); muestra(a, t.getText().subSequence(q[0], q[1]).toString(), voz, t, q[0], q[1]); }
                        }
                        return true;
                    case MotionEvent.ACTION_CANCEL:
                        t.removeCallbacks(alLargo);
                        if (largo) marca(t, 0, 0);
                        return true;
                }
                return true;
            }
        });
    }

    /** Opción de respuesta: tocarla sigue contestando; mantenerla pulsada la traduce entera. */
    static void traducibleLargo(final Activity a, final TextView t, final Voz voz) {
        t.setOnLongClickListener(new View.OnLongClickListener() {
            @Override public boolean onLongClick(View v) {
                String s = t.getText().toString().replaceFirst("^[a-z]\\s{2,}", "").trim();
                if (s.isEmpty()) return true;
                t.performHapticFeedback(android.view.HapticFeedbackConstants.LONG_PRESS);
                muestra(a, s, voz, t, -1, -1);
                return true;
            }
        });
    }

    static int offset(TextView t, float x, float y) { return t.getOffsetForPosition(x, y); }

    /** La frase que contiene la posición: entre . ! ? : ; o saltos de línea, sin comillas sueltas. */
    static int[] frase(CharSequence s, int pos) {
        int a = pos, b = pos;
        while (a > 0 && ".!?:;\n".indexOf(s.charAt(a - 1)) < 0) a--;
        while (b < s.length() && ".!?:;\n".indexOf(s.charAt(b)) < 0) b++;
        if (b < s.length() && s.charAt(b) != '\n') b++;           // con su punto
        while (a < b && " „“”\"'«»‚‘’–-".indexOf(s.charAt(a)) >= 0) a++;
        while (b > a && " „“”\"'«»‚‘’\n".indexOf(s.charAt(b - 1)) >= 0) b--;
        return new int[]{a, b};
    }

    static int[] palabraEn(CharSequence s, int off) {
        if (off < 0 || off > s.length() || s.length() == 0) return null;
        int i = Math.min(off, s.length() - 1);
        if (!letra(s.charAt(i)) && i > 0 && letra(s.charAt(i - 1))) i--;
        if (!letra(s.charAt(i))) return null;
        int a = i, b = i;
        while (a > 0 && (letra(s.charAt(a - 1)) || (s.charAt(a - 1) == '-' && a > 1 && letra(s.charAt(a - 2))))) a--;
        while (b < s.length() && (letra(s.charAt(b)) || (s.charAt(b) == '-' && b + 1 < s.length() && letra(s.charAt(b + 1))))) b++;
        return b > a ? new int[]{a, b} : null;
    }

    static boolean letra(char c) { return Character.isLetter(c) || c == 'ß'; }

    static void marca(TextView t, int a, int b) {
        CharSequence cs = t.getText();
        if (!(cs instanceof Spannable)) return;
        Spannable sp = (Spannable) cs;
        for (Object o : sp.getSpans(0, sp.length(), android.text.style.BackgroundColorSpan.class)) sp.removeSpan(o);
        if (b > a) sp.setSpan(new android.text.style.BackgroundColorSpan(UI.VERDE_SUAVE), a, b, Spannable.SPAN_EXCLUSIVE_EXCLUSIVE);
    }

    // ------------------------------------------------------------------ tarjeta flotante

    /** La tarjeta que sale junto a lo seleccionado, debajo (o encima si no cabe). */
    static class Flotante {
        final Activity a;
        final View ancla;
        final android.widget.PopupWindow pw;
        final android.widget.ScrollView sv;
        final LinearLayout card;
        final int arriba, abajo, ancho;   // en pantalla: borde de arriba y de abajo de lo seleccionado

        Flotante(Activity a, View ancla, int arriba, int abajo) {
            this.a = a;
            this.ancla = ancla;
            this.arriba = arriba;
            this.abajo = abajo;
            android.util.DisplayMetrics dm = a.getResources().getDisplayMetrics();
            ancho = Math.min(Plataforma.anchoVentana(a) - UI.dp(a, 24), UI.dp(a, 460));
            card = UI.columna(a);
            card.setPadding(UI.dp(a, 18), UI.dp(a, 16), UI.dp(a, 18), UI.dp(a, 16));
            sv = new android.widget.ScrollView(a);
            sv.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 14, a));
            sv.setClipToOutline(true);
            sv.addView(card);
            pw = new android.widget.PopupWindow(sv, ancho, ViewGroup.LayoutParams.WRAP_CONTENT, true);
            pw.setBackgroundDrawable(new android.graphics.drawable.ColorDrawable(android.graphics.Color.TRANSPARENT));
            pw.setOutsideTouchable(true);
            pw.setElevation(UI.dp(a, 12));
            pw.setAnimationStyle(android.R.style.Animation_Dialog);
            pw.setInputMethodMode(android.widget.PopupWindow.INPUT_METHOD_NEEDED);
            pw.setSoftInputMode(android.view.WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);
            int[] xy = coloca();
            pw.showAtLocation(ancla, android.view.Gravity.TOP | android.view.Gravity.START, xy[0], xy[1]);
        }

        /** {x, y, alto}: debajo de lo seleccionado si cabe; si no, encima; si tampoco, lo que quede (con scroll). */
        int[] coloca() {
            android.util.DisplayMetrics dm = a.getResources().getDisplayMetrics();
            card.measure(View.MeasureSpec.makeMeasureSpec(ancho, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(0, View.MeasureSpec.UNSPECIFIED));
            int h = card.getMeasuredHeight(), sep = UI.dp(a, 8), margen = UI.dp(a, 28);
            int x = Plataforma.xFlotante(a, ancla, ancho), y;
            int bajo = dm.heightPixels - margen - (abajo + sep), alto = arriba - sep - margen;
            if (h <= bajo) y = abajo + sep;
            else if (h <= alto) y = arriba - sep - h;
            else if (bajo >= alto) { y = abajo + sep; h = bajo; }
            else { h = alto; y = margen; }
            return new int[]{x, y, h};
        }

        void recoloca() {
            card.post(new Runnable() { @Override public void run() {
                if (!pw.isShowing()) return;
                int[] xy = coloca();
                pw.update(xy[0], xy[1], ancho, xy[2]);
            } });
        }

        void cierra() { try { pw.dismiss(); } catch (Exception e) { /* nada */ } }
    }

    /** Bordes en pantalla del texto [ini, fin) de t; sin rango, los de la vista entera. */
    static int[] bordes(TextView t, int ini, int fin) {
        int[] loc = new int[2];
        t.getLocationOnScreen(loc);
        android.text.Layout l = t.getLayout();
        if (l == null || ini < 0) return new int[]{loc[1], loc[1] + t.getHeight()};
        int top = t.getTotalPaddingTop() - t.getScrollY();
        return new int[]{loc[1] + top + l.getLineTop(l.getLineForOffset(ini)), loc[1] + top + l.getLineBottom(l.getLineForOffset(Math.max(ini, fin - 1)))};
    }

    static void muestra(final Activity a, final String sel0, final Voz voz, final TextView origen, int ini, int fin) {
        carga(a);
        final String sel = sel0.replaceAll("\\s+", " ").trim();
        final boolean palabra = !sel.contains(" ");
        int[] b = bordes(origen, ini, fin);
        final Flotante f = new Flotante(a, origen, b[0], b[1]);
        if (ini >= 0) f.pw.setOnDismissListener(new android.widget.PopupWindow.OnDismissListener() {
            @Override public void onDismiss() { marca(origen, 0, 0); }
        });
        final LinearLayout c = f.card;
        // Cabecera: lo seleccionado y el altavoz.
        LinearLayout cab = UI.fila(a);
        cab.setGravity(android.view.Gravity.TOP);
        TextView tt = UI.negrita(a, sel, palabra ? 21 : 16, UI.TINTA);
        cab.addView(tt, UI.lpPeso(1));
        TextView oir = UI.texto(a, "▶", 16, UI.VERDE);
        oir.setGravity(android.view.Gravity.CENTER);
        oir.setContentDescription("Escuchar");
        UI.pulsable(oir);
        oir.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (voz != null) voz.di(sel); } });
        cab.addView(oir, new LinearLayout.LayoutParams(UI.dp(a, 40), UI.dp(a, 34)));
        UI.margen(oir, a, 8, palabra ? 0 : -4, -8, 0);
        c.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        final LinearLayout cuerpo = UI.columna(a);
        c.addView(cuerpo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        LinearLayout cargando = UI.fila(a);
        cargando.setGravity(android.view.Gravity.CENTER_VERTICAL);
        android.widget.ProgressBar pb = new android.widget.ProgressBar(a);
        pb.setIndeterminateTintList(android.content.res.ColorStateList.valueOf(UI.GRIS));
        cargando.addView(pb, new LinearLayout.LayoutParams(UI.dp(a, 16), UI.dp(a, 16)));
        TextView ct = UI.texto(a, "Traduciendo…", 14, UI.GRIS);
        cargando.addView(ct);
        UI.margen(ct, a, 10, 0, 0, 0);
        cuerpo.addView(cargando);
        UI.margen(cargando, a, 0, 12, 0, 2);
        f.recoloca();
        final Col col = Col.get(a);
        HILO.execute(new Runnable() {
            @Override public void run() {
                final Resultado r = busca(col, sel, palabra);
                a.runOnUiThread(new Runnable() { @Override public void run() {
                    if (!UI.viva(a) || !f.pw.isShowing()) return;
                    cuerpo.removeAllViews();
                    pinta(a, f, cuerpo, r);
                    f.recoloca();
                } });
            }
        });
    }

    static TextView linea(Activity a, LinearLayout c, CharSequence s, float sp, int color, int arriba) {
        TextView t = UI.texto(a, "", sp, color);
        t.setText(s);
        c.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(t, a, 0, arriba, 0, 0);
        return t;
    }

    static void pinta(final Activity a, final Flotante fl, final LinearLayout c, final Resultado r) {
        // Forma base y gramática, en gris bajo la palabra.
        if (r.palabra) {
            String g = null;
            boolean otra = r.lema != null && !r.lema.equalsIgnoreCase(r.texto);
            String lema = (r.sustantivo && r.articulo != null ? r.articulo + " " : "") + r.lema
                    + (r.sustantivo && r.plural != null && !r.plural.isEmpty() ? ", die " + r.plural : "");
            if (otra) g = "de " + lema;
            else if (r.sustantivo && r.articulo != null) g = lema;
            if (g != null) linea(a, c, g, 14, UI.GRIS, 2);
        }
        if (r.error) {
            linea(a, c, "No se ha podido traducir. Comprueba la conexión a internet.", 14.5f, UI.ROJO, 12);
            return;
        }
        if (r.propio) {
            // Un nombre no se traduce ni se estudia: solo se dice qué es.
            linea(a, c, "Nombre propio", 19, UI.TINTA, 12).setTypeface(Typeface.DEFAULT_BOLD);
            linea(a, c, "Un lugar, una persona o una marca. No tiene nivel ni hace falta aprenderlo.", 14, UI.GRIS, 5);
            return;
        }
        TextView tr = linea(a, c, r.traduccion, r.palabra ? 19 : 16, UI.TINTA, 12);
        if (r.palabra) tr.setTypeface(Typeface.DEFAULT_BOLD);
        for (String[] s : r.sentidos) {
            android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder(s[0]);
            sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), 0, sb.length(), 0);
            sb.setSpan(new android.text.style.RelativeSizeSpan(0.9f), 0, sb.length(), 0);
            sb.append("  ").append(s[1]);
            linea(a, c, sb, 14, UI.TINTA, 5);
        }
        View sep = UI.linea(a);
        c.addView(sep);
        UI.margen(sep, a, 0, 14, 0, 12);
        // Pie: dónde está o qué nivel tiene.
        android.text.SpannableStringBuilder est = new android.text.SpannableStringBuilder();
        if (!r.enMazos.isEmpty()) {
            est.append("En tus mazos");
            est.setSpan(new android.text.style.ForegroundColorSpan(UI.VERDE), 0, est.length(), 0);
            est.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), 0, est.length(), 0);
            for (String[] m : r.enMazos) {
                int i = est.length();
                est.append("\n").append(m[0]);
                if (!m[1].isEmpty()) est.append("  ·  ").append(m[1]);
                est.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), i, est.length(), 0);
            }
        } else {
            est.append("No está en tus mazos");
            est.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), 0, est.length(), 0);
        }
        if (r.palabra) {
            int i = est.length();
            est.append("\n").append(r.nivel == null ? "Sin nivel en las listas: palabra poco frecuente"
                    : "Nivel " + r.nivel + (r.oficial ? " · lista oficial Goethe" : " · aproximado por frecuencia"));
            est.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), i, est.length(), 0);
        }
        TextView te = linea(a, c, est, 14, UI.TINTA, 0);
        te.setLineSpacing(UI.dp(a, 3), 1f);
        if (!r.enMazos.isEmpty()) return;
        if (!r.palabra) return;   // una frase entera no es una tarjeta: se traduce, pero no se guarda
        final Col col = Col.get(a);
        if (col.vacia() || col.mazos.isEmpty()) return;
        // Añadir: primero solo el botón; al tocarlo se abre la tarjeta para retocarla.
        final LinearLayout zona = UI.columna(a);
        c.addView(zona, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(zona, a, 0, 14, 0, 0);
        TextView abrir = UI.boton(a, "Añadir al mazo", true);
        zona.addView(abrir, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        abrir.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { zona.removeAllViews(); formulario(a, fl, zona, r); fl.recoloca(); }
        });
    }

    static void formulario(final Activity a, final Flotante fl, final LinearLayout zona, final Resultado r) {
        final Col col = Col.get(a);
        final EditText de = UI.campo(a, "Alemán");
        de.setText(r.aleman());
        final EditText es = UI.campo(a, "Español");
        es.setText(r.palabra && r.tradLema != null ? r.tradLema : r.traduccion);
        String[] rot = {"Alemán", "Español"};
        EditText[] cs = {de, es};
        for (int i = 0; i < 2; i++) {
            TextView l = UI.texto(a, rot[i], 12.5f, UI.GRIS);
            zona.addView(l);
            UI.margen(l, a, 2, i == 0 ? 0 : 10, 0, 4);
            zona.addView(cs[i], new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        final Object[] destino = {mazoPara(col, r.nivel)};   // Col.Deck o String (mazo por crear)
        TextView lm = UI.texto(a, "Mazo", 12.5f, UI.GRIS);
        zona.addView(lm);
        UI.margen(lm, a, 2, 10, 0, 4);
        final TextView chD = UI.texto(a, "", 15, UI.TINTA);
        chD.setPadding(UI.dp(a, 12), UI.dp(a, 11), UI.dp(a, 12), UI.dp(a, 11));
        chD.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, a));
        final Runnable rotula = new Runnable() { @Override public void run() {
            chD.setText((destino[0] instanceof Col.Deck ? col.nombreLargo((Col.Deck) destino[0]) : destino[0] + "  (se crea)") + "   ▾");
        } };
        rotula.run();
        UI.pulsable(chD);
        zona.addView(chD, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        // Lista de mazos desplegable dentro de la propia tarjeta.
        final LinearLayout lista = UI.columna(a);
        lista.setVisibility(View.GONE);
        zona.addView(lista, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        chD.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                if (lista.getVisibility() == View.VISIBLE) { lista.setVisibility(View.GONE); fl.recoloca(); return; }
                lista.removeAllViews();
                List<Object> ops = new ArrayList<>();
                Object sug = mazoPara(col, r.nivel);
                if (sug instanceof String) ops.add(sug);
                for (Col.Deck d : col.hojasOrdenadas().values()) if (!col.oculto(d)) ops.add(d);
                for (final Object o : ops) {
                    TextView t = UI.texto(a, o instanceof Col.Deck ? col.nombreLargo((Col.Deck) o) : o + "  (se crea)", 14.5f, o == destino[0] ? UI.VERDE : UI.TINTA);
                    t.setPadding(UI.dp(a, 12), UI.dp(a, 10), UI.dp(a, 12), UI.dp(a, 10));
                    UI.pulsable(t);
                    t.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                        destino[0] = o; rotula.run(); lista.setVisibility(View.GONE); fl.recoloca();
                    } });
                    lista.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                }
                lista.setVisibility(View.VISIBLE);
                fl.recoloca();
            }
        });
        final TextView guardar = UI.boton(a, "Guardar tarjeta", true);
        zona.addView(guardar, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(guardar, a, 0, 14, 0, 0);
        guardar.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                String sDe = de.getText().toString().trim(), sEs = es.getText().toString().trim();
                if (sDe.isEmpty() || sEs.isEmpty()) { Toast.makeText(a, "Falta el alemán o el español.", Toast.LENGTH_SHORT).show(); return; }
                Col.Deck d = mazo(col, destino[0]);
                if (d == null) { Toast.makeText(a, "No se pudo crear el mazo.", Toast.LENGTH_LONG).show(); return; }
                final long nid = creaNota(col, d, sDe, sEs);
                if (nid == 0) { Toast.makeText(a, "No se pudo guardar. ¿Has importado tu colección?", Toast.LENGTH_LONG).show(); return; }
                CACHE.remove(r.texto.toLowerCase(Locale.GERMAN));
                android.view.inputmethod.InputMethodManager imm = (android.view.inputmethod.InputMethodManager) a.getSystemService(Context.INPUT_METHOD_SERVICE);
                if (imm != null) imm.hideSoftInputFromWindow(guardar.getWindowToken(), 0);
                zona.removeAllViews();
                TextView ok = UI.negrita(a, "Añadida a " + col.nombreLargo(d), 15, UI.VERDE);
                zona.addView(ok);
                if (nid != 0 && col.aj.mostrarImagenes()) {
                    final TextView foto = UI.texto(a, "Buscando foto…", 13.5f, UI.GRIS);
                    zona.addView(foto);
                    UI.margen(foto, a, 0, 6, 0, 0);
                    Imagenes.auto(a, nid, new Imagenes.Hecho() { @Override public void listo() { ponFoto(a, zona, foto, nid); fl.recoloca(); } });
                    // Si no hay una foto que confirme el significado, mejor sin foto.
                    foto.postDelayed(new Runnable() { @Override public void run() {
                        if (foto.getParent() != null && "Buscando foto…".contentEquals(foto.getText())) foto.setText("Sin foto: no hay una que muestre claramente esta palabra.");
                    } }, 12000);
                }
                fl.recoloca();
            }
        });
    }

    /** El mazo elegido; si es un nombre (mazo de nivel que aún no existe), lo crea. */
    static synchronized Col.Deck mazo(Col col, Object destino) {
        if (destino instanceof Col.Deck) return (Col.Deck) destino;
        return col.mazos.get(col.creaMazo((String) destino));
    }

    /** Nota nueva de alemán → español en el mazo, con el tipo de nota de ese mazo. Devuelve su id o 0. */
    static long creaNota(Col col, Col.Deck d, String de, String es) {
        Col.Model m = modeloDe(col, d);
        if (m == null) return 0;
        String[] campos = new String[m.campos.size()];
        java.util.Arrays.fill(campos, "");
        campos[0] = android.text.TextUtils.htmlEncode(de);
        if (campos.length > 1) campos[1] = android.text.TextUtils.htmlEncode(es);
        return col.anadeNotaId(d.id, m, campos);
    }

    static void ponFoto(Activity a, LinearLayout padre, TextView aviso, long nid) {
        if (!UI.viva(a)) return;
        Matcher m = Pattern.compile("<img src=\"([^\"]+)\"").matcher(android.text.TextUtils.join(" ", Col.get(a).campos(nid)));
        if (!m.find()) return;
        java.io.File f = new java.io.File(Col.carpetaMedia(a), m.group(1));
        android.graphics.Bitmap bm = Imagenes.carga(f, a.getResources().getDisplayMetrics().widthPixels / 2);
        if (bm == null) return;
        padre.removeView(aviso);
        android.widget.ImageView im = new android.widget.ImageView(a);
        im.setImageBitmap(bm);
        im.setAdjustViewBounds(true);
        im.setClipToOutline(true);
        im.setBackground(UI.redondo(UI.PAPEL, 10, a));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, UI.dp(a, 140));
        lp.topMargin = UI.dp(a, 10);
        padre.addView(im, lp);
    }

    // ------------------------------------------------------------------ búsqueda

    static Resultado busca(Col col, String sel, boolean palabra) {
        String clave = sel.toLowerCase(Locale.GERMAN);
        Resultado ya = CACHE.get(clave);
        Resultado r = new Resultado();
        r.texto = sel;
        r.palabra = palabra;
        if (ya != null && !ya.error) { r = ya; r.enMazos.clear(); }
        else {
            if (palabra) {
                lema(r);
                r.nivel = null;
                String[] nv = NIVEL.get(r.lema.toLowerCase(Locale.GERMAN));
                if (nv == null || !nv[1].startsWith("g")) {
                    String[] nv2 = NIVEL.get(sel.toLowerCase(Locale.GERMAN));
                    if (nv2 != null && nv2[1].startsWith("g")) nv = nv2;
                    else if (nv == null) nv = nv2;
                }
                if (nv != null) {
                    r.oficial = nv[1].startsWith("g");
                    // Sin lista oficial por encima de B1: si no está en A1–B1, como poco B2.
                    r.nivel = r.oficial ? nv[0] : ORDEN[Math.max(3, java.util.Arrays.asList(ORDEN).indexOf(nv[0]))];
                }
            }
            try {
                String[] t = google(sel, r.sentidos);
                r.traduccion = t[0];
                if (palabra && !r.lema.equalsIgnoreCase(sel)) {
                    r.sentidos.clear();
                    r.tradLema = google(r.sustantivo && r.articulo != null ? r.articulo + " " + r.lema : r.lema, r.sentidos)[0];
                } else if (palabra && r.sustantivo && r.articulo != null) {
                    r.tradLema = google(r.articulo + " " + r.lema, new ArrayList<String[]>())[0];
                }
                if (r.tradLema != null && r.tradLema.equalsIgnoreCase(r.traduccion)) r.tradLema = null;
                if (palabra && r.tradLema != null && !r.lema.equalsIgnoreCase(sel)) r.traduccion = r.traduccion + "   (" + r.lema + ": " + r.tradLema + ")";
            } catch (Exception e) {
                try { r.traduccion = mymemory(sel); } catch (Exception e2) { r.error = true; }
            }
            // Nombre propio: con mayúscula, sin nivel en las listas y la traducción lo deja igual (Kleinbrunn, Herr Maier).
            if (palabra && r.nivel == null && Character.isUpperCase(sel.charAt(0))
                    && (r.propio || r.traduccion != null && r.traduccion.trim().equalsIgnoreCase(sel))) r.propio = true;
            else r.propio = false;
            if (!r.error) CACHE.put(clave, r);
        }
        enMazos(col, r);
        return r;
    }

    /** Forma base, y artículo y plural si es sustantivo. */
    static void lema(Resultado r) {
        String w = r.texto.replaceAll("^[-–]+|[-–]+$", "");
        r.lema = w;
        String bajo = w.toLowerCase(Locale.GERMAN);
        if (esOficial(bajo)) {
            // En la lista oficial: sustantivo solo si la lista lo trae así y en el texto va con mayúscula
            // («Essen» / «essen»); con mayúscula y sin ser sustantivo es el principio de la frase.
            boolean sus = NIVEL.get(bajo)[1].contains("N") && Character.isUpperCase(w.charAt(0));
            r.lema = sus ? w.substring(0, 1).toUpperCase(Locale.GERMAN) + bajo.substring(1) : bajo;
        } else if (LEMA.containsKey(bajo)) r.lema = LEMA.get(bajo);
        else if (!esOficial(bajo)) {
            // Wiktionary: la página de una forma flexionada apunta a su forma base.
            List<String> prueba = new ArrayList<>();
            prueba.add(w);
            String may = w.substring(0, 1).toUpperCase(Locale.GERMAN) + w.substring(1), min = w.substring(0, 1).toLowerCase(Locale.GERMAN) + w.substring(1);
            if (!prueba.contains(min)) prueba.add(min);
            if (!prueba.contains(may)) prueba.add(may);
            for (String p : prueba) {
                try {
                    String txt = wiki(p);
                    if (txt == null) continue;
                    if (txt.contains("== " + p + " ({{Sprache|Deutsch}})") || txt.contains("({{Sprache|Deutsch}})")) {
                        Matcher m = Pattern.compile("\\{\\{Grundformverweis[^|}]*\\|([^|}]+)").matcher(txt);
                        boolean base = txt.contains("{{Wortart|Substantiv|Deutsch}}") || txt.contains("{{Wortart|Verb|Deutsch}}")
                                || txt.contains("{{Wortart|Adjektiv|Deutsch}}") || txt.contains("{{Wortart|Adverb|Deutsch}}");
                        if (!base && txt.matches("(?s).*\\{\\{Wortart\\|(Toponym|Vorname|Nachname|Eigenname)\\|Deutsch\\}\\}.*")) r.propio = true;
                        if (!base && m.find()) r.lema = m.group(1).trim();
                        else r.lema = p;
                        break;
                    }
                } catch (Exception e) { break; }
            }
        }
        // Sustantivo: artículo y plural (Wiktionary, se guardan en Texto.GRAM).
        if (Character.isUpperCase(r.lema.charAt(0))) {
            String[] g = Texto.GRAM.get(r.lema);
            if (g == null) {
                try { g = Gramatica.deWiktionary(r.lema); } catch (Exception e) { g = null; }
                if (g != null) Texto.GRAM.put(r.lema, g);
            }
            if (g != null && !g[0].isEmpty()) { r.sustantivo = true; r.articulo = g[0]; r.plural = g[1]; }
        }
    }

    static boolean esOficial(String w) { String[] n = NIVEL.get(w); return n != null && n[1].startsWith("g"); }

    static String wiki(String titulo) throws Exception {
        String url = "https://de.wiktionary.org/w/api.php?action=query&format=json&redirects=1&prop=revisions&rvprop=content&rvslots=main&titles="
                + URLEncoder.encode(titulo, "UTF-8");
        org.json.JSONObject j = new org.json.JSONObject(baja(url));
        org.json.JSONObject pags = j.optJSONObject("query") == null ? null : j.getJSONObject("query").optJSONObject("pages");
        if (pags == null) return null;
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            org.json.JSONObject p = pags.getJSONObject(it.next());
            if (p.has("missing") || p.optJSONArray("revisions") == null) continue;
            org.json.JSONObject rev = p.getJSONArray("revisions").getJSONObject(0);
            if (rev.has("slots")) { org.json.JSONObject mn = rev.getJSONObject("slots").getJSONObject("main"); return mn.optString("*", mn.optString("content")); }
            return rev.optString("*");
        }
        return null;
    }

    /** Descarga de texto propia: un 429 del traductor no debe pausar las fotos de toda la app (Red.pausa). */
    static String baja(String url) throws Exception {
        java.net.HttpURLConnection c = (java.net.HttpURLConnection) new java.net.URL(url).openConnection();
        c.setRequestProperty("User-Agent", Imagenes.AGENTE);
        c.setConnectTimeout(8000);
        c.setReadTimeout(12000);
        try {
            if (c.getResponseCode() != 200) throw new java.io.IOException("HTTP " + c.getResponseCode());
            try (java.io.InputStream in = c.getInputStream()) {
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                byte[] b = new byte[8192];
                int n;
                while ((n = in.read(b)) > 0 && o.size() < 2 * 1024 * 1024) o.write(b, 0, n);
                return new String(o.toByteArray(), "UTF-8");
            }
        } finally { c.disconnect(); }
    }

    static final String[][] TIPOS = {{"noun", "sustantivo"}, {"verb", "verbo"}, {"adjective", "adjetivo"}, {"adverb", "adverbio"},
            {"preposition", "preposición"}, {"conjunction", "conjunción"}, {"pronoun", "pronombre"}, {"interjection", "interjección"}};

    /** {traducción}; en sentidos, las acepciones del diccionario por tipo de palabra. */
    static String[] google(String q, List<String[]> sentidos) throws Exception {
        String url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=de&tl=es&dt=t&dt=bd&q=" + URLEncoder.encode(q, "UTF-8");
        JSONArray j = new JSONArray(baja(url));
        StringBuilder sb = new StringBuilder();
        JSONArray frases = j.optJSONArray(0);
        if (frases != null) for (int i = 0; i < frases.length(); i++) {
            JSONArray f = frases.optJSONArray(i);
            if (f != null && !f.isNull(0)) sb.append(f.optString(0));
        }
        if (sb.length() == 0) throw new java.io.IOException("sin traducción");
        JSONArray dic = j.optJSONArray(1);
        if (dic != null) for (int i = 0; i < dic.length() && sentidos.size() < 3; i++) {
            JSONArray d = dic.optJSONArray(i);
            JSONArray ts = d == null ? null : d.optJSONArray(1);
            if (ts == null) continue;
            String tipo = d.optString(0);
            for (String[] t : TIPOS) if (t[0].equals(tipo)) tipo = t[1];
            StringBuilder s = new StringBuilder();
            for (int k = 0; k < ts.length() && k < 5; k++) { if (s.length() > 0) s.append(" · "); s.append(ts.optString(k)); }
            sentidos.add(new String[]{tipo, s.toString()});
        }
        return new String[]{sb.toString().trim()};
    }

    static String mymemory(String q) throws Exception {
        String url = "https://api.mymemory.translated.net/get?langpair=de%7Ces&q=" + URLEncoder.encode(q, "UTF-8");
        org.json.JSONObject j = new org.json.JSONObject(baja(url));
        String t = j.getJSONObject("responseData").optString("translatedText", "").trim();
        if (t.isEmpty()) throw new java.io.IOException("sin traducción");
        return t;
    }

    // ------------------------------------------------------------------ mazos

    /** Normaliza el alemán de una tarjeta para compararlo: sin artículo, sin «sich», sin plural ni paréntesis. */
    static List<String> formas(String campo) {
        List<String> r = new ArrayList<>();
        String s = Texto.plano(campo).replace("|", "");
        for (String p : s.split("\\s+/\\s+|\\s*;\\s*")) {
            p = p.replaceAll("\\([^)]*\\)", " ").split(",")[0];
            p = p.replaceAll("(?i)^\\s*(der|die|das)(\\s*/\\s*(der|die|das))?\\s+", "").replaceAll("(?i)^\\s*sich\\s+", "");
            p = p.replaceAll("[.!?¿¡]", "").replaceAll("\\s+", " ").trim().toLowerCase(Locale.GERMAN);
            if (!p.isEmpty()) r.add(p);
        }
        return r;
    }

    static void enMazos(Col col, Resultado r) {
        if (col.vacia()) return;
        java.util.Set<String> buscadas = new java.util.HashSet<>();
        buscadas.add(r.texto.toLowerCase(Locale.GERMAN).replaceAll("[.!?¿¡]", "").trim());
        if (r.lema != null) buscadas.add(r.lema.toLowerCase(Locale.GERMAN));
        String patron = r.lema != null ? r.lema : r.texto;
        java.util.Set<Long> vistas = new java.util.HashSet<>();
        try (android.database.Cursor k = col.db.rawQuery("SELECT n.id, n.flds, c.did FROM notes n JOIN cards c ON c.nid=n.id WHERE n.flds LIKE ? LIMIT 600",
                new String[]{"%" + patron.replace("%", "").replace("_", "") + "%"})) {
            while (k.moveToNext()) {
                if (!vistas.add(k.getLong(0))) continue;
                String[] f = k.getString(1).split("\u001f", -1);
                boolean esta = false;
                for (String x : formas(f[0])) if (buscadas.contains(x)) esta = true;
                if (!esta) continue;
                Col.Deck d = col.mazos.get(k.getLong(2));
                String es = f.length > 1 ? Texto.plano(f[1]) : "";
                if (es.length() > 60) es = es.substring(0, 60) + "…";
                r.enMazos.add(new String[]{d == null ? "Mazo" : col.nombreLargo(d), es});
                if (r.enMazos.size() >= 3) break;
            }
        } catch (Exception e) { /* sin colección */ }
    }

    /** Mazo de alemán del nivel (DEUTSCH::B1…): el que exista o el nombre del que se creará. */
    static Object mazoPara(Col col, String nivel) {
        Col.Deck aleman = null;
        for (Col.Deck d : col.mazos.values()) {
            if (d.id <= 0) continue;
            String n = d.name.toLowerCase(Locale.ROOT);
            boolean de = n.contains("deutsch") || n.contains("alem") || n.contains("german");
            if (de && nivel != null && d.hijos.isEmpty() && (d.hoja.equalsIgnoreCase(nivel) || d.hoja.toUpperCase(Locale.ROOT).matches(".*\\b" + nivel + "\\b.*"))) return d;
            if (de && d.padre == null) aleman = d;
        }
        String raiz = aleman != null ? aleman.name : "DEUTSCH";
        if (nivel != null) return raiz + "::" + nivel;
        // Sin nivel (frases): el mazo de alemán con más tarjetas.
        Col.Deck mejor = null;
        for (Col.Deck d : col.mazos.values())
            if (d.id > 0 && d.hijos.isEmpty() && d.name.toLowerCase(Locale.ROOT).startsWith(raiz.toLowerCase(Locale.ROOT)) && (mejor == null || d.totalCartas > mejor.totalCartas)) mejor = d;
        return mejor != null ? mejor : raiz + "::Frases";
    }

    /** El tipo de nota más usado en el mazo; si está vacío, el de los mazos de alemán. */
    static Col.Model modeloDe(Col col, Col.Deck d) {
        Col.Model m = masUsado(col, col.idsSubarbol(d));
        if (m != null) return m;
        List<Long> de = new ArrayList<>();
        for (Col.Deck x : col.mazos.values()) {
            String n = x.name.toLowerCase(Locale.ROOT);
            if (x.id > 0 && (n.contains("deutsch") || n.contains("alem"))) de.add(x.id);
        }
        m = de.isEmpty() ? null : masUsado(col, de);
        return m != null ? m : col.primerModelo();
    }

    static Col.Model masUsado(Col col, List<Long> dids) {
        try (android.database.Cursor c = col.db.rawQuery("SELECT n.mid, count() k FROM notes n JOIN cards c ON c.nid=n.id WHERE c.did IN "
                + Col.enLista(dids) + " GROUP BY n.mid ORDER BY k DESC LIMIT 5", null)) {
            while (c.moveToNext()) {
                Col.Model m = col.modelos.get(c.getLong(0));
                if (m != null && !m.cloze && m.campos.size() >= 2) return m;
            }
        } catch (Exception e) { /* nada */ }
        return null;
    }
}
