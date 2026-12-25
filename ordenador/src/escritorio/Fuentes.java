package escritorio;

import android.graphics.Typeface; import java.awt.*; import java.awt.font.*; import java.awt.geom.*; import java.util.*;
/** Roboto, la letra de Android, incluida en el programa. Lo que no tiene Roboto (flechas, ▶, ✓…) sale de DejaVu, también incluida, y lo demás (emojis), de las letras de Windows.
 *  El texto se dibuja como contorno: así cada letra cae en su sitio exacto, sin los saltos de un píxel de Java2D. */
public final class Fuentes {
    static final FontRenderContext FRC = new FontRenderContext(null, true, true);
    static final int EM = 1000;
    public static final class Cara {
        final Font f; final int estilo; Font[] resto; final float asc, desc;
        final float[] av = new float[0x2200]; final boolean[] tiene = new boolean[0x2200];
        final Map<Integer, Float> otros = new HashMap<>(); final Map<Integer, Shape> formas = new HashMap<>();
        Cara(Font base, int estilo) {
            f = base.deriveFont((float) EM); this.estilo = estilo;
            LineMetrics m = f.getLineMetrics("Hg", FRC); asc = m.getAscent() / EM; desc = m.getDescent() / EM;
            Arrays.fill(av, -1);
        }
        /** Las letras de repuesto se leen la primera vez que hacen falta, no al abrir. */
        synchronized Font[] resto() { if (resto == null) resto = new Font[]{lee((estilo & 1) != 0 ? "Simbolos-Bold" : "Simbolos-Regular").deriveFont((float) EM), new Font("Segoe UI Symbol", estilo & 1, EM), new Font("Segoe UI Emoji", 0, EM), new Font("Dialog", estilo & 1, EM)}; return resto; }
        Font fuente(int c) { if (f.canDisplay(c)) return f; for (Font r : resto()) if (r.canDisplay(c)) return r; return f; }
        public float ancho(int c) {
            if (c == '\n' || c == 0x200b || c == 0xad) return 0;
            if (c == '\t') return ancho(' ') * 4;
            if (c < av.length) { if (av[c] < 0) av[c] = mide(c); return av[c]; }
            synchronized (this) { return otros.computeIfAbsent(c, this::mide); }
        }
        float mide(int c) { return fuente(c).createGlyphVector(FRC, new String(Character.toChars(c))).getGlyphMetrics(0).getAdvanceX() / EM; }
        synchronized Shape forma(int c) { return formas.computeIfAbsent(c, k -> fuente(k).createGlyphVector(FRC, new String(Character.toChars(k))).getOutline()); }
    }
    static final Map<Typeface, Cara> CARAS = new HashMap<>(); static final Map<String, Font> LEIDAS = new HashMap<>();
    /** Mejor de un archivo suelto (app/fuentes): desde el .jar, Java las copia antes a una carpeta temporal y en Windows eso tarda. */
    static synchronized Font lee(String n) { return LEIDAS.computeIfAbsent(n, k -> { java.io.File s = new java.io.File(Ventana.PROGRAMA, "app/fuentes/" + k + ".ttf"); if (s.isFile()) try { return Font.createFont(Font.TRUETYPE_FONT, s); } catch (Exception e) { /* la del .jar */ } try (java.io.InputStream i = Fuentes.class.getResourceAsStream("/fuentes/" + k + ".ttf")) { return Font.createFont(Font.TRUETYPE_FONT, i); } catch (Exception e) { throw new RuntimeException(k, e); } }); }
    public static synchronized Cara cara(Typeface t) {
        return CARAS.computeIfAbsent(t == null ? Typeface.DEFAULT : t, k -> {
            boolean n = (k.estilo & 1) != 0, i = (k.estilo & 2) != 0;
            if (k.familia.equals("monospace")) return new Cara(lee(n ? "Mono-Bold" : "Mono-Regular"), k.estilo);
            String p = n ? "Bold" : k.familia.contains("medium") ? "Medium" : k.familia.contains("light") ? "Light" : k.familia.contains("black") ? "Black" : "";
            return new Cara(lee("Roboto-" + (i ? p + "Italic" : p.isEmpty() ? "Regular" : p)), k.estilo);
        });
    }
    /** Dibuja s[a,b) y devuelve el ancho. */
    public static float pinta(Graphics2D g, CharSequence s, int a, int b, Cara c, float px, float espacio, float x, float y) {
        float e = px / EM, x0 = x; AffineTransform t0 = g.getTransform();
        Path2D.Float p = new Path2D.Float(Path2D.WIND_NON_ZERO);
        for (int i = a; i < b; ) {
            int k = Character.codePointAt(s, i); i += Character.charCount(k);
            if (k > 32 && k != 0xa0 && k != 0xad && k != 0x200b) {
                AffineTransform t = new AffineTransform(e, 0, 0, e, x, y); p.append(c.forma(k).getPathIterator(t), false);
            }
            x += c.ancho(k) * px + espacio * px;
        }
        g.fill(p); g.setTransform(t0); return x - x0;
    }
    public static float mide(CharSequence s, int a, int b, Cara c, float px, float espacio) {
        float w = 0; for (int i = a; i < b; ) { int k = Character.codePointAt(s, i); i += Character.charCount(k); w += c.ancho(k) * px + espacio * px; } return w;
    }
}
