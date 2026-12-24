import json, sys, os
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,D)
exec(open(D+'/goethe_a2.py').read())
exec(open(D+'/goethe_b1.py').read())
exec(open(D+'/goethe_a1.py').read())
exec(open(D+'/goethe_b2.py').read())
exec(open(D+'/goethe_c1.py').read())
exec(open(D+'/telc_b1.py').read())
exec(open(D+'/telc_resto.py').read())
exec(open(D+'/contenido.py').read().split("json.dump(")[0])  # carga ej (telc B1 antiguo)
def conv_lineas(audio):
    out=[];pend=None
    for s in audio:
        if s.endswith('.') and s[:-1].isdigit(): continue
        if s.startswith("M:"): out.append(["M1",s[2:].strip()])
        elif s.startswith("F:"): out.append(["F1",s[2:].strip()])
        else: out.append(["N1",s])
    return out
def tit(e): return e["titulo"].split(" · ")[0] if " · " in e["titulo"] else e["titulo"]
telc=[]
def it2(q): return {"p":q["p"],"o":q["o"],"c":q["c"],"exp":""}
mods={"lesen":"Lesen","sprach":"Sprachbausteine","hoeren":"Hören"}
for m in ["lesen","sprach","hoeren"]:
    teile=[]
    for e in [x for x in ej if x["parte"]==m]:
        t={"titulo":tit(e),"consigna":e["consigna"],"items":[it2(q) for q in e["preguntas"]]}
        if e.get("texto"): t["texto"]=e["texto"]
        if e.get("audio"): t["audio"]={"id":e["id"],"veces":2 if m=="hoeren" and "2" in e["id"][-1] else 1,"lineas":conv_lineas(e["audio"])}
        teile.append(t)
    telc.append({"id":"telc-b1-"+m+"-1","examen":"telc","nivel":"B1","modulo":m,"titulo":"Modellsatz 1","minutos":{"lesen":90,"sprach":90,"hoeren":30}[m],"teile":teile})
REV_B1=["Anrede y despedida formales (Sehr geehrte… / Mit freundlichen Grüßen)","He respondido a los cuatro puntos","Uso siempre «Sie» (Ihnen, Ihr…)","Verbo al final en las subordinadas (weil, dass, ob, wenn)","Párrafos y conectores (außerdem, deshalb, leider)","Unas 150 palabras"]
for k,e in enumerate([x for x in ej if x["parte"]=="schreiben"]):
    telc.append({"id":"telc-b1-schreiben-%d"%(k+1),"examen":"telc","nivel":"B1","modulo":"schreiben","titulo":"Aufgabe "+"AB"[k],"minutos":30,"teile":[
      {"titulo":tit(e),"consigna":e["consigna"],"escribir":{"puntos":e["puntos"],"palabras":[130,170],"modelo":e["modelo"],"revision":REV_B1}}]})

