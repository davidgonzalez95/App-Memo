# Goethe C1 Hören, prácticas por Teil (20 de cada). Los textos están en hoeren_textos/c1_t1.txt … c1_t4.txt
from hoeren_txt import practicas
_LEER=" Lesen Sie jetzt die Aufgaben. Sie haben dazu %d Sekunden Zeit."
PRACTICAS=(
 practicas("C1",1,8,lambda d:"Sie hören einen Podcast über neue Bücher. Sie hören den Text einmal. Wählen Sie bei jeder Aufgabe, zu welchem Buch die Aussage passt."+_LEER%60,
   "Podcast",1,"1"*6,quienes=lambda d:["Buch 1","Buch 2","Buch 3"])+
 practicas("C1",2,15,lambda d:"Sie hören ein Interview mit "+d[0]+". Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung."+_LEER%60,
   "Interview",2,"s"*9)+
 practicas("C1",3,10,lambda d:"Sie hören ein Gespräch über "+d[0]+". Sie hören den Text in vier Abschnitten jeweils einmal. Wählen Sie bei jeder Aufgabe die richtige Lösung. Lesen Sie vor jedem Abschnitt die Aufgaben. Sie haben dazu 30 Sekunden Zeit.",
   "Abschnitt %d",1,"??",trozos=4)+
 practicas("C1",4,15,lambda d:"Sie hören einen Vortrag. Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung."+_LEER%90,
   "Vortrag",2,"?"*7))
