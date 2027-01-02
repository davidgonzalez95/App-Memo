package escritorio;

import android.app.Activity; import android.content.Intent; import android.net.Uri; import android.os.Bundle; import android.util.DisplayMetrics; import android.view.DragEvent; import android.view.MotionEvent; import android.view.View; import android.view.ViewGroup; import android.widget.EditText; import com.memo.tarjetas.Teclado;
import java.awt.*; import java.awt.event.*; import java.awt.geom.AffineTransform; import java.io.File; import java.util.*; import java.util.List; import javax.swing.*;
/** La ventana de Memo: guarda la pila de pantallas (Activity), las coloca y dibuja, y reparte el ratón y el teclado. */
public final class Ventana extends JComponent {
    public static File DATOS, PROGRAMA; public static final DisplayMetrics METRICAS = new DisplayMetrics(); static final int COLUMNA = 720, HOJA = 500;
    static Ventana V; static JFrame marco; static final List<Activity> pila = new ArrayList<>(); static int W = 1000, H = 760; static float escala = 1; static boolean sinVentana;
    public static int anchoHoja() { return Math.min(Math.round(HOJA * METRICAS.density), METRICAS.widthPixels); }
    static Activity arriba() { return pila.isEmpty() ? null : pila.get(pila.size() - 1); } public static Activity actual() { return arriba(); }
    public static void repinta() { if (V != null && !Entrada.activa()) V.repaint(); }
    static void mide(int w, int h, float s) { W = Math.max(1, w); H = Math.max(1, h); escala = s; METRICAS.density = METRICAS.scaledDensity = s; METRICAS.widthPixels = W; METRICAS.heightPixels = H; }
    public static int ancho() { return W; }
    public static int anchoUtil() { return METRICAS.widthPixels; }
    /** Las pestañas van arriba si hay sitio; en una ventana estrecha, abajo como en el móvil. */
    public static boolean pestanasArriba() { return W >= COLUMNA * escala; }
    // --- pantallas
    public static void abre(final Intent i, final Activity de, final int req) {
        if (i.clase != null) { SwingUtilities.invokeLater(() -> { if (de != null && !de.fin && de == arriba()) de.pausa(); lanza(i, null, pila.size()); }); return; }
        String a = i.getAction() == null ? "" : i.getAction();
        if (a.equals(Intent.ACTION_VIEW) && i.getData() != null && i.getData().toString().startsWith("http")) { try { Desktop.getDesktop().browse(java.net.URI.create(i.getData().toString())); return; } catch (Exception e) { throw new RuntimeException("No se abre el navegador", e); } }
        if (!a.equals(Intent.ACTION_OPEN_DOCUMENT) && !a.equals(Intent.ACTION_CREATE_DOCUMENT) && !a.equals(android.provider.MediaStore.ACTION_IMAGE_CAPTURE)) throw new RuntimeException("Nada abre " + a);
        SwingUtilities.invokeLater(() -> { de.pausa(); Intent r = null; try { r = a.equals(android.provider.MediaStore.ACTION_IMAGE_CAPTURE) ? pega(de) : elige(i, a.equals(Intent.ACTION_CREATE_DOCUMENT)); } catch (Exception e) { android.util.Log.e("Memo", "archivo", e); } if (de.fin) return; de.resultado(req, r == null ? 0 : -1, r); if (!de.fin) de.reanuda(); repinta(); });
    }
    static Intent pega(Activity de) throws Exception { java.awt.image.BufferedImage b = Sistema.imagenCopiada(); if (b == null) { aviso("No hay ninguna imagen copiada. Haz un recorte con Windows + Mayús + S y vuelve a intentarlo.", 5500); return null; } File f = new File(de.getCacheDir(), "captura.jpg"); javax.imageio.ImageIO.write(b, "png", f); return new Intent("", Uri.fromFile(f)); }
    static File ultima; public static File respuestaPrueba;
    static Intent elige(Intent i, boolean guardar) {
        if (respuestaPrueba != null) return new Intent("", Uri.fromFile(respuestaPrueba));
        FileDialog d = new FileDialog(marco, guardar ? "Guardar" : "Abrir", guardar ? FileDialog.SAVE : FileDialog.LOAD); if (ultima != null) d.setDirectory(ultima.getPath()); if (guardar) d.setFile(i.getStringExtra(Intent.EXTRA_TITLE)); d.setVisible(true); if (d.getFile() == null) return null; ultima = new File(d.getDirectory()); return new Intent("", Uri.fromFile(new File(d.getDirectory(), d.getFile())));
    }
    static Activity lanza(Intent i, Bundle b, int en) {
        try { Activity a = (Activity) i.clase.getDeclaredConstructor().newInstance(); a.intent = i; pila.add(Math.min(en, pila.size()), a); quitaFoco(); a.crea(b); if (!a.fin) a.reanuda(); raton(); repinta(); return a; } catch (ReflectiveOperationException e) { throw new RuntimeException(e); }
    }
    public static void acaba(Activity a) { SwingUtilities.invokeLater(() -> { int k = pila.indexOf(a); if (k < 0) return; boolean top = a == arriba(); if (top) { a.pausa(); quitaFoco(); } pila.remove(a); if (top && arriba() != null) { Activity b = arriba(); if (viejas.remove(b)) recrea(b); else b.reanuda(); } a.destruye(); if (pila.isEmpty()) cierra(); raton(); repinta(); }); }
    static final Set<Activity> viejas = new HashSet<>();
    public static void recrea(Activity a) { SwingUtilities.invokeLater(() -> { int k = pila.indexOf(a); if (k < 0) return; Bundle b = new Bundle(); a.guarda(b); a.pausa(); pila.remove(k); a.fin = true; a.destruye(); lanza(a.intent, b, k); for (Activity o : pila) if (o != arriba()) viejas.add(o); }); }
    public static void pon(Capa c) { arriba().capas.add(c); quitaFoco(); repinta(); } public static void quita(Capa c) { for (Activity a : pila) a.capas.remove(c); quitada(c.v); repinta(); }
    static Capa capa() { Activity a = arriba(); return a == null || a.capas.isEmpty() ? null : a.capas.get(a.capas.size() - 1); }
    public static boolean puesta(View r) { for (Activity a : pila) { if (a.getWindow().decor == r) return true; for (Capa c : a.capas) if (c.v == r) return true; } return false; }
    static String avisoT; static long avisoHasta; public static void aviso(String s, int ms) { avisoT = s; avisoHasta = System.currentTimeMillis() + ms; android.os.Handler.pon(Ventana::repinta, ms + 30); repinta(); }
    // --- foco
    public static View foco() { return arriba() == null ? null : arriba().foco; } static { }
    public static boolean enfoca(View v) { if (foco() == v || arriba() == null) return true; quitaFoco(); arriba().foco = v; v.focoCambia(true); if (V != null) V.requestFocusInWindow(); return true; } public static void desenfoca(View v) { if (foco() == v) quitaFoco(); } static void quitaFoco() { if (arriba() == null) return; View f = foco(); arriba().foco = null; if (f != null) f.focoCambia(false); }
    public static void quitada(View v) { View f = foco(); for (View x = f; x != null; x = (View) x.getParent()) if (x == v) { quitaFoco(); return; } }
    // --- colocar y dibujar
    static boolean colocando; public static void colocaSiHaceFalta() { if (!colocando && arriba() != null && SwingUtilities.isEventDispatchThread()) coloca(); }
    static void coloca() { colocando = true; try { Activity a = arriba(); if (a == null) return; int w = View.MeasureSpec.makeMeasureSpec(W, View.MeasureSpec.EXACTLY), h = View.MeasureSpec.makeMeasureSpec(H, View.MeasureSpec.EXACTLY); View d = a.getWindow().decor; d.measure(w, h); d.layout(0, 0, W, H); for (Capa c : new ArrayList<>(a.capas)) c.coloca(W, H); } finally { colocando = false; } }
    static void antes() { for (int k = 0; k < 6; k++) { coloca(); final boolean[] ok = {true}; Activity a = arriba(); if (a == null) return; List<View> rs = new ArrayList<>(); rs.add(a.getWindow().decor); for (Capa c : a.capas) rs.add(c.v); List<View> vs = new ArrayList<>(); for (View r : rs) { vs.add(r); if (r instanceof ViewGroup) ((ViewGroup) r).todas(vs::add); } for (View v : vs) if (v.tieneAviso()) ok[0] &= v.getViewTreeObserver().avisa(); if (ok[0]) { coloca(); return; } } }
    public static void dibuja(Graphics2D g) { g.clipRect(0, 0, W, H);
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON); g.setRenderingHint(RenderingHints.KEY_STROKE_CONTROL, RenderingHints.VALUE_STROKE_PURE); g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
        Activity a = arriba(); if (a == null) return; antes(); a = arriba(); android.graphics.Canvas c = new android.graphics.Canvas(g); a.getWindow().decor.pinta(c);
        for (Capa k : new ArrayList<>(a.capas)) { if (k.velo > 0) { g.setColor(new Color(0, 0, 0, k.velo)); g.fillRect(0, 0, W, H); } AffineTransform t = g.getTransform(); g.translate(k.v.getLeft() + k.v.getTranslationX(), k.v.getTop() + k.v.getTranslationY()); k.v.pinta(c); g.setTransform(t); }
        if (sombraDe != null) { AffineTransform t = g.getTransform(); Composite q = g.getComposite(); g.setComposite(AlphaComposite.SrcOver.derive(.75f)); g.translate(mx - sombraDe.getWidth() / 2f, my - sombraDe.getHeight() / 2f); sombraDe.pinta(c); g.setComposite(q); g.setTransform(t); }
        if (avisoT != null && System.currentTimeMillis() < avisoHasta) { float d = METRICAS.density; android.text.TextPaint p = new android.text.TextPaint(); p.setTextSize(14 * d); p.setColor(-1); android.text.Layout l = new android.text.Layout(avisoT, p, 0, Math.round(Math.min(W * .8f, 460 * d)), 0, 1.1f, 0, true, -1, false); float w = l.anchoMax() + 32 * d, h = l.getHeight() + 22 * d, x = (W - w) / 2, y = H - h - 84 * d; g.setColor(new Color(40, 41, 46, 240)); g.fill(new java.awt.geom.RoundRectangle2D.Float(x, y, w, h, 20 * d, 20 * d)); g.translate(x + 16 * d, y + 11 * d); l.draw(c, 0, 0, 0); g.translate(-x - 16 * d, -y - 11 * d); }
    }
    @Override protected void paintComponent(Graphics g0) {
        Graphics2D g = (Graphics2D) g0.create(); try { if (Entrada.activa() && Entrada.repinta(g)) return; double s = g.getTransform().getScaleX(); int w = (int) Math.ceil(getWidth() * s), h = (int) Math.ceil(getHeight() * s); if (w != W || h != H || Math.abs(s - escala) > .001) cambia(w, h, (float) s); g.scale(1 / s, 1 / s); dibuja(g); SwingUtilities.invokeLater(Ventana::raton); } finally { g.dispose(); }
    }
    static Runnable ajuste; static float escalaAntes = 0; static int anchoAntes, altoAntes; static boolean arribaAntes;
    static void cambia(int w, int h, float s) { mide(w, h, s); if (ajuste != null) android.os.Handler.quita(ajuste); ajuste = () -> { if (escala != escalaAntes || arribaAntes != pestanasArriba()) { boolean habia = escalaAntes != 0, otra = escala != escalaAntes; recuerda(); if (habia && arriba() != null) rehaz(otra); } else if (anchoAntes != METRICAS.widthPixels || altoAntes != METRICAS.heightPixels) { recuerda(); if (arriba() != null) Teclado.cambiaTamano(arriba()); } repinta(); }; android.os.Handler.pon(ajuste, 180); }
    /** Un examen o unos ejercicios a medias no se rehacen, para no perder lo contestado: solo se recolocan. */
    static void rehaz(boolean otraEscala) { Activity a = arriba(); if (a instanceof com.memo.tarjetas.MainActivity || otraEscala && a instanceof com.memo.tarjetas.StudyActivity) { recrea(a); return; } for (Activity o : pila) if (o != a) viejas.add(o); Teclado.cambiaTamano(a); }
    static void recuerda() { escalaAntes = escala; anchoAntes = METRICAS.widthPixels; altoAntes = METRICAS.heightPixels; arribaAntes = pestanasArriba(); }
    // --- ratón
    static View agarrada, encima, sombraDe; static float mx = -1, my = -1; static Object arrastrado; static View sobre;
    static float[] en(View r, float x, float y) { return new float[]{x - r.getLeft() - r.getTranslationX(), y - r.getTop() - r.getTranslationY()}; }
    public static View raizActiva() { Capa c = capa(); return c != null ? c.v : arriba() == null ? null : arriba().getWindow().decor; }
    static View vista(float x, float y, java.util.function.Predicate<View> f) { View r = raizActiva(); if (r == null) return null; float[] p = en(r, x, y); if (p[0] < 0 || p[1] < 0 || p[0] >= r.getWidth() || p[1] >= r.getHeight()) return null; View v = r instanceof ViewGroup ? ((ViewGroup) r).busca(p[0], p[1], f) : null; return v != null ? v : f.test(r) ? r : null; }
    static void toque(int a, float x, float y) { if (agarrada == null) return; MotionEvent e = new MotionEvent(a, x, y); float[] p = en(agarrada, x, y); agarrada.dispatchTouchEvent(e.en(x - p[0], y - p[1])); if (a == 1 || a == 3) agarrada = null; repinta(); }
    public static void baja(float x, float y) { if (Entrada.activa() && marco != null) { Entrada.salta(); return; } mx = x; my = y; Capa c = capa(); View r = raizActiva(); if (r == null) return; float[] p = en(r, x, y); if (c != null && (p[0] < 0 || p[1] < 0 || p[0] >= r.getWidth() || p[1] >= r.getHeight())) { if (c.alCerrar != null) c.alCerrar.run(); return; } View f = foco(); if (f != null && vista(x, y, v -> v == f) == null) quitaFoco(); agarrada = r; toque(0, x, y); }
    public static void mueve(float x, float y) { mx = x; my = y; if (arrastrado != null) { soltarSobre(); repinta(); return; } if (agarrada != null) toque(2, x, y); }
    public static void sube(float x, float y) { mx = x; my = y; if (arrastrado != null) { soltarSobre(); if (sobre != null) sobre.dl.onDrag(sobre, new DragEvent(3, arrastrado)); Object o = arrastrado; arrastrado = null; sombraDe = null; for (View v : destinos) v.dl.onDrag(v, new DragEvent(4, o)); destinos.clear(); sobre = null; agarrada = null; repinta(); return; } toque(1, x, y); raton(); }
    static final List<View> destinos = new ArrayList<>();
    public static boolean arrastra(View s, Object o) { arrastrado = o; sombraDe = s; destinos.clear(); sobre = null; View g = agarrada; if (g != null) { toque(3, mx, my); } View r = raizActiva(); if (r instanceof ViewGroup) ((ViewGroup) r).todas(v -> { if (v.dl != null && v.dl.onDrag(v, new DragEvent(1, o))) destinos.add(v); }); repinta(); return true; }
    static void soltarSobre() { View n = vista(mx, my, destinos::contains); if (n == sobre) return; if (sobre != null) sobre.dl.onDrag(sobre, new DragEvent(6, arrastrado)); sobre = n; if (n != null) n.dl.onDrag(n, new DragEvent(5, arrastrado)); }
    static void derecho(float x, float y) { View v = vista(x, y, View::tieneLargo); if (v != null) { v.performLongClick(); if (arrastrado != null) { arrastrado = null; sombraDe = null; for (View q : destinos) q.dl.onDrag(q, new DragEvent(4, null)); destinos.clear(); } } repinta(); }
    static void raton() { View n = mx < 0 || arrastrado != null ? null : vista(mx, my, v -> v.interesa() || v instanceof EditText || v instanceof android.widget.TextView && ((android.widget.TextView) v).elegible()); if (n != encima) { if (encima != null) encima.encima = false; encima = n; if (n != null) n.encima = true; repinta(); } if (V != null) V.setCursor(Cursor.getPredefinedCursor(n == null ? 0 : n instanceof Tirador ? Cursor.E_RESIZE_CURSOR : n instanceof EditText || n instanceof android.widget.TextView && ((android.widget.TextView) n).elegible() ? Cursor.TEXT_CURSOR : Cursor.HAND_CURSOR)); }
    public static void rueda(float x, float y, float dy, float dx) { vista(x, y, v -> v.rueda(dy, dx)); raton(); }
    // --- teclado
    public static void atras() { Capa c = capa(); if (c != null) { if (c.alCerrar != null) c.alCerrar.run(); return; } Activity a = arriba(); if (a == null) return; if (pila.size() == 1 && !Teclado.puedeVolver(a)) return; a.onBackPressed(); repinta(); }
    static boolean espera; 
    public static boolean tecla(KeyEvent e) {
        View f = foco(); repinta(); if (e.getKeyCode() == KeyEvent.VK_ESCAPE) { atras(); return true; }
        // Alt + a, o, u, s escribe ä, ö, ü, ß (en un teclado español la ß no está).
        if (f instanceof EditText && e.isAltDown() && !e.isControlDown() && !e.isAltGraphDown()) { int q = "AOUS".indexOf(e.getKeyCode()); if (q >= 0) { ((EditText) f).escribe((e.isShiftDown() ? "ÄÖÜß" : "äöüß").charAt(q)); return true; } }
        if (f instanceof EditText && ((EditText) f).tecla(e)) return true;
        if (e.getKeyCode() == KeyEvent.VK_TAB) { final List<View> l = new ArrayList<>(); View r = raizActiva(); if (r instanceof ViewGroup) ((ViewGroup) r).todas(v -> { if (v instanceof EditText && v.isEnabled() && v.getWidth() > 0) l.add(v); }); if (!l.isEmpty()) enfoca(l.get(Math.floorMod(l.indexOf(f) + (e.isShiftDown() ? -1 : 1), l.size()))); return true; }
        if (e.isControlDown() && e.getKeyCode() == KeyEvent.VK_C && f instanceof android.widget.TextView) { String s = ((android.widget.TextView) f).elegido(); if (!s.isEmpty()) { Sistema.copia(s); return true; } }
        int k = e.getKeyCode(), d = k == KeyEvent.VK_DOWN ? 60 : k == KeyEvent.VK_UP ? -60 : k == KeyEvent.VK_PAGE_DOWN ? 500 : k == KeyEvent.VK_PAGE_UP ? -500 : k == KeyEvent.VK_HOME ? -9999999 : k == KeyEvent.VK_END ? 9999999 : 0;
        if (d != 0 && !(f instanceof EditText)) { View r = raizActiva(); final boolean[] h = {false}; if (r instanceof android.widget.ScrollView) h[0] = r.rueda(d * METRICAS.density, 0); if (!h[0] && r instanceof ViewGroup) ((ViewGroup) r).todas(v -> { if (!h[0] && v instanceof android.widget.ScrollView && v.getWidth() > 0) h[0] = v.rueda(d * METRICAS.density, 0); }); return true; }
        if (f instanceof EditText || capa() != null || arriba() == null) return false; return Teclado.tecla(arriba(), e);
    }
    static void escribe(KeyEvent e) { View f = foco(); char c = e.getKeyChar(); if (!(f instanceof EditText) || c == KeyEvent.CHAR_UNDEFINED || Character.isISOControl(c) || e.isControlDown() != e.isAltDown() && !e.isAltGraphDown()) return; ((EditText) f).escribe(c); repinta(); }
    // --- arranque
    static void cierra() { try { for (Activity a : new ArrayList<>(pila)) a.pausa(); guardaVentana(); if (marco != null) marco.setVisible(false); } catch (Throwable x) { android.util.Log.e("Memo", "cerrar", x); } Thread t = new Thread(() -> { try { Preferencias.guardaTodo(); Teclado.despide(); Preferencias.guardaTodo(); Teclado.cierra(); } finally { System.exit(0); } }, "salir"); t.start(); }
    static void guardaVentana() { if (marco == null) return; android.content.SharedPreferences.Editor p = Preferencias.de("ventana").edit(); boolean max = (marco.getExtendedState() & Frame.MAXIMIZED_BOTH) != 0; p.putBoolean("max", max); if (!max) p.putInt("x", marco.getX()).putInt("y", marco.getY()).putInt("w", marco.getWidth()).putInt("h", marco.getHeight()); p.apply(); }
    Ventana() { setFocusable(true); setFocusTraversalKeysEnabled(false); enableInputMethods(true); setOpaque(true);
        MouseAdapter m = new MouseAdapter() { float x(MouseEvent e) { return e.getX() * escala; } float y(MouseEvent e) { return e.getY() * escala; }
            @Override public void mousePressed(MouseEvent e) { requestFocusInWindow(); if (SwingUtilities.isLeftMouseButton(e)) baja(x(e), y(e)); else if (e.getButton() == 4) atras(); } @Override public void mouseReleased(MouseEvent e) { if (SwingUtilities.isLeftMouseButton(e)) sube(x(e), y(e)); else if (SwingUtilities.isRightMouseButton(e)) derecho(x(e), y(e)); }
            @Override public void mouseDragged(MouseEvent e) { if (SwingUtilities.isLeftMouseButton(e)) mueve(x(e), y(e)); } @Override public void mouseMoved(MouseEvent e) { mx = x(e); my = y(e); raton(); } @Override public void mouseExited(MouseEvent e) { if (agarrada == null && arrastrado == null) { mx = my = -1; raton(); } }
            @Override public void mouseWheelMoved(MouseWheelEvent e) { if (e.isControlDown() && com.memo.tarjetas.Teclado.zoom(arriba(), (float) e.getPreciseWheelRotation())) return; float d = (float) e.getPreciseWheelRotation() * 100 * escala; if (e.isShiftDown()) rueda(x(e), y(e), 0, d); else rueda(x(e), y(e), d, 0); } };
        addMouseListener(m); addMouseMotionListener(m); addMouseWheelListener(m);
        addKeyListener(new KeyAdapter() { boolean usada; @Override public void keyPressed(KeyEvent e) { usada = tecla(e); if (usada) e.consume(); } @Override public void keyTyped(KeyEvent e) { if (!usada) escribe(e); } });
        setDropTarget(new java.awt.dnd.DropTarget(this, new java.awt.dnd.DropTargetAdapter() { @Override public void drop(java.awt.dnd.DropTargetDropEvent e) { try { e.acceptDrop(1); @SuppressWarnings("unchecked") List<File> l = (List<File>) e.getTransferable().getTransferData(java.awt.datatransfer.DataFlavor.javaFileListFlavor); e.dropComplete(true); if (!l.isEmpty()) Teclado.archivo(arriba(), Uri.fromFile(l.get(0))); } catch (Exception x) { android.util.Log.e("Memo", "soltar", x); } } })); }
    static java.nio.channels.FileLock candado;
    static boolean unica() { try { candado = new java.io.RandomAccessFile(new File(DATOS, "abierto"), "rw").getChannel().tryLock(); return candado != null; } catch (Exception e) { return false; } }
    public static void main(String[] ar) throws Exception {
        String ap = System.getenv("APPDATA"); DATOS = new File(System.getProperty("memo.datos", ap != null ? ap + "/Memo" : System.getProperty("user.home") + "/.memo")); DATOS.mkdirs(); PROGRAMA = new File(System.getProperty("memo.programa", "."));
        if (Acceso.cambia()) return;
        javax.imageio.ImageIO.setUseCache(false);
        Thread.setDefaultUncaughtExceptionHandler((t, x) -> android.util.Log.e("Memo", t.getName(), x));
        boolean sola = unica(); for (int k = 0; !sola && k < 20; k++) { Thread.sleep(200); sola = unica(); } // puede estar acabando de subir lo de antes
        if (!sola) { JOptionPane.showMessageDialog(null, "Memo ya está abierto.", "Memo", JOptionPane.INFORMATION_MESSAGE); return; }
        Runtime.getRuntime().addShutdownHook(new Thread(Preferencias::guardaTodo));
        Entrada.prepara();
        Acceso.prepara();
        // Mientras Java prepara la ventana, se va cargando la base de datos.
        new Thread(() -> { try { android.database.sqlite.SQLiteDatabase.create(null).close(); } catch (Throwable x) { /* se verá al abrir la colección */ } }, "prepara").start();
        SwingUtilities.invokeLater(() -> {
            V = new Ventana(); marco = new JFrame("Memo"); try { List<Image> ic = new ArrayList<>(); for (int n : new int[]{16, 32, 48, 256}) ic.add(javax.imageio.ImageIO.read(Ventana.class.getResource("/icono/" + n + ".png"))); marco.setIconImages(ic); } catch (Exception e) { android.util.Log.e("Memo", "icono", e); }
            marco.setDefaultCloseOperation(WindowConstants.DO_NOTHING_ON_CLOSE); marco.addWindowListener(new WindowAdapter() { @Override public void windowClosing(WindowEvent e) { cierra(); } @Override public void windowActivated(WindowEvent e) { if (arriba() != null) Teclado.despierta(arriba()); } }); marco.setContentPane(V); marco.getContentPane().setBackground(Entrada.AZUL); marco.setBackground(Entrada.AZUL); marco.getRootPane().setBackground(Entrada.AZUL); marco.setMinimumSize(new Dimension(420, 560));
            Preferencias p = Preferencias.de("ventana"); Rectangle s = GraphicsEnvironment.getLocalGraphicsEnvironment().getMaximumWindowBounds(); int w = Math.min(p.getInt("w", Math.max(1060, Math.min(1500, s.width * 9 / 10))), s.width), h = Math.min(p.getInt("h", Math.max(820, Math.min(960, s.height * 9 / 10))), s.height); marco.setSize(w, h); Rectangle r = new Rectangle(p.getInt("x", -99999), p.getInt("y", 0), w, h); boolean cabe = false; for (GraphicsDevice d : GraphicsEnvironment.getLocalGraphicsEnvironment().getScreenDevices()) { Rectangle q = d.getDefaultConfiguration().getBounds().intersection(r); cabe |= q.width > 200 && q.height > 200; } if (cabe) marco.setLocation(r.x, r.y); else marco.setLocation(s.x + (s.width - w) / 2, s.y + (s.height - h) / 2);
            if (p.getBoolean("max", false)) marco.setExtendedState(Frame.MAXIMIZED_BOTH); marco.setVisible(true);
            // Maximizada, la ventana nace con su tamaño normal y crece al momento: sin colocarla ya, la franja nueva de la derecha quedaba en blanco hasta acabar de cargar.
            marco.invalidate(); marco.validate();
            double e = marco.getGraphicsConfiguration().getDefaultTransform().getScaleX(); mide((int) Math.ceil(V.getWidth() * e), (int) Math.ceil(V.getHeight() * e), (float) e); recuerda(); Entrada.empieza();
            Intent i = new Intent(null, com.memo.tarjetas.MainActivity.class); lanza(i, null, 0); Teclado.audios(arriba(), PROGRAMA); if (ar.length > 0 && new File(ar[0]).isFile()) Teclado.archivo(arriba(), Uri.fromFile(new File(ar[0]).getAbsoluteFile())); V.requestFocusInWindow();
        });
    }
}
