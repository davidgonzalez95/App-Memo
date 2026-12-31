package com.memo.tarjetas;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Locale;
import java.util.TreeMap;

/**
 * La coleccion importada de AnkiDroid, abierta tal cual (mismo esquema SQLite).
 * Sirve tanto para el esquema antiguo (11, mazos y modelos en JSON dentro de "col")
 * como para el nuevo (tablas decks, notetypes, fields, templates).
 */
public class Col {

    public static class Deck {
        public long id;
        public String name;          // con "::" entre niveles
        public String hoja;          // ultimo nivel
        public int nivel;
        public List<Deck> hijos = new ArrayList<>();
        public Deck padre;
        public int n, l, r;          // contadores de hoy (ya con limites)
        public int totalCartas;
        public int limN = -1, limR = -1;   // limite propio del mazo (-1 = el general)
        public long conf = 1;
        public int nuevasTot, propias;
    }

    public static class Model {
        public long id;
        public String name;
        public boolean cloze;
        public List<String> campos = new ArrayList<>();
        public List<String[]> plantillas = new ArrayList<>(); // {nombre, qfmt, afmt}
        public int sortf;
    }

    public static class Card {
        public long id, nid, did, mod;
        public int ord, type, queue, ivl, factor, reps, lapses, left, flags;
        public long due;
        public long odid;
    }

    private static Col instancia;

    public final Context ctx;
    public SQLiteDatabase db;
    public long crt;
    public boolean esquemaNuevo;
    public Map<Long, Deck> mazos = new HashMap<>();
    public List<Deck> raices = new ArrayList<>();
    public Map<Long, Model> modelos = new HashMap<>();
    public final Ajustes aj;

    private Col(Context c) {
        ctx = c.getApplicationContext();
        aj = new Ajustes(ctx);
        Espanol.carga(ctx); Ingles.carga(ctx); Gramatica.carga(ctx);
    }

    public static synchronized Col get(Context c) {
        if (instancia == null) instancia = new Col(c);
        if (instancia.db == null) instancia.abre();
        return instancia;
    }

    public static File fichero(Context c) { return new File(c.getFilesDir(), "coleccion.anki2"); }
    public static File carpetaMedia(Context c) {
        File f = new File(c.getFilesDir(), "media");
        if (!f.exists()) f.mkdirs();
        return f;
    }

    public boolean vacia() { return db == null; }

    public synchronized void abre() {
        File f = fichero(ctx);
        if (!f.exists()) { db = null; return; }
        try {
            db = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
            carga();
            indices();
            try { Correcciones.aplica(this); } catch (Exception e) { /* nada */ }
        } catch (Exception e) {
            if (db != null) try { db.close(); } catch (Exception x) { /* nada */ }
            db = null;
        }
    }

    private static final String[][] INDICES = {{"ix_notes_usn", "notes(usn)"}, {"ix_cards_usn", "cards(usn)"}, {"ix_revlog_usn", "revlog(usn)"}, {"ix_cards_nid", "cards(nid)"},
            {"ix_cards_sched", "cards(did, queue, due)"}, {"ix_revlog_cid", "revlog(cid)"}, {"ix_notes_csum", "notes(csum)"}};

    static boolean esIndice(String n) { for (String[] i : INDICES) if (i[0].equals(n)) return true; return false; }

    /** Los índices de Anki, si faltan: por la nube la colección viaja sin ellos (Nube.aligera). */
    private void indices() {
        for (String[] i : INDICES) try { db.execSQL("CREATE INDEX IF NOT EXISTS " + i[0] + " ON " + i[1]); } catch (Exception e) { /* otro formato de Anki */ }
    }

    public synchronized void cierra() {
        if (db != null) db.close();
        db = null;
    }

    private boolean tabla(String n) {
        Cursor c = db.rawQuery("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", new String[]{n});
        boolean b = c.moveToFirst();
        c.close();
        return b;
    }

    public synchronized void carga() throws Exception {
        Cursor c = db.rawQuery("SELECT crt FROM col", null);
        c.moveToFirst();
        crt = c.getLong(0);
        c.close();
        esquemaNuevo = tabla("notetypes");
        mazos.clear();
        modelos.clear();
        if (esquemaNuevo) {
            c = db.rawQuery("SELECT id, name FROM decks", null);
            while (c.moveToNext()) {
                Deck d = new Deck();
                d.id = c.getLong(0);
                d.name = c.getString(1).replace("\u001f", "::");
                mazos.put(d.id, d);
            }
            c.close();
            c = db.rawQuery("SELECT id, name, config FROM notetypes", null);
            while (c.moveToNext()) {
                Model m = new Model();
                m.id = c.getLong(0);
                m.name = c.getString(1);
                byte[] cfg = c.getBlob(2);
                m.cloze = Proto.varint(cfg, 1) == 1;
                m.sortf = (int) Proto.varint(cfg, 2);
                modelos.put(m.id, m);
            }
            c.close();
            c = db.rawQuery("SELECT ntid, name FROM fields ORDER BY ntid, ord", null);
            while (c.moveToNext()) {
                Model m = modelos.get(c.getLong(0));
                if (m != null) m.campos.add(c.getString(1));
            }
            c.close();
            c = db.rawQuery("SELECT ntid, name, config FROM templates ORDER BY ntid, ord", null);
            while (c.moveToNext()) {
                Model m = modelos.get(c.getLong(0));
                if (m == null) continue;
                byte[] cfg = c.getBlob(2);
                m.plantillas.add(new String[]{c.getString(1), Proto.texto(cfg, 1), Proto.texto(cfg, 2)});
            }
            c.close();
        } else {
            c = db.rawQuery("SELECT decks, models FROM col", null);
            c.moveToFirst();
            JSONObject jd = new JSONObject(c.getString(0));
            JSONObject jm = new JSONObject(c.getString(1));
            c.close();
            Iterator<String> it = jd.keys();
            while (it.hasNext()) {
                JSONObject o = jd.getJSONObject(it.next());
                Deck d = new Deck();
                d.id = o.getLong("id");
                d.name = o.getString("name");
                if (!o.isNull("newLimit") && o.has("newLimit")) d.limN = o.optInt("newLimit", -1);
                if (!o.isNull("reviewLimit") && o.has("reviewLimit")) d.limR = o.optInt("reviewLimit", -1);
                d.conf = o.optLong("conf", 1);
                mazos.put(d.id, d);
            }
            it = jm.keys();
            while (it.hasNext()) {
                JSONObject o = jm.getJSONObject(it.next());
                Model m = new Model();
                m.id = o.getLong("id");
                m.name = o.optString("name");
                m.cloze = o.optInt("type") == 1;
                m.sortf = o.optInt("sortf");
                JSONArray fl = o.getJSONArray("flds");
                for (int i = 0; i < fl.length(); i++) m.campos.add(fl.getJSONObject(i).getString("name"));
                JSONArray tm = o.getJSONArray("tmpls");
                for (int i = 0; i < tm.length(); i++) {
                    JSONObject t = tm.getJSONObject(i);
                    m.plantillas.add(new String[]{t.optString("name"), t.optString("qfmt"), t.optString("afmt")});
                }
                modelos.put(m.id, m);
            }
        }
        // Mazos padre que falten (p. ej. solo existe "A::B") para que el arbol cuadre.
        List<Deck> lista = new ArrayList<>(mazos.values());
        Map<String, Deck> porNombre = new HashMap<>();
        for (Deck d : lista) porNombre.put(d.name, d);
        for (Deck d : lista) {
            String[] p = d.name.split("::");
            String acc = "";
            for (int i = 0; i < p.length - 1; i++) {
                acc = i == 0 ? p[0] : acc + "::" + p[i];
                if (!porNombre.containsKey(acc)) {
                    Deck x = new Deck();
                    x.id = -(porNombre.size() + 10);
                    x.name = acc;
                    porNombre.put(acc, x);
                    mazos.put(x.id, x);
                }
            }
        }
        raices.clear();
        List<Deck> orden = new ArrayList<>(mazos.values());
        Collections.sort(orden, new java.util.Comparator<Deck>() {
            @Override public int compare(Deck a, Deck b) { return a.name.compareToIgnoreCase(b.name); }
        });
        for (Deck d : orden) {
            String[] p = d.name.split("::");
            d.nivel = p.length - 1;
            d.hoja = p[p.length - 1];
            d.hijos.clear();
            d.padre = null;
        }
        for (Deck d : orden) {
            int k = d.name.lastIndexOf("::");
            if (k < 0) raices.add(d);
            else {
                Deck p = porNombre.get(d.name.substring(0, k));
                if (p != null) { p.hijos.add(d); d.padre = p; } else raices.add(d);
            }
        }
    }

