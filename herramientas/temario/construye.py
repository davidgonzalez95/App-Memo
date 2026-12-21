import sys, re, json, subprocess
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import pdfplumber
from extrae import pagina, a_bloques

MESES = {'ene':1,'feb':2,'mar':3,'abr':4,'may':5,'jun':6,'jul':7,'ago':8,'sep':9,'oct':10,'nov':11,'dic':12}

def indice_de(ruta):
    txt = subprocess.run(['pdftotext', '-layout', '-f', '1', '-l', '2', ruta, '-'], capture_output=True, text=True).stdout
    out = []
    for l in txt.splitlines():
        m = re.match(r'^\s*(Lun|Mar|Mié|Jue|Vie|Sáb|Dom)\s+(\d+)/(\d+)\s+(.+?)\s+(\d+)\s*$', l)
        if m: out.append((2026, int(m.group(3)), int(m.group(2)), int(m.group(5))))
    return out

def indice_db(ruta):
    txt = subprocess.run(['pdftotext', '-layout', '-f', '1', '-l', '7', ruta, '-'], capture_output=True, text=True).stdout
    out = []
    for l in txt.splitlines():
        m = re.match(r'^\s*S(\d)\s+(?:día\s+(\d+)|práct\.)\s+(.+?)\s+(\d+)\s*$', l)
        if m:
            # S1 y S2 no tienen fecha: id «s1-01», «s1-p1»…, en orden, antes del primer día con fecha
            sec = int(m.group(1))
            n = sum(1 for x in out if x[0] == 's%d' % sec)
            out.append(('s%d' % sec, m.group(2), n + 1, int(m.group(4))))
            continue
        m = re.match(r'^\s*(\d+)\s+(oct|nov|dic|ene|feb)\s+(.+?)\s+(\d+)\s*$', l)
        if m:
            mes = MESES[m.group(2)]
            # el temario pasa de diciembre a enero: enero y febrero son del año siguiente
            out.append((2027 if mes <= 2 else 2026, mes, int(m.group(1)), int(m.group(4))))
    return out

def parte(titulo, tipo):
    if tipo == 'db':
        m = re.match(r'^(\d+\.\d+)\s+(.*)$', titulo)
        if m: return m.group(1), m.group(2)
        if titulo.startswith('Práctica'): return 'Práctica', titulo
        return '', titulo
    p = titulo.rsplit(' · ', 1)
    return (p[0], p[1]) if len(p) == 2 else ('', titulo)

def main(tipo, ruta, salida, nombre):
    pdf = pdfplumber.open(ruta)
    idx = indice_de(ruta) if tipo == 'de' else indice_db(ruta)
    base = 10.5 if tipo == 'de' else 7.5
    dias = []
    for k, (a, mes, d, p0) in enumerate(idx):
        p1 = idx[k + 1][3] - 1 if k + 1 < len(idx) else len(pdf.pages)
        bl = []
        for p in range(p0, p1 + 1):
            bl += a_bloques(pagina(pdf.pages[p - 1], tipo), base)
        assert bl[0]['t'] == 'h', (p0, bl[0])
        titulo = bl.pop(0)['x']
        sub = ''
        if tipo == 'de' and bl and bl[0]['t'] == 'p' and re.search(r'minutos?$', bl[0]['x']):
            sub = bl.pop(0)['x']
        if tipo == 'db':
            # «Viernes · 2.10 Arrays…»: el día de la semana va aparte
            dsem, titulo = titulo.split(' · ', 1) if ' · ' in titulo else ('', titulo)
            sub = dsem
            if bl and bl[0]['t'] == 'p' and re.match(r'^\d+ min', bl[0]['x']):
                sub = (sub + ' · ' if sub else '') + bl.pop(0)['x']
        sol = []
        for i, b in enumerate(bl):
            if b['t'] == 'h' and b['x'] == 'Soluciones':
                sol = bl[i + 1:]; bl = bl[:i]; break
        if tipo == 'db':
            for i, b in enumerate(bl):
                if b['t'] == 'aviso' and b['b'] and re.sub('[\u0001-\u0003]', '', b['b'][0]['x']).startswith('Respuestas'):
                    sol = [b] + bl[i + 1:]; bl = bl[:i]; break
        g, t = parte(titulo, tipo)
        if isinstance(a, str):
            # sin fecha: «s1-01» (día 1 de la S1) o «s1-p09» (práctica, en su sitio)
            f = '%s-%s%02d' % (a, '' if mes else 'p', d)
            dias.append({'f': f, 'sf': 1, 'g': g, 't': t, 's': sub, 'b': bl, 'sol': sol})
        else:
            dias.append({'f': '%04d-%02d-%02d' % (a, mes, d), 'g': g, 't': t, 's': sub, 'b': bl, 'sol': sol})
    fechas_seguidas(dias)
    import extra
    dias = extra.junta(tipo, dias)
    json.dump({'id': tipo, 'nombre': nombre, 'dias': dias}, open(salida, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(salida, len(dias))

DSEM = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']

def fechas_seguidas(dias):
    """Los días sin fecha (S1 y S2 de Databricks) van seguidos, uno por día, hasta la víspera
    del primer día con fecha (decisión de David: del 10 oct al 5 nov)."""
    import datetime
    sin = [x for x in dias if x.get('sf')]
    con = [x for x in dias if not x.get('sf')]
    if not sin or not con:
        return
    primero = datetime.date(*map(int, con[0]['f'].split('-')))
    for i, x in enumerate(sin):
        dt = primero - datetime.timedelta(days=len(sin) - i)
        x['f'] = dt.isoformat()
        x.pop('sf')
        resto = re.sub(r'^Día \d+\s*(· )?', '', x['s'])
        x['s'] = DSEM[dt.weekday()] + (' · ' + resto if resto else '')

if __name__ == '__main__':
    main(*sys.argv[1:])
