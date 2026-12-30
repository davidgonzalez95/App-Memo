package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.graphics.Typeface;
import android.os.Bundle;
import android.os.Handler;
import android.text.InputType;
import android.text.SpannableStringBuilder;
import android.text.Spanned;
import android.text.style.StrikethroughSpan;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputMethodManager;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import org.json.JSONObject;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/**
 * Los temarios de David fuera de la lista (extra «modo»):
 *  - tarjetas: tarjetas de teoría de Gramática › Mazos (extras «pad», «hijo», «titulo»). Cara: el título
 *    corto y la fecha; reverso: la respuesta y la tabla, el código o la caja del día. Repetición espaciada sencilla.
 *  - escribe: ejercicios de alemán escribiendo en el hueco (extras «dia» o «mezcla», «max»). «Mostrar» dice
 *    si está bien o mal, la respuesta y por qué; al final, la nota y repetir los fallos.
 *  - test: preguntas tipo examen de Databricks de una sección (extra «sec», -1 = de todas) con corrección al momento.
 *  - examen: simulacro n de Databricks (extra «n»): 45 preguntas, 90 min, nota al final; con el modo prueba,
 *    al marcar dice si está bien y dónde se vio.
 * La hoja del día (abreDia) también vive aquí para poder abrirla desde la lista y desde los exámenes.
 */
public class TemarioActivity extends Activity {

    Col col;
    LinearLayout contenido, pie;
    ScrollView scroll;
    TextView titulo, derecha;
    View barra;
    float avance;
    String modo;
    boolean ancha;   // ordenador: letra mayor y una columna centrada

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        col = Col.get(this);
        modo = getIntent().getStringExtra("modo");
        antes = b == null ? null : b.getString("examen");
        if (modo == null) { finish(); return; }

