"""Junta los ejercicios escritos a mano (ej/<de|db>/<fecha>[_n].txt) y los exámenes de Databricks
(examenes_db/NN.txt) en los JSON que lee la app.

Formato de un ejercicio (bloques separados por línea en blanco):
    ## Consigna del ejercicio            (empieza un ejercicio nuevo)
    ? frase (con ___ si tiene hueco; varias líneas ? = varias líneas)
    = respuesta correcta
    - opción incorrecta                   (2 o 3)
    ! explicación corta
Forma corta en una línea: «* frase con ___ | correcta | incorrecta | incorrecta [| …] | explicación [| @fecha]».
Exámenes: igual, sin ##, y cada pregunta lleva una línea «@ 2026-11-10» (día en que se vio) o
«@ s7» (sección del examen que no está en el temario).

Uso: python3 ejercicios.py   (desde la raíz del repo)
Escribe res/raw/temario_<id>.json (añade nej y rel a cada día), res/raw/temario_<id>_ej.json y
res/raw/db_examenes.json. Las opciones se barajan con una semilla fija por frase.
"""
import json, os, random, re, sys, hashlib

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
RAW = os.path.join(RAIZ, 'res', 'raw')

def bloques(txt, ruta):
    """Lista de (consigna, [preguntas]) o, sin ##, una sola lista de preguntas."""
    ejercicios = []
    actual = None
    q = None
    def cierra():
        nonlocal q
        if q is None: return
        if not q['f'] or 'c' not in q or len(q['o']) < 3:
            raise SystemExit('%s: pregunta incompleta: %r' % (ruta, q))
        actual['e'].append(q); q = None
    for n, l in enumerate(txt.splitlines(), 1):
        l = l.rstrip()
        if not l.strip():
            continue
        if l.startswith('## '):
            cierra()
            actual = {'n': l[3:].strip(), 'e': []}
            ejercicios.append(actual)
        elif l.startswith('* '):
            cierra()
            if actual is None:
                actual = {'n': '', 'e': []}; ejercicios.append(actual)
            p = [x.strip() for x in l[2:].split(' | ')]
            d = None
            if p[-1].startswith('@'): d = p.pop()[1:].strip()
            if len(p) < 5: raise SystemExit('%s:%d: faltan campos: %s' % (ruta, n, l))
            q = {'f': p[0].replace('\\n', '\n'), 'o': p[1:-1], 'x': p[-1], 'c': 0}
            if d: q['d'] = d
            cierra()
        elif l.startswith('?'):
            if q is not None and ('c' in q):
                cierra()
            if actual is None:
                actual = {'n': '', 'e': []}; ejercicios.append(actual)
            if q is None: q = {'f': '', 'o': [], 'x': ''}
            t = l[2:] if l.startswith('? ') else l[1:]
            q['f'] = (q['f'] + '\n' + t) if q['f'] else t
        elif l.startswith('= '):
            q['o'].insert(0, l[2:].strip()); q['c'] = 0
        elif l.startswith('- '):
            q['o'].append(l[2:].strip())
        elif l.startswith('! '):
            q['x'] = (q['x'] + ' ' + l[2:].strip()).strip()
        elif l.startswith('@ '):
            q['d'] = l[2:].strip()
        else:
            raise SystemExit('%s:%d: línea sin marca: %s' % (ruta, n, l))
    cierra()
    return ejercicios

def baraja(q):
    """Baraja las opciones con una semilla fija (la frase), para que la correcta no sea siempre la primera."""
    r = random.Random(hashlib.md5(q['f'].encode()).hexdigest())
    idx = list(range(len(q['o'])))
    r.shuffle(idx)
    q['o'] = [q['o'][i] for i in idx]
    q['c'] = idx.index(0)
    return q

def main():
    rel = {}
    rp = os.path.join(AQUI, 'relacion_de.txt')
    if os.path.exists(rp):
        for l in open(rp, encoding='utf-8'):
            l = l.split('#')[0].strip()
            if l:
                p = l.split()
                rel[p[0]] = p[1:]
    for tid in ('de', 'db'):
        ruta = os.path.join(RAW, 'temario_%s.json' % tid)
        t = json.load(open(ruta, encoding='utf-8'))
        dias = t['dias']
        vistos = {}
        ej = {}
        total = 0
        for d in dias:
            k = vistos.get(d['f'], 0) + 1
            vistos[d['f']] = k
            dup = sum(1 for x in dias if x['f'] == d['f']) > 1
            nombre = d['f'] + ('_%d' % k if dup else '')
            d['id'] = nombre
            f = os.path.join(AQUI, 'ej', tid, nombre + '.txt')
            d['nej'] = 0
            if os.path.exists(f):
                es = bloques(open(f, encoding='utf-8').read(), f)
                for e in es:
                    for q in e['e']: baraja(q)
                ej[nombre] = es
                d['nej'] = len(es)
                total += sum(len(e['e']) for e in es)
            d['rel'] = rel.get(nombre, []) if tid == 'de' else []
        json.dump(t, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        json.dump(ej, open(os.path.join(RAW, 'temario_%s_ej.json' % tid), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(tid, 'días con ejercicios:', len(ej), 'de', len(dias), '· frases:', total)
    # Exámenes de Databricks
    ex = []
    carpeta = os.path.join(AQUI, 'examenes_db')
    fechas = {d['f'] for d in json.load(open(os.path.join(RAW, 'temario_db.json'), encoding='utf-8'))['dias']}
    for f in sorted(os.listdir(carpeta)):
        if not f.endswith('.txt'): continue
        es = bloques(open(os.path.join(carpeta, f), encoding='utf-8').read(), f)
        qs = [baraja(q) for e in es for q in e['e']]
        for q in qs:
            d = q.get('d', '')
            if not (d in fechas or re.match(r'^s[1-7]$', d)):
                raise SystemExit('%s: «@ %s» no es un día del temario ni una sección: %s' % (f, d, q['f'][:60]))
        ex.append({'id': f[:-4], 'q': qs})
    json.dump(ex, open(os.path.join(RAW, 'db_examenes.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('exámenes:', len(ex), [len(e['q']) for e in ex])
    # Banco de preguntas por tema (examenes_db/banco/*.txt): no son simulacros, solo suman en «Por temas»
    banco = []
    cb = os.path.join(carpeta, 'banco')
    for f in sorted(os.listdir(cb)) if os.path.isdir(cb) else []:
        if not f.endswith('.txt'): continue
        es = bloques(open(os.path.join(cb, f), encoding='utf-8').read(), f)
        for q in [baraja(q) for e in es for q in e['e']]:
            d = q.get('d', '')
            if not (d in fechas or re.match(r'^s[1-7]$', d)):
                raise SystemExit('banco/%s: «@ %s» no es un día del temario ni una sección: %s' % (f, d, q['f'][:60]))
            banco.append(q)
    json.dump(banco, open(os.path.join(RAW, 'db_banco.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('banco:', len(banco))

if __name__ == '__main__':
    main()
