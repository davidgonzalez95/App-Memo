package com.memo.tarjetas;

import java.io.ByteArrayOutputStream;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Saca el texto de un PDF sin librerías: sigue el árbol de páginas, descomprime los contenidos
 * (FlateDecode), lee las fuentes con su ToUnicode y junta lo que pintan Tj/TJ en líneas.
 * Sirve para PDF con texto (Word, webs, libros digitales). Un PDF escaneado no tiene texto: devuelve "".
 */
public class PdfTexto {

    // ------------------------------------------------------------------ objetos PDF

    static final class Ref { final int n; Ref(int n) { this.n = n; } }
    static final class Nombre { final String s; Nombre(String s) { this.s = s; } public String toString() { return s; } }
    static final class Cadena { final byte[] b; Cadena(byte[] b) { this.b = b; } }
    static final class Op { final String s; Op(String s) { this.s = s; } }

    final byte[] pdf;
    final Map<Integer, Object> objetos = new HashMap<>();
    final Map<Integer, byte[]> flujos = new HashMap<>();   // datos ya descomprimidos

    PdfTexto(byte[] pdf) { this.pdf = pdf; }

    public static String extrae(byte[] pdf, int maxCaracteres) {
        try {
            PdfTexto p = new PdfTexto(pdf);
            p.leeObjetos();
            return p.texto(maxCaracteres);
        } catch (Throwable e) {
            android.util.Log.e("Memo", "pdf", e);
            return "";
        }
    }

    /** Busca "n g obj … endobj" en todo el fichero (sin fiarse de la tabla xref) y abre los ObjStm. */
    void leeObjetos() {
        String s = new String(pdf, java.nio.charset.StandardCharsets.ISO_8859_1);
        Matcher m = Pattern.compile("(?<![0-9])(\\d+)\\s+(\\d+)\\s+obj\\b").matcher(s);
        List<int[]> pos = new ArrayList<>();
        while (m.find()) pos.add(new int[]{Integer.parseInt(m.group(1)), m.end()});
        for (int k = 0; k < pos.size(); k++) {
            int n = pos.get(k)[0], ini = pos.get(k)[1];
            try {
                Lector l = new Lector(pdf, ini, pdf.length);
                Object o = l.objeto();
                l.blancos();
                if (o instanceof Map && l.empieza("stream")) {
                    l.i += 6;
                    if (l.i < pdf.length && pdf[l.i] == '\r') l.i++;
                    if (l.i < pdf.length && pdf[l.i] == '\n') l.i++;
                    @SuppressWarnings("unchecked") Map<String, Object> d = (Map<String, Object>) o;
                    Object lon = d.get("Length");
                    int len = lon instanceof Number ? ((Number) lon).intValue() : -1;
                    int fin;
                    if (len >= 0 && l.i + len <= pdf.length && new String(pdf, l.i + len, Math.min(20, pdf.length - l.i - len), "ISO-8859-1").contains("endstream")) fin = l.i + len;
                    else { int e = s.indexOf("endstream", l.i); fin = e < 0 ? pdf.length : e; }
                    byte[] datos = java.util.Arrays.copyOfRange(pdf, l.i, fin);
                    objetos.put(n, o);
                    flujos.put(n, decodifica(d, datos));
                } else objetos.put(n, o);
            } catch (Exception e) { /* objeto roto: se salta */ }
        }
        // Objetos comprimidos dentro de /Type /ObjStm (PDF 1.5+).
        for (Integer n : new ArrayList<>(objetos.keySet())) {
            Object o = objetos.get(n);
            if (!(o instanceof Map) || !"ObjStm".equals(String.valueOf(((Map<?, ?>) o).get("Type")))) continue;
            byte[] b = flujos.get(n);
            if (b == null) continue;
            try {
                Map<?, ?> d = (Map<?, ?>) o;
                int cuantos = ((Number) d.get("N")).intValue(), primero = ((Number) d.get("First")).intValue();
                Lector cab = new Lector(b, 0, primero);
                int[] nums = new int[cuantos], offs = new int[cuantos];
                for (int i = 0; i < cuantos; i++) { nums[i] = ((Number) cab.objeto()).intValue(); offs[i] = ((Number) cab.objeto()).intValue(); }
                for (int i = 0; i < cuantos; i++) {
                    if (objetos.containsKey(nums[i])) continue;
                    try { objetos.put(nums[i], new Lector(b, primero + offs[i], b.length).objeto()); } catch (Exception e) { /* nada */ }
                }
            } catch (Exception e) { /* nada */ }
        }
    }

