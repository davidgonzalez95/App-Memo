package android.media;

import java.io.*;
/** Solo la orientación (etiqueta 0x0112) de un JPEG. */
public class ExifInterface {
    public static final String TAG_ORIENTATION = "Orientation"; int or = 0;
    public ExifInterface(String f) throws IOException {
        try (DataInputStream d = new DataInputStream(new BufferedInputStream(new FileInputStream(f)))) {
            if (d.readUnsignedShort() != 0xffd8) return;
            while (true) {
                int m = d.readUnsignedShort(); if (m >> 8 != 0xff || m == 0xffda) return;
                byte[] b = new byte[d.readUnsignedShort() - 2]; d.readFully(b);
                if (m != 0xffe1 || b.length < 14 || b[0] != 'E' || b[1] != 'x') continue;
                boolean le = b[6] == 'I'; int p = 6 + n(b, 10, 4, le), k = n(b, p, 2, le);
                for (int i = 0; i < k; i++) if (n(b, p + 2 + i * 12, 2, le) == 0x112) { or = n(b, p + 10 + i * 12, 2, le); return; }
                return;
            }
        } catch (EOFException | ArrayIndexOutOfBoundsException e) { /* sin EXIF */ }
    }
    static int n(byte[] b, int p, int k, boolean le) { int r = 0; for (int i = 0; i < k; i++) r = r << 8 | b[p + (le ? k - 1 - i : i)] & 255; return r; }
    public int getAttributeInt(String t, int d) { return or == 0 ? d : or; }
}
