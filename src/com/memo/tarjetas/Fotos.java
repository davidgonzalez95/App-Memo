package com.memo.tarjetas;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.database.Cursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;

import java.io.File;
import java.io.FileNotFoundException;

/**
 * Le deja a la app de cámara un sitio donde guardar la foto a tamaño completo
 * (sin esto solo devuelve una miniatura). Solo sirve el archivo cache/captura.jpg.
 */
public class Fotos extends ContentProvider {
    static final String AUTORIDAD = "com.memo.tarjetas.fotos";
    static final Uri CAPTURA = Uri.parse("content://" + AUTORIDAD + "/captura.jpg");

    static File archivo(android.content.Context c) { return new File(c.getCacheDir(), "captura.jpg"); }

    @Override public boolean onCreate() { return true; }

    @Override public ParcelFileDescriptor openFile(Uri uri, String mode) throws FileNotFoundException {
        if (!"captura.jpg".equals(uri.getLastPathSegment())) throw new FileNotFoundException(uri.toString());
        int m = mode.contains("w") ? ParcelFileDescriptor.MODE_READ_WRITE | ParcelFileDescriptor.MODE_CREATE | ParcelFileDescriptor.MODE_TRUNCATE
                : ParcelFileDescriptor.MODE_READ_ONLY;
        return ParcelFileDescriptor.open(archivo(getContext()), m);
    }

    @Override public String getType(Uri uri) { return "image/jpeg"; }
    @Override public Cursor query(Uri u, String[] p, String s, String[] a, String o) { return null; }
    @Override public Uri insert(Uri u, ContentValues v) { return null; }
    @Override public int delete(Uri u, String s, String[] a) { return 0; }
    @Override public int update(Uri u, ContentValues v, String s, String[] a) { return 0; }
}
