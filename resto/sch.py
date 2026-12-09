import os
# Ayudas para los Modellsätze de Schreiben (misma estructura que los sets de Schreiben de examenes.json).
def F(p,r,exp=""):
    """Campo libre del formulario: r = respuestas aceptadas."""
    return {"p":p,"o":[],"r":r,"c":0,"exp":exp}
def C(p,o,c,exp=""):
    """Campo de marcar del formulario."""
    return {"p":p,"o":o,"c":c,"exp":exp}
def FORM(titulo,consigna,texto,beispiel,items):
    assert len(items)==5
    t={"titulo":titulo,"consigna":consigna,"texto":texto,"beispiel":{"p":beispiel[0],"o":[],"r":[beispiel[1]],"c":0}}
    t["items"]=items; return t
def ESC(titulo,consigna,puntos,palabras,modelo,revision,texto=None):
    n=len(modelo.split())
    if os.environ.get("CUENTA") and not palabras[0]<=n<=palabras[1]+10: print("LONGITUD",titulo,n,palabras,modelo[:60].replace("\n"," "))
    else: assert palabras[0]<=n<=palabras[1]+10,(titulo,consigna[:40],n,palabras)
    t={"titulo":titulo,"consigna":consigna}
    if texto: t["texto"]=texto
    t["escribir"]={"puntos":puntos,"palabras":palabras,"modelo":modelo,"revision":revision}
    return t
def SET(examen,nivel,n,minutos,teile,id=None,titulo=None):
    return {"id":id or "%s-%s-schreiben-%d"%(examen,nivel.lower(),n),"examen":examen,"nivel":nivel,"modulo":"schreiben",
            "titulo":titulo or "Modellsatz %d"%n,"minutos":minutos,"teile":teile}

REV_A1_DU=["Están los tres puntos","Saludo (Liebe/Lieber…,) y despedida (Viele Grüße)","Verbo en segunda posición; pregunta con el verbo delante","Unas 30 palabras"]
REV_A1_SIE=["Están los tres puntos","Saludo formal (Sehr geehrte/r…,) y despedida (Mit freundlichen Grüßen)","«Sie» en todo el texto (Ihnen, Ihr)","Verbo en segunda posición; pregunta con el verbo delante","Unas 30 palabras"]
REV_A2=["Están los tres puntos (y las dos cosas de un punto doble)","du o Sie en todo el texto, también dein/Ihr y dir/Ihnen","Saludo con coma y despedida que encaja con el registro","Verbo al final después de weil; justo detrás de deshalb","Número de palabras dentro del rango"]
REV_TA2=["Anrede y saludo","Tres de los cuatro puntos","du o Sie en todo el texto","denn / weil / deshalb bien usados","Unas 40 palabras"]
