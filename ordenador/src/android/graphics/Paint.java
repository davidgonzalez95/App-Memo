package android.graphics;

public class Paint {
    public static final int ANTI_ALIAS_FLAG = 1, UNDERLINE_TEXT_FLAG = 8, STRIKE_THRU_TEXT_FLAG = 16;
    public enum Style { FILL, STROKE, FILL_AND_STROKE } public enum Cap { BUTT, ROUND, SQUARE } public enum Align { LEFT, CENTER, RIGHT }
    public static class FontMetrics { public float ascent, descent, top, bottom, leading; }
    public int color = 0xff000000, flags; public float grueso, tam = 12; public Style estilo = Style.FILL; public Cap cabo = Cap.BUTT; public Align al = Align.LEFT; public Typeface cara; public boolean falsa;
    public Paint() { } public Paint(int f) { flags = f; }
    public Paint(Paint p) { color = p.color; flags = p.flags; grueso = p.grueso; tam = p.tam; estilo = p.estilo; cabo = p.cabo; al = p.al; cara = p.cara; falsa = p.falsa; }
    public void setColor(int c) { color = c; } public int getColor() { return color; }
    public void setAlpha(int a) { color = color & 0xffffff | a << 24; }
    public void setFakeBoldText(boolean b) { falsa = b; } public void setStrokeCap(Cap c) { cabo = c; } public void setStrokeWidth(float w) { grueso = w; } public void setStyle(Style s) { estilo = s; }
    public void setTextAlign(Align a) { al = a; } public void setTextSize(float s) { tam = s; } public float getTextSize() { return tam; } public Typeface setTypeface(Typeface t) { cara = t; return t; }
    public void setAntiAlias(boolean b) { }
    public escritorio.Fuentes.Cara car() { return escritorio.Fuentes.cara(falsa ? Typeface.create(cara, Typeface.BOLD) : cara); }
    public float measureText(String s) { return escritorio.Fuentes.mide(s, 0, s.length(), car(), tam, 0); }
    public FontMetrics getFontMetrics() { FontMetrics m = new FontMetrics(); m.ascent = -.9277344f * tam; m.descent = .24414062f * tam; m.top = -1.05615234f * tam; m.bottom = .27099609f * tam; return m; }
}
