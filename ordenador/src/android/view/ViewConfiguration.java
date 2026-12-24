package android.view;

public class ViewConfiguration { static final ViewConfiguration V = new ViewConfiguration(); public static ViewConfiguration get(android.content.Context c) { return V; } public static int getLongPressTimeout() { return 400; } public int getScaledTouchSlop() { return Math.round(8 * escritorio.Ventana.METRICAS.density); } }
