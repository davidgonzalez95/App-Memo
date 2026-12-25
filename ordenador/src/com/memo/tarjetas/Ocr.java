package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Matrix;
import org.bytedeco.javacpp.BytePointer;
import org.bytedeco.leptonica.PIX;
import org.bytedeco.tesseract.TessBaseAPI;

import java.io.ByteArrayOutputStream;
import java.io.File;

/** Lector de texto de fotos en el ordenador: Tesseract con el modelo alemán e inglés incluidos (sin internet). En el móvil es ML Kit. */
final class Ocr {
    static final int LADO_MAX = 3200;

    /** Texto de una imagen, por bloques y líneas. Llamar fuera del hilo principal. */
    static synchronized String lee(Context c, Bitmap b) throws Exception {
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        java.awt.image.BufferedImage g = new java.awt.image.BufferedImage(b.getWidth(), b.getHeight(), java.awt.image.BufferedImage.TYPE_BYTE_GRAY);
        java.awt.Graphics2D k = g.createGraphics();
        k.setColor(java.awt.Color.WHITE);
        k.fillRect(0, 0, g.getWidth(), g.getHeight());
        k.drawImage(b.b, 0, 0, null);
        k.dispose();
        javax.imageio.ImageIO.write(g, "png", o);
        TessBaseAPI t = new TessBaseAPI();
        // Los modelos se pasan ya leídos: así da igual que la carpeta del programa tenga tildes.
        File m = new File(escritorio.Ventana.PROGRAMA, "ocr/deu.traineddata");
        byte[] mod = java.nio.file.Files.readAllBytes(m.toPath());
        try (BytePointer datos = new BytePointer(mod)) {
            if (t.Init(datos, mod.length, new BytePointer("deu"), 1, (org.bytedeco.javacpp.PointerPointer<?>) null, 0, null, null, false, null) != 0) throw new Exception("el lector no arranca en este ordenador");
            byte[] png = o.toByteArray();
            PIX p = org.bytedeco.leptonica.global.leptonica.pixReadMem(png, png.length);
            try {
                t.SetPageSegMode(3);
                t.SetImage(p);
                BytePointer r = t.GetUTF8Text();
                String s = r == null ? "" : r.getString("UTF-8");
                if (r != null) r.deallocate();
                return s;
            } finally { org.bytedeco.leptonica.global.leptonica.pixDestroy(p); }
        } finally { t.End(); t.close(); }
    }

    /** Foto de un archivo, reducida a LADO_MAX y girada según el EXIF (la cámara guarda de lado). */
    static Bitmap carga(File f) throws Exception {
        BitmapFactory.Options o = new BitmapFactory.Options();
        o.inJustDecodeBounds = true;
        BitmapFactory.decodeFile(f.getPath(), o);
        if (o.outWidth <= 0) throw new Exception("no es una imagen");
        int s = 1;
        while (Math.max(o.outWidth, o.outHeight) / (s * 2) >= LADO_MAX * 0.75) s *= 2;
        BitmapFactory.Options o2 = new BitmapFactory.Options();
        o2.inSampleSize = s;
        Bitmap b = BitmapFactory.decodeFile(f.getPath(), o2);
        if (b == null) throw new Exception("no es una imagen");
        float esc = Math.min(1f, LADO_MAX / (float) Math.max(b.getWidth(), b.getHeight()));
        int giro = 0;
        try {
            int or = new android.media.ExifInterface(f.getPath()).getAttributeInt(android.media.ExifInterface.TAG_ORIENTATION, 1);
            giro = or == 6 ? 90 : or == 3 ? 180 : or == 8 ? 270 : 0;
        } catch (Exception e) { /* sin EXIF */ }
        if (giro == 0 && esc == 1f) return b;
        Matrix mx = new Matrix();
        mx.postScale(esc, esc);
        mx.postRotate(giro);
        Bitmap r = Bitmap.createBitmap(b, 0, 0, b.getWidth(), b.getHeight(), mx, true);
        if (r != b) b.recycle();
        return r;
    }
}
