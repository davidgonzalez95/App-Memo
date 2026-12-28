package com.memo.tarjetas;

import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.net.Uri;

import org.json.JSONObject;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.Enumeration;
import java.util.Iterator;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import java.util.zip.ZipOutputStream;

/** Importa un .apkg o .colpkg de AnkiDroid con su progreso y su multimedia. */
public class Importa {

    public interface Avance { void paso(String que); }

    /** Devuelve un resumen para el usuario. Lanza excepcion con un mensaje claro si no se puede. */
    public static String importa(Context ctx, Uri uri, boolean sustituir, Avance av) throws Exception {
        File tmp = new File(ctx.getCacheDir(), "import.zip");
        av.paso("Copiando el archivo…");
        try (InputStream in = ctx.getContentResolver().openInputStream(uri); OutputStream out = new FileOutputStream(tmp)) {
            copia(in, out);
        }
        ZipFile zip;
        try {
            zip = new ZipFile(tmp);
        } catch (Exception e) {
            throw new Exception("El archivo no es un .apkg ni un .colpkg válido.");
        }
        ZipEntry e = zip.getEntry("collection.anki21");
        if (e == null) e = zip.getEntry("collection.anki2");
        if (e == null) {
            zip.close();
            if (tieneEntrada(tmp, "collection.anki21b"))
                throw new Exception("Este archivo usa el formato nuevo comprimido. En AnkiDroid, al exportar, marca \"Compatibilidad con versiones antiguas de Anki\" y vuelve a exportar.");
            throw new Exception("No encuentro la colección dentro del archivo.");
        }
        File base = new File(ctx.getCacheDir(), "import.anki2");
        av.paso("Leyendo tus tarjetas…");
        try (InputStream in = zip.getInputStream(e); OutputStream out = new FileOutputStream(base)) {
            copia(in, out);
        }
        // Algunos exportes antiguos traen collection.anki2 de relleno: comprobamos que haya notas.
        SQLiteDatabase imp = SQLiteDatabase.openDatabase(base.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
        int notas = cuenta(imp, "SELECT count() FROM notes");
        int cartas = cuenta(imp, "SELECT count() FROM cards");
        int repasos = cuenta(imp, "SELECT count() FROM revlog");
        imp.close();
        if (notas == 0) {
            zip.close();
            throw new Exception("La colección del archivo está vacía.");
        }

        // Multimedia
        av.paso("Copiando audio e imágenes…");
        int media = 0;
        ZipEntry me = zip.getEntry("media");
        File dir = Col.carpetaMedia(ctx);
        if (me != null) {
            String json;
            try (InputStream in = zip.getInputStream(me)) { json = new String(lee(in), "UTF-8"); }
            if (json.trim().startsWith("{")) {
                JSONObject mapa = new JSONObject(json);
                Iterator<String> it = mapa.keys();
                while (it.hasNext()) {
                    String k = it.next();
                    ZipEntry f = zip.getEntry(k);
                    if (f == null) continue;
                    String nombre = mapa.getString(k).replace("/", "_");
                    try (InputStream in = zip.getInputStream(f); OutputStream out = new FileOutputStream(new File(dir, nombre))) {
                        copia(in, out);
                    }
                    media++;
                    if (media % 200 == 0) av.paso("Copiando audio e imágenes… " + media);
                }
            }
        }
        // Una copia de Memo trae además la gramática, los temarios y los exámenes.
        JSONObject pro = null;
        ZipEntry pe = zip.getEntry(Progreso.ENTRADA);
        if (pe != null) try (InputStream in = zip.getInputStream(pe)) { pro = new JSONObject(new String(lee(in), "UTF-8")); }
        zip.close();
        tmp.delete();

        av.paso("Guardando…");
        Col col = Col.get(ctx);
        Col.sueltaViejas(base, col.inicioDia());
        if (sustituir || col.vacia()) {
            compruebaColeccion(base);   // antes de tocar la tuya
            boolean habia = !col.vacia();
            pon(ctx, col, base, ".antes");
            if (pro != null) Progreso.guarda(ctx, sustituir && habia ? pro : Progreso.junta(Progreso.lee(ctx), pro, null, true));
        } else if (pro != null) {
            // Copia entera de Memo sobre lo que ya hay: de cada tarjeta queda el progreso más reciente y se suman los repasos.
            return juntaCopia(ctx, col, base, pro, media);
        } else {
            int[] nuevas = mezcla(col, base);
            base.delete();
            try { Correcciones.aplica(col); } catch (Exception x) { /* nada */ }
            if (col.vacia()) throw new Exception("No he podido abrir la colección importada.");
            // Los ajustes de estudio no se tocan: son los tuyos, no los del mazo que se añade.
            String fotos = fotosActualizadas > 0 ? " Fotos actualizadas en " + fotosActualizadas + " tarjetas que ya tenías." : "";
            if (nuevas[0] == 0 && nuevas[1] == 0)
                return "Ya tenías todas esas tarjetas: no se ha añadido nada nuevo. Copiados " + media + " archivos de audio e imagen." + fotos;
            return "Añadidas " + nuevas[0] + " notas y " + nuevas[1] + " tarjetas nuevas (de " + notas + " notas del archivo), con " + media + " archivos de audio e imagen." + fotos;
        }
        if (col.vacia()) throw new Exception("No he podido abrir la colección importada.");
        if (pro == null) ajustesDeAnki(col);
        return notas + " notas, " + cartas + " tarjetas, " + repasos + " repasos y " + media + " archivos de audio e imagen."
                + (pro == null ? "" : " También el progreso de gramática, temarios y exámenes.");
    }

    private static String juntaCopia(Context ctx, Col col, File base, JSONObject pro, int media) throws Exception {
        for (int vez = 0; vez < 3; vez++) {
            Nube.Foto yo = Nube.foto(ctx, "import_aqui.anki2");
            File otra = new File(ctx.getCacheDir(), "import_otra.anki2");
            try {
                Nube.duplica(base, otra);
                Junta j = Junta.mezcla(yo.col, otra, null, false, false, col.inicioDia());
                if (Nube.aplica(ctx, yo.col, Progreso.junta(yo.pro, pro, null, false), yo.sello) == null) continue;   // algo ha cambiado a la vez
                base.delete();
                return "Juntado con lo que ya tenías: " + j.notasDelOtro + " notas nuevas, " + j.repasosDelOtro + " repasos que faltaban y " + media
                        + " archivos de audio e imagen. También el progreso de gramática, temarios y exámenes. De cada tarjeta queda lo más reciente.";
            } finally { yo.col.delete(); otra.delete(); }
        }
        throw new Exception("Algo ha cambiado mientras se importaba. Prueba otra vez.");
    }

    /** Pone otra colección en lugar de la actual, que queda al lado con ese sufijo. Si la nueva no abre, vuelve la de antes. */
    static void pon(Context ctx, Col col, File nueva, String sufijo) throws Exception {
        File destino = Col.fichero(ctx), antes = new File(destino.getPath() + sufijo);
        synchronized (col) {
            col.cierra();
            antes.delete();
            if (destino.exists() && !destino.renameTo(antes)) { col.abre(); throw new Exception("No he podido apartar tu colección actual."); }
            new File(destino.getPath() + "-journal").delete();
            new File(destino.getPath() + "-wal").delete();
            try {
                if (!nueva.renameTo(destino)) { Nube.duplica(nueva, destino); nueva.delete(); }
            } catch (Exception e) { vuelve(ctx, col, sufijo); throw e; }
            col.abre();
            if (col.vacia() && antes.exists()) {
                vuelve(ctx, col, sufijo);
                throw new Exception("La colección del archivo está dañada. Se mantiene la tuya.");
            }
        }
    }

    static void vuelve(Context ctx, Col col, String sufijo) {
        File destino = Col.fichero(ctx), antes = new File(destino.getPath() + sufijo);
        synchronized (col) {
            col.cierra();
            destino.delete();
            antes.renameTo(destino);
            col.abre();
        }
    }

    static void compruebaColeccion(File f) throws Exception {
        SQLiteDatabase t = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READONLY);
        try (Cursor c = t.rawQuery("PRAGMA quick_check", null)) {
            if (!c.moveToFirst() || !"ok".equalsIgnoreCase(c.getString(0))) throw new Exception("El archivo está dañado.");
        } finally { t.close(); }
    }

