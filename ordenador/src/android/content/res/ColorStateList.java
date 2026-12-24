package android.content.res;

public class ColorStateList {
    public final int[][] e; public final int[] c;
    public ColorStateList(int[][] e, int[] c) { this.e = e; this.c = c; }
    public static ColorStateList valueOf(int c) { return new ColorStateList(new int[][]{{}}, new int[]{c}); }
    public int color(boolean marcado) { for (int i = 0; i < e.length; i++) if (e[i].length == 0 || marcado) return c[i]; return c[c.length - 1]; }
}
