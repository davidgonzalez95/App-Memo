package escritorio;

import java.util.ArrayList;
/** Reloj de las animaciones: unos 60 fotogramas por segundo mientras haya algo moviéndose. */
public final class Reloj {
    public interface Tic { boolean tic(long ahoraNs); }
    static final ArrayList<Tic> l = new ArrayList<>();
    static final javax.swing.Timer t = new javax.swing.Timer(15, e -> pasa());
    static { t.setCoalesce(true); }
    public static void pon(Tic x) { if (!l.contains(x)) l.add(x); if (!t.isRunning()) t.start(); }
    public static void quita(Tic x) { l.remove(x); }
    public static void luego(Runnable r) { javax.swing.SwingUtilities.invokeLater(r); }
    static void pasa() {
        long a = System.nanoTime();
        for (Tic x : new ArrayList<>(l)) if (l.contains(x) && !x.tic(a)) l.remove(x);
        if (l.isEmpty()) t.stop();
        Ventana.repinta();
    }
}
