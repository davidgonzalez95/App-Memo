package android.content;

public class ClipboardManager {
    public ClipData getPrimaryClip() { String s = escritorio.Sistema.textoCopiado(); return s == null ? null : ClipData.newPlainText("", s); }
    public boolean hasPrimaryClip() { return getPrimaryClip() != null; }
}
