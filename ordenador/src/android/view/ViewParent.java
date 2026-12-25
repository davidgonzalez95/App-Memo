package android.view;

public interface ViewParent { ViewParent getParent(); void requestDisallowInterceptTouchEvent(boolean b); void requestLayout(); }
