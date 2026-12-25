package android.view;

public class MotionEvent { public static final int ACTION_DOWN = 0, ACTION_UP = 1, ACTION_MOVE = 2, ACTION_CANCEL = 3; public int a; public float x, y, rx, ry; public long t = System.nanoTime();
    public MotionEvent(int a, float x, float y) { this.a = a; this.x = rx = x; this.y = ry = y; }
    public static MotionEvent obtain(MotionEvent e) { MotionEvent m = new MotionEvent(e.a, e.x, e.y); m.rx = e.rx; m.ry = e.ry; m.t = e.t; return m; }
    public MotionEvent en(float dx, float dy) { MotionEvent m = obtain(this); m.x -= dx; m.y -= dy; return m; }
    public void setLocation(float x, float y) { this.x = x; this.y = y; } public void recycle() { } public int getAction() { return a; } public int getActionMasked() { return a; } public float getX() { return x; } public float getY() { return y; } public float getRawX() { return rx; } public float getRawY() { return ry; } }
