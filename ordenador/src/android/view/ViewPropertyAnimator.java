package android.view;

import java.util.*;
/** view.animate(): si no se llama a start(), arranca sola en el siguiente fotograma, como en Android. */
public class ViewPropertyAnimator {
    final View v;
    long dura = 300, espera; android.animation.TimeInterpolator in = new android.view.animation.AccelerateDecelerateInterpolator();
    Map<String, Float> pend = new LinkedHashMap<>();
    Runnable fin;
    boolean citada;
    final Map<String, Object> dueno = new HashMap<>();
    ViewPropertyAnimator(View v) { this.v = v; }
    ViewPropertyAnimator p(String n, float x) { pend.put(n, x); cita(); return this; }
    void cita() { if (!citada) { citada = true; escritorio.Reloj.luego(() -> { if (citada) start(); }); } }
    public ViewPropertyAnimator alpha(float x) { return p("alpha", x); }
    public ViewPropertyAnimator scaleX(float x) { return p("scaleX", x); }
    public ViewPropertyAnimator scaleY(float x) { return p("scaleY", x); }
    public ViewPropertyAnimator translationX(float x) { return p("translationX", x); }
    public ViewPropertyAnimator translationY(float x) { return p("translationY", x); }
    public ViewPropertyAnimator rotation(float x) { return p("rotation", x); }
    public ViewPropertyAnimator setDuration(long d) { dura = d; return this; }
    public ViewPropertyAnimator setStartDelay(long d) { espera = d; return this; }
    public ViewPropertyAnimator setInterpolator(android.animation.TimeInterpolator i) { in = i; return this; }
    public ViewPropertyAnimator withEndAction(Runnable r) { fin = r; return this; }
    public void cancel() { dueno.clear(); pend.clear(); citada = false; fin = null; }
    public void start() {
        citada = false;
        if (pend.isEmpty()) return;
        final Map<String, Float> hasta = pend; pend = new LinkedHashMap<>();
        final Map<String, Float> desde = new HashMap<>();
        final Runnable alFin = fin; fin = null;
        final long d = dura, e = espera, t0 = System.nanoTime();
        final android.animation.TimeInterpolator i = in;
        final Object yo = new Object();
        for (String n : hasta.keySet()) dueno.put(n, yo);
        escritorio.Reloj.pon(new escritorio.Reloj.Tic() {
            @Override public boolean tic(long ahora) {
                double ms = (ahora - t0) / 1e6 - e;
                boolean mia = false;
                for (String n : hasta.keySet()) if (dueno.get(n) == yo) mia = true;
                if (!mia) return false;
                if (ms < 0) return true;
                float x = d <= 0 ? 1 : (float) Math.min(1, ms / d), f = i.getInterpolation(x);
                for (Map.Entry<String, Float> k : hasta.entrySet()) {
                    if (dueno.get(k.getKey()) != yo) continue;
                    Float a = desde.get(k.getKey());
                    if (a == null) desde.put(k.getKey(), a = android.animation.ObjectAnimator.lee(v, k.getKey()));
                    android.animation.ObjectAnimator.pon(v, k.getKey(), a + (k.getValue() - a) * f);
                }
                if (x < 1) return true;
                for (String n : hasta.keySet()) dueno.remove(n, yo);
                if (alFin != null) alFin.run();
                return false;
            }
        });
    }
}