    /** Aplica la cadena de filtros (FlateDecode, ASCII85Decode, ASCIIHexDecode); null si hay otro (imágenes…). */
    static byte[] decodifica(Map<String, Object> d, byte[] datos) {
        Object f = d.get("Filter");
        List<String> filtros = new ArrayList<>();
        if (f instanceof List) for (Object x : (List<?>) f) filtros.add(String.valueOf(x));
        else if (f != null) filtros.add(String.valueOf(f));
        for (String filtro : filtros) {
            if (datos == null) return null;
            if (filtro.equals("FlateDecode") || filtro.equals("Fl")) datos = inflate(datos);
            else if (filtro.equals("ASCII85Decode") || filtro.equals("A85")) datos = a85(datos);
            else if (filtro.equals("ASCIIHexDecode") || filtro.equals("AHx")) datos = hex(datos);
            else return null;
        }
        return datos;
    }

    static byte[] inflate(byte[] datos) {
        try {
            java.util.zip.Inflater inf = new java.util.zip.Inflater();
            inf.setInput(datos);
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            while (!inf.finished()) {
                int n = inf.inflate(buf);
                if (n == 0) { if (inf.needsInput() || inf.needsDictionary()) break; }
                o.write(buf, 0, n);
                if (o.size() > 40 * 1024 * 1024) break;
            }
            inf.end();
            return o.toByteArray();
        } catch (Exception e) { return null; }
    }

    static byte[] a85(byte[] in) {
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        long v = 0;
        int n = 0;
        for (int i = 0; i < in.length; i++) {
            int c = in[i] & 0xFF;
            if (c == '~') break;
            if (c == 'z' && n == 0) { o.write(0); o.write(0); o.write(0); o.write(0); continue; }
            if (c < '!' || c > 'u') continue;
            v = v * 85 + (c - '!');
            if (++n == 5) { for (int k = 3; k >= 0; k--) o.write((int) (v >> (8 * k)) & 0xFF); v = 0; n = 0; }
        }
        if (n > 1) {
            for (int k = n; k < 5; k++) v = v * 85 + 84;
            for (int k = 3; k >= 5 - n; k--) o.write((int) (v >> (8 * k)) & 0xFF);
        }
        return o.toByteArray();
    }

    static byte[] hex(byte[] in) {
        StringBuilder h = new StringBuilder();
        for (byte x : in) { if (x == '>') break; if (Character.digit((char) x, 16) >= 0) h.append((char) x); }
        if (h.length() % 2 == 1) h.append('0');
        byte[] r = new byte[h.length() / 2];
        for (int k = 0; k < r.length; k++) r[k] = (byte) Integer.parseInt(h.substring(2 * k, 2 * k + 2), 16);
        return r;
    }

    Object resuelve(Object o) {
        int vueltas = 0;
        while (o instanceof Ref && vueltas++ < 10) o = objetos.get(((Ref) o).n);
        return o;
    }

    @SuppressWarnings("unchecked")
    Map<String, Object> dic(Object o) { o = resuelve(o); return o instanceof Map ? (Map<String, Object>) o : null; }

    // ------------------------------------------------------------------ páginas y texto

    String texto(int max) {
        List<Map<String, Object>> paginas = new ArrayList<>();
        Map<String, Object> raiz = null;
        for (Object o : objetos.values())
            if (o instanceof Map && "Pages".equals(String.valueOf(((Map<?, ?>) o).get("Type"))) && ((Map<?, ?>) o).get("Parent") == null) { raiz = dic(o); break; }
        if (raiz != null) recorre(raiz, paginas, null, 0);
        if (paginas.isEmpty()) for (Object o : objetos.values())
            if (o instanceof Map && "Page".equals(String.valueOf(((Map<?, ?>) o).get("Type")))) paginas.add(dic(o));
        StringBuilder sb = new StringBuilder();
        for (Map<String, Object> pg : paginas) {
            if (sb.length() > max) break;
            Map<String, Object> res = dic(pg.get("Resources"));
            if (res == null) res = dic(pg.get("_Res"));
            Map<String, Fuente> fuentes = fuentes(res);
            Object c = resuelve(pg.get("Contents"));
            ByteArrayOutputStream todo = new ByteArrayOutputStream();
            List<Object> partes = new ArrayList<>();
            if (c instanceof List) partes.addAll((List<?>) c); else partes.add(pg.get("Contents"));
            for (Object p : partes) {
                if (!(p instanceof Ref)) continue;
                byte[] b = flujos.get(((Ref) p).n);
                if (b != null) { todo.write(b, 0, b.length); todo.write('\n'); }
            }
            String t = contenido(todo.toByteArray(), fuentes).trim();
            if (!t.isEmpty()) { if (sb.length() > 0) sb.append("\n\n"); sb.append(t); }
        }
        String r = sb.toString().replaceAll("[ \\t]+\\n", "\n").replaceAll("\\n{3,}", "\n\n");
        // Guiones de final de línea: "Woh-\nnung" → "Wohnung".
        r = r.replaceAll("(\\p{Ll})-\\n(\\p{Ll})", "$1$2");
        return r.length() > max ? r.substring(0, max) : r;
    }