    static int fotosActualizadas;

    static final java.util.regex.Pattern IMG_MEMO = java.util.regex.Pattern.compile("<img[^>]*src=[\"']?(?:lumo|memo)_[^\"'>\\s]*[\"']?[^>]*>");

    /** Notas que ya tienes y que en el archivo traen una foto de Memo (memo_…): se cambia solo la foto, sin tocar
     *  el texto ni el progreso. Así un mazo con las fotos revisadas se importa con «Añadir» y actualiza las fotos. */
    private static int actualizaFotos(SQLiteDatabase db) {
        int n = 0;
        java.util.List<Object[]> cambios = new java.util.ArrayList<>();
        try (Cursor c = db.rawQuery("SELECT n.id, n.flds, i.flds FROM notes n JOIN imp.notes i ON i.id=n.id WHERE i.flds LIKE '%<img%memo_%' AND i.flds<>n.flds", null)) {
            while (c.moveToNext()) {
                java.util.regex.Matcher m = IMG_MEMO.matcher(c.getString(2));
                StringBuilder nuevas = new StringBuilder();
                while (m.find()) nuevas.append(m.group());
                if (nuevas.length() == 0) continue;
                String[] f = c.getString(1).split("\u001f", -1);
                for (int k = 0; k < f.length; k++) f[k] = IMG_MEMO.matcher(f[k]).replaceAll("");
                f[f.length - 1] = f[f.length - 1] + nuevas;
                String flds = android.text.TextUtils.join("\u001f", f);
                if (!flds.equals(c.getString(1))) cambios.add(new Object[]{c.getLong(0), flds});
            }
        }
        long ahora = System.currentTimeMillis() / 1000;
        for (Object[] x : cambios) {
            android.content.ContentValues v = new android.content.ContentValues();
            v.put("flds", (String) x[1]); v.put("mod", ahora); v.put("usn", -1);
            n += db.update("notes", v, "id=" + x[0], null);
        }
        return n;
    }

