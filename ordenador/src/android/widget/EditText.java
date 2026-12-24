package android.widget;

import android.content.Context; import android.graphics.*; import android.text.*; import android.view.*; import java.awt.event.KeyEvent; import java.util.*;
/** Campo de texto: cursor, selección, copiar y pegar, deshacer y rueda si tiene varias líneas. */
public class EditText extends TextView {
    CharSequence pista = ""; int colPista = 0xff888888, tipo = 1; boolean todoAlEnfocar; OnEditorActionListener oea; int accion; final List<TextWatcher> tw = new ArrayList<>(); final Deque<Object[]> atras = new ArrayDeque<>(), alante = new ArrayDeque<>(); float xCol = -1; long parpadeo; Layout laPista;
    public EditText(Context c) { super(c); tx = new SpannableStringBuilder(); pulsable = enfocable = true; setTextSize(18); }
    @Override public Editable getText() { return (Editable) tx; } @Override void ponTexto(CharSequence s) { pon(s.toString(), 0); s0 = s1 = 0; atras.clear(); }
    void pon(String s, int c) { String a = tx.toString(); for (TextWatcher w : new ArrayList<>(tw)) w.beforeTextChanged(tx, 0, a.length(), s.length()); tx = new SpannableStringBuilder(s); s0 = s1 = Math.max(0, Math.min(c, s.length())); cambia(); for (TextWatcher w : new ArrayList<>(tw)) { w.onTextChanged(tx, 0, a.length(), s.length()); w.afterTextChanged((Editable) tx); } parpadeo = System.currentTimeMillis(); alaVista(); }
    public void setSelection(int i) { s0 = s1 = Math.min(i, tx.length()); } public void setHint(CharSequence s) { pista = s; cambia(); } public void setHintTextColor(int c) { colPista = c; } public void setInputType(int t) { tipo = t; una = (t & InputType.TYPE_TEXT_FLAG_MULTI_LINE) == 0; cambia(); } public void setImeOptions(int o) { accion = o; } public void setSelectAllOnFocus(boolean b) { todoAlEnfocar = b; } public void setOnEditorActionListener(OnEditorActionListener l) { oea = l; } public void addTextChangedListener(TextWatcher w) { tw.add(w); }
    @Override protected CharSequence visible() { return tx.length() == 0 ? "" : tx; } boolean multi() { return !una; }
    @Override protected Layout hace(int w, boolean corta) { if (tx.length() == 0 && w == -1) { TextPaint q = new TextPaint(p); return new Layout(pista == null ? "" : pista, q, esp, -1, 0, lmult, lmas, pad, 1, false); } return super.hace(w, false); }
    @Override public void focoCambia(boolean f) { if (f) { parpadeo = System.currentTimeMillis(); if (todoAlEnfocar) { s0 = 0; s1 = tx.length(); } escritorio.Reloj.pon(t -> hasFocus()); } else s0 = s1; super.focoCambia(f); }
    @Override protected void onDraw(Canvas c) {
        if (tx.length() == 0 && pista != null && pista.length() > 0) { TextPaint q = new TextPaint(p); q.setColor(colPista); int w = getWidth() - getPaddingLeft() - getPaddingRight(), al = (gr & 7) == 1 ? 1 : (gr & 7) == 5 ? 2 : 0; Layout l = new Layout(pista, q, esp, w, al, lmult, lmas, pad, una ? 1 : -1, una); reparte(w); c.save(); c.translate(getPaddingLeft(), una ? getTotalPaddingTop() : getPaddingTop()); l.draw(c, 0, 0, 0); c.restore(); }
        java.awt.Shape k = c.g.getClip(); c.g.clipRect(getScrollX() + getPaddingLeft() - 2, getScrollY(), getWidth() - getPaddingLeft() - getPaddingRight() + 4, getHeight()); super.onDraw(c);
        if (hasFocus() && (System.currentTimeMillis() - parpadeo) % 1060 < 530) { int n = la.getLineForOffset(s1); float x = la.getPrimaryHorizontal(s1); if (tx.length() == 0 && (gr & 7) == 1) x = (getWidth() - getPaddingLeft() - getPaddingRight()) / 2f; float g = Math.max(1, escritorio.Ventana.METRICAS.density * 1.4f); c.g.setColor(Canvas.col(p.getColor())); int y = getTotalPaddingTop() + la.getLineTop(n); c.g.fill(new java.awt.geom.Rectangle2D.Float(getPaddingLeft() + x, y + 1, g, p.getTextSize() * 1.2f)); }
        c.g.setClip(k);
    }
    void alaVista() { int w = getWidth() - getPaddingLeft() - getPaddingRight(), h = getHeight() - getPaddingTop() - getPaddingBottom(); if (w <= 0) return; reparte(w); int n = la.getLineForOffset(s1); if (una) { float x = la.getPrimaryHorizontal(s1); int s = getScrollX(); if (x - s > w - 2) s = (int) (x - w + 2); if (x < s) s = (int) x; scrollTo(Math.max(0, Math.min(s, (int) Math.max(0, la.anchoMax() - w + 2))), 0); } else { int s = getScrollY(); if (la.getLineBottom(n) - s > h) s = la.getLineBottom(n) - h; if (la.getLineTop(n) < s) s = la.getLineTop(n); scrollTo(0, Math.max(0, s)); } }
    @Override public boolean rueda(float dy, float dx) { if (una || la == null) return false; int m = la.getHeight() - getHeight() + getPaddingTop() + getPaddingBottom(), a = getScrollY(); if (m <= 0) return false; scrollTo(0, Math.max(0, Math.min(m, Math.round(a + dy)))); return a != getScrollY(); }
    long ultimo; int veces;
    @Override public boolean onTouchEvent(MotionEvent e) {
        if (!isEnabled()) return false; int o = cursorEn(e.x, e.y);
        if (e.a == MotionEvent.ACTION_DOWN) { boolean ya = hasFocus(); long n = System.currentTimeMillis(); veces = n - ultimo < 400 ? veces + 1 : 1; ultimo = n; requestFocus(); if (veces == 1 && (ya || !todoAlEnfocar)) s0 = s1 = o; else if (veces == 2) { s0 = palabra(o, -1); s1 = palabra(o, 1); } else if (veces >= 3) { s0 = 0; s1 = tx.length(); } parpadeo = n; }
        else if (e.a == MotionEvent.ACTION_MOVE && veces == 1 && System.currentTimeMillis() - ultimo > 80) { s1 = o; alaVista(); }
        else if (e.a == MotionEvent.ACTION_UP && cl != null) performClick(); invalidate(); return true;
    }
    OnClickListener cl; @Override public void setOnClickListener(OnClickListener c) { cl = c; super.setOnClickListener(c); }
    int palabra(int o, int d) { String s = tx.toString(); int i = o; if (d < 0) { while (i > 0 && Character.isLetterOrDigit(s.charAt(i - 1))) i--; } else while (i < s.length() && Character.isLetterOrDigit(s.charAt(i))) i++; return i; }
    int salto(int o, int d) { String s = tx.toString(); int i = o; if (d < 0) { while (i > 0 && !Character.isLetterOrDigit(s.charAt(i - 1))) i--; return palabra(i, -1); } while (i < s.length() && !Character.isLetterOrDigit(s.charAt(i))) i++; return palabra(i, 1); }
    void mete(String x) { if (!isEnabled()) return; if ((tipo & 15) == InputType.TYPE_CLASS_NUMBER) x = x.replaceAll("[^0-9]", ""); if (una) x = x.replaceAll("[\\r\\n]+", " "); else x = x.replace("\r", ""); int a = Math.min(s0, s1), b = Math.max(s0, s1); if (x.isEmpty() && a == b) return; atras.push(new Object[]{tx.toString(), s1}); if (atras.size() > 200) atras.pollLast(); alante.clear(); String s = tx.toString(); pon(s.substring(0, a) + x + s.substring(b), a + x.length()); }
    public void escribe(char c) { mete(String.valueOf(c)); }
    void va(int o, boolean may) { s1 = Math.max(0, Math.min(o, tx.length())); if (!may) s0 = s1; parpadeo = System.currentTimeMillis(); alaVista(); invalidate(); }
    /** Devuelve true si la tecla es del campo. */
    public boolean tecla(KeyEvent e) {
        boolean ct = e.isControlDown() && !e.isAltDown(), m = e.isShiftDown(); int n = tx.length(), a = Math.min(s0, s1), b = Math.max(s0, s1), k = e.getKeyCode(); if (k != KeyEvent.VK_UP && k != KeyEvent.VK_DOWN) xCol = -1;
        switch (k) {
            case KeyEvent.VK_LEFT: va(!m && a != b ? a : ct ? salto(s1, -1) : s1 - 1, m); return true; case KeyEvent.VK_RIGHT: va(!m && a != b ? b : ct ? salto(s1, 1) : s1 + 1, m); return true;
            case KeyEvent.VK_HOME: va(una || ct ? 0 : la.getLineStart(la.getLineForOffset(s1)), m); return true; case KeyEvent.VK_END: va(una || ct ? n : la.getLineEnd(la.getLineForOffset(s1)), m); return true;
            case KeyEvent.VK_UP: case KeyEvent.VK_DOWN: { if (una) return false; int l = la.getLineForOffset(s1); if (xCol < 0) xCol = la.getPrimaryHorizontal(s1); int q = l + (k == KeyEvent.VK_UP ? -1 : 1); float x = xCol; va(q < 0 ? 0 : q >= la.getLineCount() ? n : la.getOffsetForHorizontal(q, x), m); xCol = x; return true; }
            case KeyEvent.VK_BACK_SPACE: if (a == b) { if (a == 0) return true; s0 = ct ? salto(a, -1) : a - 1; s1 = a; } mete(""); return true; case KeyEvent.VK_DELETE: if (a == b) { if (a == n) return true; s0 = a; s1 = ct ? salto(a, 1) : a + 1; } mete(""); return true;
            case KeyEvent.VK_ENTER: if (oea != null && (una || ct)) { oea.onEditorAction(this, accion, new android.view.KeyEvent()); return true; } if (!una) { mete("\n"); return true; } return false;
        }
        if (ct) switch (k) {
            case KeyEvent.VK_A: s0 = 0; s1 = n; invalidate(); return true; case KeyEvent.VK_C: if (b > a) escritorio.Sistema.copia(elegido()); return true; case KeyEvent.VK_X: if (b > a) { escritorio.Sistema.copia(elegido()); mete(""); } return true; case KeyEvent.VK_V: { String s = escritorio.Sistema.textoCopiado(); if (s != null) mete(s); return true; }
            case KeyEvent.VK_Z: case KeyEvent.VK_Y: { Deque<Object[]> d = k == KeyEvent.VK_Z ? atras : alante, o = d == atras ? alante : atras; if (!d.isEmpty()) { o.push(new Object[]{tx.toString(), s1}); Object[] x = d.pop(); pon((String) x[0], (Integer) x[1]); } return true; }
        }
        return false;
    }
}
