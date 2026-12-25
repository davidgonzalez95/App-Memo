package android.content;

public class ClipData {
    CharSequence t;
    public static class Item { CharSequence t; public CharSequence coerceToText(Context c) { return t; } }
    public static ClipData newPlainText(CharSequence l, CharSequence t) { ClipData c = new ClipData(); c.t = t; return c; }
    public static ClipData newRawUri(CharSequence l, android.net.Uri u) { return newPlainText(l, u.toString()); }
    public int getItemCount() { return 1; }
    public Item getItemAt(int i) { Item x = new Item(); x.t = t; return x; }
}
