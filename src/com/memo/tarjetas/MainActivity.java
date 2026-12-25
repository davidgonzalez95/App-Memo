package com.memo.tarjetas;

import android.app.Activity;
import android.content.Intent;
import android.database.Cursor;
import android.graphics.Typeface;
import android.net.Uri;
import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public class MainActivity extends Activity {

    static final int IMPORTAR = 1, EXPORTAR = 2, EXPORTAR_MAZO = 3, EXPORTAR_SIN_MEDIA = 4, IMPORTAR_HOEREN = 5;
    Col.Deck mazoExport;
    static final String[] PESTANAS = {"Mazos", "Gramática", "Examen", "Progreso"};
    static final String[] ICONOS = {"nav_mazos", "nav_gramatica", "nav_examen", "nav_progreso"};
    static final int AJUSTES = 4;   // pantalla aparte: se abre con el engranaje del inicio
    static final int TARJETAS = 5;  // pantalla aparte: se abre con el icono de tarjetas del inicio
    /** Pantallas que no son pestañas de abajo (no se llega deslizando). */
    boolean aparte(int p) { return p >= AJUSTES; }

    Col col;
    int pantalla = 0;
    Deslizador hueco;
    LinearLayout navegacion;
    Col.Deck mazoStats;
    Col.Deck mazoBusca;
    String busqueda = "";
    Estadisticas stats;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        UI.cargaSonidos(this);
        col = Col.get(this);
        Plataforma.empieza(this);
        // 4.4: todas las fotos que puso Memo (las automáticas, las memo_<nid>.jpg que metimos en los mazos de alemán con
        // fotos_mazo.py y las elegidas en el buscador antes de la 4.1) se bajaron cuando se aceptaban licencias con
        // derechos (CC BY, BY-SA…) y con una búsqueda que cogía el primer resultado. Se quitan una vez y se vuelven a
        // buscar solo entre fotos de dominio público o CC0 que encajen con la palabra. Las imágenes que traían los mazos
        // de otros (AnkiDroid, 4000 Essential) no tienen nombre memo_ y no se tocan.
        if (!col.aj.si("fotosRevisadas44", false)) {
            col.aj.pon("fotosRevisadas44", true);
            col.aj.pon("fotosRevisadas42", true);
            // 4.7: las fotos de los mazos de alemán (memo_<nid>.jpg) ya no se borran aquí: se sustituyen importando los
            // mazos con las fotos revisadas una a una (Importa.actualizaFotos). Solo se quitan las automáticas antiguas.
            new Thread(new Runnable() { @Override public void run() { try { Imagenes.quitaAutomaticas(MainActivity.this); } catch (Exception e) { /* nada */ } } }).start();
        }
        // 4.5: las fotos de inglés C1/C2 se han revisado a mano una a una (solo PD/CC0). Una vez se quita la foto
        // automática de esas tarjetas; las elegidas llegan con los mazos de C1/C2 (desde la 4.14 ya no van en el APK).
        final boolean limpiar = !col.aj.si("fotosIngles45", false);
        if (limpiar) col.aj.pon("fotosIngles45", true);
        new Thread(new Runnable() { @Override public void run() {
            try {
                Ingles.carga(MainActivity.this);
                Ficha.CACHE.clear(); // lo que se resumió antes de cargar el formato de inglés
                if (limpiar) {
                    Imagenes.cargaElegidas(MainActivity.this);
                    java.util.Set<Long> nids = new java.util.HashSet<>();
                    for (Long nid : Ingles.FORMATO.keySet()) {
                        String el = Imagenes.ELEGIDA.get(nid);
                        if (el != null && (el.startsWith("f:") || el.startsWith("u:") || el.equals("-"))) nids.add(nid);
                    }
                    Imagenes.quitaAutomaticasDe(MainActivity.this, nids);
                }
                // 4.14: las fotos revisadas de inglés C1/C2 ya no van dentro del APK (eran 97 MB): vienen en los
                // mazos Vocabulary C1/C2 y se ponen al importarlos con «Añadir» (Importa.actualizaFotos).
            } catch (Exception e) { /* nada */ }
            // 4.9: prepara el resumen de cada nota para que la lista de Tarjetas salga al momento.
            try {
                Thread.currentThread().setPriority(Thread.MIN_PRIORITY);
                try (Cursor k = col.db.rawQuery("SELECT id, mid, flds FROM notes", null)) {
                    while (k.moveToNext()) Ficha.de(col, k.getLong(0), k.getLong(1), k.getString(2));
                }
            } catch (Exception e) { /* nada */ }
        } }).start();
        // 4.13: los exámenes (examenes.json, 7,5 MB) y la gramática se leen en segundo plano al abrir la app.
        // Antes se leían en el hilo de la pantalla la primera vez que se abría su pestaña, y esta se quedaba parada.
        Thread pre = new Thread(new Runnable() { @Override public void run() {
            try { Lecciones.carga(MainActivity.this); } catch (Exception e) { /* se reintenta al abrir la pestaña */ }
            try { Examen.carga(MainActivity.this); } catch (Exception e) { /* se reintenta al abrir la pestaña */ }
        } });
        pre.setPriority(Thread.MIN_PRIORITY + 1);
        pre.start();
        if (b != null) { pantalla = b.getInt("pantalla", 0); ajSec = b.getInt("ajSec", -1); }
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);
        hueco = new Deslizador(this);
        hueco.setOyente(new Deslizador.Oyente() {
            @Override public boolean inicia(int d) { return MainActivity.this.inicia(d); }
            @Override public void mueve(float dx) { MainActivity.this.mueve(dx); }
            @Override public void termina(float dx, float vx) { MainActivity.this.suelta(dx, vx); }
        });
        navegacion = UI.fila(this);
        if (Plataforma.pestanasArriba(this)) {   // ordenador: las pestañas arriba y la pantalla a todo el ancho
            Plataforma.ventanaEntera(this);
            raiz.addView(navegacion, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 58)));
            raiz.addView(UI.linea(this));
            raiz.addView(hueco, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));
        } else {
            raiz.addView(hueco, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));
            raiz.addView(UI.linea(this));
            raiz.addView(navegacion, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 62)));
        }
        FrameLayout marco = new FrameLayout(this);
        marco.addView(raiz, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        setContentView(marco);
        getWindow().setBackgroundDrawable(new android.graphics.drawable.ColorDrawable(UI.BLANCO));
        if (b == null) entrada(marco);
        // Abrir un .apkg desde otra app (Archivos, Drive...).
        Intent i = getIntent();
        if (i != null) {
            Uri u = i.getData();
            if (u == null && Intent.ACTION_SEND.equals(i.getAction())) u = (Uri) i.getParcelableExtra(Intent.EXTRA_STREAM);
            if (u != null && (Intent.ACTION_VIEW.equals(i.getAction()) || Intent.ACTION_SEND.equals(i.getAction()))) preguntaImportar(u);
        }
    }

    static final int AZUL_LOGO = 0xFF2F5EA8;
    /** Mientras dura la entrada no se hace trabajo pesado en el hilo de la pantalla (fotos, pestañas vecinas). */
    boolean enEntrada;

    /** Al abrir la app: las tres cartas del logo caen juntas y se abren en abanico. Un toque la salta. */
    static final int RETRASO_SONIDO = 50;
    /** En el ordenador la entrada va más deprisa (David la notaba lenta al abrir); en el móvil, como siempre. */
    static int ritmo(int ms) { return Plataforma.ORDENADOR ? ms * 6 / 10 : ms; }

    void entrada(final FrameLayout marco) {
        enEntrada = true;
        final FrameLayout capa = new FrameLayout(this);
        capa.setBackgroundColor(AZUL_LOGO);
        getWindow().setStatusBarColor(AZUL_LOGO);
        getWindow().setNavigationBarColor(AZUL_LOGO);
        getWindow().getDecorView().setSystemUiVisibility(0);
        int w = UI.dp(this, 132), h = Math.round(w * 600f / 460f);
        final float radio = w * 60f / 460f;
        String[] nombres = {"carta_madura", "carta_joven", "carta_m"};
        // En Android el giro positivo va en sentido horario (al revés que en el dibujo del logo).
        float[] ang = {-22f, -8f, 8f}, dx = {-0.07f, 0f, 0.07f}, dy = {0.07f, 0.045f, 0f};
        java.util.List<android.animation.Animator> todas = new java.util.ArrayList<android.animation.Animator>();
        for (int i = 0; i < 3; i++) {
            android.widget.ImageView v = new android.widget.ImageView(this);
            v.setImageResource(getResources().getIdentifier(nombres[i], "drawable", getPackageName()));
            v.setScaleType(android.widget.ImageView.ScaleType.FIT_XY);
            v.setOutlineProvider(new android.view.ViewOutlineProvider() {
                @Override public void getOutline(View x, android.graphics.Outline o) { o.setRoundRect(0, 0, x.getWidth(), x.getHeight(), radio); }
            });
            v.setElevation(UI.dp(this, 6));
            v.setAlpha(0f);
            v.setLayerType(View.LAYER_TYPE_HARDWARE, null);
            capa.addView(v, new FrameLayout.LayoutParams(w, h, Gravity.CENTER));
            // Todas empiezan apiladas y rectas en el centro: solo se ve la carta de la m (está encima).
            if (i == 2) {
                android.animation.ObjectAnimator cae = android.animation.ObjectAnimator.ofPropertyValuesHolder(v,
                        android.animation.PropertyValuesHolder.ofFloat("alpha", 0f, 1f, 1f, 1f),
                        android.animation.PropertyValuesHolder.ofFloat("translationY", getResources().getDisplayMetrics().heightPixels * 0.55f, 0f));
                cae.setDuration(ritmo(480));
                // Sale disparada desde abajo (máxima velocidad al arrancar) y frena hasta pararse en el centro.
                cae.setInterpolator(new android.view.animation.DecelerateInterpolator(2f));
                // El sonido va con la apertura del abanico (cuando aparecen las verdes). Se lanza un pelín
                // antes, porque el móvil tarda unos 50 ms en hacerlo sonar; así el golpe coincide con la apertura.
                android.animation.ValueAnimator suena = android.animation.ValueAnimator.ofFloat(0f, 1f);
                suena.setDuration(1);
                suena.setStartDelay(ritmo(540));
                UI.alEmpezar(suena, UI.sonido(this, "sonido_abre"));
                todas.add(suena);
                todas.add(cae);
            } else {
                android.animation.ObjectAnimator ve = android.animation.ObjectAnimator.ofFloat(v, "alpha", 0f, 1f);
                ve.setDuration(1);
                ve.setStartDelay(ritmo(480));
                todas.add(ve);
            }
            android.animation.ObjectAnimator abre = android.animation.ObjectAnimator.ofPropertyValuesHolder(v,
                    android.animation.PropertyValuesHolder.ofFloat("rotation", 0f, ang[i]),
                    android.animation.PropertyValuesHolder.ofFloat("translationX", 0f, dx[i] * w),
                    android.animation.PropertyValuesHolder.ofFloat("translationY", 0f, dy[i] * w));
            abre.setDuration(ritmo(650));
            abre.setStartDelay(ritmo(540) + RETRASO_SONIDO);
            abre.setInterpolator(new android.view.animation.OvershootInterpolator(1.6f));
            todas.add(abre);
        }
        marco.addView(capa, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        final Runnable fin = new Runnable() {
            boolean hecho;
            @Override public void run() {
                if (hecho) return;
                hecho = true;
                // Barras de arriba y abajo: del azul a su color normal a la vez que se va el azul.
                final int hasta = UI.BLANCO;
                android.animation.ValueAnimator barras = android.animation.ValueAnimator.ofObject(new android.animation.ArgbEvaluator(), AZUL_LOGO, hasta);
                barras.setDuration(ritmo(420));
                barras.addUpdateListener(new android.animation.ValueAnimator.AnimatorUpdateListener() {
                    @Override public void onAnimationUpdate(android.animation.ValueAnimator va) {
                        int c = (Integer) va.getAnimatedValue();
                        getWindow().setStatusBarColor(c);
                        getWindow().setNavigationBarColor(c);
                    }
                });
                barras.addListener(new android.animation.AnimatorListenerAdapter() {
                    @Override public void onAnimationEnd(android.animation.Animator an) { UI.barras(MainActivity.this); }
                });
                barras.start();
                // Las cartas se alejan un poco y se desvanecen; debajo, la pantalla principal se asienta.
                for (int i = 0; i < capa.getChildCount(); i++) {
                    capa.getChildAt(i).animate().alpha(0f).scaleX(0.9f).scaleY(0.9f).setDuration(ritmo(260))
                            .setInterpolator(new android.view.animation.AccelerateInterpolator());
                }
                hueco.setScaleX(0.97f);
                hueco.setScaleY(0.97f);
                hueco.animate().scaleX(1f).scaleY(1f).setDuration(ritmo(460)).setInterpolator(new android.view.animation.DecelerateInterpolator());
                capa.setLayerType(View.LAYER_TYPE_HARDWARE, null);
                capa.animate().alpha(0f).setStartDelay(ritmo(90)).setDuration(ritmo(380)).setInterpolator(new android.view.animation.DecelerateInterpolator()).withEndAction(new Runnable() {
                    @Override public void run() {
                        marco.removeView(capa);
                        enEntrada = false;
                        preparaVecinas();
                        Imagenes.fondo(MainActivity.this);
                    }
                });
            }
        };
        capa.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) { fin.run(); } });
        final android.animation.AnimatorSet set = new android.animation.AnimatorSet();
        set.playTogether(todas);
        // Empieza cuando la app ya ha cargado y dibujado su primera pantalla; si no, se come los primeros fotogramas.
        capa.getViewTreeObserver().addOnPreDrawListener(new android.view.ViewTreeObserver.OnPreDrawListener() {
            @Override public boolean onPreDraw() {
                capa.getViewTreeObserver().removeOnPreDrawListener(this);
                // Espera a que la app termine de cargar (hilo libre) y un poco más, para que no falten fotogramas.
                android.os.Looper.myQueue().addIdleHandler(new android.os.MessageQueue.IdleHandler() {
                    @Override public boolean queueIdle() {
                        capa.postDelayed(new Runnable() { @Override public void run() { set.start(); capa.postDelayed(fin, Plataforma.ORDENADOR ? 800 : 1600 + RETRASO_SONIDO); } }, Plataforma.ORDENADOR ? 30 : 350);
                        return false;
                    }
                });
                return true;
            }
        });
    }

    @Override protected void onSaveInstanceState(Bundle b) { super.onSaveInstanceState(b); b.putInt("pantalla", pantalla); b.putInt("ajSec", ajSec); }

    @Override protected void onResume() {
        super.onResume();
        col.desentierra();
        col.cuenta();
        pinta();
        if (!enEntrada) Imagenes.fondo(this);
        nube.vuelve();
    }

    @Override protected void onPause() {
        super.onPause();
        nube.sale();
    }

    final NubePantalla nube = new NubePantalla(this);   // sincronizar con los otros aparatos

    @Override public void onBackPressed() {
        if (pantalla == AJUSTES && ajSec >= 0 && !Plataforma.ancho(this)) { ajSec = -1; pinta(); return; }
        if (pantalla == TARJETAS && seleccion != null) { seleccion = null; pintaConLista(svTarjetas == null ? 0 : svTarjetas.getScrollY()); return; }
        if (pantalla != 0) { pantalla = 0; pinta(); return; }
        super.onBackPressed();
    }

    View construye() {
        if (col.vacia()) return vacio();
        if (pantalla == 0) return mazos();
        if (pantalla == 1) return gramatica();
        if (pantalla == 2) return examen();
        if (pantalla == TARJETAS) return tarjetas();
        if (pantalla == 3) return progreso();
        return ajustes();
    }

    void pinta() {
        if (animando || entrante != null) return;
        hueco.removeAllViews();
        hueco.addView(construye(), new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        pintaNavegacion();
        preparaVecinas();
    }

    /** Cambia de pestaña; si es la de al lado, entra deslizando como en Foco. */
    void vaA(int destino) {
        if (destino == pantalla || animando) { if (destino == pantalla) pinta(); return; }
        if (aparte(destino) || aparte(pantalla)) { if (destino != TARJETAS) seleccion = null; pantalla = destino; pinta(); return; }
        int dir = destino > pantalla ? 1 : -1;
        if (Math.abs(destino - pantalla) > 1 || !inicia(dir)) { pantalla = destino; pinta(); return; }
        suelta(dir == 1 ? -hueco.getWidth() : hueco.getWidth(), 0);
    }

    // ---- Arrastre lateral entre pestañas: la pantalla sigue al dedo ----

    private View saliente, entrante;
    private int dirArrastre = 0, destinoArrastre = -1;
    private boolean animando = false;

    boolean inicia(int dir) {
        if (Plataforma.ORDENADOR) return false; // con ratón no se arrastra la pantalla: se cambia al momento
        if (animando || entrante != null || col.vacia() || aparte(pantalla)) return false;
        int destino = pantalla + dir;
        if (destino < 0 || destino >= PESTANAS.length) return false;
        int w = hueco.getWidth();
        if (w == 0 || hueco.getChildCount() == 0) return false;
        saliente = hueco.getChildAt(0);
        int antes = pantalla;
        pantalla = destino;
        entrante = listas.remove(destino);
        if (entrante == null || entrante.getParent() != null) entrante = construye();
        pantalla = antes;
        hueco.addView(entrante, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        entrante.setTranslationX(dir * w);
        dirArrastre = dir;
        destinoArrastre = destino;
        return true;
    }

    void mueve(float dx) {
        if (entrante == null) return;
        int w = hueco.getWidth();
        float d = Math.max(-w, Math.min(w, dx));
        if (dirArrastre > 0 && d > 0) d = 0;
        if (dirArrastre < 0 && d < 0) d = 0;
        saliente.setTranslationX(d);
        entrante.setTranslationX(d + dirArrastre * w);
    }

    void suelta(float dx, float vx) {
        if (entrante == null) return;
        final int w = hueco.getWidth();
        float vmin = UI.dp(this, 450);
        // Pasa si has arrastrado algo más de un quinto o si el gesto es rápido hacia ese lado.
        boolean rapido = Math.abs(vx) > vmin && Math.signum(vx) == -dirArrastre;
        boolean atras = Math.abs(vx) > vmin && Math.signum(vx) == dirArrastre;
        final boolean pasa = !atras && (rapido || Math.abs(dx) > w * 0.2f);
        final View fuera = saliente, dentro = entrante;
        final int destino = destinoArrastre, dir = dirArrastre;
        saliente = null;
        entrante = null;
        animando = true;
        float falta = pasa ? Math.abs(dentro.getTranslationX()) : Math.abs(fuera.getTranslationX());
        long ms = (long) Math.max(90, Math.min(260, Math.abs(vx) > vmin ? falta / Math.abs(vx) * 1000 * 1.6f : 240 * falta / Math.max(1, w)));
        android.view.animation.Interpolator in = new android.view.animation.DecelerateInterpolator(1.6f);
        dentro.animate().translationX(pasa ? 0 : dir * w).setDuration(ms).setInterpolator(in).start();
        fuera.animate().translationX(pasa ? -dir * w : 0).setDuration(ms).setInterpolator(in)
                .withEndAction(new Runnable() {
                    @Override public void run() {
                        if (pasa) { hueco.removeView(fuera); pantalla = destino; pintaNavegacion(); }
                        else { hueco.removeView(dentro); listas.put(destino, dentro); }
                        animando = false;
                        if (pasa) preparaVecinas();
                    }
                }).start();
    }

    /** Pantallas de al lado ya construidas, para que el arrastre empiece sin tirones. */
    final java.util.Map<Integer, View> listas = new java.util.HashMap<>();

    void preparaVecinas() {
        listas.clear();
        if (Plataforma.ORDENADOR || enEntrada || col.vacia() || aparte(pantalla)) return;
        hueco.postDelayed(new Runnable() {
            @Override public void run() {
                if (animando || entrante != null || aparte(pantalla) || !UI.viva(MainActivity.this)) return;
                int antes = pantalla;
                for (int d = -1; d <= 1; d += 2) {
                    int k = antes + d;
                    if (k < 0 || k >= PESTANAS.length || listas.containsKey(k)) continue;
                    pantalla = k;
                    try { listas.put(k, construye()); } catch (Exception e) { /* se construye al arrastrar */ }
                    pantalla = antes;
                }
            }
        }, 120);
    }

    /** Pestañas arriba (ordenador): icono y nombre en la misma línea, con una raya debajo de la abierta. */
    void pintaArriba() {
        navegacion.setPadding(0, 0, UI.dp(this, 20), 0);
        navegacion.setBackgroundColor(UI.PAPEL);   // un tono distinto del de la pantalla, para que se lea como cabecera
        // Todas miden lo mismo, también Sincronizar, y se reparten el ancho de la ventana.
        for (int i = 0; i < PESTANAS.length; i++) {
            final int cual = i;
            navegacion.addView(pestanaArriba(ICONOS[i], PESTANAS[i], i == pantalla, new View.OnClickListener() { @Override public void onClick(View v) { vaA(cual); } }),
                    new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f));
        }
        if (Nube.disponible() && Nube.conectada(this)) navegacion.addView(pestanaArriba("sincroniza", nube.ocupada() ? "Sincronizando…" : "Sincronizar", false, new View.OnClickListener() { @Override public void onClick(View v) { nube.sincroniza(); } }),
                new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f));
        // Ajustes, al final de la misma fila: así vale para todas las pantallas.
        android.widget.ImageView g = botonAjustes();
        g.setColorFilter(pantalla == AJUSTES ? UI.ACENTO : UI.GRIS);
        View sep = new View(this);
        sep.setBackgroundColor(UI.BORDE);
        LinearLayout.LayoutParams lpS = new LinearLayout.LayoutParams(Math.max(1, UI.dp(this, 1)), UI.dp(this, 24));
        lpS.gravity = Gravity.CENTER_VERTICAL;
        lpS.leftMargin = UI.dp(this, 12);
        navegacion.addView(sep, lpS);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44));
        lp.gravity = Gravity.CENTER_VERTICAL;
        lp.leftMargin = UI.dp(this, 8);
        navegacion.addView(g, lp);
    }

    View pestanaArriba(String icono, String nombre, boolean activa, View.OnClickListener al) {
        LinearLayout b = UI.columna(this), dentro = UI.columna(this), f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 6), UI.dp(this, 3), UI.dp(this, 6), 0);
        android.widget.ImageView ic = new android.widget.ImageView(this);
        ic.setImageResource(getResources().getIdentifier(icono, "drawable", getPackageName()));
        ic.setColorFilter(activa ? UI.ACENTO : UI.GRIS);
        f.addView(ic, new LinearLayout.LayoutParams(UI.dp(this, 22), UI.dp(this, 22)));
        TextView t = UI.texto(this, nombre, 16, activa ? UI.ACENTO : UI.GRIS);
        t.setTypeface(Typeface.create("sans-serif-medium", activa ? Typeface.BOLD : Typeface.NORMAL));
        t.setSingleLine(true);
        f.addView(t);
        UI.margen(t, this, 10, 0, 0, 0);
        LinearLayout.LayoutParams lpF = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, 0, 1f);
        lpF.gravity = Gravity.CENTER_HORIZONTAL;
        dentro.addView(f, lpF);
        // La abierta va entera en verde claro, con una raya de lado a lado.
        View raya = new View(this);
        if (activa) { raya.setBackgroundColor(UI.ACENTO); dentro.setBackgroundColor(UI.VERDE_MARCA); }
        dentro.addView(raya, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 4)));
        b.addView(dentro, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        b.setContentDescription(nombre);
        UI.pulsable(b);
        b.setOnClickListener(al);
        return b;
    }

    /** Ordenador: la ventana ha cambiado de tamaño y hay que rehacer lo que depende de su ancho, sin perder el sitio. */
    void cambiaTamano() {
        ScrollView antes = lista(hueco);
        final int y = antes == null ? 0 : antes.getScrollY();
        pinta();
        final ScrollView sv = lista(hueco);
        if (sv != null && y > 0) sv.post(new Runnable() { @Override public void run() { sv.scrollTo(0, y); } });
    }

    static ScrollView lista(ViewGroup g) {
        for (int i = 0; i < g.getChildCount(); i++) {
            View v = g.getChildAt(i);
            if (v instanceof ScrollView) return (ScrollView) v;
            ScrollView r = v instanceof ViewGroup ? lista((ViewGroup) v) : null;
            if (r != null) return r;
        }
        return null;
    }

    void pintaNavegacion() {
        navegacion.removeAllViews();
        if (Plataforma.pestanasArriba(this)) { pintaArriba(); return; }
        for (int i = 0; i < PESTANAS.length; i++) {
            final int cual = i;
            // Icono de línea y nombre debajo; la pestaña abierta en verde, con una raya fina arriba.
            boolean activa = i == pantalla;
            int color = activa ? UI.ACENTO : UI.GRIS;
            LinearLayout b = UI.columna(this);
            b.setGravity(Gravity.CENTER_HORIZONTAL);
            View raya = new View(this);
            raya.setBackgroundColor(activa ? UI.ACENTO : 0);
            LinearLayout.LayoutParams lr = new LinearLayout.LayoutParams(UI.dp(this, 28), UI.dp(this, 2));
            b.addView(raya, lr);
            android.widget.ImageView ic = new android.widget.ImageView(this);
            ic.setImageResource(getResources().getIdentifier(ICONOS[i], "drawable", getPackageName()));
            ic.setColorFilter(color);
            LinearLayout.LayoutParams li = new LinearLayout.LayoutParams(UI.dp(this, 24), UI.dp(this, 24));
            li.topMargin = UI.dp(this, 7);
            b.addView(ic, li);
            TextView t = UI.texto(this, PESTANAS[i], 12, activa ? UI.ACENTO : UI.GRIS);
            if (activa) t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            t.setGravity(Gravity.CENTER);
            t.setSingleLine(true);
            b.addView(t);
            UI.margen(t, this, 0, 2, 0, 0);
            b.setContentDescription(PESTANAS[i]);
            UI.pulsable(b);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { vaA(cual); } });
            navegacion.addView(b, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f));
        }
    }

    /** Pestaña Examen: examen y nivel arriba; debajo, sus módulos con la nota media y los modelos hechos. */
    View examen() {
        Examen.carga(this);
        ScrollView sv = new ScrollView(this);
        LinearLayout[] pg = paginaFija(sv, "Examen", engranaje());
        LinearLayout fijo = pg[1], c = pg[2];
        if (col.aj.texto("exExamen", "goethe").equals("databricks") && Temario.examenes(this).length() > 0) {
            // Databricks se elige en el mismo filtro que Goethe y telc; solo tiene un «nivel»: Data Engineer Associate.
            fijo.addView(filtrosExamen(null, "Data Engineer"));
            examenesDb(c);
            return pg[0];
        }
        final Examen.Tipo tipo = Examen.tipo(col.aj.texto("exExamen", "goethe"));
        final String nivel = col.aj.texto("exNivel", "A2");
        fijo.addView(filtrosExamen(tipo, nivel));
        final Examen.Nivel nv = tipo == null ? null : tipo.niveles.get(nivel);
        if (nv == null || Examen.de(tipo.id, nivel, null).isEmpty()) {
            TextView t = UI.texto(this, "Todavía no hay modelos de examen para " + (tipo == null ? "este examen" : tipo.nombre + " " + nivel)
                    + ". Irán llegando en las próximas versiones.", 14, UI.GRIS);
            c.addView(t);
            UI.margen(t, this, 0, 16, 0, 0);
            return pg[0];
        }
        int total = 0;
        for (Examen.Modulo mo : nv.modulos) total += mo.minutos;
        if (Hoeren.cuantos(this) == 0) {
            TextView av = UI.texto(this, "Los Hören suenan con la voz del móvil. Para las voces grabadas, importa Memo-Hoeren.zip en Ajustes › Datos y copias.", 13, UI.NARANJA);
            c.addView(av);
            UI.margen(av, this, 0, 14, 0, 0);
        }
        TextView info = UI.texto(this, Examen.modular(tipo.id, nivel) ? "Se aprueba con un " + tipo.aprobado + " % en cada módulo" : "Se aprueba por el conjunto de las partes, no módulo a módulo", 13, UI.GRIS);
        c.addView(info);
        UI.margen(info, this, 0, 14, 0, 4);
        if (Plataforma.ancho(this)) modulosAnchos(c, tipo, nivel, nv);
        else for (final Examen.Modulo mo : nv.modulos) {
            int[] r = Examen.resumen(col.aj, tipo.id, nivel, mo.id);
            LinearLayout f = UI.fila(this);
            f.setPadding(0, UI.dp(this, 14), 0, UI.dp(this, 14));
            LinearLayout iz = UI.columna(this);
            TextView n = UI.texto(this, mo.nombre, 16, r[1] == 0 ? UI.GRIS : UI.TINTA);
            n.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            iz.addView(n);
            TextView sub = UI.texto(this, mo.sub + " · " + mo.minutos + " min", 13, UI.GRIS);
            iz.addView(sub);
            UI.margen(sub, this, 0, 2, 0, 0);
            if (r[1] > 0) iz.addView(barraFina(r[0] / (float) r[1]));
            f.addView(iz, UI.lpPeso(1));
            LinearLayout de = UI.columna(this);
            de.setGravity(Gravity.END);
            if (r[1] == 0) de.addView(UI.texto(this, "Próximamente", 13, UI.GRIS));
            else if (r[0] == 0) de.addView(UI.texto(this, "Sin empezar", 13, UI.GRIS));
            else {
                de.addView(UI.texto(this, r[2] + " %", 15, r[2] >= tipo.aprobado ? UI.VERDE : UI.ROJO));
                de.addView(UI.texto(this, r[0] + " de " + r[1], 13, UI.GRIS));
            }
            f.addView(de);
            UI.margen(de, this, 12, 0, 0, 0);
            if (r[1] > 0 || !Examen.practicas(tipo.id, nivel, mo.id, 0).isEmpty()) {
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { eligeModelo(tipo.id, nivel, mo); } });
            }
            c.addView(f);
            c.addView(UI.linea(this));
        }
        final java.util.ArrayList<String> ids = Examen.completo(col.aj, tipo.id, nivel);
        if (ids.size() > 1) {
            int min = 0;
            for (String id : ids) min += Examen.modelo(id).minutos;
            final int minutos = min;
            LinearLayout sim = UI.fila(this);
            sim.setPadding(0, UI.dp(this, 16), 0, UI.dp(this, 16));
            sim.addView(UI.texto(this, "Examen completo · " + minutos + " min", 14, UI.GRIS), Plataforma.ancho(this) ? new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT) : UI.lpPeso(1));
            TextView em = UI.texto(this, "Empezar", 14, UI.VERDE);
            sim.addView(em);
            if (Plataforma.ancho(this)) UI.margen(em, this, 16, 0, 0, 0);
            UI.pulsable(sim);
            sim.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                Hoja.confirma(MainActivity.this, "Examen completo", "Harás los " + ids.size() + " módulos seguidos, cada uno con su tiempo oficial ("
                        + minutos + " min en total).", "Empezar", false, new Runnable() {
                    @Override public void run() { startActivity(new Intent(MainActivity.this, ExamenActivity.class).putStringArrayListExtra("ids", ids)); }
                });
            } });
            c.addView(sim);
        }
        return pg[0];
    }

    /** Examen › Databricks · Data Engineer Associate: los exámenes con su mejor nota. */
    void examenesDb(LinearLayout c) {
        org.json.JSONArray ex = Temario.examenes(this);
        if (ex.length() == 0) return;
        View sep = new View(this);
        c.addView(sep, new LinearLayout.LayoutParams(1, UI.dp(this, 4)));
        if (Plataforma.ancho(this)) { examenesDbAnchos(c, ex); return; }
        for (int i = 0; i < ex.length(); i++) {
            final int n = i;
            org.json.JSONObject e = ex.optJSONObject(i);
            int nota = col.aj.entero("dbExNota_" + e.optString("id"), -1);
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER_VERTICAL);
            // Una línea por examen: todos son de 45 preguntas y 90 min, no hace falta repetirlo.
            f.setPadding(0, UI.dp(this, 12), 0, UI.dp(this, 12));
            TextView t = UI.texto(this, "Examen " + (i + 1), 16, UI.TINTA);
            t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            f.addView(t, UI.lpPeso(1));
            f.addView(UI.texto(this, nota < 0 ? "Empezar ›" : nota + " %", nota < 0 ? 14 : 15, nota < 0 ? UI.GRIS : nota >= Temario.APROBADO_DB ? UI.VERDE : UI.ROJO));
            UI.pulsable(f);
            f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "examen").putExtra("n", n));
            } });
            c.addView(f);
            c.addView(UI.linea(this));
        }
        if (ex.length() < 20) {
            TextView f = UI.texto(this, "Hay " + ex.length() + " de 20 exámenes; el resto llega en las próximas versiones.", 13, UI.GRIS);
            c.addView(f);
            UI.margen(f, this, 0, 12, 0, 0);
        }
    }

    /** Lo mismo en el ordenador: una tabla centrada como la de Ejercicios, con cuándo se hizo cada uno y su mejor nota. */
    void examenesDbAnchos(LinearLayout c, org.json.JSONArray ex) {
        int m = UI.dp(this, margenTabla());
        c.setPadding(m, 0, m, UI.dp(this, 28));
        java.util.Map<String, Long> hechos = new java.util.HashMap<>();   // última vez, en segundos
        for (String h : col.aj.texto("dbHist", "").split("\n")) {
            String[] x = h.split("\\|");
            if (x.length < 5 || !x[0].matches("\\d+")) continue;
            long s = Long.parseLong(x[0]);
            if (!hechos.containsKey(x[1]) || hechos.get(x[1]) < s) hechos.put(x[1], s);
        }
        c.addView(rotuloTabla("45 preguntas en 90 minutos", "Mejor nota"));
        for (int i = 0; i < ex.length(); i++) {
            final int n = i;
            String id = ex.optJSONObject(i).optString("id");
            int nota = col.aj.entero("dbExNota_" + id, -1);
            LinearLayout f = UI.fila(this);
            TextView t = UI.texto(this, "Examen " + (i + 1), 16, UI.TINTA);
            t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            f.addView(t, new LinearLayout.LayoutParams(UI.dp(this, 150), ViewGroup.LayoutParams.WRAP_CONTENT));
            Long s = hechos.get(id);
            f.addView(UI.texto(this, s == null ? nota < 0 ? "Sin hacer" : "Hecho" : "Hecho el " + new java.text.SimpleDateFormat("d MMM", new Locale("es", "ES")).format(new java.util.Date(s * 1000)).replace(".", ""), 14, UI.GRIS), UI.lpPeso(1));
            TextView d = UI.texto(this, nota < 0 ? "Empezar" : nota + " %", 15, nota < 0 || nota >= Temario.APROBADO_DB ? UI.VERDE : UI.ROJO);
            d.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            ponFilaTabla(c, f, d, new Runnable() { @Override public void run() {
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "examen").putExtra("n", n));
            } });
        }
    }

    /**
     * Pestaña Gramática: botón Ejercicios junto al título y, debajo, Mazos · Temario (como las pestañas de Foco).
     *  - Mazos: las tarjetas de teoría de los temarios, como la pantalla de Mazos (Deutsch › Grammatik A1/A2,
     *    Databricks › Data Engineer) con nuevas, aprendiendo y repasar.
     *  - Temario: alemán o Databricks, por días (lista por semanas, como los logros de Foco) o por temas
     *    (alemán: los temas de siempre con buscador y filtros; Databricks: los 7 temas del examen).
     */
    String gramBusca = "";
    View gramatica() {
        Lecciones.carga(this);
        ScrollView sv = new ScrollView(this);
        LinearLayout[] pg = paginaFija(sv, "Gramática", engranaje());
        LinearLayout fijo = pg[1];
        final LinearLayout c = pg[2];
        String vista = col.aj.texto("gramVista", "mazos");
        if (!vista.equals("temario") && !vista.equals("ejercicios")) vista = "mazos";
        final String[] VISTAS = {"mazos", "temario", "ejercicios"};
        int sel = vista.equals("mazos") ? 0 : vista.equals("temario") ? 1 : 2;
        // Mazos · Temario · Ejercicios en una fila, abajo, justo encima de las pestañas principales.
        View seg = segmentado(new String[]{"Mazos", "Temario", "Ejercicios"}, sel, new Estadisticas.Elige() {
            @Override public void k(int i) { col.aj.pon("gramVista", VISTAS[i]); temarioIr = true; pinta(); }
        });
        LinearLayout abajo = UI.columna(this);
        final boolean ancha = Plataforma.ancho(this);
        if (ancha) {   // en el ordenador, arriba, junto al título
            fijo.addView(seg);
            seg = new View(this);
        }
        abajo.addView(UI.linea(this));
        LinearLayout pieSeg = UI.columna(this);
        pieSeg.setPadding(UI.dp(this, 20), UI.dp(this, 10), UI.dp(this, 20), UI.dp(this, 10));
        pieSeg.addView(seg, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        abajo.addView(pieSeg);
        if (sel == 0 && ancha) { int m = UI.dp(this, margenTabla()); c.setPadding(m, UI.dp(this, 10), m, UI.dp(this, 28)); mazosTeoria(c); return pg[0]; }
        if (sel == 0) {
            // Mazos: la misma página que la pestaña Mazos (cabecera de 44 dp que se desliza con la lista, sin raya
            // debajo, y el mismo hueco antes de la primera fila), así los mazos de las dos pestañas empiezan a la misma altura.
            LinearLayout todo = UI.columna(this);
            ScrollView sm = new ScrollView(this);
            LinearLayout cm = pagina(sm, "Gramática", engranaje());
            cm.getChildAt(0).setMinimumHeight(UI.dp(this, 44));
            mazosTeoria(cm);
            todo.addView(sm, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
            todo.addView(abajo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            return todo;
        }
        if (!ancha) pg[0].addView(abajo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (sel == 2) {
            if (ancha) { ejerciciosAnchos(fijo, c); return pg[0]; }
            LinearLayout ej = UI.columna(this);
            c.addView(ej, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(ej, this, 0, 14, 0, 0);
            llenaEjercicios(ej, null);
            return pg[0];
        }
        final String id = col.aj.texto("temarioId", "de").equals("db") ? "db" : "de";
        final boolean porTemas = col.aj.texto("temarioModo", "dias").equals("temas");
        LinearLayout dos = UI.fila(this);
        TextView fT = desplegable(Temario.NOMBRES[id.equals("db") ? 1 : 0], new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "Temario");
            for (int i = 0; i < Temario.IDS.length; i++) {
                final String k = Temario.IDS[i];
                h.opcion(Temario.NOMBRES[i], k.equals(id) ? "✓" : Temario.dias(MainActivity.this, k).size() + " días", new Runnable() {
                    @Override public void run() { col.aj.pon("temarioId", k); temarioIr = true; pinta(); }
                });
            }
            h.muestra();
        } });
        dos.addView(fT, UI.lpPeso(1));
        TextView fM = desplegable(porTemas ? "Por temas" : "Por días", new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "Ver el temario");
            h.opcion("Por días", porTemas ? "en orden de fechas" : "✓", new Runnable() { @Override public void run() { col.aj.pon("temarioModo", "dias"); temarioIr = true; pinta(); } });
            h.opcion("Por temas", !porTemas ? (id.equals("db") ? "los 7 temas del examen" : "los temas, con sus días") : "✓",
                    new Runnable() { @Override public void run() { col.aj.pon("temarioModo", "temas"); pinta(); } });
            h.muestra();
        } });
        dos.addView(fM, UI.lpPeso(1));
        UI.margen(fM, this, 10, 0, 0, 0);
        fijo.addView(dos, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(dos, this, 0, 12, 0, 0);
        if (!porTemas && ancha) return temarioAncho(pg, sv, c, id);
        if (!porTemas) { temarioPorDias(sv, c, id); return pg[0]; }
        final LinearLayout temas = UI.columna(this);
        if (ancha) { int m = UI.dp(this, margenTabla()); c.setPadding(m, UI.dp(this, 4), m, UI.dp(this, 28)); }   // una sola columna, centrada
        c.addView(temas, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (id.equals("db")) { temasDb(temas); return pg[0]; }
        // Alemán por temas: los temas de siempre con buscador, tema y nivel, y en qué días salen.
        final String nivel = col.aj.texto("gramNivel", "Todos");
        final String cat = col.aj.texto("gramCat", "Todos");
        final android.widget.EditText q = UI.campo(this, "Buscar: adjetivos, dativo, pasado…");
        q.setText(gramBusca);
        fijo.addView(q);
        UI.margen(q, this, 0, 10, 0, 0);
        q.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        LinearLayout filtros = UI.fila(this);
        TextView fc = desplegable(cat.equals("Todos") ? "Todos los temas" : cat, new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Tema");
                h.opcion("Todos los temas", cat.equals("Todos") ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("gramCat", "Todos"); pinta(); } });
                for (final String k : Lecciones.categorias) {
                    int n = 0;
                    for (Lecciones.Tema t : Lecciones.temas) if (k.equals(t.cat)) n++;
                    h.opcion(k, k.equals(cat) ? "✓" : n + (n == 1 ? " tema" : " temas"), new Runnable() { @Override public void run() { col.aj.pon("gramCat", k); pinta(); } });
                }
                h.muestra();
            }
        });
        filtros.addView(fc, UI.lpPeso(1));
        TextView fn = desplegable(nivel.equals("Todos") ? "Todos los niveles" : nivel, new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Nivel");
                h.opcion("Todos los niveles", nivel.equals("Todos") ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("gramNivel", "Todos"); pinta(); } });
                for (final String n : Lecciones.niveles)
                    h.opcion(n, n.equals(nivel) ? "✓" : Lecciones.de(n).size() + " temas", new Runnable() { @Override public void run() { col.aj.pon("gramNivel", n); pinta(); } });
                h.muestra();
            }
        });
        filtros.addView(fn, UI.lpPeso(1));
        UI.margen(fn, this, 10, 0, 0, 0);
        fijo.addView(filtros, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ((LinearLayout.LayoutParams) filtros.getLayoutParams()).topMargin = UI.dp(this, 10);
        final Runnable lista = new Runnable() { @Override public void run() { listaGramatica(temas, nivel, cat, gramBusca); } };
        q.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void onTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void afterTextChanged(Editable s) { gramBusca = s.toString(); lista.run(); }
        });
        lista.run();
        return pg[0];
    }

    /** Pestañas como las de Foco: fondo piedra y la elegida en blanco y negrita. */
    View segmentado(String[] ops, int sel, final Estadisticas.Elige al) {
        LinearLayout f = UI.fila(this);
        f.setBackground(UI.redondo(UI.PIEDRA, 10, this));
        int p = UI.dp(this, 3);
        f.setPadding(p, p, p, p);
        for (int i = 0; i < ops.length; i++) {
            final int k = i;
            TextView t = UI.texto(this, ops[i], 14.5f, i == sel ? UI.TINTA : UI.GRIS);
            t.setGravity(Gravity.CENTER);
            t.setSingleLine(true);
            t.setPadding(UI.dp(this, 6), UI.dp(this, 8), UI.dp(this, 6), UI.dp(this, 8));
            if (i == sel) {
                t.setBackground(UI.redondo(UI.BLANCO, 8, this));
                t.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            } else {
                UI.pulsable(t);
                t.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { al.k(k); } });
            }
            f.addView(t, UI.lpPeso(1));
        }
        return f;
    }

    // ---------------- Gramática › Mazos: tarjetas de teoría ----------------

    void mazosTeoria(LinearLayout c) {
        org.json.JSONObject s = Temario.srs(col.aj);
        // El mismo hueco que la fila de columnas de Mazos (`cabM`: margen 8, texto de 12 sp vacío y 8 debajo) y la raya de arriba.
        LinearLayout cabM = UI.fila(this);
        cabM.setPadding(UI.dp(this, 26), 0, UI.dp(this, 2), UI.dp(this, 8));
        cabM.addView(UI.texto(this, "", 12, UI.GRIS), UI.lpPeso(1));
        rotulosColumnas(cabM);
        c.addView(cabM);
        UI.margen(cabM, this, 0, 8, 0, 0);
        ((LinearLayout.LayoutParams) cabM.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        LinearLayout lista = UI.columna(this);
        c.addView(lista, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        lista.addView(UI.linea(this));
        for (int pad = 0; pad < Temario.MAZOS.length; pad++) {
            java.util.List<Temario.Carta> todas = Temario.cartasMazo(this, pad, -1);
            final boolean pl = col.aj.si("temPleg_" + pad, false);
            if (pad > 0) lista.addView(UI.linea(this));
            lista.addView(filaTeoria(pad, -1, Temario.MAZOS[pad], Temario.IDIOMA[pad], todas, s, pl));
            if (pl) continue;
            for (int h = 0; h < Temario.HIJOS[pad].length; h++) {
                lista.addView(UI.linea(this));
                lista.addView(filaTeoria(pad, h, Temario.HIJOS[pad][h], null, Temario.cartasMazo(this, pad, h), s, false));
            }
        }
        lista.addView(UI.linea(this));
        int hoy = Temario.nuevasHoy(s);
        TextView t = UI.texto(this, hoy > 0 ? "Hoy has visto " + hoy + (hoy == 1 ? " tarjeta nueva" : " tarjetas nuevas") + " de teoría."
                : "Hoy aún no has repasado la teoría. Toca un mazo para empezar.", 12.5f, UI.GRIS);
        c.addView(t);
        UI.margen(t, this, 0, 16, 0, 0);
    }

    View filaTeoria(final int pad, final int hijo, final String nombre, String idioma, final java.util.List<Temario.Carta> cs, org.json.JSONObject s, boolean plegado) {
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, hijo >= 0 ? 20 : 0), 0, UI.dp(this, 2), 0);
        f.setMinimumHeight(UI.dp(this, 52));
        TextView flecha = UI.texto(this, hijo >= 0 ? "" : (plegado ? "▸" : "▾"), 14, UI.GRIS);
        flecha.setGravity(Gravity.CENTER);
        f.addView(flecha, new LinearLayout.LayoutParams(UI.dp(this, 26), UI.dp(this, 48)));
        if (hijo < 0) {
            UI.pulsable(flecha);
            flecha.setOnClickListener(new View.OnClickListener() {
                @Override public void onClick(View v) { col.aj.pon("temPleg_" + pad, !col.aj.si("temPleg_" + pad, false)); pinta(); }
            });
        }
        LinearLayout txt = UI.columna(this);
        View barraT = null;
        TextView nom = UI.texto(this, nombre, 16, UI.TINTA);
        if (hijo < 0) nom.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        nom.setSingleLine(true);
        nom.setEllipsize(android.text.TextUtils.TruncateAt.END);
        if (idioma != null) {
            LinearLayout fn = UI.fila(this);
            fn.setGravity(Gravity.CENTER_VERTICAL);
            fn.addView(nom);
            TextView tg = UI.texto(this, idioma, 10.5f, UI.GRIS);
            tg.setLetterSpacing(0.08f);
            tg.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            fn.addView(tg);
            UI.margen(tg, this, 8, 0, 0, 0);
            txt.addView(fn);
        } else {
            txt.addView(nom);
            final int[] k = Temario.composicion(s, cs);
            View v = new View(this) {
                final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
                @Override protected void onDraw(android.graphics.Canvas cv) {
                    float w = getWidth(), h = getHeight(), x = 0;
                    p.setColor(UI.LINEA);
                    cv.drawRoundRect(0, 0, w, h, h / 2, h / 2, p);
                    if (k[3] == 0) return;
                    int[] col = {UI.G_MADURA, UI.G_JOVEN, UI.G_APR};
                    cv.save();
                    android.graphics.Path clip = new android.graphics.Path();
                    clip.addRoundRect(0, 0, w, h, h / 2, h / 2, android.graphics.Path.Direction.CW);
                    cv.clipPath(clip);
                    for (int i = 0; i < 3; i++) { float a = w * k[i] / k[3]; p.setColor(col[i]); cv.drawRect(x, 0, x + a, h, p); x += a; }
                    cv.restore();
                }
            };
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 3));
            lp.topMargin = UI.dp(this, 7);
            lp.rightMargin = UI.dp(this, 28);
            if (Plataforma.ancho(this)) barraT = v; else txt.addView(v, lp);
        }
        f.addView(txt, UI.lpPeso(1));
        if (Plataforma.ancho(this)) f.addView(barraT == null ? new View(this) : barraT, lpBarraAncha());
        int[] k = Temario.cuentas(s, cs, Temario.topes(this, col.aj, s, pad, hijo));
        f.addView(cuenta(k[0], UI.AZUL));
        f.addView(cuenta(k[1], UI.ROJO));
        f.addView(cuenta(k[2], UI.VERDE));
        TextView mas = UI.texto(this, "⋮", 20, UI.GRIS);
        mas.setGravity(Gravity.CENTER);
        UI.pulsable(mas);
        mas.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { opcionesTeoria(pad, hijo, nombre, cs); } });
        f.addView(mas, new LinearLayout.LayoutParams(UI.dp(this, 36), UI.dp(this, 48)));
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "tarjetas").putExtra("pad", pad).putExtra("hijo", hijo).putExtra("titulo", nombre));
        } });
        return f;
    }

    /** ⋮ de un mazo de teoría: lo mismo que en Mazos (estudiar, nuevas y repasos al día, ver sus tarjetas, estadísticas, más opciones). */
    void opcionesTeoria(final int pad, final int hijo, final String nombre, final java.util.List<Temario.Carta> cs) {
        org.json.JSONObject s = Temario.srs(col.aj);
        int[] k = Temario.cuentas(s, cs, Temario.topes(this, col.aj, s, pad, hijo));
        final String largo = hijo < 0 ? nombre : Temario.MAZOS[pad] + " › " + nombre;
        Hoja h = new Hoja(this, largo);
        h.opcion("Estudiar", (k[0] + k[1] + k[2]) + " para hoy", new Runnable() { @Override public void run() {
            startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "tarjetas").putExtra("pad", pad).putExtra("hijo", hijo).putExtra("titulo", nombre));
        } });
        h.opcion("Nuevas al día", Temario.limite(col.aj, pad, hijo, true) + " tarjetas", new Runnable() { @Override public void run() { limiteTeoria(pad, hijo, nombre, true); } });
        h.opcion("Repasos al día", Temario.limite(col.aj, pad, hijo, false) + " tarjetas", new Runnable() { @Override public void run() { limiteTeoria(pad, hijo, nombre, false); } });
        h.opcion("Ver sus tarjetas", cs.size() + "", new Runnable() { @Override public void run() { verTeoria(largo, cs); } });
        h.opcion("Estadísticas", null, new Runnable() { @Override public void run() {
            col.aj.pon("progresoQue", "gramatica");
            col.aj.pon("progGram", pad + "_" + hijo);
            vaA(3);
        } });
        h.opcion("Más opciones", "›", new Runnable() { @Override public void run() { masTeoria(largo, cs); } });
        h.muestra();
    }

    void limiteTeoria(final int pad, final int hijo, String nombre, final boolean nuevas) {
        Hoja.pide(this, (nuevas ? "Nuevas al día" : "Repasos al día") + " · " + nombre,
                hijo < 0 ? "Para este mazo; también limita a sus submazos." : "Solo para este submazo; el mazo padre también pone su tope.",
                String.valueOf(Temario.limite(col.aj, pad, hijo, nuevas)), true, new Hoja.Valor() {
                    @Override public void listo(String v) {
                        try { Temario.ponLimite(col.aj, pad, hijo, nuevas, Integer.parseInt(v.trim())); pinta(); }
                        catch (Exception e) { Toast.makeText(MainActivity.this, "Escribe un número", Toast.LENGTH_SHORT).show(); }
                    }
                });
    }

    /** Las tarjetas del mazo con su estado (nueva, aprendiendo, o cuándo vuelve); tocar una abre su día. */
    void verTeoria(String titulo, java.util.List<Temario.Carta> cs) {
        org.json.JSONObject s = Temario.srs(col.aj);
        Hoja h = new Hoja(this, titulo);
        long hoy = Temario.inicioHoy();
        for (final Temario.Carta k : cs) {
            org.json.JSONArray v = s.optJSONArray(k.cid);
            String est;
            int t = Temario.tipo(v);
            if (t == 0) est = "nueva";
            else if (t != 2) est = "aprendiendo";
            else {
                long dias = Math.round((v.optLong(1) - hoy) / 86400000.0);
                est = dias <= 0 ? "hoy" : "en " + Col.etiqueta(dias * 86400L);
            }
            h.opcion(k.q, est, new Runnable() { @Override public void run() { TemarioActivity.abreDia(MainActivity.this, k.d, null); } });
        }
        h.muestra();
    }

    void masTeoria(final String nombre, final java.util.List<Temario.Carta> cs) {
        org.json.JSONObject s = Temario.srs(col.aj);
        int vistas = 0;
        for (Temario.Carta k : cs) if (s.has(k.cid)) vistas++;
        Hoja h = new Hoja(this, nombre);
        TextView t = UI.texto(this, cs.size() + " tarjetas de teoría de los días que ya han pasado · " + vistas + " vistas. Las de los días que faltan entran solas cuando llega su fecha.", 14, UI.GRIS);
        h.anade(t);
        UI.margen(t, this, 0, 0, 0, 8);
        h.opcion("Reiniciar progreso", "todas sus tarjetas vuelven a ser nuevas", new Runnable() { @Override public void run() {
            Hoja.confirma(MainActivity.this, "¿Reiniciar " + nombre + "?", "Sus " + cs.size() + " tarjetas vuelven a empezar como nuevas.", "Reiniciar", true, new Runnable() {
                @Override public void run() {
                    org.json.JSONObject s2 = Temario.srs(col.aj);
                    for (Temario.Carta k : cs) s2.remove(k.cid);
                    col.aj.pon("temarioSRS", s2.toString());
                    pinta();
                }
            });
        } });
        h.muestra();
    }

    // ---------------- Gramática › Temario ----------------

    /** Por días: un día por fila como los logros de Foco (fecha y grupo en versalitas, tema, primera frase, aro y etiqueta). */
    void temarioPorDias(final ScrollView sv, LinearLayout c, String id) {
        final java.util.List<Temario.Dia> dias = Temario.dias(this, id);
        final java.util.Set<String> leidos = Temario.leidos(col.aj);
        if (dias.isEmpty()) { c.addView(UI.texto(this, "No hay temario.", 14, UI.GRIS)); return; }
        Temario.Dia siguiente = null;
        for (Temario.Dia d : dias) if (!Temario.hecho(col.aj, d, leidos.contains(d.clave)) && !Temario.futuro(d)) { siguiente = d; break; }
        String semana = null;
        View irA = null;
        for (final Temario.Dia d : dias) {
            String sem = Temario.semana(d);
            if (!sem.equals(semana)) {
                semana = sem;
                TextView st = UI.texto(this, sem.toUpperCase(new Locale("es", "ES")), 11.5f, UI.GRIS);
                st.setLetterSpacing(0.08f);
                st.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                c.addView(st);
                UI.margen(st, this, 0, 22, 0, 2);
            }
            View pieza = filaDia(d, leidos.contains(d.clave));
            c.addView(pieza);
            if (irA == null && (Temario.esHoy(d) || d == siguiente)) irA = pieza;
        }
        if (irA != null && temarioIr) {
            temarioIr = false;
            final View destino = irA;
            sv.post(new Runnable() { @Override public void run() { sv.scrollTo(0, Math.max(0, destino.getTop() - UI.dp(MainActivity.this, 40))); } });
        }
    }

    /** Solo al entrar en el temario se salta al día que toca. */
    boolean temarioIr = true;

    View filaDia(final Temario.Dia d, boolean leido) {
        final boolean hecho = Temario.hecho(col.aj, d, leido);
        final int color = Temario.color(d);
        LinearLayout pieza = UI.columna(this);
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(0, UI.dp(this, 11), 0, UI.dp(this, 11));
        LinearLayout t = UI.columna(this);
        TextView r = UI.texto(this, Temario.rango(d), 11, color);
        r.setLetterSpacing(0.06f);
        r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        t.addView(r);
        TextView ti = UI.texto(this, d.t, 15.5f, UI.TINTA);
        t.addView(ti);
        UI.margen(ti, this, 0, 2, 0, 0);
        final boolean indice = Plataforma.ancho(this);   // en el ordenador la hoja entera está al lado: basta fecha, título y cuánto llevas
        if (!indice && d.resumen != null && !d.resumen.isEmpty()) {
            TextView re = UI.texto(this, d.resumen, 12.5f, UI.GRIS);
            re.setMaxLines(2);
            re.setEllipsize(android.text.TextUtils.TruncateAt.END);
            t.addView(re);
        }
        f.addView(t, UI.lpPeso(1f));
        Temario.Marca mk = new Temario.Marca(this, color, Temario.avance(col.aj, d, leido), hecho, String.valueOf(d.dia));
        LinearLayout.LayoutParams lpMk = new LinearLayout.LayoutParams(UI.dp(this, 38), UI.dp(this, 38));
        lpMk.leftMargin = UI.dp(this, 10);
        lpMk.rightMargin = UI.dp(this, 8);
        if (!indice) f.addView(mk, lpMk);
        int[] pr = Temario.progreso(col.aj, d);
        String et = hecho ? "Hecho" : Temario.esHoy(d) ? "Hoy" : d.nej > 0 ? pr[0] + "/" + d.nej : leido ? "Leído" : "Leer";
        TextView etiqueta = UI.chipColor(this, et, hecho ? android.graphics.Color.WHITE : color, hecho ? color : Temario.suave(color));
        etiqueta.setGravity(Gravity.CENTER);
        f.addView(etiqueta, new LinearLayout.LayoutParams(UI.dp(this, 62), ViewGroup.LayoutParams.WRAP_CONTENT));
        pieza.addView(f);
        pieza.addView(UI.linea(this));
        UI.pulsable(pieza);
        pieza.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { abreDia(d); } });
        filasDia.put(d.clave, pieza);
        return pieza;
    }

    void abreDia(Temario.Dia d) {
        if (panelDia != null && panelDia.isAttachedToWindow()) { enPanel(d); return; }
        TemarioActivity.abreDia(this, d, new Runnable() { @Override public void run() { pinta(); } });
    }

    /** Databricks por temas: los 7 temas del examen, cada uno con sus días y sus preguntas. */
    void temasDb(LinearLayout c) {
        java.util.Set<String> leidos = Temario.leidos(col.aj);
        for (int sec = 0; sec < 7; sec++) {
            final int k = sec;
            java.util.List<Temario.Dia> ds = Temario.diasTema(this, sec);
            int he = 0;
            for (Temario.Dia d : ds) {
                if (Temario.hecho(col.aj, d, leidos.contains(d.clave))) he++;
            }
            int color = Temario.colorSeccion(sec);
            LinearLayout pieza = UI.columna(this);
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER_VERTICAL);
            f.setPadding(0, UI.dp(this, 10), 0, UI.dp(this, 10));
            LinearLayout t = UI.columna(this);
            TextView r = UI.texto(this, ("Tema " + (sec + 1) + " · " + (ds.isEmpty() ? "no está en tu temario"
                    : ds.size() + " días · " + Temario.corta(ds.get(0)) + " – " + Temario.corta(ds.get(ds.size() - 1)))).toUpperCase(new Locale("es", "ES")), 11, color);
            r.setLetterSpacing(0.06f);
            r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            t.addView(r);
            TextView ti = UI.texto(this, Temario.SECCIONES[sec], 16, UI.TINTA);
            ti.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
            t.addView(ti);
            UI.margen(ti, this, 0, 2, 0, 0);
            f.addView(t, UI.lpPeso(1f));
            boolean todo = !ds.isEmpty() && he == ds.size();
            TextView et = UI.chipColor(this, he + "/" + ds.size(), todo ? android.graphics.Color.WHITE : color, todo ? color : Temario.suave(color));
            et.setGravity(Gravity.CENTER);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, 62), ViewGroup.LayoutParams.WRAP_CONTENT);
            lp.leftMargin = UI.dp(this, 10);
            f.addView(et, lp);
            pieza.addView(f);
            pieza.addView(UI.linea(this));
            UI.pulsable(pieza);
            pieza.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { abreTemaDb(k); } });
            c.addView(pieza);
        }
    }

    /** Hoja de un tema del examen: sus días por apartado (prácticas y repasos al final) y sus preguntas de examen. */
    void abreTemaDb(final int sec) {
        java.util.List<Temario.Dia> ds = Temario.diasTema(this, sec);
        final java.util.List<Temario.Pregunta> qs = Temario.preguntasTema(this, sec);
        final int color = Temario.colorSeccion(sec);
        final Hoja h = new Hoja(this, null);
        final java.util.Set<String> leidos = Temario.leidos(col.aj);
        TextView r = UI.texto(this, ("Tema " + (sec + 1) + " · " + ds.size() + " días").toUpperCase(new Locale("es", "ES")), 11, color);
        r.setLetterSpacing(0.08f);
        r.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        h.anade(r);
        TextView t = UI.texto(this, Temario.SECCIONES[sec], 20, UI.TINTA);
        t.setTypeface(t.getTypeface(), Typeface.BOLD);
        h.anade(t);
        UI.margen(t, this, 0, 4, 0, 0);
        java.util.LinkedHashMap<String, java.util.List<Temario.Dia>> grupos = new java.util.LinkedHashMap<>();
        java.util.List<Temario.Dia> otros = new java.util.ArrayList<>();
        for (Temario.Dia d : ds) {
            if (!d.g.matches("^\\d.*")) { otros.add(d); continue; }
            String g = d.g + (Temario.apartado(d.g).isEmpty() ? "" : " · " + Temario.apartado(d.g));
            if (!grupos.containsKey(g)) grupos.put(g, new java.util.ArrayList<Temario.Dia>());
            grupos.get(g).add(d);
        }
        if (!otros.isEmpty()) grupos.put("Prácticas y repasos", otros);
        if (ds.isEmpty()) {
            TextView no = UI.texto(this, "Tu temario no tiene días de este tema; solo hay preguntas de examen.", 14, UI.GRIS);
            h.anade(no);
            UI.margen(no, this, 0, 14, 0, 0);
        }
        for (java.util.Map.Entry<String, java.util.List<Temario.Dia>> e : grupos.entrySet()) {
            TextView g = UI.texto(this, e.getKey().toUpperCase(new Locale("es", "ES")), 11.5f, color);
            g.setLetterSpacing(0.08f);
            g.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            h.anade(g);
            UI.margen(g, this, 0, 14, 0, 0);
            boolean primero = true;
            for (final Temario.Dia d : e.getValue()) {
                if (!primero) h.anade(UI.linea(this));
                primero = false;
                h.anade(filaDiaTema(d, color, leidos.contains(d.clave), h));
            }
        }
        if (!qs.isEmpty()) {
            TextView b = UI.boton(this, "Preguntas de examen del tema " + (sec + 1) + " (" + qs.size() + ")", true);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                h.cierra();
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "test").putExtra("sec", sec).putExtra("max", col.aj.entero("temarioEjMax", 20)));
            } });
            h.anade(b);
            UI.margen(b, this, 0, 20, 0, 0);
            b.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
        h.muestra();
    }

    /** Un día en la hoja de un tema de Databricks: fecha en columna (día y mes), título entero y, si ya lo leíste, «Leído». */
    View filaDiaTema(final Temario.Dia d, int color, boolean leido, final Hoja h) {
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(0, UI.dp(this, 7), 0, UI.dp(this, 7));
        // Fecha en una línea («20 oct») con ancho fijo, así todos los títulos empiezan en la misma columna.
        TextView fe = UI.texto(this, Temario.corta(d), 13, color);
        fe.setTypeface(Typeface.create("sans-serif-medium", Typeface.BOLD));
        fe.setSingleLine(true);
        f.addView(fe, new LinearLayout.LayoutParams(UI.dp(this, 50), ViewGroup.LayoutParams.WRAP_CONTENT));
        // Bajo la cabecera del apartado sobra repetir su nombre: «COPY INTO (I): carga incremental en SQL» → «Carga incremental en SQL».
        String tt = d.t;
        int dos = tt.indexOf(": ");
        if (d.g.matches("^\\d.*") && dos > 0 && dos < tt.length() - 2) {
            tt = tt.substring(dos + 2);
            // Mayúscula solo si empieza por una palabra normal, no por código (explode, multiLine, databricks.yml…).
            String w = tt.split("[ ,]")[0];
            boolean codigo = w.matches(".*[._(].*|[a-z]+[A-Z].*") || java.util.Arrays.asList("explode", "select", "count", "distinct").contains(w);
            if (!codigo) tt = tt.substring(0, 1).toUpperCase(new Locale("es", "ES")) + tt.substring(1);
        }
        TextView t = UI.texto(this, tt, 14.5f, UI.TINTA);
        f.addView(t, UI.lpPeso(1));
        UI.margen(t, this, 8, 0, 8, 0);
        if (leido) f.addView(UI.texto(this, "✓", 14, UI.VERDE));
        f.addView(UI.texto(this, "›", 18, UI.GRIS));
        UI.margen(f.getChildAt(f.getChildCount() - 1), this, 6, 0, 0, 0);
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) { h.cierra(); abreDia(d); } });
        return f;
    }

    // ---------------- Botón Ejercicios ----------------

    /** Llena c con los ejercicios: en la pestaña Ejercicios de Gramática (h == null) o en una hoja. */
    void llenaEjercicios(final LinearLayout todo, final Hoja h) {
        LinearLayout c = todo;
        c.removeAllViews();
        final String tid = col.aj.texto("temarioEjT", "de").equals("db") ? "db" : "de";
        final boolean mez = col.aj.si("temarioEjMez", false);
        final int max = col.aj.entero("temarioEjMax", 20);
        TextView ay = UI.texto(this, tid.equals("de") ? "Escribes la respuesta en el hueco y «Mostrar» te dice si está bien y por qué."
                : "Preguntas tipo examen, en inglés, con 4 opciones. Al marcar te dice si está bien y en qué día se vio.", 13.5f, UI.GRIS);
        c.addView(ay);
        final Runnable rehace = new Runnable() { @Override public void run() { if (h != null) llenaEjercicios(todo, h); else pinta(); } };
        View s1 = segmentado(new String[]{"Alemán", "Databricks"}, tid.equals("de") ? 0 : 1, new Estadisticas.Elige() {
            @Override public void k(int i) { col.aj.pon("temarioEjT", i == 0 ? "de" : "db"); rehace.run(); }
        });
        c.addView(s1, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(s1, this, 0, 12, 0, 0);
        View s2 = segmentado(new String[]{tid.equals("de") ? "Un día" : "Por tema", "Al azar"}, mez ? 1 : 0, new Estadisticas.Elige() {
            @Override public void k(int i) { col.aj.pon("temarioEjMez", i == 1); rehace.run(); }
        });
        c.addView(s2, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(s2, this, 0, 8, 0, 0);
        // «Solo lo que repaso»: los días (o las preguntas de los días) con alguna tarjeta de teoría ya empezada en Mazos.
        final boolean solo = col.aj.si("temarioEjSolo", false);
        final java.util.Set<String> rep = solo ? Temario.repasando(this, col.aj, tid) : null;
        View s4 = segmentado(new String[]{"Todo el temario", "Solo lo que repaso"}, solo ? 1 : 0, new Estadisticas.Elige() {
            @Override public void k(int i) { col.aj.pon("temarioEjSolo", i == 1); rehace.run(); }
        });
        c.addView(s4, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(s4, this, 0, 8, 0, 0);
        LinearLayout fm = UI.fila(this);
        fm.setGravity(Gravity.CENTER_VERTICAL);
        fm.addView(UI.texto(this, "Máximo", 14, UI.GRIS));
        final int[] tops = {10, 20, 50, 100};
        int selMax = 1;
        for (int i = 0; i < 4; i++) if (tops[i] == max) selMax = i;
        View s3 = segmentado(new String[]{"10", "20", "50", "100"}, selMax, new Estadisticas.Elige() {
            @Override public void k(int i) { col.aj.pon("temarioEjMax", tops[i]); rehace.run(); }
        });
        fm.addView(s3, UI.lpPeso(1));
        UI.margen(s3, this, 12, 0, 0, 0);
        c.addView(fm, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(fm, this, 0, 8, 0, 6);
        if (solo && rep.isEmpty()) {
            TextView no = UI.texto(this, "Aún no has empezado ninguna tarjeta de " + (tid.equals("de") ? "alemán" : "Databricks") + ". Estudia alguna en Mazos y aquí saldrán los ejercicios de ese día.", 14, UI.GRIS);
            c.addView(no);
            UI.margen(no, this, 0, 18, 0, 6);
            filaHoja(c, h, "Ir a Mazos", "›", new Runnable() { @Override public void run() { col.aj.pon("gramVista", "mazos"); pinta(); } });
            return;
        }
        if (solo) {
            TextView dq = UI.texto(this, rep.size() == 1 ? "Estás repasando 1 día del temario." : "Estás repasando " + rep.size() + " días del temario.", 13.5f, UI.GRIS);
            c.addView(dq);
            UI.margen(dq, this, 0, 8, 0, 0);
        }
        if (tid.equals("db")) {
            if (mez) {
                int n = Temario.preguntasTema(this, -1, rep).size();
                if (n == 0) return;
                TextView b = UI.boton(this, "Empezar " + Math.min(max, n) + " preguntas al azar", true);
                b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    if (h != null) h.cierra();
                    startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "test").putExtra("sec", -1).putExtra("max", max).putExtra("repasando", solo));
                } });
                c.addView(b);
                UI.margen(b, this, 0, 14, 0, 0);
                b.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
                return;
            }
            c.addView(rotuloHoja("Temas del examen"));
            for (int sec = 0; sec < 7; sec++) {
                final int k = sec;
                int n = Temario.preguntasTema(this, sec, rep).size();
                if (solo && n == 0) continue;
                filaHoja(c, h, "Tema " + (sec + 1) + " · " + Temario.SECCIONES[sec], n > 0 ? n + " preguntas" : "aún sin preguntas", n == 0 ? null : new Runnable() {
                    @Override public void run() {
                        startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "test").putExtra("sec", k).putExtra("max", max).putExtra("repasando", solo));
                    }
                });
            }
            return;
        }
        java.util.List<Temario.Dia> dias = new java.util.ArrayList<>();
        for (Temario.Dia d : Temario.dias(this, "de")) if (!Temario.futuro(d) && (!solo || rep.contains(d.id))) dias.add(d);
        if (mez) {
            int fr = 0;
            for (Temario.Dia d : dias) fr += Temario.frases(this, d).size();
            if (fr == 0) return;
            TextView b = UI.boton(this, "Empezar " + Math.min(max, fr) + " frases al azar", true);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (h != null) h.cierra();
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "escribe").putExtra("mezcla", true).putExtra("max", max).putExtra("repasando", solo));
            } });
            c.addView(b);
            UI.margen(b, this, 0, 12, 0, 0);
            b.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            return;
        }
        Temario.Dia sig = null;
        for (Temario.Dia d : dias) if (Temario.progreso(col.aj, d)[0] == 0 && !Temario.frases(this, d).isEmpty()) { sig = d; break; }
        if (sig != null) {
            final Temario.Dia sg = sig;
            // Verde como el resto de botones principales y el título entero (en dos líneas si hace falta).
            TextView b = UI.boton(this, "Siguiente · " + Temario.corta(sg) + "\n" + sg.t, true);
            b.setLineSpacing(UI.dp(this, 2), 1f);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (h != null) h.cierra();
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "escribe").putExtra("dia", sg.id).putExtra("max", max));
            } });
            c.addView(b);
            UI.margen(b, this, 0, 12, 0, 0);
            b.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
        String semana = null;
        for (final Temario.Dia d : dias) {
            String sem = Temario.semana(d);
            if (!sem.equals(semana)) { semana = sem; c.addView(rotuloHoja(sem)); }
            int n = Temario.frases(this, d).size();
            int nota = col.aj.entero("gramNota_" + Temario.idEj(d, -1), -1);
            filaHoja(c, h, Temario.corta(d) + " · " + d.t, n == 0 ? "pronto" : nota >= 0 ? nota + " %" : n + " frases", n == 0 ? null : new Runnable() {
                @Override public void run() {
                    startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "escribe").putExtra("dia", d.id).putExtra("max", max));
                }
            });
        }
        if (solo) return;
        c.addView(rotuloHoja("Temas de siempre"));
        filaHoja(c, h, "Repaso en tarjetas de los temas A1–C1", null, new Runnable() { @Override public void run() {
            startActivity(new Intent(MainActivity.this, GramaticaActivity.class).putExtra("repaso", true).putExtra("nivel", "Todos"));
        } });
    }

    /**
     * Ejercicios en el ordenador: los filtros en la fila de arriba, como en Temario, y debajo una tabla centrada
     * como la de Mazos: primero lo que se puede empezar ya (siguiente, al azar, repaso) y luego los días o los temas.
     */
    void ejerciciosAnchos(LinearLayout fijo, LinearLayout c) {
        final boolean de = !col.aj.texto("temarioEjT", "de").equals("db");
        final int max = col.aj.entero("temarioEjMax", 20);
        final String cosas = de ? "frases" : "preguntas";
        final boolean corto = anchoDp() < 1000;   // ventana pequeña: los filtros, con una palabra
        LinearLayout dos = UI.fila(this);
        dos.addView(desplegable(Temario.NOMBRES[de ? 0 : 1], new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "Ejercicios");
            h.opcion(Temario.NOMBRES[0], de ? "✓" : "frases con hueco", new Runnable() { @Override public void run() { col.aj.pon("temarioEjT", "de"); pinta(); } });
            h.opcion(Temario.NOMBRES[1], de ? "preguntas tipo examen" : "✓", new Runnable() { @Override public void run() { col.aj.pon("temarioEjT", "db"); pinta(); } });
            h.muestra();
        } }), UI.lpPeso(1));
        // Con «Solo lo que repaso» quedan los días (o las preguntas de los días) cuyas tarjetas de teoría ya se han empezado en Mazos.
        final boolean solo = col.aj.si("temarioEjSolo", false);
        final java.util.Set<String> rep = Temario.repasando(this, col.aj, de ? "de" : "db");
        TextView fs = desplegable(corto ? (solo ? "Repaso" : "Todo") : solo ? "Solo lo que repaso" : "Todo el temario", new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "De qué hacer ejercicios");
            h.opcion("Todo el temario", solo ? "también lo que aún no has empezado" : "✓", new Runnable() { @Override public void run() { col.aj.pon("temarioEjSolo", false); pinta(); } });
            h.opcion("Solo lo que repaso", solo ? "✓" : rep.isEmpty() ? "aún no has empezado ninguna tarjeta en Mazos" : rep.size() + (rep.size() == 1 ? " día con tarjetas empezadas en Mazos" : " días con tarjetas empezadas en Mazos"),
                    new Runnable() { @Override public void run() { col.aj.pon("temarioEjSolo", true); pinta(); } });
            h.muestra();
        } });
        dos.addView(fs, UI.lpPeso(1));
        UI.margen(fs, this, 10, 0, 0, 0);
        TextView fm = desplegable(corto ? "Máx. " + max : "Máximo " + max + " " + cosas, new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "Cuántas " + cosas + " cada vez");
            for (final int k : new int[]{10, 20, 50, 100})
                h.opcion("Máximo " + k, k == max ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("temarioEjMax", k); pinta(); } });
            h.muestra();
        } });
        dos.addView(fm, UI.lpPeso(1));
        UI.margen(fm, this, 10, 0, 0, 0);
        fijo.addView(dos, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(dos, this, 0, 12, 0, 0);
        int m = UI.dp(this, margenTabla());
        c.setPadding(m, UI.dp(this, 10), m, UI.dp(this, 28));

        if (solo && rep.isEmpty()) {
            c.addView(rotuloTabla("Lo que estás repasando", ""));
            filaEmpezar(c, "Aún no has empezado ninguna tarjeta de " + (de ? "alemán" : "Databricks"), "Estudia alguna en Gramática › Mazos y aquí saldrán los ejercicios de ese tema.", "Ir a Mazos", new Runnable() {
                @Override public void run() { col.aj.pon("gramVista", "mazos"); pinta(); }
            });
            return;
        }
        final String deDias = rep.size() == 1 ? "del día que estás repasando" : "de los " + rep.size() + " días que estás repasando";
        c.addView(rotuloTabla(de ? "Practicar frases" : "Practicar preguntas", ""));
        if (!de) {
            int n = Temario.preguntasTema(this, -1, solo ? rep : null).size();
            if (n > 0) filaEmpezar(c, "Preguntas mezcladas", Math.min(max, n) + " preguntas " + (solo ? deDias : "de los 7 temas") + ", en orden aleatorio.", "Empezar", new Runnable() { @Override public void run() {
                startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "test").putExtra("sec", -1).putExtra("max", max).putExtra("repasando", solo));
            } });
            c.addView(rotuloTabla("Por temas", "Preguntas"));
            for (int i = 0; i < 7; i++) {
                final int sec = i;
                int k = Temario.preguntasTema(this, i, solo ? rep : null).size();
                if (solo && k == 0) continue;
                filaEjercicio(c, "Tema " + (i + 1), Temario.SECCIONES[i], k == 0 ? "pronto" : "" + k, k == 0 ? null : new Runnable() { @Override public void run() {
                    startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "test").putExtra("sec", sec).putExtra("max", max).putExtra("repasando", solo));
                } });
            }
            return;
        }
        java.util.List<Temario.Dia> dias = new java.util.ArrayList<>();
        for (Temario.Dia d : Temario.dias(this, "de")) if (!Temario.futuro(d) && (!solo || rep.contains(d.id))) dias.add(d);
        Temario.Dia sig = null;
        int total = 0;
        for (Temario.Dia d : dias) {
            int n = Temario.frases(this, d).size();
            total += n;
            if (sig == null && n > 0 && Temario.progreso(col.aj, d)[0] == 0) sig = d;
        }
        if (total > 0) filaEmpezar(c, "Frases mezcladas", Math.min(max, total) + " frases " + (solo ? deDias : "de todos los días") + ". Primero, las que fallaste.", "Empezar", new Runnable() { @Override public void run() {
            startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "escribe").putExtra("mezcla", true).putExtra("max", max).putExtra("repasando", solo));
        } });
        if (sig != null) filaEmpezar(c, "Frases del " + Temario.corta(sig), sig.t + ". Es el primer día que no has practicado.", "Empezar", escribeDia(sig, max));
        if (!solo) filaEmpezar(c, "Frases de gramática general", "De A1 a C1. No son de tu temario.", "Empezar", new Runnable() { @Override public void run() {
            startActivity(new Intent(MainActivity.this, GramaticaActivity.class).putExtra("repaso", true).putExtra("nivel", "Todos"));
        } });
        String semana = null;
        for (Temario.Dia d : dias) {
            String sem = Temario.semana(d);
            if (!sem.equals(semana)) { c.addView(rotuloTabla(sem, semana == null ? "Mejor nota" : "")); semana = sem; }
            boolean hay = !Temario.frases(this, d).isEmpty();
            int nota = col.aj.entero("gramNota_" + Temario.idEj(d, -1), -1);
            filaEjercicio(c, Temario.corta(d), d.t, !hay ? "pronto" : nota >= 0 ? nota + " %" : "", hay ? escribeDia(d, max) : null);
        }
    }

    Runnable escribeDia(final Temario.Dia d, final int max) {
        return new Runnable() { @Override public void run() {
            startActivity(new Intent(MainActivity.this, TemarioActivity.class).putExtra("modo", "escribe").putExtra("dia", d.id).putExtra("max", max));
        } };
    }

    /** Rótulo de un grupo de la tabla de ejercicios, con el nombre de la columna de la derecha, y la raya debajo. */
    View rotuloTabla(String t, String derecha) {
        LinearLayout todo = UI.columna(this), f = UI.fila(this);
        TextView a = rotuloHoja(t);
        f.addView(a, UI.lpPeso(1));
        f.addView(UI.texto(this, derecha, 12, UI.GRIS));
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 8), UI.dp(this, 26), UI.dp(this, 8), UI.dp(this, 8));
        todo.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        todo.addView(UI.linea(this));
        return todo;
    }

    /** Fila de la tabla de ejercicios: la fecha o el número en su columna, el tema y, a la derecha, la nota; sin acción, apagada. */
    void filaEjercicio(LinearLayout c, String izq, String texto, String der, Runnable accion) {
        LinearLayout f = UI.fila(this);
        TextView a = UI.texto(this, izq, 14, UI.GRIS);
        a.setSingleLine(true);
        f.addView(a, new LinearLayout.LayoutParams(UI.dp(this, 96), ViewGroup.LayoutParams.WRAP_CONTENT));
        TextView t = UI.texto(this, texto, 16, UI.TINTA);
        t.setSingleLine(true);
        t.setEllipsize(android.text.TextUtils.TruncateAt.END);
        f.addView(t, UI.lpPeso(1));
        ponFilaTabla(c, f, UI.texto(this, der, 14, UI.GRIS), accion);
    }

    /** Fila para empezar algo ya: qué es, explicado debajo, y la acción en verde a la derecha. */
    void filaEmpezar(LinearLayout c, String titulo, String explica, String boton, Runnable accion) {
        LinearLayout f = UI.fila(this), txt = UI.columna(this);
        TextView t = UI.texto(this, titulo, 16, UI.TINTA);
        t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        txt.addView(t);
        TextView e = UI.texto(this, explica, 14, UI.GRIS);
        txt.addView(e);
        UI.margen(e, this, 0, 3, 0, 0);
        f.addView(txt, UI.lpPeso(1));
        TextView d = UI.texto(this, boton, 15, UI.VERDE);
        d.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        ponFilaTabla(c, f, d, accion);
    }

    private void ponFilaTabla(LinearLayout c, LinearLayout f, TextView der, final Runnable accion) {
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 8), UI.dp(this, 12), UI.dp(this, 8), UI.dp(this, 12));
        der.setSingleLine(true);
        f.addView(der);
        UI.margen(der, this, 16, 0, 0, 0);
        if (accion == null) f.setAlpha(0.45f);
        else {
            UI.pulsable(f);
            f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { accion.run(); } });
        }
        c.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        c.addView(UI.linea(this));
    }

    /** Fila de la hoja de ejercicios: el texto se corta con «…» y el detalle va a la derecha; sin acción, apagada. */
    void filaHoja(final LinearLayout cu, final Hoja h, String texto, String detalle, final Runnable accion) {
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(0, UI.dp(this, 13), 0, UI.dp(this, 13));
        TextView t = UI.texto(this, texto, 15, UI.TINTA);
        t.setMaxLines(1);
        t.setEllipsize(android.text.TextUtils.TruncateAt.END);
        f.addView(t, UI.lpPeso(1));
        if (detalle != null) {
            TextView d = UI.texto(this, detalle, 13.5f, UI.GRIS);
            d.setMaxLines(1);
            f.addView(d);
            UI.margen(d, this, 12, 0, 0, 0);
        }
        if (accion == null) f.setAlpha(0.45f);
        else {
            UI.pulsable(f);
            f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { if (h != null) h.cierra(); accion.run(); } });
        }
        if (cu.getChildCount() > 0 && !(cu.getChildAt(cu.getChildCount() - 1) instanceof TextView)) cu.addView(UI.linea(this));
        cu.addView(f);
    }

    TextView rotuloHoja(String t) {
        TextView tv = UI.texto(this, t.toUpperCase(new Locale("es", "ES")), 11.5f, UI.GRIS);
        tv.setLetterSpacing(0.08f);
        tv.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        UI.margen(tv, this, 0, 18, 0, 2);
        return tv;
    }

    void listaGramatica(LinearLayout c, String nivel, String cat, String busca) {
        c.removeAllViews();
        String b = Espanol.sinTildes(busca.trim().toLowerCase(java.util.Locale.ROOT));
        java.util.List<Lecciones.Tema> l = new java.util.ArrayList<>();
        for (Lecciones.Tema t : Lecciones.temas) {
            if (!nivel.equals("Todos") && !nivel.equals(t.nivel)) continue;
            if (!cat.equals("Todos") && !cat.equals(t.cat)) continue;
            if (!b.isEmpty()) {
                String todo = Espanol.sinTildes((t.titulo + " " + t.para + " " + t.resumen + " " + t.cat).toLowerCase(java.util.Locale.ROOT));
                boolean ok = true;
                for (String w : b.split("\\s+")) {
                    // "adjetivos" encuentra "adjetivo": basta la raíz de la palabra buscada.
                    String raiz = w.length() > 5 ? w.substring(0, w.length() - 2) : w;
                    if (!todo.contains(raiz)) ok = false;
                }
                if (!ok) continue;
            }
            l.add(t);
        }
        if (l.isEmpty()) {
            TextView t = UI.texto(this, b.isEmpty() ? "No hay temas con estos filtros." : "No hay temas con «" + busca.trim() + "».", 14, UI.GRIS);
            c.addView(t);
            UI.margen(t, this, 0, 16, 0, 0);
            return;
        }
        // Agrupar por categoría en el orden de Lecciones.categorias.
        java.util.List<String> orden = new java.util.ArrayList<>(Lecciones.categorias);
        for (Lecciones.Tema t : l) if (!orden.contains(t.cat)) orden.add(t.cat);
        int hechos = 0;
        for (Lecciones.Tema t : l) if (Lecciones.nota(col.aj, t.id) >= 0) hechos++;
        // En qué días del temario de alemán sale cada tema.
        java.util.Map<String, java.util.List<Temario.Dia>> usos = new java.util.HashMap<>();
        for (Temario.Dia d : Temario.dias(this, "de")) for (String r : d.rel) {
            if (!usos.containsKey(r)) usos.put(r, new java.util.ArrayList<Temario.Dia>());
            usos.get(r).add(d);
        }
        TextView info = UI.texto(this, l.size() + (l.size() == 1 ? " tema" : " temas") + " · " + hechos + " practicados", 13, UI.GRIS);
        c.addView(info);
        UI.margen(info, this, 0, 14, 0, 0);
        for (String k : orden) {
            boolean cabecera = false;
            for (final Lecciones.Tema t : l) {
                if (!k.equals(t.cat)) continue;
                if (!cabecera && cat.equals("Todos")) {
                    TextView h = UI.texto(this, k.toUpperCase(java.util.Locale.ROOT), 11.5f, UI.GRIS);
                    h.setTypeface(h.getTypeface(), Typeface.BOLD);
                    h.setLetterSpacing(0.08f);
                    c.addView(h);
                    UI.margen(h, this, 0, 16, 0, 0);
                }
                cabecera = true;
                int nota = Lecciones.nota(col.aj, t.id);
                LinearLayout f = UI.fila(this);
                f.setGravity(Gravity.CENTER_VERTICAL);
                f.setPadding(0, UI.dp(this, 9), 0, UI.dp(this, 9));
                LinearLayout iz = UI.columna(this);
                TextView n = UI.texto(this, t.titulo, 15.5f, UI.TINTA);
                n.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                iz.addView(n);
                // Segunda línea: nivel · qué es · en qué días del temario (en su color), todo junto.
                android.text.SpannableStringBuilder sbt = new android.text.SpannableStringBuilder(t.nivel + " · " + (t.para.isEmpty() ? t.resumen : t.para));
                java.util.List<Temario.Dia> us = usos.get(t.id);
                if (us != null) {
                    int a0 = sbt.length();
                    sbt.append(" · ");
                    for (int i = 0; i < us.size(); i++) sbt.append(i > 0 ? ", " : "").append(Temario.corta(us.get(i)));
                    sbt.setSpan(new android.text.style.ForegroundColorSpan(Temario.color(us.get(0))), a0 + 3, sbt.length(), android.text.Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
                }
                TextView sub = UI.texto(this, "", 13, UI.GRIS);
                sub.setText(sbt);
                sub.setMaxLines(2);
                sub.setEllipsize(android.text.TextUtils.TruncateAt.END);
                iz.addView(sub);
                UI.margen(sub, this, 0, 1, 0, 0);
                f.addView(iz, UI.lpPeso(1));
                LinearLayout de = UI.columna(this);
                de.setGravity(Gravity.END);
                if (nota >= 0) de.addView(UI.texto(this, nota + " %", 15, nota >= 60 ? UI.VERDE : UI.ROJO));
                else de.addView(UI.texto(this, Lecciones.leido(col.aj, t.id) ? "Leído" : "Nuevo", 13, UI.GRIS));
                f.addView(de);
                UI.margen(de, this, 12, 0, 0, 0);
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                    startActivity(new Intent(MainActivity.this, GramaticaActivity.class).putExtra("id", t.id));
                } });
                c.addView(f);
                c.addView(UI.linea(this));
            }
        }
    }

    /** Los dos desplegables de examen y nivel (en Examen y en Progreso › Exámenes). */
    View filtrosExamen(final Examen.Tipo tipo, final String nivel) {
        LinearLayout filtros = UI.fila(this);
        final boolean db = tipo == null && col.aj.texto("exExamen", "").equals("databricks");
        TextView fe = desplegable(db ? "Databricks" : tipo == null ? "Examen" : tipo.nombre, new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Examen");
                for (final Examen.Tipo t : Examen.tipos)
                    h.opcion(t.nombre, t == tipo ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("exExamen", t.id); pinta(); } });
                int n = Temario.examenes(MainActivity.this).length();
                if (n > 0) h.opcion("Databricks", db ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("exExamen", "databricks"); pinta(); } });
                h.muestra();
            }
        });
        filtros.addView(fe, UI.lpPeso(1));
        TextView fn = desplegable(nivel, new View.OnClickListener() {
            @Override public void onClick(View v) {
                if (db) {
                    Hoja h = new Hoja(MainActivity.this, "Certificación");
                    h.opcion("Data Engineer Associate", "✓", new Runnable() { @Override public void run() { } });
                    h.muestra();
                    return;
                }
                Hoja h = new Hoja(MainActivity.this, "Nivel");
                for (final String n : Examen.NIVELES) {
                    int hay = tipo == null ? 0 : Examen.de(tipo.id, n, null).size();
                    h.opcion(n, n.equals(nivel) ? "✓" : hay == 0 ? "próximamente" : null, new Runnable() { @Override public void run() { col.aj.pon("exNivel", n); pinta(); } });
                }
                h.muestra();
            }
        });
        filtros.addView(fn, UI.lpPeso(1));
        UI.margen(fn, this, 8, 0, 0, 0);
        filtros.setLayoutParams(new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ((LinearLayout.LayoutParams) filtros.getLayoutParams()).topMargin = UI.dp(this, 10);
        return filtros;
    }

    /** Barra fina de avance, como la de los submazos. */
    View barraFina(final float f) {
        View v = new View(this) {
            final android.graphics.Paint pa = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                float h = getHeight(), w = getWidth();
                pa.setColor(UI.LINEA);
                cv.drawRoundRect(0, 0, w, h, h / 2, h / 2, pa);
                if (f > 0) { pa.setColor(UI.VERDE); cv.drawRoundRect(0, 0, Math.max(h, w * Math.min(1f, f)), h, h / 2, h / 2, pa); }
            }
        };
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, 170), UI.dp(this, 3));
        lp.topMargin = UI.dp(this, 8);
        v.setLayoutParams(lp);
        return v;
    }

    void eligeModelo(final String examen, final String nivel, final Examen.Modulo mo) {
        final Hoja h = new Hoja(this, mo.nombre + " · " + mo.minutos + " min");
        // Modo prueba (tocar palabra → traducción) con un interruptor visible. ExamenActivity lee "exPrueba".
        LinearLayout fp = UI.fila(this);
        fp.setGravity(Gravity.CENTER_VERTICAL);
        fp.setPadding(0, UI.dp(this, 8), 0, UI.dp(this, 8));
        LinearLayout tx = UI.columna(this);
        tx.addView(UI.texto(this, "Modo prueba", 15.5f, UI.TINTA));
        TextView ex = UI.texto(this, "Toca una palabra del examen para traducirla y añadirla a tus mazos", 13, UI.GRIS);
        tx.addView(ex);
        fp.addView(tx, UI.lpPeso(1));
        final android.widget.Switch sw = new android.widget.Switch(this);
        sw.setChecked(col.aj.si("exPrueba", false));
        final Runnable tinte = new Runnable() { @Override public void run() {
            sw.setThumbTintList(android.content.res.ColorStateList.valueOf(sw.isChecked() ? UI.VERDE : UI.BORDE));
            sw.setTrackTintList(android.content.res.ColorStateList.valueOf(sw.isChecked() ? UI.VERDE_CLARO : UI.LINEA));
        } };
        tinte.run();
        sw.setOnCheckedChangeListener(new android.widget.CompoundButton.OnCheckedChangeListener() {
            @Override public void onCheckedChanged(android.widget.CompoundButton b, boolean si) { col.aj.pon("exPrueba", si); tinte.run(); }
        });
        fp.addView(sw);
        UI.margen(sw, this, 12, 0, 0, 0);
        fp.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { sw.toggle(); } });
        h.anade(fp);
        // Dos caminos: el examen completo del módulo (modelos) o un Teil suelto (20 ejercicios propios por Teil).
        final java.util.List<Examen.Modelo> modelos = Examen.de(examen, nivel, mo.id);
        int hechos = 0;
        for (Examen.Modelo e : modelos) if (Examen.nota(col.aj, e.id) >= 0) hechos++;
        h.opcion("Examen completo", modelos.size() + " modelos · " + hechos + " hechos", new Runnable() { @Override public void run() {
            Hoja h2 = new Hoja(MainActivity.this, mo.nombre + " · examen completo");
            for (final Examen.Modelo e : modelos) {
                int n = Examen.nota(col.aj, e.id);
                h2.opcion(e.titulo, n < 0 ? "sin hacer" : "mejor nota " + n + " %", new Runnable() { @Override public void run() { abreExamen(e.id); } });
            }
            h2.muestra();
        } });
        int nt = modelos.isEmpty() ? 0 : modelos.get(0).teile.size();
        if (nt > 0) h.opcion("Por Teil", "Teil 1–" + nt + " por separado", new Runnable() { @Override public void run() { eligeTeil(examen, nivel, mo, modelos.get(0)); } });
        h.muestra();
    }

    void abreExamen(String id) {
        java.util.ArrayList<String> ids = new java.util.ArrayList<>();
        ids.add(id);
        startActivity(new Intent(MainActivity.this, ExamenActivity.class).putStringArrayListExtra("ids", ids));
    }

    /** Por Teil: primero qué Teil, luego cuál de sus ejercicios (distintos de los exámenes completos). */
    void eligeTeil(final String examen, final String nivel, final Examen.Modulo mo, Examen.Modelo modelo) {
        Hoja h = new Hoja(this, mo.nombre + " · por Teil");
        for (int i = 1; i <= modelo.teile.size(); i++) {
            final int teil = i;
            final java.util.List<Examen.Modelo> pr = Examen.practicas(examen, nivel, mo.id, teil);
            int hechas = 0;
            for (Examen.Modelo e : pr) if (Examen.nota(col.aj, e.id) >= 0) hechas++;
            String nombre = "Teil " + teil;
            String t = modelo.teile.get(i - 1).titulo;
            if (t != null && !t.isEmpty() && !t.equalsIgnoreCase(nombre)) nombre = t.startsWith("Teil") ? t : nombre + " · " + t;
            h.opcion(nombre, pr.isEmpty() ? "en preparación" : hechas + " de " + pr.size() + " hechos", new Runnable() { @Override public void run() {
                if (pr.isEmpty()) {
                    android.widget.Toast.makeText(MainActivity.this, "Los ejercicios de este Teil aún no están; llegan en la próxima versión.", android.widget.Toast.LENGTH_LONG).show();
                    return;
                }
                Hoja h2 = new Hoja(MainActivity.this, mo.nombre + " · Teil " + teil);
                for (final Examen.Modelo e : pr) {
                    int n = Examen.nota(col.aj, e.id);
                    h2.opcion(e.titulo, n < 0 ? "sin hacer" : "mejor " + n + " %", new Runnable() { @Override public void run() { abreExamen(e.id); } });
                }
                h2.muestra();
            } });
        }
        h.muestra();
    }

    /** Pagina con scroll, titulo en mayusculas a la izquierda y algo a la derecha. */
    /** Título y filtros fijos arriba; solo el contenido se desplaza. {todo, fijo, contenido}. */
    LinearLayout[] paginaFija(ScrollView sv, String titulo, View derecha) {
        LinearLayout todo = UI.columna(this);
        LinearLayout fijo = Plataforma.cabecera(this);
        int lado = UI.dp(this, Plataforma.ancho(this) ? 32 : 20);
        fijo.setPadding(lado, UI.dp(this, Plataforma.ancho(this) ? 14 : 20), lado, UI.dp(this, 12));
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        // En el ordenador la pestaña abierta ya dice dónde estás: el título no se repite.
        TextView tt = UI.texto(this, Plataforma.pestanasArriba(this) && java.util.Arrays.asList(PESTANAS).contains(titulo) ? "" : titulo, 22, UI.TINTA);
        tt.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        cab.addView(tt, UI.lpPeso(1f));
        if (derecha != null) cab.addView(derecha);
        fijo.addView(cab);
        todo.addView(fijo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        todo.addView(UI.linea(this));
        LinearLayout c = UI.columna(this);
        c.setPadding(lado, 0, lado, UI.dp(this, 28));
        sv.addView(c);
        sv.setFillViewport(true);
        todo.addView(sv, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        return new LinearLayout[]{todo, fijo, c};
    }

    /** Desplegable: el mismo en Tarjetas y Progreso. */
    TextView desplegable(String texto, View.OnClickListener al) {
        // La flecha va aparte (a la derecha), así si el texto no cabe se corta el texto y no la flecha.
        TextView v = UI.texto(this, texto, 14, UI.TINTA);
        v.setSingleLine(true);
        v.setEllipsize(android.text.TextUtils.TruncateAt.END);
        final android.graphics.Paint fp = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
        fp.setColor(UI.GRIS);
        final int lado = UI.dp(this, 10);
        android.graphics.drawable.Drawable flecha = new android.graphics.drawable.Drawable() {
            @Override public void draw(android.graphics.Canvas cv) {
                android.graphics.Rect b = getBounds();
                android.graphics.Path pa = new android.graphics.Path();
                pa.moveTo(b.left, b.top + b.height() * 0.3f);
                pa.lineTo(b.right, b.top + b.height() * 0.3f);
                pa.lineTo(b.exactCenterX(), b.top + b.height() * 0.8f);
                pa.close();
                cv.drawPath(pa, fp);
            }
            @Override public void setAlpha(int a) { }
            @Override public void setColorFilter(android.graphics.ColorFilter cf) { }
            @Override public int getOpacity() { return android.graphics.PixelFormat.TRANSLUCENT; }
            @Override public int getIntrinsicWidth() { return lado; }
            @Override public int getIntrinsicHeight() { return lado; }
        };
        v.setCompoundDrawablesWithIntrinsicBounds(null, null, flecha, null);
        v.setCompoundDrawablePadding(UI.dp(this, 8));
        v.setBackground(UI.borde(UI.BLANCO, UI.BORDE, 10, this));
        v.setPadding(UI.dp(this, 12), UI.dp(this, 9), UI.dp(this, 12), UI.dp(this, 9));
        UI.pulsable(v);
        v.setOnClickListener(al);
        return v;
    }

    /** "+" de añadir, igual en todas las páginas. */
    TextView botonMas(View.OnClickListener al) {
        TextView mas = UI.texto(this, "+", 28, UI.TINTA);
        mas.setGravity(Gravity.CENTER);
        mas.setContentDescription("Añadir");
        UI.pulsable(mas);
        mas.setOnClickListener(al);
        mas.setLayoutParams(new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
        return mas;
    }

    LinearLayout pagina(ScrollView sv, String titulo, View derecha) {
        LinearLayout c = UI.columna(this);
        c.setPadding(UI.dp(this, 20), UI.dp(this, 20), UI.dp(this, 20), UI.dp(this, 28));
        sv.addView(c);
        sv.setFillViewport(true);
        LinearLayout cab = UI.fila(this);
        cab.setGravity(Gravity.CENTER_VERTICAL);
        // En el ordenador la pestaña abierta ya dice dónde estás: el título no se repite.
        TextView tt = UI.texto(this, Plataforma.pestanasArriba(this) && java.util.Arrays.asList(PESTANAS).contains(titulo) ? "" : titulo, 22, UI.TINTA);
        tt.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        cab.addView(tt, UI.lpPeso(1f));
        if (derecha != null) cab.addView(derecha);
        c.addView(cab);
        return c;
    }

    TextView seccion(LinearLayout c, String t) {
        TextView s = UI.texto(this, t.toUpperCase(Locale.ROOT), 11.5f, UI.GRIS);
        s.setLetterSpacing(0.08f);
        s.setTypeface(s.getTypeface(), Typeface.BOLD);
        c.addView(s);
        UI.margen(s, this, 2, 26, 0, 8);
        return s;
    }

    LinearLayout tarjeta(LinearLayout c) {
        LinearLayout t = UI.columna(this);
        t.setBackground(UI.borde(UI.BLANCO, UI.LINEA, 16, this));
        c.addView(t, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return t;
    }

    String fecha() {
        String s = new SimpleDateFormat("EEE d MMM", new Locale("es", "ES")).format(new Date()).replace(".", "");
        return s;
    }

    // ---------------- Sin coleccion ----------------

    View vacio() {
        ScrollView sv = new ScrollView(this);
        LinearLayout c = pagina(sv, UI.APP, cabeceraInicio());
        final boolean conectado = Plataforma.ORDENADOR && Nube.disponible() && Nube.conectada(this);
        if (Plataforma.ORDENADOR && Plataforma.ancho(this)) { int g = UI.dp(this, margenTabla()); c.setPadding(g, c.getPaddingTop(), g, c.getPaddingBottom()); }
        TextView h = UI.negrita(this, conectado ? "Faltan las tarjetas del móvil" : Plataforma.ORDENADOR ? "Trae tus tarjetas del móvil" : "Trae tus tarjetas de AnkiDroid", 26, UI.TINTA);
        c.addView(h);
        UI.margen(h, this, 0, 28, 0, 0);
        String correo = conectado ? Nube.cuenta(this).optString("correo") : "";
        TextView p = UI.texto(this, conectado ? "Este ordenador ya está conectado" + (correo.isEmpty() ? "" : " con " + correo) + ", pero en esa cuenta aún no hay tarjetas." : "Se importan tus mazos tal cual: tarjetas, progreso, estadísticas, audio e imágenes.", 15, UI.GRIS);
        c.addView(p);
        UI.margen(p, this, 0, 8, 0, 0);
        LinearLayout pasos = tarjeta(c);
        UI.margen(pasos, this, 0, 22, 0, 0);
        pasos.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        String[] ps = {"En AnkiDroid: Mazos › ⋮ › Exportar colección.", "Marca \"Incluir multimedia\" y \"Compatibilidad con versiones antiguas\".", "Aquí: Importar y elige el archivo .colpkg o .apkg."};
        if (Plataforma.ORDENADOR) ps = new String[]{"En Memo del móvil: Ajustes › Datos y copias › Sincronizar, y entra con tu cuenta de Google.", "Aquí: pulsa Entrar con Google y usa la misma cuenta. Llegará todo: tarjetas, progreso, fotos y audios.", "Si prefieres un archivo, suéltalo encima de esta ventana o pulsa Importar. También valen los de Anki."};
        if (conectado) ps = new String[]{"En Memo del móvil: Ajustes › Datos y copias › Sincronizar.", "Entra allí con la misma cuenta de Google y marca la casilla de Drive.", "Cuando el móvil diga que tus tarjetas ya están en la nube, pulsa aquí Sincronizar ahora."};
        for (int i = 0; i < ps.length; i++) {
            if (i > 0) pasos.addView(UI.linea(this));
            LinearLayout f = UI.fila(this);
            f.setPadding(UI.dp(this, 16), UI.dp(this, 14), UI.dp(this, 16), UI.dp(this, 14));
            TextView n = UI.chipColor(this, String.valueOf(i + 1), UI.VERDE, UI.VERDE_SUAVE);
            f.addView(n);
            TextView t = UI.texto(this, ps[i], 14, UI.TINTA);
            f.addView(t, UI.lpPeso(1));
            UI.margen(t, this, 12, 0, 0, 0);
            ((LinearLayout.LayoutParams) t.getLayoutParams()).weight = 1;
            ((LinearLayout.LayoutParams) t.getLayoutParams()).width = 0;
            pasos.addView(f);
        }
        // En el ordenador, lo primero es entrar con la cuenta; en el móvil, importar (y la nube si ya se usaba en otro aparato).
        final boolean nubeAntes = Plataforma.ORDENADOR && Nube.disponible();
        TextView b = UI.boton(this, "Importar", !nubeAntes), m = UI.boton(this, conectado ? "Sincronizar ahora" : "Entrar con Google", nubeAntes);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { eligeArchivo(); } });
        m.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { nube.sincroniza(); } });
        TextView[] bs = !Nube.disponible() ? new TextView[]{b} : nubeAntes ? new TextView[]{m, b} : new TextView[]{b, m};
        for (int i = 0; i < bs.length; i++) {
            c.addView(bs[i]);
            UI.margen(bs[i], this, 0, i == 0 ? 22 : 8, 0, 0);
            bs[i].getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
        return sv;
    }

    // ---------------- Mazos ----------------

    /** El engranaje de Ajustes, arriba a la derecha de cada pestaña (Mazos, Gramática, Examen y Progreso). */
    /** El engranaje de la cabecera; null en el ordenador, donde va arriba con las pestañas. */
    View engranaje() {
        if (Plataforma.pestanasArriba(this)) return null;
        View g = botonAjustes();
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44));
        lp.leftMargin = UI.dp(this, 4);
        lp.rightMargin = UI.dp(this, -10);
        lp.topMargin = UI.dp(this, -6);
        lp.bottomMargin = UI.dp(this, -6);
        g.setLayoutParams(lp);
        return g;
    }

    android.widget.ImageView botonAjustes() {
        android.widget.ImageView g = new android.widget.ImageView(this);
        g.setImageResource(getResources().getIdentifier("engranaje", "drawable", getPackageName()));
        g.setColorFilter(UI.TINTA);
        g.setScaleType(android.widget.ImageView.ScaleType.CENTER_INSIDE);
        g.setPadding(UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10));
        g.setContentDescription("Ajustes");
        UI.pulsable(g);
        g.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { ajSec = -1; vaA(AJUSTES); } });
        return g;
    }

    /** Tarjetas, + y engranaje de Ajustes, arriba a la derecha del inicio. */
    View.OnClickListener anadir;
    View cabeceraInicio() {
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        android.widget.ImageView tj = new android.widget.ImageView(this);
        tj.setImageResource(getResources().getIdentifier("tarjetas", "drawable", getPackageName()));
        tj.setColorFilter(UI.TINTA);
        tj.setScaleType(android.widget.ImageView.ScaleType.CENTER_INSIDE);
        tj.setPadding(UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10));
        tj.setContentDescription("Tarjetas");
        UI.pulsable(tj);
        tj.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { mazoBusca = null; busqueda = ""; vaA(TARJETAS); } });
        f.addView(tj, new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
        UI.margen(tj, this, 0, 0, 2, 0);
        f.addView(botonMas(new View.OnClickListener() { @Override public void onClick(View v) { if (anadir != null) anadir.onClick(v); } }));
        View aj = engranaje();
        if (aj != null) f.addView(aj);
        return f;
    }

    View mazos() {
        ScrollView sv = new ScrollView(this);
        final boolean ancha = Plataforma.ancho(this);
        LinearLayout[] pg = ancha ? paginaFija(sv, UI.APP, cabeceraInicio()) : null;
        LinearLayout c = ancha ? pg[2] : pagina(sv, UI.APP, cabeceraInicio());
        final Col.Deck principal = principal();
        if (ancha) { int m = UI.dp(this, margenTabla()); c.setPadding(m, UI.dp(this, 10), m, UI.dp(this, 28)); pg[1].setPadding(m, UI.dp(this, 14), m, UI.dp(this, 12)); }
        composicion = null;
        // Cabecera de columnas (también sirve para soltar un mazo y sacarlo arriba).
        LinearLayout cabM = UI.fila(this);
        cabM.setGravity(Gravity.BOTTOM);
        cabM.setPadding(UI.dp(this, 26), 0, UI.dp(this, 2), UI.dp(this, 8));   // 26 = columna de la flecha: alineado con los nombres
        // Sin rótulos: solo aparece al arrastrar un mazo, para sacarlo arriba del todo.
        TextView s = UI.texto(this, "", 12, UI.GRIS);
        cabM.addView(s, UI.lpPeso(1));
        rotulosColumnas(cabM);
        anadir = new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Añadir");
                h.baldosas(new String[]{"nav_mazos", "tarjetas"}, new String[]{"Mazo", "Tarjeta"},
                        new String[]{"Crear o importar", "Manual, PDF o foto"},
                        new Runnable[]{
                                new Runnable() { @Override public void run() { anadirMazo(); } },
                                new Runnable() { @Override public void run() { anadirTarjeta(principal != null ? principal : primeraHoja(), refresca); } }});
                h.muestra();
            }
        };
        final TextView sTit = s;
        cabM.setOnDragListener(new View.OnDragListener() {
            @Override public boolean onDrag(View v, android.view.DragEvent e) {
                Object o = e.getLocalState();
                if (!(o instanceof Col.Deck)) return false;
                final Col.Deck arr = (Col.Deck) o;
                switch (e.getAction()) {
                    case android.view.DragEvent.ACTION_DRAG_STARTED:
                        if (arr.padre != null) sTit.setText("Suelta aquí: arriba del todo");
                        return arr.padre != null;
                    case android.view.DragEvent.ACTION_DRAG_ENTERED: sTit.setTextColor(UI.VERDE); return true;
                    case android.view.DragEvent.ACTION_DRAG_EXITED: sTit.setTextColor(UI.GRIS); return true;
                    case android.view.DragEvent.ACTION_DRAG_ENDED: sTit.setText(""); sTit.setTextColor(UI.GRIS); return true;
                    case android.view.DragEvent.ACTION_DROP:
                        sTit.postDelayed(new Runnable() { @Override public void run() { mueve(arr, null); } }, 50);
                        return true;
                }
                return true;
            }
        });
        c.addView(cabM);
        UI.margen(cabM, this, 0, 8, 0, 0);
        ((LinearLayout.LayoutParams) cabM.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;

        LinearLayout lista = UI.columna(this);
        c.addView(lista, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        lista.addView(UI.linea(this));
        boolean primero = true;
        for (Col.Deck d : col.raices) {
            if (oculto(d)) continue;
            primero = filaMazo(lista, d, primero);
        }
        lista.addView(UI.linea(this));
        TextView hoy = UI.texto(this, hoyEstudiado(), 12.5f, UI.GRIS);
        c.addView(hoy);
        UI.margen(hoy, this, 0, 16, 0, 0);
        return ancha ? pg[0] : sv;
    }

    final Runnable refresca = new Runnable() { @Override public void run() { col.cuenta(); pinta(); } };

    /** + › Mazo: crear uno nuevo o importar de AnkiDroid. */
    void anadirMazo() {
        Hoja h = new Hoja(this, "Mazo");
        h.baldosas(new String[]{"nuevo_mazo", "importar"}, new String[]{"Crear mazo", "Importar"},
                new String[]{"Vacío, con nombre", ".apkg o .colpkg"},
                new Runnable[]{
                        new Runnable() { @Override public void run() {
                            Editor.nuevoMazo(MainActivity.this, new Editor.MazoHecho() {
                                @Override public void listo(Col.Deck d) { refresca.run(); Toast.makeText(MainActivity.this, "Mazo " + col.nombre(d) + " creado", Toast.LENGTH_SHORT).show(); }
                            });
                        } },
                        new Runnable() { @Override public void run() { eligeArchivo(); } }});
        h.muestra();
    }

    /** + › Tarjeta: a mano, desde un PDF o con la cámara. */
    void anadirTarjeta(final Col.Deck mazo, final Runnable hecho) {
        Hoja h = new Hoja(this, "Añadir tarjetas");
        h.baldosas(new String[]{"archivo", "camara", "lapiz"},
                new String[]{"PDF o imagen", Plataforma.ORDENADOR ? "Pegar imagen" : "Hacer foto", "Manual"},
                new String[]{"Lee el texto", Plataforma.ORDENADOR ? "Un recorte copiado" : "A una página", "Escribir la tarjeta"},
                new Runnable[]{
                        new Runnable() { @Override public void run() { Captura.archivo(MainActivity.this); } },
                        new Runnable() { @Override public void run() { Captura.camara(MainActivity.this); } },
                        new Runnable() { @Override public void run() { Editor.nueva(MainActivity.this, mazo, hecho); } }});
        h.muestra();
    }

    boolean oculto(Col.Deck d) { return col.oculto(d); }

    /** El botón grande sigue con el último mazo que estudiaste; si no tiene nada pendiente,
     *  el que tenga más repasos y tarjetas aprendiendo (lo que caduca), y solo después nuevas. */
    static final String[] MODOS = {"El último que estudié", "En el orden que yo elija", "No mostrar el botón"};

    /** Orden que eligió el usuario para el botón; los mazos que no estén en la lista van al final. */
    java.util.List<Col.Deck> ordenEstudio() {
        java.util.List<Col.Deck> r = new java.util.ArrayList<>();
        for (String s : col.aj.texto("ordenEstudio", "").split(","))
            try { Col.Deck d = col.mazos.get(Long.parseLong(s.trim())); if (d != null && !r.contains(d)) r.add(d); } catch (NumberFormatException e) { /* nada */ }
        for (Col.Deck d : col.hojasOrdenadas().values()) if (!r.contains(d)) r.add(d);
        return r;
    }

    void guardaOrden(java.util.List<Col.Deck> ord) {
        StringBuilder sb = new StringBuilder();
        for (Col.Deck d : ord) { if (sb.length() > 0) sb.append(','); sb.append(d.id); }
        col.aj.pon("ordenEstudio", sb.toString());
    }

    void eligeModo() {
        Hoja h = new Hoja(this, "Botón Estudiar");
        final int m = col.aj.entero("modoEstudiar", 0);
        for (int i = 0; i < MODOS.length; i++) {
            final int k = i;
            h.opcion(MODOS[i], m == i ? "✓" : null, new Runnable() {
                @Override public void run() { col.aj.pon("modoEstudiar", k); if (k == 1) ordenaEstudio(); else pinta(); }
            });
        }
        h.muestra();
    }

    /** Lista de mazos con flechas: el botón Estudiar coge el primero que tenga algo para hoy. */
    void ordenaEstudio() {
        final Hoja h = new Hoja(this, "Orden para estudiar");
        TextView ex = UI.texto(this, "El botón coge el primer mazo de la lista que tenga tarjetas para hoy. Un mazo padre incluye sus submazos.", 13.5f, UI.GRIS);
        h.anade(ex);
        UI.margen(ex, this, 0, 0, 0, 8);
        final LinearLayout lista = UI.columna(this);
        final java.util.List<Col.Deck> ord = ordenEstudio();
        final Runnable[] pintaLista = new Runnable[1];
        pintaLista[0] = new Runnable() {
            @Override public void run() {
                lista.removeAllViews();
                int pos = 0;
                for (int i = 0; i < ord.size(); i++) {
                    final Col.Deck d = ord.get(i);
                    if (oculto(d)) continue;
                    if (pos > 0) lista.addView(UI.linea(MainActivity.this));
                    pos++;
                    LinearLayout f = UI.fila(MainActivity.this);
                    f.setGravity(Gravity.CENTER_VERTICAL);
                    f.setPadding(0, UI.dp(MainActivity.this, 6), 0, UI.dp(MainActivity.this, 6));
                    TextView num = UI.texto(MainActivity.this, pos + "", 14, UI.GRIS);
                    f.addView(num, new LinearLayout.LayoutParams(UI.dp(MainActivity.this, 26), ViewGroup.LayoutParams.WRAP_CONTENT));
                    TextView nom = UI.texto(MainActivity.this, col.nombreLargo(d), 15, UI.TINTA);
                    nom.setMaxLines(2);
                    f.addView(nom, UI.lpPeso(1));
                    final int idx = i;
                    String[] fl = {"↑", "↓"};
                    for (int j = 0; j < 2; j++) {
                        final int dir = j == 0 ? -1 : 1;
                        TextView b = UI.texto(MainActivity.this, fl[j], 20, UI.VERDE);
                        b.setGravity(Gravity.CENTER);
                        b.setPadding(UI.dp(MainActivity.this, 12), UI.dp(MainActivity.this, 6), UI.dp(MainActivity.this, 12), UI.dp(MainActivity.this, 6));
                        UI.pulsable(b);
                        b.setOnClickListener(new View.OnClickListener() {
                            @Override public void onClick(View v) {
                                int o = idx + dir;
                                while (o >= 0 && o < ord.size() && oculto(ord.get(o))) o += dir;
                                if (o < 0 || o >= ord.size()) return;
                                java.util.Collections.swap(ord, idx, o);
                                guardaOrden(ord);
                                pintaLista[0].run();
                            }
                        });
                        f.addView(b);
                    }
                    lista.addView(f);
                }
            }
        };
        pintaLista[0].run();
        ScrollView sc = new ScrollView(this);
        sc.addView(lista);
        h.anade(sc);
        sc.getLayoutParams().height = Math.min(UI.dp(this, 420), UI.dp(this, 52) * (ord.size() + 1));
        TextView ok = UI.boton(this, "Listo", true);
        ok.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { h.cierra(); } });
        h.anade(ok);
        UI.margen(ok, this, 0, 14, 0, 0);
        ok.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.d.setOnDismissListener(new android.content.DialogInterface.OnDismissListener() {
            @Override public void onDismiss(android.content.DialogInterface di) { guardaOrden(ord); pinta(); }
        });
        h.muestra();
    }

    Col.Deck principal() {
        int modo = col.aj.entero("modoEstudiar", 0);
        if (modo == 2) return null;
        if (modo == 1) {
            for (Col.Deck d : ordenEstudio()) if (!oculto(d) && d.n + d.l + d.r > 0) return d;
            return null;
        }
        try {
            Col.Deck u = col.mazos.get(Long.parseLong(col.aj.texto("ultimoMazo", "0")));
            if (u != null && !oculto(u) && u.n + u.l + u.r > 0) return u;
        } catch (NumberFormatException e) { /* nada */ }
        Col.Deck mejor = null;
        for (Col.Deck d : col.raices) {
            if (oculto(d) || d.n + d.l + d.r == 0) continue;
            if (mejor == null || d.l + d.r > mejor.l + mejor.r || (d.l + d.r == mejor.l + mejor.r && d.n > mejor.n)) mejor = d;
        }
        return mejor;
    }

    Col.Deck primeraHoja() {
        for (Col.Deck d : col.hojasOrdenadas().values()) if (d.hijos.isEmpty()) return d;
        return null;
    }

    boolean plegado(Col.Deck d) { return col.aj.si("plegado_" + d.id, false); }

    boolean filaMazo(LinearLayout lista, final Col.Deck d, boolean primero) {
        if (!primero) lista.addView(UI.linea(this));
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 20 * d.nivel), 0, UI.dp(this, 2), 0);
        f.setMinimumHeight(UI.dp(this, 52));
        TextView flecha = UI.texto(this, d.hijos.isEmpty() ? "" : (plegado(d) ? "▸" : "▾"), 14, UI.GRIS);
        flecha.setGravity(Gravity.CENTER);
        f.addView(flecha, new LinearLayout.LayoutParams(UI.dp(this, 26), UI.dp(this, 48)));
        if (!d.hijos.isEmpty()) {
            UI.pulsable(flecha);
            flecha.setOnClickListener(new View.OnClickListener() {
                @Override public void onClick(View v) { col.aj.pon("plegado_" + d.id, !plegado(d)); pinta(); }
            });
        }
        LinearLayout txt = UI.columna(this);
        TextView nom = UI.texto(this, col.nombre(d), 16, UI.TINTA);
        if (d.nivel == 0) nom.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        nom.setSingleLine(true);
        nom.setEllipsize(android.text.TextUtils.TruncateAt.END);
        if (d.nivel == 0) {
            LinearLayout fn = UI.fila(this);
            fn.setGravity(Gravity.CENTER_VERTICAL);
            fn.addView(nom);
            String lg = idioma(d);
            if (lg != null) {
                TextView tg = UI.texto(this, lg, 10.5f, UI.GRIS);
                tg.setLetterSpacing(0.08f);
                tg.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                fn.addView(tg);
                UI.margen(tg, this, 8, 0, 0, 0);
            }
            txt.addView(fn);
        } else {
            txt.addView(nom);
            if (!Plataforma.ancho(this)) txt.addView(barraMazo(d));
        }
        f.addView(txt, UI.lpPeso(1));
        if (Plataforma.ancho(this)) f.addView(barraMazo(d), lpBarraAncha());
        f.addView(cuenta(d.n, UI.AZUL));
        f.addView(cuenta(d.l, UI.ROJO));
        f.addView(cuenta(d.r, UI.VERDE));
        TextView mas = UI.texto(this, "⋮", 20, UI.GRIS);
        mas.setGravity(Gravity.CENTER);
        UI.pulsable(mas);
        mas.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { opcionesMazo(d); } });
        f.addView(mas, new LinearLayout.LayoutParams(UI.dp(this, 36), UI.dp(this, 48)));
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { estudia(d); } });
        f.setOnLongClickListener(new View.OnLongClickListener() {
            @Override public boolean onLongClick(View v) {
                v.performHapticFeedback(android.view.HapticFeedbackConstants.LONG_PRESS);
                v.startDrag(android.content.ClipData.newPlainText("mazo", String.valueOf(d.id)), new View.DragShadowBuilder(v), d, 0);
                return true;
            }
        });
        final android.graphics.drawable.Drawable fondo = f.getBackground();
        f.setOnDragListener(new View.OnDragListener() {
            @Override public boolean onDrag(View v, android.view.DragEvent e) {
                Object o = e.getLocalState();
                if (!(o instanceof Col.Deck)) return false;
                Col.Deck arrastrado = (Col.Deck) o;
                boolean vale = arrastrado.id != d.id && arrastrado.padre != d;
                for (Col.Deck x = d; x != null; x = x.padre) if (x.id == arrastrado.id) vale = false;
                switch (e.getAction()) {
                    case android.view.DragEvent.ACTION_DRAG_STARTED: return true;
                    case android.view.DragEvent.ACTION_DRAG_ENTERED:
                        if (vale) v.setBackground(UI.redondo(UI.VERDE_SUAVE, 12, MainActivity.this));
                        return true;
                    case android.view.DragEvent.ACTION_DRAG_EXITED:
                    case android.view.DragEvent.ACTION_DRAG_ENDED:
                        v.setBackground(fondo);
                        return true;
                    case android.view.DragEvent.ACTION_DROP:
                        v.setBackground(fondo);
                        if (vale) sueltaMazo(arrastrado, d);
                        return vale;
                }
                return true;
            }
        });
        lista.addView(f);
        if (!plegado(d)) for (Col.Deck h : d.hijos) if (!oculto(h)) filaMazo(lista, h, false);
        return false;
    }

    static final int COLW = 44;

    // ---------------- Pantallas anchas (ordenador) ----------------

    int anchoDp() { android.util.DisplayMetrics dm = getResources().getDisplayMetrics(); return (int) (dm.widthPixels / dm.density); }
    int anchoCuenta() { return !Plataforma.ancho(this) ? COLW : 92; }

    /** La tabla de mazos no se estira con la ventana: mide lo que necesita y va centrada. Devuelve el margen de cada lado (dp). */
    int margenTabla() { return Math.max(32, (anchoDp() - 704) / 2); }

    /** La barra de avance de un mazo, en su propia columna. */
    LinearLayout.LayoutParams lpBarraAncha() {
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(UI.dp(this, Math.max(130, Math.min(160, anchoDp() / 5))), UI.dp(this, 5));
        lp.leftMargin = UI.dp(this, 16);
        return lp;
    }

    /** Títulos de las columnas de la tabla de mazos. */
    void rotulosColumnas(LinearLayout cab) {
        if (!Plataforma.ancho(this)) return;
        String[] t = {"Avance", "Nuevas", "Aprendiendo", "Repasar"};
        for (int i = 0; i < t.length; i++) {
            TextView v = UI.texto(this, t[i], 12, UI.GRIS);
            v.setSingleLine(true);
            v.setGravity(i == 0 ? Gravity.START : Gravity.END);
            if (i == 0) { LinearLayout.LayoutParams lp = lpBarraAncha(); lp.height = ViewGroup.LayoutParams.WRAP_CONTENT; cab.addView(v, lp); }
            else cab.addView(v, new LinearLayout.LayoutParams(UI.dp(this, anchoCuenta()), ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        cab.addView(new View(this), new LinearLayout.LayoutParams(UI.dp(this, 36), 1));
    }

    /** Temario por días: el índice estrecho a la izquierda y la semana entera en hojas, como un PDF; cada día empieza hoja. */
    LinearLayout panelDia;
    String diaVisto;
    View eligeDia, lectorDia;
    final java.util.Map<String, View> filasDia = new java.util.HashMap<>();
    /** Dónde empieza cada día de la semana abierta. */
    final java.util.LinkedHashMap<String, View> inicios = new java.util.LinkedHashMap<>();

    View temarioAncho(LinearLayout[] pg, final ScrollView sv, LinearLayout c, final String id) {
        filasDia.clear();
        c.setPadding(UI.dp(this, 24), 0, UI.dp(this, 14), UI.dp(this, 28));
        temarioPorDias(sv, c, id);
        pg[0].removeView(sv);
        panelDia = Plataforma.hojas(this);
        View lector = Plataforma.lector(this, panelDia);
        final ScrollView sd = (ScrollView) panelDia.getParent();
        // Al pasar hojas, el índice marca el día que se está leyendo.
        sd.setOnScrollChangeListener(new View.OnScrollChangeListener() { @Override public void onScrollChange(View v, int x, int y, int ox, int oy) {
            String k = null;
            for (java.util.Map.Entry<String, View> e : inicios.entrySet()) {   // el primer día que empieza en las hojas a la vista; si no, el que sigue de antes
                int t = e.getValue().getTop();
                if (k == null || t < y + sd.getHeight() / 2) k = e.getKey();
                if (t >= y) break;
            }
            if (k != null) marcaDia(k);
        } });
        // Hasta que se elige un día no hay ninguno abierto.
        android.widget.FrameLayout doc = new android.widget.FrameLayout(this);
        doc.addView(lector, new android.widget.FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        TextView elige = UI.texto(this, "Elige un día de la lista para leerlo", 16, UI.GRIS);
        elige.setGravity(Gravity.CENTER);
        elige.setBackgroundColor(UI.PAPEL);
        doc.addView(elige, new android.widget.FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        eligeDia = elige;
        lectorDia = lector;
        Temario.Dia ver = null;
        for (Temario.Dia d : Temario.dias(this, id)) if (d.clave.equals(diaVisto)) ver = d;
        lector.setVisibility(ver == null ? View.INVISIBLE : View.VISIBLE);
        elige.setVisibility(ver == null ? View.VISIBLE : View.GONE);
        if (ver == null) col.aj.pon("indiceFuera", false);   // sin día abierto hace falta la lista
        pg[0].addView(Plataforma.conIndice(this, "Días", sv, doc), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        inicios.clear();
        if (ver != null) enPanel(ver);
        return pg[0];
    }

    void marcaDia(String clave) {
        if (clave.equals(diaVisto) && filasDia.get(clave) != null && filasDia.get(clave).getBackground() != null) return;
        View antes = filasDia.get(diaVisto), ahora = filasDia.get(clave);
        if (antes != null) antes.setBackgroundColor(0);
        if (ahora != null) ahora.setBackgroundColor(UI.PIEDRA);
        diaVisto = clave;
    }

    void enPanel(final Temario.Dia d) {
        final ScrollView sd = (ScrollView) panelDia.getParent();
        eligeDia.setVisibility(View.GONE);
        lectorDia.setVisibility(View.VISIBLE);
        if (!inicios.containsKey(d.clave)) {
            panelDia.removeAllViews();
            inicios.clear();
            String sem = Temario.semana(d);
            Temario.Dia sigue = null;
            boolean dentro = false;
            for (Temario.Dia o : Temario.dias(this, d.tid)) {
                if (!sem.equals(Temario.semana(o))) { if (dentro) { sigue = o; break; } continue; }
                dentro = true;
                Plataforma.salto(panelDia);
                int n = panelDia.getChildCount();
                TemarioActivity.llenaDia(this, o, panelDia, new Runnable() { @Override public void run() { } }, new Runnable() { @Override public void run() { cambiaTamano(); } });
                inicios.put(o.clave, panelDia.getChildAt(n));
            }
            if (sigue != null) {
                final Temario.Dia s = sigue;
                TextView b = UI.boton(this, "Seguir con la " + Temario.semana(s).toLowerCase(new Locale("es", "ES")), false);
                b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { enPanel(s); } });
                panelDia.addView(b);
                UI.margen(b, this, 0, 14, 0, 0);
            }
        }
        marcaDia(d.clave);
        final View ini = inicios.get(d.clave);
        sd.post(new Runnable() { @Override public void run() { sd.scrollTo(0, Plataforma.hojaDe(panelDia, ini)); marcaDia(d.clave); } });
    }

    /** Examen: cada módulo en su columna, con sus modelos y los ejercicios de cada Teil a un clic. */
    void modulosAnchos(LinearLayout c, final Examen.Tipo tipo, final String nivel, Examen.Nivel nv) {
        LinearLayout g = Plataforma.rejilla(this, 250);
        c.addView(g, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(g, this, 0, 12, 0, 6);
        g.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        for (Examen.Modulo mo : nv.modulos) {
            java.util.List<Examen.Modelo> modelos = Examen.de(tipo.id, nivel, mo.id);
            LinearLayout m = UI.columna(this);
            m.setBackground(UI.borde(UI.BLANCO, UI.LINEA, 8, this));
            m.setPadding(UI.dp(this, 18), UI.dp(this, 16), UI.dp(this, 18), UI.dp(this, 18));
            int[] r = Examen.resumen(col.aj, tipo.id, nivel, mo.id);
            LinearLayout f = UI.fila(this);
            TextView n = UI.texto(this, mo.nombre, 18, UI.TINTA);
            n.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            f.addView(n, UI.lpPeso(1));
            if (r[0] > 0) f.addView(UI.texto(this, r[2] + " %", 16, r[2] >= tipo.aprobado ? UI.VERDE : UI.ROJO));
            m.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            m.addView(UI.texto(this, mo.sub + " · " + mo.minutos + " min", 13, UI.GRIS));
            casillas(m, "Examen completo", modelos, tipo.aprobado);
            int nt = modelos.isEmpty() ? 0 : modelos.get(0).teile.size();
            for (int i = 1; i <= nt; i++) {
                String t = modelos.get(0).teile.get(i - 1).titulo, nombre = "Teil " + i;
                if (t != null && !t.isEmpty() && !t.equalsIgnoreCase(nombre)) nombre = t.startsWith("Teil") ? t : nombre + " · " + t;
                casillas(m, nombre, Examen.practicas(tipo.id, nivel, mo.id, i), tipo.aprobado);
            }
            g.addView(m);
        }
    }

    /** Un número por modelo, en verde o rojo con su nota si ya está hecho. */
    void casillas(LinearLayout m, String titulo, java.util.List<Examen.Modelo> l, int aprobado) {
        if (l.isEmpty()) return;
        int hechos = 0;
        for (Examen.Modelo e : l) if (Examen.nota(col.aj, e.id) >= 0) hechos++;
        LinearLayout cab = UI.fila(this);
        TextView t = UI.texto(this, titulo, 14, UI.TINTA);
        t.setSingleLine(true);
        t.setEllipsize(android.text.TextUtils.TruncateAt.END);
        cab.addView(t, UI.lpPeso(1));
        cab.addView(UI.texto(this, hechos + " de " + l.size(), 13, UI.GRIS));
        m.addView(cab, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(cab, this, 0, 16, 0, 0);
        cab.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        LinearLayout f = null;
        for (int i = 0; i < l.size(); i++) {
            if (i % 10 == 0) {
                f = UI.fila(this);
                m.addView(f, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, UI.dp(this, 30)));
                UI.margen(f, this, 0, i == 0 ? 7 : 4, 0, 0);
                f.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            }
            final Examen.Modelo e = l.get(i);
            int nota = Examen.nota(col.aj, e.id);
            TextView v = UI.texto(this, String.valueOf(i + 1), 12.5f, nota < 0 ? UI.TINTA : nota >= aprobado ? UI.VERDE : UI.ROJO);
            if (nota >= 0) v.setTypeface(v.getTypeface(), Typeface.BOLD);
            v.setGravity(Gravity.CENTER);
            v.setBackground(UI.redondo(nota < 0 ? UI.PIEDRA : nota >= aprobado ? UI.VERDE_SUAVE : UI.ROJO_SUAVE, 5, this));
            UI.pulsable(v);
            v.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View x) { abreExamen(e.id); } });
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f);
            if (i % 10 > 0) lp.leftMargin = UI.dp(this, 4);
            f.addView(v, lp);
        }
        for (int i = l.size() % 10; i > 0 && i < 10; i++) {
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, 1, 1f);
            lp.leftMargin = UI.dp(this, 4);
            f.addView(new View(this), lp);
        }
    }

    /** DE / EN según el mazo de idioma. */
    String idioma(Col.Deck d) {
        String h = d.hoja.toUpperCase(Locale.ROOT);
        if (h.contains("DEUTSCH") || h.contains("GERMAN") || h.contains("ALEMAN")) return "DE";
        if (h.contains("ENGLISH") || h.contains("INGLES")) return "EN";
        return null;
    }

    /** Por mazo: {maduras, jóvenes, aprendiendo, total}. Se calcula una vez por pintada. */
    java.util.Map<Long, int[]> composicion;
    int[] composicion(Col.Deck d) {
        if (composicion == null) {
            composicion = new java.util.HashMap<>();
            try (Cursor k = col.db.rawQuery("SELECT did, sum(type=2 AND ivl>=21), sum(type=2 AND ivl<21), sum(type IN (1,3)), count() FROM cards GROUP BY did", null)) {
                while (k.moveToNext()) composicion.put(k.getLong(0), new int[]{k.getInt(1), k.getInt(2), k.getInt(3), k.getInt(4)});
            } catch (Exception e) { /* sin barra */ }
        }
        int[] r = new int[4];
        for (long id : col.idsSubarbol(d)) { int[] x = composicion.get(id); if (x != null) for (int i = 0; i < 4; i++) r[i] += x[i]; }
        return r;
    }

    /** Barra fina bajo el nombre: cuánto del mazo está maduro, joven o aprendiéndose. */
    View barraMazo(Col.Deck d) {
        final int[] k = composicion(d);
        View v = new View(this) {
            final android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
            @Override protected void onDraw(android.graphics.Canvas cv) {
                float w = getWidth(), h = getHeight(), x = 0;
                p.setColor(UI.LINEA);
                cv.drawRoundRect(0, 0, w, h, h / 2, h / 2, p);
                if (k[3] == 0) return;
                int[] col = {UI.G_MADURA, UI.G_JOVEN, UI.G_APR};
                cv.save();
                android.graphics.Path clip = new android.graphics.Path();
                clip.addRoundRect(0, 0, w, h, h / 2, h / 2, android.graphics.Path.Direction.CW);
                cv.clipPath(clip);
                for (int i = 0; i < 3; i++) {
                    float a = w * k[i] / k[3];
                    p.setColor(col[i]);
                    cv.drawRect(x, 0, x + a, h, p);
                    x += a;
                }
                cv.restore();
            }
        };
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, UI.dp(this, 3));
        lp.width = ViewGroup.LayoutParams.MATCH_PARENT;
        lp.topMargin = UI.dp(this, 7);
        lp.rightMargin = UI.dp(this, 28);
        v.setLayoutParams(lp);
        return v;
    }

    /** "Hoy: 52 tarjetas en 14 min", como el pie de AnkiDroid. */
    String hoyEstudiado() {
        try (Cursor k = col.db.rawQuery("SELECT count(), sum(time) FROM revlog WHERE id>=" + col.inicioDia() + " AND type<4 AND ease>0", null)) {
            if (k.moveToFirst()) {
                int n = k.getInt(0);
                long ms = k.getLong(1);
                if (n == 0) return "Hoy aún no has estudiado. Toca un mazo para empezar.";
                return "Hoy: " + n + (n == 1 ? " tarjeta" : " tarjetas") + " en " + Math.max(1, Math.round(ms / 60000.0)) + " min.";
            }
        } catch (Exception e) { /* nada */ }
        return "";
    }

    TextView cuenta(int v, int color) {
        TextView t = UI.texto(this, String.valueOf(v), 14.5f, v == 0 ? UI.BORDE : color);
        if (v > 0) t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        t.setGravity(Gravity.END);
        t.setLayoutParams(new LinearLayout.LayoutParams(UI.dp(this, anchoCuenta()), ViewGroup.LayoutParams.WRAP_CONTENT));
        return t;
    }

    void estudia(Col.Deck d) {
        col.aj.pon("ultimoMazo", String.valueOf(d.id));
        if (d.n + d.l + d.r == 0) {
            Toast.makeText(this, col.nombre(d) + ": nada pendiente por ahora.", Toast.LENGTH_SHORT).show();
        }
        startActivity(new Intent(this, StudyActivity.class).putExtra("mazo", d.id));
    }

    void opcionesMazo(final Col.Deck d) {
        Hoja h = new Hoja(this, col.nombreLargo(d));
        h.opcion("Estudiar", (d.n + d.l + d.r) + " para hoy", new Runnable() { @Override public void run() { estudia(d); } });
        h.opcion("Nuevas al día", col.limiteN(d) + " tarjetas", new Runnable() { @Override public void run() { limite(d, true); } });
        h.opcion("Repasos al día", col.limiteR(d) + " tarjetas", new Runnable() { @Override public void run() { limite(d, false); } });
        h.opcion("Ver sus tarjetas", null, new Runnable() { @Override public void run() { mazoBusca = d; busqueda = ""; vaA(TARJETAS); } });
        h.opcion("Estadísticas", null, new Runnable() { @Override public void run() { mazoStats = d; stats = null; vaA(3); } });
        h.opcion("Añadir tarjeta aquí", null, new Runnable() { @Override public void run() { Editor.nueva(MainActivity.this, d, refresca); } });
        h.opcion("Más opciones", "›", new Runnable() { @Override public void run() { masMazo(d); } });
        h.muestra();
    }

    void masMazo(final Col.Deck d) {
        Hoja h = new Hoja(this, col.nombre(d));
        h.opcion("Cambiar nombre", null, new Runnable() {
            @Override public void run() {
                Hoja.pide(MainActivity.this, "Nombre del mazo", "Solo cambia cómo se ve aquí.", col.nombre(d), false, new Hoja.Valor() {
                    @Override public void listo(String v) { if (v.isEmpty()) col.aj.quita("alias_" + d.id); else col.aj.pon("alias_" + d.id, v); pinta(); }
                });
            }
        });
        h.opcion("Mover a…", d.padre == null ? "ahora está arriba del todo" : "ahora dentro de " + col.nombre(d.padre), new Runnable() { @Override public void run() { mover(d); } });
        h.opcion("Poner imágenes a las palabras", null, new Runnable() { @Override public void run() { Imagenes.todoElMazo(MainActivity.this, d, refresca); } });
        h.opcion("Exportar mazo", "archivo .apkg para AnkiDroid u otro móvil", new Runnable() {
            @Override public void run() {
                mazoExport = d;
                Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("application/octet-stream");
                i.putExtra(Intent.EXTRA_TITLE, col.nombre(d).replaceAll("[\\\\/:*?\"<>|]", "_") + ".apkg");
                startActivityForResult(i, EXPORTAR_MAZO);
            }
        });
        h.opcion("Reiniciar progreso", "todas sus tarjetas vuelven a ser nuevas", new Runnable() {
            @Override public void run() {
                Hoja.confirma(MainActivity.this, "¿Reiniciar " + col.nombre(d) + "?", "Sus " + d.totalCartas + " tarjetas vuelven a empezar como nuevas. El historial de tus estadísticas se conserva.", "Reiniciar", true, new Runnable() {
                    @Override public void run() { int n = col.reiniciaMazo(d); refresca.run(); Toast.makeText(MainActivity.this, n + " tarjetas reiniciadas", Toast.LENGTH_SHORT).show(); }
                });
            }
        });
        h.opcion("Eliminar mazo", null, new Runnable() {
            @Override public void run() {
                Hoja.confirma(MainActivity.this, "¿Eliminar " + col.nombre(d) + "?", "Se quitan de la app el mazo y sus " + d.totalCartas + " tarjetas.", "Eliminar", true, new Runnable() {
                    @Override public void run() { col.borraMazo(d); refresca.run(); Toast.makeText(MainActivity.this, "Mazo eliminado", Toast.LENGTH_SHORT).show(); }
                });
            }
        });
        h.muestra();
    }

    void mover(final Col.Deck d) {
        Hoja h = new Hoja(this, "Mover " + col.nombre(d));
        if (d.padre != null) h.opcion("Arriba del todo", "sin mazo padre", new Runnable() { @Override public void run() { mueve(d, null); } });
        for (final Col.Deck p : col.hojasOrdenadas().values()) {
            boolean dentro = false;
            for (Col.Deck x = p; x != null; x = x.padre) if (x.id == d.id) dentro = true;
            if (dentro || p == d.padre || oculto(p)) continue;
            h.opcion(col.nombreLargo(p), null, new Runnable() { @Override public void run() { mueve(d, p); } });
        }
        h.muestra();
    }

    void sueltaMazo(final Col.Deck d, final Col.Deck padre) {
        hueco.postDelayed(new Runnable() {
            @Override public void run() {
                Hoja.confirma(MainActivity.this, "¿Meter " + col.nombre(d) + " dentro de " + col.nombre(padre) + "?",
                        "Se mueve con sus tarjetas y su progreso. Puedes sacarlo arrastrándolo a la palabra Mazos.", "Mover", false,
                        new Runnable() { @Override public void run() { mueve(d, padre); } });
            }
        }, 50);
    }

    void mueve(Col.Deck d, Col.Deck padre) {
        boolean ok = col.mueveMazo(d, padre);
        refresca.run();
        Toast.makeText(this, ok ? "Mazo movido" : "No se ha podido mover (ya hay uno con ese nombre ahí)", Toast.LENGTH_SHORT).show();
    }

    void limite(final Col.Deck d, final boolean nuevas) {
        String clave = (nuevas ? "limN_" : "limR_") + d.id;
        Hoja.pide(this, (nuevas ? "Nuevas al día" : "Repasos al día") + " · " + col.nombre(d),
                "Solo para este mazo. Si es un mazo padre, también limita a sus submazos.",
                String.valueOf(nuevas ? col.limiteN(d) : col.limiteR(d)), true, new Hoja.Valor() {
                    @Override public void listo(String v) {
                        try { col.aj.pon(clave(d, nuevas), Integer.parseInt(v)); refresca.run(); }
                        catch (Exception e) { Toast.makeText(MainActivity.this, "Escribe un número", Toast.LENGTH_SHORT).show(); }
                    }
                });
    }

    static String clave(Col.Deck d, boolean nuevas) { return (nuevas ? "limN_" : "limR_") + d.id; }

    // ---------------- Tarjetas (buscador) ----------------

    LinearLayout resultados;
    TextView cuentaRes;

    View tarjetas() {
        final ScrollView sv = new ScrollView(this);
        View derecha;
        if (seleccion != null) {
            // Modo selección: Todas · Eliminar.
            LinearLayout acc = UI.fila(this);
            acc.setGravity(Gravity.CENTER_VERTICAL);
            TextView todas = UI.texto(this, seleccion.size() == filas.size() && !filas.isEmpty() ? "Ninguna" : "Todas", 15, UI.TINTA);
            todas.setPadding(UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 10));
            UI.pulsable(todas);
            todas.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                if (seleccion.size() == filas.size()) seleccion.clear();
                else for (long[] r : filas) seleccion.add(r[0]);
                pintaSeleccion();
            } });
            acc.addView(todas);
            TextView borrar = UI.negrita(this, "Eliminar", 15, UI.ROJO);
            borrar.setPadding(UI.dp(this, 10), UI.dp(this, 10), UI.dp(this, 4), UI.dp(this, 10));
            UI.pulsable(borrar);
            borrar.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { eliminaSeleccion(); } });
            acc.addView(borrar);
            derecha = acc;
        } else {
            TextView anadir = botonMas(new View.OnClickListener() {
                @Override public void onClick(View v) {
                    anadirTarjeta(mazoBusca != null ? mazoBusca : (principal() != null ? principal() : primeraHoja()), new Runnable() {
                        @Override public void run() { col.cuenta(); busca(); }
                    });
                }
            });
            derecha = anadir;
        }
        LinearLayout[] pg = paginaFija(sv, seleccion != null ? textoSeleccion() : "Tarjetas", derecha);
        LinearLayout fijo = pg[1], c = pg[2];
        // Flecha para volver a Mazos (o salir de la selección).
        LinearLayout cabT = (LinearLayout) fijo.getChildAt(0);
        tituloTarjetas = (TextView) cabT.getChildAt(0);
        View atras = UI.icono(this, "atras");
        atras.setContentDescription(seleccion != null ? "Cancelar selección" : "Volver");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
            if (seleccion != null) { seleccion = null; pintaConLista(svTarjetas == null ? 0 : svTarjetas.getScrollY()); } else vaA(0);
        } });
        cabT.addView(atras, 0);
        cabT.setClipChildren(false);   // el + y la flecha sobresalen un poco: que no se corte el resaltado al pulsar
        UI.margen(atras, this, -8, 0, 4, 0);
        final android.widget.EditText q = UI.campo(this, "Buscar palabra o traducción");
        q.setText(busqueda);
        fijo.addView(q);
        UI.margen(q, this, 0, 12, 0, 0);
        q.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        q.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void onTextChanged(CharSequence s, int a, int b, int d) { }
            @Override public void afterTextChanged(Editable s) {
                busqueda = s.toString();
                hueco.removeCallbacks(buscaLuego);
                hueco.postDelayed(buscaLuego, 250);
            }
        });
        LinearLayout filtros = UI.fila(this);
        TextView fm = desplegable(mazoBusca == null ? "Todos los mazos" : col.nombre(mazoBusca), new View.OnClickListener() {
            @Override public void onClick(View v) {
                eligeMazo("Filtrar por mazo", "Todos los mazos", new Elegido() {
                    @Override public void mazo(Col.Deck d) { mazoBusca = d; pinta(); }
                });
            }
        });
        filtros.addView(fm, UI.lpPeso(1));
        TextView ft = desplegable(tipoFiltro == null ? "Todos los tipos" : tipoFiltro, new View.OnClickListener() {
            @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Tipo de palabra");
                h.opcion("Todos los tipos", tipoFiltro == null ? "✓" : null, new Runnable() { @Override public void run() { tipoFiltro = null; pinta(); } });
                for (final String g : Ficha.GRUPOS) {
                    Integer n = cuentaGrupos.get(g);
                    boolean on = g.equals(tipoFiltro);
                    if ((n == null || n == 0) && !on && !cuentaGrupos.isEmpty()) continue;   // sin notas de ese tipo
                    String det = (on ? "✓  " : "") + (n == null ? "" : String.format(new Locale("es", "ES"), "%,d", n).replace(',', '.'));
                    h.opcion(g, det.trim().isEmpty() ? null : det.trim(), new Runnable() { @Override public void run() { tipoFiltro = g; pinta(); } });
                }
                h.muestra();
            }
        });
        filtros.addView(ft, UI.lpPeso(1));
        UI.margen(ft, this, 8, 0, 0, 0);
        fijo.addView(filtros);
        UI.margen(filtros, this, 0, 10, 0, 0);
        ((LinearLayout.LayoutParams) filtros.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        cuentaRes = UI.texto(this, "", 12.5f, UI.GRIS);
        c.addView(cuentaRes);
        UI.margen(cuentaRes, this, 2, 14, 0, 8);
        if (Plataforma.ancho(this)) {
            resultados = Plataforma.rejilla(this, 330);
            c.addView(resultados, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        } else resultados = tarjeta(c);
        svTarjetas = sv;
        sv.setOnScrollChangeListener(new View.OnScrollChangeListener() {
            @Override public void onScrollChange(View v, int x, int y, int ox, int oy) {
                View hijo = sv.getChildAt(0);
                if (hijo != null && y + sv.getHeight() > hijo.getHeight() - UI.dp(MainActivity.this, 600)) muestraMas();
            }
        });
        busca();
        return pg[0];
    }

    String tipoFiltro;
    ScrollView svTarjetas;
    java.util.Map<String, Integer> cuentaGrupos = new java.util.HashMap<>();
    /** Notas marcadas para borrar (null fuera del modo selección). */
    java.util.Set<Long> seleccion;
    final java.util.Map<Long, View[]> vistasFila = new java.util.HashMap<>();   // nid → {fila, marca}
    TextView tituloTarjetas;

    String textoSeleccion() {
        int n = seleccion == null ? 0 : seleccion.size();
        return n == 0 ? "Elige tarjetas" : n == 1 ? "1 seleccionada" : n + " seleccionadas";
    }

    /** Repinta solo las marcas y el título, sin rehacer la lista. */
    void pintaSeleccion() {
        if (tituloTarjetas != null) tituloTarjetas.setText(textoSeleccion());
        for (java.util.Map.Entry<Long, View[]> e : vistasFila.entrySet()) marcaFila(e.getValue(), seleccion != null && seleccion.contains(e.getKey()));
    }

    void marcaFila(View[] v, boolean on) {
        if (Plataforma.ancho(this)) v[0].setBackground(UI.borde(on ? UI.VERDE_SUAVE : UI.BLANCO, on ? UI.VERDE : UI.LINEA, 8, this));
        else v[0].setBackgroundColor(on ? UI.VERDE_SUAVE : 0);
        TextView m = (TextView) v[1];
        m.setVisibility(seleccion != null ? View.VISIBLE : View.GONE);
        m.setText(on ? "✓" : "");
        m.setBackground(on ? UI.redondo(UI.VERDE, 6, this) : UI.borde(UI.BLANCO, UI.BORDE, 6, this));
    }

    int scrollPendiente = -1;
    /** Rehace la pantalla de Tarjetas y, cuando vuelva la lista, la deja donde estaba. */
    void pintaConLista(int y) { scrollPendiente = y; pinta(); }

    void alternaSeleccion(long nid) {
        if (seleccion.contains(nid)) seleccion.remove(nid); else seleccion.add(nid);
        pintaSeleccion();
    }

    void eliminaSeleccion() {
        final java.util.Set<Long> s = new java.util.HashSet<>(seleccion);
        if (s.isEmpty()) { Toast.makeText(this, "No hay ninguna tarjeta marcada.", Toast.LENGTH_SHORT).show(); return; }
        String n = s.size() == 1 ? "esta tarjeta" : "estas " + s.size() + " tarjetas";
        Hoja.confirma(this, "¿Eliminar " + n + "?", "Se borran las notas con todas sus tarjetas (también las inversas) y su progreso. No se puede deshacer.", "Eliminar", true, new Runnable() {
            @Override public void run() {
                col.borraNotas(s);
                for (Long x : s) Ficha.CACHE.remove(x);
                seleccion = null;
                col.cuenta();
                pinta();
                Toast.makeText(MainActivity.this, s.size() == 1 ? "1 tarjeta eliminada" : s.size() + " tarjetas eliminadas", Toast.LENGTH_SHORT).show();
            }
        });
    }
    final Runnable buscaLuego = new Runnable() { @Override public void run() { busca(); } };
    /** Notas que cumplen la búsqueda: {nid, mid, did, suspendida, ivl} y sus campos. */
    java.util.List<long[]> filas = new java.util.ArrayList<>();
    java.util.List<String> filasFlds = new java.util.ArrayList<>();
    int mostradas = 0, generacion = 0;

    void busca() {
        if (resultados == null) return;
        final LinearLayout destino = resultados;
        destino.removeAllViews();
        vistasFila.clear();
        mostradas = 0;
        filas = new java.util.ArrayList<>();
        filasFlds = new java.util.ArrayList<>();
        cuentaRes.setText(tipoFiltro != null ? "Buscando " + tipoFiltro.toLowerCase(Locale.ROOT) + "…" : "Buscando…");
        String w = "1=1";
        if (mazoBusca != null) w += " AND c.did IN " + Col.enLista(col.idsSubarbol(mazoBusca));
        // 4.13: la búsqueda ya no mira el HTML crudo (LIKE sobre flds daba «img», «div»… y no ignoraba tildes):
        // se compara con el texto limpio de cada nota (Ficha.texto), que se prepara al abrir la app.
        final String[] palabras = Texto.buscable(busqueda).isEmpty() ? new String[0] : Texto.buscable(busqueda).split(" ");
        final String sql = "SELECT n.id, n.mid, min(c.did), max(c.queue=-1), max(c.ivl), n.flds FROM notes n JOIN cards c ON c.nid=n.id WHERE " + w
                + " GROUP BY n.id ORDER BY n.id DESC";
        final int gen = ++generacion;
        final String filtro = tipoFiltro;
        new Thread(new Runnable() {
            @Override public void run() {
                final java.util.List<long[]> fs = new java.util.ArrayList<>();
                final java.util.List<String> ff = new java.util.ArrayList<>();
                final java.util.Map<String, Integer> cg = new java.util.HashMap<>();
                boolean adelanto = false;
                try (Cursor k = col.db.rawQuery(sql, null)) {
                    sigue:
                    while (k.moveToNext()) {
                        if (gen != generacion) return;
                        String flds = k.getString(5);
                        Ficha fi = Ficha.de(col, k.getLong(0), k.getLong(1), flds);
                        for (String p : palabras) if (!fi.texto.contains(p)) continue sigue;
                        String g = fi.grupo;
                        cg.put(g, cg.containsKey(g) ? cg.get(g) + 1 : 1);
                        if (filtro != null && !filtro.equals(g)) continue;
                        fs.add(new long[]{k.getLong(0), k.getLong(1), k.getLong(2), k.getLong(3), k.getLong(4)});
                        ff.add(flds);
                        if (!adelanto && fs.size() == 80) {
                            // Las primeras 80 se enseñan ya; el resto (y la cuenta) llegan al terminar.
                            adelanto = true;
                            final java.util.List<long[]> pf = new java.util.ArrayList<>(fs);
                            final java.util.List<String> pff = new java.util.ArrayList<>(ff);
                            runOnUiThread(new Runnable() {
                                @Override public void run() {
                                    if (gen != generacion || destino != resultados || scrollPendiente > 0 || mostradas > 0) return;
                                    filas = pf; filasFlds = pff;
                                    muestraMas();
                                }
                            });
                        }
                    }
                } catch (Exception e) { /* colección cerrada */ }
                runOnUiThread(new Runnable() {
                    @Override public void run() {
                        if (gen != generacion || destino != resultados) return;
                        final boolean yaPintadas = mostradas > 0;
                        filas = fs; filasFlds = ff;
                        cuentaGrupos = cg;
                        if (seleccion != null) {
                            // Fuera de la selección lo que ya no se ve (otra búsqueda u otro filtro).
                            java.util.Set<Long> vis = new java.util.HashSet<>();
                            for (long[] r : fs) vis.add(r[0]);
                            seleccion.retainAll(vis);
                            pintaSeleccion();
                        }
                        int total = fs.size();
                        cuentaRes.setText(total == 1 ? "1 nota" : String.format(new Locale("es", "ES"), "%,d", total).replace(',', '.') + " notas");
                        if (total == 0) {
                            TextView v = UI.texto(MainActivity.this, "No hay notas que coincidan.", 14, UI.GRIS);
                            v.setPadding(UI.dp(MainActivity.this, 16), UI.dp(MainActivity.this, 16), UI.dp(MainActivity.this, 16), UI.dp(MainActivity.this, 16));
                            destino.addView(v);
                        } else if (!yaPintadas) {
                            muestraMas();
                            if (scrollPendiente > 0 && svTarjetas != null) {
                                final int y = scrollPendiente;
                                // Pinta filas hasta cubrir la posición y vuelve a ella.
                                while (mostradas < filas.size() && mostradas * UI.dp(MainActivity.this, 74) < y + svTarjetas.getHeight()) muestraMas();
                                svTarjetas.post(new Runnable() { @Override public void run() { svTarjetas.scrollTo(0, y); } });
                            }
                        }
                        scrollPendiente = -1;
                    }
                });
            }
        }).start();
    }

    /** Pinta las 80 siguientes; se llama sola al acercarte al final de la lista. */
    void muestraMas() {
        if (resultados == null || mostradas >= filas.size()) return;
        int hasta = Math.min(filas.size(), mostradas + 80);
        for (int i = mostradas; i < hasta; i++) {
            if (i > 0 && !Plataforma.ancho(this)) resultados.addView(UI.linea(this));
            resultados.addView(fichaVista(filas.get(i), filasFlds.get(i)));
        }
        mostradas = hasta;
    }

    /** 4.13: miniaturas de la lista de Tarjetas, limitadas por memoria (1/16 de la que tiene la app) y no por número. */
    static final android.util.LruCache<String, android.graphics.Bitmap> MINIS =
            new android.util.LruCache<String, android.graphics.Bitmap>((int) Math.min(Integer.MAX_VALUE, Runtime.getRuntime().maxMemory() / 16)) {
                @Override protected int sizeOf(String k, android.graphics.Bitmap b) { return b.getAllocationByteCount(); }
            };

    View fichaVista(long[] r, String flds) {
        final long nid = r[0];
        final Ficha fi = Ficha.de(col, nid, r[1], flds);
        LinearLayout f = UI.fila(this);
        f.setGravity(Gravity.CENTER_VERTICAL);
        f.setPadding(UI.dp(this, 12), UI.dp(this, 10), UI.dp(this, 14), UI.dp(this, 10));
        // Casilla del modo selección.
        TextView marca = UI.negrita(this, "", 14, UI.BLANCO);
        marca.setGravity(Gravity.CENTER);
        f.addView(marca, new LinearLayout.LayoutParams(UI.dp(this, 22), UI.dp(this, 22)));
        UI.margen(marca, this, 0, 0, 12, 0);
        View[] vf = {f, marca};
        vistasFila.put(nid, vf);
        marcaFila(vf, seleccion != null && seleccion.contains(nid));
        // Miniatura: la foto de la nota o la inicial sobre el color de su tipo.
        int colorTipo = fi.grupo.equals("Sustantivos") ? UI.AZUL : fi.grupo.equals("Verbos") ? UI.VERDE : fi.grupo.equals("Adjetivos") ? UI.NARANJA : UI.GRIS;
        final android.widget.ImageView mini = new android.widget.ImageView(this);
        mini.setScaleType(android.widget.ImageView.ScaleType.CENTER_CROP);
        mini.setClipToOutline(true);
        mini.setBackground(UI.redondo(UI.PIEDRA, 12, this));
        android.widget.FrameLayout caja = new android.widget.FrameLayout(this);
        TextView ini = UI.negrita(this, fi.palabra.isEmpty() ? "?" : fi.palabra.substring(0, 1).toUpperCase(Locale.ROOT), 18, colorTipo);
        ini.setGravity(Gravity.CENTER);
        caja.addView(ini, new android.widget.FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        caja.addView(mini, new android.widget.FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        caja.setBackground(UI.redondo(UI.PIEDRA, 12, this));
        f.addView(caja, new LinearLayout.LayoutParams(UI.dp(this, Plataforma.ancho(this) ? 72 : 48), UI.dp(this, Plataforma.ancho(this) ? 60 : 48)));
        if (fi.imagen != null) cargaMini(mini, fi.imagen);
        else mini.setBackground(null);
        LinearLayout t = UI.columna(this);
        LinearLayout l1 = UI.fila(this);
        l1.setGravity(Gravity.CENTER_VERTICAL);
        if (fi.articulo != null) {
            for (String ar : fi.articulo.split("/")) {
                int ca = ar.equals("der") ? StudyActivity.DER : ar.equals("die") ? StudyActivity.DIE : StudyActivity.DAS;
                TextView ch = UI.chipColor(this, ar, android.graphics.Color.WHITE, ca);
                ch.setTextSize(11);
                ch.setPadding(UI.dp(this, 6), UI.dp(this, 1), UI.dp(this, 6), UI.dp(this, 1));
                l1.addView(ch);
                UI.margen(ch, this, 0, 0, 5, 0);
            }
        }
        TextView a = UI.negrita(this, fi.palabra, 15.5f, UI.TINTA);
        a.setSingleLine(true);
        a.setEllipsize(android.text.TextUtils.TruncateAt.END);
        l1.addView(a, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f));
        t.addView(l1);
        TextView b = UI.texto(this, fi.espanol, 13.5f, UI.GRIS);
        b.setMaxLines(2);
        b.setEllipsize(android.text.TextUtils.TruncateAt.END);
        t.addView(b);
        LinearLayout l3 = UI.fila(this);
        Col.Deck d = col.mazos.get(r[2]);
        String est = r[3] == 1 ? "suspendida" : r[4] >= 21 ? "madura" : r[4] > 0 ? "aprendiendo" : "nueva";
        int ce = r[3] == 1 ? UI.NARANJA : r[4] >= 21 ? UI.VERDE : r[4] > 0 ? UI.ROJO : UI.AZUL;
        TextView et = UI.texto(this, "● " + est, 11.5f, ce);
        l3.addView(et);
        String meta = (fi.tipo != null ? fi.tipo : "") + (d != null ? (fi.tipo != null ? " · " : "") + col.nombre(d) : "");
        TextView mt = UI.texto(this, meta, 11.5f, UI.GRIS);
        mt.setSingleLine(true);
        mt.setEllipsize(android.text.TextUtils.TruncateAt.END);
        l3.addView(mt);
        UI.margen(mt, this, 8, 0, 0, 0);
        t.addView(l3);
        UI.margen(l3, this, 0, 3, 0, 0);
        f.addView(t, UI.lpPeso(1));
        UI.margen(t, this, 12, 0, 0, 0);
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                if (seleccion != null) { alternaSeleccion(nid); return; }
                Editor.abre(MainActivity.this, nid, new Runnable() { @Override public void run() { col.cuenta(); busca(); } });
            }
        });
        // Mantener pulsado: entra en modo selección con esta marcada (luego se tocan las demás).
        f.setOnLongClickListener(new View.OnLongClickListener() {
            @Override public boolean onLongClick(View v) {
                v.performHapticFeedback(android.view.HapticFeedbackConstants.LONG_PRESS);
                if (seleccion != null) { alternaSeleccion(nid); return true; }
                seleccion = new java.util.LinkedHashSet<>();
                seleccion.add(nid);
                final int y = svTarjetas == null ? 0 : svTarjetas.getScrollY();
                pintaConLista(y);
                return true;
            }
        });
        return f;
    }

    void cargaMini(final android.widget.ImageView v, final String fichero) {
        android.graphics.Bitmap bm = MINIS.get(fichero);
        if (bm != null) { v.setImageBitmap(bm); return; }
        v.setTag(fichero);
        final java.io.File file = new java.io.File(Col.carpetaMedia(this), fichero);
        MINI_HILOS.execute(new Runnable() {
            @Override public void run() {
                if (!file.exists()) return;
                android.graphics.BitmapFactory.Options o = new android.graphics.BitmapFactory.Options();
                o.inJustDecodeBounds = true;
                android.graphics.BitmapFactory.decodeFile(file.getPath(), o);
                int lado = Math.min(o.outWidth, o.outHeight), m = 1;
                while (lado / (m * 2) >= 120) m *= 2;
                o = new android.graphics.BitmapFactory.Options();
                o.inSampleSize = m;
                final android.graphics.Bitmap b = android.graphics.BitmapFactory.decodeFile(file.getPath(), o);
                if (b == null) return;
                MINIS.put(fichero, b);
                runOnUiThread(new Runnable() { @Override public void run() { if (fichero.equals(v.getTag())) v.setImageBitmap(b); } });
            }
        });
    }

    static final java.util.concurrent.ExecutorService MINI_HILOS = java.util.concurrent.Executors.newFixedThreadPool(2);

    // ---------------- Progreso ----------------

    View progreso() {
        ScrollView sv = new ScrollView(this);
        final LinearLayout[] pg = paginaFija(sv, "Progreso", engranaje());
        LinearLayout c = pg[2];
        LinearLayout cuerpo = UI.columna(this);
        c.addView(cuerpo, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        UI.margen(cuerpo, this, 0, 14, 0, 0);
        cuerpo.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        final Estadisticas[] e = new Estadisticas[1];
        final TextView[] sel = new TextView[1];
        final Runnable elige = new Runnable() {
            @Override public void run() {
                eligeMazo("Estadísticas de", "Toda la colección", new Elegido() {
                    @Override public void mazo(Col.Deck d) {
                        mazoStats = d; e[0].mazo = d;
                        sel[0].setText(d == null ? "Toda la colección" : col.nombre(d));
                        e[0].pinta();
                    }
                });
            }
        };
        // Tarjetas, Gramática o Exámenes, y al lado el mazo (o el examen y nivel).
        final String que0 = col.aj.texto("progresoQue", col.aj.si("progresoExamenes", false) ? "examenes" : "tarjetas");
        final boolean examenes = que0.equals("examenes"), gramatica = que0.equals("gramatica");
        LinearLayout filtros = UI.fila(this);
        TextView que = desplegable(examenes ? "Exámenes" : gramatica ? "Gramática" : "Tarjetas", new View.OnClickListener() { @Override public void onClick(View v) {
            Hoja h = new Hoja(MainActivity.this, "Estadísticas de");
            String[][] ops = {{"Tarjetas", "tarjetas"}, {"Gramática", "gramatica"}, {"Exámenes", "examenes"}};
            for (final String[] o : ops)
                h.opcion(o[0], o[1].equals(que0) ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("progresoQue", o[1]); pinta(); } });
            h.muestra();
        } });
        filtros.addView(que, UI.lpPeso(1));
        pg[1].addView(filtros);
        UI.margen(filtros, this, 0, 12, 0, 0);
        ((LinearLayout.LayoutParams) filtros.getLayoutParams()).width = ViewGroup.LayoutParams.MATCH_PARENT;
        if (gramatica) {
            // Igual que Progreso › Tarjetas, con las tarjetas de teoría (Gramática › Mazos) y su mazo al lado.
            String[] pg0 = col.aj.texto("progGram", "-1_-1").split("_");
            int gp = -1, gh = -1;
            try { gp = Integer.parseInt(pg0[0]); gh = Integer.parseInt(pg0[1]); } catch (Exception x) { /* toda */ }
            if (gp >= Temario.MAZOS.length || (gp >= 0 && gh >= Temario.HIJOS[gp].length)) { gp = -1; gh = -1; }
            String nom = gp < 0 ? "Todos los mazos" : gh < 0 ? Temario.MAZOS[gp] : Temario.HIJOS[gp][gh];
            TextView fg = desplegable(nom, new View.OnClickListener() { @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Estadísticas de");
                h.opcion("Todos los mazos", null, new Runnable() { @Override public void run() { col.aj.pon("progGram", "-1_-1"); pinta(); } });
                for (int p = 0; p < Temario.MAZOS.length; p++) for (int hi = -1; hi < Temario.HIJOS[p].length; hi++) {
                    final String k = p + "_" + hi;
                    TextView t = h.opcion(hi < 0 ? Temario.MAZOS[p] : "      " + Temario.HIJOS[p][hi], null, new Runnable() { @Override public void run() { col.aj.pon("progGram", k); pinta(); } });
                    if (hi < 0) t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
                }
                h.muestra();
            } });
            filtros.addView(fg, UI.lpPeso(1));
            UI.margen(fg, this, 8, 0, 0, 0);
            Estadisticas eg = new Estadisticas(this, col, cuerpo, null, null);
            eg.selector = false;
            if (gramDb != null) gramDb.close();
            eg.otraDb = gramDb = Temario.baseStats(this, col.aj, col.hoyCol());
            eg.dids = gp < 0 ? null : Temario.didsStats(gp, gh);
            eg.pinta();
            return pg[0];
        }
        if (examenes) {
            Examen.carga(this);
            final boolean db = col.aj.texto("exExamen", "goethe").equals("databricks");
            Examen.Tipo t0 = Examen.tipo(col.aj.texto("exExamen", "goethe"));
            final Examen.Tipo tipo = db ? null : t0 != null ? t0 : Examen.tipo("goethe");
            final String nivel = col.aj.texto("exNivel", "A2");
            String nom = db ? "Databricks" : (tipo == null ? "" : tipo.nombre.startsWith("Goethe") ? "Goethe" : tipo.nombre) + " " + nivel;
            TextView ex = desplegable(nom, new View.OnClickListener() { @Override public void onClick(View v) {
                Hoja h = new Hoja(MainActivity.this, "Examen y nivel");
                for (final Examen.Tipo t : Examen.tipos) for (final String n : Examen.NIVELES) {
                    if (Examen.de(t.id, n, null).isEmpty()) continue;
                    boolean on = !db && t == tipo && n.equals(nivel);
                    h.opcion(t.nombre + " " + n, on ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("exExamen", t.id); col.aj.pon("exNivel", n); pinta(); } });
                }
                if (Temario.examenes(MainActivity.this).length() > 0)
                    h.opcion("Databricks Data Engineer Associate", db ? "✓" : null, new Runnable() { @Override public void run() { col.aj.pon("exExamen", "databricks"); pinta(); } });
                h.muestra();
            } });
            filtros.addView(ex, UI.lpPeso(1));
            UI.margen(ex, this, 8, 0, 0, 0);
            if (db) ProgresoExamen.databricks(this, col, cuerpo);
            else ProgresoExamen.aleman(this, col, cuerpo, tipo, nivel);
            return pg[0];
        }
        sel[0] = desplegable(mazoStats == null ? "Toda la colección" : col.nombre(mazoStats), new View.OnClickListener() { @Override public void onClick(View v) { elige.run(); } });
        filtros.addView(sel[0], UI.lpPeso(1));
        UI.margen(sel[0], this, 8, 0, 0, 0);
        e[0] = new Estadisticas(this, col, cuerpo, mazoStats, elige);
        e[0].selector = false;
        e[0].pinta();
        return pg[0];
    }

    android.database.sqlite.SQLiteDatabase gramDb;   // la base en memoria de Progreso › Gramática

    interface Elegido { void mazo(Col.Deck d); }

    void eligeMazo(String titulo, String todos, final Elegido al) {
        Hoja h = new Hoja(this, titulo);
        h.opcion(todos, null, new Runnable() { @Override public void run() { al.mazo(null); } });
        // En el mismo orden y con los mismos nombres que la lista de Mazos.
        java.util.List<Col.Deck> orden = new java.util.ArrayList<>();
        for (Col.Deck d : col.raices) enOrden(d, orden);
        for (final Col.Deck d : orden) {
            StringBuilder sangria = new StringBuilder();
            for (int i = 0; i < d.nivel; i++) sangria.append("      ");
            TextView t = h.opcion(sangria + col.nombre(d), null, new Runnable() { @Override public void run() { al.mazo(d); } });
            if (d.nivel == 0) t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        }
        h.muestra();
    }

    void enOrden(Col.Deck d, java.util.List<Col.Deck> out) {
        if (oculto(d)) return;
        out.add(d);
        for (Col.Deck h : d.hijos) enOrden(h, out);
    }

    // ---------------- Ajustes ----------------

    /** Sección abierta en Ajustes: -1 es la lista de secciones (como en AnkiDroid). */
    int ajSec = -1;
    static final String[][] SECCIONES = {
        {"aj_estudio", "Estudio diario", "Nuevas al día · Repasos · Orden"},
        {"aj_repeticion", "Repetición", "Pasos de aprendizaje · Intervalos"},
        {"aj_imagen", "Tarjetas e imágenes", "Tipo de palabra · Imágenes"},
        {"aj_voz", "Voz", "Lectura automática · Voz del móvil"},
        {"aj_apariencia", "Apariencia", "Tema · Tamaño · Estadísticas"},
        {"aj_datos", "Datos y copias", "Importar · Exportar · Borrar"},
        {"aj_info", "Acerca de", null},
    };

    /** Ordenador: todas las secciones a la vez, en columnas. */
    View ajustes() {
        if (!Plataforma.ancho(this)) return ajustes(ajSec, null);
        ScrollView sv = new ScrollView(this);
        LinearLayout[] pg = paginaFija(sv, "Ajustes", null);
        LinearLayout m = Plataforma.muro(this, 380, 4);
        pg[2].addView(m, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        for (int i = 0; i < SECCIONES.length; i++) {
            LinearLayout s = UI.columna(this);
            s.setPadding(0, UI.dp(this, 20), 0, UI.dp(this, 6));
            TextView t = UI.texto(this, SECCIONES[i][1], 17, UI.TINTA);
            t.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
            s.addView(t);
            ajustes(i, s);
            m.addView(s);
        }
        return pg[0];
    }

    /** Una sección de Ajustes (o la lista de secciones, -1), en su pantalla o dentro de otra. */
    View ajustes(final int sec, LinearLayout dentro) {
        ScrollView sv = new ScrollView(this);
        LinearLayout c = dentro != null ? dentro : pagina(sv, sec < 0 ? "Ajustes" : SECCIONES[sec][1], null);
        if (dentro == null) {
            View volver = UI.icono(this, "atras");
            volver.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { onBackPressed(); } });
            ((LinearLayout) c.getChildAt(0)).addView(volver, 0, new LinearLayout.LayoutParams(UI.dp(this, 40), UI.dp(this, 40)));
            ((LinearLayout) c.getChildAt(0)).setGravity(Gravity.CENTER_VERTICAL);
            UI.margen(volver, this, -10, 0, 4, 0);
        }
        final Ajustes aj = col.aj;
        if (sec < 0) {
            LinearLayout lista = UI.columna(this);
            c.addView(lista);
            UI.margen(lista, this, 0, 18, 0, 0);
            for (int i = 0; i < SECCIONES.length; i++) {
                final int k = i;
                LinearLayout f = UI.fila(this);
                f.setGravity(Gravity.CENTER_VERTICAL);
                f.setPadding(UI.dp(this, 4), UI.dp(this, 14), UI.dp(this, 4), UI.dp(this, 14));
                android.widget.ImageView ic = UI.icono(this, SECCIONES[i][0]);
                ic.setClickable(false); ic.setBackground(null);
                ic.setColorFilter(UI.GRIS);
                f.addView(ic, new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
                LinearLayout tx = UI.columna(this);
                TextView ti = UI.texto(this, SECCIONES[i][1], 16.5f, UI.TINTA);
                ti.setTypeface(ti.getTypeface(), Typeface.BOLD);
                tx.addView(ti);
                if (SECCIONES[i][2] != null) tx.addView(UI.texto(this, SECCIONES[i][2], 13.5f, UI.GRIS));
                f.addView(tx, UI.lpPeso(1));
                UI.margen(tx, this, 18, 0, 0, 0);
                UI.pulsable(f);
                f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { ajSec = k; pinta(); } });
                lista.addView(f);
            }
            return sv;
        }
        LinearLayout t = tarjeta(c);
        UI.margen(t, this, 0, dentro != null ? 10 : 18, 0, 0);
        if (sec == 0) {
        numero(t, "Nuevas al día", "Para cada mazo: ⋮ › Nuevas al día", "nuevas", aj.nuevasDia(), "tarjetas");
        numero(t, "Repasos al día", null, "repasos", aj.repasosDia(), "tarjetas");
        numero(t, "Empieza el día a las", null, "corte", aj.horaCorte(), "hora");
        final String[] oc = {"Mezclado, como Anki", "Rojas, nuevas y repaso", "Rojas, repaso y nuevas"};
        boton(t, "Orden al estudiar", oc[Math.min(2, Math.max(0, aj.entero("ordenCola", 1)))], new Runnable() {
            @Override public void run() {
                Hoja h = new Hoja(MainActivity.this, "Orden al estudiar");
                for (int i = 0; i < oc.length; i++) {
                    final int k = i;
                    h.opcion(oc[i], aj.entero("ordenCola", 1) == i ? "✓" : null, new Runnable() { @Override public void run() { aj.pon("ordenCola", k); pinta(); } });
                }
                h.muestra();
            }
        });
        interruptor(t, "Separar tarjetas hermanas", "Al responder ES→DE, DE→ES espera a mañana (y al revés)", "separarHermanas", aj.si("separarHermanas", true));
        } else if (sec == 1) {
        texto(t, "Pasos de aprendizaje", "En minutos: 60 720 = 1 h y 12 h", "pasos", aj.pasosTexto());
        texto(t, "Pasos al fallar", "En minutos", "pasosRe", col.aj.pasosReaprender().length == 0 ? "10" : unir(aj.pasosReaprender()));
        numero(t, "Intervalo al graduar", null, "graduar", aj.intervaloGraduar(), "días");
        numero(t, "Intervalo con Fácil", null, "facil", aj.intervaloFacil(), "días");
            TextView n = UI.texto(this, "Funcionan como en Anki. Normalmente no hace falta tocarlos.", 13, UI.GRIS);
            c.addView(n); UI.margen(n, this, 4, 12, 4, 0);
        } else if (sec == 2) {
        interruptor(t, "Tipo de palabra", null, "tipoPalabra", aj.si("tipoPalabra", true));
        interruptor(t, "Mostrar imágenes", null, "imagenes", aj.mostrarImagenes());
        interruptor(t, "Imágenes automáticas", "Busca una foto para cada palabra", "imgAuto", aj.imagenesAuto());
        } else if (sec == 3) {
        interruptor(t, "Leer automáticamente", null, "audioAuto", aj.audioAuto());
        interruptor(t, "Voz del móvil", "Para tarjetas sin audio", "voz", aj.vozMovil());
        interruptor(t, "Plurales enteros", "Lee \"die Besprechungen\", no \"-en\"", "plurales", aj.pluralesEnteros());
        if (!Plataforma.ORDENADOR) boton(t, "Voces del teléfono", null, new Runnable() {
            @Override public void run() {
                try { startActivity(new Intent("com.android.settings.TTS_SETTINGS")); }
                catch (Exception e) { Toast.makeText(MainActivity.this, "Ábrelo en Ajustes › Accesibilidad › Texto a voz", Toast.LENGTH_LONG).show(); }
            }
        });
        } else if (sec == 4) {
        interruptor(t, "Sonidos", "Al abrir la app y al terminar un mazo", "sonidos", aj.si("sonidos", true));
        final String[] tm = {"Claro", "Oscuro", "Como el sistema", "Azul", "Suizo"};
        boton(t, "Tema", tm[Math.min(tm.length - 1, Math.max(0, aj.entero("tema", 2)))], new Runnable() {
            @Override public void run() {
                Hoja h = new Hoja(MainActivity.this, "Tema");
                int[] orden = {0, 1, 3, 4, 2};   // Claro, Oscuro, Azul, Suizo, Como el sistema
                for (int o = 0; o < orden.length; o++) {
                    final int i = orden[o], k = i;
                    h.opcion(tm[i], aj.entero("tema", 2) == i ? "✓" : null, new Runnable() { @Override public void run() { aj.pon("tema", k); pantalla = AJUSTES; recreate(); } });
                }
                h.muestra();
            }
        });
        final String[] tam = {"Pequeño", "Normal", "Grande"};
        boton(t, "Tamaño del texto", tam[Math.max(0, Math.min(2, aj.tamano()))], new Runnable() {
            @Override public void run() {
                Hoja h = new Hoja(MainActivity.this, "Tamaño del texto");
                for (int i = 0; i < 3; i++) {
                    final int k = i;
                    h.opcion(tam[i], aj.tamano() == i ? "✓" : null, new Runnable() { @Override public void run() { aj.pon("tamano", k); pantalla = AJUSTES; recreate(); } });
                }
                h.muestra();
            }
        });
        interruptor(t, "Estadísticas avanzadas", "Hoy, retención, facilidad, horas, botones y añadidas", "statsAvanzadas", aj.si("statsAvanzadas", false));
        } else if (sec == 5) {
        if (Nube.disponible()) boton(t, "Sincronizar", nube.detalle(), new Runnable() { @Override public void run() { nube.abre(); } });
        boton(t, "Importar", ".apkg o .colpkg de AnkiDroid", new Runnable() { @Override public void run() { eligeArchivo(); } });
        int nh = Hoeren.cuantos(this);
        boton(t, "Audios de los Hören", nh > 0 ? nh + " audios grabados importados" : "Importa Memo-Hoeren.zip; sin él suenan con la voz del móvil", new Runnable() { @Override public void run() {
            Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
            i.addCategory(Intent.CATEGORY_OPENABLE);
            i.setType("*/*");
            startActivityForResult(i, IMPORTAR_HOEREN);
        } });
        boton(t, "Corregir Schreiben con Gemini", Corrector.clave(this).isEmpty() ? "Pega tu clave gratuita de Google para que te corrija los textos" : "Activado · toca para cambiar o quitar la clave", new Runnable() { @Override public void run() {
            Corrector.pideClave(MainActivity.this, refresca);
        } });
        if (!col.vacia() && !col.inglesSinOrdenar().isEmpty())
            boton(t, "Ordenar el inglés por nivel", "Un mazo English con B2, C1 y C2 dentro", new Runnable() { @Override public void run() { ofreceOrdenarIngles(); } });
        boton(t, "Exportar copia de todo", ".colpkg con todos los mazos y todo tu progreso; se abre en AnkiDroid", new Runnable() {
            @Override public void run() {
                Hoja h = new Hoja(MainActivity.this, "Exportar copia de todo");
                h.opcion("Con audio e imágenes", "la copia completa", new Runnable() { @Override public void run() { pideExportar(true); } });
                h.opcion("Sin audio ni imágenes", "pesa mucho menos: solo tarjetas y progreso", new Runnable() { @Override public void run() { pideExportar(false); } });
                h.muestra();
            }
        });
        boton(t, "Borrar todo", null, new Runnable() {
            @Override public void run() {
                Hoja.confirma(MainActivity.this, "¿Borrar la colección?", "Se borran de este móvil todas las tarjetas, el progreso y la multimedia. Tu AnkiDroid no se toca." + (Nube.conectada(MainActivity.this) ? " Este aparato deja de sincronizarse; lo que hay en la nube y en el otro no se borra." : ""), "Borrar todo", true, new Runnable() {
                    @Override public void run() {
                        Nube.sal(MainActivity.this);
                        col.cierra();
                        Col.fichero(MainActivity.this).delete();
                        java.io.File[] fs = Col.carpetaMedia(MainActivity.this).listFiles();
                        if (fs != null) for (java.io.File f : fs) f.delete();
                        pantalla = 0;
                        pinta();
                    }
                });
            }
        }).setTextColor(UI.ROJO);
        } else {
            boton(t, UI.APP, "versión 4.51", new Runnable() { @Override public void run() { } });
            boton(t, "Créditos", "Dibujos: hechos para Memo · Voces: Piper, Thorsten-Voice, MLS · Fotos: Wikimedia Commons", new Runnable() { @Override public void run() { } });
        }
        return sv;
    }

    static String unir(int[] a) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < a.length; i++) { if (i > 0) sb.append(' '); sb.append(a[i]); }
        return sb.toString();
    }

    LinearLayout filaAjuste(LinearLayout t, String titulo, String sub) {
        if (t.getChildCount() > 0) t.addView(UI.linea(this));
        LinearLayout f = UI.fila(this);
        f.setPadding(UI.dp(this, 16), UI.dp(this, 13), UI.dp(this, 16), UI.dp(this, 13));
        f.setMinimumHeight(UI.dp(this, 54));
        LinearLayout tx = UI.columna(this);
        tx.addView(UI.texto(this, titulo, 15, UI.TINTA));
        if (sub != null) tx.addView(UI.texto(this, sub, 12.5f, UI.GRIS));
        f.addView(tx, UI.lpPeso(1));
        t.addView(f);
        return f;
    }

    TextView boton(LinearLayout t, String titulo, String valor, final Runnable accion) {
        boolean largo = valor != null && valor.length() > 16;
        LinearLayout f = filaAjuste(t, titulo, largo ? valor : null);
        if (valor != null && !largo) {
            TextView v = UI.texto(this, valor, 13.5f, UI.GRIS);
            f.addView(v);
            UI.margen(v, this, 10, 0, 0, 0);
        }
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { accion.run(); } });
        return (TextView) ((LinearLayout) f.getChildAt(0)).getChildAt(0);
    }

    static String minutos(int m) {
        if (m < 60) return m + " min";
        if (m % 1440 == 0) return (m / 1440) + " d";
        if (m % 60 == 0) return (m / 60) + " h";
        return String.format(Locale.US, "%.1f h", m / 60.0).replace('.', ',');
    }

    static String pasosBonitos(String s) {
        StringBuilder sb = new StringBuilder();
        for (int m : Ajustes.pasos(s)) { if (sb.length() > 0) sb.append(" · "); sb.append(minutos(m)); }
        return sb.toString();
    }

    void numero(LinearLayout t, final String titulo, final String ayuda, final String clave, final int valor, String unidad) {
        LinearLayout f = filaAjuste(t, titulo, ayuda);
        String txt = unidad.equals("hora") ? String.format(Locale.ROOT, "%02d:00", valor)
                : unidad.equals("días") ? valor + (valor == 1 ? " día" : " días") : String.valueOf(valor);
        TextView v = UI.negrita(this, txt, 15, UI.VERDE);
        UI.margen(v, this, 12, 0, 0, 0);
        f.addView(v);
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View vv) {
                Hoja.pide(MainActivity.this, titulo, ayuda, String.valueOf(valor), true, new Hoja.Valor() {
                    @Override public void listo(String s) {
                        try { col.aj.pon(clave, Integer.parseInt(s)); refresca.run(); }
                        catch (Exception e) { Toast.makeText(MainActivity.this, "Escribe un número", Toast.LENGTH_SHORT).show(); }
                    }
                });
            }
        });
    }

    void texto(LinearLayout t, final String titulo, final String ayuda, final String clave, final String valor) {
        LinearLayout f = filaAjuste(t, titulo, ayuda);
        TextView v = UI.negrita(this, pasosBonitos(valor), 15, UI.VERDE);
        UI.margen(v, this, 12, 0, 0, 0);
        f.addView(v);
        UI.pulsable(f);
        f.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View vv) {
                Hoja.pide(MainActivity.this, titulo, ayuda, valor, false, new Hoja.Valor() {
                    @Override public void listo(String s) {
                        if (Ajustes.pasos(s).length == 0) return;
                        col.aj.pon(clave, unir(Ajustes.pasos(s)));
                        refresca.run();
                    }
                });
            }
        });
    }

    void interruptor(LinearLayout t, String titulo, String sub, final String clave, boolean valor) {
        LinearLayout f = filaAjuste(t, titulo, sub);
        final Switch s = new Switch(this);
        s.setChecked(valor);
        s.setThumbTintList(android.content.res.ColorStateList.valueOf(android.graphics.Color.WHITE));
        s.setTrackTintList(new android.content.res.ColorStateList(new int[][]{{android.R.attr.state_checked}, {}}, new int[]{UI.VERDE, UI.BORDE}));
        s.setOnCheckedChangeListener(new android.widget.CompoundButton.OnCheckedChangeListener() {
            @Override public void onCheckedChanged(android.widget.CompoundButton b, boolean v) { col.aj.pon(clave, v); }
        });
        f.addView(s);
        UI.margen(s, this, 10, 0, 0, 0);
        f.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { s.toggle(); } });
    }

    // ---------------- Importar y exportar ----------------

    void eligeArchivo() {
        Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("*/*");
        startActivityForResult(i, IMPORTAR);
    }

    /** Pide dónde guardar la copia de todo, con los archivos de audio e imagen o sin ellos. */
    void pideExportar(boolean conMedia) {
        Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("application/octet-stream");
        i.putExtra(Intent.EXTRA_TITLE, UI.APP + "-" + new SimpleDateFormat("yyyyMMdd", Locale.ROOT).format(new Date()) + (conMedia ? "" : "-sin-multimedia") + ".colpkg");
        startActivityForResult(i, conMedia ? EXPORTAR : EXPORTAR_SIN_MEDIA);
    }

    @Override protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (res != RESULT_OK || data == null || data.getData() == null) return;
        if (req == IMPORTAR_HOEREN || (req == IMPORTAR && Hoeren.esPaquete(nombreDe(data.getData())))) importaHoeren(data.getData());
        else if (req == IMPORTAR) preguntaImportar(data.getData());
        else if (req == EXPORTAR) exporta(data.getData(), true);
        else if (req == EXPORTAR_SIN_MEDIA) exporta(data.getData(), false);
        else if (req == EXPORTAR_MAZO && mazoExport != null) exportaMazo(mazoExport, data.getData());
    }

    String nombreDe(Uri u) {
        try (Cursor k = getContentResolver().query(u, new String[]{android.provider.OpenableColumns.DISPLAY_NAME}, null, null, null)) {
            if (k != null && k.moveToFirst()) return k.getString(0);
        } catch (Exception e) { /* sin nombre */ }
        return u.getLastPathSegment();
    }

    /** Importa el paquete de audios de los Hören (Memo-Hoeren.zip). */
    void importaHoeren(final Uri uri) {
        final Hoja h = new Hoja(this, "Importando los audios");
        final TextView estado = UI.texto(this, "Empezando…", 14.5f, UI.GRIS);
        h.anade(estado);
        h.d.setCancelable(false);
        h.muestra();
        new Thread(new Runnable() { @Override public void run() {
            int n = 0;
            String err = null;
            try {
                n = Hoeren.importa(MainActivity.this, uri, new Hoeren.Avance() {
                    @Override public void va(final int k) { runOnUiThread(new Runnable() { @Override public void run() { estado.setText(k + " audios…"); } }); }
                });
            } catch (Throwable e) { err = e.getMessage() == null ? e.toString() : e.getMessage(); }
            final int fn = n;
            final String er = err;
            runOnUiThread(new Runnable() { @Override public void run() {
                h.cierra();
                if (!UI.viva(MainActivity.this)) return;
                pinta();
                Hoja r = new Hoja(MainActivity.this, er == null && fn > 0 ? "Audios importados" : "No se han podido importar");
                r.anade(UI.texto(MainActivity.this, er != null ? er : fn > 0 ? fn + " audios de los Hören. Ya suenan con las voces grabadas." : "Ese archivo no tiene audios de los Hören.", 14.5f, er == null && fn > 0 ? UI.TINTA : UI.ROJO));
                r.muestra();
            } });
        } }).start();
    }

    void preguntaImportar(final Uri uri) {
        if (col.vacia()) { importa(uri, true); return; }
        Hoja h = new Hoja(this, "Importar");
        TextView t = UI.texto(this, "Ya tienes tarjetas en " + UI.APP + ". Añadir mete las que no tengas; si es una copia de Memo, de cada tarjeta queda el progreso más reciente.", 14, UI.GRIS);
        h.anade(t);
        UI.margen(t, this, 0, 0, 0, 6);
        h.opcion("Añadir (recomendado)", "junto a lo que ya hay, sin perder tu progreso", new Runnable() { @Override public void run() { importa(uri, false); } });
        h.opcion("Sustituir todo", "borra tu colección y deja solo la del archivo", new Runnable() { @Override public void run() { importa(uri, true); } });
        h.muestra();
    }

    void importa(final Uri uri, final boolean sustituir) {
        final Hoja h = new Hoja(this, "Importando");
        final TextView estado = UI.texto(this, "Empezando…", 14.5f, UI.GRIS);
        h.anade(estado);
        android.widget.ProgressBar pb = new android.widget.ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        pb.setIndeterminate(true);
        pb.setIndeterminateTintList(android.content.res.ColorStateList.valueOf(UI.VERDE));
        h.anade(pb);
        UI.margen(pb, this, 0, 12, 0, 6);
        pb.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.d.setCancelable(false);
        h.muestra();
        new Thread(new Runnable() {
            @Override public void run() {
                String ok = null, err = null;
                try {
                    ok = Importa.importa(MainActivity.this, uri, sustituir, new Importa.Avance() {
                        @Override public void paso(final String que) {
                            runOnUiThread(new Runnable() { @Override public void run() { estado.setText(que); } });
                        }
                    });
                } catch (Throwable e) {
                    err = e.getMessage() == null ? e.toString() : e.getMessage();
                }
                final String o = ok, er = err;
                runOnUiThread(new Runnable() {
                    @Override public void run() {
                        h.cierra();
                        if (!UI.viva(MainActivity.this)) return;
                        col.desentierra();
                        col.cuenta();
                        pantalla = 0;
                        pinta();
                        Hoja r = new Hoja(MainActivity.this, er == null ? "Importado" : "No se ha podido importar");
                        TextView t = UI.texto(MainActivity.this, er == null ? o : er, 14.5f, er == null ? UI.TINTA : UI.ROJO);
                        r.anade(t);
                        r.muestra();
                        if (er == null) ofreceQuitar();
                    }
                });
            }
        }).start();
    }

    /** El inglés de AnkiDroid viene en muchos submazos: se ofrece dejarlo en English B2, C1 y C2. */
    void ofreceOrdenarIngles() {
        if (col.inglesSinOrdenar().isEmpty()) return;
        Hoja.confirma(this, "¿Ordenar el inglés por nivel?", "Queda como el alemán: un mazo English con tres dentro, B2 (4000 Essential Words), C1 (libro y vocabulario C1) y C2. Se conserva todo el progreso.", "Ordenar", false, new Runnable() {
            @Override public void run() { ordenaIngles(); }
        });
    }

    void ordenaIngles() {
        int[] n = col.reorganizaIngles();
        refresca.run();
        Toast.makeText(this, "English B2: " + n[0] + " · C1: " + n[1] + " · C2: " + n[2] + " tarjetas", Toast.LENGTH_LONG).show();
    }

    /** Tras importar: los mazos que no usas, fuera de un toque. */
    void ofreceQuitar() {
        final java.util.List<Col.Deck> q = new java.util.ArrayList<>();
        for (Col.Deck d : col.hojasOrdenadas().values()) {
            if (!col.sinUso(d)) continue;
            boolean padreYa = false;
            for (Col.Deck p = d.padre; p != null; p = p.padre) if (q.contains(p)) padreYa = true;
            if (!padreYa) q.add(d);
        }
        if (q.isEmpty()) { ofreceOrdenarIngles(); return; }
        StringBuilder sb = new StringBuilder();
        for (Col.Deck d : q) sb.append("• ").append(col.nombreLargo(d)).append("\n");
        Hoja.confirma(this, "¿Quitar los mazos que no usas?", sb + "\nNo tienen nada que estudiar. Tu AnkiDroid no se toca.", "Quitarlos", true, new Runnable() {
            @Override public void run() { for (Col.Deck d : q) col.borraMazo(col.mazos.containsKey(d.id) ? col.mazos.get(d.id) : d); refresca.run(); }
        });
    }

    void exportaMazo(final Col.Deck d, final Uri uri) {
        Toast.makeText(this, "Exportando " + col.nombre(d) + "…", Toast.LENGTH_SHORT).show();
        new Thread(new Runnable() {
            @Override public void run() {
                String m;
                try { int n = Importa.exportaMazo(MainActivity.this, col, d, uri); m = col.nombre(d) + " exportado: " + n + " tarjetas con su progreso."; }
                catch (Throwable e) { m = "No se ha podido exportar: " + (e.getMessage() == null ? e.toString() : e.getMessage()); }
                final String mm = m;
                runOnUiThread(new Runnable() { @Override public void run() { if (UI.viva(MainActivity.this)) Toast.makeText(MainActivity.this, mm, Toast.LENGTH_LONG).show(); } });
            }
        }).start();
    }

    void exporta(final Uri uri, final boolean conMedia) {
        final Hoja h = new Hoja(this, "Exportando");
        final TextView estado = UI.texto(this, "Empezando…", 14.5f, UI.GRIS);
        h.anade(estado);
        h.anade(UI.texto(this, "No salgas de Memo hasta que termine: si se cierra, la copia queda cortada.", 13f, UI.GRIS));
        android.widget.ProgressBar pb = new android.widget.ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        pb.setIndeterminate(true);
        pb.setIndeterminateTintList(android.content.res.ColorStateList.valueOf(UI.VERDE));
        h.anade(pb);
        UI.margen(pb, this, 0, 12, 0, 6);
        pb.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        h.d.setCancelable(false);
        h.muestra();
        getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        new Thread(new Runnable() {
            @Override public void run() {
                String ok = null, err = null;
                try {
                    ok = Importa.exporta(MainActivity.this, uri, new Importa.Avance() {
                        @Override public void paso(final String que) {
                            runOnUiThread(new Runnable() { @Override public void run() { estado.setText(que); } });
                        }
                    }, conMedia);
                } catch (Throwable e) {
                    err = e.getMessage() == null ? e.toString() : e.getMessage();
                }
                final String o = ok, er = err;
                runOnUiThread(new Runnable() {
                    @Override public void run() {
                        getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                        h.cierra();
                        if (!UI.viva(MainActivity.this)) return;
                        Hoja r = new Hoja(MainActivity.this, er == null ? "Copia guardada" : "No se ha podido exportar");
                        r.anade(UI.texto(MainActivity.this, er == null ? o : er, 14.5f, er == null ? UI.TINTA : UI.ROJO));
                        r.muestra();
                    }
                });
            }
        }).start();
    }
}
