package com.memo.tarjetas;

import android.content.Context;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import java.util.zip.ZipOutputStream;

/**
 * Sincroniza Memo entre aparatos con el Google Drive del usuario. Memo solo tiene permiso para los archivos que crea él mismo
 * (drive.file), no para el resto. Van en la carpeta «Memo (no borrar)», a la vista: la oculta (drive.appdata) Google no la
 * admite cuando se entra con código («Invalid device flow scope»), aunque su documentación diga que sí. En esa carpeta hay:
 *  - «e-<uid>»: un estado entero (colección, progreso y de qué estados viene). Cada aparato sube uno nuevo que ya lleva dentro
 *    los que había y los borra. Si dos suben a la vez quedan dos, y el siguiente que entra los junta: no hace falta bloquear nada.
 *  - «p-<uid>.zip» y «p-<uid>.json»: paquetes de fotos y audios y su lista. No cambian nunca; el .json se sube al final, así que
 *    un paquete sin su lista es uno que se cortó.
 * Cada aparato guarda cómo quedó todo la última vez («base») para saber qué ha cambiado en cada lado (ver Junta y Progreso).
 */
class Nube {
    static final String PERMISO = "https://www.googleapis.com/auth/drive.file";
    static final String CARPETA = "Memo (no borrar)";
    private static final String TIPO_CARPETA = "application/vnd.google-apps.folder";
    /** Solo para probar con un Drive simulado (memo.google=http://127.0.0.1:puerto). */
    private static final String PRUEBA = System.getProperty("memo.google");
    static final String CUENTAS = PRUEBA == null ? "https://oauth2.googleapis.com" : PRUEBA, DRIVE = PRUEBA == null ? "https://www.googleapis.com" : PRUEBA;
    static final int VERSION = 1;
    static final long PAQUETE = 16 << 20;

    interface Avance { void paso(String que); }
    /** Se han borrado muchas notas en otro aparato: true = borrarlas aquí también; false = recuperarlas en todos. */
    interface Pregunta { boolean borrar(int notas) throws Exception; }
    /** ¿Se puede cambiar ahora la colección de sitio? No mientras se estudia. */
    interface Permiso { boolean ahora(); }

    /** Un fallo con su explicación para el usuario. */
    static class Fallo extends Exception {
        final boolean entrar;   // hay que volver a entrar en la cuenta
        Fallo(String m) { this(m, false); }
        Fallo(String m, boolean entrar) { super(m); this.entrar = entrar; }
    }
    /** Se deja para luego, sin que sea un error (se está estudiando, o hay que preguntar algo y no hay a quién). */
    static class Luego extends Exception { }
    private static class Http extends IOException {
        final int n;
        final String cuerpo;
        Http(int n, String cuerpo) { super("HTTP " + n + " " + cuerpo); this.n = n; this.cuerpo = cuerpo; }
    }

    static boolean disponible() { return ClaveGoogle.ID.length() > 0 || PRUEBA != null; }

    // ---------------- Lo que se guarda en este aparato (en la carpeta que no entra en las copias) ----------------

    static File carpeta(Context c) { File d = new File(c.getNoBackupFilesDir(), "nube"); d.mkdirs(); return d; }
    private static File fCuenta(Context c) { return new File(carpeta(c), "cuenta.json"); }
    private static File baseCol(Context c) { return new File(carpeta(c), "base.anki2"); }
    private static File basePro(Context c) { return new File(carpeta(c), "base.json"); }
    private static File fPaquetes(Context c) { return new File(carpeta(c), "paquetes.json"); }

    /** {permiso (para pedir accesos), correo, base (uid del último estado), linaje, sello, cuando, error}; vacío sin cuenta. */
    static synchronized JSONObject cuenta(Context c) {
        try { return fCuenta(c).isFile() ? new JSONObject(Progreso.texto(fCuenta(c))) : new JSONObject(); } catch (Exception e) { return new JSONObject(); }
    }

    static synchronized void anota(Context c, Object... kv) throws Exception {
        JSONObject j = cuenta(c);
        for (int i = 0; i < kv.length; i += 2) if (kv[i + 1] == null) j.remove((String) kv[i]); else j.put((String) kv[i], kv[i + 1]);
        Progreso.escribe(fCuenta(c), j.toString());
    }

    static boolean conectada(Context c) { return cuenta(c).has("permiso"); }

    static synchronized void olvida(Context c) {
        File[] fs = carpeta(c).listFiles();
        if (fs != null) for (File f : fs) f.delete();
        acceso = null;
    }

    static String estado(Context c) {
        JSONObject j = cuenta(c);
        String e = j.optString("error");
        if (!e.isEmpty()) return e;
        long t = j.optLong("cuando");
        if (t == 0) return "aún sin sincronizar";
        java.util.Date d = new java.util.Date(t);
        java.text.SimpleDateFormat dia = new java.text.SimpleDateFormat("yyyyMMdd", java.util.Locale.ROOT);
        boolean hoy = dia.format(d).equals(dia.format(new java.util.Date()));
        return "última vez " + (hoy ? "hoy a las " : "el ") + new java.text.SimpleDateFormat(hoy ? "HH:mm" : "d 'de' MMMM 'a las' HH:mm", new java.util.Locale("es", "ES")).format(d);
    }

    static String uid() {
        SecureRandom r = new SecureRandom();
        StringBuilder s = new StringBuilder();
        for (int i = 0; i < 14; i++) s.append("abcdefghijklmnopqrstuvwxyz0123456789".charAt(r.nextInt(36)));
        return s.toString();
    }

    // ---------------- Entrar con la cuenta de Google ----------------
    // Como en una tele: Memo enseña un código, se escribe en google.com/device con la cuenta y Google avisa a Memo.

    static class Entrada { String codigo, web, dispositivo; int cada; long hasta; }

