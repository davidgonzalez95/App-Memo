package com.memo.tarjetas;

import android.content.Context;
import android.net.Uri;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.NetworkInterface;
import java.net.ServerSocket;
import java.net.Socket;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.zip.GZIPInputStream;
import java.util.zip.GZIPOutputStream;

import javax.crypto.Cipher;
import javax.crypto.Mac;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.GCMParameterSpec;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;

/**
 * Sincroniza el móvil y el ordenador por la red de casa, sin cuentas ni servidores: los datos van cifrados y directos.
 * El móvil espera (Servidor, solo con Memo abierto en la pantalla principal y ya enlazado) y el ordenador lo busca, se trae
 * lo del móvil, lo junta con lo suyo (Junta y Progreso) y deja el mismo resultado en los dos. El móvil es quien espera
 * porque así Windows no pide permisos en el cortafuegos: el ordenador solo hace conexiones de salida.
 * Primero se guarda en el móvil y después en el ordenador; si algo se corta antes, no ha cambiado nada en ninguno.
 */
class Sincro {
    static final int PUERTO = Integer.getInteger("memo.puerto", 47823), VERSION = 1;
    static final byte[] MARCA = {'M', 'E', 'M', 'O', 'S', '1'};
    static final String LETRAS = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";   // sin las que se confunden (0 O, 1 I L)
    static final int ENLAZAR = 0, CONOCIDO = 1;
    static final int BIEN = 0, NO_ENLAZA = 1, OTRO = 2;

    interface Avance { void paso(String que); }

    static class Fallo extends Exception { Fallo(String m) { super(m); } }

    // ---------------- Lo que se guarda del enlace (en la carpeta que no entra en las copias) ----------------

    static File carpeta(Context c) { File d = new File(c.getNoBackupFilesDir(), "sincro"); d.mkdirs(); return d; }
    private static File fEnlace(Context c) { return new File(carpeta(c), "enlace.json"); }
    static File baseCol(Context c) { return new File(carpeta(c), "base.anki2"); }
    static File basePro(Context c) { return new File(carpeta(c), "base.json"); }

    /** {id, clave, nombre, marca, cuando, ip}; vacío si no hay ninguno. marca = la última sincronización hecha. */
    static synchronized JSONObject enlace(Context c) {
        try { return fEnlace(c).isFile() ? new JSONObject(Progreso.texto(fEnlace(c))) : new JSONObject(); } catch (Exception e) { return new JSONObject(); }
    }

    static synchronized void ponEnlace(Context c, JSONObject j) throws Exception { Progreso.escribe(fEnlace(c), j.toString()); }

    static boolean enlazado(Context c) { return enlace(c).has("clave"); }

    static synchronized void desenlaza(Context c) { fEnlace(c).delete(); olvida(c); }

    /** Cuando la colección se cambia entera (Sustituir todo, Borrar todo): lo que falte no es que se haya borrado a mano. */
    static synchronized void olvida(Context c) {
        baseCol(c).delete();
        basePro(c).delete();
        JSONObject j = enlace(c);
        if (j.remove("marca") != null) try { ponEnlace(c, j); } catch (Exception e) { fEnlace(c).delete(); }
    }

    static String cuando(Context c) {
        long t = enlace(c).optLong("cuando");
        if (t == 0) return "aún sin sincronizar";
        boolean hoy = new java.text.SimpleDateFormat("yyyyMMdd", java.util.Locale.ROOT).format(new java.util.Date(t)).equals(new java.text.SimpleDateFormat("yyyyMMdd", java.util.Locale.ROOT).format(new java.util.Date()));
        return "última vez " + (hoy ? "hoy a las " : "el ") + new java.text.SimpleDateFormat(hoy ? "HH:mm" : "d 'de' MMMM 'a las' HH:mm", new java.util.Locale("es", "ES")).format(new java.util.Date(t));
    }

    // ---------------- Canal cifrado ----------------

    static byte[] azar(int n) { byte[] b = new byte[n]; new SecureRandom().nextBytes(b); return b; }

    static String codigoNuevo() {
        SecureRandom r = new SecureRandom();
        StringBuilder s = new StringBuilder();
        for (int i = 0; i < 8; i++) s.append(LETRAS.charAt(r.nextInt(LETRAS.length())));
        return s.toString();
    }

    static String limpia(String codigo) { return codigo.toUpperCase(java.util.Locale.ROOT).replaceAll("[^A-Z0-9]", ""); }

    static byte[] claveDe(String codigo, byte[] sal) throws Exception {
        return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(new PBEKeySpec(codigo.toCharArray(), sal, 60000, 256)).getEncoded();
    }

    private static byte[] une(byte[] a, byte[] b) { byte[] r = Arrays.copyOf(a, a.length + b.length); System.arraycopy(b, 0, r, a.length, b.length); return r; }

