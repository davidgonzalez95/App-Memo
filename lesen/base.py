# Ayudas para escribir los Modellsätze de Lesen de forma compacta.
# Cada función devuelve exactamente la misma estructura que usa res/raw/examenes.json.
RF=["Richtig","Falsch"]
def it(p,o,c,exp=""): return {"p":p,"o":o,"c":c,"exp":exp}
def rf(p,v,exp=""): return it(p,RF,0 if v else 1,exp)
def abc(p,o,c,exp=""): return it(p,o,"abcdefghijklm".index(c) if isinstance(c,str) else c,exp)
def modelo(examen,nivel,n,minutos,teile):
    return {"id":"%s-%s-lesen-%d"%(examen,nivel.lower(),n),"examen":examen,"nivel":nivel,"modulo":"lesen",
            "titulo":"Modellsatz %d"%n,"minutos":minutos,"teile":teile}
def teil(titulo,consigna,items,texto=None,beispiel=None):
    t={"titulo":titulo,"consigna":consigna}
    if texto: t["texto"]=texto
    if beispiel: t["beispiel"]=beispiel
    t["items"]=items
    return t
def letras(s): return list(s)
def zuordnen(p,opciones,correcta,exp=""):
    """Item de emparejar: opciones es una cadena de letras ('bcdefX'), correcta una letra."""
    o=list(opciones); return it(p,o,o.index(correcta),exp)
import random as _random
def ab(p,a,b,c,exp,semilla):
    """Item a/b con el orden barajado de forma fija, para que la correcta no sea siempre la a.
    En la explicación, «La a/La b» se ajusta si se intercambian."""
    o=[a,b]; k="ab".index(c)
    if _random.Random(semilla).random()<0.5:
        o=[b,a]; k=1-k
        exp=exp.replace("La a ","La §").replace("La b ","La a ").replace("La §","La b ")
    return it(p,o,k,exp)

def baraja(p,o,c,exp,semilla):
    """Opción múltiple con el orden de las opciones barajado de forma fija.
    Las explicaciones no deben nombrar letras (a/b/c): se refieren a las opciones por su contenido."""
    k=o[c]; n=o[:]; _random.Random(semilla).shuffle(n)
    return it(p,n,n.index(k),exp)
