package android.text;

import android.text.style.*; import java.util.*; import java.util.regex.*;
/** HTML sencillo: b, i, u, s, br, p, div, font color, small, big y entidades. */
public class Html {
    static final Map<String, String> ENT = new HashMap<>();
    static { String[] e = {"amp", "&", "lt", "<", "gt", ">", "quot", "\"", "apos", "'", "nbsp", "\u00a0", "auml", "ä", "ouml", "ö", "uuml", "ü", "Auml", "Ä", "Ouml", "Ö", "Uuml", "Ü", "szlig", "ß", "aacute", "á", "eacute", "é", "iacute", "í", "oacute", "ó", "uacute", "ú", "ntilde", "ñ", "Ntilde", "Ñ", "iquest", "¿", "iexcl", "¡", "ndash", "–", "mdash", "—", "hellip", "…", "middot", "·", "laquo", "«", "raquo", "»", "bdquo", "„", "ldquo", "“", "rdquo", "”", "lsquo", "‘", "rsquo", "’", "rarr", "→", "euro", "€", "deg", "°"}; for (int i = 0; i < e.length; i += 2) ENT.put(e[i], e[i + 1]); }
    static String ent(String s) {
        Matcher m = Pattern.compile("&(#x?[0-9a-fA-F]+|\\w+);").matcher(s); StringBuffer b = new StringBuffer();
        while (m.find()) { String k = m.group(1), r = m.group(); if (k.startsWith("#")) try { r = new String(Character.toChars(k.startsWith("#x") || k.startsWith("#X") ? Integer.parseInt(k.substring(2), 16) : Integer.parseInt(k.substring(1)))); } catch (Exception e) { /* tal cual */ } else if (ENT.containsKey(k)) r = ENT.get(k); m.appendReplacement(b, Matcher.quoteReplacement(r)); }
        return m.appendTail(b).toString();
    }
    public static Spanned fromHtml(String h) {
        SpannableStringBuilder b = new SpannableStringBuilder(); Deque<Object[]> p = new ArrayDeque<>();
        Matcher m = Pattern.compile("<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>|([^<]+|<)", Pattern.DOTALL).matcher(h);
        while (m.find()) {
            if (m.group(4) != null) { String s = m.group(4).replaceAll("[ \\t\\r\\n]+", " "); if (s.startsWith(" ") && (b.length() == 0 || " \n".indexOf(b.charAt(b.length() - 1)) >= 0)) s = s.substring(1); b.append(ent(s)); continue; }
            if (m.group(2) == null) continue;
            String t = m.group(2).toLowerCase(Locale.ROOT);
            if (t.equals("br")) { b.append("\n"); continue; }
            if (t.equals("p") || t.equals("div") || t.equals("li")) { if (b.length() > 0 && b.charAt(b.length() - 1) != '\n') b.append(t.equals("p") ? "\n\n" : "\n"); if (t.equals("li") && m.group(1).isEmpty()) b.append("• "); continue; }
            if (m.group(1).isEmpty()) {
                Object o = t.equals("b") || t.equals("strong") ? new StyleSpan(1) : t.equals("i") || t.equals("em") ? new StyleSpan(2) : t.equals("u") ? new UnderlineSpan() : t.equals("s") || t.equals("strike") || t.equals("del") ? new StrikethroughSpan() : t.equals("small") ? new RelativeSizeSpan(.8f) : t.equals("big") ? new RelativeSizeSpan(1.25f) : null;
                if (t.equals("font")) { Matcher c = Pattern.compile("color=[\"']?(#[0-9a-fA-F]{6})").matcher(m.group(3)); if (c.find()) o = new ForegroundColorSpan(android.graphics.Color.parseColor(c.group(1))); }
                p.push(new Object[]{t, o, b.length()});
            } else for (Iterator<Object[]> i = p.iterator(); i.hasNext(); ) { Object[] x = i.next(); if (!x[0].equals(t)) continue; i.remove(); if (x[1] != null && b.length() > (Integer) x[2]) b.setSpan(x[1], (Integer) x[2], b.length(), 33); break; }
        }
        for (Object[] x : p) if (x[1] != null && b.length() > (Integer) x[2]) b.setSpan(x[1], (Integer) x[2], b.length(), 33);
        int n = b.length(); while (n > 0 && b.charAt(n - 1) == '\n') n--;
        return n == b.length() ? b : (Spanned) b.subSequence(0, n);
    }
}
