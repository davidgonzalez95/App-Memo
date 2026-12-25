package android.graphics.pdf;

import android.graphics.*; import android.os.ParcelFileDescriptor; import org.apache.pdfbox.pdmodel.PDDocument;
public class PdfRenderer implements AutoCloseable {
    final PDDocument d; final org.apache.pdfbox.rendering.PDFRenderer r;
    public PdfRenderer(ParcelFileDescriptor f) throws java.io.IOException { d = org.apache.pdfbox.Loader.loadPDF(f.f); r = new org.apache.pdfbox.rendering.PDFRenderer(d); }
    public int getPageCount() { return d.getNumberOfPages(); } public Page openPage(int i) { return new Page(i); } public void close() { try { d.close(); } catch (java.io.IOException e) { /* nada */ } }
    public class Page implements AutoCloseable {
        public static final int RENDER_MODE_FOR_DISPLAY = 1; final int i; final float w, h;
        Page(int i) { this.i = i; org.apache.pdfbox.pdmodel.PDPage p = d.getPage(i); boolean g = p.getRotation() % 180 != 0; float a = p.getCropBox().getWidth(), b = p.getCropBox().getHeight(); w = g ? b : a; h = g ? a : b; }
        public int getWidth() { return Math.round(w); } public int getHeight() { return Math.round(h); } public void close() { }
        public void render(Bitmap b, Rect x, Matrix m, int modo) {
            java.awt.Graphics2D g = b.b.createGraphics();
            try { g.drawImage(r.renderImage(i, b.getWidth() / w), 0, 0, b.getWidth(), b.getHeight(), null); } catch (java.io.IOException e) { throw new RuntimeException(e); } finally { g.dispose(); }
        }
    }
}
