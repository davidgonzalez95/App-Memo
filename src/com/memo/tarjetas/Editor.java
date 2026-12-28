package com.memo.tarjetas;

import android.app.Activity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import java.util.ArrayList;
import java.util.List;

/** Editar una nota existente o crear una nueva, campo a campo. */
public class Editor {

    public static void abre(final Activity a, final long nid, final Runnable hecho) {
        final Col col = Col.get(a);
        Col.Model m = col.modelos.get(col.modeloDe(nid));
        final String[] campos = col.campos(nid);
        final Hoja h = new Hoja(a, "Editar nota");
        final List<EditText> es = campos(a, h, m, campos);
        LinearLayout f = UI.fila(a);
        TextView img = UI.boton(a, "Imagen", false);
        img.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                h.cierra();
                String p = Texto.plano(campos[0]);
                String[] s = Texto.sustantivo(p);
                Imagenes.abre(a, nid, s != null ? s[1] : p, new Imagenes.Hecho() { @Override public void listo() { hecho.run(); } });
            }
        });
        f.addView(img, UI.lpPeso(1));
        TextView borrar = UI.boton(a, "Borrar", false);
        borrar.setTextColor(UI.ROJO);
        borrar.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                h.cierra();
                Hoja.confirma(a, "¿Borrar esta nota?", "Se borran también sus tarjetas y no se puede deshacer.", "Borrar", true, new Runnable() {
                    @Override public void run() { col.borraNota(nid); hecho.run(); }
                });
            }
        });
        LinearLayout.LayoutParams lb = UI.lpPeso(1);
        lb.leftMargin = UI.dp(a, 8);
        f.addView(borrar, lb);
        h.anade(f);
        UI.margen(f, a, 0, 6, 0, 0);
        ((LinearLayout.LayoutParams) f.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        TextView vista = UI.boton(a, "Vista previa", false);
        vista.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                String[] tmp = campos.clone();
                for (int i = 0; i < es.size() && i < tmp.length; i++) tmp[i] = aHtml(es.get(i).getText().toString(), tmp[i]);
                StudyActivity.VISTA_CAMPOS = tmp;
                a.startActivity(new android.content.Intent(a, StudyActivity.class).putExtra("vista", nid));
            }
        });
        for (TextView x : new TextView[]{vista, img, borrar}) { x.setSingleLine(true); x.setTextSize(14); x.setPadding(UI.dp(a, 4), x.getPaddingTop(), UI.dp(a, 4), x.getPaddingBottom()); }
        LinearLayout.LayoutParams lv = UI.lpPeso(1);
        lv.rightMargin = UI.dp(a, 8);
        f.addView(vista, 0, lv);
        LinearLayout pie = UI.fila(a);
        TextView cancelar = UI.boton(a, "Cancelar", false);
        cancelar.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { h.cierra(); } });
        pie.addView(cancelar, UI.lpPeso(1));
        TextView g = UI.boton(a, "Guardar", true);
        g.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                // Sobre la nota como está ahora: mientras se escribía, Memo puede haberle puesto la foto.
                String[] ya = col.campos(nid);
                for (int i = 0; i < es.size() && i < campos.length && i < ya.length; i++) {
                    String t = es.get(i).getText().toString();
                    if (!t.trim().equals(aTexto(campos[i]))) ya[i] = aHtml(t, ya[i]);
                }
                col.guardaCampos(nid, ya);
                h.cierra();
                hecho.run();
            }
        });
        LinearLayout.LayoutParams lg = UI.lpPeso(1);
        lg.leftMargin = UI.dp(a, 8);
        pie.addView(g, lg);
        h.anade(pie);
        UI.margen(pie, a, 0, 8, 0, 0);
        ((LinearLayout.LayoutParams) pie.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.muestra();
    }

    public interface MazoHecho { void listo(Col.Deck d); }

    /** Pide el nombre y, si hay mazos, dentro de cual va. */
    public static void nuevoMazo(final Activity a, final MazoHecho al) {
        final Col col = Col.get(a);
        Hoja.pide(a, "Nuevo mazo", "Por ejemplo: Wortschatz B2, Verbos, Viaje a Berlín.", "", false, new Hoja.Valor() {
            @Override public void listo(final String nombre) {
                if (nombre.trim().isEmpty()) return;
                Hoja h = new Hoja(a, "¿Dónde lo pongo?");
                h.opcion("Como mazo principal", null, new Runnable() { @Override public void run() { crea(a, nombre.trim(), al); } });
                for (final Col.Deck d : col.hojasOrdenadas().values()) {
                    if (col.oculto(d)) continue;
                    StringBuilder sang = new StringBuilder("Dentro de ");
                    h.opcion(sang + col.nombreLargo(d), null, new Runnable() {
                        @Override public void run() { crea(a, d.name + "::" + nombre.trim().replace("::", " "), al); }
                    });
                }
                h.muestra();
            }
        });
    }

    static void crea(Activity a, String nombre, MazoHecho al) {
        Col col = Col.get(a);
        long id = col.creaMazo(nombre);
        if (id == 0 || col.mazos.get(id) == null) { Toast.makeText(a, "No se pudo crear el mazo.", Toast.LENGTH_LONG).show(); return; }
        col.cuenta();
        al.listo(col.mazos.get(id));
    }

    /** Formatos de nota que de verdad se usan, sin repetir los que tienen los mismos campos. */
    static List<Col.Model> formatos(Col col) {
        java.util.Map<Long, Integer> uso = new java.util.HashMap<>();
        try (android.database.Cursor c = col.db.rawQuery("SELECT mid, count() FROM notes GROUP BY mid", null)) {
            while (c.moveToNext()) uso.put(c.getLong(0), c.getInt(1));
        }
        List<Col.Model> todos = new ArrayList<>(col.modelos.values());
        final java.util.Map<Long, Integer> u = uso;
        java.util.Collections.sort(todos, new java.util.Comparator<Col.Model>() {
            @Override public int compare(Col.Model x, Col.Model y) { return n(u, y.id) - n(u, x.id); }
        });
        List<Col.Model> r = new ArrayList<>();
        java.util.Set<String> vistos = new java.util.HashSet<>();
        for (Col.Model m : todos) {
            if (n(u, m.id) == 0 && !r.isEmpty()) continue;
            if (vistos.add(m.campos.toString() + m.cloze)) r.add(m);
        }
        return r;
    }

    static int n(java.util.Map<Long, Integer> u, long id) { Integer v = u.get(id); return v == null ? 0 : v; }

    /** Nombre que se entiende: por sus campos, no por el nombre interno (VERBEN_2...). */
    static String nombreFormato(Col.Model m) {
        if (m.cloze) return "Huecos para rellenar";
        if (m.campos.size() == 2) return m.campos.get(0) + " → " + m.campos.get(1);
        StringBuilder sb = new StringBuilder();
        for (String c : m.campos) { if (sb.length() > 0) sb.append(" · "); sb.append(c); }
        return sb.toString();
    }

    public static void nueva(final Activity a, final Col.Deck mazo, final Runnable hecho) {
        final Col col = Col.get(a);
        final List<Col.Model> ms = formatos(col);
        if (ms.isEmpty() || mazo == null) { Toast.makeText(a, "Primero importa tu colección.", Toast.LENGTH_LONG).show(); return; }
        // Por defecto, el tipo de nota que mas se usa en ese mazo.
        Col.Model def = col.primerModelo();
        try (android.database.Cursor c = col.db.rawQuery("SELECT n.mid, count() k FROM notes n JOIN cards c ON c.nid=n.id WHERE c.did IN "
                + Col.enLista(col.idsSubarbol(mazo)) + " GROUP BY n.mid ORDER BY k DESC LIMIT 1", null)) {
            if (c.moveToFirst() && col.modelos.containsKey(c.getLong(0))) def = col.modelos.get(c.getLong(0));
        }
        // Si el mas usado tiene un gemelo con los mismos campos, se usa el de la lista.
        boolean esta = false;
        for (Col.Model x : ms) if (x == def) esta = true;
        if (!esta) for (Col.Model x : ms) if (x.campos.equals(def.campos) && x.cloze == def.cloze) { def = x; break; }
        formulario(a, mazo, def, ms, hecho);
    }

    static void formulario(final Activity a, final Col.Deck mazo, final Col.Model m, final List<Col.Model> ms, final Runnable hecho) {
        final Col col = Col.get(a);
        final Hoja h = new Hoja(a, "Nueva tarjeta");
        TextView lD = UI.texto(a, "Se guarda en el mazo", 12.5f, UI.GRIS);
        h.anade(lD);
        UI.margen(lD, a, 2, 0, 0, 4);
        TextView chD = UI.chip(a, col.nombreLargo(mazo) + "  ▾", true);
        UI.pulsable(chD);
        h.anade(chD);
        UI.margen(chD, a, 0, 0, 0, 6);
        TextView chM = UI.chip(a, nombreFormato(m) + "  ▾", false);
        if (ms.size() > 1) {
            TextView lM = UI.texto(a, "Formato de la tarjeta", 12.5f, UI.GRIS);
            h.anade(lM);
            UI.margen(lM, a, 2, 6, 0, 4);
            UI.pulsable(chM);
            h.anade(chM);
            UI.margen(chM, a, 0, 0, 0, 6);
        }
        final List<EditText> es = campos(a, h, m, new String[m.campos.size()]);
        chM.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                h.cierra();
                Hoja e = new Hoja(a, "Formato de la tarjeta");
                for (final Col.Model x : ms) e.opcion(nombreFormato(x), null, new Runnable() {
                    @Override public void run() { formulario(a, mazo, x, ms, hecho); }
                });
                e.muestra();
            }
        });
        chD.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                h.cierra();
                Hoja e = new Hoja(a, "Mazo");
                for (final Col.Deck d : col.hojasOrdenadas().values()) {
                    if (col.oculto(d)) continue;
                    e.opcion(col.nombreLargo(d), d.id == mazo.id ? "✓" : null, new Runnable() {
                        @Override public void run() { formulario(a, d, m, ms, hecho); }
                    });
                }
                e.opcion("+ Nuevo mazo", null, new Runnable() {
                    @Override public void run() {
                        nuevoMazo(a, new MazoHecho() { @Override public void listo(Col.Deck d) { hecho.run(); formulario(a, d, m, ms, hecho); } });
                    }
                });
                e.muestra();
            }
        });
        TextView g = UI.boton(a, "Añadir", true);
        g.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                String[] c = new String[m.campos.size()];
                for (int i = 0; i < c.length; i++) c[i] = aHtml(es.get(i).getText().toString(), "");
                if (Texto.plano(c[0]).isEmpty()) { Toast.makeText(a, "El primer campo no puede estar vacío.", Toast.LENGTH_SHORT).show(); return; }
                col.anadeNota(mazo.id, m, c);
                Toast.makeText(a, "Añadida a " + col.nombre(mazo), Toast.LENGTH_SHORT).show();
                for (EditText e : es) e.setText("");
                es.get(0).requestFocus();
                hecho.run();
            }
        });
        h.anade(g);
        UI.margen(g, a, 0, 10, 0, 0);
        ((LinearLayout.LayoutParams) g.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.muestra();
    }

    static List<EditText> campos(Activity a, Hoja h, Col.Model m, String[] valores) {
        List<EditText> es = new ArrayList<>();
        int n = m == null ? valores.length : Math.max(m.campos.size(), 0);
        for (int i = 0; i < n; i++) {
            String nombre = m == null ? "Campo " + (i + 1) : m.campos.get(i);
            TextView l = UI.texto(a, nombre, 12.5f, UI.GRIS);
            h.anade(l);
            UI.margen(l, a, 2, i == 0 ? 4 : 12, 0, 4);
            EditText e = UI.campo(a, "");
            e.setSingleLine(false);
            e.setMinLines(1);
            e.setMaxLines(5);
            String v = i < valores.length && valores[i] != null ? valores[i] : "";
            if (v.isEmpty() && m != null && m.campos.size() == 2 && !m.cloze)
                e.setHint(i == 0 ? "die Besprechung, -en" : "la reunión");
            e.setText(aTexto(v));
            h.anade(e);
            ((LinearLayout.LayoutParams) e.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
            if (v.contains("<img")) {
                TextView t = UI.texto(a, "Tiene imagen (se conserva)", 11.5f, UI.VERDE);
                h.anade(t);
                UI.margen(t, a, 2, 3, 0, 0);
            }
            es.add(e);
        }
        UI.margen(h.cuerpo.getChildAt(h.cuerpo.getChildCount() - 1), a, 0, 0, 0, 12);
        return es;
    }

    /** Lo que ve el usuario al editar: texto con saltos, sin etiquetas ni imagenes. */
    static String aTexto(String html) {
        String s = html.replaceAll("(?i)<br\\s*/?>", "\n").replaceAll("(?i)</div>\\s*<div[^>]*>", "\n")
                .replaceAll("(?i)<img[^>]*>", "").replaceAll("\\[sound:[^\\]]+\\]", "");
        s = s.replaceAll("<[^>]+>", "");
        return s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").trim();
    }

    /** Vuelve a HTML conservando las imagenes y sonidos que ya tenia el campo. */
    static String aHtml(String texto, String original) {
        String s = texto.trim().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>");
        // Si el texto no ha cambiado, se deja el original con su formato.
        if (original != null && aTexto(original).equals(texto.trim())) return original;
        StringBuilder extra = new StringBuilder();
        if (original != null) {
            java.util.regex.Matcher mt = java.util.regex.Pattern.compile("(?i)<img[^>]*>|\\[sound:[^\\]]+\\]").matcher(original);
            while (mt.find()) extra.append(mt.group());
        }
        return s + extra;
    }
}
