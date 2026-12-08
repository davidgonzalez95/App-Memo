"""Baja una librería de Maven (Google y Central) con todas sus dependencias de compilación/ejecución."""
import os, sys, urllib.request, xml.etree.ElementTree as ET

REPOS = ["https://maven.google.com", "https://repo1.maven.org/maven2"]
NS = "{http://maven.apache.org/POM/4.0.0}"
destino = sys.argv[2]
os.makedirs(destino, exist_ok=True)
hecho = {}  # (g,a) -> version

def get(ruta):
    for r in REPOS:
        try:
            with urllib.request.urlopen(r + "/" + ruta, timeout=60) as f:
                return f.read()
        except Exception:
            pass
    return None

def texto(e, tag, props):
    x = e.find(NS + tag)
    if x is None or x.text is None:
        return None
    v = x.text.strip()
    for k, val in props.items():
        v = v.replace("${%s}" % k, val)
    return v

def version_limpia(v):
    v = v.strip()
    if v.startswith("[") or v.startswith("("):
        v = v.strip("[]()").split(",")[0] or v.strip("[]()").split(",")[-1]
    return v

def resuelve(g, a, v, prof=0):
    v = version_limpia(v)
    clave = (g, a)
    if clave in hecho:
        return
    hecho[clave] = v
    base = "%s/%s/%s/%s-%s" % (g.replace(".", "/"), a, v, a, v)
    pom = get(base + ".pom")
    if pom is None:
        print("  " * prof + "SIN POM", g, a, v); return
    raiz = ET.fromstring(pom)
    empaque = texto(raiz, "packaging", {}) or "jar"
    datos = None
    for ext in (["aar", "jar"] if empaque == "aar" else ["jar", "aar"]):
        datos = get(base + "." + ext)
        if datos:
            open(os.path.join(destino, "%s__%s-%s.%s" % (g, a, v, ext)), "wb").write(datos)
            print("  " * prof + "%s:%s:%s (%s, %d KB)" % (g, a, v, ext, len(datos) // 1024))
            break
    if datos is None and empaque != "pom":
        print("  " * prof + "SIN ARCHIVO", g, a, v)
    props = {"project.version": v, "version": v}
    deps = raiz.find(NS + "dependencies")
    if deps is None:
        return
    for d in deps.findall(NS + "dependency"):
        scope = texto(d, "scope", props) or "compile"
        if scope not in ("compile", "runtime") or (texto(d, "optional", props) == "true"):
            continue
        dg, da, dv = texto(d, "groupId", props), texto(d, "artifactId", props), texto(d, "version", props)
        if dv:
            resuelve(dg, da, dv, prof + 1)

g, a, v = sys.argv[1].split(":")
resuelve(g, a, v)
