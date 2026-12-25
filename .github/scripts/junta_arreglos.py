"""Junta lo de arregla_azure.py: copia los .ogg, apunta los cambios de voz y actualiza azure_hechos.txt. Uso: junta_arreglos.py <carpeta>"""
import glob, json, os, shutil, sys
D = sys.argv[1]; C = ".github/azure_cambios.json"
cambios = json.load(open(C)) if os.path.exists(C) else {}
r = [json.loads(l) for f in sorted(glob.glob(D + "/**/parte-*.jsonl", recursive=True)) for l in open(f, encoding="utf-8")]
con = [x for x in r if x.get("cambio")]
for x in con: cambios[x["id"]] = x["cambio"]
json.dump(cambios, open(C, "w", encoding="utf-8"), indent=0, sort_keys=True)
for f in glob.glob(D + "/**/hoeren_*.ogg", recursive=True): shutil.copy(f, "hoeren/")
os.environ.setdefault("AZURE_SPEECH_KEY", "x"); sys.path.insert(0, os.getcwd()); sys.argv = ["x", "/tmp/x"]
import hoeren_azure as h
hechos = dict(l.split() for l in open(h.HECHOS)); ids = {x["id"] for x in con}
for t in h.reparto(json.load(open("res/raw/examenes.json", encoding="utf-8"))):
    if t[0] in ids: hechos[t[0]] = h.huella(t[3])
    elif hechos[t[0]] != h.huella(t[3]): print("OJO, sin regrabar:", t[0])
open(h.HECHOS, "w").writelines("%s %s\n" % k for k in sorted(hechos.items()))
open(".github/logs/arreglos.jsonl", "a", encoding="utf-8").writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in r)
