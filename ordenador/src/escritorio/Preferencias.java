package escritorio;

import android.content.SharedPreferences;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
/** Ajustes y progreso de gramática/exámenes en prefs/<nombre>.txt: tipo, clave y valor por línea. Se guarda en
 *  segundo plano en un archivo nuevo que sustituye al anterior, para que un corte de luz no lo deje a medias. */
public final class Preferencias implements SharedPreferences {
    static final Map<String, Preferencias> TODAS = new HashMap<>();
    public static synchronized Preferencias de(String n) { return TODAS.computeIfAbsent(n, Preferencias::new); }
    final File f; final Map<String, Object> m = new TreeMap<>();
    boolean sucio, guardando;
    Preferencias(String n) {
        File d = new File(Ventana.DATOS, "prefs"); d.mkdirs();
        f = new File(d, n + ".txt");
        if (f.exists()) try {
            for (String l : Files.readAllLines(f.toPath(), StandardCharsets.UTF_8)) {
                String[] p = l.split("\t", 3);
                if (p.length < 3) continue;
                String k = des(p[1]), v = des(p[2]);
                m.put(k, p[0].equals("i") ? (Object) Integer.valueOf(v) : p[0].equals("l") ? (Object) Long.valueOf(v) : p[0].equals("b") ? (Object) Boolean.valueOf(v) : v);
            }
        } catch (Exception e) { throw new RuntimeException("No se pueden leer los ajustes: " + f, e); }
    }
    static String esc(String s) { return s.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r"); }
    static String des(String s) {
        if (s.indexOf('\\') < 0) return s;
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c != '\\' || i + 1 == s.length()) { b.append(c); continue; }
            c = s.charAt(++i); b.append(c == 't' ? '\t' : c == 'n' ? '\n' : c == 'r' ? '\r' : c);
        }
        return b.toString();
    }
    synchronized Object get(String k) { return m.get(k); }
    @Override public int getInt(String k, int d) { Object o = get(k); return o == null ? d : ((Number) o).intValue(); }
    @Override public long getLong(String k, long d) { Object o = get(k); return o == null ? d : ((Number) o).longValue(); }
    @Override public boolean getBoolean(String k, boolean d) { Object o = get(k); return o == null ? d : (Boolean) o; }
    @Override public String getString(String k, String d) { Object o = get(k); return o == null ? d : (String) o; }
    @Override public synchronized boolean contains(String k) { return m.containsKey(k); }
    @Override public synchronized Map<String, ?> getAll() { return new HashMap<>(m); }
    static final java.util.concurrent.ScheduledExecutorService HILO = java.util.concurrent.Executors.newSingleThreadScheduledExecutor(r -> { Thread t = new Thread(r, "ajustes"); t.setDaemon(true); return t; });
    public static void guardaTodo() { List<Preferencias> l; synchronized (Preferencias.class) { l = new ArrayList<>(TODAS.values()); } for (Preferencias p : l) p.guarda(); }
    synchronized void guarda() {
        guardando = false;
        if (!sucio) return;
        StringBuilder b = new StringBuilder();
        for (Map.Entry<String, Object> e : m.entrySet()) {
            Object v = e.getValue();
            b.append(v instanceof Integer ? 'i' : v instanceof Long ? 'l' : v instanceof Boolean ? 'b' : 's').append('\t').append(esc(e.getKey())).append('\t').append(esc(v.toString())).append('\n');
        }
        File t = new File(f.getPath() + ".tmp");
        try {
            try (FileOutputStream o = new FileOutputStream(t)) { o.write(b.toString().getBytes(StandardCharsets.UTF_8)); o.getFD().sync(); }
            Files.move(t.toPath(), f.toPath(), StandardCopyOption.REPLACE_EXISTING);
            sucio = false;
        } catch (IOException e) { android.util.Log.e("Memo", "ajustes", e); cita(2000); }
    }
    void cita(long ms) { if (guardando) return; guardando = true; HILO.schedule(this::guarda, ms, java.util.concurrent.TimeUnit.MILLISECONDS); }
    @Override public Editor edit() {
        final Map<String, Object> c = new LinkedHashMap<>();
        return new Editor() {
            @Override public Editor putInt(String k, int v) { c.put(k, v); return this; }
            @Override public Editor putLong(String k, long v) { c.put(k, v); return this; }
            @Override public Editor putBoolean(String k, boolean v) { c.put(k, v); return this; }
            @Override public Editor putString(String k, String v) { c.put(k, v); return this; }
            @Override public Editor remove(String k) { c.put(k, null); return this; }
            @Override public boolean commit() { apply(); synchronized (Preferencias.this) { guarda(); return !sucio; } }
            @Override public void apply() {
                synchronized (Preferencias.this) {
                    for (Map.Entry<String, Object> e : c.entrySet()) if (e.getValue() == null) m.remove(e.getKey()); else m.put(e.getKey(), e.getValue());
                    sucio = true; cita(300);
                }
            }
        };
    }
}
