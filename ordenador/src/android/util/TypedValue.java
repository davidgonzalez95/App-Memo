package android.util;

public class TypedValue {
    public static final int COMPLEX_UNIT_PX = 0, COMPLEX_UNIT_DIP = 1, COMPLEX_UNIT_SP = 2; public int resourceId;
    public static float applyDimension(int u, float v, DisplayMetrics m) { return u == COMPLEX_UNIT_PX ? v : u == COMPLEX_UNIT_SP ? v * m.scaledDensity : v * m.density; }
}
