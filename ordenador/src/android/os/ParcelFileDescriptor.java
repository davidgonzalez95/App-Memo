package android.os;

import java.io.*;
public class ParcelFileDescriptor implements Closeable {
    public static final int MODE_READ_WRITE = 1, MODE_CREATE = 2, MODE_TRUNCATE = 4, MODE_READ_ONLY = 8;
    public final File f; ParcelFileDescriptor(File f) { this.f = f; }
    public static ParcelFileDescriptor open(File f, int m) throws FileNotFoundException { if (!f.exists()) throw new FileNotFoundException(f.getPath()); return new ParcelFileDescriptor(f); }
    @Override public void close() { }
}
