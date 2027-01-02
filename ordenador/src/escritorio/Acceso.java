package escritorio;

import java.io.*; import java.lang.invoke.MethodHandle; import java.nio.ByteBuffer; import java.nio.charset.StandardCharsets; import java.nio.file.Files;
/**
 * Para que Windows trate la versión en .jar como un programa llamado Memo y no como Java: un nombre propio para la ventana y un acceso
 * directo con ese mismo nombre en el menú Inicio. Con las dos cosas, el icono de la barra de tareas se puede anclar y vuelve a abrir Memo.
 * El acceso directo se escribe a mano (formato MS-SHLLINK): así no hace falta lanzar PowerShell ni otros programas.
 */
final class Acceso {
    static final String NOMBRE = "Memo.Tarjetas";
    /** Antes de crear la ventana. Solo si se ha abierto con el Java del equipo (javaw + app/opciones.txt); Memo.exe ya es Memo. */
    static void prepara() {
        if (!Sistema.WINDOWS) return;
        try {
            File dir = Ventana.PROGRAMA.getCanonicalFile(), jw = new File(System.getProperty("java.home"), "bin\\javaw.exe");
            if (!new File(dir, "app/opciones.txt").isFile() || !jw.isFile()) return;
            nombre(NOMBRE);
            String datos = System.getenv("APPDATA"); if (datos == null) return;
            // El acceso abre Memo.jar y no javaw: con javaw, Windows creía que todos los .jar que se abren son de Memo y los ponía en su lista del clic derecho.
            File jar = new File(dir, "Memo.jar"); boolean hay = jar.isFile();
            byte[] b = enlace(hay ? jar.getPath() : jw.getCanonicalPath(), hay ? "" : "@app/opciones.txt", dir.getPath(), new File(dir, "Memo.ico").getPath());
            File menu = new File(datos, "Microsoft\\Windows\\Start Menu\\Programs"); if (menu.isDirectory()) escribe(new File(menu, "Memo.lnk"), b);
            // Si ya estaba anclado, la barra tiene su propia copia del acceso directo.
            File[] barra = new File(datos, "Microsoft\\Internet Explorer\\Quick Launch\\User Pinned\\TaskBar").listFiles((d, n) -> n.endsWith(".lnk"));
            if (barra != null) for (File f : barra) if (new String(Files.readAllBytes(f.toPath()), StandardCharsets.ISO_8859_1).contains(new String(NOMBRE.getBytes(StandardCharsets.UTF_16LE), StandardCharsets.ISO_8859_1))) escribe(f, b);
            Thread t = new Thread(() -> { try { vacia(); } catch (Throwable e) { android.util.Log.e("Memo", "lista de la barra", e); } }, "barra"); t.setDaemon(true); t.start();
        } catch (Throwable e) { android.util.Log.e("Memo", "acceso", e); }
    }
    private static void escribe(File f, byte[] b) throws IOException { if (!(f.isFile() && java.util.Arrays.equals(Files.readAllBytes(f.toPath()), b))) Files.write(f.toPath(), b); }
    /** ¿Hay una versión nueva esperando (app/nueva.jar)? La pone Memo.jar, que vuelve a abrir Memo: con el programa en marcha no se puede. */
    static boolean cambia() {
        File m = new File(Ventana.PROGRAMA, "Memo.jar"); if (System.getenv("MEMO_ABRE") != null || !m.isFile() || !new File(Ventana.PROGRAMA, "app/nueva.jar").isFile()) return false;
        try { new ProcessBuilder(new File(System.getProperty("java.home"), "bin/java" + (Sistema.WINDOWS ? "w.exe" : "")).getPath(), "-jar", m.getCanonicalPath()).start(); return true; } catch (IOException e) { android.util.Log.e("Memo", "versión nueva", e); return false; }
    }
    private static void nombre(String s) throws Throwable { bien("AppUserModelID", dll("shell32", "SetCurrentProcessExplicitAppUserModelID", texto(s))); }
    /** Borra lo que Windows haya apuntado en la lista del clic derecho de Memo (IApplicationDestinations). */
    private static void vacia() throws Throwable {
        int co = dll("ole32", "CoInitializeEx", 0, 2);
        try { long d = objeto("86C14003-4D6B-4EF3-A7B4-0506663B2E68", "12337D35-94C6-48A0-BCE7-6A9C69D4D600"); try { bien("SetAppID", metodo(d, 3, texto(NOMBRE))); metodo(d, 5); } finally { metodo(d, 2); } } // da error si no había nada apuntado
        finally { if (co >= 0) dll("ole32", "CoUninitialize"); }
    }
    // --- llamar a Windows con la API de Java, por reflexión porque en Java 21 aún era provisional. Todo son números de 64 bits: las direcciones también.
    private static final String FF = "java.lang.foreign.";
    private static Class<?> c(String n) throws Exception { return Class.forName(FF + n); }
    private static Object arena() throws Exception { return c("Arena").getMethod("global").invoke(null); }
    private static void bien(String q, int r) throws IOException { if (r < 0) throw new IOException(q + " " + Integer.toHexString(r)); }
    private static long reserva(byte[] b) throws Exception { Object t = c("Arena").getMethod("allocate", long.class, long.class).invoke(arena(), (long) b.length, 8L); ((ByteBuffer) c("MemorySegment").getMethod("asByteBuffer").invoke(t)).put(b); return (Long) c("MemorySegment").getMethod("address").invoke(t); }
    private static long texto(String s) throws Exception { return reserva((s + "\0").getBytes(StandardCharsets.UTF_16LE)); }
    private static long guid(String g) throws Exception { return reserva(new Sale().guid(g).toByteArray()); }
    private static Object en(long dir) throws Exception { return c("MemorySegment").getMethod("ofAddress", long.class).invoke(null, dir); }
    private static long lee(long dir) throws Exception { return ((ByteBuffer) c("MemorySegment").getMethod("asByteBuffer").invoke(c("MemorySegment").getMethod("reinterpret", long.class).invoke(en(dir), 8L))).order(java.nio.ByteOrder.LITTLE_ENDIAN).getLong(); }
    private static long objeto(String clase, String tipo) throws Throwable { long r = reserva(new byte[8]); bien("CoCreateInstance", dll("ole32", "CoCreateInstance", guid(clase), 0, 1, guid(tipo), r)); return lee(r); }
    private static int metodo(long o, int n, long... a) throws Throwable { long[] t = new long[a.length + 1]; t[0] = o; System.arraycopy(a, 0, t, 1, a.length); return llama(en(lee(lee(o) + 8L * n)), t); }
    private static int dll(String d, String f, long... a) throws Throwable { Object l = c("SymbolLookup").getMethod("libraryLookup", String.class, c("Arena")).invoke(null, d, arena()); return llama(((java.util.Optional<?>) c("SymbolLookup").getMethod("find", String.class).invoke(l, f)).get(), a); }
    private static int llama(Object f, long... a) throws Throwable {
        Class<?> dis = c("MemoryLayout"), fd = c("FunctionDescriptor"), linker = c("Linker"), vl = c("ValueLayout"); Object de = java.lang.reflect.Array.newInstance(dis, a.length), op = java.lang.reflect.Array.newInstance(c("Linker$Option"), 0); Object[] v = new Object[a.length];
        for (int i = 0; i < a.length; i++) { java.lang.reflect.Array.set(de, i, vl.getField("JAVA_LONG").get(null)); v[i] = a[i]; }
        Object d = fd.getMethod("of", dis, de.getClass()).invoke(null, vl.getField("JAVA_INT").get(null), de);
        return (Integer) ((MethodHandle) linker.getMethod("downcallHandle", c("MemorySegment"), fd, op.getClass()).invoke(linker.getMethod("nativeLinker").invoke(null), f, d, op)).invokeWithArguments(v);
    }
    // --- el archivo .lnk
    private static final class Sale extends ByteArrayOutputStream {
        Sale n2(int v) { write(v); write(v >> 8); return this; } Sale n4(long v) { return n2((int) v).n2((int) (v >> 16)); } Sale b(byte... x) { write(x, 0, x.length); return this; } Sale ceros(int n) { return b(new byte[n]); }
        Sale ansi(String s) { return b(s.getBytes(java.nio.charset.Charset.forName("windows-1252"))).b((byte) 0); } Sale uni(String s) { return b(s.getBytes(StandardCharsets.UTF_16LE)).n2(0); } Sale texto(String s) { n2(s.length()); return b(s.getBytes(StandardCharsets.UTF_16LE)); }
        Sale guid(String g) { String[] p = g.split("-"); n4(Long.parseLong(p[0], 16)).n2(Integer.parseInt(p[1], 16)).n2(Integer.parseInt(p[2], 16)); String r = p[3] + p[4]; for (int i = 0; i < 16; i += 2) write(Integer.parseInt(r.substring(i, i + 2), 16)); return this; }
        Sale con(Sale x) { return b(x.toByteArray()); }
    }
    static byte[] enlace(String programa, String argumentos, String carpeta, String icono) {
        Sale s = new Sale(); boolean local = programa.matches("[A-Za-z]:\\\\.+");
        // Destino, dirección completa, descripción, carpeta, argumentos, icono, textos en Unicode y destino también como texto.
        s.n4(0x4C).guid("00021401-0000-0000-C000-000000000046").n4((local ? 0x3 : 0) | 0x4 | 0x10 | 0x20 | 0x40 | 0x80 | 0x200).n4(0x20).ceros(24).n4(0).n4(0).n4(1).n2(0).n2(0).n4(0).n4(0);
        if (local) {
            Sale l = new Sale(); l.n2(2 + 18).b((byte) 0x1F, (byte) 0x50).guid("20D04FE0-3AEA-1069-A2D8-08002B30309D"); l.n2(25).b((byte) 0x2F).b(programa.substring(0, 3).getBytes(StandardCharsets.US_ASCII)).ceros(19);
            String[] p = programa.substring(3).split("\\\\"); for (int i = 0; i < p.length; i++) { boolean fin = i == p.length - 1; Sale x = new Sale(); x.b((byte) (fin ? 0x32 : 0x31), (byte) 0).n4(0).n4(0).n2(fin ? 0x20 : 0x10).ansi(p[i]); if (x.size() % 2 != 0) x.write(0);
                int en = x.size() + 2; Sale e = new Sale(); e.n2(3).n4(0xBEEF0004L).n4(0).n4(0).n2(0x14).n2(0).uni(p[i]).n2(en); x.n2(e.size() + 2).con(e); l.n2(x.size() + 2).con(x); }
            l.n2(0); s.n2(l.size()).con(l);
            Sale v = new Sale(); v.n4(0x11).n4(3).n4(0).n4(0x10).b((byte) 0); Sale a = new Sale(); a.ansi(programa); int h = 0x24, base = h + v.size(), suf = base + a.size(), ub = suf + 1 + (suf + 1) % 2; Sale u = new Sale(); u.uni(programa); int us = ub + u.size();
            s.n4(us + 2).n4(h).n4(1).n4(h).n4(base).n4(0).n4(suf).n4(ub).n4(us).con(v).con(a).ceros(ub - suf).con(u).n2(0);
        }
        s.texto("Memo").texto(carpeta).texto(argumentos).texto(icono);
        s.n4(0x314).n4(0xA0000001L); byte[] an = programa.getBytes(java.nio.charset.Charset.forName("windows-1252")), un = programa.getBytes(StandardCharsets.UTF_16LE); s.b(java.util.Arrays.copyOf(an, 260)).b(java.util.Arrays.copyOf(un, 520));
        Sale t = new Sale(); t.n4(NOMBRE.length() + 1).uni(NOMBRE); while (t.size() % 4 != 0) t.write(0); Sale k = new Sale(); k.n4(0x53505331L).guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3").n4(4 + 4 + 1 + 4 + t.size()).n4(5).b((byte) 0).n2(0x1F).n2(0).con(t).n4(0);
        s.n4(4 + 4 + 4 + k.size() + 4).n4(0xA0000009L).n4(k.size() + 4).con(k).n4(0); return s.n4(0).toByteArray();
    }
}