    void recorre(Map<String, Object> nodo, List<Map<String, Object>> out, Object resHeredado, int prof) {
        if (nodo == null || prof > 30 || out.size() > 2000) return;
        Object res = nodo.get("Resources") != null ? nodo.get("Resources") : resHeredado;
        if ("Page".equals(String.valueOf(nodo.get("Type")))) {
            if (nodo.get("Resources") == null && res != null) nodo.put("_Res", res);
            out.add(nodo);
            return;
        }
        Object kids = resuelve(nodo.get("Kids"));
        if (kids instanceof List) for (Object k : (List<?>) kids) recorre(dic(k), out, res, prof + 1);
    }

    // ------------------------------------------------------------------ fuentes

    static final class Fuente {
        final Map<Integer, String> mapa = new HashMap<>();
        int bytes = 1;
        boolean conMapa;
    }

    final Map<Integer, Fuente> cacheFuentes = new HashMap<>();

    Map<String, Fuente> fuentes(Map<String, Object> res) {
        Map<String, Fuente> r = new HashMap<>();
        if (res == null) return r;
        Map<String, Object> fs = dic(res.get("Font"));
        if (fs == null) return r;
        for (Map.Entry<String, Object> e : fs.entrySet()) {
            Object ref = e.getValue();
            Integer clave = ref instanceof Ref ? ((Ref) ref).n : null;
            Fuente f = clave != null ? cacheFuentes.get(clave) : null;
            if (f == null) {
                f = new Fuente();
                Map<String, Object> d = dic(ref);
                if (d != null) {
                    String sub = String.valueOf(d.get("Subtype"));
                    if (sub.equals("Type0")) f.bytes = 2;
                    Object tu = d.get("ToUnicode");
                    if (tu instanceof Ref && flujos.get(((Ref) tu).n) != null) { cmap(flujos.get(((Ref) tu).n), f); f.conMapa = true; }
                    if (!f.conMapa && f.bytes == 1) diferencias(d, f);
                }
                if (clave != null) cacheFuentes.put(clave, f);
            }
            r.put(e.getKey(), f);
        }
        return r;
    }

    /** /Encoding /Differences: nombres de glifo habituales en alemán (adieresis…). */
    void diferencias(Map<String, Object> d, Fuente f) {
        Map<String, Object> enc = dic(d.get("Encoding"));
        if (enc == null) return;
        Object dif = resuelve(enc.get("Differences"));
        if (!(dif instanceof List)) return;
        int code = 0;
        for (Object o : (List<?>) dif) {
            if (o instanceof Number) code = ((Number) o).intValue();
            else if (o instanceof Nombre) {
                String u = GLIFOS.get(o.toString());
                if (u != null) f.mapa.put(code, u);
                code++;
            }
        }
    }

    static final Map<String, String> GLIFOS = new HashMap<>();
    static {
        String[][] g = {{"adieresis", "ä"}, {"odieresis", "ö"}, {"udieresis", "ü"}, {"Adieresis", "Ä"}, {"Odieresis", "Ö"}, {"Udieresis", "Ü"},
                {"germandbls", "ß"}, {"quotedblbase", "„"}, {"quotedblleft", "“"}, {"quotedblright", "”"}, {"endash", "–"}, {"emdash", "—"},
                {"eacute", "é"}, {"egrave", "è"}, {"aacute", "á"}, {"iacute", "í"}, {"oacute", "ó"}, {"uacute", "ú"}, {"ntilde", "ñ"},
                {"quoteright", "’"}, {"quoteleft", "‘"}, {"bullet", "•"}, {"ellipsis", "…"}, {"fi", "fi"}, {"fl", "fl"}, {"space", " "}};
        for (String[] x : g) GLIFOS.put(x[0], x[1]);
    }

