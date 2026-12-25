package android.view.animation;

public class OvershootInterpolator implements Interpolator {
    final float s;
    public OvershootInterpolator() { this(2f); }
    public OvershootInterpolator(float s) { this.s = s; }
    @Override public float getInterpolation(float t) { t -= 1; return t * t * ((s + 1) * t + s) + 1; }
}
