package android.widget;

import android.content.Context; import android.graphics.*; import android.graphics.drawable.Drawable; import android.text.*; import android.util.*; import android.view.*;
public class TextView extends View {
    public enum BufferType { NORMAL, SPANNABLE, EDITABLE } public interface OnEditorActionListener { boolean onEditorAction(TextView v, int a, KeyEvent e); }
    protected CharSequence tx = ""; protected final TextPaint p = new TextPaint(1); int gr = 51, maxL = -1, minL = -1; float lmas, lmult = 1, esp; boolean pad = true, una, mayus, elip; protected Layout la; int laAncho = -2, laVer; Drawable[] dib; int dibPad; float autoMin, autoMax, autoPaso; boolean sel; int s0, s1;
    public TextView(Context c) { super(c); p.setTextSize(14 * METR().scaledDensity); p.setColor(0xff000000); } static DisplayMetrics METR() { return escritorio.Ventana.METRICAS; }
    public void setText(CharSequence s) { ponTexto(s == null ? "" : s instanceof Spanned ? new SpannableString(s) : s.toString()); } public void setText(CharSequence s, BufferType t) { ponTexto(new SpannableString(s)); } void ponTexto(CharSequence s) { tx = s; s0 = s1 = 0; cambia(); } protected void cambia() { la = null; requestLayout(); }
    public CharSequence getText() { return tx; } public void setTextSize(float s) { setTextSize(TypedValue.COMPLEX_UNIT_SP, s); } public void setTextSize(int u, float s) { p.setTextSize(TypedValue.applyDimension(u, s, METR())); cambia(); } public float getTextSize() { return p.getTextSize(); }
    public void setTextColor(int c) { p.setColor(c); la = null; invalidate(); } public void setTypeface(Typeface t) { p.setTypeface(t); cambia(); } public void setTypeface(Typeface t, int e) { setTypeface(e > 0 ? Typeface.create(t, e) : t); } public Typeface getTypeface() { return p.cara; } public TextPaint getPaint() { return p; } public int getPaintFlags() { return p.flags; } public void setPaintFlags(int f) { p.flags = f; la = null; invalidate(); }
    public void setLineSpacing(float a, float m) { lmas = a; lmult = m; cambia(); } public void setLetterSpacing(float e) { esp = e; cambia(); } public void setGravity(int g) { if ((g & 7) == 0) g |= 3; if ((g & 112) == 0) g |= 48; gr = g; la = null; invalidate(); } public void setIncludeFontPadding(boolean b) { pad = b; cambia(); }
    public void setSingleLine(boolean b) { una = b; cambia(); } public void setMaxLines(int n) { maxL = n; cambia(); } public void setMinLines(int n) { minL = n; cambia(); } public void setLines(int n) { minL = maxL = n; cambia(); } public void setMinWidth(int w) { setMinimumWidth(w); } public void setEms(int n) { setMinimumWidth(Math.round(n * p.getTextSize())); } public void setEllipsize(TextUtils.TruncateAt t) { elip = t == TextUtils.TruncateAt.END; cambia(); } public void setAllCaps(boolean b) { mayus = b; cambia(); } public void setTextIsSelectable(boolean b) { sel = b; if (b) pulsable = true; } public boolean elegible() { return sel; }
    public void setCompoundDrawablesWithIntrinsicBounds(Drawable a, Drawable b, Drawable c, Drawable d) { dib = new Drawable[]{a, b, c, d}; cambia(); } public void setCompoundDrawablePadding(int p) { dibPad = p; cambia(); }
    public void setAutoSizeTextTypeUniformWithConfiguration(int mi, int ma, int pa, int u) { DisplayMetrics m = METR(); autoMin = TypedValue.applyDimension(u, mi, m); autoMax = TypedValue.applyDimension(u, ma, m); autoPaso = TypedValue.applyDimension(u, pa, m); cambia(); }
    int dl() { return dib == null || dib[0] == null ? 0 : dib[0].getIntrinsicWidth() + dibPad; } int dr() { return dib == null || dib[2] == null ? 0 : dib[2].getIntrinsicWidth() + dibPad; } public int getCompoundPaddingLeft() { return getPaddingLeft() + dl(); } public int getCompoundPaddingRight() { return getPaddingRight() + dr(); }
    protected CharSequence visible() { return mayus ? tx.toString().toUpperCase(java.util.Locale.getDefault()) : una && tx.toString().indexOf('\n') >= 0 ? tx.toString().replace('\n', ' ') : tx; }
    protected Layout hace(int w, boolean corta) { int al = (gr & 7) == 1 ? 1 : (gr & 7) == 5 ? 2 : 0; boolean u = una; return new Layout(visible(), new TextPaint(p), esp, u && !(elip && corta) ? (al == 0 ? -1 : w) : w, al, lmult, lmas, pad, u ? 1 : maxL, elip && corta); }
    int ver() { return tx instanceof SpannableStringBuilder ? ((SpannableStringBuilder) tx).version : 0; }
    public Layout reparte(int w) { if (la == null || laAncho != w || laVer != ver()) { la = hace(w, true); laAncho = w; laVer = ver(); } return la; }
    public Layout getLayout() { return la; }
    @Override protected void onMeasure(int we, int he) {
        int ph = getCompoundPaddingLeft() + getCompoundPaddingRight(), pv = getPaddingTop() + getPaddingBottom(), wm = MeasureSpec.getMode(we), W;
        if (wm == MeasureSpec.EXACTLY) W = MeasureSpec.getSize(we); else { W = (int) Math.ceil(hace(-1, false).anchoMax()) + ph; W = Math.max(W, getSuggestedMinimumWidth()); if (wm == MeasureSpec.AT_MOST) W = Math.min(W, MeasureSpec.getSize(we)); }
        int iw = Math.max(0, W - ph);
        if (autoMax > 0) { float t = autoMax; int ih = MeasureSpec.getMode(he) == MeasureSpec.UNSPECIFIED ? Integer.MAX_VALUE : MeasureSpec.getSize(he) - pv; while (true) { p.setTextSize(t); la = null; Layout l = hace(iw, false); float natural = 0; if (una || maxL == 1) natural = Fuente(iw); if (natural <= iw && l.getHeight() <= ih || t <= autoMin) break; t = Math.max(autoMin, t - autoPaso); } }
        Layout l = reparte(iw); int h = l.getHeight(); if (minL > l.getLineCount()) h += Math.round((minL - l.getLineCount()) * (p.getTextSize() * 1.171875f * lmult + lmas)); if (maxL > 0 && l.getLineCount() > maxL) h = l.altoDe(maxL);
        if (dib != null) for (int i = 0; i < 3; i += 2) if (dib[i] != null) h = Math.max(h, dib[i].getIntrinsicHeight());
        setMeasuredDimension(W, resolveSize(Math.max(h + pv, getSuggestedMinimumHeight()), he));
    }
    float Fuente(int w) { return p.measureText(visible().toString()); }
    int dy() { if (la == null) return 0; int l = getHeight() - getPaddingTop() - getPaddingBottom() - la.getHeight(); if (l <= 0) return 0; int g = gr & 112; return g == 16 ? l / 2 : g == 80 ? l : 0; }
    public int getTotalPaddingTop() { return getPaddingTop() + dy(); } @Override public int getBaseline() { return la == null ? -1 : getTotalPaddingTop() + la.getLineBaseline(0); }
    public int getOffsetForPosition(float x, float y) { reparte(getWidth() - getCompoundPaddingLeft() - getCompoundPaddingRight()); return la.letraEn(la.getLineForVertical(Math.round(y) - getTotalPaddingTop() + getScrollY()), x - getCompoundPaddingLeft() + getScrollX()); }
    int cursorEn(float x, float y) { reparte(getWidth() - getCompoundPaddingLeft() - getCompoundPaddingRight()); return la.getOffsetForHorizontal(la.getLineForVertical(Math.round(y) - getTotalPaddingTop() + getScrollY()), x - getCompoundPaddingLeft() + getScrollX()); }
    @Override protected void onDraw(Canvas c) {
        int w = getWidth() - getCompoundPaddingLeft() - getCompoundPaddingRight(); reparte(w); c.save(); if (la.getHeight() > getHeight() || la.anchoMax() > w + 1) c.g.clipRect(getScrollX(), getScrollY(), getWidth(), getHeight()); c.translate(getCompoundPaddingLeft(), getTotalPaddingTop()); la.draw(c, Math.min(s0, s1), Math.max(s0, s1), 0x553b82f6); c.restore();
        if (dib != null) for (int i = 0; i < 3; i += 2) if (dib[i] != null) { int a = dib[i].getIntrinsicWidth(), b = dib[i].getIntrinsicHeight(), x = i == 0 ? getPaddingLeft() : getWidth() - getPaddingRight() - a, y = getPaddingTop() + (getHeight() - getPaddingTop() - getPaddingBottom() - b) / 2; dib[i].setBounds(x, y, x + a, y + b); dib[i].draw(c); }
    }
    @Override public boolean onTouchEvent(MotionEvent e) { if (!sel) return super.onTouchEvent(e); int o = cursorEn(e.x, e.y); if (e.a == MotionEvent.ACTION_DOWN) { requestFocus(); s0 = s1 = o; } else if (e.a == MotionEvent.ACTION_MOVE) s1 = o; invalidate(); return true; }
    public String elegido() { int a = Math.min(s0, s1), b = Math.max(s0, s1); return b > a ? tx.subSequence(a, b).toString() : ""; }
    @Override public void focoCambia(boolean f) { super.focoCambia(f); if (!f && sel) s0 = s1; invalidate(); }
}