    /** ToUnicode: codespacerange (1 o 2 bytes), bfchar y bfrange. */
    static void cmap(byte[] b, Fuente f) {
        String s = new String(b, java.nio.charset.StandardCharsets.ISO_8859_1);
        Matcher cs = Pattern.compile("begincodespacerange\\s*<([0-9A-Fa-f]+)>").matcher(s);
        if (cs.find()) f.bytes = Math.max(1, cs.group(1).length() / 2);
        Matcher bl = Pattern.compile("beginbfchar(.*?)endbfchar", Pattern.DOTALL).matcher(s);
        while (bl.find()) {
            Matcher m = Pattern.compile("<([0-9A-Fa-f]+)>\\s*<([0-9A-Fa-f]*)>").matcher(bl.group(1));
            while (m.find()) f.mapa.put(Integer.parseInt(m.group(1), 16), utf16(m.group(2)));
        }
        Matcher br = Pattern.compile("beginbfrange(.*?)endbfrange", Pattern.DOTALL).matcher(s);
        while (br.find()) {
            Matcher m = Pattern.compile("<([0-9A-Fa-f]+)>\\s*<([0-9A-Fa-f]+)>\\s*(<[0-9A-Fa-f]*>|\\[[^\\]]*\\])").matcher(br.group(1));
            while (m.find()) {
                int a = Integer.parseInt(m.group(1), 16), z = Integer.parseInt(m.group(2), 16);
                if (z - a > 65535) continue;
                String dst = m.group(3);
                if (dst.startsWith("[")) {
                    Matcher h = Pattern.compile("<([0-9A-Fa-f]*)>").matcher(dst);
                    int c = a;
                    while (h.find() && c <= z) f.mapa.put(c++, utf16(h.group(1)));
                } else {
                    String hex = dst.substring(1, dst.length() - 1);
                    if (hex.isEmpty()) continue;
                    String base = utf16(hex);
                    for (int c = a; c <= z; c++) {
                        int last = base.charAt(base.length() - 1) + (c - a);
                        f.mapa.put(c, base.substring(0, base.length() - 1) + (char) last);
                    }
                }
            }
        }
    }

