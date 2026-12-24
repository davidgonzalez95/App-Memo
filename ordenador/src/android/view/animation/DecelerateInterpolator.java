package android.view.animation;

public class DecelerateInterpolator implements Interpolator {
    final double f;
    public DecelerateInterpolator() { this(1f); }
    public DecelerateInterpolator(float f) { this.f = f; }
    @Override public float getInterpolation(float t) { return (float) (1 - Math.pow(1 - t, 2 * f)); }
}
