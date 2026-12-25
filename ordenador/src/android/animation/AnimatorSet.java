package android.animation;

import java.util.*;
public class AnimatorSet extends Animator {
    final List<Animator> l = new ArrayList<>();
    public void playTogether(Collection<Animator> c) { l.addAll(c); }
    public void playTogether(Animator... c) { l.addAll(Arrays.asList(c)); }
    @Override public void start() { for (Animator a : l) a.start(); }
    @Override public void cancel() { for (Animator a : l) a.cancel(); }
    @Override public boolean isRunning() { for (Animator a : l) if (a.isRunning()) return true; return false; }
}
