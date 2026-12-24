package android.view.animation;

/** Solo las animaciones de opacidad que usa Memo (AlphaAnimation). */
public abstract class Animation {
    public static final int RESTART = 1, REVERSE = 2, INFINITE = -1;
    long dura = 300, espera; int modo = RESTART, veces;
    public void setDuration(long ms) { dura = ms; } public void setStartOffset(long ms) { espera = ms; } public void setRepeatMode(int m) { modo = m; } public void setRepeatCount(int n) { veces = n; }
    /** Opacidad a los ms de empezar; negativa cuando ya ha terminado. */
    public abstract float alfa(long ms);
    float punto(long ms) {
        ms -= espera; if (ms < 0) return 0;
        long v = ms / Math.max(1, dura); if (veces >= 0 && v > veces) return -1;
        float t = (ms % dura) / (float) dura; if (modo == REVERSE && v % 2 == 1) t = 1 - t;
        return (float) (Math.cos((t + 1) * Math.PI) / 2 + .5);
    }
}
