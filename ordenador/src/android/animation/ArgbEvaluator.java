package android.animation;

public class ArgbEvaluator implements TypeEvaluator<Object> {
    @Override public Object evaluate(float f, Object a, Object b) {
        int x = (Integer) a, y = (Integer) b, r = 0;
        for (int s = 0; s < 32; s += 8) { int p = x >>> s & 255, q = y >>> s & 255; r |= (Math.round(p + (q - p) * f) & 255) << s; }
        return r;
    }
}
