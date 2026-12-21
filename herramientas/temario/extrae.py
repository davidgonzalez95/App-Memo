# Extrae los temarios (PDF) a bloques para Memo.
import pdfplumber, re, json, sys

B, I, C = '\u0001', '\u0002', '\u0003'   # marcas: negrita, cursiva, código
def col(o): return tuple(round(x, 2) for x in (o.get('non_stroking_color') or ()))
def estilo(w):
    f = w['fontname']
    if 'Mono' in f: return 'c'
    b = 'Bold' in f
    i = 'Oblique' in f or 'Italic' in f
    return ('b' if b else '') + ('i' if i else '')

def lineas(words, tol=2.5):
    ws = sorted(words, key=lambda w: (round(w['top']), w['x0']))
    out = []
    for w in ws:
        if out and abs(out[-1][0]['top'] - w['top']) <= tol:
            out[-1].append(w)
        else:
            out.append([w])
    return [sorted(l, key=lambda w: w['x0']) for l in out]

def marca(ws, gap_sep=None):
    """Texto con marcas de estilo de una lista de palabras en una línea."""
    s, cur = '', ''
    prev = None
    for w in ws:
        e = estilo(w)
        if prev is not None:
            hueco = w['x0'] - prev['x1']
            esp = ' ' if hueco > 0.8 else ''
        else:
            esp = ''
        if e != cur:
            # cerrar estilos
            cierra = ''.join({'b': B, 'i': I, 'c': C}[k] for k in cur if k not in e)
            abre = ''.join({'b': B, 'i': I, 'c': C}[k] for k in e if k not in cur)
            s += cierra + esp + abre
            cur = e
        else:
            s += esp
        s += '→' if w['fontname'] == 'Symbol' else w['text']
        prev = w
    s += ''.join({'b': B, 'i': I, 'c': C}[k] for k in cur)
    return s

