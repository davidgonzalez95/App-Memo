package android.graphics;

import java.awt.geom.*;
public class Path { public enum Direction { CW, CCW } public final Path2D.Float p = new Path2D.Float();
    public void moveTo(float x, float y) { p.moveTo(x, y); } public void lineTo(float x, float y) { p.lineTo(x, y); } public void close() { p.closePath(); }
    public void addRoundRect(float l, float t, float r, float b, float rx, float ry, Direction d) { p.append(new RoundRectangle2D.Float(l, t, r - l, b - t, rx * 2, ry * 2), false); } }
