package org.slf4j;

/** Ver Logger. */
public final class LoggerFactory {
    private static final Logger NADA = new Logger() {
        @Override public boolean isTraceEnabled() { return false; }
        @Override public boolean isInfoEnabled() { return false; }
        @Override public boolean isWarnEnabled() { return false; }
        @Override public boolean isErrorEnabled() { return false; }
        @Override public void trace(String s) { }
        @Override public void info(String s) { }
        @Override public void warn(String s) { }
        @Override public void error(String s, Throwable t) { }
    };
    public static Logger getLogger(Class<?> c) { return NADA; }
}
