# Junta los Modellsätze nuevos del resto de módulos (Sprachbausteine, Schreiben, Hören) y las prácticas por Teil.
# Se importa desde contenido2.py. base.py es idéntico al de lesen/, así que da igual cuál se cargue primero.
import importlib
RESTO=[]
for m,vs in [("s_telc_sprach",["SPRACH_B1","SPRACH_B2","SPRACH_C1"]),
               ("s_goethe_a1",["GA1"]),("s_goethe_a2",["GA2"]),("s_telc_a",["TA1","TA2"]),("s_goethe_b1",["GB1"]),
               ("s_goethe_b2",["GB2"]),("s_goethe_c1",["GC1"]),("s_telc_b",["TB1","TB2"]),("s_telc_c1",["TC1"]),
               ("h_goethe_a1",["GA1H"]),("h_goethe_a2",["GA2H"]),("h_goethe_b1",["GB1H"]),("h_goethe_b2",["GB2H"]),("h_goethe_c1",["GC1H"]),
               ("h_telc_a",["TA1H","TA2H"]),("h_telc_b",["TB1H","TB2H"]),("h_telc_c1",["TC1H"])]:
    try: mod=importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name==m: continue
        raise
    for v in vs: RESTO+=getattr(mod,v)
ids=[s["id"] for s in RESTO]
assert len(ids)==len(set(ids)), "ids repetidos"
