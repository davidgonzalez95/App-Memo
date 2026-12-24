package escritorio;

import android.content.Context;
import android.view.View;

/** Raya entre dos paneles que se puede arrastrar: fina, y de color al pasar el ratón (el puntero cambia a ↔). */
public final class Tirador extends View {
    private final int color, vivo;
    private final android.graphics.Paint p = new android.graphics.Paint();
    public Tirador(Context c, int color, int vivo) { super(c); this.color = color; this.vivo = vivo; }
    @Override protected void onDraw(android.graphics.Canvas c) {
        int a = Math.max(1, Math.round(Ventana.METRICAS.density * (encima ? 3 : 1)));
        p.setColor(encima ? vivo : color);
        c.drawRect((getWidth() - a) / 2f, 0, (getWidth() + a) / 2f, getHeight(), p);
    }
}
