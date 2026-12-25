package android.content;

import android.content.res.Resources;
import java.io.File;
public class Context {
    public static final int MODE_PRIVATE = 0;
    public static final String INPUT_METHOD_SERVICE = "input_method", CONNECTIVITY_SERVICE = "connectivity", CLIPBOARD_SERVICE = "clipboard";
    static final Context APP = new Context();
    static final Resources RES = new Resources();
    static final ContentResolver CR = new ContentResolver();
    public static Context app() { return APP; }
    public Context getApplicationContext() { return APP; }
    public Resources getResources() { return RES; }
    public String getPackageName() { return "com.memo.tarjetas"; }
    public Resources.Theme getTheme() { return RES.tema; }
    public android.graphics.drawable.Drawable getDrawable(int id) { return RES.dibujo(id); }
    static File dir(String n) { File f = new File(escritorio.Ventana.DATOS, n); f.mkdirs(); return f; }
    public File getFilesDir() { return dir("files"); }
    public File getCacheDir() { return dir("cache"); }
    /** Fuera de files/: la clave de Gemini y la cuenta de la nube no entran en ninguna copia. */
    public File getNoBackupFilesDir() { return dir("privado"); }
    public ContentResolver getContentResolver() { return CR; }
    public SharedPreferences getSharedPreferences(String n, int m) { return escritorio.Preferencias.de(n); }
    public Object getSystemService(String s) {
        switch (s) {
            case INPUT_METHOD_SERVICE: return new android.view.inputmethod.InputMethodManager();
            case CONNECTIVITY_SERVICE: return new android.net.ConnectivityManager();
            case CLIPBOARD_SERVICE: return new ClipboardManager();
        }
        return null;
    }
    public void startActivity(Intent i) { escritorio.Ventana.abre(i, null, 0); }
}
