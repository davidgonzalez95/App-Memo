package android.animation;

import java.util.ArrayList;
/** Animaciones con el reloj de la ventana (escritorio.Reloj). */
public abstract class Animator {
    public interface AnimatorListener {
        void onAnimationStart(Animator a); void onAnimationEnd(Animator a); void onAnimationCancel(Animator a); void onAnimationRepeat(Animator a);
    }
    final ArrayList<AnimatorListener> oyentes = new ArrayList<>();
    public void addListener(AnimatorListener l) { oyentes.add(l); }
    public abstract void start();
    public abstract void cancel();
    public abstract boolean isRunning();
}
