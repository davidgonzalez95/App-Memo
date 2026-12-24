package android.content;

import android.database.Cursor; import android.net.Uri; import android.os.ParcelFileDescriptor;
public abstract class ContentProvider {
    public Context getContext() { return Context.app(); }
    public abstract boolean onCreate();
    public ParcelFileDescriptor openFile(Uri u, String m) throws java.io.FileNotFoundException { throw new java.io.FileNotFoundException(); }
    public abstract String getType(Uri u);
    public abstract Cursor query(Uri u, String[] p, String s, String[] a, String o);
    public abstract Uri insert(Uri u, ContentValues v);
    public abstract int delete(Uri u, String s, String[] a);
    public abstract int update(Uri u, ContentValues v, String s, String[] a);
}
