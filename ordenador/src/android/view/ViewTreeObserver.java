package android.view;

import java.util.*;
public class ViewTreeObserver { public interface OnPreDrawListener { boolean onPreDraw(); } final List<OnPreDrawListener> l = new ArrayList<>(); public void addOnPreDrawListener(OnPreDrawListener o) { l.add(o); escritorio.Ventana.repinta(); } public void removeOnPreDrawListener(OnPreDrawListener o) { l.remove(o); } public boolean avisa() { boolean b = true; for (OnPreDrawListener o : new ArrayList<>(l)) b &= o.onPreDraw(); return b; } }
