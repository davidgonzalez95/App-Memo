package com.memo.tarjetas;

import android.content.Context;
import android.view.MotionEvent;
import android.view.ViewConfiguration;
import android.widget.FrameLayout;

/** Hueco de las pantallas: el dedo arrastra la pantalla y la de al lado entra detras. */
public class Deslizador extends FrameLayout {

    public interface Oyente {
        /** Prepara la pantalla vecina. Devuelve false si por ese lado no hay. */
        boolean inicia(int direccion);   // +1 siguiente, -1 anterior
        void mueve(float dx);
        void termina(float dx, float vx);   // vx: velocidad en px/s
    }

    private final int slop;
    private float x0, y0;
    private boolean arrastrando = false;
    private Oyente oyente;
    private android.view.VelocityTracker vt;

    public Deslizador(Context c) {
        super(c);
        slop = ViewConfiguration.get(c).getScaledTouchSlop();
    }

    public void setOyente(Oyente o) { oyente = o; }

    @Override
    public boolean onInterceptTouchEvent(MotionEvent e) {
        switch (e.getActionMasked()) {
            case MotionEvent.ACTION_DOWN:
                if (vt != null) vt.recycle();
                vt = android.view.VelocityTracker.obtain();
                vt.addMovement(e);
                x0 = e.getX();
                y0 = e.getY();
                arrastrando = false;
                break;
            case MotionEvent.ACTION_MOVE:
                if (vt != null) vt.addMovement(e);
                if (arrastrando) return true;
                float dx = e.getX() - x0, dy = e.getY() - y0;
                // Solo si el gesto es claramente horizontal: asi las listas siguen
                // desplazandose en vertical como siempre.
                if (Math.abs(dx) > slop * 1.5f && Math.abs(dx) > Math.abs(dy) * 1.4f) {
                    if (oyente != null && oyente.inicia(dx < 0 ? 1 : -1)) {
                        arrastrando = true;
                        return true;
                    }
                }
                break;
        }
        return false;
    }

    @Override
    public boolean onTouchEvent(MotionEvent e) {
        if (!arrastrando) return super.onTouchEvent(e);
        float dx = e.getX() - x0;
        if (vt != null) vt.addMovement(e);
        switch (e.getActionMasked()) {
            case MotionEvent.ACTION_MOVE:
                if (oyente != null) oyente.mueve(dx);
                return true;
            case MotionEvent.ACTION_UP:
            case MotionEvent.ACTION_CANCEL:
                arrastrando = false;
                float vx = 0;
                if (vt != null) { vt.computeCurrentVelocity(1000); vx = vt.getXVelocity(); vt.recycle(); vt = null; }
                if (oyente != null) oyente.termina(dx, e.getActionMasked() == MotionEvent.ACTION_CANCEL ? 0 : vx);
                return true;
        }
        return true;
    }
}
