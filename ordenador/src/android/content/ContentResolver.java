package android.content;

import android.database.Cursor; import android.net.Uri; import android.os.ParcelFileDescriptor; import java.io.*;
public class ContentResolver {
    public String getType(Uri u) {
        String n = u.archivo().getName().toLowerCase(java.util.Locale.ROOT);
        if (n.endsWith(".pdf")) return "application/pdf";
        if (n.matches(".*\\.(jpe?g|png|gif|bmp)")) return "image/*";
        return "application/octet-stream";
    }
    public InputStream openInputStream(Uri u) throws FileNotFoundException { return new BufferedInputStream(new FileInputStream(u.archivo())); }
    public OutputStream openOutputStream(Uri u) throws FileNotFoundException { return new BufferedOutputStream(new FileOutputStream(u.archivo())); }
    public OutputStream openOutputStream(Uri u, String m) throws FileNotFoundException { return openOutputStream(u); }
    public ParcelFileDescriptor openFileDescriptor(Uri u, String m) throws FileNotFoundException { return ParcelFileDescriptor.open(u.archivo(), 0); }
    public Cursor query(Uri u, String[] p, String s, String[] a, String o) { return new escritorio.Filas(p, java.util.Collections.singletonList(new Object[]{u.archivo().getName()})); }
}
