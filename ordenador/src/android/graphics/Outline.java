package android.graphics;

public class Outline { public int l, t, r, b; public float radio = -1; public void setRoundRect(int l, int t, int r, int b, float x) { this.l = l; this.t = t; this.r = r; this.b = b; radio = x; } }
