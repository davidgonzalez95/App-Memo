# Lee las prácticas de Hören B2/C1 escritas en hoeren_textos/<nivel>_t<N>.txt y las convierte en Teile.
#   ## k [| datos]     empieza la práctica k (datos: moderador e invitados, o tema del audio)
#   @                  empieza un audio; debajo, el guion («F1: …», una línea sin prefijo sigue el mismo hablante)
#   r/f frase # exp    Richtig / Falsch          ? frase | correcta | mala | mala # exp
#   s/n/k frase # exp  Stimmt / Stimmt nicht / Dazu wird nichts gesagt («keine Angabe»)
#   1/2/3 frase # exp  quién lo dice o de qué libro es          b frase   ejemplo resuelto (opción 1)
import os, re
from pbase import *
_T=os.path.join(os.path.dirname(os.path.abspath(__file__)),"hoeren_textos")

def lee(nombre):
    """-> lista de (datos, ejemplo, [(guion, [(tipo, frase, opciones, exp)])])"""
    out=[]
    for n,l in enumerate(open(os.path.join(_T,nombre+".txt"),encoding="utf-8"),1):
        l=l.strip(); donde="%s:%d"%(nombre,n)
        if not l: continue
        if l.startswith("## "):
            d=[x.strip() for x in l[3:].split("|")]
            assert int(d[0])==len(out)+1,donde
            out.append([d[1:],None,[]]); continue
        if l=="@": out[-1][2].append([[],[]]); continue
        m=re.match(r"^([rfsnkb123?]) (.*)$",l)
        if not m:
            assert not out[-1][2][-1][1],donde   # el guion va antes que las preguntas
            out[-1][2][-1][0].append(l); continue
        t,resto=m.groups()
        if t=="b": out[-1][1]=resto; continue
        frase,_,exp=resto.partition(" # ")
        assert exp,donde
        o=[x.strip() for x in frase.split("|")]
        assert len(o)==(4 if t=="?" else 1) and len(set(o))==len(o) and all(o),donde
        out[-1][2][-1][1].append((t,o[0],o[1:],exp.strip()))
    assert len(out)==20,nombre
    return [(d,b,[("\n".join(g),q) for g,q in s]) for d,b,s in out]

def item(q,quienes=None,audio=None):
    t,p,o,exp=q
    if t=="?": return H.Q(p,o,0,exp,audio)
    if t in "rf": return H.rf(p,t,exp,audio)
    if t in "snk": return H.Q(p,["Stimmt","Stimmt nicht","Dazu wird nichts gesagt"],"snk".index(t),exp,audio)
    return H.Q(p,list(quienes),int(t)-1,exp,audio)

def practicas(nivel,N,minutos,consigna,titulo,veces,tipos,quienes=None,trozos=1):
    """tipos: letras esperadas en cada audio («r?» = una R/F y una a/b/c; «s» = Stimmt/Stimmt nicht/nada; «1» = asociar). titulo: del audio."""
    out=[]
    for k,(datos,bei,seg) in enumerate(lee("%s_t%d"%(nivel.lower(),N)),1):
        base="g%st%dp%d"%(nivel.lower(),N,k); donde=(base,)
        assert len(seg)==trozos,donde
        op=quienes(datos) if quienes else None
        items=[];extra={}
        for i,(g,qs) in enumerate(seg,1):
            pat="".join("1" if q[0] in "123" else "r" if q[0] in "rf" else "s" if q[0] in "snk" else "?" for q in qs)
            assert pat==tipos,(donde,i,pat)
            au=H.A(base+("-%d"%i if trozos>1 else ""),veces,g,titulo%i if "%" in titulo else titulo)
            if trozos>1: items+=[item(q,op,au if j==0 else None) for j,q in enumerate(qs)]
            else: extra["audio"]=au; items=[item(q,op) for q in qs]
        if op:
            assert bei and {q[0] for q in seg[0][1]}=={"1","2","3"},donde
            extra["beispiel"]={"p":bei,"o":op,"c":0,"exp":""}
        out.append(P("goethe",nivel,"hoeren",N,k,minutos,H.TEIL("Teil %d"%N,consigna(datos),items,**extra)))
    return out
