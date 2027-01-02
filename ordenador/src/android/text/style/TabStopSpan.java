package android.text.style;

public interface TabStopSpan { int getTabStop();
    class Standard implements TabStopSpan { final int x; public Standard(int x) { this.x = x; } public int getTabStop() { return x; } } }