    static Entrada empiezaEntrada() throws Exception {
        JSONObject j = pide("POST", CUENTAS + "/device/code", null, forma("client_id", ClaveGoogle.ID, "scope", "openid email " + PERMISO), true);
        Entrada e = new Entrada();
        e.codigo = j.getString("user_code");
        e.web = j.optString("verification_url", j.optString("verification_uri", "https://www.google.com/device"));
        e.dispositivo = j.getString("device_code");
        e.cada = Math.max(1, j.optInt("interval", 5));
        e.hasta = System.currentTimeMillis() + j.optInt("expires_in", 1800) * 1000L;
        return e;
    }

    /** true cuando ya ha entrado; false si aún no. */
    static boolean mira(Context c, Entrada e) throws Exception {
        if (System.currentTimeMillis() > e.hasta) throw new Fallo("El código ha caducado. Vuelve a empezar.");
        JSONObject j;
        try {
            j = pide("POST", CUENTAS + "/token", null, forma("client_id", ClaveGoogle.ID, "client_secret", ClaveGoogle.SECRETO,
                    "device_code", e.dispositivo, "grant_type", "urn:ietf:params:oauth:grant-type:device_code"), true);
        } catch (Http h) {
            if (h.cuerpo.contains("authorization_pending")) return false;
            if (h.cuerpo.contains("slow_down")) { e.cada += 5; return false; }
            if (h.cuerpo.contains("access_denied")) throw new Fallo("No has dado permiso a Memo.");
            if (h.cuerpo.contains("expired")) throw new Fallo("El código ha caducado. Vuelve a empezar.");
            if (h.n >= 500) return false;
            throw h;
        }
        if (!(" " + j.optString("scope") + " ").contains(" " + PERMISO + " "))
            throw new Fallo("Falta el permiso de Drive. Vuelve a entrar y marca la casilla para que Memo guarde sus datos en tu Drive.");
        String correo = "";
        try {
            String[] p = j.optString("id_token").split("\\.");
            correo = new JSONObject(new String(android.util.Base64.decode(p[1], android.util.Base64.URL_SAFE), "UTF-8")).optString("email");
        } catch (Exception x) { /* se queda sin nombre */ }
        olvida(c);
        anota(c, "permiso", j.getString("refresh_token"), "correo", correo);
        return true;
    }

    static void sal(Context c) {
        final String p = cuenta(c).optString("permiso");
        olvida(c);
        if (!p.isEmpty()) new Thread(new Runnable() { @Override public void run() {
            try { pide("POST", CUENTAS + "/revoke", null, forma("token", p), true); } catch (Exception e) { /* se puede quitar también desde la cuenta de Google */ }
        } }, "memo-sal").start();
    }

    private static volatile String acceso;
    private static volatile long accesoHasta;

    private static String acceso(Context c) throws Exception {
        String a = acceso;
        if (a != null && System.currentTimeMillis() < accesoHasta) return a;
        String p = cuenta(c).optString("permiso");
        if (p.isEmpty()) throw new Fallo("Entra otra vez con tu cuenta de Google.", true);
        try {
            JSONObject j = pide("POST", CUENTAS + "/token", null, forma("client_id", ClaveGoogle.ID, "client_secret", ClaveGoogle.SECRETO, "refresh_token", p, "grant_type", "refresh_token"), true);
            accesoHasta = System.currentTimeMillis() + (j.optInt("expires_in", 3600) - 120) * 1000L;
            return acceso = j.getString("access_token");
        } catch (Http h) {
            if (h.n == 400 || h.n == 401) throw new Fallo("Google ha cerrado la sesión. Entra otra vez con tu cuenta.", true);
            throw h;
        }
    }

    private static byte[] forma(String... kv) throws Exception {
        StringBuilder s = new StringBuilder();
        for (int i = 0; i < kv.length; i += 2) s.append(i == 0 ? "" : "&").append(kv[i]).append('=').append(URLEncoder.encode(kv[i + 1], "UTF-8"));
        return s.toString().getBytes("UTF-8");
    }

    // ---------------- Drive ----------------

