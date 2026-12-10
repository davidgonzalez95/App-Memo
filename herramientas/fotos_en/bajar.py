"""Baja las fotos revisadas (f:/u: de res/raw/imagenes.txt) de las tarjetas de inglés C1/C2 y las deja
reducidas en assets/fotos_en/<nid>.jpg para que vayan dentro del APK."""
import io, os, sys, time, urllib.parse, requests
from PIL import Image
UA = {"User-Agent": "MemoFlashcards/1.0 (app personal de tarjetas; fotos PD/CC0)"}
nids = {l.split('\t')[0] for l in open('res/raw/ingles_c.txt') if l[:1].isdigit()}
os.makedirs('assets/fotos_en', exist_ok=True)
ok = mal = 0
for l in open('res/raw/imagenes.txt'):
    n, _, op = l.rstrip('\n').partition('\t')
    if n not in nids or op[:2] not in ('f:', 'u:'): continue
    dest = f'assets/fotos_en/{n}.jpg'
    if os.path.exists(dest): ok += 1; continue
    if op.startswith('f:'):
        url = 'https://commons.wikimedia.org/wiki/Special:FilePath/' + urllib.parse.quote(op[2:].strip().replace(' ', '_')) + '?width=640'
    else: url = op[2:].strip()
    for intento in range(5):
        try:
            r = requests.get(url, headers=UA, timeout=60)
            if r.status_code in (429, 503): time.sleep(10 * (intento + 1)); continue
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content)); im = im.convert('RGB'); im.thumbnail((480, 480))
            im.save(dest, 'JPEG', quality=74, optimize=True, progressive=True); ok += 1; break
        except Exception as e:
            err = e; time.sleep(3)
    else:
        mal += 1; print('MAL', n, url, err, flush=True)
    time.sleep(0.4)
print('bien', ok, 'mal', mal)
