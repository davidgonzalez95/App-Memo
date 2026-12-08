package com.memo.tarjetas;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * Tarjetas desde un texto: un PDF, lo que compartes desde Google Lens (o la cámara de Samsung) o lo que
 * pegas. Arriba, las palabras que no están en tus mazos, por nivel; debajo, el texto entero. Tocar una
 * palabra abre la misma tarjeta flotante del modo prueba (traducción, nivel y «Añadir al mazo»).
 */
public class CapturaActivity extends Activity {

    static final int PDF = 1;
    static final int MAX = 60000;   // caracteres que se enseñan (un libro entero no cabe en una pantalla)
    static final String LENS = "com.google.ar.lens";

    LinearLayout contenido, barra;
    /** Palabras marcadas para añadir de golpe: forma base → vista de su casilla. */
    final Map<String, TextView> marcadas = new java.util.LinkedHashMap<>();
    final Map<String, TextView> casillas = new HashMap<>();
    boolean conFoto = true, anadiendo;
    TextView titulo;
    TextToSpeech tts;
    boolean ttsListo;
    String texto;
    final Prueba.Voz voz = new Prueba.Voz() {
        @Override public void di(String de) {
            if (!ttsListo) { Toast.makeText(CapturaActivity.this, "La voz del móvil aún no está lista", Toast.LENGTH_SHORT).show(); return; }
            tts.setLanguage(Locale.GERMAN);
            tts.speak(de, TextToSpeech.QUEUE_FLUSH, null, "captura");
        }
    };

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 16), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        cab.addView(atras);
        titulo = UI.negrita(this, "Tarjetas desde un texto", 16, UI.TINTA);
        titulo.setSingleLine(true);
        titulo.setEllipsize(android.text.TextUtils.TruncateAt.END);
        cab.addView(titulo, UI.lpPeso(1));
        raiz.addView(cab);
        raiz.addView(UI.linea(this));
        ScrollView sv = new ScrollView(this);
        contenido = UI.columna(this);
        contenido.setPadding(UI.dp(this, 20), UI.dp(this, 14), UI.dp(this, 20), UI.dp(this, 32));
        sv.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        raiz.addView(sv, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        // Barra de abajo: aparece al marcar palabras.
        barra = UI.columna(this);
        barra.setPadding(UI.dp(this, 16), UI.dp(this, 10), UI.dp(this, 16), UI.dp(this, 14));
        barra.setVisibility(View.GONE);
        raiz.addView(barra);
        setContentView(raiz);
        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() { @Override public void onInit(int st) { ttsListo = st == TextToSpeech.SUCCESS; } });
        Prueba.carga(this);

        Intent i = getIntent();
        String modo = i.getStringExtra("modo");
        if (Intent.ACTION_SEND.equals(i.getAction()) && i.getStringExtra(Intent.EXTRA_TEXT) != null) {
            titulo.setText("Texto compartido");
            muestra(i.getStringExtra(Intent.EXTRA_TEXT));
        } else if ("pdf".equals(modo)) {
            titulo.setText("Desde un PDF");
            if (b == null) eligePdf();
        } else {
            titulo.setText("Con la cámara");
            instruccionesCamara();
        }
    }

    // ------------------------------------------------------------------ cámara (Google Lens)

    void instruccionesCamara() {
        contenido.removeAllViews();
        TextView t = UI.texto(this, "Memo no lleva lector de texto propio. Usa Google Lens, que ya está en tu móvil y lee muy bien:", 15, UI.TINTA);
        contenido.addView(t);
        String[] pasos = {"Abre Google Lens (o la cámara de Samsung con «Escanear texto») y apunta a la página.",
                "Toca «Seleccionar texto» y marca lo que quieras.",
                "Pulsa «Compartir» y elige Memo. O pulsa «Copiar» y vuelve aquí a «Pegar texto copiado»."};
        for (int k = 0; k < pasos.length; k++) {
            LinearLayout f = UI.fila(this);
            TextView n = UI.negrita(this, (k + 1) + ".", 15, UI.GRIS);
            f.addView(n, new LinearLayout.LayoutParams(UI.dp(this, 24), ViewGroup.LayoutParams.WRAP_CONTENT));
            TextView x = UI.texto(this, pasos[k], 15, UI.TINTA);
            f.addView(x, UI.lpPeso(1));
            contenido.addView(f);
            UI.margen(f, this, 0, 12, 0, 0);
        }
        final Intent lens = getPackageManager().getLaunchIntentForPackage(LENS);
        TextView abrir = UI.boton(this, lens != null ? "Abrir Google Lens" : "Instalar Google Lens", true);
        abrir.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            try {
                if (lens != null) startActivity(lens);
                else startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + LENS)));
            } catch (Exception e) { Toast.makeText(CapturaActivity.this, "No se ha podido abrir Google Lens.", Toast.LENGTH_LONG).show(); }
        } });
        contenido.addView(abrir, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(abrir, this, 0, 24, 0, 0);
        TextView pegar = UI.boton(this, "Pegar texto copiado", false);
        pegar.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { pega(); } });
        contenido.addView(pegar, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(pegar, this, 0, 10, 0, 0);
    }

    void pega() {
        android.content.ClipboardManager cm = (android.content.ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
        CharSequence t = null;
        if (cm != null && cm.hasPrimaryClip() && cm.getPrimaryClip().getItemCount() > 0) t = cm.getPrimaryClip().getItemAt(0).coerceToText(this);
        if (t == null || t.toString().trim().isEmpty()) { Toast.makeText(this, "No hay texto copiado.", Toast.LENGTH_LONG).show(); return; }
        titulo.setText("Texto pegado");
        muestra(t.toString());
    }

    // ------------------------------------------------------------------ PDF

    void eligePdf() {
        Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("application/pdf");
        try { startActivityForResult(i, PDF); } catch (Exception e) { Toast.makeText(this, "No hay ninguna app para elegir archivos.", Toast.LENGTH_LONG).show(); finish(); }
    }

    @Override protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req != PDF) return;
        if (res != RESULT_OK || data == null || data.getData() == null) { finish(); return; }
        final Uri u = data.getData();
        contenido.removeAllViews();
        TextView t = UI.texto(this, "Leyendo el PDF…", 15, UI.GRIS);
        contenido.addView(t);
        new Thread(new Runnable() { @Override public void run() {
            String s = "";
            try (java.io.InputStream in = getContentResolver().openInputStream(u)) {
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                byte[] buf = new byte[65536];
                int n;
                while ((n = in.read(buf)) > 0 && o.size() < 80 * 1024 * 1024) o.write(buf, 0, n);
                s = PdfTexto.extrae(o.toByteArray(), MAX);
            } catch (Exception e) { s = ""; }
            final String r = s;
            runOnUiThread(new Runnable() { @Override public void run() {
                if (!UI.viva(CapturaActivity.this)) return;
                if (r.trim().length() < 3) sinTexto(); else muestra(r);
            } });
        } }).start();
    }

    void sinTexto() {
        contenido.removeAllViews();
        TextView t = UI.texto(this, "Este PDF no tiene texto: es una imagen escaneada. Ábrelo, haz una captura y léela con Google Lens (cámara).", 15, UI.TINTA);
        contenido.addView(t);
        TextView c = UI.boton(this, "Ir a «Con la cámara»", true);
        c.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { titulo.setText("Con la cámara"); instruccionesCamara(); } });
        contenido.addView(c, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(c, this, 0, 20, 0, 0);
    }

    // ------------------------------------------------------------------ el texto y sus palabras

    void muestra(String t0) {
        texto = t0.length() > MAX ? t0.substring(0, MAX) : t0;
        contenido.removeAllViews();
        TextView ayuda = UI.texto(this, "Toca una palabra para traducirla y añadirla. Mantén pulsado para una frase.", 13.5f, UI.GRIS);
        contenido.addView(ayuda);
        final LinearLayout nuevas = UI.columna(this);
        contenido.addView(nuevas, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView cargando = UI.texto(this, "Buscando palabras que no tienes…", 13.5f, UI.GRIS);
        nuevas.addView(cargando);
        UI.margen(cargando, this, 0, 14, 0, 0);
        TextView st = seccion("Texto");
        contenido.addView(st);
        TextView tx = UI.texto(this, texto, 15.5f, UI.TINTA);
        tx.setLineSpacing(UI.dp(this, 3), 1.1f);
        contenido.addView(tx, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        Prueba.traducible(this, tx, voz);
        if (t0.length() > MAX) {
            TextView c = UI.texto(this, "(Solo se muestran los primeros " + MAX / 1000 + " 000 caracteres.)", 13, UI.GRIS);
            contenido.addView(c);
            UI.margen(c, this, 0, 10, 0, 0);
        }
        final Col col = Col.get(this);
        new Thread(new Runnable() { @Override public void run() {
            final List<String[]> l = palabrasNuevas(col, texto);
            runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(CapturaActivity.this)) pintaNuevas(nuevas, l); } });
        } }).start();
    }

    TextView seccion(String t) {
        TextView s = UI.texto(this, t.toUpperCase(Locale.ROOT), 11.5f, UI.GRIS);
        s.setLetterSpacing(0.08f);
        s.setTypeface(s.getTypeface(), android.graphics.Typeface.BOLD);
        s.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(s, this, 2, 24, 0, 8);
        return s;
    }

    static final String[] ORDEN = {"A1", "A2", "B1", "B2", "C1", "C2", "?"};

    /** {palabra tal cual, forma base, nivel o "?"} de lo que no está en ningún mazo, por nivel. */
    static List<String[]> palabrasNuevas(Col col, String texto) {
        Set<String> tengo = new HashSet<>();
        if (!col.vacia()) try (android.database.Cursor k = col.db.rawQuery("SELECT flds FROM notes", null)) {
            while (k.moveToNext()) {
                String f = k.getString(0);
                int i = f.indexOf('\u001f');
                tengo.addAll(Prueba.formas(i < 0 ? f : f.substring(0, i)));
            }
        } catch (Exception e) { /* sin colección */ }
        Map<String, String[]> vistas = new HashMap<>();
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("[\\p{L}ß]+(?:-[\\p{L}ß]+)*").matcher(texto);
        while (m.find()) {
            String w = m.group();
            if (w.length() < 3 || w.equals(w.toUpperCase(Locale.GERMAN)) && w.length() < 5) continue;   // siglas
            String bajo = w.toLowerCase(Locale.GERMAN);
            String lema = Prueba.esOficial(bajo) ? bajo : Prueba.LEMA.containsKey(bajo) ? Prueba.LEMA.get(bajo) : bajo;
            if (vistas.containsKey(lema) || tengo.contains(lema) || tengo.contains(bajo)) continue;
            String[] nv = Prueba.NIVEL.get(lema);
            if (nv == null) nv = Prueba.NIVEL.get(bajo);
            String nivel = nv == null ? "?" : nv[1].startsWith("g") ? nv[0] : ORDEN[Math.max(3, java.util.Arrays.asList(ORDEN).indexOf(nv[0]))];
            // Sustantivo de la lista oficial: con mayúscula, como en el texto.
            String muestra = nv != null && nv[1].contains("N") ? lema.substring(0, 1).toUpperCase(Locale.GERMAN) + lema.substring(1) : lema;
            if (nv == null) muestra = w;   // nombres propios y palabras raras: tal cual
            vistas.put(lema, new String[]{w, muestra, nivel});
        }
        List<String[]> r = new ArrayList<>(vistas.values());
        java.util.Collections.sort(r, new java.util.Comparator<String[]>() {
            @Override public int compare(String[] a, String[] b) {
                int x = java.util.Arrays.asList(ORDEN).indexOf(a[2]) - java.util.Arrays.asList(ORDEN).indexOf(b[2]);
                return x != 0 ? x : a[1].compareToIgnoreCase(b[1]);
            }
        });
        return r;
    }

    void pintaNuevas(LinearLayout c, List<String[]> l) {
        c.removeAllViews();
        int conNivel = 0;
        for (String[] x : l) if (!x[2].equals("?")) conNivel++;
        TextView s = seccion(conNivel == 0 ? "Todas las palabras ya están en tus mazos" : "No están en tus mazos · " + conNivel);
        c.addView(s);
        String nivel = null;
        int puestas = 0;
        LinearLayout fila = null;
        for (final String[] x : l) {
            if (x[2].equals("?")) continue;   // sin nivel: nombres propios, erratas del escaneo… se tocan en el texto
            if (!x[2].equals(nivel)) {
                nivel = x[2];
                TextView n = UI.negrita(this, nivel, 13, UI.GRIS);
                c.addView(n);
                UI.margen(n, this, 2, puestas == 0 ? 0 : 12, 0, 4);
                fila = null;
            }
            // Las palabras de un nivel, seguidas y separadas por «·», como una línea de texto que se puede tocar.
            if (fila == null) {
                fila = new LinearLayout(this);
                fila.setOrientation(LinearLayout.VERTICAL);
                c.addView(fila, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            }
            // Casilla para añadir varias de golpe; tocar la palabra abre su tarjeta flotante.
            LinearLayout r = UI.fila(this);
            r.setGravity(Gravity.CENTER_VERTICAL);
            final TextView cas = UI.negrita(this, "", 14, UI.BLANCO);
            cas.setGravity(Gravity.CENTER);
            casillas.put(x[1], cas);
            pintaCasilla(cas, marcadas.containsKey(x[1]));
            LinearLayout.LayoutParams lc = new LinearLayout.LayoutParams(UI.dp(this, 22), UI.dp(this, 22));
            lc.rightMargin = UI.dp(this, 14);
            r.addView(cas, lc);
            final TextView w = UI.texto(this, x[1], 15.5f, UI.TINTA);
            w.setPadding(0, UI.dp(this, 9), UI.dp(this, 2), UI.dp(this, 9));
            UI.pulsable(w);
            w.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                Prueba.muestra(CapturaActivity.this, x[1], voz, w, 0, w.getText().length());
            } });
            r.addView(w, UI.lpPeso(1));
            UI.pulsable(cas);
            View.OnClickListener marca = new View.OnClickListener() { @Override public void onClick(View v) {
                if (anadiendo) return;
                if (marcadas.containsKey(x[1])) marcadas.remove(x[1]); else marcadas.put(x[1], w);
                pintaCasilla(cas, marcadas.containsKey(x[1]));
                pintaBarra();
            } };
            cas.setOnClickListener(marca);
            r.setOnClickListener(marca);
            fila.addView(r, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            if (++puestas >= 300) break;
        }
        if (puestas >= 300) {
            TextView m = UI.texto(this, "Hay más: tócalas en el texto.", 13, UI.GRIS);
            c.addView(m);
        }
    }

    void pintaCasilla(TextView c, boolean on) {
        c.setText(on ? "✓" : "");
        c.setBackground(on ? UI.redondo(UI.VERDE, 6, this) : UI.borde(UI.BLANCO, UI.BORDE, 6, this));
    }

    /** Añadir las marcadas: traducción y nivel de cada una, a su mazo de nivel y, si quieres, con foto. */
    void pintaBarra() {
        barra.removeAllViews();
        if (marcadas.isEmpty() && !anadiendo) { barra.setVisibility(View.GONE); return; }
        barra.setVisibility(View.VISIBLE);
        if (anadiendo) return;
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        final TextView foto = UI.texto(this, "", 14.5f, UI.TINTA);
        Runnable rf = new Runnable() { @Override public void run() { foto.setText((conFoto ? "☑" : "☐") + "  Con foto"); } };
        rf.run();
        final Runnable rf2 = rf;
        foto.setPadding(0, UI.dp(this, 8), UI.dp(this, 8), UI.dp(this, 8));
        UI.pulsable(foto);
        foto.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { conFoto = !conFoto; rf2.run(); } });
        f.addView(foto);
        TextView limpiar = UI.texto(this, "Quitar marcas", 14.5f, UI.GRIS);
        limpiar.setGravity(Gravity.END);
        limpiar.setPadding(UI.dp(this, 8), UI.dp(this, 8), 0, UI.dp(this, 8));
        UI.pulsable(limpiar);
        limpiar.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            marcadas.clear();
            for (TextView c : casillas.values()) pintaCasilla(c, false);
            pintaBarra();
        } });
        f.addView(limpiar, UI.lpPeso(1));
        barra.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        int n = marcadas.size();
        TextView b = UI.boton(this, n == 1 ? "Añadir 1 palabra" : "Añadir " + n + " palabras", true);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { anadeMarcadas(); } });
        barra.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(b, this, 0, 6, 0, 0);
    }

    void anadeMarcadas() {
        final List<String> ws = new ArrayList<>(marcadas.keySet());
        if (ws.isEmpty()) return;
        anadiendo = true;
        barra.removeAllViews();
        final TextView estado = UI.texto(this, "Añadiendo 0 de " + ws.size() + "…", 14.5f, UI.TINTA);
        barra.addView(estado);
        final boolean foto = conFoto && Col.get(this).aj.mostrarImagenes();
        final Col col = Col.get(this);
        new Thread(new Runnable() { @Override public void run() {
            int hechas = 0, fotos = 0, ya = 0, fallos = 0;
            for (int i = 0; i < ws.size(); i++) {
                final String w = ws.get(i);
                final int k = i;
                runOnUiThread(new Runnable() { @Override public void run() { estado.setText("Añadiendo " + (k + 1) + " de " + ws.size() + ": " + w + "…"); } });
                Prueba.Resultado r = Prueba.busca(col, w, !w.contains(" "));
                String es = r.palabra && r.tradLema != null ? r.tradLema : r.traduccion;
                boolean ok = false;
                if (r.error || es == null || es.isEmpty()) fallos++;
                else if (!r.enMazos.isEmpty()) ya++;
                else {
                    Col.Deck d = Prueba.mazo(col, Prueba.mazoPara(col, r.nivel));
                    long nid = d == null ? 0 : Prueba.creaNota(col, d, r.aleman(), es);
                    if (nid == 0) fallos++;
                    else {
                        hechas++;
                        ok = true;
                        if (foto && !Red.enPausa()) try { if (Imagenes.ponAuto(CapturaActivity.this, nid)) fotos++; } catch (Exception e) { /* sin foto */ }
                    }
                }
                final boolean bien = ok;
                runOnUiThread(new Runnable() { @Override public void run() {
                    TextView c = casillas.get(w), t = marcadas.get(w);
                    if (c != null) { c.setText(bien ? "✓" : "–"); c.setBackground(UI.redondo(bien ? UI.VERDE_CLARO : UI.PIEDRA, 6, CapturaActivity.this)); c.setOnClickListener(null); }
                    if (t != null) t.setTextColor(UI.GRIS);
                } });
            }
            final String fin = (hechas == 1 ? "1 añadida" : hechas + " añadidas") + (foto ? " (" + fotos + " con foto)" : "")
                    + (ya > 0 ? " · " + ya + " ya estaban" : "") + (fallos > 0 ? " · " + fallos + " sin traducción (¿sin internet?)" : "");
            runOnUiThread(new Runnable() { @Override public void run() {
                if (!UI.viva(CapturaActivity.this)) return;
                anadiendo = false;
                marcadas.clear();
                barra.removeAllViews();
                TextView t = UI.negrita(CapturaActivity.this, fin, 14.5f, UI.VERDE);
                barra.addView(t);
                Col.get(CapturaActivity.this).cuenta();
            } });
        } }).start();
    }

    @Override protected void onDestroy() {
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }
}
