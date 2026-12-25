package android.graphics;

public class Matrix { public final java.awt.geom.AffineTransform a = new java.awt.geom.AffineTransform();
    public boolean postRotate(float g) { a.preConcatenate(java.awt.geom.AffineTransform.getRotateInstance(Math.toRadians(g))); return true; }
    public boolean postScale(float x, float y) { a.preConcatenate(java.awt.geom.AffineTransform.getScaleInstance(x, y)); return true; } }
