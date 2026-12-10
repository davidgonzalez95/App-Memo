"""Candidatas de foto libres (dominio público o CC0) para cada palabra de los mazos de alemán.
Uso: python3 candidatas.py palabras.tsv salida/
palabras.tsv: nid, mazo, alemán, español, consulta ("Artículo|c:búsqueda"), dhash de la foto actual.
Salida: salida/candidatas.json (por nid: lista de {fuente, url, pagina, licencia, autor, titulo, igual})
        salida/tiras/<nid>.jpg (las candidatas en fila, numeradas, 150 px de alto) para revisarlas a ojo.
Solo entra una foto si su licencia es dominio público o CC0 según Wikimedia Commons (extmetadata)
u Openverse (license cc0/pdm). Se puede reanudar: lo ya hecho en candidatas.json no se repite.
"""
import io, json, os, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
import requests
from PIL import Image, ImageDraw, ImageFont

TSV, SAL = sys.argv[1:3]
os.makedirs(SAL + "/tiras", exist_ok=True)
# Miniaturas solo en tamaños estándar (330/500): los demás Wikimedia los limita mucho.
UA = "MemoFlashcards/2.0 (private vocabulary app; image licence review; contact via GitHub davidgonzalez95)"
S = requests.Session(); S.headers["User-Agent"] = UA
CERROJO = threading.Lock(); ULT = {}
RITMO = {"wiki": 0.5, "ov": 1.5, "img": 0.4}  # Wikimedia frena a los que van deprisa


def get(url, tipo="wiki", **kw):
    espera = 5
    for _ in range(12):
        with CERROJO:
            t = ULT.get(tipo, 0) + RITMO[tipo] - time.time()
            if t > 0: time.sleep(t)
            ULT[tipo] = time.time()
        try:
            r = S.get(url, timeout=30, **kw)
        except Exception as e:
            print("ERROR", tipo, type(e).__name__, url[:120], flush=True)
            time.sleep(espera); espera = min(60, espera * 2); continue
        if r.status_code in (429, 502, 503):
            ra = r.headers.get("Retry-After")
            print("HTTP", r.status_code, tipo, "Retry-After", ra, url[:120], flush=True)
            time.sleep(min(120, int(ra)) if ra and ra.isdigit() else espera); espera = min(120, espera * 2); continue
        if r.status_code != 200: print("HTTP", r.status_code, tipo, url[:120], flush=True)
        return r
    return None


def lic_libre(em):
    if not em: return None
    v = lambda k: (em.get(k) or {}).get("value", "")
    if str(v("NonFree")).lower() == "true": return None
    lic = v("License").lower().strip(); corto = v("LicenseShortName").strip()
    c = corto.lower()
    if lic.startswith("cc0") or c.startswith("cc0"): return "CC0"
    if lic in ("pd", "public domain") or lic.startswith("pd-") or c in ("public domain", "dominio público") or c.startswith("pd"):
        return "Dominio público"
    return None


def limpio(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()[:160]


FEAS = ["map", "karte", "diagram", "chart", "logo", "coat of arms", "wappen", "emblem", "stamp", "briefmarke", "postcard",
        "scan", "manuscript", "engraving", "lithograph", "woodcut", "etching", "kupferstich", "icon", "screenshot",
        "signature", "patent", "blueprint", "schematic", "svg"]


def fea(texto, q):
    t = " " + re.sub(r"[^a-z0-9äöüß]+", " ", texto.lower()) + " "; b = " " + re.sub(r"[^a-z0-9äöüß]+", " ", q.lower()) + " "
    return any((" %s " % f in t or " %ss " % f in t) and " %s " % f not in b for f in FEAS)


VACIAS = set("a an the of with and or on in at to for from by into over under his her their its is are some two while near next using".split())


def relevancia(texto, q):
    t = " " + re.sub(r"[^a-z0-9]+", " ", texto.lower()) + " "; tot = dan = 0
    for w in re.split(r"[^a-z0-9]+", q.lower()):
        if len(w) < 2 or w in VACIAS: continue
        tot += 1
        raiz = re.sub(r"(ies|es|s|ing|ed)$", "", w) if len(w) > 4 else w
        if len(raiz) < 3: raiz = w
        if " " + raiz in t: dan += 1
    return dan / tot if tot else 0


def commons_info(info, titulo, fuente):
    em = info.get("extmetadata", {})
    lic = lic_libre(em)
    if not lic or info.get("mime") not in ("image/jpeg", "image/png"): return None
    return {"fuente": fuente, "url": info.get("thumburl") or info.get("url"), "grande": info.get("url"),
            "pagina": info.get("descriptionurl"), "licencia": lic, "autor": limpio((em.get("Artist") or {}).get("value")),
            "titulo": titulo, "texto": titulo + " " + limpio((em.get("ImageDescription") or {}).get("value")) + " " + limpio((em.get("Categories") or {}).get("value"))}


def commons_busca(q, n=30, depicts=False):
    r = get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "format": "json", "generator": "search",
            "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q + " filetype:bitmap", "prop": "imageinfo",
            "iiprop": "url|mime|extmetadata", "iiurlwidth": 330,
            "iiextmetadatafilter": "License|LicenseShortName|NonFree|Artist|ImageDescription|Categories"})
    if r is None or r.status_code != 200: return []
    pags = (r.json().get("query") or {}).get("pages") or {}
    out = []
    for p in sorted(pags.values(), key=lambda p: p.get("index", 99)):
        ii = (p.get("imageinfo") or [None])[0]
        if not ii: continue
        c = commons_info(ii, p.get("title", ""), "commons-representa" if depicts else "commons")
        if c: out.append(c)
    return out


