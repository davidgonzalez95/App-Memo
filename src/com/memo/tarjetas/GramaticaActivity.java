package com.memo.tarjetas;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Typeface;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.text.SpannableStringBuilder;
import android.text.Spanned;
import android.text.style.ForegroundColorSpan;
import android.text.style.StyleSpan;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Random;

/**
 * Un tema de gramática en dos pantallas:
 *  - Teoría: explicación corta y sencilla, tablas y ejemplos (se puede tocar cada palabra alemana).
 *  - Practicar (extra "practica"): los ejercicios de uno en uno, como tarjetas. Al tocar una opción
 *    se corrige y se explica; al final, la nota y repetir solo los fallos.
 */
public class GramaticaActivity extends Activity {

    Lecciones.Tema tema;
    LinearLayout contenido, pie;
    ScrollView scroll;
    TextView titulo;
    boolean practica;
    TextToSpeech tts;
    boolean ttsListo;
    final Prueba.Voz voz = new Prueba.Voz() {
        @Override public void di(String de) {
            if (!ttsListo) { Toast.makeText(GramaticaActivity.this, "La voz del móvil aún no está lista", Toast.LENGTH_SHORT).show(); return; }
            tts.setLanguage(Locale.GERMAN);
            tts.speak(de, TextToSpeech.QUEUE_FLUSH, null, "gramatica");
        }
    };

