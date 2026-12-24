package escritorio;

import android.view.*;
/** Una hoja o tarjeta flotante encima de la pantalla. */
public class Capa { public final View v; public int x, y, w = -2, h = -2, gravedad = Gravity.CENTER; public float velo; public boolean libre; public Runnable alCerrar; public Capa(View v) { this.v = v; v.setRaiz(); }
    void coloca(int W, int H) {
        float d = Ventana.METRICAS.density; int aw, ah, lx, ly;
        if (libre) { aw = View.MeasureSpec.makeMeasureSpec(w < 0 ? W : w, w < 0 ? View.MeasureSpec.AT_MOST : View.MeasureSpec.EXACTLY); ah = h < 0 ? View.MeasureSpec.makeMeasureSpec(H - y, View.MeasureSpec.AT_MOST) : View.MeasureSpec.makeMeasureSpec(h, View.MeasureSpec.EXACTLY); v.measure(aw, ah); lx = x + (W - Ventana.METRICAS.widthPixels) / 2; ly = y; }
        else { int m = Math.min(Ventana.anchoHoja(), W - Math.round(24 * d)); v.measure(View.MeasureSpec.makeMeasureSpec(m, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(Math.round(H - 48 * d), View.MeasureSpec.AT_MOST)); lx = (W - m) / 2; ly = (H - v.getMeasuredHeight()) / 2; }
        v.layout(lx, ly, lx + v.getMeasuredWidth(), ly + v.getMeasuredHeight());
    } }