    /** Añade un mazo exportado a la coleccion que ya hay, sin pisar lo que existe (salvo las fotos de Memo, ver actualizaFotos). */
    private static int[] mezcla(Col col, File base) throws Exception {
        // Los días de repaso se cuentan desde que se creó cada colección: primero se pasan a los de esta.
        Junta.iguala(base, Junta.crt(base), col.crt);
        synchronized (col) { return mezclaCon(col, base); }
    }

    private static int[] mezclaCon(Col col, File base) throws Exception {
        SQLiteDatabase db = col.db;
        int n0 = cuenta(db, "SELECT count() FROM notes"), c0 = cuenta(db, "SELECT count() FROM cards");
        db.execSQL("ATTACH DATABASE '" + base.getPath().replace("'", "''") + "' AS imp");
        db.beginTransaction();
        try {
            if (!col.esquemaNuevo) {
                Cursor c = db.rawQuery("SELECT decks, models, dconf FROM imp.col", null);
                c.moveToFirst();
                JSONObject dI = new JSONObject(c.getString(0)), mI = new JSONObject(c.getString(1)), cI = new JSONObject(c.getString(2));
                c.close();
                c = db.rawQuery("SELECT decks, models, dconf FROM col", null);
                c.moveToFirst();
                JSONObject d = new JSONObject(c.getString(0)), m = new JSONObject(c.getString(1)), cf = new JSONObject(c.getString(2));
                c.close();
                // Un mazo que ya existe con ese nombre pero con otro id (creado por separado): sus tarjetas van al que ya hay.
                for (Iterator<String> it = dI.keys(); it.hasNext(); ) {
                    String k = it.next();
                    Col.Deck ya = d.has(k) ? null : porNombre(col, dI.getJSONObject(k).optString("name"));
                    if (ya == null) continue;
                    db.execSQL("UPDATE imp.cards SET did=" + ya.id + " WHERE did=" + Long.parseLong(k));
                    it.remove();
                }
                junta(d, dI); junta(m, mI); junta(cf, cI);
                android.content.ContentValues v = new android.content.ContentValues();
                v.put("decks", d.toString()); v.put("models", m.toString()); v.put("dconf", cf.toString());
                db.update("col", v, null, null);
            } else {
                for (String t : new String[]{"decks", "notetypes", "fields", "templates", "deck_config"}) {
                    db.execSQL("INSERT OR IGNORE INTO " + t + " SELECT * FROM imp." + t);
                }
            }
            fotosActualizadas = actualizaFotos(db);
            db.execSQL("INSERT OR IGNORE INTO notes SELECT * FROM imp.notes");
            db.execSQL("INSERT OR IGNORE INTO cards SELECT * FROM imp.cards");
            db.execSQL("INSERT OR IGNORE INTO revlog SELECT * FROM imp.revlog");
            db.setTransactionSuccessful();
        } finally {
            db.endTransaction();
            db.execSQL("DETACH DATABASE imp");
        }
        col.carga();
        return new int[]{cuenta(db, "SELECT count() FROM notes") - n0, cuenta(db, "SELECT count() FROM cards") - c0};
    }

