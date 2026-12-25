import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.StandardCopyOption;
import java.util.concurrent.TimeUnit;
import javax.swing.JOptionPane;

/**
 * Lo que hay dentro de Memo.jar: abre Memo con las opciones de app/opciones.txt (memoria, archivo de arranque rápido…), que un
 * .jar no puede llevar. Si en app/ hay una versión nueva (nueva.jar), antes la pone en su sitio. Se compila para Java 8 para poder avisar si el Java del equipo es antiguo.
 */
public class Abre {
    public static void main(String[] a) throws Exception {
        String v = System.getProperty("java.specification.version");
        if (v.startsWith("1.") || Integer.parseInt(v) < 21) { mal("Memo necesita Java 21 o posterior y este equipo lo ha abierto con Java " + v + "."); return; }
        File dir = new File(Abre.class.getProtectionDomain().getCodeSource().getLocation().toURI()).getParentFile();
        if (!new File(dir, "app/opciones.txt").isFile()) { mal("Falta la carpeta «app». Descomprime el .zip entero y abre Memo.jar desde la carpeta Memo."); return; }
        nueva(new File(dir, "app/nueva.jar"), new File(dir, "app/memo.jar"));
        File java = new File(System.getProperty("java.home"), "bin/javaw.exe");
        boolean win = java.isFile();
        if (!win) java = new File(System.getProperty("java.home"), "bin/java");
        File nada = new File(win ? "NUL" : "/dev/null");
        ProcessBuilder b = new ProcessBuilder(java.getPath(), "@app/opciones.txt").directory(dir).redirectOutput(nada).redirectError(nada);
        b.environment().put("MEMO_ABRE", "1");   // para que Memo no vuelva a llamar aquí si no se ha podido cambiar
        Process p = b.start();
        if (p.waitFor(4, TimeUnit.SECONDS) && p.exitValue() != 0) mal("Memo no ha podido arrancar (error " + p.exitValue() + ").");
    }

    /** Mientras Memo está abierto Windows no deja cambiar el archivo: se espera unos segundos a que acabe de cerrarse y, si no, queda para la próxima vez. */
    private static void nueva(File n, File viejo) throws InterruptedException {
        for (int i = 0; i < 24 && n.isFile(); i++) {
            try {
                new java.util.zip.ZipFile(n).close();   // entero, no a medio copiar
                Files.move(n.toPath(), viejo.toPath(), StandardCopyOption.REPLACE_EXISTING);
            } catch (IOException e) { Thread.sleep(250); }
        }
    }

    private static void mal(String s) { JOptionPane.showMessageDialog(null, s, "Memo", JOptionPane.ERROR_MESSAGE); }
}
