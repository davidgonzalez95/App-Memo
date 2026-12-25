package android.database.sqlite;

import android.content.ContentValues; import android.database.Cursor;
import java.sql.*; import java.util.*; import java.util.concurrent.locks.ReentrantLock;
/** La API de SQLite de Android sobre sqlite-jdbc. Una sola conexión: mientras un hilo tiene una transacción, los demás esperan. */
public class SQLiteDatabase implements java.io.Closeable {
    public interface CursorFactory { }
    public static final int OPEN_READWRITE = 0, OPEN_READONLY = 1;
    final Connection c; final ReentrantLock k = new ReentrantLock(); int nivel; boolean bien, fallo;
    SQLiteDatabase(String url, boolean lee) {
        try {
            Properties p = new Properties(); if (lee) p.setProperty("open_mode", "1");
            c = DriverManager.getConnection("jdbc:sqlite:" + url, p);
            if (!lee) try (Statement s = c.createStatement()) { s.execute("PRAGMA busy_timeout=4000"); }
        } catch (SQLException e) { throw new SQLiteException(url, e); }
    }
    public static SQLiteDatabase openDatabase(String f, CursorFactory x, int m) {
        if (!new java.io.File(f).exists()) throw new SQLiteException("No existe " + f, null);
        SQLiteDatabase d = new SQLiteDatabase(f, m == OPEN_READONLY);
        try { d.rawQuery("SELECT count(*) FROM sqlite_master", null); } catch (RuntimeException e) { d.close(); throw e; }
        return d;
    }
    public static SQLiteDatabase create(CursorFactory f) { return new SQLiteDatabase(":memory:", false); }
    static void liga(PreparedStatement s, Object[] a) throws SQLException {
        if (a != null) for (int i = 0; i < a.length; i++) {
            Object o = a[i];
            if (o == null) s.setNull(i + 1, Types.NULL); else if (o instanceof Double || o instanceof Float) s.setDouble(i + 1, ((Number) o).doubleValue());
            else if (o instanceof Number) s.setLong(i + 1, ((Number) o).longValue()); else if (o instanceof byte[]) s.setBytes(i + 1, (byte[]) o); else s.setString(i + 1, o.toString());
        }
    }
    int hace(String q, Object[] a) {
        k.lock();
        try (PreparedStatement s = c.prepareStatement(q)) { liga(s, a); return s.execute() ? 0 : Math.max(0, s.getUpdateCount()); }
        catch (SQLException e) { throw new SQLiteException(q, e); } finally { k.unlock(); }
    }
    public void execSQL(String q) { hace(q, null); }
    public void execSQL(String q, Object[] a) { hace(q, a); }
    public Cursor rawQuery(String q, String[] a) {
        k.lock();
        try (PreparedStatement s = c.prepareStatement(q)) {
            liga(s, a);
            List<Object[]> l = new ArrayList<>(); String[] cols = {};
            if (s.execute()) try (ResultSet r = s.getResultSet()) {
                int n = r.getMetaData().getColumnCount(); cols = new String[n];
                for (int i = 0; i < n; i++) cols[i] = r.getMetaData().getColumnLabel(i + 1);
                while (r.next()) { Object[] o = new Object[n]; for (int i = 0; i < n; i++) o[i] = r.getObject(i + 1); l.add(o); }
            }
            return new escritorio.Filas(cols, l);
        } catch (SQLException e) { throw new SQLiteException(q, e); } finally { k.unlock(); }
    }
    public long insert(String t, String n, ContentValues v) {
        k.lock();
        try {
            StringBuilder q = new StringBuilder("INSERT INTO " + t + "("), i = new StringBuilder();
            for (String x : v.m.keySet()) { if (i.length() > 0) { q.append(','); i.append(','); } q.append(x); i.append('?'); }
            hace(q + ") VALUES (" + i + ")", v.m.values().toArray());
            Cursor r = rawQuery("SELECT last_insert_rowid()", null); r.moveToFirst(); return r.getLong(0);
        } catch (SQLiteException e) { android.util.Log.e("Memo", "insert " + t, e); return -1; } finally { k.unlock(); }
    }
    public int update(String t, ContentValues v, String w, String[] a) {
        StringBuilder q = new StringBuilder("UPDATE " + t + " SET "); List<Object> l = new ArrayList<>();
        for (Map.Entry<String, Object> e : v.m.entrySet()) { if (!l.isEmpty()) q.append(','); q.append(e.getKey()).append("=?"); l.add(e.getValue()); }
        if (w != null) q.append(" WHERE ").append(w);
        if (a != null) l.addAll(Arrays.asList(a));
        return hace(q.toString(), l.toArray());
    }
    public void beginTransaction() {
        k.lock();
        try { if (nivel == 0) { hace("BEGIN EXCLUSIVE", null); fallo = false; } nivel++; bien = false; } catch (RuntimeException e) { k.unlock(); throw e; }
    }
    public void setTransactionSuccessful() { bien = true; }
    public void endTransaction() {
        if (nivel == 0) throw new IllegalStateException("sin transacción");
        try { if (!bien) fallo = true; nivel--; bien = false; if (nivel == 0) hace(fallo ? "ROLLBACK" : "COMMIT", null); } finally { k.unlock(); }
    }
    public boolean isOpen() { try { return !c.isClosed(); } catch (SQLException e) { return false; } }
    @Override public void close() { k.lock(); try { c.close(); } catch (SQLException e) { throw new SQLiteException("close", e); } finally { k.unlock(); } }
}
