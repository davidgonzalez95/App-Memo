"""Repasa los audios dudosos y regraba con otra voz los que dicen mal alguna palabra.
Uso: python3 arregla_azure.py <parte> <partes> <dudosos.jsonl> <salida>
1) Tercera escucha, con Whisper large-v3. Si ahí se entiende bien, el audio vale: se equivocaba el reconocedor.
2) Si no, se regraba con otras voces (2 intentos; 4 en las rondas siguientes) y se queda la mejor versión.
Deja en <salida> los .ogg nuevos y parte-N.jsonl con lo que ha pasado en cada audio."""
import json, os, random, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.getcwd()]
PARTE, PARTES, DUD, SAL = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
sys.argv = ["prueba_azure.py", "0", "1", "x"]
import prueba_azure as p
from filtra import trivial
h = p.h
def main():
    from faster_whisper import WhisperModel
    datos = json.load(open("res/raw/examenes.json", encoding="utf-8"))
    lineas = {a["id"]: a["lineas"] for a, _ in h.audios(datos)}
    dud = {}
    for l in open(DUD, encoding="utf-8"):
        x = json.loads(l)
        d = [e for e in x.get("difs", []) if not trivial(*e)]
        if d: dud[x["id"]] = d
    # «Gate» se grabó como «Gäit»: hay que repetirlos en todo caso
    forzar = set() if "parcial" not in DUD else {i for i, ls in lineas.items() if any("Gate" in h.limpia(t) for _, t in ls)}
    todos = [t for t in h.reparto(datos) if t[0] in dud or t[0] in forzar][PARTE::PARTES]
    os.makedirs(SAL, exist_ok=True)
    v3 = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
    turbo = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
    def oye(m, f, bueno):
        r = m.transcribe(p.pcm(f), language="de", beam_size=5, condition_on_previous_text=False)[0]
        return [e for e in p.difs(bueno, p.norm(" ".join(s.text for s in r))) if not trivial(*e[2:])]
    def ambos(f, bueno):
        """Solo cuenta lo que ninguno de los dos reconocedores entiende."""
        r = oye(v3, f, bueno)
        if not r: return []
        o = oye(turbo, f, bueno)
        return [e[2:] for e in r if any(e[0] <= y[1] and y[0] <= e[1] for y in o)]
    peso = lambda d: sum(max(len(a.split()), len(b.split())) for a, b in d)
    gasto = 0; f_sal = open(os.path.join(SAL, "parte-%d.jsonl" % PARTE), "w", encoding="utf-8")
    for aid, nivel, asig, x in todos:
        ogg = "hoeren_" + aid.replace("-", "_") + ".ogg"
        bueno = p.norm(" ".join(h.limpia(t) for _, t in lineas[aid]))
        r = {"id": aid, "nivel": nivel, "voces": asig, "antes": None, "cambio": None}
        mejor = None
        if aid not in forzar:
            mejor = ambos(os.path.join("hoeren", ogg), bueno); r["antes"] = mejor
        intentos = []
        rnd = random.Random(aid + DUD)
        for n in range(4 if "ronda" in DUD else 3 if aid in forzar else 2):
            if mejor is not None and not mejor: break
            if gasto > 40000 or (n and peso(mejor or []) == 1 and "ronda" not in DUD): break  # tope de gasto por parte; por una sola palabra, un intento
            if h.dialogo(aid): break  # la voz se cambia a mano para la conversación entera (azure_cambios.json)
            nueva = dict(asig)
            if not (aid in forzar and n == 0):
                for s, v in asig.items():
                    muj = v in h.F + h.ALTA_F
                    pool = [w for w in (h.F if muj else h.M) if w.startswith("de-DE") and w not in nueva.values() and w not in [i.get(s) for i in intentos]]
                    nueva[s] = rnd.choice(pool)
            intentos.append(nueva)
            y = h.ssml(lineas[aid], nueva, h.velocidad(nivel), 900 if len(asig) > 1 else 600)
            tmp = os.path.join(SAL, "tmp.wav"); prueba = os.path.join(SAL, "tmp.ogg")
            if not h.pide(y, tmp): print("FALLO", aid, flush=True); continue
            gasto += h.cobrado(y); h.a_ogg(tmp, prueba)
            d = ambos(prueba, bueno)
            if mejor is None or peso(d) < peso(mejor):
                mejor = d; r["cambio"] = nueva; os.replace(prueba, os.path.join(SAL, ogg))
            else: os.remove(prueba)
        r["quedan"] = mejor; r["intentos"] = len(intentos)
        f_sal.write(json.dumps(r, ensure_ascii=False) + "\n"); f_sal.flush(); print(json.dumps(r, ensure_ascii=False), flush=True)
    f_sal.write(json.dumps({"gasto": gasto}) + "\n")
if __name__ == "__main__": main()
