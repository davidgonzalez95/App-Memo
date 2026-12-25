package android.widget;

public class Toast { public static final int LENGTH_SHORT = 0, LENGTH_LONG = 1; CharSequence s; int l; public static Toast makeText(android.content.Context c, CharSequence s, int l) { Toast t = new Toast(); t.s = s; t.l = l; return t; } public void show() { escritorio.Ventana.aviso(s.toString(), l == 1 ? 4500 : 2600); } }