    // ---------------- Tiempo ----------------

    public int hoy() { return hoyCol(); }

    /** Inicio del dia de estudio actual (segun la hora de corte), en ms. */
    public long inicioDia() {
        java.util.Calendar c = java.util.Calendar.getInstance();
        int corte = aj.horaCorte();
        if (c.get(java.util.Calendar.HOUR_OF_DAY) < corte) c.add(java.util.Calendar.DAY_OF_MONTH, -1);
        c.set(java.util.Calendar.HOUR_OF_DAY, corte);
        c.set(java.util.Calendar.MINUTE, 0);
        c.set(java.util.Calendar.SECOND, 0);
        c.set(java.util.Calendar.MILLISECOND, 0);
        return c.getTimeInMillis();
    }

    /** Inicio del día de estudio de hace n días. Por calendario: con el cambio de hora hay días de 23 y de 25 horas. */
    public long inicioDia(int hace) {
        java.util.Calendar c = java.util.Calendar.getInstance();
        c.setTimeInMillis(inicioDia());
        c.add(java.util.Calendar.DAY_OF_MONTH, -hace);
        return c.getTimeInMillis();
    }

    /** Número del día de estudio al que pertenece un momento, según el reloj local y la hora de corte (0 = 1 ene 1970). */
    public static int diaEstudio(long ms, java.util.TimeZone zona, int corte) {
        return (int) ((ms + zona.getOffset(ms) - corte * 3600000L) / 86400000L);
    }

    public int diaEstudio(long ms) { return diaEstudio(ms, java.util.TimeZone.getDefault(), aj.horaCorte()); }

    /** Día de la colección para cards.due de repaso. Cambia a la hora de corte, como `inicioDia`: contado en segundos
     *  desde crt (como hasta la 4.54) se adelantaba o atrasaba una hora con el horario de verano, o las que hubiera si
     *  se cambia la hora de corte. */
    public int hoyCol() { return diaEstudio(System.currentTimeMillis()) - diaCrt(crt); }

    /** Día de estudio en que empezó la colección (el 0 de cards.due). crt es la hora de corte de ese día en el sitio
     *  donde se creó; vista desde otra zona horaria puede caer en la noche anterior. */
    static int diaCrt(long crt) {
        long local = crt * 1000 + java.util.TimeZone.getDefault().getOffset(crt * 1000);
        return (int) (local / 86400000L) + (local % 86400000L > 12 * 3600000L ? 1 : 0);
    }

    // ---------------- Mazos y contadores ----------------

    public List<Long> idsSubarbol(Deck d) {
        List<Long> r = new ArrayList<>();
        junta(d, r);
        return r;
    }

    /** Los mazos de este árbol a los que hoy aún les toca (nuevas o repasos): el límite de cada submazo vale también al
     *  estudiar el mazo de arriba. */
    private void conCupo(Deck d, boolean nuevas, List<Long> r) {
        if ((nuevas ? d.n : d.r) <= 0) return;
        if (d.id > 0) r.add(d.id);
        for (Deck h : d.hijos) conCupo(h, nuevas, r);
    }

    private String conCupo(Deck d, boolean nuevas) {
        List<Long> r = new ArrayList<>();
        conCupo(d, nuevas, r);
        return " AND did IN " + enLista(r);
    }

    private void junta(Deck d, List<Long> r) {
        if (d.id > 0) r.add(d.id);
        for (Deck h : d.hijos) junta(h, r);
    }

    public static String enLista(List<Long> ids) {
        StringBuilder sb = new StringBuilder("(");
        for (int i = 0; i < ids.size(); i++) { if (i > 0) sb.append(','); sb.append(ids.get(i)); }
        if (ids.isEmpty()) sb.append("0");
        return sb.append(')').toString();
    }

    private int entero(String sql) {
        Cursor c = db.rawQuery(sql, null);
        int v = c.moveToFirst() ? c.getInt(0) : 0;
        c.close();
        return v;
    }

    /** Condición SQL sobre la tarjeta «k»: hoy no toca porque sale (o ya ha salido) su hermana, la otra dirección de la
     *  misma nota. Al responder una, la otra se aparta hasta mañana; si se contaran las dos, el contador bajaría de dos
     *  en dos. De cada nota se cuenta y se enseña solo una: antes la que está en aprendizaje, luego la de repaso y
     *  luego la nueva; a igualdad, la que vence antes. */
    private String espera() {
        if (!aj.si("separarHermanas", true)) return "0";
        String toca = " AND h.due<=" + hoyCol(), antes = "(h.due<k.due OR (h.due=k.due AND h.id<k.id))";
        return "(k.queue IN (0,2,3) AND EXISTS (SELECT 1 FROM cards h WHERE h.nid=k.nid AND h.id<>k.id AND (h.queue=1"
                + " OR h.id IN (SELECT cid FROM revlog WHERE id>=" + inicioDia() + " AND ease>0)"
                + " OR (h.did=k.did AND ((h.queue=3" + toca + " AND (k.queue<>3 OR " + antes + "))"
                + " OR (h.queue=2" + toca + " AND (k.queue=0 OR (k.queue=2 AND " + antes + ")))"
                + " OR (h.queue=0 AND k.queue=0 AND (h.due<k.due OR (h.due=k.due AND (h.ord<k.ord OR (h.ord=k.ord AND h.id<k.id))))))))))";
    }

    /** Lo hecho hoy en un mazo y sus submazos: {tarjetas distintas, respuestas}. Sale del historial, así que no se
     *  pierde al salir del mazo y volver. */
    public synchronized int[] hechoHoy(Deck d) {
        Cursor c = db.rawQuery("SELECT count(DISTINCT cid), count() FROM revlog WHERE id>=" + inicioDia()
                + " AND ease>0 AND cid IN (SELECT id FROM cards WHERE did IN " + enLista(idsSubarbol(d)) + ")", null);
        int[] r = c.moveToFirst() ? new int[]{c.getInt(0), c.getInt(1)} : new int[2];
        c.close();
        return r;
    }

