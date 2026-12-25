"""Graba los Hören de res/raw/examenes.json con voces neuronales de Azure AI Speech (de-DE, de-AT, de-CH).

Uso: AZURE_SPEECH_KEY=... AZURE_SPEECH_REGION=westeurope python3 hoeren_azure.py <salida> [--piloto] [--max-car N] [--hechos fichero]
- Cada hablante toma la voz de su sexo menos usada hasta ese momento (empates al azar con semilla = id del audio), sin
  repetir voz dentro de un audio: así todas salen más o menos lo mismo y el resultado es siempre igual.
- --piloto: solo unos pocos de cada nivel, para comprobarlos antes de grabar (y pagar) todo.
- --max-car: tope de caracteres por ejecución. Plan S0: el F0 gratuito no vale para uso comercial.
- --hechos: lista de "id huella" ya grabados con Azure; lo que ya está y no ha cambiado no se vuelve a pedir.
Sale un <salida>/hoeren_<id>.ogg por audio (Opus 12 kbps mono voip).
"""
import collections, concurrent.futures, hashlib, http.client, json, os, random, re, subprocess, sys, threading, time, urllib.request, urllib.error
from xml.sax.saxutils import escape
RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.argv, _args = [sys.argv[0], "/tmp", "/tmp"], sys.argv[1:]
sys.path.insert(0, RAIZ)
from hoeren import limpia as _limpia, audios
def limpia(t): return _limpia(t).replace("Gäit", "Gate")  # «Gäit» era un truco para Piper: Azure ya dice bien «Gate»
# Casi todas las voces de Azure leen «durfte» como «dürfte»; con doble f lo dicen bien (medido con Whisper, 25-dic-2026).
def dicho(t): return re.sub(r"\b([Dd])urft(e|en|est|et)\b", r"\1urfft\2", limpia(t))
SALIDA = _args[0]
def opt(n, d=None):
    return _args[_args.index(n) + 1] if n in _args else d
MAXCAR = int(opt("--max-car", "1300000"))
HECHOS = opt("--hechos", os.path.join(RAIZ, ".github", "azure_hechos.txt"))
KEY, REG = os.environ["AZURE_SPEECH_KEY"], os.environ.get("AZURE_SPEECH_REGION", "westeurope")
TTS = "https://%s.tts.speech.microsoft.com/cognitiveservices/v1" % REG

# Voces elegidas por David (24-dic-2026), menos Leni (Suiza), quitada en la regrabación larga porque se equivocaba mucho. ALTA: otra gama (Dragon HD y MAI); solo desde B1, porque ahí no se
# cambia la velocidad. Lista fija: si Azure añade voces, los audios ya grabados no cambian.
F = ["de-AT-IngridNeural"] + ["de-DE-%sNeural" % v for v in "Amala Elke Katja Klarissa Louisa Maja Tanja".split()]
M = ["de-AT-JonasNeural", "de-CH-JanNeural"] + ["de-DE-%sNeural" % v for v in "Bernd Christoph Conrad Kasper Killian Klaus Ralf".split()]
ALTA_F = ["de-DE-Harper:MAI-Voice-2.1-Flash", "de-DE-Mia:MAI-Voice-2.1-Flash", "de-DE-Seraphina:DragonLatestNeural"]
ALTA_M = ["de-DE-Grant:MAI-Voice-2.1-Flash"]
HILOS = 6
# Cambios de voz en audios sueltos donde la primera decía mal alguna palabra: {id: {hablante: voz}} (arregla_azure.py)
_C = os.path.join(RAIZ, ".github", "azure_cambios.json")
CAMBIOS_VOZ = json.load(open(_C, encoding="utf-8")) if os.path.exists(_C) else {}

def ssml(lineas, asig, rate, pausa):
    # líneas seguidas del mismo hablante van en un solo <voice> (Azure admite como mucho 50 por petición)
    grupos = []
    for s, t in lineas:
        if grupos and grupos[-1][0] == s: grupos[-1][1].append(t)
        else: grupos.append((s, [t]))
    partes = []
    for i, (s, ts) in enumerate(grupos):
        cuerpo = '<break time="600ms"/>'.join(escape(dicho(t)) for t in ts)
        if rate != "0%": cuerpo = '<prosody rate="%s">%s</prosody>' % (rate, cuerpo)
        brk = '<break time="%dms"/>' % pausa if i < len(grupos) - 1 else ""
        partes.append('<voice name="%s">%s%s</voice>' % (asig[s], cuerpo, brk))
    assert len(partes) <= 50
    return '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE">%s</speak>' % "".join(partes)

def pide(x, out):
    for intento in range(6):
        r = urllib.request.Request(TTS, data=x.encode("utf-8"), headers={"Ocp-Apim-Subscription-Key": KEY,
            "Content-Type": "application/ssml+xml", "X-Microsoft-OutputFormat": "riff-24khz-16bit-mono-pcm", "User-Agent": "memo-hoeren"})
        try:
            b = urllib.request.urlopen(r, timeout=300).read()
            if len(b) < 10000: raise OSError("audio vacío")
            open(out, "wb").write(b); return True
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, e.read()[:200], flush=True)
            if e.code not in (429, 500, 502, 503, 504): return False
        except (OSError, http.client.HTTPException) as e:
            print("red:", e, flush=True)
        time.sleep(5 * 2 ** intento)
    return False

