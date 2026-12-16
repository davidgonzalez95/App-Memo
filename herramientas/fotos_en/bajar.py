"""Baja las fotos revisadas (f:/u: de res/raw/imagenes.txt) de las tarjetas de inglés C1/C2 y las deja
reducidas en assets/fotos_en/<nid>.jpg para que vayan dentro del APK. Se puede repetir: salta las que ya están."""
import io, os, time, requests
from PIL import Image
S = requests.Session(); S.headers["User-Agent"] = "MemoFlashcards/1.0 (app personal de tarjetas; fotos PD/CC0)"
nids = {l.split('\t')[0] for l in open('res/raw/ingles_c.txt') if l[:1].isdigit()}
os.makedirs('assets/fotos_en', exist_ok=True)
tareas = []
for l in open('res/raw/imagenes.txt'):
    n, _, op = l.rstrip('\n').partition('\t')
    if n in nids and op[:2] in ('f:', 'u:') and not os.path.exists(f'assets/fotos_en/{n}.jpg'): tareas.append((n, op[:1], op[2:].strip()))
print('pendientes', len(tareas), flush=True)
FIN = time.time() + 100 * 60   # deja tiempo para guardar lo bajado

def get(url, **kw):
    for intento in range(6):
        try:
            r = S.get(url, timeout=60, **kw)
            if r.status_code in (429, 503):
                print('  429', url[:80], flush=True); time.sleep(min(60, int(r.headers.get('Retry-After', 0) or 0) or 10 * (intento + 1))); continue
            r.raise_for_status(); return r
        except Exception as e:
            print('  reintento', url[:90], e, flush=True); time.sleep(5 * (intento + 1))
    return None

# Commons: miniatura de 500 px (tamaño estándar; los otros dan 429) pedida a la API, de 40 en 40 ficheros.
thumb = {}
fs = [t for t in tareas if t[1] == 'f']
for i in range(0, len(fs), 40):
    grupo = fs[i:i + 40]
    r = get('https://commons.wikimedia.org/w/api.php', params={'action': 'query', 'format': 'json', 'prop': 'imageinfo',
            'iiprop': 'url', 'iiurlwidth': 500, 'titles': '|'.join('File:' + t[2] for t in grupo)})
    if r is None: continue
    q = r.json().get('query', {}); norm = {x['to']: x['from'] for x in q.get('normalized', [])}
    for p in q.get('pages', {}).values():
        ii = p.get('imageinfo')
        if ii: thumb[norm.get(p['title'], p['title'])[5:]] = ii[0].get('thumburl') or ii[0]['url']
    time.sleep(1)
print('miniaturas', len(thumb), 'de', len(fs), flush=True)
ok = mal = 0
tareas.sort(key=lambda t: t[1] != 'u')   # primero Openverse, que no limita
for n, tipo, v in tareas:
    if time.time() > FIN: print('se acaba el tiempo; el resto en otra pasada'); break
    url = thumb.get(v) if tipo == 'f' else v
    r = get(url) if url else None
    try:
        im = Image.open(io.BytesIO(r.content)).convert('RGB'); im.thumbnail((480, 480))
        im.save(f'assets/fotos_en/{n}.jpg', 'JPEG', quality=74, optimize=True, progressive=True); ok += 1
    except Exception as e:
        mal += 1; print('MAL', n, tipo, v[:100], (r.status_code, r.headers.get('content-type')) if r is not None else None, e, flush=True)
    time.sleep(1.5)
print('bien', ok, 'mal', mal, 'total en assets', len(os.listdir('assets/fotos_en')))
