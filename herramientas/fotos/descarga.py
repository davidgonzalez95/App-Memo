"""Baja las fotos elegidas a mano (elegidas.tsv: nid, índice de la candidata) y las deja listas para el mazo.
Uso: python3 descarga.py salida/candidatas.json elegidas.tsv fotos/
Sale fotos/<nid>.jpg (máx. 480 px, JPEG 82) y fotos/licencias.tsv (nid, licencia, autor, página, fuente).
Antes de guardar vuelve a comprobar que la licencia sea dominio público o CC0."""
import io, json, os, sys, time
import requests
from PIL import Image
CANDS, ELEG, SAL = sys.argv[1:4]
os.makedirs(SAL, exist_ok=True)
S = requests.Session(); S.headers["User-Agent"] = "MemoFlashcards/2.0 (private vocabulary app; image licence review)"
cands = json.load(open(CANDS))
lic = open(os.path.join(SAL, "licencias.tsv"), "w", encoding="utf-8")
lic.write("nid\tlicencia\tautor\tpagina\tfuente\ttitulo\n")
mal = 0
for l in open(ELEG, encoding="utf-8"):
    if not l.strip() or l.startswith("#"): continue
    nid, k = l.split("\t")[:2]
    c = cands[nid][int(k)]
    assert c["licencia"] in ("CC0", "Dominio público"), (nid, c)
    ok = False
    for intento in range(8):
        try:
            url = c["url"].replace("/330px-", "/500px-") if "upload.wikimedia.org" in c["url"] else c["url"]
            r = S.get(url, timeout=40)
            if r.status_code in (429, 503, 502): time.sleep(10 * (intento + 1)); continue
            im = Image.open(io.BytesIO(r.content)).convert("RGB"); ok = True; break
        except Exception:
            time.sleep(5)
    if not ok: print("FALLA", nid, c["url"], flush=True); mal += 1; continue
    im.thumbnail((480, 480), Image.LANCZOS)
    im.save(os.path.join(SAL, nid + ".jpg"), quality=82)
    lic.write("\t".join([nid, c["licencia"], c.get("autor", "").replace("\t", " "), c.get("pagina") or "", c["fuente"], c.get("titulo", "").replace("\t", " ")]) + "\n")
    time.sleep(0.6)
lic.close()
print("fin, fallos:", mal)
