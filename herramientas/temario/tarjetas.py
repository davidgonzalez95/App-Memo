"""Tarjetas de teoría del temario: herramientas/temario/tarjetas/<de|db>/<fecha>.txt -> res/raw/temario_<id>_tarj.json

Formato de cada tarjeta:
  # pregunta (la cara)
  > 0 1 a9:0     bloques del día que salen en el reverso (aN:k = punto k de la caja N)
  + texto extra del reverso (**negrita**); una línea por párrafo
  + = frase | traducción     ejemplo: la frase y, debajo en gris, lo que significa. Toda frase en alemán va así
  + $ código     las líneas «$» seguidas forman un bloque de código (máximo unas 42 letras por línea: es lo que cabe en el móvil)
  + | a // aclaración | b     en una celda, « // » pone lo que sigue debajo, en gris
  + | a | b      las líneas «|» seguidas forman una tabla; la primera es la cabecera (pocas columnas y celdas cortas)
  + ~ palabra | significado     lista de dos columnas, una fila por línea; «+ ~ Rótulo» pone un titulillo encima
  Dentro del texto, `código` sale en letra de máquina. Lo que lleva «+» sale en el orden en que está escrito; los bloques «>», al final.
  Cada tarjeta se tiene que entender sola: la regla en palabras sencillas, un ejemplo y, si hay trampa, por qué.
  No cambiar el orden ni el número de tarjetas de un día: su posición es su identidad en los repasos.
    (nunca varias palabras seguidas con comas: a David no se le leen bien)
"""
import json, os, sys, glob
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for tid in ("de", "db"):
    dias = {d["id"]: d for d in json.load(open(os.path.join(RAIZ, "res/raw/temario_%s.json" % tid)))["dias"]}
    out = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, "herramientas/temario/tarjetas", tid, "*.txt"))):
        did = os.path.basename(f)[:-4]
        if did not in dias: sys.exit("día desconocido: " + f)
        nb = len(dias[did]["b"]); cartas = []; c = None
        for ln in open(f, encoding="utf-8").read().splitlines():
            if ln.startswith("# "): c = {"q": ln[2:].strip(), "b": [], "x": []}; cartas.append(c)
            elif ln.startswith("> "):
                for r in ln[2:].split():
                    i = int(r[1:].split(":")[0]) if r.startswith("a") else int(r)
                    if i >= nb: sys.exit("%s: bloque %s no existe" % (f, r))
                    c["b"].append(r)
            elif ln.startswith("+ "): c["x"].append(ln[2:].rstrip() if ln.startswith("+ $") else ln[2:].strip())
        out[did] = cartas
    json.dump(out, open(os.path.join(RAIZ, "res/raw/temario_%s_tarj.json" % tid), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(tid, "días con tarjetas:", len(out), "· tarjetas:", sum(len(v) for v in out.values()))
