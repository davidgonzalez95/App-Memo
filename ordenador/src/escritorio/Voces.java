package escritorio;

import android.speech.tts.Voice; import java.io.*; import java.util.*;
/** Las voces de Piper que van con el programa (funcionan sin internet). Cada voz es un piper.exe que se queda abierto esperando frases. */
public final class Voces {
    static final Map<String, String> V = new LinkedHashMap<>(); static { V.put("de", "de_DE-thorsten-medium"); V.put("en", "en_GB-cori-medium"); }
    static File dir() { return new File(Ventana.PROGRAMA, "voces"); } static File exe() { return new File(dir(), Sistema.WINDOWS ? "piper/piper.exe" : "piper/piper"); }
    public static boolean hay() { return exe().isFile(); } public static boolean tiene(String i) { return V.containsKey(i) && new File(dir(), V.get(i) + ".onnx").isFile(); }
    public static List<Voice> lista() { List<Voice> l = new ArrayList<>(); for (Map.Entry<String, String> e : V.entrySet()) if (tiene(e.getKey())) l.add(new Voice(e.getValue(), Locale.forLanguageTag(e.getValue().substring(0, 5).replace('_', '-')))); return l; }
    public static final java.util.concurrent.ExecutorService HILO = java.util.concurrent.Executors.newSingleThreadExecutor(r -> { Thread t = new Thread(r, "piper"); t.setDaemon(true); return t; });
    static final class P { Process p; BufferedReader r; Writer w; } static final LinkedHashMap<String, P> ps = new LinkedHashMap<>(8, .75f, true); static int n; static boolean lista;
    static { Runtime.getRuntime().addShutdownHook(new Thread(Voces::cierra)); }
    public static void cierra() { synchronized (ps) { for (P p : ps.values()) p.p.destroyForcibly(); ps.clear(); } }
    /** Deja la voz alemana cargada antes de que haga falta. */
    public static void prepara() { if (lista) return; lista = true; HILO.submit(() -> { try { proceso("de", 1); } catch (Exception e) { android.util.Log.e("Memo", "piper", e); } }); }
    static P proceso(String i, float ritmo) throws IOException {
        String largo = String.format(Locale.ROOT, "%.2f", Math.round(1 / Math.max(.4f, Math.min(2.5f, ritmo)) * 20) / 20f), k = i + largo;
        synchronized (ps) { P p = ps.get(k); if (p != null && p.p.isAlive()) return p; ps.remove(k); while (ps.size() >= 3) { Iterator<P> it = ps.values().iterator(); it.next().p.destroyForcibly(); it.remove(); }
            File t = new File(dir(), "tmp"); t.mkdirs(); p = new P(); ProcessBuilder b = new ProcessBuilder(exe().getAbsolutePath(), "--model", V.get(i) + ".onnx", "--espeak_data", "piper/espeak-ng-data", "--json-input", "--length_scale", largo, "--sentence_silence", "0.25", "--quiet").directory(dir()).redirectError(ProcessBuilder.Redirect.DISCARD); if (!Sistema.WINDOWS) b.environment().put("LD_LIBRARY_PATH", new File(dir(), "piper").getAbsolutePath()); p.p = b.start(); p.r = new BufferedReader(new InputStreamReader(p.p.getInputStream())); p.w = new OutputStreamWriter(p.p.getOutputStream(), "US-ASCII"); ps.put(k, p); return p; }
    }
    static final Map<String, Audio> CACHE = new LinkedHashMap<String, Audio>(32, .75f, true) { @Override protected boolean removeEldestEntry(Map.Entry<String, Audio> e) { return size() > 40; } };
    public static Audio di(String i, String t, float ritmo) throws Exception {
        t = t.replaceAll("[\\s\\p{Cntrl}]+", " ").trim(); if (t.isEmpty()) return null; String c = i + ritmo + t; Audio a = CACHE.get(c); if (a != null) return a;
        P p = proceso(i, ritmo); String f = "tmp/" + (n++ % 8) + ".wav"; StringBuilder s = new StringBuilder("{\"text\":\""); for (char x : t.toCharArray()) if (x == '"' || x == '\\') s.append('\\').append(x); else if (x < 128) s.append(x); else s.append(String.format("\\u%04x", (int) x)); s.append("\",\"output_file\":\"").append(f).append("\"}\n");
        p.w.write(s.toString()); p.w.flush(); if (p.r.readLine() == null) throw new IOException("piper se ha cerrado"); File w = new File(dir(), f); a = Audio.lee(w); w.delete(); CACHE.put(c, a); return a; }
}
