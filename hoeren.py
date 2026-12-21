"""Graba los Hören de res/raw/examenes.json con voces alemanas de Piper (neuronales, sin la voz del móvil).

Uso: python3 hoeren.py <carpeta_voces> <carpeta_salida> [--nuevos]
Voces Piper (huggingface rhasspy/piper-voices, de_DE), todas libres para uso comercial: thorsten-high
(y una variante más grave), kerstin-medium, ramona-low, eva_k-x-low y karlsson-low (desde B1). Todas comprobadas con Whisper.
Sale un hoeren/hoeren_<id>.ogg (fuera del APK desde la 4.16: van en out/Memo-Hoeren.zip) por audio (ids con '-' -> '_'), mono, Vorbis.
Cada hablante de un audio tiene su propia voz, elegida al azar con semilla = id del audio.
"""
import json, os, re, subprocess, sys, unicodedata, wave, hashlib
import numpy as np
# Ojo: NO tocar la normalización NFD de piper. Hasta la 2.1 se forzaba NFC para "ç" (ich-Laut) y era justo
# lo que estropeaba "ich", "möchte", "nicht"…: medido con Whisper, con NFD todas las voces lo dicen bien.
from piper import PiperVoice
from piper.config import SynthesisConfig

VOCES, SALIDA = sys.argv[1], sys.argv[2]
# --nuevos: solo los audios que aún no están en hoeren/, y en Opus (más pequeño; Android 10+ lo reproduce en .ogg).
SOLO_NUEVOS = "--nuevos" in sys.argv
RAIZ = os.path.dirname(os.path.abspath(__file__))
# Voz = (modelo, hablante, noise_scale[, tono]). Solo voces libres para uso comercial (comprobado en la 2.6):
#  thorsten y kerstin: CC0; eva_k, karlsson y ramona: M-AILABS (audio de dominio público, licencia que permite uso comercial).
# pavoque se quitó en la 2.6: su licencia es CC BY-NC-SA (no comercial). mls-medium (CC BY) balbucea con piper 1.8.
# tono < 1: la misma voz más grave (se sintetiza más rápido y se estira; dura lo mismo). Sirve de segundo hombre.
ESTUDIO_H, ESTUDIO_M = ("de_DE-thorsten-high", None, 0.667), ("de_DE-kerstin-medium", None, 0.5)
THORSTEN_GRAVE = ("de_DE-thorsten-high", None, 0.667, 0.91)
KARLSSON = ("voice-de-karlsson-low/de-karlsson-low", None, 0.4)
RAMONA = ("de_DE-ramona-low", None, 0.5)
# eva_k (x-low) suena apagada: solo si en el audio hablan tres mujeres, y algo más despacio.
EVA = ("voice-de-eva_k-x-low/de-eva_k-x-low", None, 0.4)
HOMBRES = [ESTUDIO_H, THORSTEN_GRAVE]
MUJERES = [ESTUDIO_M, RAMONA]
# karlsson se entiende algo peor: solo desde B1.
HOMBRES_B1 = HOMBRES + [KARLSSON]
def clave(v): return v[0] + ("@%g" % v[3] if len(v) > 3 else "")
# Voces que no pasan la prueba de Whisper (.github/scripts/prueba_voces.py -> voces_mal.txt) no se usan.
_MAL = os.path.join(VOCES, "voces_mal.txt")
if os.path.exists(_MAL):
    _m = set(open(_MAL).read().split())
    HOMBRES = [v for v in HOMBRES if clave(v) not in _m] or [ESTUDIO_H]
    HOMBRES_B1 = [v for v in HOMBRES_B1 if clave(v) not in _m] or [ESTUDIO_H]
    MUJERES = [v for v in MUJERES if clave(v) not in _m] or [ESTUDIO_M]
SR = 22050
# Pausas (s). En la 2.5 se alargaron: con 0,28/0,6 las frases parecían pisarse y cortarse.
PAUSA_FRASE, PAUSA_TURNO, PAUSA_MONOLOGO = 0.5, 1.0, 0.7

# Lo que la voz leería mal tal cual.
CAMBIOS = [
    (r"\bam 7\., sondern erst am 14\.", "am siebten, sondern erst am vierzehnten"),
    (r"\bRaum 2\.14\b", "Raum zwei vierzehn"),
    (r"\bB12\b", "B zwölf"), (r"\bB3\b", "B drei"), (r"\bA5\b", "A fünf"),
    (r"\bLH (\d+)", r"L H \1"), (r"\bICE\b", "I C E"), (r"\bEU\b", "E U"),
    (r"\bWG-", "W G "), (r"\bREM-", "REM "), (r"\bDr\. ", "Doktor "),
    (r"12,50", "zwölf Euro fünfzig"), (r"\bGate\b", "Gäit"),
    (r"„|“|”|‚|‘", ""),
]

def limpia(t):
    for a, b in CAMBIOS:
        t = re.sub(a, b, t)
    return t

