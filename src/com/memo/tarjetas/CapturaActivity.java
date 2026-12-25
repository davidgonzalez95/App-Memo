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
 * Tarjetas desde un texto: una foto (la app lee el texto con su propio lector, sin internet), un PDF
 * (con texto o escaneado), una imagen, lo que se comparte con Memo o lo que se pega. Arriba, las palabras que no están en tus mazos, por nivel; debajo, el texto entero. Tocar una
 * palabra abre la misma tarjeta flotante del modo prueba (traducción, nivel y «Añadir al mazo»).
 */
public class CapturaActivity extends Activity {

    static final int MAX = 60000;   // caracteres que se enseñan (un libro entero no cabe en una pantalla)

    LinearLayout contenido, barra;
    /** Palabras marcadas para añadir de golpe: forma base → vista de su casilla. */
    final Map<String, TextView> marcadas = new java.util.LinkedHashMap<>();
    final Map<String, TextView> casillas = new HashMap<>();
    final Map<String, TextView> palabrasVista = new HashMap<>();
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
        } else if (Intent.ACTION_SEND.equals(i.getAction()) && i.getParcelableExtra(Intent.EXTRA_STREAM) != null) {
            titulo.setText("Imagen compartida");
            if (b == null) abre((Uri) i.getParcelableExtra(Intent.EXTRA_STREAM), i.getType());
        } else if ("camara".equals(modo)) {
            titulo.setText(Plataforma.ORDENADOR ? "Pegar imagen" : "Hacer foto");
            if (b == null) camara();
        } else {
            titulo.setText("PDF o imagen");
            if (b == null) eligeArchivo();
        }
    }

    // ------------------------------------------------------------------ entrada: cámara, archivo o texto pegado

    static final int ARCHIVO = 2, CAMARA = 3;
    static final int PAGINAS_OCR = 8;   // páginas escaneadas que se leen como mucho

    void camara() {
        Intent c = new Intent(android.provider.MediaStore.ACTION_IMAGE_CAPTURE);
        c.putExtra(android.provider.MediaStore.EXTRA_OUTPUT, Fotos.CAPTURA);
        c.setClipData(android.content.ClipData.newRawUri("", Fotos.CAPTURA));
        c.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_READ_URI_PERMISSION);
        Fotos.archivo(this).delete();
        try { startActivityForResult(c, CAMARA); }
        catch (Exception e) { opciones("Este móvil no tiene app de cámara disponible. Puedes elegir una foto que ya tengas."); }
    }

    void eligeArchivo() {
        Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("*/*");
        i.putExtra(Intent.EXTRA_MIME_TYPES, new String[]{"application/pdf", "image/*"});
        try { startActivityForResult(i, ARCHIVO); }
        catch (Exception e) { Toast.makeText(this, "No hay ninguna app para elegir archivos.", Toast.LENGTH_LONG).show(); finish(); }
    }

    @Override protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req == CAMARA) {
            java.io.File f = Fotos.archivo(this);
            if (res != RESULT_OK || !f.exists() || f.length() == 0) { if (contenido.getChildCount() == 0) finish(); return; }
            titulo.setText(Plataforma.ORDENADOR ? "Pegar imagen" : "Hacer foto");
            leeImagen(f);
        } else if (req == ARCHIVO) {
            if (res != RESULT_OK || data == null || data.getData() == null) { if (contenido.getChildCount() == 0) finish(); return; }
            abre(data.getData(), getContentResolver().getType(data.getData()));
        }
    }

    /** Un PDF (con texto o escaneado) o una imagen. */
    void abre(final Uri u, String tipo) {
        boolean pdf = tipo != null ? tipo.contains("pdf") : u.toString().toLowerCase(Locale.ROOT).endsWith(".pdf");
        if (!pdf) {
            titulo.setText("Imagen");
            final java.io.File f = new java.io.File(getCacheDir(), "entrada.img");
            espera("Abriendo la imagen…");
            new Thread(new Runnable() { @Override public void run() {
                boolean ok = copia(u, f);
                runOnUiThread(new Runnable() { @Override public void run() {
                    if (!UI.viva(CapturaActivity.this)) return;
                    if (ok) leeImagen(f); else opciones("No se ha podido abrir la imagen.");
                } });
            } }).start();
            return;
        }
        titulo.setText("PDF");
        final TextView t = espera("Leyendo el PDF…");
        new Thread(new Runnable() { @Override public void run() {
            String s = "";
            try (java.io.InputStream in = getContentResolver().openInputStream(u)) {
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                byte[] buf = new byte[65536];
                int n;
                while ((n = in.read(buf)) > 0 && o.size() < 80 * 1024 * 1024) o.write(buf, 0, n);
                s = PdfTexto.extrae(o.toByteArray(), MAX);
            } catch (Exception e) { s = ""; }
            // Sin texto: es un escaneado. Se dibujan las páginas y se leen como si fueran fotos.
            if (s.trim().length() < 3) s = ocrPdf(u, t);
            final String r = s;
            runOnUiThread(new Runnable() { @Override public void run() {
                if (!UI.viva(CapturaActivity.this)) return;
                if (r == null) return;   // ya se ha explicado el error
                if (r.trim().length() < 3) opciones("No he encontrado texto en este PDF.");
                else muestra(r);
            } });
        } }).start();
    }

    boolean copia(Uri u, java.io.File f) {
        try (java.io.InputStream in = getContentResolver().openInputStream(u); java.io.FileOutputStream out = new java.io.FileOutputStream(f)) {
            byte[] buf = new byte[65536];
            int n;
            while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
            return true;
        } catch (Exception e) { return false; }
    }

    /** Páginas de un PDF escaneado, leídas con el lector de texto. null si el lector ha fallado (ya avisado). */
    String ocrPdf(Uri u, final TextView estado) {
        StringBuilder sb = new StringBuilder();
        try (android.os.ParcelFileDescriptor pfd = getContentResolver().openFileDescriptor(u, "r");
             android.graphics.pdf.PdfRenderer pr = new android.graphics.pdf.PdfRenderer(pfd)) {
            final int total = Math.min(pr.getPageCount(), PAGINAS_OCR);
            for (int k = 0; k < total; k++) {
                final int pag = k + 1;
                runOnUiThread(new Runnable() { @Override public void run() {
                    estado.setText("El PDF está escaneado: leyendo la página " + pag + " de " + total + "…");
                } });
                try (android.graphics.pdf.PdfRenderer.Page p = pr.openPage(k)) {
                    float esc = Math.min(Ocr.LADO_MAX / (float) Math.max(p.getWidth(), p.getHeight()), 4f);
                    android.graphics.Bitmap bm = android.graphics.Bitmap.createBitmap(Math.round(p.getWidth() * esc), Math.round(p.getHeight() * esc), android.graphics.Bitmap.Config.ARGB_8888);
                    bm.eraseColor(android.graphics.Color.WHITE);
                    p.render(bm, null, null, android.graphics.pdf.PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY);
                    sb.append(Ocr.lee(this, bm)).append("\n\n");
                    bm.recycle();
                }
                if (sb.length() > MAX) break;
            }
        } catch (final Throwable e) {
            if (sb.length() > 0) return sb.toString();
            if (e instanceof OutOfMemoryError || (e.getMessage() != null && e.getMessage().startsWith("el lector"))) {
                runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(CapturaActivity.this)) fallo(e); } });
                return null;
            }
            return "";
        }
        return sb.toString();
    }

    void leeImagen(final java.io.File f) {
        final TextView t = espera("Leyendo el texto de la foto…");
        new Thread(new Runnable() { @Override public void run() {
            String s;
            Throwable err = null;
            try {
                android.graphics.Bitmap bm = Ocr.carga(f);
                runOnUiThread(new Runnable() { @Override public void run() { t.setText("Leyendo el texto de la foto…"); } });
                s = Ocr.lee(CapturaActivity.this, bm);
                bm.recycle();
            } catch (Throwable e) { s = null; err = e; }
            final String r = s;
            final Throwable er = err;
            runOnUiThread(new Runnable() { @Override public void run() {
                if (!UI.viva(CapturaActivity.this)) return;
                if (er != null) fallo(er);
                else if (r == null || r.trim().length() < 3) opciones("No he encontrado texto en la foto. Prueba con más luz, la página recta y más cerca.");
                else muestra(r);
            } });
        } }).start();
    }

    TextView espera(String texto) {
        contenido.removeAllViews();
        barra.setVisibility(View.GONE);
        android.widget.ProgressBar pb = new android.widget.ProgressBar(this);
        pb.setIndeterminate(true);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, 28), UI.dp(this, 28));
        lp.topMargin = UI.dp(this, 24);
        lp.gravity = Gravity.CENTER_HORIZONTAL;
        contenido.addView(pb, lp);
        TextView t = UI.texto(this, texto, 15, UI.GRIS);
        t.setGravity(Gravity.CENTER);
        contenido.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(t, this, 0, 14, 0, 0);
        return t;
    }

    void fallo(Throwable e) {
        android.util.Log.e("Memo", "ocr", e);
        String m = e.getMessage() == null ? "" : e.getMessage();
        if (e instanceof OutOfMemoryError) m = "la imagen es demasiado grande";
        opciones("No se ha podido leer el texto: " + m + ".");
    }

    /** Si algo no sale: probar otra vez, elegir otro archivo o pegar texto copiado. */
    void opciones(String motivo) {
        contenido.removeAllViews();
        barra.setVisibility(View.GONE);
        TextView t = UI.texto(this, motivo, 15, UI.TINTA);
        contenido.addView(t);
        String[][] bs = {{"Hacer otra foto", "c"}, {"Elegir PDF o imagen", "a"}, {"Pegar texto copiado", "p"}};
        for (int k = 0; k < bs.length; k++) {
            final String q = bs[k][1];
            TextView b = UI.boton(this, bs[k][0], k == 0);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (q.equals("c")) { titulo.setText(Plataforma.ORDENADOR ? "Pegar imagen" : "Hacer foto"); camara(); }
                else if (q.equals("a")) { titulo.setText("PDF o imagen"); eligeArchivo(); }
                else pega();
            } });
            contenido.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(b, this, 0, k == 0 ? 20 : 10, 0, 0);
        }
    }

    void pega() {
        android.content.ClipboardManager cm = (android.content.ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
        CharSequence t = null;
        if (cm != null && cm.hasPrimaryClip() && cm.getPrimaryClip().getItemCount() > 0) t = cm.getPrimaryClip().getItemAt(0).coerceToText(this);
        if (t == null || t.toString().trim().isEmpty()) { Toast.makeText(this, "No hay texto copiado.", Toast.LENGTH_LONG).show(); return; }
        titulo.setText("Texto pegado");
        muestra(t.toString());
    }

    // ------------------------------------------------------------------ el texto y sus palabras

    void muestra(String t0) {
        // Palabras partidas a final de línea (Woh-/nung) y saltos de línea de la foto dentro de un párrafo.
        t0 = t0.replaceAll("([\\p{L}])[-‐­]\\s*\n\\s*([\\p{Ll}])", "$1$2").replaceAll("(?<=[\\p{L},;])\n(?=[\\p{L}])", " ");
        texto = t0.length() > MAX ? t0.substring(0, MAX) : t0;
        contenido.removeAllViews();
        TextView ayuda = UI.texto(this, "Marca las palabras que quieras y pulsa «Añadir»: cada una será una tarjeta con su traducción y su foto. Toca una palabra para ver su traducción antes.", 13.5f, UI.GRIS);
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

    /** Forma base aproximada quitando terminaciones (Häusern → Haus no, pero schönen → schön, Kindern → Kind). */
    static String base(String w) {
        if (Prueba.NIVEL.containsKey(w)) return w;
        String[] fin = {"ern", "em", "en", "er", "es", "st", "te", "ten", "e", "n", "s", "t"};
        for (String f : fin) {
            if (w.length() - f.length() < 3 || !w.endsWith(f)) continue;
            String r = w.substring(0, w.length() - f.length());
            if (Prueba.NIVEL.containsKey(r)) return r;
            if (Prueba.NIVEL.containsKey(r + "en")) return r + "en";   // machte → machen
            if (Prueba.NIVEL.containsKey(r + "n")) return r + "n";
        }
        if (w.startsWith("ge") && w.length() > 5) {   // gemacht → machen, gekauft → kaufen
            String r = w.substring(2).replaceAll("(t|en)$", "");
            if (Prueba.NIVEL.containsKey(r + "en")) return r + "en";
        }
        return w;
    }

    /** ¿Parece una palabra de verdad y no un trozo mal leído de la foto? */
    static boolean pareceDe(String w) {
        if (w.length() < 4 || !w.matches("[A-ZÄÖÜa-zäöüß][a-zäöüß]+(?:-[A-ZÄÖÜa-zäöüß][a-zäöüß]+)*")) return false;
        if (!w.matches(".*[aeiouäöüy].*")) return false;
        return !w.matches(".*(.)\\1\\1.*");   // tres letras iguales seguidas: basura del escaneo
    }

    /** Palabras que no se ofrecen nunca: artículos, pronombres, preposiciones y lo que acompaña a las listas de vocabulario. */
    static final Set<String> VACIAS = new HashSet<>(java.util.Arrays.asList((
            "der die das den dem des ein eine einen einem einer eines kein keine keinen keinem keiner keines "
            + "ich du er sie es wir ihr mich dich sich uns euch mir dir ihm ihn ihnen ihrem ihren ihrer ihres "
            + "mein meine meinen meinem meiner dein deine sein seine seinen seinem seiner unser unsere euer eure "
            + "dieser diese dieses diesen diesem jener jene welche welcher welches "
            + "in an auf aus bei mit nach von vor zu zum zur im am ins ans vom beim durch für gegen ohne über unter "
            + "und oder aber denn dass wenn als ob auch noch schon nur sehr nicht ja nein doch "
            + "ist sind war bin bist hat haben hatte wird werden "
            + "singular plural sg pl akk dat gen nom akkusativ dativ genitiv nominativ perfekt präteritum infinitiv").split(" ")));

    /** Las palabras que se conocen (listas oficiales + sus mazos) para corregir lo que la foto lee mal. */
    static class Diccionario {
        final Map<Integer, List<String>> porLargo = new HashMap<>();
        final Map<String, Integer> trigramas = new HashMap<>();

        Diccionario(Set<String> tengo) {
            Set<String> todas = new HashSet<>(Prueba.NIVEL.keySet());
            for (String t : tengo) if (t.matches("[a-zäöüß]+")) todas.add(t);
            for (String t : todas) {
                if (t.length() < 4) continue;
                List<String> l = porLargo.get(t.length());
                if (l == null) porLargo.put(t.length(), l = new ArrayList<>());
                l.add(t);
                String x = "^" + t + "$";
                for (int i = 0; i + 3 <= x.length(); i++) {
                    String g = x.substring(i, i + 3);
                    Integer n = trigramas.get(g);
                    trigramas.put(g, n == null ? 1 : n + 1);
                }
            }
        }

        /** La palabra conocida más parecida si hay una sola clara: 1 letra de diferencia (6–7 letras) o 2 (8 o más). */
        String cercana(String w) {
            if (w.length() < 6 || !w.matches("[a-zäöüß]+")) return null;   // con 5 letras acierta poco (Retta → rette)
            int max = w.length() >= 8 ? 2 : 1;
            String mejor = null;
            int dm = max + 1;
            boolean empate = false;
            for (int largo = w.length() - max; largo <= w.length() + max; largo++) {
                List<String> l = porLargo.get(largo);
                if (l == null) continue;
                for (String c : l) {
                    int d = distancia(w, c, dm + 1);   // tope dm+1: así d == dm es un empate de verdad
                    if (d < dm) { dm = d; mejor = c; empate = false; }
                    else if (d == dm && mejor != null && !c.equals(mejor)) empate = true;
                }
            }
            return mejor != null && dm <= max && !empate ? mejor : null;
        }

        /** ¿Todas sus combinaciones de tres letras existen en alemán? Las palabras cortadas o mal leídas suelen tener alguna imposible. */
        boolean pareceAleman(String w) {
            if (!pareceDe(w)) return false;
            String x = "^" + w + "$";
            for (int i = 0; i + 3 <= x.length(); i++) {
                Integer n = trigramas.get(x.substring(i, i + 3));
                if (n == null) return false;
            }
            return true;
        }

        /** Distancia de edición (Levenshtein) que se rinde en cuanto pasa de «tope». */
        static int distancia(String a, String b, int tope) {
            if (Math.abs(a.length() - b.length()) >= tope) return tope;
            int[] p = new int[b.length() + 1], q = new int[b.length() + 1];
            for (int j = 0; j <= b.length(); j++) p[j] = j;
            for (int i = 1; i <= a.length(); i++) {
                q[0] = i;
                int minFila = q[0];
                for (int j = 1; j <= b.length(); j++) {
                    int c = a.charAt(i - 1) == b.charAt(j - 1) ? 0 : 1;
                    q[j] = Math.min(Math.min(q[j - 1] + 1, p[j] + 1), p[j - 1] + c);
                    minFila = Math.min(minFila, q[j]);
                }
                if (minFila >= tope) return tope;
                int[] t = p; p = q; q = t;
            }
            return Math.min(p[b.length()], tope);
        }
    }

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
        Diccionario dic = new Diccionario(tengo);
        // «an|strengen», «(sich) an|strengen»: la raya de los verbos separables de las listas de vocabulario.
        texto = texto.replaceAll("(\\p{L})\\s?[|¦]\\s?(\\p{L})", "$1$2");
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("[\\p{L}ß]+(?:-[\\p{L}ß]+)*").matcher(texto);
        while (m.find()) {
            String w = m.group();
            if (w.length() < 3 || w.equals(w.toUpperCase(Locale.GERMAN)) && w.length() < 5) continue;   // siglas
            String bajo = w.toLowerCase(Locale.GERMAN);
            if (VACIAS.contains(bajo) || Texto.FUNC.contains(bajo)) continue;   // der, die, sich, mit…: no son vocabulario
            String lema = Prueba.esOficial(bajo) ? bajo : Prueba.LEMA.containsKey(bajo) ? Prueba.LEMA.get(bajo) : base(bajo);
            if (!Prueba.NIVEL.containsKey(lema) && !Prueba.NIVEL.containsKey(bajo) && !tengo.contains(lema) && !tengo.contains(bajo)) {
                // No es una palabra conocida: puede ser una mal leída (Bewequag → Bewegung, anjstrengen → anstrengen).
                String c = dic.cercana(bajo);
                if (c != null) {
                    bajo = c;
                    w = c;
                    lema = Prueba.esOficial(c) ? c : Prueba.LEMA.containsKey(c) ? Prueba.LEMA.get(c) : base(c);
                } else if (bajo.length() <= 5 || !dic.pareceAleman(bajo)) continue;   // Lernuuortschaanitel, Schac, Retta…: basura o cortada
            }
            if (VACIAS.contains(lema) || vistas.containsKey(lema) || tengo.contains(lema) || tengo.contains(bajo)) continue;
            String[] nv = Prueba.NIVEL.get(lema);
            if (nv == null) nv = Prueba.NIVEL.get(bajo);
            String nivel = nv == null ? "?" : nv[1].startsWith("g") ? nv[0] : ORDEN[Math.max(3, java.util.Arrays.asList(ORDEN).indexOf(nv[0]))];
            // Sustantivo de la lista oficial: con mayúscula, como en el texto.
            String muestra = nv != null && nv[1].contains("N") ? lema.substring(0, 1).toUpperCase(Locale.GERMAN) + lema.substring(1) : lema;
            if (nv == null) {
                // Sin nivel (compuestas, palabras raras): salen al final, en «Otras», si parecen palabras.
                if (!pareceDe(w)) continue;
                muestra = w;
            }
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
        TextView s = seccion(l.isEmpty() ? "Todas las palabras ya están en tus mazos" : "No están en tus mazos · " + l.size());
        c.addView(s);
        String nivel = null;
        int puestas = 0;
        LinearLayout fila = null;
        for (final String[] x : l) {
            if (!x[2].equals(nivel)) {
                nivel = x[2];
                // Cabecera del nivel con «Marcar todas»: para hacer muchas tarjetas de golpe.
                LinearLayout cab = UI.fila(this);
                cab.setGravity(Gravity.CENTER_VERTICAL);
                TextView n = UI.negrita(this, nivel.equals("?") ? "Otras (sin nivel)" : nivel, 13, UI.GRIS);
                cab.addView(n, UI.lpPeso(1));
                final String esteNivel = nivel;
                final List<String[]> todas = l;
                TextView mt = UI.texto(this, "Marcar todas", 13.5f, UI.VERDE);
                mt.setPadding(UI.dp(this, 10), UI.dp(this, 6), 0, UI.dp(this, 6));
                UI.pulsable(mt);
                mt.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    if (anadiendo) return;
                    boolean todasMarcadas = true;
                    for (String[] y : todas) if (y[2].equals(esteNivel) && casillas.containsKey(y[1]) && !marcadas.containsKey(y[1])) todasMarcadas = false;
                    for (String[] y : todas) {
                        if (!y[2].equals(esteNivel) || !casillas.containsKey(y[1])) continue;
                        if (todasMarcadas) marcadas.remove(y[1]); else if (!marcadas.containsKey(y[1])) marcadas.put(y[1], palabrasVista.get(y[1]));
                        pintaCasilla(casillas.get(y[1]), marcadas.containsKey(y[1]));
                    }
                    pintaBarra();
                } });
                cab.addView(mt);
                c.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                UI.margen(cab, this, 2, puestas == 0 ? 0 : 12, 0, 2);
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
            palabrasVista.put(x[1], w);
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
