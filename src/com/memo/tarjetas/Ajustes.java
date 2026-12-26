package com.memo.tarjetas;

import android.content.Context;
import android.content.SharedPreferences;

/** Ajustes de la app. Todos se aplican de verdad al estudiar. */
public class Ajustes {
    private final SharedPreferences p;

    public Ajustes(Context c) { p = c.getSharedPreferences("memo", Context.MODE_PRIVATE); }

    public int nuevasDia() { return p.getInt("nuevas", 20); }
    public int repasosDia() { return p.getInt("repasos", 200); }
    public int[] pasosAprender() { return pasos(p.getString("pasos", "1 10")); }
    public int[] pasosReaprender() { return pasos(p.getString("pasosRe", "10")); }
    public String pasosTexto() { return p.getString("pasos", "1 10"); }
    public int intervaloGraduar() { return Math.max(1, p.getInt("graduar", 1)); }
    public int intervaloFacil() { return Math.max(1, p.getInt("facil", 4)); }
    public int facilidadInicial() { return 2500; }
    public int horaCorte() { return Math.max(0, Math.min(23, p.getInt("corte", 4))); }
    public boolean audioAuto() { return p.getBoolean("audioAuto", true); }
    public boolean vozMovil() { return p.getBoolean("voz", true); }
    public boolean pluralesEnteros() { return p.getBoolean("plurales", true); }
    public int tamano() { return p.getInt("tamano", 1); } // 0 pequeno, 1 normal, 2 grande
    public boolean imagenesAuto() { return p.getBoolean("imgAuto", true); }
    public boolean mostrarImagenes() { return p.getBoolean("imagenes", true); }
    public long ultimoDesentierro() { return p.getLong("desentierro", 0); }

    public void desenterrado(long d) { p.edit().putLong("desentierro", d).apply(); }
    public void pon(String k, int v) { p.edit().putInt(k, v).apply(); }
    public void pon(String k, boolean v) { p.edit().putBoolean(k, v).apply(); }
    public void pon(String k, String v) { p.edit().putString(k, v).apply(); }
    public String texto(String k, String def) { return p.getString(k, def); }
    public boolean tiene(String k) { return p.contains(k); }
    public void quita(String k) { p.edit().remove(k).apply(); }
    public int entero(String k, int def) { return p.getInt(k, def); }
    public boolean si(String k, boolean def) { return p.getBoolean(k, def); }

    static int[] pasos(String s) {
        String[] t = s.trim().split("[\\s,]+");
        java.util.List<Integer> r = new java.util.ArrayList<>();
        for (String x : t) {
            try {
                double v = Double.parseDouble(x.replace("m", ""));
                if (v > 0) r.add((int) Math.max(1, Math.round(v)));
            } catch (Exception e) { /* se ignora */ }
        }
        if (r.isEmpty()) r.add(10);
        int[] a = new int[r.size()];
        for (int i = 0; i < a.length; i++) a[i] = r.get(i);
        return a;
    }
}