cache = {}
def modelo(n):
    if n not in cache:
        cache[n] = PiperVoice.load(os.path.join(VOCES, n + ".onnx"))
    return cache[n]

def habla(voz, texto, lento):
    n, hab, ns = voz[:3]
    tono = voz[3] if len(voz) > 3 else 1.0
    v = modelo(n)
    sid = None if hab is None else (v.config.speaker_id_map[hab] if isinstance(hab, str) else hab)
    cfg = SynthesisConfig(speaker_id=sid, length_scale=lento * tono * (1.08 if voz == EVA else 1.0), noise_scale=ns, noise_w_scale=0.6)
    trozos = []
    for ch in v.synthesize(limpia(texto), syn_config=cfg):
        a = ch.audio_float_array
        if ch.sample_rate != SR:
            x = np.linspace(0, len(a) - 1, int(len(a) * SR / ch.sample_rate))
            a = np.interp(x, np.arange(len(a)), a)
        if tono != 1.0:  # estirar: baja el tono y recupera la duración
            x = np.linspace(0, len(a) - 1, int(len(a) / tono))
            a = np.interp(x, np.arange(len(a)), a)
        f = min(len(a), int(SR * 0.015))  # 15 ms de fundido: ninguna frase acaba en seco
        if f: a = a.copy(); a[-f:] *= np.linspace(1, 0, f)
        trozos.append(a)
        trozos.append(np.zeros(int(SR * PAUSA_FRASE)))
    a = np.concatenate(trozos)[: -int(SR * PAUSA_FRASE)]
    pico = np.max(np.abs(a)) or 1
    return a / pico * 0.85

def audios(d):
    out = []
    def walk(o, nivel):
        if isinstance(o, dict):
            nivel = o.get("nivel", nivel)
            if isinstance(o.get("audio"), dict): out.append((o["audio"], nivel))
            for v in o.values(): walk(v, nivel)
        elif isinstance(o, list):
            for v in o: walk(v, nivel)
    walk(d, None)
    return out

def main():
    d = json.load(open(os.path.join(RAIZ, "res/raw/examenes.json"), encoding="utf-8"))
    lista = audios(d)
    os.makedirs(SALIDA, exist_ok=True)
    for k, (a, nivel) in enumerate(lista):
        aid = a["id"]
        if SOLO_NUEVOS and os.path.exists(os.path.join(RAIZ, "hoeren", "hoeren_" + aid.replace("-", "_") + ".ogg")):
            continue
        lento = 1.12 if nivel == "A1" else 1.07 if nivel == "A2" else 1.0
        # voces de este audio: cada hablante distinto, rotando entre audios
        quien = []
        for s, _ in a["lineas"]:
            if s not in quien: quien.append(s)
        # cada hablante con una voz distinta, elegida al azar (fijo por id)
        import random
        rnd = random.Random(aid)
        hs, ms = (HOMBRES[:] if nivel in ("A1", "A2") else HOMBRES_B1[:]), MUJERES[:]
        rnd.shuffle(hs); rnd.shuffle(ms); ms.append(EVA)  # eva solo si hacen falta tres mujeres
        asig = {}
        for s in quien:
            if s.startswith("N"):
                # el locutor no le quita la voz buena a una mujer del audio
                hayF = any(q.startswith("F") for q in quien)
                asig[s] = ESTUDIO_H if hayF or rnd.random() < 0.5 else ESTUDIO_M
        usadas = set(asig.values())
        for s in quien:
            if s in asig: continue
            pool = ms if s.startswith("F") else hs
            asig[s] = next((v for v in pool if v not in usadas), pool[0]); usadas.add(asig[s])
        nombre = "hoeren_" + aid.replace("-", "_")
        huella = hashlib.md5(json.dumps([a["lineas"], sorted((k2, list(v2)) for k2, v2 in asig.items()), lento]).encode()).hexdigest()
        ogg = os.path.join(SALIDA, nombre + ".ogg")
        if os.path.exists(ogg + ".md5") and open(ogg + ".md5").read() == huella and os.path.exists(ogg):
            continue
        partes = [np.zeros(int(SR * 0.4))]
        for i, (s, t) in enumerate(a["lineas"]):
            partes.append(habla(asig[s], t, lento))
            partes.append(np.zeros(int(SR * (PAUSA_TURNO if len(quien) > 1 else PAUSA_MONOLOGO))))
        x = np.concatenate(partes)
        wav = ogg[:-4] + ".wav"
        with wave.open(wav, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-ac", "1", *(["-c:a", "libopus", "-b:a", "16k", "-application", "voip"] if SOLO_NUEVOS else ["-c:a", "libvorbis", "-q:a", "3"]), ogg], check=True)
        os.remove(wav)
        open(ogg + ".md5", "w").write(huella)
        print(nombre, asig, "%.0fs" % (len(x) / SR), flush=True)

if __name__ == "__main__":
    main()
