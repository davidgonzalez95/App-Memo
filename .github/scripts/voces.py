"""Baja las voces Piper que usa hoeren.py y las deja con los nombres que espera (carpeta = argv[1])."""
import os, sys, shutil, tarfile, urllib.request
from huggingface_hub import list_repo_files, hf_hub_download
D = sys.argv[1]; os.makedirs(D, exist_ok=True)
# nombre en hoeren.py -> (hablante, calidad preferida)
QUIERO = {"de_DE-thorsten-high": ("thorsten", "high"), "de_DE-kerstin-medium": ("kerstin", "medium"),
          "voice-de-eva_k-x-low/de-eva_k-x-low": ("eva_k", "x_low"), "voice-de-pavoque-low/de-pavoque-low": ("pavoque", "low"),
          "voice-de-karlsson-low/de-karlsson-low": ("karlsson", "low")}
fs = [f for f in list_repo_files("rhasspy/piper-voices") if f.startswith("de/de_DE/") and f.endswith(".onnx")]
print("disponibles:", fs, flush=True)
for nombre, (quien, cal) in QUIERO.items():
    dest = os.path.join(D, nombre + ".onnx"); os.makedirs(os.path.dirname(dest), exist_ok=True)
    cands = [f for f in fs if f.split("/")[2] == quien]
    if not cands:
        # voces antiguas (releases de rhasspy/piper)
        url = "https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-de-%s-%s.tar.gz" % (quien, cal.replace("_", "-"))
        print("HF no la tiene, pruebo", url, flush=True)
        t = os.path.join(D, "v.tgz"); urllib.request.urlretrieve(url, t)
        tarfile.open(t).extractall(os.path.dirname(dest)); os.remove(t)
        continue
    elegido = next((f for f in cands if "/%s/" % cal in f), None) or sorted(cands)[-1]
    print(nombre, "<-", elegido, flush=True)
    for ext in ("", ".json"):
        p = hf_hub_download("rhasspy/piper-voices", elegido + ext)
        shutil.copy(p, dest + ext)
print(sorted(os.listdir(D)))
