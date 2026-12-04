package com.memo.tarjetas;

import java.nio.charset.StandardCharsets;

/** Lector minimo de protobuf: solo lo justo para leer configuraciones de Anki. */
public class Proto {

    /** Primer campo varint con ese numero, o 0. */
    public static long varint(byte[] b, int campo) {
        if (b == null) return 0;
        int i = 0;
        try {
            while (i < b.length) {
                long[] r = leeVar(b, i);
                long clave = r[0]; i = (int) r[1];
                int num = (int) (clave >>> 3), tipo = (int) (clave & 7);
                if (tipo == 0) {
                    long[] v = leeVar(b, i); i = (int) v[1];
                    if (num == campo) return v[0];
                } else i = salta(b, i, tipo);
            }
        } catch (Exception e) { /* config rara: valor por defecto */ }
        return 0;
    }

    /** Primer campo de tipo cadena con ese numero, o "". */
    public static String texto(byte[] b, int campo) {
        if (b == null) return "";
        int i = 0;
        try {
            while (i < b.length) {
                long[] r = leeVar(b, i);
                long clave = r[0]; i = (int) r[1];
                int num = (int) (clave >>> 3), tipo = (int) (clave & 7);
                if (tipo == 2) {
                    long[] v = leeVar(b, i); i = (int) v[1];
                    int len = (int) v[0];
                    if (num == campo) return new String(b, i, len, StandardCharsets.UTF_8);
                    i += len;
                } else i = salta(b, i, tipo);
            }
        } catch (Exception e) { /* nada */ }
        return "";
    }

    private static long[] leeVar(byte[] b, int i) {
        long v = 0; int s = 0;
        while (true) {
            int x = b[i++] & 0xff;
            v |= (long) (x & 0x7f) << s;
            if ((x & 0x80) == 0) break;
            s += 7;
        }
        return new long[]{v, i};
    }

    private static int salta(byte[] b, int i, int tipo) {
        switch (tipo) {
            case 0: return (int) leeVar(b, i)[1];
            case 1: return i + 8;
            case 2: { long[] v = leeVar(b, i); return (int) v[1] + (int) v[0]; }
            case 5: return i + 4;
            default: throw new IllegalStateException("tipo " + tipo);
        }
    }
}
