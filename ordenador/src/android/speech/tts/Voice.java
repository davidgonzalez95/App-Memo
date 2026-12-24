package android.speech.tts;

public class Voice { final String n; final java.util.Locale l; public Voice(String n, java.util.Locale l) { this.n = n; this.l = l; } public String getName() { return n; } public java.util.Locale getLocale() { return l; } public boolean isNetworkConnectionRequired() { return false; } }
