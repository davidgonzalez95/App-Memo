"""Días añadidos a mano al temario (no vienen del PDF): extra/<de|db>/<fecha>.json, un día por archivo
con las mismas claves que los del PDF (f, g, t, s, b, sol). construye.py los junta al regenerar; para
meterlos en el JSON actual sin regenerar: python3 extra.py db"""
import json, glob, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))

def junta(tipo, dias):
    por = {d['f']: d for d in dias}
    for ruta in sorted(glob.glob(os.path.join(AQUI, 'extra', tipo, '*.json'))):
        d = json.load(open(ruta))
        d.setdefault('sol', [])
        d.setdefault('s', '')
        d['extra'] = 1
        por[d['f']] = d
    return [por[k] for k in sorted(por)]

if __name__ == '__main__':
    import fcntl
    candado = open('/tmp/extra_temario.lock', 'w')
    fcntl.flock(candado, fcntl.LOCK_EX)   # varios ayudantes pueden lanzarlo a la vez
    tipo = sys.argv[1] if len(sys.argv) > 1 else 'db'
    ruta = os.path.join(AQUI, '..', '..', 'res', 'raw', 'temario_%s.json' % tipo)
    j = json.load(open(ruta))
    j['dias'] = junta(tipo, j['dias'])
    for d in j['dias']:
        d.setdefault('id', d['f'])
        d.setdefault('nej', 0)
        d.setdefault('rel', [])
    json.dump(j, open(ruta, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(ruta, len(j['dias']), 'días;', sum(1 for d in j['dias'] if d.get('extra')), 'añadidos a mano')