def commons_ficheros(titulos):
    """{File:x -> candidata} solo de los libres."""
    res = {}
    for i in range(0, len(titulos), 40):
        lote = titulos[i:i + 40]
        r = get("https://commons.wikimedia.org/w/api.php", params={"action": "query", "format": "json", "titles": "|".join(lote),
                "prop": "imageinfo", "iiprop": "url|mime|extmetadata", "iiurlwidth": 330,
                "iiextmetadatafilter": "License|LicenseShortName|NonFree|Artist|ImageDescription|Categories"})
        if r is None or r.status_code != 200: continue
        q = r.json().get("query") or {}
        norm = {n["to"]: n["from"] for n in q.get("normalized", [])}
        for p in (q.get("pages") or {}).values():
            ii = (p.get("imageinfo") or [None])[0]
            if not ii or "missing" in p: continue
            c = commons_info(ii, p["title"], "commons")
            if c: res[norm.get(p["title"], p["title"])] = c; res[p["title"]] = c
    return res


def articulos(titulos):
    """{titulo: (fichero principal o None, qid o None)} de la Wikipedia inglesa."""
    res = {}
    for i in range(0, len(titulos), 40):
        lote = titulos[i:i + 40]
        r = get("https://en.wikipedia.org/w/api.php", params={"action": "query", "format": "json", "redirects": 1,
                "titles": "|".join(lote), "prop": "pageimages|pageprops", "piprop": "name", "ppprop": "disambiguation|wikibase_item"})
        if r is None or r.status_code != 200: continue
        q = r.json().get("query") or {}
        mapa = {}
        for n in q.get("normalized", []): mapa[n["to"]] = n["from"]
        for n in q.get("redirects", []): mapa[n["to"]] = mapa.get(n["from"], n["from"])
        for p in (q.get("pages") or {}).values():
            if "missing" in p: continue
            pp = p.get("pageprops") or {}
            if "disambiguation" in pp: continue
            orig = mapa.get(p["title"], p["title"])
            res[orig] = (p.get("pageimage"), pp.get("wikibase_item"))
    return res


def p18(qids):
    res = {}
    for i in range(0, len(qids), 40):
        lote = qids[i:i + 40]
        r = get("https://www.wikidata.org/w/api.php", params={"action": "wbgetentities", "format": "json", "props": "claims", "ids": "|".join(lote)})
        if r is None or r.status_code != 200: continue
        for q, e in (r.json().get("entities") or {}).items():
            fs = []
            for c in ((e.get("claims") or {}).get("P18") or []):
                v = ((c.get("mainsnak") or {}).get("datavalue") or {}).get("value")
                if v: fs.append("File:" + v)
            res[q] = fs
    return res


def openverse(q, n=8):
    r = get("https://api.openverse.org/v1/images/", "ov", params={"q": q, "license": "cc0,pdm", "mature": "false",
            "extension": "jpg,png", "page_size": n})
    if r is None or r.status_code != 200: return []
    out = []
    for o in r.json().get("results", []):
        if o.get("license", "").lower() not in ("cc0", "pdm"): continue
        tags = " ".join(t.get("name", "") for t in o.get("tags") or [])
        out.append({"fuente": "openverse:" + str(o.get("source")), "url": o.get("thumbnail") or o.get("url"), "grande": o.get("url"),
                    "pagina": o.get("foreign_landing_url"), "licencia": "CC0" if o["license"].lower() == "cc0" else "Dominio público",
                    "autor": o.get("creator") or "", "titulo": o.get("title") or "", "texto": (o.get("title") or "") + " " + tags})
    return out


