# Junta todos los Modellsätze de Lesen nuevos (Goethe y telc, A1–C1).
import importlib
LESEN=[]
for m,var in [("goethe_a1","A1_LESEN"),("telc_a1","TELC_A1_LESEN"),("goethe_a2","A2_LESEN"),("telc_a2","TELC_A2_LESEN"),
              ("goethe_b1","B1_LESEN"),("telc_b1","TELC_B1_LESEN"),("goethe_b2","B2_LESEN"),("telc_b2","TELC_B2_LESEN"),
              ("goethe_c1","C1_LESEN"),("telc_c1","TELC_C1_LESEN")]:
    try: mod=importlib.import_module("l_"+m)
    except ModuleNotFoundError as e:
        if e.name=="l_"+m: continue
        raise
    LESEN+=getattr(mod,var)
ids=[s["id"] for s in LESEN]
assert len(ids)==len(set(ids)), "ids repetidos"
