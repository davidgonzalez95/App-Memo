package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.ColorMatrix;
import android.graphics.ColorMatrixColorFilter;
import android.graphics.Matrix;
import android.graphics.Paint;

import com.googlecode.tesseract.android.TessBaseAPI;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;

/**
 * Lector de texto de fotos dentro de la app, sin internet ni apps aparte: Tesseract (tess-two,
 * libs/tess-two) con el alemán de assets/tessdata. La primera vez copia el idioma (13 MB) a la memoria
 * de la app, porque Tesseract necesita leerlo de un archivo.
 */
final class Ocr {
    static final String IDIOMA = "deu";
    static final int LADO_MAX = 2400;   // más grande no lee mejor y tarda mucho más
    private static TessBaseAPI api;

    /** ¿Ya está copiado el idioma? (si no, la primera lectura tarda unos segundos más). */
    static boolean preparado(Context c) { return new File(dir(c), "tessdata/" + IDIOMA + ".ok").exists(); }

    static File dir(Context c) { return new File(c.getFilesDir(), "tess"); }

    private static void prepara(Context c) throws Exception {
        File td = new File(dir(c), "tessdata");
        File ok = new File(td, IDIOMA + ".ok");
        if (ok.exists()) return;
        td.mkdirs();
        File dst = new File(td, IDIOMA + ".traineddata"), tmp = new File(td, IDIOMA + ".tmp");
        try (InputStream in = c.getAssets().open("tessdata/" + IDIOMA + ".traineddata"); FileOutputStream out = new FileOutputStream(tmp)) {
            byte[] buf = new byte[1 << 16];
            int n;
            while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
        }
        if (!tmp.renameTo(dst)) throw new Exception("no se pudo guardar el idioma");
        new FileOutputStream(ok).close();
    }

    /** Texto de una imagen. Lanza excepción si el lector no puede arrancar en este móvil. */
    static synchronized String lee(Context c, Bitmap b) throws Exception {
        if (api == null) {
            prepara(c);
            TessBaseAPI t;
            try { t = new TessBaseAPI(); } catch (Throwable e) { throw new Exception("el lector no funciona en este procesador", e); }
            if (!t.init(dir(c).getAbsolutePath() + "/", IDIOMA)) { t.end(); throw new Exception("no se pudo cargar el alemán"); }
            t.setPageSegMode(TessBaseAPI.PageSegMode.PSM_AUTO);
            // Basura típica de fotos (bordes, sombras) que no sirve para palabras.
            t.setVariable(TessBaseAPI.VAR_CHAR_BLACKLIST, "|_~^`{}[]<>\\@#*=+");
            api = t;
        }
        // Umbral adaptativo (Sauvola) de Leptonica: aguanta sombras y luz desigual de una foto al papel.
        com.googlecode.leptonica.android.Pix p = null, p8 = null, bin = null;
        try {
            p = com.googlecode.leptonica.android.ReadFile.readBitmap(gris(b));
            p8 = p == null ? null : com.googlecode.leptonica.android.Convert.convertTo8(p);
            bin = p8 == null ? null : com.googlecode.leptonica.android.Binarize.sauvolaBinarizeTiled(p8);
        } catch (Throwable e) { bin = null; }
        try {
            if (bin != null) api.setImage(bin); else api.setImage(gris(b));
            return api.getUTF8Text();
        } finally {
            api.clear();
            if (bin != null) bin.recycle();
            if (p8 != null) p8.recycle();
            if (p != null) p.recycle();
        }
    }

    /** Escala de grises con algo más de contraste: Tesseract separa mejor la tinta del papel. */
    static Bitmap gris(Bitmap b) {
        Bitmap r = Bitmap.createBitmap(b.getWidth(), b.getHeight(), Bitmap.Config.ARGB_8888);
        Canvas cv = new Canvas(r);
        cv.drawColor(Color.WHITE);
        ColorMatrix m = new ColorMatrix();
        m.setSaturation(0);
        float k = 1.3f, d = -0.15f * 255;
        m.postConcat(new ColorMatrix(new float[]{k, 0, 0, 0, d, 0, k, 0, 0, d, 0, 0, k, 0, d, 0, 0, 0, 1, 0}));
        Paint p = new Paint(Paint.FILTER_BITMAP_FLAG);
        p.setColorFilter(new ColorMatrixColorFilter(m));
        cv.drawBitmap(b, 0, 0, p);
        return r;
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
        o2.inPreferredConfig = Bitmap.Config.ARGB_8888;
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
