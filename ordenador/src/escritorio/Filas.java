package escritorio;

import java.util.*;
/** Cursor con las filas ya leídas. */
public class Filas implements android.database.Cursor {
    final String[] cols; final List<Object[]> l; int p = -1;
    public Filas(String[] c, List<Object[]> l) { cols = c; this.l = l; }
    @Override public boolean moveToFirst() { p = 0; return !l.isEmpty(); }
    @Override public boolean moveToNext() { return ++p < l.size(); }
    @Override public int getCount() { return l.size(); }
    Object o(int i) { return l.get(p)[i]; }
    @Override public long getLong(int i) {
        Object o = o(i);
        if (o == null || o instanceof byte[]) return 0;
        if (o instanceof Number) return ((Number) o).longValue();
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("^\\s*([+-]?\\d+)").matcher(o.toString());
        return m.find() ? Long.parseLong(m.group(1)) : 0;
    }
    @Override public int getInt(int i) { return (int) getLong(i); }
    @Override public double getDouble(int i) { Object o = o(i); try { return o == null || o instanceof byte[] ? 0 : o instanceof Number ? ((Number) o).doubleValue() : Double.parseDouble(o.toString().trim()); } catch (NumberFormatException e) { return 0; } }
    @Override public String getString(int i) { Object o = o(i); return o == null ? null : o instanceof byte[] ? new String((byte[]) o, java.nio.charset.StandardCharsets.UTF_8) : o.toString(); }
    @Override public byte[] getBlob(int i) { Object o = o(i); return o == null ? null : o instanceof byte[] ? (byte[]) o : o.toString().getBytes(java.nio.charset.StandardCharsets.UTF_8); }
    @Override public boolean isNull(int i) { return o(i) == null; }
    @Override public int getColumnIndex(String n) { return Arrays.asList(cols).indexOf(n); }
    @Override public void close() { }
}