def M(id,nombre,sub,min): return {"id":id,"nombre":nombre,"sub":sub,"minutos":min}
examenes=[
 {"id":"goethe","nombre":"Goethe-Zertifikat","aprobado":60,"niveles":{
  "A1":{"modulos":[M("lesen","Lesen","3 Teile · 15 Aufgaben",25),M("hoeren","Hören","3 Teile · 15 Aufgaben",20),M("schreiben","Schreiben","Formular y mensaje de unas 30 palabras",20)]},
  "A2":{"modulos":[M("lesen","Lesen","4 Teile · 20 Aufgaben",30),M("hoeren","Hören","4 Teile · 20 Aufgaben",30),M("schreiben","Schreiben","SMS (20–30) y correo (30–40 palabras)",30)]},
  "B1":{"modulos":[M("lesen","Lesen","5 Teile · 30 Aufgaben",65),M("hoeren","Hören","4 Teile · 30 Aufgaben",40),M("schreiben","Schreiben","3 Aufgaben · 80, 80 y 40 palabras",60)]},
  "B2":{"modulos":[M("lesen","Lesen","5 Teile · 30 Aufgaben",65),M("hoeren","Hören","4 Teile · 30 Aufgaben",40),M("schreiben","Schreiben","Foro (150) y mensaje formal (100 palabras)",75)]},
  "C1":{"modulos":[M("lesen","Lesen","Artículos de prensa",65),M("hoeren","Hören","Podcast, entrevista, debate y conferencia",40),M("schreiben","Schreiben","Foro y mensaje formal",75)]}}},
 {"id":"telc","nombre":"telc Deutsch","aprobado":60,"niveles":{
  "A1":{"modulos":[M("hoeren","Hören","3 Teile · 15 Aufgaben",20),M("lesen","Lesen","3 Teile · 15 Aufgaben",25),M("schreiben","Schreiben","Formular y mensaje corto",20)]},
  "A2":{"modulos":[M("hoeren","Hören","3 Teile · 15 Aufgaben",20),M("lesen","Lesen","3 Teile · 15 Aufgaben",30),M("schreiben","Schreiben","Formular y mensaje de unas 40 palabras",20)]},
  "B2":{"modulos":[M("lesen","Leseverstehen","3 Teile · 20 Aufgaben",60),M("sprach","Sprachbausteine","2 Teile · 20 Aufgaben",30),M("hoeren","Hörverstehen","3 Teile · 20 Aufgaben",20),M("schreiben","Schriftlicher Ausdruck","Una carta de dos a elegir · mín. 150 palabras",30)]},
  "C1":{"modulos":[M("lesen","Leseverstehen","3 Teile · 24 Aufgaben",60),M("sprach","Sprachbausteine","22 Aufgaben",30),M("hoeren","Hörverstehen","3 Teile · 28 Aufgaben",40),M("schreiben","Schriftlicher Ausdruck","Erörterung de unas 350 palabras",70)]},
  "B1":{"modulos":[M("lesen","Leseverstehen","3 Teile · 20 Aufgaben",60),M("sprach","Sprachbausteine","2 Teile · 20 Aufgaben",30),M("hoeren","Hörverstehen","3 Teile · 20 Aufgaben",30),M("schreiben","Schriftlicher Ausdruck","Una carta de dos a elegir",30)]}}}]
telc=[telc_lesen,telc_sprach,telc_hoeren]+[x for x in telc if x['modulo']=='schreiben']
sets=SETS_A1+SETS+SETS_B1+SETS_B2+SETS_C1+telc+TELC_RESTO
sys.path.insert(0,D+'/lesen')
from todos import LESEN
sets=sets+[x for x in LESEN if x['id'] not in {s['id'] for s in sets}]
sys.path.insert(0,D+'/resto')
from resto_todos import RESTO
sets=sets+[x for x in RESTO if x['id'] not in {s['id'] for s in sets}]
sys.path.insert(0,D+'/practicas')
from todas import PRACTICAS
sets=sets+PRACTICAS

# Barajar opciones de texto (B1–C1) para que la correcta no caiga siempre en la misma letra.
import random as _r
_g=_r.Random(7)
_FIJAS=[["Richtig","Falsch"],["Ja","Nein"],["Stimmt","Stimmt nicht","Dazu wird nichts gesagt"],["Richtig","Falsch","Nicht im Text"]]
for _s in sets:
  if _s["nivel"] not in ("B1","B2","C1"): continue
  for _t in _s["teile"]:
    for _q in _t.get("items",[]):
      _o=_q.get("o") or []
      if len(_o)<3 or _o in _FIJAS or any(len(x)<=2 for x in _o) or _o[0].startswith(("Buch","Moderator")) or "Moderator" in _o or any(x.startswith("Buch") for x in _o): continue
      if _s["modulo"]=="lesen" and _t["titulo"]=="Teil 1" and _s["nivel"]=="C1": pass
      _ok=_o[_q["c"]]; _n=_o[:]; _g.shuffle(_n); _q["o"]=_n; _q["c"]=_n.index(_ok)
# Goethe C1 Hören Teil 1: las afirmaciones estaban en el orden de los libros (1, 1, 2, 2, 3, 3) y se acertaban sin escuchar.
for _s in sets:
  if (_s["examen"],_s["nivel"],_s["modulo"])!=("goethe","C1","hoeren") or _s.get("teil",1)!=1: continue
  _it=_s["teile"][0]["items"]; _m=_r.Random(_s["id"])
  while sum(a["c"]>b["c"] for a,b in zip(_it,_it[1:]))<2: _m.shuffle(_it)
json.dump({"examenes":examenes,"sets":sets},open(sys.argv[1] if len(sys.argv)>1 else D+'/res/raw/examenes.json','w'),ensure_ascii=False,indent=1)
print(len(sets),[s["id"] for s in sets])