    /** Tramos cifrados con AES-GCM, uno detrás de otro. Un tramo cambiado, repetido o fuera de orden no se abre. */
    static class Canal {
        final DataInputStream in;
        final DataOutputStream out;
        final SecretKeySpec mia, suya;
        long nMia, nSuya;

        Canal(DataInputStream in, DataOutputStream out, byte[] clave, byte[] sal, boolean soyServidor) throws Exception {
            this.in = in;
            this.out = out;
            Mac m = Mac.getInstance("HmacSHA256");
            m.init(new SecretKeySpec(clave, "HmacSHA256"));
            SecretKeySpec c = new SecretKeySpec(m.doFinal(une(sal, new byte[]{'c'})), "AES"), s = new SecretKeySpec(m.doFinal(une(sal, new byte[]{'s'})), "AES");
            mia = soyServidor ? s : c;
            suya = soyServidor ? c : s;
        }

        private static byte[] cifra(int modo, SecretKeySpec k, long n, byte[] b, int len) throws Exception {
            Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
            byte[] iv = new byte[12];
            for (int i = 0; i < 8; i++) iv[4 + i] = (byte) (n >>> (56 - 8 * i));
            c.init(modo, k, new GCMParameterSpec(128, iv));
            return c.doFinal(b, 0, len);
        }

        void tramo(byte[] b, int len) throws Exception {
            byte[] x = cifra(Cipher.ENCRYPT_MODE, mia, nMia++, b, len);
            out.writeInt(x.length);
            out.write(x);
        }

        byte[] tramo() throws Exception {
            int n = in.readInt();
            if (n < 16 || n > 1 << 20) throw new IOException("Tramo raro.");
            byte[] x = new byte[n];
            in.readFully(x);
            try { return cifra(Cipher.DECRYPT_MODE, suya, nSuya++, x, n); }
            catch (java.security.GeneralSecurityException e) { throw new Clave(); }
        }

        void di(JSONObject j) throws Exception { byte[] b = j.toString().getBytes("UTF-8"); tramo(b, b.length); out.flush(); }
        JSONObject oye() throws Exception { return new JSONObject(new String(tramo(), "UTF-8")); }

        void manda(InputStream i) throws Exception {
            byte[] b = new byte[256 * 1024];
            int n;
            while ((n = i.read(b)) >= 0) if (n > 0) tramo(b, n);
            tramo(b, 0);
        }

        void mandaZip(InputStream i) throws Exception {
            OutputStream o = new OutputStream() {
                @Override public void write(int x) throws IOException { write(new byte[]{(byte) x}, 0, 1); }
                @Override public void write(byte[] b, int off, int len) throws IOException {
                    if (len == 0) return;
                    try { tramo(off == 0 ? b : Arrays.copyOfRange(b, off, off + len), len); } catch (IOException e) { throw e; } catch (Exception e) { throw new IOException(e); }
                }
            };
            GZIPOutputStream z = new GZIPOutputStream(new BufferedOutputStream(o, 128 * 1024), 65536);
            Importa.copia(i, z);
            z.finish();
            z.flush();
            tramo(new byte[1], 0);
        }

        void recibe(OutputStream o) throws Exception {
            byte[] b;
            while ((b = tramo()).length > 0) o.write(b);
        }

        /** Lee hasta el final aunque lo comprimido acabe antes. */
        void recibeZip(OutputStream o) throws Exception {
            final boolean[] fin = {false};
            InputStream i = new InputStream() {
                byte[] b = new byte[0];
                int p = 0;
                @Override public int read() throws IOException { byte[] u = new byte[1]; int n = read(u, 0, 1); return n < 0 ? -1 : u[0] & 255; }
                @Override public int read(byte[] d, int off, int len) throws IOException {
                    if (len == 0) return 0;
                    if (p >= b.length) {
                        if (fin[0]) return -1;
                        try { b = tramo(); } catch (IOException e) { throw e; } catch (Exception e) { throw new IOException(e); }
                        p = 0;
                        if (b.length == 0) { fin[0] = true; return -1; }
                    }
                    int n = Math.min(len, b.length - p);
                    System.arraycopy(b, p, d, off, n);
                    p += n;
                    return n;
                }
            };
            Importa.copia(new GZIPInputStream(i, 65536), o);
            while (!fin[0]) if (i.read() < 0) break;
        }
    }

    static class Clave extends IOException { }

