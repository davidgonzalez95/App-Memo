package com.memo.tarjetas;

import android.app.Activity;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.graphics.Typeface;
import android.media.MediaPlayer;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.text.Html;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.io.File;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/** Estudio de un mazo: pregunta, respuesta y los cuatro botones con sus intervalos reales. */
public class StudyActivity extends Activity {

    /** Escala de texto de la tarjeta, la misma en todos los mazos: tipo, palabra, respuesta y texto secundario. */
    static float T_TIPO = 13f, T_PALABRA = 22f, T_RESP = 20f, T_SEC = 16f;

    Col col;
    Col.Deck mazo;
    Col.Card carta;
    /** Respuestas de hoy que se pueden deshacer, de la mas antigua a la ultima (sobrevive al salir del mazo). */
    static final List<Col.Card> PILA = new ArrayList<>();
    static final List<Long> RIDS = new ArrayList<>();
    static long diaPila;
    boolean respuesta;
    long inicio;
    int hechas;

    TextView tNombre, tN, tL, tR;
    View tDeshacer;
    LinearLayout contenido, abajo;
    ScrollView scroll;
    /** Foto de la tarjeta actual: se encoge lo justo para que la tarjeta quepa sin hacer scroll. */
    ImageView fotoActual;
    float fotoProporcion;
    /** Alto al que se encogió la foto de esta tarjeta (cid): la otra cara la pinta igual, así no se mueve al girarla. */
    long fotoCid;
    int fotoAltoFijo;
    /** Altura (desde arriba de la tarjeta) a la que salió la foto en esta tarjeta (fotoYCid). Si en la otra cara lo de
     *  encima ocupa menos (otra forma de pintar la palabra, el plural que llega de Wiktionary…), se baja la foto lo
     *  que falte para que quede exactamente a la misma altura en las dos caras. */
    long fotoYCid;
    int fotoY;
    /** Pantalla ancha del ordenador, y el hueco de la foto a la izquierda (null en el móvil). */
    boolean ancha;
    FrameLayout panelFoto;
    TextToSpeech tts;
    boolean ttsListo;
    MediaPlayer mp;
    final List<Plantilla.Bloque> pendienteVoz = new ArrayList<>();

    static final int DER = Color.parseColor("#003366"), DIE = Color.parseColor("#FF1493"), DAS = Color.parseColor("#E0B43A"), SICH = Color.parseColor("#7C3AED");

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        UI.aplicaTema(this);
        UI.barras(this);
        UI.cargaSonidos(this);
        col = Col.get(this);
        vistaNid = getIntent().getLongExtra("vista", 0);
        long cidVista = 0;
        if (vistaNid != 0) {
            try (android.database.Cursor k = col.db.rawQuery("SELECT id, did FROM cards WHERE nid=" + vistaNid + " ORDER BY ord LIMIT 1", null)) {
                if (k.moveToFirst()) { cidVista = k.getLong(0); mazo = col.mazos.get(k.getLong(1)); }
            }
        } else mazo = col.mazos.get(getIntent().getLongExtra("mazo", 0));
        if (mazo == null) { finish(); return; }

        // Ordenador: la foto en grande a la izquierda y la palabra con sus botones a la derecha, con la letra mayor.
        ancha = Plataforma.ancho(this);
        T_TIPO = ancha ? 14f : 13f; T_PALABRA = ancha ? 34f : 22f; T_RESP = ancha ? 30f : 20f; T_SEC = ancha ? 20f : 16f;
        LinearLayout raiz = UI.columna(this);
        raiz.setBackgroundColor(UI.BLANCO);