        ancha = Plataforma.ancho(this);
        if (ancha) Plataforma.ventanaEntera(this);
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 16), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { onBackPressed(); } });
        cab.addView(atras);
        titulo = UI.texto(this, "", 15, UI.GRIS);
        titulo.setSingleLine(true);
        titulo.setEllipsize(android.text.TextUtils.TruncateAt.END);
        cab.addView(titulo, UI.lpPeso(1));
        derecha = UI.texto(this, "", 14, UI.GRIS);
        derecha.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        if (ancha && modo.equals("examen")) {   // el modo prueba no es del examen de verdad: va aparte, en la cabecera
            cabPrueba = UI.fila(this);
            cabPrueba.setGravity(Gravity.CENTER_VERTICAL);
            cabPrueba.addView(UI.texto(this, "Modo prueba: corrige al momento", 13.5f, UI.GRIS));
            android.widget.Switch sw = new android.widget.Switch(this);
            sw.setChecked(col.aj.si("dbPrueba", false));
            sw.setOnCheckedChangeListener(new android.widget.CompoundButton.OnCheckedChangeListener() {
                @Override public void onCheckedChanged(android.widget.CompoundButton b, boolean on) { prueba = on; col.aj.pon("dbPrueba", on); if (!entregado) preguntaAncha(); }
            });
            cabPrueba.addView(sw);
            UI.margen(sw, this, 10, 0, 22, 0);
            cab.addView(cabPrueba);
        }
        cab.addView(derecha);
        UI.margen(derecha, this, 10, 0, 0, 0);
        if (modo.equals("tarjetas")) {   // volver a la tarjeta anterior, como en el vocabulario
            tDeshacer = UI.icono(this, "deshacer");
            tDeshacer.setContentDescription("Deshacer");
            tDeshacer.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { deshacer(); } });
            // La misma cabecera que al estudiar un mazo de vocabulario: nombre en negrita, tres contadores, deshacer y menú.
            cab.removeView(derecha);
            titulo.setTextSize(16 * UI.ESCALA);
            titulo.setTextColor(UI.TINTA);
            titulo.setTypeface(titulo.getTypeface(), Typeface.BOLD);
            int[] cs = {UI.AZUL, UI.ROJO, UI.VERDE};
            for (int i = 0; i < 3; i++) {
                cuentas[i] = UI.negrita(this, "", 14, cs[i]);
                cuentas[i].setPadding(UI.dp(this, 5), UI.dp(this, 2), UI.dp(this, 5), UI.dp(this, 2));
                cab.addView(cuentas[i]);
            }
            cab.addView(tDeshacer);
            TextView menu = UI.texto(this, "⋯", 22, UI.TINTA);
            menu.setGravity(Gravity.CENTER);
            menu.setContentDescription("Más opciones");
            UI.pulsable(menu);
            menu.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { menu(); } });
            cab.addView(menu, new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
            UI.cargaSonidos(this);
            cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6));
        }
        raiz.addView(cab);
        // Raya de progreso fina bajo la cabecera.
        FrameLayout fb = new FrameLayout(this);
        fb.setBackgroundColor(UI.LINEA);
        barra = new View(this) {
            @Override protected void onMeasure(int w, int h) {
                int ancho = ((View) getParent()).getWidth();
                setMeasuredDimension(Math.round(ancho * avance), MeasureSpec.getSize(h));
            }
        };
        fb.addView(barra, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, UI.dp(this, 2)));
        if (modo.equals("tarjetas")) raiz.addView(UI.linea(this));
        else raiz.addView(fb, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 2)));
        scroll = new ScrollView(this);
        contenido = modo.equals("examen") ? UI.columna(this) : Plataforma.tope(this, 760);
        contenido.setPadding(UI.dp(this, ancha ? 48 : 20), ancha ? modo.equals("examen") || modo.equals("test") ? UI.dp(this, 32) : getResources().getDisplayMetrics().heightPixels / 10 : UI.dp(this, 14), UI.dp(this, ancha ? 48 : 20), UI.dp(this, 28));
        scroll.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        scroll.setFillViewport(true);
        raiz.addView(scroll, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        boolean anchaTarj = ancha && modo.equals("tarjetas");   // en el ordenador, la barra de `StudyActivity`
        pie = Plataforma.tope(this, modo.equals("examen") ? 1100 : anchaTarj ? 640 : 720);
        pie.setPadding(UI.dp(this, 16), UI.dp(this, 10), UI.dp(this, 16), UI.dp(this, anchaTarj ? 24 : 14));
        if (!anchaTarj) raiz.addView(UI.linea(this));
        raiz.addView(pie);
        setContentView(raiz);

        switch (modo) {
            case "tarjetas": empiezaTarjetas(); break;
            case "escribe": empiezaEscribe(); break;
            case "test": empiezaTest(); break;
            case "examen": empiezaExamen(); break;
            default: finish();
        }
    }

    /** Tamaño de letra: en el ordenador, un cuarto mayor. */
    /** Letra en pantallas anchas: más grande en las tarjetas y el examen; en los ejercicios, como un texto normal. */
    float g(float sp) { return !ancha ? sp : modo.equals("escribe") || modo.equals("test") ? Math.max(16, sp * 0.92f) : sp * 1.25f; }

    void progreso(float f, int color) {
        avance = Math.max(0, Math.min(1, f));
        barra.setBackgroundColor(color);
        barra.requestLayout();
    }

    TextView boton(String t, boolean principal, int color) {
        TextView b = UI.boton(this, t, principal);
        // Los botones principales siempre en el verde de la app (antes iban del color del tema y salían azules o grises).
        return b;
    }

    void ponPie(View... vs) {
        pie.removeAllViews();
        if (vs.length == 1) {
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ancha && modo.equals("examen") ? UI.dp(this, 420) : ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            lp.gravity = Gravity.CENTER_HORIZONTAL;
            pie.addView(vs[0], lp);
            return;
        }
        LinearLayout f = UI.fila(this);
        for (int i = 0; i < vs.length; i++) {
            f.addView(vs[i], UI.lpPeso(1));
            if (i > 0) UI.margen(vs[i], this, 8, 0, 0, 0);
        }
        pie.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    void arriba() { scroll.post(new Runnable() { @Override public void run() { scroll.scrollTo(0, 0); } }); }

    // ================================================================== tarjetas de teoría

    List<Temario.Carta> cartas;
    JSONObject srs;
    boolean vuelta;
    String nombreMazo;
    View tDeshacer;
    final TextView[] cuentas = new TextView[3];   // nuevas, aprendiendo y repasos: subrayada la del tipo de la tarjeta en pantalla
    int sesion;             // respuestas desde que se abrió el mazo
    String cartaVuelve;     // la que está en pantalla o se acaba de deshacer: hasta responderla sale ella, no la primera de la cola
    String cartaVista;      // la tarjeta en pantalla y desde cuándo (para el tiempo de cada repaso)
    long cartaDesde;

    void empiezaTarjetas() {
        int pad = getIntent().getIntExtra("pad", 0), hijo = getIntent().getIntExtra("hijo", -1);
        cartas = Temario.cartasMazo(this, pad, hijo);
        nombreMazo = getIntent().getStringExtra("titulo");
        srs = Temario.srs(col.aj);
        titulo.setText(nombreMazo);
        tarjeta();
    }

    /** Con la respuesta a la vista, vuelve a la pregunta; si no, quita la última respuesta y saca otra vez esa tarjeta. */
    void deshacer() {
        if (vuelta) vuelta = false;
        else {
            String cid = Temario.deshace(this, col, srs, cartas);
            if (cid == null) { android.widget.Toast.makeText(this, "No hay nada que deshacer", android.widget.Toast.LENGTH_SHORT).show(); return; }
            sesion = Math.max(0, sesion - 1);
            cartaVuelve = cid;
            cartaVista = null;
        }
        tarjeta();
        arriba();
    }

    void deshacerTodo() {
        int n = 0;
        for (String cid; (cid = Temario.deshace(this, col, srs, cartas)) != null; n++) cartaVuelve = cid;
        if (n == 0) return;
        sesion = 0;
        cartaVista = null;
        vuelta = false;
        tarjeta();
        arriba();
        android.widget.Toast.makeText(this, n == 1 ? "Deshecha 1 respuesta" : "Deshechas " + n + " respuestas", android.widget.Toast.LENGTH_SHORT).show();
    }

    /** ⋯ mientras se estudia, como en el vocabulario (sin foto, audio ni edición, que estas tarjetas no tienen). */
    void menu() {
        Hoja h = new Hoja(this, null);
        if (vuelta) h.opcion("Volver a la pregunta", null, new Runnable() { @Override public void run() { deshacer(); } });
        final int n = Temario.cuantas(col, cartas);
        h.opcion("Deshacer la última", n == 0 ? "—" : null, new Runnable() { @Override public void run() { vuelta = false; deshacer(); } });
        if (n > 1) h.opcion("Deshacer todo lo de hoy", n + " respuestas", new Runnable() { @Override public void run() {
            Hoja.confirma(TemarioActivity.this, "¿Deshacer las " + n + " respuestas de hoy?", "Esas tarjetas vuelven a estar como antes de responderlas.", "Deshacer", false, new Runnable() {
                @Override public void run() { deshacerTodo(); }
            });
        } });
        for (final Temario.Carta x : cartas) if (x.cid.equals(cartaVuelve))
            h.opcion("Ver el día entero", null, new Runnable() { @Override public void run() { abreDia(TemarioActivity.this, x.d, null); } });
        h.muestra();
    }

    /** Fin del mazo: la misma pantalla que `StudyActivity.fin`. */
    void fin(int pad, int hijo) {
        contenido.setOnClickListener(null);
        contenido.setClickable(false);
        contenido.setGravity(Gravity.CENTER);
        contenido.setClipChildren(false);
        contenido.setClipToPadding(false);
        boolean anima = sesion > 0;
        List<View> textos = new ArrayList<>();
        FrameLayout dibujo = (FrameLayout) StudyActivity.mazoCerrando(this, anima, textos);
        contenido.addView(dibujo);
        TextView t = UI.negrita(this, "Hecho por hoy", 26, UI.TINTA);
        int[] hoy = Temario.hechoHoy(this, pad, hijo);
        TextView s = UI.texto(this, cartas.isEmpty() ? "Este mazo aún no tiene tarjetas de los días que ya han pasado."
                : hoy[0] == 0 ? "Este mazo no tiene tarjetas pendientes ahora."
                : "Hoy has hecho " + hoy[0] + (hoy[0] == 1 ? " tarjeta" : " tarjetas") + " de este mazo."
                + (hoy[1] > hoy[0] ? "\nCon las repetidas, " + hoy[1] + " respuestas." : ""), 15, UI.GRIS);
        textos.add(t);
        textos.add(s);
        long prox = Long.MAX_VALUE, ahora = System.currentTimeMillis(), finDia = col.inicioDia() + 86400000L;
        int vuelven = 0;
        for (Temario.Carta x : cartas) {
            org.json.JSONArray v = srs.optJSONArray(x.cid);
            int tp = Temario.tipo(v);
            if (tp != 1 && tp != 3) continue;
            long d = v.optLong(1);
            if (d > ahora && d < finDia) { prox = Math.min(prox, d); vuelven++; }
        }
        if (vuelven > 0) {
            String cuando = Col.etiqueta((prox - ahora) / 1000);
            textos.add(UI.texto(this, vuelven == 1 ? "Una tarjeta en aprendizaje vuelve en " + cuando + "."
                    : vuelven + " tarjetas en aprendizaje vuelven hoy; la primera, en " + cuando + ".", 14, UI.GRIS));
        }
        int[] arriba = {26, 8, 6};
        for (int i = 0; i < textos.size(); i++) {
            TextView x = (TextView) textos.get(i);
            x.setGravity(Gravity.CENTER);
            contenido.addView(x);
            UI.margen(x, this, 0, arriba[i], 0, 0);
            if (anima) { x.setAlpha(0f); x.setTranslationY(UI.dp(this, 8)); }
        }
        pie.removeAllViews();
        final int[] sig = Temario.siguienteMazo(this, col.aj, srs, pad, hijo);
        if (sig != null) {
            StudyActivity.saltito(this, dibujo, (anima ? 1950 : 300) + 2000);
            final String nom = Temario.HIJOS[sig[0]][sig[1]];
            alPie("Siguiente: " + nom + " (" + sig[2] + ")", true, new Runnable() { @Override public void run() {
                startActivity(new android.content.Intent(TemarioActivity.this, TemarioActivity.class).putExtra("modo", "tarjetas")
                        .putExtra("pad", sig[0]).putExtra("hijo", sig[1]).putExtra("titulo", nom));
                overridePendingTransition(0, 0);
                finish();
            } });
        }
        alPie("Volver a los mazos", sig == null, new Runnable() { @Override public void run() { finish(); } });
        if (Temario.ultima(col, cartas) >= 0) alPie("Deshacer la última", false, new Runnable() { @Override public void run() { deshacer(); } });
    }

    void alPie(String texto, boolean principal, final Runnable al) {
        TextView b = UI.boton(this, texto, principal);
        b.setSingleLine(true);
        b.setEllipsize(android.text.TextUtils.TruncateAt.END);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { al.run(); } });
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        if (pie.getChildCount() > 0) lp.topMargin = UI.dp(this, 8);
        pie.addView(b, lp);
    }

    void tarjeta() {
        boolean hay = vuelta || Temario.ultima(col, cartas) >= 0;
        tDeshacer.setEnabled(hay);
        tDeshacer.setAlpha(hay ? 1f : 0.25f);
        contenido.removeAllViews();
        int pad = getIntent().getIntExtra("pad", 0), hijo = getIntent().getIntExtra("hijo", -1);
        int[] tp = Temario.topes(this, col.aj, srs, pad, hijo);
        List<Temario.Carta> q = Temario.cola(this, srs, Temario.disponibles(this, col.aj, srs, pad, hijo), tp, col.aj.entero("ordenCola", 1));
        int[] k = Temario.cuentas(this, col.aj, srs, pad, hijo);
        for (int i = 0; i < 3; i++) cuentas[i].setText(String.valueOf(k[i]));
        subraya(-1);
        Temario.Carta vuelve = null;
        for (Temario.Carta x : cartas) if (x.cid.equals(cartaVuelve)) vuelve = x;
        if (q.isEmpty() && vuelve == null) {
            fin(pad, hijo);
            return;
        }
        final Temario.Carta c = vuelve != null ? vuelve : q.get(0);
        cartaVuelve = c.cid;   // al enseñar la respuesta, la cola puede haber cambiado
        int tipo = Temario.tipo(srs.optJSONArray(c.cid));
        subraya(tipo == 0 ? 0 : tipo == 2 ? 2 : 1);
        contenido.setGravity(Gravity.TOP);
        if (!c.cid.equals(cartaVista)) { cartaVista = c.cid; cartaDesde = System.currentTimeMillis(); }
        final int color = Temario.legible(Temario.color(c.d));
        // Cara: el título del tema, grande y centrado, y la fecha del día en su color.
        LinearLayout cara = UI.columna(this);
        cara.setGravity(Gravity.CENTER_HORIZONTAL);
        TextView pr = UI.negrita(this, c.q, ancha ? 34 : 22, UI.TINTA);   // la letra de la palabra en el vocabulario
        pr.setGravity(Gravity.CENTER);
        cara.addView(pr);
        TextView fd = UI.texto(this, Temario.rango(c.d).toLowerCase(new Locale("es", "ES")), 13, color);
        fd.setGravity(Gravity.CENTER);
        cara.addView(fd);
        UI.margen(fd, this, 0, 8, 0, 0);
        contenido.addView(cara, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(cara, this, 0, 12, 0, 0);   // con los 14 de `contenido`, los 26 del vocabulario
        LinearLayout der = contenido;
        if (vuelta) {
            View l = UI.linea(this);
            contenido.addView(l);
            UI.margen(l, this, 0, ancha ? 32 : 20, 0, ancha ? 10 : 0);
            // La respuesta, directamente sobre el fondo de la tarjeta, sin caja de color: así se lee mejor.
            // Cada línea dice qué es por su primer signo: «~» lista o titulillo, «=» ejemplo y traducción,
            // «|» fila de tabla, «$» código; las demás son párrafos. Salen en el orden en que están escritas.
            if (c.x.length > 0) {
                java.util.List<String> textos = java.util.Arrays.asList(c.x);
                LinearLayout tx = UI.columna(this);
                boolean trasRotulo = false;
                for (int i = 0; i < textos.size(); i++) {
                    String x = textos.get(i);
                    char t = x.isEmpty() ? ' ' : x.charAt(0);
                    int j = i + 1;
                    View v;
                    int arriba;
                    boolean rotulo = t == '~' && !x.contains("|");
                    if (rotulo) {
                        v = UI.texto(this, "", g(14), UI.GRIS);
                        ((TextView) v).setText(Temario.negritas(x.substring(1).trim(), color));
                        arriba = 20;
                    } else if (t == '~') {
                        while (j < textos.size() && textos.get(j).startsWith("~") && textos.get(j).contains("|")) j++;
                        v = Temario.listaDoble(this, textos.subList(i, j), textos, g(18), color);
                        arriba = 10;
                    } else if (t == '|') {
                        org.json.JSONArray filas = new org.json.JSONArray();
                        for (j = i; j < textos.size() && textos.get(j).startsWith("|"); j++) {
                            org.json.JSONArray fi = new org.json.JSONArray();
                            for (String ce : textos.get(j).substring(1).split("\\|", -1)) fi.put(ce.trim().replace("**", "\u0001").replace("`", "\u0003"));
                            filas.put(fi);
                        }
                        Temario.acento = color;
                        try { v = Temario.tabla(this, filas); } finally { Temario.acento = 0; }
                        arriba = 14;
                    } else if (t == '$') {
                        StringBuilder cod = new StringBuilder();
                        for (j = i; j < textos.size() && textos.get(j).startsWith("$"); j++) {
                            String ln = textos.get(j).substring(1);
                            cod.append(j > i ? "\n" : "").append(ln.startsWith(" ") ? ln.substring(1) : ln);
                        }
                        Temario.acento = color;
                        try { v = Temario.codigo(this, cod.toString()); } finally { Temario.acento = 0; }
                        arriba = 12;
                    } else if (t == '=') {
                        v = Temario.ejemplo(this, x, g(17.5f), color);
                        arriba = 10;
                    } else {
                        TextView p = UI.texto(this, "", g(18), UI.TINTA);
                        p.setText(Temario.negritas(x, color));
                        p.setLineSpacing(UI.dp(this, 4), 1.1f);
                        v = p;
                        arriba = 16;
                    }
                    tx.addView(v, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                    if (i > 0) UI.margen(v, this, 0, trasRotulo ? 5 : arriba, 0, 0);
                    trasRotulo = rotulo;
                    i = j - 1;
                }
                der.addView(tx, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                UI.margen(tx, this, 0, 18, 0, 0);
            }
            Temario.pintaTarjeta(this, der, Temario.reverso(c), color, g(18));
            TextView dia = UI.texto(this, "Ver el día entero ›", 14, color);
            dia.setPadding(0, UI.dp(this, 14), 0, UI.dp(this, 4));
            UI.pulsable(dia);
            dia.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { abreDia(TemarioActivity.this, c.d, null); } });
            der.addView(dia);
        }
        LinearLayout fila = UI.fila(this);
        // Los mismos botones que al estudiar un mazo de vocabulario: intervalo arriba, nombre debajo, y los
        // intervalos de Ajustes (pasos de aprendizaje, al fallar, graduar, fácil), calculados con `Col.calcula`.
        String[] nom = {"Otra vez", "Difícil", "Bien", "Fácil"};
        int[] colores = {UI.ROJO, UI.GRIS, UI.VERDE, UI.AZUL};
        int[] fondos = {UI.ROJO_SUAVE, UI.PIEDRA, UI.VERDE_SUAVE, UI.AZUL_SUAVE};
        for (int i = 0; i < 4; i++) {
            final int bt = i;
            Col.Paso p = Temario.paso(col, srs, c, i);
            LinearLayout b = UI.columna(this);
            b.setGravity(Gravity.CENTER);
            b.setBackground(UI.redondo(fondos[i], 13, this));
            b.setPadding(0, UI.dp(this, 10), 0, UI.dp(this, 10));
            TextView iv = UI.texto(this, Col.etiqueta(p.segundos), 12.5f, colores[i]);
            iv.setGravity(Gravity.CENTER);
            b.addView(iv);
            TextView n = UI.negrita(this, nom[i], 14.5f, colores[i] == UI.GRIS ? UI.TINTA : colores[i]);
            n.setGravity(Gravity.CENTER);
            b.addView(n);
            UI.pulsable(b);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                Temario.responde(TemarioActivity.this, col, srs, c, bt, System.currentTimeMillis() - cartaDesde);
                sesion++;
                vuelta = false;
                cartaVuelve = null;
                tarjeta();
                arriba();
            } });
            LinearLayout.LayoutParams lp = UI.lpPeso(1);
            if (i > 0) lp.leftMargin = UI.dp(this, 8);
            fila.addView(b, lp);
        }
        View.OnClickListener gira = new View.OnClickListener() { @Override public void onClick(View v) { vuelta = !vuelta; tarjeta(); if (!vuelta) arriba(); } };
        contenido.setOnClickListener(gira);
        // La barra mide lo mismo en las dos caras (como `StudyActivity.altoAbajo`), para que nada salte al girar.
        TextView m = UI.boton(this, "Mostrar respuesta", true);
        m.setOnClickListener(gira);
        int alto = Math.max(altoNatural(m), altoNatural(fila));
        pie.removeAllViews();
        pie.addView(vuelta ? fila : m, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, alto));
    }

    int altoNatural(View v) {
        int w = getResources().getDisplayMetrics().widthPixels - UI.dp(this, 32);
        if (ancha) w = Math.min(w, UI.dp(this, 640 - 32));
        v.measure(View.MeasureSpec.makeMeasureSpec(w, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(0, View.MeasureSpec.UNSPECIFIED));
        return v.getMeasuredHeight();
    }

    /** Subraya el contador de la tarjeta en pantalla (0 nueva, 1 aprendiendo, 2 repaso; -1 ninguno). */
    void subraya(int cual) {
        for (int i = 0; i < 3; i++) {
            int f = cuentas[i].getPaintFlags();
            cuentas[i].setPaintFlags(i == cual ? f | android.graphics.Paint.UNDERLINE_TEXT_FLAG : f & ~android.graphics.Paint.UNDERLINE_TEXT_FLAG);
        }
    }

    // ================================================================== ejercicios escribiendo

    List<Temario.Frase> frases;
    int pos, bien;
    List<Temario.Frase> fallosTanda = new ArrayList<>();
    String escrito;          // null: aún sin mostrar
    boolean repite;
    String claveNota;
    int colorEj;
    EditText campo;

    void empiezaEscribe() {
        int max = getIntent().getIntExtra("max", 100);
        String dia = getIntent().getStringExtra("dia");
        List<Temario.Frase> todas = new ArrayList<>();
        if (dia != null) {
            Temario.Dia d = null;
            for (Temario.Dia x : Temario.dias(this, "de")) if (x.id.equals(dia)) d = x;
            if (d == null) { finish(); return; }
            todas.addAll(Temario.frases(this, d));
            Collections.shuffle(todas);
            claveNota = "gramNota_" + Temario.idEj(d, -1);
            colorEj = Temario.color(d);
            titulo.setText(Temario.corta(d) + " · " + d.t);
        } else {
            Set<String> solo = getIntent().getBooleanExtra("repasando", false) ? Temario.repasando(this, col.aj, "de") : null;
            for (Temario.Dia d : Temario.dias(this, "de")) if (!Temario.futuro(d) && (solo == null || solo.contains(d.id))) todas.addAll(Temario.frases(this, d));
            Collections.shuffle(todas);
            // Primero las que fallaste la última vez.
            final Set<String> f = Temario.fallos(col.aj);
            Collections.sort(todas, new java.util.Comparator<Temario.Frase>() {
                @Override public int compare(Temario.Frase a, Temario.Frase b) { return (f.contains(b.clave) ? 1 : 0) - (f.contains(a.clave) ? 1 : 0); }
            });
            colorEj = UI.VERDE;
            titulo.setText(solo == null ? "Alemán · mezcla" : "Alemán · lo que estás repasando");
        }
        frases = new ArrayList<>(todas.subList(0, Math.min(max, todas.size())));
        if (frases.isEmpty()) { finish(); return; }
        frase();
    }

    void frase() {
        contenido.removeAllViews();
        contenido.setOnClickListener(null);
        if (pos >= frases.size()) { resultado(); return; }
        final Temario.Frase q = frases.get(pos);
        final boolean hecho = escrito != null;
        final boolean ok = hecho && Temario.norma(escrito).equals(Temario.norma(q.sol));
        derecha.setText((pos + 1) + " / " + frases.size());
        progreso((pos + (hecho ? 1 : 0)) / (float) frases.size(), UI.VERDE);
        TextView n = UI.texto(this, (repite ? "Repaso de fallos · " : "") + (q.d != null && getIntent().getStringExtra("dia") == null ? Temario.corta(q.d) + " · " : "") + q.n, 13, UI.GRIS);
        n.setGravity(Gravity.CENTER);
        contenido.addView(n, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(n, this, 0, 14, 0, 0);
        int i = q.f.indexOf("___");
        if (i < 0) { eligeFrase(q, hecho, ok); return; }
        // La frase con el hueco en su sitio: se escribe dentro de la frase.
        Flujo fl = new Flujo(this);
        String antes = i >= 0 ? q.f.substring(0, i) : q.f, despues = i >= 0 ? q.f.substring(i + 3) : "";
        palabras(fl, antes);
        View hueco;
        if (hecho) {
            LinearLayout h = UI.fila(this);
            h.setGravity(Gravity.BOTTOM);
            TextView t = UI.texto(this, "", g(22), ok ? UI.VERDE : UI.ROJO);
            SpannableStringBuilder s = new SpannableStringBuilder(escrito.isEmpty() ? "     " : escrito);
            if (!ok && !escrito.isEmpty()) s.setSpan(new StrikethroughSpan(), 0, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
            t.setText(s);
            t.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            t.setBackground(subrayado(ok ? UI.VERDE : UI.ROJO));
            t.setPadding(UI.dp(this, 4), 0, UI.dp(this, 4), UI.dp(this, 2));
            h.addView(t);
            if (!ok) {
                TextView sol = UI.texto(this, q.sol, g(22), UI.VERDE);
                sol.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
                h.addView(sol);
                UI.margen(sol, this, 8, 0, 0, 0);
            }
            hueco = h;
        } else {
            campo = new EditText(this);
            campo.setTextSize(g(22) * UI.ESCALA);
            campo.setTextColor(UI.VERDE);
            campo.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            campo.setGravity(Gravity.CENTER);
            campo.setSingleLine(true);
            campo.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
            campo.setImeOptions(EditorInfo.IME_ACTION_DONE);
            campo.setBackground(subrayado(UI.VERDE));
            campo.setPadding(UI.dp(this, 4), 0, UI.dp(this, 4), UI.dp(this, 2));
            campo.setMinWidth(UI.dp(this, 90));
            campo.setMinimumWidth(UI.dp(this, 90));
            int ancho = Math.max(5, q.sol.length() + 2);
            campo.setEms(Math.min(ancho, 16));
            campo.setOnEditorActionListener(new TextView.OnEditorActionListener() {
                @Override public boolean onEditorAction(TextView v, int act, KeyEvent e) { muestra(); return true; }
            });
            hueco = campo;
        }
        if (i >= 0) fl.addView(hueco);
        palabras(fl, despues);
        contenido.addView(fl, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(fl, this, 0, 22, 0, 0);
        if (i < 0) {   // frase sin hueco: se escribe debajo
            contenido.addView(hueco, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(hueco, this, 0, 16, 0, 0);
        }
        LinearLayout der = contenido;
        if (hecho) {
            LinearLayout v = UI.columna(this);
            v.setBackground(UI.redondo(ok ? UI.VERDE_SUAVE : UI.ROJO_SUAVE, 12, this));
            v.setPadding(UI.dp(this, 16), UI.dp(this, 12), UI.dp(this, 16), UI.dp(this, 14));
            TextView r = UI.texto(this, ok ? "Bien" : "Mal · era «" + q.sol + "»", 15.5f, ok ? UI.VERDE : UI.ROJO);
            r.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            v.addView(r);
            TextView x = UI.texto(this, q.x, g(15.5f), UI.TINTA);
            v.addView(x);
            UI.margen(x, this, 0, 4, 0, 0);
            der.addView(v, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(v, this, 0, 22, 0, 0);
            TextView sig = boton(pos + 1 < frases.size() ? "Siguiente" : "Ver resultado", true, UI.VERDE);
            sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) { pos++; escrito = null; frase(); arriba(); } });
            ponPie(sig);
        } else {
            TextView m = boton("Mostrar", false, 0);
            m.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { muestra(); } });
            ponPie(m);
            campo.requestFocus();
            campo.postDelayed(new Runnable() { @Override public void run() {
                InputMethodManager im = (InputMethodManager) getSystemService(Context.INPUT_METHOD_SERVICE);
                if (im != null && campo != null) im.showSoftInput(campo, InputMethodManager.SHOW_IMPLICIT);
            } }, 120);
        }
    }

    /**
     * Frases sin hueco («Elige la frase correcta», traducir una frase entera, unir dos frases): escribir la frase
     * entera tal cual es casi imposible, así que se elige entre sus opciones y se corrige igual.
     */
    void eligeFrase(final Temario.Frase q, boolean hecho, boolean ok) {
        TextView f = UI.texto(this, q.f, g(20), UI.TINTA);
        f.setGravity(Gravity.CENTER);
        contenido.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(f, this, 0, 18, 0, 10);
        LinearLayout der = contenido;
        java.util.List<String> ops = new ArrayList<>(java.util.Arrays.asList(q.o));
        Collections.shuffle(ops, new java.util.Random(q.clave.hashCode()));
        int g = UI.dp(this, 2);
        for (final String o : ops) {
            TextView t = UI.texto(this, o, g(16.5f), UI.TINTA);
            t.setPadding(UI.dp(this, 16), UI.dp(this, 13), UI.dp(this, 16), UI.dp(this, 13));
            boolean es = o.equals(q.sol), elegida = hecho && o.equals(escrito);
            if (hecho && es) { t.setBackground(borde(UI.VERDE_SUAVE, UI.VERDE, g)); t.setTextColor(UI.VERDE); }
            else if (elegida) { t.setBackground(borde(UI.ROJO_SUAVE, UI.ROJO, g)); t.setTextColor(UI.ROJO); }
            else { t.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this)); if (hecho) t.setTextColor(UI.GRIS); }
            if (!hecho) {
                UI.pulsable(t);
                t.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    escrito = o;
                    boolean bienF = o.equals(q.sol);
                    if (bienF) bien++; else fallosTanda.add(q);
                    Temario.fallo(col.aj, q.clave, !bienF);
                    frase();
                } });
            }
            der.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(t, this, 0, 8, 0, 0);
        }
        if (!hecho) {
            TextView ay = UI.texto(this, "Toca la respuesta", 14, UI.GRIS);
            ay.setGravity(Gravity.CENTER);
            pie.removeAllViews();
            pie.addView(ay, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            return;
        }
        ok = escrito.equals(q.sol);
        LinearLayout v = UI.columna(this);
        v.setBackground(UI.redondo(ok ? UI.VERDE_SUAVE : UI.ROJO_SUAVE, 12, this));
        v.setPadding(UI.dp(this, 16), UI.dp(this, 12), UI.dp(this, 16), UI.dp(this, 14));
        TextView r = UI.texto(this, ok ? "Bien" : "Mal · era «" + q.sol + "»", 15.5f, ok ? UI.VERDE : UI.ROJO);
        r.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
        v.addView(r);
        TextView x = UI.texto(this, q.x, g(15.5f), UI.TINTA);
        v.addView(x);
        UI.margen(x, this, 0, 4, 0, 0);
        der.addView(v, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(v, this, 0, 18, 0, 0);
        TextView sig = boton(pos + 1 < frases.size() ? "Siguiente" : "Ver resultado", true, UI.VERDE);
        sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View w) { pos++; escrito = null; frase(); arriba(); } });
        ponPie(sig);
    }

    void muestra() {
        if (campo == null || escrito != null) return;
        Temario.Frase q = frases.get(pos);
        escrito = campo.getText().toString().trim();
        boolean ok = Temario.norma(escrito).equals(Temario.norma(q.sol));
        if (ok) bien++; else fallosTanda.add(q);
        Temario.fallo(col.aj, q.clave, !ok);
        campo = null;
        frase();
    }

    /** Raya debajo del hueco. */
    android.graphics.drawable.Drawable subrayado(final int color) {
        final int g = UI.dp(this, 2);
        return new android.graphics.drawable.Drawable() {
            final android.graphics.Paint p = new android.graphics.Paint();
            @Override public void draw(android.graphics.Canvas cv) {
                p.setColor(color);
                android.graphics.Rect b = getBounds();
                cv.drawRect(b.left, b.bottom - g, b.right, b.bottom, p);
            }
            @Override public void setAlpha(int a) { }
            @Override public void setColorFilter(android.graphics.ColorFilter cf) { }
            @Override public int getOpacity() { return android.graphics.PixelFormat.TRANSLUCENT; }
        };
    }

    void palabras(Flujo fl, String x) {
        for (String w : x.split("(?<=\\s)")) {
            if (w.isEmpty()) continue;
            boolean salto = w.endsWith("\n");
            String p = salto ? w.substring(0, w.length() - 1) : w;
            if (!p.isEmpty()) fl.addView(UI.texto(this, p, g(22), UI.TINTA));
            if (salto) fl.addView(new Flujo.Salto(this));
        }
    }

    void resultado() {
        int tot = frases.size(), pct = Math.round(100f * bien / tot);
        String sub = "Repaso de los fallos (no cambia tu nota)";
        if (!repite && claveNota != null) {
            int antes = col.aj.entero(claveNota, -1);
            if (pct > antes) col.aj.pon(claveNota, pct);
            sub = antes < 0 ? "Primera vez: " + pct + " %" : pct > antes ? pct + " %: mejoras tu nota (antes " + antes + " %)" : pct + " % · tu mejor nota: " + antes + " %";
        } else if (!repite) sub = pct + " %";
        titulo.setText("Resultado");
        derecha.setText("");
        progreso(1, UI.VERDE);
        TextView t = UI.texto(this, bien + " de " + tot + " bien", 22, pct >= 60 ? UI.VERDE : UI.ROJO);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(t);
        UI.margen(t, this, 0, 12, 0, 0);
        contenido.addView(UI.texto(this, sub, 14, UI.GRIS));
        if (!fallosTanda.isEmpty()) {
            contenido.addView(rotulo("Fallos", UI.ROJO));
            LinearLayout lf = Plataforma.rejilla(this, 380);
            contenido.addView(lf, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            for (Temario.Frase q : fallosTanda) {
                LinearLayout f = UI.columna(this);
                f.setPadding(0, UI.dp(this, 8), 0, UI.dp(this, 8));
                TextView fr = UI.texto(this, "", 15, UI.TINTA);
                SpannableStringBuilder s = new SpannableStringBuilder();
                int i = q.f.indexOf("___");
                if (i >= 0) {
                    s.append(q.f.substring(0, i));
                    int a = s.length();
                    s.append(q.sol);
                    s.setSpan(new android.text.style.ForegroundColorSpan(UI.VERDE), a, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    s.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), a, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                    s.append(q.f.substring(i + 3));
                } else s.append(q.f).append(" → ").append(q.sol);
                fr.setText(s);
                f.addView(fr);
                f.addView(UI.texto(this, q.x, 12.5f, UI.GRIS));
                lf.addView(f);
                if (!ancha) lf.addView(UI.linea(this));
            }
        }
        TextView vol = boton("Volver", false, 0);
        vol.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        if (fallosTanda.isEmpty()) { ponPie(vol); return; }
        TextView rep = boton("Repetir los " + fallosTanda.size() + " fallos", true, UI.VERDE);
        rep.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            frases = new ArrayList<>(fallosTanda);
            fallosTanda = new ArrayList<>();
            pos = 0; bien = 0; escrito = null; repite = true;
            frase();
            arriba();
        } });
        ponPie(vol, rep);
    }

    TextView rotulo(String t, int color) {
        TextView tv = UI.texto(this, t.toUpperCase(new Locale("es", "ES")), 11.5f, color);
        tv.setLetterSpacing(0.08f);
        tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        UI.margen(tv, this, 0, 24, 0, 4);
        return tv;
    }

    /** Fila que reparte palabras y el hueco como un párrafo: salta de línea cuando no cabe. */
    static class Flujo extends ViewGroup {
        static class Salto extends View { Salto(Context c) { super(c); } }
        Flujo(Context c) { super(c); }

        @Override protected void onMeasure(int wm, int hm) {
            int ancho = MeasureSpec.getSize(wm), x = 0, y = 0, alto = 0;
            for (int i = 0; i < getChildCount(); i++) {
                View v = getChildAt(i);
                if (v instanceof Salto) { x = 0; y += alto; alto = 0; v.measure(0, 0); continue; }
                v.measure(MeasureSpec.makeMeasureSpec(ancho, MeasureSpec.AT_MOST), MeasureSpec.makeMeasureSpec(0, MeasureSpec.UNSPECIFIED));
                if (x > 0 && x + v.getMeasuredWidth() > ancho) { x = 0; y += alto; alto = 0; }
                x += v.getMeasuredWidth();
                alto = Math.max(alto, v.getMeasuredHeight());
            }
            setMeasuredDimension(ancho, y + alto);
        }

        @Override protected void onLayout(boolean cambio, int l, int t, int r, int b) {
            int ancho = r - l, x = 0, y = 0, alto = 0, ini = 0;
            // Por líneas, alineando todo abajo (que el hueco y las palabras compartan línea base aproximada).
            List<View> linea = new ArrayList<>();
            for (int i = 0; i <= getChildCount(); i++) {
                View v = i < getChildCount() ? getChildAt(i) : null;
                boolean salto = v == null || v instanceof Salto || (x > 0 && x + v.getMeasuredWidth() > ancho);
                if (salto && !linea.isEmpty()) {
                    int xx = 0;
                    for (View w : linea) {
                        int top = y + alto - w.getMeasuredHeight();
                        w.layout(xx, top, xx + w.getMeasuredWidth(), top + w.getMeasuredHeight());
                        xx += w.getMeasuredWidth();
                    }
                    y += alto; alto = 0; x = 0;
                    linea.clear();
                }
                if (v == null || v instanceof Salto) continue;
                linea.add(v);
                x += v.getMeasuredWidth();
                alto = Math.max(alto, v.getMeasuredHeight());
            }
        }
    }

    // ================================================================== preguntas tipo examen

    List<Temario.Pregunta> qs;
    int[] resp;
    boolean[] rev;
    int pq;
    boolean prueba, practica, entregado;
    int examenN;
    long fin;
    String titEx;
    final Handler reloj = new Handler();
    final Runnable tic = new Runnable() { @Override public void run() {
        if (entregado || practica) return;
        long r = Math.max(0, fin - System.currentTimeMillis());
        derecha.setText((ancha ? "Tiempo restante  " : "") + r / 60000 + ":" + String.format(Locale.ROOT, "%02d", (r % 60000) / 1000));
        if (r == 0) { corrige(); return; }
        reloj.postDelayed(this, 1000);
    } };

    void empiezaTest() {
        int sec = getIntent().getIntExtra("sec", -1), max = getIntent().getIntExtra("max", 100);
        Set<String> solo = getIntent().getBooleanExtra("repasando", false) ? Temario.repasando(this, col.aj, "db") : null;
        List<Temario.Pregunta> l = Temario.preguntasTema(this, sec, solo);
        Collections.shuffle(l);
        qs = new ArrayList<>(l.subList(0, Math.min(max, l.size())));
        if (qs.isEmpty()) { finish(); return; }
        practica = true;
        prueba = true;
        titEx = sec < 0 ? (solo == null ? "Databricks · mezcla" : "Databricks · lo que estás repasando") : "Tema " + (sec + 1) + " · " + Temario.SECCIONES[sec];
        resp = new int[qs.size()];
        java.util.Arrays.fill(resp, -1);
        rev = new boolean[qs.size()];
        pregunta();
    }

    void empiezaExamen() {
        examenN = getIntent().getIntExtra("n", 0);
        qs = Temario.preguntas(this, examenN);
        if (qs.isEmpty()) { finish(); return; }
        prueba = col.aj.si("dbPrueba", false);
        titEx = "Examen " + (examenN + 1);
        resp = new int[qs.size()];
        java.util.Arrays.fill(resp, -1);
        rev = new boolean[qs.size()];
        fin = System.currentTimeMillis() + 90 * 60000L;
        recupera();
        reloj.post(tic);
        pregunta();
    }

    /** Lo contestado en el examen, por si el sistema cierra la pantalla y la vuelve a crear (falta de memoria, cambio de tema). */
    String antes;

    @Override protected void onSaveInstanceState(Bundle b) {
        super.onSaveInstanceState(b);
        if (!"examen".equals(modo) || entregado || resp == null) return;
        StringBuilder s = new StringBuilder().append(fin).append('|').append(pq).append('|');
        for (int i = 0; i < resp.length; i++) s.append(i > 0 ? "," : "").append(rev[i] ? "*" : "").append(resp[i]);
        b.putString("examen", s.toString());
    }

    void recupera() {
        if (antes == null) return;
        String[] x = antes.split("\\|"), r = x[2].split(",");
        antes = null;
        if (r.length != resp.length) return;
        fin = Long.parseLong(x[0]);
        pq = Integer.parseInt(x[1]);
        for (int i = 0; i < r.length; i++) { rev[i] = r[i].startsWith("*"); resp[i] = Integer.parseInt(rev[i] ? r[i].substring(1) : r[i]); }
    }

    /** Si ha empezado otro día con el mazo de teoría abierto, o en la pantalla del final ya vuelve alguna, se mira otra vez qué toca. */
    long dia;
    @Override protected void onResume() {
        super.onResume();
        if (!"tarjetas".equals(modo) || srs == null || isFinishing()) return;
        boolean otro = dia != 0 && dia != col.inicioDia();
        dia = col.inicioDia();
        int pad = getIntent().getIntExtra("pad", 0), hijo = getIntent().getIntExtra("hijo", -1);
        if (otro) {
            cartas = Temario.cartasMazo(this, pad, hijo);   // y las del día que empieza
            sesion = 0; vuelta = false; cartaVuelve = null;
            tarjeta();
        } else if (cartaVuelve == null && !Temario.cola(this, srs, Temario.disponibles(this, col.aj, srs, pad, hijo), Temario.topes(this, col.aj, srs, pad, hijo), col.aj.entero("ordenCola", 1)).isEmpty()) tarjeta();
    }

    @Override protected void onDestroy() {
        reloj.removeCallbacks(tic);
        super.onDestroy();
    }

    @Override public void onBackPressed() {
        if ("examen".equals(modo) && !entregado) {
            Hoja.confirma(this, "¿Salir del examen?", "Se pierde lo que llevas contestado.", "Salir", true, new Runnable() {
                @Override public void run() { finish(); }
            });
            return;
        }
        super.onBackPressed();
    }

    /**
     * Examen en el ordenador. Funciona como el de Kryterion, la plataforma con la que examina Databricks (según las guías para candidatos
     * de otras certificaciones que la usan): una pregunta por pantalla con «x de 45», el reloj arriba, la casilla de marcar para revisar y
     * «Revisar todas», con la respuesta elegida en cada una y un asterisco en las marcadas. La tira de números de abajo es de Memo.
     */
    boolean lista;
    LinearLayout cabPrueba;

    /** Las preguntas 1…45 en una tira (en dos si la ventana es estrecha): la actual rellena, las contestadas en azul y las marcadas con asterisco. */
    View tiraPreguntas() {
        LinearLayout t = UI.columna(this);
        android.util.DisplayMetrics dm = getResources().getDisplayMetrics();
        int n = qs.size(), porFila = dm.widthPixels / dm.density >= 1080 ? n : (n + 1) / 2;
        LinearLayout f = null;
        for (int k = 0; k < (n + porFila - 1) / porFila * porFila; k++) {
            if (k % porFila == 0) {
                f = UI.fila(this);
                LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 30));
                if (k > 0) lp.topMargin = UI.dp(this, 3);
                t.addView(f, lp);
            }
            LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1);
            if (k % porFila > 0) lc.leftMargin = UI.dp(this, 3);
            if (k >= n) { f.addView(new View(this), lc); continue; }   // para que las casillas de la última fila midan lo mismo
            final int i = k;
            boolean aqui = k == pq && !lista, hecha = resp[k] >= 0;
            int color = !hecha ? UI.GRIS : !prueba ? UI.AZUL : resp[k] == qs.get(k).c ? UI.VERDE : UI.ROJO;
            TextView c = UI.texto(this, (k + 1) + (rev[k] ? "*" : ""), 12, aqui ? UI.BLANCO : rev[k] ? UI.NARANJA : color);
            c.setTypeface(Typeface.create("sans-serif-medium", aqui || rev[k] ? Typeface.BOLD : Typeface.NORMAL));
            c.setGravity(Gravity.CENTER);
            c.setSingleLine(true);
            c.setIncludeFontPadding(false);
            c.setPadding(0, 0, 0, 0);
            if (aqui) c.setBackground(UI.redondo(UI.TINTA, 3, this));
            else if (hecha) c.setBackground(UI.redondo(Temario.mezcla(UI.BLANCO, color, UI.oscuro ? 0.26f : 0.16f), 3, this));
            else c.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 3, this));
            c.setContentDescription("Pregunta " + (k + 1) + (hecha ? ", contestada" : ", sin contestar") + (rev[k] ? ", marcada" : ""));
            UI.pulsable(c);
            c.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { lista = false; pq = i; preguntaAncha(); arriba(); } });
            f.addView(c, lc);
        }
        return t;
    }

    /** El pie del examen: la tira de preguntas y, debajo, los botones; los de pasar de pregunta, uno a cada lado. */
    void pieExamen(TextView izq, TextView centro, TextView der) {
        pie.removeAllViews();
        View t = tiraPreguntas();
        pie.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        LinearLayout f = UI.fila(this);
        TextView[] bs = {izq, centro, der};
        for (int i = 0; i < bs.length; i++) {
            if (i > 0) f.addView(new View(this), new LinearLayout.LayoutParams(0, 1, 1));
            if (bs[i] == null) { f.addView(new View(this), new LinearLayout.LayoutParams(UI.dp(this, 210), 1)); continue; }
            bs[i].setTextSize(15 * UI.ESCALA);
            bs[i].setPadding(UI.dp(this, 8), UI.dp(this, 11), UI.dp(this, 8), UI.dp(this, 11));
            f.addView(bs[i], new LinearLayout.LayoutParams(UI.dp(this, 210), ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        pie.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(f, this, 0, 12, 0, 0);
    }

    /** «Marcar para revisar después», con su casilla. */
    View casillaRevisar() {
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 8), UI.dp(this, 6), UI.dp(this, 8), UI.dp(this, 6));
        TextView c = UI.texto(this, rev[pq] ? "\u2713" : "", 13, UI.BLANCO);
        c.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
        c.setGravity(Gravity.CENTER);
        c.setIncludeFontPadding(false);
        c.setPadding(0, 0, 0, 0);
        android.graphics.drawable.GradientDrawable g = UI.redondo(rev[pq] ? UI.NARANJA : UI.BLANCO, 3, this);
        g.setStroke(UI.dp(this, 1.5f), rev[pq] ? UI.NARANJA : UI.GRIS);
        c.setBackground(g);
        f.addView(c, new LinearLayout.LayoutParams(UI.dp(this, 19), UI.dp(this, 19)));
        TextView t = UI.texto(this, "Marcar para revisar después", 15, UI.TINTA);
        f.addView(t);
        UI.margen(t, this, 10, 0, 0, 0);
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { rev[pq] = !rev[pq]; preguntaAncha(); } });
        return f;
    }

    void preguntaAncha() {
        contenido.removeAllViews();
        final LinearLayout c = Plataforma.tope(this, 1100);
        contenido.addView(c, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        int hechas = 0;
        for (int x : resp) if (x >= 0) hechas++;
        progreso(hechas / (float) qs.size(), UI.AZUL);
        titulo.setText(titEx + " · " + hechas + " de " + qs.size() + " contestadas");
        TextView ant = boton("Anterior", false, 0), sig = boton("Siguiente", true, 0), ver = boton("Revisar todas", false, 0), fin = boton("Entregar el examen", true, 0);
        ant.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (pq > 0) { pq--; preguntaAncha(); arriba(); } } });
        sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (pq + 1 < qs.size()) pq++; else lista = true; preguntaAncha(); arriba(); } });
        ver.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { lista = true; preguntaAncha(); arriba(); } });
        fin.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { entregar(); } });
        if (lista) {
            TextView t = UI.negrita(this, "Revisar antes de entregar", 20, UI.TINTA);
            c.addView(t);
            TextView s = UI.texto(this, "Pulsa una pregunta para volver a ella. Las que llevan * las has marcado para revisar.", 15, UI.GRIS);
            c.addView(s);
            UI.margen(s, this, 0, 4, 0, 14);
            LinearLayout l = Plataforma.seguido(this, 300);
            c.addView(l, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            for (int k = 0; k < qs.size(); k++) {
                final int i = k;
                LinearLayout f = UI.fila(this);
                f.setPadding(0, UI.dp(this, 9), 0, UI.dp(this, 9));
                f.addView(UI.texto(this, "Pregunta " + (k + 1), 15.5f, UI.TINTA));
                if (rev[k]) { TextView r = UI.negrita(this, "*", 17, UI.NARANJA); f.addView(r); UI.margen(r, this, 5, 0, 0, 0); }
                f.addView(new View(this), new LinearLayout.LayoutParams(0, 1, 1));
                f.addView(UI.texto(this, resp[k] < 0 ? "Sin contestar" : "Respuesta " + (char) ('A' + resp[k]), 14, resp[k] < 0 ? UI.ROJO : UI.GRIS));
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { lista = false; pq = i; preguntaAncha(); arriba(); } });
                l.addView(f);
                l.addView(UI.linea(this));
            }
            ant.setText("Volver a la " + (pq + 1));
            ant.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { lista = false; preguntaAncha(); arriba(); } });
            pieExamen(ant, null, fin);
            return;
        }
        final Temario.Pregunta q = qs.get(pq);
        final int r = resp[pq];
        final boolean dice = prueba && r >= 0;
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.addView(UI.negrita(this, "Pregunta " + (pq + 1) + " de " + qs.size(), 17, UI.TINTA));
        cab.addView(new View(this), new LinearLayout.LayoutParams(0, 1, 1));
        cab.addView(casillaRevisar());
        c.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView en = UI.texto(this, q.f, 18, UI.TINTA);
        en.setLineSpacing(UI.dp(this, 4), 1.1f);
        c.addView(en);
        UI.margen(en, this, 0, 18, 0, 12);
        for (int k = 0; k < q.o.length; k++) {
            final int op = k;
            boolean buena = dice && k == q.c, mala = dice && k == r && !buena;
            int color = buena ? UI.VERDE : mala ? UI.ROJO : k == r ? UI.AZUL : UI.GRIS;
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.TOP);
            f.setPadding(UI.dp(this, 8), UI.dp(this, 11), UI.dp(this, 8), UI.dp(this, 11));
            LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(UI.dp(this, 20), UI.dp(this, 20));
            lc.topMargin = UI.dp(this, 3);
            f.addView(UI.circulo(this, color, k == r), lc);
            TextView o = UI.texto(this, (char) ('A' + k) + ".   " + q.o[k], 17, buena || mala ? color : UI.TINTA);
            f.addView(o, UI.lpPeso(1));
            UI.margen(o, this, 12, 0, 0, 0);
            if (!dice) {
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { resp[pq] = op; preguntaAncha(); } });
            }
            c.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        if (dice) {
            TextView v = UI.negrita(this, r == q.c ? "Correcta" : "Incorrecta · era la " + (char) ('A' + q.c), 16, r == q.c ? UI.VERDE : UI.ROJO), x = UI.texto(this, q.x, 16, UI.TINTA);
            c.addView(v);
            UI.margen(v, this, 0, 18, 0, 4);
            c.addView(x);
            View d = seVio(q);
            c.addView(d);
            UI.margen(d, this, 0, 8, 0, 0);
        }
        pieExamen(pq == 0 ? null : ant, ver, sig);
    }

    void entregar() {
        int sin = 0;
        for (int x : resp) if (x < 0) sin++;
        if (sin == 0) { corrige(); return; }
        Hoja.confirma(this, "¿Entregar?", sin + (sin == 1 ? " pregunta sin contestar." : " preguntas sin contestar."), "Entregar", false,
                new Runnable() { @Override public void run() { corrige(); } });
    }

    void pregunta() {
        if (ancha && !practica) { preguntaAncha(); return; }
        contenido.removeAllViews();
        final Temario.Pregunta q = qs.get(pq);
        final int r = resp[pq];
        final boolean ver = prueba && r >= 0;
        titulo.setText(titEx + " · " + (pq + 1) + " de " + qs.size());
        int contestadas = 0;
        for (int x : resp) if (x >= 0) contestadas++;
        progreso(contestadas / (float) qs.size(), UI.AZUL);
        if (!practica) {
            // Modo prueba: al marcar dice si está bien y dónde se vio.
            LinearLayout mp = UI.fila(this);
            mp.setGravity(Gravity.CENTER_VERTICAL);
            TextView t = UI.texto(this, "Modo prueba: te dice al momento si has acertado", 13.5f, UI.GRIS);
            mp.addView(t, UI.lpPeso(1));
            android.widget.Switch sw = new android.widget.Switch(this);
            sw.setChecked(prueba);
            sw.setOnCheckedChangeListener(new android.widget.CompoundButton.OnCheckedChangeListener() {
                @Override public void onCheckedChanged(android.widget.CompoundButton b, boolean on) { prueba = on; col.aj.pon("dbPrueba", on); pregunta(); }
            });
            mp.addView(sw);
            contenido.addView(mp, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        TextView f = UI.texto(this, q.f, g(17), UI.TINTA);
        contenido.addView(f);
        UI.margen(f, this, 0, 14, 0, 10);
        for (int k = 0; k < q.o.length; k++) {
            final int op = k;
            String et = (ver && k == q.c ? "✓ " : ver && k == r ? "✗ " : "") + (char) ('A' + k) + ") " + q.o[k];
            TextView o = UI.texto(this, et, g(16), UI.TINTA);
            o.setPadding(UI.dp(this, 16), UI.dp(this, 13), UI.dp(this, 16), UI.dp(this, 13));
            int g = UI.dp(this, 2);
            if (ver && k == q.c) { o.setBackground(borde(UI.VERDE_SUAVE, UI.VERDE, g)); o.setTextColor(UI.VERDE); }
            else if (ver && k == r) { o.setBackground(borde(UI.ROJO_SUAVE, UI.ROJO, g)); o.setTextColor(UI.ROJO); }
            else if (ver) { o.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this)); o.setTextColor(UI.GRIS); }
            else if (r == k) o.setBackground(borde(UI.AZUL_SUAVE, UI.AZUL, g));
            else o.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this));
            if (!ver) {
                UI.pulsable(o);
                o.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { resp[pq] = op; pregunta(); } });
            }
            contenido.addView(o, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(o, this, 0, 8, 0, 0);
        }
        LinearLayout der = contenido;
        if (ver) {
            LinearLayout v = UI.columna(this);
            boolean ok = r == q.c;
            v.setBackground(UI.redondo(ok ? UI.VERDE_SUAVE : UI.ROJO_SUAVE, 12, this));
            v.setPadding(UI.dp(this, 16), UI.dp(this, 12), UI.dp(this, 16), UI.dp(this, 14));
            TextView c = UI.texto(this, ok ? "Correcta" : "Incorrecta · era la " + (char) ('A' + q.c), 15.5f, ok ? UI.VERDE : UI.ROJO);
            c.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            v.addView(c);
            TextView x = UI.texto(this, q.x, g(15), UI.TINTA);
            v.addView(x);
            UI.margen(x, this, 0, 4, 0, 0);
            View d = seVio(q);
            v.addView(d);
            UI.margen(d, this, 0, 8, 0, 0);
            der.addView(v, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(v, this, 0, 16, 0, 0);
        }
        der.addView(rejilla());
        TextView ant = boton("Anterior", false, 0), marca = boton(rev[pq] ? "Desmarcar" : "Marcar", false, 0),
                sig = boton(pq + 1 < qs.size() ? "Siguiente" : "Entregar", true, UI.AZUL);
        for (TextView b : new TextView[]{ant, marca, sig}) { b.setTextSize(14.5f * UI.ESCALA); b.setPadding(UI.dp(this, 4), UI.dp(this, 14), UI.dp(this, 4), UI.dp(this, 14)); }
        ant.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (pq > 0) { pq--; pregunta(); arriba(); } } });
        marca.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { rev[pq] = !rev[pq]; pregunta(); } });
        sig.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            if (pq + 1 < qs.size()) { pq++; pregunta(); arriba(); return; }
            entregar();
        } });
        ponPie(ant, marca, sig);
    }

    android.graphics.drawable.GradientDrawable borde(int fondo, int color, int grosor) {
        android.graphics.drawable.GradientDrawable g = UI.redondo(fondo, 10, this);
        g.setStroke(grosor, color);
        return g;
    }

    /**
     * Las casillas 1…45 a todo el ancho, 9 por fila y todas del mismo tamaño: gris sin contestar, azul contestada,
     * naranja marcada; con el modo prueba, verde o roja. La pregunta en la que estás lleva un borde.
     */
    View rejilla() {
        LinearLayout r = UI.columna(this);
        LinearLayout f = null;
        int hueco = UI.dp(this, 6);
        for (int k = 0; k < qs.size(); k++) {
            if (k % 9 == 0) {
                f = UI.fila(this);
                LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 40));
                if (k > 0) lp.topMargin = hueco;
                r.addView(f, lp);
            }
            final int i = k;
            int rr = resp[k];
            int color = UI.GRIS;
            boolean hecha = false;
            if (prueba && rr >= 0) { color = rr == qs.get(k).c ? UI.VERDE : UI.ROJO; hecha = true; }
            else if (rr >= 0) { color = UI.AZUL; hecha = true; }
            if (rev[k]) { color = UI.NARANJA; hecha = true; }
            TextView c = UI.texto(this, String.valueOf(k + 1), 14, hecha ? color : UI.GRIS);
            c.setTypeface(Typeface.create("sans-serif-medium", hecha || k == pq ? Typeface.BOLD : Typeface.NORMAL));
            if (k == pq && !hecha) c.setTextColor(UI.TINTA);
            c.setGravity(Gravity.CENTER);
            c.setIncludeFontPadding(false);
            android.graphics.drawable.GradientDrawable g = UI.redondo(hecha ? Temario.mezcla(UI.BLANCO, color, UI.oscuro ? 0.22f : 0.14f) : UI.PIEDRA, 8, this);
            if (k == pq) g.setStroke(UI.dp(this, 2), hecha ? color : UI.TINTA);
            c.setBackground(g);
            UI.pulsable(c);
            c.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { pq = i; pregunta(); } });
            LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1);
            if (k % 9 > 0) lc.leftMargin = hueco;
            f.addView(c, lc);
        }
        // La última fila, con huecos vacíos para que sus casillas midan lo mismo que las demás.
        int resto = qs.size() % 9;
        if (resto > 0) for (int k = resto; k < 9; k++) {
            LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1);
            lc.leftMargin = hueco;
            f.addView(new View(this), lc);
        }
        LinearLayout.LayoutParams lr = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lr.topMargin = UI.dp(this, 18);
        r.setLayoutParams(lr);
        return r;
    }

    /** «Se vio el lun 10 nov · Joins ›» (abre el día) o que aún no está en el temario. */
    View seVio(final Temario.Pregunta q) {
        final Temario.Dia d = Temario.dondeSeVio(this, q);
        if (d == null) return UI.texto(this, "Aún no está en tu temario (sección «" + Temario.SECCIONES[Temario.seccion(this, q.d)] + "» del examen).", 14, UI.GRIS);
        TextView t = UI.texto(this, "", 14, UI.TINTA);
        SpannableStringBuilder s = new SpannableStringBuilder("Se vio el ");
        int a = s.length();
        s.append(Temario.rango(d).toLowerCase(new Locale("es", "ES"))).append(" · ").append(d.t).append(" ›");
        s.setSpan(new android.text.style.ForegroundColorSpan(Temario.color(d)), a, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        s.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), a, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
        t.setText(s);
        UI.pulsable(t);
        t.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { abreDia(TemarioActivity.this, d, null); } });
        return t;
    }

    void corrige() {
        if (entregado) return;   // se acabó el tiempo con «¿Entregar?» en pantalla: solo cuenta una vez
        entregado = true;
        if (cabPrueba != null) cabPrueba.setVisibility(View.GONE);
        reloj.removeCallbacks(tic);
        contenido.removeAllViews();
        int tot = qs.size(), bienEx = 0;
        int[][] porS = new int[7][2];
        for (int k = 0; k < tot; k++) {
            int s = Temario.seccion(this, qs.get(k).d);
            porS[s][1]++;
            if (resp[k] == qs.get(k).c) { bienEx++; porS[s][0]++; }
        }
        int pct = Math.round(100f * bienEx / tot);
        if (!practica) {
            String clave = "dbExNota_" + Temario.examenes(this).optJSONObject(examenN).optString("id");
            if (pct > col.aj.entero(clave, -1)) col.aj.pon(clave, pct);
        }
        // Historial para Progreso › Exámenes › Databricks (desde la 4.24): segundos|id|nota|prueba|bien/total por sección.
        StringBuilder sec = new StringBuilder();
        for (int i = 0; i < 7; i++) sec.append(i > 0 ? "," : "").append(porS[i][0]).append('/').append(porS[i][1]);
        String hid = Temario.examenes(this).optJSONObject(examenN).optString("id");
        String hh = (System.currentTimeMillis() / 1000) + "|" + hid + "|" + pct + "|" + (practica ? 1 : 0) + "|" + sec + "\n" + col.aj.texto("dbHist", "");
        String[] hl = hh.split("\n");
        if (hl.length > 300) { StringBuilder sb = new StringBuilder(); for (int i = 0; i < 300; i++) sb.append(hl[i]).append('\n'); hh = sb.toString(); }
        col.aj.pon("dbHist", hh);
        titulo.setText(titEx + " · resultado");
        derecha.setText("");
        progreso(1, UI.AZUL);
        TextView t = UI.texto(this, bienEx + " de " + tot + " · " + pct + " %", 22, pct >= Temario.APROBADO_DB ? UI.VERDE : UI.ROJO);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        contenido.addView(t);
        UI.margen(t, this, 0, 8, 0, 0);
        contenido.addView(UI.texto(this, pct >= Temario.APROBADO_DB ? "Aprobado (se aprueba con " + Temario.APROBADO_DB + " %)" : "Suspenso (se aprueba con " + Temario.APROBADO_DB + " %)", 14, UI.GRIS));
        contenido.addView(rotulo("Por secciones del examen", UI.AZUL));
        for (int i = 0; i < 7; i++) {
            if (porS[i][1] == 0) continue;
            final float fr = porS[i][0] / (float) porS[i][1];
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER_VERTICAL);
            TextView n = UI.texto(this, Temario.SECCIONES[i], 13.5f, UI.TINTA);
            f.addView(n, new LinearLayout.LayoutParams(UI.dp(this, 150), ViewGroup.LayoutParams.WRAP_CONTENT));
            final int cb = fr >= 0.7f ? UI.VERDE : UI.ROJO;
            View b = new View(this) {
                final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
                @Override protected void onDraw(android.graphics.Canvas cv) {
                    float w = getWidth(), h = getHeight();
                    p.setColor(UI.LINEA);
                    cv.drawRoundRect(0, 0, w, h, h / 2, h / 2, p);
                    p.setColor(cb);
                    if (fr > 0) cv.drawRoundRect(0, 0, Math.max(h, w * fr), h, h / 2, h / 2, p);
                }
            };
            f.addView(b, new LinearLayout.LayoutParams(0, UI.dp(this, 8), 1));
            TextView v = UI.texto(this, porS[i][0] + "/" + porS[i][1], 13.5f, UI.TINTA);
            v.setGravity(Gravity.END);
            f.addView(v, new LinearLayout.LayoutParams(UI.dp(this, 44), ViewGroup.LayoutParams.WRAP_CONTENT));
            contenido.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(f, this, 0, 8, 0, 0);
        }
        boolean puesto = false;
        LinearLayout lf = Plataforma.seguido(this, 460);
        for (int k = 0; k < tot; k++) {
            Temario.Pregunta q = qs.get(k);
            if (resp[k] == q.c) continue;
            if (!puesto) { contenido.addView(rotulo("Fallos · dónde se vio", UI.AZUL)); contenido.addView(lf, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT)); puesto = true; }
            LinearLayout f = UI.columna(this);
            f.setPadding(0, UI.dp(this, 10), 0, UI.dp(this, 12));
            f.addView(UI.texto(this, (k + 1) + ". " + q.f, 15, UI.TINTA));
            TextView tu = UI.texto(this, "Tu respuesta: " + (resp[k] < 0 ? "sin contestar" : q.o[resp[k]]), 14, UI.ROJO);
            f.addView(tu);
            UI.margen(tu, this, 0, 6, 0, 0);
            f.addView(UI.texto(this, "Correcta: " + q.o[q.c], 14, UI.VERDE));
            TextView x = UI.texto(this, q.x, 14, UI.TINTA);
            f.addView(x);
            UI.margen(x, this, 0, 6, 0, 0);
            View d = seVio(q);
            f.addView(d);
            UI.margen(d, this, 0, 6, 0, 0);
            lf.addView(f);
            lf.addView(UI.linea(this));
        }
        arriba();
        TextView otra = boton("Hacer otro intento", true, UI.AZUL);
        otra.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            startActivity(getIntent());
            finish();
        } });
        ponPie(otra);
    }

    // ================================================================== hoja del día

    /** La hoja del día, como la ficha de un logro de Foco. alCambiar se llama si se marca o desmarca como leído. */
    public static void abreDia(final Activity a, final Temario.Dia d, final Runnable alCambiar) {
        final Hoja hoja = new Hoja(a, null);
        hoja.cuerpo.setPadding(UI.dp(a, 2), 0, UI.dp(a, 2), UI.dp(a, 8));
        llenaDia(a, d, hoja.cuerpo, new Runnable() { @Override public void run() { hoja.cierra(); } }, alCambiar);
        hoja.muestra();
    }

    /** El contenido de la hoja del día: en su hoja o, en el ordenador, en el panel de la derecha del temario. */
    static void llenaDia(final Activity a, final Temario.Dia d, LinearLayout caja, final Runnable cierra, final Runnable alCambiar) {
        final Col col = Col.get(a);
        final boolean leido = Temario.leidos(col.aj).contains(d.clave);
        final int color = Temario.color(d);
        final boolean hecho = Temario.hecho(col.aj, d, leido);
        LinearLayout cab = UI.fila(a);
        cab.setGravity(Gravity.TOP);
        LinearLayout izq = UI.columna(a);
        TextView r = UI.texto(a, Temario.rango(d), 11, color);
        r.setLetterSpacing(0.08f);
        r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        izq.addView(r);
        TextView t = UI.texto(a, d.t, 20, UI.TINTA);
        t.setTypeface(t.getTypeface(), Typeface.BOLD);
        izq.addView(t);
        UI.margen(t, a, 0, 4, 0, 0);
        int[] pr = Temario.progreso(col.aj, d);
        String estado = hecho ? "Hecho" : leido ? "Leído" : "Sin leer";
        if (d.nej > 0) estado += " · " + pr[0] + " de " + d.nej + " ejercicios" + (pr[0] > 0 ? " · media " + pr[1] + " %" : "");
        TextView es = UI.texto(a, estado, 13, color);
        izq.addView(es);
        UI.margen(es, a, 0, 3, 0, 0);
        cab.addView(izq, UI.lpPeso(1f));
        Temario.Marca mk = new Temario.Marca(a, color, Temario.avance(col.aj, d, leido), hecho, String.valueOf(d.dia));
        LinearLayout.LayoutParams lpMk = new LinearLayout.LayoutParams(UI.dp(a, 58), UI.dp(a, 58));
        lpMk.leftMargin = UI.dp(a, 12);
        cab.addView(mk, lpMk);
        caja.addView(cab);
        mk.crece();
        Object[] ec = Temario.enCorto(d);
        if (ec != null) {
            LinearLayout box = UI.columna(a);
            box.setBackground(UI.redondo(Temario.suave(color), 14, a));
            box.setPadding(UI.dp(a, 16), UI.dp(a, 14), UI.dp(a, 16), UI.dp(a, 14));
            TextView e = UI.texto(a, "EN CORTO", 10.5f, color);
            e.setLetterSpacing(0.1f);
            e.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            box.addView(e);
            // Una frase por línea, con su punto: un párrafo entero de reglas y ejemplos costaba de leer.
            java.util.List<String> fr = Temario.frasesCortas((String) ec[0]);
            if (fr.size() < 2) {
                TextView tx = UI.texto(a, "", 15.5f, UI.TINTA);
                tx.setText(Temario.claro(a, (String) ec[0], color));
                tx.setLineSpacing(UI.dp(a, 4), 1.1f);
                box.addView(tx);
                UI.margen(tx, a, 0, 6, 0, 0);
            } else {
                for (int i = 0; i < fr.size(); i++) {
                    LinearLayout p = UI.fila(a);
                    p.setGravity(Gravity.TOP);
                    p.addView(UI.texto(a, "\u2022", 15.5f, color), new LinearLayout.LayoutParams(UI.dp(a, 20), ViewGroup.LayoutParams.WRAP_CONTENT));
                    TextView tv = UI.texto(a, "", 15.5f, UI.TINTA);
                    tv.setText(Temario.claro(a, fr.get(i), color));
                    tv.setLineSpacing(UI.dp(a, 5), 1.1f);
                    p.addView(tv, UI.lpPeso(1f));
                    box.addView(p, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                    UI.margen(p, a, 0, i == 0 ? 8 : 12, 0, 0);
                }
            }
            caja.addView(box, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(box, a, 0, 16, 0, 0);
        }
        Temario.pinta(a, caja, Temario.sinEnCorto(d, ec), color);
        if (d.sol != null && d.sol.length() > 0) {
            final LinearLayout sol = UI.columna(a);
            sol.setVisibility(View.GONE);
            final TextView ver = UI.boton(a, "Ver soluciones de la hoja", false);
            caja.addView(ver);
            UI.margen(ver, a, 0, 18, 0, 0);
            ver.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            caja.addView(sol, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            Temario.pinta(a, sol, d.sol, color);
            ver.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                boolean abre = sol.getVisibility() != View.VISIBLE;
                sol.setVisibility(abre ? View.VISIBLE : View.GONE);
                ver.setText(abre ? "Ocultar soluciones" : "Ver soluciones de la hoja");
            } });
        }
        // Ejercicios: las 100 frases del día (alemán) o las preguntas de examen que remiten a este día (Databricks).
        if (d.tid.equals("de")) {
            int n = Temario.frases(a, d).size();
            if (n > 0) {
                int mejor = col.aj.entero("gramNota_" + Temario.idEj(d, -1), -1);
                TextView ej = UI.boton(a, "Ejercicios · " + n + " frases" + (mejor >= 0 ? " · mejor " + mejor + " %" : ""), true);

                ej.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    cierra.run();
                    a.startActivity(new Intent(a, TemarioActivity.class).putExtra("modo", "escribe").putExtra("dia", d.id).putExtra("max", 100));
                } });
                caja.addView(ej);
                UI.margen(ej, a, 0, 22, 0, 0);
                ej.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            } else {
                TextView no = UI.texto(a, "Este día aún no tiene sus 100 frases de ejercicios.", 14, UI.GRIS);
                caja.addView(no);
                UI.margen(no, a, 0, 22, 0, 0);
            }
        }
        if (d.rel.length > 0) {
            Lecciones.carga(a);
            boolean puesto = false;
            for (final String rid : d.rel) {
                final Lecciones.Tema lt = Lecciones.tema(rid);
                if (lt == null) continue;
                if (!puesto) {
                    TextView h = UI.texto(a, "MISMO TEMA EN TEMAS", 11.5f, color);
                    h.setLetterSpacing(0.08f);
                    h.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                    caja.addView(h);
                    UI.margen(h, a, 0, 26, 0, 4);
                    puesto = true;
                }
                TextView v = UI.texto(a, lt.titulo + " · " + lt.nivel + "  ›", 15, color);
                v.setPadding(0, UI.dp(a, 9), 0, UI.dp(a, 9));
                UI.pulsable(v);
                v.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) {
                    a.startActivity(new Intent(a, GramaticaActivity.class).putExtra("id", lt.id));
                } });
                caja.addView(v);
            }
        }
        final TextView marcaL = UI.boton(a, leido ? "Leído ✓ · quitar marca" : "Marcar como leído", !leido);

        caja.addView(marcaL);
        UI.margen(marcaL, a, 0, 22, 0, 0);
        marcaL.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        marcaL.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            Temario.marca(col.aj, d.clave, !leido);
            cierra.run();
            if (alCambiar != null) alCambiar.run();
        } });
    }
}
