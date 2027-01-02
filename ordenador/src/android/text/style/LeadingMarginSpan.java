package android.text.style;

public interface LeadingMarginSpan { int getLeadingMargin(boolean primera);
    class Standard implements LeadingMarginSpan { final int a, b; public Standard(int primera, int resto) { a = primera; b = resto; } public Standard(int todo) { this(todo, todo); } public int getLeadingMargin(boolean primera) { return primera ? a : b; } } }
