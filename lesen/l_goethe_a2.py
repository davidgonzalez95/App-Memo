# Goethe-Zertifikat A2 · Lesen · Modellsätze 3–20 propios.
# Formato oficial (desde 2019): Teil 1 artículo de prensa (5 × a/b/c), Teil 2 directorio/Wegweiser (5 × a/b/c),
# Teil 3 correo (5 × a/b/c), Teil 4 seis personas y seis anuncios a–f (5 + ejemplo, una sin solución = X). 30 min.
# Las explicaciones nombran las opciones por su contenido porque el orden se baraja.
from base import *

def A2(n,t1,t2,t3,t4):
    (tit1,txt1),b1,i1=t1; (lugar,txt2),b2,i2=t2; txt3,b3,i3=t3; (quien,txt4),b4,i4=t4
    s=n*100
    ej=b4[1]; letras=[x for x in "abcdef" if x!=ej]+["X"]
    return modelo("goethe","A2",n,30,[
        teil("Teil 1","Sie lesen in einer Zeitung diesen Text. Wählen Sie für die Aufgaben 1 bis 5 die richtige Lösung a, b oder c.",
             [baraja(p,o,c,e,s+i) for i,(p,o,c,e) in enumerate(i1)],texto=tit1+"\n\n"+txt1,beispiel=it(b1[0],b1[1],0)),
        teil("Teil 2","Sie sind "+lugar+". Lesen Sie die Aufgaben 6 bis 10 und den Wegweiser. In welches Stockwerk gehen Sie? Wählen Sie die richtige Lösung a, b oder c.",
             [it(p,o,c,e) for p,o,c,e in i2],texto=txt2,beispiel=it(b2[0],b2[1],b2[2])),
        teil("Teil 3","Sie lesen eine E-Mail. Wählen Sie für die Aufgaben 11 bis 15 die richtige Lösung a, b oder c.",
             [baraja(p,o,c,e,s+50+i) for i,(p,o,c,e) in enumerate(i3)],texto=txt3,beispiel=it(b3[0],b3[1],0)),
        teil("Teil 4","Sechs Personen suchen im Internet "+quien+". Lesen Sie die Aufgaben 16 bis 20 und die Anzeigen a bis f. Welche Anzeige passt zu welcher Person? Für eine Aufgabe gibt es keine Lösung. Markieren Sie dann ein X. Die Anzeige aus dem Beispiel können Sie nicht mehr wählen.",
             [it(p,letras,letras.index(c),e) for p,c,e in i4],texto=txt4,beispiel=it(b4[0],[ej],0))])

