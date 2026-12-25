package escritorio;

import com.github.trilarion.sound.vorbis.jcraft.jogg.Packet; import com.github.trilarion.sound.vorbis.jcraft.jorbis.*;
import java.io.*; import java.util.*; import javax.sound.sampled.*;
/** Lee mp3, ogg (Vorbis y Opus) y wav, y los reproduce. */
public final class Audio {
    public final byte[] pcm; public final int hz, can; Audio(byte[] p, int h, int c) { pcm = p; hz = h; can = c; }
    public double segundos() { return pcm.length / 2. / can / hz; }
    public static Audio lee(byte[] b) throws Exception {
        if (b.length > 4 && b[0] == 'O' && b[1] == 'g') { List<byte[]> p = ogg(b); if (new String(p.get(0), 0, Math.min(8, p.get(0).length), "ISO-8859-1").equals("OpusHead")) return opus(p, b); return vorbis(p, b); }
        if (b.length > 4 && b[0] == 'R' && b[1] == 'I') return spi(b); return mp3(b);
    }
    public static Audio lee(File f) throws Exception { return lee(java.nio.file.Files.readAllBytes(f.toPath())); }
    static Audio spi(byte[] b) throws Exception { try (AudioInputStream i = AudioSystem.getAudioInputStream(new ByteArrayInputStream(b))) { AudioFormat f = i.getFormat(); int hz = Math.round(f.getSampleRate()), c = f.getChannels(); try (AudioInputStream d = AudioSystem.getAudioInputStream(new AudioFormat(hz, 16, c, true, false), i)) { ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] q = new byte[16384]; for (int n; (n = d.read(q)) > 0; ) o.write(q, 0, n); return new Audio(o.toByteArray(), hz, c); } } }
    static Audio mp3(byte[] b) throws Exception { javazoom.jl.decoder.Bitstream s = new javazoom.jl.decoder.Bitstream(new ByteArrayInputStream(b)); javazoom.jl.decoder.Decoder d = new javazoom.jl.decoder.Decoder(); ByteArrayOutputStream o = new ByteArrayOutputStream(); int hz = 0, c = 0; for (javazoom.jl.decoder.Header h; (h = s.readFrame()) != null; s.closeFrame()) { javazoom.jl.decoder.SampleBuffer x = (javazoom.jl.decoder.SampleBuffer) d.decodeFrame(h, s); hz = x.getSampleFrequency(); c = x.getChannelCount(); short[] v = x.getBuffer(); for (int i = 0; i < x.getBufferLength(); i++) { o.write(v[i]); o.write(v[i] >> 8); } } if (hz == 0) throw new IOException("audio desconocido"); return new Audio(o.toByteArray(), hz, c); }
    /** Con el descodificador a mano: el conversor que trae la librería devuelve vacíos los sonidos cortos y corta el final de los largos. */
    static Audio vorbis(List<byte[]> p, byte[] b) throws Exception {
        Info vi = new Info(); Comment vc = new Comment(); vi.init(); vc.init();
        for (int i = 0; i < 3; i++) if (vi.synthesis_headerin(vc, paquete(p.get(i), i)) < 0) throw new IOException("ogg dañado");
        DspState vd = new DspState(); vd.synthesis_init(vi); Block vb = new Block(vd); int c = vi.channels, k; ByteArrayOutputStream o = new ByteArrayOutputStream(); float[][][] x = new float[1][][]; int[] en = new int[c];
        for (int i = 3; i < p.size(); i++) {
            if (p.get(i).length == 0) continue;
            if (vb.synthesis(paquete(p.get(i), i)) == 0) vd.synthesis_blockin(vb);
            while ((k = vd.synthesis_pcmout(x, en)) > 0) {
                for (int j = 0; j < k; j++) for (int q = 0; q < c; q++) { int v = Math.max(-32768, Math.min(32767, Math.round(x[0][q][en[q] + j] * 32767))); o.write(v); o.write(v >> 8); }
                vd.synthesis_read(k);
            }
        }
        // La última página dice cuántas muestras son de verdad.
        long n = 0; for (int i = 0; i + 27 <= b.length && b[i] == 'O' && b[i + 1] == 'g'; ) { n = java.nio.ByteBuffer.wrap(b, i + 6, 8).order(java.nio.ByteOrder.LITTLE_ENDIAN).getLong(); int s = b[i + 26] & 255, t = 27 + s; for (int q = 0; q < s && i + 27 + q < b.length; q++) t += b[i + 27 + q] & 255; i += t; }
        byte[] r = o.toByteArray(); if (n > 0 && n * 2 * c < r.length) r = Arrays.copyOf(r, (int) (n * 2 * c)); return new Audio(r, vi.rate, c);
    }
    static Packet paquete(byte[] d, int n) { Packet k = new Packet(); k.packet_base = d; k.packet = 0; k.bytes = d.length; k.b_o_s = n == 0 ? 1 : 0; k.packetno = n; k.granulepos = -1; return k; }
    static List<byte[]> ogg(byte[] b) { List<byte[]> l = new ArrayList<>(); ByteArrayOutputStream a = new ByteArrayOutputStream(); int p = 0; while (p + 27 <= b.length && b[p] == 'O' && b[p + 1] == 'g') { int n = b[p + 26] & 255, q = p + 27 + n; for (int i = 0; i < n; i++) { int k = b[p + 27 + i] & 255; if (q + k > b.length) return l; a.write(b, q, k); q += k; if (k < 255) { l.add(a.toByteArray()); a.reset(); } } p = q; } return l; }
    static Audio opus(List<byte[]> p, byte[] b) throws Exception { byte[] h = p.get(0); int c = h[9], salta = (h[10] & 255 | (h[11] & 255) << 8) * c; io.github.jaredmdobson.concentus.OpusDecoder d = new io.github.jaredmdobson.concentus.OpusDecoder(48000, c); short[] s = new short[5760 * c]; ByteArrayOutputStream o = new ByteArrayOutputStream(); for (int i = 2; i < p.size(); i++) { int n = d.decode(p.get(i), 0, p.get(i).length, s, 0, 5760, false) * c; for (int k = 0; k < n; k++) { if (salta > 0) { salta--; continue; } o.write(s[k]); o.write(s[k] >> 8); } } return new Audio(o.toByteArray(), 48000, c); }
    private static boolean lista;
    /** Abre y cierra la salida de sonido una vez, sin tocar nada: la primera vez Windows tarda y el sonido llegaría tarde. */
    public void prepara() { synchronized (Audio.class) { if (lista) return; lista = true; } AudioFormat f = new AudioFormat(hz, 16, can, true, false); try (SourceDataLine l = AudioSystem.getSourceDataLine(f)) { l.open(f); } catch (Exception e) { /* sin altavoces */ } }
    /** Lo reproduce en este hilo hasta el final o hasta que «sigue» diga que no. Sin altavoces, espera lo que dura. */
    public void toca(java.util.function.BooleanSupplier sigue, float tono, float vol) { AudioFormat f = new AudioFormat(hz * tono, 16, can, true, false); long fin = System.nanoTime() + (long) (segundos() / tono * 1e9);
        try (SourceDataLine l = AudioSystem.getSourceDataLine(f)) { l.open(f, (int) (hz * tono) * can * 2 / 8 / (2 * can) * (2 * can)); l.start(); int paso = hz / 50 * can * 2; for (int i = 0; i < pcm.length && sigue.getAsBoolean(); i += paso) l.write(pcm, i, Math.min(paso, pcm.length - i) / (2 * can) * (2 * can)); if (sigue.getAsBoolean()) l.drain(); else { l.stop(); l.flush(); } }
        catch (Exception e) { while (sigue.getAsBoolean() && System.nanoTime() < fin) try { Thread.sleep(20); } catch (InterruptedException x) { return; } } }
}
