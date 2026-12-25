package escritorio;

import java.awt.*; import java.awt.geom.*; import java.awt.image.BufferedImage; import java.util.concurrent.locks.LockSupport; import javax.sound.sampled.*; import javax.swing.SwingUtilities;
/**
 * La animación del logo al abrir Memo. Va en su propio hilo y dibuja directamente en la ventana, sin las piezas de Android: así no se corta
 * aunque el programa esté cargando a la vez. El sonido se prepara antes de que haya ventana y lleva delante el silencio justo; la animación
 * empieza a contar cuando la tarjeta de sonido dice que ya está sonando, y por eso el golpe cae cuando se abre el abanico.
 */
public final class Entrada {
    static final Color AZUL = new Color(0x2F5EA8);
    /** En milisegundos: la carta sube, el abanico se abre, y la pantalla aparece. */
    static final int SUBE = 400, ABRE = 440, ABRIENDO = 620, QUIETO = 1130, SE_VA = 300;
    /** Lo que tarda Windows en sacar por el altavoz lo que ya da por sonado. */
    static final int LATENCIA = 30;
    private static final float[] ANG = {-22, -8, 8}, DX = {-.07f, 0, .07f}, DY = {.07f, .045f, 0};
    private static volatile boolean activa, saltada; private static volatile BufferedImage inicio; private static volatile Runnable alFin; private static volatile SourceDataLine linea; private static volatile boolean sonidoListo;
    private static BufferedImage lienzo; private static BufferedImage[] cartas; private static int margen; private static float escCartas; private static final Object LIENZO = new Object();
    public static boolean activa() { return activa; }

    /** Al arrancar el programa: descodifica el sonido y abre la salida, que la primera vez es lo que tarda. */
    static void prepara() {
        activa = true;
        Thread t = new Thread(() -> {
            try {
                if (!Preferencias.de("memo").getBoolean("sonidos", true)) return;
                Audio a; try (java.io.InputStream i = Entrada.class.getResourceAsStream("/res/raw/sonido_abre.ogg")) { a = Audio.lee(i.readAllBytes()); }
                int f = a.can * 2; byte[] b = new byte[(ABRE - LATENCIA) * a.hz / 1000 * f + a.pcm.length + a.hz / 10 * f]; System.arraycopy(a.pcm, 0, b, (ABRE - LATENCIA) * a.hz / 1000 * f, a.pcm.length);
                AudioFormat af = new AudioFormat(a.hz, 16, a.can, true, false); SourceDataLine l = AudioSystem.getSourceDataLine(af); l.open(af, b.length);
                if (l.getBufferSize() >= b.length) l.write(b, 0, b.length); else { Thread w = new Thread(() -> l.write(b, 0, b.length), "sonido de entrada"); w.setDaemon(true); w.start(); }
                linea = l;
            } catch (Throwable e) { /* sin altavoces: solo la animación */ } finally { sonidoListo = true; }
        }, "prepara sonido"); t.setDaemon(true); t.start();
    }
    /** La pantalla de inicio ya está hecha (o a punto): qué hacer cuando la animación acabe. false si no hay animación. */
    public static boolean pon(Runnable fin) { if (!activa || Ventana.marco == null) return false; alFin = fin; return true; }
    public static void espera() { for (int i = 0; activa && i < 200; i++) try { Thread.sleep(25); } catch (InterruptedException e) { return; } }
    static void salta() { saltada = true; }
    static void empieza() { Thread t = new Thread(Entrada::corre, "entrada"); t.setDaemon(true); t.setPriority(Thread.MAX_PRIORITY); t.start(); }

