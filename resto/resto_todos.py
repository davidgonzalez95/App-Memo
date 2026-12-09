# Junta los Modellsätze nuevos del resto de módulos (Sprachbausteine, Schreiben, Hören) y las prácticas por Teil.
# Se importa desde contenido2.py. base.py es idéntico al de lesen/, así que da igual cuál se cargue primero.
import importlib
RESTO=[]
for m,vs in [("s_telc_sprach",["SPRACH_B1","SPRACH_B2","SPRACH_C1"])]:
    try: mod=importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name==m: continue
        raise
    for v in vs: RESTO+=getattr(mod,v)
ids=[s["id"] for s in RESTO]
assert len(ids)==len(set(ids)), "ids repetidos"