    /** Calcula n/l/r de todos los mazos con los limites diarios. */
    public synchronized void cuenta() {
        if (db == null) return;
        int hoy = hoyCol();
        long ahora = System.currentTimeMillis() / 1000 + 20 * 60;
        long ini = inicioDia();
        // Nuevas y repasos ya hechos hoy, por mazo.
        Map<Long, Integer> nuevasHoy = new HashMap<>(), repHoy = new HashMap<>();
        Cursor c = db.rawQuery("SELECT c.did, r.type, count() FROM revlog r JOIN cards c ON c.id=r.cid " +
                "WHERE r.id > " + ini + " AND (r.type=1 OR (r.type=0 AND r.lastIvl=0)) GROUP BY c.did, r.type", null);
        while (c.moveToNext()) {
            Map<Long, Integer> m = c.getInt(1) == 0 ? nuevasHoy : repHoy;
            m.put(c.getLong(0), c.getInt(2));
        }
        c.close();
        Map<Long, int[]> crudo = new HashMap<>();
        String libre = " AND NOT " + espera();
        c = db.rawQuery("SELECT did, " +
                "sum(queue=0" + libre + "), " +
                "sum((queue=1 AND due<=" + ahora + ") OR (queue=3 AND due<=" + hoy + libre + ")), " +
                "sum(queue=2 AND due<=" + hoy + libre + "), count(), sum(queue=0) FROM cards k GROUP BY did", null);
        while (c.moveToNext()) crudo.put(c.getLong(0), new int[]{c.getInt(1), c.getInt(2), c.getInt(3), c.getInt(4), c.getInt(5)});
        c.close();
        for (Deck d : raices) cuentaNodo(d, crudo, nuevasHoy, repHoy);
    }

    private int[] cuentaNodo(Deck d, Map<Long, int[]> crudo, Map<Long, Integer> nh, Map<Long, Integer> rh) {
        int[] propio = crudo.get(d.id);
        int n = propio == null ? 0 : propio[0], l = propio == null ? 0 : propio[1], r = propio == null ? 0 : propio[2];
        int tot = propio == null ? 0 : propio[3];
        int nt = propio == null ? 0 : propio[4];
        d.propias = tot;
        int hechasN = nh.containsKey(d.id) ? nh.get(d.id) : 0, hechasR = rh.containsKey(d.id) ? rh.get(d.id) : 0;
        for (Deck h : d.hijos) {
            int[] x = cuentaNodo(h, crudo, nh, rh);
            n += x[0]; l += x[1]; r += x[2]; tot += x[3]; hechasN += x[4]; hechasR += x[5]; nt += h.nuevasTot;
        }
        d.n = Math.max(0, Math.min(n, limiteN(d) - hechasN));
        d.l = l;
        d.r = Math.max(0, Math.min(r, limiteR(d) - hechasR));
        d.totalCartas = tot;
        d.nuevasTot = nt;
        return new int[]{d.n, d.l, d.r, tot, hechasN, hechasR};
    }

    // ---------------- Nombres bonitos y mazos ocultos ----------------

    static final String[][] DIC = {{"DEUTSCH", "Deutsch"}, {"VOKABULAR", "Wortschatz"}, {"GRAMATICA", "Grammatik"}, {"VERBEN", "Verben"},
            {"ENGLISH", "English"}, {"VOCABULARY", "Vocabulary"}, {"BASIC", "Basis"}, {"BOOK", "Buch"}, {"DEFAULT", "Standard"}};

    /** "VOKABULAR_A2" se ve como "Vocabulario A2". Si le has puesto nombre, ese. */
    public String nombre(Deck d) {
        String al = aj.texto("alias_" + d.id, null);
        if (al != null && !al.trim().isEmpty()) return al;
        List<String> pal = new ArrayList<>(), niv = new ArrayList<>();
        for (String x : d.hoja.split("[_\\s]+")) {
            if (x.isEmpty() || x.matches("\\d+")) continue;
            if (x.matches("(?i)[A-C][12]")) { niv.add(x.toUpperCase()); continue; }
            String t = null;
            for (String[] e : DIC) if (e[0].equalsIgnoreCase(x)) t = e[1];
            if (t == null) t = x.substring(0, 1).toUpperCase() + x.substring(1).toLowerCase();
            pal.add(t);
        }
        pal.addAll(niv);
        StringBuilder sb = new StringBuilder();
        for (String x : pal) { if (sb.length() > 0) sb.append(' '); sb.append(x); }
        return sb.length() == 0 ? d.hoja : sb.toString();
    }

    public String nombreLargo(Deck d) {
        String r = nombre(d);
        for (Deck p = d.padre; p != null; p = p.padre) r = nombre(p) + " › " + r;
        return r;
    }

    /** Mazos que no usas: sin nada para hoy y sin empezar (o con 0 nuevas al dia). Se pueden mostrar en Ajustes. */
    public boolean oculto(Deck d) {
        if (d.id == 1 && d.totalCartas == 0 && d.hijos.isEmpty()) return true;
        return false;
    }

    public int limiteN(Deck d) {
        int v = aj.entero("limN_" + d.id, -2);
        if (v != -2) return v;
        return d.limN >= 0 ? d.limN : aj.nuevasDia();
    }

    public int limiteR(Deck d) {
        int v = aj.entero("limR_" + d.id, -2);
        if (v != -2) return v;
        return d.limR >= 0 ? d.limR : aj.repasosDia();
    }

    public int pendientesHoy() {
        int t = 0;
        for (Deck d : raices) t += d.n + d.l + d.r;
        return t;
    }

    // ---------------- Cartas ----------------

    public synchronized Card carta(long id) {
        if (db == null) return null;
        Cursor c = db.rawQuery("SELECT id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,flags,odid,mod FROM cards WHERE id=" + id, null);
        Card k = null;
        if (c.moveToFirst()) k = lee(c);
        c.close();
        return k;
    }

    private Card lee(Cursor c) {
        Card k = new Card();
        k.id = c.getLong(0); k.nid = c.getLong(1); k.did = c.getLong(2); k.ord = c.getInt(3);
        k.type = c.getInt(4); k.queue = c.getInt(5); k.due = c.getLong(6); k.ivl = c.getInt(7);
        k.factor = c.getInt(8); k.reps = c.getInt(9); k.lapses = c.getInt(10); k.left = c.getInt(11);
        k.flags = c.getInt(12); k.odid = c.getLong(13); k.mod = c.getLong(14);
        return k;
    }

    /** Siguiente carta del mazo (con submazos), o null si ya no queda nada hoy. */
    public synchronized Card siguiente(Deck d, long saltar) {
        cuenta();
        String ids = enLista(idsSubarbol(d));
        long ahora = System.currentTimeMillis() / 1000;
        int hoy = hoyCol();
        String base = "SELECT id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,flags,odid,mod FROM cards k WHERE did IN " + ids;
        // Nunca dos tarjetas de la misma nota seguidas (ES→DE y DE→ES de «Erfolg»): primero se busca sin las
        // hermanas de las últimas notas vistas; solo si no queda otra cosa, se aceptan.
        if (!recientes.isEmpty()) {
            Card k = siguiente0(d, base + " AND nid NOT IN " + enLista(new ArrayList<>(recientes)), saltar, ahora, hoy);
            if (k != null) return k;
        }
        return siguiente0(d, base, saltar, ahora, hoy);
    }

    /** Notas de las últimas tarjetas respondidas (la más reciente al final). */
    final java.util.LinkedList<Long> recientes = new java.util.LinkedList<>();
    static final int RECIENTES = 6;

