package android.graphics;

public class Typeface {
    public static final int NORMAL = 0, BOLD = 1, ITALIC = 2, BOLD_ITALIC = 3;
    public static final Typeface DEFAULT = new Typeface("sans-serif", 0), DEFAULT_BOLD = new Typeface("sans-serif", 1), MONOSPACE = new Typeface("monospace", 0);
    public final String familia; public final int estilo;
    Typeface(String f, int e) { familia = f == null ? "sans-serif" : f; estilo = e; }
    public static Typeface create(String f, int e) { return new Typeface(f, e); }
    public static Typeface create(Typeface t, int e) { return new Typeface(t == null ? null : t.familia, e); }
    public int getStyle() { return estilo; }
    @Override public boolean equals(Object o) { return o instanceof Typeface && ((Typeface) o).estilo == estilo && ((Typeface) o).familia.equals(familia); }
    @Override public int hashCode() { return familia.hashCode() * 4 + estilo; }
}
