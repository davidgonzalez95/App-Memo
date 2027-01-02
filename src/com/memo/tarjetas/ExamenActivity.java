package com.memo.tarjetas;

import android.app.Activity;
import android.graphics.Typeface;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.HorizontalScrollView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Un módulo de examen entero, como en papel: Teil 1, 2, 3… con las Aufgaben numeradas seguidas,
 * el Beispiel, el tiempo oficial y, en Hören, las escuchas que permite el examen. Se corrige al
 * entregar, con la explicación de cada respuesta. En el examen completo, los módulos van seguidos.
 */
public class ExamenActivity extends Activity {
    Ajustes aj;
    ArrayList<String> ids;
    int pos = 0;
    final ArrayList<int[]> resultados = new ArrayList<>();   // {nota, aprobado?} por módulo

    Examen.Modelo m;
    Examen.Tipo tipo;
    int[][] resp;               // respuesta elegida por Teil e Aufgabe (-1 sin contestar)
    String[][] respTxt;         // respuestas escritas (formularios)
    String[] escrito;           // Schreiben: texto de cada Teil
    boolean[][] revisado;       // Schreiben: lista de revisión marcada
    org.json.JSONObject[] corregido;   // Schreiben: corrección de Gemini de cada Teil (Corrector)
    boolean corrigiendo;
    String falloCorr;           // por qué no se ha podido corregir
    long corrDesde;             // cuándo empezó la corrección, para contar los segundos
    TextView tCorr;             // texto de carga de la barra de abajo
    int turno;                  // cambia al abrir un módulo: una corrección que llegue tarde no toca el siguiente
    boolean entregado, guardado;
    long fin;
    final Map<String, Integer> oidas = new HashMap<>();
    String sonando;             // id del audio que suena ahora
    android.media.MediaPlayer reproductor; // audio grabado (files/hoeren/hoeren_<id>.ogg, ver Hoeren)

    LinearLayout contenido, abajo, pestanas;
    ScrollView scroll;
    /** Ordenador: un Teil cada vez, con el texto (o la consigna y el audio) a la izquierda y las preguntas a la derecha. */
    boolean ancha;
    /** Ordenador: como el examen digital, un Teil por pantalla (lo que se lee a la izquierda, las tareas a la derecha),
     *  con el tiempo restante arriba y abajo el resumen de lo contestado y los botones para pasar de parte. */
    int visto;
    LinearLayout lectura, enunciado, pieEx;
    ScrollView scrollIzq;
    LinearLayout.LayoutParams lpIzq;
    static final float[] LETRAS = {0.9f, 1f, 1.15f, 1.3f, 1.5f};
    TextView tTitulo, tSub, tReloj, tPrueba;
    /** Modo prueba: tocar una palabra (o mantener pulsado y elegir una frase) para traducirla y añadirla a un mazo. */
    boolean prueba;
    final Prueba.Voz voz = new Prueba.Voz() {
        @Override public void di(String de) {
            if (!ttsListo) { android.widget.Toast.makeText(ExamenActivity.this, "La voz del móvil aún no está lista", android.widget.Toast.LENGTH_SHORT).show(); return; }
            if (sonando != null) { calla(); pintaSinSaltar(); }
            tts.setLanguage(Locale.GERMAN);
            tts.setPitch(1f);
            tts.setSpeechRate(0.95f);
            tts.speak(de, TextToSpeech.QUEUE_FLUSH, null, "prueba");
        }
    };
    final List<View> secciones = new ArrayList<>();

    TextToSpeech tts;
    boolean ttsListo;
    final List<Voice> voces = new ArrayList<>();
    final Map<String, Integer> hablantes = new HashMap<>();

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        Examen.carga(this);
        aj = Col.get(this).aj;
        ids = getIntent().getStringArrayListExtra("ids");
        if (ids == null || ids.isEmpty()) { finish(); return; }

