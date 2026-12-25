package android.view.animation;

public class AlphaAnimation extends Animation {
    final float de, a;
    public AlphaAnimation(float de, float a) { this.de = de; this.a = a; }
    @Override public float alfa(long ms) { float t = punto(ms); return t < 0 ? -1 : de + (a - de) * t; }
}
