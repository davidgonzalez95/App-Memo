package android.os;

import java.util.*;
public class Bundle { final Map<String, Object> m = new HashMap<>(); public int getInt(String k, int d) { Object o = m.get(k); return o == null ? d : (Integer) o; } public void putInt(String k, int v) { m.put(k, v); } public String getString(String k) { return (String) m.get(k); } public void putString(String k, String v) { m.put(k, v); } }
