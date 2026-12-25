package android.content;

import java.util.Map;
public interface SharedPreferences {
    int getInt(String k, int d); long getLong(String k, long d); boolean getBoolean(String k, boolean d); String getString(String k, String d);
    boolean contains(String k); Map<String, ?> getAll(); Editor edit();
    interface Editor {
        Editor putInt(String k, int v); Editor putLong(String k, long v); Editor putBoolean(String k, boolean v); Editor putString(String k, String v);
        Editor remove(String k); void apply(); boolean commit();
    }
}
