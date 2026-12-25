package android.database;

public interface Cursor extends java.io.Closeable {
    boolean moveToFirst(); boolean moveToNext(); int getCount(); int getInt(int i); long getLong(int i); double getDouble(int i); String getString(int i); byte[] getBlob(int i); boolean isNull(int i);
    int getColumnIndex(String n);
    @Override void close();
}
