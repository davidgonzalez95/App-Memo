package android.net;

import java.io.File;
public class Uri implements android.os.Parcelable {
    final String s; final File f; Uri(String s, File f) { this.s = s; this.f = f; }
    public static Uri fromFile(File f) { return new Uri(f.toURI().toString(), f); }
    public static Uri parse(String s) { return new Uri(s, null); }
    public File archivo() { if (f == null) throw new IllegalStateException(s); return f; }
    public String getLastPathSegment() { return f != null ? f.getName() : s.substring(s.lastIndexOf('/') + 1); }
    @Override public String toString() { return s; }
}
