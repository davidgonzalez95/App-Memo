package escritorio;

import android.graphics.*; import java.awt.BasicStroke; import java.awt.geom.*; import java.util.*; import org.w3c.dom.*;
/** Los iconos de res/drawable (vector XML de Android). */
public final class Vector {
    static class T { Path2D p; int relleno, trazo; float grueso = 1; int cabo = BasicStroke.CAP_BUTT, union = BasicStroke.JOIN_MITER; }
    final List<T> l = new ArrayList<>(); float w = 24, h = 24, vw = 24, vh = 24;
    static float n(Element e, String k, float d) { String s = e.getAttribute("android:" + k); return s.isEmpty() ? d : Float.parseFloat(s.replaceAll("[a-z]+$", "")); }
    static int c(Element e, String k) { String s = e.getAttribute("android:" + k); return s.startsWith("#") ? Color.parseColor(s) : 0; }
    public static Vector lee(java.io.InputStream in) throws Exception {
        try (java.io.InputStream i = in) {
            Element r = javax.xml.parsers.DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(i).getDocumentElement(); Vector v = new Vector();
            v.w = n(r, "width", 24); v.h = n(r, "height", 24); v.vw = n(r, "viewportWidth", 24); v.vh = n(r, "viewportHeight", 24);
            NodeList ps = r.getElementsByTagName("path");
            for (int k = 0; k < ps.getLength(); k++) { Element e = (Element) ps.item(k); T t = new T(); t.p = trazado(e.getAttribute("android:pathData")); t.relleno = c(e, "fillColor"); t.trazo = c(e, "strokeColor"); t.grueso = n(e, "strokeWidth", 0);
                if (e.getAttribute("android:strokeLineCap").equals("round")) t.cabo = BasicStroke.CAP_ROUND; if (e.getAttribute("android:strokeLineJoin").equals("round")) t.union = BasicStroke.JOIN_ROUND; v.l.add(t); }
            return v;
        }
    }
    static Path2D trazado(String s) {
        Path2D.Float p = new Path2D.Float(Path2D.WIND_NON_ZERO); java.util.regex.Matcher m = java.util.regex.Pattern.compile("([MmLlHhVvCcSsQqTtAaZz])([^MmLlHhVvCcSsQqTtAaZz]*)").matcher(s);
        float x = 0, y = 0, sx = 0, sy = 0, cx = 0, cy = 0; char ant = ' ';
        while (m.find()) {
            char c = m.group(1).charAt(0), C = Character.toUpperCase(c); boolean rel = c != C; float[] a = nums(m.group(2), C == 'A');
            if (C == 'Z') { p.closePath(); x = sx; y = sy; ant = C; continue; }
            int k = C == 'H' || C == 'V' ? 1 : C == 'C' ? 6 : C == 'S' || C == 'Q' ? 4 : C == 'A' ? 7 : 2;
            for (int i = 0; i + k <= a.length; i += k) {
                float ox = rel ? x : 0, oy = rel ? y : 0;
                switch (C) {
                    case 'M': x = ox + a[i]; y = oy + a[i + 1]; if (i == 0) { p.moveTo(x, y); sx = x; sy = y; } else p.lineTo(x, y); break;
                    case 'L': x = ox + a[i]; y = oy + a[i + 1]; p.lineTo(x, y); break;
                    case 'H': x = ox + a[i]; p.lineTo(x, y); break;
                    case 'V': y = oy + a[i]; p.lineTo(x, y); break;
                    case 'C': cx = ox + a[i + 2]; cy = oy + a[i + 3]; p.curveTo(ox + a[i], oy + a[i + 1], cx, cy, x = ox + a[i + 4], y = oy + a[i + 5]); break;
                    case 'S': { float qx = ant == 'C' || ant == 'S' ? 2 * x - cx : x, qy = ant == 'C' || ant == 'S' ? 2 * y - cy : y; cx = ox + a[i]; cy = oy + a[i + 1]; p.curveTo(qx, qy, cx, cy, x = ox + a[i + 2], y = oy + a[i + 3]); break; }
                    case 'Q': cx = ox + a[i]; cy = oy + a[i + 1]; p.quadTo(cx, cy, x = ox + a[i + 2], y = oy + a[i + 3]); break;
                    case 'A': { float nx = ox + a[i + 5], ny = oy + a[i + 6]; arco(p, x, y, a[i], a[i + 1], a[i + 2], a[i + 3] != 0, a[i + 4] != 0, nx, ny); x = nx; y = ny; break; }
                    default: throw new IllegalArgumentException(s);
                }
                ant = C;
            }
        }
        return p;
    }
    static float[] nums(String s, boolean arco) {
        List<Float> l = new ArrayList<>(); int i = 0; java.util.regex.Matcher m = java.util.regex.Pattern.compile("[-+]?(?:\\d+\\.?\\d*|\\.\\d+)(?:[eE][-+]?\\d+)?").matcher(s);
        while (i < s.length()) { char c = s.charAt(i); if (c == ' ' || c == ',' || c == '\n') { i++; continue; }
            int q = l.size() % 7; if (arco && (q == 3 || q == 4)) { l.add((float) (c - '0')); i++; continue; }
            if (!m.find(i)) break; l.add(Float.parseFloat(m.group())); i = m.end(); }
        float[] r = new float[l.size()]; for (int k = 0; k < r.length; k++) r[k] = l.get(k); return r;
    }
    static void arco(Path2D p, double x0, double y0, double rx, double ry, double ang, boolean grande, boolean sweep, double x, double y) {
        if (rx == 0 || ry == 0) { p.lineTo(x, y); return; }
        double f = Math.toRadians(ang), co = Math.cos(f), si = Math.sin(f), dx = (x0 - x) / 2, dy = (y0 - y) / 2, x1 = co * dx + si * dy, y1 = -si * dx + co * dy; rx = Math.abs(rx); ry = Math.abs(ry);
        double L = x1 * x1 / (rx * rx) + y1 * y1 / (ry * ry); if (L > 1) { rx *= Math.sqrt(L); ry *= Math.sqrt(L); }
        double q = Math.max(0, (rx * rx * ry * ry - rx * rx * y1 * y1 - ry * ry * x1 * x1) / (rx * rx * y1 * y1 + ry * ry * x1 * x1)), k = (grande == sweep ? -1 : 1) * Math.sqrt(q), cx1 = k * rx * y1 / ry, cy1 = -k * ry * x1 / rx;
        double cx = co * cx1 - si * cy1 + (x0 + x) / 2, cy = si * cx1 + co * cy1 + (y0 + y) / 2, a = Math.atan2((y1 - cy1) / ry, (x1 - cx1) / rx), b = Math.atan2((-y1 - cy1) / ry, (-x1 - cx1) / rx) - a;
        if (sweep && b < 0) b += 2 * Math.PI; if (!sweep && b > 0) b -= 2 * Math.PI;
        Arc2D.Double r = new Arc2D.Double(cx - rx, cy - ry, 2 * rx, 2 * ry, -Math.toDegrees(a), -Math.toDegrees(b), Arc2D.OPEN); p.append(AffineTransform.getRotateInstance(f, cx, cy).createTransformedShape(r), true);
    }
    public static class Dib extends android.graphics.drawable.Drawable {
        final Vector v; public Integer tinte; public Dib(Vector v) { this.v = v; }
        @Override public int getIntrinsicWidth() { return Math.round(v.w * Ventana.METRICAS.density); } @Override public int getIntrinsicHeight() { return Math.round(v.h * Ventana.METRICAS.density); }
        @Override public void draw(Canvas k) {
            k.save(); k.g.translate(lim.left, lim.top); k.g.scale(lim.width() / v.vw, lim.height() / v.vh);
            for (T t : v.l) {
                if (t.relleno >>> 24 != 0) { k.g.setColor(Canvas.col(tinte == null ? t.relleno : tinte)); k.g.fill(t.p); }
                if (t.trazo >>> 24 != 0) { k.g.setColor(Canvas.col(tinte == null ? t.trazo : tinte)); k.g.setStroke(new BasicStroke(t.grueso, t.cabo, t.union)); k.g.draw(t.p); }
            }
            k.restore();
        }
        @Override public void setAlpha(int a) { } @Override public void setColorFilter(ColorFilter f) { } @Override public int getOpacity() { return -3; }
    }
}
