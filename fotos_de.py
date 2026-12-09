"""Fotos fiables para el mazo de alemán (para meterlas DENTRO del .apkg).
Uso: python3 fotos_de.py <de_can.tsv> <de.tsv> <imagenes.txt> <carpeta_salida>
Orden de preferencia por nota (mejor sin foto que una foto sin relación):
 1. Artículo de la Wikipedia alemana cuyo título es la palabra y que enlaza a la española con la traducción de la tarjeta.
 2. Lo mismo al revés: artículo español = traducción, que enlaza al alemán con la palabra.
 3. Artículo de la Wikipedia inglesa elegido a mano en imagenes.txt (las búsquedas "c:" de Commons NO se usan: daban fotos sin relación).
Va despacio a propósito (Wikimedia limita mucho a los clientes automáticos) y se puede reanudar.
"""
import json, os, re, sys, time, unicodedata, io, threading
import requests
from PIL import Image
CAN, SRC, ELEG, SAL = sys.argv[1:5]
os.makedirs(SAL, exist_ok=True)
S = requests.Session(); S.headers["User-Agent"] = "MemoFlashcards/1.98 (offline deck builder; low volume)"
RITMO = {"api": 2.0, "img": 4.0}; ult = {"api": 0.0, "img": 0.0}
def get(url, tipo="api", **kw):
    esp = 15
    for i in range(80):
        t = ult[tipo] + RITMO[tipo] - time.time()
        if t > 0: time.sleep(t)
        ult[tipo] = time.time()
        try:
            r = S.get(url, timeout=40, **kw)
            if r.status_code in (429, 503, 502):
                ra = r.headers.get("Retry-After"); time.sleep((int(ra) + 2) if ra and ra.isdigit() else esp); esp = min(esp * 2, 300); continue
            if r.status_code == 404: return None
            r.raise_for_status(); return r
        except requests.RequestException: time.sleep(10)
    print("sin respuesta", url[:100], flush=True); return None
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
def norma(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\s*\([^)]*\)", "", s); s = re.sub(r"^(el|la|los|las|der|die|das|the)\s+", "", s.strip()); return s.strip()
MALAS = ("map", "karte", "flag", "coat_of_arms", "wappen", "logo", "locator", ".svg", "icon", "symbol")
def lote(idioma, titulos, otro):
    """titulo -> (thumb, enlace_en_otro)"""
    out = {}
    cache = os.path.join(SAL, f"meta_{idioma}.json")
    if os.path.exists(cache): out = json.load(open(cache))
    falta = [t for t in titulos if t not in out]
    for k in range(0, len(falta), 50):
        g = falta[k:k + 50]
        r = get(f"https://{idioma}.wikipedia.org/w/api.php", params={"action": "query", "format": "json", "redirects": 1, "prop": "pageimages|pageprops|langlinks",
                "piprop": "thumbnail", "pithumbsize": 500, "ppprop": "disambiguation", "lllang": otro, "lllimit": 500, "titles": "|".join(g)})
        if r is None: continue
        q = r.json().get("query", {})
        m = {t: t for t in g}
        for key in ("normalized", "redirects"):
            for n in q.get(key, []): m = {a: (n["to"] if b == n["from"] else b) for a, b in m.items()}
        pags = {p["title"]: p for p in q.get("pages", {}).values()}
        for t in g:
            p = pags.get(m[t])
            if not p or "missing" in p or "disambiguation" in p.get("pageprops", {}): out[t] = None; continue
            th = p.get("thumbnail", {}).get("source")
            ll = [x.get("*", "") for x in p.get("langlinks", [])]
            out[t] = [th, ll[0] if ll else ""]
        json.dump(out, open(cache, "w"))
        print(idioma, k + len(g), "/", len(falta), flush=True)
    return out
src = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(SRC, encoding="utf-8")}
can = [l.rstrip("\n").split("\t") for l in open(CAN, encoding="utf-8")]
eleg = {}
for l in open(ELEG, encoding="utf-8"):
    if "\t" in l: a, b = l.rstrip("\n").split("\t", 1); eleg[a] = [o.strip() for o in b.split("|") if o.strip() and not o.strip().startswith("c:")] if b.strip() != "-" else None
pal = {}
for nid, p, alts, nota, art, tipo in can:
    de = re.sub(r"^(der|die|das)(/(der|die|das))*\s+", "", src[nid][1]).split(",")[0].strip()
    de = de.replace("|", "")
    if tipo in ("Frase", "Expresión") or len(de.split()) > 2 or not de: continue
    if tipo == "Sustantivo": de = de[:1].upper() + de[1:]
    es = [p] + [a for a in alts.split("|") if a]
    pal[nid] = (de, es, tipo)
mde = lote("de", sorted({v[0] for v in pal.values()}), "es")
mes = lote("es", sorted({v[1][0][:1].upper() + v[1][0][1:] for v in pal.values()}), "de")
men = lote("en", sorted({o for k in pal for o in (eleg.get(k) or [])}), "es")
def ok(th): return th and not any(x in th.lower() for x in MALAS) and url_sin_derechos(th)
elegida = {}
for nid, (de, es, tipo) in pal.items():
    if nid in eleg and eleg[nid] is None: continue          # el experto dijo "sin foto"
    if tipo != "Sustantivo": continue                     # verbos, números y adjetivos: las fotos de Wikipedia no los representan bien
    x = mde.get(de)
    if x and ok(x[0]) and x[1] and norma(x[1]) in [norma(e) for e in es] + [norma(e) + "s" for e in es]:
        elegida[nid] = (x[0], "de:" + de); continue
    t = es[0][:1].upper() + es[0][1:]
    y = mes.get(t)
    if y and ok(y[0]) and y[1] and norma(y[1]) == norma(de):
        elegida[nid] = (y[0], "es:" + t); continue
    for o in eleg.get(nid) or []:
        z = men.get(o)
        if z and ok(z[0]): elegida[nid] = (z[0], "en:" + o); break
print("con foto", len(elegida), "de", len(pal), flush=True)
json.dump(elegida, open(os.path.join(SAL, "elegidas.json"), "w"), ensure_ascii=False, indent=0)
for i, (nid, (url, fuente)) in enumerate(sorted(elegida.items())):
    f = os.path.join(SAL, f"memo_{nid}.jpg")
    if os.path.exists(f) or os.path.exists(os.path.join(SAL, "..", "fotos_rechazadas", f"memo_{nid}.jpg")): continue
    r = get(url, "img")
    if r is None: continue
    try:
        im = Image.open(io.BytesIO(r.content)); im = im.convert("RGB"); im.thumbnail((480, 480)); im.save(f, "JPEG", quality=82, optimize=True)
    except Exception as e: print("mala", nid, e, flush=True)
    if i % 50 == 0: print("fotos", i, flush=True)
print("fin", flush=True)
