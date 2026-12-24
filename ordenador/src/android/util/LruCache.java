package android.util;

import java.util.*;
public class LruCache<K, V> {
    final LinkedHashMap<K, V> m = new LinkedHashMap<>(16, .75f, true); final int max; int n;
    public LruCache(int max) { this.max = max; }
    protected int sizeOf(K k, V v) { return 1; }
    public synchronized V get(K k) { return m.get(k); }
    public synchronized V put(K k, V v) {
        V a = m.put(k, v); n += sizeOf(k, v); if (a != null) n -= sizeOf(k, a);
        Iterator<Map.Entry<K, V>> i = m.entrySet().iterator();
        while (n > max && i.hasNext()) { Map.Entry<K, V> e = i.next(); n -= sizeOf(e.getKey(), e.getValue()); i.remove(); }
        return a;
    }
}
