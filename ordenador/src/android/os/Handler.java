package android.os;

import java.util.*;
public class Handler {
    static final Map<Runnable, List<javax.swing.Timer>> T = new IdentityHashMap<>();
    public Handler() { }
    public Handler(Looper l) { }
    public boolean post(Runnable r) { return pon(r, 0); }
    public boolean postDelayed(Runnable r, long ms) { return pon(r, ms); }
    public void removeCallbacks(Runnable r) { quita(r); }
    public static boolean pon(Runnable r, long ms) {
        javax.swing.Timer[] t = new javax.swing.Timer[1];
        t[0] = new javax.swing.Timer((int) Math.max(0, ms), e -> {
            synchronized (T) { List<javax.swing.Timer> l = T.get(r); if (l == null || !l.remove(t[0])) return; if (l.isEmpty()) T.remove(r); }
            escritorio.Ventana.colocaSiHaceFalta();
            r.run();
        });
        t[0].setRepeats(false);
        synchronized (T) { T.computeIfAbsent(r, k -> new ArrayList<>()).add(t[0]); }
        t[0].start();
        return true;
    }
    public static void quita(Runnable r) { synchronized (T) { List<javax.swing.Timer> l = T.remove(r); if (l != null) for (javax.swing.Timer t : l) t.stop(); } }
}
