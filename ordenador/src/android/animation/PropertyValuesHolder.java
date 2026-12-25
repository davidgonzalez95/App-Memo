package android.animation;

public class PropertyValuesHolder {
    final String nombre; final float[] v;
    PropertyValuesHolder(String n, float[] v) { nombre = n; this.v = v; }
    public static PropertyValuesHolder ofFloat(String n, float... v) { return new PropertyValuesHolder(n, v); }
}
