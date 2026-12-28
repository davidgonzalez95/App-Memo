package android.view;

import android.content.Context; import android.graphics.*; import android.graphics.drawable.Drawable; import java.awt.geom.*; import java.util.*;
public class View {
    public static final int VISIBLE = 0, INVISIBLE = 4, GONE = 8, LAYER_TYPE_NONE = 0, LAYER_TYPE_SOFTWARE = 1, LAYER_TYPE_HARDWARE = 2, OVER_SCROLL_NEVER = 2, SYSTEM_UI_FLAG_LIGHT_STATUS_BAR = 0x2000;
    public interface OnClickListener { void onClick(View v); } public interface OnLongClickListener { boolean onLongClick(View v); } public interface OnTouchListener { boolean onTouch(View v, MotionEvent e); }
    public interface OnDragListener { boolean onDrag(View v, DragEvent e); } public interface OnScrollChangeListener { void onScrollChange(View v, int x, int y, int ox, int oy); } public interface OnFocusChangeListener { void onFocusChange(View v, boolean f); }
    public static class MeasureSpec { public static final int UNSPECIFIED = 0, EXACTLY = 1 << 30, AT_MOST = 2 << 30, M = 3 << 30; public static int makeMeasureSpec(int s, int m) { return s & ~M | m; } public static int getSize(int s) { return s & ~M; } public static int getMode(int s) { return s & M; } }
    public static class DragShadowBuilder { public final View v; public DragShadowBuilder(View v) { this.v = v; } }
    final Context ctx; ViewGroup padre; ViewGroup.LayoutParams lp; boolean raiz;
    int l, t, r, b, mw, mh, pl, pt, pr, pb, minW, minH, sx, sy, vis; boolean fuerza = true, coloca; int uw = -1, uh = -1; boolean medida;
    float alfa = 1, tx, ty, ex = 1, ey = 1, giro, giroY, elev; Drawable fondo, frente; ViewOutlineProvider silueta; boolean recorta; public boolean activa = true, pulsable, enfocable, pulsada, encima;
    OnClickListener cl; OnLongClickListener lcl; OnTouchListener tl; public OnDragListener dl; OnScrollChangeListener scl; OnFocusChangeListener fcl; Object tag; CharSequence desc; ViewTreeObserver vto; ViewPropertyAnimator anim;
    Runnable largo; boolean fueLargo;
    public View(Context c) { ctx = c; }
    public Context getContext() { return ctx; } public android.content.res.Resources getResources() { return ctx.getResources(); }
    public final int getLeft() { return l; } public final int getTop() { return t; } public final int getRight() { return r; } public final int getBottom() { return b; } public final int getWidth() { return r - l; } public final int getHeight() { return b - t; } public final int getMeasuredWidth() { return mw; } public final int getMeasuredHeight() { return mh; }
    public int getPaddingLeft() { return pl; } public int getPaddingTop() { return pt; } public int getPaddingRight() { return pr; } public int getPaddingBottom() { return pb; }
    public void setPadding(int a, int b, int c, int d) { if (pl == a && pt == b && pr == c && pb == d) return; pl = a; pt = b; pr = c; pb = d; requestLayout(); }
    public ViewParent getParent() { return padre; } public ViewGroup.LayoutParams getLayoutParams() { return lp; } public void setLayoutParams(ViewGroup.LayoutParams p) { lp = p; requestLayout(); }
    public void setVisibility(int v) { if (vis == v) return; vis = v; requestLayout(); } public int getVisibility() { return vis; }
    public void requestLayout() { fuerza = true; if (padre != null) { if (!padre.fuerza || padre.raiz) padre.requestLayout(); } escritorio.Ventana.repinta(); }
    public void invalidate() { escritorio.Ventana.repinta(); } public void postInvalidate() { invalidate(); }
    public void setMinimumHeight(int h) { minH = h; requestLayout(); } public void setMinimumWidth(int w) { minW = w; requestLayout(); }
    public void setAlpha(float a) { alfa = a; invalidate(); } public float getAlpha() { return alfa; } public void setTranslationX(float v) { tx = v; invalidate(); } public float getTranslationX() { return tx; } public void setTranslationY(float v) { ty = v; invalidate(); } public float getTranslationY() { return ty; }
    public void setScaleX(float v) { ex = v; invalidate(); } public float getScaleX() { return ex; } public void setScaleY(float v) { ey = v; invalidate(); } public float getScaleY() { return ey; } public void setRotation(float v) { giro = v; invalidate(); } public float getRotation() { return giro; } public void setRotationY(float v) { giroY = v; invalidate(); } public float getRotationY() { return giroY; }
    public void setElevation(float e) { elev = e; invalidate(); } public float getElevation() { return elev; } public void setCameraDistance(float d) { } public void setLayerType(int t, Paint p) { } public void setSystemUiVisibility(int v) { }
    public void setBackground(Drawable d) { fondo = d; invalidate(); } public Drawable getBackground() { return fondo; } public void setBackgroundColor(int c) { setBackground(new android.graphics.drawable.ColorDrawable(c)); } public void setForeground(Drawable d) { frente = d; invalidate(); }
    public void setOutlineProvider(ViewOutlineProvider p) { silueta = p; } public void setClipToOutline(boolean b) { recorta = b; invalidate(); }
    public void setEnabled(boolean b) { activa = b; invalidate(); } public boolean isEnabled() { return activa; } public void setClickable(boolean b) { pulsable = b; } public boolean isClickable() { return pulsable; } public void setFocusable(boolean b) { enfocable = b; } public void setContentDescription(CharSequence s) { desc = s; } public CharSequence getContentDescription() { return desc; }
    /** La animación cambia la opacidad mientras la vista está puesta; al quitarla, el reloj la suelta. */
    public void startAnimation(final android.view.animation.Animation an) { final long t0 = System.nanoTime(); final float era = alfa; escritorio.Reloj.pon(ns -> { float f = (ns - t0) > 200000000L && !isAttachedToWindow() ? -1 : an.alfa((ns - t0) / 1000000); setAlpha(f < 0 ? era : f); return f >= 0; }); }
    public View findViewWithTag(Object o) { if (o.equals(tag)) return this; if (this instanceof ViewGroup) for (int i = 0; i < ((ViewGroup) this).getChildCount(); i++) { View r = ((ViewGroup) this).getChildAt(i).findViewWithTag(o); if (r != null) return r; } return null; }
    public void setTag(Object o) { tag = o; } public Object getTag() { return tag; } public void setOverScrollMode(int m) { } public void setVerticalScrollBarEnabled(boolean b) { } public void setHorizontalScrollBarEnabled(boolean b) { }
    public void setOnClickListener(OnClickListener c) { cl = c; pulsable = true; } public void setOnLongClickListener(OnLongClickListener c) { lcl = c; } public void setOnTouchListener(OnTouchListener c) { tl = c; } public void setOnDragListener(OnDragListener c) { dl = c; } public void setOnScrollChangeListener(OnScrollChangeListener c) { scl = c; } public void setOnFocusChangeListener(OnFocusChangeListener c) { fcl = c; }
    public boolean performClick() { if (cl == null) return false; cl.onClick(this); return true; } public boolean performLongClick() { return lcl != null && lcl.onLongClick(this); } public boolean performHapticFeedback(int k) { return true; }
    public boolean tieneLargo() { return lcl != null; } public boolean interesa() { return activa && (pulsable && cl != null || tl != null); }
    public ViewPropertyAnimator animate() { if (anim == null) anim = new ViewPropertyAnimator(this); return anim; } public boolean tieneAviso() { return vto != null; } public ViewTreeObserver getViewTreeObserver() { if (vto == null) vto = new ViewTreeObserver(); return vto; }
    public boolean post(Runnable x) { return android.os.Handler.pon(x, 0); } public boolean postDelayed(Runnable x, long ms) { return android.os.Handler.pon(x, ms); } public boolean removeCallbacks(Runnable x) { android.os.Handler.quita(x); return true; }
    public View raiz() { View v = this; while (v.padre != null) v = v.padre; return v; } public void setRaiz() { raiz = true; } public boolean isAttachedToWindow() { return escritorio.Ventana.puesta(raiz()); } public android.os.IBinder getWindowToken() { return null; }
    public boolean requestFocus() { return escritorio.Ventana.enfoca(this); } public void clearFocus() { escritorio.Ventana.desenfoca(this); } public boolean hasFocus() { return escritorio.Ventana.foco() == this; } public void focoCambia(boolean f) { if (fcl != null) fcl.onFocusChange(this, f); }
    public int getScrollX() { return sx; } public int getScrollY() { return sy; } public void scrollTo(int x, int y) { if (x == sx && y == sy) return; int ox = sx, oy = sy; sx = x; sy = y; onScrollChanged(x, y, ox, oy); invalidate(); } protected void onScrollChanged(int l, int t, int ol, int ot) { if (scl != null) scl.onScrollChange(this, l, t, ol, ot); } public boolean canScrollVertically(int d) { return false; }
    public void getLocationOnScreen(int[] o) { float x = 0, y = 0; for (View v = this; v != null; v = v.padre) { x += v.l + v.tx; y += v.t + v.ty; if (v.padre != null) { x -= v.padre.sx; y -= v.padre.sy; } } o[0] = Math.round(x); o[1] = Math.round(y); }
    // --- medida y colocación
    public final void measure(int w, int h) { if (!fuerza && medida && w == uw && h == uh) return; if (w != uw || h != uh) fuerza = true; uw = w; uh = h; onMeasure(w, h); medida = true; fuerza = false; coloca = true; }
    protected final void setMeasuredDimension(int w, int h) { mw = w; mh = h; }
    public static int resolveSize(int s, int e) { int m = MeasureSpec.getMode(e), z = MeasureSpec.getSize(e); return m == MeasureSpec.EXACTLY ? z : m == MeasureSpec.AT_MOST ? Math.min(z, s) : s; }
    public static int getDefaultSize(int s, int e) { return MeasureSpec.getMode(e) == MeasureSpec.UNSPECIFIED ? s : MeasureSpec.getSize(e); }
    protected int getSuggestedMinimumWidth() { return minW; } protected int getSuggestedMinimumHeight() { return minH; }
    protected void onMeasure(int w, int h) { setMeasuredDimension(getDefaultSize(minW, w), getDefaultSize(minH, h)); }
    public void layout(int a, int b, int c, int d) { boolean ch = a != l || b != t || c != r || d != this.b; int ow = r - l, oh = this.b - t; l = a; t = b; r = c; this.b = d; if (ow != c - a || oh != d - b) onSizeChanged(c - a, d - b, ow, oh); if (ch || coloca) { onLayout(ch, a, b, c, d); coloca = false; } }
    protected void onLayout(boolean ch, int a, int b, int c, int d) { } protected void onSizeChanged(int w, int h, int ow, int oh) { } public int getBaseline() { return -1; }
    // --- dibujo
    protected void onDraw(Canvas c) { } protected void dispatchDraw(Canvas c) { }
    /** Radio de las esquinas con el que recortar, o −1. */
    protected float radio() { if (silueta != null) { Outline o = new Outline(); silueta.getOutline(this, o); return o.radio; } if (fondo == null) return -1; fondo.setBounds(0, 0, getWidth(), getHeight()); return fondo.radio(); }
    /** ¿Recorta ella misma con bordes suaves? (las imágenes) */
    protected boolean recortaSola() { return false; }
    public void pinta(Canvas c) {
        int w = getWidth(), h = getHeight(); float ra = recorta ? radio() : -1; java.awt.Shape clip = null;
        if (elev > 0) sombra(c, w, h, radio());
        if (fondo != null) { fondo.setBounds(0, 0, w, h); fondo.draw(c); }
        if (ra > 0 && !recortaSola()) { clip = c.g.getClip(); c.g.clip(new RoundRectangle2D.Float(0, 0, w, h, 2 * ra, 2 * ra)); }
        boolean s = sx != 0 || sy != 0; if (s) c.g.translate(-sx, -sy); onDraw(c); dispatchDraw(c); if (s) c.g.translate(sx, sy);
        if (frente instanceof escritorio.Resalte) { int e = !activa || !pulsable ? 0 : pulsada ? 2 : encima ? 1 : 0; ((escritorio.Resalte) frente).estado = e; }
        if (frente != null) { frente.setBounds(0, 0, w, h); frente.draw(c); }
        if (clip != null) c.g.setClip(clip);
    }
    void sombra(Canvas c, int w, int h, float ra) { if (ra < 0) ra = 0; int n = Math.max(2, Math.round(Math.min(elev * 1.2f, 16))); for (int i = n; i > 0; i--) { c.g.setColor(Canvas.col((int) (26f / n + 1) << 24)); c.g.fill(new RoundRectangle2D.Float(-i, -i + elev * .4f, w + 2 * i, h + 2 * i, 2 * (ra + i), 2 * (ra + i))); } }
    /** Transformación propia sobre lo colocado. */
    AffineTransform mat() { AffineTransform a = AffineTransform.getTranslateInstance(l + tx, t + ty); if (ex != 1 || ey != 1 || giro != 0 || giroY != 0) { double cx = getWidth() / 2., cy = getHeight() / 2.; a.translate(cx, cy); a.rotate(Math.toRadians(giro)); a.scale(ex * Math.cos(Math.toRadians(giroY)), ey); a.translate(-cx, -cy); } return a; }
    boolean capa() { return false; }
    void pintaEn(Canvas c, boolean recorta) {
        if (vis != VISIBLE || alfa <= 0.003f) return; Rectangle2D v = c.g.getClipBounds(); int w = getWidth(), h = getHeight(); AffineTransform m = mat(); float mar = elev * 2 + 40 * Math.abs(giro == 0 ? 0 : 1);
        if (this instanceof ViewGroup && !((ViewGroup) this).recortaHijos) mar += 200 * escritorio.Ventana.METRICAS.density;
        if (v != null && !m.createTransformedShape(new Rectangle2D.Float(-mar, -mar, w + 2 * mar, h + 2 * mar)).intersects(v)) return;
        AffineTransform t0 = c.g.getTransform(); java.awt.Composite k0 = c.g.getComposite(); c.g.transform(m);
        if (alfa < 1 && capa() && w > 0 && h > 0) {
            java.awt.image.BufferedImage i = new java.awt.image.BufferedImage(w, h, java.awt.image.BufferedImage.TYPE_INT_ARGB_PRE); java.awt.Graphics2D g = i.createGraphics(); g.setRenderingHints(c.g.getRenderingHints()); g.setClip(0, 0, w, h); pinta(new Canvas(g)); g.dispose();
            c.g.setComposite(java.awt.AlphaComposite.SrcOver.derive(alfa)); c.g.drawImage(i, 0, 0, null);
        } else { if (alfa < 1) { float a0 = k0 instanceof java.awt.AlphaComposite ? ((java.awt.AlphaComposite) k0).getAlpha() : 1; c.g.setComposite(java.awt.AlphaComposite.SrcOver.derive(alfa * a0)); } pinta(c); }
        c.g.setComposite(k0); c.g.setTransform(t0);
    }
    // --- ratón (como un dedo)
    public boolean dispatchTouchEvent(MotionEvent e) { if (activa && tl != null && tl.onTouch(this, e)) return true; return onTouchEvent(e); }
    public boolean onTouchEvent(MotionEvent e) {
        if (!pulsable && lcl == null) return false; if (!activa) return pulsable;
        switch (e.a) {
            case MotionEvent.ACTION_DOWN: pulsada = true; fueLargo = false; invalidate(); if (lcl != null) { largo = () -> { if (pulsada && performLongClick()) { fueLargo = true; pulsada = false; invalidate(); } }; postDelayed(largo, 450); } break;
            case MotionEvent.ACTION_MOVE: { int s = ViewConfiguration.V.getScaledTouchSlop(); if (e.x < -s || e.y < -s || e.x > getWidth() + s || e.y > getHeight() + s) { suelta(); } break; }
            case MotionEvent.ACTION_UP: { boolean c = pulsada && !fueLargo; suelta(); if (c) post(() -> performClick()); break; }
            case MotionEvent.ACTION_CANCEL: suelta(); break;
        }
        return true;
    }
    void suelta() { pulsada = false; if (largo != null) removeCallbacks(largo); largo = null; invalidate(); }
    public boolean startDrag(android.content.ClipData c, DragShadowBuilder s, Object o, int f) { return escritorio.Ventana.arrastra(s.v, o); }
    /** Rueda del ratón: devuelve true si se ha movido algo. */
    public boolean rueda(float dy, float dx) { return false; }
}
