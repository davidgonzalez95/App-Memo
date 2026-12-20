package com.memo.tarjetas;

import android.app.Activity;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * Busca fotos en Wikimedia Commons (libres) y tu eliges la que encaja con la palabra.
 * La foto se guarda en la carpeta de multimedia y se anade al ultimo campo de la nota.
 */
public class Imagenes {

    public interface Hecho { void listo(); }

    static final String AGENTE = "MemoFlashcards/1.31 (Android; personal vocabulary app, low volume)";

    public static void abre(final Activity a, final long nid, String palabra, final Hecho hecho) {
        final Hoja h = new Hoja(a, "Añadir imagen");
        TextView ayuda = UI.texto(a, "Elige la foto que mejor explique la palabra. Puedes cambiar la búsqueda (en alemán, español o inglés).", 13.5f, UI.GRIS);
        h.anade(ayuda);
        LinearLayout f = UI.fila(a);
        final android.widget.EditText q = UI.campo(a, "Buscar");
        q.setText(palabra);
        q.setImeOptions(android.view.inputmethod.EditorInfo.IME_ACTION_SEARCH);
        f.addView(q, UI.lpPeso(1));
        TextView ir = UI.boton(a, "Buscar", true);
        ir.setPadding(UI.dp(a, 16), UI.dp(a, 12), UI.dp(a, 16), UI.dp(a, 12));
        f.addView(ir);
        UI.margen(ir, a, 8, 0, 0, 0);
        h.anade(f);
        UI.margen(f, a, 0, 12, 0, 12);
        ((LinearLayout.LayoutParams) f.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        final LinearLayout rejilla = UI.columna(a);
        h.anade(rejilla);
        final ExecutorService hilos = Executors.newFixedThreadPool(4);
        final Runnable busca = new Runnable() {
            @Override public void run() { buscar(a, h, hilos, rejilla, q.getText().toString().trim(), nid, hecho); }
        };
        ir.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { busca.run(); } });
        q.setOnEditorActionListener(new TextView.OnEditorActionListener() {
            @Override public boolean onEditorAction(TextView v, int id, android.view.KeyEvent e) { busca.run(); return true; }
        });
        h.d.setOnDismissListener(new android.content.DialogInterface.OnDismissListener() {
            @Override public void onDismiss(android.content.DialogInterface d) { hilos.shutdownNow(); }
        });
        h.muestra();
        busca.run();
    }

    static void buscar(final Activity a, final Hoja h, final ExecutorService hilos, final LinearLayout rejilla,
                       final String q, final long nid, final Hecho hecho) {
        rejilla.removeAllViews();
        final TextView estado = UI.texto(a, "Buscando…", 14, UI.GRIS);
        rejilla.addView(estado);
        if (q.isEmpty()) { estado.setText("Escribe una palabra."); return; }
        hilos.execute(new Runnable() {
            @Override public void run() {
                final List<String[]> fotos = new ArrayList<>();
                String error = null;
                try { fotos.addAll(deOpenverse(q, 24)); } catch (Exception e) { /* se prueba Commons */ }
                if (fotos.size() < 6) try {
                    String url = "https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
                            + "&gsrnamespace=6&gsrlimit=50&prop=imageinfo&iiprop=url|mime|extmetadata&iiextmetadatafilter=License|LicenseShortName|NonFree&iiurlwidth=330&gsrsearch="
                            + URLEncoder.encode(q + " filetype:bitmap", "UTF-8");
                    JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
                    JSONObject pags = j.optJSONObject("query") == null ? null : j.getJSONObject("query").optJSONObject("pages");
                    if (pags != null) {
                        List<Object[]> orden = new ArrayList<>();
                        java.util.Iterator<String> it = pags.keys();
                        while (it.hasNext()) {
                            JSONObject p = pags.getJSONObject(it.next());
                            JSONArray ii = p.optJSONArray("imageinfo");
                            if (ii == null || ii.length() == 0) continue;
                            JSONObject info = ii.getJSONObject(0);
                            String mime = info.optString("mime");
                            if (!mime.equals("image/jpeg") && !mime.equals("image/png")) continue;
                            if (!sinDerechos(info)) continue;
                            orden.add(new Object[]{p.optInt("index", 99), info.optString("thumburl"), mime});
                        }
                        java.util.Collections.sort(orden, new java.util.Comparator<Object[]>() {
                            @Override public int compare(Object[] x, Object[] y) { return (Integer) x[0] - (Integer) y[0]; }
                        });
                        for (Object[] o : orden) fotos.add(new String[]{(String) o[1], (String) o[2]});
                    }
                } catch (Exception e) {
                    if (fotos.isEmpty()) error = "No he podido buscar. ¿Tienes conexión?";
                }
                final String err = error;
                a.runOnUiThread(new Runnable() {
                    @Override public void run() {
                        if (err != null) { estado.setText(err); return; }
                        if (fotos.isEmpty()) { estado.setText("No hay fotos para \"" + q + "\". Prueba con otra palabra."); return; }
                        rejilla.removeView(estado);
                        pinta(a, h, hilos, rejilla, fotos, nid, hecho);
                    }
                });
            }
        });
    }

    static void pinta(final Activity a, final Hoja h, ExecutorService hilos, LinearLayout rejilla,
                      List<String[]> fotos, final long nid, final Hecho hecho) {
        int lado = (a.getResources().getDisplayMetrics().widthPixels - UI.dp(a, 40) - UI.dp(a, 16)) / 3;
        LinearLayout fila = null;
        for (int i = 0; i < fotos.size(); i++) {
            if (i % 3 == 0) {
                fila = UI.fila(a);
                rejilla.addView(fila);
                UI.margen(fila, a, 0, 0, 0, 8);
            }
            final String[] foto = fotos.get(i);
            final ImageView im = new ImageView(a);
            im.setScaleType(ImageView.ScaleType.CENTER_CROP);
            im.setBackground(UI.redondo(UI.PIEDRA, 10, a));
            im.setClipToOutline(true);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(lado, lado);
            if (i % 3 != 0) lp.leftMargin = UI.dp(a, 8);
            fila.addView(im, lp);
            UI.pulsable(im);
            hilos.execute(new Runnable() {
                @Override public void run() {
                    try {
                        byte[] b = baja(foto[0]);
                        final Bitmap bm = BitmapFactory.decodeByteArray(b, 0, b.length);
                        a.runOnUiThread(new Runnable() { @Override public void run() { im.setImageBitmap(bm); } });
                    } catch (Exception e) { /* se queda gris */ }
                }
            });
            im.setOnClickListener(new View.OnClickListener() {
                @Override public void onClick(View v) {
                    h.cierra();
                    guarda(a, nid, foto, hecho);
                }
            });
        }
        TextView cred = UI.texto(a, "Fotos de Openverse y Wikimedia Commons, solo de dominio público o CC0 (sin derechos de autor).", 11.5f, UI.GRIS);
        rejilla.addView(cred);
    }

    static void guarda(final Activity a, final long nid, final String[] foto, final Hecho hecho) {
        new Thread(new Runnable() {
            @Override public void run() {
                String msg;
                try {
                    // Algo mas grande que la miniatura para que se vea nitida.
                    String url = foto[0].replaceFirst("/(\\d+)px-", "/500px-");
                    byte[] b;
                    try { b = baja(url); } catch (Exception e) { b = baja(foto[0]); }
                    String ext = foto[1].equals("image/png") ? ".png" : ".jpg";
                    String nombre = "memo_" + nid + "_" + (System.currentTimeMillis() % 100000) + ext;
                    try (FileOutputStream o = new FileOutputStream(new File(Col.carpetaMedia(a), nombre))) { o.write(b); }
                    Col col = Col.get(a);
                    String[] campos = col.campos(nid);
                    int ult = campos.length - 1;
                    // Si ya tenia una imagen puesta por la app, la cambiamos.
                    campos[ult] = campos[ult].replaceAll("<img src=\"(?:lumo|memo)_[^\"]*\">", "");
                    campos[ult] = campos[ult] + "<img src=\"" + nombre + "\">";
                    col.guardaCampos(nid, campos);
                    msg = null;
                } catch (Exception e) {
                    msg = "No he podido guardar la imagen.";
                }
                final String m = msg;
                a.runOnUiThread(new Runnable() {
                    @Override public void run() {
                        if (m != null) android.widget.Toast.makeText(a, m, android.widget.Toast.LENGTH_LONG).show();
                        else hecho.listo();
                    }
                });
            }
        }).start();
    }

    static byte[] baja(String url) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setRequestProperty("User-Agent", AGENTE);
        c.setConnectTimeout(10000);
        c.setReadTimeout(15000);
        try {
            int code = c.getResponseCode();
            if (code == 429 || code == 503) { Red.pausa(c.getHeaderField("Retry-After")); throw new java.io.IOException("HTTP " + code); }
            if (code != 200) throw new java.io.IOException("HTTP " + code);
            int max = 6 * 1024 * 1024;
            if (c.getContentLength() > max) throw new java.io.IOException("Demasiado grande");
            try (InputStream in = c.getInputStream()) {
                java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
                byte[] b = new byte[16384];
                int n, tot = 0;
                while ((n = in.read(b)) > 0) { tot += n; if (tot > max) throw new java.io.IOException("Demasiado grande"); o.write(b, 0, n); }
                return o.toByteArray();
            }
        } finally { c.disconnect(); }
    }

    // ---------------- Automatico: la foto del articulo de Wikipedia ----------------

    static final java.util.Map<Long, Hecho> ESPERA = new java.util.concurrent.ConcurrentHashMap<>();
    static void avisa(final Activity a, long nid) {
        final Hecho h = ESPERA.remove(nid);
        if (h != null) a.runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(a)) h.listo(); } });
    }
    static final java.util.Set<Long> intentadas = java.util.Collections.synchronizedSet(new java.util.HashSet<Long>());

    /**
     * Palabra alemana de la nota y su traduccion: {aleman, espanol, "s"} si es un sustantivo,
     * {aleman, espanol, "o"} si es verbo, adjetivo, adverbio o expresion corta. null para frases.
     */
    /** Igual que palabras(campos) pero sabiendo el modelo: las notas de inglés buscan en inglés. {palabra, español, "s"|"o", "en"} */
    static String[] palabras(Col col, long mid, String[] campos, long nid) {
        Ingles e = Ingles.de(col.modelos.get(mid), campos, nid);
        if (e == null) return palabras(campos);
        if (e.imagen != null) return null;
        String tipo = Ingles.tipo(e.tipoRaw);
        if (tipo == null || !(tipo.equals("Sustantivo") || tipo.equals("Verbo") || tipo.equals("Adjetivo"))) return null;
        String w = e.palabra.replaceAll("\\s*\\([^)]*\\)", "").trim();
        if (w.isEmpty() || w.split("\\s+").length > 2 || w.contains("/") || w.contains("...")) return null;
        if (e.espRaw.isEmpty()) return null;   // sin traducción no se puede confirmar el significado
        Espanol.R r = Espanol.canonico(e.espRaw, e.enRaw, Espanol.tipoIngles(e.tipoRaw));
        return new String[]{w, r.principal, tipo.equals("Sustantivo") ? "s" : "o", "en", alts(r)};
    }

    static String alts(Espanol.R r) {
        StringBuilder b = new StringBuilder(r.principal);
        for (String a : r.alternativas) b.append('|').append(a);
        return b.toString();
    }

    static String[] palabras(String[] campos) {
        String[] p = palabras0(campos);
        if (p == null || campos.length < 2) return p;
        Espanol.R r = Espanol.canonico(campos[1], campos[0], Texto.tipo(campos[0], campos[1]));
        return new String[]{p[0], r.principal.isEmpty() ? p[1] : r.principal, p[2], "de", alts(r)};
    }

    static String[] palabras0(String[] campos) {
        if (campos.length < 2) {
            String[] s = campos.length == 1 ? Texto.sustantivo(Texto.plano(campos[0])) : null;
            return s == null ? null : new String[]{s[1], "", "s"};
        }
        String tipo = Texto.tipo(campos[0], campos[1]);
        // Frases, adverbios y expresiones largas no tienen una foto que ayude: mejor sin imagen.
        if (tipo == null || tipo.equals("Frase") || tipo.equals("Adverbio") || tipo.equals("Prefijo")) return null;
        String es = Texto.esBusqueda(campos[1], tipo);
        if (es == null) return null;
        String[] s = Texto.sustantivo(Texto.plano(campos[0]));
        if (s != null) return new String[]{s[1].replaceAll("^[a-zäöü]+e\\s+", ""), es, "s"};
        if (tipo.equals("Sustantivo")) {
            String de = Texto.plano(campos[0]).replaceFirst("(?i)^(der|die|das)\\s+", "").replaceAll("\\s*\\([^)]*\\)", "").split(",")[0].trim();
            return new String[]{de, es, "s"};
        }
        if (tipo.equals("Expresión") && es.split(" ").length > 2) return null;
        String[] rf = Texto.reflexivo(campos[0]);
        String[] sp = Texto.separable(campos[0]);
        String de = rf != null ? rf[0].replace("|", "") : sp != null ? sp[1] : Texto.pantalla(Texto.plano(campos[0]));
        de = de.replaceFirst("(?i)^sich\\s+", "").trim();
        if (de.isEmpty()) return null;
        return new String[]{de, es, "o"};
    }

    // ---------------- Licencias: solo dominio público o CC0 ----------------
    // Memo solo usa fotos sin derechos de autor (dominio público o CC0), que se pueden usar con fines comerciales
    // sin pedir permiso ni citar al autor. CC BY, CC BY-SA, NC, ND y las fotos "no libres" de la Wikipedia se descartan.

    /** true si el extmetadata de un imageinfo de Commons dice dominio público o CC0. */
    static boolean sinDerechos(JSONObject info) {
        JSONObject em = info == null ? null : info.optJSONObject("extmetadata");
        if (em == null) return false;
        JSONObject nf = em.optJSONObject("NonFree"), li = em.optJSONObject("License"), lc = em.optJSONObject("LicenseShortName");
        if (nf != null && "true".equalsIgnoreCase(nf.optString("value"))) return false;
        String lic = li == null ? "" : li.optString("value", "").toLowerCase(Locale.ROOT).trim();
        String corto = lc == null ? "" : lc.optString("value", "").toLowerCase(Locale.ROOT).trim();
        if (lic.startsWith("cc0") || lic.equals("pd") || lic.startsWith("pd-") || lic.equals("public domain")) return true;
        return corto.startsWith("cc0") || corto.equals("public domain") || corto.equals("dominio público");
    }

    static final java.util.Map<String, Boolean> LICENCIAS = new java.util.concurrent.ConcurrentHashMap<>();

    /** Pregunta a Commons la licencia del fichero (sin "File:"). Si no está en Commons (fotos locales "no libres"), false. */
    static boolean ficheroSinDerechos(String fichero) {
        if (fichero == null || fichero.trim().isEmpty()) return false;
        String f = fichero.trim().replace('_', ' ');
        Boolean v = LICENCIAS.get(f);
        if (v != null) return v;
        boolean ok = false;
        try {
            String url = "https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata"
                    + "&iiextmetadatafilter=License|LicenseShortName|NonFree&titles=" + URLEncoder.encode("File:" + f, "UTF-8");
            JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
            JSONObject pags = j.optJSONObject("query") == null ? null : j.getJSONObject("query").optJSONObject("pages");
            if (pags != null) {
                java.util.Iterator<String> it = pags.keys();
                while (it.hasNext()) {
                    JSONObject p = pags.getJSONObject(it.next());
                    JSONArray ii = p.optJSONArray("imageinfo");
                    if (!p.has("missing") && ii != null && ii.length() > 0 && sinDerechos(ii.getJSONObject(0))) ok = true;
                }
            }
        } catch (Exception e) { return false; } // sin red no se guarda: se vuelve a preguntar
        LICENCIAS.put(f, ok);
        return ok;
    }

    /** Para URLs de upload.wikimedia.org: solo vale si el fichero está en Commons y es dominio público o CC0. */
    static boolean urlSinDerechos(String url) {
        String f = ficheroDeUrl(url);
        return f != null && ficheroSinDerechos(f);
    }

    /** ".../wikipedia/commons/thumb/a/ab/Nombre.jpg/500px-Nombre.jpg" o ".../wikipedia/commons/a/ab/Nombre.jpg" -> "Nombre.jpg".
     *  Las fotos de /wikipedia/en/ (o de/es…) son locales de esa Wikipedia, casi siempre con derechos: null. */
    static String ficheroDeUrl(String url) {
        if (url == null) return null;
        int i = url.indexOf("/wikipedia/commons/");
        if (i < 0) return null;
        String[] t = url.substring(i + "/wikipedia/commons/".length()).split("/");
        int k = t.length > 0 && t[0].equals("thumb") ? 3 : 2;
        if (t.length <= k) return null;
        try { return java.net.URLDecoder.decode(t[k], "UTF-8"); } catch (Exception e) { return null; }
    }

    /** Para la foto automática: la primera de Openverse cuyo título o etiquetas contienen al menos la mitad
     *  de las palabras buscadas (y no es un mapa, logo…), o null. */
    static String deOpenverseRelevante(String q) throws Exception {
        List<String[]> r = deOpenverse(q, 20);
        for (String[] f : r) {
            String texto = f.length > 2 ? f[2] : "";
            if (!fea(texto, q) && relevancia(texto, q) >= 0.5) return f[0];
        }
        return null;
    }

    /** Fotos de Openverse (Flickr, museos…): busca por lo que muestra la foto, no por el nombre del fichero. {url, mime, título y etiquetas} */
    static List<String[]> deOpenverse(String q, int n) throws Exception {
        List<String[]> r = new ArrayList<>();
        String url = "https://api.openverse.org/v1/images/?mature=false&license=cc0,pdm&extension=jpg,png&page_size=" + n + "&q=" + URLEncoder.encode(q, "UTF-8");
        JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
        JSONArray rs = j.optJSONArray("results");
        if (rs == null) return r;
        for (int i = 0; i < rs.length(); i++) {
            JSONObject o = rs.getJSONObject(i);
            String lic = o.optString("license", "").toLowerCase(Locale.ROOT);
            if (!lic.equals("cc0") && !lic.equals("pdm")) continue;
            String th = o.optString("thumbnail", "");
            if (th.isEmpty()) th = o.optString("url", "");
            if (th.isEmpty()) continue;
            String ft = o.optString("filetype", "jpg");
            StringBuilder tx = new StringBuilder(o.optString("title", ""));
            JSONArray tags = o.optJSONArray("tags");
            if (tags != null) for (int k = 0; k < tags.length(); k++) { JSONObject tg = tags.optJSONObject(k); if (tg != null) tx.append(' ').append(tg.optString("name", "")); }
            r.add(new String[]{th, "png".equals(ft) ? "image/png" : "image/jpeg", tx.toString()});
        }
        return r;
    }

    /** La foto de Commons que mejor encaja con la búsqueda, o null. Antes se cogía el primer resultado libre,
     *  y con búsquedas genéricas («City», «Play») salían mapas, carteles o cosas sin relación. Ahora el título,
     *  la descripción o las categorías del fichero tienen que contener al menos la mitad de las palabras buscadas,
     *  y se descartan mapas, escudos, logos, sellos, escaneos de páginas y grabados. */
    static String deCommons(String q) throws Exception {
        if (q == null || q.trim().isEmpty()) return null;
        return mejorDeCommons(q + " filetype:bitmap", q, 40);
    }

    /** Fotos que Commons marca como «representa» (P180) el concepto de Wikidata qid: es la foto de esa cosa, no una
     *  que solo comparte el nombre. */
    static String deCommonsRepresenta(String qid) throws Exception {
        if (qid == null || !qid.matches("Q\\d+")) return null;
        return mejorDeCommons("haswbstatement:P180=" + qid + " filetype:bitmap", null, 30);
    }

    /** Ejecuta la búsqueda y elige: con "relevante" != null, la de más palabras en común (mínimo la mitad);
     *  sin él, la primera libre que no sea fea. */
    static String mejorDeCommons(String busqueda, String relevante, int n) throws Exception {
        String url = "https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
                + "&gsrnamespace=6&gsrlimit=" + n + "&prop=imageinfo&iiprop=url|mime|extmetadata"
                + "&iiextmetadatafilter=License|LicenseShortName|NonFree|ObjectName|ImageDescription|Categories&iiurlwidth=500&gsrsearch="
                + URLEncoder.encode(busqueda, "UTF-8");
        JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
        JSONObject pags = j.optJSONObject("query") == null ? null : j.getJSONObject("query").optJSONObject("pages");
        if (pags == null) return null;
        String mejor = null; int idx = 999; double punt = -1;
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            JSONObject p = pags.getJSONObject(it.next());
            JSONArray ii = p.optJSONArray("imageinfo");
            if (ii == null || ii.length() == 0) continue;
            JSONObject info = ii.getJSONObject(0);
            String mime = info.optString("mime");
            if (!mime.equals("image/jpeg") && !mime.equals("image/png")) continue;
            if (!sinDerechos(info)) continue;
            String texto = p.optString("title", "") + " " + meta(info, "ObjectName") + " " + meta(info, "ImageDescription") + " " + meta(info, "Categories");
            if (fea(texto, relevante == null ? "" : relevante)) continue;
            double r = relevante == null ? 1 : relevancia(texto, relevante);
            if (relevante != null && r < 0.5) continue;
            int i = p.optInt("index", 99);
            if (r > punt || (r == punt && i < idx)) { punt = r; idx = i; mejor = info.optString("thumburl", null); }
        }
        return mejor;
    }

    static String meta(JSONObject info, String campo) {
        JSONObject em = info.optJSONObject("extmetadata");
        JSONObject c = em == null ? null : em.optJSONObject(campo);
        return c == null ? "" : c.optString("value", "").replaceAll("<[^>]+>", " ");
    }

    static final java.util.Set<String> VACIAS_EN = new java.util.HashSet<>(java.util.Arrays.asList(
            "a", "an", "the", "of", "with", "and", "or", "on", "in", "at", "to", "for", "from", "by", "into", "over", "under",
            "his", "her", "their", "its", "is", "are", "being", "some", "two", "three", "while", "near", "next", "using"));

    /** Parte de las palabras de la búsqueda (sin las vacías) que aparecen en el texto: 0..1. Plurales y -ing cuentan. */
    static double relevancia(String texto, String q) {
        String t = " " + Espanol.sinTildes(texto.toLowerCase(Locale.ROOT)).replaceAll("[^a-z0-9]+", " ") + " ";
        int total = 0, dan = 0;
        for (String w : Espanol.sinTildes(q.toLowerCase(Locale.ROOT)).split("[^a-z0-9]+")) {
            if (w.length() < 2 || VACIAS_EN.contains(w)) continue;
            total++;
            String raiz = w.length() > 4 ? w.replaceAll("(ies|es|s|ing|ed)$", "") : w;
            if (raiz.length() < 3) raiz = w;
            if (t.contains(" " + raiz)) dan++;
        }
        return total == 0 ? 0 : dan / (double) total;
    }

    /** Ficheros que casi nunca explican una palabra: mapas, escudos, logos, sellos, páginas escaneadas, grabados… */
    static final String[] FEAS = {"map", "karte", "plan", "diagram", "chart", "graph", "logo", "coat of arms", "wappen", "emblem",
            "flag", "stamp", "briefmarke", "postcard", "ansichtskarte", "scan", "page", "seite", "manuscript", "document",
            "book cover", "title page", "poster", "plakat", "advert", "engraving", "lithograph", "woodcut", "etching", "kupferstich",
            "icon", "symbol", "screenshot", "text", "infobox", "signature", "unterschrift", "patent", "blueprint", "schematic"};

    static boolean fea(String texto, String q) {
        String t = " " + texto.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9äöüß]+", " ") + " ";
        String b = " " + q.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9äöüß]+", " ") + " ";
        // Palabra entera (o su plural): «plan» no quita «plant» ni «planet», «map» no quita «maple».
        for (String f : FEAS)
            if ((t.contains(" " + f + " ") || t.contains(" " + f + "s ")) && !b.contains(" " + f + " ") && !b.contains(" " + f + "s ")) return true;
        return false;
    }

    static String norma(String s) {
        return Espanol.sinTildes(s.toLowerCase(Locale.ROOT)).replaceAll("\\s*\\([^)]*\\)", "").replaceAll("^(el|la|los|las|der|die|das|the|to)\\s+", "").trim();
    }

    /**
     * Imagen del artículo "titulo" de la Wikipedia en "idioma", solo si ese artículo enlaza a la Wikipedia
     * en "otro" idioma con un título que coincide con alguna de "esperadas". Si no, null.
     */
    static String confirmada(String idioma, String titulo, String otro, java.util.List<String> esperadas) throws Exception {
        if (titulo == null || titulo.trim().isEmpty()) return null;
        String url = "https://" + idioma + ".wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages|pageprops|langlinks"
                + "&lllang=" + otro + "&piprop=thumbnail&pithumbsize=500&ppprop=disambiguation&titles=" + URLEncoder.encode(titulo.trim(), "UTF-8");
        JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
        JSONObject q = j.optJSONObject("query");
        if (q == null || q.optJSONObject("pages") == null) return null;
        JSONObject pags = q.getJSONObject("pages");
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            JSONObject p = pags.getJSONObject(it.next());
            if (p.has("missing")) continue;
            JSONObject pp = p.optJSONObject("pageprops");
            if (pp != null && pp.has("disambiguation")) continue;
            JSONArray ll = p.optJSONArray("langlinks");
            if (ll == null || ll.length() == 0) continue;
            String enlace = norma(ll.getJSONObject(0).optString("*", ""));
            boolean ok = false;
            for (String e : esperadas) {
                String n = norma(e);
                if (!n.isEmpty() && (enlace.equals(n) || enlace.equals(n + "s") || n.equals(enlace + "s"))) ok = true;
            }
            if (!ok) continue;
            String th = p.optJSONObject("thumbnail") == null ? null : p.getJSONObject("thumbnail").optString("source", null);
            if (th == null) continue;
            String low = th.toLowerCase(Locale.ROOT);
            if (low.contains(".svg") || low.contains("map") || low.contains("karte") || low.contains("flag") || low.contains("coat_of_arms") || low.contains("wappen")) continue;
            if (!urlSinDerechos(th)) continue;
            return th;
        }
        return null;
    }

    /**
     * Foto (P18) del elemento de Wikidata que se llama "palabra" en "idioma" y tiene como nombre o alias
     * en español alguna de "esperadas". Misma idea que confirmada(): si no coincide el significado, null.
     */
    static String deWikidata(String idioma, String palabra, java.util.List<String> esperadas) throws Exception {
        if (palabra == null || palabra.trim().isEmpty()) return null;
        String api = "https://www.wikidata.org/w/api.php?format=json";
        JSONObject b = new JSONObject(new String(baja(api + "&action=wbsearchentities&type=item&limit=6&language=" + idioma
                + "&uselang=" + idioma + "&search=" + URLEncoder.encode(palabra.trim(), "UTF-8")), "UTF-8"));
        JSONArray r = b.optJSONArray("search");
        if (r == null || r.length() == 0) return null;
        StringBuilder ids = new StringBuilder();
        for (int i = 0; i < r.length(); i++) { if (ids.length() > 0) ids.append('|'); ids.append(r.getJSONObject(i).optString("id")); }
        JSONObject e = new JSONObject(new String(baja(api + "&action=wbgetentities&props=labels|aliases|claims&languages=es|" + idioma
                + "&ids=" + URLEncoder.encode(ids.toString(), "UTF-8")), "UTF-8")).optJSONObject("entities");
        if (e == null) return null;
        java.util.Set<String> buenas = new java.util.HashSet<>();
        for (String x : esperadas) { String n = norma(x); if (!n.isEmpty()) buenas.add(n); }
        String buscada = norma(palabra);
        for (String id : ids.toString().split("\\|")) {
            JSONObject en = e.optJSONObject(id);
            if (en == null) continue;
            // El nombre en su idioma tiene que ser la palabra (no basta con que salga en la búsqueda).
            JSONObject lab = en.optJSONObject("labels");
            String propio = lab != null && lab.optJSONObject(idioma) != null ? norma(lab.getJSONObject(idioma).optString("value")) : "";
            if (!propio.equals(buscada)) continue;
            java.util.List<String> nombres = new java.util.ArrayList<>();
            if (lab != null && lab.optJSONObject("es") != null) nombres.add(lab.getJSONObject("es").optString("value"));
            JSONObject al = en.optJSONObject("aliases");
            JSONArray als = al == null ? null : al.optJSONArray("es");
            if (als != null) for (int i = 0; i < als.length(); i++) nombres.add(als.getJSONObject(i).optString("value"));
            boolean ok = false;
            for (String n : nombres) { String m = norma(n); if (buenas.contains(m) || buenas.contains(m + "s") || (m.endsWith("s") && buenas.contains(m.substring(0, m.length() - 1)))) ok = true; }
            if (!ok) continue;
            JSONObject cl = en.optJSONObject("claims");
            JSONArray p18 = cl == null ? null : cl.optJSONArray("P18");
            if (p18 == null || p18.length() == 0) continue;
            JSONObject dv = p18.getJSONObject(0).optJSONObject("mainsnak") == null ? null : p18.getJSONObject(0).getJSONObject("mainsnak").optJSONObject("datavalue");
            String fichero = dv == null ? null : dv.optString("value", null);
            if (fichero == null) continue;
            String low = fichero.toLowerCase(Locale.ROOT);
            if (low.endsWith(".svg") || low.contains("map") || low.contains("karte") || low.contains("flag") || low.contains("wappen")) continue;
            if (!ficheroSinDerechos(fichero)) continue;
            return "https://commons.wikimedia.org/wiki/Special:FilePath/" + URLEncoder.encode(fichero.replace(' ', '_'), "UTF-8").replace("+", "_") + "?width=500";
        }
        return null;
    }

    /** Quita las fotos que la app puso sola (memo_*_w; también lumo_*_w de versiones antiguas). Devuelve cuántas. */
    public static int quitaAutomaticas(android.content.Context a) { return quita(a, false); }

    /** Quita todas las fotos que vienen de Internet a través de Memo, también las del mazo (memo_<nid>.jpg) y las
     *  elegidas en el buscador (memo_<nid>_<n>): antes se aceptaban licencias con derechos (CC BY, BY-SA, NC…).
     *  Las automáticas se vuelven a buscar solo entre fotos de dominio público o CC0. Devuelve cuántas notas cambian. */
    public static int quitaConDerechos(android.content.Context a) { return quita(a, true); }

    static int quita(android.content.Context a, boolean todas) {
        Col col = Col.get(a);
        String fich = todas ? "(?:lumo|memo)_\\d+(?:_w|_\\d+)?\\.(?:jpg|jpeg|png|webp)" : "(?:lumo|memo)_\\d+_w\\.(?:jpg|png)";
        int n = 0;
        java.util.List<long[]> ids = new java.util.ArrayList<>();
        try (android.database.Cursor c = col.db.rawQuery("SELECT id FROM notes WHERE (flds LIKE '%lumo_%' OR flds LIKE '%memo_%')", null)) {
            while (c.moveToNext()) ids.add(new long[]{c.getLong(0)});
        }
        for (long[] k : ids) {
            boolean cambio = false;
            synchronized (col) {
                String[] f = col.campos(k[0]);
                for (int i = 0; i < f.length; i++) {
                    String x = f[i].replaceAll("<img[^>]*src=[\"']?" + fich + "[\"']?[^>]*>", "");
                    if (!x.equals(f[i])) { f[i] = x; cambio = true; }
                }
                if (cambio) { col.guardaCampos(k[0], f); n++; }
            }
            if (cambio) col.aj.quita("sinImg_" + k[0]);
        }
        File[] fs = Col.carpetaMedia(a).listFiles();
        if (fs != null) for (File f : fs) if (f.getName().matches(fich)) f.delete();
        LICENCIAS.clear();
        intentadas.clear();
        return n;
    }

    /**
     * Foto de un artículo de la Wikipedia inglesa, de verdad de esa cosa y libre (dominio público o CC0):
     * 1) la foto principal del artículo, si es libre; 2) la foto (P18) de su elemento de Wikidata; 3) una foto
     * de Commons marcada como «representa» ese elemento. La mayoría de fotos de los artículos son CC BY-SA, así que
     * antes se acababa en la búsqueda de Commons por texto, que traía fotos que no tenían que ver.
     */
    static String deArticulo(String titulo) throws Exception {
        if (titulo == null || titulo.trim().isEmpty()) return null;
        String url = "https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages|pageprops"
                + "&piprop=thumbnail&pithumbsize=500&ppprop=disambiguation|wikibase_item&titles=" + URLEncoder.encode(titulo.trim(), "UTF-8");
        JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
        JSONObject q = j.optJSONObject("query");
        if (q == null || q.optJSONObject("pages") == null) return null;
        JSONObject pags = q.getJSONObject("pages");
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            JSONObject p = pags.getJSONObject(it.next());
            if (p.has("missing")) continue;
            JSONObject pp = p.optJSONObject("pageprops");
            if (pp != null && pp.has("disambiguation")) continue;
            JSONObject th = p.optJSONObject("thumbnail");
            String src = th == null ? null : th.optString("source", null);
            if (src != null && !src.toLowerCase(Locale.ROOT).contains(".svg") && !fea(ficheroDeUrl(src) == null ? "" : ficheroDeUrl(src), titulo) && urlSinDerechos(src)) return src;
            String qid = pp == null ? null : pp.optString("wikibase_item", null);
            if (qid == null) continue;
            String f = fotoDeWikidata(qid, titulo);
            if (f != null) return f;
            f = deCommonsRepresenta(qid);
            if (f != null) return f;
        }
        return null;
    }

    /** Foto (P18) libre del elemento qid de Wikidata, o null. */
    static String fotoDeWikidata(String qid, String titulo) throws Exception {
        JSONObject e = new JSONObject(new String(baja("https://www.wikidata.org/w/api.php?format=json&action=wbgetentities&props=claims&ids="
                + URLEncoder.encode(qid, "UTF-8")), "UTF-8")).optJSONObject("entities");
        JSONObject en = e == null ? null : e.optJSONObject(qid);
        JSONObject cl = en == null ? null : en.optJSONObject("claims");
        JSONArray p18 = cl == null ? null : cl.optJSONArray("P18");
        if (p18 == null) return null;
        for (int i = 0; i < p18.length(); i++) {
            JSONObject ms = p18.getJSONObject(i).optJSONObject("mainsnak");
            JSONObject dv = ms == null ? null : ms.optJSONObject("datavalue");
            String fichero = dv == null ? null : dv.optString("value", null);
            if (fichero == null) continue;
            String low = fichero.toLowerCase(Locale.ROOT);
            if (low.endsWith(".svg") || low.endsWith(".gif") || low.endsWith(".tif") || low.endsWith(".tiff") || fea(fichero, titulo)) continue;
            if (!ficheroSinDerechos(fichero)) continue;
            return "https://commons.wikimedia.org/wiki/Special:FilePath/" + URLEncoder.encode(fichero.replace(' ', '_'), "UTF-8").replace("+", "_") + "?width=500";
        }
        return null;
    }

    /** URL de la imagen principal del articulo, o null. Se salta las paginas de desambiguacion. */
    static String deWikipedia(String idioma, String titulo) throws Exception {
        if (titulo == null || titulo.isEmpty()) return null;
        String url = "https://" + idioma + ".wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages|pageprops"
                + "&piprop=thumbnail&pithumbsize=500&ppprop=disambiguation&titles=" + URLEncoder.encode(titulo, "UTF-8");
        JSONObject j = new JSONObject(new String(baja(url), "UTF-8"));
        JSONObject q = j.optJSONObject("query");
        if (q == null || q.optJSONObject("pages") == null) return null;
        JSONObject pags = q.getJSONObject("pages");
        java.util.Iterator<String> it = pags.keys();
        while (it.hasNext()) {
            JSONObject p = pags.getJSONObject(it.next());
            if (p.has("missing")) continue;
            JSONObject pp = p.optJSONObject("pageprops");
            if (pp != null && pp.has("disambiguation")) continue;
            JSONObject th = p.optJSONObject("thumbnail");
            String src = th == null ? null : th.optString("source", null);
            if (src != null && urlSinDerechos(src)) return src;
        }
        return null;
    }

    /** Elección del experto para cada tarjeta: nota -> artículo de la Wikipedia inglesa, o "-" (sin foto). res/raw/imagenes.txt */
    static final java.util.Map<Long, String> ELEGIDA = new java.util.HashMap<>();
    static boolean elegidasCargadas;

    static synchronized void cargaElegidas(android.content.Context c) {
        if (elegidasCargadas) return;
        elegidasCargadas = true;
        int id = c.getResources().getIdentifier("imagenes", "raw", c.getPackageName());
        if (id == 0) return;
        try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.InputStreamReader(c.getResources().openRawResource(id), "UTF-8"))) {
            String l;
            while ((l = r.readLine()) != null) {
                int i = l.indexOf('\t');
                if (i > 0) try { ELEGIDA.put(Long.parseLong(l.substring(0, i)), l.substring(i + 1).trim()); } catch (NumberFormatException e) { /* nada */ }
            }
        } catch (Exception e) { /* sin lista */ }
    }

    static boolean guarda(Activity a, Col col, long nid, String url) throws Exception {
        if (url.toLowerCase(Locale.ROOT).contains(".svg")) return false;
        byte[] b = baja(url);
        String ext = url.toLowerCase(Locale.ROOT).contains(".png") ? ".png" : ".jpg";
        String nombre = "memo_" + nid + "_w" + ext;
        try (FileOutputStream o = new FileOutputStream(new File(Col.carpetaMedia(a), nombre))) { o.write(b); }
        synchronized (col) {
            String[] campos = col.campos(nid);
            for (String f : campos) if (f.contains("<img")) return false;
            int ult = campos.length - 1;
            campos[ult] = campos[ult] + "<img src=\"" + nombre + "\">";
            col.guardaCampos(nid, campos);
        }
        return true;
    }

    /** Busca y guarda una foto para la nota. Devuelve true si la ha puesto. Llamar fuera del hilo principal. */
    static boolean ponAuto(Activity a, long nid) {
        Col col = Col.get(a);
        String[] campos = col.campos(nid);
        for (String f : campos) if (f.contains("<img")) return false;
        cargaElegidas(a);
        String elegida = ELEGIDA.get(nid);
        if ("-".equals(elegida)) return false;          // el experto dice que una foto no ayuda aquí
        String[] pal = elegida != null ? new String[]{""} : palabras(col, col.modeloDe(nid), campos, nid);
        if (pal == null) return false;
        try {
            if (elegida != null && (elegida.startsWith("f:") || elegida.startsWith("u:")) && deApk(a, col, nid)) return true;
            if (elegida != null) {
                // "Artículo|Otro artículo|c:búsqueda en Commons": se prueba en orden hasta que uno tenga foto.
                for (String op : elegida.split("\\|")) {
                    op = op.trim();
                    if (op.isEmpty()) continue;
                    String url = null;
                    if (op.startsWith("f:")) {
                        // Foto revisada a mano: fichero concreto de Commons; se vuelve a comprobar la licencia.
                        String f = op.substring(2).trim();
                        if (ficheroSinDerechos(f)) url = "https://commons.wikimedia.org/wiki/Special:FilePath/"
                                + URLEncoder.encode(f.replace(' ', '_'), "UTF-8").replace("+", "_") + "?width=500";
                    } else if (op.startsWith("u:")) {
                        // Foto revisada a mano de Openverse (licencia CC0 o dominio público comprobada al elegirla).
                        url = op.substring(2).trim();
                    } else if (op.startsWith("c:")) {
                        String bq = op.substring(2).trim();
                        // «c:Physician», «c:Television set»: es el nombre de un artículo; primero su foto verificada.
                        if (Character.isUpperCase(bq.charAt(0)) && bq.split("\\s+").length <= 3) url = deArticulo(bq);
                        if (url == null) url = deCommons(bq);
                        if (url == null) try { url = deOpenverseRelevante(bq); } catch (Exception e) { /* nada */ }
                    } else url = deArticulo(op);
                    if (url != null) return guarda(a, col, nid, url);
                }
                return false;
            }
            // Solo se pone foto si la Wikipedia confirma el significado: el artículo en un idioma
            // tiene que enlazar al otro idioma con la misma traducción que la tarjeta.
            // Así "der Leiter" (jefe) no se lleva la foto de una escalera ni la de un pueblo.
            if (pal.length < 5) return false;
            String lang = pal[3];
            java.util.List<String> es = java.util.Arrays.asList(pal[4].split("\\|"));
            java.util.List<String> otra = java.util.Collections.singletonList(pal[0]);
            String url = confirmada(lang, pal[0], "es", es);
            if (url == null) url = confirmada("es", pal[1], lang, otra);
            // Wikidata: el concepto cuyo nombre en alemán/inglés es la palabra y en español la traducción.
            if (url == null && "s".equals(pal[2])) url = deWikidata(lang, pal[0], es);
            return url != null && guarda(a, col, nid, url);
        } catch (Exception e) {
            return false;
        }
    }

    /** Al ver una tarjeta: si es una palabra sin foto, la pone en segundo plano (una vez por nota). */
    public static void auto(final Activity a, final long nid, final Hecho hecho) {
        Col col = Col.get(a);
        if (col.aj.si("sinImg_" + nid, false)) return;
        if (!intentadas.add(nid)) { ESPERA.put(nid, hecho); return; }   // ya se está bajando: avisa al acabar
        Red.POOL.execute(new Runnable() {
            @Override public void run() {
                if (Red.enPausa() || !UI.viva(a)) { intentadas.remove(nid); return; }
                final boolean ok = ponAuto(a, nid);
                if (!ok && Red.enPausa()) intentadas.remove(nid);
                if (ok) a.runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(a)) hecho.listo(); } });
            }
        });
    }

    /** Al empezar a estudiar: baja ya las fotos de las próximas cartas, para que no haya que esperarlas. */
    static final java.util.concurrent.ExecutorService ADELANTA = java.util.concurrent.Executors.newSingleThreadExecutor();
    public static void adelanta(final Activity a, List<Long> nids) {
        Col col = Col.get(a);
        if (!col.aj.imagenesAuto() || !col.aj.mostrarImagenes()) return;
        for (final long nid : nids) {
            if (col.aj.si("sinImg_" + nid, false) || intentadas.contains(nid)) continue;
            ADELANTA.execute(new Runnable() {
                @Override public void run() {
                    if (Red.enPausa() || !UI.viva(a) || !intentadas.add(nid)) return;
                    try { if (ponAuto(a, nid)) avisa(a, nid); else if (Red.enPausa()) { intentadas.remove(nid); ESPERA.remove(nid); } } catch (Exception e) { /* siguiente */ }
                }
            });
        }
    }

    /** Pone foto a todos los sustantivos del mazo que no tienen. */
    public static void todoElMazo(final Activity a, final Col.Deck d, final Runnable fin) {
        final Col col = Col.get(a);
        final List<Long> nids = new ArrayList<>();
        try (android.database.Cursor k = col.db.rawQuery("SELECT DISTINCT n.id, n.flds, n.mid FROM notes n JOIN cards c ON c.nid=n.id WHERE "
                + (d == null ? "1=1" : "c.did IN " + Col.enLista(col.idsSubarbol(d))) + " AND n.flds NOT LIKE '%<img%'", null)) {
            cargaElegidas(a);
            while (k.moveToNext()) {
                String el = ELEGIDA.get(k.getLong(0));
                boolean vale = el != null ? !el.equals("-") : palabras(col, k.getLong(2), k.getString(1).split("\u001f", -1), k.getLong(0)) != null;
                if (vale && !col.aj.si("sinImg_" + k.getLong(0), false)) nids.add(k.getLong(0));
            }
        }
        if (nids.isEmpty()) { android.widget.Toast.makeText(a, d == null ? "Todas las palabras ya tienen imagen." : "Todas las palabras de este mazo ya tienen imagen.", android.widget.Toast.LENGTH_LONG).show(); return; }
        final Hoja h = new Hoja(a, "Poniendo imágenes");
        final TextView estado = UI.texto(a, "0 de " + nids.size() + " palabras…", 14.5f, UI.GRIS);
        h.anade(estado);
        final boolean[] parar = {false};
        TextView stop = UI.boton(a, "Parar", false);
        stop.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { parar[0] = true; } });
        h.anade(stop);
        UI.margen(stop, a, 0, 14, 0, 0);
        stop.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.d.setCancelable(false);
        h.muestra();
        manual = true;
        new Thread(new Runnable() {
            @Override public void run() {
                int hechas = 0, puestas = 0;
                try {
                for (int i = 0; i < nids.size() && !parar[0]; i++) {
                    long nid = nids.get(i);
                    if (Red.enPausa()) {
                        // El servidor pide calma: se espera y se sigue, en vez de cortar.
                        final long seg = Math.max(1, (Red.hasta - System.currentTimeMillis()) / 1000);
                        final String t = hechas + " de " + nids.size() + " palabras · " + puestas + " con foto\nEl servidor pide una pausa, sigo en " + seg + " s…";
                        a.runOnUiThread(new Runnable() { @Override public void run() { estado.setText(t); } });
                        try { Thread.sleep(1000); } catch (InterruptedException e) { break; }
                        i--; continue;
                    }
                    if (ponAuto(a, nid)) puestas++;
                    else if (Red.enPausa()) { i--; continue; }   // falló por la pausa: se repite esta
                    try { Thread.sleep(600); } catch (InterruptedException e) { break; }
                    hechas++;
                    final String t = hechas + " de " + nids.size() + " palabras · " + puestas + " con foto";
                    a.runOnUiThread(new Runnable() { @Override public void run() { estado.setText(t); } });
                }
                } finally { manual = false; }
                final int p = puestas;
                a.runOnUiThread(new Runnable() {
                    @Override public void run() {
                        h.cierra();
                        if (!UI.viva(a)) return;
                        android.widget.Toast.makeText(a, p + " palabras tienen ya su foto. Si alguna no encaja, cámbiala desde ⋯ al estudiar.", android.widget.Toast.LENGTH_LONG).show();
                        fin.run();
                    }
                });
            }
        }).start();
    }

    /** Con Wi-Fi, va poniendo en segundo plano las fotos que faltan, poco a poco, sin que tengas que ver cada tarjeta. */
    static volatile boolean enFondo, manual;
    public static void fondo(final Activity a) {
        final Col col = Col.get(a);
        if (enFondo || col.vacia() || !col.aj.imagenesAuto()) return;
        try {
            android.net.ConnectivityManager cm = (android.net.ConnectivityManager) a.getSystemService(android.content.Context.CONNECTIVITY_SERVICE);
            if (cm == null || cm.getActiveNetworkInfo() == null || !cm.getActiveNetworkInfo().isConnected() || cm.isActiveNetworkMetered()) return;
        } catch (Exception e) { return; }
        cargaElegidas(a);
        final List<Long> nids = new ArrayList<>();
        try (android.database.Cursor k = col.db.rawQuery("SELECT id FROM notes WHERE flds NOT LIKE '%<img%'", null)) {
            while (k.moveToNext()) {
                String el = ELEGIDA.get(k.getLong(0));
                if (el != null && !el.equals("-") && !col.aj.si("sinImg_" + k.getLong(0), false) && !intentadas.contains(k.getLong(0))) nids.add(k.getLong(0));
            }
        } catch (Exception e) { return; }
        if (nids.isEmpty()) return;
        enFondo = true;
        Thread t = new Thread(new Runnable() {
            @Override public void run() {
                try {
                    for (long nid : nids) {
                        if (!UI.viva(a) || manual) break;
                        try { while (Red.enPausa() && UI.viva(a)) Thread.sleep(2000); } catch (InterruptedException e) { break; }
                        if (!intentadas.add(nid)) continue;
                        try { if (ponAuto(a, nid)) avisa(a, nid); else if (Red.enPausa()) intentadas.remove(nid); } catch (Exception e) { /* siguiente */ }
                        try { Thread.sleep(1000); } catch (InterruptedException e) { break; }
                    }
                } finally { enFondo = false; }
            }
        }, "memo-fotos");
        t.setPriority(Thread.MIN_PRIORITY);
        t.setDaemon(true);
        t.start();
    }

    /** Quita las fotos automáticas (memo_<nid>_w) de estas notas, para que se pongan las revisadas a mano. */
    public static int quitaAutomaticasDe(android.content.Context a, java.util.Set<Long> nids) {
        Col col = Col.get(a);
        int n = 0;
        for (long nid : nids) {
            boolean cambio = false;
            synchronized (col) {
                String[] f = col.campos(nid);
                if (f == null) continue;
                for (int i = 0; i < f.length; i++) {
                    String x = f[i].replaceAll("<img[^>]*src=[\"']?(?:lumo|memo)_" + nid + "_w\\.(?:jpg|png)[\"']?[^>]*>", "");
                    if (!x.equals(f[i])) { f[i] = x; cambio = true; }
                }
                if (cambio) { col.guardaCampos(nid, f); n++; }
            }
            if (cambio) {
                col.aj.quita("sinImg_" + nid);
                new File(Col.carpetaMedia(a), "memo_" + nid + "_w.jpg").delete();
                new File(Col.carpetaMedia(a), "memo_" + nid + "_w.png").delete();
            }
            intentadas.remove(nid);
        }
        return n;
    }

    /** Foto revisada que va dentro del APK (assets/fotos_en/<nid>.jpg): se copia a la colección sin internet. */
    static boolean deApk(android.content.Context a, Col col, long nid) {
        // Primero lo barato: si la nota no existe o ya tiene foto, no se lee nada del APK.
        if (col.modeloDe(nid) == 0) return false;
        for (String f : col.campos(nid)) if (f.contains("<img")) return false;
        byte[] b;
        try (java.io.InputStream in = a.getAssets().open("fotos_en/" + nid + ".jpg")) {
            java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[16384]; int r;
            while ((r = in.read(buf)) > 0) o.write(buf, 0, r);
            b = o.toByteArray();
        } catch (Exception e) { return false; }
        String nombre = "memo_" + nid + "_w.jpg";
        synchronized (col) {
            String[] campos = col.campos(nid);
            for (String f : campos) if (f.contains("<img")) return false;
            try (FileOutputStream o = new FileOutputStream(new File(Col.carpetaMedia(a), nombre))) { o.write(b); }
            catch (Exception e) { return false; }
            int ult = campos.length - 1;
            campos[ult] = campos[ult] + "<img src=\"" + nombre + "\">";
            col.guardaCampos(nid, campos);
        }
        return true;
    }

    /** Pone de golpe todas las fotos que van en el APK a las tarjetas que aún no tienen (y no se quitaron a mano).
     *  Solo mira las notas que tienen foto en el APK, y lo hace en tandas de 200 dentro de una transacción
     *  para no bloquear la colección (la lista de Tarjetas busca a la vez). */
    public static int ponDelApk(android.content.Context a, java.util.Collection<Long> nids) {
        Col col = Col.get(a);
        java.util.Set<Long> enApk = new java.util.HashSet<>();
        try {
            String[] l = a.getAssets().list("fotos_en");
            if (l != null) for (String x : l) if (x.endsWith(".jpg")) {
                try { enApk.add(Long.parseLong(x.substring(0, x.length() - 4))); } catch (NumberFormatException e) { /* otro archivo */ }
            }
        } catch (Exception e) { return 0; }
        enApk.retainAll(new java.util.HashSet<>(nids));
        if (enApk.isEmpty()) return 0;
        // 4.13: una sola lectura de las notas en vez de dos consultas por foto (eran unas 7.400 en cada arranque).
        java.util.List<Long> faltan = new java.util.ArrayList<>();
        try (android.database.Cursor k = col.db.rawQuery("SELECT id, flds FROM notes", null)) {
            while (k.moveToNext()) {
                long nid = k.getLong(0);
                if (enApk.contains(nid) && !k.getString(1).contains("<img") && !col.aj.si("sinImg_" + nid, false)) faltan.add(nid);
            }
        }
        int n = 0;
        for (int i = 0; i < faltan.size(); i += 200) {
            synchronized (col) {
                col.db.beginTransaction();
                try {
                    for (int j = i; j < Math.min(faltan.size(), i + 200); j++) if (deApk(a, col, faltan.get(j))) n++;
                    col.db.setTransactionSuccessful();
                } finally { col.db.endTransaction(); }
            }
            Thread.yield();
        }
        return n;
    }

    /** Quita la imagen que puso la app (si el usuario no la quiere). */
    public static void quita(Col col, long nid) {
        String[] campos = col.campos(nid);
        boolean cambio = false;
        for (int i = 0; i < campos.length; i++) {
            String n = campos[i].replaceAll("<img src=\"(?:lumo|memo)_[^\"]*\">", "");
            if (!n.equals(campos[i])) { campos[i] = n; cambio = true; }
        }
        if (cambio) col.guardaCampos(nid, campos);
    }

    /** Carga una imagen de la carpeta de multimedia reducida a un ancho maximo. */
    public static Bitmap carga(File f, int ancho) {
        BitmapFactory.Options o = new BitmapFactory.Options();
        o.inJustDecodeBounds = true;
        BitmapFactory.decodeFile(f.getPath(), o);
        int s = 1;
        while (o.outWidth / (s * 2) >= ancho) s *= 2;
        o = new BitmapFactory.Options();
        o.inSampleSize = s;
        return BitmapFactory.decodeFile(f.getPath(), o);
    }
}
