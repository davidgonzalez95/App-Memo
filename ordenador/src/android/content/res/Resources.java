package android.content.res;

import android.graphics.drawable.*;
import java.io.*;
import java.util.*;
/** Recursos de res/ dentro del .jar; recursos.txt (lo escribe construye.sh) tiene la lista. */
public class Resources {
    final List<String> rutas = new ArrayList<>(); final Map<String, Integer> ids = new HashMap<>();
    final Map<Integer, Object> cache = new HashMap<>();
    final Configuration conf = new Configuration();
    public final Theme tema = new Theme();
    public static final int RESALTE = 0x01080000;
    public Resources() {
        try (BufferedReader r = new BufferedReader(new InputStreamReader(Resources.class.getResourceAsStream("/recursos.txt"), "UTF-8"))) {
            for (String l; (l = r.readLine()) != null; ) {
                if (l.isEmpty()) continue;
                String[] p = l.split("/");
                rutas.add(l);
                ids.put(p[1].replaceAll("-.*", "") + "/" + p[2].replaceAll("\\..*", ""), rutas.size());
            }
        } catch (Exception e) { throw new RuntimeException(e); }
        conf.uiMode = escritorio.Sistema.oscuro() ? Configuration.UI_MODE_NIGHT_YES : 0x10;
    }
    public int getIdentifier(String n, String t, String p) { Integer i = ids.get(t + "/" + n); return i == null ? 0 : i; }
    public InputStream openRawResource(int id) {
        if (id < 1 || id > rutas.size()) throw new RuntimeException("recurso " + id);
        return Resources.class.getResourceAsStream("/" + rutas.get(id - 1));
    }
    public Configuration getConfiguration() { return conf; }
    public android.util.DisplayMetrics getDisplayMetrics() { return escritorio.Ventana.METRICAS; }
    public synchronized Drawable dibujo(int id) {
        if (id == RESALTE) return new escritorio.Resalte();
        if (id < 1 || id > rutas.size()) return null;
        Object o = cache.get(id);
        try {
            if (o == null) {
                String r = rutas.get(id - 1);
                if (r.endsWith(".xml")) o = escritorio.Vector.lee(openRawResource(id));
                else try (InputStream in = openRawResource(id)) { o = new android.graphics.Bitmap(android.graphics.Bitmap.argb(javax.imageio.ImageIO.read(in))); }
                cache.put(id, o);
            }
        } catch (Exception e) { throw new RuntimeException(e); }
        return o instanceof android.graphics.Bitmap ? new BitmapDrawable((android.graphics.Bitmap) o, escritorio.Ventana.METRICAS.density) : new escritorio.Vector.Dib((escritorio.Vector) o);
    }
    public class Theme { public boolean resolveAttribute(int a, android.util.TypedValue v, boolean r) { v.resourceId = RESALTE; return true; } }
}