A2_LESEN=[]
A2_LESEN+=[
A2(3,(("Kochen gegen das Alleinsein","""Jeden Donnerstag um 17 Uhr riecht es im Gemeindezentrum von Lindenau nach Zwiebeln und frischen Kräutern. Dann treffen sich hier zwölf Menschen zwischen 19 und 84 Jahren, um zusammen zu kochen. Die Idee kommt von Hannes Berger, einem pensionierten Koch. „Nach dem Tod meiner Frau habe ich fast nur noch Fertiggerichte gegessen, allein vor dem Fernseher. Irgendwann habe ich gedacht: Anderen geht es bestimmt genauso.“

Berger hängte einen Zettel im Supermarkt auf. Am ersten Abend kamen nur vier Leute, inzwischen gibt es eine Warteliste. Jeder bezahlt fünf Euro für die Zutaten, das Rezept bestimmt jede Woche ein anderer Teilnehmer. So hat die Gruppe schon persische Reisgerichte, polnische Piroggen und schwäbische Maultaschen gekocht.

Besonders freut sich Berger darüber, dass auch junge Leute kommen. Die Studentin Amira (22) wohnt erst seit einem Jahr in der Stadt. „Ich kannte hier niemanden. Jetzt treffe ich einige aus der Gruppe auch am Wochenende, zum Beispiel zum Spazierengehen.“

Nur der Platz ist ein Problem: Die Küche im Gemeindezentrum ist eng, mehr als zwölf Personen passen nicht hinein. Deshalb sucht Berger jetzt jemanden, der eine zweite Gruppe leiten möchte – am liebsten an einem anderen Tag in derselben Küche."""),
 ("Die Kochgruppe trifft sich …",["einmal pro Woche."]),
 [("Hannes Berger hatte die Idee, weil …",["er selbst nicht mehr gern allein gegessen hat.","er als Koch keine Arbeit mehr gefunden hat.","seine Frau gern gekocht hat."],0,"Tras morir su mujer comía solo platos preparados delante de la tele y pensó que a otros les pasaría lo mismo. Que ya no encuentre trabajo no se dice: está jubilado (pensioniert)."),
  ("Am ersten Abend …",["kamen weniger Leute als heute.","gab es schon eine Warteliste.","kamen zwölf Personen."],0,"Primero vinieron solo cuatro; la lista de espera llegó después."),
  ("Was die Gruppe kocht, …",["entscheidet jede Woche eine andere Person.","entscheidet Herr Berger.","steht auf einem Zettel im Supermarkt."],0,"«das Rezept bestimmt jede Woche ein anderer Teilnehmer». En el súper solo colgó el anuncio."),
  ("Amira …",["hat durch die Gruppe Freunde gefunden.","wohnt schon lange in Lindenau.","kocht nur am Wochenende."],0,"Ve a algunos del grupo también el fin de semana. Vive allí solo desde hace un año."),
  ("Herr Berger sucht jemanden, der …",["eine weitere Gruppe übernimmt.","eine größere Küche für die Gruppe hat.","beim Einkaufen hilft."],0,"Busca a alguien que dirija un segundo grupo, mejor en la misma cocina otro día; no busca otra cocina.")]),
 (("im Kaufhaus","""Kaufhaus Brenner · Wegweiser

4. OG   Restaurant mit Dachterrasse · Kundentoiletten · Wickelraum
3. OG   Haushalt (Geschirr, Töpfe, Bettwäsche) · Lampen · Geschenkverpackung
2. OG   Kindermode · Spielwaren · Schreibwaren und Schulbedarf
1. OG   Herrenmode · Sportbekleidung · Koffer und Taschen
EG      Kosmetik · Schmuck und Uhren · Zeitschriften · Kundenservice (Umtausch, Gutscheine)
UG      Lebensmittel · Getränke · Schlüsseldienst · Schuhreparatur"""),
 ("Sie brauchen einen neuen Topf.",["3. OG","2. OG","anderes Stockwerk"],0),
 [("Ihr Sohn kommt im September in die Schule und braucht Hefte und Stifte.",["1. OG","2. OG","anderes Stockwerk"],1,"Schreibwaren und Schulbedarf, 2. OG."),
  ("Sie möchten Ihrer Mutter einen Gutschein schenken.",["EG","3. OG","anderes Stockwerk"],0,"Gutscheine en el Kundenservice, planta baja. La 3.ª es la trampa de «Geschenkverpackung»: envolver, no vales."),
  ("Der Absatz von Ihrem Schuh ist kaputt.",["1. OG","EG","anderes Stockwerk"],2,"Schuhreparatur está en el UG, que no es ninguna de las dos plantas."),
  ("Sie fahren nächste Woche in Urlaub und brauchen etwas für Ihre Kleidung.",["1. OG","3. OG","anderes Stockwerk"],0,"Koffer und Taschen, 1. OG."),
  ("Sie wollen mit Ihrem Baby eine Pause machen und ihm eine frische Windel anziehen.",["2. OG","4. OG","anderes Stockwerk"],1,"Wickelraum (cambiador), 4. OG. La 2.ª es la trampa de la ropa infantil.")]),
 (("""Von: martina.voss@web.de · An: k.ender@gmx.de · Betreff: Samstag

Liebe Katrin,

vielen Dank für deine Einladung zum Grillen! Ich komme sehr gern, aber leider erst später: Am Samstagvormittag arbeite ich noch im Laden, und um 14 Uhr habe ich einen Termin beim Friseur, den ich schon vor Wochen gemacht habe. Ich bin also erst gegen 16 Uhr bei dir. Ist das in Ordnung?

Du hast gefragt, ob ich einen Salat mitbringen kann. Natürlich! Ich mache meinen Kartoffelsalat, den magst du doch so gern. Getränke bringt ja schon Jens mit, hast du geschrieben.

Eine Frage habe ich noch: Kann ich meine Nichte Lotta mitbringen? Sie ist zwölf und am Wochenende bei mir, weil ihre Eltern auf einer Hochzeit in Hamburg sind. Sie ist sehr ruhig, du wirst sie kaum bemerken. Wenn es dir nicht passt, sag es bitte ehrlich, dann frage ich meine Nachbarin.

Mit dem Auto kann ich leider nicht kommen, weil Peter es am Wochenende braucht. Ich nehme den Bus. Fährt die Linie 5 noch bis zu deiner Straße, oder muss ich an der Post umsteigen?

Bis Samstag!
Martina"""),
 ("Martina geht am Samstag …",["zu Katrin zum Grillen."]),
 [("Martina kommt später, weil sie …",["vorher arbeitet und dann zum Friseur geht.","den Termin beim Friseur vergessen hat.","bis 16 Uhr im Laden arbeitet."],0,"Trabaja por la mañana y a las 14 h tiene peluquería; llega hacia las 16 h. No trabaja hasta las 16."),
  ("Martina bringt …",["einen Kartoffelsalat mit.","Getränke mit.","einen selbst gebackenen Kuchen mit."],0,"Las bebidas las lleva Jens."),
  ("Lotta …",["verbringt das Wochenende bei ihrer Tante.","fährt mit ihren Eltern nach Hamburg.","ist Martinas Tochter."],0,"Es su sobrina y pasa el fin de semana con ella porque sus padres están en una boda."),
  ("Wenn Lotta nicht mitkommen darf, …",["bleibt sie bei Martinas Nachbarin.","kommt Martina nicht zum Grillen.","fährt sie zu ihren Eltern."],0,"«dann frage ich meine Nachbarin»."),
  ("Martina möchte wissen, …",["wie sie mit dem Bus zu Katrin kommt.","ob Peter sie mit dem Auto bringen kann.","wann der Bus an der Post abfährt."],0,"Pregunta si la línea 5 llega a la calle o si hay que hacer transbordo. El coche lo necesita Peter.")]),
 (("eine Wohnung oder ein Zimmer","""a  Zimmer in Studenten-WG
14 m², möbliert, 380 € warm. Wir sind drei Studentinnen und suchen eine Mitbewohnerin. Keine Haustiere.

b  2-Zimmer-Wohnung in Kleinbach
Ruhig, mit großem Garten, 650 €. 25 Minuten mit dem Bus ins Zentrum. Haustiere erlaubt.

c  Ferienwohnung am Stadtpark
Für 1–4 Personen, voll ausgestattet. Mindestens 3 Nächte, höchstens 4 Wochen.

d  Zimmer bei älterer Dame
Gegen Hilfe im Haushalt und beim Einkaufen nur 150 € im Monat. Nur Nichtraucher.

e  4-Zimmer-Wohnung, Altstadt
110 m², 2. Stock mit Aufzug, 1.400 €. Nähe Grundschule und Kindergarten.

f  Apartment im Zentrum
1 Zimmer, Küche, Bad, 30 m², 520 €. Direkt an der U-Bahn. Ab 1. März, nur langfristig."""),
 ("Familie Okafor hat drei Kinder und sucht eine große Wohnung in der Stadt.","e"),
 [("Lena studiert und möchte nicht allein wohnen. Sie hat keine Tiere.","a","Piso compartido con tres estudiantes, sin animales."),
  ("Herr Simic kommt im Juli für zwei Wochen nach Berlin und braucht eine Unterkunft.","c","Apartamento vacacional, de 3 noches a 4 semanas."),
  ("Jonas hat wenig Geld. Er möchte günstig wohnen und hilft gern anderen Menschen.","d","Habitación barata a cambio de ayudar en casa."),
  ("Frau Berg hat einen Hund und möchte gern auf dem Land wohnen.","b","Tranquila, con jardín, animales permitidos, fuera del centro."),
  ("Tim arbeitet im Zentrum und sucht eine Wohnung mit Balkon für sich und seine Katze.","X","La f es en el centro pero no habla de balcón ni de animales; la b admite animales pero no está en el centro y tampoco tiene balcón. No hay solución.")])),
]
A2_LESEN+=[
A2(4,(("Mit 70 zurück in die Schule","""Wenn Gerda Hollmann morgens um halb acht das Haus verlässt, trägt sie einen Rucksack voller Bücher. Die 71-Jährige geht nicht zum Einkaufen, sondern zur Volkshochschule. Dort macht sie zusammen mit 15 anderen Erwachsenen ihren Realschulabschluss nach.

„Als junges Mädchen durfte ich nicht weiter zur Schule gehen“, erzählt sie. „Meine Eltern hatten einen Bauernhof, und ich musste mit 14 auf dem Hof mitarbeiten.“ Später hat sie dann 40 Jahre lang in einer Bäckerei gearbeitet. Den Gedanken an die Schule hat sie aber nie vergessen. Den letzten Anstoß gab ihre Enkelin: Sie hat für die Oma im Internet nach Kursen gesucht und sie auch angemeldet.

Leicht ist es nicht. Viermal pro Woche hat Frau Hollmann Unterricht, dazu kommen jeden Tag zwei Stunden Hausaufgaben. Am schwersten findet sie Englisch, weil sie die Sprache nie gelernt hat. Mathe dagegen macht ihr Spaß: „In der Bäckerei musste ich ja auch immer rechnen.“

Ihre Mitschüler sind zwischen 18 und 45 Jahre alt. „Am Anfang haben die Jungen ein bisschen komisch geguckt“, lacht Frau Hollmann. Inzwischen fragen sie die Seniorin oft um Rat, nicht nur bei den Hausaufgaben. Im Juni ist die Prüfung. Und danach? „Dann lerne ich vielleicht weiter. Mit dem Abschluss könnte ich sogar noch das Abitur machen.“"""),
 ("Gerda Hollmann geht morgens …",["zur Volkshochschule."]),
 [("Als Jugendliche hat Frau Hollmann die Schule verlassen, weil …",["sie zu Hause arbeiten musste.","sie in einer Bäckerei arbeiten wollte.","sie keine Lust mehr hatte."],0,"Con 14 años tuvo que trabajar en la granja de sus padres. La panadería llegó después."),
  ("Für den Kurs angemeldet hat …",["ihre Enkelin sie.","sie sich selbst im Internet.","die Volkshochschule sie."],0,"La nieta buscó el curso y la inscribió."),
  ("Neben dem Unterricht …",["muss sie täglich zu Hause lernen.","arbeitet sie noch in der Bäckerei.","hat sie viermal pro Woche Englisch."],0,"Dos horas de deberes al día. Tiene clase cuatro veces por semana, no inglés cuatro veces."),
  ("Mathematik …",["findet sie leichter als Englisch.","hat sie nie gelernt.","ist für sie das schwerste Fach."],0,"El inglés es lo más difícil; las matemáticas le gustan porque siempre calculaba en la panadería."),
  ("Die anderen Kursteilnehmer …",["bitten Frau Hollmann oft um Hilfe.","finden Frau Hollmann immer noch komisch.","sind alle unter 20."],0,"Ahora le piden consejo a menudo. Al principio la miraban raro. Tienen entre 18 y 45.")]),
 (("in der Stadtbibliothek","""Stadtbibliothek · Übersicht

3. OG   Musik (CDs, Noten) · Filme (DVD) · Gruppenarbeitsräume (bitte vorher reservieren)
2. OG   Sachbücher · Zeitschriften-Archiv · Computerarbeitsplätze und Drucker
1. OG   Kinder- und Jugendbibliothek · Spiele · Vorlesestunde (Mi 15 Uhr)
EG      Ausleihe und Rückgabe · Anmeldung (Bibliotheksausweis) · Romane · Zeitungen des Tages · Café
UG      Sprachen lernen (Bücher, Kurse auf CD) · Garderobe · Schließfächer"""),
 ("Sie möchten heute die Zeitung lesen.",["EG","2. OG","anderes Stockwerk"],0),
 [("Sie haben noch keinen Ausweis und möchten Bücher ausleihen.",["EG","1. OG","anderes Stockwerk"],0,"Anmeldung (Bibliotheksausweis), planta baja."),
  ("Sie möchten mit drei Kollegen in Ruhe an einem Projekt arbeiten.",["2. OG","3. OG","anderes Stockwerk"],1,"Gruppenarbeitsräume, 3. OG. La 2.ª es la trampa de los ordenadores."),
  ("Sie suchen ein Wörterbuch Deutsch–Arabisch.",["2. OG","EG","anderes Stockwerk"],2,"«Sprachen lernen», en el UG, que no está entre las dos plantas."),
  ("Sie müssen einen Brief ausdrucken.",["1. OG","2. OG","anderes Stockwerk"],1,"Drucker, 2. OG."),
  ("Ihre Tochter (5) soll am Mittwochnachmittag eine Geschichte hören.",["1. OG","3. OG","anderes Stockwerk"],0,"Vorlesestunde, miércoles a las 15 h, 1. OG.")]),
 (("""Von: oliver.mai@posteo.de · An: anna.lind@web.de · Betreff: Wochenende in Dresden

Hallo Anna,

endlich habe ich Zeit, dir von unserem Wochenende in Dresden zu erzählen. Wir sind am Freitag direkt nach der Arbeit losgefahren, aber auf der Autobahn gab es einen Unfall, und wir standen zwei Stunden im Stau. Erst um elf Uhr nachts waren wir im Hotel. Zum Glück hatte die Rezeption noch offen.

Am Samstag hat es leider fast den ganzen Tag geregnet. Eigentlich wollten wir eine Schifffahrt auf der Elbe machen, aber das haben wir dann auf Sonntag verschoben. Stattdessen waren wir im Museum – und ich muss sagen, das war das Beste am ganzen Wochenende! Die Gemälde dort sind wirklich fantastisch.

Am Abend wollten wir in ein Restaurant gehen, das uns ein Kollege empfohlen hatte. Aber es war voll, und ohne Reservierung haben wir keinen Tisch bekommen. Am Ende haben wir in einer kleinen Kneipe gegessen, und die war auch sehr gut und viel billiger.

Am Sonntag hat dann die Sonne geschienen, und wir konnten endlich mit dem Schiff fahren. Nächstes Mal fahren wir aber mit dem Zug, das ist entspannter.

Warst du schon mal in Dresden? Wenn du hinfahren möchtest, kann ich dir den Stadtplan und den Museumsführer leihen.

Viele Grüße
Oliver"""),
 ("Oliver war am Wochenende …",["in Dresden."]),
 [("Am Freitag …",["kamen Oliver und seine Frau spät im Hotel an.","hatten Oliver und seine Frau einen Unfall.","war die Rezeption im Hotel schon geschlossen."],0,"El accidente fue de otros; ellos estuvieron en el atasco. La recepción todavía estaba abierta."),
  ("Am Samstag …",["haben sie ein Museum besucht.","haben sie eine Schifffahrt gemacht.","war das Wetter schön."],0,"Llovió; el barco lo pasaron al domingo y fueron al museo."),
  ("Am besten gefallen hat Oliver …",["das Museum.","die Schifffahrt.","die Kneipe."],0,"«das war das Beste am ganzen Wochenende»."),
  ("Im Restaurant, das der Kollege empfohlen hatte, …",["gab es keinen freien Tisch.","war das Essen zu teuer.","haben sie sehr gut gegessen."],0,"Estaba lleno y no tenían reserva. Comieron en otro sitio, una Kneipe."),
  ("Oliver möchte …",["beim nächsten Mal nicht mit dem Auto fahren.","Anna einen Stadtplan schenken.","bald wieder ein Schiff nehmen."],0,"La próxima vez en tren. El plano se lo presta, no se lo regala.")]),
 (("einen Kurs","""a  Tanzschule Rhythmus
Salsa für Paare. Freitags 20–21.30 Uhr. Anmeldung nur zu zweit.

b  Volkshochschule
Fotografieren mit dem Handy – ein Samstag, 10–16 Uhr. Kamera nicht nötig.

c  Gemeindezentrum Nord
Deutsch im Alltag: Kurs für Mütter mit Kinderbetreuung. Di und Do, 9–11 Uhr.

d  Fahrradladen Speiche
Reparieren Sie Ihr Fahrrad selbst! Zwei Abende, Werkzeug wird gestellt.

e  Kunstschule Farbklecks
Malen für Kinder von 6 bis 10 Jahren, montags 15 Uhr.

f  Laufclub Ost
Gemeinsam joggen für Anfänger: 8 Wochen, danach schaffen Sie 5 Kilometer! Mi 18 Uhr."""),
 ("Paula möchte mit ihrem Freund tanzen lernen.","a"),
 [("Frau Aziz hat zwei kleine Kinder und möchte ihr Deutsch verbessern.","c","Curso de alemán para madres con cuidado de niños."),
  ("Holger fährt jeden Tag mit dem Rad zur Arbeit. Er möchte kleine Probleme an seinem Rad selbst lösen.","d","Taller para reparar la bici uno mismo."),
  ("Mia hat noch nie Sport gemacht. Sie möchte mit anderen zusammen anfangen.","f","Correr en grupo para principiantes."),
  ("Herr Schön möchte im Urlaub schönere Fotos machen, hat aber nur ein Smartphone.","b","Fotografía con el móvil, sin cámara."),
  ("Elias (14) zeichnet gern und sucht einen Kurs für Jugendliche.","X","La e es solo hasta 10 años. No hay solución.")])),
]
A2_LESEN+=[
A2(5,(("Ein Bus voller Kleider","""Wer in Gelsenkirchen wenig Geld hat und eine warme Jacke braucht, muss nicht mehr lange suchen: Seit Oktober fährt ein alter Linienbus durch die Stadt, in dem gebrauchte Kleidung verschenkt wird. Statt Sitzen gibt es darin Regale und eine kleine Umkleidekabine.

Die Idee hatten drei Freundinnen, die alle im Sozialamt arbeiten. „Wir haben jeden Tag Menschen getroffen, die im Winter nur dünne Schuhe hatten“, sagt Sandra Kühne (34). „Gleichzeitig wissen wir, dass viele Leute volle Kleiderschränke haben und Sachen wegwerfen, die noch gut sind.“ Den Bus hat ihnen die Stadt für einen Euro verkauft, umgebaut haben ihn Schüler einer Berufsschule.

Der Kleiderbus steht jeden Tag an einem anderen Ort, montags zum Beispiel vor dem Hauptbahnhof, freitags auf dem Marktplatz. Jeder darf sich drei Teile aussuchen, einen Ausweis muss niemand zeigen. „Wir wollen keine Fragen stellen. Wer kommt, braucht etwas“, sagt Kühne.

Kleidung bekommt der Bus inzwischen mehr als genug. Was fehlt, sind Helfer, die die Sachen sortieren und waschen. Außerdem braucht der Bus einen Fahrer: Bis jetzt fährt Kühnes Vater, aber der ist 72 und möchte bald aufhören. Wer helfen möchte, findet alle Informationen auf der Internetseite des Projekts."""),
 ("Im Kleiderbus …",["bekommt man Kleidung geschenkt."]),
 [("Die drei Frauen hatten die Idee, weil sie …",["bei der Arbeit oft arme Menschen ohne warme Kleidung gesehen haben.","selbst zu viele Kleider im Schrank hatten.","einen alten Bus gekauft hatten."],0,"Veían cada día a gente con zapatos finos en invierno. El autobús llegó después."),
  ("Den Bus …",["haben Schüler umgebaut.","hat die Stadt umgebaut.","haben die Frauen geschenkt bekommen."],0,"Lo transformaron alumnos de una escuela profesional. La ciudad lo vendió por un euro: no fue regalo."),
  ("Am Montag steht der Bus …",["am Bahnhof.","auf dem Marktplatz.","jede Woche an einem anderen Ort."],0,"Lunes, delante de la estación central; viernes, en la plaza."),
  ("Wer Kleidung möchte, …",["kann bis zu drei Sachen mitnehmen.","muss seinen Ausweis zeigen.","muss vorher Fragen beantworten."],0,"Tres prendas, sin documento ni preguntas."),
  ("Das Projekt sucht …",["Leute, die mitarbeiten.","mehr Kleidung.","einen neuen und größeren Bus."],0,"Ropa sobra; faltan voluntarios y un conductor.")]),
 (("im Krankenhaus","""St.-Marien-Krankenhaus · Wegweiser

4. OG   Kinderklinik · Elternzimmer · Spielzimmer
3. OG   Chirurgie · Orthopädie (Knochen und Gelenke) · Physiotherapie
2. OG   Innere Medizin · Herzzentrum · Labor (Blutabnahme)
1. OG   Frauenklinik · Kreißsaal (Geburten) · Babystation
EG      Information · Patientenaufnahme · Notaufnahme · Cafeteria · Kiosk
UG      Röntgen · Parkplätze für Besucher · Kapelle"""),
 ("Sie möchten einen Kaffee trinken.",["EG","1. OG","anderes Stockwerk"],0),
 [("Ihre Schwester hat gestern ein Baby bekommen. Sie möchten sie besuchen.",["1. OG","4. OG","anderes Stockwerk"],0,"Frauenklinik / Babystation, 1. OG. La 4.ª es la trampa: clínica infantil."),
  ("Ihr Arzt hat Sie geschickt, damit man Ihnen Blut abnimmt.",["EG","2. OG","anderes Stockwerk"],1,"Labor (Blutabnahme), 2. OG."),
  ("Sie haben sich beim Fußball das Knie verletzt und brauchen ein Bild davon.",["3. OG","EG","anderes Stockwerk"],2,"Una radiografía = Röntgen, en el UG. La 3.ª es la trampa de «Orthopädie»."),
  ("Sie müssen morgen für eine Operation ins Krankenhaus und sollen sich vorher anmelden.",["EG","3. OG","anderes Stockwerk"],0,"Patientenaufnahme, planta baja."),
  ("Ihr Sohn (6) liegt im Krankenhaus. Sie möchten in der Nacht bei ihm bleiben.",["1. OG","4. OG","anderes Stockwerk"],1,"Elternzimmer en la clínica infantil, 4. OG.")]),
 (("""Von: jana.kroll@gmx.de · An: info@sprachschule-lingua.de · Betreff: Kurswechsel

Sehr geehrte Damen und Herren,

seit drei Wochen besuche ich bei Ihnen den Italienischkurs A2 am Dienstagabend. Der Kurs gefällt mir sehr gut, und mit der Lehrerin, Frau Ricci, bin ich sehr zufrieden. Leider habe ich ein Problem: Ich habe eine neue Stelle und muss ab nächstem Monat dienstags bis 20 Uhr arbeiten. Der Kurs beginnt aber schon um 18.30 Uhr.

Ich habe auf Ihrer Internetseite gesehen, dass es auch einen A2-Kurs am Samstagvormittag gibt. Wäre es möglich, in diesen Kurs zu wechseln? Ich weiß, dass er etwas teurer ist, weil er länger dauert. Den Unterschied würde ich natürlich bezahlen.

Falls im Samstagskurs kein Platz mehr frei ist: Gibt es vielleicht die Möglichkeit, online am Dienstagskurs teilzunehmen? Ich könnte mich in der Pause bei der Arbeit für die zweite Hälfte einloggen.

Noch eine Frage: Mein Lehrbuch habe ich bei Ihnen gekauft. Ist es für den Samstagskurs dasselbe Buch?

Ich freue mich auf Ihre Antwort.

Mit freundlichen Grüßen
Jana Kroll"""),
 ("Frau Kroll lernt …",["Italienisch."]),
 [("Frau Kroll schreibt, weil …",["sie wegen ihrer Arbeit nicht mehr dienstags kommen kann.","sie mit der Lehrerin nicht zufrieden ist.","der Kurs zu teuer ist."],0,"Con el nuevo trabajo sale a las 20 h y el curso empieza a las 18:30. Está contenta con la profesora."),
  ("Der Kurs am Samstag …",["kostet mehr als der Kurs am Dienstag.","ist schon voll.","ist am Nachmittag."],0,"Es algo más caro porque dura más. Si está lleno no lo sabe."),
  ("Frau Kroll ist bereit, …",["mehr Geld zu bezahlen.","eine neue Stelle zu suchen.","den Kurs ganz aufzuhören."],0,"«Den Unterschied würde ich natürlich bezahlen»."),
  ("Wenn sie online teilnimmt, …",["kann sie nur einen Teil des Unterrichts mitmachen.","muss sie den ganzen Kurs von zu Hause machen.","muss sie früher von der Arbeit gehen."],0,"Se conectaría en la pausa para la segunda mitad."),
  ("Frau Kroll möchte auch wissen, …",["ob sie ein anderes Buch braucht.","wo sie ein Lehrbuch kaufen kann.","wie lange der Samstagskurs dauert."],0,"Pregunta si el libro es el mismo.")]),
 (("eine Freizeitaktivität","""a  Chor „Tonleiter“
Wir suchen Männerstimmen! Proben montags 19.30 Uhr. Noten lesen ist nicht nötig.

b  Kletterhalle Gipfel
Schnupperkurs für Familien mit Kindern ab 8 Jahren. Sonntags 10 Uhr, Ausrüstung inklusive.

c  Gartenprojekt Grünfläche
Gemeinsam Gemüse anbauen mitten in der Stadt. Jeder bekommt ein eigenes kleines Beet. Samstags.

d  Schachverein Springer
Spielabend für alle, auch Anfänger. Donnerstags ab 18 Uhr im Café Turm.

e  Wanderfreunde
Jeden zweiten Sonntag eine Tageswanderung (15–20 km). Nur für geübte Wanderer.

f  Tierheim Pfötchen
Wer geht mit unseren Hunden spazieren? Täglich zwischen 14 und 17 Uhr."""),
 ("Herr Abel singt gern und hat montags Zeit.","a"),
 [("Familie Brandt sucht etwas Sportliches, das sie mit ihren Kindern (9 und 11) am Wochenende machen kann.","b","Escalada para familias, niños desde 8."),
  ("Ruth wohnt in einer Wohnung ohne Balkon und möchte gern Tomaten selbst pflanzen.","c","Huerto urbano con parcela propia."),
  ("Ben ist Student. Er mag Tiere, darf aber in seiner Wohnung keinen Hund haben.","f","Pasear perros del refugio."),
  ("Frau Ohm ist 65 und möchte am Wochenende mit anderen in der Natur spazieren gehen – aber nicht zu weit.","X","Los Wanderfreunde hacen 15–20 km y solo para expertos. No hay solución."),
  ("Karim möchte abends gern ein ruhiges Spiel lernen und dabei neue Leute treffen.","d","Ajedrez, también principiantes.")])),

A2(6,(("Die Großmutter aus dem Internet","""Ihre Enkel wohnen in Australien, sie selbst lebt in einem kleinen Ort im Allgäu. Trotzdem liest Ilse Vogt (76) jeden Abend Kindern eine Geschichte vor – per Video. Vor zwei Jahren hat sie sich bei einem Projekt angemeldet, das ältere Menschen und Familien zusammenbringt, deren Großeltern weit weg wohnen oder schon gestorben sind.

„Am Anfang hatte ich Angst vor dem Computer“, erzählt Frau Vogt. Ein junger Mann aus dem Projekt ist zu ihr nach Hause gekommen und hat ihr alles erklärt. Heute braucht sie keine Hilfe mehr. Dreimal pro Woche ist sie mit der Familie Haddad in Berlin verbunden: Die Kinder, sechs und acht Jahre alt, zeigen ihr ihre Bilder, sie erzählt von früher und liest vor.

Das Projekt kostet nichts. Bezahlt wird es von einer Stiftung. Rund 300 „Video-Omas“ und „Video-Opas“ machen in ganz Deutschland schon mit. Die meisten Familien finden über Kindergärten den Kontakt.

Im letzten Sommer gab es dann eine Überraschung: Die Familie Haddad ist ins Allgäu gefahren und hat Frau Vogt zum ersten Mal besucht. „Die Kinder sind sofort in meinen Garten gelaufen, als ob sie schon immer hier gewesen wären“, erzählt sie. Für Weihnachten hat die Familie sie nun nach Berlin eingeladen. Ob sie fährt? „Mit dem Zug ganz allein? Na ja, ich überlege noch.“"""),
 ("Frau Vogt liest den Kindern vor …",["über das Internet."]),
 [("Bei dem Projekt …",["treffen ältere Menschen Familien ohne Großeltern in der Nähe.","bekommen Großeltern Hilfe im Haushalt.","können Familien ihre Großeltern in Australien anrufen."],0,"Une a mayores con familias cuyos abuelos viven lejos o han muerto. Australia es donde viven sus propios nietos."),
  ("Mit dem Computer …",["kommt Frau Vogt inzwischen allein zurecht.","hilft ihr immer noch jede Woche ein junger Mann.","hatte Frau Vogt nie Probleme."],0,"«Heute braucht sie keine Hilfe mehr». Al principio tenía miedo."),
  ("Das Projekt …",["ist für die Teilnehmer kostenlos.","wird von den Familien bezahlt.","gibt es nur im Allgäu."],0,"Lo paga una fundación, en toda Alemania."),
  ("Letzten Sommer …",["hat die Familie Haddad Frau Vogt besucht.","war Frau Vogt in Berlin.","haben sich die Kinder im Garten verlaufen."],0,"La familia fue al Allgäu a verla."),
  ("Zu Weihnachten …",["weiß Frau Vogt noch nicht, ob sie nach Berlin fährt.","fährt Frau Vogt sicher nach Berlin.","kommt die ganze Familie aus Berlin wieder ins Allgäu."],0,"«ich überlege noch»: todavía lo está pensando.")]),
 (("im Rathaus","""Rathaus Bergheim · Wegweiser

3. OG   Bauamt (Baugenehmigungen) · Umweltamt · Sitzungssaal
2. OG   Jugendamt · Kita-Anmeldung · Schulamt · Elterngeld
1. OG   Bürgerbüro (Ausweis, Pass, Führerschein, An- und Ummeldung) · Fundbüro
EG      Information · Stadtkasse (Zahlungen) · Standesamt (Heiraten, Geburten)
UG      Ordnungsamt (Parken, Lärm, Hunde) · Archiv"""),
 ("Sie haben Ihre Geldbörse verloren.",["1. OG","EG","anderes Stockwerk"],0),
 [("Sie möchten im Mai heiraten und einen Termin vereinbaren.",["EG","3. OG","anderes Stockwerk"],0,"Standesamt, planta baja."),
  ("Ihr Nachbar macht jede Nacht laute Musik. Sie möchten sich beschweren.",["EG","1. OG","anderes Stockwerk"],2,"Lärm = Ordnungsamt, en el UG."),
  ("Sie haben einen Strafzettel bekommen und möchten ihn direkt bezahlen.",["EG","2. OG","anderes Stockwerk"],0,"Pagos en la Stadtkasse, planta baja. El Ordnungsamt (UG) pone las multas, pero se paga en caja."),
  ("Sie suchen für Ihre Tochter (2) einen Platz im Kindergarten.",["2. OG","1. OG","anderes Stockwerk"],0,"Kita-Anmeldung, 2. OG."),
  ("Sie möchten an Ihr Haus eine Garage anbauen und brauchen eine Erlaubnis.",["1. OG","3. OG","anderes Stockwerk"],1,"Baugenehmigung, Bauamt, 3. OG.")]),
 (("""Von: tobi.renz@web.de · An: lisa-marie@gmx.de · Betreff: Umzug am Samstag

Hi Lisa,

danke, dass du mir am Samstag beim Umzug helfen willst! Hier sind die wichtigsten Infos.

Wir fangen um 8 Uhr an, nicht um 9, wie ich zuerst gesagt hatte. Mein Bruder kann den Transporter nämlich nur bis 14 Uhr haben, dann braucht ihn seine Firma wieder. Bis dahin muss alles in der neuen Wohnung sein.

Die alte Wohnung ist im vierten Stock, und es gibt keinen Aufzug – also zieh bequeme Schuhe an! Die neue Wohnung ist zum Glück im Erdgeschoss. Die schweren Möbel tragen mein Bruder und ich, du kannst dich um die Kisten mit Büchern und Geschirr kümmern. Die sind auch nicht gerade leicht, tut mir leid!

Zum Mittagessen bestelle ich Pizza für alle. Wenn du kein Fleisch isst, sag mir bitte vorher Bescheid. Getränke habe ich schon gekauft.

Und noch etwas: Die Parkplätze vor dem neuen Haus sind meistens besetzt. Komm deshalb bitte nicht mit dem Auto, sondern nimm die Straßenbahn bis zur Haltestelle „Uhlandplatz“. Von dort sind es nur drei Minuten zu Fuß.

Bis Samstag und tausend Dank!
Tobi"""),
 ("Tobi zieht …",["am Samstag um."]),
 [("Sie beginnen um 8 Uhr, weil …",["der Transporter am Nachmittag nicht mehr da ist.","Tobis Bruder um 14 Uhr arbeiten muss.","Tobi sich bei der Uhrzeit geirrt hat."],0,"La empresa del hermano necesita la furgoneta a las 14 h. No es el hermano quien trabaja."),
  ("In der alten Wohnung …",["muss man alles die Treppe hinuntertragen.","gibt es einen großen Aufzug für alle Möbel.","wohnt Tobi im Erdgeschoss."],0,"Cuarto piso sin ascensor. El bajo es el piso nuevo."),
  ("Lisa soll …",["Kisten tragen.","die schweren Möbel tragen.","Geschirr einpacken."],0,"Llevará las cajas de libros y vajilla."),
  ("Lisa soll Tobi Bescheid sagen, wenn …",["sie vegetarisch isst.","sie Getränke mitbringt.","sie keine Pizza mag."],0,"«Wenn du kein Fleisch isst, sag mir bitte vorher Bescheid»."),
  ("Lisa soll …",["mit der Straßenbahn kommen.","vor dem Haus parken.","am Uhlandplatz warten."],0,"No hay aparcamiento; mejor tranvía hasta Uhlandplatz.")]),
 (("ein Restaurant","""a  Trattoria Bella
Italienische Küche, große Terrasse. Kinderteller und Spielecke. Täglich ab 11.30 Uhr.

b  Grüner Löffel
Rein vegetarisch und vegan. Mittagstisch Mo–Fr 11.30–14.30 Uhr, 7,90 €. Abends geschlossen.

c  Zum Anker
Fisch und Meeresfrüchte. Großer Saal für Feiern bis 80 Personen.

d  Sushi-Bar Kyoto
Auch zum Mitnehmen und mit Lieferservice bis 23 Uhr.

e  Gasthof Krone
Bayerische Küche. Sonntags Brunch 10–14 Uhr. Montag Ruhetag.

f  Restaurant Panorama
Im 20. Stock mit Blick über die ganze Stadt. Gehobene Küche, nur mit Reservierung."""),
 ("Familie Lenz möchte mit ihren kleinen Kindern draußen sitzen.","a"),
 [("Herr Kaya will heute Abend zu Hause bleiben, aber nicht selbst kochen.","d","Reparto hasta las 23 h."),
  ("Frau Mertens isst kein Fleisch und hat mittags eine kurze Pause.","b","Vegetariano con menú del mediodía entre semana."),
  ("Anton feiert seinen 50. Geburtstag mit vielen Gästen.","c","Salón para 80 personas."),
  ("Sophie will mit ihrem Freund am Montagabend bayerisch essen gehen.","X","La Krone cierra los lunes. No hay solución."),
  ("Herr und Frau Wolf feiern ihren Hochzeitstag und möchten an einem besonderen Ort essen.","f","Vista panorámica, cocina de alto nivel.")])),
]
A2_LESEN+=[
A2(7,(("Reparieren statt wegwerfen","""Ein Toaster, der nicht mehr warm wird, eine Lampe mit Wackelkontakt, eine Hose mit Loch: Was früher im Müll gelandet wäre, bringen die Menschen in Weinheim jetzt ins Repair-Café. Einmal im Monat, immer am ersten Samstag, treffen sich hier im Jugendzentrum Leute, die Dinge kaputt haben, und Leute, die sie reparieren können.

Die Helfer sind alle Freiwillige: ein pensionierter Elektriker, eine Schneiderin, zwei Studenten, die sich mit Computern auskennen. Geld nehmen sie für ihre Arbeit nicht. Wer möchte, kann etwas in eine Spendenbox werfen. Mit dem Geld kaufen die Helfer Werkzeug und Ersatzteile.

Wichtig ist den Organisatoren, dass die Besucher nicht einfach ihr Gerät abgeben und später wieder abholen. „Wir reparieren zusammen“, erklärt Klaus Meding, der das Café vor drei Jahren gegründet hat. „Die Leute sollen sehen, wie es geht, und beim nächsten Mal vielleicht selbst etwas machen können.“

Nicht alles kann gerettet werden. Ungefähr zwei Drittel der Sachen funktionieren am Ende wieder. Bei manchen modernen Geräten ist es schwierig, weil man sie gar nicht öffnen kann. Während die Leute warten, gibt es Kaffee und selbst gebackenen Kuchen. „Für viele ist das fast so wichtig wie die Reparatur“, sagt Meding. „Man kommt ins Gespräch, auch mit Nachbarn, die man vorher nie gesehen hat.“"""),
 ("Das Repair-Café findet …",["einmal im Monat statt."]),
 [("Die Helfer im Repair-Café …",["bekommen kein Geld für ihre Arbeit.","sind alle Elektriker.","verkaufen Ersatzteile."],0,"Son voluntarios y no cobran; las donaciones son para herramientas y piezas."),
  ("Die Besucher …",["sollen bei der Reparatur mitmachen.","geben ihre Geräte ab und holen sie später.","bezahlen für Werkzeug."],0,"«Wir reparieren zusammen»: deben mirar y aprender."),
  ("Klaus Meding …",["hat das Repair-Café gegründet.","ist pensionierter Elektriker.","arbeitet im Jugendzentrum."],0,"Lo fundó hace tres años. El electricista jubilado es otro voluntario."),
  ("Von den Sachen, die die Leute bringen, …",["funktionieren die meisten danach wieder.","können nur wenige repariert werden.","sind die meisten moderne Geräte."],0,"Unos dos tercios vuelven a funcionar."),
  ("Für viele Besucher ist es auch wichtig, …",["andere Menschen kennenzulernen.","Kuchen zu backen.","schnell wieder nach Hause zu gehen."],0,"Hablar con vecinos que no conocían.")]),
 (("im Sportzentrum","""Sportzentrum Am See · Übersicht

3. OG   Fitnessstudio · Kursräume (Yoga, Pilates, Rückengymnastik) · Sauna
2. OG   Kletterhalle · Tischtennis · Umkleiden Damen
1. OG   Sporthalle (Basketball, Volleyball) · Umkleiden Herren · Physiotherapie
EG      Empfang (Anmeldung, Mitgliedskarten) · Sportshop · Bistro
UG      Schwimmbad · Kinderbecken · Duschen · Schließfächer"""),
 ("Sie möchten eine Mitgliedskarte kaufen.",["EG","1. OG","anderes Stockwerk"],0),
 [("Sie haben Rückenschmerzen und Ihr Arzt hat Ihnen Krankengymnastik verordnet.",["1. OG","3. OG","anderes Stockwerk"],0,"Physiotherapie, 1. OG. La 3.ª es la trampa de «Rückengymnastik», que es una clase de grupo."),
  ("Sie möchten mit Ihrem Kind (3) ins Wasser.",["EG","2. OG","anderes Stockwerk"],2,"Kinderbecken, en el UG."),
  ("Sie haben Ihre Sportschuhe zu Hause vergessen und brauchen neue.",["EG","2. OG","anderes Stockwerk"],0,"Sportshop, planta baja."),
  ("Sie sind eine Frau und möchten sich vor dem Klettern umziehen.",["1. OG","2. OG","anderes Stockwerk"],1,"Umkleiden Damen y escalada, 2. OG. La 1.ª es el vestuario de hombres."),
  ("Nach dem Training möchten Sie sich in der Wärme entspannen.",["UG","3. OG","anderes Stockwerk"],1,"Sauna, 3. OG.")]),
 (("""Von: helga.brandt@t-online.de · An: s.brandt@gmail.com · Betreff: Opas Geburtstag

Liebe Sophie,

wie geht es dir in Wien? Ich hoffe, das Studium macht dir weiter Spaß und du hast nette Leute kennengelernt.

Ich schreibe dir wegen Opas 80. Geburtstag am 14. Mai. Er weiß noch nichts, aber wir planen eine Überraschungsfeier! Eigentlich wollten wir im Gasthaus „Zur Linde“ feiern, aber der Saal ist an dem Tag schon reserviert. Jetzt feiern wir bei Onkel Martin im Garten. Er hat zum Glück genug Platz, und wenn es regnet, können wir in seine große Garage gehen.

Kannst du kommen? Ich weiß, dass du im Mai Prüfungen hast. Die Feier ist an einem Samstag, und wenn du am Freitagabend mit dem Zug kommst, kannst du bei uns schlafen. Am Sonntag bringt dich Papa dann zum Bahnhof. Die Fahrkarte bezahlen wir, mach dir also keine Sorgen.

Wir sammeln für ein Geschenk: Opa wünscht sich schon lange ein neues Fahrrad mit Motor. Wenn du möchtest, kannst du dich daran beteiligen, aber du musst nicht.

Eine Bitte noch: Sag Opa am Telefon auf keinen Fall etwas! Du weißt, wie neugierig er ist.

Liebe Grüße
deine Mama"""),
 ("Sophie studiert …",["in Wien."]),
 [("Die Feier ist …",["im Garten von Sophies Onkel.","im Gasthaus „Zur Linde“ im Stadtzentrum.","in Sophies Elternhaus."],0,"El salón del Gasthaus estaba reservado; lo hacen en el jardín del tío Martin."),
  ("Wenn das Wetter schlecht ist, …",["feiern sie in der Garage.","verschieben sie die Feier.","gehen sie ins Gasthaus."],0,"«können wir in seine große Garage gehen»."),
  ("Sophie soll …",["am Freitag anreisen.","am Samstagmorgen kommen.","eine Fahrkarte kaufen und sie später bezahlen lassen."],0,"Llegar el viernes por la noche y dormir en casa. El billete lo pagan ellos."),
  ("Für das Geschenk …",["kann Sophie Geld geben, wenn sie will.","muss Sophie ein Fahrrad aussuchen.","hat die Familie schon genug Geld."],0,"«du musst nicht»: es voluntario."),
  ("Sophie soll …",["dem Opa nichts von der Feier erzählen.","den Opa anrufen.","dem Opa ein Fahrrad schenken."],0,"Es una sorpresa.")]),
 (("eine Reise","""a  Busreisen Sonnenschein
5 Tage Wien mit Stadtführung und Konzert. Abfahrt immer montags. Hotel und Frühstück inklusive.

b  Fahrradtouren Elbe
Radeln von Dresden nach Hamburg in 10 Tagen. Ihr Gepäck bringen wir ins nächste Hotel.

c  Jugendreisen „Weit weg“
Sprachreisen nach England für 14- bis 17-Jährige. Unterricht vormittags, nachmittags Freizeit.

d  Familienhotel Seeblick
Kinderbetreuung von 9 bis 17 Uhr, Pool, Spielplatz. Kinder bis 6 Jahre wohnen kostenlos.

e  Wanderurlaub Alpen
Hüttenwanderung für sportliche Wanderer, 6 Tage. Nur im Juli und August.

f  Städtetrip-Express
Wochenende in Paris: Flug und Hotel ab 199 €. Nur Freitag bis Sonntag."""),
 ("Frau Lang möchte Wien kennenlernen und Musik hören.","a"),
 [("Herr und Frau Diaz fahren gern Rad, wollen aber keine schweren Taschen tragen.","b","Les llevan el equipaje al siguiente hotel."),
  ("Mona (15) möchte in den Ferien ihr Englisch verbessern.","c","Viaje lingüístico para 14–17 años."),
  ("Familie Koch hat zwei kleine Kinder und möchte im Urlaub auch mal Zeit für sich haben.","d","Cuidado de niños de 9 a 17 h."),
  ("Paul hat nur am Wochenende frei und möchte in eine große Stadt fliegen.","f","París, de viernes a domingo, con vuelo."),
  ("Frau Kern sucht für Oktober einen Urlaub in den Bergen.","X","La e es solo en julio y agosto. No hay solución.")])),

A2(8,(("Ein Hotel, in dem Menschen mit Behinderung arbeiten","""Im Hotel „Mittendrin“ in Hamburg sieht auf den ersten Blick alles normal aus: Gäste kommen mit Koffern an, an der Rezeption bekommen sie ihren Schlüssel, im Restaurant gibt es Frühstück. Doch das Hotel ist besonders: Mehr als die Hälfte der 40 Mitarbeiter hat eine Behinderung.

Einer von ihnen ist Lukas Brenner. Der 26-Jährige hat das Down-Syndrom und arbeitet seit fünf Jahren im Service. Er deckt die Tische, bringt den Gästen Kaffee und räumt ab. „Am liebsten mag ich das Frühstück, weil dann so viele Leute da sind“, sagt er. Vorher hat er in einer Werkstatt gearbeitet und Kartons gefaltet. „Das war langweilig. Hier rede ich den ganzen Tag mit Menschen.“

Gegründet wurde das Hotel von Eltern, deren Kinder eine Behinderung haben. Sie wollten, dass ihre Söhne und Töchter eine normale Arbeit bekommen und dafür auch einen normalen Lohn. Am Anfang glaubten viele nicht, dass das funktionieren kann. Heute sind die 30 Zimmer an den meisten Tagen ausgebucht.

Manche Arbeiten dauern etwas länger als in anderen Hotels. Die Gäste stört das aber kaum. „Wer bei uns bucht, weiß, was ihn erwartet“, sagt Hotelchefin Petra Wolff. Viele kommen immer wieder. Und es gibt schon Pläne für ein zweites Hotel, diesmal in Leipzig."""),
 ("Im Hotel „Mittendrin“ …",["arbeiten viele Menschen mit Behinderung."]),
 [("Lukas Brenner …",["bedient die Gäste im Restaurant.","arbeitet an der Rezeption.","macht die Zimmer der Gäste sauber."],0,"Pone mesas, sirve café y recoge."),
  ("Seine frühere Arbeit …",["fand Lukas nicht interessant.","hat ihm mehr Spaß gemacht.","war auch in einem Hotel."],0,"Doblaba cajas en un taller: «Das war langweilig»."),
  ("Die Eltern haben das Hotel gegründet, weil …",["ihre Kinder richtig arbeiten und verdienen sollten.","sie selbst ein Hotel leiten wollten.","sie keine Arbeit gefunden hatten."],0,"Querían un trabajo normal con sueldo normal para sus hijos."),
  ("Heute …",["ist das Hotel oft voll.","glauben viele nicht an das Hotel.","hat das Hotel 40 Zimmer."],0,"Casi siempre completo. Tiene 30 habitaciones y 40 empleados."),
  ("Die Gäste …",["haben meistens kein Problem damit, wenn etwas länger dauert.","beschweren sich oft über den Service.","kommen meistens nur einmal."],0,"«Die Gäste stört das aber kaum» y muchos repiten.")]),
 (("im Möbelhaus","""Möbelhaus Wohnfreude · Wegweiser

3. OG   Schlafzimmer (Betten, Matratzen, Schränke) · Kinderzimmer · Restaurant
2. OG   Wohnzimmer (Sofas, Sessel, Regale) · Teppiche · Lampen
1. OG   Küchen (Planung und Beratung) · Esszimmer (Tische, Stühle) · Badmöbel
EG      Kasse · Kundendienst (Lieferung, Montage, Reklamation) · Dekoration · Geschirr
UG      Abholung (große Möbel) · Gartenmöbel · Parkplätze"""),
 ("Sie möchten ein Sofa kaufen.",["2. OG","EG","anderes Stockwerk"],0),
 [("Ihr Kind braucht ein neues Bett.",["1. OG","3. OG","anderes Stockwerk"],1,"Kinderzimmer, 3. OG."),
  ("Sie haben einen Schrank gekauft und möchten, dass jemand ihn bei Ihnen zu Hause aufbaut.",["EG","3. OG","anderes Stockwerk"],0,"Montage en el Kundendienst, planta baja. La 3.ª es la trampa de «Schränke»."),
  ("Sie möchten für den Sommer Stühle für den Balkon.",["1. OG","2. OG","anderes Stockwerk"],2,"Gartenmöbel en el UG. La 1.ª es la trampa de «Stühle»."),
  ("Sie wollen sich helfen lassen, wie Ihre neue Küche aussehen soll.",["1. OG","EG","anderes Stockwerk"],0,"Planung und Beratung de cocinas, 1. OG."),
  ("Sie möchten neue Teller kaufen.",["1. OG","EG","anderes Stockwerk"],1,"Geschirr, planta baja. La 1.ª es la trampa del comedor (Esszimmer).")]),
 (("""Von: amir.s@posteo.de · An: julia.hartmann@web.de · Betreff: Dein Fahrrad

Hallo Julia,

ich muss dir leider etwas Unangenehmes sagen: Dein Fahrrad, das du mir letzte Woche geliehen hast, ist kaputt. Es tut mir wirklich leid!

Das ist passiert: Am Dienstag bin ich damit zur Uni gefahren. Es hat geregnet, und an einer Kreuzung ist ein Auto plötzlich abgebogen. Ich musste stark bremsen und bin gestürzt. Mir ist zum Glück nichts passiert, nur mein Knie tut ein bisschen weh. Aber das Vorderrad ist verbogen, und die Lampe ist kaputt.

Ich habe das Rad gestern in die Werkstatt in der Goethestraße gebracht. Der Mechaniker sagt, er kann es bis Freitag reparieren. Die Rechnung bezahle ich natürlich, das ist klar. Der Autofahrer hat leider nicht angehalten, deshalb kann ich nicht seine Versicherung fragen.

Du hast geschrieben, dass du das Rad am Wochenende für eine Tour brauchst. Wenn es am Freitag doch nicht fertig ist, kann ich dir das Fahrrad von meinem Mitbewohner geben. Er ist zwei Wochen im Urlaub und hat nichts dagegen.

Soll ich dir das Rad am Freitagabend bringen, oder holst du es selbst in der Werkstatt ab?

Noch einmal: Entschuldigung!
Amir"""),
 ("Amir hat …",["Julias Fahrrad geliehen."]),
 [("Der Unfall ist passiert, weil …",["ein Auto plötzlich abgebogen ist.","Amir zu schnell um die Ecke gefahren ist.","die Bremsen kaputt waren."],0,"Un coche giró de repente y tuvo que frenar fuerte."),
  ("Amir …",["hat sich nur leicht verletzt.","musste ins Krankenhaus.","hat sich gar nicht verletzt."],0,"Solo le duele un poco la rodilla."),
  ("Die Reparatur …",["bezahlt Amir.","bezahlt die Versicherung des Autofahrers.","ist schon fertig."],0,"El conductor no paró; paga Amir."),
  ("Wenn Julias Rad nicht rechtzeitig fertig ist, …",["kann sie ein anderes Fahrrad benutzen.","muss sie die Tour absagen.","leiht Amir ihr sein eigenes Rad."],0,"El de su compañero de piso, que está de vacaciones."),
  ("Amir möchte wissen, …",["wie Julia ihr Fahrrad zurückbekommen möchte.","wann Julias Tour beginnt.","welche Werkstatt Julia ihm für die Reparatur empfiehlt."],0,"¿Se lo lleva él o lo recoge ella en el taller?")]),
 (("eine Arbeit","""a  Bäckerei Krüger
Verkäufer/in für die Frühschicht (5–11 Uhr) gesucht. Auch für Quereinsteiger.

b  Kino Odeon
Aushilfen für Kasse und Popcorn-Stand, abends und am Wochenende. Ab 18 Jahren.

c  Pflegedienst Hand in Hand
Wir suchen Fahrer/innen, die Essen zu älteren Menschen bringen. Mo–Fr 11–14 Uhr.

d  Gärtnerei Blütezeit
Saisonkräfte für März bis Oktober. Arbeit draußen bei jedem Wetter.

e  Übersetzungsbüro Babel
Freie Übersetzer/innen für Arabisch und Türkisch gesucht. Arbeit von zu Hause.

f  Hotel Bergblick
Zimmermädchen und Rezeptionist/in, Vollzeit, mit Zimmer im Personalhaus."""),
 ("Nils ist 19 und möchte neben dem Studium abends arbeiten.","b"),
 [("Frau Yilmaz spricht perfekt Türkisch und Deutsch. Sie möchte bei ihren Kindern zu Hause bleiben.","e","Traducción desde casa."),
  ("Herr Busch steht gern früh auf und kann ab 12 Uhr seine Kinder von der Schule abholen.","a","Turno de mañana, 5–11 h."),
  ("Karin ist gern an der frischen Luft und sucht eine Arbeit für den Sommer.","d","Temporada de marzo a octubre, al aire libre."),
  ("Herr Lopez kommt aus Spanien und sucht eine Stelle mit Wohnung.","f","Hotel con habitación para el personal."),
  ("Erik hat keinen Führerschein, möchte aber gern mit älteren Menschen arbeiten.","X","La c busca conductores. No hay solución.")])),
]
A2_LESEN+=[
A2(9,(("Schule auf dem Bauernhof","""Einmal pro Woche steigen die 24 Kinder der Klasse 3b der Grundschule Elsdorf nicht in den Schulbus, sondern fahren mit dem Fahrrad zum Hof der Familie Petersen. Dort lernen sie einen Tag lang nicht aus Büchern, sondern im Stall, auf dem Feld und in der Küche.

Die Idee hatte die Lehrerin Anke Sommer. „Viele Kinder wussten nicht, dass Milch von der Kuh kommt und nicht aus dem Supermarkt“, erzählt sie. Zuerst war die Schulleitung nicht begeistert, weil sie Angst vor Unfällen hatte. Erst als die Eltern eine Liste mit 200 Unterschriften gebracht haben, durfte Frau Sommer das Projekt starten.

Auf dem Hof gibt es feste Aufgaben: Am Morgen füttern die Kinder die Hühner und sammeln Eier, danach arbeiten sie im Gemüsegarten. Mittags kochen sie mit Bäuerin Grete Petersen eine Suppe aus dem, was sie geerntet haben. Mathe und Deutsch gibt es trotzdem: Die Kinder wiegen Kartoffeln, rechnen Preise aus und schreiben einen kleinen Bericht über ihren Tag.

Für die Familie Petersen ist das Projekt viel Arbeit. Geld bekommt sie dafür kaum, nur die Gemeinde bezahlt einen kleinen Betrag. „Aber wenn ich sehe, wie stolz die Kinder auf ihre ersten eigenen Karotten sind, dann weiß ich, warum ich das mache“, sagt Grete Petersen. Im nächsten Schuljahr soll auch die Klasse 3a mitmachen."""),
 ("Die Kinder fahren zum Bauernhof …",["mit dem Fahrrad."]),
 [("Frau Sommer hatte die Idee, weil …",["die Kinder wenig über die Herkunft von Lebensmitteln wussten.","die Kinder nicht gern im Klassenzimmer lernen.","die Schule einen Bauernhof gekauft hatte."],0,"No sabían que la leche viene de la vaca."),
  ("Die Schulleitung …",["war am Anfang gegen das Projekt.","hat Unterschriften gesammelt.","hatte die Idee zu dem Projekt."],0,"Temía accidentes; las firmas las reunieron los padres."),
  ("Mittags …",["kochen die Kinder mit Gemüse vom Hof.","fahren die Kinder zurück zur Schule.","essen die Kinder in einem Restaurant."],0,"Sopa con lo que han cosechado."),
  ("Auf dem Bauernhof …",["haben die Kinder auch Unterricht in Mathematik.","lernen die Kinder kein Deutsch.","verkaufen die Kinder Kartoffeln und Eier an Besucher."],0,"Pesan patatas y calculan precios. Calculan precios, no venden."),
  ("Familie Petersen …",["verdient mit dem Projekt fast nichts.","bekommt viel Geld von der Gemeinde.","möchte das Projekt bald beenden."],0,"Solo una pequeña cantidad del municipio.")]),
 (("in der Volkshochschule","""Volkshochschule Mitte · Wegweiser

3. OG   Kunst und Kreativität (Malen, Töpfern, Nähen) · Musikraum
2. OG   Sprachen (Englisch, Spanisch, Türkisch …) · Deutsch als Fremdsprache · Einstufungstests
1. OG   Computer und Beruf (Excel, Bewerbungstraining) · Gesundheit (Yoga, Kochen) · Lehrküche
EG      Anmeldung und Beratung · Kasse · Cafeteria · Programmhefte
UG      Fahrradkeller · Fundsachen · Toiletten"""),
 ("Sie möchten sich für einen Kurs anmelden.",["EG","2. OG","anderes Stockwerk"],0),
 [("Sie möchten Ihre eigenen Kleider nähen lernen.",["1. OG","3. OG","anderes Stockwerk"],1,"Nähen, 3. OG."),
  ("Sie wissen nicht, welcher Deutschkurs für Sie richtig ist, und möchten einen Test machen.",["2. OG","EG","anderes Stockwerk"],0,"Einstufungstests, 2. OG."),
  ("Sie suchen eine neue Stelle und möchten lernen, wie man eine gute Bewerbung schreibt.",["1. OG","2. OG","anderes Stockwerk"],0,"Bewerbungstraining, 1. OG."),
  ("Sie haben letzte Woche im Kurs Ihren Schal liegen lassen.",["EG","3. OG","anderes Stockwerk"],2,"Fundsachen, en el UG."),
  ("Sie möchten gesund kochen lernen.",["EG","2. OG","anderes Stockwerk"],2,"Kochen / Lehrküche en el 1. OG, que no está entre las opciones.")]),
 (("""Von: c.weber@firma-kranz.de · An: alle-mitarbeiter@firma-kranz.de · Betreff: Betriebsausflug

Liebe Kolleginnen und Kollegen,

wie jedes Jahr machen wir auch diesen Sommer einen Betriebsausflug. Er findet am Freitag, 27. Juni, statt. An diesem Tag ist das Büro geschlossen. Wer trotzdem arbeiten muss, sagt bitte seiner Abteilungsleiterin Bescheid.

Dieses Jahr fahren wir nicht in den Freizeitpark wie im letzten Jahr, sondern an den Bodensee. Wir treffen uns um 8 Uhr vor dem Firmengebäude. Ein Bus bringt uns nach Konstanz. Dort machen wir zuerst eine Führung durch die Altstadt und fahren dann mit dem Schiff zur Insel Mainau. Das Mittagessen dort bezahlt die Firma. Am Nachmittag hat jeder Zeit für sich. Um 18 Uhr fährt der Bus zurück.

Partner und Kinder dürfen gern mitkommen. Für sie müssen wir allerdings 25 Euro pro Person verlangen, Kinder unter 6 Jahren sind frei. Bitte tragen Sie sich bis 10. Juni in die Liste in der Küche ein.

Wer kein Fleisch isst oder eine Allergie hat, schreibt das bitte auch auf die Liste.

Ich freue mich auf einen schönen Tag mit Ihnen!
Claudia Weber, Personalabteilung"""),
 ("Der Betriebsausflug ist …",["im Juni."]),
 [("Am 27. Juni …",["arbeitet im Büro normalerweise niemand.","müssen alle Mitarbeiter mitfahren.","ist das Büro nur am Vormittag geöffnet."],0,"La oficina está cerrada; quien tenga que trabajar avisa."),
  ("Im letzten Jahr …",["waren sie in einem Freizeitpark.","waren sie am Bodensee.","gab es keinen Ausflug."],0,"«nicht in den Freizeitpark wie im letzten Jahr»."),
  ("Das Mittagessen …",["kostet die Mitarbeiter nichts.","muss jeder selbst bezahlen.","gibt es in Konstanz."],0,"Lo paga la empresa, en la isla de Mainau."),
  ("Für den Partner eines Mitarbeiters …",["muss man bezahlen.","ist der Ausflug kostenlos.","gibt es keinen Platz im Bus."],0,"25 € por persona."),
  ("Auf die Liste in der Küche soll man auch schreiben, …",["wenn man vegetarisch isst.","wann man nach Hause fahren möchte.","wie viele Kinder unter 6 Jahren man hat."],0,"Si no come carne o tiene alergias.")]),
 (("einen Babysitter oder eine Kinderbetreuung","""a  Studentin Marie (23)
Ich passe abends und am Wochenende auf Ihre Kinder auf. Erste-Hilfe-Kurs gemacht. 12 € pro Stunde.

b  Kita Wirbelwind
Freie Plätze für Kinder von 1 bis 3 Jahren. Mo–Fr 7–17 Uhr. Mittagessen aus der eigenen Küche.

c  Hausaufgabenhilfe „Lernfuchs“
Für Schulkinder der Klassen 1–6. Mo–Do 13–16 Uhr, mit Mittagessen.

d  Leih-Oma Brigitte
Ich bin Rentnerin und hole Ihr Kind gern vom Kindergarten ab. Nachmittags, kostenlos.

e  Ferienprogramm Sonnenkinder
In den Sommerferien: Ausflüge und Spiele für Kinder von 6 bis 12. Ganztags.

f  Au-pair-Agentur Welt
Wir vermitteln junge Menschen aus dem Ausland, die ein Jahr bei Ihnen wohnen und helfen."""),
 ("Familie Ruiz möchte am Samstagabend ins Theater gehen.","a"),
 [("Frau Sander arbeitet ganztags. Ihr Sohn ist 18 Monate alt.","b","Guardería de 1 a 3 años, hasta las 17 h."),
  ("Lars (9) braucht nach der Schule Hilfe bei den Hausaufgaben.","c","Ayuda con deberes para cursos 1–6."),
  ("Familie Becker möchte, dass eine junge Frau aus einem anderen Land bei ihnen lebt und mit den Kindern Deutsch spricht.","f","Au-pair del extranjero que vive con la familia."),
  ("Herr Noll kann seine Tochter (4) dienstags nicht vom Kindergarten abholen. Er hat wenig Geld.","d","Recoge al niño gratis por la tarde."),
  ("Frau Ernst sucht für ihr Kind (5) eine Betreuung in den Herbstferien.","X","La e es solo en verano y desde 6 años. No hay solución.")])),

A2(10,(("Leben ohne Auto auf dem Land","""Für die meisten Menschen auf dem Land ist ein Auto unverzichtbar. Nicht so für Familie Rohde aus Waldkirch, einem Dorf mit 800 Einwohnern im Schwarzwald. Vor drei Jahren haben Markus und Simone Rohde ihr Auto verkauft. „Es stand sowieso die meiste Zeit vor dem Haus“, sagt Markus Rohde. „Und es hat uns jeden Monat mehr als 300 Euro gekostet.“

Leicht ist das Leben ohne Auto nicht immer. Der Bus fährt nur alle zwei Stunden, am Sonntag gar nicht. Zur Arbeit fährt Simone Rohde deshalb mit dem E-Bike, 14 Kilometer pro Strecke – auch im Winter. Markus arbeitet als Programmierer meistens zu Hause. Einkaufen gehen die Rohdes einmal pro Woche mit einem großen Fahrradanhänger.

Für längere Fahrten gibt es seit letztem Jahr im Dorf ein Carsharing-Auto, das sich zwölf Familien teilen. Man reserviert es über eine App und bezahlt pro Kilometer. Die Idee dazu hatte Simone Rohde selbst. „Am Anfang dachten die Nachbarn, wir sind verrückt. Jetzt fragen uns immer mehr Leute, wie man mitmachen kann.“

Und die Kinder? Der zwölfjährige Jonas findet es manchmal blöd, wenn seine Freunde zum Fußballtraining gebracht werden und er mit dem Rad fahren muss. Seine Schwester Emma (9) sieht das anders: „Mit dem Fahrrad bin ich oft schneller, weil die Autos im Stau stehen.“"""),
 ("Familie Rohde wohnt …",["in einem kleinen Dorf."]),
 [("Die Rohdes haben ihr Auto verkauft, weil …",["sie es selten benutzt haben und es teuer war.","es kaputt war und die Reparatur zu viel gekostet hat.","sie in die Stadt gezogen sind."],0,"Estaba casi siempre parado y costaba más de 300 € al mes."),
  ("Simone Rohde fährt zur Arbeit …",["mit dem Elektrofahrrad.","mit dem Bus.","mit dem Carsharing-Auto."],0,"E-Bike, 14 km, incluso en invierno."),
  ("Das Carsharing-Auto …",["benutzen mehrere Familien zusammen.","gehört Familie Rohde allein.","kann man nur am Sonntag und nur kurz fahren."],0,"Lo comparten doce familias."),
  ("Die Nachbarn …",["interessieren sich inzwischen für das Carsharing.","finden die Rohdes immer noch verrückt.","haben das Carsharing erfunden."],0,"Cada vez más preguntan cómo participar."),
  ("Jonas …",["fährt nicht immer gern mit dem Fahrrad zum Training.","findet das Leben ohne Auto jeden Tag und bei jedem Wetter toll.","ist schneller als die Autos."],0,"Le parece una lata cuando a sus amigos los llevan. Lo de ser más rápida lo dice Emma.")]),
 (("im Bahnhof","""Hauptbahnhof · Übersicht

2. OG   Lounge (nur für Kunden mit Ticket 1. Klasse) · Büros der Bahnpolizei
1. OG   Gleise 1–12 · Wartebereich · Toiletten
EG      Reisezentrum (Fahrkarten, Beratung) · Bäckerei · Blumen · Apotheke · Fundbüro
UG      U-Bahn · Schließfächer · Gepäckaufbewahrung · Supermarkt (täglich 6–22 Uhr)"""),
 ("Sie wollen eine Fahrkarte nach München kaufen und haben Fragen.",["EG","1. OG","anderes Stockwerk"],0),
 [("Ihr Zug fährt in drei Stunden. Sie möchten Ihren großen Koffer nicht mitnehmen, wenn Sie in die Stadt gehen.",["EG","UG","anderes Stockwerk"],1,"Gepäckaufbewahrung / Schließfächer, UG."),
  ("Es ist Sonntagabend und Sie brauchen noch Milch für morgen.",["UG","EG","anderes Stockwerk"],0,"Supermarkt, todos los días hasta las 22 h, UG."),
  ("Man hat Ihnen im Zug die Tasche gestohlen.",["1. OG","EG","anderes Stockwerk"],2,"Bahnpolizei, 2. OG. La planta baja es la trampa de la oficina de objetos perdidos."),
  ("Sie haben Kopfschmerzen und brauchen eine Tablette.",["EG","1. OG","anderes Stockwerk"],0,"Apotheke, planta baja."),
  ("Sie müssen bis zur Abfahrt noch eine halbe Stunde warten und möchten sich hinsetzen. Sie fahren 2. Klasse.",["1. OG","2. OG","anderes Stockwerk"],0,"Wartebereich, 1. OG. La lounge del 2.º es solo para primera.")]),
 (("""Von: nadine.berg@mail.de · An: frank.berg@mail.de · Betreff: Wohnung für die Ferien

Hallo Frank,

ich habe heute endlich mit der Frau von der Ferienwohnung in Italien telefoniert. Die Wohnung ist vom 2. bis 16. August frei, also genau in unserer Zeit. Sie liegt nicht direkt am Meer, wie wir gehofft hatten, sondern ungefähr 20 Minuten zu Fuß. Dafür hat sie einen eigenen Garten und ist 200 Euro billiger als die Wohnung am Strand.

Es gibt zwei Schlafzimmer, eine Küche und sogar eine Waschmaschine. Bettwäsche und Handtücher müssen wir aber selbst mitbringen. Ich habe gefragt, ob man auch einen Hund mitbringen darf – kein Problem, sagt sie, wenn er nicht auf dem Sofa schläft!

Wir müssen bis Ende der Woche 30 Prozent bezahlen, den Rest dann bei der Ankunft. Ich schlage vor, dass wir die Wohnung nehmen. Die Kinder gehen sowieso nicht den ganzen Tag ins Wasser, und im Garten können sie spielen.

Was meinst du? Wenn du einverstanden bist, überweise ich morgen das Geld. Ach ja: Die Frau hat gesagt, dass die Autobahn am Brenner im August oft voll ist. Vielleicht sollten wir schon nachts losfahren.

Kuss
Nadine"""),
 ("Nadine hat …",["mit der Vermieterin telefoniert."]),
 [("Die Wohnung …",["ist zu Fuß 20 Minuten vom Meer entfernt.","liegt direkt am Strand.","ist teurer als die Wohnung am Strand."],0,"No está en la playa, está a 20 minutos y es 200 € más barata."),
  ("Was müssen sie selbst mitnehmen?",["Handtücher","eine Waschmaschine","Geschirr"],0,"Ropa de cama y toallas."),
  ("Der Hund …",["darf mitkommen.","darf nicht in die Wohnung.","darf auf dem Sofa schlafen."],0,"Sin problema, pero no en el sofá."),
  ("Bis Ende der Woche …",["müssen sie einen Teil des Preises bezahlen.","müssen sie alles bezahlen.","müssen sie sich entscheiden, ob sie den Hund mitnehmen."],0,"El 30 %, y el resto a la llegada."),
  ("Nadine schlägt vor, …",["in der Nacht zu fahren.","nicht über den Brenner zu fahren.","im Juli zu fahren."],0,"Porque la autopista del Brennero se llena en agosto.")]),
 (("eine Sportmöglichkeit","""a  Schwimmverein Delfin
Aquafitness für Seniorinnen und Senioren. Di und Do 10 Uhr, Hallenbad Süd.

b  Fußballclub Eintracht
Wir suchen Spielerinnen für unsere neue Frauenmannschaft. Training Mi 19 Uhr.

c  Yoga im Park
Jeden Samstag 8 Uhr, kostenlos, keine Anmeldung. Nur bei gutem Wetter.

d  Boxstudio Ring
Fitnessboxen für Anfänger. Mo–Fr 18–20 Uhr. Probetraining kostenlos.

e  Tennisclub Rot-Weiß
Kurse für Kinder ab 5 Jahren. Schläger können geliehen werden.

f  Ruderclub Germania
Rudern auf dem Rhein. Nur für Mitglieder mit Erfahrung."""),
 ("Frau Kühn (70) möchte vormittags im Wasser Sport machen.","a"),
 [("Lea möchte in einem Team spielen.","b","Equipo femenino de fútbol."),
  ("Herr Ahmadi hat nach der Arbeit Zeit und möchte einen Kampfsport ausprobieren, ohne gleich viel zu bezahlen.","d","Boxeo, prueba gratis por la tarde."),
  ("Petra möchte am Wochenende morgens draußen Sport machen und dabei kein Geld ausgeben.","c","Yoga gratis los sábados por la mañana."),
  ("Herr Lang möchte das Rudern lernen.","X","El club de remo es solo para socios con experiencia. No hay solución."),
  ("Familie Ott sucht für ihre Tochter (6) einen Sport. Sie möchte noch keine teure Ausrüstung kaufen.","e","Tenis infantil desde 5 años, raquetas prestadas.")])),
]
A2_LESEN+=[
A2(11,(("Ein Kiosk als Treffpunkt","""Wenn morgens um sechs die Rollläden des kleinen Kiosks an der Ecke Bergstraße hochgehen, warten oft schon die ersten Kunden. Seit 22 Jahren verkauft Dragan Petrović hier Zeitungen, Zigaretten, Brötchen und Süßigkeiten. Doch eigentlich verkauft er noch viel mehr: Zeit zum Reden.

„Viele meiner Kunden wohnen allein“, erzählt der 58-Jährige, der als junger Mann aus Serbien nach Köln gekommen ist. „Für manche bin ich der einzige Mensch, mit dem sie am Tag sprechen.“ Deshalb steht vor dem Kiosk eine kleine Bank, und im Winter gibt es für Stammkunden einen Kaffee gratis.

Petrović kennt die Sorgen seiner Nachbarn. Er nimmt Pakete an, wenn jemand nicht zu Hause ist, bewahrt Schlüssel für Handwerker auf und hat schon mehr als einmal den Notarzt gerufen, als ein älterer Kunde nicht wie gewohnt zum Zeitungkaufen kam.

Reich wird er mit seinem Kiosk nicht. Zeitungen kaufen immer weniger Menschen, und den Supermarkt gegenüber gibt es seit fünf Jahren. Trotzdem will er weitermachen, solange es geht. „Meine Tochter sagt, ich soll endlich Urlaub machen“, lacht er. Einmal war er in den letzten zehn Jahren weg, zwei Wochen in seiner alten Heimat. In dieser Zeit hat sein Neffe den Kiosk übernommen. „Danach haben mir die Kunden gesagt, dass ich nie wieder so lange wegfahren darf.“"""),
 ("Der Kiosk öffnet …",["früh am Morgen."]),
 [("Für viele Kunden ist Herr Petrović wichtig, weil …",["sie sonst kaum mit jemandem sprechen.","er billiger ist als der Supermarkt.","er ihnen Zeitungen nach Hause bringt."],0,"Para algunos es la única persona con la que hablan al día."),
  ("Im Winter …",["bekommen Stammkunden kostenlos Kaffee.","ist der Kiosk geschlossen.","steht vor dem Kiosk eine Bank."],0,"Café gratis para clientes fijos. El banco está todo el año."),
  ("Herr Petrović …",["hilft seinen Nachbarn auf verschiedene Weise.","ist Arzt von Beruf.","bringt jeden Tag Pakete für das Dorf zur Post."],0,"Recoge paquetes, guarda llaves, llamó al médico de urgencias."),
  ("Dass Herr Petrović weniger verdient, liegt auch daran, dass …",["es in der Nähe einen Supermarkt gibt.","er so oft Urlaub macht.","er so viel Obst und Gemüse an Kunden verschenkt."],0,"Menos periódicos y el súper de enfrente."),
  ("Als Herr Petrović in Serbien war, …",["hat ein Verwandter im Kiosk gearbeitet.","war der Kiosk zwei Wochen zu.","hat seine Tochter den Kiosk übernommen."],0,"Su sobrino (Neffe) se encargó.")]),
 (("in der Universität","""Universität · Hauptgebäude · Wegweiser

4. OG   Institut für Sprachen · Sprachlabor · Prüfungsamt
3. OG   Bibliothek (Lesesäle, Kopierer) · Computerraum
2. OG   Hörsäle 201–210 · Studierendenvertretung (AStA)
1. OG   Studienberatung · International Office (Austausch, Stipendien) · Studentenwerk (Wohnheime, BAföG)
EG      Information · Mensa · Cafeteria · Buchhandlung"""),
 ("Sie haben Hunger und möchten zu Mittag essen.",["EG","2. OG","anderes Stockwerk"],0),
 [("Sie möchten ein Semester in Spanien studieren und brauchen Informationen.",["1. OG","4. OG","anderes Stockwerk"],0,"Austausch, International Office, 1. OG. La 4.ª es la trampa de «Sprachen»."),
  ("Sie suchen ein Zimmer im Studentenwohnheim.",["EG","1. OG","anderes Stockwerk"],1,"Studentenwerk (Wohnheime), 1. OG."),
  ("Sie müssen sich für eine Prüfung anmelden.",["2. OG","3. OG","anderes Stockwerk"],2,"Prüfungsamt, 4. OG."),
  ("Sie möchten ein paar Seiten aus einem Buch kopieren.",["3. OG","EG","anderes Stockwerk"],0,"Kopierer en la biblioteca, 3. OG. La planta baja es la trampa de la librería."),
  ("Sie haben eine Vorlesung im Raum 205.",["2. OG","1. OG","anderes Stockwerk"],0,"Hörsäle 201–210, 2. OG.")]),
 (("""Von: info@zahnarzt-dr-hoff.de · An: m.kaiser@web.de · Betreff: Ihr Termin am 12. März

Sehr geehrter Herr Kaiser,

leider müssen wir Ihren Termin am Mittwoch, 12. März, um 9 Uhr absagen. Dr. Hoff ist krank und wird bis Ende nächster Woche nicht in der Praxis sein. Wir bitten um Entschuldigung.

Wir können Ihnen folgende neue Termine anbieten: Montag, 17. März, um 8.30 Uhr oder Donnerstag, 20. März, um 16 Uhr. Beide Termine sind bei Dr. Hoff. Falls Sie früher behandelt werden möchten, weil Sie Schmerzen haben, kann Sie auch unsere Kollegin Dr. Laurin nächste Woche untersuchen. Sie hat am Dienstag, 18. März, noch einen Termin um 11 Uhr frei.

Bitte rufen Sie uns an oder antworten Sie auf diese E-Mail, damit wir den Termin reservieren können. Die Praxis ist von Montag bis Freitag von 8 bis 13 Uhr telefonisch erreichbar, am Nachmittag nur am Dienstag und Donnerstag.

Bitte denken Sie daran: Ab April brauchen wir bei jedem Termin Ihre neue Versichertenkarte. Ihre alte Karte ist nur noch bis 31. März gültig.

Mit freundlichen Grüßen
Ihr Praxisteam Dr. Hoff"""),
 ("Die Praxis …",["sagt einen Termin ab."]),
 [("Herr Kaiser kann am 12. März nicht zum Zahnarzt, weil …",["der Arzt krank ist.","er selbst krank ist.","die Praxis Urlaub hat."],0,"Dr. Hoff está enfermo."),
  ("Wenn Herr Kaiser zu Dr. Hoff möchte, …",["kann er am 17. oder am 20. März kommen.","muss er mit seinem Besuch bis Ende April warten.","kann er am 18. März kommen."],0,"Las dos citas con Dr. Hoff. El 18 es con Dr. Laurin."),
  ("Dr. Laurin …",["arbeitet in derselben Praxis.","ist auch krank.","hat nur am Nachmittag Termine."],0,"«unsere Kollegin». Su hueco es a las 11 h."),
  ("Am Mittwochnachmittag …",["kann man die Praxis nicht anrufen.","ist die Praxis telefonisch erreichbar.","hat Dr. Laurin Termine frei."],0,"Por la tarde solo martes y jueves."),
  ("Herr Kaiser soll …",["beim nächsten Besuch ab April eine neue Karte zeigen.","seine alte Versichertenkarte sofort mit der Post zurückschicken.","bis 31. März eine neue Karte bestellen."],0,"Desde abril necesitan la nueva tarjeta.")]),
 (("ein Geschenk","""a  Kochschule Würze
Gutscheine für Kochkurse: thailändisch, italienisch, vegetarisch. Für Anfänger und Profis.

b  Ballonfahrten Hoch hinaus
Eine Stunde über dem Rheintal schweben – ein Erlebnis für zwei! Mai bis September.

c  Buchhandlung Seitenweise
Bücher für jedes Alter, auch Hörbücher. Wir packen Ihr Geschenk schön ein.

d  Spielwaren Kunterbunt
Spiele, Puzzles und Bastelsachen für Kinder bis 12 Jahre.

e  Musicaltheater
Karten für „Der König der Löwen“, Geschenkgutschein inklusive Hotel.

f  Weinhandlung Rebe
Weine aus Deutschland und Europa. Probierabende jeden Freitag."""),
 ("Herr Klein sucht etwas für seinen Neffen (8), der gern bastelt.","d"),
 [("Frau Meier möchte ihrem Mann etwas schenken, das sie im Sommer zusammen erleben können.","b","Paseo en globo para dos, de mayo a septiembre."),
  ("Tom möchte seiner Schwester etwas schenken. Sie kocht gern und will Neues ausprobieren.","a","Vales para cursos de cocina."),
  ("Oma Grete hört schlecht und kann nicht mehr gut sehen. Ihre Enkelin sucht etwas für sie.","X","Los audiolibros (c) no sirven si oye mal; nada encaja. No hay solución."),
  ("Herr Braun möchte seinen Eltern zum Hochzeitstag eine Reise in eine andere Stadt mit Abendprogramm schenken.","e","Entradas de musical con hotel."),
  ("Lina sucht ein Geschenk für ihren Vater, der gern liest und ungern Geschenke selbst einpackt.","c","Libros y envoltorio de regalo.")])),

A2(12,(("Ein Garten auf dem Dach","""Mitten in Frankfurt, auf dem Dach eines Parkhauses, wachsen Tomaten, Salat und Erdbeeren. Wo früher nur grauer Beton war, gibt es heute 60 Hochbeete, ein paar Apfelbäume in großen Kübeln und sogar Bienenkästen. Der Dachgarten gehört einem Verein, der vor vier Jahren von Nachbarn gegründet wurde.

„Wir hatten alle keinen Garten und wollten trotzdem eigenes Gemüse“, erzählt Vereinsmitglied Ayşe Kaya. Der Besitzer des Parkhauses war zuerst skeptisch, weil er Angst hatte, dass das Dach das Gewicht nicht tragen kann. Ein Ingenieur hat das Dach dann geprüft: kein Problem. Jetzt bezahlt der Verein eine kleine Miete, und der Besitzer bekommt als Dank jede Woche einen Korb mit Gemüse.

Jedes Mitglied hat ein eigenes Beet, um das es sich kümmern muss. Die Apfelbäume und die Bienen gehören allen. Im Sommer muss jeden Tag jemand gießen, deshalb gibt es einen Plan, auf dem sich die Mitglieder eintragen. Wer in den Urlaub fährt, sucht sich selbst eine Vertretung.

Inzwischen ist der Garten so beliebt, dass über 100 Menschen auf der Warteliste stehen. Neue Beete gibt es leider nicht, weil das Dach voll ist. Der Verein sucht deshalb nach einem zweiten Dach. Ein Supermarkt in der Nähe hat schon Interesse gezeigt."""),
 ("Der Garten ist …",["auf einem Parkhaus."]),
 [("Der Verein wurde gegründet, weil …",["die Mitglieder keinen eigenen Garten hatten.","das Parkhaus leer war.","man in Frankfurt kein Gemüse kaufen kann."],0,"«Wir hatten alle keinen Garten»."),
  ("Der Besitzer des Parkhauses …",["hatte am Anfang Sorgen wegen des Dachs.","hat den Garten auf dem Dach selbst geplant.","bekommt keine Miete."],0,"Temía que el techo no aguantara. Sí recibe alquiler y una cesta."),
  ("Die Apfelbäume …",["gehören allen Mitgliedern zusammen.","gehören Frau Kaya.","wachsen hinter dem Haus direkt im Boden."],0,"Árboles y abejas son de todos; están en macetas grandes."),
  ("Wenn ein Mitglied in den Urlaub fährt, …",["muss es jemanden finden, der für es gießt.","gießt der Besitzer des Parkhauses.","gießt niemand."],0,"Busca él mismo un sustituto."),
  ("In Zukunft …",["möchte der Verein ein weiteres Dach nutzen.","bekommt jeder auf der Warteliste ein Beet.","verkauft der Verein Gemüse im Supermarkt."],0,"Buscan un segundo tejado; un súper está interesado.")]),
 (("im Einkaufszentrum","""Einkaufszentrum Rheinpark · Wegweiser

2. OG   Kino · Fitnessstudio · Restaurants (Pizza, Asiatisch, Burger) · Kinderspielland
1. OG   Mode (Damen, Herren, Kinder) · Schuhe · Optiker · Hörgeräte
EG      Supermarkt · Drogerie · Apotheke · Post und Paketstation · Information
UG      Parkhaus · Autowäsche · Fahrradreparatur · Getränkemarkt"""),
 ("Sie möchten einen Film sehen.",["2. OG","1. OG","anderes Stockwerk"],0),
 [("Ihre Mutter hört nicht mehr gut.",["1. OG","EG","anderes Stockwerk"],0,"Hörgeräte, 1. OG. La planta baja es la trampa de la farmacia."),
  ("Sie müssen ein Paket zurückschicken.",["UG","EG","anderes Stockwerk"],1,"Paketstation, planta baja."),
  ("Ihr Auto ist sehr schmutzig.",["EG","2. OG","anderes Stockwerk"],2,"Autowäsche, UG."),
  ("Sie möchten zehn Kisten Wasser für eine Party kaufen.",["EG","UG","anderes Stockwerk"],1,"Getränkemarkt, UG. El súper de la planta baja es la trampa."),
  ("Sie möchten einkaufen und Ihre Kinder (4 und 6) sollen in der Zeit spielen.",["1. OG","2. OG","anderes Stockwerk"],1,"Kinderspielland, 2. OG.")]),
 (("""Von: s.mueller@gmx.at · An: daniela.k@web.de · Betreff: Neuigkeiten aus Graz

Liebe Dani,

lange habe ich nichts von mir hören lassen, entschuldige! Die letzten Monate waren wirklich anstrengend. Wie du weißt, habe ich im Januar meine Stelle in Wien gekündigt. Eigentlich wollte ich ein paar Monate Pause machen und reisen, aber dann hat mir eine Freundin von einer Stelle in einer Agentur in Graz erzählt. Ich habe mich beworben – und sie haben mich genommen!

Seit März arbeite ich jetzt also in Graz. Die Arbeit ist interessanter als die alte, und meine Kollegen sind sehr nett. Ich verdiene zwar etwas weniger, aber die Wohnungen hier sind auch viel billiger als in Wien. Ich habe eine schöne Altbauwohnung gefunden, mit hohen Decken und einem kleinen Balkon. Leider liegt sie an einer lauten Straße, deshalb schlafe ich im Wohnzimmer, das nach hinten zum Hof geht.

Die Reise habe ich übrigens nicht ganz vergessen: Im September habe ich drei Wochen Urlaub und fahre mit dem Zug durch Skandinavien.

Hast du nicht Lust, mich bald zu besuchen? Am besten im Juni, da gibt es hier ein großes Stadtfest. Platz habe ich genug, du kannst im Schlafzimmer schlafen, und ich nehme das Sofa.

Liebe Grüße
Sabine"""),
 ("Sabine wohnt jetzt …",["in Graz."]),
 [("Nach der Kündigung …",["hat Sabine schnell eine neue Stelle gefunden.","ist Sabine ein paar Monate gereist.","hat Sabine in Wien weitergearbeitet."],0,"Quería viajar, pero encontró trabajo en Graz y empezó en marzo."),
  ("Bei der neuen Arbeit …",["verdient Sabine weniger als vorher.","gefallen Sabine die Kollegen nicht.","ist die Arbeit langweiliger."],0,"Gana algo menos, pero la vivienda es más barata."),
  ("Sabine schläft im Wohnzimmer, weil …",["es dort ruhiger ist.","das Schlafzimmer zu klein ist.","das Schlafzimmer keinen Balkon hat."],0,"La calle es ruidosa; el salón da al patio."),
  ("Im September …",["macht Sabine eine Zugreise.","besucht Sabine Dani.","gibt es in Graz ein Stadtfest."],0,"Tres semanas en tren por Escandinavia. El festival es en junio."),
  ("Wenn Dani kommt, …",["schläft Sabine auf dem Sofa.","schläft Dani im Wohnzimmer.","muss sie ein Hotel nehmen."],0,"Dani en el dormitorio, Sabine en el sofá.")]),
 (("einen Handwerker oder eine Hilfe im Haus","""a  Malerbetrieb Pinsel
Wir streichen Wohnungen und Treppenhäuser. Kostenloser Kostenvoranschlag.

b  Umzugshilfe Starke Jungs
Zwei Studenten helfen beim Tragen – mit oder ohne Transporter. Auch am Wochenende.

c  Hausmeisterservice Rundum
Rasen mähen, Schnee räumen, kleine Reparaturen. Für Häuser mit Garten.

d  Computerhilfe Klick
Ihr Laptop ist langsam? Ihr Drucker druckt nicht? Wir kommen zu Ihnen nach Hause.

e  Putzteam Glanz
Reinigung von Wohnungen und Büros, einmal oder regelmäßig.

f  Schlüsseldienst Fix
Tür zu, Schlüssel weg? Wir öffnen Ihre Tür – Tag und Nacht."""),
 ("Herr Lehmann hat sich ausgesperrt. Es ist 23 Uhr.","f"),
 [("Frau Schütz ist 80 und hat ein Haus mit großem Garten. Sie schafft die Gartenarbeit nicht mehr.","c","Cortar césped, quitar nieve, para casas con jardín."),
  ("Familie Arslan zieht am Samstag um und braucht Leute, die die Kisten tragen.","b","Ayuda para cargar, también el fin de semana."),
  ("Herr Pohl möchte, dass jemand jede Woche seine Wohnung sauber macht.","e","Limpieza regular."),
  ("Lisa möchte ihr Wohnzimmer gelb streichen lassen und vorher wissen, was es kostet.","a","Pintores con presupuesto gratis."),
  ("Frau Roth hat eine neue Küche gekauft und braucht jemanden, der sie in ihrer Wohnung aufbaut.","X","Ningún anuncio monta cocinas: la b solo carga cajas y muebles. No hay solución.")])),
]
A2_LESEN+=[
A2(13,(("Die Bücherzelle","""Früher hat man hier telefoniert, heute leiht man hier Bücher aus: In Oberdorf steht seit zwei Jahren eine alte gelbe Telefonzelle, die zu einer kleinen Bibliothek geworden ist. Auf fünf Regalen stehen Romane, Kinderbücher, Kochbücher und Reiseführer. Jeder darf Bücher mitnehmen und eigene Bücher hineinstellen. Ausweis, Gebühren oder Öffnungszeiten gibt es nicht.

Die Idee hatte die pensionierte Lehrerin Renate Hagen. „In unserem Dorf gibt es keine Bücherei mehr, und die nächste Buchhandlung ist 15 Kilometer entfernt“, erklärt sie. Die Telefongesellschaft hat die Zelle für einen symbolischen Euro verkauft. Ein Schreiner aus dem Ort hat die Regale gebaut, ohne Geld dafür zu nehmen.

Frau Hagen kümmert sich zweimal pro Woche um die Zelle. Sie sortiert die Bücher und nimmt Bücher heraus, die kaputt oder sehr alt sind. „Manchmal stellen Leute ganze Kisten mit alten Zeitschriften hinein. Die müssen wir leider wegwerfen, sonst ist kein Platz mehr für Bücher.“

Besonders beliebt sind Krimis und Kinderbücher. Die Kinderbücher sind oft schon nach einem Tag weg. Frau Hagen hat beobachtet, dass manche Leute die Zelle nicht nur zum Lesen besuchen: „Hier treffen sich Nachbarn und empfehlen sich gegenseitig Bücher.“ Weil das Projekt so gut ankommt, möchte das Nachbardorf jetzt auch eine Bücherzelle aufstellen."""),
 ("Die Bücherzelle steht …",["in Oberdorf."]),
 [("In der Bücherzelle …",["kann man kostenlos Bücher mitnehmen.","muss man am Eingang einen Ausweis zeigen.","kann man auch telefonieren."],0,"Sin carné, sin tasas, sin horario."),
  ("Frau Hagen hatte die Idee, weil …",["es im Dorf keine Bibliothek mehr gibt.","sie als Lehrerin viele Bücher hatte.","die Telefongesellschaft sie gefragt hat."],0,"Ya no hay biblioteca y la librería está a 15 km."),
  ("Die Regale …",["hat ein Handwerker kostenlos gebaut.","hat Frau Hagen selbst gebaut.","hat die Telefongesellschaft bezahlt."],0,"Un carpintero del pueblo, sin cobrar."),
  ("Alte Zeitschriften …",["werden weggeworfen.","sind besonders beliebt.","kommen in ein extra Regal."],0,"Hay que tirarlas por falta de sitio."),
  ("Die Bücherzelle ist auch …",["ein Ort, an dem sich Nachbarn treffen.","im Nachbardorf schon sehr bekannt.","nur für Kinder interessant."],0,"Allí se encuentran los vecinos y se recomiendan libros.")]),
 (("im Kaufhaus","""Kaufhaus Kaiser · Wegweiser

5. OG   Restaurant · Friseur · Reisebüro
4. OG   Multimedia (Computer, Handys, Fernseher) · Musikinstrumente · Fotoservice
3. OG   Spielwaren · Babyausstattung (Kinderwagen, Autositze) · Kindermode
2. OG   Herrenmode · Sport (Fahrräder, Camping, Bademode) · Koffer
1. OG   Damenmode · Wäsche · Schuhe · Änderungsschneiderei
EG      Parfüm · Uhren und Schmuck · Lederwaren (Taschen, Gürtel) · Kundenservice"""),
 ("Sie möchten Ihre Haare schneiden lassen.",["4. OG","5. OG","anderes Stockwerk"],1),
 [("Ihre Freundin bekommt ein Baby. Sie wollen ihr einen Kinderwagen schenken.",["3. OG","EG","anderes Stockwerk"],0,"Babyausstattung, 3. OG."),
  ("Sie fahren im Sommer zelten und brauchen ein Zelt.",["2. OG","4. OG","anderes Stockwerk"],0,"Camping, 2. OG."),
  ("Sie möchten eine Handtasche für Ihre Mutter.",["1. OG","2. OG","anderes Stockwerk"],2,"Lederwaren (Taschen), planta baja."),
  ("Sie möchten Bilder von Ihrem Handy auf Papier haben.",["4. OG","EG","anderes Stockwerk"],0,"Fotoservice, 4. OG."),
  ("Ihr neues Kleid ist zu lang.",["1. OG","3. OG","anderes Stockwerk"],0,"Änderungsschneiderei, 1. OG.")]),
 (("""Von: kai.hoffmann@freenet.de · An: m.brenner@stadt-ulm.de · Betreff: Ihr Brief vom 3. Mai

Sehr geehrter Herr Brenner,

vielen Dank für Ihren Brief vom 3. Mai. Sie schreiben, dass ich für mein Auto noch keinen Anwohnerparkausweis habe und deshalb in der Kleiststraße nicht parken darf. Ich glaube, hier gibt es ein Missverständnis.

Ich habe den Parkausweis schon im März beantragt, direkt nachdem ich in die Kleiststraße gezogen bin. Damals hat man mir im Bürgerbüro gesagt, dass es etwa vier Wochen dauert, bis ich ihn mit der Post bekomme. Bis heute habe ich aber nichts bekommen. Eine Kopie meines Antrags schicke ich Ihnen im Anhang.

Ich habe in den letzten Wochen zweimal einen Strafzettel bekommen, insgesamt 60 Euro. Ich finde es nicht richtig, dass ich das bezahlen soll, weil der Fehler nicht bei mir liegt. Können Sie bitte prüfen, ob die Strafzettel zurückgenommen werden können?

Außerdem möchte ich wissen, wann ich den Ausweis endlich bekomme. Kann ich ihn vielleicht direkt im Bürgerbüro abholen? Ich arbeite bis 17 Uhr, deshalb wäre ein Termin am Donnerstag ideal, weil das Büro da bis 19 Uhr offen hat.

Mit freundlichen Grüßen
Kai Hoffmann"""),
 ("Herr Hoffmann antwortet auf …",["einen Brief der Stadt."]),
 [("Herr Hoffmann …",["hat den Parkausweis schon vor Wochen beantragt.","hat vergessen, den Parkausweis zu beantragen.","hat den Parkausweis verloren."],0,"Lo pidió en marzo al mudarse."),
  ("Im Bürgerbüro hat man ihm gesagt, dass …",["er den Ausweis nach ungefähr einem Monat bekommt.","er den Ausweis selbst abholen muss.","er nicht in der Kleiststraße parken darf."],0,"Unas cuatro semanas, por correo."),
  ("Herr Hoffmann möchte, dass …",["er die Strafzettel nicht bezahlen muss.","die Stadt ihm die 60 Euro wieder zurückgibt.","die Strafzettel geteilt werden."],0,"Pide que se anulen las multas."),
  ("Mit seinem Brief schickt Herr Hoffmann …",["eine Kopie seines Antrags.","die Strafzettel.","seinen Mietvertrag."],0,"«Eine Kopie meines Antrags schicke ich Ihnen im Anhang»."),
  ("Herr Hoffmann möchte …",["den Ausweis an einem Donnerstag im Büro abholen.","den Ausweis mit der Post bekommen.","bis 17 Uhr ins Bürgerbüro kommen."],0,"Los jueves abren hasta las 19 h y él trabaja hasta las 17.")]),
 (("eine Wohnung oder ein Haus","""a  Haus am Waldrand
5 Zimmer, Garten, Garage. 30 Minuten bis zur Stadt. Nur an Familien.

b  Möbliertes Apartment
Für 3–12 Monate. Zentrale Lage, alles inklusive: Strom, Internet, Reinigung.

c  Seniorenwohnung „Sonnenhof“
2 Zimmer, barrierefrei, Hausnotruf. Für Menschen ab 60 Jahren.

d  WG-Zimmer
In netter 4er-WG, Nähe Uni. Wir suchen jemanden, der gern kocht!

e  Dachwohnung im Zentrum
3 Zimmer, 4. Stock ohne Aufzug, große Terrasse. Keine Haustiere.

f  Hausboot im Hafen
Ungewöhnlich wohnen! 1 Zimmer, Küche, Bad. Ab sofort, unbefristet."""),
 ("Familie Koller hat drei Kinder und einen Hund und möchte im Grünen wohnen.","a"),
 [("Herr Okafor kommt für ein halbes Jahr beruflich in die Stadt und möchte keine Möbel kaufen.","b","Amueblado de 3 a 12 meses."),
  ("Frau Lenz ist 72 und sitzt im Rollstuhl.","c","Sin barreras, para mayores de 60."),
  ("Moritz studiert und möchte mit anderen zusammenwohnen.","d","WG junto a la universidad."),
  ("Herr und Frau Graf suchen eine Wohnung in der Stadt mit Balkon oder Terrasse für sich und ihre Katze.","X","La e tiene terraza pero no admite animales. No hay solución."),
  ("Jana möchte einmal etwas ganz anderes ausprobieren und am Wasser wohnen.","f","Casa flotante en el puerto.")])),

A2(14,(("Neue Heimat im Fußballverein","""Als Samir Haidari vor sechs Jahren aus Afghanistan nach Deutschland kam, sprach er kein Wort Deutsch. Er war 15, ohne Familie, und wohnte in einem Heim in Bielefeld. „Ich war sehr allein“, erinnert er sich. Das änderte sich, als ein Betreuer ihn zum Training des SV Brackwede mitnahm.

„Fußball verstehen alle, auch ohne Sprache“, sagt Trainer Uwe Kramer. Er hat damals nicht viel gefragt, sondern Samir einfach mitspielen lassen. Nach dem Training haben ihn die anderen Spieler oft mit zum Essen genommen. „Dort habe ich mehr Deutsch gelernt als im Kurs“, lacht Samir.

Heute ist Samir 21 und macht eine Ausbildung als Elektriker. Den Ausbildungsplatz hat er über den Verein bekommen: Der Vater eines Mitspielers hat eine Elektrofirma. Im Verein spielt Samir immer noch, inzwischen in der ersten Mannschaft. Außerdem trainiert er zweimal pro Woche die Kinder unter zehn Jahren.

Der Verein hat in den letzten Jahren über 30 junge Geflüchtete aufgenommen. Nicht alles war einfach: Manche Eltern hatten am Anfang Bedenken, und es gab Streit über Trainingszeiten im Ramadan. „Aber wir haben immer eine Lösung gefunden“, sagt Kramer. Für seine Arbeit hat der Verein im letzten Jahr einen Preis der Stadt bekommen. Das Geld soll in einen neuen Rasenplatz fließen."""),
 ("Samir kam mit 15 Jahren …",["nach Deutschland."]),
 [("Am Anfang in Deutschland …",["fühlte sich Samir sehr einsam.","wohnte Samir bei seiner Familie.","konnte Samir schon etwas Deutsch."],0,"«Ich war sehr allein», sin familia y sin alemán."),
  ("Deutsch gelernt hat Samir vor allem …",["mit den anderen Spielern.","im Deutschkurs an der Volkshochschule.","beim Trainer."],0,"En las comidas después del entreno, más que en el curso."),
  ("Seinen Ausbildungsplatz …",["hat Samir durch Kontakte im Verein gefunden.","hat ihm der Trainer gegeben.","hat er im Heim gefunden."],0,"El padre de un compañero tiene una empresa de electricidad."),
  ("Heute …",["trainiert Samir auch Kinder.","spielt Samir nicht mehr Fußball.","ist Samir Trainer der ersten Mannschaft."],0,"Juega en el primer equipo y entrena a los menores de diez."),
  ("Mit dem Geld aus dem Preis …",["will der Verein einen neuen Platz bauen.","bezahlt der Verein Deutschkurse.","kauft der Verein neue Trikots."],0,"«ein neuer Rasenplatz».")]),
 (("im Theater","""Staatstheater · Wegweiser

3. OG   Rang (Plätze 400–600) · Bar „Oben“ · Toiletten
2. OG   Kleine Bühne (Studio) · Theaterpädagogik (Kurse für Kinder und Jugendliche)
1. OG   Großes Haus: Parkett (Plätze 1–399) · Foyer mit Ausstellung
EG      Theaterkasse · Abendkasse · Garderobe · Theatershop (Bücher, CDs, Programmhefte)
UG      Theaterrestaurant „Kulisse“ · Toiletten · Aufzug zu allen Etagen"""),
 ("Sie möchten Ihren Mantel abgeben.",["EG","1. OG","anderes Stockwerk"],0),
 [("Sie haben eine Karte für Platz 512.",["1. OG","3. OG","anderes Stockwerk"],1,"Rang, plazas 400–600, 3. OG."),
  ("Ihre Tochter (13) möchte Theater spielen lernen.",["2. OG","EG","anderes Stockwerk"],0,"Theaterpädagogik, cursos para jóvenes, 2. OG."),
  ("Sie möchten vor der Vorstellung zu Abend essen.",["EG","3. OG","anderes Stockwerk"],2,"Restaurante Kulisse, UG. La 3.ª es solo un bar."),
  ("Sie möchten Karten für nächsten Monat kaufen.",["EG","1. OG","anderes Stockwerk"],0,"Theaterkasse, planta baja."),
  ("Sie möchten sich in der Pause Fotos von alten Aufführungen ansehen.",["2. OG","1. OG","anderes Stockwerk"],1,"Foyer mit Ausstellung, 1. OG.")]),
 (("""Von: g.schulte@web.de · An: hv-schmidt@immo-mail.de · Betreff: Probleme in der Wohnung

Sehr geehrte Frau Schmidt,

leider muss ich Ihnen wieder schreiben, weil es in meiner Wohnung im Gartenweg 4 mehrere Probleme gibt.

Erstens funktioniert die Heizung im Badezimmer seit zwei Wochen nicht mehr. Im Wohnzimmer und in der Küche ist alles in Ordnung, aber im Bad ist es morgens sehr kalt. Ich habe schon selbst versucht, die Heizung zu entlüften, das hat aber nichts gebracht.

Zweitens ist das Licht im Treppenhaus im zweiten Stock kaputt. Das ist gefährlich, besonders für Frau Werner aus dem dritten Stock, die nicht mehr gut sehen kann. Ich habe schon eine Lampe gekauft, aber ich komme ohne Leiter nicht an die Decke.

Und drittens: Seit Anfang des Monats stehen im Hof drei alte Fahrräder, die niemandem zu gehören scheinen. Sie stehen genau vor den Mülltonnen, sodass man kaum noch daran vorbeikommt.

Könnten Sie bitte einen Handwerker schicken? Ich bin diese Woche jeden Tag ab 15 Uhr zu Hause, am Freitag den ganzen Tag. Wenn es Ihnen lieber ist, kann der Handwerker auch den Schlüssel bei meinem Nachbarn, Herrn Ali, abholen.

Vielen Dank im Voraus!
Mit freundlichen Grüßen
Gerd Schulte"""),
 ("Herr Schulte schreibt an …",["die Hausverwaltung."]),
 [("Die Heizung …",["funktioniert nur im Bad nicht.","ist in der ganzen Wohnung kaputt.","hat Herr Schulte schon repariert."],0,"En salón y cocina va bien. Intentó purgarla sin éxito."),
  ("Das Licht im Treppenhaus …",["kann Herr Schulte nicht selbst wechseln.","hat Frau Werner kaputt gemacht.","ist im dritten Stock kaputt."],0,"Ha comprado una bombilla pero no llega sin escalera. Está roto en el 2.º piso."),
  ("Die Fahrräder im Hof …",["stören, weil sie vor den Mülltonnen stehen.","gehören Herrn Ali.","sind kaputt."],0,"Bloquean el paso a los cubos."),
  ("Herr Schulte ist …",["am Freitag den ganzen Tag zu Hause.","jeden Vormittag zu Hause.","diese Woche wegen einer Reise nicht zu Hause."],0,"A partir de las 15 h cada día, y el viernes todo el día."),
  ("Der Handwerker kann …",["den Schlüssel beim Nachbarn bekommen.","jederzeit in die Wohnung gehen.","den Schlüssel bei Frau Schmidt abholen."],0,"Con el vecino, Herrn Ali.")]),
 (("Hilfe beim Lernen","""a  Mathe-Nachhilfe Plus
Einzelunterricht für Schüler der Klassen 5–13 bei Ihnen zu Hause.

b  Sprachcafé International
Jeden Mittwochabend: Deutsch sprechen üben mit Muttersprachlern. Kostenlos.

c  Fahrschule Grünes Licht
Theorieunterricht auch auf Englisch, Arabisch und Türkisch.

d  Lernwerkstatt
Prüfungsvorbereitung für das Goethe-Zertifikat B1. Samstags, 6 Wochen.

e  Seniorenakademie
Computerkurse für Menschen ab 60: E-Mails, Fotos, Videotelefonie.

f  Musikschule Klangvoll
Klavier und Gitarre für Kinder und Erwachsene. Erste Stunde gratis."""),
 ("Leon (14) hat schlechte Noten in Mathematik.","a"),
 [("Frau Popescu macht im Sommer die B1-Prüfung und arbeitet unter der Woche.","d","Preparación B1 los sábados."),
  ("Herr Said spricht noch nicht gut Deutsch und möchte den Führerschein machen.","c","Teoría en otros idiomas."),
  ("Opa Walter möchte mit seinen Enkeln in Kanada per Video sprechen.","e","Videollamadas, para mayores de 60."),
  ("Tina hat Deutsch gelernt, möchte aber mehr mit Deutschen reden – ohne etwas zu bezahlen.","b","Café de idiomas gratis."),
  ("Herr Kunz möchte Schlagzeug spielen lernen.","X","La escuela de música solo ofrece piano y guitarra. No hay solución.")])),
]
A2_LESEN+=[
A2(15,(("Zwei Generationen unter einem Dach","""Wohnen gegen Hilfe – so heißt ein Projekt, das in vielen deutschen Universitätsstädten immer beliebter wird. Die Idee ist einfach: Ältere Menschen, die allein in einer großen Wohnung leben, vermieten ein Zimmer an Studierende. Statt Miete zu bezahlen, helfen die jungen Leute im Haushalt – pro Quadratmeter Wohnfläche eine Stunde im Monat.

So wohnt die Medizinstudentin Clara Ost (23) seit einem Jahr bei Herbert Linke (84) in Göttingen. Ihr Zimmer ist 18 Quadratmeter groß, also hilft sie 18 Stunden im Monat: Sie kauft ein, trägt die Getränkekisten in den dritten Stock und erklärt Herrn Linke sein neues Smartphone. Nur die Nebenkosten für Strom und Wasser bezahlt sie selbst. „Ein Zimmer in einer WG würde hier mindestens 400 Euro kosten“, sagt sie.

Pflege gehört ausdrücklich nicht zu den Aufgaben. „Die Studierenden sind keine Pflegekräfte“, erklärt Anja Rehm vom Studentenwerk, das die Paare zusammenbringt. Vor dem Einzug gibt es ein langes Gespräch, und beide Seiten unterschreiben einen Vertrag.

Nicht immer klappt es. Manchmal haben die Studierenden zu wenig Zeit, manchmal sind die Älteren zu streng. Clara und Herr Linke dagegen sind inzwischen gute Freunde. Jeden Sonntag kochen sie zusammen. Und wenn Clara nächstes Jahr für ein Praktikum nach Spanien geht, hat Herr Linke schon gesagt: „Das Zimmer bleibt für dich frei.“"""),
 ("Bei dem Projekt wohnen …",["ältere Menschen und Studierende zusammen."]),
 [("Wie viel Hilfe leisten die Studierenden?",["Das hängt von der Größe ihres Zimmers ab.","Immer 18 Stunden im Monat.","So viel, wie die Älteren möchten."],0,"Una hora al mes por metro cuadrado. Lo de 18 horas es el caso de Clara."),
  ("Clara …",["bezahlt keine Miete, aber Strom und Wasser.","bezahlt 400 Euro im Monat.","wohnt kostenlos und bezahlt gar nichts."],0,"Solo los gastos de luz y agua. 400 € costaría un piso compartido."),
  ("Die Studierenden …",["müssen die Älteren nicht pflegen.","sind meistens Pflegekräfte.","müssen den Älteren jeden Tag im Haushalt helfen."],0,"«Pflege gehört ausdrücklich nicht zu den Aufgaben»."),
  ("Das Studentenwerk …",["sucht passende Paare aus.","bezahlt die Nebenkosten.","schreibt die Verträge für die Älteren."],0,"Junta a las parejas y hace una entrevista."),
  ("Wenn Clara ins Ausland geht, …",["will Herr Linke ihr Zimmer nicht neu vermieten.","sucht Herr Linke sofort einen neuen Studenten für das Zimmer.","zieht Herr Linke zu seiner Familie."],0,"«Das Zimmer bleibt für dich frei»."),]),
 (("im Rathaus","""Rathaus Neuburg · Wegweiser

4. OG   Kulturamt (Veranstaltungen, Stadtfeste) · Sportamt (Sporthallen mieten)
3. OG   Sozialamt · Wohngeld · Seniorenberatung
2. OG   Ausländerbehörde · Integrationskurse (Beratung und Anmeldung)
1. OG   Bürgerbüro (Ausweise, Meldeangelegenheiten) · Kfz-Zulassung · Führerscheinstelle
EG      Information · Stadtkasse · Tourist-Information · Fundbüro"""),
 ("Sie haben im Park einen Schlüssel gefunden.",["EG","1. OG","anderes Stockwerk"],0),
 [("Sie möchten einen Deutschkurs mit Orientierungskurs besuchen und wissen nicht, wo Sie sich anmelden.",["2. OG","3. OG","anderes Stockwerk"],0,"Integrationskurse, 2. OG."),
  ("Ihr Führerschein aus Ihrem Heimatland soll in einen deutschen umgeschrieben werden.",["EG","1. OG","anderes Stockwerk"],1,"Führerscheinstelle, 1. OG."),
  ("Sie möchten mit Ihrem Verein am Samstag in einer Turnhalle Volleyball spielen.",["3. OG","EG","anderes Stockwerk"],2,"Sportamt (Sporthallen mieten), 4. OG."),
  ("Sie wollen Informationen über Stadtführungen für Ihre Gäste.",["EG","4. OG","anderes Stockwerk"],0,"Tourist-Information, planta baja. La 4.ª es la trampa del Kulturamt."),
  ("Ihre Eltern sind alt und brauchen Rat, wie sie Hilfe im Alltag bekommen.",["2. OG","3. OG","anderes Stockwerk"],1,"Seniorenberatung, 3. OG.")]),
 (("""Von: emma.f@posteo.de · An: lucas.f@gmx.de · Betreff: Papas Geburtstag

Hallo Lucas,

hast du schon eine Idee für Papas Geschenk? Er wird ja am 2. Juli 60, und ich finde, wir sollten ihm diesmal etwas Besonderes schenken – nicht wieder ein Buch oder eine Flasche Wein.

Ich habe mir Folgendes überlegt: Papa hat doch immer davon erzählt, dass er als junger Mann einmal mit dem Motorrad durch die Alpen fahren wollte. Ich habe ein Angebot gefunden: ein Wochenende mit einem gemieteten Motorrad, Hotel und einem Führer, der die schönsten Strecken zeigt. Es kostet 480 Euro. Das ist viel Geld, aber wenn Mama, du und ich zusammenlegen, sind es nur 160 Euro für jeden.

Das Problem ist: Papa hat seit über 20 Jahren nicht mehr auf einem Motorrad gesessen. Der Veranstalter bietet deshalb vorher ein Training an, einen Nachmittag lang. Das ist im Preis schon enthalten.

Mama findet die Idee super, aber sie hat ein bisschen Angst, dass es gefährlich ist. Ich habe ihr gesagt, dass Papa ja nicht allein fährt.

Kannst du mir bis Sonntag sagen, ob du mitmachst? Dann buche ich nächste Woche. Und kein Wort zu Papa!

Liebe Grüße
Emma"""),
 ("Der Vater wird …",["60 Jahre alt."]),
 [("Emma möchte dem Vater …",["etwas schenken, was er sich früher gewünscht hat.","wieder ein Buch schenken.","ein Motorrad kaufen."],0,"De joven quería recorrer los Alpes en moto. El regalo es alquilar, no comprar."),
  ("Für jeden kostet das Geschenk …",["160 Euro.","480 Euro.","240 Euro."],0,"480 entre tres."),
  ("Das Training vor der Fahrt …",["muss man nicht extra bezahlen.","dauert ein ganzes Wochenende in Köln.","ist für die Mutter."],0,"«im Preis schon enthalten», una tarde."),
  ("Die Mutter …",["findet das Geschenk gut, macht sich aber Sorgen.","möchte nicht mitbezahlen.","möchte zusammen mit dem Vater ein Wochenende wegfahren."],0,"Le parece genial, pero teme que sea peligroso."),
  ("Lucas soll …",["bis Sonntag antworten.","das Wochenende buchen.","mit dem Vater sprechen."],0,"Emma reserva después; nada al padre.")]),
 (("eine Veranstaltung","""a  Stadtfest
Musik, Essen und Flohmarkt in der Altstadt. Sa und So ab 11 Uhr, Eintritt frei.

b  Kinderzirkus „Manege“
Zirkusvorstellung von Kindern für Kinder. Sonntag 15 Uhr, Eintritt 3 €.

c  Lesung im Literaturhaus
Die Autorin Mia Kern liest aus ihrem neuen Krimi. Donnerstag 20 Uhr.

d  Kochshow im Kaufhaus
Spitzenkoch Paul Moor zeigt einfache Rezepte für jeden Tag. Samstag 14 Uhr, kostenlos.

e  Jazzfestival
Drei Tage, zehn Bands. Karten nur im Vorverkauf, 79 €.

f  Infoabend Volkshochschule
Alle Kurse des neuen Semesters, Beratung zu Sprachkursen. Montag 18 Uhr."""),
 ("Familie Stein möchte am Sonntag mit den Kindern etwas Lustiges sehen.","b"),
 [("Frau Nowak liest gern spannende Geschichten und hat am Donnerstagabend Zeit.","c","Lectura de una novela policíaca, jueves 20 h."),
  ("Herr Kahn möchte am Wochenende auf einem Markt alte Sachen kaufen, ohne Eintritt zu bezahlen.","a","Mercadillo en la fiesta de la ciudad, entrada libre."),
  ("Laura möchte im nächsten Semester Spanisch lernen und weiß nicht, welcher Kurs passt.","f","Asesoramiento sobre cursos de idiomas."),
  ("Ben hört gern klassische Musik und sucht ein Konzert am Freitag.","X","Solo hay jazz, y sin día concreto. No hay solución."),
  ("Herr Gül kocht nicht gut und möchte lernen, wie man schnell etwas Leckeres macht.","d","Show de cocina con recetas sencillas.")])),

A2(16,(("Ein Laden ohne Verpackung","""Nudeln aus dem großen Glas, Öl aus dem Fass, Seife ohne Plastik: Im Laden „Lose“ in Kiel gibt es fast nichts in Verpackungen. Die Kunden bringen ihre eigenen Dosen, Gläser und Stoffbeutel mit und füllen sich genau so viel ab, wie sie brauchen. Wer kein Gefäß dabeihat, kann im Laden Gläser kaufen oder kostenlos gebrauchte Gläser nehmen, die andere Kunden zurückgebracht haben.

Gegründet hat den Laden Kerstin Wulf vor vier Jahren. Die 41-Jährige hat früher in einer Bank gearbeitet. „Ich habe jede Woche einen ganzen Sack Plastikmüll rausgebracht – für eine Familie mit zwei Kindern. Das wollte ich ändern.“

Am Anfang war der Laden nicht leicht zu führen. Viele Produkte gibt es bei Großhändlern nur in kleinen Packungen. Inzwischen hat Frau Wulf Lieferanten in der Region gefunden, die Mehl, Nudeln und Linsen in großen Säcken bringen. Obst und Gemüse kommen von einem Hof, der nur zehn Kilometer entfernt ist.

Billig ist der Laden nicht. Manches kostet mehr als im Supermarkt, anderes, zum Beispiel Gewürze, ist sogar günstiger, weil man nur kleine Mengen kauft. Die meisten Kunden sind junge Familien und Studierende. Doch auch ältere Leute kommen immer öfter. „Für sie ist das gar nichts Neues“, lacht Frau Wulf. „So hat man früher eingekauft.“"""),
 ("Im Laden „Lose“ …",["gibt es kaum Verpackungen."]),
 [("Wer kein eigenes Glas mitbringt, …",["kann im Laden ein Glas bekommen.","kann nichts kaufen.","muss eine Plastiktüte nehmen."],0,"Puede comprar uno o coger gratis uno usado."),
  ("Frau Wulf hat den Laden eröffnet, weil …",["ihre Familie zu viel Plastikmüll produziert hat.","sie ihre Stelle in der Bank verloren hat.","sie Lebensmittel billiger verkaufen wollte."],0,"Un saco de plástico a la semana."),
  ("Am Anfang war es schwierig, …",["Produkte in großen Mengen zu bekommen.","Kunden zu finden.","einen Hof in der Nähe der Stadt zu finden."],0,"Los mayoristas solo tenían paquetes pequeños."),
  ("Gewürze …",["sind im Laden manchmal billiger als im Supermarkt.","sind im Laden immer teurer als in jedem Supermarkt.","gibt es im Laden nicht."],0,"Se compra poca cantidad."),
  ("Für ältere Kunden …",["ist diese Art einzukaufen bekannt.","ist der Laden zu teuer.","ist der neue Laden viel zu kompliziert."],0,"«So hat man früher eingekauft»."),]),
 (("im Bürgerhaus","""Bürgerhaus Süd · Wegweiser

3. OG   Proberäume für Bands · Tanzsaal · Musikschule
2. OG   Familienzentrum (Krabbelgruppe, Elterncafé) · Hebammensprechstunde
1. OG   Seniorentreff · Schuldnerberatung · Mieterverein
EG      Café · Stadtteilbücherei · Information · Saal für Feiern (Vermietung)
UG      Werkstatt (Holz, Fahrrad) · Kleiderkammer · Getränkelager"""),
 ("Sie möchten Bücher ausleihen.",["EG","1. OG","anderes Stockwerk"],0),
 [("Ihr Vermieter will die Miete stark erhöhen. Sie brauchen Rat.",["1. OG","EG","anderes Stockwerk"],0,"Mieterverein, 1. OG."),
  ("Sie sind schwanger und haben Fragen zur Geburt.",["2. OG","3. OG","anderes Stockwerk"],0,"Hebammensprechstunde, 2. OG."),
  ("Ihre Band sucht einen Raum zum Üben.",["2. OG","EG","anderes Stockwerk"],2,"Proberäume, 3. OG."),
  ("Sie haben wenig Geld und brauchen warme Kleidung für den Winter.",["EG","UG","anderes Stockwerk"],1,"Kleiderkammer, UG."),
  ("Sie möchten Ihre Hochzeit im Bürgerhaus feiern.",["EG","3. OG","anderes Stockwerk"],0,"Saal für Feiern, planta baja. La 3.ª es la trampa del salón de baile.")]),
 (("""Von: tanja.reuter@gmx.de · An: kerstin-h@web.de · Betreff: Hilfe!

Liebe Kerstin,

ich brauche deine Hilfe! Ich habe am Donnerstag ein Vorstellungsgespräch in Hannover, bei der Firma, von der ich dir erzählt habe. Ich freue mich sehr, aber jetzt habe ich ein Problem: Mein Mann ist diese Woche auf einer Dienstreise in Polen, und ich weiß nicht, wer auf die Kinder aufpassen soll.

Das Gespräch beginnt um 10 Uhr. Ich muss um 7.30 Uhr den Zug nehmen und bin wahrscheinlich gegen 15 Uhr wieder zurück. Mia und Paul müssen morgens in die Schule gebracht werden, das wäre um 7.45 Uhr. Abholen kann sie meine Nachbarin, Frau Weber, aber sie kann leider nicht früh morgens, weil sie dann selbst arbeitet.

Könntest du die Kinder vielleicht am Mittwochabend zu dir nehmen? Dann könnten sie bei dir übernachten, und du bringst sie am Donnerstag zur Schule. Ich weiß, dass deine Schule direkt neben der Grundschule liegt, deshalb dachte ich, das ist für dich nicht so kompliziert.

Die Schlafsäcke und alles, was sie brauchen, bringe ich mit. Und als Dankeschön lade ich dich am Wochenende zum Essen ein – egal, wie das Gespräch ausgeht!

Gib mir bitte kurz Bescheid.
Deine Tanja"""),
 ("Tanja hat …",["ein Vorstellungsgespräch."]),
 [("Tanja braucht Hilfe, weil …",["ihr Mann verreist ist.","ihre Nachbarin krank ist.","ihre Kinder krank sind."],0,"El marido está de viaje en Polonia."),
  ("Tanja kommt am Donnerstag …",["am Nachmittag zurück.","um 10 Uhr zurück.","erst am Abend zurück."],0,"Hacia las 15 h."),
  ("Frau Weber …",["kann die Kinder von der Schule abholen.","kann die Kinder morgens zur Schule bringen.","arbeitet am Nachmittag."],0,"Puede recogerlos, pero por la mañana trabaja."),
  ("Kerstin soll …",["die Kinder eine Nacht bei sich schlafen lassen.","am Donnerstag mit den Kindern zu Tanja kommen.","mit nach Hannover fahren."],0,"Que duerman en su casa el miércoles y los lleve al colegio."),
  ("Für Kerstin ist das nicht so schwierig, weil …",["sie selbst neben der Schule der Kinder arbeitet.","sie keine eigenen Kinder hat.","sie am Donnerstag frei hat."],0,"Su escuela está al lado de la primaria; se deduce que trabaja allí.")]),
 (("einen Kurs im Internet","""a  Excel für Einsteiger
Online-Kurs mit Videos, eigenes Tempo, Zertifikat am Ende. 49 €.

b  Live-Gitarrenstunde
Einzelunterricht per Videochat, Termine nach Absprache.

c  Fit von zu Hause
Rückengymnastik zum Mitmachen, jeden Morgen um 7 Uhr live.

d  Deutsch für den Beruf B2
Online-Kurs mit Lehrer, Mo–Do 19–20.30 Uhr, Schwerpunkt Pflege.

e  Kinder-Programmierkurs
Spielerisch Programmieren lernen, für 8- bis 12-Jährige, samstags.

f  Fotobearbeitung leicht gemacht
Für Fortgeschrittene. Voraussetzung: eigene Software."""),
 ("Herr Klein möchte mit Tabellen am Computer arbeiten lernen und am Ende einen Nachweis haben.","a"),
 [("Svetlana ist Krankenpflegerin und muss ihr Deutsch für die Arbeit verbessern. Sie hat abends Zeit.","d","Alemán profesional, enfermería, por la tarde."),
  ("Moritz (10) interessiert sich sehr für Computer und Spiele.","e","Programación para 8–12 años."),
  ("Frau Haas sitzt den ganzen Tag im Büro und hat oft Rückenschmerzen. Sie möchte vor der Arbeit etwas tun.","c","Gimnasia de espalda a las 7 h."),
  ("Tom hat sich eine Kamera gekauft und möchte fotografieren lernen.","X","El curso f es de edición y para avanzados. No hay solución."),
  ("Herr Böhm spielt seit Jahren Gitarre und möchte allein mit einem Lehrer üben.","b","Clase individual por videochat.")])),
]
A2_LESEN+=[
A2(17,(("Mit dem Rad zur Schule – aber sicher","""Jeden Morgen um 7.30 Uhr steht Peter Gross (67) mit einer gelben Weste an der Kreuzung vor der Grundschule in Lehen. Er ist einer von zwölf „Schulweghelfern“, die dafür sorgen, dass die Kinder sicher über die Straße kommen. Seit die Stadt die Straße vor zwei Jahren zu einer wichtigen Verbindung zur Autobahn gemacht hat, fahren hier jeden Tag tausende Autos und Lastwagen.

„Am Anfang haben viele Eltern ihre Kinder mit dem Auto zur Schule gebracht, weil sie Angst hatten“, erzählt Schulleiterin Monika Ernst. „Aber dadurch wurde der Verkehr vor der Schule noch schlimmer.“ Deshalb hat die Schule zusammen mit den Eltern ein Projekt gestartet: Die Kinder fahren in Gruppen mit dem Fahrrad, begleitet von Erwachsenen. Es gibt fünf feste Routen mit „Haltestellen“, an denen die Kinder warten.

Bevor die Kinder mitfahren dürfen, müssen sie in der dritten Klasse eine Fahrradprüfung bei der Polizei machen. Die Kinder aus der ersten und zweiten Klasse gehen in Gruppen zu Fuß.

Inzwischen kommen über 70 Prozent der Kinder ohne Auto zur Schule. Die Polizei zählt deutlich weniger gefährliche Situationen als früher. Nur im Winter, wenn es dunkel und glatt ist, kommen wieder mehr Eltern mit dem Auto. Für die nächsten Jahre wünscht sich die Schule einen richtigen Radweg. Die Stadt hat versprochen, ihn bis 2027 zu bauen."""),
 ("Herr Gross hilft Kindern …",["über die Straße."]),
 [("Die Straße vor der Schule ist gefährlich, weil …",["dort seit zwei Jahren viel mehr Verkehr ist.","dort eine Autobahn gebaut wird.","es dort keine Ampel gibt und die Autos zu schnell fahren."],0,"Se convirtió en conexión a la autopista y pasan miles de coches."),
  ("Dass viele Eltern ihre Kinder mit dem Auto gebracht haben, …",["hat das Problem noch größer gemacht.","hat den Kindern und der Schule sehr geholfen.","wollte die Schulleiterin so."],0,"«dadurch wurde der Verkehr vor der Schule noch schlimmer»."),
  ("Bei dem Projekt …",["fahren die Kinder zusammen mit Erwachsenen.","fahren die Kinder jeden Morgen allein mit dem Rad.","bringt ein Schulbus die Kinder."],0,"En grupos acompañados."),
  ("Die Kinder der ersten Klasse …",["gehen zu Fuß.","machen eine Fahrradprüfung.","kommen mit dem Auto."],0,"Primero y segundo curso van a pie en grupo."),
  ("Im Winter …",["bringen wieder mehr Eltern ihre Kinder mit dem Auto.","gibt es keine Schulweghelfer.","fahren alle Kinder aus der Schule mit dem Bus."],0,"Cuando está oscuro y resbala."),]),
 (("im Hotel","""Hotel Rheinblick · Hausübersicht

5. OG   Wellness (Sauna, Massage, Fitnessraum) · Dachterrasse
4. OG   Zimmer 401–430 · Familienzimmer
3. OG   Zimmer 301–330
2. OG   Konferenzräume · Business-Center (Computer, Drucker)
1. OG   Restaurant (Frühstück 6.30–10.30 Uhr) · Bar
EG      Rezeption · Gepäckraum · Shop (Zeitungen, Souvenirs) · Fahrradverleih"""),
 ("Sie möchten frühstücken.",["1. OG","EG","anderes Stockwerk"],0),
 [("Sie haben Rückenschmerzen und möchten eine Massage.",["2. OG","4. OG","anderes Stockwerk"],2,"Wellness (Massage), 5. OG."),
  ("Sie möchten eine Präsentation für ein Meeting ausdrucken.",["2. OG","EG","anderes Stockwerk"],0,"Business-Center con impresora, 2. OG."),
  ("Sie möchten am Nachmittag mit dem Rad am Rhein entlangfahren.",["EG","5. OG","anderes Stockwerk"],0,"Fahrradverleih, planta baja."),
  ("Sie wohnen in Zimmer 318.",["3. OG","4. OG","anderes Stockwerk"],0,"Habitaciones 301–330, 3. OG."),
  ("Sie haben schon ausgecheckt, aber Ihr Zug fährt erst am Abend. Ihr Koffer soll im Hotel bleiben.",["1. OG","EG","anderes Stockwerk"],1,"Gepäckraum, planta baja.")]),
 (("""Von: f.berger@hotmail.de · An: kundenservice@reisewelt.de · Betreff: Reklamation Buchung 44871

Sehr geehrte Damen und Herren,

vom 4. bis 11. August war ich mit meiner Familie im Hotel „Bella Vista“ auf Mallorca. Die Reise haben wir bei Ihnen gebucht. Leider war der Urlaub nicht so, wie wir ihn uns vorgestellt hatten.

Im Katalog stand, dass das Hotel direkt am Strand liegt. In Wirklichkeit mussten wir jeden Tag 15 Minuten laufen und eine große Straße überqueren. Mit zwei kleinen Kindern war das sehr anstrengend.

Außerdem hatten wir ein Familienzimmer mit Meerblick gebucht. Bekommen haben wir ein kleines Zimmer zum Parkplatz. An der Rezeption hat man uns gesagt, dass alle Zimmer mit Meerblick besetzt sind. Erst nach drei Tagen konnten wir umziehen.

Das Essen und das Personal waren dagegen sehr gut, das möchte ich auch sagen. Besonders der Kinderclub hat unseren Kindern viel Spaß gemacht.

Wegen der Probleme möchte ich einen Teil des Reisepreises zurückbekommen. Ich denke, 20 Prozent wären angemessen. Fotos vom Zimmer und vom Weg zum Strand schicke ich Ihnen gern.

Ich bitte um eine Antwort innerhalb von zwei Wochen.

Mit freundlichen Grüßen
Frank Berger"""),
 ("Herr Berger war …",["auf Mallorca im Urlaub."]),
 [("Der Strand …",["war weiter weg als im Katalog beschrieben.","war direkt vor dem Hotel.","war wegen einer Baustelle an der Straße gesperrt."],0,"15 minutos andando y cruzar una carretera."),
  ("In den ersten Tagen …",["hatte die Familie nicht das gebuchte Zimmer.","hatte die Familie ein Zimmer mit Meerblick.","wohnte die Familie in einem anderen Hotel."],0,"Una habitación pequeña al aparcamiento; cambiaron al tercer día."),
  ("Mit dem Essen …",["war Herr Berger zufrieden.","war Herr Berger nicht zufrieden.","hatten die Kinder Probleme."],0,"Comida y personal muy buenos."),
  ("Herr Berger möchte …",["Geld zurückbekommen.","den ganzen Reisepreis zurück.","nächstes Jahr wieder in das Hotel fahren."],0,"Un 20 %."),
  ("Herr Berger …",["kann Fotos als Beweis schicken.","hat schon Fotos geschickt.","will in zwei Wochen anrufen."],0,"«schicke ich Ihnen gern»: aún no las ha mandado.")]),
 (("ein Angebot für ihr Haustier","""a  Tierarztpraxis Dr. Fell
Auch Hausbesuche! Für Hunde, Katzen und Kleintiere. Notdienst am Wochenende.

b  Hundeschule Pfote
Welpenkurse und Training für schwierige Hunde. Kleine Gruppen.

c  Katzenpension Schnurr
Ihre Katze wohnt bei uns, während Sie im Urlaub sind. Einzelzimmer!

d  Tierfriseur Flocke
Waschen, Schneiden, Krallen kürzen – für Hunde aller Größen.

e  Gassi-Service Lauf mit
Wir gehen mit Ihrem Hund spazieren, wenn Sie arbeiten. Mo–Fr.

f  Aquaristik Nemo
Alles für Ihr Aquarium: Fische, Pflanzen, Beratung."""),
 ("Herr Wagner hat einen jungen Hund, der noch nichts gelernt hat.","b"),
 [("Frau Sommer fährt zwei Wochen nach Spanien. Ihre Katze kann nicht mit.","c","Residencia para gatos."),
  ("Herr Ademi arbeitet den ganzen Tag. Sein Hund ist dann allein zu Hause.","e","Paseos de lunes a viernes."),
  ("Die Katze von Frau Brandt ist krank. Frau Brandt hat kein Auto.","a","Visitas a domicilio."),
  ("Lisa möchte ein Pferd reiten lernen.","X","Nadie ofrece equitación. No hay solución."),
  ("Herr Krause möchte sich Fische für zu Hause kaufen und braucht Tipps.","f","Peces y asesoramiento.")])),

A2(18,(("Ein Dorf wird zum Kino","""Das nächste Kino ist 40 Kilometer entfernt. Trotzdem sehen die Menschen in Hollerbach, einem Dorf mit 600 Einwohnern in der Eifel, regelmäßig die neuesten Filme. Möglich macht das der Kinoverein, der jeden zweiten Freitag einen Film in der alten Turnhalle zeigt.

Gegründet hat den Verein der Landwirt Thomas Fuchs. „Ich gehe für mein Leben gern ins Kino, aber nach der Arbeit im Stall habe ich keine Lust, eine Stunde Auto zu fahren“, erzählt er. Zuerst hat er mit seinem eigenen Beamer und einer Leinwand im Garten Filme gezeigt. Als jedes Mal mehr Leute kamen, hat er bei der Gemeinde gefragt, ob er die Turnhalle benutzen darf.

Heute hat der Verein 120 Mitglieder. Ein Mitglied bezahlt 30 Euro im Jahr und kann so oft kommen, wie es will. Für Gäste kostet ein Abend fünf Euro. Mit dem Geld bezahlt der Verein die Lizenzen für die Filme, die nicht billig sind. Die Technik ist inzwischen professionell: Ein Elektriker aus dem Dorf hat eine Tonanlage eingebaut.

Welche Filme gezeigt werden, entscheiden die Mitglieder einmal im Monat. Am beliebtesten sind Komödien und Familienfilme. Vor dem Film gibt es Würstchen und Getränke, und in der Pause verkaufen die Kinder des Dorfes selbst gebackene Kekse – damit verdienen sie Geld für ihre Klassenfahrt."""),
 ("In Hollerbach gibt es Filme …",["in einer Turnhalle."]),
 [("Herr Fuchs hat den Verein gegründet, weil …",["ihm der Weg zum nächsten Kino zu weit war.","er Filme machen wollte.","die Gemeinde ihn und seine Freunde darum gebeten hatte."],0,"No quería conducir una hora tras el trabajo."),
  ("Am Anfang …",["hat Herr Fuchs Filme bei sich zu Hause gezeigt.","hat Herr Fuchs die Turnhalle gemietet.","sind nur wenige Leute gekommen."],0,"En su jardín, con su proyector. Cada vez venía más gente."),
  ("Mitglieder …",["bezahlen einmal im Jahr und können immer kommen.","bezahlen fünf Euro pro Film.","bekommen die Filme kostenlos mit nach Hause."],0,"30 € al año. Los 5 € son para invitados."),
  ("Über das Programm …",["stimmen die Mitglieder ab.","entscheidet Herr Fuchs allein.","entscheiden die Kinder."],0,"Los socios deciden una vez al mes."),
  ("Die Kinder des Dorfes …",["verkaufen Kekse für ihre Klassenfahrt.","sehen alle Filme des Dorfkinos kostenlos.","dürfen keine Komödien sehen."],0,"Venden galletas para el viaje de fin de curso.")]),
 (("in der Arztpraxis","""Ärztehaus am Markt · Wegweiser

4. OG   Dr. Kraus, Augenärztin · Dr. Selim, Hals-Nasen-Ohren-Arzt
3. OG   Dr. Becker, Zahnarzt · Kieferorthopädie (Zahnspangen)
2. OG   Dr. Wolf und Dr. Engel, Allgemeinmedizin (Hausärzte) · Labor
1. OG   Dr. Lindner, Kinderärztin · Physiotherapie Lindner
EG      Apotheke am Markt · Sanitätshaus (Krücken, Rollstühle) · Optiker"""),
 ("Ihr Kind hat Fieber.",["1. OG","2. OG","anderes Stockwerk"],0),
 [("Sie brauchen eine neue Brille und möchten Ihre Augen untersuchen lassen.",["EG","4. OG","anderes Stockwerk"],1,"Examen de la vista con la oftalmóloga, 4. OG. El óptico solo vende gafas."),
  ("Ihre Tochter (12) hat schiefe Zähne.",["3. OG","1. OG","anderes Stockwerk"],0,"Kieferorthopädie (aparatos), 3. OG."),
  ("Sie haben sich das Bein gebrochen und brauchen Krücken.",["1. OG","2. OG","anderes Stockwerk"],2,"Sanitätshaus, planta baja."),
  ("Sie haben seit Tagen Ohrenschmerzen.",["4. OG","2. OG","anderes Stockwerk"],0,"Otorrino, 4. OG."),
  ("Sie fühlen sich seit Wochen müde und möchten zu Ihrem Hausarzt.",["2. OG","EG","anderes Stockwerk"],0,"Allgemeinmedizin, 2. OG.")]),
 (("""Von: anna.kuehn@uni-bonn.de · An: maria.santos@gmail.com · Betreff: Dein Praktikum

Liebe Maria,

wie schön, dass du im Herbst dein Praktikum bei uns in Bonn machst! Ich freue mich schon sehr, dich endlich persönlich kennenzulernen. Du hast mich gefragt, wie es mit der Wohnung aussieht, und ich habe gute Nachrichten.

Eine Kollegin von mir, Frau Dr. Maier, ist von September bis Dezember in den USA. Sie möchte ihre Wohnung in dieser Zeit nicht leer stehen lassen und vermietet sie günstig: 350 Euro im Monat, alles inklusive. Die Wohnung ist klein, aber hell und liegt nur zehn Minuten mit dem Fahrrad von der Uni entfernt. Ein Fahrrad kannst du auch von ihr benutzen.

Es gibt nur eine Bedingung: Frau Maier hat viele Pflanzen, und du musst sie regelmäßig gießen. Außerdem kommt einmal pro Woche eine Nachbarin, um die Post zu holen – sie hat einen Schlüssel.

Dein Praktikum beginnt am 1. Oktober, die Wohnung ist aber schon ab Mitte September frei. Wenn du willst, kannst du also früher kommen und dir in Ruhe die Stadt ansehen.

Bitte schreib Frau Maier bis Ende Juni, ob du die Wohnung nehmen möchtest. Ihre E-Mail-Adresse schicke ich dir in einer extra Nachricht.

Viele Grüße
Anna Kühn"""),
 ("Maria macht ein Praktikum …",["in Bonn."]),
 [("Frau Dr. Maier vermietet ihre Wohnung, weil …",["sie einige Monate im Ausland ist.","sie zu ihrem Mann in eine andere Stadt umzieht.","sie Geld braucht."],0,"Está en EE. UU. de septiembre a diciembre."),
  ("Für die Wohnung …",["muss Maria außer der Miete nichts extra bezahlen.","muss Maria auch Strom bezahlen.","muss Maria ein Fahrrad kaufen."],0,"350 € «alles inklusive»; la bici se la presta."),
  ("Maria soll …",["sich um die Pflanzen kümmern.","die Post der Nachbarin holen.","jede Woche die Wohnung putzen."],0,"Regar las plantas. La vecina recoge el correo."),
  ("Maria kann …",["schon vor dem Praktikum in die Wohnung einziehen.","erst am 1. Oktober einziehen.","nur bis Ende Oktober bleiben."],0,"Libre desde mediados de septiembre."),
  ("Bis Ende Juni soll Maria …",["Frau Maier antworten.","Anna Kühn die Adresse schicken.","die Miete bezahlen."],0,"Escribir a Frau Maier.")]),
 (("eine Unterkunft für eine Reise","""a  Jugendherberge Burg
Mehrbettzimmer ab 25 € mit Frühstück. Für Gruppen und Familien.

b  Wellnesshotel Sonnenalm
Schwimmbad, Sauna, Massagen. Nur für Erwachsene, ab 2 Nächten.

c  Campingplatz Seeufer
Plätze für Zelte und Wohnmobile. Hunde willkommen. April bis Oktober.

d  Bauernhof Sonnenwiese
Ferienwohnungen auf dem Hof. Kinder dürfen bei den Tieren helfen.

e  Business-Hotel Zentral
Direkt am Hauptbahnhof. Schreibtisch und schnelles Internet in jedem Zimmer.

f  Hausboot-Verleih
Eine Woche auf dem Wasser! Führerschein nicht nötig."""),
 ("Herr Okoro fährt zu einer Messe und braucht ein ruhiges Zimmer zum Arbeiten nahe beim Bahnhof.","e"),
 [("Familie Haller möchte, dass ihre Kinder im Urlaub Kühe und Hühner sehen.","d","Granja donde los niños ayudan con los animales."),
  ("Eine Schulklasse sucht eine günstige Unterkunft für drei Nächte.","a","Albergue juvenil para grupos."),
  ("Herr und Frau Weiß möchten sich ein Wochenende lang ohne Kinder erholen.","b","Hotel wellness solo para adultos."),
  ("Tim möchte im Juli mit seinem Zelt und seinem Hund an einem See übernachten.","c","Camping con perros, abril–octubre."),
  ("Frau Bauer möchte im Dezember mit ihrem Wohnmobil an einen See fahren.","X","El camping cierra de noviembre a marzo. No hay solución.")])),
]
A2_LESEN+=[
A2(19,(("Kleider tauschen statt kaufen","""Einmal im Monat verwandelt sich das Jugendzentrum in Freiburg-Wiehre in einen großen Kleiderschrank. Auf langen Tischen liegen Pullover, Hosen und Jacken, an Kleiderstangen hängen Kleider und Hemden. Doch hier wird nichts verkauft – hier wird getauscht.

Die Regeln sind einfach: Jeder darf bis zu fünf Kleidungsstücke mitbringen, die sauber und nicht kaputt sind. Dafür bekommt man am Eingang Punkte und kann sich die gleiche Anzahl an Kleidungsstücken aussuchen. Unterwäsche und Socken nimmt das Team nicht an.

Organisiert wird die Tauschparty von der Schülerin Lea Hofmann (17) und drei Freundinnen. „Wir haben in der Schule einen Film über Fabriken in Bangladesch gesehen, wo Menschen für sehr wenig Geld unsere Kleidung nähen“, erzählt Lea. „Danach wollte ich nicht mehr jede Woche neue T-Shirts kaufen.“

Zur ersten Party kamen nur etwa 30 Leute, die meisten aus Leas Schule. Inzwischen sind es oft über 200 – und nicht nur junge Leute. Was am Ende übrig bleibt, bringen die Organisatorinnen in eine Kleiderkammer für Bedürftige.

Für die Zukunft hat Lea schon neue Pläne: Sie möchte bei der nächsten Party eine Nähecke einrichten, wo man kleine Löcher reparieren oder Hosen kürzer machen kann. Eine Schneiderin aus der Nachbarschaft hat bereits ihre Hilfe angeboten."""),
 ("Die Tauschparty ist …",["einmal im Monat."]),
 [("Bei der Tauschparty …",["bekommt man für jedes Kleidungsstück ein anderes.","kann man Kleidung günstig kaufen.","darf man so viele Kleidungsstücke mitnehmen, wie man möchte."],0,"Por cada prenda, un punto y otra prenda."),
  ("Was nimmt das Team nicht an?",["Socken","Jacken","Hemden"],0,"Ni ropa interior ni calcetines."),
  ("Lea hat mit dem Projekt angefangen, nachdem …",["sie einen Film über Arbeit in Textilfabriken gesehen hatte.","sie in Bangladesch gewesen war.","ihre Kleidung zu klein geworden war."],0,"Película en clase sobre fábricas en Bangladés."),
  ("Heute …",["kommen auch ältere Menschen zur Party.","kommen vor allem Leas Mitschüler zur Party.","kommen etwa 30 Leute."],0,"«nicht nur junge Leute». Los 30 fueron la primera vez."),
  ("Bei der nächsten Party …",["soll man auch Kleidung reparieren lassen können.","soll eine Schneiderin selbst gemachte Kleider verkaufen.","bekommt die Kleiderkammer alle Sachen."],0,"Rincón de costura con ayuda de una costurera."),]),
 (("im Museum","""Landesmuseum · Übersicht

3. OG   Sonderausstellung „Die Römer am Rhein“ · Museumspädagogik (Workshops für Schulklassen)
2. OG   Kunst des 19. und 20. Jahrhunderts · Fotografie
1. OG   Stadtgeschichte (Mittelalter bis heute) · Kinderbereich „Entdeckerwerkstatt“
EG      Kasse · Audioguides · Museumsshop · Café · Garderobe
UG      Toiletten · Schließfächer · Vortragssaal"""),
 ("Sie möchten eine Eintrittskarte kaufen.",["EG","UG","anderes Stockwerk"],0),
 [("Sie sind Lehrerin und möchten mit Ihrer Klasse an einem Workshop teilnehmen.",["1. OG","3. OG","anderes Stockwerk"],1,"Museumspädagogik, 3. OG. La 1.ª es la trampa del área infantil."),
  ("Sie möchten Gemälde von Malern aus dem Jahr 1900 sehen.",["2. OG","1. OG","anderes Stockwerk"],0,"Kunst des 19. und 20. Jahrhunderts, 2. OG."),
  ("Sie möchten Informationen über die Ausstellung über Kopfhörer hören.",["EG","3. OG","anderes Stockwerk"],0,"Audioguides en la planta baja."),
  ("Heute Abend gibt es einen Vortrag über alte Burgen.",["1. OG","3. OG","anderes Stockwerk"],2,"Vortragssaal, UG."),
  ("Ihr Sohn (7) möchte selbst etwas ausprobieren und basteln.",["1. OG","EG","anderes Stockwerk"],0,"Entdeckerwerkstatt, 1. OG.")]),
 (("""Von: m.lorenz@stadtwerke-ost.de · An: p.yilmaz@web.de · Betreff: Ihr neuer Stromvertrag

Sehr geehrter Herr Yilmaz,

vielen Dank für Ihr Interesse an unserem Stromtarif „Grün Plus“. Gern beantworte ich Ihre Fragen.

Sie möchten wissen, ob Sie sofort wechseln können. Ihr Vertrag bei Ihrem alten Anbieter läuft noch bis zum 31. Mai. Wenn Sie uns jetzt beauftragen, kündigen wir Ihren alten Vertrag für Sie, und Sie bekommen ab dem 1. Juni Strom von uns. Sie müssen sich um nichts kümmern.

Der Preis für „Grün Plus“ ist etwas höher als bei unserem normalen Tarif, nämlich 2 Cent pro Kilowattstunde. Dafür kommt der Strom zu 100 Prozent aus Wind- und Sonnenenergie aus der Region. Für einen Haushalt mit drei Personen wie Ihren macht das ungefähr 5 Euro im Monat aus.

Als Neukunde bekommen Sie im ersten Jahr einen Bonus von 50 Euro. Dieser wird nicht ausbezahlt, sondern mit Ihrer ersten Jahresrechnung verrechnet.

Für den Wechsel brauchen wir noch den aktuellen Zählerstand und die Zählernummer. Sie finden beides auf dem Stromzähler, der meistens im Keller hängt. Am einfachsten schicken Sie uns ein Foto davon.

Mit freundlichen Grüßen
Martin Lorenz
Stadtwerke Ost"""),
 ("Herr Yilmaz möchte …",["seinen Stromanbieter wechseln."]),
 [("Ab wann kann Herr Yilmaz Strom von den Stadtwerken bekommen?",["ab Juni","sofort","ab dem 31. Mai"],0,"Desde el 1 de junio; el contrato viejo termina el 31 de mayo."),
  ("Den alten Vertrag …",["kündigen die Stadtwerke für Herrn Yilmaz.","muss Herr Yilmaz selbst schriftlich kündigen.","kann Herr Yilmaz nicht kündigen."],0,"«kündigen wir Ihren alten Vertrag für Sie»."),
  ("Der Tarif „Grün Plus“ …",["kostet mehr als der normale Tarif.","ist billiger als der normale Tarif.","kostet 5 Euro im Monat."],0,"2 céntimos más por kWh; unos 5 € más al mes."),
  ("Den Bonus von 50 Euro …",["zieht man von der ersten Rechnung ab.","bekommt Herr Yilmaz bar.","bekommt Herr Yilmaz jedes Jahr."],0,"«mit Ihrer ersten Jahresrechnung verrechnet»."),
  ("Herr Yilmaz soll …",["ein Foto vom Stromzähler schicken.","einen Termin für den Zähler machen.","den Zähler in den Keller bringen."],0,"Foto con lectura y número del contador.")]),
 (("einen Nebenjob","""a  Nachhilfeinstitut Lernplus
Lehrkräfte für Englisch und Französisch gesucht, nachmittags, 10–15 Std./Woche.

b  Messe Frankfurt
Hostessen und Hosts für Messen im Frühjahr und Herbst. Gute Englischkenntnisse nötig.

c  Café Bohne
Aushilfe hinter der Theke, nur sonntags 8–14 Uhr.

d  Zeitungsverlag
Zeitungen austragen, morgens 4–6 Uhr, Mo–Sa. Fahrrad nötig.

e  Umzugsfirma Kraft
Starke Helfer für Umzüge am Wochenende. Bezahlung bar am selben Tag.

f  Seniorenheim Abendrot
Menschen für Gespräche, Spiele und Spaziergänge mit unseren Bewohnern gesucht. Ehrenamtlich."""),
 ("Jonas trägt gern schwere Sachen und braucht schnell Geld.","e"),
 [("Frau Duval kommt aus Frankreich und unterrichtet gern Kinder.","a","Profesores de francés por la tarde."),
  ("Lukas studiert und hat nur am Sonntag Zeit.","c","Solo domingos."),
  ("Herr Reiter ist pensioniert und möchte älteren Menschen Gesellschaft leisten. Geld braucht er nicht.","f","Voluntariado en la residencia."),
  ("Nina steht früh auf, hat aber kein Fahrrad.","X","Repartir periódicos exige bici. No hay solución."),
  ("Paul spricht sehr gut Englisch und möchte nur ein paar Wochen im Jahr arbeiten.","b","Ferias en primavera y otoño.")])),

A2(20,(("Mehr als nur ein Friseur","""Wer bei Michael Sander einen Termin hat, muss sich nicht beeilen. Der Friseur aus Magdeburg fährt nämlich selbst zu seinen Kunden – in Altenheime, Krankenhäuser und zu Menschen, die ihre Wohnung nicht mehr verlassen können. In seinem Kofferraum hat er alles, was er braucht: Scheren, Föhn, ein Waschbecken zum Aufklappen und einen Spiegel.

Früher hatte Sander einen eigenen Salon in der Innenstadt. Doch als seine Großmutter nach einem Unfall im Rollstuhl saß, hat er gemerkt, wie schwer es für sie war, zum Friseur zu gehen. „Sie hat sich so gefreut, als ich ihr zu Hause die Haare gemacht habe. Da wusste ich: Das brauchen viele Menschen.“ Vor sechs Jahren hat er den Salon verkauft.

Seine Kunden sind zwischen 50 und 102 Jahre alt. Viele kennt er schon lange. „Für manche ist mein Besuch der Höhepunkt der Woche“, sagt er. Oft bleibt er länger, als er eigentlich muss, trinkt einen Kaffee und hört sich Geschichten an. Für einen Haarschnitt verlangt er 25 Euro, etwas mehr als in einem normalen Salon, weil er auch die Fahrt bezahlen muss.

Inzwischen hat Sander so viele Anfragen, dass er eine zweite Friseurin eingestellt hat. Und er bildet aus: Seine Auszubildende Jessica lernt nicht nur Haare schneiden, sondern auch, wie man mit Menschen umgeht, die krank oder vergesslich sind."""),
 ("Michael Sander arbeitet …",["bei seinen Kunden."]),
 [("Herr Sander hatte die Idee, als …",["er gesehen hat, wie schwer es seiner Großmutter fiel, zum Friseur zu gehen.","er seinen Salon verloren hat.","er selbst einen Unfall hatte und viele Monate nicht mehr in seinem Salon arbeiten konnte."],0,"Su abuela, en silla de ruedas tras un accidente."),
  ("Seinen Salon …",["hat er verkauft.","hat er noch.","hat seine Großmutter übernommen."],0,"Lo vendió hace seis años."),
  ("Bei vielen Kunden …",["bleibt er länger, als nötig ist.","bleibt er nur ein paar Minuten.","trinkt er nichts."],0,"Se queda, toma café y escucha historias."),
  ("Ein Haarschnitt bei Herrn Sander …",["ist teurer als in einem Salon.","kostet weniger als in einem Salon.","kostet für alte Menschen weniger."],0,"25 €, algo más que en una peluquería normal, por el desplazamiento."),
  ("Jessica …",["lernt den Beruf bei Herrn Sander.","ist die zweite Friseurin im Salon.","arbeitet im Altenheim."],0,"Es su aprendiz.")]),
 (("in der Stadtverwaltung","""Stadtverwaltung · Technisches Rathaus · Wegweiser

4. OG   Stadtplanung · Denkmalschutz
3. OG   Bauordnung (Bauanträge) · Vermessung
2. OG   Abfallberatung (Mülltonnen, Sperrmüll) · Straßenreinigung · Grünflächen (Parks, Bäume)
1. OG   Verkehrsbehörde (Parkausweise, Umzugs-Halteverbot) · Stadtwerke-Kundencenter (Strom, Wasser)
EG      Information · Kasse · Wartebereich"""),
 ("Sie möchten am Eingang fragen, wohin Sie gehen müssen.",["EG","1. OG","anderes Stockwerk"],0),
 [("Sie ziehen um und möchten, dass vor Ihrem Haus niemand parkt, damit der Umzugswagen Platz hat.",["1. OG","2. OG","anderes Stockwerk"],0,"Umzugs-Halteverbot, Verkehrsbehörde, 1. OG."),
  ("Sie haben ein altes Sofa und wissen nicht, wie Sie es loswerden.",["3. OG","2. OG","anderes Stockwerk"],1,"Sperrmüll, Abfallberatung, 2. OG."),
  ("Vor Ihrem Haus ist ein großer Baum krank. Sie möchten das melden.",["EG","4. OG","anderes Stockwerk"],2,"Grünflächen (Bäume), 2. OG."),
  ("Sie möchten Ihr Haus vergrößern und müssen einen Antrag stellen.",["3. OG","4. OG","anderes Stockwerk"],0,"Bauanträge, 3. OG. La 4.ª es la trampa de Stadtplanung."),
  ("Ihre Wasserrechnung ist zu hoch. Sie haben eine Frage dazu.",["1. OG","EG","anderes Stockwerk"],0,"Stadtwerke-Kundencenter, 1. OG. La planta baja es la trampa de la caja.")]),
 (("""Von: julian.peters@gmx.de · An: info@tanzschule-schwung.de · Betreff: Hochzeitskurs

Sehr geehrte Damen und Herren,

meine Verlobte und ich heiraten am 20. September, und wir möchten auf unserer Hochzeit einen Walzer tanzen. Leider können wir beide überhaupt nicht tanzen. Deshalb interessieren wir uns für Ihren Kurs „Fit für die Hochzeit“.

Auf Ihrer Internetseite steht, dass der Kurs sechs Termine hat und immer dienstags stattfindet. Wir haben dazu einige Fragen.

Erstens: Meine Verlobte arbeitet in einem Krankenhaus und hat oft Spätdienst. Ist es möglich, einmal einen Termin ausfallen zu lassen und ihn an einem anderen Tag nachzuholen?

Zweitens: Wir möchten nicht nur den Walzer lernen, sondern auch einen modernen Tanz zu unserem Lieblingslied. Bieten Sie auch Privatstunden an, in denen wir unseren eigenen Tanz einüben können? Und was kosten sie?

Drittens: Wir haben gelesen, dass man bequeme Schuhe tragen soll. Kann man auch in Turnschuhen tanzen, oder brauchen wir spezielle Tanzschuhe?

Der nächste Kurs beginnt laut Internet am 1. Juli. Das würde zeitlich gut passen. Wir freuen uns auf Ihre Antwort.

Mit freundlichen Grüßen
Julian Peters"""),
 ("Herr Peters heiratet …",["im September."]),
 [("Herr Peters und seine Verlobte …",["haben noch nie getanzt.","tanzen schon lange zusammen.","sind Tanzlehrer."],0,"«können wir beide überhaupt nicht tanzen»."),
  ("Herr Peters fragt, ob seine Verlobte …",["einen verpassten Termin später machen kann.","den ganzen Kurs auch am Dienstagabend machen kann.","im Krankenhaus tanzen kann."],0,"Recuperar una clase otro día por los turnos de tarde."),
  ("Zusätzlich zum Walzer möchte das Paar …",["einen eigenen Tanz zu einem bestimmten Lied lernen.","einen zweiten Kurs am Dienstag machen.","Tanzschuhe kaufen."],0,"Clases privadas para su canción favorita."),
  ("Herr Peters möchte wissen, …",["ob man mit Sportschuhen tanzen darf.","wo man in der Stadt günstige Tanzschuhe kaufen kann.","was Tanzschuhe kosten."],0,"Pregunta si valen zapatillas."),
  ("Der Kurs …",["beginnt am 1. Juli.","beginnt im September.","hat schon begonnen."],0,"Según la web, el próximo empieza el 1 de julio.")]),
 (("einen Ort zum Feiern","""a  Bootshaus am See
Feiern direkt am Wasser, bis 60 Personen. Grillplatz vorhanden. Nur Mai–September.

b  Kinderspielhaus Bunt
Kindergeburtstage mit Programm (Basteln, Spiele) für 8–15 Kinder. Essen inklusive.

c  Kegelbahn „Alle Neune“
Bahn mieten pro Stunde, ideal für Gruppen bis 12 Personen. Kleine Speisekarte.

d  Restaurant Schlossblick
Festsaal für Hochzeiten bis 150 Gäste, Menü nach Wunsch.

e  Escape Room „Rätselhaft“
Spannung für 2–6 Personen ab 14 Jahren. Dauer: 60 Minuten.

f  Partyraum Keller 7
Raum ohne Bedienung zum Selbstgestalten, für bis zu 40 Personen. Musikanlage vorhanden."""),
 ("Familie Abt sucht einen Ort für den 6. Geburtstag ihrer Tochter mit zehn Freundinnen.","b"),
 [("Paul möchte mit fünf Freunden etwas Spannendes erleben und Rätsel lösen.","e","Escape room para 2–6 personas."),
  ("Frau und Herr Moll heiraten im Oktober und laden 120 Gäste ein.","d","Salón para bodas hasta 150."),
  ("Sven möchte mit 30 Freunden feiern und selbst für Essen und Getränke sorgen.","f","Sala sin servicio para 40, con música."),
  ("Lea möchte im Dezember mit Kollegen draußen grillen.","X","El Bootshaus solo abre de mayo a septiembre. No hay solución."),
  ("Herr Graf möchte mit seinem Kegelclub einen Abend verbringen. Sie sind zehn Leute.","c","Bolera para grupos de hasta 12.")])),
]
