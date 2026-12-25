package escritorio;

import java.io.*; import java.lang.invoke.MethodHandle; import java.lang.reflect.Method; import java.nio.ByteBuffer; import java.nio.charset.StandardCharsets; import java.nio.file.Files;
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
            byte[] b = enlace(jw.getCanonicalPath(), "@app/opciones.txt", dir.getPath(), new File(dir, "Memo.ico").getPath());
            File menu = new File(datos, "Microsoft\\Windows\\Start Menu\\Programs"), f = new File(menu, "Memo.lnk");
            if (menu.isDirectory() && !(f.isFile() && java.util.Arrays.equals(Files.readAllBytes(f.toPath()), b))) Files.write(f.toPath(), b);
        } catch (Throwable e) { android.util.Log.e("Memo", "acceso", e); }
    }
    /** ¿Hay una versión nueva esperando (app/nueva.jar)? La pone Memo.jar, que vuelve a abrir Memo: con el programa en marcha no se puede. */
    static boolean cambia() {
        File m = new File(Ventana.PROGRAMA, "Memo.jar"); if (System.getenv("MEMO_ABRE") != null || !m.isFile() || !new File(Ventana.PROGRAMA, "app/nueva.jar").isFile()) return false;
        try { new ProcessBuilder(new File(System.getProperty("java.home"), "bin/java" + (Sistema.WINDOWS ? "w.exe" : "")).getPath(), "-jar", m.getCanonicalPath()).start(); return true; } catch (IOException e) { android.util.Log.e("Memo", "versión nueva", e); return false; }
    }
    /** SetCurrentProcessExplicitAppUserModelID, con la API de Java para llamar a Windows. Por reflexión, porque en Java 21 aún era provisional. */
    private static void nombre(String s) throws Throwable {
        String p = "java.lang.foreign."; Class<?> arena = Class.forName(p + "Arena"), linker = Class.forName(p + "Linker"), seg = Class.forName(p + "MemorySegment"), look = Class.forName(p + "SymbolLookup"), dis = Class.forName(p + "MemoryLayout"), fd = Class.forName(p + "FunctionDescriptor"), op = Class.forName(p + "Linker$Option"), vl = Class.forName(p + "ValueLayout");
        Object a = arena.getMethod("global").invoke(null), l = look.getMethod("libraryLookup", String.class, arena).invoke(null, "shell32", a);
        Object f = ((java.util.Optional<?>) look.getMethod("find", String.class).invoke(l, "SetCurrentProcessExplicitAppUserModelID")).get();
        Object de = java.lang.reflect.Array.newInstance(dis, 1); java.lang.reflect.Array.set(de, 0, vl.getField("ADDRESS").get(null));
        Object d = fd.getMethod("of", dis, de.getClass()).invoke(null, vl.getField("JAVA_INT").get(null), de);
        MethodHandle m = (MethodHandle) linker.getMethod("downcallHandle", seg, fd, java.lang.reflect.Array.newInstance(op, 0).getClass()).invoke(linker.getMethod("nativeLinker").invoke(null), f, d, java.lang.reflect.Array.newInstance(op, 0));
        byte[] b = (s + "\0").getBytes(StandardCharsets.UTF_16LE); Method al = arena.getMethod("allocate", long.class, long.class);
        Object t = al.invoke(a, (long) b.length, 2L); ((ByteBuffer) seg.getMethod("asByteBuffer").invoke(t)).put(b);
        Object r = m.invokeWithArguments(t); if (!Integer.valueOf(0).equals(r)) throw new IOException("AppUserModelID " + r);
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
