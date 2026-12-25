package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.view.View;

import java.util.Calendar;
import java.util.Map;

/** Graficas dibujadas a mano: barras (simples o apiladas), donut y calendario. */
public class Graficos {
    /** En el ordenador las gráficas van a todo el ancho y son más altas: números y márgenes crecen con ellas. */
    static float z(Context c) { return Plataforma.ancho(c) ? 1.4f : 1f; }
    static int dp(Context c, float v) { return UI.dp(c, v * z(c)); }

    public static class Barras extends View {
        float[][] datos = new float[0][];   // datos[i] = trozos apilados de la barra i
        int[] colores = {UI.G_MADURA};
        String[] etiquetas;                  // una por barra o null
        boolean acumulado;
        /** Como en Anki: cada serie va de un tono claro (izquierda) al color pleno (derecha). */
        public boolean degradado = true;
        public interface Oyente { void toca(int i); }
        public Oyente oyente;
        int sel = -1;
        final Paint marca = new Paint(Paint.ANTI_ALIAS_FLAG);
        final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), t = new Paint(Paint.ANTI_ALIAS_FLAG), g = new Paint(Paint.ANTI_ALIAS_FLAG);
        final Paint linea = new Paint(Paint.ANTI_ALIAS_FLAG), area = new Paint(Paint.ANTI_ALIAS_FLAG);

        public Barras(Context c) {
            super(c);
            // Ejes como los de Anki: línea con marcas, sin rejilla; el acumulado es un área gris.
            t.setColor(UI.azul ? 0xFFDDE5F2 : UI.oscuro ? 0xFFBDBDBD : 0xFF555555);
            t.setTextSize(dp(c, 10));
            g.setColor(UI.azul ? 0xFFC9D6EE : UI.oscuro ? 0xFF8A8A8A : 0xFF9E9E9E);
            g.setStrokeWidth(Math.max(1, dp(c, 0.8f)));
            linea.setColor(UI.azul ? 0x66FFFFFF : UI.oscuro ? 0x66FFFFFF : 0x55000000);
            linea.setStyle(Paint.Style.STROKE);
            linea.setStrokeWidth(dp(c, 0.8f));
            area.setColor(UI.azul ? 0x22FFFFFF : UI.oscuro ? 0x22FFFFFF : 0x16000000);
            marca.setColor(0x1A2E6B52);
        }

        @Override public boolean onTouchEvent(android.view.MotionEvent e) {
            if (oyente == null || datos.length == 0) return super.onTouchEvent(e);
            if (e.getAction() == android.view.MotionEvent.ACTION_DOWN) return true;
            if (e.getAction() == android.view.MotionEvent.ACTION_UP) {
                Context c = getContext();
                float izq = dp(c, 34), der = acumulado ? dp(c, 38) : dp(c, 8);
                float W = getWidth() - izq - der;
                int i = (int) ((e.getX() - izq) / (W / datos.length));
                if (i >= 0 && i < datos.length) { sel = i; invalidate(); oyente.toca(i); }
                return true;
            }
            return super.onTouchEvent(e);
        }

        public void pon(float[][] d, int[] cols, String[] et, boolean acum) {
            datos = d; colores = cols; etiquetas = et; acumulado = acum;
            requestLayout();
            invalidate();
        }

        @Override protected void onMeasure(int w, int h) {
            setMeasuredDimension(MeasureSpec.getSize(w), UI.dp(getContext(), z(getContext()) > 1 ? 360 : 170));
        }