def limpia(s):
    s = s.replace('(cid:127)', '•')
    for m in (B, I, C):
        s = s.replace(m + m, '')
        s = s.replace(m + ' ' + m, ' ')
    s = re.sub(C + r' ([.,;:)\]»"])', C + r'\1', s)
    s = re.sub(r'([(\[«"]) ' + C, r'\1' + C, s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def celdas(line, cols):
    out = [[] for _ in cols]
    for w in line:
        k = 0
        for j, x in enumerate(cols):
            if w['x0'] >= x - 3: k = j
        out[k].append(w)
    return out

LISTA = re.compile(r'^(•|\(cid:127\)|◆|♦|[a-zA-Z]\)|\d+\.|\d+\)|[A-D]\))\s')

def flujo(lines, base_size):
    """Líneas de texto libre → bloques p / h / li."""
    bloques = []
    prev = None
    prev_h = None
    for l in lines:
        txt = limpia(marca(l))
        plano = re.sub('[\u0001-\u0003]', '', txt)
        if not plano: continue
        size = max(w['size'] for w in l)
        bold = all('Bold' in w['fontname'] for w in l)
        top = l[0]['top']; x0 = l[0]['x0']
        if bold and size >= base_size + 0.4 and len(plano) < 60:
            if bloques and bloques[-1]['t'] == 'h' and prev_h and top - prev_h < size * 1.6:
                bloques[-1]['x'] += ' ' + plano
            else:
                bloques.append({'t': 'h', 'x': plano})
            prev = None; prev_h = max(w['bottom'] for w in l); continue
        esLista = bool(LISTA.match(plano))
        etiqueta = bool(re.match('^' + B + r'[^\u0001]{1,25}:', txt)) and l[0]['x0'] <= (prev or {'x0': 1e9})['x0'] + 1
        if (prev and not esLista and not etiqueta and top - prev['bottom'] < size * 0.9
                and (x0 >= prev['x0'] - 2 or bloques[-1]['t'] == 'li') and bloques and bloques[-1]['t'] in ('p', 'li')):
            bloques[-1]['x'] = limpia(bloques[-1]['x'] + ' ' + txt)
        else:
            bloques.append({'t': 'li' if esLista else 'p', 'x': txt})
            prev_x0 = x0
        prev = {'bottom': max(w['bottom'] for w in l), 'x0': x0 if not esLista else x0 + 6}
    return bloques

def codigo(lines, left):
    out = []
    for l in lines:
        cw = l[0]['size'] * 0.602
        ind = max(0, int(round((l[0]['x0'] - left) / cw)))
        s = ''
        x = l[0]['x0']
        for w in l:
            n = max(1 if s else 0, int(round((w['x0'] - x) / cw))) if s else 0
            s += ' ' * n + w['text']
            x = w['x1']
        out.append(ind, ) if False else out.append((ind, s))
    m = min(i for i, _ in out) if out else 0
    return '\n'.join(' ' * (i - m) + s for i, s in out)

def pagina(pg, tipo):
    H = pg.height
    words = pg.extract_words(extra_attrs=['fontname', 'size'], x_tolerance=1.2)
    regiones = []   # (top, bottom, x0, x1, kind, extra)
    rects = pg.rects
    if tipo == 'de':
        words = [w for w in words if w['size'] > 8.2 or w['top'] < H - 45]
        ys = sorted(set(round(l['top'], 1) for l in pg.lines if l['width'] > 100))
        grises = [r for r in rects if col(r) == (0.95, 0.96, 0.96) and r['height'] > 8]
        heads = [r for r in grises if any(abs(y - r['bottom']) < 1.5 for y in ys)]
        for r in grises:
            if r in heads: continue
            regiones.append((r['top'], r['bottom'], r['x0'], r['x1'], 'nota', None))
        for h in sorted(heads, key=lambda r: r['top']):
            filas = [h['top'], h['bottom']]
            sig = [r['top'] for r in heads if r['top'] > h['top']]
            lim = min(sig) if sig else 1e9
            for y in ys:
                if y > filas[-1] + 1 and y < lim and y - filas[-1] < 75:
                    filas.append(y)
            regiones.append((filas[0], filas[-1], h['x0'], h['x1'], 'tabla', filas))
        # dibujos (cajitas de colores, p. ej. página 60): se tratan como texto normal
    else:
        words = [w for w in words if w['top'] < H - 20]
        def flt(o):
            if o['object_type'] == 'rect':
                c = col(o)
                if c == (1.0, 1.0, 1.0): return False
                if c in [(0.96, 0.96, 0.97), (1.0, 0.97, 0.9), (0.04, 0.31, 0.54), (0.88, 0.63, 0.0), (0.79, 0.84, 0.9)]: return False
            return True
        for t in pg.filter(flt).find_tables():
            x0, top, x1, bot = t.bbox
            if len(t.rows) < 2 or len(t.columns) < 2: continue
            cab = [r for r in rects if col(r) == (0.91, 0.93, 0.96) and r['height'] > 6 and abs(r['top'] - top) < 2 and r['x0'] >= x0 - 2 and r['x1'] <= x1 + 2]
            cols = sorted(set(round(r['x0']) for r in cab)) or [c.bbox[0] for c in t.columns]
            ys = sorted(set(round(r['top'], 1) for r in rects if col(r) == (0.8, 0.8, 0.8) and r['height'] < 2 and top - 2 <= r['top'] <= bot + 2))
            filas = []
            for y in ys + [round(bot, 1)]:
                if not filas or y - filas[-1] > 2: filas.append(y)
            if filas[0] > top + 2: filas.insert(0, top)
            regiones.append((top, bot, x0, x1, 'tabla', filas, cols))
        for r in rects:
            c = col(r)
            if r['height'] < 6 or r['width'] < 100: continue
            if c == (0.96, 0.96, 0.97): regiones.append((r['top'], r['bottom'], r['x0'], r['x1'], 'codigo', None))
            if c == (1.0, 0.97, 0.9): regiones.append((r['top'], r['bottom'], r['x0'], r['x1'], 'aviso', None))
    if tipo == 'de' and len(pg.curves) > 3:
        t0 = min(c['top'] for c in pg.curves) - 3
        b0 = max(c['bottom'] for c in pg.curves)
        lab = [w for w in words if b0 - 2 < w['top'] < b0 + 16]
        b1 = max([w['bottom'] for w in lab] + [b0]) + 4
        regiones.append((t0, b1, 0, pg.width, 'img', (t0, b1)))
    regiones.sort(key=lambda r: r[0])
    usadas = set()
    items = []  # (top, bloque)
    for reg in regiones:
        top, bot, x0, x1, kind = reg[:5]
        dentro = [w for w in words if id(w) not in usadas and w['top'] >= top - 2 and w['bottom'] <= bot + 2 and w['x0'] >= x0 - 2 and w['x1'] <= x1 + 2]
        if not dentro and kind != 'img': continue
        for w in dentro: usadas.add(id(w))
        if kind == 'img':
            items.append((top, {'t': 'img', 'pag': pg.page_number, 'y0': reg[5][0], 'y1': reg[5][1]}))
        elif kind == 'tabla':
            filas = reg[5]
            bandas = []
            for a, b in zip(filas, filas[1:]):
                bw = [w for w in dentro if w['top'] >= a - 1 and w['bottom'] <= b + 1.5 and (w['top'] + w['bottom']) / 2 < b]
                if bw: bandas.append(bw)
            if tipo == 'de':
                # columnas: borde izquierdo + inicios de celda de la cabecera
                cab = lineas(bandas[0])[0] if bandas else []
                cols = [x0]
                prev = None
                for w in cab:
                    if prev is None or w['x0'] - prev['x1'] > 9:
                        if w['x0'] - x0 > 12: cols.append(w['x0'])
                    prev = w
                # si la cabecera tiene menos columnas, mirar las filas
                if len(cols) < 2:
                    cols = [x0]
            else:
                cols = reg[6]
            rows = []
            for bw in bandas:
                cs = celdas(sorted(bw, key=lambda w: (round(w['top']), w['x0'])), cols)
                rows.append([limpia(' '.join(marca(l) for l in lineas(c))) for c in cs])
            # quitar columnas vacías del todo
            keep = [j for j in range(len(cols)) if any(r[j] for r in rows)]
            rows = [[r[j] for j in keep] for r in rows]
            if tipo == 'de' and rows and not rows[0][0]:
                pass
            items.append((top, {'t': 'tabla', 'filas': rows}))
        elif kind == 'codigo':
            items.append((top, {'t': 'codigo', 'x': codigo(lineas(dentro), x0 + 6)}))
        elif kind in ('aviso', 'nota'):
            ls = lineas(dentro)
            et = None
            if kind == 'nota':
                # etiqueta a la izquierda (p. ej. «Examen»)
                xs = sorted(set(round(w['x0']) for w in dentro))
                l0 = ls[0]
                if len(l0) > 1 and l0[1]['x0'] - l0[0]['x1'] > 20:
                    et = l0[0]['text']
                    for l in ls:
                        if l and l[0] is l0[0]: l.pop(0)
            ls = [l for l in ls if l]
            sub = flujo(ls, 99)
            # en avisos, cada «Etiqueta:» en negrita empieza párrafo
            items.append((top, {'t': kind, 'et': et, 'b': sub}))
    resto = [w for w in words if id(w) not in usadas]
    ls = lineas(resto)
    if tipo == 'db':
        for l in ls:
            t0 = min(w['top'] for w in l); b0 = max(w['bottom'] for w in l)
            if any(c['x1'] < l[0]['x0'] - 2 and c['top'] >= t0 - 3 and c['bottom'] <= b0 + 3 and c['width'] < 8 for c in pg.curves):
                l.insert(0, {'text': '•', 'x0': l[0]['x0'] - 6, 'x1': l[0]['x0'] - 3, 'top': l[0]['top'], 'bottom': l[0]['bottom'], 'fontname': 'x', 'size': l[0]['size']})
    # agrupar líneas de flujo entre regiones, en orden
    trozos = []
    for l in ls:
        trozos.append((l[0]['top'], l))
    # mezclar
    allitems = items + [(t, ('L', l)) for t, l in trozos]
    allitems.sort(key=lambda x: x[0])
    return allitems

def construye(pdf, tipo, base):
    pags = {}
    for i, pg in enumerate(pdf.pages):
        pags[i + 1] = pagina(pg, tipo)
    return pags

def a_bloques(items, base):
    out = []
    buf = []
    def vacia():
        if buf: out.extend(flujo(buf, base)); buf.clear()
    for t, it in items:
        if isinstance(it, tuple) and it[0] == 'L':
            buf.append(it[1])
        else:
            vacia(); out.append(it)
    vacia()
    return out

if __name__ == '__main__':
    tipo, ruta, desde, hasta = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    pdf = pdfplumber.open(ruta)
    for p in range(desde, hasta + 1):
        it = pagina(pdf.pages[p - 1], tipo)
        bl = a_bloques(it, 10.5 if tipo == 'de' else 7.5)
        print('=== pág', p)
        for b in bl: print(json.dumps(b, ensure_ascii=False).replace('\\u0001', '**').replace('\\u0002', '_').replace('\\u0003', '`'))
