package android.media;

import escritorio.Audio; import java.util.*;
public class SoundPool { final List<Audio> l = Collections.synchronizedList(new ArrayList<>()); public static class Builder { public Builder setMaxStreams(int n) { return this; } public Builder setAudioAttributes(AudioAttributes a) { return this; } public SoundPool build() { return new SoundPool(); } }
    public int load(android.content.Context c, int id, int p) { int k; synchronized (l) { l.add(null); k = l.size(); } Thread t = new Thread(() -> { try (java.io.InputStream i = c.getResources().openRawResource(id)) { l.set(k - 1, Audio.lee(i.readAllBytes())); } catch (Exception e) { android.util.Log.e("Memo", "sonido", e); } }); t.setDaemon(true); t.start(); return k; }
    public int play(int id, float a, float b, int p, int r, float v) { Audio x = l.get(id - 1); if (x != null) { Thread t = new Thread(() -> x.toca(() -> true, 1, 1), "sonido"); t.setDaemon(true); t.start(); } return id; } }
