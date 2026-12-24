package android.text;

import java.util.*;
public class TextUtils { public enum TruncateAt { START, MIDDLE, END, MARQUEE }
    public static String htmlEncode(String s) { return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&#39;").replace("\"", "&quot;"); }
    public static String join(CharSequence d, Iterable<?> l) { StringBuilder b = new StringBuilder(); for (Object o : l) { if (b.length() > 0 || o != l.iterator().next() && b.length() > 0) b.append(d); b.append(o); } return b.toString(); }
    public static String join(CharSequence d, Object[] l) { StringBuilder b = new StringBuilder(); for (int i = 0; i < l.length; i++) { if (i > 0) b.append(d); b.append(l[i]); } return b.toString(); }
    public static boolean isEmpty(CharSequence s) { return s == null || s.length() == 0; } }
