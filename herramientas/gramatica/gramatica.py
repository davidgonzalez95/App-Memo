"""Genera res/raw/gramatica.json a partir de temas_a1.py … temas_c1.py.

Formato de salida:
{"niveles": ["A1",...], "temas": [{"id","nivel","titulo","resumen",
  "teoria": [{"p": texto} | {"t": [[celdas]...]} | {"e": [de, es]}],
  "ej": [{"f": frase con ___, "o": [opciones], "c": índice, "x": explicación}]}]}
"""
import json, os, sys

aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui)
from temas_a1 import A1
from temas_a2 import A2
from temas_b1 import B1
from temas_b2 import B2
from temas_c1 import C1
from sencillo_a import SENCILLO as SA, CATEGORIAS
from sencillo_b import SENCILLO as SB
from titulos import TITULOS

SENCILLO = dict(SA, **SB)

NIVELES = [("A1", A1), ("A2", A2), ("B1", B1), ("B2", B2), ("C1", C1)]


def valida(t):
    err = []
    for k in ("id", "titulo", "resumen", "teoria", "ej"):
        if k not in t:
            err.append("falta " + k)
    for b in t.get("teoria", []):
        if b[0] == "p":
            assert isinstance(b[1], str)
        elif b[0] == "t":
            ancho = len(b[1][0])
            for fila in b[1]:
                if len(fila) != ancho:
                    err.append("tabla desigual: %r" % (fila,))
        elif b[0] == "k":
            assert isinstance(b[1], str)
        elif b[0] == "e":
            if len(b) != 3:
                err.append("ejemplo mal: %r" % (b,))
        else:
            err.append("bloque desconocido %r" % (b[0],))
    for e in t.get("ej", []):
        f, ops, c, x = e
        if "___" not in f:
            err.append("sin hueco: " + f)
        if not (0 <= c < len(ops)):
            err.append("índice fuera: " + f)
        if len(set(ops)) != len(ops):
            err.append("opciones repetidas: " + f)
    return err


def main():
    temas, ids, malos = [], set(), 0
    for nivel, lista in NIVELES:
        for t in lista:
            for e in valida(t):
                print(nivel, t.get("id"), e)
                malos += 1
            if t["id"] in ids:
                print("id repetido", t["id"]); malos += 1
            ids.add(t["id"])
            # Teoría sencilla (sencillo_a/b.py): título claro, categoría y explicación sin jerga.
            s = SENCILLO.get(t["id"])
            if s is None:
                print("sin teoría sencilla:", t["id"]); malos += 1; continue
            if s["cat"] not in CATEGORIAS:
                print("categoría desconocida:", t["id"], s["cat"]); malos += 1
            for e in valida(dict(t, teoria=s["teoria"])):
                print(nivel, t["id"], "(sencillo)", e); malos += 1
            teoria = []
            for b in s["teoria"]:
                if b[0] == "p": teoria.append({"p": b[1]})
                elif b[0] == "k": teoria.append({"k": b[1]})
                elif b[0] == "t": teoria.append({"t": b[1]})
                else: teoria.append({"e": [b[1], b[2]]})
            tit, para = TITULOS[t["id"]]
            temas.append(dict(id=t["id"], nivel=nivel, cat=s["cat"], titulo=tit, para=para, resumen=t["resumen"],
                              teoria=teoria,
                              ej=[dict(f=f, o=o, c=c, x=x) for f, o, c, x in t["ej"]]))
    if malos:
        sys.exit("%d errores" % malos)
    destino = os.path.join(aqui, "..", "..", "res", "raw", "gramatica.json")
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(dict(niveles=[n for n, _ in NIVELES], categorias=CATEGORIAS, temas=temas), f, ensure_ascii=False, separators=(",", ":"))
    print(len(temas), "temas,", sum(len(t["ej"]) for t in temas), "ejercicios ->", os.path.normpath(destino))


if __name__ == "__main__":
    main()
