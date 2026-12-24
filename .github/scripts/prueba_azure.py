"""Comprueba con Whisper que los audios grabados dicen su texto. Uso: python3 prueba_azure.py <carpeta con los .ogg> [máximo]
Apunta en .github/logs/azure-prueba.tsv: id, nivel, voces, segundos, letras por segundo, error de palabras (WER)."""
import concurrent.futures, json, os, random, re, subprocess, sys
sys.path.insert(0, os.getcwd()); os.environ.setdefault("AZURE_SPEECH_KEY", "x")
D, MAX = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 6
sys.argv = ["hoeren_azure.py", "/tmp/x"]
import hoeren_azure as h
import numpy as np
from faster_whisper import WhisperModel
def norm(t): return re.sub(r"[^a-zäöüß ]", " ", t.lower()).split()
def wer(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)] / max(1, len(a))
datos = json.load(open("res/raw/examenes.json", encoding="utf-8"))
texto = {a["id"]: " ".join(h.limpia(t) for _, t in a["lineas"]) for a, _ in h.audios(datos)}
fich = lambda i: os.path.join(D, "hoeren_" + i.replace("-", "_") + ".ogg")
hechos = {l.split()[0] for l in open(h.HECHOS)}
hay = [t for t in h.reparto(datos) if t[0] in hechos and os.path.exists(fich(t[0]))]
# primero los de gama alta (son las voces que pueden inventar), luego el resto al azar
random.Random(1).shuffle(hay); hay.sort(key=lambda t: not any(":" in v for v in t[2].values()))
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=1, num_workers=4)
def una(t):
    # A 16 kHz en memoria: así faster-whisper no usa av para leer el archivo (fallaba).
    a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", fich(t[0]), "-ar", "16000", "-ac", "1", "-f", "s16le", "-"]), "<i2").astype("float32") / 32768
    s = len(a) / 16000
    oido = " ".join(x.text for x in m.transcribe(a, language="de", beam_size=1)[0])
    return "%.3f\t%s\t%s\t%.0f\t%.1f\t%s\t%s" % (wer(norm(texto[t[0]]), norm(oido)), t[0], t[1], s, len(texto[t[0]]) / s, ",".join(t[2].values()), oido if wer(norm(texto[t[0]]), norm(oido)) > .25 else "")
os.makedirs(".github/logs", exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(4) as ex: r = sorted(ex.map(una, hay[:MAX]), reverse=True)
open(".github/logs/azure-prueba.tsv", "w").write("\n".join(r) + "\n"); print("\n".join(r[:40]))
