package android.graphics;

import java.awt.*; import java.awt.geom.*; import java.util.*;
public class Canvas {
    public final Graphics2D g; final Deque<Object[]> pila = new ArrayDeque<>();
    public Canvas(Graphics2D g) { this.g = g; }
    static final Map<Integer, java.awt.Color> COL = new HashMap<>();
    public static java.awt.Color col(int c) { if (COL.size() > 2000) COL.clear(); return COL.computeIfAbsent(c, k -> new java.awt.Color(k, true)); }
    public int save() { pila.push(new Object[]{g.getTransform(), g.getClip()}); return pila.size(); }
    public void restore() { Object[] o = pila.pop(); g.setTransform((AffineTransform) o[0]); g.setClip((Shape) o[1]); }
    public void translate(float x, float y) { g.translate(x, y); } public void scale(float x, float y) { g.scale(x, y); }
    public void rotate(float a, float x, float y) { g.rotate(Math.toRadians(a), x, y); }
    public boolean clipPath(Path p) { g.clip(p.p); return true; }
    public boolean clipRect(float l, float t, float r, float b) { g.clip(new Rectangle2D.Float(l, t, r - l, b - t)); return true; }
    void s(Shape s, Paint p) {
        g.setColor(col(p.color));
        if (p.estilo != Paint.Style.STROKE) g.fill(s);
        if (p.estilo != Paint.Style.FILL) { g.setStroke(new BasicStroke(Math.max(1, p.grueso), p.cabo == Paint.Cap.ROUND ? BasicStroke.CAP_ROUND : p.cabo == Paint.Cap.SQUARE ? BasicStroke.CAP_SQUARE : BasicStroke.CAP_BUTT, BasicStroke.JOIN_MITER)); g.draw(s); }
    }
    public void drawColor(int c) { g.setColor(col(c)); g.fill(g.getClip()); }
    public void drawArc(RectF r, float a, float b, boolean centro, Paint p) { s(new Arc2D.Float(r.left, r.top, r.width(), r.height(), -a, -b, centro ? Arc2D.PIE : Arc2D.OPEN), p); }
    public void drawCircle(float x, float y, float r, Paint p) { s(new Ellipse2D.Float(x - r, y - r, 2 * r, 2 * r), p); }
    public void drawLine(float a, float b, float c, float d, Paint p) { Paint q = new Paint(p); q.estilo = Paint.Style.STROKE; s(new Line2D.Float(a, b, c, d), q); }
    public void drawPath(Path q, Paint p) { s(q.p, p); }
    public void drawRect(float l, float t, float r, float b, Paint p) { s(new Rectangle2D.Float(l, t, r - l, b - t), p); }
    public void drawRect(RectF r, Paint p) { drawRect(r.left, r.top, r.right, r.bottom, p); }
    public void drawRoundRect(float l, float t, float r, float b, float x, float y, Paint p) { s(new RoundRectangle2D.Float(l, t, r - l, b - t, 2 * x, 2 * y), p); }
    public void drawText(String s, float x, float y, Paint p) {
        if (p.al != Paint.Align.LEFT) x -= p.measureText(s) / (p.al == Paint.Align.CENTER ? 2 : 1);
        g.setColor(col(p.color)); escritorio.Fuentes.pinta(g, s, 0, s.length(), p.car(), p.tam, 0, x, y);
    }
}