    void vista(long nid) {
        recientes.remove(Long.valueOf(nid));
        recientes.addLast(nid);
        while (recientes.size() > RECIENTES) recientes.removeFirst();
    }

    /** Orden aleatorio dentro del mismo día de vencimiento (como «Fecha y luego aleatorio» de Anki): una semilla
     *  por día, así el orden no cambia al salir y volver a entrar, pero cada día es distinto. */
    String azar() {
        long s = (inicioDia() / 86400000L) * 7919L % 99989L + 1;
        return "((id % 99991) * " + s + ") % 99991";
    }

    private Card siguiente0(Deck d, String base, long saltar, long ahora, int hoy) {
        String sel = base + " AND id<>" + saltar, libre = " AND NOT " + espera(), cupoN = conCupo(d, true), cupoR = conCupo(d, false);
        // 1. Aprendiendo con la hora cumplida.
        Card k = una(sel + " AND queue=1 AND due<=" + ahora + " ORDER BY due LIMIT 1");
        if (k != null) return k;
        // Orden elegido en Ajustes › Diario: 0 mezclado, 1 rojas › nuevas › repaso, 2 rojas › repaso › nuevas.
        int orden = aj.entero("ordenCola", 1);
        if (orden != 0) {
            // Rojas también las de aprendizaje de más de un día (queue 3).
            k = una(sel + " AND queue=3 AND due<=" + hoy + libre + " ORDER BY due, " + azar() + " LIMIT 1");
            if (k != null) return k;
            String nuevas = sel + cupoN + " AND queue=0" + libre + " ORDER BY due, ord LIMIT 1";
            String repaso = sel + cupoR + " AND queue=2 AND due<=" + hoy + libre + " ORDER BY due, " + azar() + " LIMIT 1";
            String[] cola = orden == 1 ? new String[]{nuevas, repaso} : new String[]{repaso, nuevas};
            boolean[] hay = orden == 1 ? new boolean[]{d.n > 0, d.r > 0} : new boolean[]{d.r > 0, d.n > 0};
            for (int i = 0; i < 2; i++) {
                if (!hay[i]) continue;
                k = una(cola[i]);
                if (k != null) return k;
            }
        } else {
        // 2. Alternar repasos y nuevas segun lo que quede.
        boolean tocaNueva = d.n > 0 && (d.r == 0 || (d.n * 3 >= d.r && System.currentTimeMillis() % 3 == 0));
        if (!tocaNueva && d.r > 0) {
            k = una(sel + " AND ((queue=2" + cupoR + " AND due<=" + hoy + ") OR (queue=3 AND due<=" + hoy + "))" + libre + " ORDER BY due, " + azar() + " LIMIT 1");
            if (k != null) return k;
        }
        if (d.n > 0) {
            k = una(sel + cupoN + " AND queue=0" + libre + " ORDER BY due, ord LIMIT 1");
            if (k != null) return k;
        }
        if (d.r > 0) {
            k = una(sel + cupoR + " AND queue=2 AND due<=" + hoy + libre + " ORDER BY due, " + azar() + " LIMIT 1");
            if (k != null) return k;
        }
        }
        // Rojas de aprendizaje de más de un día que queden sin repasos detrás (orden mezclado).
        k = una(sel + " AND queue=3 AND due<=" + hoy + libre + " ORDER BY due, " + azar() + " LIMIT 1");
        if (k != null) return k;
        // 3. Aprendiendo que vence en menos de 20 minutos: mejor que acabar.
        k = una(sel + " AND queue=1 AND due<=" + (ahora + 20 * 60) + " ORDER BY due LIMIT 1");
        if (k != null) return k;
        if (saltar != 0) return una(base + " AND queue=1 AND due<=" + (ahora + 20 * 60) + " ORDER BY due LIMIT 1");
        return null;
    }

    /** Notas de las próximas cartas del mazo (aprendiendo, repasos de hoy y nuevas), para adelantar sus fotos. */
    public synchronized List<Long> proximas(Deck d, int n) {
        List<Long> r = new ArrayList<>();
        String ids = enLista(idsSubarbol(d));
        long ahora = System.currentTimeMillis() / 1000;
        int hoy = hoyCol();
        String[] qs = {
            "SELECT nid FROM cards WHERE did IN " + ids + " AND queue=1 AND due<=" + (ahora + 3600) + " ORDER BY due LIMIT " + n,
            "SELECT nid FROM cards WHERE did IN " + ids + " AND queue IN (2,3) AND due<=" + hoy + " ORDER BY due, " + azar() + " LIMIT " + n,
            "SELECT nid FROM cards WHERE did IN " + ids + " AND queue=0 ORDER BY due, ord LIMIT " + n };
        for (String q : qs) {
            Cursor c = db.rawQuery(q, null);
            while (c.moveToNext()) if (!r.contains(c.getLong(0))) r.add(c.getLong(0));
            c.close();
        }
        return r;
    }

    private Card una(String sql) {
        Cursor c = db.rawQuery(sql, null);
        Card k = c.moveToFirst() ? lee(c) : null;
        c.close();
        return k;
    }

    // Con candado, como todo lo que lee la base: los hilos de las fotos preguntan mientras la nube puede estar cambiándola.
    public synchronized String[] campos(long nid) {
        if (db == null) return new String[]{""};
        Cursor c = db.rawQuery("SELECT flds FROM notes WHERE id=" + nid, null);
        String f = c.moveToFirst() ? c.getString(0) : "";
        c.close();
        return f.split("\u001f", -1);
    }

    public synchronized long modeloDe(long nid) {
        if (db == null) return 0;
        Cursor c = db.rawQuery("SELECT mid FROM notes WHERE id=" + nid, null);
        long m = c.moveToFirst() ? c.getLong(0) : 0;
        c.close();
        return m;
    }

