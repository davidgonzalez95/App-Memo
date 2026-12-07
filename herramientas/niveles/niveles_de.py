"""Genera res/raw/niveles_de.txt: nivel MCER de palabras alemanas para el modo prueba de los exámenes.

Uso: python3 niveles_de.py <wortliste_a1.tsv> <carpeta_a2_md> <wortliste_b1.txt> <german_cefr_wordlist.json> <salida>

Fuentes:
- A1, A2, B1: listas oficiales del Goethe-Institut (Goethe-Zertifikat A1 Start Deutsch 1, A2, B1), copiadas en
  NgarumaVTC/swahili (wortliste_de.tsv), langfield/A2_Wortliste_Goethe (Wort_DE) y kennethsible/goethe-wortliste (sorted.txt).
- Por encima de B1 no hay lista oficial: ph98/german-cefr-wordlist (MIT), niveles por frecuencia en subtítulos
  (FrequencyWords). La app lo muestra como aproximado y nunca por debajo de B2.

Formato de salida (minúsculas): "palabra\tA1\tg" (g = lista Goethe, gN = sustantivo de la lista Goethe, f = frecuencia) y "forma\t=lema" (formas de los
verbos de la lista B1: spricht, sprach, gesprochen → sprechen).
"""
import json, os, re, sys

A1, A2DIR, B1, FREQ, SAL = sys.argv[1:6]
ORD = ["A1", "A2", "B1", "B2", "C1", "C2"]
niv, lemas, sustantivos = {}, {}, set()


def cabeza(s):
    s = s.replace("̈", "").replace("̀", "").strip()
    s = re.sub(r"\s*\(.*?\)\s*", " ", s).strip()
    s = s.split(",")[0].strip()
    s = re.sub(r"^(der|die|das)(\s*/\s*(der|die|das))?\s+", "", s, flags=re.I)
    s = re.sub(r"^sich\s+", "", s)
    s = s.rstrip("-").replace("|", "").strip()
    if s[:1].isupper():
        sustantivos.add(s.lower())
    return s.lower()


def pon(w, n, f="g"):
    if not w or len(w) > 40:
        return
    v = niv.get(w)
    if v is None or (v[1] == f and ORD.index(n) < ORD.index(v[0])) or (v[1] == "f" and f == "g"):
        niv[w] = (n, f)


for i, l in enumerate(open(A1, encoding="utf-8")):
    if i == 0:
        continue
    c = l.rstrip("\n").split("\t")
    if len(c) > 3:
        pon(cabeza(c[3]), "A1")

for f in os.listdir(A2DIR):
    if not f.endswith(".md"):
        continue
    t = open(os.path.join(A2DIR, f), encoding="utf-8").read()
    m = re.search(r"### Wort_DE\n(.+)", t)
    if m:
        pon(cabeza(m.group(1)), "A2")

for l in open(B1, encoding="utf-8"):
    l = l.strip()
    if not l:
        continue
    w = cabeza(l)
    pon(w, "B1")
    partes = [p.strip() for p in l.split(",")]
    # Verbo con sus formas: "sprechen, spricht, sprach, hat gesprochen"
    if len(partes) >= 3 and re.fullmatch(r"(sich )?[a-zäöüß|]+", partes[0]):
        for p in partes[1:]:
            for x in re.sub(r"^(hat|ist|sich)\s+", "", p).split():
                x = x.lower()
                if x != w and re.fullmatch(r"[a-zäöüß]+", x) and x not in ("hat", "ist", "sich"):
                    lemas.setdefault(x, w)

for e in json.load(open(FREQ, encoding="utf-8")):
    lv = e.get("level")
    if lv in ORD:
        pon(e["word"].lower(), lv, "f")

with open(SAL, "w", encoding="utf-8") as o:
    o.write("# Nivel MCER de palabras alemanas (herramientas/niveles/niveles_de.py). g = lista oficial Goethe, f = por frecuencia.\n")
    for w in sorted(niv):
        o.write(f"{w}\t{niv[w][0]}\t{niv[w][1]}{'N' if niv[w][1] == 'g' and w in sustantivos else ''}\n")
    for x in sorted(lemas):
        if x not in niv or niv[x][1] == "f":
            o.write(f"{x}\t={lemas[x]}\n")
g = sum(1 for v in niv.values() if v[1] == "g")
print(f"{len(niv)} palabras ({g} de las listas Goethe), {len(lemas)} formas de verbo")