def a_ogg(wav, ogg):
    # dynaudnorm iguala el volumen entre voces (de una a otra había hasta 8 dB)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", "dynaudnorm=f=300:g=9:m=6:p=0.85,adelay=400,apad=pad_dur=0.6",
                    "-ac", "1", "-ar", "16000", "-c:a", "libopus", "-b:a", "12k", "-application", "voip", ogg], check=True)
    os.remove(wav)

def dialogo(aid):
    """Goethe C1 Teil 3 es una sola conversación partida en cuatro audios: devuelve su nombre común (None en el resto)."""
    m = re.fullmatch(r"(c1h3|gc1m\d+-3|gc1t3p\d+)-\d", aid)
    return m and m[1]

def velocidad(nivel): return {"A1": "-12%", "A2": "-6%"}.get(nivel, "0%")

def reparto(d):
    """[(id, nivel, asignación, ssml)] de todos los audios. Siempre sale igual: no depende de lo ya grabado."""
    usos = {g: collections.Counter() for g in ("A", "B")}  # A1/A2 y B1+ aparte: en cada grupo todas salen lo mismo
    lista = []; dialogos = {}
    for a, nivel in audios(d):
        rnd = random.Random(a["id"]); bajo = nivel in ("A1", "A2"); uso = usos["A" if bajo else "B"]
        # en A1/A2 solo voces de Alemania, que se entienden mejor
        fs = [v for v in F if v.startswith("de-DE")] if bajo else F + ALTA_F
        ms = [v for v in M if v.startswith("de-DE")] if bajo else M + ALTA_M
        rnd.shuffle(fs := fs[:]); rnd.shuffle(ms := ms[:])
        quien = list(dict.fromkeys(s for s, _ in a["lineas"])); asig = {}
        for s in quien:
            pool = fs if s.startswith("F") else ms if s.startswith("M") else [v for v in fs + ms if v.startswith("de-DE") and ":" not in v]
            pool = [v for v in pool if v not in asig.values()]
            asig[s] = min(pool, key=lambda v: uso[v]); uso[asig[s]] += 1
        dia = dialogo(a["id"])
        if dia:  # cada invitado conserva su voz en los cuatro trozos; los cambios van por conversación entera
            fijas = dialogos.setdefault(dia, dict(CAMBIOS_VOZ.get(dia, {})))
            for s in quien:
                if s not in fijas:
                    pool = [v for v in [asig[s]] + (fs if s.startswith("F") else ms) if v not in fijas.values()]
                    fijas[s] = pool[0]
            asig = {s: fijas[s] for s in quien}
        else: asig = {**asig, **CAMBIOS_VOZ.get(a["id"], {})}
        rate = velocidad(nivel)
        lista.append((a["id"], nivel, asig, ssml(a["lineas"], asig, rate, 900 if len(quien) > 1 else 600)))
    return lista

def cobrado(x):
    """Caracteres que puede cobrar Azure: todo menos las etiquetas <speak> y <voice>."""
    return len(re.sub(r"</?(speak|voice)\b[^>]*>", "", x))

huella = lambda x: hashlib.md5(x.encode()).hexdigest()[:12]

def main():
    lista = reparto(json.load(open(os.path.join(RAIZ, "res/raw/examenes.json"), encoding="utf-8")))
    hechos = dict(l.split() for l in open(HECHOS) if l.strip()) if os.path.exists(HECHOS) else {}
    os.makedirs(SALIDA, exist_ok=True)
    faltan = [t for t in lista if hechos.get(t[0]) != huella(t[3])]
    if "--piloto" in _args:  # unos pocos de cada nivel, con todas las voces de gama alta
        elegidos = []; cuenta = collections.Counter()
        for t in faltan:
            altas = [v for v in t[2].values() if ":" in v and cuenta[v] < 3]
            if cuenta[t[1]] < 4 or altas:
                elegidos.append(t); cuenta[t[1]] += 1; cuenta.update(altas)
        faltan = elegidos
    tarea = []; gastado = 0
    for t in faltan:
        if gastado + cobrado(t[3]) > MAXCAR: print("tope de caracteres:", MAXCAR, flush=True); break
        gastado += cobrado(t[3]); tarea.append(t)
    print("faltan", len(faltan), "se graban", len(tarea), "caracteres", gastado, flush=True)
    candado = threading.Lock(); fallos = []

    def graba(t):
        aid, nivel, asig, x = t
        nombre = os.path.join(SALIDA, "hoeren_" + aid.replace("-", "_")); wav = nombre + ".wav"
        if not pide(x, wav):
            fallos.append(aid); print("FALLO", aid, flush=True); return
        a_ogg(wav, nombre + ".ogg")
        with candado:
            hechos[aid] = huella(x)
            with open(HECHOS, "w") as f:
                for k in sorted(hechos): f.write("%s %s\n" % (k, hechos[k]))
            print(os.path.basename(nombre), nivel, json.dumps(asig), cobrado(x), flush=True)

    with concurrent.futures.ThreadPoolExecutor(HILOS) as ex:
        list(ex.map(graba, tarea))
    print("grabados", len(tarea) - len(fallos), "fallos", len(fallos), fallos, flush=True)

if __name__ == "__main__":
    main()