        ancha = Plataforma.ancho(this);
        if (ancha) Plataforma.ventanaEntera(this);
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        LinearLayout cab = UI.fila(this);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 16), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { salir(); } });
        cab.addView(atras);
        tReloj = UI.texto(this, "", ancha ? 15 : 13, UI.GRIS);
        tReloj.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        tTitulo = UI.negrita(this, "", 16, UI.TINTA);
        tTitulo.setSingleLine(true);
        tTitulo.setEllipsize(android.text.TextUtils.TruncateAt.END);
        if (ancha) cab.addView(tTitulo, UI.lpPeso(1));
        else {
            // En el móvil el módulo entero arriba y, debajo, el examen y el reloj: en una sola línea el título salía cortado («Goethe A1 · Le…»).
            LinearLayout tit = UI.columna(this);
            tit.addView(tTitulo);
            LinearLayout sub = UI.fila(this);
            tSub = UI.texto(this, "", 13, UI.GRIS);
            tSub.setSingleLine(true);
            sub.addView(tSub);
            sub.addView(tReloj);
            tit.addView(sub);
            cab.addView(tit, UI.lpPeso(1));
        }
        prueba = aj.si("exPrueba", false);
        // Interruptor de verdad, para que se vea si está encendido o no (antes era solo la palabra «Prueba»).
        final android.widget.Switch sw = new android.widget.Switch(this);
        sw.setText("Prueba");
        sw.setTextSize(14);
        sw.setSwitchPadding(UI.dp(this, 8));
        sw.setChecked(prueba);
        sw.setPadding(UI.dp(this, 8), UI.dp(this, 6), UI.dp(this, 10), UI.dp(this, 6));
        sw.setOnCheckedChangeListener(new android.widget.CompoundButton.OnCheckedChangeListener() {
            @Override public void onCheckedChanged(android.widget.CompoundButton b, boolean si) {
                prueba = si;
                aj.pon("exPrueba", prueba);
                rotulaPrueba();
                if (m != null && contenido.getChildCount() > 0) pintaSinSaltar();
            }
        });
        tPrueba = sw;
        rotulaPrueba();
        if (ancha) { cab.addView(letra("A−", -1)); cab.addView(letra("A+", 1)); }
        cab.addView(tPrueba);
        if (ancha) cab.addView(tReloj);
        raiz.addView(cab);
        avisoPrueba = UI.texto(this, "Modo prueba: toca una palabra para traducirla y añadirla a tus mazos; mantén pulsado para traducir una frase.", 13, UI.VERDE);
        avisoPrueba.setBackgroundColor(UI.VERDE_SUAVE);
        avisoPrueba.setPadding(UI.dp(this, 16), UI.dp(this, 10), UI.dp(this, 16), UI.dp(this, 10));
        raiz.addView(avisoPrueba, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        rotulaPrueba();
        // Teil 1, Teil 2… para saltar a cada parte.
        HorizontalScrollView hs = new HorizontalScrollView(this);
        hs.setHorizontalScrollBarEnabled(false);
        pestanas = UI.fila(this);
        pestanas.setPadding(UI.dp(this, 10), 0, UI.dp(this, 10), 0);
        hs.addView(pestanas);
        if (!ancha) raiz.addView(hs);
        raiz.addView(UI.linea(this));

        scroll = new ScrollView(this);
        contenido = UI.columna(this);
        contenido.setPadding(UI.dp(this, 20), UI.dp(this, 6), UI.dp(this, 20), UI.dp(this, 32));
        scroll.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (ancha) {
            enunciado = UI.columna(this);
            enunciado.setPadding(UI.dp(this, 32), UI.dp(this, 14), UI.dp(this, 32), UI.dp(this, 14));
            enunciado.setBackgroundColor(UI.PIEDRA);
            raiz.addView(enunciado, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            contenido.setPadding(UI.dp(this, 32), UI.dp(this, 10), UI.dp(this, 32), UI.dp(this, 32));
            scrollIzq = new ScrollView(this);
            lectura = UI.columna(this);
            lectura.setPadding(UI.dp(this, 32), UI.dp(this, 20), UI.dp(this, 32), UI.dp(this, 32));
            scrollIzq.addView(lectura);
            raiz.addView(Plataforma.paneles(this, scrollIzq, scroll, 1f, 1f), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
            lpIzq = (LinearLayout.LayoutParams) scrollIzq.getLayoutParams();
            pieEx = UI.fila(this);
            pieEx.setPadding(UI.dp(this, 20), UI.dp(this, 10), UI.dp(this, 20), UI.dp(this, 10));
        } else {
            scroll.setOnScrollChangeListener(new View.OnScrollChangeListener() { @Override public void onScrollChange(View v, int x, int y, int ax, int ay) { marcaPestana(); } });
            raiz.addView(scroll, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        }
        abajo = Plataforma.tope(this, 560);
        abajo.setPadding(UI.dp(this, 16), UI.dp(this, 10), UI.dp(this, 16), UI.dp(this, 14));
        raiz.addView(UI.linea(this));
        if (ancha) raiz.addView(pieEx, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        raiz.addView(abajo);
        setContentView(raiz);

        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() {
            @Override public void onInit(int st) {
                ttsListo = st == TextToSpeech.SUCCESS;
                if (!ttsListo) return;
                tts.setLanguage(Locale.GERMAN);
                buscaVoces();
                tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
                    @Override public void onStart(String id) { }
                    @Override public void onError(String id) { acabaAudio(id); }
                    @Override public void onDone(String id) { acabaAudio(id); }
                });
            }
        });
        String antes = b == null ? null : b.getString("examen");
        try { if (antes != null) { recupera(new org.json.JSONObject(antes)); return; } } catch (org.json.JSONException e) { pos = 0; resultados.clear(); }
        abre();
    }

    /** Lo contestado hasta ahora, por si el sistema cierra la pantalla y la vuelve a crear (falta de memoria, cambio de tema). */
    @Override protected void onSaveInstanceState(Bundle b) {
        super.onSaveInstanceState(b);
        if (m == null || resp == null) return;
        try {
            org.json.JSONObject j = new org.json.JSONObject().put("pos", pos).put("fin", fin).put("visto", visto).put("entregado", entregado).put("guardado", guardado).put("oidas", new org.json.JSONObject(oidas));
            org.json.JSONArray notas = new org.json.JSONArray(), teile = new org.json.JSONArray();
            for (int[] r : resultados) notas.put(r[0]);
            for (int ti = 0; ti < resp.length; ti++) {
                org.json.JSONObject t = new org.json.JSONObject();
                org.json.JSONArray r = new org.json.JSONArray(), tx = new org.json.JSONArray(), rv = new org.json.JSONArray();
                for (int k = 0; k < resp[ti].length; k++) { r.put(resp[ti][k]); tx.put(respTxt[ti][k] == null ? "" : respTxt[ti][k]); }
                if (revisado[ti] != null) for (boolean x : revisado[ti]) rv.put(x);
                teile.put(t.put("r", r).put("t", tx).put("v", rv).put("c", corregido[ti]));
            }
            b.putString("examen", j.put("notas", notas).put("teile", teile).toString());
        } catch (org.json.JSONException e) { /* sin guardar */ }
    }

    void recupera(org.json.JSONObject j) throws org.json.JSONException {
        org.json.JSONArray notas = j.getJSONArray("notas"), teile = j.getJSONArray("teile");
        for (int i = 0; i < notas.length(); i++) resultados.add(new int[]{notas.getInt(i)});
        pos = j.getInt("pos");
        abre();
        if (m == null) return;
        for (int ti = 0; ti < resp.length; ti++) {
            org.json.JSONObject t = teile.getJSONObject(ti);
            for (int k = 0; k < resp[ti].length; k++) {
                resp[ti][k] = t.getJSONArray("r").getInt(k);
                String x = t.getJSONArray("t").getString(k);
                if (!x.isEmpty()) respTxt[ti][k] = x;
            }
            if (revisado[ti] != null) for (int k = 0; k < revisado[ti].length; k++) revisado[ti][k] = t.getJSONArray("v").getBoolean(k);
            corregido[ti] = t.optJSONObject("c");
        }
        org.json.JSONObject o = j.getJSONObject("oidas");
        for (java.util.Iterator<String> it = o.keys(); it.hasNext(); ) { String k = it.next(); oidas.put(k, o.getInt(k)); }
        fin = j.getLong("fin");
        visto = j.getInt("visto");
        entregado = j.getBoolean("entregado");
        guardado = j.getBoolean("guardado");
        tReloj.removeCallbacks(reloj);
        if (entregado) tReloj.setText(""); else reloj.run();
        pinta();
    }

    // ------------------------------------------------------------------ módulo

    void abre() {
        m = Examen.modelo(ids.get(pos));
        if (m == null) { finish(); return; }
        tipo = Examen.tipo(m.examen);
        resp = new int[m.teile.size()][];
        respTxt = new String[m.teile.size()][];
        escrito = new String[m.teile.size()];
        revisado = new boolean[m.teile.size()][];
        for (int i = 0; i < m.teile.size(); i++) {
            Examen.Teil t = m.teile.get(i);
            resp[i] = new int[t.items.size()];
            respTxt[i] = new String[t.items.size()];
            java.util.Arrays.fill(resp[i], -1);
            escrito[i] = aj.texto("exTexto_" + m.id + "_" + i, "");
            if (t.escribir != null) revisado[i] = new boolean[t.escribir.revision == null ? 0 : t.escribir.revision.length];
        }
        corregido = new org.json.JSONObject[m.teile.size()];
        corrigiendo = false;
        falloCorr = null;
        falloClave = false;
        turno++;
        entregado = false;
        guardado = false;
        visto = aqui = 0;
        if (ancha) for (View v : new View[]{enunciado, scrollIzq, pieEx}) v.setVisibility(View.VISIBLE);
        tPrueba.setVisibility(View.VISIBLE);
        oidas.clear();
        hablantes.clear();
        calla();
        Examen.Modulo mo = Examen.modulo(m.examen, m.nivel, m.modulo);
        String nombre = (tipo == null ? "" : corto(tipo.nombre) + " " + m.nivel + " · ") + (mo == null ? m.modulo : mo.nombre);
        if (!ancha) {
            tTitulo.setText(mo == null ? m.modulo : mo.nombre);
            tSub.setText((tipo == null ? m.nivel : corto(tipo.nombre) + " " + m.nivel) + (ids.size() > 1 ? "  ·  " + (pos + 1) + " de " + ids.size() : "") + "  ·  ");
        } else tTitulo.setText(ids.size() > 1 ? nombre + " · " + (pos + 1) + "/" + ids.size() : nombre);
        fin = System.currentTimeMillis() + m.minutos * 60000L;
        tReloj.removeCallbacks(reloj);
        reloj.run();
        pinta();
        scroll.scrollTo(0, 0);
    }

    void rotulaPrueba() {
        tPrueba.setTextColor(prueba ? UI.VERDE : UI.GRIS);
        tPrueba.setTypeface(prueba ? Typeface.DEFAULT_BOLD : Typeface.DEFAULT);
        if (tPrueba instanceof android.widget.Switch) {
            android.widget.Switch sw = (android.widget.Switch) tPrueba;
            sw.setThumbTintList(android.content.res.ColorStateList.valueOf(prueba ? UI.VERDE : UI.BORDE));
            sw.setTrackTintList(android.content.res.ColorStateList.valueOf(prueba ? UI.VERDE_CLARO : UI.LINEA));
        }
        tPrueba.setContentDescription(prueba ? "Modo prueba activado" : "Modo prueba desactivado");
        // Franja bajo la cabecera mientras está encendido: qué se puede hacer.
        if (avisoPrueba != null) avisoPrueba.setVisibility(prueba ? View.VISIBLE : View.GONE);
    }

    TextView avisoPrueba;

    /** Texto del examen: en modo prueba se puede tocar para traducir. */
    TextView traducible(TextView t) {
        if (prueba) Prueba.traducible(this, t, voz);
        return t;
    }

    static String corto(String n) { return n.startsWith("Goethe") ? "Goethe" : n.startsWith("telc") ? "telc" : n; }

    final Runnable reloj = new Runnable() {
        @Override public void run() {
            if (!UI.viva(ExamenActivity.this) || entregado) return;
            long q = Math.max(0, fin - System.currentTimeMillis()) / 1000;
            tReloj.setText((ancha ? "Restzeit  " : "") + String.format(Locale.ROOT, "%d:%02d", q / 60, q % 60));
            tReloj.setTextColor(q < 300 ? UI.ROJO : UI.GRIS);
            if (q > 0) tReloj.postDelayed(this, 1000);
            else {
                android.widget.Toast.makeText(ExamenActivity.this, "Se acabó el tiempo", android.widget.Toast.LENGTH_LONG).show();
                entrega();
            }
        }
    };

    // ------------------------------------------------------------------ pantalla

    void pinta() {
        if (ancha) { pintaAncho(); return; }
        contenido.removeAllViews();
        secciones.clear();
        int n = m.primera();
        for (int ti = 0; ti < m.teile.size(); ti++) {
            Examen.Teil t = m.teile.get(ti);
            LinearLayout sec = UI.columna(this);
            secciones.add(sec);
            contenido.addView(sec);
            if (ti > 0) { UI.margen(sec, this, 0, 32, 0, 0); sec.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT; sec.addView(UI.linea(this)); }
            TextView h = UI.negrita(this, t.titulo, 18, UI.TINTA);
            sec.addView(h);
            UI.margen(h, this, 0, ti == 0 ? 12 : 18, 0, 2);
            if (!t.items.isEmpty()) {
                int a = 0, z = n + t.items.size() - 1;
                for (int k = 0; k < t.items.size(); k++) if (bien(ti, k)) a++;
                TextView r = UI.texto(this, (z == n ? "Aufgabe " + n : "Aufgaben " + n + "–" + z) + (entregado ? "  ·  " + a + " de " + t.items.size() + " correctas" : ""),
                        13.5f, !entregado ? UI.GRIS : a * 10 >= t.items.size() * 6 ? UI.VERDE : UI.ROJO);
                r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                sec.addView(r);
                UI.margen(r, this, 0, 0, 0, 2);
            }
            // En Schreiben la consigna es la tarea misma: con la tinta del texto, no en gris.
            TextView con = traducible(UI.texto(this, t.consigna, 14.5f, t.escribir != null ? UI.TINTA : UI.GRIS));
            sec.addView(con);
            UI.margen(con, this, 0, 4, 0, 0);
            if (t.audio != null) sec.addView(botonAudio(t.audio));
            if (t.bilder != null) sec.addView(rejilla(t.bilder));
            if (t.texto != null) sec.addView(hoja(t.texto));
            if (t.beispiel != null) sec.addView(beispiel(t));
            for (int k = 0; k < t.items.size(); k++) { pintaItem(sec, t, ti, k, n); n++; }
            if (t.escribir != null) pintaEscribir(sec, t, ti);
        }
        if (entregado && hayAudio()) {
            TextView tr = UI.titulo(this, "Transcripción");
            contenido.addView(tr);
            UI.margen(tr, this, 0, 30, 0, 8);
            contenido.addView(hoja(transcripcion()));
        }
        pintaPestanas();
        pintaAbajo();
    }

    void pintaAncho() {
        float antes = UI.ESCALA;
        UI.ESCALA = antes * LETRAS[Math.max(0, Math.min(LETRAS.length - 1, aj.entero("exLetra", 1)))];
        try { pintaTeil(); } finally { UI.ESCALA = antes; }
        pintaPieEx();
        abajo.setVisibility(entregado ? View.VISIBLE : View.GONE);
        pintaAbajo();
    }

    /** Botón de letra más pequeña o más grande de la cabecera. */
    View letra(String t, final int paso) {
        TextView v = UI.negrita(this, t, paso < 0 ? 14 : 17, UI.TINTA);
        v.setGravity(Gravity.CENTER);
        v.setContentDescription(paso < 0 ? "Letra más pequeña" : "Letra más grande");
        v.setLayoutParams(new LinearLayout.LayoutParams(UI.dp(this, 40), UI.dp(this, 36)));
        UI.pulsable(v);
        v.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) {
            aj.pon("exLetra", Math.max(0, Math.min(LETRAS.length - 1, aj.entero("exLetra", 1) + paso)));
            pintaSinSaltar();
        } });
        return v;
    }

    void pintaTeil() {
        contenido.removeAllViews();
        lectura.removeAllViews();
        enunciado.removeAllViews();
        secciones.clear();
        int n = m.primera();
        for (int i = 0; i < visto; i++) n += m.teile.get(i).items.size();
        final int ti = visto;
        Examen.Teil t = m.teile.get(ti);
        String rot = t.titulo + (t.items.isEmpty() ? "" : "  ·  Aufgaben " + n + "–" + (n + t.items.size() - 1));
        if (entregado && !t.items.isEmpty()) {
            int a = 0;
            for (int k = 0; k < t.items.size(); k++) if (bien(ti, k)) a++;
            rot += "  ·  " + a + " de " + t.items.size() + " correctas";
        }
        enunciado.addView(UI.negrita(this, rot, 17, UI.TINTA));
        TextView con = traducible(UI.texto(this, t.consigna, 15, UI.TINTA));
        enunciado.addView(con);
        UI.margen(con, this, 0, 4, 0, 0);
        if (t.audio != null) lectura.addView(botonAudio(t.audio));
        if (t.bilder != null) lectura.addView(rejilla(t.bilder));
        if (t.texto != null) {   // el texto va suelto sobre el papel, sin recuadro
            TextView x = UI.texto(this, t.texto, 16, UI.TINTA);
            x.setLineSpacing(UI.dp(this, 4), 1.15f);
            x.setTextIsSelectable(true);
            lectura.addView(traducible(x), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        if (t.escribir != null && t.escribir.puntos != null) for (String s : t.escribir.puntos) {
            TextView x = traducible(UI.texto(this, "•   " + s, 16, UI.TINTA));
            lectura.addView(x);
            UI.margen(x, this, 0, 0, 0, 10);
        }
        if (t.beispiel != null) lectura.addView(beispiel(t));
        if (entregado && hayAudio()) {
            TextView tr = UI.titulo(this, "Transcripción");
            lectura.addView(tr);
            UI.margen(tr, this, 0, 24, 0, 8);
            lectura.addView(caja(transcripcion()));
        }
        // Sin nada que leer, las tareas ocupan toda la ventana, en columnas.
        boolean leer = lectura.getChildCount() > 0, poco = t.texto == null && t.bilder == null && t.escribir == null && !entregado;
        scrollIzq.setVisibility(leer ? View.VISIBLE : View.GONE);
        lpIzq.weight = poco ? 0.42f : 1f;
        scrollIzq.requestLayout();
        LinearLayout qs = leer && !poco ? UI.columna(this) : Plataforma.seguido(this, 380);
        contenido.addView(qs, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        for (int k = 0; k < t.items.size(); k++) {
            LinearLayout una = UI.columna(this);
            pintaItem(una, t, ti, k, n++);
            qs.addView(una, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            secciones.add(una);
        }
        if (t.escribir != null) pintaEscribir(contenido, t, ti);
    }

    void veTeil(int k, final int tarea) {
        visto = k;
        if (sonando != null) calla();
        pinta();
        scrollIzq.scrollTo(0, 0);
        scroll.scrollTo(0, 0);
        if (tarea >= 0) scroll.post(new Runnable() { @Override public void run() {
            if (tarea < secciones.size()) scroll.scrollTo(0, Math.max(0, secciones.get(tarea).getTop() - UI.dp(ExamenActivity.this, 8)));
        } });
    }

    /** Zurück, el resumen de tareas de cada Teil (las contestadas, rellenas; se puede saltar a cualquiera) y Weiter. */
    void pintaPieEx() {
        pieEx.removeAllViews();
        TextView atras = botonPie("Zurück", false), sigue = botonPie(visto + 1 < m.teile.size() ? "Weiter" : "Prüfung beenden", true);
        atras.setVisibility(visto > 0 ? View.VISIBLE : View.INVISIBLE);
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (visto > 0) veTeil(visto - 1, -1); } });
        sigue.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (visto + 1 < m.teile.size()) veTeil(visto + 1, -1); else confirmaEntrega(); } });
        if (entregado && visto + 1 >= m.teile.size()) sigue.setVisibility(View.INVISIBLE);
        pieEx.addView(atras);
        LinearLayout todas = Plataforma.partes(this);
        int n = m.primera();
        for (int ti = 0; ti < m.teile.size(); ti++) {
            Examen.Teil t = m.teile.get(ti);
            LinearLayout parte = UI.fila(this);
            parte.setGravity(Gravity.CENTER_VERTICAL);
            final int q = ti;
            TextView nom = UI.texto(this, t.titulo, 13.5f, ti == visto ? UI.TINTA : UI.GRIS);
            if (ti == visto) nom.setTypeface(Typeface.DEFAULT_BOLD);
            nom.setPadding(UI.dp(this, 4), UI.dp(this, 6), UI.dp(this, 8), UI.dp(this, 6));
            UI.pulsable(nom);
            nom.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { veTeil(q, -1); } });
            parte.addView(nom);
            for (int k = 0; k < t.items.size(); k++) {
                final int tarea = k;
                boolean hecha = contestada(ti, k);
                int color = entregado ? (bien(ti, k) ? UI.VERDE : UI.ROJO) : UI.AZUL;
                TextView c = UI.texto(this, String.valueOf(n++), 12.5f, hecha || entregado ? UI.BLANCO : UI.TINTA);
                c.setGravity(Gravity.CENTER);
                c.setIncludeFontPadding(false);
                c.setBackground(hecha || entregado ? UI.redondo(color, 3, this) : UI.borde(UI.BLANCO, UI.GRIS, 3, this));
                UI.pulsable(c);
                c.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { veTeil(q, tarea); } });
                parte.addView(c, new LinearLayout.LayoutParams(UI.dp(this, 26), UI.dp(this, 26)));
                UI.margen(c, this, 0, 0, 4, 0);
            }
            todas.addView(parte);
        }
        pieEx.addView(todas, UI.lpPeso(1));
        pieEx.addView(sigue);
    }

    TextView botonPie(String t, boolean principal) {
        TextView b = UI.boton(this, t, principal);
        b.setTextSize(15 * UI.ESCALA);
        b.setPadding(UI.dp(this, 22), UI.dp(this, 11), UI.dp(this, 22), UI.dp(this, 11));
        b.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return b;
    }

    View puntos(Examen.Escribir w) {
        StringBuilder sb = new StringBuilder();
        for (String s : w.puntos) { if (sb.length() > 0) sb.append('\n'); sb.append("•   ").append(s); }
        TextView c = caja(sb.toString());
        android.text.SpannableStringBuilder b = new android.text.SpannableStringBuilder(sb);
        for (int a = 0; a < sb.length(); ) { int z = sb.indexOf("\n", a); if (z < 0) z = sb.length(); FormatoExamen.sangria(b, a, z, 0, FormatoExamen.mide(c, "•   ")); a = z + 1; }
        c.setText(b);
        traducible(c);
        UI.margen(c, this, 0, 12, 0, 0);
        return c;
    }

    /** Teil 1, Teil 2…: la parte que se está viendo va en verde y subrayada. */
    void pintaPestanas() {
        pestanas.removeAllViews();
        ((View) pestanas.getParent()).setVisibility(m.teile.size() > 1 ? View.VISIBLE : View.GONE);   // una práctica de un solo Teil no tiene adónde saltar
        for (int i = 0; i < m.teile.size(); i++) {
            final int k = i;
            LinearLayout f = UI.columna(this);
            TextView c = UI.texto(this, m.teile.get(i).titulo.replaceFirst(" · .*", ""), 14, UI.GRIS);   // «Teil 1 · Textrekonstruktion»: el nombre entero ya está en el título de la parte
            c.setGravity(Gravity.CENTER);
            c.setSingleLine(true);
            c.setPadding(UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 8));
            f.addView(c);
            f.addView(new View(this), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 2)));
            UI.pulsable(f);
            f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (k < secciones.size()) scroll.smoothScrollTo(0, secciones.get(k).getTop());
            } });
            pestanas.addView(f);
        }
        pintada = -1;
        marcaPestana();
    }

    int aqui, pintada = -1;   // la parte que se ve y la que está marcada arriba

    void marcaPestana() {
        if (ancha || pestanas.getChildCount() != secciones.size() || secciones.isEmpty()) return;
        int y = scroll.getScrollY(), n = 0;
        for (int i = 1; i < secciones.size(); i++) if (secciones.get(i).getTop() > 0 && secciones.get(i).getTop() <= y + scroll.getHeight() / 3) n = i;
        if (secciones.size() > 1 && secciones.get(1).getTop() == 0) n = Math.min(aqui, secciones.size() - 1);   // recién pintado, aún sin colocar: la de antes
        if (n == pintada) return;
        aqui = pintada = n;
        for (int i = 0; i < pestanas.getChildCount(); i++) {
            LinearLayout f = (LinearLayout) pestanas.getChildAt(i);
            TextView c = (TextView) f.getChildAt(0);
            c.setTextColor(i == n ? UI.ACENTO : UI.GRIS);
            c.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            f.getChildAt(1).setBackgroundColor(i == n ? UI.ACENTO : 0);
        }
        final View v = pestanas.getChildAt(n);
        final HorizontalScrollView hs = (HorizontalScrollView) pestanas.getParent();
        hs.post(new Runnable() { @Override public void run() {
            if (v.getLeft() < hs.getScrollX() || v.getRight() > hs.getScrollX() + hs.getWidth()) hs.scrollTo(Math.max(0, v.getLeft() - UI.dp(ExamenActivity.this, 40)), 0);
        } });
    }

    void pintaItem(LinearLayout sec, final Examen.Teil t, final int ti, final int k, int numero) {
        final Examen.Item q = t.items.get(k);
        if (q.audio != null) { View au = botonAudio(q.audio); if (!ancha) ((LinearLayout.LayoutParams) au.getLayoutParams()).topMargin = UI.dp(this, k == 0 ? 14 : 26); sec.addView(au); }
        // «(7)» o «Lücke 7» con el 7 ya delante: se dice una vez.
        boolean hueco = q.p.matches("\\(" + numero + "\\)|Lücke " + numero);
        String pr = hueco ? "Lücke " + numero : q.p;
        // Goethe y telc A1, Teil 3: dónde está el cartel, el cartel y la frase. El cartel va aparte, como en la hoja del examen.
        int c1 = pr.indexOf(":\n"), c2 = pr.lastIndexOf("\n\n");
        boolean cartel = !ancha && c1 > 0 && c2 > c1;
        TextView p = UI.texto(this, "", 16, UI.TINTA);
        p.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        FormatoExamen.colgado(p, hueco ? "" : numero + "   ", cartel ? pr.substring(0, c1 + 1) : pr);
        traducible(p);
        sec.addView(p);
        UI.margen(p, this, 0, q.audio != null ? 10 : 22, 0, 8);
        if (cartel) {
            TextView ca = UI.texto(this, pr.substring(c1 + 2, c2).trim(), 15, UI.TINTA);
            ca.setGravity(Gravity.CENTER);
            ca.setPadding(UI.dp(this, 14), UI.dp(this, 12), UI.dp(this, 14), UI.dp(this, 12));
            ca.setBackground(UI.borde(UI.PAPEL, UI.BORDE, 2, this));
            sec.addView(traducible(ca), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            TextView fr = UI.texto(this, pr.substring(c2 + 2).trim(), 16, UI.TINTA);
            fr.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            sec.addView(traducible(fr));
            UI.margen(fr, this, 0, 10, 0, 8);
        }
        if (q.r != null) {
            // Formulario: se escribe la respuesta.
            final EditText e = UI.campo(this, "Escribe la respuesta");
            e.setText(respTxt[ti][k] == null ? "" : respTxt[ti][k]);
            e.setEnabled(!entregado);
            if (entregado) e.setBackground(UI.borde(bien(ti, k) ? UI.VERDE_SUAVE : UI.ROJO_SUAVE, bien(ti, k) ? UI.VERDE : UI.ROJO, 10, this));
            e.addTextChangedListener(new TextWatcher() {
                @Override public void beforeTextChanged(CharSequence s, int a, int b, int d) { }
                @Override public void onTextChanged(CharSequence s, int a, int b, int d) { }
                @Override public void afterTextChanged(Editable s) { respTxt[ti][k] = s.toString(); }
            });
            sec.addView(e, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            e.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            if (entregado) {
                TextView ex = UI.texto(this, "Respuesta: " + q.r[0] + (q.exp == null || q.exp.isEmpty() ? "" : ". " + q.exp), 13.5f, UI.GRIS);
                ex.setPadding(UI.dp(this, 12), UI.dp(this, 8), UI.dp(this, 12), UI.dp(this, 8));
                ex.setBackground(UI.redondo(UI.PAPEL, 8, this));
                sec.addView(ex, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                UI.margen(ex, this, 0, 8, 0, 0);
                ex.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            }
            return;
        }
        boolean dibujos = q.img && t.bilder == null;
        boolean letras = true;   // a, b, c… X: fichas pequeñas en fila, como en la hoja de respuestas
        for (String x : q.o) if (x.length() > 2) letras = false;
        // Richtig / Falsch y otras dos opciones cortas: una al lado de la otra. Dos opciones largas llevan a y b, como dice la consigna.
        boolean par = q.o.length == 2 && !letras && Math.max(q.o[0].length(), q.o[1].length()) <= 12 && !(q.o[0] + q.o[1]).contains("\n");
        boolean conLetra = !letras && !par;
        int porFila = porFila(q.o.length);
        LinearLayout fila = null;
        for (int o = 0; o < q.o.length; o++) {
            final int op = o;
            int fondo = UI.BLANCO, borde = UI.BORDE;
            if (entregado) {
                if (o == q.c) { fondo = UI.VERDE_SUAVE; borde = UI.VERDE; }
                else if (o == resp[ti][k]) { fondo = UI.ROJO_SUAVE; borde = UI.ROJO; }
            } else if (o == resp[ti][k]) { fondo = UI.AZUL_SUAVE; borde = UI.AZUL; }
            // La elegida se tiene que ver de un vistazo: relleno azul entero (antes, solo un borde fino).
            final boolean elegida = !entregado && o == resp[ti][k];
            final boolean tuya = entregado && o == resp[ti][k];
            View.OnClickListener al = entregado ? null : new View.OnClickListener() {
                @Override public void onClick(View v) { resp[ti][k] = op; pintaSinSaltar(); }
            };
            if (ancha && !dibujos) {
                // Como en el examen digital: un círculo que se marca y el texto al lado, sin recuadros.
                boolean buena = entregado && o == q.c, mala = tuya && !buena;
                int color = buena ? UI.VERDE : mala ? UI.ROJO : elegida ? UI.AZUL : UI.GRIS;
                LinearLayout f = UI.fila(this);
                f.setGravity(Gravity.TOP);
                f.setPadding(UI.dp(this, letras ? 6 : 24), UI.dp(this, 7), UI.dp(this, letras ? 16 : 10), UI.dp(this, 7));
                View c = UI.circulo(this, color, elegida || tuya);
                LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(UI.dp(this, 18), UI.dp(this, 18));
                lc.topMargin = Math.round(UI.dp(this, 4) * UI.ESCALA);
                f.addView(c, lc);
                TextView v = UI.texto(this, (conLetra ? (char) ('a' + o) + "   " : "") + q.o[o], 16, buena || mala ? color : UI.TINTA);
                f.addView(v, letras ? new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT) : UI.lpPeso(1));
                UI.margen(v, this, letras ? 7 : 10, 0, 0, 0);
                if (al != null) { UI.pulsable(f); f.setOnClickListener(al); }
                if (prueba && !letras) { if (al != null) v.setOnClickListener(al); Prueba.traducibleLargo(this, v, voz); }
                if (letras) {
                    if (fila == null || fila.getChildCount() == 8) {
                        fila = UI.fila(this);
                        sec.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                        UI.margen(fila, this, 18, 0, 0, 0);
                    }
                    fila.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                } else sec.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            } else if (dibujos) {
                // Opciones con dibujo: fichas en fila con la letra y el dibujo.
                if (fila == null || fila.getChildCount() == 4) {
                    fila = UI.fila(this);
                    sec.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                    UI.margen(fila, this, 0, 6, 0, 0);
                    fila.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
                }
                String letra = t.bilder != null ? q.o[o] : String.valueOf((char) ('a' + o));
                String dibujo = t.bilder != null ? (q.o[o].length() == 1 && q.o[o].charAt(0) >= 'a' && q.o[o].charAt(0) - 'a' < t.bilder.length ? t.bilder[q.o[o].charAt(0) - 'a'] : "") : q.o[o];
                boolean soloTexto = dibujo.isEmpty() || Character.isLetterOrDigit(dibujo.charAt(0));
                LinearLayout f = UI.columna(this);
                f.setGravity(Gravity.CENTER);
                f.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 8));
                f.setBackground(grueso(fondo, borde, elegida || tuya || (entregado && o == q.c)));
                TextView lt = UI.texto(this, (elegida || tuya ? "● " : "") + letra, 13, elegida ? UI.AZUL : UI.GRIS);
                if (elegida) lt.setTypeface(Typeface.DEFAULT_BOLD);
                f.addView(lt);
                if (soloTexto) {
                    TextView d = UI.texto(this, dibujo, 15, UI.TINTA);
                    d.setGravity(Gravity.CENTER);
                    f.addView(d);
                } else f.addView(dibujo(dibujo));
                if (al != null) { UI.pulsable(f); f.setOnClickListener(al); }
                LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
                if (fila.getChildCount() > 0) lp.leftMargin = UI.dp(this, 8);
                fila.addView(f, lp);
            } else {
                String marca = elegida ? "✓  " : tuya && o != q.c ? "✗  " : entregado && o == q.c ? "✓  " : "";
                TextView v = UI.texto(this, "", 15, elegida ? UI.BLANCO : UI.TINTA);
                if (elegida) v.setTypeface(Typeface.DEFAULT_BOLD);
                FormatoExamen.colgado(v, (letras ? "" : marca) + (conLetra ? (char) ('a' + o) + "   " : ""), q.o[o]);
                int lado = letras ? 0 : UI.dp(this, 14);
                v.setPadding(lado, UI.dp(this, 11), lado, UI.dp(this, 11));
                if (elegida) v.setBackground(UI.redondo(UI.AZUL, 10, this));
                else v.setBackground(grueso(fondo, borde, tuya || (entregado && o == q.c)));
                if (al != null) { UI.pulsable(v); v.setOnClickListener(al); }
                if (prueba && !letras && !par) Prueba.traducibleLargo(this, v, voz);
                if (letras || par) {
                    if (fila == null || fila.getChildCount() == porFila) {
                        fila = UI.fila(this);
                        sec.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                        UI.margen(fila, this, 0, 6, 0, 0);
                        fila.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
                    }
                    v.setGravity(Gravity.CENTER);
                    LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
                    if (fila.getChildCount() > 0) lp.leftMargin = UI.dp(this, 6);
                    fila.addView(v, lp);
                    // La última fila, con huecos vacíos: todas las casillas miden lo mismo.
                    if (o == q.o.length - 1) while (fila.getChildCount() < porFila) {
                        LinearLayout.LayoutParams lh = new LinearLayout.LayoutParams(0, 1, 1f);
                        lh.leftMargin = UI.dp(this, 6);
                        fila.addView(new View(this), lh);
                    }
                } else {
                    sec.addView(v, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                    UI.margen(v, this, 0, 6, 0, 0);
                    v.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
                }
            }
        }
        if (entregado && q.exp != null && !q.exp.isEmpty()) {
            TextView e = UI.texto(this, q.exp, 13.5f, UI.GRIS);
            e.setPadding(UI.dp(this, 12), UI.dp(this, 8), UI.dp(this, 12), UI.dp(this, 8));
            e.setBackground(UI.redondo(UI.PAPEL, 8, this));
            sec.addView(e, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(e, this, 0, 8, 0, 0);
            e.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
    }

    /** Casillas de letras por fila, para que las filas queden parejas: 8 en 4 + 4, 10 en 5 + 5, 13 en 7 + 6, 15 en 5 + 5 + 5. */
    static int porFila(int n) { return n <= 7 ? n : n == 8 ? 4 : n <= 10 ? 5 : n <= 12 ? 6 : n <= 14 ? 7 : 5; }

    /** Fondo de una opción; con borde de 2 dp para la elegida y la correcta, 1 dp para las demás. */
    android.graphics.drawable.GradientDrawable grueso(int fondo, int borde, boolean marcada) {
        android.graphics.drawable.GradientDrawable g = UI.redondo(fondo, 10, this);
        g.setStroke(UI.dp(this, marcada ? 2 : 1), borde);
        return g;
    }

    /** Separa "🍎🍌 Äpfel" en los dibujos (emojis del JSON) y el texto. */
    static List<String> emojis(String s, StringBuilder resto) {
        List<String> out = new ArrayList<>();
        StringBuilder k = null;
        boolean une = false;
        for (int i = 0; i < s.length(); ) {
            int cp = s.codePointAt(i);
            i += Character.charCount(cp);
            if (cp == 0xFE0F) continue;
            if (cp == 0x200D) { une = true; continue; }
            boolean pict = cp >= 0x2190 && !Character.isLetterOrDigit(cp) && cp != 0x2013 && cp != 0x2014;
            if (pict) {
                if (une && k != null) k.append('_').append(Integer.toHexString(cp));
                else { k = new StringBuilder(Integer.toHexString(cp)); out.add(null); }
                out.set(out.size() - 1, k.toString());
            } else { resto.appendCodePoint(cp); k = null; }
            une = false;
        }
        return out;
    }

    /** Texto de una opción sin los emojis (para el Beispiel y la transcripción). */
    static String rotulo(String s) { StringBuilder r = new StringBuilder(); emojis(s, r); return r.toString().trim(); }

    /** Dibujo de línea en blanco y negro (res/drawable/dib_<código>.png), sobre papel, con su rótulo debajo si lo hay. */
    /** Dibujo de examen (res/drawable/dib_<código>.png) en un recuadro de tinta, como en la hoja del examen; debajo, el texto si lo hay. */
    View dibujo(String s) {
        StringBuilder resto = new StringBuilder();
        List<String> ks = emojis(s, resto);
        LinearLayout c = UI.columna(this);
        c.setGravity(Gravity.CENTER);
        List<Integer> ids = new ArrayList<>();
        if (ks.size() > 1) {
            int id = getResources().getIdentifier("dib_" + android.text.TextUtils.join("_", ks), "drawable", getPackageName());
            if (id != 0) ids.add(id);
        }
        if (ids.isEmpty()) for (String k : ks) {
            int id = getResources().getIdentifier("dib_" + k, "drawable", getPackageName());
            if (id != 0) ids.add(id);
            else c.addView(UI.texto(this, new String(Character.toChars(Integer.parseInt(k.split("_")[0], 16))), 28, UI.TINTA));
        }
        for (int id : ids) {
            android.widget.ImageView iv = new android.widget.ImageView(this);
            iv.setImageResource(id);
            iv.setAdjustViewBounds(true);
            iv.setScaleType(android.widget.ImageView.ScaleType.FIT_CENTER);
            int p = UI.dp(this, 1);
            iv.setPadding(p, p, p, p);
            iv.setBackground(UI.borde(0xFFFFFFFF, 0xFF1A1A1A, 2, this));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            lp.topMargin = UI.dp(this, 4);
            c.addView(iv, lp);
        }
        String txt = resto.toString().trim();
        if (!txt.isEmpty()) {
            TextView t = UI.texto(this, txt, 13, UI.TINTA);
            t.setGravity(Gravity.CENTER);
            c.addView(t);
            UI.margen(t, this, 0, 4, 0, 0);
        }
        return c;
    }

    View beispiel(Examen.Teil t) {
        Examen.Item q = t.beispiel;
        String sol = q.r != null ? q.r[0] : q.o != null && q.c < q.o.length ? q.o[q.c] : "";
        if (t.bilder != null && sol.length() == 1 && sol.charAt(0) - 'a' < t.bilder.length) sol = sol + "  " + rotulo(t.bilder[sol.charAt(0) - 'a']);
        else if (q.o != null && q.o.length == 3) sol = (char) ('a' + q.c) + "   " + (rotulo(sol).isEmpty() ? sol : rotulo(sol));
        else if (!rotulo(sol).isEmpty()) sol = rotulo(sol);
        String pr = q.p.matches("\\(0\\)|Lücke 0") ? "Lücke" : q.p;
        if (ancha) pr = q.p;
        TextView v = UI.texto(this, "Beispiel\n0   " + pr + "\n→ " + sol, 14, UI.GRIS);
        if (!ancha) {
            android.text.SpannableStringBuilder b = new android.text.SpannableStringBuilder("Beispiel\n");
            FormatoExamen.negrita(b, 0, 8);
            String[] ls = {"0   ", pr, "→   ", sol};
            for (int i = 0; i < 4; i += 2) {
                int a = b.length(), w = FormatoExamen.mide(v, ls[i]);
                b.append(ls[i]).append(ls[i + 1].replaceAll("\\n+", "\n"));
                for (int k = a; k < b.length(); ) { int z = k; while (z < b.length() && b.charAt(z) != '\n') z++; if (z > k) FormatoExamen.sangria(b, k, z, k == a ? 0 : w, w); k = z + 1; }
                if (i == 0) b.append("\n");
            }
            v.setText(b);
        }
        traducible(v);
        v.setPadding(UI.dp(this, 14), UI.dp(this, 10), UI.dp(this, 14), UI.dp(this, 10));
        v.setBackground(UI.borde(UI.BLANCO, UI.LINEA, 10, this));
        v.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ((LinearLayout.LayoutParams) v.getLayoutParams()).topMargin = UI.dp(this, 14);
        return v;
    }

    View rejilla(String[] bilder) {
        LinearLayout col = UI.columna(this);
        LinearLayout fila = null;
        for (int i = 0; i < bilder.length; i++) {
            if (i % 3 == 0) {
                fila = UI.fila(this);
                col.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                UI.margen(fila, this, 0, 8, 0, 0);
                fila.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            }
            LinearLayout f = UI.columna(this);
            f.setGravity(Gravity.CENTER);
            f.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 8));
            f.setBackground(UI.borde(UI.PAPEL, UI.LINEA, 10, this));
            f.addView(UI.texto(this, String.valueOf((char) ('a' + i)), 13, UI.GRIS));
            f.addView(dibujo(bilder[i]));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
            if (i % 3 > 0) lp.leftMargin = UI.dp(this, 8);
            fila.addView(f, lp);
        }
        col.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ((LinearLayout.LayoutParams) col.getLayoutParams()).topMargin = UI.dp(this, 6);
        return col;
    }

    void pintaEscribir(LinearLayout sec, Examen.Teil t, final int ti) {
        final Examen.Escribir w = t.escribir;
        if (w.puntos != null && !ancha) sec.addView(puntos(w));
        if (w.min > 0) {
            TextView pal = UI.texto(this, "Schreiben Sie " + w.min + "–" + w.max + " Wörter.", 13.5f, UI.GRIS);
            sec.addView(pal);
            UI.margen(pal, this, 0, 8, 0, 0);
        }
        final EditText e = new EditText(this);
        e.setTextSize(15 * UI.ESCALA);
        e.setTextColor(UI.TINTA);
        e.setHintTextColor(UI.GRIS);
        e.setHint("Escribe aquí…");
        e.setGravity(Gravity.TOP | Gravity.START);
        // En el ordenador, mientras se escribe, el papel llega casi hasta abajo de la ventana.
        if (ancha && !entregado) e.setMinimumHeight(Math.max(UI.dp(this, 200), getResources().getDisplayMetrics().heightPixels - UI.dp(this, 330)));
        else e.setMinLines(w.max > 0 && w.max <= 40 ? 5 : 9);
        e.setInputType(android.text.InputType.TYPE_CLASS_TEXT | android.text.InputType.TYPE_TEXT_FLAG_MULTI_LINE | android.text.InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        e.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this));
        e.setPadding(UI.dp(this, 12), UI.dp(this, 12), UI.dp(this, 12), UI.dp(this, 12));
        e.setText(escrito[ti]);
        e.setEnabled(!entregado);
        sec.addView(e, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(e, this, 0, 10, 0, 0);
        e.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        final TextView cuenta = UI.texto(this, "", 13, UI.GRIS);
        cuenta.setGravity(Gravity.END);
        sec.addView(cuenta, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(cuenta, this, 0, 6, 0, 0);
        cuenta.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        final Runnable cuenta2 = new Runnable() { @Override public void run() {
            int n = Examen.palabras(escrito[ti]);
            cuenta.setText(n + (n == 1 ? " palabra" : " palabras"));
            cuenta.setTextColor(w.min == 0 || n == 0 ? UI.GRIS : n >= w.min && n <= w.max ? UI.VERDE : UI.NARANJA);
        } };
        cuenta2.run();
        e.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void onTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void afterTextChanged(Editable s) {
                escrito[ti] = s.toString();
                aj.pon("exTexto_" + m.id + "_" + ti, escrito[ti]);
                cuenta2.run();
            }
        });
        if (!entregado) {
            final org.json.JSONObject antes = Corrector.guardada(this, m.id, ti);
            if (antes != null) {
                TextView v = UI.negrita(this, "Ver tu última corrección", 14, UI.VERDE);
                v.setPadding(0, UI.dp(this, 8), 0, UI.dp(this, 8));
                UI.pulsable(v);
                v.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) {
                    Hoja h = new Hoja(ExamenActivity.this, null);
                    Corrector.pinta(ExamenActivity.this, h.cuerpo, antes);
                    h.muestra();
                } });
                sec.addView(v);
            }
            return;
        }
        if (corregido[ti] != null) Corrector.pinta(this, sec, corregido[ti]);
        else if (corrigiendo && !escrito[ti].trim().isEmpty()) sec.addView(cargando());
        TextView tm = UI.titulo(this, "Respuesta modelo");
        sec.addView(tm);
        UI.margen(tm, this, 0, 20, 0, 8);
        sec.addView(caja(w.modelo + "\n\n(" + Examen.palabras(w.modelo) + " palabras)"));
        if (w.revision == null || corregido[ti] != null || corrigiendo) return;   // la lista es para corregirse uno mismo
        TextView tr = UI.titulo(this, "Revisa tu texto");
        sec.addView(tr);
        UI.margen(tr, this, 0, 20, 0, 4);
        for (int i = 0; i < w.revision.length; i++) {
            final int k = i;
            LinearLayout f = UI.fila(this);
            f.setPadding(0, UI.dp(this, 10), 0, UI.dp(this, 10));
            TextView marca = UI.negrita(this, revisado[ti][i] ? "✓" : "", 14, UI.BLANCO);
            marca.setGravity(Gravity.CENTER);
            marca.setBackground(revisado[ti][i] ? UI.redondo(UI.VERDE, 6, this) : UI.borde(UI.BLANCO, UI.BORDE, 6, this));
            f.addView(marca, new LinearLayout.LayoutParams(UI.dp(this, 22), UI.dp(this, 22)));
            TextView tx = UI.texto(this, w.revision[i], 15, UI.TINTA);
            f.addView(tx, UI.lpPeso(1));
            UI.margen(tx, this, 12, 0, 0, 0);
            if (!guardado) {
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { revisado[ti][k] = !revisado[ti][k]; pintaSinSaltar(); } });
            }
            sec.addView(f);
        }
    }

    void pintaAbajo() {
        abajo.removeAllViews();
        if (!entregado) {
            int total = m.numItems(), hechas = 0;
            for (int ti = 0; ti < resp.length; ti++) for (int k = 0; k < resp[ti].length; k++) if (contestada(ti, k)) hechas++;
            if (total > 0) {
                TextView p = UI.texto(this, hechas + " de " + total + " respondidas", 13, UI.GRIS);
                p.setGravity(Gravity.CENTER);
                abajo.addView(p);
                UI.margen(p, this, 0, 0, 0, 8);
            }
            TextView b = UI.boton(this, "Entregar", total == 0 || hechas == total);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { confirmaEntrega(); } });
            ancho(b);
            return;
        }
        if (corrigiendo) {
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER);
            f.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 12));
            android.widget.ProgressBar pb = new android.widget.ProgressBar(this);
            pb.setIndeterminateTintList(android.content.res.ColorStateList.valueOf(UI.VERDE));
            f.addView(pb, new LinearLayout.LayoutParams(UI.dp(this, 22), UI.dp(this, 22)));
            tCorr = UI.texto(this, "", 15, UI.TINTA);
            f.addView(tCorr);
            UI.margen(tCorr, this, 12, 0, 0, 0);
            abajo.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            abajo.removeCallbacks(segundos);
            segundos.run();
            return;
        }
        if (m.escribir() && !guardado) {
            boolean hayTexto = hayTexto();
            if (falloCorr != null) {
                TextView p = UI.texto(this, falloCorr, 14, UI.ROJO);
                p.setGravity(Gravity.CENTER);
                ancho(p);
                UI.margen(p, this, 0, 0, 0, 10);
            }
            if (hayTexto) {
                TextView g = UI.boton(this, falloCorr != null ? "Volver a intentarlo" : "Corregir con Gemini", true);
                g.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    if (falloClave || Corrector.clave(ExamenActivity.this).isEmpty())
                        Corrector.pideClave(ExamenActivity.this, new Runnable() { @Override public void run() { if (!Corrector.clave(ExamenActivity.this).isEmpty()) corrige(); } });
                    else corrige();
                } });
                ancho(g);
            }
            TextView b = UI.boton(this, "Guardar autoevaluación", !hayTexto);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                // Autoevaluación de los textos y, si hay formulario, sus respuestas corregidas.
                int si = correctas(), n = m.numItems();
                for (boolean[] r : revisado) if (r != null) for (boolean x : r) { n++; if (x) si++; }
                apunta(Math.round(100f * si / Math.max(1, n)));
                pintaSinSaltar();
            } });
            ancho(b);
            if (hayTexto) UI.margen(b, this, 0, 8, 0, 0);
            return;
        }
        int pct = resultados.isEmpty() ? 0 : resultados.get(resultados.size() - 1)[0];
        boolean ok = tipo == null || pct >= tipo.aprobado;
        String detalle = m.escribir() ? (todoCorregido() ? "Nota orientativa: " : "Autoevaluación: ") + pct + " %" : correctas() + " de " + m.numItems() + " correctas · " + pct + " %";
        // Solo Goethe B1, B2 y C1 aprueban módulo a módulo; en los demás decide el examen entero.
        String fallo = Examen.modular(m.examen, m.nivel) ? (ok ? " · aprobado" : " · no aprobado") : "";
        TextView r = UI.negrita(this, detalle + fallo, 15, ok ? UI.VERDE : UI.ROJO);
        r.setGravity(Gravity.CENTER);
        abajo.addView(r);
        UI.margen(r, this, 0, 0, 0, 10);
        boolean hayMas = pos + 1 < ids.size();
        TextView b = UI.boton(this, hayMas ? "Siguiente módulo" : ids.size() > 1 ? "Ver resultado" : "Hecho", true);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            if (pos + 1 < ids.size()) { pos++; abre(); }
            else if (ids.size() > 1) resumen();
            else finish();
        } });
        ancho(b);
        if (ids.size() == 1) {
            TextView rep = UI.boton(this, "Repetir", false);
            rep.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { abre(); } });
            // Los dos en una fila, para no quitarle sitio a la corrección.
            abajo.removeView(b);
            LinearLayout f = UI.fila(this);
            f.addView(rep, UI.lpPeso(1));
            f.addView(b, UI.lpPeso(1));
            UI.margen(b, this, 10, 0, 0, 0);
            abajo.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
    }

    boolean bien(int ti, int k) {
        Examen.Item q = m.teile.get(ti).items.get(k);
        return q.r != null ? q.vale(respTxt[ti][k]) : resp[ti][k] == q.c;
    }

    boolean contestada(int ti, int k) {
        return m.teile.get(ti).items.get(k).r != null ? respTxt[ti][k] != null && !respTxt[ti][k].trim().isEmpty() : resp[ti][k] >= 0;
    }

    int correctas() {
        int a = 0;
        for (int ti = 0; ti < m.teile.size(); ti++)
            for (int k = 0; k < m.teile.get(ti).items.size(); k++) if (bien(ti, k)) a++;
        return a;
    }

    /** Porcentaje de los puntos: en telc cada Teil vale lo que en el examen oficial. */
    int notaTest() {
        float tiene = 0, max = 0;
        for (int ti = 0; ti < m.teile.size(); ti++) {
            float v = Examen.valor(m, ti);
            for (int k = 0; k < m.teile.get(ti).items.size(); k++) { max += v; if (bien(ti, k)) tiene += v; }
        }
        return Math.round(100f * tiene / Math.max(1, max));
    }

    void confirmaEntrega() {
        int total = m.numItems(), hechas = 0;
        for (int ti = 0; ti < resp.length; ti++) for (int k = 0; k < resp[ti].length; k++) if (contestada(ti, k)) hechas++;
        if (total > 0 && hechas < total)
            Hoja.confirma(this, "¿Entregar ya?", "Te faltan " + (total - hechas) + " respuestas. Las que dejes en blanco cuentan como fallo.", "Entregar", false,
                    new Runnable() { @Override public void run() { entrega(); } });
        else entrega();
    }

    void entrega() {
        if (entregado) return;
        entregado = true;
        if (!m.escribir()) visto = 0;   // la corrección se lee desde el principio
        calla();
        tReloj.removeCallbacks(reloj);
        long usado = Math.max(0, m.minutos * 60L - Math.max(0, fin - System.currentTimeMillis()) / 1000);
        tReloj.setText(usado / 60 + " min");
        tReloj.setTextColor(UI.GRIS);
        if (!m.escribir()) apunta(notaTest());
        if (hayTexto() && !Corrector.clave(this).isEmpty()) { corrige(); return; }
        pinta();
        scroll.post(new Runnable() { @Override public void run() { scroll.smoothScrollTo(0, 0); } });
    }

    // ------------------------------------------------------------------ corrección con Gemini

    boolean falloClave;

    /** Cuenta los segundos mientras Gemini corrige. */
    final Runnable segundos = new Runnable() { @Override public void run() {
        if (!corrigiendo || !UI.viva(ExamenActivity.this)) return;
        long s = (android.os.SystemClock.elapsedRealtime() - corrDesde) / 1000;
        int van = 0, total = 0;
        for (int ti = 0; ti < escrito.length; ti++)
            if (m.teile.get(ti).escribir != null && !escrito[ti].trim().isEmpty()) { total++; if (corregido[ti] != null) van++; }
        tCorr.setText((s >= 45 ? "Está tardando más de lo normal…" : total > 1 ? "Corrigiendo texto " + Math.min(total, van + 1) + " de " + total + "…" : "Corrigiendo tu texto…") + "  " + s + " s");
        abajo.postDelayed(this, 1000);
    } };

    /** Hueco de la corrección mientras llega: renglones grises que laten. */
    View cargando() {
        LinearLayout c = UI.columna(this);
        TextView t = UI.titulo(this, "Corrección");
        c.addView(t);
        UI.margen(t, this, 0, 22, 0, 12);
        float[] largo = {0.4f, 1f, 0.92f, 0.65f};
        for (int i = 0; i < largo.length; i++) {
            LinearLayout f = UI.fila(this);
            View v = new View(this);
            v.setBackground(UI.redondo(UI.LINEA, 4, this));
            f.addView(v, new LinearLayout.LayoutParams(0, UI.dp(this, i == 0 ? 18 : 12), largo[i]));
            if (largo[i] < 1) f.addView(new View(this), new LinearLayout.LayoutParams(0, 1, 1 - largo[i]));
            c.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(f, this, 0, i == 0 ? 0 : 12, 0, 0);
            android.view.animation.AlphaAnimation an = new android.view.animation.AlphaAnimation(1f, 0.35f);
            an.setDuration(800);
            an.setStartOffset(i * 120);
            an.setRepeatMode(android.view.animation.Animation.REVERSE);
            an.setRepeatCount(android.view.animation.Animation.INFINITE);
            v.startAnimation(an);
        }
        c.setTag("cargando");
        return c;
    }

    /** Baja hasta donde va a salir la corrección. */
    void bajaACorreccion() {
        scroll.post(new Runnable() { @Override public void run() {
            View c = contenido.findViewWithTag("cargando");
            if (c == null) { scroll.smoothScrollTo(0, 0); return; }   // ya estaba corregido
            android.graphics.Rect q = new android.graphics.Rect(0, 0, c.getWidth(), c.getHeight());
            contenido.offsetDescendantRectToMyCoords(c, q);
            // Un tercio de pantalla por encima, para seguir viendo el final del texto propio.
            scroll.smoothScrollTo(0, Math.max(0, q.top - scroll.getHeight() / 3));
        } });
    }

    boolean hayTexto() {
        for (int ti = 0; ti < escrito.length; ti++) if (m.teile.get(ti).escribir != null && !escrito[ti].trim().isEmpty()) return true;
        return false;
    }

    /** Todos los textos escritos tienen corrección (los Teile en blanco no se mandan: cuentan 0). */
    boolean todoCorregido() {
        if (!hayTexto()) return false;
        for (int ti = 0; ti < escrito.length; ti++)
            if (m.teile.get(ti).escribir != null && !escrito[ti].trim().isEmpty() && corregido[ti] == null) return false;
        return true;
    }

    /** Corrige los Teile que falten, uno detrás de otro, y al acabar apunta la nota. */
    void corrige() {
        if (corrigiendo || guardado) return;
        corrigiendo = true;
        corrDesde = android.os.SystemClock.elapsedRealtime();
        falloCorr = null;
        falloClave = false;
        final Examen.Modelo mo = m;
        final int tu = turno;
        final String[] textos = escrito.clone();
        final boolean[] hecho = new boolean[textos.length];
        for (int ti = 0; ti < textos.length; ti++) {
            hecho[ti] = corregido[ti] != null || mo.teile.get(ti).escribir == null || textos[ti].trim().isEmpty();
            if (hecho[ti]) continue;
            // Mismo texto que la última vez: vale la corrección guardada, sin gastar otra petición.
            org.json.JSONObject g = Corrector.guardada(this, mo.id, ti);
            if (Corrector.vale(g, textos[ti])) { corregido[ti] = g; hecho[ti] = true; }
        }
        pintaSinSaltar();
        bajaACorreccion();
        final android.content.Context app = getApplicationContext();
        new Thread(new Runnable() { @Override public void run() {
            Corrector.Fallo mal = null;
            for (int ti = 0; ti < textos.length && mal == null; ti++) {
                if (hecho[ti]) continue;
                try {
                    final org.json.JSONObject c = Corrector.corrige(app, mo, ti, textos[ti]);
                    final int k = ti;
                    runOnUiThread(new Runnable() { @Override public void run() {
                        if (tu != turno || !UI.viva(ExamenActivity.this)) return;
                        corregido[k] = c;
                        pintaSinSaltar();
                    } });
                } catch (Corrector.Fallo e) {
                    mal = e;
                } catch (RuntimeException e) {
                    android.util.Log.e("Memo", "corregir", e);
                    mal = new Corrector.Fallo("No se ha podido corregir el texto. Prueba otra vez.", false, false);
                }
            }
            final Corrector.Fallo f = mal;
            runOnUiThread(new Runnable() { @Override public void run() {
                if (tu != turno || !UI.viva(ExamenActivity.this)) return;
                corrigiendo = false;
                if (f != null) { falloCorr = f.getMessage(); falloClave = f.clave; }
                else apunta(notaCorregida());
                pintaSinSaltar();
            } });
        } }, "memo-corrector").start();
    }

    /** Porcentaje de los puntos del módulo: los textos según su baremo y los formularios a punto por hueco. */
    int notaCorregida() {
        double tiene = 0, max = 0;
        for (int ti = 0; ti < m.teile.size(); ti++) {
            Examen.Teil t = m.teile.get(ti);
            if (t.escribir != null) {
                if (corregido[ti] != null) { double[] p = Corrector.puntos(corregido[ti]); tiene += p[0]; max += p[1]; }
                else max += Baremo.de(m, m.practica && m.teil > 0 ? m.teil : ti + 1, t.escribir).maximo();   // en blanco
            }
            for (int k = 0; k < t.items.size(); k++) { max++; if (bien(ti, k)) tiene++; }
        }
        return (int) Math.round(100 * tiene / Math.max(1, max));
    }

    void apunta(int pct) {
        guardado = true;
        Examen.guarda(aj, m.id, pct);
        resultados.add(new int[]{pct});
    }

    void resumen() {
        calla();
        tTitulo.setText("Examen completo");
        if (!ancha) tSub.setText((tipo == null ? "" : corto(tipo.nombre) + " ") + m.nivel);
        tPrueba.setVisibility(View.GONE);
        tReloj.setText("");
        pestanas.removeAllViews();
        if (ancha) { for (View v : new View[]{enunciado, scrollIzq, pieEx}) v.setVisibility(View.GONE); abajo.setVisibility(View.VISIBLE); }
        contenido.removeAllViews();
        abajo.removeAllViews();
        TextView t = UI.negrita(this, "Resultado", 22, UI.TINTA);
        contenido.addView(t);
        UI.margen(t, this, 0, 16, 0, 12);
        int suma = 0;
        for (int i = 0; i < ids.size() && i < resultados.size(); i++) {
            Examen.Modelo s = Examen.modelo(ids.get(i));
            Examen.Modulo mo = Examen.modulo(s.examen, s.nivel, s.modulo);
            int pct = resultados.get(i)[0];
            suma += pct;
            LinearLayout f = UI.fila(this);
            f.setPadding(0, UI.dp(this, 14), 0, UI.dp(this, 14));
            LinearLayout iz = UI.columna(this);
            iz.addView(UI.texto(this, mo == null ? s.modulo : mo.nombre, 16, UI.TINTA));
            iz.addView(UI.texto(this, s.titulo, 13, UI.GRIS));
            f.addView(iz, UI.lpPeso(1));
            f.addView(UI.negrita(this, pct + " %", 15, tipo == null || pct >= tipo.aprobado ? UI.VERDE : UI.ROJO));
            contenido.addView(f);
            contenido.addView(UI.linea(this));
        }
        if (!resultados.isEmpty()) {
            int media = Math.round(suma / (float) resultados.size());
            Examen.Modelo s = Examen.modelo(ids.get(0));
            String fin;
            if (Examen.modular(s.examen, s.nivel)) fin = "Media: " + media + " %. Cada módulo se aprueba por separado, con un " + (tipo == null ? 60 : tipo.aprobado) + " %.";
            else {
                List<String> mods = new ArrayList<>();
                List<Integer> pcts = new ArrayList<>();
                for (int i = 0; i < ids.size() && i < resultados.size(); i++) { mods.add(Examen.modelo(ids.get(i)).modulo); pcts.add(resultados.get(i)[0]); }
                Examen.Conjunto c = Examen.conjunto(s.examen, s.nivel, mods, pcts);
                boolean todos = Examen.nivelCompleto(s.examen, s.nivel, mods);
                if (todos) contenido.addView(UI.negrita(this, c.ok ? "Escrito aprobado" : "Escrito no aprobado", 16, c.ok ? UI.VERDE : UI.ROJO));
                fin = todos ? c.texto : "Media: " + media + " %. Este examen se aprueba por el conjunto de todas las partes.";
            }
            TextView r = UI.texto(this, fin, 14, UI.GRIS);
            contenido.addView(r);
            UI.margen(r, this, 0, 14, 0, 0);
        }
        TextView b = UI.boton(this, "Hecho", true);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        ancho(b);
    }

    void salir() {
        if (entregado || m == null) { finish(); return; }
        Hoja.confirma(this, "¿Salir del examen?", "Se perderán las respuestas de este módulo.", "Salir", true, new Runnable() { @Override public void run() { finish(); } });
    }

    @Override public void onBackPressed() { salir(); }

    // ------------------------------------------------------------------ audio

    boolean hayAudio() {
        for (Examen.Teil t : m.teile) { if (t.audio != null) return true; for (Examen.Item q : t.items) if (q.audio != null) return true; }
        return false;
    }

    String transcripcion() {
        StringBuilder sb = new StringBuilder();
        for (Examen.Teil t : m.teile) {
            List<Examen.Audio> l = new ArrayList<>();
            if (t.audio != null) l.add(t.audio);
            for (Examen.Item q : t.items) if (q.audio != null) l.add(q.audio);
            for (Examen.Audio a : l) {
                if (sb.length() > 0) sb.append("\n\n");
                sb.append(t.titulo).append(a.titulo != null ? " · " + a.titulo : "").append('\n');
                for (String[] x : a.lineas) {
                    boolean dialogo = a.lineas.size() > 1;
                    sb.append(dialogo ? (x[0].startsWith("F") ? "Mujer: " : x[0].startsWith("M") ? "Hombre: " : "") : "").append(x[1]).append('\n');
                }
            }
        }
        return sb.toString().trim();
    }

    boolean pausado;                       // el audio de «sonando» está en pausa
    View barraAudio;                       // barra y tiempo del audio que suena
    TextView tiempoAudio;
    final Runnable ticAudio = new Runnable() { @Override public void run() {
        if (sonando == null || reproductor == null || pausado || barraAudio == null) return;
        int ms = reproductor.getCurrentPosition();
        tiempoAudio.setText(tiempos(sonando, ms));
        barraAudio.invalidate();
        barraAudio.postDelayed(this, 250);
    } };

    static String minutos(int ms) { return ms / 60000 + ":" + String.format(Locale.ROOT, "%02d", ms / 1000 % 60); }

    String tiempos(String id, int ms) {
        int d = Hoeren.dura(this, id);
        return d <= 0 ? "" : ms < 0 ? minutos(d) : minutos(Math.min(ms, d)) + " / " + minutos(d);
    }

    /** El audio como en un reproductor: el mando, el nombre con las escuchas, el tiempo y por dónde va. En el ordenador, el botón de siempre. */
    View botonAudio(final Examen.Audio a) {
        if (ancha) return botonAncho(a);
        final int usadas = oidas.containsKey(a.id) ? oidas.get(a.id) : 0, quedan = a.veces - usadas;
        final boolean mio = a.id.equals(sonando), graba = mio && reproductor != null, suena = mio && !pausado;
        final boolean gastado = !entregado && quedan <= 0 && !mio;
        final int dura = Hoeren.dura(this, a.id);
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        final int color = gastado ? UI.LINEA : UI.ACENTO, dentro = gastado ? UI.GRIS : UI.azul && !UI.suizo ? android.graphics.Color.parseColor("#0B2E1C") : android.graphics.Color.WHITE;
        View mando = new View(this) {
            final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas c) {
                float w = getWidth(), h = getHeight(), x = w / 2, y = h / 2, u = w / 44f;
                p.setColor(color);
                c.drawCircle(x, y, w / 2, p);
                p.setColor(dentro);
                if (suena && graba && !Plataforma.ORDENADOR) {          // pausa
                    c.drawRect(x - 7 * u, y - 8 * u, x - 2.5f * u, y + 8 * u, p);
                    c.drawRect(x + 2.5f * u, y - 8 * u, x + 7 * u, y + 8 * u, p);
                } else if (suena) c.drawRect(x - 7 * u, y - 7 * u, x + 7 * u, y + 7 * u, p);   // parar
                else {
                    android.graphics.Path q = new android.graphics.Path();
                    q.moveTo(x - 5.5f * u, y - 9 * u);
                    q.lineTo(x + 9.5f * u, y);
                    q.lineTo(x - 5.5f * u, y + 9 * u);
                    q.close();
                    c.drawPath(q, p);
                }
            }
        };
        f.addView(mando, new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
        LinearLayout c = UI.columna(this);
        LinearLayout r = UI.fila(this);
        r.setGravity(Gravity.CENTER_VERTICAL);
        String nombre = a.titulo != null ? a.titulo : "Audio";
        String est = mio && pausado ? "en pausa" : entregado ? "" : suena ? (a.veces == 1 ? "sonando" : "vez " + Math.max(1, usadas) + " de " + a.veces)
                : gastado ? "oído" : usadas == 0 ? (a.veces == 1 ? "1 vez" : a.veces + " veces")
                : quedan == 1 ? "queda 1 vez" : "quedan " + quedan + " veces";
        TextView n = UI.texto(this, nombre, 15.5f, gastado ? UI.GRIS : UI.TINTA);
        n.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        r.addView(n);
        TextView e = UI.texto(this, est, 13, UI.GRIS);
        r.addView(e, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        UI.margen(e, this, 10, 0, 8, 0);
        TextView ti = UI.texto(this, tiempos(a.id, graba ? reproductor.getCurrentPosition() : -1), 13, UI.GRIS);
        r.addView(ti);
        c.addView(r, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        View barra = new View(this) {
            final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                float w = getWidth(), g = UI.dp(ExamenActivity.this, 3), y = (getHeight() - g) / 2;
                p.setColor(UI.LINEA);
                cv.drawRoundRect(0, y, w, y + g, g / 2, g / 2, p);
                if (!graba || reproductor == null || dura <= 0 || !a.id.equals(sonando)) return;
                float x = w * Math.min(1f, reproductor.getCurrentPosition() / (float) dura);
                p.setColor(UI.ACENTO);
                cv.drawRoundRect(0, y, x, y + g, g / 2, g / 2, p);
                if (entregado) cv.drawCircle(Math.max(g * 2, Math.min(w - g * 2, x)), getHeight() / 2f, g * 2, p);
            }
        };
        c.addView(barra, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 18)));
        if (graba) { barraAudio = barra; tiempoAudio = ti; barra.removeCallbacks(ticAudio); if (!pausado) barra.postDelayed(ticAudio, 250); }
        // Ya corregido se puede volver a un trozo tocando la barra; durante el examen, no.
        if (graba && entregado && !Plataforma.ORDENADOR) barra.setOnTouchListener(new View.OnTouchListener() { @Override public boolean onTouch(View v, android.view.MotionEvent ev) {
            if (ev.getAction() == android.view.MotionEvent.ACTION_UP && reproductor != null && v.getWidth() > 0) {
                reproductor.seekTo((int) (Math.max(0, Math.min(1, ev.getX() / v.getWidth())) * reproductor.getDuration()));
                v.invalidate();
            }
            return true;
        } });
        f.addView(c, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        UI.margen(c, this, 14, 4, 0, 0);
        f.setContentDescription((suena ? (graba ? "Pausar " : "Parar ") : "Escuchar ") + nombre + (est.isEmpty() ? "" : ", " + est));
        if (!gastado) {
            UI.pulsable(f);
            f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (!a.id.equals(sonando)) { escucha(a); return; }
                if (reproductor == null || Plataforma.ORDENADOR) calla();
                else if (pausado) { reproductor.start(); pausado = false; pantallaEncendida(true); }
                else pausaAudio();
                pintaSinSaltar();
            } });
        }
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.topMargin = UI.dp(this, 14);
        f.setLayoutParams(lp);
        return f;
    }

    void pausaAudio() { reproductor.pause(); pausado = true; pantallaEncendida(false); }

    View botonAncho(final Examen.Audio a) {
        int usadas = oidas.containsKey(a.id) ? oidas.get(a.id) : 0;
        int quedan = a.veces - usadas;
        boolean suena = a.id.equals(sonando);
        String nombre = a.titulo != null ? a.titulo : "Audio";
        String txt = suena ? "■  Escuchando " + nombre.toLowerCase(Locale.ROOT)
                : entregado ? "▶  " + nombre
                : quedan > 0 ? "▶  " + nombre
                : nombre;
        TextView b = UI.boton(this, txt, false);
        if (!entregado && quedan <= 0 && !suena) b.setTextColor(UI.GRIS);
        else {
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (a.id.equals(sonando)) { calla(); pintaSinSaltar(); return; }
                escucha(a);
            } });
        }
        b.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ((LinearLayout.LayoutParams) b.getLayoutParams()).topMargin = UI.dp(this, 14);
        return b;
    }

    /** Voces alemanas del móvil, primero las que no necesitan internet. */
    void buscaVoces() {
        voces.clear();
        try {
            java.util.Set<Voice> vs = tts.getVoices();
            if (vs != null) for (Voice v : vs)
                if (v.getLocale() != null && "de".equals(v.getLocale().getLanguage()) && !v.isNetworkConnectionRequired()) voces.add(v);
            java.util.Collections.sort(voces, new java.util.Comparator<Voice>() {
                @Override public int compare(Voice x, Voice y) { return x.getName().compareTo(y.getName()); }
            });
        } catch (Exception e) { /* sin lista de voces: se usa la de siempre */ }
    }

    /** Cada persona del audio con su voz: otra voz del móvil si hay, y un tono de hombre o de mujer. */
    void ponVoz(String quien) {
        Integer k = hablantes.get(quien);
        if (k == null) { k = hablantes.size(); hablantes.put(quien, k); }
        if (!voces.isEmpty()) tts.setVoice(voces.get(k % voces.size()));
        else tts.setLanguage(Locale.GERMAN);
        int n = 1;
        try { n = Integer.parseInt(quien.substring(1)); } catch (Exception e) { /* nada */ }
        float tono = quien.startsWith("M") ? 0.86f - 0.06f * ((n - 1) % 3) : quien.startsWith("F") ? 1.1f + 0.07f * ((n - 1) % 3) : 1f;
        tts.setPitch(tono);
        tts.setSpeechRate(quien.startsWith("N") ? 0.95f : 0.92f + 0.04f * (n % 3));
    }

    /** Audio grabado con voces reales para este Hören (null si no se han importado los audios). */
    java.io.File grabado(Examen.Audio a) { return Hoeren.de(this, a.id); }

    void escucha(Examen.Audio a) {
        java.io.File res = grabado(a);
        if (res != null) {
            int usadas = oidas.containsKey(a.id) ? oidas.get(a.id) : 0;
            if (!entregado && usadas >= a.veces) return;
            calla();
            final String id = a.id;
            reproductor = android.media.MediaPlayer.create(this, android.net.Uri.fromFile(res));
            if (reproductor != null) {
                if (!entregado) oidas.put(a.id, usadas + 1);
                sonando = id;
                reproductor.setOnCompletionListener(new android.media.MediaPlayer.OnCompletionListener() {
                    @Override public void onCompletion(android.media.MediaPlayer mp) { suelta(); acabaAudio("fin:" + id); }
                });
                reproductor.start();
                pantallaEncendida(true);
                pintaSinSaltar();
                return;
            }
        }
        if (!ttsListo) { android.widget.Toast.makeText(this, "La voz del móvil aún no está lista", android.widget.Toast.LENGTH_SHORT).show(); return; }
        int usadas = oidas.containsKey(a.id) ? oidas.get(a.id) : 0;
        if (!entregado && usadas >= a.veces) return;
        calla();
        if (!entregado) oidas.put(a.id, usadas + 1);
        sonando = a.id;
        for (int i = 0; i < a.lineas.size(); i++) {
            String[] x = a.lineas.get(i);
            ponVoz(x[0]);
            tts.speak(x[1], TextToSpeech.QUEUE_ADD, null, "l" + i);
            tts.playSilentUtterance(550, TextToSpeech.QUEUE_ADD, i == a.lineas.size() - 1 ? "fin:" + a.id : "p" + i);
        }
        pantallaEncendida(true);
        pintaSinSaltar();
    }

    void acabaAudio(final String id) {
        if (id == null || !id.startsWith("fin:")) return;
        runOnUiThread(new Runnable() { @Override public void run() {
            if (id.substring(4).equals(sonando)) { sonando = null; pausado = false; pantallaEncendida(false); if (UI.viva(ExamenActivity.this)) pintaSinSaltar(); }
        } });
    }

    void calla() { sonando = null; pausado = false; suelta(); if (tts != null) tts.stop(); pantallaEncendida(false); }

    /** Mientras suena un Hören la pantalla no se apaga: al apagarse, Android pausa la app y el audio se cortaba a mitad. */
    void pantallaEncendida(boolean si) {
        if (si) getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        else getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }

    void suelta() {
        if (reproductor == null) return;
        try { reproductor.stop(); } catch (Exception e) { /* ya parado */ }
        reproductor.release();
        reproductor = null;
    }

    // ------------------------------------------------------------------ ayudas

    void pintaSinSaltar() {
        final int y = scroll.getScrollY(), yi = ancha ? scrollIzq.getScrollY() : 0;
        pinta();
        scroll.post(new Runnable() { @Override public void run() { scroll.scrollTo(0, y); if (ancha) scrollIzq.scrollTo(0, yi); marcaPestana(); } });
    }

    /** Lo que se lee (textos y transcripción): en su recuadro, con sus títulos, listas y huecos. */
    View hoja(String texto) {
        TextView t = caja("");
        t.setTextSize(15.5f * UI.ESCALA);
        FormatoExamen.pon(t, texto);
        ((LinearLayout.LayoutParams) t.getLayoutParams()).topMargin = UI.dp(this, 14);
        return t;
    }

    TextView caja(String texto) {
        TextView t = UI.texto(this, texto, 15, UI.TINTA);
        t.setLineSpacing(UI.dp(this, 3), 1.1f);
        t.setTextIsSelectable(true);
        traducible(t);
        t.setPadding(UI.dp(this, 16), UI.dp(this, 14), UI.dp(this, 16), UI.dp(this, 14));
        t.setBackground(UI.borde(UI.PAPEL, UI.LINEA, 12, this));
        t.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return t;
    }

    void ancho(TextView b) {
        abajo.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
    }

    @Override protected void onPause() {
        super.onPause();
        if (sonando == null) return;
        if (reproductor != null && !Plataforma.ORDENADOR) { if (!pausado) pausaAudio(); }   // una llamada no gasta la escucha
        else calla();
        pintaSinSaltar();
    }

    @Override protected void onDestroy() {
        suelta();
        if (tts != null) tts.shutdown();
        if (tReloj != null) tReloj.removeCallbacks(reloj);
        super.onDestroy();
    }
}
