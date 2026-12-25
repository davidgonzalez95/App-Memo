package escritorio;

import android.graphics.Canvas; import android.view.MotionEvent;
/** Barra de desplazamiento: fina a la derecha, y más ancha con el ratón encima. */
public final class Barra {
    public interface Dueno { int tope(); int total(); int pos(); int visto(); void ve(int y); }
    final Dueno d; float y0; int p0; boolean cogida; public static float rx = -1, ry; Barra(Dueno d, int x) { this.d = d; } public Barra(Dueno d) { this.d = d; }
    float den() { return Ventana.METRICAS.density; } float alto() { return Math.max(28 * den(), (float) d.visto() * d.visto() / Math.max(1, d.total())); } float y() { return d.pos() / (float) Math.max(1, d.tope()) * (d.visto() - alto()); }
    public boolean coge(MotionEvent e, int w) { if (e.a == MotionEvent.ACTION_DOWN) cogida = d.tope() > 0 && e.x > w - 10 * den() && e.y >= y() && e.y <= y() + alto(); if (cogida && e.a == MotionEvent.ACTION_DOWN) { y0 = e.y; p0 = d.pos(); } return cogida; }
    public boolean mueve(MotionEvent e, int w) { if (!cogida) return false; if (e.a == MotionEvent.ACTION_MOVE) d.ve(Math.round(p0 + (e.y - y0) * d.tope() / Math.max(1, d.visto() - alto()))); if (e.a == MotionEvent.ACTION_UP || e.a == MotionEvent.ACTION_CANCEL) { cogida = false; Ventana.repinta(); } return true; }
    public void pinta(Canvas c, int w) { if (d.tope() <= 0) return; float g = (cogida ? 7 : 4) * den(), m = 2 * den(); c.g.setColor(Canvas.col(com.memo.tarjetas.UI.oscuro ? (cogida ? 0x80ffffff : 0x40ffffff) : (cogida ? 0x80000000 : 0x33000000))); c.g.fill(new java.awt.geom.RoundRectangle2D.Float(w - g - m, y() + m, g, alto() - 2 * m, g, g)); }
}
