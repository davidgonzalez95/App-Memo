package com.memo.tarjetas;

import android.app.Activity;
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

import java.util.Locale;
import java.util.Random;

/**
 * Un tema de gramática: teoría (párrafos, tablas y ejemplos) y debajo los ejercicios. Cada ejercicio
 * se corrige al tocar una opción y enseña por qué. Al terminarlos todos se guarda la mejor nota.
 * En los ejemplos se puede tocar cualquier palabra alemana, como en el modo prueba.
 */
public class GramaticaActivity extends Activity {

    Lecciones.Tema tema;
    LinearLayout contenido, zonaEjercicios;
    /** Orden en que se enseñan las opciones de cada ejercicio (barajadas) y respuesta elegida (-1 = ninguna). */
    int[][] orden;
    int[] resp;
    TextToSpeech tts;
    boolean ttsListo;
    final Prueba.Voz voz = new Prueba.Voz() {
        @Override public void di(String de) {
            if (!ttsListo) { Toast.makeText(GramaticaActivity.this, "La voz del móvil aún no está lista", Toast.LENGTH_SHORT).show(); return; }
            tts.setLanguage(Locale.GERMAN);
            tts.speak(de, TextToSpeech.QUEUE_FLUSH, null, "gramatica");
        }
    };

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        Lecciones.carga(this);
        tema = Lecciones.tema(getIntent().getStringExtra("id"));
        if (tema == null) { finish(); return; }
        Ajustes aj = Col.get(this).aj;
        aj.pon("gramLeido_" + tema.id, true);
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
        TextView tt = UI.texto(this, "Gramática " + tema.nivel, 15, UI.GRIS);
        cab.addView(tt, UI.lpPeso(1));
        raiz.addView(cab);
        raiz.addView(UI.linea(this));
        ScrollView sv = new ScrollView(this);
        contenido = UI.columna(this);
        contenido.setPadding(UI.dp(this, 20), UI.dp(this, 18), UI.dp(this, 20), UI.dp(this, 40));
        sv.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        raiz.addView(sv, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        setContentView(raiz);

        TextView ti = UI.texto(this, tema.titulo, 21, UI.TINTA);
        ti.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(ti);
        if (!tema.resumen.isEmpty()) {
            TextView r = UI.texto(this, tema.resumen, 14, UI.GRIS);
            contenido.addView(r);
            UI.margen(r, this, 0, 4, 0, 0);
        }
        seccion("Teoría");
        for (Lecciones.Bloque bl : tema.teoria) {
            if (bl.p != null) parrafo(bl.p);
            else if (bl.tabla != null) tabla(bl.tabla);
            else ejemplo(bl.de, bl.es);
        }
        seccion("Ejercicios");
        zonaEjercicios = UI.columna(this);
        contenido.addView(zonaEjercicios, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        empieza();
    }

    @Override protected void onDestroy() {
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }

    // ------------------------------------------------------------------ teoría

    void seccion(String nombre) {
        TextView s = UI.negrita(this, nombre.toUpperCase(Locale.ROOT), 12, UI.GRIS);
        s.setLetterSpacing(0.08f);
        contenido.addView(s);
        UI.margen(s, this, 0, 26, 0, 6);
    }

    void parrafo(String p) {
        TextView t = UI.texto(this, p, 15, UI.TINTA);
        t.setLineSpacing(UI.dp(this, 3), 1f);
        contenido.addView(t);
        UI.margen(t, this, 0, 8, 0, 0);
    }

    /** Tabla sencilla: cabecera en gris y una línea fina entre filas, sin recuadros. */
    void tabla(String[][] filas) {
        LinearLayout tb = UI.columna(this);
        for (int f = 0; f < filas.length; f++) {
            LinearLayout fila = UI.fila(this);
            fila.setPadding(0, UI.dp(this, 7), 0, UI.dp(this, 7));
            for (int c = 0; c < filas[f].length; c++) {
                TextView cel = f == 0 ? UI.negrita(this, filas[f][c], 12, UI.GRIS) : UI.texto(this, filas[f][c], 14, UI.TINTA);
                if (f > 0 && c == 0) cel.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
                if (c > 0) lp.leftMargin = UI.dp(this, 10);
                fila.addView(cel, lp);
            }
            tb.addView(fila);
            if (f < filas.length - 1) tb.addView(UI.linea(this));
        }
        contenido.addView(tb, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(tb, this, 0, 10, 0, 4);
    }

    /** Ejemplo: alemán (se puede tocar cada palabra) y traducción debajo, con una raya verde a la izquierda. */
    void ejemplo(String de, String es) {
        LinearLayout f = UI.fila(this);
        View raya = new View(this);
        raya.setBackgroundColor(UI.VERDE_CLARO);
        f.addView(raya, new LinearLayout.LayoutParams(UI.dp(this, 2), ViewGroup.LayoutParams.MATCH_PARENT));
        LinearLayout col = UI.columna(this);
        col.setPadding(UI.dp(this, 12), UI.dp(this, 2), 0, UI.dp(this, 2));
        TextView a = UI.texto(this, de, 15, UI.TINTA);
        Prueba.traducible(this, a, voz);
        col.addView(a);
        TextView b = UI.texto(this, es, 14, UI.GRIS);
        col.addView(b);
        UI.margen(b, this, 0, 2, 0, 0);
        f.addView(col, UI.lpPeso(1));
        contenido.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(f, this, 0, 12, 0, 2);
    }

    // ------------------------------------------------------------------ ejercicios

    void empieza() {
        Random r = new Random();
        int n = tema.ej.size();
        orden = new int[n][];
        resp = new int[n];
        for (int i = 0; i < n; i++) {
            int m = tema.ej.get(i).opciones.length;
            orden[i] = new int[m];
            for (int k = 0; k < m; k++) orden[i][k] = k;
            for (int k = m - 1; k > 0; k--) { int j = r.nextInt(k + 1); int x = orden[i][k]; orden[i][k] = orden[i][j]; orden[i][j] = x; }
            resp[i] = -1;
        }
        pintaEjercicios();
    }

    void pintaEjercicios() {
        zonaEjercicios.removeAllViews();
        TextView ayuda = UI.texto(this, "Elige la opción que completa la frase. Se corrige al momento.", 13, UI.GRIS);
        zonaEjercicios.addView(ayuda);
        int hechos = 0, bien = 0;
        for (int i = 0; i < tema.ej.size(); i++) {
            pintaEjercicio(i);
            if (resp[i] >= 0) { hechos++; if (resp[i] == tema.ej.get(i).correcta) bien++; }
        }
        if (hechos == tema.ej.size()) {
            int pct = Math.round(100f * bien / hechos);
            int antes = Lecciones.nota(Col.get(this).aj, tema.id);
            Lecciones.guardaNota(Col.get(this).aj, tema.id, pct);
            zonaEjercicios.addView(UI.linea(this));
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER_VERTICAL);
            f.setPadding(0, UI.dp(this, 16), 0, 0);
            LinearLayout iz = UI.columna(this);
            iz.addView(UI.texto(this, bien + " de " + hechos + " bien · " + pct + " %", 16, pct >= 60 ? UI.VERDE : UI.ROJO));
            String sub = antes < 0 ? "Primera vez" : pct > antes ? "Mejoras tu nota (antes " + antes + " %)" : "Tu mejor nota: " + Math.max(antes, pct) + " %";
            iz.addView(UI.texto(this, sub, 13, UI.GRIS));
            f.addView(iz, UI.lpPeso(1));
            TextView rep = UI.texto(this, "Repetir", 15, UI.VERDE);
            rep.setPadding(UI.dp(this, 12), UI.dp(this, 8), 0, UI.dp(this, 8));
            UI.pulsable(rep);
            rep.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empieza(); } });
            f.addView(rep);
            zonaEjercicios.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
    }

    void pintaEjercicio(final int i) {
        Lecciones.Ejercicio e = tema.ej.get(i);
        boolean hecho = resp[i] >= 0;
        boolean ok = hecho && resp[i] == e.correcta;
        LinearLayout bloque = UI.columna(this);
        bloque.setPadding(0, UI.dp(this, 14), 0, UI.dp(this, 14));
        // La frase, con el hueco relleno al contestar (verde si acierta; si no, la correcta en verde).
        SpannableStringBuilder s = new SpannableStringBuilder();
        s.append((i + 1) + ".  ");
        s.setSpan(new ForegroundColorSpan(UI.GRIS), 0, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        int h = e.frase.indexOf("___");
        if (h < 0) s.append(e.frase);
        else {
            s.append(e.frase.substring(0, h));
            int ini = s.length();
            s.append(hecho ? e.opciones[e.correcta] : "_____");
            if (hecho) {
                s.setSpan(new ForegroundColorSpan(UI.VERDE), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                s.setSpan(new StyleSpan(Typeface.BOLD), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            } else s.setSpan(new ForegroundColorSpan(UI.GRIS), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            s.append(e.frase.substring(h + 3));
        }
        TextView fr = UI.texto(this, "", 16, UI.TINTA);
        fr.setText(s);
        fr.setLineSpacing(UI.dp(this, 2), 1f);
        bloque.addView(fr);
        // Opciones en fila; si son largas, una debajo de otra.
        boolean largas = false;
        for (String o : e.opciones) if (o.length() > 14) largas = true;
        LinearLayout ops = largas ? UI.columna(this) : UI.fila(this);
        for (int k = 0; k < orden[i].length; k++) {
            final int o = orden[i][k];
            int fondo = UI.BLANCO, borde = UI.BORDE, color = UI.TINTA;
            if (hecho) {
                if (o == e.correcta) { fondo = UI.VERDE_SUAVE; borde = UI.VERDE; color = UI.VERDE; }
                else if (o == resp[i]) { fondo = UI.ROJO_SUAVE; borde = UI.ROJO; color = UI.ROJO; }
                else color = UI.GRIS;
            }
            TextView op = UI.texto(this, e.opciones[o], 15, color);
            op.setGravity(largas ? Gravity.START | Gravity.CENTER_VERTICAL : Gravity.CENTER);
            op.setPadding(UI.dp(this, 12), UI.dp(this, 9), UI.dp(this, 12), UI.dp(this, 9));
            op.setBackground(UI.borde(fondo, borde, 6, this));
            if (!hecho) {
                UI.pulsable(op);
                op.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    resp[i] = o;
                    pintaEjercicios();
                } });
            }
            LinearLayout.LayoutParams lp = largas
                    ? new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)
                    : new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
            if (k > 0) { if (largas) lp.topMargin = UI.dp(this, 6); else lp.leftMargin = UI.dp(this, 8); }
            ops.addView(op, lp);
        }
        bloque.addView(ops, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(ops, this, 0, 10, 0, 0);
        if (hecho) {
            SpannableStringBuilder x = new SpannableStringBuilder(ok ? "Bien. " : "No. ");
            x.setSpan(new ForegroundColorSpan(ok ? UI.VERDE : UI.ROJO), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.setSpan(new StyleSpan(Typeface.BOLD), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.append(e.explicacion);
            TextView ex = UI.texto(this, "", 14, UI.GRIS);
            ex.setText(x);
            bloque.addView(ex);
            UI.margen(ex, this, 0, 8, 0, 0);
        }
        zonaEjercicios.addView(bloque, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (i < tema.ej.size() - 1) zonaEjercicios.addView(UI.linea(this));
    }
}