    static String utf16(String hex) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i + 4 <= hex.length(); i += 4) sb.append((char) Integer.parseInt(hex.substring(i, i + 4), 16));
        if (hex.length() == 2) sb.append((char) Integer.parseInt(hex, 16));
        return sb.toString();
    }

    static String decodifica(Cadena c, Fuente f) {
        StringBuilder sb = new StringBuilder();
        byte[] b = c.b;
        int paso = f == null ? 1 : f.bytes;
        for (int i = 0; i + paso <= b.length; i += paso) {
            int code = paso == 2 ? ((b[i] & 0xFF) << 8) | (b[i + 1] & 0xFF) : b[i] & 0xFF;
            String u = f == null ? null : f.mapa.get(code);
            if (u != null) sb.append(u);
            else if (paso == 1 && (f == null || !f.conMapa)) sb.append(winAnsi(code));
        }
        return sb.toString();
    }

    static char winAnsi(int c) {
        switch (c) {
            case 0x84: return '„'; case 0x93: return '“'; case 0x94: return '”'; case 0x96: return '–'; case 0x97: return '—';
            case 0x91: return '‘'; case 0x92: return '’'; case 0x85: return '…'; case 0x95: return '•';
            default: return c < 32 ? ' ' : (char) c;
        }
    }

    // ------------------------------------------------------------------ contenido de la página

    String contenido(byte[] b, Map<String, Fuente> fuentes) {
        StringBuilder sb = new StringBuilder();
        Lector l = new Lector(b, 0, b.length);
        List<Object> pila = new ArrayList<>();
        Fuente f = null;
        float y = Float.NaN, tl = 0;
        while (true) {
            Object o;
            try { o = l.objetoOp(); } catch (Exception e) { break; }
            if (o == null) break;
            if (!(o instanceof Op)) { pila.add(o); if (pila.size() > 64) pila.remove(0); continue; }
            String op = ((Op) o).s;
            switch (op) {
                case "Tf":
                    if (pila.size() >= 2 && pila.get(pila.size() - 2) instanceof Nombre) f = fuentes.get(pila.get(pila.size() - 2).toString());
                    break;
                case "TL": if (!pila.isEmpty() && pila.get(pila.size() - 1) instanceof Number) tl = ((Number) pila.get(pila.size() - 1)).floatValue(); break;
                case "Td": case "TD": {
                    float dy = pila.size() >= 1 && pila.get(pila.size() - 1) instanceof Number ? ((Number) pila.get(pila.size() - 1)).floatValue() : 0;
                    if (Math.abs(dy) > 0.5f) salto(sb); else espacio(sb);
                    if (!Float.isNaN(y)) y += dy;
                    break;
                }
                case "Tm": {
                    float ny = pila.size() >= 1 && pila.get(pila.size() - 1) instanceof Number ? ((Number) pila.get(pila.size() - 1)).floatValue() : 0;
                    if (Float.isNaN(y) || Math.abs(ny - y) > 0.5f) salto(sb); else espacio(sb);
                    y = ny;
                    break;
                }
                case "T*": salto(sb); break;
                case "'": case "\"": salto(sb); // y pinta como Tj
                case "Tj":
                    if (!pila.isEmpty() && pila.get(pila.size() - 1) instanceof Cadena) sb.append(decodifica((Cadena) pila.get(pila.size() - 1), f));
                    break;
                case "TJ":
                    if (!pila.isEmpty() && pila.get(pila.size() - 1) instanceof List)
                        for (Object x : (List<?>) pila.get(pila.size() - 1)) {
                            if (x instanceof Cadena) sb.append(decodifica((Cadena) x, f));
                            else if (x instanceof Number && ((Number) x).floatValue() < -180) espacio(sb);
                        }
                    break;
                case "ET": espacio(sb); break;
            }
            pila.clear();
        }
        return sb.toString();
    }

    static void salto(StringBuilder sb) { if (sb.length() > 0 && sb.charAt(sb.length() - 1) != '\n') { while (sb.length() > 0 && sb.charAt(sb.length() - 1) == ' ') sb.setLength(sb.length() - 1); sb.append('\n'); } }
    static void espacio(StringBuilder sb) { if (sb.length() > 0 && " \n".indexOf(sb.charAt(sb.length() - 1)) < 0) sb.append(' '); }

    // ------------------------------------------------------------------ lector de objetos

    static final class Lector {
        final byte[] b;
        int i;
        final int fin;
        Lector(byte[] b, int i, int fin) { this.b = b; this.i = i; this.fin = Math.min(fin, b.length); }

        boolean blanco(int c) { return c == ' ' || c == '\n' || c == '\r' || c == '\t' || c == '\f' || c == 0; }
        boolean delim(int c) { return c == '(' || c == ')' || c == '<' || c == '>' || c == '[' || c == ']' || c == '{' || c == '}' || c == '/' || c == '%'; }

        void blancos() {
            while (i < fin) {
                int c = b[i] & 0xFF;
                if (blanco(c)) i++;
                else if (c == '%') { while (i < fin && b[i] != '\n' && b[i] != '\r') i++; }
                else break;
            }
        }

        boolean empieza(String s) {
            if (i + s.length() > fin) return false;
            for (int k = 0; k < s.length(); k++) if (b[i + k] != s.charAt(k)) return false;
            return true;
        }

        String palabra() {
            int a = i;
            while (i < fin && !blanco(b[i] & 0xFF) && !delim(b[i] & 0xFF)) i++;
            return new String(b, a, i - a, java.nio.charset.StandardCharsets.ISO_8859_1);
        }

        /** Un objeto de un fichero PDF (con referencias "n g R"). */
        Object objeto() {
            Object o = objetoOp();
            if (o instanceof Op) throw new IllegalStateException("op " + ((Op) o).s);
            return o;
        }

        /** Como objeto(), pero devuelve los operadores del contenido como Op; null al final. */
        Object objetoOp() {
            blancos();
            if (i >= fin) return null;
            int c = b[i] & 0xFF;
            if (c == '/') { i++; return new Nombre(nombre(palabra())); }
            if (c == '(') return literal();
            if (c == '<') {
                if (i + 1 < fin && b[i + 1] == '<') {
                    i += 2;
                    Map<String, Object> d = new HashMap<>();
                    while (true) {
                        blancos();
                        if (i >= fin) break;
                        if (b[i] == '>' && i + 1 < fin && b[i + 1] == '>') { i += 2; break; }
                        Object k = objetoOp();
                        if (!(k instanceof Nombre)) { if (k == null) break; continue; }
                        Object v = objetoOp();
                        d.put(k.toString(), v);
                    }
                    return d;
                }
                i++;
                StringBuilder h = new StringBuilder();
                while (i < fin && b[i] != '>') { char ch = (char) b[i++]; if (Character.digit(ch, 16) >= 0) h.append(ch); }
                i++;
                if (h.length() % 2 == 1) h.append('0');
                byte[] r = new byte[h.length() / 2];
                for (int k = 0; k < r.length; k++) r[k] = (byte) Integer.parseInt(h.substring(2 * k, 2 * k + 2), 16);
                return new Cadena(r);
            }
            if (c == '[') {
                i++;
                List<Object> l = new ArrayList<>();
                while (true) {
                    blancos();
                    if (i >= fin) break;
                    if (b[i] == ']') { i++; break; }
                    Object x = objetoOp();
                    if (x == null) break;
                    l.add(x);
                }
                return l;
            }
            if (c == ']' || c == '>' || c == ')' || c == '{' || c == '}') { i++; return new Op(String.valueOf((char) c)); }
            String w = palabra();
            if (w.isEmpty()) { i++; return new Op(""); }
            char w0 = w.charAt(0);
            if (Character.isDigit(w0) || w0 == '-' || w0 == '+' || w0 == '.') {
                try {
                    Number n = w.contains(".") ? (Number) Float.parseFloat(w) : (Number) Long.parseLong(w);
                    // ¿Referencia "n g R"?
                    if (n instanceof Long) {
                        int guarda = i;
                        blancos();
                        String g = palabra();
                        if (!g.isEmpty() && g.matches("\\d+")) {
                            blancos();
                            if (i < fin && b[i] == 'R' && (i + 1 >= fin || blanco(b[i + 1] & 0xFF) || delim(b[i + 1] & 0xFF))) { i++; return new Ref(n.intValue()); }
                        }
                        i = guarda;
                    }
                    return n;
                } catch (NumberFormatException e) { return new Op(w); }
            }
            if (w.equals("true")) return Boolean.TRUE;
            if (w.equals("false")) return Boolean.FALSE;
            if (w.equals("null")) return null;
            if (w.equals("BI")) {   // imagen en línea: se salta hasta EI
                while (i + 2 < fin && !(b[i] == 'E' && b[i + 1] == 'I' && blanco(b[i + 2] & 0xFF))) i++;
                i += 2;
                return new Op("EI");
            }
            return new Op(w);
        }

        static String nombre(String s) {
            if (s.indexOf('#') < 0) return s;
            StringBuilder r = new StringBuilder();
            for (int k = 0; k < s.length(); k++) {
                if (s.charAt(k) == '#' && k + 3 <= s.length()) {
                    try { r.append((char) Integer.parseInt(s.substring(k + 1, k + 3), 16)); k += 2; continue; } catch (Exception e) { /* tal cual */ }
                }
                r.append(s.charAt(k));
            }
            return r.toString();
        }

        Cadena literal() {
            i++;
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            int nivel = 1;
            while (i < fin) {
                int c = b[i++] & 0xFF;
                if (c == '\\' && i < fin) {
                    int e = b[i++] & 0xFF;
                    switch (e) {
                        case 'n': o.write('\n'); break;
                        case 'r': o.write('\r'); break;
                        case 't': o.write('\t'); break;
                        case 'b': o.write('\b'); break;
                        case 'f': o.write('\f'); break;
                        case '\r': if (i < fin && b[i] == '\n') i++; break;
                        case '\n': break;
                        default:
                            if (e >= '0' && e <= '7') {
                                int v = e - '0';
                                for (int k = 0; k < 2 && i < fin && b[i] >= '0' && b[i] <= '7'; k++) v = v * 8 + (b[i++] - '0');
                                o.write(v & 0xFF);
                            } else o.write(e);
                    }
                } else if (c == '(') { nivel++; o.write(c); }
                else if (c == ')') { if (--nivel == 0) break; o.write(c); }
                else o.write(c);
            }
            return new Cadena(o.toByteArray());
        }
    }
}
