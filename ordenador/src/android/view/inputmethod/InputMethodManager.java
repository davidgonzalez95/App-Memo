package android.view.inputmethod;

public class InputMethodManager { public static final int SHOW_IMPLICIT = 1, HIDE_NOT_ALWAYS = 2; public boolean hideSoftInputFromWindow(android.os.IBinder b, int f) { return true; } public boolean showSoftInput(android.view.View v, int f) { v.requestFocus(); return true; } }
