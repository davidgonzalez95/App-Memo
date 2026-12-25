# Junta todas las prácticas por Teil.
import importlib, os, glob
PRACTICAS=[]
_D=os.path.dirname(os.path.abspath(__file__))
# Los Hören de B2 y C1 se añadieron después: van al final para no cambiar el reparto de voces ni el orden de opciones de los demás.
_AL_FINAL=("p_goethe_b2_hoeren.py","p_goethe_c1_hoeren.py")
for f in sorted(glob.glob(os.path.join(_D,"p_*.py")),key=lambda f:(os.path.basename(f) in _AL_FINAL,f)):
    PRACTICAS+=importlib.import_module(os.path.basename(f)[:-3]).PRACTICAS
ids=[s["id"] for s in PRACTICAS]
assert len(ids)==len(set(ids)),"ids repetidos"
