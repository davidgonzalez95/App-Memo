package com.memo.tarjetas;

import android.app.Activity;
import android.content.Context;
import android.graphics.Typeface;
import android.text.Spannable;
import android.view.ActionMode;
import android.view.GestureDetector;
import android.view.Menu;
import android.view.MenuItem;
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
        boolean palabra, oficial, sustantivo, error;
        final List<String[]> sentidos = new ArrayList<>();   // {tipo, "ir · andar · caminar"}
        final List<String[]> enMazos = new ArrayList<>();    // {mazo, traducción}
        String aleman() {
            if (!palabra) return texto;
            if (sustantivo && articulo != null) return articulo + " " + lema + (plural != null && !plural.isEmpty() ? ", " + plural : "");
            return lema;
        }
    }

    // ------------------------------------------------------------------ texto tocable

    /** Prepara un texto del examen: tocar una palabra la traduce; mantener pulsado deja elegir una frase y «Traducir». */
    static void traducible(final Activity a, final TextView t, final Voz voz) {
        t.setText(t.getText(), TextView.BufferType.SPANNABLE);
        t.setTextIsSelectable(true);
        final GestureDetector g = new GestureDetector(a, new GestureDetector.SimpleOnGestureListener() {
            @Override public boolean onSingleTapUp(MotionEvent e) {
                if (t.hasSelection()) return false;
                int off = t.getOffsetForPosition(e.getX(), e.getY());
                int[] p = palabraEn(t.getText(), off);
                if (p == null) return false;
                marca(t, p[0], p[1]);
                muestra(a, t.getText().subSequence(p[0], p[1]).toString(), voz, t);
                return true;
            }
        });
        t.setOnTouchListener(new View.OnTouchListener() {
            @Override public boolean onTouch(View v, MotionEvent e) { g.onTouchEvent(e); return false; }
        });
        t.setCustomSelectionActionModeCallback(new ActionMode.Callback() {
            @Override public boolean onCreateActionMode(ActionMode m, Menu menu) {
                menu.add(0, 0x7e57, 0, "Traducir").setShowAsAction(MenuItem.SHOW_AS_ACTION_ALWAYS);
                return true;
            }
            @Override public boolean onPrepareActionMode(ActionMode m, Menu menu) { return false; }
            @Override public boolean onActionItemClicked(ActionMode m, MenuItem it) {
                if (it.getItemId() != 0x7e57) return false;
                int s = Math.max(0, Math.min(t.getSelectionStart(), t.getSelectionEnd())), f = Math.max(t.getSelectionStart(), t.getSelectionEnd());
                String sel = t.getText().subSequence(s, Math.min(f, t.getText().length())).toString().trim();
                m.finish();
                if (!sel.isEmpty()) { marca(t, s, f); muestra(a, sel, voz, t); }
                return true;
            }
            @Override public void onDestroyActionMode(ActionMode m) { }
        });
    }

    /** Opción de respuesta: tocarla sigue contestando; mantenerla pulsada la traduce entera. */
    static void traducibleLargo(final Activity a, final TextView t, final Voz voz) {
        t.setOnLongClickListener(new View.OnLongClickListener() {
            @Override public boolean onLongClick(View v) {
                String s = t.getText().toString().replaceFirst("^[a-z]\\s{2,}", "").trim();
                if (!s.isEmpty()) muestra(a, s, voz, null);
                return true;
            }
        });
    }

    static int[] palabraEn(CharSequence s, int off) {
        if (off < 0 || off > s.length()) return null;
        int i = Math.min(off, s.length() - 1);
        if (i < 0) return null;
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

    // ------------------------------------------------------------------ hoja

    static void muestra(final Activity a, final String sel0, final Voz voz, final TextView origen) {
        carga(a);
        final String sel = sel0.replaceAll("\\s+", " ").trim();
        final boolean palabra = !sel.contains(" ");
        final Hoja h = new Hoja(a, null);
        if (origen != null) h.d.setOnDismissListener(new android.content.DialogInterface.OnDismissListener() {
            @Override public void onDismiss(android.content.DialogInterface d) { marca(origen, 0, 0); }
        });
        LinearLayout cab = UI.fila(a);
        cab.setGravity(android.view.Gravity.CENTER_VERTICAL);
        TextView tt = UI.negrita(a, sel, palabra ? 22 : 17, UI.TINTA);
        cab.addView(tt, UI.lpPeso(1));
        TextView oir = UI.chipColor(a, "▶  Escuchar", UI.VERDE, UI.VERDE_SUAVE);
        oir.setPadding(UI.dp(a, 12), UI.dp(a, 6), UI.dp(a, 12), UI.dp(a, 6));
        UI.pulsable(oir);
        oir.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (voz != null) voz.di(sel); } });
        cab.addView(oir);
        UI.margen(oir, a, 12, 0, 0, 0);
        h.anade(cab);
        final LinearLayout cuerpo = UI.columna(a);
        h.anade(cuerpo);
        final TextView cargando = UI.texto(a, "Traduciendo…", 15, UI.GRIS);
        cuerpo.addView(cargando);
        UI.margen(cargando, a, 0, 12, 0, 8);
        h.muestra();
        final Col col = Col.get(a);
        HILO.execute(new Runnable() {
            @Override public void run() {
                final Resultado r = busca(col, sel, palabra);
                a.runOnUiThread(new Runnable() { @Override public void run() {
                    if (!UI.viva(a) || !h.d.isShowing()) return;
                    cuerpo.removeAllViews();
                    pinta(a, h, cuerpo, r, voz);
                } });
            }
        });
    }

    static void pinta(final Activity a, final Hoja h, LinearLayout c, final Resultado r, final Voz voz) {
        if (r.palabra && r.lema != null && !r.lema.equalsIgnoreCase(r.texto)) {
            TextView l = UI.texto(a, "Forma de: " + (r.sustantivo && r.articulo != null ? r.articulo + " " : "") + r.lema, 14, UI.GRIS);
            c.addView(l);
            UI.margen(l, a, 0, 4, 0, 0);
        } else if (r.palabra && r.sustantivo && r.articulo != null) {
            TextView l = UI.texto(a, r.articulo + " " + r.lema + (r.plural != null && !r.plural.isEmpty() ? "  ·  die " + r.plural : ""), 14, UI.GRIS);
            c.addView(l);
            UI.margen(l, a, 0, 4, 0, 0);
        }
        if (r.error) {
            TextView e = UI.texto(a, "No se ha podido traducir. Comprueba la conexión a internet.", 15, UI.ROJO);
            c.addView(e);
            UI.margen(e, a, 0, 12, 0, 0);
        } else {
            TextView tr = UI.negrita(a, r.traduccion, r.palabra ? 20 : 17, UI.TINTA);
            c.addView(tr);
            UI.margen(tr, a, 0, 12, 0, 0);
            for (String[] s : r.sentidos) {
                TextView x = UI.texto(a, "", 14.5f, UI.TINTA);
                android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder();
                sb.append(s[0]);
                sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), 0, sb.length(), 0);
                sb.append("   ").append(s[1]);
                x.setText(sb);
                c.addView(x);
                UI.margen(x, a, 0, 6, 0, 0);
            }
        }
        c.addView(UI.linea(a));
        UI.margen(c.getChildAt(c.getChildCount() - 1), a, 0, 16, 0, 12);
        // ¿Ya está en tus mazos?
        if (!r.enMazos.isEmpty()) {
            StringBuilder sb = new StringBuilder();
            for (String[] m : r.enMazos) { if (sb.length() > 0) sb.append('\n'); sb.append(m[0]).append(m[1].isEmpty() ? "" : "  ·  " + m[1]); }
            TextView y = UI.negrita(a, "Ya está en tus mazos", 15, UI.VERDE);
            c.addView(y);
            TextView d = UI.texto(a, sb.toString(), 14, UI.GRIS);
            c.addView(d);
            UI.margen(d, a, 0, 2, 0, 0);
        } else {
            TextView y = UI.texto(a, "No está en tus mazos", 15, UI.TINTA);
            y.setTypeface(Typeface.DEFAULT_BOLD);
            c.addView(y);
        }
        if (r.palabra) {
            String n = r.nivel == null ? "Nivel: sin datos (palabra poco frecuente, C1 o más)"
                    : "Nivel " + r.nivel + (r.oficial ? "  ·  lista oficial Goethe" : "  ·  aproximado por frecuencia");
            TextView nv = UI.texto(a, n, 14, UI.GRIS);
            c.addView(nv);
            UI.margen(nv, a, 0, 4, 0, 0);
        }
        if (r.error || !r.enMazos.isEmpty()) return;
        // Añadir: se puede retocar antes de guardar.
        final Col col = Col.get(a);
        if (col.vacia() || col.mazos.isEmpty()) return;
        final EditText de = UI.campo(a, "Alemán");
        de.setText(r.aleman());
        final EditText es = UI.campo(a, "Español");
        es.setText(r.palabra && r.tradLema != null ? r.tradLema : r.traduccion);
        TextView lt = UI.texto(a, "Tarjeta nueva", 12.5f, UI.GRIS);
        c.addView(lt);
        UI.margen(lt, a, 2, 18, 0, 4);
        for (EditText e : new EditText[]{de, es}) {
            c.addView(e, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(e, a, 0, 0, 0, 8);
            e.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
        final Object[] destino = {mazoPara(col, r.nivel)};   // Col.Deck o String (mazo por crear)
        final TextView chD = UI.chip(a, "", true);
        final Runnable rotula = new Runnable() { @Override public void run() {
            chD.setText("Mazo: " + (destino[0] instanceof Col.Deck ? col.nombreLargo((Col.Deck) destino[0]) : destino[0] + " (nuevo)") + "  ▾");
        } };
        rotula.run();
        UI.pulsable(chD);
        chD.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja e = new Hoja(a, "Mazo");
                if (destino[0] instanceof String) e.opcion(destino[0] + " (nuevo)", "✓", null);
                for (final Col.Deck d : col.hojasOrdenadas().values()) {
                    if (col.oculto(d)) continue;
                    e.opcion(col.nombreLargo(d), d == destino[0] ? "✓" : null, new Runnable() { @Override public void run() { destino[0] = d; rotula.run(); } });
                }
                e.muestra();
            }
        });
        c.addView(chD);
        UI.margen(chD, a, 0, 0, 0, 10);
        final TextView anadir = UI.boton(a, "Añadir al mazo", true);
        anadir.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                String sDe = de.getText().toString().trim(), sEs = es.getText().toString().trim();
                if (sDe.isEmpty() || sEs.isEmpty()) { Toast.makeText(a, "Falta el alemán o el español.", Toast.LENGTH_SHORT).show(); return; }
                Col.Deck d = destino[0] instanceof Col.Deck ? (Col.Deck) destino[0] : col.mazos.get(col.creaMazo((String) destino[0]));
                if (d == null) { Toast.makeText(a, "No se pudo crear el mazo.", Toast.LENGTH_LONG).show(); return; }
                Col.Model m = modeloDe(col, d);
                if (m == null) { Toast.makeText(a, "Primero importa tu colección.", Toast.LENGTH_LONG).show(); return; }
                String[] campos = new String[m.campos.size()];
                java.util.Arrays.fill(campos, "");
                campos[0] = android.text.TextUtils.htmlEncode(sDe);
                if (campos.length > 1) campos[1] = android.text.TextUtils.htmlEncode(sEs);
                final long nid = col.anadeNotaId(d.id, m, campos);
                Toast.makeText(a, "Añadida a " + col.nombre(d), Toast.LENGTH_SHORT).show();
                anadir.setEnabled(false);
                anadir.setText("Añadida a " + col.nombre(d));
                anadir.setAlpha(0.6f);
                if (nid != 0 && col.aj.mostrarImagenes()) {
                    final TextView foto = UI.texto(a, "Buscando foto…", 13.5f, UI.GRIS);
                    final LinearLayout padre = (LinearLayout) anadir.getParent();
                    padre.addView(foto);
                    UI.margen(foto, a, 0, 10, 0, 0);
                    Imagenes.auto(a, nid, new Imagenes.Hecho() { @Override public void listo() { ponFoto(a, padre, foto, nid); } });
                    // Si no hay una foto que confirme el significado, mejor sin foto (se avisa a los 12 s).
                    foto.postDelayed(new Runnable() { @Override public void run() {
                        if (foto.getParent() != null && "Buscando foto…".contentEquals(foto.getText())) foto.setText("Sin foto: no hay una que muestre claramente esta palabra.");
                    } }, 12000);
                }
            }
        });
        c.addView(anadir, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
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
        im.setBackground(UI.redondo(UI.PAPEL, 12, a));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, UI.dp(a, 150));
        lp.gravity = android.view.Gravity.CENTER_HORIZONTAL;
        lp.topMargin = UI.dp(a, 12);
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
