package android.animation;

public class ObjectAnimator extends ValueAnimator {
    android.view.View o; PropertyValuesHolder[] ps;
    public static ObjectAnimator ofFloat(Object o, String p, float... v) { return ofPropertyValuesHolder(o, PropertyValuesHolder.ofFloat(p, v)); }
    public static ObjectAnimator ofPropertyValuesHolder(Object o, PropertyValuesHolder... p) {
        ObjectAnimator a = new ObjectAnimator(); a.o = (android.view.View) o; a.ps = p; a.v = p[0].v; return a;
    }
    @Override public ObjectAnimator setDuration(long d) { super.setDuration(d); return this; }
    @Override void aplica() {
        for (PropertyValuesHolder p : ps) pon(o, p.nombre, p.v.length == 1 ? p.v[0] : valor(p.v, frac));
    }
    public static void pon(android.view.View o, String n, float x) {
        switch (n) {
            case "alpha": o.setAlpha(x); break;
            case "translationX": o.setTranslationX(x); break;
            case "translationY": o.setTranslationY(x); break;
            case "scaleX": o.setScaleX(x); break;
            case "scaleY": o.setScaleY(x); break;
            case "rotation": o.setRotation(x); break;
            case "rotationY": o.setRotationY(x); break;
            case "elevation": o.setElevation(x); break;
            default: throw new IllegalArgumentException(n);
        }
    }
    public static float lee(android.view.View o, String n) {
        switch (n) {
            case "alpha": return o.getAlpha();
            case "translationX": return o.getTranslationX();
            case "translationY": return o.getTranslationY();
            case "scaleX": return o.getScaleX();
            case "scaleY": return o.getScaleY();
            case "rotation": return o.getRotation();
            case "rotationY": return o.getRotationY();
            case "elevation": return o.getElevation();
        }
        throw new IllegalArgumentException(n);
    }
}
