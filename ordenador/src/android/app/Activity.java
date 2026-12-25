package android.app;

import android.content.*; import android.os.Bundle; import android.view.*;
public class Activity extends Context { public static final int RESULT_OK = -1, RESULT_CANCELED = 0; Window w; public Intent intent = new Intent(); public boolean fin, muerta; public final java.util.List<escritorio.Capa> capas = new java.util.ArrayList<>(); public View foco;
    public Window getWindow() { if (w == null) w = new Window(this); return w; } public Intent getIntent() { return intent; } public void setContentView(View v) { getWindow().decor.removeAllViews(); getWindow().decor.addView(v, new ViewGroup.LayoutParams(-1, -1)); } public boolean isFinishing() { return fin; } public boolean isDestroyed() { return muerta; } public void overridePendingTransition(int a, int b) { }
    protected void onCreate(Bundle b) { } protected void onResume() { } protected void onPause() { } protected void onDestroy() { } protected void onSaveInstanceState(Bundle b) { } protected void onActivityResult(int q, int r, Intent d) { }
    public void crea(Bundle b) { onCreate(b); } public void reanuda() { onResume(); } public void pausa() { onPause(); } public void destruye() { onDestroy(); muerta = true; } public void guarda(Bundle b) { onSaveInstanceState(b); } public void resultado(int q, int r, Intent d) { onActivityResult(q, r, d); }
    public boolean hasWindowFocus() { return !fin && capas.isEmpty() && escritorio.Ventana.actual() == this; }
    public void onBackPressed() { finish(); } public void finish() { if (fin) return; fin = true; escritorio.Ventana.acaba(this); } public void recreate() { escritorio.Ventana.recrea(this); }
    public void runOnUiThread(Runnable r) { if (javax.swing.SwingUtilities.isEventDispatchThread()) r.run(); else javax.swing.SwingUtilities.invokeLater(r); }
    @Override public void startActivity(Intent i) { escritorio.Ventana.abre(i, this, -1); } public void startActivityForResult(Intent i, int q) { escritorio.Ventana.abre(i, this, q); } }
