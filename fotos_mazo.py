"""Baja de una vez las fotos elegidas en res/raw/imagenes.txt (nid -> "Artículo|Otro|c:búsqueda Commons").
Uso: python3 fotos_mazo.py <carpeta_salida>
Sale memo_<nid>.jpg (máx. 480 px, JPEG 82) y fotos.tsv con nid, archivo, fuente.
Igual que la app: artículos de la Wikipedia inglesa (sin desambiguación, sin svg) y búsquedas en Commons (jpg/png).
"""
import io, json, os, sys, time, urllib.parse
import requests
from PIL import Image
from concurrent.futures import ThreadPoolExecutor

SAL = sys.argv[1]
RAIZ = os.path.dirname(os.path.abspath(__file__))
S = requests.Session()
S.headers["User-Agent"] = "MemoFlashcards/1.96 (offline deck builder; low volume)"

import threading
_cerrojo, _ultimo = threading.Lock(), [0.0]
RITMO = 1.5  # segundos entre peticiones (Wikimedia limita a los clientes que van rápido)

def get(url, **kw):
    espera = 10
    for i in range(60):
        with _cerrojo:
            t = _ultimo[0] + RITMO - time.time()
            if t > 0: time.sleep(t)
            _ultimo[0] = time.time()
        try:
            r = S.get(url, timeout=30, **kw)
            if r.status_code in (429, 503, 502):
                ra = r.headers.get("Retry-After")
                time.sleep((int(ra) + 1) if ra and ra.isdigit() else espera); espera = min(espera * 2, 120); continue
            if r.status_code == 404: return None
            r.raise_for_status(); return r
        except requests.RequestException:
            time.sleep(5)
    print("sin respuesta:", url[:120], flush=True)
    return None

# Solo fotos sin derechos de autor (dominio público o CC0): se pueden usar con fines comerciales sin permiso ni atribución.
# Las de /wikipedia/en/ (locales, casi siempre "no libres") y CC BY, BY-SA, NC, ND se descartan.
_LIC = {}
def sin_derechos_meta(em):
    if not em: return False
    if str(em.get("NonFree", {}).get("value", "")).lower() == "true": return False
    lic = em.get("License", {}).get("value", "").lower().strip()
    corto = em.get("LicenseShortName", {}).get("value", "").lower().strip()
    return lic.startswith("cc0") or lic == "pd" or lic.startswith("pd-") or lic == "public domain" or corto.startswith("cc0") or corto == "public domain"
def fichero_de_url(url):
    from urllib.parse import unquote
    i = url.find("/wikipedia/commons/")
    if i < 0: return None
    t = url[i + len("/wikipedia/commons/"):].split("/")
    k = 3 if t and t[0] == "thumb" else 2
    return unquote(t[k]) if len(t) > k else None
def url_sin_derechos(url):
    f = fichero_de_url(url or "")
    if not f: return False
    if f not in _LIC:
        r = get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "format": "json", "prop": "imageinfo",
                "iiprop": "extmetadata", "iiextmetadatafilter": "License|LicenseShortName|NonFree", "titles": "File:" + f})
        if r is None: return False
        ok = False
        for p in r.json().get("query", {}).get("pages", {}).values():
            ii = p.get("imageinfo")
            if "missing" not in p and ii and sin_derechos_meta(ii[0].get("extmetadata")): ok = True
        _LIC[f] = ok
    return _LIC[f]

def wiki_lote(titulos):
    """Miniatura de 500 px de cada artículo (hasta 50 por consulta)."""
    out = {}
    for k in range(0, len(titulos), 50):
        lote = titulos[k:k + 50]
        r = get("https://en.wikipedia.org/w/api.php", params={"action": "query", "format": "json", "redirects": 1,
                "prop": "pageimages|pageprops", "piprop": "thumbnail", "pithumbsize": 500, "ppprop": "disambiguation",
                "titles": "|".join(lote)})
        if r is None: continue
        q = r.json().get("query", {})
        mapa = {t: t for t in lote}
        for n in q.get("normalized", []): mapa = {k2: (n["to"] if v == n["from"] else v) for k2, v in mapa.items()}
        for n in q.get("redirects", []): mapa = {k2: (n["to"] if v == n["from"] else v) for k2, v in mapa.items()}
        por = {}
        for p in q.get("pages", {}).values():
            if "missing" in p or "disambiguation" in p.get("pageprops", {}): continue
            th = p.get("thumbnail", {}).get("source")
            if th and ".svg" not in th.lower() and url_sin_derechos(th): por[p["title"]] = th
        for t in lote:
            if mapa.get(t) in por: out[t] = por[mapa[t]]
        time.sleep(0.5)
    return out

def commons(q):
    r = get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "format": "json", "generator": "search",
            "gsrnamespace": 6, "gsrlimit": 20, "prop": "imageinfo", "iiprop": "url|mime|extmetadata", "iiurlwidth": 500,
            "iiextmetadatafilter": "License|LicenseShortName|NonFree",
            "gsrsearch": q + " filetype:bitmap"})
    if r is None: return None
    mejor, idx = None, 999
    for p in r.json().get("query", {}).get("pages", {}).values():
        ii = p.get("imageinfo")
        if not ii or ii[0].get("mime") not in ("image/jpeg", "image/png"): continue
        if not sin_derechos_meta(ii[0].get("extmetadata")): continue
        if p.get("index", 99) < idx: idx, mejor = p.get("index", 99), ii[0].get("thumburl")
    return mejor

def guarda(nid, url):
    r = get(url)
    if r is None: return False
    try:
        im = Image.open(io.BytesIO(r.content))
        im = im.convert("RGB") if im.mode != "RGB" else im
        im.thumbnail((480, 480))
        im.save(os.path.join(SAL, "memo_%d.jpg" % nid), "JPEG", quality=82, optimize=True)
        return True
    except Exception:
        return False

def main():
    os.makedirs(SAL, exist_ok=True)
    tsv = os.path.join(SAL, "fotos.tsv")
    hecho = {}
    if os.path.exists(tsv):
        for l in open(tsv, encoding="utf-8"):
            p = l.rstrip("\n").split("\t"); hecho[int(p[0])] = p
    lista = []
    for l in open(os.path.join(RAIZ, "res/raw/imagenes.txt"), encoding="utf-8"):
        if "\t" not in l: continue
        a, b = l.rstrip("\n").split("\t", 1)
        if b.strip() != "-" and int(a) not in hecho: lista.append((int(a), [o.strip() for o in b.split("|") if o.strip()]))
    arts = sorted({o for _, ops in lista for o in ops if not o.startswith("c:")})
    print("artículos", len(arts), "notas", len(lista), flush=True)
    cw = os.path.join(SAL, "articulos.json")
    W = json.load(open(cw)) if os.path.exists(cw) else {}
    W.update(wiki_lote([a for a in arts if a not in W]))
    json.dump(W, open(cw, "w"))
    print("artículos con foto", len(W), flush=True)
    f = open(tsv, "a", encoding="utf-8")
    def una(it):
        nid, ops = it
        for o in ops:
            url = commons(o[2:]) if o.startswith("c:") else W.get(o)
            if url and guarda(nid, url): return (nid, "memo_%d.jpg" % nid, o, url)
        return (nid, "", "", "")
    with ThreadPoolExecutor(2) as ex:
        for i, r in enumerate(ex.map(una, lista)):
            f.write("\t".join(map(str, r)) + "\n"); f.flush()
            if i % 250 == 0: print(i, flush=True)
    print("fin", flush=True)

main()
