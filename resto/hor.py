# Ayudas para los Modellsätze de Hören (misma estructura que los Hören de examenes.json).
import re
VOCES=re.compile(r"^(F[1-3]|M[1-3]|N1):\s*(.*)$")
def G(guion):
    """Guion compacto -> lineas. Cada línea 'F1: texto'; una línea sin prefijo continúa el mismo hablante como nueva línea."""
    out=[];quien=None
    for l in guion.strip().split("\n"):
        l=l.strip()
        if not l: continue
        m=VOCES.match(l)
        if m: quien=m.group(1); out.append([quien,m.group(2)])
        else:
            assert quien,l; out.append([quien,l])
    return out
def A(id,veces,guion,titulo=None):
    return {"id":id,"veces":veces,"lineas":G(guion) if isinstance(guion,str) else guion,"titulo":titulo}
def Q(p,o,c,exp="",audio=None,img=False,r=None):
    q={"p":p,"o":o,"c":c,"exp":exp}
    if r is not None: q["o"]=[];q["c"]=0;q["r"]=r
    if img: q["img"]=True
    if audio: q["audio"]=audio
    assert r is not None or 0<=c<len(o),(p,o,c)
    return q
RF=["Richtig","Falsch"]; JN=["Ja","Nein"]
def rf(p,c,exp="",audio=None): return Q(p,RF,0 if c is True or c in ("r","R") else 1,exp,audio)
def jn(p,c,exp="",audio=None): return Q(p,JN,0 if c is True or c in ("j","J") else 1,exp,audio)
def TEIL(titulo,consigna,items,audio=None,**extra):
    t={"titulo":titulo,"consigna":consigna}
    t.update(extra)
    if audio: t["audio"]=audio
    t["items"]=items
    return t
def SET(examen,nivel,n,minutos,teile):
    s={"id":"%s-%s-hoeren-%d"%(examen,nivel.lower(),n),"examen":examen,"nivel":nivel,"modulo":"hoeren",
       "titulo":"Modellsatz %d"%n,"minutos":minutos,"teile":teile}
    ids=[]
    for t in teile:
        if "audio" in t: ids.append(t["audio"]["id"])
        for it in t["items"]:
            if "audio" in it: ids.append(it["audio"]["id"])
    assert len(ids)==len(set(ids)),s["id"]
    for i in ids: assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*",i),i
    return s
