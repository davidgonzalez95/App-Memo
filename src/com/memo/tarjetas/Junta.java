package com.memo.tarjetas;

import android.content.ContentValues;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

/**
 * Junta dos colecciones con su progreso, para la sincronización y para importar una copia de Memo sobre lo que ya hay.
 * Trabaja con archivos, nunca con la colección abierta. Con «base» (cómo quedaron las dos la última vez) se sabe qué ha
 * cambiado en cada lado: lo que solo cambió en uno se toma de ese, y lo que falta en uno es que se borró. Si algo ha
 * cambiado en los dos manda lo más reciente; los repasos se suman siempre. Sin base no se borra nada.
 */
class Junta {
    int notasDelOtro, notasDeAqui, repasosDelOtro, repasosDeAqui, borradasAlli, borradasAqui;

    static class Distintas extends Exception { Distintas(String m) { super(m); } }

    /** El resultado queda en «aqui». «otro» y «base» son copias temporales y también se tocan (se igualan los días). */
    static Junta mezcla(File aqui, File otro, File base, boolean mandaOtro, boolean recupera) throws Exception {
        Junta r = new Junta();
        long crtA = crt(aqui), crtO = crt(otro), crt = mandaOtro ? crtO : crtA;
        iguala(aqui, crtA, crt);
        iguala(otro, crtO, crt);
        if (base != null) iguala(base, crt(base), crt);
        SQLiteDatabase db = SQLiteDatabase.openDatabase(aqui.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
        try {
            if (esNueva(db, "main") != 0) throw new Distintas("La colección de aquí usa otro formato de Anki y no se puede juntar.");
            db.execSQL("ATTACH DATABASE '" + otro.getPath().replace("'", "''") + "' AS o");
            if (esNueva(db, "o") != 0) throw new Distintas("La otra colección usa otro formato de Anki y no se puede juntar.");
            if (base != null) db.execSQL("ATTACH DATABASE '" + base.getPath().replace("'", "''") + "' AS b");
            db.beginTransaction();
            try {
                if (base != null && recupera) for (String t : new String[]{"notes", "cards"})   // «Recuperarlas»: como si nunca se hubieran borrado
                    db.execSQL("DELETE FROM b." + t + " WHERE id NOT IN (SELECT id FROM main." + t + ") OR id NOT IN (SELECT id FROM o." + t + ")");
                if (base != null) {
                    r.borradasAlli = cuenta(db, "SELECT count() FROM b.notes WHERE id IN (SELECT id FROM main.notes) AND id NOT IN (SELECT id FROM o.notes)");
                    r.borradasAqui = cuenta(db, "SELECT count() FROM b.notes WHERE id IN (SELECT id FROM o.notes) AND id NOT IN (SELECT id FROM main.notes)");
                }
                String deBase = base == null ? "" : " AND id NOT IN (SELECT id FROM b.%1$s)";
                r.notasDelOtro = cuenta(db, "SELECT count() FROM o.notes WHERE id NOT IN (SELECT id FROM main.notes)" + String.format(deBase, "notes"));
                r.notasDeAqui = cuenta(db, "SELECT count() FROM main.notes WHERE id NOT IN (SELECT id FROM o.notes)" + String.format(deBase, "notes"));
                r.repasosDelOtro = cuenta(db, "SELECT count() FROM o.revlog WHERE id NOT IN (SELECT id FROM main.revlog)" + String.format(deBase, "revlog"));
                r.repasosDeAqui = cuenta(db, "SELECT count() FROM main.revlog WHERE id NOT IN (SELECT id FROM o.revlog)" + String.format(deBase, "revlog"));

                String gana = mandaOtro ? "o.id=o.id" : "o.id<>o.id";
                tabla(db, "notes", base != null, "(o.mod>m.mod OR (o.mod=m.mod AND " + gana + "))");
                tabla(db, "cards", base != null, "(o.mod>m.mod OR (o.mod=m.mod AND (o.reps>m.reps OR (o.reps=m.reps AND " + gana + "))))");
                tabla(db, "revlog", base != null, null);
                db.execSQL("DELETE FROM main.cards WHERE nid NOT IN (SELECT id FROM main.notes)");
                cabecera(db, base != null, mandaOtro);
                db.setTransactionSuccessful();
            } finally { db.endTransaction(); }
            db.execSQL("DETACH DATABASE o");
            if (base != null) db.execSQL("DETACH DATABASE b");
        } finally { db.close(); }
        Importa.compruebaColeccion(aqui);
        return r;
    }

    private static int cuenta(SQLiteDatabase db, String sql) {
        try (Cursor c = db.rawQuery(sql, null)) { return c.moveToFirst() ? c.getInt(0) : 0; }
    }

    private static int esNueva(SQLiteDatabase db, String cual) {
        return cuenta(db, "SELECT count() FROM " + cual + ".sqlite_master WHERE type='table' AND name='notetypes'");
    }

    /** Filas por id: las que faltan, las que cambian y las que se borraron. gana = cuándo pisa la otra si cambió en los dos (null = no se comparan). */
    private static void tabla(SQLiteDatabase db, String t, boolean base, String gana) {
        List<String> cols = columnas(db, "main", t);
        cols.retainAll(columnas(db, "o", t));
        StringBuilder lista = new StringBuilder();
        for (String c : cols) { if (lista.length() > 0) lista.append(','); lista.append('"').append(c).append('"'); }
        db.execSQL("CREATE TEMP TABLE IF NOT EXISTS quita (id INTEGER PRIMARY KEY)");
        db.execSQL("CREATE TEMP TABLE IF NOT EXISTS toma (id INTEGER PRIMARY KEY)");
        db.execSQL("DELETE FROM temp.quita");
        db.execSQL("DELETE FROM temp.toma");
        db.execSQL("INSERT OR IGNORE INTO temp.toma SELECT id FROM o." + t + " WHERE id NOT IN (SELECT id FROM main." + t + ")"
                + (base ? " AND id NOT IN (SELECT id FROM b." + t + ")" : ""));
        if (base) db.execSQL("INSERT OR IGNORE INTO temp.quita SELECT id FROM main." + t + " WHERE id NOT IN (SELECT id FROM o." + t + ") AND id IN (SELECT id FROM b." + t + ")");
        if (gana != null) {
            String si = base ? "((b.id IS NOT NULL AND NOT " + distinta("m", "b", cols) + ") OR ((b.id IS NULL OR " + distinta("o", "b", cols) + ") AND " + gana + "))" : gana;
            db.execSQL("INSERT OR IGNORE INTO temp.toma SELECT m.id FROM main." + t + " m JOIN o." + t + " o ON o.id=m.id"
                    + (base ? " LEFT JOIN b." + t + " b ON b.id=m.id" : "") + " WHERE " + distinta("m", "o", cols) + " AND " + si);
        }
        db.execSQL("DELETE FROM main." + t + " WHERE id IN (SELECT id FROM temp.quita) OR id IN (SELECT id FROM temp.toma)");
        db.execSQL("INSERT INTO main." + t + " (" + lista + ") SELECT " + lista + " FROM o." + t + " WHERE id IN (SELECT id FROM temp.toma)");
    }

    private static String distinta(String x, String y, List<String> cols) {
        StringBuilder s = new StringBuilder("(");
        for (String c : cols) {
            if (c.equals("id") || c.equals("usn")) continue;
            if (s.length() > 1) s.append(" OR ");
            s.append(x).append(".\"").append(c).append("\" IS NOT ").append(y).append(".\"").append(c).append('"');
        }
        return s.append(')').toString();
    }

    private static List<String> columnas(SQLiteDatabase db, String cual, String t) {
        List<String> r = new ArrayList<>();
        try (Cursor c = db.rawQuery("PRAGMA " + cual + ".table_info(" + t + ")", null)) { while (c.moveToNext()) r.add(c.getString(1)); }
        return r;
    }

    // ---------------- Mazos, tipos de nota y opciones (JSON dentro de «col») ----------------

    private static JSONObject[] lee(SQLiteDatabase db, String cual) throws Exception {
        try (Cursor c = db.rawQuery("SELECT decks, models, dconf FROM " + cual + ".col", null)) {
            c.moveToFirst();
            return new JSONObject[]{new JSONObject(c.getString(0)), new JSONObject(c.getString(1)), new JSONObject(c.getString(2))};
        }
    }

    private static void cabecera(SQLiteDatabase db, boolean base, boolean mandaOtro) throws Exception {
        JSONObject[] a = lee(db, "main"), o = lee(db, "o"), b = base ? lee(db, "b") : new JSONObject[3], r = new JSONObject[3];
        for (int i = 0; i < 3; i++) {
            r[i] = new JSONObject();
            TreeSet<String> ks = new TreeSet<>();
            Iterator<String> it = a[i].keys();
            while (it.hasNext()) ks.add(it.next());
            it = o[i].keys();
            while (it.hasNext()) ks.add(it.next());
            for (String k : ks) {
                JSONObject x = a[i].optJSONObject(k), y = o[i].optJSONObject(k), z = base ? b[i].optJSONObject(k) : null, v;
                String cx = orden(x), cy = orden(y), cz = orden(z);
                if (cx.equals(cy)) v = x;
                else if (base && cx.equals(cz)) v = y;
                else if (base && cy.equals(cz)) v = x;
                else if (x == null || y == null) v = x == null ? y : x;
                else v = x.optLong("mod") != y.optLong("mod") ? (x.optLong("mod") > y.optLong("mod") ? x : y) : mandaOtro ? y : x;
                // Borrado en un lado, pero aún con tarjetas (o es el mazo 1, o un tipo de nota en uso): se queda.
                if (v == null) {
                    String usa = i == 0 ? "SELECT count() FROM main.cards WHERE did=" + Long.parseLong(k) + " OR odid=" + Long.parseLong(k)
                            : i == 1 ? "SELECT count() FROM main.notes WHERE mid=" + Long.parseLong(k) : "SELECT 1";
                    if (!k.equals("1") && cuenta(db, usa) == 0) continue;
                    v = x == null ? y : x;
                }
                r[i].put(k, v);
            }
        }
        // El mismo mazo creado por separado en cada lado: uno solo, con las tarjetas de los dos.
        Map<String, String> porNombre = new HashMap<>();
        List<String> ids = new ArrayList<>();
        Iterator<String> it = r[0].keys();
        while (it.hasNext()) ids.add(it.next());
        java.util.Collections.sort(ids, new java.util.Comparator<String>() {
            @Override public int compare(String x, String y) { return Long.compare(Long.parseLong(x), Long.parseLong(y)); }
        });
        for (String k : ids) {
            String n = r[0].getJSONObject(k).optString("name").toLowerCase(java.util.Locale.ROOT), ya = porNombre.get(n);
            if (ya == null) { porNombre.put(n, k); continue; }
            db.execSQL("UPDATE main.cards SET did=" + Long.parseLong(ya) + " WHERE did=" + Long.parseLong(k));
            db.execSQL("UPDATE main.cards SET odid=" + Long.parseLong(ya) + " WHERE odid=" + Long.parseLong(k));
            r[0].remove(k);
        }
        ContentValues v = new ContentValues();
        v.put("decks", r[0].toString());
        v.put("models", r[1].toString());
        v.put("dconf", r[2].toString());
        db.update("col", v, null, null);
    }

    /** El JSON con las claves en orden, para comparar sin que importe cómo se escribió. */
    static String orden(Object v) throws Exception {
        if (v instanceof JSONObject) {
            JSONObject j = (JSONObject) v;
            TreeSet<String> ks = new TreeSet<>();
            Iterator<String> it = j.keys();
            while (it.hasNext()) ks.add(it.next());
            StringBuilder s = new StringBuilder("{");
            for (String k : ks) if (!k.equals("usn")) s.append(k).append('=').append(orden(j.get(k))).append(';');
            return s.append('}').toString();
        }
        if (v instanceof JSONArray) {
            StringBuilder s = new StringBuilder("[");
            for (int i = 0; i < ((JSONArray) v).length(); i++) s.append(orden(((JSONArray) v).get(i))).append(',');
            return s.append(']').toString();
        }
        return String.valueOf(v);
    }

    // ---------------- Días ----------------

    static long crt(File f) throws Exception {
        SQLiteDatabase db = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READONLY);
        try (Cursor c = db.rawQuery("SELECT crt FROM col", null)) { c.moveToFirst(); return c.getLong(0); }
        finally { db.close(); }
    }

    /** Anki cuenta los días desde que se creó la colección: para juntar dos hay que contarlos desde la misma fecha. */
    private static void iguala(File f, long tiene, long quiere) {
        if (tiene == quiere) return;
        long ahora = System.currentTimeMillis() / 1000, d = (ahora - quiere) / 86400 - (ahora - tiene) / 86400;
        SQLiteDatabase db = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
        try {
            db.beginTransaction();
            try {
                // En las que se aprenden hoy, due es una hora (segundos), no un día.
                db.execSQL("UPDATE cards SET due=due+(" + d + ") WHERE type<>0 AND abs(due)<100000000");
                db.execSQL("UPDATE cards SET odue=odue+(" + d + ") WHERE odid<>0 AND odue<>0 AND abs(odue)<100000000");
                db.execSQL("UPDATE col SET crt=" + quiere);
                db.setTransactionSuccessful();
            } finally { db.endTransaction(); }
        } finally { db.close(); }
    }
}