    private static Col.Deck porNombre(Col col, String nombre) {
        for (Col.Deck d : col.mazos.values()) if (d.id > 0 && d.name.equalsIgnoreCase(nombre)) return d;
        return null;
    }

    /** Copia las opciones del mazo de AnkiDroid (pasos, limites) a los ajustes de la app. */
    private static void ajustesDeAnki(Col col) {
        if (col.esquemaNuevo) return;
        try (Cursor c = col.db.rawQuery("SELECT dconf FROM col", null)) {
            c.moveToFirst();
            JSONObject todos = new JSONObject(c.getString(0));
            JSONObject o = todos.has("1") ? todos.getJSONObject("1") : todos.getJSONObject((String) todos.keys().next());
            JSONObject n = o.getJSONObject("new"), r = o.getJSONObject("rev"), l = o.getJSONObject("lapse");
            col.aj.pon("nuevas", n.optInt("perDay", 20));
            col.aj.pon("repasos", r.optInt("perDay", 200));
            col.aj.pon("pasos", pasos(n.optJSONArray("delays")));
            col.aj.pon("pasosRe", pasos(l.optJSONArray("delays")));
            org.json.JSONArray ints = n.optJSONArray("ints");
            if (ints != null) { col.aj.pon("graduar", ints.optInt(0, 1)); col.aj.pon("facil", ints.optInt(1, 4)); }
            col.aj.pon("minLapso", l.optInt("minInt", 1));
            col.aj.pon("multLapso", (int) Math.round(l.optDouble("mult", 0) * 100));
        } catch (Exception e) { /* se quedan los de siempre */ }
    }

