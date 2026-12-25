package android.animation;

import java.util.ArrayList;
public class ValueAnimator extends Animator implements escritorio.Reloj.Tic {
    public interface AnimatorUpdateListener { void onAnimationUpdate(ValueAnimator a); }
    float[] v; Object[] ob; TypeEvaluator ev;
    long dura = 300, espera; TimeInterpolator in = new android.view.animation.AccelerateDecelerateInterpolator();
    final ArrayList<AnimatorUpdateListener> al = new ArrayList<>();
    long t0; boolean corre, empezo; float frac;
    public static ValueAnimator ofFloat(float... v) { ValueAnimator a = new ValueAnimator(); a.v = v; return a; }
    public static ValueAnimator ofObject(TypeEvaluator e, Object... o) { ValueAnimator a = new ValueAnimator(); a.ev = e; a.ob = o; return a; }
    public ValueAnimator setDuration(long d) { dura = d; return this; }
    public void setStartDelay(long d) { espera = d; }
    public void setInterpolator(TimeInterpolator i) { in = i == null ? new android.view.animation.LinearInterpolator() : i; }
    public void addUpdateListener(AnimatorUpdateListener l) { al.add(l); }
    public float getAnimatedFraction() { return frac; }
    static float valor(float[] v, float f) {
        if (v.length == 1) return v[0];
        int n = v.length - 1;
        int i = Math.max(0, Math.min(n - 1, (int) Math.floor(f * n)));
        return v[i] + (v[i + 1] - v[i]) * (f * n - i);
    }
    @SuppressWarnings("unchecked")
    public Object getAnimatedValue() {
        if (ob != null) { int n = ob.length - 1; int i = Math.max(0, Math.min(n - 1, (int) (frac * n))); return ev.evaluate(frac * n - i, ob[i], ob[i + 1]); }
        return valor(v, frac);
    }
    void aplica() { }
    @Override public void start() {
        t0 = System.nanoTime(); corre = true; empezo = false;
        escritorio.Reloj.pon(this);
    }
    @Override public void cancel() { if (corre) { corre = false; escritorio.Reloj.quita(this); for (AnimatorListener l : new ArrayList<>(oyentes)) { l.onAnimationCancel(this); l.onAnimationEnd(this); } } }
    @Override public boolean isRunning() { return corre; }
    @Override public boolean tic(long ahora) {
        if (!corre) return false;
        double ms = (ahora - t0) / 1e6 - espera;
        if (ms < 0) return true;
        if (!empezo) { empezo = true; for (AnimatorListener l : new ArrayList<>(oyentes)) l.onAnimationStart(this); }
        float x = dura <= 0 ? 1 : (float) Math.min(1, ms / dura);
        frac = in.getInterpolation(x);
        aplica();
        for (AnimatorUpdateListener l : new ArrayList<>(al)) l.onAnimationUpdate(this);
        if (x < 1) return true;
        corre = false;
        for (AnimatorListener l : new ArrayList<>(oyentes)) l.onAnimationEnd(this);
        return corre;
    }
}
