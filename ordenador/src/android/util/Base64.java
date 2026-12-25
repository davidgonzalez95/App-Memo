package android.util;

public final class Base64 { public static final int DEFAULT = 0, URL_SAFE = 8; public static byte[] decode(String s, int f) { return (f & URL_SAFE) != 0 ? java.util.Base64.getUrlDecoder().decode(s) : java.util.Base64.getMimeDecoder().decode(s); } }
