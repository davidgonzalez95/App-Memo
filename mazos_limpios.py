"""Mazos limpios: convierte una exportación .colpkg de Memo en otra con las tarjetas ya en su formato final.

Uso: python3 mazos_limpios.py <entrada.colpkg> <carpeta_fotos> <salida.colpkg> <dir_clases_jvm> [grupos a borrar, p. ej. titulos,repetidas]
       [vocabulario_niveles.json nuevas_ids.json]

- Con los dos últimos: el alemán queda en DEUTSCH::A1, DEUTSCH::A2 y DEUTSCH::B1 (antes VOKABULAR_A2 y VOKABULAR_B1).
  Las notas de "mover_a_A1" pasan a A1 con su progreso; las "nuevas" (listas oficiales Goethe) se añaden como notas
  nuevas con el id de nuevas_ids.json, dos tarjetas cada una, y salen después de todas las nuevas que ya había.

- Borra las notas de los grupos elegidos de borrar_alemán.json (titulos, repetidas, libro, zodiaco), con sus tarjetas y repasos.

- Aplica Correcciones.java (erratas) sobre los campos.
- Alemán (VERBEN_2): el Reverso pasa a la forma canónica de Espanol.canonico (la misma que pinta la app),
  serializada para que la app la lea igual; quita las fotos automáticas antiguas (memo_*_w, muchas sin
  relación con la palabra) y pone la foto verificada memo_<nid>.jpg si existe en <carpeta_fotos>.
- Inglés: rellena la traducción que faltaba (res/raw/traducciones.txt) en su campo; quita las fotos
  automáticas antiguas memo_*_w. Las imágenes y audios oficiales de 4000 Essential no se tocan.
- Conserva tarjetas, progreso y repasos tal cual. Se importa en Memo con «Sustituir».
"""
import hashlib, html, json, os, re, shutil, sqlite3, subprocess, sys, tempfile, time, zipfile

RAIZ = os.path.dirname(os.path.abspath(__file__))
ENT, FOTOS, SAL, CLASES = sys.argv[1:5]
GRUPOS = [g for g in (sys.argv[5] if len(sys.argv) > 5 else "").split(",") if g]
NIVELES, NUEVAS = (sys.argv[6], sys.argv[7]) if len(sys.argv) > 7 else (None, None)
ANDROID = "/usr/lib/android-sdk/platforms/android-23/android.jar"
DE, VOCAB, C1, EEW = 1746891919415, 1690054570095, 1707981784421, 1556383057915


