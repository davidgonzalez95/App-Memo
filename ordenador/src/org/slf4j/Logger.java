package org.slf4j;

/** Lo justo de SLF4J para sqlite-jdbc, sin apuntar nada: la de verdad abre todos los .jar al arrancar buscando dónde escribir. */
public interface Logger {
    boolean isTraceEnabled();
    boolean isInfoEnabled();
    boolean isWarnEnabled();
    boolean isErrorEnabled();
    void trace(String s);
    void info(String s);
    void warn(String s);
    void error(String s, Throwable t);
}