def dhash(im):
    g = im.convert("L").resize((9, 8), Image.LANCZOS); px = list(g.getdata()); b = 0
    for y in range(8):
        for x in range(8): b = (b << 1) | (px[y * 9 + x] > px[y * 9 + x + 1])
    return b


F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)


def tira(nid, cands, hact):
    ims = []
    for i, c in enumerate(cands):
        r = get(c["url"], "img")
        try:
            im = Image.open(io.BytesIO(r.content)).convert("RGB") if r is not None and r.status_code == 200 else None
        except Exception:
            im = None
        if im is None: c["roto"] = True; continue
        c["igual"] = bin(dhash(im) ^ hact).count("1") <= 8
        im.thumbnail((210, 150)); ims.append((i, im, c["igual"]))
    W = 216 * max(1, len(ims)); hoja = Image.new("RGB", (W, 156), "white"); d = ImageDraw.Draw(hoja)
    for k, (i, im, igual) in enumerate(ims):
        x = k * 216 + 3 + (210 - im.width) // 2; hoja.paste(im, (x, 3))
        d.rectangle((k * 216 + 3, 3, k * 216 + 33, 29), fill=(200, 0, 0) if igual else (0, 0, 0))
        d.text((k * 216 + 8, 4), str(i), font=F, fill="white")
    hoja.save(f"{SAL}/tiras/{nid}.jpg", quality=72)


def main():
    filas = [l.rstrip("\n").split("\t") for l in open(TSV, encoding="utf-8") if l.strip()]
    ruta = SAL + "/candidatas.json"
    hecho = json.load(open(ruta)) if os.path.exists(ruta) else {}
    pend = [f for f in filas if f[0] not in hecho]
    print(len(filas), "palabras,", len(pend), "pendientes", flush=True)
    # 1. Artículos (en lote): foto principal, P18 de Wikidata.
    tits = sorted({o for f in pend for o in f[4].split("|") if o and not o.startswith("c:")})
    print("artículos a mirar", len(tits), flush=True)
    arts = articulos(tits)
    qids = sorted({v[1] for v in arts.values() if v[1]})
    fotos_q = p18(qids)
    fich = sorted({"File:" + v[0] for v in arts.values() if v[0]} | {x for fs in fotos_q.values() for x in fs})
    libres = commons_ficheros(fich)
    print("artículos", len(arts), "qids", len(qids), "ficheros libres", len(libres), "de", len(fich), flush=True)

    def una(f):
        nid, mazo, de, es, consulta, hact = f
        cands, vistas = [], set()

        def mete(c, max_tot=7):
            if c and c["url"] and c["url"] not in vistas and len(cands) < max_tot:
                vistas.add(c["url"]); cands.append(c)
        for o in consulta.split("|"):
            if o.startswith("c:"): continue
            pi, q = arts.get(o, (None, None))
            if pi: mete(libres.get("File:" + pi))
            if q:
                for x in fotos_q.get(q, [])[:2]: mete(libres.get(x))
                for c in [c for c in commons_busca("haswbstatement:P180=" + q, 20, True) if not fea(c["texto"], o)][:3]: mete(c)
        for o in consulta.split("|"):
            if not o.startswith("c:"): continue
            q = o[2:].strip()
            cs = [c for c in commons_busca(q) if not fea(c["texto"], q)]
            cs.sort(key=lambda c: -relevancia(c["texto"], q))
            for c in [c for c in cs if relevancia(c["texto"], q) >= 0.5][:3]: mete(c)
            try:
                for c in [c for c in openverse(q) if not fea(c["texto"], q)][:4]: mete(c)
            except Exception:
                pass
        tira(nid, cands, int(hact, 16))
        for c in cands: c.pop("texto", None)
        return nid, cands

    n = 0
    with ThreadPoolExecutor(4) as ex:
        for nid, cands in ex.map(una, pend):
            hecho[nid] = cands; n += 1
            if n % 10 == 0:
                json.dump(hecho, open(ruta, "w"), ensure_ascii=False)
                print(n, "hechas", flush=True)
    json.dump(hecho, open(ruta, "w"), ensure_ascii=False)
    print("fin", len(hecho), "sin candidatas:", sum(1 for v in hecho.values() if not v), flush=True)


main()