    public synchronized void guardaCampos(long nid, String[] campos) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < campos.length; i++) { if (i > 0) sb.append('\u001f'); sb.append(campos[i]); }
        Model m = modelos.get(modeloDe(nid));
        int sf = m == null ? 0 : Math.min(m.sortf, campos.length - 1);
        String sfld = Texto.plano(campos[Math.max(0, sf)]);
        ContentValues v = new ContentValues();
        v.put("flds", sb.toString());
        v.put("sfld", sfld);
        v.put("csum", Texto.csum(Texto.plano(campos[0])));
        v.put("mod", System.currentTimeMillis() / 1000);
        v.put("usn", -1);
        db.update("notes", v, "id=" + nid, null);
    }

    /** Crea una nota nueva con una carta por plantilla (o por hueco en cloze). */
    public synchronized void anadeNota(long did, Model m, String[] campos) {
        db.beginTransaction();
        try { anadeNotaSinTx(did, m, campos); db.setTransactionSuccessful(); }
        finally { db.endTransaction(); }
    }

    /** Muchas notas al mismo mazo en una sola transacción (tarjetas del temario). */
    public synchronized void anadeVarias(long did, Model m, List<String[]> notas) {
        db.beginTransaction();
        try { for (String[] c : notas) anadeNotaSinTx(did, m, c.length >= m.campos.size() ? c : completa(c, m.campos.size())); db.setTransactionSuccessful(); }
        finally { db.endTransaction(); }
    }

    static String[] completa(String[] c, int n) {
        String[] r = new String[n];
        for (int i = 0; i < n; i++) r[i] = i < c.length ? c[i] : "";
        return r;
    }

    /** Igual que anadeNota, pero devuelve el id de la nota nueva (0 si falla). */
    public synchronized long anadeNotaId(long did, Model m, String[] campos) {
        db.beginTransaction();
        try { long nid = anadeNotaSinTx(did, m, campos); db.setTransactionSuccessful(); return nid; }
        catch (Exception e) { return 0; }
        finally { db.endTransaction(); }
    }

    private long anadeNotaSinTx(long did, Model m, String[] campos) {
        long ahora = System.currentTimeMillis();
        long nid = ahora;
        while (entero("SELECT count() FROM notes WHERE id=" + nid) > 0) nid++;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < campos.length; i++) { if (i > 0) sb.append('\u001f'); sb.append(campos[i]); }
        ContentValues v = new ContentValues();
        v.put("id", nid);
        v.put("guid", Long.toString(Math.abs(new java.util.Random().nextLong()), 36));
        v.put("mid", m.id);
        v.put("mod", ahora / 1000);
        v.put("usn", -1);
        v.put("tags", "");
        v.put("flds", sb.toString());
        v.put("sfld", Texto.plano(campos[Math.min(m.sortf, campos.length - 1)]));
        v.put("csum", Texto.csum(Texto.plano(campos[0])));
        v.put("flags", 0);
        v.put("data", "");
        db.insert("notes", null, v);
        int pos = entero("SELECT coalesce(max(due),0)+1 FROM cards WHERE type=0");
        int ncartas = m.cloze ? Math.max(1, Texto.huecosCloze(sb.toString()).size()) : m.plantillas.size();
        List<Integer> ords = new ArrayList<>();
        if (m.cloze) {
            for (int h : Texto.huecosCloze(sb.toString())) ords.add(h - 1);
            if (ords.isEmpty()) ords.add(0);
        } else {
            for (int i = 0; i < ncartas; i++) {
                // Solo si la plantilla tiene contenido con estos campos.
                String q = m.plantillas.get(i)[1];
                if (i == 0 || !Texto.plano(Plantilla.rellena(q, m, campos, i, false, "")).trim().isEmpty()) ords.add(i);
            }
        }
        long cid = ahora;
        for (int ord : ords) {
            while (entero("SELECT count() FROM cards WHERE id=" + cid) > 0) cid++;
            ContentValues c = new ContentValues();
            c.put("id", cid);
            c.put("nid", nid);
            c.put("did", did);
            c.put("ord", ord);
            c.put("mod", ahora / 1000);
            c.put("usn", -1);
            c.put("type", 0); c.put("queue", 0); c.put("due", pos);
            c.put("ivl", 0); c.put("factor", 0); c.put("reps", 0); c.put("lapses", 0);
            c.put("left", 0); c.put("odue", 0); c.put("odid", 0); c.put("flags", 0); c.put("data", "");
            db.insert("cards", null, c);
            cid++;
        }
        return nid;
    }

    /** Borra varias notas (con sus tarjetas) de una vez. */
    public synchronized void borraNotas(java.util.Collection<Long> nids) {
        if (nids.isEmpty()) return;
        db.beginTransaction();
        try {
            List<Long> l = new ArrayList<>(nids);
            for (int i = 0; i < l.size(); i += 500) {
                String in = enLista(l.subList(i, Math.min(l.size(), i + 500)));
                db.execSQL("DELETE FROM cards WHERE nid IN " + in);
                db.execSQL("DELETE FROM notes WHERE id IN " + in);
            }
            db.setTransactionSuccessful();
        } finally { db.endTransaction(); }
    }

    public synchronized void borraNota(long nid) {
        db.beginTransaction();
        try {
            db.execSQL("DELETE FROM cards WHERE nid=" + nid);
            db.execSQL("DELETE FROM notes WHERE id=" + nid);
            db.setTransactionSuccessful();
        } finally { db.endTransaction(); }
    }

    // ---------------- Programacion (SM-2 como Anki) ----------------

    /** Resultado de responder: nuevo estado de la carta. */
    public static class Paso {
        public int type, queue, ivl, factor, left;
        public long due;
        public long segundos;  // para la etiqueta: hasta cuando
    }

    public Paso calcula(Card k, int ease) {
        Paso p = new Paso();
        p.type = k.type; p.queue = k.queue; p.ivl = k.ivl; p.factor = k.factor == 0 ? aj.facilidadInicial() : k.factor;
        p.left = k.left;
        long ahora = System.currentTimeMillis() / 1000;
        int hoy = hoyCol();
        boolean aprendiendo = k.queue == 0 || k.queue == 1 || k.queue == 3;
        if (k.queue < 0) aprendiendo = k.type != 2;
        if (aprendiendo) {
            boolean reaprende = k.type == 3;
            int[] pasos = reaprende ? aj.pasosReaprender() : aj.pasosAprender();
            int quedan = k.queue == 0 || k.type == 0 ? pasos.length : Math.max(1, Math.min(pasos.length, k.left % 1000));
            int idx = pasos.length - quedan;
            switch (ease) {
                case 1:
                    p.left = pasos.length;
                    p.queue = 1; p.type = reaprende ? 3 : 1;
                    p.segundos = pasos[0] * 60L;
                    break;
                case 2: {
                    long m;
                    if (idx == 0 && pasos.length > 1) m = (pasos[0] + pasos[1]) * 30L;
                    else if (idx == 0) m = Math.round(pasos[0] * 1.5 * 60);
                    else m = pasos[idx] * 60L;
                    p.queue = 1; p.type = reaprende ? 3 : 1; p.left = quedan;
                    p.segundos = m;
                    break;
                }
                case 3:
                    if (idx + 1 < pasos.length) {
                        p.left = quedan - 1;
                        p.queue = 1; p.type = reaprende ? 3 : 1;
                        p.segundos = pasos[idx + 1] * 60L;
                    } else {
                        p.type = 2; p.queue = 2; p.left = 0;
                        p.ivl = reaprende ? Math.max(1, k.ivl) : aj.intervaloGraduar();
                        p.segundos = p.ivl * 86400L;
                    }
                    break;
                default:
                    p.type = 2; p.queue = 2; p.left = 0;
                    p.ivl = reaprende ? Math.max(1, k.ivl + 1) : aj.intervaloFacil();
                    p.segundos = p.ivl * 86400L;
            }
            if (p.queue == 1) {
                p.due = ahora + p.segundos;
                // Como Anki: si vuelve después del corte del día (p. ej. un paso de 12 h por la tarde),
                // pasa a la cola de días y sale desde primera hora del día que toque, no a la hora exacta.
                long inicio = inicioDia() / 1000;
                if (p.due >= inicio + 86400) { p.queue = 3; p.due = hoy + (p.due - inicio) / 86400; }
            } else {
                p.due = hoy + p.ivl;
            }
            return p;
        }
        // Repaso
        int retraso = (int) Math.max(0, hoy - k.due);
        int ivl = Math.max(1, k.ivl);
        double f = p.factor / 1000.0;
        int duro = Math.max(ivl + 1, (int) Math.round(ivl * 1.2));
        int bien = Math.max(duro + 1, (int) Math.round((ivl + retraso / 2.0) * f));
        int facil = Math.max(bien + 1, (int) Math.round((ivl + retraso) * f * 1.3));
        switch (ease) {
            case 1:
                p.factor = Math.max(1300, p.factor - 200);
                p.ivl = Math.max(aj.entero("minLapso", 1), (int) Math.round(ivl * aj.entero("multLapso", 0) / 100.0));
                int[] rp = aj.pasosReaprender();
                p.type = 3; p.queue = 1; p.left = rp.length;
                p.segundos = rp[0] * 60L;
                p.due = ahora + p.segundos;
                return p;
            case 2: p.ivl = duro; p.factor = Math.max(1300, p.factor - 150); break;
            case 3: p.ivl = bien; break;
            default: p.ivl = facil; p.factor = p.factor + 150;
        }
        p.ivl = Math.min(p.ivl, 36500);
        p.type = 2; p.queue = 2; p.due = hoy + p.ivl;
        p.segundos = p.ivl * 86400L;
        return p;
    }

    public static String etiqueta(long s) {
        if (s < 60) return "<1 min";
        if (s < 3600) return Math.round(s / 60.0) + " min";
        if (s < 86400) {
            double h = s / 3600.0;
            return (h < 10 ? String.format(java.util.Locale.US, "%.1f", h).replace('.', ',').replace(",0", "") : String.valueOf(Math.round(h))) + " h";
        }
        long d = Math.round(s / 86400.0);
        if (d < 30) return d + " d";
        if (d < 365) return String.format(java.util.Locale.US, "%.1f", d / 30.0).replace('.', ',').replace(",0", "") + " m";
        return String.format(java.util.Locale.US, "%.1f", d / 365.0).replace('.', ',').replace(",0", "") + " a";
    }

    /** Guarda la respuesta. Devuelve el id del revlog para poder deshacer. */
    public synchronized long responde(Card k, int ease, long msPensando) {
        db.beginTransaction();
        try {
            Paso p = calcula(k, ease);
            int tipoLog = k.queue == 0 || k.type == 0 || k.type == 1 ? 0 : k.type == 3 ? 2 : 1;
            if (k.queue == 2 && ease >= 1) tipoLog = 1;
            ContentValues v = new ContentValues();
            v.put("type", p.type); v.put("queue", p.queue); v.put("due", p.due);
            v.put("ivl", p.ivl); v.put("factor", p.factor); v.put("left", p.left);
            v.put("reps", k.reps + 1);
            v.put("lapses", k.lapses + (k.type == 2 && ease == 1 ? 1 : 0));
            v.put("mod", System.currentTimeMillis() / 1000); v.put("usn", -1);
            if (db.update("cards", v, "id=" + k.id, null) == 0) return 0;   // tarjeta borrada: sin revlog huerfano
            long rid = System.currentTimeMillis();
            while (entero("SELECT count() FROM revlog WHERE id=" + rid) > 0) rid++;
            ContentValues r = new ContentValues();
            r.put("id", rid); r.put("cid", k.id); r.put("usn", -1); r.put("ease", ease);
            r.put("ivl", p.queue == 2 ? p.ivl : -(int) p.segundos);
            r.put("lastIvl", k.type == 2 ? k.ivl : (k.queue == 0 ? 0 : -(int) Math.max(60, k.left)));
            if (k.queue == 0) r.put("lastIvl", 0);
            r.put("factor", p.factor);
            r.put("time", Math.min(60000, msPensando));
            r.put("type", tipoLog);
            db.insert("revlog", null, r);
            // Como Anki: las hermanas (la otra dirección de la misma nota) que tocaban hoy se entierran hasta mañana,
            // para no preguntar «éxito» y justo después «Erfolg». Se guardan para poder deshacer.
            if (aj.si("separarHermanas", true)) {
                int hoy = hoyCol();
                List<long[]> her = new ArrayList<>();
                Cursor h = db.rawQuery("SELECT id, queue FROM cards WHERE nid=" + k.nid + " AND id<>" + k.id
                        + " AND (queue=0 OR (queue IN (2,3) AND due<=" + hoy + "))", null);
                while (h.moveToNext()) her.add(new long[]{h.getLong(0), h.getInt(1)});
                h.close();
                for (long[] x : her) db.execSQL("UPDATE cards SET queue=-2, usn=-1 WHERE id=" + x[0]);
                if (!her.isEmpty()) ENTERRADAS.put(rid, her);
            }
            vista(k.nid);
            db.setTransactionSuccessful();
            return rid;
        } finally {
            db.endTransaction();
        }
    }

    /** Hermanas enterradas al responder, por id del revlog: {id, cola que tenían}. */
    static final Map<Long, List<long[]>> ENTERRADAS = new HashMap<>();

    public synchronized void deshace(Card antes, long rid) {
        db.beginTransaction();
        try {
            ContentValues v = new ContentValues();
            v.put("type", antes.type); v.put("queue", antes.queue); v.put("due", antes.due);
            v.put("ivl", antes.ivl); v.put("factor", antes.factor); v.put("left", antes.left);
            v.put("reps", antes.reps); v.put("lapses", antes.lapses); v.put("mod", antes.mod);
            db.update("cards", v, "id=" + antes.id, null);
            db.execSQL("DELETE FROM revlog WHERE id=" + rid);
            List<long[]> her = ENTERRADAS.remove(rid);
            if (her != null) for (long[] x : her) db.execSQL("UPDATE cards SET queue=" + x[1] + " WHERE id=" + x[0] + " AND queue=-2");
            recientes.remove(Long.valueOf(antes.nid));
            db.setTransactionSuccessful();
        } finally {
            db.endTransaction();
        }
    }

    public synchronized void marca(Card k, boolean si) {
        db.execSQL("UPDATE cards SET flags=" + (si ? 1 : 0) + ", usn=-1 WHERE id=" + k.id);
        k.flags = si ? 1 : 0;
    }

    public synchronized void entierra(Card k) {
        db.execSQL("UPDATE cards SET queue=-3, mod=" + System.currentTimeMillis() / 1000 + ", usn=-1 WHERE id=" + k.id);
    }

    public synchronized void suspende(Card k) {
        db.execSQL("UPDATE cards SET queue=-1, usn=-1 WHERE id=" + k.id);
    }

    /** Las enterradas vuelven al dia siguiente, a su cola (due en días = aprendizaje de más de un día). */
    public synchronized void desentierra() {
        if (db == null) return;
        // La 4.33 dejó de apartar las hermanas y devolvió las apartadas el mismo día; David prefiere que esperen
        // a mañana. Una vez: se vuelven a apartar las hermanas de lo que ya respondió hoy.
        if (aj.si("separarHermanas", true) && !aj.si("reentierro434", false)) {
            long ms = inicioDia();
            db.execSQL("UPDATE cards SET queue=-2, usn=-1 WHERE (queue=0 OR (queue IN (2,3) AND due<=" + hoyCol() + "))"
                    + " AND nid IN (SELECT c.nid FROM cards c JOIN revlog r ON r.cid=c.id WHERE r.id>=" + ms + ")"
                    + " AND id NOT IN (SELECT cid FROM revlog WHERE id>=" + ms + ")");
            aj.pon("reentierro434", true);
        }
        long dia = inicioDia();
        if (aj.ultimoDesentierro() == dia) return;
        db.execSQL("UPDATE cards SET queue=" + SU_COLA + " WHERE queue IN (-2,-3)");
        aj.desenterrado(dia);
    }

    private static final String SU_COLA = "CASE WHEN type IN (0,2) THEN type WHEN due<100000000 THEN 3 ELSE 1 END";

    /** Las que otro aparato (o una copia) apartó un día anterior al que empieza en «ini» y aún no ha devuelto: si llegan
     *  después de haber desenterrado las de aquí, se quedarían fuera hasta mañana. Las apartadas hoy siguen apartadas. */
    static void sueltaViejas(File f, long ini) {
        SQLiteDatabase db = SQLiteDatabase.openDatabase(f.getPath(), null, SQLiteDatabase.OPEN_READWRITE);
        try {
            db.execSQL("UPDATE cards SET queue=" + SU_COLA + " WHERE (queue=-3 AND mod<" + ini / 1000 + ") OR (queue=-2 AND nid NOT IN"
                    + " (SELECT c.nid FROM cards c JOIN revlog r ON r.cid=c.id WHERE r.id>=" + ini + "))");
        } finally { db.close(); }
    }

    /** Mazos sin empezar y sin nada que estudiar (0 nuevas al dia o todo nuevas). */
    public boolean sinUso(Deck d) {
        if (d.nivel == 0 || d.n + d.l + d.r > 0) return false;
        if (limiteN(d) == 0 || d.nuevasTot == d.totalCartas) return true;
        if (d.propias == 0 && !d.hijos.isEmpty()) {
            for (Deck h : d.hijos) if (!sinUso(h)) return false;
            return true;
        }
        return false;
    }

    /** Quita de la app un mazo con sus submazos, tarjetas y notas. */
    public synchronized void borraMazo(Deck d) {
        String ids = enLista(idsSubarbol(d));
        db.beginTransaction();
        try {
            db.execSQL("DELETE FROM cards WHERE did IN " + ids);
            db.execSQL("DELETE FROM notes WHERE id NOT IN (SELECT nid FROM cards)");
            if (esquemaNuevo) db.execSQL("DELETE FROM decks WHERE id IN " + ids);
            else {
                Cursor c = db.rawQuery("SELECT decks FROM col", null);
                c.moveToFirst();
                JSONObject j = new JSONObject(c.getString(0));
                c.close();
                for (long id : idsSubarbol(d)) j.remove(String.valueOf(id));
                ContentValues v = new ContentValues();
                v.put("decks", j.toString());
                db.update("col", v, null, null);
            }
            db.setTransactionSuccessful();
        } catch (Exception e) {
            // si falla, no se borra nada
        } finally {
            db.endTransaction();
        }
        try { carga(); } catch (Exception e) { /* nada */ }
    }

    /** Mueve el mazo (con sus submazos) dentro de "padre", o arriba del todo si padre es null. */
    public synchronized boolean mueveMazo(Deck d, Deck padre) {
        for (Deck p = padre; p != null; p = p.padre) if (p.id == d.id) return false;   // no dentro de sí mismo
        String viejo = d.name, nuevo = (padre == null ? "" : padre.name + "::") + d.hoja;
        if (nuevo.equals(viejo)) return true;
        for (Deck x : mazos.values()) if (x.id > 0 && x.name.equalsIgnoreCase(nuevo)) return false;
        List<Long> ids = idsSubarbol(d);
        db.beginTransaction();
        try {
            if (esquemaNuevo) {
                for (long id : ids) {
                    Deck x = mazos.get(id);
                    String n = nuevo + x.name.substring(viejo.length());
                    db.execSQL("UPDATE decks SET name=?, mtime_secs=?, usn=-1 WHERE id=?", new Object[]{n.replace("::", "\u001f"), System.currentTimeMillis() / 1000, id});
                }
            } else {
                Cursor c = db.rawQuery("SELECT decks FROM col", null);
                c.moveToFirst();
                JSONObject j = new JSONObject(c.getString(0));
                c.close();
                for (long id : ids) {
                    JSONObject o = j.optJSONObject(String.valueOf(id));
                    if (o == null) continue;
                    o.put("name", nuevo + o.getString("name").substring(viejo.length()));
                    o.put("mod", System.currentTimeMillis() / 1000);
                    o.put("usn", -1);
                }
                ContentValues v = new ContentValues();
                v.put("decks", j.toString());
                db.update("col", v, null, null);
            }
            db.setTransactionSuccessful();
        } catch (Exception e) {
            return false;
        } finally { db.endTransaction(); }
        try { carga(); } catch (Exception e) { /* nada */ }
        return true;
    }

    /** Olvida el progreso del mazo: todas sus tarjetas vuelven a ser nuevas. El historial de repasos se guarda. */
    public synchronized int reiniciaMazo(Deck d) {
        String ids = enLista(idsSubarbol(d));
        int n = 0;
        db.beginTransaction();
        try {
            Cursor c = db.rawQuery("SELECT coalesce(max(due),0) FROM cards WHERE type=0", null);
            long pos = c.moveToFirst() ? c.getLong(0) : 0;
            c.close();
            List<Long> cs = new ArrayList<>();
            c = db.rawQuery("SELECT id FROM cards WHERE type<>0 AND (did IN " + ids + " OR odid IN " + ids + ") ORDER BY due, id", null);
            while (c.moveToNext()) cs.add(c.getLong(0));
            c.close();
            long ahora = System.currentTimeMillis() / 1000;
            for (long id : cs) {
                pos++;
                db.execSQL("UPDATE cards SET type=0, queue=0, due=?, ivl=0, factor=0, reps=0, lapses=0, left=0, odue=0, mod=?, usn=-1 WHERE id=?",
                        new Object[]{pos, ahora, id});
                n++;
            }
            db.execSQL("UPDATE cards SET queue=0, mod=?, usn=-1 WHERE type=0 AND queue<0 AND did IN " + ids, new Object[]{ahora});
            db.setTransactionSuccessful();
        } finally { db.endTransaction(); }
        try { carga(); } catch (Exception e) { /* nada */ }
        return n;
    }

    /** Mazos de inglés con la estructura antigua de AnkiDroid (ENGLISH::01_BOOK_C1::...). */
    public List<Deck> inglesSinOrdenar() {
        List<Deck> r = new ArrayList<>();
        for (Deck d : mazos.values()) {
            if (d.id <= 0 || d.padre != null) continue;
            String n = d.name.toUpperCase(Locale.ROOT);
            if (n.matches("ENGLISH[ _]+(B2|C1|C2)")) { r.add(d); continue; }   // los planos de la versión anterior
            if ((n.equals("ENGLISH") || n.equals("INGLÉS") || n.equals("INGLES")) && !d.hijos.isEmpty()) {
                boolean ordenado = true;
                for (Deck h : d.hijos) if (!h.hoja.toUpperCase(Locale.ROOT).matches("VOCABULARY_(B2|C1|C2)") || !h.hijos.isEmpty()) ordenado = false;
                if (!ordenado) r.add(d);
            }
        }
        return r;
    }

    /**
     * Reparte las tarjetas de inglés en tres mazos planos, English B2, English C1 y English C2,
     * con su progreso intacto. Nivel: el campo Level de la nota; 4000 Essential Words = B2;
     * si no, el que diga el nombre del mazo (C1/C2); si no, B2. Devuelve {B2, C1, C2} movidas.
     */
    public synchronized int[] reorganizaIngles() {
        List<Deck> raices = inglesSinOrdenar();
        int[] n = new int[3];
        if (raices.isEmpty()) return n;
        List<Long> ids = new ArrayList<>();
        for (Deck d : raices) ids.addAll(idsSubarbol(d));
        Map<Long, String> nivelNota = new HashMap<>();
        List<long[]> cartas = new ArrayList<>();   // {cid, nivel}
        try (Cursor c = db.rawQuery("SELECT c.id, c.did, n.id, n.mid, n.flds FROM cards c JOIN notes n ON n.id=c.nid WHERE c.did IN " + enLista(ids)
                + " OR c.odid IN " + enLista(ids), null)) {
            while (c.moveToNext()) {
                String nv = nivelNota.get(c.getLong(2));
                if (nv == null) {
                    Model m = modelos.get(c.getLong(3));
                    String[] f = c.getString(4).split("\u001f", -1);
                    nv = "";
                    if (m != null) {
                        int i = m.campos.indexOf("Level");
                        if (i >= 0 && i < f.length) nv = Texto.plano(f[i]).toUpperCase(Locale.ROOT).trim();
                        if (nv.isEmpty() && m.name.contains("4000")) nv = "B2";
                    }
                    if (!nv.matches("B2|C1|C2")) {
                        Deck d = mazos.get(c.getLong(1));
                        String dn = d == null ? "" : d.name.toUpperCase(Locale.ROOT);
                        nv = dn.contains("C2") ? "C2" : dn.contains("C1") ? "C1" : "B2";
                    }
                    nivelNota.put(c.getLong(2), nv);
                }
                cartas.add(new long[]{c.getLong(0), nv.equals("B2") ? 0 : nv.equals("C1") ? 1 : 2});
            }
        }
        String[] nombres = {"ENGLISH::VOCABULARY_B2", "ENGLISH::VOCABULARY_C1", "ENGLISH::VOCABULARY_C2"};
        long[] destino = new long[3];
        for (long[] k : cartas) n[(int) k[1]]++;
        long padreIngles = creaMazo("ENGLISH");
        for (int i = 0; i < 3; i++) if (n[i] > 0) destino[i] = creaMazo(nombres[i]);
        for (int i = 0; i < 3; i++) if (n[i] > 0 && destino[i] == 0) return new int[3];   // no se pudo crear: no se mueve nada
        db.beginTransaction();
        try {
            for (long[] k : cartas)
                db.execSQL("UPDATE cards SET did=?, odid=0, odue=0, mod=?, usn=-1 WHERE id=?", new Object[]{destino[(int) k[1]], System.currentTimeMillis() / 1000, k[0]});
            db.setTransactionSuccessful();
        } finally { db.endTransaction(); }
        try { carga(); } catch (Exception e) { /* nada */ }
        // Se borran solo los mazos viejos que se han quedado vacíos, de los más hondos a los de arriba.
        java.util.Set<Long> guarda = new java.util.HashSet<>();
        guarda.add(padreIngles);
        for (long x : destino) guarda.add(x);
        List<Deck> viejos = new ArrayList<>();
        for (long id : ids) { Deck x = mazos.get(id); if (x != null && !guarda.contains(id)) viejos.add(x); }
        java.util.Collections.sort(viejos, new java.util.Comparator<Deck>() {
            @Override public int compare(Deck a, Deck b) { return b.name.split("::").length - a.name.split("::").length; }
        });
        for (Deck v : viejos) {
            Deck x = mazos.get(v.id);
            if (x == null) continue;
            boolean conDestino = false;
            for (long id : idsSubarbol(x)) if (guarda.contains(id)) conDestino = true;
            if (conDestino || entero("SELECT count() FROM cards WHERE did IN " + enLista(idsSubarbol(x)) + " OR odid IN " + enLista(idsSubarbol(x))) > 0) continue;
            borraMazo(x);
        }
        try { carga(); } catch (Exception e) { /* nada */ }
        return n;
    }

    /** Crea un mazo nuevo (nombre completo con "::"). Copia la configuracion de otro mazo. Devuelve su id o 0. */
    public synchronized long creaMazo(String nombre) {
        nombre = nombre.trim().replaceAll("\\s*::\\s*", "::");
        if (nombre.isEmpty()) return 0;
        for (Deck d : mazos.values()) if (d.id > 0 && d.name.equalsIgnoreCase(nombre)) return d.id;
        long id = System.currentTimeMillis();
        while (mazos.containsKey(id)) id++;
        try {
            if (esquemaNuevo) {
                long modelo = 0;
                Cursor c = db.rawQuery("SELECT id FROM decks WHERE kind IS NOT NULL ORDER BY id=1, id LIMIT 1", null);
                if (c.moveToFirst()) modelo = c.getLong(0);
                c.close();
                db.execSQL("INSERT INTO decks (id, name, mtime_secs, usn, common, kind) SELECT ?, ?, ?, -1, common, kind FROM decks WHERE id=?",
                        new Object[]{id, nombre.replace("::", "\u001f"), System.currentTimeMillis() / 1000, modelo});
            } else {
                Cursor c = db.rawQuery("SELECT decks FROM col", null);
                c.moveToFirst();
                JSONObject j = new JSONObject(c.getString(0));
                c.close();
                JSONObject base = null;
                Iterator<String> it = j.keys();
                while (it.hasNext()) {
                    JSONObject o = j.getJSONObject(it.next());
                    if (o.optInt("dyn") == 0 && (base == null || o.optLong("id") != 1)) base = o;
                }
                JSONObject o = base != null ? new JSONObject(base.toString()) : new JSONObject();
                o.put("id", id);
                o.put("name", nombre);
                o.put("mod", System.currentTimeMillis() / 1000);
                o.put("usn", -1);
                o.put("desc", "");
                o.remove("newLimit"); o.remove("reviewLimit"); o.remove("newLimitToday"); o.remove("reviewLimitToday");
                for (String k : new String[]{"newToday", "revToday", "lrnToday", "timeToday"})
                    o.put(k, new JSONArray().put(hoy()).put(0));
                o.put("collapsed", false);
                o.put("dyn", 0);
                if (!o.has("conf")) o.put("conf", 1);
                j.put(String.valueOf(id), o);
                ContentValues v = new ContentValues();
                v.put("decks", j.toString());
                db.update("col", v, null, null);
            }
            carga();
            return id;
        } catch (Exception e) {
            return 0;
        }
    }

    public Model primerModelo() {
        Model mejor = null;
        for (Model m : modelos.values()) {
            if (mejor == null || (!m.cloze && m.campos.size() >= 2 && (mejor.cloze || m.id < mejor.id))) mejor = m;
        }
        return mejor;
    }

    /** El siguiente mazo con tarjetas para hoy, en el orden del botón Estudiar (el que eligió el usuario
     *  y después el del árbol). Solo mazos sin submazos, y nunca el actual, sus submazos ni sus padres. */
    public Deck siguienteMazo(Deck actual) {
        List<Deck> r = new ArrayList<>();
        for (String s : aj.texto("ordenEstudio", "").split(","))
            try { Deck d = mazos.get(Long.parseLong(s.trim())); if (d != null && !r.contains(d)) r.add(d); } catch (NumberFormatException e) { /* nada */ }
        for (Deck d : hojasOrdenadas().values()) if (!r.contains(d)) r.add(d);
        List<Long> propios = idsSubarbol(actual);
        for (Deck d : r) {
            if (!d.hijos.isEmpty() || oculto(d) || d.n + d.l + d.r == 0 || propios.contains(d.id)) continue;
            boolean padre = false;
            for (Deck p = actual.padre; p != null; p = p.padre) if (p == d) padre = true;
            if (!padre) return d;
        }
        return null;
    }

    public TreeMap<String, Deck> hojasOrdenadas() {
        TreeMap<String, Deck> t = new TreeMap<>(String.CASE_INSENSITIVE_ORDER);
        for (Deck d : mazos.values()) if (d.id > 0) t.put(d.name, d);
        return t;
    }
}
