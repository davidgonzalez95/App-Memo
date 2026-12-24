package android.view;

import java.util.*;
public class VelocityTracker { final ArrayDeque<MotionEvent> l = new ArrayDeque<>(); float vx, vy; public static VelocityTracker obtain() { return new VelocityTracker(); } public void recycle() { } public void addMovement(MotionEvent e) { l.add(MotionEvent.obtain(e)); while (l.size() > 2 && l.peekLast().t - l.peekFirst().t > 100_000_000L) l.poll(); }
    public void computeCurrentVelocity(int u) { vx = vy = 0; if (l.size() < 2) return; MotionEvent a = l.peekFirst(), b = l.peekLast(); double s = (b.t - a.t) / 1e9; if (s < .001) return; vx = (float) ((b.x - a.x) / s * u / 1000); vy = (float) ((b.y - a.y) / s * u / 1000); } public float getXVelocity() { return vx; } public float getYVelocity() { return vy; } }