    private static String pasos(org.json.JSONArray a) {
        if (a == null || a.length() == 0) return "10";
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < a.length(); i++) { if (i > 0) sb.append(' '); sb.append(Math.round(a.optDouble(i))); }
        return sb.toString();
    }

    private static void junta(JSONObject a, JSONObject b) throws Exception {
        Iterator<String> it = b.keys();
        while (it.hasNext()) {
            String k = it.next();
            if (!a.has(k)) a.put(k, b.get(k));
        }
    }

    /** Copia de seguridad en formato .colpkg (se puede volver a importar aqui o en AnkiDroid).
     *  El indice "media" va al principio: si algo corta la copia, lo que se haya escrito sigue sirviendo. */
    public static String exporta(Context ctx, Uri uri, Avance av) throws Exception { return exporta(ctx, uri, av, true); }

    /** conMedia = false: solo la colección (tarjetas, progreso y referencias a la multimedia), sin los archivos. Pesa pocos MB. */
    public static String exporta(Context ctx, Uri uri, Avance av, boolean conMedia) throws Exception {
        Col col = Col.get(ctx);
        av.paso("Preparando tus tarjetas…");
        File copiaCol = instantanea(ctx, col);
        File[] fs = conMedia ? Col.carpetaMedia(ctx).listFiles() : null;
        if (fs == null) fs = new File[0];
        java.util.Arrays.sort(fs);
        JSONObject mapa = new JSONObject();
        for (int i = 0; i < fs.length; i++) mapa.put(String.valueOf(i), fs[i].getName());
        try (OutputStream os = abreSalida(ctx, uri); ZipOutputStream z = new ZipOutputStream(new java.io.BufferedOutputStream(os, 1 << 16))) {
            z.putNextEntry(new ZipEntry("media"));
            z.write(mapa.toString().getBytes("UTF-8"));
            z.closeEntry();
            z.putNextEntry(new ZipEntry("collection.anki2"));
            try (InputStream in = new java.io.FileInputStream(copiaCol)) { copia(in, z); }
            finally { copiaCol.delete(); }
            z.closeEntry();
            z.putNextEntry(new ZipEntry(Progreso.ENTRADA));   // Anki no la mira
            z.write(Progreso.lee(ctx).toString().getBytes("UTF-8"));
            z.closeEntry();
            for (int i = 0; i < fs.length; i++) {
                if (i % 100 == 0) av.paso("Copiando audio e imágenes… " + i + " de " + fs.length);
                z.putNextEntry(new ZipEntry(String.valueOf(i)));
                try (InputStream in = new java.io.FileInputStream(fs[i])) { copia(in, z); }
                z.closeEntry();
            }
            av.paso("Terminando…");
            z.finish();
        }
        if (!conMedia) return "Tus tarjetas y todo tu progreso (también gramática, temarios y exámenes), sin audio ni imágenes.";
        return "Tus tarjetas, todo tu progreso (también gramática, temarios y exámenes) y " + fs.length + " archivos de audio e imagen.";
    }

    static OutputStream abreSalida(Context ctx, Uri uri) throws Exception {
        OutputStream os = null;
        try { os = ctx.getContentResolver().openOutputStream(uri, "wt"); } catch (Exception e) { /* algunos proveedores no aceptan "wt" */ }
        if (os == null) os = ctx.getContentResolver().openOutputStream(uri);
        if (os == null) throw new Exception("No se puede escribir en ese sitio.");
        return os;
    }

    /** Copia coherente de la colección (sin cambios a medio escribir). */
    static File instantanea(Context ctx, Col col) throws Exception {
        File out = new File(ctx.getCacheDir(), "export.anki2");
        instantanea(ctx, col, out);
        return out;
    }

    static void instantanea(Context ctx, Col col, File out) throws Exception {
        out.delete();
        synchronized (col) {
            if (col.db == null) throw new Exception("No hay ninguna colección que exportar.");
            try { col.db.rawQuery("PRAGMA wal_checkpoint(FULL)", null).close(); } catch (Exception e) { /* sin WAL */ }
            try (InputStream in = new java.io.FileInputStream(Col.fichero(ctx)); OutputStream o = new FileOutputStream(out)) { copia(in, o); }
        }
    }

    /** Exporta un mazo (con sus submazos) como .apkg: notas, tarjetas, progreso y su multimedia. */
    public static int exportaMazo(Context ctx, Col col, Col.Deck d, Uri uri) throws Exception {
        File f = instantanea(ctx, col);
        java.util.List<Long> ids = col.idsSubarbol(d);
        String lista = Col.enLista(ids);
        java.util.Set<String> usados = new java.util.HashSet<>();
        int cartas;
        SQLiteDatabase db = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
        try {
            db.beginTransaction();
            try {
                db.execSQL("DELETE FROM cards WHERE did NOT IN " + lista + " AND odid NOT IN " + lista);
                db.execSQL("DELETE FROM notes WHERE id NOT IN (SELECT nid FROM cards)");
                db.execSQL("DELETE FROM revlog WHERE cid NOT IN (SELECT id FROM cards)");
                try { db.execSQL("DELETE FROM graves"); } catch (Exception e) { /* nada */ }
                if (col.esquemaNuevo) {
                    // Se conservan el mazo, sus submazos y sus padres (para que el nombre completo exista).
                    java.util.List<Long> keep = new java.util.ArrayList<>(ids);
                    for (Col.Deck p = d.padre; p != null; p = p.padre) keep.add(p.id);
                    keep.add(1L);
                    db.execSQL("DELETE FROM decks WHERE id NOT IN " + Col.enLista(keep));
                } else {
                    Cursor c = db.rawQuery("SELECT decks FROM col", null);
                    c.moveToFirst();
                    JSONObject todos = new JSONObject(c.getString(0)), quedan = new JSONObject();
                    c.close();
                    java.util.Set<String> keep = new java.util.HashSet<>();
                    for (Long i : ids) keep.add(String.valueOf(i));
                    for (Col.Deck p = d.padre; p != null; p = p.padre) keep.add(String.valueOf(p.id));
                    keep.add("1");
                    Iterator<String> it = todos.keys();
                    while (it.hasNext()) { String k = it.next(); if (keep.contains(k)) quedan.put(k, todos.get(k)); }
                    android.content.ContentValues v = new android.content.ContentValues();
                    v.put("decks", quedan.toString());
                    db.update("col", v, null, null);
                }
                db.setTransactionSuccessful();
            } finally { db.endTransaction(); }
            cartas = cuenta(db, "SELECT count() FROM cards");
            java.util.regex.Pattern pm = java.util.regex.Pattern.compile("(?:src=[\"']?([^\"'>]+)|\\[sound:([^\\]]+)\\])");
            try (Cursor c = db.rawQuery("SELECT flds FROM notes", null)) {
                while (c.moveToNext()) {
                    java.util.regex.Matcher m = pm.matcher(c.getString(0));
                    while (m.find()) usados.add(m.group(1) != null ? m.group(1) : m.group(2));
                }
            }
            db.execSQL("VACUUM");
        } finally { db.close(); }
        if (cartas == 0) { f.delete(); throw new Exception("El mazo no tiene tarjetas."); }
        try (OutputStream os = abreSalida(ctx, uri); ZipOutputStream z = new ZipOutputStream(os)) {
            z.putNextEntry(new ZipEntry("collection.anki2"));
            try (InputStream in = new java.io.FileInputStream(f)) { copia(in, z); }
            z.closeEntry();
            JSONObject mapa = new JSONObject();
            int i = 0;
            File dir = Col.carpetaMedia(ctx);
            for (String n : usados) {
                File m = new File(dir, n);
                if (!m.isFile()) continue;
                z.putNextEntry(new ZipEntry(String.valueOf(i)));
                try (InputStream in = new java.io.FileInputStream(m)) { copia(in, z); }
                z.closeEntry();
                mapa.put(String.valueOf(i), n);
                i++;
            }
            z.putNextEntry(new ZipEntry("media"));
            z.write(mapa.toString().getBytes("UTF-8"));
            z.closeEntry();
        } finally { f.delete(); }
        return cartas;
    }

    private static boolean tieneEntrada(File f, String nombre) {
        try (ZipFile z = new ZipFile(f)) {
            Enumeration<? extends ZipEntry> en = z.entries();
            while (en.hasMoreElements()) if (en.nextElement().getName().equals(nombre)) return true;
        } catch (Exception e) { /* nada */ }
        return false;
    }

    private static int cuenta(SQLiteDatabase db, String sql) {
        try (Cursor c = db.rawQuery(sql, null)) { return c.moveToFirst() ? c.getInt(0) : 0; }
        catch (Exception e) { return 0; }
    }

    static void copia(InputStream in, OutputStream out) throws java.io.IOException {
        byte[] b = new byte[64 * 1024];
        int n;
        while ((n = in.read(b)) > 0) out.write(b, 0, n);
    }

    static byte[] lee(InputStream in) throws java.io.IOException {
        java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream();
        copia(in, o);
        return o.toByteArray();
    }
}
