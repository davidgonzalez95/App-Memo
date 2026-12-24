# Goethe B2 Hören, prácticas por Teil (20 de cada). Los textos están en hoeren_textos/b2_t1.txt … b2_t4.txt
from hoeren_txt import practicas
_RADIO="Sie hören eine Diskussion im Radio. Sie hören den Text einmal. Wer sagt was? Die Gäste sind %s und %s."
PRACTICAS=(
 practicas("B2",1,10,lambda d:"Sie hören fünf Texte. Sie hören jeden Text einmal. Zu jedem Text lösen Sie zwei Aufgaben. Wählen Sie bei jeder Aufgabe die richtige Lösung.",
   "Text %d",1,"r?",trozos=5)+
 practicas("B2",2,10,lambda d:"Sie hören im Radio ein Interview. Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
   "Interview",2,"?"*6)+
 practicas("B2",3,8,lambda d:_RADIO%(d[1]+("," if "," in d[1] else ""),d[2]),
   "Diskussion",1,"1"*6,quienes=lambda d:[d[0],d[1].split(",")[0],d[2].split(",")[0]])+
 practicas("B2",4,12,lambda d:"Sie hören einen Vortrag. Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
   "Vortrag",2,"?"*8))
