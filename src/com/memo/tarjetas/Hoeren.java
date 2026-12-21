package com.memo.tarjetas;

import android.content.Context;
import android.net.Uri;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

/**
 * Audios grabados de los Hören. Desde la 4.16 no van en el APK (eran 100 de sus 106 MB): salen en
 * out/Memo-Hoeren.zip y se importan una vez (Ajustes › Datos, o Importar ese .zip). Se guardan en
 * files/hoeren/hoeren_<id>.ogg y sobreviven a las actualizaciones. Sin ellos, el Hören suena con la voz del móvil.
 */
public class Hoeren {

    public static File carpeta(Context c) {
        File d = new File(c.getFilesDir(), "hoeren");
        if (!d.isDirectory()) d.mkdirs();
        return d;
    }

    /** El audio grabado de ese Hören, o null si no está importado. */
    public static File de(Context c, String id) {
        File f = new File(carpeta(c), "hoeren_" + id.replace('-', '_') + ".ogg");
        return f.isFile() && f.length() > 0 ? f : null;
    }

    public static int cuantos(Context c) {
        String[] l = carpeta(c).list();
        int n = 0;
        if (l != null) for (String x : l) if (x.startsWith("hoeren_") && x.endsWith(".ogg")) n++;
        return n;
    }

    /** ¿Es el paquete de audios? Por el nombre del archivo elegido. */
    public static boolean esPaquete(String nombre) {
        if (nombre == null) return false;
        String n = nombre.toLowerCase(java.util.Locale.ROOT);
        return n.endsWith(".zip") && (n.contains("hoeren") || n.contains("hören") || n.contains("horen"));
    }

    public interface Avance { void va(int n); }

    /** Saca los hoeren_*.ogg del .zip a la carpeta. Devuelve cuántos ha guardado. */
    public static int importa(Context c, Uri u, Avance av) throws Exception {
        File dir = carpeta(c);
        int n = 0;
        byte[] buf = new byte[65536];
        try (InputStream in = c.getContentResolver().openInputStream(u); ZipInputStream z = new ZipInputStream(new java.io.BufferedInputStream(in))) {
            ZipEntry e;
            while ((e = z.getNextEntry()) != null) {
                String nom = new File(e.getName()).getName();
                if (e.isDirectory() || !nom.startsWith("hoeren_") || !nom.endsWith(".ogg")) continue;
                File tmp = new File(dir, nom + ".tmp");
                try (FileOutputStream o = new FileOutputStream(tmp)) {
                    int k;
                    while ((k = z.read(buf)) > 0) o.write(buf, 0, k);
                }
                File f = new File(dir, nom);
                f.delete();
                if (!tmp.renameTo(f)) throw new java.io.IOException("No se pudo guardar " + nom);
                n++;
                if (av != null && n % 50 == 0) av.va(n);
            }
        }
        return n;
    }
}
