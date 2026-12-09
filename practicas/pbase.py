# Prácticas por Teil: cada set es un solo Teil con el formato del examen real, con contenido propio
# (distinto de los Modellsätze). En examenes.json llevan "practica": true y "teil": N; Examen.de() no las lista.
import sys, os
_D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(_D,"..","lesen")); sys.path.insert(0,os.path.join(_D,"..","resto"))
import base as L   # ayudas de Lesen: L.rf(p,v,exp), L.ab(...), L.teil(...), L.it(...)
import hor as H    # ayudas de Hören: H.A, H.Q, H.rf, H.TEIL

def P(examen,nivel,modulo,N,k,minutos,teil):
    s={"id":"%s-%s-%s-t%d-p%d"%(examen,nivel.lower(),modulo,N,k),"examen":examen,"nivel":nivel,"modulo":modulo,
       "titulo":"Teil %d · Übung %d"%(N,k),"minutos":minutos,"practica":True,"teil":N,"teile":[teil]}
    return s
