package android.text;

import android.graphics.*; import android.text.style.*; import escritorio.Fuentes; import java.util.*;
/** Reparto del texto en líneas, con estilos (como StaticLayout). */
public class Layout {
    static final class Tramo { int a, b; Fuentes.Cara cara; float px; int color, fondo; boolean sub, tach; }
    static final class Linea { int a, b, vis; float ancho, x; int top, base, bottom; boolean puntos; int sangra; }
    final CharSequence t; final List<Tramo> tr = new ArrayList<>(); final List<Linea> li = new ArrayList<>(); final float[] w; final float esp;
    float maxAncho; final TextPaint p; final Fuentes.Cara cb;
    /** al: 0 izquierda, 1 centro, 2 derecha. */
    public Layout(CharSequence t, TextPaint p, float esp, int ancho, int al, float mult, float mas, boolean pad, int maxLineas, boolean elipsis) {
        this.t = t; this.p = p; this.esp = esp; cb = p.car(); int n = t.length(); w = new float[n];
        TreeSet<Integer> c = new TreeSet<>(Arrays.asList(0, n)); Spanned s = t instanceof Spanned ? (Spanned) t : null; Object[] os = s == null ? new Object[0] : s.getSpans(0, n, Object.class);
        for (Object o : os) { c.add(s.getSpanStart(o)); c.add(s.getSpanEnd(o)); }
        Integer a = null;
        for (int b : c) {
            if (a != null && b > a) {
                Tramo r = new Tramo(); r.a = a; r.b = b; r.px = p.tam; r.color = p.color; r.sub = (p.flags & Paint.UNDERLINE_TEXT_FLAG) != 0; r.tach = (p.flags & Paint.STRIKE_THRU_TEXT_FLAG) != 0; Typeface f = p.cara == null ? Typeface.DEFAULT : p.cara;
                for (Object o : os) { if (s.getSpanStart(o) > a || s.getSpanEnd(o) < b) continue;
                    if (o instanceof StyleSpan) f = Typeface.create(f, f.getStyle() | ((StyleSpan) o).getStyle()); else if (o instanceof ForegroundColorSpan) r.color = ((ForegroundColorSpan) o).c; else if (o instanceof BackgroundColorSpan) r.fondo = ((BackgroundColorSpan) o).c;
                    else if (o instanceof RelativeSizeSpan) r.px *= ((RelativeSizeSpan) o).f; else if (o instanceof StrikethroughSpan) r.tach = true; else if (o instanceof UnderlineSpan) r.sub = true; else if (o instanceof TypefaceSpan) f = Typeface.create(((TypefaceSpan) o).f, f.getStyle()); }
                r.cara = Fuentes.cara(p.falsa ? Typeface.create(f, f.getStyle() | 1) : f);
                for (int i = a; i < b; ) { int k = Character.codePointAt(t, i), m = Character.charCount(k); w[i] = r.cara.ancho(k) * r.px + (k == '\n' ? 0 : esp * r.px); i += m; }
                tr.add(r);
            }
            a = b;
        }
        int i = 0;
        while (true) {
            int j = i; float x = 0, xv = 0; int corte = -1; float xc = 0; Linea l = new Linea(); l.a = i;
            for (Object o : os) if (o instanceof LeadingMarginSpan && s.getSpanStart(o) <= i && s.getSpanEnd(o) > i) l.sangra += ((LeadingMarginSpan) o).getLeadingMargin(i == 0 || t.charAt(i - 1) == '\n');
            float lim = ancho < 0 ? Float.MAX_VALUE : ancho - l.sangra + .02f;
            while (j < n && t.charAt(j) != '\n') {
                char ch = t.charAt(j); boolean blanco = ch == ' ' || ch == '\t';
                if (ch == '\t') for (Object o : os) if (o instanceof TabStopSpan && s.getSpanStart(o) <= j && s.getSpanEnd(o) > j && ((TabStopSpan) o).getTabStop() > x + l.sangra) w[j] = ((TabStopSpan) o).getTabStop() - x - l.sangra;
                if (!blanco && x + w[j] > lim && j > i) { if (corte > i) { j = corte; xv = xc; } else xv = x; break; }
                x += w[j]; if (!blanco) xv = x;
                j++;
                if (j < n && Character.isLowSurrogate(t.charAt(j))) j++;
                if (blanco || (ch == '-' || ch == '–' || ch == '—' || ch == '/' || ch == '\u00ad' || ch == '\u200b') && j < n && Character.isLetter(t.charAt(j)) && j - 1 > i) { corte = j; xc = blanco ? xv : x; }
            }
            l.b = j; l.ancho = ancho < 0 ? x : xv; l.vis = j; while (l.vis > l.a && t.charAt(l.vis - 1) == ' ') l.vis--;
            li.add(l); boolean salto = j < n && t.charAt(j) == '\n';
            if (maxLineas > 0 && li.size() == maxLineas && (j < n)) {
                if (elipsis) { l.puntos = true; float pt = cb.ancho('…') * p.tam; float q = 0; int k = l.a; int tope = n; float disp = ancho < 0 ? Float.MAX_VALUE : ancho - pt;
                    while (k < tope && t.charAt(k) != '\n' && q + w[k] <= disp) { q += w[k]; k++; } while (k > l.a && t.charAt(k - 1) == ' ') { k--; q -= w[k]; } l.vis = k; l.b = n; l.ancho = q + pt; }
                break;
            }
            if (!salto && j >= n) break;
            i = salto ? j + 1 : j;
        }
        int y = 0;
        for (int k = 0; k < li.size(); k++) {
            Linea l = li.get(k); float as = 0, de = 0; boolean hay = false;
            for (Tramo r : tr) if (r.a < Math.max(l.b, l.a + 1) && r.b > l.a) { float q = r.px; if (l.b > l.a) { as = Math.max(as, .9277344f * q); de = Math.max(de, .24414062f * q); hay = true; } }
            if (!hay) { as = .9277344f * p.tam; de = .24414062f * p.tam; }
            int A = Math.round(as), D = Math.round(de);
            if (pad && k == 0) A = (int) Math.ceil(as * 1.05615234f / .9277344f); boolean ult = k == li.size() - 1; if (pad && ult) D = (int) Math.ceil(de * .27099609f / .24414062f);
            int extra = ult ? 0 : Math.round((A + D) * (mult - 1) + mas);
            l.top = y; l.base = y + A; l.bottom = y = l.base + D + extra; maxAncho = Math.max(maxAncho, l.ancho + l.sangra);
        }
        for (Linea l : li) l.x = al == 0 || ancho < 0 ? l.sangra : al == 1 ? (ancho - l.ancho) / 2 : ancho - l.ancho;
    }
    public float anchoMax() { return maxAncho; } public int getHeight() { return li.get(li.size() - 1).bottom; } public int getLineCount() { return li.size(); }
    public int altoDe(int n) { return li.get(Math.min(n, li.size()) - 1).bottom; }
    public int getLineTop(int i) { return li.get(i).top; } public int getLineBottom(int i) { return li.get(i).bottom; } public int getLineBaseline(int i) { return li.get(i).base; }
    public int getLineStart(int i) { return li.get(i).a; } public int getLineEnd(int i) { return li.get(i).b; }
    public int getLineForOffset(int o) { for (int i = li.size() - 1; i > 0; i--) if (o >= li.get(i).a) return i; return 0; }
    public int getLineForVertical(int y) { for (int i = 0; i < li.size(); i++) if (y < li.get(i).bottom) return i; return li.size() - 1; }
    public float getPrimaryHorizontal(int o) { Linea l = li.get(getLineForOffset(o)); float x = l.x; for (int i = l.a; i < o && i < l.b; i++) x += w[i]; return x; }
    public int getOffsetForHorizontal(int n, float x) { Linea l = li.get(n); float q = l.x; for (int i = l.a; i < l.vis; i++) { if (x < q + w[i] / 2) return i; q += w[i]; } return l.vis; }
    /** Como getOffsetForHorizontal, pero la letra que hay justo debajo del ratón. */
    public int letraEn(int n, float x) { Linea l = li.get(n); float q = l.x; for (int i = l.a; i < l.vis; i++) { if (x < q + w[i]) return i; q += w[i]; } return Math.max(l.a, l.vis); }
    public void draw(Canvas c, int s0, int s1, int colSel) {
        java.awt.Rectangle v = c.g.getClipBounds();
        for (Linea l : li) {
            if (v != null && (l.bottom < v.y || l.top > v.y + v.height)) continue;
            if (s1 > s0 && s0 <= l.b && s1 > l.a) { float a = getX(l, Math.max(s0, l.a)), b = getX(l, Math.min(s1, l.b)); if (s1 > l.b && b == a) b += 4; c.g.setColor(Canvas.col(colSel)); c.g.fill(new java.awt.geom.Rectangle2D.Float(a, l.top, b - a, l.bottom - l.top)); }
            float x = l.x;
            for (Tramo r : tr) {
                int a = Math.max(r.a, l.a), b = Math.min(r.b, l.vis); if (b <= a) continue;
                float q = 0; for (int i = a; i < b; i++) q += w[i];
                if (r.fondo >>> 24 != 0) { c.g.setColor(Canvas.col(r.fondo)); c.g.fill(new java.awt.geom.Rectangle2D.Float(x, l.top, q, l.bottom - l.top)); }
                c.g.setColor(Canvas.col(r.color)); Fuentes.pinta(c.g, t, a, b, r.cara, r.px, esp, x, l.base);
                float g = Math.max(1, r.px / 18);
                if (r.sub) c.g.fill(new java.awt.geom.Rectangle2D.Float(x, l.base + r.px * .1f, q, g)); if (r.tach) c.g.fill(new java.awt.geom.Rectangle2D.Float(x, l.base - r.px * .28f, q, g));
                x += q;
            }
            if (l.puntos) { c.g.setColor(Canvas.col(tr.isEmpty() ? p.color : tr.get(tr.size() - 1).color)); Fuentes.pinta(c.g, "…", 0, 1, cb, p.tam, 0, x, l.base); }
        }
    }
    float getX(Linea l, int o) { float x = l.x; for (int i = l.a; i < o && i < l.b; i++) x += w[i]; return x; }
}
