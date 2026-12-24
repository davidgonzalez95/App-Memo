package android.view;

public class DragEvent { public static final int ACTION_DRAG_STARTED = 1, ACTION_DRAG_LOCATION = 2, ACTION_DROP = 3, ACTION_DRAG_ENDED = 4, ACTION_DRAG_ENTERED = 5, ACTION_DRAG_EXITED = 6; final int a; final Object o; public DragEvent(int a, Object o) { this.a = a; this.o = o; } public int getAction() { return a; } public Object getLocalState() { return o; } }