def plano(s):
    s = re.sub(r"(?is)<(style|script).*?</\1>", " ", s)
    s = re.sub(r"(?i)<br\s*/?>|</(div|p|li)>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\[sound:[^\]]+\]", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def sin_fotos_w(s):
    return re.sub(r'<img[^>]*src="memo_[^"]*_w\.[a-z]+"[^>]*>', "", s)


def ser(p, alts, nota, art):
    alts = [a for a in alts.split("|") if a]
    t = (art + " " if art else "") + " / ".join([p] + alts)
    if nota:
        if t and t[-1] in ".!?" and not t.endswith("...") and not any(c in t for c in "¿¡"):
            t = t[:-1] + " (" + nota + ")" + t[-1]
        else:
            t += " (" + nota + ")"
    return t


FRASES = {"actualmente chateo mucho", "ahora lo veo totalmente distinto"}


def arreglo(p, alts, tipo):
    if p.lower() in FRASES:
        p, tipo = p[:1].upper() + p[1:] + ".", "Frase"
    if tipo == "Expresión" and alts:
        alts = "|".join(a[:1].lower() + a[1:] if p[:1].islower() and a[:1].isalpha() and not a.isupper() else a for a in alts.split("|"))
    return p, alts


def correcciones():
    src = open(os.path.join(RAIZ, "src/com/memo/tarjetas/Correcciones.java"), encoding="utf-8").read()
    return [(int(n), int(i), a, b) for n, i, a, b in re.findall(r'\{(\d+)L,\s*(\d+),\s*"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\}', src)]


tmp = tempfile.mkdtemp(prefix="mazos_")
z = zipfile.ZipFile(ENT)
z.extract("collection.anki2", tmp)
mapa = json.loads(z.read("media"))
db = sqlite3.connect(os.path.join(tmp, "collection.anki2"))
# 0. Niveles: A1 / A2 / B1 y notas nuevas de las listas oficiales
niveles = None
if NIVELES:
    import random
    niveles = json.load(open(NIVELES, encoding="utf-8"))
    nuevas = json.load(open(NUEVAS, encoding="utf-8"))
    decks = json.loads(db.execute("select decks from col").fetchone()[0])
    conf = json.loads(db.execute("select conf from col").fetchone()[0])
    por_nombre_d = {v["name"]: int(k) for k, v in decks.items()}
    a2, b1 = por_nombre_d["DEUTSCH::VOKABULAR_A2"], por_nombre_d["DEUTSCH::VOKABULAR_B1"]
    a1 = max(int(k) for k in decks) + 1
    decks[str(a1)] = dict(decks[str(a2)], id=a1, name="DEUTSCH::A1", mod=int(time.time()), usn=-1)
    decks[str(a2)].update(name="DEUTSCH::A2", mod=int(time.time()), usn=-1)
    decks[str(b1)].update(name="DEUTSCH::B1", mod=int(time.time()), usn=-1)
    nivel_did = {"A1": a1, "A2": a2, "B1": b1}
    ahora0 = int(time.time())
    for nid in niveles["mover_a_A1"]:
        db.execute("update cards set did=?, mod=?, usn=-1 where nid=? and did=?", (a1, ahora0, int(nid), a2))
    pos = max(db.execute("select max(due) from cards where type=0").fetchone()[0] or 0, conf.get("nextPos", 0)) + 1
    rnd = random.Random(1)
    letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,-./:;<=>?@[]^_`{|}~"
    cid = max(db.execute("select max(id) from cards").fetchone()[0], 1796600000000) + 1
    for nid in sorted(nuevas, key=lambda n: (["A1", "A2", "B1"].index(nuevas[n]["niv"]), int(n))):
        v = nuevas[nid]
        f0, f1 = html.escape(v["de"], quote=False), html.escape(v["es"], quote=False)
        csum0 = int(hashlib.sha1(v["de"].encode("utf-8")).hexdigest()[:8], 16)
        guid = "".join(rnd.choice(letras) for _ in range(10))
        db.execute("insert into notes values (?,?,?,?,?,?,?,?,?,?,?)", (int(nid), guid, DE, ahora0, -1, "", f0 + "\x1f" + f1, v["de"], csum0, 0, ""))
        for ordn in (0, 1):
            db.execute("insert into cards values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (cid, int(nid), nivel_did[v["niv"]], ordn, ahora0, -1, 0, 0, pos, 0, 0, 0, 0, 0, 0, 0, 0, ""))
            cid += 1
        pos += 1
    conf["nextPos"] = pos
    db.execute("update col set decks=?, conf=?, mod=?", (json.dumps(decks), json.dumps(conf), int(time.time() * 1000)))
    db.commit()

notas = {nid: [mid, flds.split("\x1f")] for nid, mid, flds in db.execute("select id, mid, flds from notes")}
orig = {nid: list(v[1]) for nid, v in notas.items()}

# 1. Erratas
for nid, i, antes, despues in correcciones():
    if nid in notas and i < len(notas[nid][1]) and notas[nid][1][i].strip() == antes:
        notas[nid][1][i] = despues

# 2. Alemán: forma canónica (JVM, el mismo código que la app)
de = [(nid, f) for nid, (mid, f) in notas.items() if mid == DE]
entrada = "".join(f"{nid}\t{plano(f[0])}\t{plano(f[1])}\n" for nid, f in de)
r = subprocess.run(["java", "-cp", CLASES + ":" + ANDROID, "com.memo.tarjetas.Lote", os.path.join(RAIZ, "res/raw/espanol.txt")],
                   input=entrada.encode("utf-8"), capture_output=True, check=True)
fotos = 0
for l in r.stdout.decode("utf-8").splitlines():
    nid, p, alts, nota, art, tipo = l.split("\t")
    nid = int(nid)
    p, alts = arreglo(p, alts, tipo)
    texto = html.escape(ser(p, alts, nota, art), quote=False)
    f = os.path.join(FOTOS, f"memo_{nid}.jpg")
    if os.path.exists(f):
        texto += f'<img src="memo_{nid}.jpg">'
        fotos += 1
    notas[nid][1][1] = texto

# 3. Inglés: traducciones que faltaban y fuera fotos automáticas
trad = {}
for l in open(os.path.join(RAIZ, "res/raw/traducciones.txt"), encoding="utf-8"):
    if "\t" in l:
        a, b = l.rstrip("\n").split("\t", 1)
        trad[int(a)] = b.strip()
puestas = 0
for nid, (mid, f) in notas.items():
    if mid in (VOCAB, C1):
        notas[nid][1] = f = [sin_fotos_w(x) for x in f]
    t = trad.get(nid)
    if not t:
        continue
    if mid == VOCAB and not plano(f[4]):
        f[4] = t.upper(); puestas += 1
    elif mid == C1 and not plano(f[2]):
        f[2] = t.upper(); puestas += 1
    elif mid == EEW and not re.search(r"\(([^()]*)\)\s*$", plano(f[4])):
        f[4] = f[4] + "<br>(" + t.upper() + ")"; puestas += 1

# 3b. Borrar las notas sobrantes elegidas por David
borrar = set()
if GRUPOS:
    lista_b = json.load(open(os.path.join(RAIZ, "borrar_alemán.json"), encoding="utf-8"))
    for g in GRUPOS:
        borrar.update(int(n) for n in lista_b[g])
    for nid in borrar:
        cids = [c for (c,) in db.execute("select id from cards where nid=?", (nid,))]
        for c in cids:
            db.execute("delete from revlog where cid=?", (c,))
        db.execute("delete from cards where nid=?", (nid,))
        db.execute("delete from notes where id=?", (nid,))
        notas.pop(nid, None)

# 4. Guardar las notas que cambian
ahora = int(time.time())
cambiadas = 0
for nid, (mid, f) in notas.items():
    if f == orig[nid]:
        continue
    s0 = plano(f[0])
    csum = int(hashlib.sha1(s0.encode("utf-8")).hexdigest()[:8], 16)
    db.execute("update notes set flds=?, sfld=?, csum=?, mod=?, usn=-1 where id=?", ("\x1f".join(f), s0, csum, ahora, nid))
    cambiadas += 1
db.commit()

# 5. Multimedia: solo lo que alguna nota usa, los archivos "_" de las plantillas (fuentes, CSS) y las fotos nuevas
usados = set()
for (flds,) in db.execute("select flds from notes"):
    usados.update(re.findall(r'(?:src="|\[sound:)([^"\]]+)', flds))
db.execute("vacuum")
db.close()
por_nombre = {v: k for k, v in mapa.items()}
lista = sorted(n for n in usados | {n for n in por_nombre if n.startswith("_")} if n in por_nombre or (n.startswith("memo_") and os.path.exists(os.path.join(FOTOS, n))))
nuevo = {str(i): n for i, n in enumerate(lista)}
with zipfile.ZipFile(SAL + ".tmp", "w", zipfile.ZIP_DEFLATED) as o:
    o.writestr("media", json.dumps(nuevo, ensure_ascii=False))
    o.write(os.path.join(tmp, "collection.anki2"), "collection.anki2")
    for i, n in nuevo.items():
        if n in por_nombre:
            with z.open(por_nombre[n]) as a, o.open(i, "w") as b:
                shutil.copyfileobj(a, b)
        else:
            o.write(os.path.join(FOTOS, n), i, compress_type=zipfile.ZIP_STORED)
os.replace(SAL + ".tmp", SAL)
shutil.rmtree(tmp)
faltan = sorted(n for n in usados if n not in set(lista))
print((f"niveles: {len(niveles['mover_a_A1'])} a A1, {len(nuevas)} nuevas; " if niveles else "") + f"notas borradas {len(borrar)}; notas cambiadas {cambiadas}; alemán con foto {fotos}; traducciones puestas {puestas}; multimedia {len(nuevo)} (antes {len(mapa)}); referencias sin archivo {len(faltan)}")
