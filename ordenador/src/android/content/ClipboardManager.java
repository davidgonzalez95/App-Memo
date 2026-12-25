package android.content;

public class ClipboardManager {
    public ClipData getPrimaryClip() { String s = escritorio.Sistema.textoCopiado(); return s == null ? null : ClipData.newPlainText("", s); }
    public void setPrimaryClip(ClipData d) { try { java.awt.Toolkit.getDefaultToolkit().getSystemClipboard().setContents(new java.awt.datatransfer.StringSelection(d.t.toString()), null); } catch (Exception e) { android.util.Log.e("Memo", "copiar", e); } }
    public boolean hasPrimaryClip() { return getPrimaryClip() != null; }
}
