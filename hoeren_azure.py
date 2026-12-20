"""Graba los Hören de res/raw/examenes.json con voces neuronales de Azure AI Speech (de-DE, de-AT, de-CH).

Uso: AZURE_SPEECH_KEY=... AZURE_SPEECH_REGION=westeurope python3 hoeren_azure.py <salida> [--max-car N] [--hechos fichero]
- Cada hablante de un audio lleva una voz distinta del mismo sexo (F*/M*), elegida al azar con semilla = id del audio;
  el locutor (N1) es siempre una voz de estudio alemana. Así salen decenas de voces distintas en todo el examen.
- --max-car: tope de caracteres por ejecución (el plan gratuito F0 da 500.000 al mes). Se cuenta el SSML entero.
- --hechos: lista de "id huella" ya grabados con Azure; lo que ya está y no ha cambiado no se vuelve a pedir.
Sale un <salida>/hoeren_<id>.ogg por audio (Opus 12 kbps mono voip).
- --muestras: solo graba una frase con cada voz en <salida>/muestra_<voz>.ogg, para escucharlas antes de regrabar.
- Reparto: cada hablante toma la voz de su sexo menos usada hasta ese momento (empates al azar), así todas salen
  más o menos el mismo número de veces y no se repite ninguna dentro de un audio.
"""
import hashlib, json, os, random, subprocess, sys, time, urllib.request, urllib.error
from xml.sax.saxutils import escape
RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.argv, _args = [sys.argv[0], "/tmp", "/tmp"], sys.argv[1:]
sys.path.insert(0, RAIZ)
from hoeren import limpia, audios
SALIDA = _args[0]
def opt(n, d=None):
    return _args[_args.index(n) + 1] if n in _args else d
MAXCAR = int(opt("--max-car", "480000"))
HECHOS = opt("--hechos", os.path.join(RAIZ, ".github", "azure_hechos.txt"))
KEY, REG = os.environ["AZURE_SPEECH_KEY"], os.environ.get("AZURE_SPEECH_REGION", "westeurope")
TTS = "https://%s.tts.speech.microsoft.com/cognitiveservices/v1" % REG

def voces():
    r = urllib.request.Request("https://%s.tts.speech.microsoft.com/cognitiveservices/voices/list" % REG, headers={"Ocp-Apim-Subscription-Key": KEY})
    vs = json.load(urllib.request.urlopen(r))
    vs = [v for v in vs if v["Locale"] in ("de-DE", "de-AT", "de-CH") and v.get("VoiceType") == "Neural" and "Multilingual" not in v["ShortName"]]
    F = sorted(v["ShortName"] for v in vs if v["Gender"] == "Female")
    M = sorted(v["ShortName"] for v in vs if v["Gender"] == "Male")
    print("voces F:", F, "\nvoces M:", M, flush=True)
    return F, M

def ssml(lineas, asig, rate, pausa):
    # líneas seguidas del mismo hablante van en un solo <voice> (Azure admite como mucho 50 por petición)
    grupos = []
    for s, t in lineas:
        if grupos and grupos[-1][0] == s: grupos[-1][1].append(t)
        else: grupos.append((s, [t]))
    partes = []
    for i, (s, ts) in enumerate(grupos):
        cuerpo = '<break time="600ms"/>'.join(escape(limpia(t)) for t in ts)
        brk = '<break time="%dms"/>' % pausa if i < len(grupos) - 1 else ""
        partes.append('<voice name="%s"><prosody rate="%s">%s</prosody>%s</voice>' % (asig[s], rate, cuerpo, brk))
    assert len(partes) <= 50
    return '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE">%s</speak>' % "".join(partes)

def pide(x, out):
    for intento in range(6):
        r = urllib.request.Request(TTS, data=x.encode("utf-8"), headers={"Ocp-Apim-Subscription-Key": KEY,
            "Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": "riff-24khz-16bit-mono-pcm", "User-Agent": "memo-hoeren"})
        try:
            open(out, "wb").write(urllib.request.urlopen(r, timeout=120).read()); return True
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, e.read()[:200], flush=True)
            if e.code in (429, 500, 503): time.sleep(5 * 2 ** intento); continue
            if e.code == 403: sys.exit("cuota agotada o clave mal")
            return False
    return False

