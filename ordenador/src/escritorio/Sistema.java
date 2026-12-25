package escritorio;

import java.awt.*; import java.awt.datatransfer.*; import java.util.concurrent.TimeUnit;
public final class Sistema {
    public static final boolean WINDOWS = System.getProperty("os.name", "").startsWith("Windows");
    /** ¿Windows en modo oscuro? */
    public static boolean oscuro() { if (!WINDOWS) return false; try { Process p = new ProcessBuilder("reg", "query", "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize", "/v", "AppsUseLightTheme").redirectErrorStream(true).start(); String s = new String(p.getInputStream().readAllBytes()); p.waitFor(2, TimeUnit.SECONDS); return s.contains("0x0"); } catch (Exception e) { return false; } }
    public static String textoCopiado() { try { return (String) Toolkit.getDefaultToolkit().getSystemClipboard().getData(DataFlavor.stringFlavor); } catch (Exception e) { return null; } }
    public static void copia(String s) { try { Toolkit.getDefaultToolkit().getSystemClipboard().setContents(new StringSelection(s), null); } catch (Exception e) { /* portapapeles ocupado */ } }
    public static java.awt.image.BufferedImage imagenCopiada() { try { Image i = (Image) Toolkit.getDefaultToolkit().getSystemClipboard().getData(DataFlavor.imageFlavor); java.awt.image.BufferedImage b = new java.awt.image.BufferedImage(i.getWidth(null), i.getHeight(null), 1); Graphics2D g = b.createGraphics(); g.setColor(Color.WHITE); g.fillRect(0, 0, b.getWidth(), b.getHeight()); g.drawImage(i, 0, 0, null); g.dispose(); return b; } catch (Exception e) { return null; } }
    /** En el móvil evita que se apague la pantalla durante un Hören; en el ordenador no hace falta (tarda minutos en apagarse). */
    public static void despierto(boolean b) { }
}
