package com.memo.tarjetas;

import android.content.Context;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;

/** Piezas de interfaz compartidas: mismos colores y medidas que el diseno. */
public class UI {

    /** Nombre de la app, en un solo sitio. */
    public static final String APP = "Memo";

    public static int TINTA = Color.parseColor("#15161A");
    public static int GRIS = Color.parseColor("#6B6D75");
    public static int VERDE = Color.parseColor("#2E6B52");
    public static int VERDE_SUAVE = Color.parseColor("#EAF2ED");
    public static int VERDE_MARCA = Color.parseColor("#DCEAE2");   // pestaña abierta en el ordenador
    public static int VERDE_FONDO = Color.parseColor("#F4F7F5");
    public static int PIEDRA = Color.parseColor("#F2F1EE");
    public static int PAPEL = Color.parseColor("#F7F6F4");
    public static int LINEA = Color.parseColor("#E6E5E2");
    public static int BORDE = Color.parseColor("#DDDCD8");
    public static int BLANCO = Color.WHITE;

    public static boolean oscuro;
    /** Tema azul: azul intenso de la familia del logo con letras blancas (cuenta como oscuro). */
    public static boolean azul;
    /** Tema suizo (4): blanco y rojo de la bandera, con el gris de la piedra; los botones y la pestaña activa van en rojo. */
    public static boolean suizo;
    /** Color de los botones principales y de la pestaña activa: el verde de la app, o el rojo suizo. */
    public static int ACENTO;
    /** Colores de las graficas: los de Anki (azul nuevas, naranja aprendiendo, rojo reaprendiendo, verdes en repaso), afinados. */
    public static int G_NUEVA, G_APR, G_REAP, G_JOVEN, G_MADURA;
    /** Tamano del texto elegido en Ajustes (0 pequeno, 1 normal, 2 grande). */
    public static float ESCALA = 1f;