def main():
    d = json.load(open(os.path.join(RAIZ, "res/raw/examenes.json"), encoding="utf-8"))
    F, M = voces()
    ESTUDIO = [v for v in F + M if v.startswith("de-DE-")]
    hechos = {}
    if os.path.exists(HECHOS):
        for l in open(HECHOS):
            if l.strip(): a, h = l.split(); hechos[a] = h
    os.makedirs(SALIDA, exist_ok=True); gastado = 0; n = 0
    if "--muestras" in _args:
        frase = "Guten Tag! Ich heiße %s. Der Zug nach München hat heute zwanzig Minuten Verspätung, deshalb komme ich etwas später."
        for v in F + M:
            nombre = v.split("-")[2].replace("Neural", "")
            x = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE"><voice name="%s">%s</voice></speak>' % (v, frase % nombre)
            wav = os.path.join(SALIDA, "muestra_%s.wav" % v)
            if pide(x, wav):
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-ac", "1", "-ar", "16000", "-c:a", "libopus",
                                "-b:a", "12k", "-application", "voip", wav[:-4] + ".ogg"], check=True)
                os.remove(wav); gastado += len(x)
        print("muestras:", len(F + M), "voces, caracteres", gastado, flush=True)
        return
    # uso por grupo (A1/A2 y B1+), para que en cada grupo todas sus voces salgan lo mismo
    usos = {g: {v: 0 for v in F + M} for g in ("A", "B")}
    for a, nivel in audios(d):
        aid = a["id"]; rnd = random.Random(aid)
        quien = []
        for s, _ in a["lineas"]:
            if s not in quien: quien.append(s)
        fs, ms = F[:], M[:]; rnd.shuffle(fs); rnd.shuffle(ms)
        if nivel in ("A1", "A2"):  # en A1/A2 solo voces de Alemania, que se entienden mejor
            fs = [v for v in fs if v.startswith("de-DE")] or fs; ms = [v for v in ms if v.startswith("de-DE")] or ms
        uso = usos["A" if nivel in ("A1", "A2") else "B"]
        asig = {}
        for s in quien:
            if s.startswith("N"):  # el locutor, siempre una voz de estudio alemana
                pool = [v for v in ESTUDIO if v in (fs + ms)] or ESTUDIO
                asig[s] = min(pool, key=lambda v: (uso[v], pool.index(v)))
        for s in quien:
            if s in asig: continue
            pool = [v for v in (fs if s.startswith("F") else ms) if v not in asig.values()] or (fs if s.startswith("F") else ms)
            asig[s] = min(pool, key=lambda v: (uso[v], pool.index(v)))
        for v in asig.values(): uso[v] += 1
        rate = "-12%" if nivel == "A1" else "-6%" if nivel == "A2" else "0%"
        x = ssml(a["lineas"], asig, rate, 900 if len(quien) > 1 else 600)
        huella = hashlib.md5(x.encode()).hexdigest()[:12]
        if hechos.get(aid) == huella: continue
        if gastado + len(x) > MAXCAR:
            print("tope de caracteres alcanzado:", gastado, flush=True); break
        nombre = "hoeren_" + aid.replace("-", "_")
        wav = os.path.join(SALIDA, nombre + ".wav")
        if not pide(x, wav): print("FALLO", aid, flush=True); continue
        gastado += len(x); n += 1
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", "adelay=400,apad=pad_dur=0.6", "-ac", "1", "-ar", "16000",
                        "-c:a", "libopus", "-b:a", "12k", "-application", "voip", os.path.join(SALIDA, nombre + ".ogg")], check=True)
        os.remove(wav)
        hechos[aid] = huella
        with open(HECHOS, "w") as f:
            for k2 in sorted(hechos): f.write("%s %s\n" % (k2, hechos[k2]))
        print(nombre, asig, len(x), flush=True)
    print("grabados", n, "caracteres", gastado, flush=True)

if __name__ == "__main__":
    main()
