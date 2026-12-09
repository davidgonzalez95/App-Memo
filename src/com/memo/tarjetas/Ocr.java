package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Matrix;

import com.google.android.gms.tasks.Tasks;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.Text;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;

import java.io.File;

/**
 * Lector de texto de fotos dentro de la app: ML Kit de Google, el mismo que usa Finanzas, con el
 * modelo incluido en el APK (funciona sin internet y sin instalar nada). Las librerías están en
 * libs/mlkit y el modelo en assets/mlkit-google-ocr-models.
 */
final class Ocr {
    static final int LADO_MAX = 3200;   // las listas a dos columnas necesitan resolución; más gasta mucha memoria
    private static TextRecognizer lector;

    /** Texto de una imagen, por bloques (párrafos) y líneas. Llamar fuera del hilo principal. */
    static String lee(Context c, Bitmap b) throws Exception {
        TextRecognizer r;
        synchronized (Ocr.class) {
            if (lector == null) {
                try {
                    com.google.mlkit.common.sdkinternal.MlKitContext.initializeIfNeeded(c.getApplicationContext());
                    lector = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
                }
                catch (Throwable e) { throw new Exception("el lector no arranca en este móvil", e); }
            }
            r = lector;
        }
        Text t = Tasks.await(r.process(InputImage.fromBitmap(b, 0)));
        StringBuilder sb = new StringBuilder();
        for (Text.TextBlock bl : t.getTextBlocks()) {
            for (Text.Line l : bl.getLines()) sb.append(l.getText()).append('\n');
            sb.append('\n');
        }
        return sb.toString();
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
