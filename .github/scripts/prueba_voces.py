"""Prueba cada voz de hoeren.py con Whisper: si no se entiende bien (WER > 15 %), la apunta en voces_mal.txt
y hoeren.py no la usa. Uso: python3 prueba_voces.py <carpeta_voces>"""
import os, re, sys
import numpy as np
VOCES = sys.argv[1]
sys.argv = ["hoeren.py", VOCES, "/tmp/x"]
sys.path.insert(0, os.getcwd())
import hoeren as h
from faster_whisper import WhisperModel
FRASES = ["Ich möchte bitte ein Brot und zwei Brötchen.", "Der Zug nach München hat heute zwanzig Minuten Verspätung.",
          "Am Wochenende fahren wir mit dem Fahrrad an den See.", "Können Sie mich bitte morgen um neun Uhr zurückrufen?",
          "Meine Schwester wohnt seit drei Jahren in Hamburg.", "Nicht vergessen: Die Praxis ist am Mittwoch geschlossen.",
          "Ich habe leider keine Zeit, weil ich arbeiten muss.", "Die Wohnung hat drei Zimmer, eine Küche und einen Balkon."]
def norm(t): return re.sub(r"[^a-zäöüß ]", "", t.lower().replace("-", " ")).split()
def wer(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)] / max(1, len(a))
m = WhisperModel("small", device="cpu", compute_type="int8")
voces = {h.clave(v): v for v in [h.ESTUDIO_H, h.ESTUDIO_M, h.THORSTEN_GRAVE, h.KARLSSON, h.RAMONA, h.EVA]}
mal = []
for k, v in voces.items():
    errs = 0; pal = 0
    for i, f in enumerate(FRASES):
        a = h.habla(v, f, 1.0)
        # A 16 kHz en memoria: así faster-whisper no usa av para leer el archivo.
        a = np.asarray(a, dtype=np.float32)
        x = np.interp(np.arange(0, len(a), h.SR / 16000.0), np.arange(len(a)), a).astype(np.float32)
        seg, _ = m.transcribe(x, language="de")
        oido = " ".join(s.text for s in seg)
        e = wer(norm(f), norm(oido)); errs += e * len(norm(f)); pal += len(norm(f))
        if e > 0: print("  ", k, "|", f, "->", oido.strip(), flush=True)
    r = errs / pal
    print("%-45s WER %.1f %%" % (k, 100 * r), flush=True)
    if r > 0.15: mal.append(k)
open(os.path.join(VOCES, "voces_mal.txt"), "w").write("\n".join(mal))
print("descartadas:", mal)
