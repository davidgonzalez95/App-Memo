package android.content;

import android.net.Uri; import android.os.Parcelable; import java.util.*;
public class Intent {
    public static final String ACTION_VIEW = "android.intent.action.VIEW", ACTION_SEND = "android.intent.action.SEND", ACTION_OPEN_DOCUMENT = "android.intent.action.OPEN_DOCUMENT",
            ACTION_CREATE_DOCUMENT = "android.intent.action.CREATE_DOCUMENT", CATEGORY_OPENABLE = "o", EXTRA_TITLE = "title", EXTRA_STREAM = "stream", EXTRA_TEXT = "text", EXTRA_MIME_TYPES = "mimes";
    public static final int FLAG_GRANT_WRITE_URI_PERMISSION = 2, FLAG_GRANT_READ_URI_PERMISSION = 1;
    public Class<?> clase; String accion, tipo; Uri datos; public final Map<String, Object> x = new HashMap<>();
    public Intent() { }
    public Intent(Context c, Class<?> k) { clase = k; }
    public Intent(String a) { accion = a; }
    public Intent(String a, Uri u) { accion = a; datos = u; }
    public Intent addCategory(String c) { return this; }
    public Intent addFlags(int f) { return this; }
    public void setClipData(ClipData c) { }
    public Intent setType(String t) { tipo = t; return this; }
    public Intent setData(Uri u) { datos = u; return this; }
    public String getAction() { return accion; }
    public String getType() { return tipo; }
    public Uri getData() { return datos; }
    Intent p(String k, Object v) { x.put(k, v); return this; }
    public Intent putExtra(String k, int v) { return p(k, v); }
    public Intent putExtra(String k, long v) { return p(k, v); }
    public Intent putExtra(String k, boolean v) { return p(k, v); }
    public Intent putExtra(String k, String v) { return p(k, v); }
    public Intent putExtra(String k, String[] v) { return p(k, v); }
    public Intent putExtra(String k, Parcelable v) { return p(k, v); }
    public Intent putStringArrayListExtra(String k, ArrayList<String> v) { return p(k, v); }
    public boolean getBooleanExtra(String k, boolean d) { Object o = x.get(k); return o instanceof Boolean ? (Boolean) o : d; }
    public int getIntExtra(String k, int d) { Object o = x.get(k); return o instanceof Integer ? (Integer) o : d; }
    public long getLongExtra(String k, long d) { Object o = x.get(k); return o instanceof Long ? (Long) o : d; }
    public String getStringExtra(String k) { Object o = x.get(k); return o instanceof String ? (String) o : null; }
    @SuppressWarnings("unchecked") public ArrayList<String> getStringArrayListExtra(String k) { return (ArrayList<String>) x.get(k); }
    @SuppressWarnings("unchecked") public <T extends Parcelable> T getParcelableExtra(String k) { return (T) x.get(k); }
}