    // Práctica: orden de los ejercicios, opciones barajadas, respuesta de la tarjeta actual.
    List<Integer> cola = new ArrayList<>();
    int[][] orden;
    int pos, elegida = -1, bien;
    List<Integer> fallos = new ArrayList<>();

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        Lecciones.carga(this);
        tema = Lecciones.tema(getIntent().getStringExtra("id"));
        if (tema == null) { finish(); return; }
        practica = getIntent().getBooleanExtra("practica", false);
        Prueba.carga(this);
        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() { @Override public void onInit(int st) { ttsListo = st == TextToSpeech.SUCCESS; } });

        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 16), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        cab.addView(atras);
        titulo = UI.texto(this, (practica ? "Practicar · " : "Gramática · ") + tema.nivel, 15, UI.GRIS);
        cab.addView(titulo, UI.lpPeso(1));
        raiz.addView(cab);
        raiz.addView(UI.linea(this));
        scroll = new ScrollView(this);
        contenido = UI.columna(this);
        contenido.setPadding(UI.dp(this, 20), UI.dp(this, 18), UI.dp(this, 20), UI.dp(this, 32));
        scroll.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        raiz.addView(scroll, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        // Botón fijo abajo: «Practicar» en la teoría, «Siguiente» en la práctica.
        pie = UI.columna(this);
        pie.setPadding(UI.dp(this, 20), UI.dp(this, 10), UI.dp(this, 20), UI.dp(this, 14));
        raiz.addView(UI.linea(this));
        raiz.addView(pie);
        setContentView(raiz);

        if (practica) empieza(null); else teoria();
    }

    @Override protected void onDestroy() {
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }

    // ------------------------------------------------------------------ teoría

    void teoria() {
        Col.get(this).aj.pon("gramLeido_" + tema.id, true);
        TextView ti = UI.texto(this, tema.titulo, 21, UI.TINTA);
        ti.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(ti);
        TextView cat = UI.texto(this, tema.cat + " · " + tema.nivel, 13.5f, UI.GRIS);
        contenido.addView(cat);
        UI.margen(cat, this, 0, 4, 0, 6);
        for (Lecciones.Bloque bl : tema.teoria) {
            if (bl.k != null) clave(bl.k);
            else if (bl.p != null) parrafo(bl.p);
            else if (bl.tabla != null) tabla(bl.tabla);
            else ejemplo(bl.de, bl.es);
        }
        TextView ayuda = UI.texto(this, "Toca cualquier palabra alemana de los ejemplos para ver su traducción.", 13, UI.GRIS);
        contenido.addView(ayuda);
        UI.margen(ayuda, this, 0, 24, 0, 0);
        int nota = Lecciones.nota(Col.get(this).aj, tema.id);
        TextView b = UI.boton(this, "Practicar · " + tema.ej.size() + " ejercicios" + (nota >= 0 ? "  (mejor " + nota + " %)" : ""), true);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            startActivity(new Intent(GramaticaActivity.this, GramaticaActivity.class).putExtra("id", tema.id).putExtra("practica", true));
        } });
        pie.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    /** La idea principal: un poco más grande y con raya verde, para leerla primero. */
    void clave(String k) {
        LinearLayout f = UI.fila(this);
        View raya = new View(this);
        raya.setBackgroundColor(UI.VERDE);
        f.addView(raya, new LinearLayout.LayoutParams(UI.dp(this, 3), ViewGroup.LayoutParams.MATCH_PARENT));
        TextView t = UI.texto(this, k, 16.5f, UI.TINTA);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        t.setLineSpacing(UI.dp(this, 3), 1f);
        t.setPadding(UI.dp(this, 12), UI.dp(this, 2), 0, UI.dp(this, 2));
        f.addView(t, UI.lpPeso(1));
        contenido.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(f, this, 0, 18, 0, 4);
    }

    void parrafo(String p) {
        TextView t = UI.texto(this, p, 15.5f, UI.TINTA);
        t.setLineSpacing(UI.dp(this, 4), 1f);
        contenido.addView(t);
        UI.margen(t, this, 0, 12, 0, 0);
    }

    /**
     * Tabla legible: cabecera pequeña en gris, filas alternas con fondo suave y la primera columna
     * en negrita. Con 4 columnas o más cada fila se muestra apilada (nombre arriba, valores debajo).
     */
    void tabla(String[][] filas) {
        LinearLayout tb = UI.columna(this);
        int cols = filas[0].length;
        boolean apilada = cols >= 4;
        for (int f = 0; f < filas.length; f++) {
            if (f == 0 && apilada) continue;
            LinearLayout fila = apilada ? UI.columna(this) : UI.fila(this);
            fila.setPadding(UI.dp(this, 10), UI.dp(this, 9), UI.dp(this, 10), UI.dp(this, 9));
            if (f > 0 && f % 2 == 0) fila.setBackgroundColor(UI.PAPEL);
            if (apilada) {
                TextView n = UI.texto(this, filas[f][0], 15, UI.TINTA);
                n.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                fila.addView(n);
                StringBuilder sb = new StringBuilder();
                for (int c = 1; c < cols; c++) {
                    if (sb.length() > 0) sb.append("   ·   ");
                    if (!filas[0][c].isEmpty()) sb.append(filas[0][c]).append(": ");
                    sb.append(filas[f][c]);
                }
                TextView v = UI.texto(this, sb.toString(), 14.5f, UI.TINTA);
                fila.addView(v);
                UI.margen(v, this, 0, 2, 0, 0);
            } else for (int c = 0; c < cols; c++) {
                TextView cel;
                if (f == 0) cel = UI.texto(this, filas[f][c], 12.5f, UI.GRIS);
                else {
                    cel = UI.texto(this, filas[f][c], 15, UI.TINTA);
                    if (c == 0) cel.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                }
                LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, c == 0 ? 1f : 1.2f);
                if (c > 0) lp.leftMargin = UI.dp(this, 10);
                fila.addView(cel, lp);
            }
            tb.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            if (f == 0) {
                View l = new View(this);
                l.setBackgroundColor(UI.BORDE);
                tb.addView(l, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 1)));
            }
        }
        contenido.addView(tb, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(tb, this, 0, 12, 0, 4);
    }

    /** Ejemplo: alemán (se puede tocar cada palabra) y traducción debajo. */
    void ejemplo(String de, String es) {
        LinearLayout col = UI.columna(this);
        TextView a = UI.texto(this, de, 16, UI.TINTA);
        a.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        Prueba.traducible(this, a, voz);
        col.addView(a);
        TextView b = UI.texto(this, es, 14.5f, UI.GRIS);
        col.addView(b);
        UI.margen(b, this, 0, 2, 0, 0);
        contenido.addView(col, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(col, this, 0, 14, 0, 2);
    }

    // ------------------------------------------------------------------ práctica en tarjetas

    /** Empieza con todos los ejercicios (barajados) o solo con los indicados (repetir fallos). */
    void empieza(List<Integer> solo) {
        Random r = new Random();
        int n = tema.ej.size();
        orden = new int[n][];
        for (int i = 0; i < n; i++) {
            int m = tema.ej.get(i).opciones.length;
            orden[i] = new int[m];
            for (int k = 0; k < m; k++) orden[i][k] = k;
            for (int k = m - 1; k > 0; k--) { int j = r.nextInt(k + 1); int x = orden[i][k]; orden[i][k] = orden[i][j]; orden[i][j] = x; }
        }
        cola = new ArrayList<>();
        if (solo != null) cola.addAll(solo); else for (int i = 0; i < n; i++) cola.add(i);
        Collections.shuffle(cola, r);
        pos = 0; bien = 0; elegida = -1;
        fallos = new ArrayList<>();
        tarjeta();
    }

    void tarjeta() {
        contenido.removeAllViews();
        pie.removeAllViews();
        scroll.scrollTo(0, 0);
        if (pos >= cola.size()) { resumen(); return; }
        final int i = cola.get(pos);
        Lecciones.Ejercicio e = tema.ej.get(i);
        boolean hecho = elegida >= 0;
        boolean ok = hecho && elegida == e.correcta;
        titulo.setText("Practicar · " + (pos + 1) + " de " + cola.size());
        // Avance: raya fina.
        View avance = new View(this) {
            final android.graphics.Paint pa = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                pa.setColor(UI.LINEA); cv.drawRect(0, 0, getWidth(), getHeight(), pa);
                pa.setColor(UI.VERDE); cv.drawRect(0, 0, getWidth() * (pos + (elegida >= 0 ? 1f : 0f)) / cola.size(), getHeight(), pa);
            }
        };
        contenido.addView(avance, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 3)));
        TextView te = UI.texto(this, tema.titulo, 13, UI.GRIS);
        contenido.addView(te);
        UI.margen(te, this, 0, 14, 0, 0);
        // La frase, con el hueco: relleno en verde al contestar.
        SpannableStringBuilder s = new SpannableStringBuilder();
        int h = e.frase.indexOf("___");
        if (h < 0) s.append(e.frase);
        else {
            s.append(e.frase.substring(0, h));
            int ini = s.length();
            s.append(hecho ? e.opciones[e.correcta] : "______");
            s.setSpan(new ForegroundColorSpan(hecho ? UI.VERDE : UI.GRIS), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            if (hecho) s.setSpan(new StyleSpan(Typeface.BOLD), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            s.append(e.frase.substring(h + 3));
        }
        TextView fr = UI.texto(this, "", 21, UI.TINTA);
        fr.setText(s);
        fr.setLineSpacing(UI.dp(this, 4), 1f);
        contenido.addView(fr);
        UI.margen(fr, this, 0, 18, 0, 22);
        for (int k = 0; k < orden[i].length; k++) {
            final int o = orden[i][k];
            int fondo = UI.BLANCO, borde = UI.BORDE, color = UI.TINTA;
            String marca = "";
            if (hecho) {
                if (o == e.correcta) { fondo = UI.VERDE_SUAVE; borde = UI.VERDE; color = UI.VERDE; marca = "✓  "; }
                else if (o == elegida) { fondo = UI.ROJO_SUAVE; borde = UI.ROJO; color = UI.ROJO; marca = "✗  "; }
                else color = UI.GRIS;
            }
            TextView op = UI.texto(this, marca + e.opciones[o], 17, color);
            op.setPadding(UI.dp(this, 16), UI.dp(this, 13), UI.dp(this, 16), UI.dp(this, 13));
            android.graphics.drawable.GradientDrawable g = UI.redondo(fondo, 10, this);
            g.setStroke(UI.dp(this, hecho && (o == e.correcta || o == elegida) ? 2 : 1), borde);
            op.setBackground(g);
            if (!hecho) {
                UI.pulsable(op);
                op.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    elegida = o;
                    if (o == tema.ej.get(i).correcta) bien++; else fallos.add(i);
                    tarjeta();
                } });
            }
            contenido.addView(op, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(op, this, 0, 8, 0, 0);
        }
        if (hecho) {
            SpannableStringBuilder x = new SpannableStringBuilder(ok ? "¡Bien! " : "No es esa. ");
            x.setSpan(new ForegroundColorSpan(ok ? UI.VERDE : UI.ROJO), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.setSpan(new StyleSpan(Typeface.BOLD), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.append(e.explicacion);
            TextView ex = UI.texto(this, "", 15.5f, UI.TINTA);
            ex.setText(x);
            ex.setLineSpacing(UI.dp(this, 3), 1f);
            contenido.addView(ex);
            UI.margen(ex, this, 0, 18, 0, 0);
            TextView sig = UI.boton(this, pos + 1 < cola.size() ? "Siguiente" : "Ver resultado", true);
            sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { pos++; elegida = -1; tarjeta(); } });
            pie.addView(sig, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        } else {
            TextView ay = UI.texto(this, "Elige la opción que completa la frase.", 14, UI.GRIS);
            ay.setGravity(Gravity.CENTER);
            pie.addView(ay, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
    }

    void resumen() {
        int total = cola.size();
        int pct = Math.round(100f * bien / Math.max(1, total));
        boolean completa = total == tema.ej.size();
        Ajustes aj = Col.get(this).aj;
        int antes = Lecciones.nota(aj, tema.id);
        if (completa) Lecciones.guardaNota(aj, tema.id, pct, bien, total);
        titulo.setText("Practicar · resultado");
        TextView t = UI.texto(this, bien + " de " + total + " bien", 22, pct >= 60 ? UI.VERDE : UI.ROJO);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(t);
        UI.margen(t, this, 0, 10, 0, 0);
        String sub = !completa ? "Repaso de los fallos (no cambia tu nota)"
                : antes < 0 ? "Primera vez: " + pct + " %"
                : pct > antes ? pct + " %: mejoras tu nota (antes " + antes + " %)" : pct + " % · tu mejor nota: " + Math.max(antes, pct) + " %";
        TextView s = UI.texto(this, sub, 15, UI.GRIS);
        contenido.addView(s);
        UI.margen(s, this, 0, 4, 0, 0);
        if (!fallos.isEmpty()) {
            final List<Integer> f = new ArrayList<>(fallos);
            TextView rf = UI.boton(this, "Repetir los " + f.size() + " fallos", true);
            rf.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empieza(f); } });
            pie.addView(rf, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        TextView otra = UI.boton(this, "Empezar otra vez", fallos.isEmpty());
        otra.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empieza(null); } });
        pie.addView(otra, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (!fallos.isEmpty()) UI.margen(otra, this, 0, 8, 0, 0);
        TextView teo = UI.texto(this, "Volver a la teoría", 15, UI.VERDE);
        teo.setGravity(Gravity.CENTER);
        teo.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 4));
        UI.pulsable(teo);
        teo.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        pie.addView(teo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }
}
