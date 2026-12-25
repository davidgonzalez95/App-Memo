package android.view.animation;

public class AccelerateInterpolator implements Interpolator {
    final double f;
    public AccelerateInterpolator() { this(1f); }
    public AccelerateInterpolator(float f) { this.f = f; }
    @Override public float getInterpolation(float t) { return (float) Math.pow(t, 2 * f); }
}
