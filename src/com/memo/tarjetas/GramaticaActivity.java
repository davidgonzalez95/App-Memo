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
 * Gramática en cuatro modos:
 *  - Teoría (extra "id"): explicación corta y sencilla, tablas y ejemplos (se puede tocar cada palabra alemana).
 *  - Practicar un tema (extras "id" + "practica"): sus ejercicios de uno en uno. Al tocar una opción
 *    se corrige y se explica; al final, la nota y repetir solo los fallos.
 *  - Mezcla (extra "mezcla" + "nivel" y opcional "cat"): una tanda de 20 ejercicios de todos los temas del nivel.
 *  - Repaso (extra "repaso" + "nivel" y opcional "cat"): tarjetas de gramática con repetición espaciada:
 *    la frase con el hueco, piensas la respuesta, la ves y dices qué tal (Otra vez · Bien · Fácil).
 */
public class GramaticaActivity extends Activity {

    Lecciones.Tema tema;
    LinearLayout contenido, pie;
    ScrollView scroll;
    TextView titulo;
    boolean practica, ancha;   // ancha: en el ordenador, la teoría en columnas y la frase al lado de sus opciones
    TextToSpeech tts;
    boolean ttsListo;
    final Prueba.Voz voz = new Prueba.Voz() {
        @Override public void di(String de) {
            if (!ttsListo) { Toast.makeText(GramaticaActivity.this, "La voz del móvil aún no está lista", Toast.LENGTH_SHORT).show(); return; }
            tts.setLanguage(Locale.GERMAN);
            tts.speak(de, TextToSpeech.QUEUE_FLUSH, null, "gramatica");
        }
    };

