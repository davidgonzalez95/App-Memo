package android.media;

import escritorio.Audio; import java.io.*;
public class MediaPlayer { public interface OnCompletionListener { void onCompletion(MediaPlayer m); } Audio a; File f; volatile boolean va; OnCompletionListener o; static final Object SALIDA = new Object();
    public static MediaPlayer create(android.content.Context c, android.net.Uri u) { try { MediaPlayer m = new MediaPlayer(); m.f = u.archivo(); m.prepare(); return m; } catch (IOException e) { return null; } }
    public void setDataSource(String s) { f = new File(s); } public void prepare() throws IOException { try { a = Audio.lee(f); } catch (Exception e) { throw new IOException(f.getName(), e); } } public void setOnCompletionListener(OnCompletionListener l) { o = l; }
    long desde;
    public int getCurrentPosition() { return va ? (int) (System.currentTimeMillis() - desde) : 0; } public int getDuration() { return 0; } public void pause() { va = false; } public void seekTo(int ms) { }
    public void start() { if (va) return; va = true; desde = System.currentTimeMillis(); Thread t = new Thread(() -> { a.toca(() -> va, 1, 1); if (va) { va = false; if (o != null) javax.swing.SwingUtilities.invokeLater(() -> o.onCompletion(this)); } }, "audio"); t.setDaemon(true); t.start(); } public void stop() { va = false; } public void release() { va = false; o = null; } public boolean isPlaying() { return va; } }
