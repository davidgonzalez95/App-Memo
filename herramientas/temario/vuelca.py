import json,sys
for f in ['temario_de.json','temario_db.json']:
    d=json.load(open((sys.argv[1] if len(sys.argv) > 1 else 'res/raw') + '/'+f))
    out=open((sys.argv[1] if len(sys.argv) > 1 else 'res/raw') + '/'+f+'.txt','w')
    for x in d['dias']:
        out.write('\n##### %s | %s | %s | %s\n'%(x['f'],x['g'],x['t'],x['s']))
        def w(bl,ind=''):
            for b in bl:
                if b['t']=='tabla':
                    for r in b['filas']: out.write(ind+'  | '+' | '.join(r)+'\n')
                elif b['t'] in('aviso','nota'):
                    out.write(ind+'[%s %s]\n'%(b['t'],b.get('et'))); w(b['b'],ind+'    ')
                elif b['t']=='img': out.write(ind+'IMG\n')
                else: out.write(ind+b['t']+': '+b['x']+'\n')
        w(x['b'])
        if x['sol']: out.write('  -- SOL --\n'); w(x['sol'],'  ')
    out.close()
