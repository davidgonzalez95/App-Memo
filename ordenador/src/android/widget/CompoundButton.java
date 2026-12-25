package android.widget;

import android.content.Context;
public class CompoundButton extends TextView { public interface OnCheckedChangeListener { void onCheckedChanged(CompoundButton b, boolean v); } boolean m; OnCheckedChangeListener o; float f; public CompoundButton(Context c) { super(c); pulsable = true; } public boolean isChecked() { return m; } public void setOnCheckedChangeListener(OnCheckedChangeListener l) { o = l; } public void toggle() { setChecked(!m); } @Override public boolean performClick() { toggle(); return super.performClick(); }
    public void setChecked(boolean b) { if (m == b) return; m = b; if (isAttachedToWindow()) { final float h = b ? 1 : 0; escritorio.Reloj.pon(t -> { if ((m ? 1 : 0) != h) return false; f += (h - f) * .3f; if (Math.abs(h - f) < .02f) { f = h; return false; } return true; }); } else f = b ? 1 : 0; invalidate(); if (o != null) o.onCheckedChanged(this, b); } }