    // ---------------- Estado de un aparato ----------------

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
                File x = Importa.instantanea(c, col);
                f.col = new File(c.getCacheDir(), nombre);
                f.col.delete();
                if (!x.renameTo(f.col)) throw new IOException("No he podido copiar la colección.");
                byte[] b = new byte[65536];
                int n;
                try (InputStream in = new FileInputStream(f.col)) { while ((n = in.read(b)) > 0) md.update(b, 0, n); }
            }
            f.pro = Progreso.lee(c);
        }
        md.update(f.pro.toString().getBytes("UTF-8"));
        StringBuilder s = new StringBuilder();
        for (byte x : md.digest()) s.append(String.format("%02x", x));
        f.sello = s.toString();
        return f;
    }

    /** Deja el aparato con esa colección y ese progreso, si no ha cambiado nada desde el sello. */
    static boolean aplica(Context c, File nueva, JSONObject pro, String sello) throws Exception {
        if (nueva != null) Importa.compruebaColeccion(nueva);
        Col col = Col.get(c);
        synchronized (col) {
            Foto ya = foto(c, "sincro_comprueba.anki2");
            if (ya.col != null) ya.col.delete();
            if (!ya.sello.equals(sello)) return false;
            Progreso.escribe(new File(carpeta(c), "antes.json"), ya.pro.toString());
            if (nueva != null) Importa.pon(c, col, nueva, ".antes_sincro");
            try { Progreso.guarda(c, pro); }
            catch (Exception e) {   // la colección ya es la nueva: mejor volver a la de antes que dejarlo a medias
                if (nueva != null) Importa.vuelve(c, col, ".antes_sincro");
                try { Progreso.guarda(c, ya.pro); } catch (Exception x) { /* nada */ }
                throw e;
            }
        }
        return true;
    }

    static boolean nombreSano(String n) { return n.length() > 0 && n.length() < 250 && !n.startsWith(".") && n.indexOf('/') < 0 && n.indexOf('\\') < 0 && n.indexOf('\0') < 0 && n.indexOf(':') < 0; }

    /** Las fotos y audios de las tarjetas ("m") y los audios grabados de los Hören ("h"). */
    static File multimedia(Context c, String d) throws IOException {
        if (d.equals("m")) return Col.carpetaMedia(c);
        if (d.equals("h")) return Hoeren.carpeta(c);
        throw new IOException("Carpeta desconocida.");
    }

    static final String[] CARPETAS = {"m", "h"};

    static JSONObject lista(Context c) throws Exception {
        JSONObject r = new JSONObject();
        for (String d : CARPETAS) {
            JSONObject j = new JSONObject();
            File[] fs = multimedia(c, d).listFiles();
            if (fs != null) for (File f : fs) if (f.isFile() && nombreSano(f.getName()) && !f.getName().endsWith(".tmp")) j.put(f.getName(), new JSONArray().put(f.length()).put(f.lastModified()));
            r.put(d, j);
        }
        return r;
    }

    private static void guardaArchivo(Context c, Canal k, String d, String n, long fecha) throws Exception {
        if (!nombreSano(n)) throw new IOException("Nombre de archivo raro.");
        File dir = multimedia(c, d), t = new File(dir, "sincro.tmp"), f = new File(dir, n);
        try (OutputStream o = new FileOutputStream(t)) { k.recibe(o); }
        f.delete();
        if (!t.renameTo(f)) { t.delete(); return; }   // un nombre que este sistema no admite: se queda sin ese archivo
        f.setLastModified(fecha);
    }

    // ---------------- El móvil: espera al ordenador ----------------

    interface Oyente {
        void empieza();
        void paso(String que);
        /** error null = bien. cambio = la colección es otra y hay que volver a pintar. */
        void acaba(String error, String resumen, boolean cambio);
        void enlazado(String nombre);
        void codigo(String nuevo);
    }

    static class Servidor implements Runnable {
        final Context c;
        volatile Oyente oyente;
        volatile String codigo;     // solo mientras se enseña en pantalla
        volatile boolean ocupado;
        private int fallos;
        private ServerSocket ss;
        private volatile boolean fuera;

        Servidor(Context c, Oyente o) { this.c = c.getApplicationContext(); oyente = o; }

        synchronized void arranca() {
            if (ss != null) return;
            fuera = false;
            Thread t = new Thread(this, "memo-sincro");
            t.setDaemon(true);
            t.start();
        }

        /** Deja de esperar. Si hay una sincronización en marcha, la deja terminar. */
        synchronized void para() {
            fuera = true;
            if (ss != null) try { ss.close(); } catch (IOException e) { /* nada */ }
            ss = null;
        }

        @Override public void run() {
            ServerSocket s;
            try {
                synchronized (this) {
                    if (fuera) return;
                    s = ss = new ServerSocket();
                    s.setReuseAddress(true);
                    s.bind(new InetSocketAddress(PUERTO));
                }
            } catch (IOException e) {
                synchronized (this) { ss = null; }
                android.util.Log.e("Memo", "sincro", e);
                return;
            }
            while (!fuera) {
                try {
                    final Socket k = s.accept();
                    InetAddress d = k.getInetAddress();
                    if (!d.isSiteLocalAddress() && !d.isLoopbackAddress() && !d.isLinkLocalAddress()) { k.close(); continue; }   // solo la red de casa
                    atiende(k);
                } catch (IOException e) { if (!fuera) android.util.Log.e("Memo", "sincro", e); }
            }
        }

        private void atiende(Socket s) {
            boolean empezado = false, cambio = false;
            String resumen = null, error = null;
            try {
                s.setSoTimeout(4000);   // quien no salude enseguida no es Memo
                s.setTcpNoDelay(true);
                DataInputStream in = new DataInputStream(new BufferedInputStream(s.getInputStream(), 65536));
                DataOutputStream out = new DataOutputStream(new BufferedOutputStream(s.getOutputStream(), 65536));
                byte[] m = new byte[MARCA.length], nc = new byte[16], ns = azar(16);
                in.readFully(m);
                if (!Arrays.equals(m, MARCA)) return;
                int modo = in.read();
                in.readFully(nc);
                String id = in.readUTF();
                JSONObject en = enlace(c);
                String cod = codigo;
                int est = modo == ENLAZAR ? (cod == null ? NO_ENLAZA : BIEN) : en.has("clave") && en.optString("id").equals(id) ? BIEN : OTRO;
                out.write(MARCA);
                out.write(est);
                out.write(ns);
                out.flush();
                if (est != BIEN) return;
                byte[] sal = une(nc, ns);
                Canal k = new Canal(in, out, modo == ENLAZAR ? claveDe(cod, sal) : java.util.Base64.getDecoder().decode(en.getString("clave")), sal, true);
                s.setSoTimeout(20000);
                JSONObject j;
                try { j = k.oye(); }
                catch (Clave e) {
                    if (modo == ENLAZAR && ++fallos >= 5) { fallos = 0; codigo = codigoNuevo(); oyente.codigo(codigo); }
                    return;
                }
                if (modo == ENLAZAR) {
                    JSONObject n = new JSONObject();
                    n.put("id", java.util.Base64.getEncoder().encodeToString(azar(9)));
                    n.put("clave", java.util.Base64.getEncoder().encodeToString(azar(32)));
                    n.put("nombre", j.optString("nombre", "Ordenador"));
                    codigo = null;
                    ponEnlace(c, n);
                    k.di(new JSONObject().put("v", VERSION).put("id", n.getString("id")).put("clave", n.getString("clave")).put("nombre", android.os.Build.MODEL));
                    oyente.enlazado(n.getString("nombre"));
                    return;
                }
                s.setSoTimeout(60000);
                while (true) {
                    String op = j.optString("op");
                    if (op.equals("foto")) {
                        if (!empezado) { empezado = true; ocupado = true; oyente.empieza(); }
                        oyente.paso("Mandando tus tarjetas…");
                        if (!Col.get(c).vacia()) desentierra();
                        Foto f = foto(c, "sincro_movil.anki2");
                        k.di(new JSONObject().put("v", VERSION).put("sello", f.sello).put("marca", enlace(c).optString("marca")).put("vacia", f.col == null));
                        if (f.col != null) { try (InputStream i = new FileInputStream(f.col)) { k.mandaZip(i); } f.col.delete(); }
                        k.mandaZip(new java.io.ByteArrayInputStream(f.pro.toString().getBytes("UTF-8")));
                        k.out.flush();
                    } else if (op.equals("lista")) {
                        k.mandaZip(new java.io.ByteArrayInputStream(lista(c).toString().getBytes("UTF-8")));
                        k.out.flush();
                    } else if (op.equals("dame")) {
                        oyente.paso("Mandando fotos y audios… " + j.optString("va"));
                        JSONArray l = j.getJSONArray("n");
                        File dir = multimedia(c, j.getString("d"));
                        for (int i = 0; i < l.length(); i++) {
                            if (!nombreSano(l.getString(i))) throw new IOException("Nombre de archivo raro.");
                            try (InputStream x = new FileInputStream(new File(dir, l.getString(i)))) { k.manda(x); }
                        }
                        k.out.flush();
                    } else if (op.equals("toma")) {
                        oyente.paso("Recibiendo fotos y audios… " + j.optString("va"));
                        JSONArray l = j.getJSONArray("n");
                        for (int i = 0; i < l.length(); i++) guardaArchivo(c, k, j.getString("d"), l.getJSONArray(i).getString(0), l.getJSONArray(i).getLong(1));
                        k.di(new JSONObject().put("ok", true));
                    } else if (op.equals("aplica")) {
                        oyente.paso("Guardando…");
                        File f = null;
                        if (j.getBoolean("col")) {
                            f = new File(c.getCacheDir(), "sincro_nueva.anki2");
                            try (OutputStream o = new FileOutputStream(f)) { k.recibeZip(o); }
                        }
                        java.io.ByteArrayOutputStream p = new java.io.ByteArrayOutputStream();
                        k.recibeZip(p);
                        boolean ok = aplica(c, f, new JSONObject(p.toString("UTF-8")), j.getString("sello"));
                        if (ok) {
                            cambio = true;
                            JSONObject n = enlace(c);
                            n.put("marca", j.getString("marca"));
                            n.put("cuando", System.currentTimeMillis());
                            ponEnlace(c, n);
                        }
                        k.di(new JSONObject().put("ok", ok));
                    } else if (op.equals("fin")) {
                        resumen = j.optString("resumen");
                        try { k.di(new JSONObject().put("ok", true)); } catch (IOException e) { /* ya está todo guardado */ }
                        break;
                    } else if (op.equals("mal")) {
                        error = j.optString("que", "Se ha cancelado en el ordenador.");
                        break;
                    } else if (op.equals("espera")) oyente.paso(j.optString("que"));
                    else throw new IOException("No entiendo al ordenador: actualiza Memo en los dos.");
                    j = k.oye();
                }
            } catch (Throwable e) {
                android.util.Log.e("Memo", "sincro", e);
                error = cambio ? "Este aparato ya tiene lo último, pero se ha cortado al terminar. Vuelve a sincronizar cuando puedas." : "Se ha cortado la conexión con el ordenador. Aquí no ha cambiado nada.";
            } finally {
                try { s.close(); } catch (IOException e) { /* nada */ }
                if (empezado) { ocupado = false; oyente.acaba(error, resumen, cambio); }
            }
        }

        private void desentierra() { Col.get(c).desentierra(); }
    }

    /** Las direcciones de este aparato en la red de casa. */
    static List<String> direcciones() {
        List<String> r = new ArrayList<>();
        try {
            for (NetworkInterface n : Collections.list(NetworkInterface.getNetworkInterfaces())) {
                if (!n.isUp() || n.isLoopback()) continue;
                for (InetAddress a : Collections.list(n.getInetAddresses()))
                    if (a instanceof java.net.Inet4Address && a.isSiteLocalAddress()) { if (n.getName().startsWith("wlan")) r.add(0, a.getHostAddress()); else r.add(a.getHostAddress()); }
            }
        } catch (Exception e) { /* sin red */ }
        return r;
    }

    // ---------------- El ordenador: busca al móvil y junta ----------------

    static class Conexion {
        final Socket s;
        final Canal k;
        final String ip;
        Conexion(Socket s, Canal k, String ip) { this.s = s; this.k = k; this.ip = ip; }
        void cierra() { try { s.close(); } catch (IOException e) { /* nada */ } }
    }

    /** Intenta hablar con Memo en esa dirección. null si ahí no está el móvil que se busca. estado[0]: lo que ha contestado. */
    private static Conexion llama(String dir, int modo, String id, String secreto, int espera, int[] estado) {
        Socket s = new Socket();
        try {
            int dos = dir.indexOf(':');
            s.connect(new InetSocketAddress(dos < 0 ? dir : dir.substring(0, dos), dos < 0 ? PUERTO : Integer.parseInt(dir.substring(dos + 1))), espera);
            s.setSoTimeout(4000);
            s.setTcpNoDelay(true);
            DataInputStream in = new DataInputStream(new BufferedInputStream(s.getInputStream(), 65536));
            DataOutputStream out = new DataOutputStream(new BufferedOutputStream(s.getOutputStream(), 65536));
            byte[] nc = azar(16), m = new byte[MARCA.length], ns = new byte[16];
            out.write(MARCA);
            out.write(modo);
            out.write(nc);
            out.writeUTF(id);
            out.flush();
            in.readFully(m);
            if (!Arrays.equals(m, MARCA)) { s.close(); return null; }
            int est = in.read();
            in.readFully(ns);
            synchronized (estado) { if (estado[0] != BIEN) estado[0] = est; }
            if (est != BIEN) { s.close(); return null; }
            byte[] sal = une(nc, ns);
            Canal k = new Canal(in, out, modo == ENLAZAR ? claveDe(secreto, sal) : java.util.Base64.getDecoder().decode(secreto), sal, false);
            s.setSoTimeout(60000);
            return new Conexion(s, k, dir);
        } catch (Exception e) {
            try { s.close(); } catch (IOException x) { /* nada */ }
            return null;
        }
    }

    /** Todas las direcciones vecinas de las redes de este ordenador (los 254 aparatos posibles de cada una). */
    private static Set<String> vecinas() {
        Set<String> mias = new LinkedHashSet<>(), r = new LinkedHashSet<>();
        try (java.net.DatagramSocket d = new java.net.DatagramSocket()) {   // no manda nada: solo pregunta por qué red se saldría
            d.connect(new InetSocketAddress("192.0.2.1", 9));
            if (d.getLocalAddress().isSiteLocalAddress()) mias.add(d.getLocalAddress().getHostAddress());
        } catch (Exception e) { /* sin red */ }
        if (!Boolean.getBoolean("memo.sinredes")) mias.addAll(direcciones());
        for (String ip : mias) {
            String red = ip.substring(0, ip.lastIndexOf('.') + 1);
            for (int i = 1; i < 255; i++) if (!(red + i).equals(ip)) r.add(red + i);
        }
        return r;
    }

    /** Busca el móvil: primero donde estaba la última vez y después por toda la red de casa. */
    private static Conexion busca(final int modo, final String id, final String secreto, String antes, final int[] estado) throws Exception {
        if (antes != null && !antes.isEmpty()) {
            Conexion c = llama(antes, modo, id, secreto, 1500, estado);
            if (c != null) return c;
        }
        final Conexion[] r = {null};
        ExecutorService ex = Executors.newFixedThreadPool(64);
        for (final String ip : vecinas()) ex.execute(new Runnable() { @Override public void run() {
            synchronized (r) { if (r[0] != null) return; }
            Conexion c = llama(ip, modo, id, secreto, 700, estado);
            if (c != null) synchronized (r) { if (r[0] == null) r[0] = c; else c.cierra(); }
        } });
        ex.shutdown();
        while (!ex.awaitTermination(50, TimeUnit.MILLISECONDS)) synchronized (r) { if (r[0] != null) { ex.shutdownNow(); break; } }
        synchronized (r) { return r[0]; }
    }

    /** Enlaza con el móvil que está enseñando ese código. direccion puede ir vacía. */
    static void enlaza(Context c, String codigo, String direccion) throws Exception {
        codigo = limpia(codigo);
        if (codigo.length() != 8) throw new Fallo("El código tiene 8 letras y números.");
        int[] est = {-1};
        Conexion k = busca(ENLAZAR, "", codigo, direccion.trim(), est);
        if (k == null) throw new Fallo(est[0] == NO_ENLAZA ? "He encontrado el móvil, pero no está enseñando el código. Ábrelo en Ajustes › Datos y copias › Sincronizar con el ordenador." : NO_ESTA);
        try {
            k.k.di(new JSONObject().put("op", "enlaza").put("v", VERSION).put("nombre", nombrePropio()));
            JSONObject j = k.k.oye();
            if (j.optInt("v") != VERSION) throw new Fallo(VERSIONES);
            desenlaza(c);
            ponEnlace(c, new JSONObject().put("id", j.getString("id")).put("clave", j.getString("clave")).put("nombre", j.getString("nombre")).put("ip", k.ip));
        } catch (IOException e) {
            throw new Fallo("El código no es ese. Míralo otra vez en el móvil.");
        } finally { k.cierra(); }
    }

    static final String NO_ESTA = "No encuentro el móvil. Abre Memo en el móvil, déjalo en la pantalla principal y comprueba que los dos están en la misma Wi-Fi.";
    static final String VERSIONES = "Las versiones de Memo no se entienden. Actualiza Memo en el móvil y en el ordenador.";

    static String nombrePropio() {
        String n = System.getenv("COMPUTERNAME");
        return n == null || n.isEmpty() ? "Ordenador" : n;
    }

    interface Pregunta {
        /** Se han borrado muchas notas en un lado. true = borrarlas también en el otro; false = recuperarlas. */
        boolean borrar(int enMovil, int aqui) throws Exception;
    }

    /** Sincroniza y devuelve el resumen. */
    static String sincroniza(Context c, Pregunta pregunta, Avance av) throws Exception {
        for (int vez = 0; vez < 3; vez++) {
            String r = una(c, pregunta, av);
            if (r != null) return r;
        }
        throw new Fallo("Algo ha cambiado mientras se sincronizaba (por ejemplo, se estaban bajando fotos). Prueba otra vez en un momento.");
    }

    /** null si hay que repetir porque algo ha cambiado a la vez. */
    private static String una(Context c, final Pregunta pregunta, final Avance av) throws Exception {
        final JSONObject en = enlace(c);
        if (!en.has("clave")) throw new Fallo("Aún no hay ningún móvil enlazado.");
        av.paso("Buscando el móvil…");
        int[] est = {-1};
        Conexion con = busca(CONOCIDO, en.getString("id"), en.getString("clave"), en.optString("ip"), est);
        if (con == null) throw new Fallo(est[0] == OTRO ? "El móvil ya no está enlazado con este ordenador. Enlázalos otra vez." : NO_ESTA);
        final Canal k = con.k;
        File cache = c.getCacheDir(), otro = new File(cache, "sincro_otro.anki2"), base = new File(cache, "sincro_base.anki2");
        Foto yo = null;
        try {
            av.paso("Trayendo lo del móvil…");
            k.di(new JSONObject().put("op", "foto").put("v", VERSION));
            JSONObject j = k.oye();
            if (j.optInt("v") != VERSION) throw new Fallo(VERSIONES);
            boolean vaciaO = j.getBoolean("vacia");
            if (!vaciaO) try (OutputStream o = new FileOutputStream(otro)) { k.recibeZip(o); }
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            k.recibeZip(bo);
            JSONObject proO = new JSONObject(bo.toString("UTF-8"));
            String selloO = j.getString("sello"), marca = j.optString("marca");

            // Lo que ya se sabía de la última vez, si los dos se acuerdan de la misma.
            boolean hayBase = !marca.isEmpty() && marca.equals(en.optString("marca")) && basePro(c).isFile();
            JSONObject proB = hayBase ? new JSONObject(Progreso.texto(basePro(c))) : null;
            boolean colB = hayBase && baseCol(c).isFile() && !vaciaO;

            // Fotos y audios antes que las tarjetas: si se corta, ninguna tarjeta se queda sin su foto.
            int[] movidos = archivos(c, k, av);

            av.paso("Juntando el progreso…");
            Col col = Col.get(c);
            if (!col.vacia()) col.desentierra();
            yo = foto(c, "sincro_aqui.anki2");
            Junta jt = null;
            File nueva;
            if (yo.col == null) nueva = vaciaO ? null : otro;
            else if (vaciaO) nueva = yo.col;
            else {
                File copia = new File(cache, "sincro_junta.anki2");
                boolean recupera = false;
                while (true) {
                    duplica(yo.col, copia);
                    if (colB) duplica(baseCol(c), base);
                    File o2 = new File(cache, "sincro_otro2.anki2");
                    duplica(otro, o2);
                    try { jt = Junta.mezcla(copia, o2, colB ? base : null, true, recupera); } finally { o2.delete(); base.delete(); }
                    if (recupera || (jt.borradasAlli <= 20 && jt.borradasAqui <= 20)) break;
                    av.paso("Esperando tu respuesta…");
                    final boolean[] listo = {false};
                    Thread pulso = new Thread(new Runnable() { @Override public void run() {   // para que el móvil no se canse de esperar
                        try { while (true) { synchronized (listo) { if (listo[0]) return; k.di(new JSONObject().put("op", "espera").put("que", "Responde a la pregunta en el ordenador…")); listo.wait(10000); } } } catch (Exception e) { /* se verá al seguir */ }
                    } });
                    pulso.start();
                    boolean si;
                    try { si = pregunta.borrar(jt.borradasAlli, jt.borradasAqui); }
                    finally { synchronized (listo) { listo[0] = true; listo.notifyAll(); } pulso.join(); }
                    if (si) break;
                    recupera = true;
                }
                nueva = copia;
            }
            JSONObject pro = Progreso.junta(yo.pro, proO, proB, true);
            Foto otra = foto(c, "sincro_comprueba.anki2");
            if (otra.col != null) otra.col.delete();
            if (!otra.sello.equals(yo.sello)) { k.di(new JSONObject().put("op", "espera").put("que", "Un momento…")); return repite(k); }

            av.paso("Guardando en el móvil…");
            String nm = java.util.Base64.getEncoder().encodeToString(azar(12));
            k.di(new JSONObject().put("op", "aplica").put("sello", selloO).put("marca", nm).put("col", nueva != null));
            if (nueva != null) try (InputStream i = new FileInputStream(nueva)) { k.mandaZip(i); }
            k.mandaZip(new java.io.ByteArrayInputStream(pro.toString().getBytes("UTF-8")));
            k.out.flush();
            if (!k.oye().getBoolean("ok")) return repite(k);

            av.paso("Guardando aquí…");
            File guardada = null;
            if (nueva != null) { guardada = new File(carpeta(c), "nueva.anki2"); duplica(nueva, guardada); }
            olvida(c);   // hasta que las dos partes estén guardadas no hay «última vez» de la que fiarse
            if (!aplica(c, nueva, pro, yo.sello)) return repite(k);
            if (guardada != null && !guardada.renameTo(baseCol(c))) throw new IOException("No he podido guardar la copia de referencia.");
            Progreso.escribe(basePro(c), pro.toString());
            JSONObject n = enlace(c);
            n.put("marca", nm);
            n.put("cuando", System.currentTimeMillis());
            n.put("ip", con.ip);
            ponEnlace(c, n);
            k.di(new JSONObject().put("op", "fin").put("resumen", resumen(jt, vaciaO, yo.col == null, movidos, false)));
            try { k.oye(); } catch (Exception e) { /* los dos han guardado ya */ }
            return resumen(jt, vaciaO, yo.col == null, movidos, true);
        } catch (Clave e) {
            throw new Fallo("El móvil no reconoce a este ordenador. Enlázalos otra vez.");
        } catch (IOException e) {
            android.util.Log.e("Memo", "sincro", e);
            throw new Fallo("Se ha cortado la conexión con el móvil. Deja Memo abierto en los dos y vuelve a probar: no se pierde nada.");
        } catch (Exception e) {
            String m = e instanceof Fallo || e instanceof Junta.Distintas ? e.getMessage() : null;
            try { k.di(new JSONObject().put("op", "mal").put("que", m == null ? "No se ha podido sincronizar." : m)); } catch (Exception x) { /* nada */ }
            throw e;
        } finally {
            con.cierra();
            otro.delete();
            new File(cache, "sincro_junta.anki2").delete();
            if (yo != null && yo.col != null) yo.col.delete();
        }
    }

    private static String repite(Canal k) throws Exception { k.di(new JSONObject().put("op", "fin").put("resumen", "")); k.oye(); return null; }

    static void duplica(File de, File a) throws IOException {
        try (InputStream i = new FileInputStream(de); OutputStream o = new FileOutputStream(a)) { Importa.copia(i, o); }
    }

    /** Pasa en cada sentido los archivos que faltan. Si uno está en los dos con otro tamaño (una foto cambiada), queda el más nuevo. */
    private static int[] archivos(Context c, Canal k, Avance av) throws Exception {
        k.di(new JSONObject().put("op", "lista"));
        java.io.ByteArrayOutputStream b = new java.io.ByteArrayOutputStream();
        k.recibeZip(b);
        JSONObject suyos = new JSONObject(b.toString("UTF-8")), mios = lista(c);
        int[] r = {0, 0};
        for (int s = 0; s < 2; s++) for (String d : CARPETAS) {
            JSONObject de = (s == 0 ? suyos : mios).getJSONObject(d), a = (s == 0 ? mios : suyos).getJSONObject(d);
            List<String> faltan = new ArrayList<>();
            java.util.Iterator<String> it = de.keys();
            while (it.hasNext()) {
                String n = it.next();
                JSONArray x = de.getJSONArray(n), y = a.optJSONArray(n);
                if (nombreSano(n) && (y == null || (x.getLong(0) != y.getLong(0) && x.getLong(1) > y.getLong(1)))) faltan.add(n);
            }
            Collections.sort(faltan);
            for (int i = 0; i < faltan.size(); ) {
                JSONArray l = new JSONArray();
                long peso = 0;
                int desde = i;
                while (i < faltan.size() && l.length() < 100 && peso < 8 << 20) {
                    JSONArray x = de.getJSONArray(faltan.get(i));
                    peso += x.getLong(0);
                    l.put(s == 0 ? faltan.get(i) : new JSONArray().put(faltan.get(i)).put(x.getLong(1)));
                    i++;
                }
                String va = i + " de " + faltan.size();
                av.paso((s == 0 ? "Trayendo fotos y audios… " : "Mandando fotos y audios… ") + va);
                k.di(new JSONObject().put("op", s == 0 ? "dame" : "toma").put("d", d).put("n", l).put("va", va));
                for (int q = desde; q < i; q++) {
                    String n = faltan.get(q);
                    if (s == 0) guardaArchivo(c, k, d, n, de.getJSONArray(n).getLong(1));
                    else try (InputStream x = new FileInputStream(new File(multimedia(c, d), n))) { k.manda(x); }
                }
                if (s == 1) { k.out.flush(); k.oye(); }
                r[s] += i - desde;
            }
        }
        return r;
    }

    private static String cuantas(int n, String una, String varias) { return n + " " + (n == 1 ? una : varias); }

    /** Lo que ha llegado a cada lado, contado para quien lo lee: ordenador (true) o móvil (false). */
    private static String resumen(Junta j, boolean vaciaMovil, boolean vaciaAqui, int[] arch, boolean ordenador) {
        if (vaciaMovil && vaciaAqui) return "Los dos están al día.";
        if (vaciaAqui) return ordenador ? "Ya tienes aquí todo lo del móvil: tarjetas, progreso, fotos y audios." : "El ordenador ya tiene todo lo de este móvil.";
        if (vaciaMovil) return ordenador ? "El móvil ya tiene todo lo de este ordenador." : "Ya tienes aquí todo lo del ordenador: tarjetas, progreso, fotos y audios.";
        StringBuilder s = new StringBuilder("Los dos están igual.");
        for (int i = 0; i < 2; i++) {
            boolean delMovil = i == 0;
            List<String> p = new ArrayList<>();
            int rep = delMovil ? j.repasosDelOtro : j.repasosDeAqui, no = delMovil ? j.notasDelOtro : j.notasDeAqui, bo = delMovil ? j.borradasAlli : j.borradasAqui, ar = arch[i];
            if (rep > 0) p.add(cuantas(rep, "repaso", "repasos"));
            if (no > 0) p.add(cuantas(no, "nota nueva", "notas nuevas"));
            if (bo > 0) p.add(cuantas(bo, "nota borrada", "notas borradas"));
            if (ar > 0) p.add(cuantas(ar, "archivo de audio o imagen", "archivos de audio o imagen"));
            if (p.isEmpty()) continue;
            StringBuilder l = new StringBuilder();
            for (int q = 0; q < p.size(); q++) l.append(q == 0 ? "" : q == p.size() - 1 ? " y " : ", ").append(p.get(q));
            s.append("\n").append(delMovil == ordenador ? (ordenador ? "Han llegado del móvil: " : "Han llegado del ordenador: ") : (ordenador ? "Han ido al móvil: " : "Han ido al ordenador: ")).append(l).append(".");
        }
        return s.toString();
    }
}