        // Cabecera: volver, nombre del mazo, contadores y menu.
        LinearLayout cab = UI.fila(this);
        cab.setPadding(UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6), UI.dp(this, 6));
        View atras = UI.icono(this, "atras");
        atras.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        cab.addView(atras);
        tNombre = UI.negrita(this, vistaNid != 0 ? "Vista previa" : col.nombre(mazo), 16, UI.TINTA);
        tNombre.setSingleLine(true);
        tNombre.setEllipsize(android.text.TextUtils.TruncateAt.END);
        cab.addView(tNombre, UI.lpPeso(1));
        tN = UI.negrita(this, "", 14, UI.AZUL);
        tL = UI.negrita(this, "", 14, UI.ROJO);
        tR = UI.negrita(this, "", 14, UI.VERDE);
        for (TextView t : new TextView[]{tN, tL, tR}) {
            t.setPadding(UI.dp(this, 5), UI.dp(this, 2), UI.dp(this, 5), UI.dp(this, 2));
            cab.addView(t);
        }
        tDeshacer = UI.icono(this, "deshacer");
        tDeshacer.setContentDescription("Deshacer");
        tDeshacer.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { deshacer(); } });
        TextView menu = icono("⋯");
        menu.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { menu(); } });
        if (vistaNid == 0) { cab.addView(tDeshacer); cab.addView(menu); }
        raiz.addView(cab);
        raiz.addView(UI.linea(this));

        scroll = new ScrollView(this);
        scroll.setFillViewport(true);
        contenido = UI.columna(this);
        contenido.setGravity(Gravity.CENTER_HORIZONTAL);
        contenido.setPadding(UI.dp(this, 22), UI.dp(this, 26), UI.dp(this, 22), UI.dp(this, 26));
        contenido.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { if (carta != null) { respuesta = !respuesta; pinta(); } }
        });
        scroll.addView(contenido, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        LinearLayout lado = raiz;
        if (ancha) {
            Plataforma.ventanaEntera(this);
            lado = UI.columna(this);
            panelFoto = Plataforma.foto(this);
            panelFoto.setPadding(UI.dp(this, 32), UI.dp(this, 32), 0, UI.dp(this, 32));
            LinearLayout dos = UI.fila(this);
            dos.addView(panelFoto, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1.1f));
            dos.addView(lado, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 1f));
            raiz.addView(dos, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        }
        lado.addView(scroll, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));
        contenido.getViewTreeObserver().addOnPreDrawListener(new android.view.ViewTreeObserver.OnPreDrawListener() {
            @Override public boolean onPreDraw() { boolean a = ajustaFoto(); boolean b = fijaAltura(); return !(a || b); }
        });

        abajo = Plataforma.tope(this, 640);
        abajo.setPadding(UI.dp(this, 16), UI.dp(this, 10), UI.dp(this, 16), UI.dp(this, ancha ? 32 : 14));
        if (!ancha) raiz.addView(UI.linea(this));
        lado.addView(abajo);
        setContentView(raiz);

        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() {
            @Override public void onInit(int st) {
                ttsListo = st == TextToSpeech.SUCCESS;
                if (ttsListo && !pendienteVoz.isEmpty()) { leer(new ArrayList<>(pendienteVoz)); pendienteVoz.clear(); }
            }
        });
        if (vistaNid != 0) {
            carta = col.carta(cidVista);
            respuesta = false;
            if (carta == null) { finish(); return; }
            pinta();
        } else siguiente(0);
    }

    /** Vista previa desde el editor: la nota se pinta con los campos sin guardar. */
    static String[] VISTA_CAMPOS;
    long vistaNid;

    String[] campos(long nid) {
        if (vistaNid != 0 && nid == vistaNid && VISTA_CAMPOS != null) {
            // Lo editado, más la foto que la app haya puesto mientras tanto.
            String[] r = VISTA_CAMPOS.clone(), db = col.campos(nid);
            for (int i = 0; i < r.length && i < db.length; i++) {
                if (r[i].contains("<img")) continue;
                java.util.regex.Matcher m = java.util.regex.Pattern.compile("<img src=\"(?:lumo|memo)_[^\"]*\">").matcher(db[i]);
                while (m.find()) r[i] += m.group();
            }
            return r;
        }
        return col.campos(nid);
    }

    TextView icono(String s) {
        TextView t = UI.texto(this, s, 22, UI.TINTA);
        t.setGravity(Gravity.CENTER);
        UI.pulsable(t);
        t.setLayoutParams(new LinearLayout.LayoutParams(UI.dp(this, 44), UI.dp(this, 44)));
        return t;
    }

    void contadores() {
        if (vistaNid != 0) return;
        col.cuenta();
        tN.setText(String.valueOf(mazo.n));
        tL.setText(String.valueOf(mazo.l));
        tR.setText(String.valueOf(mazo.r));
        int cual = carta == null ? -1 : (carta.queue == 0 ? 0 : (carta.queue == 1 || carta.queue == 3) ? 1 : 2);
        estadoDeshacer();
        TextView[] ts = {tN, tL, tR};
        for (int i = 0; i < 3; i++) {
            ts[i].setPaintFlags(i == cual ? ts[i].getPaintFlags() | android.graphics.Paint.UNDERLINE_TEXT_FLAG
                    : ts[i].getPaintFlags() & ~android.graphics.Paint.UNDERLINE_TEXT_FLAG);
        }
    }

    int vistas;
    void siguiente(long saltar) {
        carta = col.siguiente(mazo, saltar);
        leido = null;
        altoCid = -1; fotoCid = 0; fotoYCid = 0;
        if (vistas++ % 15 == 0 && mazo != null) { java.util.List<Long> px = col.proximas(mazo, 25); if (carta != null) px.remove(Long.valueOf(carta.nid)); Imagenes.adelanta(this, px); }
        respuesta = false;
        contadores();
        if (carta == null) { fin(); return; }
        inicio = System.currentTimeMillis();
        pinta();
    }

    // ---------------- Pintar la carta ----------------

    String[] html() {
        Col.Model m = col.modelos.get(col.modeloDe(carta.nid));
        String[] campos = campos(carta.nid);
        if (m == null || m.plantillas.isEmpty()) return new String[]{campos[0], campos[0] + "<hr id=answer>" + (campos.length > 1 ? campos[1] : "")};
        String[] t = m.plantillas.get(m.cloze ? 0 : Math.min(carta.ord, m.plantillas.size() - 1));
        String q = Plantilla.rellena(t[1], m, campos, carta.ord, false, "");
        String a = Plantilla.rellena(t[2], m, campos, carta.ord, true, Plantilla.rellena(t[1], m, campos, carta.ord, true, ""));
        return new String[]{q, a};
    }

    /** Si la tarjeta no cabe, encoge la foto (sin bajar de 130 dp de alto). Devuelve true si ha cambiado algo. */
    boolean ajustaFoto() {
        if (fotoActual == null || fotoActual.getParent() != contenido || scroll.getHeight() == 0) return false;
        int sobra = contenido.getHeight() - scroll.getHeight();
        if (sobra <= 0) return false;
        LinearLayout.LayoutParams lp = (LinearLayout.LayoutParams) fotoActual.getLayoutParams();
        int nuevo = Math.max(UI.dp(this, 130), lp.height - sobra);
        if (nuevo >= lp.height) return false;
        lp.height = nuevo;
        lp.width = Math.round(nuevo * fotoProporcion);
        if (carta != null) { fotoCid = carta.id; fotoAltoFijo = nuevo; }
        fotoActual.setLayoutParams(lp);
        return true;
    }

    boolean fijaAltura() {
        if (fotoActual == null || fotoActual.getParent() != contenido || carta == null || fotoActual.getHeight() == 0) return false;
        LinearLayout.LayoutParams lp = (LinearLayout.LayoutParams) fotoActual.getLayoutParams();
        int base = UI.dp(this, 14);
        int natural = fotoActual.getTop() - (lp.topMargin - base);
        if (fotoYCid != carta.id) { fotoYCid = carta.id; fotoY = natural; return false; }
        if (natural > fotoY) fotoY = natural;
        int quiere = base + (fotoY - natural);
        if (lp.topMargin == quiere) return false;
        lp.topMargin = quiere;
        fotoActual.setLayoutParams(lp);
        return true;
    }

    /** Ancho para el texto de la tarjeta. */
    int anchoTexto() {
        int w = ancha ? Plataforma.anchoVentana(this) * 10 / (panelFoto.getVisibility() == View.VISIBLE ? 21 : 10) : getResources().getDisplayMetrics().widthPixels;
        return w - UI.dp(this, ancha ? 64 : 44);
    }

    /** Ordenador: hueco para la foto si la tarjeta lleva foto; si en esta cara no se ve, pinta() lo quita y la palabra va centrada. */
    void preparaFoto() {
        if (!ancha) return;
        boolean hay = false;
        if (col.aj.mostrarImagenes()) for (String f : campos(carta.nid)) if (f.contains("<img")) hay = true;
        panelFoto.removeAllViews();
        panelFoto.setVisibility(hay ? View.VISIBLE : View.GONE);
        // La palabra, a un cuarto de la altura: queda centrada a la vista y no se mueve al salir la respuesta.
        contenido.setPadding(UI.dp(this, 32), getResources().getDisplayMetrics().heightPixels / 5, UI.dp(this, 32), UI.dp(this, 26));
    }

    void pinta() {
        preparaFoto();
        pintaCara();
        if (ancha && panelFoto.getChildCount() == 0) panelFoto.setVisibility(View.GONE);
    }

    void pintaCara() {
        contenido.setClipChildren(true);
        contenido.setClipToPadding(true);
        fotoActual = null;
        contenido.removeAllViews();
        contenido.setGravity(Gravity.CENTER_HORIZONTAL);
        Ingles en = Ingles.de(col.modelos.get(col.modeloDe(carta.nid)), campos(carta.nid), carta.nid);
        if (en != null) { pintaIngles(en); return; }
        String[] csE = campos(carta.nid);
        deActual = csE.length >= 2 ? csE[0] : "";
        esActual = csE.length >= 2 ? Texto.plano(csE[1]) : null;
        tipoActual = csE.length >= 2 ? Texto.tipo(csE[0], csE[1]) : null;
        String[] h = html();
        // Tarjeta inversa (la foto va en la pregunta): se pinta ya con la forma de la respuesta, con la foto
        // debajo de la palabra de la respuesta; en la pregunta, la respuesta ocupa su sitio pero invisible,
        // así la foto no se mueve al darle la vuelta.
        // Solo si la respuesta trae la raya y la misma foto; si no, se pinta cada cara tal cual (si no,
        // en la pregunta se vería la respuesta entera).
        boolean fotoEnPregunta = false, rayaEnRespuesta = false;
        java.util.Set<String> fotosResp = new java.util.HashSet<>();
        for (Plantilla.Bloque b1 : Plantilla.bloques(h[1])) {
            if (b1.tipo == Plantilla.SEPARADOR) rayaEnRespuesta = true;
            if (b1.tipo == Plantilla.IMAGEN) fotosResp.add(b1.valor);
        }
        for (Plantilla.Bloque b0 : Plantilla.bloques(h[0]))
            if (b0.tipo == Plantilla.IMAGEN && rayaEnRespuesta && fotosResp.contains(b0.valor)) fotoEnPregunta = true;
        final boolean ocultaRespuesta = fotoEnPregunta && !respuesta;
        List<Plantilla.Bloque> bs = new ArrayList<>(Plantilla.bloques(respuesta || fotoEnPregunta ? h[1] : h[0]));
        if (respuesta || fotoEnPregunta) {
            int raya = -1;
            for (int i = 0; i < bs.size(); i++) if (bs.get(i).tipo == Plantilla.SEPARADOR) { raya = i; break; }
            if (raya > 0) {
                List<Plantilla.Bloque> fotos = new ArrayList<>();
                for (int i = raya - 1; i >= 0; i--) if (bs.get(i).tipo == Plantilla.IMAGEN) fotos.add(0, bs.remove(i));
                if (!fotos.isEmpty()) {
                    raya -= fotos.size();
                    int donde = bs.size();
                    for (int i = raya + 1; i < bs.size(); i++) if (bs.get(i).tipo == Plantilla.TEXTO) { donde = i + 1; break; }
                    bs.addAll(donde, fotos);
                }
            }
        }
        List<Plantilla.Bloque> aLeer = new ArrayList<>();
        boolean trasRaya = false, primero = true, hayRaya = false, tieneImagen = false;
        for (String f : campos(carta.nid)) if (f.contains("<img")) tieneImagen = true;
        for (Plantilla.Bloque b : bs) if (b.tipo == Plantilla.SEPARADOR) hayRaya = true;
        float esc = 1f; // el tamano elegido ya lo aplica UI.texto
        if (col.aj.si("tipoPalabra", true)) {
            String[] cs = campos(carta.nid);
            String tp = cs.length >= 2 ? Texto.tipo(cs[0], cs[1]) : null;
            if (tp != null) {
                TextView t = UI.texto(this, tp.toUpperCase(new java.util.Locale("es", "ES")), T_TIPO, UI.GRIS);
                t.setLetterSpacing(0.12f);
                t.setTypeface(t.getTypeface(), Typeface.BOLD);
                t.setGravity(Gravity.CENTER);
                contenido.addView(t);
                UI.margen(t, this, 0, 0, 0, 14);
            }
        }
        for (Plantilla.Bloque b : bs) {
            int antes = contenido.getChildCount();
            if (b.tipo == Plantilla.SEPARADOR) trasRaya = true;
            switch (b.tipo) {
                case Plantilla.SEPARADOR: {
                    View l = UI.linea(this);
                    contenido.addView(l);
                    UI.margen(l, this, 0, 22, 0, 22);
                    l.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
                    trasRaya = true;
                    break;
                }
                case Plantilla.TEXTO: {
                    boolean grande = primero && !trasRaya;
                    contenido.addView(texto(b.valor, grande, trasRaya || (respuesta && !hayRaya), esc));
                    primero = false;
                    break;
                }
                case Plantilla.IMAGEN: {
                    if (!col.aj.mostrarImagenes()) break;
                    View v = imagen(b.valor, carta.nid);
                    if (v != null) contenido.addView(v);
                    break;
                }
                case Plantilla.SONIDO:
                case Plantilla.VOZ: {
                    contenido.addView(altavoz(b));
                    if (ocultaRespuesta ? !trasRaya : (!respuesta || trasRaya || !hayRaya)) aLeer.add(b);
                    break;
                }
            }
            if (ocultaRespuesta && trasRaya && b.tipo != Plantilla.IMAGEN)
                for (int i = antes; i < contenido.getChildCount(); i++) contenido.getChildAt(i).setVisibility(View.INVISIBLE);
        }
        if (col.aj.audioAuto() && !aLeer.isEmpty()) leer(aLeer);
        // Sustantivo sin articulo ni plural en la tarjeta: se buscan en Wiktionary y se repinta.
        final String[] cs0 = campos(carta.nid);
        for (String f0 : new String[]{cs0[0]}) {
            final String suelta = Texto.palabraSuelta(Texto.plano(f0));
            if (suelta == null || Texto.GRAM.containsKey(suelta)) continue;
            if (cs0.length >= 2 && !"Sustantivo".equals(Texto.tipo(cs0[0], cs0[1]))) break;
            final long nidG = carta.nid;
            Gramatica.busca(this, suelta, new Runnable() {
                @Override public void run() { if (carta != null && carta.nid == nidG) pinta(); }
            });
            break;
        }
        if (col.aj.imagenesAuto() && col.aj.mostrarImagenes() && !tieneImagen) {
            final long nid = carta.nid;
            Imagenes.auto(this, nid, new Imagenes.Hecho() {
                @Override public void listo() { if (carta != null && carta.nid == nid) pinta(); }
            });
        }
        scroll.scrollTo(0, 0);
        botones();
    }

    /** Tarjeta de inglés con un diseño único, venga del formato que venga. */
    void pintaIngles(Ingles e) {
        List<Plantilla.Bloque> aLeer = new ArrayList<>();
        String et = e.tipo;
        if (e.nivel != null) et = et == null ? e.nivel : et + "  ·  " + e.nivel;
        if (et != null && col.aj.si("tipoPalabra", true)) {
            TextView t = UI.texto(this, et.toUpperCase(new java.util.Locale("es", "ES")), T_TIPO, UI.GRIS);
            t.setLetterSpacing(0.12f);
            t.setTypeface(t.getTypeface(), Typeface.BOLD);
            t.setGravity(Gravity.CENTER);
            contenido.addView(t);
            UI.margen(t, this, 0, 0, 0, 14);
        }
        // Misma forma que el español: la principal en negrita, alternativas tras "·" y paréntesis en gris.
        TextView w = UI.texto(this, "", T_PALABRA, UI.TINTA);
        w.setText(conAlternativas(e.palabra));
        w.setGravity(Gravity.CENTER);
        if (!e.palabra.trim().contains(" ")) cabeEnUna(w, anchoTexto(), 16);
        contenido.addView(w);
        if (e.sentido != null) {
            TextView s = UI.texto(this, "(" + e.sentido + ")", T_SEC, UI.GRIS);
            s.setGravity(Gravity.CENTER);
            contenido.addView(s);
            UI.margen(s, this, 0, 2, 0, 0);
        }
        // Sin la pronunciación escrita (/geiz/): ningún otro mazo la usa y quita sitio a la foto.
        Plantilla.Bloque bw = e.audio != null && new File(Col.carpetaMedia(this), e.audio.replace("/", "_")).exists()
                ? new Plantilla.Bloque(Plantilla.SONIDO, e.audio, null)
                : new Plantilla.Bloque(Plantilla.VOZ, e.palabra, "en_GB");
        contenido.addView(altavoz(bw));
        if (!respuesta) aLeer.add(bw);
        if (respuesta) {
            View l = UI.linea(this);
            contenido.addView(l);
            UI.margen(l, this, 0, 22, 0, 22);
            l.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            if (e.espanol != null) {
                CharSequence es = espanol(Espanol.canonico(e.espRaw, e.enRaw, Espanol.tipoIngles(e.tipoRaw)));
                TextView t = UI.texto(this, "", T_PALABRA, UI.TINTA);
                t.setText(es != null ? es : e.espanol);
                t.setGravity(Gravity.CENTER);
                contenido.addView(t);
            }
            if (e.definicion != null) {
                TextView d = UI.texto(this, e.definicion, e.espanol == null ? 18 : T_SEC, e.espanol == null ? UI.TINTA : UI.GRIS);
                d.setGravity(Gravity.CENTER);
                contenido.addView(d);
                UI.margen(d, this, 0, e.espanol == null ? 0 : 12, 0, 0);
            }
            if (e.imagen != null && col.aj.mostrarImagenes()) {
                View v = imagen(e.imagen, carta.nid);
                if (v != null) contenido.addView(v);
            }
            for (String x : e.ejemplos) {
                TextView t = UI.texto(this, "", 16, UI.TINTA);
                t.setText(conPalabra(x, e.palabra));
                t.setTypeface(Typeface.create(Typeface.DEFAULT, Typeface.ITALIC));
                t.setGravity(Gravity.CENTER);
                int p = UI.dp(this, 12);
                t.setPadding(p, UI.dp(this, 10), p, UI.dp(this, 10));
                t.setBackground(UI.redondo(UI.PAPEL, 12, this));
                contenido.addView(t);
                UI.margen(t, this, 0, 14, 0, 0);
                t.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
            }
            if (!e.ejemplos.isEmpty()) {
                Plantilla.Bloque be = new Plantilla.Bloque(Plantilla.VOZ, e.ejemplos.get(0), "en_GB");
                contenido.addView(altavoz(be));
            }
        }
        if (col.aj.audioAuto() && !aLeer.isEmpty()) leer(aLeer);
        if (e.imagen == null && col.aj.imagenesAuto() && col.aj.mostrarImagenes()) {
            final long nid = carta.nid;
            Imagenes.auto(this, nid, new Imagenes.Hecho() {
                @Override public void listo() { if (carta != null && carta.nid == nid) pinta(); }
            });
        }
        scroll.scrollTo(0, 0);
        botones();
    }

    CharSequence conAlternativas(String t) {
        String[] ps = t.split("\\s+/\\s+");
        android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder();
        for (int i = 0; i < ps.length; i++) {
            if (i > 0) {
                int a = sb.length();
                sb.append("  ·  ");
                sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), a, sb.length(), 0);
            }
            int a = sb.length();
            sb.append(ps[i]);
            if (i == 0) sb.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), a, sb.length(), 0);
            java.util.regex.Matcher m = java.util.regex.Pattern.compile("\\([^)]*\\)").matcher(ps[i]);
            while (m.find()) {
                sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), a + m.start(), a + m.end(), 0);
                sb.setSpan(new android.text.style.StyleSpan(Typeface.NORMAL), a + m.start(), a + m.end(), 0);
            }
        }
        return sb;
    }

    /** El ejemplo con la palabra en negrita (respeta la negrita si ya venía). */
    CharSequence conPalabra(String x, String palabra) {
        android.text.SpannableString sp = new android.text.SpannableString(x);
        String raiz = palabra.split("[ /(,]")[0].toLowerCase(java.util.Locale.ROOT);
        if (raiz.length() >= 3) {
            String base = raiz.length() > 4 ? raiz.substring(0, raiz.length() - 1) : raiz;
            java.util.regex.Matcher m = java.util.regex.Pattern.compile("(?i)\\b" + java.util.regex.Pattern.quote(base) + "\\w*").matcher(x);
            while (m.find()) sp.setSpan(new android.text.style.StyleSpan(Typeface.BOLD_ITALIC), m.start(), m.end(), 0);
        }
        return sp;
    }

    /** Linea de texto. Un sustantivo aleman se ve con su articulo de color y el plural debajo. */
    View texto(String html, boolean grande, boolean respuestaTxt, float esc) {
        String plano = Texto.plano(html);
        String[] sus = plano.length() < 70 ? Texto.sustantivo(plano) : null;
        if (sus != null) {
            // [artículo][palabra] en una fila, centrados juntos y a la misma altura;
            // el plural, centrado debajo del conjunto artículo + palabra.
            LinearLayout f = UI.columna(this);
            f.setGravity(Gravity.CENTER_HORIZONTAL);
            LinearLayout fila = UI.fila(this);
            fila.setGravity(Gravity.CENTER_VERTICAL);
            String[] arts = sus[0].split("/");
            for (int k = 0; k < arts.length; k++) {
                int c = arts[k].equals("der") ? DER : arts[k].equals("die") ? DIE : DAS;
                TextView art = UI.chipColor(this, arts[k], Color.WHITE, c);
                art.setTextSize((ancha ? 21 : 15) * UI.ESCALA);
                fila.addView(art);
                if (k > 0) UI.margen(art, this, 6, 0, 0, 0);
            }
            TextView pal = UI.negrita(this, sus[1], T_PALABRA * esc, UI.TINTA);
            pal.setIncludeFontPadding(false);
            pal.setMaxLines(1);
            fila.addView(pal);
            UI.margen(pal, this, 10, 0, 0, 0);
            // Palabras largas (Arbeitsbedingungen): se encoge la letra para que quepa entera en una línea, sin partirla.
            int libre = anchoTexto() - UI.dp(this, 10);
            for (int k = 0; k < fila.getChildCount() - 1; k++) {
                View ch = fila.getChildAt(k);
                ch.measure(View.MeasureSpec.UNSPECIFIED, View.MeasureSpec.UNSPECIFIED);
                libre -= ch.getMeasuredWidth() + (k > 0 ? UI.dp(this, 6) : 0);
            }
            cabeEnUna(pal, libre, 16);
            f.addView(fila);
            TextView pl = UI.texto(this, sus[2] == null ? "sin plural" : sus[2].replace(" / ", " · "), T_SEC * esc, UI.GRIS);
            pl.setGravity(Gravity.CENTER);
            f.addView(pl);
            UI.margen(pl, this, 0, 6, 0, 0);
            UI.margen(f, this, 0, 6, 0, 6);
            return f;
        }
        String[] rf = plano.length() < 60 ? Texto.reflexivo(plano) : null;
        if (rf != null) {
            // Verbo reflexivo: siempre igual, "sich" en su chip y la preposicion en gris.
            String txt = Texto.reflexivoTexto(rf).substring(5);
            String verbo = txt.contains(" ") ? txt.substring(0, txt.indexOf(' ')) : txt;
            String resto = txt.contains(" ") ? txt.substring(txt.indexOf(' ') + 1) : "";
            LinearLayout f = UI.fila(this);
            f.setGravity(Gravity.CENTER);
            TextView si = UI.chipColor(this, "sich", Color.WHITE, SICH);
            si.setTextSize((ancha ? 21 : 15) * UI.ESCALA);
            f.addView(si);
            TextView v = UI.negrita(this, "", T_PALABRA * esc, UI.TINTA);
            v.setText(conPrefijo(verbo));
            f.addView(v);
            UI.margen(v, this, 10, 0, 0, 0);
            if (!resto.isEmpty()) {
                TextView r = UI.texto(this, " " + resto, T_RESP * esc, UI.GRIS);
                f.addView(r);
            }
            UI.margen(f, this, 0, 6, 0, 6);
            return f;
        }
        String[] sep = plano.length() < 60 ? Texto.separable(plano) : null;
        if (sep != null) {
            // Verbo separable: el prefijo en color, pegado al verbo ("ansprechen"), y debajo cómo se separa.
            LinearLayout c = UI.columna(this);
            c.setGravity(Gravity.CENTER_HORIZONTAL);
            String ent = plano.substring(0, plano.indexOf(sep[0] + "|")).trim();
            TextView v = UI.negrita(this, "", T_PALABRA * esc, UI.TINTA);
            android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder();
            if (!ent.isEmpty()) sb.append(ent.replace("jdm.", "jemandem").replace("jdn.", "jemanden").replace("etw.", "etwas")).append(" ");
            sb.append(conPrefijo(sep[0] + "|" + sep[1].substring(sep[0].length())));
            if (!sep[2].isEmpty()) {
                int i = sb.length();
                sb.append(" ").append(sep[2]);
                sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), i, sb.length(), 0);
                sb.setSpan(new android.text.style.StyleSpan(Typeface.NORMAL), i, sb.length(), 0);
            }
            v.setText(sb);
            v.setGravity(Gravity.CENTER);
            c.addView(v);
            TextView h = UI.texto(this, "", 14 * esc, UI.GRIS);
            h.setText(ejemploSeparable(sep));
            h.setGravity(Gravity.CENTER);
            c.addView(h);
            UI.margen(h, this, 0, 6, 0, 0);
            UI.margen(c, this, 0, 6, 0, 6);
            return c;
        }
        // La palabra en alemán va siempre igual (grande y en negrita), sea pregunta o respuesta,
        // como los sustantivos y verbos con prefijo; así una inversa no cambia de tamaño según el tipo.
        boolean aleman = deActual != null && !deActual.isEmpty() && plano.trim().equals(Texto.plano(deActual).trim());
        boolean fuerte = grande || aleman;
        TextView t = UI.texto(this, "", (fuerte ? T_PALABRA : respuestaTxt ? T_RESP : T_SEC + 2) * esc, UI.TINTA);
        if (fuerte) t.setTypeface(Typeface.DEFAULT_BOLD);
        html = html.replace("|", "");
        if (esActual != null && plano.equals(esActual) && !html.contains("<img")) {
            CharSequence es = espanol(Espanol.canonico(plano, deActual, tipoActual));
            if (es != null) {
                TextView te = UI.texto(this, "", (grande ? T_PALABRA : T_RESP) * esc, UI.TINTA);
                te.setText(es);
                te.setGravity(Gravity.CENTER);
                UI.margen(te, this, 0, 4, 0, 4);
                return te;
            }
        }
        String limpio = html.replaceAll("(?i)</?(span|font)[^>]*>", "").trim();
        if (respuestaTxt && limpio.equals(plano) && plano.equals(plano.toUpperCase()) && plano.length() > 2) limpio = plano;
        t.setText(Html.fromHtml(limpio));
        t.setGravity(Gravity.CENTER);
        t.setTextIsSelectable(false);
        // Una sola palabra larga: que no se parta a mitad, mejor encoger la letra.
        if (!plano.trim().contains(" ")) cabeEnUna(t, anchoTexto(), 16);
        UI.margen(t, this, 0, 4, 0, 4);
        return t;
    }

    static final int PREF = 0xFF0E7490;
    static final java.util.regex.Pattern ART_ES = java.util.regex.Pattern.compile(
            "^((?:el|la|los|las|lo|un|una|unos|unas)(?:\\s*/\\s*(?:el|la|los|las))?)\\s+(.+)$", java.util.regex.Pattern.CASE_INSENSITIVE);

    /**
     * Traduccion con un formato unico: articulo en gris ("el / la pariente"), la palabra en negrita y
     * las alternativas separadas por un punto medio ("la foto · las fotos") en vez de barras.
     */
    String deActual = "", esActual, tipoActual;

    CharSequence espanol(Espanol.R r) {
        if (r.principal.isEmpty()) return null;
        android.text.SpannableStringBuilder sb = new android.text.SpannableStringBuilder();
        // Solo las frases de verdad (con punto, exclamación o pregunta) van sin negrita.
        boolean frase = r.principal.matches("^[¿¡].*") || r.principal.matches(".*[.!?…]$");
        sb.append(r.principal);
        if (!frase) sb.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), 0, sb.length(), 0);
        for (String a : r.alternativas) {
            int i = sb.length();
            sb.append("  ·  ");
            sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), i, sb.length(), 0);
            sb.append(a);
        }
        if (r.nota != null) {
            int i = sb.length();
            sb.append("  (").append(r.nota).append(")");
            sb.setSpan(new android.text.style.ForegroundColorSpan(UI.GRIS), i, sb.length(), 0);
            sb.setSpan(new android.text.style.RelativeSizeSpan(0.8f), i, sb.length(), 0);
        }
        return sb;
    }

    /** "an|sprechen" -> "ansprechen" con "an" en color. Sin "|" lo deja tal cual. */
    CharSequence conPrefijo(String v) {
        int i = v.indexOf('|');
        if (i <= 0) return v;
        android.text.SpannableString sp = new android.text.SpannableString(v.replace("|", ""));
        sp.setSpan(new android.text.style.ForegroundColorSpan(UI.oscuro ? 0xFF22D3EE : PREF), 0, i, 0);
        return sp;
    }

    /** Reduce el tamaño de letra hasta que el texto quepa en una línea del ancho dado (sin bajar de minSp). */
    void cabeEnUna(TextView t, int ancho, float minSp) {
        if (ancho <= 0) return;
        float px = t.getTextSize(), min = minSp * getResources().getDisplayMetrics().scaledDensity;
        String txt = t.getText().toString();
        while (px > min && t.getPaint().measureText(txt) > ancho) {
            px -= 1f;
            t.setTextSize(android.util.TypedValue.COMPLEX_UNIT_PX, px);
        }
    }

    /** Pista corta de cómo se separa: "ich spreche … an". */
    CharSequence ejemploSeparable(String[] sep) {
        String base = sep[1].substring(sep[0].length());
        String raiz = base.replaceAll("(e?n)$", "");
        String yo = raiz.endsWith("el") || raiz.endsWith("er") ? raiz.substring(0, raiz.length() - 2) + raiz.substring(raiz.length() - 1) + "e" : raiz + "e";
        if (base.endsWith("ern")) yo = raiz + "e";
        if (base.equals("sein")) yo = "bin";
        return "Se separa: ich " + yo + " … " + sep[0];
    }

    View imagen(String nombre, final long nid) {
        File f = new File(Col.carpetaMedia(this), nombre.replace("/", "_"));
        if (!f.exists()) return null;
        int ancho = anchoTexto();
        Bitmap bm = Imagenes.carga(f, ancho);
        if (bm == null) return null;
        // Ocupa todo el ancho de la tarjeta, como en AnkiDroid; si la foto es muy alta, se limita a casi media pantalla.
        int maxAlto = Math.round(getResources().getDisplayMetrics().heightPixels * 0.42f);
        int w = ancho, h = Math.round(ancho * bm.getHeight() / (float) bm.getWidth());
        if (h > maxAlto) { h = maxAlto; w = Math.round(maxAlto * bm.getWidth() / (float) bm.getHeight()); }
        // La otra cara de esta misma tarjeta ya la encogió: mismo tamaño en las dos caras.
        if (carta != null && fotoCid == carta.id && fotoAltoFijo > 0 && fotoAltoFijo < h) {
            w = Math.round(fotoAltoFijo * bm.getWidth() / (float) bm.getHeight());
            h = fotoAltoFijo;
        }
        ImageView im = new ImageView(this);
        im.setImageBitmap(bm);
        im.setScaleType(ImageView.ScaleType.FIT_XY);
        im.setClipToOutline(true);
        im.setBackground(UI.redondo(UI.PAPEL, 14, this));
        if (ancha && panelFoto.getChildCount() == 0) {
            panelFoto.addView(im, new FrameLayout.LayoutParams(bm.getWidth(), bm.getHeight()));
            return null;
        }
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(w, h);
        lp.gravity = Gravity.CENTER_HORIZONTAL;
        lp.topMargin = UI.dp(this, 14);
        lp.bottomMargin = UI.dp(this, 6);
        im.setLayoutParams(lp);
        fotoActual = im;
        fotoProporcion = bm.getWidth() / (float) bm.getHeight();
        return im;
    }

    View altavoz(final Plantilla.Bloque b) {
        TextView t = UI.chipColor(this, "▶  Escuchar", UI.VERDE, UI.VERDE_SUAVE);
        t.setPadding(UI.dp(this, 14), UI.dp(this, 7), UI.dp(this, 14), UI.dp(this, 7));
        UI.pulsable(t);
        t.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                List<Plantilla.Bloque> l = new ArrayList<>();
                l.add(b);
                leer(l);
            }
        });
        UI.margen(t, this, 0, 12, 0, 4);
        return t;
    }

    // ---------------- Voz y audio ----------------

    /** Se está repintando sin que haya cambiado la tarjeta (la ventana del ordenador cambia de tamaño): no se vuelve a leer. */
    boolean callada;
    /** Lo último que se ha leído, para repetirlo con el teclado en el ordenador. */
    List<Plantilla.Bloque> leido;

    void leer(List<Plantilla.Bloque> bs) {
        if (callada) return;
        leido = new ArrayList<>(bs);
        para();
        boolean primero = true;
        for (Plantilla.Bloque b : bs) {
            if (b.tipo == Plantilla.SONIDO) {
                // Audio grabado de la nota: el primero se reproduce.
                File f = new File(Col.carpetaMedia(this), b.valor.replace("/", "_"));
                if (f.exists() && mp == null) {
                    try {
                        mp = new MediaPlayer();
                        mp.setDataSource(f.getPath());
                        mp.prepare();
                        mp.start();
                    } catch (Exception e) { mp = null; }
                }
                continue;
            }
            if (!col.aj.vozMovil()) continue;
            if (!ttsListo) { pendienteVoz.add(b); continue; }
            String[] p = (b.idioma == null ? "de_DE" : b.idioma).split("[_-]");
            Locale loc = p.length > 1 ? new Locale(p[0], p[1]) : new Locale(p[0]);
            tts.setLanguage(loc);
            tts.speak(loc.getLanguage().equals("en") ? Ingles.voz(b.valor) : Texto.paraVoz(b.valor, col.aj.pluralesEnteros()), primero ? TextToSpeech.QUEUE_FLUSH : TextToSpeech.QUEUE_ADD, null, "memo" + System.nanoTime());
            primero = false;
        }
    }

    void editaNota() {
        Editor.abre(this, carta.nid, new Runnable() { @Override public void run() {
            if (carta == null || col.carta(carta.id) == null) siguiente(0); else pinta();
        } });
    }

    void para() {
        if (tts != null && ttsListo) tts.stop();
        if (mp != null) { try { mp.stop(); mp.release(); } catch (Exception e) { /* nada */ } mp = null; }
    }

    // ---------------- Botones ----------------

    void estadoDeshacer() {
        boolean si = hayDeshacer() || (respuesta && carta != null);
        tDeshacer.setEnabled(si);
        tDeshacer.setAlpha(si ? 1f : 0.25f);
    }

    void botones() {
        abajo.removeAllViews();
        if (vistaNid != 0) {
            TextView b = UI.boton(this, respuesta ? "Ver la pregunta" : "Ver la respuesta", true);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { respuesta = !respuesta; pinta(); } });
            abajo.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            return;
        }
        estadoDeshacer();
        if (!respuesta) {
            TextView b = UI.boton(this, "Mostrar respuesta", true);
            b.setOnClickListener(new View.OnClickListener() {
                @Override public void onClick(View v) { respuesta = true; pinta(); }
            });
            // El botón ocupa lo mismo que la fila de respuestas: si la barra de abajo cambiase de alto al
            // girar la tarjeta, la foto se encogería distinto en cada cara y se movería.
            abajo.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, altoAbajo()));
            return;
        }
        abajo.addView(filaRespuestas(), new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, altoAbajo()));
    }

    /** Alto de la barra de abajo, el mismo en la pregunta y en la respuesta: el mayor entre «Mostrar respuesta» y
     *  la fila de los cuatro botones de esta tarjeta (los intervalos cambian de una tarjeta a otra, así que se mide
     *  con los de esta). Si la barra cambiase de alto al girar, la foto se encogería distinto y se movería. */
    long altoCid = -1;
    int altoBarra;
    int altoAbajo() {
        long cid = carta == null ? 0 : carta.id;
        if (cid != altoCid) {
            altoBarra = Math.max(altoNatural(UI.boton(this, "Mostrar respuesta", true)), altoNatural(filaRespuestas()));
            altoCid = cid;
        }
        return altoBarra;
    }

    int altoNatural(View v) {
        int ancho = Math.min(anchoTexto(), UI.dp(this, ancha ? 640 : 9999));
        v.measure(View.MeasureSpec.makeMeasureSpec(ancho, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(0, View.MeasureSpec.UNSPECIFIED));
        return v.getMeasuredHeight();
    }

    LinearLayout filaRespuestas() {
        LinearLayout f = UI.fila(this);
        String[] nombres = {"Otra vez", "Difícil", "Bien", "Fácil"};
        int[] colores = {UI.ROJO, UI.GRIS, UI.VERDE, UI.AZUL};
        int[] fondos = {UI.ROJO_SUAVE, UI.PIEDRA, UI.VERDE_SUAVE, UI.AZUL_SUAVE};
        for (int i = 0; i < 4; i++) {
            final int ease = i + 1;
            Col.Paso p = col.calcula(carta, ease);
            LinearLayout b = UI.columna(this);
            b.setGravity(Gravity.CENTER);
            b.setBackground(UI.redondo(fondos[i], 13, this));
            b.setPadding(0, UI.dp(this, 10), 0, UI.dp(this, 10));
            TextView iv = UI.texto(this, Col.etiqueta(p.segundos), 12.5f, colores[i]);
            iv.setGravity(Gravity.CENTER);
            b.addView(iv);
            TextView n = UI.negrita(this, nombres[i], 14.5f, colores[i] == UI.GRIS ? UI.TINTA : colores[i]);
            n.setGravity(Gravity.CENTER);
            b.addView(n);
            UI.pulsable(b);
            b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { responde(ease); } });
            LinearLayout.LayoutParams lp = UI.lpPeso(1);
            if (i > 0) lp.leftMargin = UI.dp(this, 8);
            f.addView(b, lp);
        }
        return f;
    }

    boolean hayDeshacer() {
        if (diaPila != col.inicioDia()) { PILA.clear(); RIDS.clear(); diaPila = col.inicioDia(); }
        return ultimaDelMazo() >= 0;
    }

    /** ¿Esta respuesta guardada es de una tarjeta de este mazo (o sus submazos)? La pila es común a todos los mazos. */
    boolean delMazo(Col.Card c) {
        if (mazo == null) return true;
        java.util.List<Long> ids = col.idsSubarbol(mazo);
        return ids.contains(c.did) || (c.odid != 0 && ids.contains(c.odid));
    }

    int ultimaDelMazo() {
        for (int i = PILA.size() - 1; i >= 0; i--) if (delMazo(PILA.get(i))) return i;
        return -1;
    }

    int cuantasDelMazo() {
        int n = 0;
        for (Col.Card c : PILA) if (delMazo(c)) n++;
        return n;
    }

    void responde(int ease) {
        para();
        hayDeshacer();
        long rid = col.responde(carta, ease, System.currentTimeMillis() - inicio);
        if (rid != 0) { PILA.add(carta); RIDS.add(rid); hechas++; }
        siguiente(carta.id);
    }

    /** Quita la ultima respuesta guardada y devuelve su tarjeta tal como estaba. */
    Col.Card sacaUltima() {
        int i = ultimaDelMazo();
        Col.Card c = PILA.remove(i);
        col.deshace(c, RIDS.remove(i));
        hechas = Math.max(0, hechas - 1);
        return c;
    }

    void deshacerTodo() {
        if (!hayDeshacer()) return;
        int n = cuantasDelMazo();
        Col.Card c = null;
        while (ultimaDelMazo() >= 0) c = sacaUltima();
        carta = col.carta(c.id); altoCid = -1; fotoCid = 0; fotoYCid = 0;
        if (carta == null) { siguiente(0); return; }
        respuesta = false;
        inicio = System.currentTimeMillis();
        contadores();
        pinta();
        Toast.makeText(this, n == 1 ? "Deshecha 1 respuesta" : "Deshechas " + n + " respuestas", Toast.LENGTH_SHORT).show();
    }

    void deshacer() {
        if (respuesta && carta != null) { respuesta = false; pinta(); return; }
        if (!hayDeshacer()) { Toast.makeText(this, "No hay nada que deshacer", Toast.LENGTH_SHORT).show(); return; }
        Col.Card antes = sacaUltima();
        carta = col.carta(antes.id); altoCid = -1; fotoCid = 0; fotoYCid = 0;
        if (carta == null) { siguiente(0); return; }   // la nota se borro
        respuesta = false;
        inicio = System.currentTimeMillis();
        contadores();
        pinta();
    }

    void deshacerUna() {
        respuesta = false;
        deshacer();
    }

    void menu() {
        Hoja h = new Hoja(this, null);
        if (respuesta) h.opcion("Volver a la pregunta", null, new Runnable() { @Override public void run() { deshacer(); } });
        final int nPila = hayDeshacer() ? cuantasDelMazo() : 0;
        h.opcion("Deshacer la última", nPila == 0 ? "—" : null, new Runnable() {
            @Override public void run() { if (respuesta) { respuesta = false; } deshacerUna(); }
        });
        if (nPila > 1) h.opcion("Deshacer todo lo de hoy", nPila + " respuestas", new Runnable() {
            @Override public void run() {
                Hoja.confirma(StudyActivity.this, "¿Deshacer las " + nPila + " respuestas de hoy?", "Esas tarjetas vuelven a estar como antes de responderlas.", "Deshacer", false, new Runnable() {
                    @Override public void run() { deshacerTodo(); }
                });
            }
        });
        if (carta != null) {
            h.opcion("Leer otra vez", null, new Runnable() {
                @Override public void run() {
                    String[] x = html();
                    List<Plantilla.Bloque> l = new ArrayList<>();
                    for (Plantilla.Bloque b : Plantilla.bloques(respuesta ? x[1] : x[0]))
                        if (b.tipo == Plantilla.VOZ || b.tipo == Plantilla.SONIDO) l.add(b);
                    leer(l);
                }
            });
            h.opcion("Añadir o cambiar imagen", null, new Runnable() {
                @Override public void run() {
                    String palabra = Texto.plano(campos(carta.nid)[0]);
                    String[] s = Texto.sustantivo(palabra);
                    if (s != null) palabra = s[1];
                    Imagenes.abre(StudyActivity.this, carta.nid, palabra, new Imagenes.Hecho() {
                        @Override public void listo() { pinta(); Toast.makeText(StudyActivity.this, "Imagen añadida", Toast.LENGTH_SHORT).show(); }
                    });
                }
            });
            h.opcion("Quitar imagen", null, new Runnable() {
                @Override public void run() { Imagenes.quita(col, carta.nid); col.aj.pon("sinImg_" + carta.nid, true); pinta(); }
            });
            h.opcion("Editar nota", null, new Runnable() { @Override public void run() { editaNota(); } });
            h.opcion("Eliminar tarjeta", null, new Runnable() {
                @Override public void run() {
                    final long nid = carta.nid;
                    Hoja.confirma(StudyActivity.this, "¿Eliminar esta tarjeta?", "Se borra la nota con todas sus tarjetas (también la inversa) y su progreso. No se puede deshacer.", "Eliminar", true, new Runnable() {
                        @Override public void run() {
                            para();
                            col.borraNota(nid);
                            // Que «Deshacer» no intente devolver una tarjeta que ya no existe.
                            for (int i = PILA.size() - 1; i >= 0; i--) if (PILA.get(i).nid == nid) { PILA.remove(i); RIDS.remove(i); }
                            Toast.makeText(StudyActivity.this, "Tarjeta eliminada", Toast.LENGTH_SHORT).show();
                            if (vistaNid != 0) { finish(); return; }
                            siguiente(0);
                        }
                    });
                }
            });
            h.opcion(carta.flags != 0 ? "Quitar marca" : "Marcar", null, new Runnable() {
                @Override public void run() { col.marca(carta, carta.flags == 0); Toast.makeText(StudyActivity.this, carta.flags != 0 ? "Marcada" : "Sin marca", Toast.LENGTH_SHORT).show(); }
            });
        }
        h.muestra();
    }

    void fin() {
        if (ancha) { panelFoto.setVisibility(View.GONE); contenido.setPadding(0, UI.dp(this, 26), 0, UI.dp(this, 26)); }
        contenido.removeAllViews();
        contenido.setGravity(Gravity.CENTER);
        abajo.removeAllViews();
        boolean anima = hechas > 0;
        java.util.List<View> textos = new java.util.ArrayList<View>();
        // Al saltar, las cartas salen por encima de su hueco: el contenedor no debe recortarlas.
        contenido.setClipChildren(false);
        contenido.setClipToPadding(false);
        final FrameLayout cartas = (FrameLayout) mazoCerrando(anima, textos);
        contenido.addView(cartas);
        TextView t = UI.negrita(this, "Hecho por hoy", 26, UI.TINTA);
        t.setGravity(Gravity.CENTER);
        contenido.addView(t);
        UI.margen(t, this, 0, 26, 0, 0);
        textos.add(t);
        TextView s = UI.texto(this, hechas == 0 ? "Este mazo no tiene tarjetas pendientes ahora."
                : "Has repasado " + hechas + (hechas == 1 ? " tarjeta." : " tarjetas."), 15, UI.GRIS);
        s.setGravity(Gravity.CENTER);
        contenido.addView(s);
        UI.margen(s, this, 0, 8, 0, 0);
        textos.add(s);
        int prox = proximaAprendiendo();
        if (prox > 0) {
            TextView p = UI.texto(this, "La siguiente tarjeta en aprendizaje vuelve en " + Col.etiqueta(prox) + ".", 14, UI.GRIS);
            p.setGravity(Gravity.CENTER);
            contenido.addView(p);
            UI.margen(p, this, 0, 6, 0, 0);
            textos.add(p);
        }
        if (anima) for (View x : textos) { x.setAlpha(0f); x.setTranslationY(UI.dp(this, 8)); }
        col.cuenta();
        final Col.Deck sig = col.siguienteMazo(mazo);
        // Saltito de la carta blanca 2 s después de la animación, si quedan otros mazos por hacer.
        if (sig != null) saltito(cartas, (anima ? 1950 : 300) + 2000);
        if (sig != null) {
            final int pend = sig.n + sig.l + sig.r;
            TextView sb = UI.boton(this, "Siguiente: " + col.nombre(sig) + " (" + pend + ")", true);
            sb.setSingleLine(true);
            sb.setEllipsize(android.text.TextUtils.TruncateAt.END);
            sb.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) {
                col.aj.pon("ultimoMazo", String.valueOf(sig.id));
                startActivity(new android.content.Intent(StudyActivity.this, StudyActivity.class).putExtra("mazo", sig.id));
                overridePendingTransition(0, 0);
                finish();
            } });
            abajo.addView(sb, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        }
        TextView b = UI.boton(this, "Volver a los mazos", sig == null);
        b.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { finish(); } });
        abajo.addView(b, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        if (sig != null) UI.margen(b, this, 0, 8, 0, 0);
        b.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        if (hayDeshacer()) {
            TextView d = UI.boton(this, "Deshacer la última", false);
            d.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { deshacer(); botonesSiHay(); } });
            abajo.addView(d, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            UI.margen(d, this, 0, 8, 0, 0);
            d.getLayoutParams().width = ViewGroup.LayoutParams.MATCH_PARENT;
        }
    }

    /** Las cartas dan dos botecitos para recordar que quedan mazos: primero la blanca y, un instante
     *  después, las verdes asoman por debajo. Una sola vez; si ya has salido, nada. */
    void saltito(final FrameLayout cartas, long espera) {
        if (cartas == null || cartas.getChildCount() < 3) return;
        cartas.postDelayed(new Runnable() { @Override public void run() {
            if (isFinishing() || !cartas.isAttachedToWindow()) return;
            // Un toque cada vez que la carta blanca vuelve a tocar el suelo (a 410 y 820 ms), lanzado
            // 50 ms antes por lo que tarda el móvil en hacerlo sonar.
            final Runnable t1 = UI.sonido(StudyActivity.this, "sonido_toque"), t2 = UI.sonido(StudyActivity.this, "sonido_toque");
            if (t1 != null) { cartas.postDelayed(t1, 410 - MainActivity.RETRASO_SONIDO); cartas.postDelayed(t2, 820 - MainActivity.RETRASO_SONIDO); }
            for (int i = 0; i < 3; i++) {
                View c = cartas.getChildAt(i);
                // Las verdes se quitaron al cerrar el mazo: vuelven, justo detrás de la blanca.
                c.setVisibility(View.VISIBLE);
                float alto = UI.dp(StudyActivity.this, i == 2 ? 36 : 30);
                android.animation.ObjectAnimator s = android.animation.ObjectAnimator.ofFloat(c, "translationY", 0f, -alto, 0f, -alto * 0.42f, 0f);
                s.setDuration(820);
                s.setStartDelay(i == 2 ? 0 : (i == 1 ? 80 : 160));
                s.setInterpolator(new android.animation.TimeInterpolator() {
                    @Override public float getInterpolation(float t) {
                        // Cada tramo sube frenando y cae acelerando, como un bote de verdad.
                        float n = t * 4f; int k = (int) Math.min(3, Math.floor(n)); float f = n - k;
                        float e = (k % 2 == 0) ? 1f - (1f - f) * (1f - f) : f * f;
                        return (k + e) / 4f;
                    }
                });
                s.start();
            }
        } }, espera);
    }

    /**
     * Las cartas del logo. Al acabar el día: empiezan abiertas en abanico, se cierran en un mazo
     * y la carta de la m da una vuelta; después aparecen los textos.
     */
    View mazoCerrando(boolean anima, final java.util.List<View> textos) {
        final FrameLayout fl = new FrameLayout(this);
        int w = UI.dp(this, 96), h = Math.round(w * 600f / 460f);
        final float radio = w * 60f / 460f;
        String[] nombres = {"carta_madura", "carta_joven", "carta_m"};
        float[] ang = {-22f, -8f, 8f}, dx = {-0.07f, 0f, 0.07f}, dy = {0.07f, 0.045f, 0f};
        final java.util.List<android.animation.Animator> l = new java.util.ArrayList<android.animation.Animator>();
        for (int i = 0; i < 3; i++) {
            ImageView v = new ImageView(this);
            v.setImageResource(getResources().getIdentifier(nombres[i], "drawable", getPackageName()));
            v.setScaleType(ImageView.ScaleType.FIT_XY);
            v.setOutlineProvider(new android.view.ViewOutlineProvider() {
                @Override public void getOutline(View x, android.graphics.Outline o) { o.setRoundRect(0, 0, x.getWidth(), x.getHeight(), radio); }
            });
            v.setElevation(UI.dp(this, 4));
            fl.addView(v, new FrameLayout.LayoutParams(w, h, Gravity.CENTER));
            if (!anima) continue;
            v.setLayerType(View.LAYER_TYPE_HARDWARE, null);
            v.setRotation(ang[i]);
            v.setTranslationX(dx[i] * w);
            v.setTranslationY(dy[i] * w);
            android.animation.ObjectAnimator cierra = android.animation.ObjectAnimator.ofPropertyValuesHolder(v,
                    android.animation.PropertyValuesHolder.ofFloat("rotation", ang[i], 0f),
                    android.animation.PropertyValuesHolder.ofFloat("translationX", dx[i] * w, 0f),
                    android.animation.PropertyValuesHolder.ofFloat("translationY", dy[i] * w, 0f),
                    android.animation.PropertyValuesHolder.ofFloat("scaleX", 1f, i < 2 ? 0.94f : 1f),
                    android.animation.PropertyValuesHolder.ofFloat("scaleY", 1f, i < 2 ? 0.94f : 1f));
            cierra.setDuration(440);
            cierra.setStartDelay(250);
            // Se acercan cada vez más deprisa y se juntan de golpe: el choque es un instante claro para el clic.
            cierra.setInterpolator(new android.view.animation.AccelerateInterpolator(1.6f));
            l.add(cierra);
            // Clic en el instante en que las cartas se juntan.
            // Clic corto justo en el fotograma en que las cartas se juntan.
            if (i == 2) UI.alAcabar(cierra, UI.sonido(this, "sonido_cierra"));
            if (i < 2) {
                // Las verdes se quitan de golpe en cuanto el mazo queda cerrado (están justo detrás de la
                // blanca, así que no se nota) y antes de que la blanca pierda la sombra y gire.
                final View verde = v;
                cierra.addListener(new android.animation.AnimatorListenerAdapter() {
                    @Override public void onAnimationEnd(android.animation.Animator an) { verde.setVisibility(View.GONE); }
                });
            }
            if (i == 2) {
                final ImageView blanca = v;
                v.setBackgroundColor(0xFFFFFFFF);
                v.setClipToOutline(true);
                v.setCameraDistance(10000 * getResources().getDisplayMetrics().density);
                // La sombra de Android no sigue los giros en 3D y hace cosas raras: se quita durante la vuelta
                // y vuelve al final. En los temas claros, un borde fino hace que la carta se siga viendo sin sombra.
                if (!UI.oscuro) {
                    android.graphics.drawable.GradientDrawable borde = new android.graphics.drawable.GradientDrawable();
                    borde.setCornerRadius(radio);
                    borde.setStroke(Math.max(1, UI.dp(this, 1)), UI.BORDE);
                    v.setForeground(borde);
                }
                android.animation.ObjectAnimator sinSombra = android.animation.ObjectAnimator.ofFloat(v, "elevation", UI.dp(this, 4), 0f);
                sinSombra.setDuration(140);
                sinSombra.setStartDelay(800);
                l.add(sinSombra);
                android.animation.ObjectAnimator conSombra = android.animation.ObjectAnimator.ofFloat(v, "elevation", 0f, UI.dp(this, 4));
                conSombra.setDuration(220);
                conSombra.setStartDelay(1700);
                l.add(conSombra);
                android.animation.ObjectAnimator gira = android.animation.ObjectAnimator.ofPropertyValuesHolder(v,
                        android.animation.PropertyValuesHolder.ofFloat("rotationY", 0f, 360f),
                        android.animation.PropertyValuesHolder.ofFloat("scaleX", 1f, 1.12f, 1f),
                        android.animation.PropertyValuesHolder.ofFloat("scaleY", 1f, 1.12f, 1f));
                gira.setDuration(760);
                gira.setStartDelay(920);
                // De espaldas (entre 90° y 270°) se ve el dorso blanco, no la m al revés.
                final android.graphics.drawable.Drawable cara = v.getDrawable();
                gira.addUpdateListener(new android.animation.ValueAnimator.AnimatorUpdateListener() {
                    @Override public void onAnimationUpdate(android.animation.ValueAnimator a) {
                        float r = blanca.getRotationY() % 360f;
                        boolean dorso = r > 90f && r < 270f;
                        if (dorso && blanca.getDrawable() != null) blanca.setImageDrawable(null);
                        else if (!dorso && blanca.getDrawable() == null) blanca.setImageDrawable(cara);
                    }
                });
                gira.setInterpolator(new android.view.animation.AccelerateDecelerateInterpolator());
                UI.alEmpezar(gira, UI.sonido(this, "sonido_giro"));
                UI.alAcabar(gira, UI.sonido(this, "sonido_toque"));
                l.add(gira);
            }
        }
        if (anima) {
            fl.post(new Runnable() {
                @Override public void run() {
                    for (int k = 0; k < textos.size(); k++) {
                        android.animation.ObjectAnimator ap = android.animation.ObjectAnimator.ofPropertyValuesHolder(textos.get(k),
                                android.animation.PropertyValuesHolder.ofFloat("alpha", 0f, 1f),
                                android.animation.PropertyValuesHolder.ofFloat("translationY", UI.dp(StudyActivity.this, 8), 0f));
                        ap.setDuration(360);
                        ap.setStartDelay(1520 + 90 * k);
                        ap.setInterpolator(new android.view.animation.DecelerateInterpolator());
                        l.add(ap);
                    }
                    android.animation.AnimatorSet set = new android.animation.AnimatorSet();
                    set.playTogether(l);
                    set.start();
                }
            });
        }
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(Math.round(w * 1.6f), Math.round(h * 1.3f));
        lp.gravity = Gravity.CENTER_HORIZONTAL;
        fl.setLayoutParams(lp);
        fl.setClipChildren(false);
        return fl;
    }

    void botonesSiHay() { if (carta != null) contenido.setGravity(Gravity.CENTER_HORIZONTAL); }

    int proximaAprendiendo() {
        try (android.database.Cursor c = col.db.rawQuery("SELECT min(due) FROM cards WHERE queue=1 AND did IN " + Col.enLista(col.idsSubarbol(mazo)), null)) {
            if (c.moveToFirst() && !c.isNull(0)) {
                long s = c.getLong(0) - System.currentTimeMillis() / 1000;
                if (s > 0 && s < 86400) return (int) s;
            }
        }
        return 0;
    }

    @Override protected void onDestroy() {
        para();
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }
}