    private static HttpURLConnection abre(String modo, String url, String acceso) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(url).openConnection();
        h.setConnectTimeout(15000);
        h.setReadTimeout(60000);
        h.setRequestMethod(modo);
        if (acceso != null) h.setRequestProperty("Authorization", "Bearer " + acceso);
        return h;
    }

    private static void comprueba(HttpURLConnection h) throws IOException {
        int n = h.getResponseCode();
        if (n >= 200 && n < 300) return;
        InputStream e = h.getErrorStream();
        String s = "";
        if (e != null) try { s = new String(Importa.lee(e), "UTF-8"); } finally { e.close(); }
        throw new Http(n, s);
    }

    private static JSONObject pide(String modo, String url, String acceso, byte[] cuerpo, boolean forma) throws Exception {
        HttpURLConnection h = abre(modo, url, acceso);
        try {
            if (cuerpo != null) {
                h.setDoOutput(true);
                h.setRequestProperty("Content-Type", forma ? "application/x-www-form-urlencoded" : "application/json; charset=utf-8");
                try (OutputStream o = h.getOutputStream()) { o.write(cuerpo); }
            }
            comprueba(h);
            try (InputStream i = h.getInputStream()) { String s = new String(Importa.lee(i), "UTF-8"); return s.trim().startsWith("{") ? new JSONObject(s) : new JSONObject(); }
        } finally { h.disconnect(); }
    }

    private interface Intento<T> { T haz(String acceso) throws Exception; }

    /** Repite lo que falla por saturación o por un corte breve, y renueva el acceso si ha caducado. */
    private static <T> T insiste(Context c, Intento<T> x) throws Exception {
        for (int vez = 0; ; vez++) {
            try { return x.haz(acceso(c)); }
            catch (Http h) {
                if (h.n == 401 && vez < 2) { acceso = null; continue; }
                if (h.cuerpo.contains("storageQuotaExceeded")) throw new Fallo("Tu Google Drive está lleno. Haz sitio y vuelve a probar.");
                if (h.n == 403 && (h.cuerpo.contains("accessNotConfigured") || h.cuerpo.contains("SERVICE_DISABLED"))) throw new Fallo("Falta activar Google Drive API en el proyecto Memo de Google Cloud.");
                boolean calma = h.n == 429 || h.n >= 500 || (h.n == 403 && h.cuerpo.contains("ateLimitExceeded"));
                if (!calma || vez >= 4) throw h;
            } catch (IOException e) { if (vez >= 2) throw e; }
            dice("Google Drive no responde. Probando otra vez…");
            Thread.sleep((1000L << vez) + new java.util.Random().nextInt(500));
        }
    }

    /** La carpeta de Memo en Drive, vista en la última lista; null si no la hay (la primera vez, o la han borrado). */
    private static volatile String carpetaDrive;

    /** nombre → id, sin lo que esté en la papelera. Si un nombre está dos veces (una subida repetida), vale cualquiera: son iguales. */
    private static Map<String, String> lista(Context c) throws Exception {
        Map<String, String> r = new java.util.TreeMap<>();
        String sig = "", carpeta = null;
        do {
            final String url = DRIVE + "/drive/v3/files?spaces=drive&pageSize=1000&q=" + URLEncoder.encode("trashed=false", "UTF-8") + "&fields=" + URLEncoder.encode("nextPageToken,files(id,name,mimeType)", "UTF-8")
                    + (sig.isEmpty() ? "" : "&pageToken=" + URLEncoder.encode(sig, "UTF-8"));
            JSONObject j = insiste(c, new Intento<JSONObject>() { @Override public JSONObject haz(String a) throws Exception { return pide("GET", url, a, null, false); } });
            JSONArray fs = j.optJSONArray("files");
            if (fs != null) for (int i = 0; i < fs.length(); i++) {
                JSONObject f = fs.getJSONObject(i);
                if (TIPO_CARPETA.equals(f.optString("mimeType"))) carpeta = f.getString("id"); else r.put(f.getString("name"), f.getString("id"));
            }
            sig = j.optString("nextPageToken");
        } while (!sig.isEmpty());
        carpetaDrive = carpeta;
        return r;
    }

    /** El sitio donde se sube: se crea la primera vez. Si dos aparatos la crean a la vez quedan dos, y da igual: la lista mira en todas. */
    private static String carpetaDrive(Context c) throws Exception {
        if (carpetaDrive == null) {
            final byte[] m = new JSONObject().put("name", CARPETA).put("mimeType", TIPO_CARPETA).put("description", "Aquí guarda Memo tus tarjetas y tu progreso para sincronizar tus aparatos.").toString().getBytes("UTF-8");
            carpetaDrive = insiste(c, new Intento<String>() { @Override public String haz(String a) throws Exception { return pide("POST", DRIVE + "/drive/v3/files?fields=id", a, m, false).getString("id"); } });
        }
        return carpetaDrive;
    }

    private static void baja(Context c, final String id, final File f, final String que) throws Exception {
        insiste(c, new Intento<Void>() { @Override public Void haz(String a) throws Exception {
            HttpURLConnection h = abre("GET", DRIVE + "/drive/v3/files/" + id + "?alt=media", a);
            try {
                comprueba(h);
                try (InputStream i = h.getInputStream(); OutputStream o = new FileOutputStream(f)) { pasa(i, o, que, 0); }
                return null;
            } finally { h.disconnect(); }
        } });
    }

    private static String sube(Context c, final String nombre, final File f, final String que, final boolean cuenta) throws Exception {
        final byte[] meta = new JSONObject().put("name", nombre).put("parents", new JSONArray().put(carpetaDrive(c))).toString().getBytes("UTF-8");
        return insiste(c, new Intento<String>() { @Override public String haz(String a) throws Exception {
            HttpURLConnection h = abre("POST", DRIVE + "/upload/drive/v3/files?uploadType=resumable&fields=id", a);
            String sitio;
            try {
                h.setDoOutput(true);
                h.setRequestProperty("Content-Type", "application/json; charset=utf-8");
                h.setRequestProperty("X-Upload-Content-Type", "application/octet-stream");
                h.setRequestProperty("X-Upload-Content-Length", String.valueOf(f.length()));
                try (OutputStream o = h.getOutputStream()) { o.write(meta); }
                comprueba(h);
                sitio = h.getHeaderField("Location");
            } finally { h.disconnect(); }
            if (sitio == null) throw new IOException("Drive no ha dicho dónde subir.");
            h = abre("PUT", sitio, a);
            try {
                h.setDoOutput(true);
                h.setReadTimeout(120000);
                h.setRequestProperty("Content-Type", "application/octet-stream");
                h.setFixedLengthStreamingMode(f.length());
                try (InputStream i = new FileInputStream(f); OutputStream o = h.getOutputStream()) { pasa(i, o, que, cuenta ? f.length() : 0); }
                comprueba(h);
                try (InputStream i = h.getInputStream()) { return new JSONObject(new String(Importa.lee(i), "UTF-8")).getString("id"); }
            } finally { h.disconnect(); }
        } });
    }

    private static void borra(Context c, final String id) {
        try {
            insiste(c, new Intento<Void>() { @Override public Void haz(String a) throws Exception { pide("DELETE", DRIVE + "/drive/v3/files/" + id, a, null, false); return null; } });
        } catch (Exception e) { /* ya lo había borrado otro aparato, o se borrará la próxima vez */ }
    }

    // ---------------- Estado de este aparato ----------------

    /** Copia de la colección y del progreso en un momento, con un sello para saber si después ha cambiado algo. */
    static class Foto {
        File col;          // null si no hay colección
        JSONObject pro;
        String sello;
    }

    static Foto foto(Context c, String nombre) throws Exception {
        Col col = Col.get(c);
        Foto f = new Foto();
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        synchronized (col) {
            if (!col.vacia()) {
                f.col = new File(c.getCacheDir(), nombre);
                Importa.instantanea(c, col, f.col);
                byte[] b = new byte[65536];
                int n;
                try (InputStream in = new FileInputStream(f.col)) { while ((n = in.read(b)) > 0) md.update(b, 0, n); }
            }
            f.pro = Progreso.lee(c);
        }
        md.update(f.pro.toString().getBytes("UTF-8"));
        StringBuilder s = new StringBuilder();
        for (byte x : md.digest()) s.append(Character.forDigit((x >> 4) & 15, 16)).append(Character.forDigit(x & 15, 16));
        f.sello = s.toString();
        return f;
    }

    /** Deja el aparato con esa colección y ese progreso. Devuelve el sello de cómo ha quedado, o null si algo había cambiado desde «sello». */
    static String aplica(Context c, File nueva, JSONObject pro, String sello) throws Exception {
        if (nueva != null) Importa.compruebaColeccion(nueva);
        Col col = Col.get(c);
        synchronized (col) {
            Foto ya = foto(c, "nube_comprueba.anki2");
            if (ya.col != null) ya.col.delete();
            if (!ya.sello.equals(sello)) return null;
            if (nueva != null) Importa.pon(c, col, nueva, ".antes_nube");
            try { Progreso.guarda(c, pro); }
            catch (Exception e) {   // la colección ya es la nueva: mejor volver a la de antes que dejarlo a medias
                if (nueva != null) Importa.vuelve(c, col, ".antes_nube");
                try { Progreso.guarda(c, ya.pro); } catch (Exception x) { /* nada */ }
                throw e;
            }
            ya = foto(c, "nube_comprueba.anki2");
            if (ya.col != null) ya.col.delete();
            return ya.sello;
        }
    }

    static boolean nombreSano(String n) { return n.length() > 0 && n.length() < 250 && !n.startsWith(".") && n.indexOf('/') < 0 && n.indexOf('\\') < 0 && n.indexOf('\0') < 0; }

    /** Copia con otro nombre en la misma carpeta. */
    static void duplica(File de, File a) throws IOException {
        try (InputStream i = new FileInputStream(de); OutputStream o = new FileOutputStream(a)) { Importa.copia(i, o); }
    }

    private static class Estado { String uid; Set<String> linaje = new HashSet<>(); List<String> orden = new ArrayList<>(); File col; JSONObject pro; }

    private static Estado abreEstado(Context c, String uid, File zip) throws Exception {
        Estado e = new Estado();
        e.uid = uid;
        try (ZipFile z = new ZipFile(zip)) {
            JSONObject m = new JSONObject(entrada(z, "memo-nube.json"));
            if (m.getInt("v") > VERSION) throw new Fallo("Lo que hay en la nube es de una versión más nueva. Actualiza Memo en este aparato.");
            JSONArray l = m.getJSONArray("linaje");
            for (int i = 0; i < l.length(); i++) { e.linaje.add(l.getString(i)); e.orden.add(l.getString(i)); }
            e.pro = new JSONObject(entrada(z, "progreso.json"));
            ZipEntry k = z.getEntry("coleccion.anki2");
            if (k != null) {
                e.col = new File(c.getCacheDir(), "nube_otro.anki2");
                try (InputStream i = z.getInputStream(k); OutputStream o = new FileOutputStream(e.col)) { Importa.copia(i, o); }
                Importa.compruebaColeccion(e.col);
            }
        }
        return e;
    }

    private static String entrada(ZipFile z, String n) throws Exception {
        ZipEntry e = z.getEntry(n);
        if (e == null) throw new IOException("El estado de la nube está incompleto.");
        try (InputStream i = z.getInputStream(e)) { return new String(Importa.lee(i), "UTF-8"); }
    }

    // ---------------- Sincronizar ----------------

    static class Resultado {
        boolean cambio;       // aquí hay cosas nuevas: hay que volver a pintar
        int repasos, notas, borradas, archivosAqui, archivosAlli;
        boolean subido, primera, pendientes;   // pendientes: fotos y audios que esperan a la Wi-Fi
        boolean vacia;        // no hay tarjetas ni aquí ni en la nube
        String correo = "";
        String texto() {
            List<String> p = new ArrayList<>();
            if (repasos > 0) p.add(repasos + (repasos == 1 ? " repaso" : " repasos"));
            if (notas > 0) p.add(notas + (notas == 1 ? " nota nueva" : " notas nuevas"));
            if (borradas > 0) p.add(borradas + (borradas == 1 ? " nota borrada" : " notas borradas"));
            if (archivosAqui > 0) p.add(archivosAqui + (archivosAqui == 1 ? " archivo de audio o imagen" : " archivos de audio o imagen"));
            String cuenta = correo.isEmpty() ? "" : "\nCuenta: " + correo;
            if (vacia) return "En esta cuenta de Google aún no hay tarjetas. Sincroniza primero el aparato donde las tienes, con la misma cuenta." + cuenta;
            StringBuilder s = new StringBuilder(primera ? "Ya tienes aquí todo lo que había en la nube." : "Todo al día.");
            if (!p.isEmpty() && !primera) {
                s.append("\nHan llegado de otro aparato: ");
                for (int i = 0; i < p.size(); i++) s.append(i == 0 ? "" : i == p.size() - 1 ? " y " : ", ").append(p.get(i));
                s.append(".");
            } else if (cambio && !primera) s.append("\nHa llegado lo último de tu otro aparato.");
            if (subido) s.append("\nLo de este aparato ya está guardado en la nube").append(archivosAlli > 0 ? ", con " + archivosAlli + (archivosAlli == 1 ? " foto o audio nuevo." : " fotos y audios nuevos.") : ".");
            if (pendientes) s.append("\nLas fotos y los audios que faltan se pasarán cuando haya Wi-Fi.");
            return s + cuenta;
        }
    }

    // ---------------- Contar por dónde va ----------------

    private static volatile Avance habla;      // quien ha empezado la sincronización en marcha
    private static volatile String ultimo;     // lo último que ha dicho; null si no hay ninguna en marcha
    private static final List<Avance> MIRAN = new java.util.concurrent.CopyOnWriteArrayList<>();   // han pedido otra y esperan a que acabe esta
    /** Ya solo queda subir: la colección no se vuelve a tocar en esta vuelta y se puede seguir usando Memo. */
    static volatile boolean soloSube;
    private static long empieza;
    private static String etapa;
    private static StringBuilder tiempos;

    /** También se llama con el mismo texto mientras pasan datos: así la ventana sabe que no se ha parado. */
    private static void dice(String que) {
        ultimo = que;
        Avance a = habla;
        if (a != null) a.paso(que);
        for (Avance m : MIRAN) m.paso(que);
        String e = que.replaceAll("[\\d.,]+( de [\\d.,]+)?( MB)?", "").trim();
        if (tiempos != null && !e.equals(etapa)) { etapa = e; tiempos.append(String.format(java.util.Locale.ROOT, " | %.1f %s", (System.currentTimeMillis() - empieza) / 1000.0, e)); }
    }

    /** Cuánto ha tardado cada parte de las últimas sincronizaciones: cache/tiempos_nube.txt. */
    private static void apuntaTiempos(Context c, String fin) {
        if (tiempos == null) return;
        String s = new java.text.SimpleDateFormat("yyyy-MM-dd HH:mm:ss", java.util.Locale.ROOT).format(new java.util.Date(empieza)) + tiempos
                + String.format(java.util.Locale.ROOT, " | %.1f %s%n", (System.currentTimeMillis() - empieza) / 1000.0, fin);
        tiempos = null;
        File f = new File(c.getCacheDir(), "tiempos_nube.txt");
        try (OutputStream o = new FileOutputStream(f, f.length() < 50000)) { o.write(s.getBytes("UTF-8")); } catch (IOException e) { /* da igual */ }
    }

    private static String mb(long n) { return String.format(new java.util.Locale("es", "ES"), "%.1f", n / 1048576.0); }

    /** Copia contando por dónde va. total = 0: se repite el texto tal cual. */
    private static void pasa(InputStream in, OutputStream out, String que, long total) throws IOException {
        byte[] b = new byte[65536];
        long va = 0, dicho = 0;
        int n;
        while ((n = in.read(b)) > 0) {
            out.write(b, 0, n);
            va += n;
            if (va - dicho >= 262144) { dicho = va; dice(total > 0 ? que + " " + mb(va) + " de " + mb(total) + " MB" : que); }
        }
    }

    private static final Object TURNO = new Object();

    /** Sincroniza de una vez (nunca dos a la vez). permiso y pregunta pueden ser null: entonces no se espera a nadie. */
    static Resultado sincroniza(Context c, boolean conMedia, Pregunta pregunta, Permiso permiso, Avance av) throws Exception {
        // Si ya hay una en marcha (la que empieza sola), se enseña por dónde va mientras se espera.
        String va = ultimo;
        MIRAN.add(av);
        if (va != null) av.paso(va);
        synchronized (TURNO) {
            MIRAN.remove(av);
            habla = av;
            empieza = System.currentTimeMillis();
            etapa = null;
            tiempos = new StringBuilder();
            String fin = "fallo";
            try {
                for (int vez = 0; vez < 4; vez++) {
                    Resultado r = una(c, conMedia, pregunta, permiso);
                    if (r != null) { anota(c, "cuando", System.currentTimeMillis(), "error", null); fin = "fin"; return r; }
                }
                throw new Luego();
            } catch (Luego e) { fin = "para luego"; throw e; }
            catch (Exception e) {
                android.util.Log.e("Memo", "nube", e);
                Fallo f = e instanceof Fallo ? (Fallo) e
                        : e instanceof Junta.Distintas ? new Fallo(e.getMessage())
                        : e instanceof Http ? new Fallo("Google Drive ha dado un error (" + ((Http) e).n + "). Prueba más tarde.")
                        : e instanceof IOException ? new Fallo("Sin conexión con Google Drive. Se sincronizará cuando vuelva.")
                        : new Fallo("No se ha podido sincronizar: " + (e.getMessage() == null ? e.toString() : e.getMessage()));
                if (conectada(c)) anota(c, "error", f.getMessage());
                throw f;
            } finally {
                habla = null;
                ultimo = null;
                soloSube = false;
                apuntaTiempos(c, fin);
            }
        }
    }

    /** null si hay que repetir porque algo ha cambiado a la vez. */
    private static Resultado una(Context c, boolean conMedia, Pregunta pregunta, Permiso permiso) throws Exception {
        soloSube = false;
        Resultado r = new Resultado();
        JSONObject cu = cuenta(c);
        if (!cu.has("permiso")) throw new Fallo("Entra primero con tu cuenta de Google.", true);
        dice("Mirando la nube…");
        Map<String, String> nube = lista(c);
        String base = cu.optString("base");
        if (!basePro(c).isFile()) base = "";
        List<String> otros = new ArrayList<>(), viejos = new ArrayList<>();
        for (String n : nube.keySet()) if (n.startsWith("e-") && !n.equals("e-" + base)) otros.add(n);

        File cache = c.getCacheDir(), tmp = new File(cache, "nube_baja.zip"), junta = new File(cache, "nube_junta.anki2"), bt = new File(cache, "nube_base.anki2"), ot = new File(cache, "nube_otro2.anki2");
        Foto yo = null;
        try {
            Set<String> linaje = new java.util.LinkedHashSet<>();
            JSONArray l0 = cu.optJSONArray("linaje");
            if (!base.isEmpty() && l0 != null) for (int i = 0; i < l0.length(); i++) linaje.add(l0.getString(i));
            // Un estado que ya está dentro del que tengo (se quedó sin borrar) no aporta nada.
            for (Iterator<String> it = otros.iterator(); it.hasNext(); ) { String n = it.next(); if (linaje.contains(n.substring(2))) { viejos.add(n); it.remove(); } }
            List<Estado> es = new ArrayList<>();
            for (String n : otros) {
                dice("Trayendo lo de la nube…");
                try { baja(c, nube.get(n), tmp, "Trayendo lo de la nube…"); } catch (Http h) { if (h.n == 404) return null; throw h; }   // lo acaban de juntar en otro aparato
                Estado e = abreEstado(c, n.substring(2), tmp);
                if (e.col != null) { File f = new File(cache, "nube_otro_" + es.size() + ".anki2"); f.delete(); if (!e.col.renameTo(f)) throw new IOException("No he podido guardar lo de la nube."); e.col = f; }
                es.add(e);
            }
            // Si uno ya contiene a otro (se cortó antes de borrarlo), el contenido sobra.
            for (int i = es.size() - 1; i >= 0; i--) for (Estado x : es) if (x != es.get(i) && x.linaje.contains(es.get(i).uid)) { viejos.add("e-" + es.get(i).uid); if (es.get(i).col != null) es.get(i).col.delete(); es.remove(i); break; }

            // Lo que hay en la nube se trae antes que las tarjetas, para que no lleguen sin su foto. Lo de aquí se sube después
            // (abajo): la primera vez son muchos minutos, y así las tarjetas ya están en la nube desde el principio.
            Map<String, long[]> aqui = new HashMap<>();   // se mira una sola vez: son decenas de miles de archivos
            junta(aqui, "m/", Col.carpetaMedia(c));
            junta(aqui, "h/", Hoeren.carpeta(c));
            medios(c, nube, conMedia, false, r, aqui);

            Col col = Col.get(c);
            if (!col.vacia()) col.desentierra();
            yo = foto(c, "nube_aqui.anki2");
            boolean igual = !base.isEmpty() && yo.sello.equals(cu.optString("sello"));
            boolean falta = es.isEmpty() && !nube.containsKey("e-" + base);   // alguien ha vaciado la nube
            File nueva = yo.col;
            JSONObject pro = yo.pro;
            String uid = base, sello = yo.sello;
            boolean sube = !igual || falta;

            if (!es.isEmpty()) {
                dice("Juntando el progreso…");
                boolean vacio = yo.col == null && base.isEmpty();
                for (Estado e : es) {
                    boolean desciende = !base.isEmpty() && e.linaje.contains(base);
                    if (e.col != null && nueva != null) {
                        boolean recupera = false;
                        while (true) {
                            duplica(nueva, junta);
                            duplica(e.col, ot);
                            boolean hay = desciende && baseCol(c).isFile();
                            if (hay) duplica(baseCol(c), bt);
                            Junta j = Junta.mezcla(junta, ot, hay ? bt : null, true, recupera, col.inicioDia());
                            if (!recupera && j.borradasAlli > 20) {
                                if (pregunta == null) throw new Luego();
                                dice("Esperando tu respuesta…");
                                if (!pregunta.borrar(j.borradasAlli)) { recupera = true; continue; }
                            }
                            r.repasos += j.repasosDelOtro;
                            r.notas += j.notasDelOtro;
                            r.borradas += j.borradasAlli;
                            break;
                        }
                        File x = new File(cache, "nube_junta_" + e.uid.hashCode() + ".anki2");
                        x.delete();
                        if (!junta.renameTo(x)) throw new IOException("No he podido guardar lo juntado.");
                        if (nueva != yo.col) nueva.delete();
                        nueva = x;
                    } else if (nueva == null && e.col != null) { nueva = e.col; Col.sueltaViejas(nueva, col.inicioDia()); }
                    pro = Progreso.junta(pro, e.pro, desciende ? new JSONObject(Progreso.texto(basePro(c))) : null, true);
                    linaje.addAll(e.orden);
                    linaje.add(e.uid);
                }
                // Si aquí no había nada nuevo y solo hay un estado, se toma tal cual y no hace falta subir otro.
                sube = true;
                if (es.size() == 1 && (vacio || igual && es.get(0).linaje.contains(base))) {
                    Estado e = es.get(0);
                    boolean mismo = (nueva == null ? e.col == null : mismas(nueva, e.col)) && igualPro(pro, e.pro);   // no, si se han recuperado notas
                    if (mismo) { sube = false; uid = e.uid; }
                }
                r.primera = vacio && nueva != null;
                if (permiso != null && !permiso.ahora()) throw new Luego();
                dice("Guardando aquí…");
                File g = null;
                if (nueva != null) { g = new File(cache, "nube_pon.anki2"); duplica(nueva, g); }
                sello = aplica(c, g, pro, yo.sello);
                if (sello == null) return null;
                r.cambio = true;
                viejos.addAll(nombres(es));
            }

            if (sube) {
                soloSube = true;
                dice("Guardando en la nube…");
                if (!base.isEmpty()) linaje.add(base);
                uid = uid();
                List<String> l = new ArrayList<>(linaje);
                if (l.size() > 300) l = l.subList(l.size() - 300, l.size());
                try (ZipOutputStream z = new ZipOutputStream(new BufferedOutputStream(new FileOutputStream(tmp), 65536))) {
                    z.putNextEntry(new ZipEntry("memo-nube.json"));
                    z.write(new JSONObject().put("v", VERSION).put("linaje", new JSONArray(l)).toString().getBytes("UTF-8"));
                    z.closeEntry();
                    z.putNextEntry(new ZipEntry("progreso.json"));
                    z.write(pro.toString().getBytes("UTF-8"));
                    z.closeEntry();
                    if (nueva != null) {
                        File g = new File(cache, "nube_ligera.anki2");
                        z.putNextEntry(new ZipEntry("coleccion.anki2"));
                        try (InputStream i = new FileInputStream(aligera(nueva, g) ? g : nueva)) { Importa.copia(i, z); }
                        z.closeEntry();
                    }
                }
                sube(c, "e-" + uid, tmp, "Guardando en la nube…", true);
                if (!base.isEmpty()) viejos.add("e-" + base);
                r.subido = true;
            } else if (!uid.equals(base) && !base.isEmpty()) viejos.add("e-" + base);

            if (sube || !es.isEmpty()) {
                // Primero se quita la marca: si se corta aquí, la próxima vez se junta sin base y no se pierde nada.
                anota(c, "base", null);
                if (nueva != null) {
                    File g = new File(carpeta(c), "base.tmp");
                    duplica(nueva, g);
                    baseCol(c).delete();
                    if (!g.renameTo(baseCol(c))) throw new IOException("No he podido guardar la copia de referencia.");
                } else baseCol(c).delete();
                Progreso.escribe(basePro(c), pro.toString());
                anota(c, "base", uid, "linaje", new JSONArray(new ArrayList<>(linaje)), "sello", sello);
            }
            viejos.remove("e-" + uid);
            for (String n : new HashSet<>(viejos)) if (nube.containsKey(n)) borra(c, nube.get(n));
            r.vacia = nueva == null;
            r.correo = cu.optString("correo");
            medios(c, nube, conMedia, true, r, aqui);
            return r;
        } finally {
            if (yo != null && yo.col != null) yo.col.delete();
            File[] fs = cache.listFiles();
            if (fs != null) for (File f : fs) if (f.getName().startsWith("nube_")) f.delete();
        }
    }

    /** Una copia sin los índices, que son casi la mitad del archivo y se rehacen al abrir la colección (Col.indices). */
    private static boolean aligera(File de, File a) {
        try {
            duplica(de, a);
            android.database.sqlite.SQLiteDatabase db = android.database.sqlite.SQLiteDatabase.openDatabase(a.getPath(), null, android.database.sqlite.SQLiteDatabase.OPEN_READWRITE);
            try {
                List<String> is = new ArrayList<>();
                try (android.database.Cursor k = db.rawQuery("SELECT name FROM sqlite_master WHERE type='index' AND sql IS NOT NULL", null)) { while (k.moveToNext()) is.add(k.getString(0)); }
                for (String i : is) if (Col.esIndice(i)) db.execSQL("DROP INDEX \"" + i + "\"");
                db.execSQL("VACUUM");
            } finally { db.close(); }
            Importa.compruebaColeccion(a);
            return cuentaNotas(a) == cuentaNotas(de);
        } catch (Exception e) { android.util.Log.e("Memo", "aligerar", e); return false; }   // se manda entera, como antes
    }

    private static List<String> nombres(List<Estado> es) { List<String> r = new ArrayList<>(); for (Estado e : es) r.add("e-" + e.uid); return r; }

    private static boolean igualPro(JSONObject a, JSONObject b) throws Exception { return Junta.orden(a).equals(Junta.orden(b)); }

    /** ¿Las dos colecciones tienen las mismas notas? (no las hay recuperadas). */
    private static boolean mismas(File a, File b) { return b != null && cuentaNotas(a) == cuentaNotas(b); }

    private static int cuentaNotas(File f) {
        android.database.sqlite.SQLiteDatabase db = android.database.sqlite.SQLiteDatabase.openDatabase(f.getPath(), null, android.database.sqlite.SQLiteDatabase.OPEN_READONLY);
        try (android.database.Cursor k = db.rawQuery("SELECT count() FROM notes", null)) { return k.moveToFirst() ? k.getInt(0) : 0; } finally { db.close(); }
    }

    // ---------------- Fotos y audios ----------------

    /** «m/…» las fotos y audios de las tarjetas, «h/…» los audios grabados de los Hören. */
    private static File archivo(Context c, String n) {
        if (n.length() < 3 || n.charAt(1) != '/' || !nombreSano(n.substring(2))) return null;
        return n.charAt(0) == 'm' ? new File(Col.carpetaMedia(c), n.substring(2)) : n.charAt(0) == 'h' ? new File(Hoeren.carpeta(c), n.substring(2)) : null;
    }

    private static void junta(final Map<String, long[]> r, final String p, File dir) {
        // Windows da el tamaño y la fecha con la propia lista; preguntarlos archivo por archivo son tres consultas por cada uno.
        try {
            java.nio.file.Files.walkFileTree(dir.toPath(), java.util.EnumSet.noneOf(java.nio.file.FileVisitOption.class), 1, new java.nio.file.SimpleFileVisitor<java.nio.file.Path>() {
                @Override public java.nio.file.FileVisitResult visitFile(java.nio.file.Path f, java.nio.file.attribute.BasicFileAttributes a) {
                    String n = f.getFileName().toString();
                    if (a.isRegularFile() && a.size() > 0 && nombreSano(n) && !n.endsWith(".tmp")) r.put(p + n, new long[]{a.size(), a.lastModifiedTime().toMillis()});
                    return java.nio.file.FileVisitResult.CONTINUE;
                }
                @Override public java.nio.file.FileVisitResult visitFileFailed(java.nio.file.Path f, IOException e) { return java.nio.file.FileVisitResult.CONTINUE; }
            });
        } catch (IOException e) { /* no hay carpeta */ }
    }

    /** sube = false: trae lo que falta aquí. sube = true: lleva lo que falta en la nube. */
    private static void medios(Context c, Map<String, String> nube, boolean conMedia, boolean sube, Resultado r, Map<String, long[]> aqui) throws Exception {
        JSONObject sabidos;   // uid del paquete → {archivo: [tamaño, fecha]}
        try { sabidos = fPaquetes(c).isFile() ? new JSONObject(Progreso.texto(fPaquetes(c))) : new JSONObject(); } catch (Exception e) { sabidos = new JSONObject(); }
        File tmp = new File(c.getCacheDir(), "nube_paquete");
        boolean nuevo = false;
        List<String> uids = new ArrayList<>();
        for (String n : nube.keySet()) if (n.startsWith("p-") && n.endsWith(".json")) {
            String u = n.substring(2, n.length() - 5);
            if (!nube.containsKey("p-" + u + ".zip")) continue;
            uids.add(u);
            if (sabidos.has(u)) continue;
            baja(c, nube.get(n), tmp, "Mirando las fotos y los audios de la nube…");
            sabidos.put(u, new JSONObject(Progreso.texto(tmp)));
            nuevo = true;
        }
        if (nuevo) Progreso.escribe(fPaquetes(c), sabidos.toString());
        Map<String, long[]> alli = new HashMap<>();   // lo último de cada archivo en la nube, y en qué paquete
        Map<String, String> donde = new HashMap<>();
        for (String u : uids) {
            JSONObject p = sabidos.getJSONObject(u);
            Iterator<String> it = p.keys();
            while (it.hasNext()) {
                String n = it.next();
                long[] v = {p.getJSONArray(n).getLong(0), p.getJSONArray(n).getLong(1)}, w = alli.get(n);
                if (w == null || v[1] > w[1]) { alli.put(n, v); donde.put(n, u); }
            }
        }

        Map<String, List<String>> trae = new java.util.TreeMap<>();
        int faltan = 0;
        for (Map.Entry<String, long[]> e : alli.entrySet()) {
            long[] a = aqui.get(e.getKey());
            if (a != null && (a[0] == e.getValue()[0] || a[1] >= e.getValue()[1]) || archivo(c, e.getKey()) == null) continue;
            String u = donde.get(e.getKey());
            if (!trae.containsKey(u)) trae.put(u, new ArrayList<String>());
            trae.get(u).add(e.getKey());
            faltan++;
        }
        List<String> lleva = new ArrayList<>();
        for (Map.Entry<String, long[]> e : aqui.entrySet()) {
            long[] a = alli.get(e.getKey());
            if (a == null || (a[0] != e.getValue()[0] && e.getValue()[1] > a[1])) lleva.add(e.getKey());
        }
        if ((sube ? lleva.size() : faltan) == 0) return;
        if (!conMedia) { r.pendientes = true; return; }

        if (!sube) for (Map.Entry<String, List<String>> e : trae.entrySet()) {
            String que = "Trayendo fotos y audios… " + r.archivosAqui + " de " + faltan;
            dice(que);
            baja(c, nube.get("p-" + e.getKey() + ".zip"), tmp, que);
            try (ZipFile z = new ZipFile(tmp)) {
                for (String n : e.getValue()) {
                    ZipEntry x = z.getEntry(n);
                    if (x == null) continue;
                    File f = archivo(c, n), t = new File(f.getParentFile(), "nube.tmp");
                    try {
                        try (InputStream i = z.getInputStream(x); OutputStream o = new FileOutputStream(t)) { Importa.copia(i, o); }
                        f.delete();
                        if (!t.renameTo(f)) { t.delete(); continue; }   // un nombre que este sistema no admite
                        f.setLastModified(alli.get(n)[1]);
                        aqui.put(n, new long[]{f.length(), f.lastModified()});
                        if (++r.archivosAqui % 50 == 0) dice("Trayendo fotos y audios… " + r.archivosAqui + " de " + faltan);
                    } catch (IOException q) { t.delete(); throw q; }
                }
            }
        }
        if (!sube) return;
        soloSube = true;
        Collections.sort(lleva);
        for (int i = 0; i < lleva.size(); ) {
            String que = "Tus tarjetas ya están en la nube. Subiendo fotos y audios… " + i + " de " + lleva.size();
            dice(que);
            JSONObject ind = new JSONObject();
            long peso = 0;
            try (ZipOutputStream z = new ZipOutputStream(new BufferedOutputStream(new FileOutputStream(tmp), 65536))) {
                z.setLevel(1);   // ya vienen comprimidos
                while (i < lleva.size() && peso < PAQUETE && ind.length() < 1500) {
                    String n = lleva.get(i++);
                    File f = archivo(c, n);
                    if (f == null || !f.isFile()) continue;
                    long fecha = f.lastModified(), largo = 0;
                    z.putNextEntry(new ZipEntry(n));
                    byte[] b = new byte[65536];
                    int k;
                    try (InputStream in = new BufferedInputStream(new FileInputStream(f))) { while ((k = in.read(b)) > 0) { z.write(b, 0, k); largo += k; } }
                    z.closeEntry();
                    ind.put(n, new JSONArray().put(largo).put(fecha));
                    peso += largo;
                }
                if (ind.length() == 0) z.putNextEntry(new ZipEntry("nada"));   // un zip no puede ir vacío
            }
            if (ind.length() == 0) continue;
            String u = uid();
            sube(c, "p-" + u + ".zip", tmp, que, false);
            Progreso.escribe(tmp, ind.toString());
            sube(c, "p-" + u + ".json", tmp, que, false);
            sabidos.put(u, ind);
            Progreso.escribe(fPaquetes(c), sabidos.toString());
            r.archivosAlli += ind.length();
        }
    }
}
