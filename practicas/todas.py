# Junta todas las prácticas por Teil.
import importlib, os, glob
PRACTICAS=[]
_D=os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(_D,"p_*.py"))):
    PRACTICAS+=importlib.import_module(os.path.basename(f)[:-3]).PRACTICAS
ids=[s["id"] for s in PRACTICAS]
assert len(ids)==len(set(ids)),"ids repetidos"