    // Práctica: cola de {índice del tema, índice del ejercicio}, opciones barajadas, respuesta de la tarjeta actual.
    static final int TANDA = 20;
    List<int[]> cola = new ArrayList<>();
    final java.util.Map<String, int[]> orden = new java.util.HashMap<>();
    int pos, elegida = -1, bien;
    List<int[]> fallos = new ArrayList<>();
    boolean mezcla, repaso, vuelta, repite;   // vuelta: en el repaso, la respuesta ya se ve; repite: tanda de solo los fallos
    String nivel, cat;
    int vistas, otraVez;              // repaso: tarjetas contestadas y las que volvieron a la cola
    java.util.Map<String, int[]> srs;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        Lecciones.carga(this);
        mezcla = getIntent().getBooleanExtra("mezcla", false);
        repaso = getIntent().getBooleanExtra("repaso", false);
        nivel = getIntent().getStringExtra("nivel");
        cat = getIntent().getStringExtra("cat");
        tema = Lecciones.tema(getIntent().getStringExtra("id"));
        if (tema == null && !mezcla && !repaso) { finish(); return; }
        practica = getIntent().getBooleanExtra("practica", false) || mezcla;
        Prueba.carga(this);
        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() { @Override public void onInit(int st) { ttsListo = st == TextToSpeech.SUCCESS; } });

        ancha = Plataforma.ancho(this);
        if (ancha) Plataforma.ventanaEntera(this);
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 16), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        cab.addView(atras);
        titulo = UI.texto(this, repaso ? "Repaso" : (practica ? "Practicar · " : "Gramática · ") + (tema != null ? tema.nivel : nivel), 15, UI.GRIS);
        cab.addView(titulo, UI.lpPeso(1));
        if (repaso) {
            tDeshacer = UI.icono(this, "deshacer");
            tDeshacer.setContentDescription("Deshacer");
            tDeshacer.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { deshacer(); } });
            cab.addView(tDeshacer);
            cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6));
        }
        raiz.addView(cab);
        raiz.addView(UI.linea(this));
        scroll = new ScrollView(this);
        contenido = practica || repaso ? UI.columna(this) : Plataforma.hojas(this);
        View lector = practica || repaso ? null : Plataforma.lector(this, contenido);   // ordenador: la teoría en hojas, de una en una o de dos en dos
        if (lector == null) contenido.setPadding(UI.dp(this, ancha ? 48 : 20), UI.dp(this, ancha ? 28 : 18), UI.dp(this, ancha ? 48 : 20), UI.dp(this, 32));
        if (lector == null) scroll.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        else scroll = (ScrollView) contenido.getParent();
        raiz.addView(lector == null ? scroll : lector, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        // Botón fijo abajo: «Practicar» en la teoría, «Siguiente» en la práctica.
        pie = Plataforma.tope(this, 720);
        pie.setPadding(UI.dp(this, 20), UI.dp(this, 10), UI.dp(this, 20), UI.dp(this, 14));
        raiz.addView(UI.linea(this));
        raiz.addView(pie);
        setContentView(raiz);

        if (repaso) empiezaRepaso(); else if (practica) empieza(null); else teoria();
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
        TextView cat = UI.texto(this, (tema.para.isEmpty() ? "" : tema.para + "\n") + tema.cat + " · " + tema.nivel, 13.5f, UI.GRIS);
        contenido.addView(cat);
        UI.margen(cat, this, 0, 4, 0, 6);
        for (Lecciones.Bloque bl : tema.teoria) {
            if (bl.k != null) clave(bl.k);
            else if (bl.p != null) parrafo(bl.p);
            else if (bl.tabla != null) tabla(bl.tabla);
            else ejemplo(bl.de, bl.es);
        }
        enTemario();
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

    /** Lo que se vio de este tema en el temario de alemán, entero y día por día (fecha, título,
     *  la hoja completa y un enlace a la hoja del día para sus ejercicios y marcarla leída). */
    void enTemario() {
        List<Temario.Dia> us = new ArrayList<>();
        for (Temario.Dia d : Temario.dias(this, "de"))
            for (String r : d.rel) if (r.equals(tema.id)) { us.add(d); break; }
        if (us.isEmpty()) return;
        TextView h = UI.texto(this, "EN TU TEMARIO · " + us.size() + (us.size() == 1 ? " DÍA" : " DÍAS"), 11.5f, UI.GRIS);
        h.setTypeface(h.getTypeface(), Typeface.BOLD);
        h.setLetterSpacing(0.08f);
        contenido.addView(h);
        UI.margen(h, this, 0, 30, 0, 0);
        for (final Temario.Dia d : us) {
            int color = Temario.color(d);
            View raya = UI.linea(this);
            contenido.addView(raya);
            UI.margen(raya, this, 0, 12, 0, 12);
            TextView r = UI.texto(this, Temario.rango(d), 11, color);
            r.setLetterSpacing(0.08f);
            r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            contenido.addView(r);
            TextView t = UI.texto(this, d.t, 18, UI.TINTA);
            t.setTypeface(t.getTypeface(), Typeface.BOLD);
            contenido.addView(t);
            UI.margen(t, this, 0, 3, 0, 6);
            LinearLayout caja = ancha ? contenido : UI.columna(this);   // en hojas, pieza a pieza, para que cada una caiga donde quepa
            Temario.pinta(this, caja, d.b, color);
            if (!ancha) contenido.addView(caja, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            TextView abre = UI.texto(this, "Soluciones y ejercicios de este día  ›", 15, color);
            abre.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 6));
            UI.pulsable(abre);
            abre.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                TemarioActivity.abreDia(GramaticaActivity.this, d, null);
            } });
            contenido.addView(abre);
        }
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

    Lecciones.Tema temaDe(int[] c) { return Lecciones.temas.get(c[0]); }
    Lecciones.Ejercicio ejDe(int[] c) { return temaDe(c).ej.get(c[1]); }

    /** Opciones barajadas, siempre en el mismo orden para el mismo ejercicio durante la sesión. */
    int[] ordenDe(int[] c) {
        String k = c[0] + "#" + c[1];
        int[] o = orden.get(k);
        if (o == null) {
            Random r = new Random();
            int m = ejDe(c).opciones.length;
            o = new int[m];
            for (int i = 0; i < m; i++) o[i] = i;
            for (int i = m - 1; i > 0; i--) { int j = r.nextInt(i + 1); int x = o[i]; o[i] = o[j]; o[j] = x; }
            orden.put(k, o);
        }
        return o;
    }

    /**
     * Empieza con todos los ejercicios (barajados) o solo con los indicados (repetir fallos).
     * Un tema: todos sus ejercicios. Mezcla: una tanda de 20 de todos los temas del nivel o del grupo.
     */
    void empieza(List<int[]> solo) {
        Random r = new Random();
        orden.clear();
        repite = solo != null;
        cola = new ArrayList<>();
        if (solo != null) cola.addAll(solo);
        else if (!mezcla) {
            int ti = Lecciones.temas.indexOf(tema);
            for (int i = 0; i < tema.ej.size(); i++) cola.add(new int[]{ti, i});
        } else {
            for (int ti = 0; ti < Lecciones.temas.size(); ti++) {
                Lecciones.Tema t = Lecciones.temas.get(ti);
                if (Lecciones.entra(t, nivel, cat)) for (int i = 0; i < t.ej.size(); i++) cola.add(new int[]{ti, i});
            }
            Collections.shuffle(cola, r);
            if (cola.size() > TANDA) cola = new ArrayList<>(cola.subList(0, TANDA));
        }
        Collections.shuffle(cola, r);
        pos = 0; bien = 0; elegida = -1;
        fallos = new ArrayList<>();
        if (cola.isEmpty()) { finish(); return; }
        tarjeta();
    }

    /** Tamaño de letra de los ejercicios: en el ordenador, un cuarto mayor. */
    float g(float sp) { return ancha ? sp * 1.25f : sp; }

    /** Barra fina de avance arriba de la tarjeta. */
    void avance(final float hecho) {
        View avance = new View(this) {
            final android.graphics.Paint pa = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                pa.setColor(UI.LINEA); cv.drawRect(0, 0, getWidth(), getHeight(), pa);
                pa.setColor(UI.VERDE); cv.drawRect(0, 0, getWidth() * hecho, getHeight(), pa);
            }
        };
        contenido.addView(avance, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 3)));
        if (ancha) UI.margen(avance, this, 0, 0, 0, 40);
    }

    /** La frase con el hueco: vacío, o relleno con la respuesta en verde. */
    TextView frase(Lecciones.Ejercicio e, boolean rellena, float sp) {
        SpannableStringBuilder s = new SpannableStringBuilder();
        int h = e.frase.indexOf("___");
        if (h < 0) s.append(e.frase);
        else {
            s.append(e.frase.substring(0, h));
            int ini = s.length();
            s.append(rellena ? e.opciones[e.correcta] : "______");
            s.setSpan(new ForegroundColorSpan(rellena ? UI.VERDE : UI.GRIS), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            if (rellena) s.setSpan(new StyleSpan(Typeface.BOLD), ini, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            s.append(e.frase.substring(h + 3));
        }
        TextView fr = UI.texto(this, "", sp, UI.TINTA);
        fr.setText(s);
        fr.setLineSpacing(UI.dp(this, 4), 1f);
        return fr;
    }

    void tarjeta() {
        contenido.removeAllViews();
        pie.removeAllViews();
        scroll.scrollTo(0, 0);
        if (pos >= cola.size()) { resumen(); return; }
        final int[] c = cola.get(pos);
        final Lecciones.Tema t = temaDe(c);
        Lecciones.Ejercicio e = ejDe(c);
        boolean hecho = elegida >= 0;
        boolean ok = hecho && elegida == e.correcta;
        titulo.setText("Practicar · " + (pos + 1) + " de " + cola.size());
        avance((pos + (hecho ? 1f : 0f)) / cola.size());
        // En la mezcla cada frase es de un tema distinto: se dice cuál (y su nivel si se mezclan niveles).
        TextView te = UI.texto(this, t.titulo + (mezcla && "Todos".equals(nivel) ? " · " + t.nivel : ""), 13, UI.GRIS);
        contenido.addView(te);
        UI.margen(te, this, 0, 14, 0, 0);
        TextView fr = frase(e, hecho, g(21));
        contenido.addView(fr);
        UI.margen(fr, this, 0, 18, 0, 22);
        LinearLayout der = Plataforma.derecha(contenido, 1);
        int[] ord = ordenDe(c);
        for (final int o : ord) {
            int fondo = UI.BLANCO, borde = UI.BORDE, color = UI.TINTA;
            String marca = "";
            if (hecho) {
                if (o == e.correcta) { fondo = UI.VERDE_SUAVE; borde = UI.VERDE; color = UI.VERDE; marca = "✓  "; }
                else if (o == elegida) { fondo = UI.ROJO_SUAVE; borde = UI.ROJO; color = UI.ROJO; marca = "✗  "; }
                else color = UI.GRIS;
            }
            TextView op = UI.texto(this, marca + e.opciones[o], g(17), color);
            op.setPadding(UI.dp(this, 16), UI.dp(this, 13), UI.dp(this, 16), UI.dp(this, 13));
            android.graphics.drawable.GradientDrawable g = UI.redondo(fondo, 10, this);
            g.setStroke(UI.dp(this, hecho && (o == e.correcta || o == elegida) ? 2 : 1), borde);
            op.setBackground(g);
            if (!hecho) {
                UI.pulsable(op);
                op.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    elegida = o;
                    if (o == ejDe(c).correcta) bien++; else fallos.add(c);
                    tarjeta();
                } });
            }
            der.addView(op, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(op, this, 0, 8, 0, 0);
        }
        if (hecho) {
            SpannableStringBuilder x = new SpannableStringBuilder(ok ? "¡Bien! " : "No es esa. ");
            x.setSpan(new ForegroundColorSpan(ok ? UI.VERDE : UI.ROJO), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.setSpan(new StyleSpan(Typeface.BOLD), 0, x.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            x.append(e.explicacion);
            TextView ex = UI.texto(this, "", g(15.5f), UI.TINTA);
            ex.setText(x);
            ex.setLineSpacing(UI.dp(this, 3), 1f);
            der.addView(ex);
            UI.margen(ex, this, 0, 18, 0, 0);
            if (mezcla) enlaceTeoria(t, der);
            TextView sig = UI.boton(this, pos + 1 < cola.size() ? "Siguiente" : "Ver resultado", true);
            sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { pos++; elegida = -1; tarjeta(); } });
            pie.addView(sig, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        } else {
            TextView ay = UI.texto(this, "Elige la opción que completa la frase.", 14, UI.GRIS);
            ay.setGravity(Gravity.CENTER);
            pie.addView(ay, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
    }

    /** «Ver la teoría de …»: abre el tema sin perder la tanda. */
    void enlaceTeoria(final Lecciones.Tema t, LinearLayout donde) {
        TextView v = UI.texto(this, "Ver la teoría: " + t.titulo, 14.5f, UI.VERDE);
        v.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 6));
        UI.pulsable(v);
        v.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) {
            startActivity(new Intent(GramaticaActivity.this, GramaticaActivity.class).putExtra("id", t.id));
        } });
        donde.addView(v);
    }

    void resumen() {
        int total = cola.size();
        int pct = Math.round(100f * bien / Math.max(1, total));
        Ajustes aj = Col.get(this).aj;
        boolean completa = !mezcla && total == tema.ej.size();
        String sub;
        if (mezcla) {
            // Al historial (Progreso › Gramática) por tema, sin tocar la mejor nota de cada uno.
            if (!repite) {
                java.util.Map<String, int[]> porTema = new java.util.LinkedHashMap<>();
                for (int[] c : cola) {
                    String id = temaDe(c).id;
                    int[] x = porTema.get(id);
                    if (x == null) porTema.put(id, x = new int[2]);
                    x[1]++;
                    boolean mal = false;
                    for (int[] f : fallos) if (f[0] == c[0] && f[1] == c[1]) mal = true;
                    if (!mal) x[0]++;
                }
                for (java.util.Map.Entry<String, int[]> en : porTema.entrySet()) Lecciones.anotaHist(aj, en.getKey(), en.getValue()[0], en.getValue()[1]);
            }
            sub = pct + " % · ejercicios de " + (cat != null ? cat.toLowerCase(Locale.ROOT) : "todo " + ("Todos".equals(nivel) ? "A1–C1" : "el nivel " + nivel));
        } else {
            int antes = Lecciones.nota(aj, tema.id);
            if (completa) Lecciones.guardaNota(aj, tema.id, pct, bien, total);
            sub = !completa ? "Repaso de los fallos (no cambia tu nota)"
                    : antes < 0 ? "Primera vez: " + pct + " %"
                    : pct > antes ? pct + " %: mejoras tu nota (antes " + antes + " %)" : pct + " % · tu mejor nota: " + Math.max(antes, pct) + " %";
        }
        titulo.setText("Practicar · resultado");
        TextView t = UI.texto(this, bien + " de " + total + " bien", 22, pct >= 60 ? UI.VERDE : UI.ROJO);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(t);
        UI.margen(t, this, 0, 10, 0, 0);
        TextView s = UI.texto(this, sub, 15, UI.GRIS);
        contenido.addView(s);
        UI.margen(s, this, 0, 4, 0, 0);
        // En la mezcla: qué temas fallaste, para ir a su teoría.
        if (mezcla && !fallos.isEmpty()) {
            java.util.Set<Lecciones.Tema> malos = new java.util.LinkedHashSet<>();
            for (int[] f : fallos) malos.add(temaDe(f));
            TextView h = UI.texto(this, "Temas que fallaste", 13, UI.GRIS);
            contenido.addView(h);
            UI.margen(h, this, 0, 22, 0, 0);
            for (Lecciones.Tema m : malos) enlaceTeoria(m, contenido);
        }
        if (!fallos.isEmpty()) {
            final List<int[]> f = new ArrayList<>(fallos);
            TextView rf = UI.boton(this, "Repetir los " + f.size() + " fallos", true);
            rf.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empieza(f); } });
            pie.addView(rf, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        TextView otra = UI.boton(this, mezcla ? "Otra tanda de " + TANDA : "Empezar otra vez", fallos.isEmpty());
        otra.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empieza(null); } });
        pie.addView(otra, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (!fallos.isEmpty()) UI.margen(otra, this, 0, 8, 0, 0);
        TextView teo = UI.texto(this, mezcla ? "Terminar" : "Volver a la teoría", 15, UI.VERDE);
        teo.setGravity(Gravity.CENTER);
        teo.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 4));
        UI.pulsable(teo);
        teo.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        pie.addView(teo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    // ------------------------------------------------------------------ repaso: tarjetas de gramática

    /** Las que tocan hoy y hasta 15 nuevas, de todos los temas del nivel mezclados. */
    void empiezaRepaso() {
        Ajustes aj = Col.get(this).aj;
        srs = Lecciones.srs(aj);
        List<int[]>[] r = Lecciones.repaso(aj, nivel, cat);
        Random rnd = new Random();
        Collections.shuffle(r[0], rnd);
        // Las nuevas en orden de los temas (primero lo más básico), pero mezclando dentro de cada grupo de 15.
        List<int[]> nuevas = new ArrayList<>(r[1].subList(0, Math.min(Lecciones.NUEVAS, r[1].size())));
        Collections.shuffle(nuevas, rnd);
        cola = new ArrayList<>(r[0]);
        cola.addAll(nuevas);
        pos = 0; vistas = 0; otraVez = 0; vuelta = false;
        orden.clear();
        tarjetaRepaso();
    }

    View tDeshacer;
    /** Repaso: cómo estaba todo antes de cada respuesta, para volver a la tarjeta anterior. {cola, pos, vistas, otraVez, clave, caja y día (null = nueva), historial}. */
    final List<Object[]> pila = new ArrayList<>();

    @SuppressWarnings("unchecked")
    void deshacer() {
        if (vuelta) vuelta = false;
        else {
            if (pila.isEmpty()) return;
            Object[] x = pila.remove(pila.size() - 1);
            Ajustes aj = Col.get(this).aj;
            cola = (List<int[]>) x[0];
            pos = (Integer) x[1];
            vistas = (Integer) x[2];
            otraVez = (Integer) x[3];
            if (x[5] == null) srs.remove((String) x[4]); else srs.put((String) x[4], (int[]) x[5]);
            Lecciones.guardaSrs(aj, srs);
            aj.pon("gramHist", (String) x[6]);
        }
        tarjetaRepaso();
    }

    void tarjetaRepaso() {
        boolean hay = vuelta || !pila.isEmpty();
        tDeshacer.setEnabled(hay);
        tDeshacer.setAlpha(hay ? 1f : 0.25f);
        contenido.removeAllViews();
        pie.removeAllViews();
        scroll.scrollTo(0, 0);
        if (pos >= cola.size()) { finRepaso(); return; }
        final int[] c = cola.get(pos);
        final Lecciones.Tema t = temaDe(c);
        final Lecciones.Ejercicio e = ejDe(c);
        final String clave = t.id + "#" + c[1];
        final int[] st = srs.get(clave);
        titulo.setText("Repaso · quedan " + (cola.size() - pos));
        avance(pos / (float) cola.size());
        // Cabecera de la tarjeta: el grupo en verde y el tema; así se distingue de las de vocabulario.
        TextView gr = UI.texto(this, t.cat.toUpperCase(Locale.ROOT) + "  ·  " + t.nivel, 11.5f, UI.VERDE);
        gr.setTypeface(gr.getTypeface(), Typeface.BOLD);
        gr.setLetterSpacing(0.08f);
        contenido.addView(gr);
        UI.margen(gr, this, 0, 18, 0, 0);
        TextView tt = UI.texto(this, t.titulo + (st == null ? "  ·  nueva" : ""), 14, UI.GRIS);
        contenido.addView(tt);
        UI.margen(tt, this, 0, 3, 0, 0);
        TextView fr = frase(e, vuelta, g(23));
        contenido.addView(fr);
        UI.margen(fr, this, 0, 26, 0, 0);
        if (!vuelta) {
            // Ordenador: en la mitad izquierda, como saldrá con la respuesta, para que no salte al girarla.
            LinearLayout lado = ancha ? Plataforma.derecha(contenido, 1) : contenido;
            TextView q = UI.texto(this, "Piensa qué va en el hueco y luego mira la respuesta.", 14, UI.GRIS);
            lado.addView(q);
            UI.margen(q, this, 0, 24, 0, 0);
            // Pista: las opciones, solo si las pides.
            final TextView pista = UI.texto(this, "Ver opciones", 14.5f, UI.VERDE);
            pista.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 8));
            UI.pulsable(pista);
            pista.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                StringBuilder b = new StringBuilder();
                for (int o : ordenDe(c)) b.append(b.length() == 0 ? "" : "   ·   ").append(e.opciones[o]);
                pista.setText(b);
                pista.setTextColor(UI.TINTA);
                pista.setOnClickListener(null);
            } });
            lado.addView(pista);
            TextView ver = UI.boton(this, "Mostrar respuesta", true);
            ver.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { vuelta = true; tarjetaRepaso(); } });
            pie.addView(ver, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            return;
        }
        LinearLayout der = Plataforma.derecha(contenido, 1);
        if (!ancha) {
            View sep = UI.linea(this);
            contenido.addView(sep);
            UI.margen(sep, this, 0, 22, 0, 16);
        }
        TextView ex = UI.texto(this, e.explicacion, g(15.5f), UI.TINTA);
        ex.setLineSpacing(UI.dp(this, 3), 1f);
        der.addView(ex);
        if (ancha) UI.margen(ex, this, 0, 26, 0, 0);
        enlaceTeoria(t, der);
        // Otra vez · Bien · Fácil, con cuándo vuelve cada una (como en el estudio de tarjetas).
        LinearLayout fila = UI.fila(this);
        String[] nom = {"Otra vez", "Bien", "Fácil"};
        int[] col = {UI.ROJO, UI.VERDE, UI.AZUL};
        for (int k = 0; k < 3; k++) {
            final int resp = k;
            final int caja = Lecciones.caja(st, k);
            int dias = k == 0 ? 0 : Lecciones.DIAS[Math.max(1, caja)];
            LinearLayout b = UI.columna(this);
            b.setGravity(Gravity.CENTER);
            b.setPadding(0, UI.dp(this, 9), 0, UI.dp(this, 9));
            b.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this));
            TextView n = UI.negrita(this, nom[k], 15, col[k]);
            n.setGravity(Gravity.CENTER);
            b.addView(n);
            TextView d = UI.texto(this, k == 0 ? "ahora" : Lecciones.dias(dias), 12, UI.GRIS);
            d.setGravity(Gravity.CENTER);
            b.addView(d);
            UI.pulsable(b);
            final int diasF = dias;
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                pila.add(new Object[]{new ArrayList<>(cola), pos, vistas, otraVez, clave, st, Col.get(GramaticaActivity.this).aj.texto("gramHist", "")});
                srs.put(clave, new int[]{resp == 0 ? 0 : Math.max(1, caja), Lecciones.hoy() + diasF});
                Lecciones.guardaSrs(Col.get(GramaticaActivity.this).aj, srs);
                Lecciones.anotaHist(Col.get(GramaticaActivity.this).aj, t.id, resp == 0 ? 0 : 1, 1);
                vistas++;
                if (resp == 0) { otraVez++; cola.add(Math.min(cola.size(), pos + 4), c); }   // vuelve dentro de unas tarjetas
                pos++;
                vuelta = false;
                tarjetaRepaso();
            } });
            LinearLayout.LayoutParams lp = UI.lpPeso(1);
            if (k > 0) lp.leftMargin = UI.dp(this, 8);
            fila.addView(b, lp);
        }
        pie.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    void finRepaso() {
        titulo.setText("Repaso");
        Ajustes aj = Col.get(this).aj;
        List<int[]>[] r = Lecciones.repaso(aj, nivel, cat);
        TextView t = UI.texto(this, vistas == 0 ? "Nada que repasar hoy" : "Hecho por hoy", 22, UI.TINTA);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(t);
        UI.margen(t, this, 0, 10, 0, 0);
        String sub = vistas == 0 ? "Todas las tarjetas de gramática de aquí están al día."
                : vistas + (vistas == 1 ? " respuesta" : " respuestas") + (otraVez > 0 ? " · " + otraVez + " con «Otra vez»" : "");
        TextView s = UI.texto(this, sub, 15, UI.GRIS);
        contenido.addView(s);
        UI.margen(s, this, 0, 4, 0, 0);
        if (!r[1].isEmpty()) {
            TextView mas = UI.boton(this, "Seguir con " + Math.min(Lecciones.NUEVAS, r[1].size()) + " nuevas más", true);
            mas.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { empiezaRepaso(); } });
            pie.addView(mas, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        TextView fin = UI.texto(this, "Terminar", 15, UI.VERDE);
        fin.setGravity(Gravity.CENTER);
        fin.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 4));
        UI.pulsable(fin);
        fin.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        pie.addView(fin, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }
}
