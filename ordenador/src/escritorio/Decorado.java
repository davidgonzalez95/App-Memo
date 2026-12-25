package escritorio;

import android.content.Context; import android.view.*; import android.widget.FrameLayout;
/** La pantalla de la app: una columna cómoda de leer, centrada; a los lados, el color de la página. */
public class Decorado extends FrameLayout { final Window w; public Decorado(Context c, Window w) { super(c); this.w = w; }
    @Override protected void onMeasure(int a, int b) { int W = MeasureSpec.getSize(a), H = MeasureSpec.getSize(b), c = w.completo ? W : Math.min(W, Math.round(Ventana.COLUMNA * Ventana.METRICAS.density)); for (int i = 0; i < getChildCount(); i++) getChildAt(i).measure(MeasureSpec.makeMeasureSpec(c, MeasureSpec.EXACTLY), MeasureSpec.makeMeasureSpec(H, MeasureSpec.EXACTLY)); setMeasuredDimension(W, H); }
    @Override protected void onLayout(boolean ch, int a, int b, int c, int d) { for (int i = 0; i < getChildCount(); i++) { View v = getChildAt(i); int x = (c - a - v.getMeasuredWidth()) / 2; v.layout(x, 0, x + v.getMeasuredWidth(), d - b); } }
    @Override protected void onDraw(android.graphics.Canvas c) { c.g.setColor(android.graphics.Canvas.col(w.barra)); c.g.fillRect(0, 0, getWidth(), getHeight()); } }