        @Override protected void onDraw(Canvas cv) {
            Context c = getContext();
            float izq = dp(c, 34), der = acumulado ? dp(c, 38) : dp(c, 8), arr = dp(c, 8), abajo = dp(c, 20);
            float W = getWidth() - izq - der, H = getHeight() - arr - abajo;
            int n = datos.length;
            if (n == 0) {
                t.setTextAlign(Paint.Align.CENTER);
                cv.drawText("Sin datos", getWidth() / 2f, getHeight() / 2f, t);
                t.setTextAlign(Paint.Align.LEFT);
                return;
            }
            float max = 0, total = 0;
            float[] sumas = new float[n];
            for (int i = 0; i < n; i++) {
                for (float v : datos[i]) sumas[i] += v;
                max = Math.max(max, sumas[i]);
                total += sumas[i];
            }
            float tope = bonito(max);
            float marcaL = dp(c, 4);
            t.setTextAlign(Paint.Align.RIGHT);
            cv.drawLine(izq, arr, izq, arr + H, g);
            cv.drawLine(izq, arr + H, izq + W, arr + H, g);
            for (int k = 0; k <= 4; k++) {
                float y = arr + H - H * k / 4f;
                cv.drawLine(izq - marcaL, y, izq, y, g);
                cv.drawText(num(tope * k / 4f), izq - marcaL - dp(c, 3), y + dp(c, 3.5f), t);
            }
            float paso = W / n;
            RectF r = new RectF();
            if (sel >= 0 && sel < n) cv.drawRect(izq + sel * paso, arr, izq + (sel + 1) * paso, arr + H, marca);
            for (int i = 0; i < n; i++) {
                float x = izq + i * paso + paso * 0.06f, w = Math.max(1, paso * 0.88f);
                float acc = 0;
                for (int j = 0; j < datos[i].length; j++) {
                    float v = datos[i][j];
                    if (v <= 0) continue;
                    int base = colores[Math.min(j, colores.length - 1)];
                    if (datos[i].length == 1 && colores.length == n && n > 1) p.setColor(colores[i]);
                    else p.setColor(degradado ? mezcla(0xFFFFFFFF, base, 0.4f + 0.6f * (n == 1 ? 1 : i / (float) (n - 1))) : base);
                    r.set(x, arr + H - H * (acc + v) / tope, x + w, arr + H - H * acc / tope);
                    cv.drawRect(r, p);
                    acc += v;
                }
            }
            if (acumulado && total > 0) {
                Path pa = new Path(), pl = new Path();
                pa.moveTo(izq, arr + H);
                pl.moveTo(izq, arr + H);
                float acc = 0;
                for (int i = 0; i < n; i++) {
                    acc += sumas[i];
                    float x = izq + (i + 1) * paso, y = arr + H - H * acc / total;
                    pa.lineTo(x, y);
                    pl.lineTo(x, y);
                }
                pa.lineTo(izq + W, arr + H);
                pa.close();
                cv.drawPath(pa, area);
                cv.drawPath(pl, linea);
                t.setTextAlign(Paint.Align.LEFT);
                cv.drawLine(izq + W, arr, izq + W, arr + H, g);
                for (int k = 0; k <= 4; k++) {
                    float y = arr + H - H * k / 4f;
                    cv.drawLine(izq + W, y, izq + W + dp(c, 4), y, g);
                    cv.drawText(num(total * k / 4f), izq + W + dp(c, 7), y + dp(c, 3.5f), t);
                }
            }
            if (etiquetas != null) {
                t.setTextAlign(Paint.Align.CENTER);
                for (int i = 0; i < n && i < etiquetas.length; i++) {
                    if (etiquetas[i] == null) continue;
                    float xm = izq + i * paso + paso / 2;
                    cv.drawLine(xm, arr + H, xm, arr + H + dp(c, 4), g);
                    cv.drawText(etiquetas[i], xm, getHeight() - dp(c, 4), t);
                }
            }
            t.setTextAlign(Paint.Align.LEFT);
        }
    }

    static float bonito(float m) {
        if (m <= 0) return 1;
        double p = Math.pow(10, Math.floor(Math.log10(m)));
        double[] pasos = {1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10};
        for (double s : pasos) if (m / p <= s) return (float) (s * p);
        return (float) (10 * p);
    }

    static String num(float v) {
        if (v >= 10000) return Math.round(v / 1000) + "k";
        if (v >= 1000) return String.format(java.util.Locale.US, "%.1fk", v / 1000).replace('.', ',');
        return String.valueOf(Math.round(v));
    }

    /** Tarta rellena como la de Anki, con una linea fina del color del fondo entre trozos. */
    public static class Tarta extends View {
        float[] valores = new float[0];
        int[] colores = new int[0];
        final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), sep = new Paint(Paint.ANTI_ALIAS_FLAG);

        public Tarta(Context c) {
            super(c);
            p.setStyle(Paint.Style.FILL);
            sep.setStyle(Paint.Style.STROKE);
            sep.setStrokeWidth(dp(c, 2));
            sep.setColor(UI.BLANCO);
        }

        public void pon(float[] v, int[] cols) { valores = v; colores = cols; invalidate(); }

        @Override protected void onMeasure(int w, int h) {
            setMeasuredDimension(MeasureSpec.getSize(w), UI.dp(getContext(), z(getContext()) > 1 ? 380 : 230));
        }

        @Override protected void onDraw(Canvas cv) {
            float tot = 0;
            for (float v : valores) tot += v;
            float cx = getWidth() / 2f, cy = getHeight() / 2f, rad = Math.min(cx, cy) - dp(getContext(), 8);
            RectF r = new RectF(cx - rad, cy - rad, cx + rad, cy + rad);
            if (tot <= 0) { p.setColor(UI.PIEDRA); cv.drawCircle(cx, cy, rad, p); return; }
            float a = -90;
            int trozos = 0;
            for (float v : valores) if (v > 0) trozos++;
            for (int i = 0; i < valores.length; i++) {
                if (valores[i] <= 0) continue;
                float barrido = 360f * valores[i] / tot;
                p.setColor(colores[i]);
                cv.drawArc(r, a, Math.max(0.6f, barrido), true, p);
                a += barrido;
            }
            if (false && trozos > 1) {
                a = -90;
                for (int i = 0; i < valores.length; i++) {
                    if (valores[i] <= 0) continue;
                    double rad0 = Math.toRadians(a);
                    cv.drawLine(cx, cy, cx + (float) (rad * Math.cos(rad0)), cy + (float) (rad * Math.sin(rad0)), sep);
                    a += 360f * valores[i] / tot;
                }
            }
        }
    }

    public static class Donut extends View {
        float[] valores = new float[0];
        int[] colores = new int[0];
        String centro = "", sub = "";
        final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), t = new Paint(Paint.ANTI_ALIAS_FLAG), s = new Paint(Paint.ANTI_ALIAS_FLAG);

        public Donut(Context c) {
            super(c);
            p.setStyle(Paint.Style.STROKE);
            p.setStrokeWidth(dp(c, 26));
            t.setColor(UI.TINTA);
            t.setTextSize(dp(c, 22));
            t.setFakeBoldText(true);
            t.setTextAlign(Paint.Align.CENTER);
            s.setColor(UI.GRIS);
            s.setTextSize(dp(c, 11));
            s.setTextAlign(Paint.Align.CENTER);
        }

        public void pon(float[] v, int[] cols, String c1, String c2) {
            valores = v; colores = cols; centro = c1; sub = c2;
            invalidate();
        }

        @Override protected void onMeasure(int w, int h) {
            setMeasuredDimension(MeasureSpec.getSize(w), dp(getContext(), 190));
        }

        @Override protected void onDraw(Canvas cv) {
            float tot = 0;
            for (float v : valores) tot += v;
            float cx = getWidth() / 2f, cy = getHeight() / 2f, rad = Math.min(cx, cy) - dp(getContext(), 16);
            RectF r = new RectF(cx - rad, cy - rad, cx + rad, cy + rad);
            float a = -90;
            for (int i = 0; i < valores.length; i++) {
                if (valores[i] <= 0 || tot <= 0) continue;
                float barrido = 360f * valores[i] / tot;
                p.setColor(colores[i]);
                cv.drawArc(r, a, Math.max(0.8f, barrido - (valores.length > 1 ? 0.6f : 0)), false, p);
                a += barrido;
            }
            if (tot <= 0) { p.setColor(UI.PIEDRA); cv.drawArc(r, 0, 360, false, p); }
            cv.drawText(centro, cx, cy + dp(getContext(), 4), t);
            cv.drawText(sub, cx, cy + dp(getContext(), 20), s);
        }
    }

    /** Calendario de un ano: una casilla por dia, mas oscura cuantos mas repasos. */
    /** Escala de verdes del calendario: los mismos tonos que las barras de Pronóstico (#74C476 / #31A354). */
    static final int[] VERDES = {0xFFC7E9C0, 0xFFA1D99B, 0xFF74C476, 0xFF41AB5D, 0xFF31A354};
    public static int verdeCal(float f) {
        int i = (int) Math.ceil(Math.max(0.01f, Math.min(1f, f)) * VERDES.length) - 1;
        return VERDES[Math.max(0, Math.min(VERDES.length - 1, i))];
    }

    public static class Calendario extends View {
        int anio;
        Map<Integer, Integer> porDia;   // clave: yyyymmdd
        final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG), t = new Paint(Paint.ANTI_ALIAS_FLAG), hoy = new Paint(Paint.ANTI_ALIAS_FLAG);
        static final String[] DIAS = {"L", "M", "X", "J", "V", "S", "D"};

        public Calendario(Context c) {
            super(c);
            t.setColor(UI.TINTA);
            t.setTextSize(UI.dp(c, 9));
            t.setTextAlign(Paint.Align.CENTER);
            hoy.setStyle(Paint.Style.STROKE);
            hoy.setStrokeWidth(UI.dp(c, 1.4f));
        }

        public void pon(int a, Map<Integer, Integer> m) { anio = a; porDia = m; invalidate(); }
        public interface OyenteDia { void toca(int clave); }
        public OyenteDia oyente;
        int sel = -1;
        /** Temario: el valor es lo hecho del día en % (verde según cuánto) y -1 un día del temario sin empezar (gris). */
        public boolean temario;

        float izq() { return dp(getContext(), 12); }
        float paso() { return (getWidth() - izq()) / 53f; }

        @Override public boolean onTouchEvent(android.view.MotionEvent e) {
            if (oyente == null) return super.onTouchEvent(e);
            if (e.getAction() == android.view.MotionEvent.ACTION_DOWN) return true;
            if (e.getAction() == android.view.MotionEvent.ACTION_UP) {
                float paso = paso();
                int sem = (int) ((e.getX() - izq()) / paso), i = (int) (e.getY() / paso);
                if (sem < 0 || sem > 52 || i < 0 || i > 6) return true;
                Calendar uno = Calendar.getInstance();
                uno.clear();
                uno.set(anio, Calendar.JANUARY, 1);
                int dow = (uno.get(Calendar.DAY_OF_WEEK) + 5) % 7;
                Calendar d = Calendar.getInstance();
                d.clear();
                d.set(anio, Calendar.JANUARY, 1 + sem * 7 + i - dow);
                if (d.get(Calendar.YEAR) != anio) return true;
                sel = anio * 10000 + (d.get(Calendar.MONTH) + 1) * 100 + d.get(Calendar.DAY_OF_MONTH);
                invalidate();
                oyente.toca(sel);
                return true;
            }
            return super.onTouchEvent(e);
        }

        @Override protected void onMeasure(int w, int h) {
            int ancho = MeasureSpec.getSize(w);
            float paso = (ancho - izq()) / 53f;
            setMeasuredDimension(ancho, Math.round(paso * 7));
        }

        @Override protected void onDraw(Canvas cv) {
            float paso = paso(), lado = paso * 0.86f, x0 = izq();
            // Letra del tamaño de la casilla, para que no se monten unas sobre otras.
            t.setTextSize(Math.min(dp(getContext(), 9), paso * 0.95f));
            for (int i = 0; i < 7; i++) cv.drawText(DIAS[i], x0 / 2f, i * paso + lado * 0.88f, t);
            Calendar uno = Calendar.getInstance();
            uno.clear();
            uno.set(anio, Calendar.JANUARY, 1);
            int dow = (uno.get(Calendar.DAY_OF_WEEK) + 5) % 7;
            Calendar d = Calendar.getInstance();
            Calendar ahora = Calendar.getInstance();
            int clHoy = ahora.get(Calendar.YEAR) * 10000 + (ahora.get(Calendar.MONTH) + 1) * 100 + ahora.get(Calendar.DAY_OF_MONTH);
            java.util.List<Integer> vals = new java.util.ArrayList<>();
            if (porDia != null) vals.addAll(porDia.values());
            java.util.Collections.sort(vals);
            int vacio = UI.azul ? 0xFF4573BC : UI.oscuro ? 0xFF3A3A3D : 0xFFEBEDF0;
            RectF r = new RectF();
            for (int sem = 0; sem < 53; sem++) {
                for (int i = 0; i < 7; i++) {
                    d.clear();
                    d.set(anio, Calendar.JANUARY, 1 + sem * 7 + i - dow);
                    if (d.get(Calendar.YEAR) != anio) continue;
                    int clave = anio * 10000 + (d.get(Calendar.MONTH) + 1) * 100 + d.get(Calendar.DAY_OF_MONTH);
                    Integer v = porDia == null ? null : porDia.get(clave);
                    float x = x0 + sem * paso, y = i * paso;
                    r.set(x, y, x + lado, y + lado);
                    if (temario && v != null && v < 0) p.setColor(UI.oscuro ? 0xFF4A4A4E : 0xFFD9DCE0);
                    else if (temario && v != null && v > 0) p.setColor(verdeCal(v / 100f));
                    else if (v == null || v == 0) p.setColor(vacio);
                    else {
                        int pos = java.util.Collections.binarySearch(vals, v);
                        while (pos > 0 && vals.get(pos - 1) == (int) v) pos--;
                        float f = vals.size() > 1 ? pos / (float) (vals.size() - 1) : 1f;
                        p.setColor(verdeCal(f));
                    }
                    cv.drawRect(r, p);
                    if (clave == sel) { hoy.setColor(UI.TINTA); cv.drawRect(r, hoy); }
                    else if (clave == clHoy) { hoy.setColor(UI.GRIS); cv.drawRect(r, hoy); }
                }
            }
        }
    }

    static int mezcla(int a, int b, float f) {
        int ra = (a >> 16) & 255, ga = (a >> 8) & 255, ba = a & 255;
        int rb = (b >> 16) & 255, gb = (b >> 8) & 255, bb = b & 255;
        return 0xff000000 | (Math.round(ra + (rb - ra) * f) << 16) | (Math.round(ga + (gb - ga) * f) << 8) | Math.round(ba + (bb - ba) * f);
    }
}
