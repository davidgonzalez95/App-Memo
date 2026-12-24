package android.util;

public final class Log {
    public static int w(String t, String m, Throwable x) { return e(t, m, x); }
    public static int e(String t, String m, Throwable x) {
        synchronized (Log.class) {
            java.io.StringWriter w = new java.io.StringWriter(); if (x != null) x.printStackTrace(new java.io.PrintWriter(w));
            System.err.println(t + ": " + m + "\n" + w);
            java.io.File f = new java.io.File(escritorio.Ventana.DATOS, "errores.txt");
            try (java.io.FileWriter o = new java.io.FileWriter(f, f.length() < 500000)) { o.write(new java.util.Date() + " " + t + ": " + m + "\n" + w + "\n"); } catch (java.io.IOException e) { /* nada */ }
        }
        return 0;
    }
}
