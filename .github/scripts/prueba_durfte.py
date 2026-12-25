"""¿«durfte» suena a «dürfte» en Azure o se equivoca Whisper? Unas frases con varias voces y formas de escribirlo."""
import json, os, re, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.getcwd()]
sys.argv = ["prueba_azure.py", "0", "1", "x"]
import prueba_azure as p
from faster_whisper import WhisperModel
h = p.h; F = "Als Kind %s ich nie allein ins Kino gehen. Im Museum %s man früher nicht fotografieren."
VAR = {"durfte": "durfte", "durffte": "durffte", "durf-te": "durf-te", "fonema": '<phoneme alphabet="ipa" ph="ˈdʊʁf.tə">durfte</phoneme>', "control_ü": "dürfte", "control_konnte": "konnte", "control_wurde": "wurde"}
VOCES = ["de-DE-KatjaNeural", "de-DE-ConradNeural", "de-DE-MajaNeural", "de-DE-KlausNeural", "de-AT-JonasNeural", "de-DE-Mia:MAI-Voice-2.1-Flash", "de-DE-Seraphina:DragonLatestNeural"]
ms = [WhisperModel(m, device="cpu", compute_type="int8", cpu_threads=4) for m in ("large-v3", "large-v3-turbo", "medium")]
g = open(".github/logs/durfte.txt", "w", encoding="utf-8"); os.makedirs("/tmp/d", exist_ok=True)
for v in VOCES:
    for k, w in VAR.items():
        y = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE"><voice name="%s">%s</voice></speak>' % (v, F % (w, w))
        if not h.pide(y, "/tmp/d/a.wav"): g.write("%s %s FALLO\n" % (v, k)); continue
        h.a_ogg("/tmp/d/a.wav", "/tmp/d/a.ogg")
        for i, m in enumerate(ms):
            t = " ".join(s.text for s in m.transcribe(p.pcm("/tmp/d/a.ogg"), language="de", beam_size=5)[0])
            g.write("%s\t%s\t%d\t%s\n" % (v, k, i, t))