    private static void corre() {
        Thread fino = new Thread(() -> { try { Thread.sleep(9999); } catch (InterruptedException e) { /* se acabó */ } }, "reloj fino"); fino.setDaemon(true); fino.start();   // mientras duerme, Windows mide el tiempo de milisegundo en milisegundo
        SourceDataLine l = null;
        try {
            cuadro(-1, null, 0); long lim = System.nanoTime() + 600_000_000L; while (!sonidoListo && System.nanoTime() < lim) Thread.sleep(3);
            preparaCartas(); cuadro(0, null, 0); l = linea; long t0 = System.nanoTime();
            if (l != null) { l.start(); long p = 0; lim = t0 + 250_000_000L; while ((p = l.getMicrosecondPosition()) <= 0 && System.nanoTime() < lim) Thread.sleep(1); t0 = System.nanoTime() - Math.max(0, Math.min(p, 200_000)) * 1000; }
            int hz = 60; try { hz = Ventana.marco.getGraphicsConfiguration().getDevice().getDisplayMode().getRefreshRate(); } catch (Exception e) { /* desconocido */ } if (hz < 50) hz = 60; if (hz > 90) hz /= 2;
            long paso = 1_000_000_000L / hz, sig = System.nanoTime(), seVa = -1, antes = sig, peor = 0; int n = 0; StringBuilder malos = new StringBuilder(); boolean pedida = false;
            while (true) {
                long a = System.nanoTime(); float ms = (a - t0) / 1e6f;
                if (!pedida && (ms > ABRE + ABRIENDO - 60 || saltada)) { pedida = true; SwingUtilities.invokeLater(Entrada::fotografia); }
                if (seVa < 0 && inicio != null && (ms >= QUIETO || saltada)) seVa = a;
                float va = seVa < 0 ? 0 : Math.min(1, (a - seVa) / 1e6f / SE_VA);
                cuadro(ms, seVa < 0 ? null : inicio, va);
                long d = a - antes; antes = a; if (n++ > 0) { peor = Math.max(peor, d); if (d > paso * 3 / 2) malos.append(" ").append(Math.round(ms)).append(":").append(d / 1000000); } if (va >= 1) break;
                sig += paso; long q = sig - System.nanoTime(); if (q < 0) { sig = System.nanoTime(); continue; }
                if (q > 2_000_000) LockSupport.parkNanos(q - 1_500_000); while (System.nanoTime() < sig) Thread.onSpinWait();
            }
            if (Boolean.getBoolean("memo.mide")) System.out.println("entrada: " + n + " cuadros a " + hz + " Hz, el peor " + peor / 100000 / 10f + " ms; tardíos (momento:duración)" + malos + "; sonido " + (l != null));
        } catch (Throwable e) { android.util.Log.e("Memo", "entrada", e); }
        final SourceDataLine cierra = l;
        SwingUtilities.invokeLater(() -> { activa = false; Runnable r = alFin; alFin = null; if (r != null) r.run(); Ventana.repinta(); });
        fino.interrupt(); try { if (cierra != null) { Thread.sleep(300); cierra.close(); } } catch (Exception e) { /* ya cerrada */ }
        synchronized (LIENZO) { lienzo = null; cartas = null; inicio = null; }
    }
    /** En el hilo de la pantalla: el inicio dibujado una vez, para que aparezca poco a poco sin volver a dibujarlo. */
    private static void fotografia() {
        if (!activa) return; Ventana v = Ventana.V; double s = v.getGraphicsConfiguration().getDefaultTransform().getScaleX(); int w = (int) Math.ceil(v.getWidth() * s), h = (int) Math.ceil(v.getHeight() * s);
        if (Ventana.arriba() == null || w != Ventana.W || h != Ventana.H || Math.abs(s - Ventana.escala) > .001) { if (w > 0 && h > 0) Ventana.cambia(w, h, (float) s); android.os.Handler.pon(Entrada::fotografia, 260); return; }
        BufferedImage b = v.getGraphicsConfiguration().createCompatibleImage(w, h); Graphics2D g = b.createGraphics(); try { Ventana.dibuja(g); } finally { g.dispose(); } inicio = b;
    }
    private static void preparaCartas() throws Exception {
        float e = Ventana.escala; int w = Math.round(132 * e), h = Math.round(w * 600f / 460); float r = w * 60f / 460; int n = Math.max(2, Math.round(Math.min(6 * e * 1.2f, 16))); int m = n + Math.round(4 * e); BufferedImage[] c = new BufferedImage[3]; String[] f = {"carta_madura", "carta_joven", "carta_m"};
        for (int i = 0; i < 3; i++) {
            BufferedImage o = javax.imageio.ImageIO.read(Entrada.class.getResource("/res/drawable-nodpi/" + f[i] + ".png"));
            while (o.getWidth() >= w * 2) o = escala(o, o.getWidth() / 2, o.getHeight() / 2);
            BufferedImage b = new BufferedImage(w + 2 * m, h + 2 * m, BufferedImage.TYPE_INT_ARGB_PRE); Graphics2D g = b.createGraphics(); g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON); g.translate(m, m); g.setColor(new Color(0, 0, 0, 26 / n + 1));
            for (int k = n; k > 0; k--) g.fill(new RoundRectangle2D.Float(-k, -k + 2.4f * e, w + 2 * k, h + 2 * k, 2 * (r + k), 2 * (r + k)));
            g.drawImage(escala(o, w, h), 0, 0, null); g.dispose(); c[i] = b;
        }
        cartas = c; margen = m; escCartas = e;
    }
    private static BufferedImage escala(BufferedImage o, int w, int h) { BufferedImage b = new BufferedImage(w, h, BufferedImage.TYPE_INT_ARGB_PRE); Graphics2D g = b.createGraphics(); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC); g.drawImage(o, 0, 0, w, h, null); g.dispose(); return b; }

    private static Rectangle ultimo;
    /** Un fotograma. Solo se manda a la pantalla el trozo que ha cambiado. */
    private static void cuadro(float ms, BufferedImage fondo, float va) {
        Ventana v = Ventana.V; GraphicsConfiguration gc = v.getGraphicsConfiguration(); double s = gc.getDefaultTransform().getScaleX(); int w = (int) Math.ceil(v.getWidth() * s), h = (int) Math.ceil(v.getHeight() * s); if (w <= 0 || h <= 0) return;
        Graphics2D p = (Graphics2D) v.getGraphics(); if (p == null) return;
        try {
            synchronized (LIENZO) {
                boolean todo = lienzo == null || lienzo.getWidth() != w || lienzo.getHeight() != h || fondo != null || ms <= 0; if (lienzo == null || lienzo.getWidth() != w || lienzo.getHeight() != h) lienzo = gc.createCompatibleImage(w, h);
                AffineTransform[] ts = new AffineTransform[3]; Rectangle caja = null; float alfa = 0; boolean verdes = ms >= SUBE;
                if (cartas != null && ms > 0) {
                    float x = Math.min(1, ms / SUBE), f = 1 - (float) Math.pow(1 - x, 4), cw = 132 * escCartas, ch = cw * 600 / 460; alfa = Math.min(1, f * 3) * (1 - Math.min(1, va * 1.7f)); float y = (1 - f) * h * .55f, z = Math.max(0, Math.min(1, (ms - ABRE) / ABRIENDO)) - 1, o = z * z * (2.6f * z + 1.6f) + 1, enc = 1 - .1f * va;
                    for (int i = verdes ? 0 : 2; i < 3; i++) { AffineTransform t = AffineTransform.getTranslateInstance(w / 2. + DX[i] * cw * o, h / 2. + DY[i] * cw * o + y); t.rotate(Math.toRadians(ANG[i] * o)); t.scale(enc, enc); t.translate(-cw / 2 - margen, -ch / 2 - margen); ts[i] = t; Rectangle c = t.createTransformedShape(new Rectangle(0, 0, cartas[i].getWidth(), cartas[i].getHeight())).getBounds(); c.grow(2, 2); caja = caja == null ? c : caja.union(c); }
                }
                Rectangle zona = todo ? new Rectangle(0, 0, w, h) : caja == null ? ultimo : ultimo == null ? caja : caja.union(ultimo); ultimo = caja; if (zona == null) return; zona = zona.intersection(new Rectangle(0, 0, w, h));
                Graphics2D g = lienzo.createGraphics(); g.setClip(zona); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
                float az = 1 - (1 - va) * (1 - va); if (fondo != null && fondo.getWidth() == w && fondo.getHeight() == h) { g.drawImage(fondo, 0, 0, null); g.setComposite(AlphaComposite.SrcOver.derive(1 - az)); }
                g.setColor(AZUL); g.fill(zona); if (alfa > 0) { g.setComposite(AlphaComposite.SrcOver.derive(alfa)); for (int i = 0; i < 3; i++) if (ts[i] != null) g.drawImage(cartas[i], ts[i], null); } g.dispose();
                p.scale(1 / s, 1 / s); p.clip(zona); p.drawImage(lienzo, 0, 0, null);
            }
        } finally { p.dispose(); }
        Toolkit.getDefaultToolkit().sync();
    }
    /** Si Windows pide repintar la ventana durante la animación, el último fotograma. */
    static boolean repinta(Graphics2D g) { synchronized (LIENZO) { if (!activa) return false; if (lienzo == null) { g.setColor(AZUL); g.fillRect(0, 0, 9999, 9999); return true; } double s = g.getTransform().getScaleX(); g.scale(1 / s, 1 / s); g.drawImage(lienzo, 0, 0, null); return true; } }
}
