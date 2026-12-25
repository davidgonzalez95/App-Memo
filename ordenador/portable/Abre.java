import java.io.File;
import java.util.concurrent.TimeUnit;
import javax.swing.JOptionPane;

/**
 * Lo que hay dentro de Memo.jar: abre Memo con las opciones de app/opciones.txt (memoria, archivo de arranque rápido…), que un
 * .jar no puede llevar. Se compila para Java 8 para poder avisar si el Java del equipo es antiguo.
 */
public class Abre {
    public static void main(String[] a) throws Exception {
        String v = System.getProperty("java.specification.version");
        if (v.startsWith("1.") || Integer.parseInt(v) < 21) { mal("Memo necesita Java 21 o posterior y este equipo lo ha abierto con Java " + v + "."); return; }
        File dir = new File(Abre.class.getProtectionDomain().getCodeSource().getLocation().toURI()).getParentFile();
        if (!new File(dir, "app/opciones.txt").isFile()) { mal("Falta la carpeta «app». Descomprime el .zip entero y abre Memo.jar desde la carpeta Memo."); return; }
        File java = new File(System.getProperty("java.home"), "bin/javaw.exe");
        boolean win = java.isFile();
        if (!win) java = new File(System.getProperty("java.home"), "bin/java");
        File nada = new File(win ? "NUL" : "/dev/null");
        Process p = new ProcessBuilder(java.getPath(), "@app/opciones.txt").directory(dir).redirectOutput(nada).redirectError(nada).start();
        if (p.waitFor(4, TimeUnit.SECONDS) && p.exitValue() != 0) mal("Memo no ha podido arrancar (error " + p.exitValue() + ").");
    }

    private static void mal(String s) { JOptionPane.showMessageDialog(null, s, "Memo", JOptionPane.ERROR_MESSAGE); }
}
