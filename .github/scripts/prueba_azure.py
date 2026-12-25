"""Comprueba con Whisper que los audios de Azure dicen su texto (los que casan con la expresión de .github/azure_comprueba.txt).
Uso: python3 prueba_azure.py <parte> <partes> <salida.jsonl>
1) Whisper small; las cifras se pasan a palabras y se quitan espacios y guiones, para que «20 %» = «zwanzig Prozent».
2) Lo que no coincide se repite con large-v3-turbo. Una palabra solo es dudosa si no coincide en ninguna de las dos.
Sale una línea por audio dudoso: id, nivel, voces, diferencias [esperado, oído]; y al final un resumen."""
import collections, concurrent.futures, difflib, json, os, re, subprocess, sys
sys.path.insert(0, os.getcwd()); os.environ.setdefault("AZURE_SPEECH_KEY", "x")
PARTE, PARTES, SAL = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
sys.argv = ["hoeren_azure.py", "/tmp/x"]
import numpy as np
import hoeren_azure as h
from num2words import num2words
n2 = lambda n, **k: num2words(int(n), lang="de", **k)
ORD = {n2(i, to="ordinal").replace("ß", "ss") for i in range(1, 100)}
def norm(t):
    t = t.lower().replace("é", "e").replace("ı", "i").replace("ß", "ss").replace("€", " euro ").replace("%", " prozent ").replace("°c", " grad ").replace("°", " grad ").replace("&", " und ")
    t = re.sub(r"(\d)\.(\d{3})\b", r"\1\2", t)
    t = re.sub(r"\b(\d{1,2})[:.](\d\d) uhr", lambda m: n2(m[1]) + " uhr " + (n2(m[2]) if int(m[2]) else ""), t)
    t = re.sub(r"\b(\d{1,2}) uhr (\d\d)\b", lambda m: n2(m[1]) + " uhr " + n2(m[2]), t)
    t = re.sub(r"(\d+),(\d\d) euro", lambda m: n2(m[1]) + " euro " + (n2(m[2]) if int(m[2]) else ""), t)
    t = re.sub(r"(\d+),(\d+)", lambda m: n2(m[1]) + " komma " + " ".join(n2(c) for c in m[2]), t)
    t = re.sub(r"\b(1[1-9])(\d\d)\b", lambda m: n2(m[1]) + "hundert" + (n2(m[2]) if int(m[2]) else ""), t)
    t = re.sub(r"\b(\d{1,2})\.(?= ?[a-zäöü])", lambda m: n2(m[1], to="ordinal") + " ", t)
    t = re.sub(r"\b0\d+\b|\b\d{5,}\b", lambda m: " ".join(n2(c) for c in m[0]), t)
    t = re.sub(r"\d+", lambda m: " " + n2(m[0]) + " ", t)
    # «am 7. Mai» no dice la terminación: siebte, siebten, siebter… valen lo mismo
    return [re.sub(r"[nrsm]$", "", x) if x[:-1] in ORD else x for x in re.findall(r"[a-zäöü]+", t.replace("ß", "ss"))]
def difs(a, b):
    """Diferencias entre palabras; si juntas suenan igual (Haus Tür / Haustür) no cuentan."""
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal" and "".join(a[i:j]) != "".join(b[k:l]): out.append((i, j, " ".join(a[i:j]), " ".join(b[k:l])))
    return out
def pcm(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"]), "<i2").astype("float32") / 32768
def main():
    from faster_whisper import WhisperModel
    datos = json.load(open("res/raw/examenes.json", encoding="utf-8"))
    texto = {a["id"]: norm(" ".join(h.limpia(t) for _, t in a["lineas"])) for a, _ in h.audios(datos)}
    fich = lambda i: os.path.join("hoeren", "hoeren_" + i.replace("-", "_") + ".ogg")
    hechos = {l.split()[0] for l in open(h.HECHOS)}
    solo = re.compile(open(".github/azure_comprueba.txt").read().split()[0])
    todos = [t for t in h.reparto(datos) if solo.match(t[0])][PARTE::PARTES]; hay = [t for t in todos if t[0] in hechos]
    def pasa(modelo, lista, beam):
        m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=1, num_workers=4)
        oye = lambda t: difs(texto[t[0]], norm(" ".join(x.text for x in m.transcribe(pcm(fich(t[0])), language="de", beam_size=beam)[0])))
        with concurrent.futures.ThreadPoolExecutor(4) as ex: return dict(zip([t[0] for t in lista], ex.map(oye, lista)))
    r1 = pasa("small", hay, 1); mal = [t for t in hay if r1[t[0]]]
    print("small:", len(hay), "audios,", len(mal), "con diferencias", flush=True)
    r2 = pasa("large-v3-turbo", mal, 5) if mal else {}
    n = 0
    with open(SAL, "w", encoding="utf-8") as f:
        for t in mal:
            toca = lambda x, y: x[0] <= y[1] and y[0] <= x[1]
            q = [x for x in r2[t[0]] if any(toca(x, y) for y in r1[t[0]])]
            if q: n += 1; f.write(json.dumps({"id": t[0], "nivel": t[1], "voces": t[2], "difs": [x[2:] for x in q], "small": [x[2:] for x in r1[t[0]]]}, ensure_ascii=False) + "\n")
        f.write(json.dumps({"resumen": 1, "parte": PARTE, "revisados": len(hay), "sin_grabar": len(todos) - len(hay), "dudosos": n}) + "\n")
if __name__ == "__main__": main()