    /** Pone la paleta segun el ajuste (0 claro, 1 oscuro, 2 como el sistema, 3 azul, 4 suizo). */
    public static void aplicaTema(Context c) {
        int t = c.getSharedPreferences("memo", Context.MODE_PRIVATE).getInt("tema", 2);
        boolean sistema = (c.getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK) == android.content.res.Configuration.UI_MODE_NIGHT_YES;
        azul = t == 3;
        suizo = t == 4;
        oscuro = t == 1 || azul || (t == 2 && sistema);
        if (oscuro) {
            // Los mismos colores que las estadísticas de AnkiDroid.
            G_NUEVA = Color.parseColor("#6BAED6"); G_APR = Color.parseColor("#FD8D3C"); G_REAP = Color.parseColor("#FB6A4A");
            G_JOVEN = Color.parseColor("#74C476"); G_MADURA = Color.parseColor("#31A354");
        } else {
            G_NUEVA = Color.parseColor("#6BAED6"); G_APR = Color.parseColor("#FD8D3C"); G_REAP = Color.parseColor("#FB6A4A");
            G_JOVEN = Color.parseColor("#74C476"); G_MADURA = Color.parseColor("#31A354");
        }
        int tam = c.getSharedPreferences("memo", Context.MODE_PRIVATE).getInt("tamano", 1);
        ESCALA = tam <= 0 ? 1f : tam == 1 ? 1.15f : 1.3f;   // "Normal" es el antiguo "Grande"
        if (oscuro) {
            TINTA = Color.parseColor("#ECECEF"); GRIS = Color.parseColor("#9A9CA6"); VERDE = Color.parseColor("#4FAF84");
            VERDE_SUAVE = Color.parseColor("#1D3329"); VERDE_MARCA = Color.parseColor("#26443A"); VERDE_FONDO = Color.parseColor("#1A2420"); PIEDRA = Color.parseColor("#26272C");
            PAPEL = Color.parseColor("#1E1F23"); LINEA = Color.parseColor("#2E2F35"); BORDE = Color.parseColor("#3A3B42");
            BLANCO = Color.parseColor("#16171A"); AZUL = Color.parseColor("#6B9BFF"); ROJO = Color.parseColor("#F26B6B");
            NARANJA = Color.parseColor("#F0A040"); VERDE_CLARO = Color.parseColor("#6FB08F"); AZUL_SUAVE = Color.parseColor("#1C2640");
            ROJO_SUAVE = Color.parseColor("#3A1E1F");
        } else {
            TINTA = Color.parseColor("#15161A"); GRIS = Color.parseColor("#6B6D75"); VERDE = Color.parseColor("#2E6B52");
            VERDE_SUAVE = Color.parseColor("#EAF2ED"); VERDE_MARCA = Color.parseColor("#DCEAE2"); VERDE_FONDO = Color.parseColor("#F4F7F5"); PIEDRA = Color.parseColor("#F2F1EE");
            PAPEL = Color.parseColor("#F7F6F4"); LINEA = Color.parseColor("#E6E5E2"); BORDE = Color.parseColor("#DDDCD8");
            BLANCO = Color.WHITE; AZUL = Color.parseColor("#2563EB"); ROJO = Color.parseColor("#DC2626");
            NARANJA = Color.parseColor("#D97706"); VERDE_CLARO = Color.parseColor("#8CC7A6"); AZUL_SUAVE = Color.parseColor("#EAF1FD");
            ROJO_SUAVE = Color.parseColor("#FCEDED");
        }
        if (azul) {
            // El azul del fondo de la animación de entrada (#2F5EA8, como pidió David), con letras blancas.
            BLANCO = Color.parseColor("#2F5EA8"); PAPEL = Color.parseColor("#3666B0"); PIEDRA = Color.parseColor("#3A6BB6");
            LINEA = Color.parseColor("#4A78C0"); BORDE = Color.parseColor("#6189CB");
            TINTA = Color.parseColor("#F2F5FA"); GRIS = Color.parseColor("#C9D6EE"); VERDE = Color.parseColor("#8BE7B8");
            VERDE_SUAVE = Color.parseColor("#2F7A78"); VERDE_MARCA = Color.parseColor("#2F7A78"); VERDE_FONDO = Color.parseColor("#2E6C86");
            AZUL = Color.parseColor("#D2E2FF"); AZUL_SUAVE = Color.parseColor("#4573BC");
            ROJO = Color.parseColor("#FF8A8A"); ROJO_SUAVE = Color.parseColor("#6A4A86");
            NARANJA = Color.parseColor("#FFC27A"); VERDE_CLARO = Color.parseColor("#9FE3BE");
            G_NUEVA = Color.parseColor("#D2E2FF");
        }
        ACENTO = VERDE;
        if (suizo) {
            // Blanco de la bandera, papel cálido y gris piedra de los Alpes; el rojo suizo solo de acento.
            BLANCO = Color.WHITE; PAPEL = Color.parseColor("#F7F5F2"); PIEDRA = Color.parseColor("#EFECE8");
            LINEA = Color.parseColor("#E5E1DC"); BORDE = Color.parseColor("#D8D3CC");
            TINTA = Color.parseColor("#1C1C1E"); GRIS = Color.parseColor("#6E6A66");
            ACENTO = Color.parseColor("#D52B1E");
        }
    }

    /** Barras del sistema del color de la pagina. */
    public static void barras(android.app.Activity a) {
        a.getWindow().setStatusBarColor(BLANCO);
        a.getWindow().setNavigationBarColor(BLANCO);
        a.getWindow().getDecorView().setSystemUiVisibility(oscuro ? 0 : (View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | 0x10));
    }

    /** La Activity sigue en pantalla (no se ha cerrado ni recreado). */
    /** Icono vectorial de res/drawable, centrado en un botón de 44 dp y teñido con el color del texto. */
    public static android.widget.ImageView icono(android.app.Activity a, String nombre) {
        android.widget.ImageView v = new android.widget.ImageView(a);
        v.setImageResource(a.getResources().getIdentifier(nombre, "drawable", a.getPackageName()));
        v.setColorFilter(TINTA);
        v.setScaleType(android.widget.ImageView.ScaleType.CENTER_INSIDE);
        int p = dp(a, 10);
        v.setPadding(p, p, p, p);
        pulsable(v);
        v.setLayoutParams(new android.widget.LinearLayout.LayoutParams(dp(a, 44), dp(a, 44)));
        return v;
    }

    public static boolean viva(android.app.Activity a) { return a != null && !a.isFinishing() && !a.isDestroyed(); }

