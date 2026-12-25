package android.text;

public interface Spanned extends CharSequence { int SPAN_EXCLUSIVE_EXCLUSIVE = 33, SPAN_INCLUSIVE_EXCLUSIVE = 17;
    <T> T[] getSpans(int a, int b, Class<T> k); int getSpanStart(Object o); int getSpanEnd(Object o); }
