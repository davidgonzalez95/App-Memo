"""Graba los Hören de res/raw/examenes.json con voces neuronales de Azure AI Speech (de-DE, de-AT, de-CH).

Uso: AZURE_SPEECH_KEY=... AZURE_SPEECH_REGION=westeurope python3 hoeren_azure.py <salida> [--max-car N] [--hechos fichero]
- Cada hablante de un audio lleva una voz distinta del mismo sexo (F*/M*), elegida al azar con semilla = id del audio;
  el locutor (N1) es siempre una voz de estudio alemana. Así salen decenas de voces distintas en todo el examen.
- --max-car: tope de caracteres por ejecución (el plan gratuito F0 da 500.000 al mes). Se cuenta el SSML entero.
- --hechos: lista de "id huella" ya grabados con Azure; lo que ya está y no ha cambiado no se vuelve a pedir.
Sale un <salida>/hoeren_<id>.ogg por audio (Opus 16 kbps mono voip, como los de Piper).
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
    for a, nivel in audios(d):
        aid = a["id"]; rnd = random.Random(aid)
        quien = []
        for s, _ in a["lineas"]:
            if s not in quien: quien.append(s)
        fs, ms = F[:], M[:]; rnd.shuffle(fs); rnd.shuffle(ms)
        if nivel in ("A1", "A2"):  # en A1/A2 solo voces de Alemania, que se entienden mejor
            fs = [v for v in fs if v.startswith("de-DE")] or fs; ms = [v for v in ms if v.startswith("de-DE")] or ms
        asig = {}
        for s in quien:
            if s.startswith("N"): asig[s] = rnd.choice([v for v in ESTUDIO if v in (fs + ms)] or ESTUDIO)
        for s in quien:
            if s in asig: continue
            pool = fs if s.startswith("F") else ms
            asig[s] = next((v for v in pool if v not in asig.values()), pool[0])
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
                        "-c:a", "libopus", "-b:a", "16k", "-application", "voip", os.path.join(SALIDA, nombre + ".ogg")], check=True)
        os.remove(wav)
        hechos[aid] = huella
        with open(HECHOS, "w") as f:
            for k2 in sorted(hechos): f.write("%s %s\n" % (k2, hechos[k2]))
        print(nombre, asig, len(x), flush=True)
    print("grabados", n, "caracteres", gastado, flush=True)

if __name__ == "__main__":
    main()
