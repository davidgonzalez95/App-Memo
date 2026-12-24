package android.text;

import java.util.*;
public class SpannableStringBuilder implements Editable, Appendable {
    static final class S { Object o; int a, b; S(Object o, int a, int b) { this.o = o; this.a = a; this.b = b; } }
    final StringBuilder t = new StringBuilder(); final List<S> sp = new ArrayList<>(); public int version;
    public SpannableStringBuilder() { } public SpannableStringBuilder(CharSequence s) { append(s); }
    @Override public int length() { return t.length(); } @Override public char charAt(int i) { return t.charAt(i); } @Override public String toString() { return t.toString(); }
    @Override public CharSequence subSequence(int a, int b) { SpannableStringBuilder r = new SpannableStringBuilder(); r.t.append(t, a, b); r.copia(this, a, b, 0); return r; }
    void copia(Spanned s, int a, int b, int en) { for (Object o : s.getSpans(a, b, Object.class)) { int x = Math.max(a, s.getSpanStart(o)), y = Math.min(b, s.getSpanEnd(o)); if (y > x) sp.add(new S(o, x - a + en, y - a + en)); } }
    @Override public SpannableStringBuilder append(CharSequence s) { if (s == null) s = "null"; int n = t.length(); t.append(s); if (s instanceof Spanned) copia((Spanned) s, 0, s.length(), n); version++; return this; }
    @Override public SpannableStringBuilder append(CharSequence s, int a, int b) { return append(s.subSequence(a, b)); }
    @Override public SpannableStringBuilder append(char c) { t.append(c); version++; return this; }
    @Override public void setSpan(Object o, int a, int b, int f) {
        if (a < 0 || b < a || b > t.length()) throw new IndexOutOfBoundsException("setSpan (" + a + " ... " + b + ") " + t.length());
        sp.removeIf(s -> s.o == o); sp.add(new S(o, a, b)); version++; escritorio.Ventana.repinta(); }
    @Override public void removeSpan(Object o) { sp.removeIf(s -> s.o == o); version++; escritorio.Ventana.repinta(); }
    @SuppressWarnings("unchecked") @Override public <T> T[] getSpans(int a, int b, Class<T> k) { List<T> l = new ArrayList<>(); for (S s : sp) if (k.isInstance(s.o) && s.a <= b && s.b >= a && (a == b || s.a < b && s.b > a || s.a == s.b)) l.add((T) s.o); return l.toArray((T[]) java.lang.reflect.Array.newInstance(k, 0)); }
    @Override public int getSpanStart(Object o) { for (S s : sp) if (s.o == o) return s.a; return -1; } @Override public int getSpanEnd(Object o) { for (S s : sp) if (s.o == o) return s.b; return -1; }
}