    public static int dp(Context c, float v) {
        return Math.round(TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v,
                c.getResources().getDisplayMetrics()));
    }

    public static GradientDrawable redondo(int fondo, int radioDp, Context c) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(fondo);
        g.setCornerRadius(dp(c, radioDp));
        return g;
    }

    public static GradientDrawable borde(int fondo, int color, int radioDp, Context c) {
        GradientDrawable g = redondo(fondo, radioDp, c);
        g.setStroke(dp(c, 1), color);
        return g;
    }

    public static TextView texto(Context c, String t, float sp, int color) {
        TextView v = new TextView(c);
        v.setText(t);
        v.setTextSize(sp * ESCALA);
        v.setTextColor(color);
        v.setLineSpacing(dp(c, 2), 1.1f);
        return v;
    }

    public static TextView titulo(Context c, String t) {
        TextView v = texto(c, t, 14, TINTA);
        v.setAllCaps(true);
        v.setLetterSpacing(0.08f);
        v.setTypeface(v.getTypeface(), android.graphics.Typeface.BOLD);
        return v;
    }

    public static TextView boton(final Context c, String t, boolean principal) {
        TextView v = texto(c, t, 15.5f, principal ? (azul && !suizo ? Color.parseColor("#0B2E1C") : Color.WHITE) : TINTA);
        v.setGravity(Gravity.CENTER);
        v.setTypeface(v.getTypeface(), android.graphics.Typeface.BOLD);
        v.setBackground(principal ? redondo(ACENTO, 13, c) : borde(BLANCO, BORDE, 13, c));
        v.setPadding(dp(c, 16), dp(c, 15), dp(c, 16), dp(c, 15));
        v.setClickable(true);
        v.setFocusable(true);
        return v;
    }

    public static TextView chip(Context c, String t, boolean verde) {
        TextView v = texto(c, t, 12.5f, verde ? VERDE : TINTA);
        v.setBackground(redondo(verde ? VERDE_SUAVE : PIEDRA, 13, c));
        v.setPadding(dp(c, 10), dp(c, 5), dp(c, 10), dp(c, 5));
        return v;
    }

    public static View linea(Context c) {
        View v = new View(c);
        v.setBackgroundColor(LINEA);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, Math.max(1, dp(c, 0.6f)));
        v.setLayoutParams(lp);
        return v;
    }

    public static LinearLayout fila(Context c) {
        LinearLayout l = new LinearLayout(c);
        l.setOrientation(LinearLayout.HORIZONTAL);
        l.setGravity(Gravity.CENTER_VERTICAL);
        return l;
    }

    public static LinearLayout columna(Context c) {
        LinearLayout l = new LinearLayout(c);
        l.setOrientation(LinearLayout.VERTICAL);
        return l;
    }

    public static EditText campo(Context c, String hint) {
        EditText e = new EditText(c);
        e.setHint(hint);
        e.setTextSize(14 * ESCALA);
        e.setTextColor(TINTA);
        e.setHintTextColor(GRIS);
        e.setSingleLine(true);
        e.setBackground(borde(BLANCO, BORDE, 10, c));
        e.setPadding(dp(c, 12), dp(c, 12), dp(c, 12), dp(c, 12));
        return e;
    }

    public static LinearLayout.LayoutParams lp(int w, int h) {
        return new LinearLayout.LayoutParams(w, h);
    }

    public static LinearLayout.LayoutParams lpPeso(float peso) {
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(0,
                ViewGroup.LayoutParams.WRAP_CONTENT, peso);
        return p;
    }

    public static void margen(View v, Context c, int izq, int arriba, int der, int abajo) {
        ViewGroup.LayoutParams p = v.getLayoutParams();
        // Sin params propios, ancho de contenido: con MATCH_PARENT se comia el hueco del vecino.
        LinearLayout.LayoutParams lp = p instanceof LinearLayout.LayoutParams
                ? (LinearLayout.LayoutParams) p
                : new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT,
                        ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.setMargins(dp(c, izq), dp(c, arriba), dp(c, der), dp(c, abajo));
        v.setLayoutParams(lp);
    }

    public static int AZUL = Color.parseColor("#2563EB");
    public static int ROJO = Color.parseColor("#DC2626");
    public static int NARANJA = Color.parseColor("#D97706");
    public static int VERDE_CLARO = Color.parseColor("#8CC7A6");
    public static int AZUL_SUAVE = Color.parseColor("#EAF1FD");
    public static int ROJO_SUAVE = Color.parseColor("#FCEDED");

    /** Chip de color con texto propio. */
    public static TextView chipColor(Context c, String t, int texto, int fondo) {
        TextView v = texto(c, t, 12.5f, texto);
        v.setTypeface(v.getTypeface(), android.graphics.Typeface.BOLD);
        v.setBackground(redondo(fondo, 13, c));
        v.setPadding(dp(c, 10), dp(c, 5), dp(c, 10), dp(c, 5));
        return v;
    }

    public static TextView negrita(Context c, String t, float sp, int color) {
        TextView v = texto(c, t, sp, color);
        v.setTypeface(v.getTypeface(), android.graphics.Typeface.BOLD);
        return v;
    }

    /** Fila pulsable con efecto de toque del sistema. */
    public static void pulsable(View v) {
        v.setClickable(true);
        v.setFocusable(true);
        android.util.TypedValue tv = new android.util.TypedValue();
        v.getContext().getTheme().resolveAttribute(android.R.attr.selectableItemBackground, tv, true);
        v.setForeground(v.getContext().getDrawable(tv.resourceId));
        // El resaltado al pulsar sigue la forma del fondo (esquinas redondeadas), no el rectángulo entero.
        if (v.getBackground() instanceof GradientDrawable) v.setClipToOutline(true);
    }

    // Sonidos cortos con SoundPool: se cargan una vez al abrir la app y suenan sin retraso
    // (MediaPlayer tarda 100-200 ms en arrancar y se descuadraban con la animación).
    static android.media.SoundPool POOL;
    static final java.util.Map<String, Integer> IDS = new java.util.HashMap<>();

    public static void cargaSonidos(Context c) {
        if (POOL != null) return;
        POOL = new android.media.SoundPool.Builder().setMaxStreams(3)
                .setAudioAttributes(new android.media.AudioAttributes.Builder()
                        .setUsage(android.media.AudioAttributes.USAGE_GAME)
                        .setContentType(android.media.AudioAttributes.CONTENT_TYPE_SONIFICATION).build()).build();
        for (String n : new String[]{"sonido_abre", "sonido_cierra", "sonido_giro", "sonido_toque"}) {
            int id = c.getResources().getIdentifier(n, "raw", c.getPackageName());
            if (id != 0) IDS.put(n, POOL.load(c.getApplicationContext(), id, 1));
        }
    }

    /** Devuelve con qué lanzar el sonido (una sola vez), o null si están desactivados en Ajustes. */
    public static Runnable sonido(Context c, final String nombre) {
        if (!c.getSharedPreferences("memo", Context.MODE_PRIVATE).getBoolean("sonidos", true)) return null;
        cargaSonidos(c);
        return new Runnable() {
            boolean hecho;
            @Override public void run() {
                if (hecho) return;
                hecho = true;
                Integer id = IDS.get(nombre);
                if (id != null && POOL != null) POOL.play(id, 1f, 1f, 1, 0, 1f);
            }
        };
    }

    /** Lanza el sonido en el primer fotograma de la animación (cuando de verdad empieza, tras su retraso). */
    public static void alEmpezar(android.animation.ValueAnimator an, final Runnable s) {
        if (s == null) return;
        an.addUpdateListener(new android.animation.ValueAnimator.AnimatorUpdateListener() {
            @Override public void onAnimationUpdate(android.animation.ValueAnimator a) { if (a.getAnimatedFraction() > 0f) s.run(); }
        });
    }

    /** Lanza el sonido justo cuando acaba la animación. */
    public static void alAcabar(android.animation.Animator an, final Runnable s) {
        if (s == null) return;
        an.addListener(new android.animation.AnimatorListenerAdapter() {
            @Override public void onAnimationEnd(android.animation.Animator a) { s.run(); }
        });
    }

    /** El círculo de una opción: relleno si está marcada. */
    public static View circulo(Context c, final int color, final boolean lleno) {
        final float g = dp(c, 1.6f);
        return new View(c) {
            final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                float r = Math.min(getWidth(), getHeight()) / 2f;
                p.setColor(color);
                p.setStyle(android.graphics.Paint.Style.STROKE);
                p.setStrokeWidth(g);
                cv.drawCircle(getWidth() / 2f, getHeight() / 2f, r - g, p);
                if (!lleno) return;
                p.setStyle(android.graphics.Paint.Style.FILL);
                cv.drawCircle(getWidth() / 2f, getHeight() / 2f, r * 0.55f, p);
            }
        };
    }
}
