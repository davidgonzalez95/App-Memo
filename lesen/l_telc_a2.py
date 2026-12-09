# telc Deutsch A2 (Start Deutsch 2) · Lesen · Modellsätze 2–20 propios.
# Formato oficial (Übungstest telc 2024): Teil 1 tablero informativo (5 × a/b/c), Teil 2 artículo de
# unas 200 palabras (5 × richtig/falsch), Teil 3 ocho anuncios a–h y cinco situaciones (una sin anuncio = x).
from base import *

def TA2(n,t1,t2,t3):
    (lugar,tafel),i1=t1; (tit,art),i2=t2; ads,i3=t3
    L=list("abcdefgh")+["x"]
    return modelo("telc","A2",n,30,[
        teil("Teil 1","Lesen Sie die Informationstafel "+lugar+". Wohin gehen Sie? Wählen Sie a, b oder c.",[it(p,o,c,e) for p,o,c,e in i1],texto=tafel),
        teil("Teil 2","Lesen Sie den Zeitungstext. Sind die Aussagen richtig oder falsch?",[it(p,["Richtig","Falsch"],0 if v else 1,e) for p,v,e in i2],texto=tit+"\n\n"+art),
        teil("Teil 3","Lesen Sie die Situationen 11–15 und die Anzeigen a–h. Welche Anzeige passt? Für eine Situation gibt es keine Anzeige. Markieren Sie dann x.",[it(p,L,L.index(c),e) for p,c,e in i3],texto=ads)])

TELC_A2_LESEN=[]
TELC_A2_LESEN+=[
TA2(2,((("im Kaufhaus","""KAUFHAUS WALDHEIM

Untergeschoss: Lebensmittel · Feinkost · Getränke · Haushaltswaren
Erdgeschoss: Kosmetik · Lederwaren · Uhren · Kundenservice · Reisebüro
1. Stock: Damenmode · Dessous · Hüte und Schals
2. Stock: Herrenmode · Sportartikel · Fahrräder · Camping
3. Stock: Kinderwelt (Mode, Spielwaren) · Schreibwaren · Bücher
4. Stock: Möbel · Lampen · Teppiche · Restaurant mit Terrasse""")),
 [("Sie möchten einen Schlafsack für den Urlaub kaufen.",["Erdgeschoss","2. Stock","anderes Stockwerk"],1,"Camping, 2.º piso."),
  ("Sie suchen ein Buch für Ihren Sohn.",["1. Stock","3. Stock","anderes Stockwerk"],1,"Libros, 3.º piso."),
  ("Sie möchten eine Flugreise buchen.",["Erdgeschoss","4. Stock","anderes Stockwerk"],0,"Reisebüro, planta baja."),
  ("Sie brauchen einen neuen Kochtopf.",["Erdgeschoss","4. Stock","anderes Stockwerk"],2,"Haushaltswaren, sótano."),
  ("Sie möchten nach dem Einkaufen draußen etwas essen.",["3. Stock","4. Stock","anderes Stockwerk"],1,"Restaurante con terraza, 4.º piso.")]),
 (("Rocksänger heiratet heimlich","""Der Sänger Max Lorenz (38), bekannt als Frontmann der Band „Nachtschicht“, hat am vergangenen Samstag seine langjährige Freundin Sara Kling geheiratet. Die beiden kennen sich schon seit der Schulzeit in Rostock.

Die Hochzeit war ein Geheimnis: Nur 30 Gäste, vor allem Familie und enge Freunde, wussten davon. Gefeiert wurde nicht in einem teuren Hotel, sondern auf dem Bauernhof von Saras Eltern an der Ostsee. Fotografen waren nicht eingeladen.

Erst am Montag hat Lorenz ein Foto im Internet gezeigt: Das Paar steht barfuß am Strand. „Wir wollten einen Tag nur für uns“, schreibt er dazu. Seine Fans gratulierten sofort – in wenigen Stunden bekam das Foto über 200 000 Likes.

Eine Hochzeitsreise gibt es vorerst nicht. Die Band beginnt nächste Woche ihre große Tour durch Deutschland und Österreich. Sara Kling, die als Kinderärztin arbeitet, wird ihren Mann aber bei einigen Konzerten begleiten. Im Winter wollen die beiden dann zwei Monate nach Neuseeland fahren."""),
 [("Max Lorenz und Sara Kling kennen sich schon lange.",True,"Desde el colegio."),
  ("Die Hochzeit war in einem Hotel an der Ostsee.",False,"En la granja de los padres de Sara."),
  ("Lorenz hat am Samstag ein Foto im Internet gezeigt.",False,"El lunes."),
  ("Das Paar macht gleich nach der Hochzeit eine Reise.",False,"Primero la gira; el viaje, en invierno."),
  ("Sara Kling fährt zu manchen Konzerten mit.",True,"«bei einigen Konzerten begleiten».")]),
 ("""a  Sprachschule Babel: Spanisch-Intensivkurs in Málaga, 2 Wochen, mit Unterkunft in Gastfamilie.
b  Reisebüro Fernweh: Last-Minute-Flüge in die Türkei ab 99 €.
c  Hotel Alpenrose: Wanderwochen im Juli, mit Bergführer. Halbpension.
d  Studentenjobs.de: Babysitter für Familie in Barcelona gesucht, Juli–August, Spanischkenntnisse nötig.
e  Busreisen König: Tagesfahrt nach Prag am 12. Mai, 39 € inkl. Stadtführung.
f  Englisch für den Beruf: Abendkurs an der VHS, montags, 12 Termine.
g  Jugendherberge Meer: Familienzimmer auf Sylt, noch frei im August.
h  Gästeführer gesucht! Für Stadtführungen auf Englisch, auch am Wochenende.""",
 [("Sie möchten im Sommer mit Ihren Kindern an die Nordsee.","g","Habitación familiar en Sylt en agosto."),
  ("Sie möchten im Urlaub Spanisch lernen und bei einer Familie wohnen.","a","Curso intensivo con familia de acogida."),
  ("Sie sprechen gut Englisch und suchen einen Nebenjob in Ihrer Stadt.","h","Guía turístico en inglés."),
  ("Sie möchten an einem Tag eine andere Stadt besuchen.","e","Excursión de un día a Praga."),
  ("Sie möchten einen Kochkurs in Italien machen.","x","Ningún anuncio. x.")])),

TA2(3,((("im Bahnhof","""HAUPTBAHNHOF · INFORMATION

Untergeschoss: S-Bahn · U-Bahn · Gepäckschließfächer · Toiletten
Erdgeschoss: Reisezentrum · Fundbüro · Bäckerei · Blumen · Zeitschriften
1. Stock: Gleise 1–14 · Wartesaal · DB Lounge
2. Stock: Restaurants · Apotheke · Friseur · Polizei""")),
 [("Sie haben im Zug Ihre Jacke vergessen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Fundbüro, planta baja."),
  ("Sie möchten Ihren Rucksack für ein paar Stunden einschließen.",["Untergeschoss","Erdgeschoss","anderes Stockwerk"],0,"Schließfächer, sótano."),
  ("Sie brauchen Medikamente gegen Halsschmerzen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],2,"Farmacia, 2.º piso."),
  ("Ihr Zug fährt von Gleis 9.",["1. Stock","2. Stock","anderes Stockwerk"],0,"Vías 1–14, 1.er piso."),
  ("Man hat Ihr Handy gestohlen.",["Erdgeschoss","2. Stock","anderes Stockwerk"],1,"Policía, 2.º piso. La planta baja es la trampa de objetos perdidos.")]),
 (("Schüler bauen Bänke für ihre Stadt","""In Hameln gibt es seit diesem Sommer 20 neue Bänke – gebaut von Jugendlichen. Die Schüler der Klasse 9b der Gesamtschule haben ein halbes Jahr lang im Werkunterricht gearbeitet. Das Holz hat ein Sägewerk aus der Region geschenkt, die Schrauben und die Farbe hat die Stadt bezahlt.

Die Idee kam von einer Schülerin. „Meine Oma geht gern spazieren, aber sie muss sich oft ausruhen. Am Weserufer gab es fast keine Bänke“, erzählt Melina (15). Die Klasse hat dann Senioren gefragt, wo sie sich Bänke wünschen.

Jede Bank hat ein kleines Schild mit dem Namen des Schülers, der sie gebaut hat. Bürgermeister Wolf ist begeistert: „Die Jugendlichen haben gezeigt, dass sie Verantwortung übernehmen.“ Nächstes Jahr soll die neue Klasse 9 Tische für den Spielplatz am Bürgergarten bauen."""),
 [("Die Bänke haben Jugendliche gebaut.",True,"Alumnos de 9.º."),
  ("Das Holz hat die Stadt bezahlt.",False,"Lo regaló un aserradero; la ciudad pagó tornillos y pintura."),
  ("Melinas Großmutter hatte die Idee.",False,"La idea fue de Melina, pensando en su abuela."),
  ("Die Schüler haben ältere Menschen um ihre Meinung gebeten.",True,"Preguntaron a mayores dónde querían bancos."),
  ("Nächstes Jahr bauen die Schüler weitere Bänke.",False,"Mesas para el parque infantil.")]),
 ("""a  Computerhilfe für Senioren: Wir kommen zu Ihnen nach Hause. Tel. 0511 23 45 67.
b  Tanzkurs „Salsa für Singles“ – jeden Freitag, 20 Uhr, keine Partner nötig.
c  Verkaufe Kinderwagen, wenig benutzt, 80 €. Abholung in Lindenau.
d  Suche Nachmieter für 2-Zimmer-Wohnung mit Balkon, ab 1. Juni, 540 € kalt.
e  Biete Nachhilfe in Deutsch und Englisch für Schüler der Klassen 5–10.
f  Gartenhilfe gesucht: Rasen mähen und Hecke schneiden, 2× im Monat.
g  Fahrgemeinschaft nach Hannover: Mo–Fr, Abfahrt 7 Uhr ab Marktplatz.
h  Second-Hand-Laden „Kleiderbügel“: Damen- und Herrenmode, Di–Sa 10–18 Uhr.""",
 [("Sie fahren jeden Tag zur Arbeit nach Hannover und möchten nicht allein im Auto sitzen.","g","Coche compartido."),
  ("Sie suchen eine Wohnung mit Balkon.","d","Piso de 2 habitaciones con balcón."),
  ("Ihr Großvater weiß nicht, wie man E-Mails schreibt.","a","Ayuda informática para mayores, a domicilio."),
  ("Sie möchten tanzen lernen, haben aber keinen Partner.","b","Salsa sin pareja."),
  ("Sie suchen gebrauchte Möbel für Ihre Wohnung.","x","La h vende ropa, no muebles. x.")])),
]
TELC_A2_LESEN+=[
TA2(4,((("im Ärztehaus","""ÄRZTEHAUS AM PARK

Erdgeschoss: Apotheke · Sanitätshaus · Anmeldung Labor
1. Stock: Dr. Stein, Hausarzt · Dr. Ruiz, Frauenärztin
2. Stock: Dr. Klein, Kinderarzt · Logopädie (Sprachtherapie)
3. Stock: Dr. Hartmann, Zahnarzt · Dr. Weber, Hautarzt
4. Stock: Physiotherapie · Massage · Rückenschule""")),
 [("Ihr Sohn (4) spricht noch nicht richtig. Der Arzt hat ihm eine Therapie verschrieben.",["2. Stock","4. Stock","anderes Stockwerk"],0,"Logopädie, 2.º piso."),
  ("Sie haben einen roten Ausschlag am Arm.",["1. Stock","3. Stock","anderes Stockwerk"],1,"Dermatólogo, 3.º."),
  ("Sie möchten Ihr Blut untersuchen lassen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Labor, planta baja."),
  ("Sie haben Probleme mit dem Rücken und möchten einen Kurs machen.",["3. Stock","4. Stock","anderes Stockwerk"],1,"Rückenschule, 4.º."),
  ("Sie sind schwanger und haben einen Termin zur Kontrolle.",["2. Stock","3. Stock","anderes Stockwerk"],2,"Ginecóloga, 1.er piso.")]),
 (("Die Stadt verschenkt Bäume","""Wer in Münster einen Garten hat, kann jetzt kostenlos einen Baum bekommen. Die Stadt verschenkt im Herbst 500 junge Obstbäume: Äpfel, Birnen und Kirschen. Damit will sie etwas für das Klima und für die Bienen tun.

Interessierte müssen sich bis zum 15. Oktober im Internet anmelden. Jeder Haushalt bekommt höchstens zwei Bäume. Abholen kann man sie am 2. November auf dem Hof der Stadtgärtnerei. Wer kein Auto hat, kann sich die Bäume auch bringen lassen – das kostet dann aber 10 Euro.

Schon im letzten Jahr gab es die Aktion, damals mit 300 Bäumen. Nach zwei Tagen waren alle weg. „Das Interesse war riesig“, sagt Gärtnerin Petra Lohmann. Deshalb gibt es dieses Jahr mehr. Mitarbeiter der Stadtgärtnerei erklären bei der Abholung auch, wie man den Baum richtig pflanzt."""),
 [("Die Bäume kosten nichts.",True,"Gratis."),
  ("Man kann so viele Bäume bekommen, wie man möchte.",False,"Máximo dos por hogar."),
  ("Wer die Bäume nach Hause bringen lässt, muss bezahlen.",True,"10 €."),
  ("Letztes Jahr hat die Stadt mehr Bäume verschenkt.",False,"Fueron 300; este año 500."),
  ("Bei der Abholung bekommt man Tipps zum Pflanzen.",True,"Explican cómo plantarlo.")]),
 ("""a  Fitnessstudio Aktiv: Probetraining gratis, geöffnet täglich 6–23 Uhr.
b  Musikschule: Klavierunterricht für Kinder ab 6 und Erwachsene.
c  Kinderflohmarkt in der Grundschule, Sa 10–13 Uhr: Spielzeug, Kleidung, Bücher.
d  Reparaturservice für Waschmaschinen und Geschirrspüler – auch am Wochenende.
e  Restaurant Olivo sucht Koch/Köchin in Vollzeit.
f  Yoga für Schwangere, Di 18 Uhr, Hebammenpraxis Mondschein.
g  Mitfahrgelegenheit Berlin–München, Freitag, noch 2 Plätze frei.
h  Deutschkurs B1 am Wochenende, Sprachschule Wortschatz, Start 3. März.""",
 [("Ihre Spülmaschine ist am Samstag kaputtgegangen.","d","Reparación también en fin de semana."),
  ("Sie arbeiten unter der Woche und möchten Ihr Deutsch verbessern.","h","Curso B1 el fin de semana."),
  ("Sie möchten für Ihre Kinder billig Spielsachen kaufen.","c","Mercadillo infantil."),
  ("Sie möchten am Freitag nach München fahren, haben aber kein Auto.","g","Compartir coche Berlín–Múnich."),
  ("Sie möchten Gitarre spielen lernen.","x","La b solo enseña piano. x.")])),

TA2(5,((("im Rathaus","""RATHAUS · WEGWEISER

Erdgeschoss: Bürgerbüro (Pass, Personalausweis, Anmeldung) · Information
1. Stock: Standesamt (Heirat, Geburt) · Kasse
2. Stock: Ausländerbehörde · Sozialamt · Wohngeld
3. Stock: Bauamt · Ordnungsamt (Parkausweise, Gewerbe)""")),
 [("Sie möchten ein eigenes kleines Geschäft eröffnen und müssen es anmelden.",["2. Stock","3. Stock","anderes Stockwerk"],1,"Gewerbe, Ordnungsamt, 3.º."),
  ("Ihr Personalausweis ist nicht mehr gültig.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Bürgerbüro, planta baja."),
  ("Sie haben wenig Geld und brauchen Hilfe für die Miete.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Wohngeld, 2.º."),
  ("Sie möchten im Sommer heiraten.",["Erdgeschoss","2. Stock","anderes Stockwerk"],2,"Standesamt, 1.er piso."),
  ("Sie brauchen einen Parkausweis für Ihre Straße.",["3. Stock","Erdgeschoss","anderes Stockwerk"],0,"Ordnungsamt, 3.º.")]),
 (("Busfahrer rettet Katze","""Eine ungewöhnliche Pause hat ein Busfahrer in Augsburg am Dienstag gemacht. Kurz vor der Haltestelle „Stadtpark“ sah Robert Kaiser (52) eine kleine Katze mitten auf der Straße sitzen. Er hielt den Bus an, stieg aus und trug das Tier vorsichtig zum Straßenrand.

Die Fahrgäste haben applaudiert. „Niemand hat sich über die zwei Minuten Verspätung beschwert“, erzählt Kaiser. Ein Fahrgast hat die Szene mit dem Handy gefilmt. Das Video ist jetzt im Internet sehr beliebt.

Die Katze hatte kein Halsband. Kaiser hat sie nach Feierabend zum Tierheim gebracht. Dort hat man festgestellt, dass sie gesund ist. Die Besitzerin hat sich inzwischen gemeldet: Die Katze war seit drei Tagen verschwunden. Als Dankeschön hat sie dem Busfahrer einen Kuchen gebacken."""),
 [("Der Busfahrer hat die Katze an der Haltestelle gefunden.",False,"Poco antes de la parada, en medio de la calle."),
  ("Die Fahrgäste haben sich über die Pause geärgert.",False,"Aplaudieron; nadie se quejó."),
  ("Ein Fahrgast hat ein Video gemacht.",True,"Con el móvil."),
  ("Kaiser hat die Katze sofort zum Tierheim gebracht.",False,"Después del trabajo."),
  ("Die Katze hat jetzt wieder ihre Besitzerin.",True,"La dueña se ha presentado.")]),
 ("""a  Babysitterin (19) mit Erfahrung hat abends und am Wochenende Zeit.
b  Hausaufgabenhilfe für Grundschüler, Mo–Do 14–16 Uhr, Gemeindezentrum.
c  Volkshochschule: Nähkurs für Anfänger, 5 Abende.
d  Kochkurs „Schnelle Küche“ – gesund kochen in 30 Minuten.
e  Fahrradverleih am Bahnhof: Räder ab 10 € pro Tag.
f  Biete Wohnung zur Zwischenmiete, Juli–September, möbliert.
g  Englisch-Konversation mit Native Speaker, kleine Gruppen.
h  Gartencenter Grünfink: alles für Balkon und Garten, So geschlossen.""",
 [("Sie möchten am Sonntag Blumen für Ihren Balkon kaufen.","x","El Gartencenter cierra los domingos. x."),
  ("Sie arbeiten bis spät und haben wenig Zeit zum Kochen.","d","Cocina rápida."),
  ("Sie möchten am Samstagabend ins Kino und suchen jemanden für Ihre Kinder.","a","Canguro fines de semana."),
  ("Sie suchen für den Sommer eine Wohnung mit Möbeln.","f","Subarriendo amueblado jul–sep."),
  ("Sie möchten Ihre Englischkenntnisse durch Sprechen verbessern.","g","Conversación en inglés.")])),

TA2(6,((("im Möbelhaus","""MÖBELHAUS HEIMWERT

Untergeschoss: Abholung · Lager · Kasse für große Möbel
Erdgeschoss: Küchenzubehör · Geschirr · Dekoration · Restaurant
1. Stock: Wohnzimmer · Sofas · Regale · Teppiche
2. Stock: Schlafzimmer · Matratzen · Kinderzimmer
3. Stock: Büromöbel · Badmöbel · Gartenmöbel""")),
 [("Sie arbeiten zu Hause und brauchen einen neuen Schreibtisch.",["1. Stock","3. Stock","anderes Stockwerk"],1,"Büromöbel, 3.º."),
  ("Sie wollen ein Bett für Ihr Baby.",["2. Stock","Erdgeschoss","anderes Stockwerk"],0,"Kinderzimmer, 2.º."),
  ("Sie haben einen Schrank gekauft und möchten ihn mitnehmen.",["Erdgeschoss","2. Stock","anderes Stockwerk"],2,"Abholung, sótano."),
  ("Sie suchen schöne Gläser für Wein.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Geschirr, planta baja."),
  ("Sie möchten einen Teppich für Ihr Wohnzimmer.",["1. Stock","2. Stock","anderes Stockwerk"],0,"Teppiche, 1.er piso.")]),
 (("Ein Museum zum Anfassen","""In den meisten Museen heißt es: „Bitte nicht berühren!“ Im neuen Technikmuseum in Kassel ist das anders. Hier dürfen die Besucher fast alles ausprobieren: Sie können in einem alten Auto sitzen, eine Dampfmaschine starten oder mit einem Roboter Fußball spielen.

Das Museum hat im März eröffnet und hatte schon 40 000 Besucher. Besonders beliebt ist es bei Familien. Für Kinder unter zwölf Jahren ist der Eintritt frei, Erwachsene zahlen 9 Euro.

Am Wochenende ist es oft sehr voll. Die Museumsleitung empfiehlt deshalb, die Karten vorher im Internet zu kaufen. Wer am Dienstag kommt, hat meistens mehr Ruhe – und bezahlt nur die Hälfte. Montags ist das Museum geschlossen."""),
 [("Im Technikmuseum darf man die Ausstellungsstücke benutzen.",True,"Se puede probar casi todo."),
  ("Das Museum gibt es schon viele Jahre.",False,"Abrió en marzo."),
  ("Kinder bis zwölf Jahre bezahlen keinen Eintritt.",True,"Gratis para menores de 12."),
  ("Am Wochenende ist das Museum weniger voll.",False,"Muy lleno."),
  ("Am Dienstag ist der Eintritt billiger.",True,"Mitad de precio.")]),
 ("""a  Hundesitter gesucht: für zwei Wochen im August, bei uns zu Hause.
b  Nachbarschaftshilfe: Wir gehen für ältere Menschen einkaufen.
c  Computerkurs für Anfänger, Seniorenzentrum, Do 10 Uhr.
d  Verkaufe Fernseher, 2 Jahre alt, 150 €.
e  Kleiner Chor sucht Sängerinnen und Sänger, Proben Mi 19 Uhr.
f  Umzugshilfe gesucht! Samstag, 8 Uhr, 50 € Bezahlung.
g  Fahrschule Tempo: Führerscheinkurse auch in den Ferien.
h  Tausche Kinderkleidung Größe 98 gegen Größe 110.""",
 [("Ihre Mutter (80) kann nicht mehr schwer tragen.","b","Hacen la compra para mayores."),
  ("Sie singen gern und haben mittwochs abends Zeit.","e","Coro, miércoles 19 h."),
  ("Sie möchten am Samstag etwas Geld verdienen.","f","Ayuda en mudanza, 50 €."),
  ("Ihre Tochter ist gewachsen und braucht größere Sachen.","h","Intercambio de ropa infantil."),
  ("Sie suchen einen gebrauchten Laptop.","x","Solo hay un televisor. x.")])),

TA2(7,((("in der Universität","""UNIVERSITÄT · HAUPTGEBÄUDE

Erdgeschoss: Studierendensekretariat (Einschreibung) · Mensa · Buchhandlung
1. Stock: Bibliothek · Computerräume · Kopierzentrum
2. Stock: International Office · Studienberatung · Sprachenzentrum
3. Stock: Hörsäle 301–315 · Prüfungsamt""")),
 [("Sie möchten sich für das Studium einschreiben.",["Erdgeschoss","2. Stock","anderes Stockwerk"],0,"Sekretariat, planta baja."),
  ("Sie wollen einen Spanischkurs an der Uni machen.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Sprachenzentrum, 2.º."),
  ("Ihre Vorlesung ist im Hörsaal 309.",["2. Stock","3. Stock","anderes Stockwerk"],1,"3.er piso."),
  ("Sie müssen Ihre Abschlussarbeit drucken lassen.",["Erdgeschoss","3. Stock","anderes Stockwerk"],2,"Kopierzentrum, 1.er piso."),
  ("Sie möchten zu Mittag essen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Mensa, planta baja.")]),
 (("Schwimmbad bleibt länger geschlossen","""Schlechte Nachrichten für alle Schwimmer in Neustadt: Das Hallenbad an der Parkstraße öffnet nicht wie geplant im Januar, sondern frühestens im Mai. Bei der Renovierung haben Arbeiter Probleme mit dem Dach gefunden, die erst repariert werden müssen.

Das Bad ist schon seit einem Jahr geschlossen. Besonders für die Schulen ist das ein Problem: Viele Kinder können nicht mehr am Schwimmunterricht teilnehmen. Die Stadt hat deshalb einen Bus organisiert, der Schulklassen zweimal pro Woche ins Nachbardorf Waldau fährt. Dort gibt es ein kleines Bad.

Die Renovierung wird außerdem teurer: Statt vier Millionen kostet sie jetzt fünf Millionen Euro. Dafür bekommt das neue Bad eine Sauna und ein Becken für Babys."""),
 [("Das Hallenbad öffnet im Januar wieder.",False,"Como pronto en mayo."),
  ("Das Dach muss repariert werden.",True,"Se encontraron problemas en el tejado."),
  ("Schulklassen fahren mit dem Bus in ein anderes Schwimmbad.",True,"A Waldau, dos veces por semana."),
  ("Die Renovierung kostet weniger als geplant.",False,"Cinco millones en vez de cuatro."),
  ("Im neuen Bad gibt es auch ein Becken für ganz kleine Kinder.",True,"Piscina para bebés.")]),
 ("""a  WG-Zimmer frei, 12 m², 330 €, Nähe Uni, ab sofort.
b  Gitarrenunterricht online, auch für Anfänger, 20 € pro Stunde.
c  Café Lese: Bücher tauschen und Kaffee trinken, jeden Sonntag.
d  Fotograf macht Bewerbungsfotos, Termin in 24 Stunden.
e  Studentin bietet Hilfe beim Umzug, mit eigenem Transporter.
f  Laufgruppe für Anfänger, Treffpunkt Stadtpark, Sa 9 Uhr.
g  Nachhilfe Physik und Chemie, Oberstufe.
h  Fahrrad-Werkstatt: Reparaturen sofort, Mo–Fr.""",
 [("Sie brauchen ein Foto für Ihre Bewerbung.","d","Fotos para solicitudes."),
  ("Sie suchen ein günstiges Zimmer, nicht weit von der Uni.","a","Habitación en piso compartido."),
  ("Sie möchten mit anderen Leuten joggen.","f","Grupo de correr."),
  ("Sie haben viele Bücher, die Sie nicht mehr lesen.","c","Intercambio de libros."),
  ("Ihr Motorroller ist kaputt.","x","El taller es de bicis. x.")])),
]
TELC_A2_LESEN+=[
TA2(8,((("im Sportzentrum","""SPORTZENTRUM WEST

Untergeschoss: Schwimmbad · Sauna · Umkleiden
Erdgeschoss: Anmeldung · Sportshop · Café
1. Stock: Fitnessraum · Spinning · Physiotherapie
2. Stock: Halle (Basketball, Badminton) · Kinderturnen
3. Stock: Kursräume (Yoga, Pilates, Tanz) · Kletterwand""")),
 [("Ihre Tochter (5) soll in einer Gruppe turnen.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Kinderturnen, 2.º."),
  ("Sie möchten nach dem Training in die Sauna.",["Untergeschoss","1. Stock","anderes Stockwerk"],0,"Sauna, sótano."),
  ("Sie möchten klettern.",["2. Stock","Erdgeschoss","anderes Stockwerk"],2,"Kletterwand, 3.er piso."),
  ("Sie brauchen neue Tennisschuhe.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Sportshop, planta baja."),
  ("Ihr Arzt hat Ihnen Krankengymnastik verschrieben.",["1. Stock","3. Stock","anderes Stockwerk"],0,"Physiotherapie, 1.er piso.")]),
 (("Oma und Opa als Lesepaten","""In der Grundschule am Lindenplatz in Erfurt kommen jeden Mittwoch sechs Rentner in die Klassen. Sie sind Lesepaten: Sie lesen mit Kindern, die beim Lesen noch Probleme haben. Jeder Pate betreut zwei oder drei Kinder, immer in einem kleinen Raum neben der Bibliothek.

„Viele Kinder lesen zu Hause kaum“, sagt Lehrerin Sabine Groß. „In der Klasse mit 26 Schülern habe ich keine Zeit, mit jedem allein zu üben.“ Die Paten bekommen kein Geld. Sie machen das gern, sagt Günter Hahn (71): „Wenn ein Kind zum ersten Mal ein ganzes Buch allein liest, ist das ein tolles Gefühl.“

Die Schule sucht noch mehr Paten, besonders Männer. Wer mitmachen möchte, braucht keine Ausbildung als Lehrer, muss aber ein polizeiliches Führungszeugnis zeigen."""),
 [("Die Lesepaten kommen einmal pro Woche.",True,"Los miércoles."),
  ("Die Paten lesen mit der ganzen Klasse.",False,"Con dos o tres niños."),
  ("Die Lehrerin hat nicht genug Zeit für jedes Kind.",True,"26 alumnos."),
  ("Die Paten bekommen eine kleine Bezahlung.",False,"No cobran."),
  ("Neue Paten müssen Lehrer gewesen sein.",False,"No hace falta formación de maestro.")]),
 ("""a  Tierheim sucht Helfer zum Hundeausführen, am Wochenende.
b  Reitschule Sonnenhof: Reitstunden für Kinder ab 7 Jahren.
c  Zoo-Führung für Kinder: „Nachts im Zoo“, Freitag 19 Uhr.
d  Biete Katzensitting, wenn Sie im Urlaub sind.
e  Hundesalon Fifi: Waschen und Schneiden.
f  Aquarium mit Fischen zu verschenken.
g  Tierarzt Dr. Moos: Notdienst rund um die Uhr.
h  Hundeschule: Welpenkurs, Start nächsten Montag.""",
 [("Ihr Hund ist nachts krank geworden.","g","Urgencias 24 h."),
  ("Ihr Sohn (8) möchte reiten lernen.","b","Clases desde los 7."),
  ("Sie haben keine Haustiere, möchten aber am Samstag mit Hunden spazieren gehen.","a","Voluntariado en el refugio."),
  ("Sie fahren in Urlaub und Ihre Katze bleibt zu Hause.","d","Cuidado de gatos."),
  ("Sie möchten einen Vogel kaufen.","x","Nadie vende pájaros. x.")])),

TA2(9,((("im Einkaufszentrum","""EINKAUFSZENTRUM NORDSTERN

Untergeschoss: Supermarkt · Drogerie · Parkhaus
Erdgeschoss: Bank · Post · Reinigung · Schuhreparatur · Café
1. Stock: Mode · Sportgeschäft · Spielwaren
2. Stock: Elektronik · Handyshop · Fotostudio · Restaurants""")),
 [("Sie möchten Ihren Anzug reinigen lassen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Reinigung, planta baja."),
  ("Sie brauchen Shampoo und Zahnpasta.",["Erdgeschoss","Untergeschoss","anderes Stockwerk"],1,"Drogerie, sótano."),
  ("Sie suchen ein Geschenk für Ihren Neffen (6).",["1. Stock","2. Stock","anderes Stockwerk"],0,"Spielwaren, 1.er piso."),
  ("Ihr Handy-Vertrag ist zu teuer. Sie möchten einen neuen.",["1. Stock","Erdgeschoss","anderes Stockwerk"],2,"Handyshop, 2.º."),
  ("Sie müssen Geld auf ein Konto einzahlen.",["Erdgeschoss","2. Stock","anderes Stockwerk"],0,"Bank, planta baja.")]),
 (("Ein Bäcker gegen das Wegwerfen","""Jeden Abend um 18 Uhr ist in der Bäckerei Hof in Bremen viel los. Dann verkauft Bäckermeister Jens Hof alles, was vom Tag übrig ist, für die Hälfte des Preises. Was dann noch bleibt, holt eine Gruppe von Freiwilligen ab und bringt es zur Tafel, wo arme Menschen kostenlos Lebensmittel bekommen.

„Früher haben wir jeden Tag fast 20 Kilo Brot weggeworfen“, erzählt Hof. „Das konnte ich nicht mehr sehen.“ Heute sind es weniger als zwei Kilo. Außerdem backt er jetzt am Nachmittag weniger, auch wenn die Regale dann manchmal leer sind.

Nicht alle Kunden finden das gut. Einige haben sich beschwert, weil es um 17 Uhr ihr Lieblingsbrot nicht mehr gibt. Hof bietet deshalb an, Brot vorher telefonisch zu bestellen."""),
 [("Am Abend kostet das Brot in der Bäckerei weniger.",True,"Mitad de precio."),
  ("Die Freiwilligen verkaufen das Brot weiter.",False,"Lo llevan a la Tafel, gratis."),
  ("Heute wirft die Bäckerei mehr Brot weg als früher.",False,"Menos de 2 kg en vez de 20."),
  ("Am Nachmittag ist manchmal nicht mehr jedes Brot da.",True,"Las estanterías a veces vacías."),
  ("Man kann Brot reservieren.",True,"Por teléfono.")]),
 ("""a  Elektriker Strom: Installationen und Reparaturen, auch Notdienst.
b  Malerin streicht Wohnungen günstig, freie Termine ab Mai.
c  Klavier zu verkaufen, 30 Jahre alt, guter Zustand.
d  Fensterputzer: Wir machen Ihre Fenster wieder sauber.
e  Gartenzwerge, Blumentöpfe und mehr – Flohmarkt Sa im Hof.
f  Teppichreinigung: Abholung und Lieferung kostenlos.
g  Schreiner baut Möbel nach Maß.
h  Kleine Wohnung für Wochenendpendler gesucht.""",
 [("In Ihrer Küche funktioniert das Licht nicht mehr.","a","Electricista."),
  ("Sie möchten ein Regal genau für Ihre Wand.","g","Muebles a medida."),
  ("Ihr Teppich ist schmutzig, Sie haben aber kein Auto.","f","Recogen y entregan gratis."),
  ("Sie möchten Ihre Wohnung im Juni neu streichen lassen.","b","Pintora, libre desde mayo."),
  ("Sie möchten Klavier spielen lernen.","x","La c vende un piano, no da clases. x.")])),

TA2(10,((("im Hotel","""HOTEL SEEBLICK

Untergeschoss: Wellness · Schwimmbad · Fitnessraum
Erdgeschoss: Rezeption · Lobby-Bar · Fahrradverleih · Gepäckraum
1. Stock: Restaurant · Frühstücksraum · Kinderspielzimmer
2.–4. Stock: Zimmer
5. Stock: Dachterrasse · Konferenzräume""")),
 [("Sie möchten frühstücken.",["Erdgeschoss","1. Stock","anderes Stockwerk"],1,"Frühstücksraum, 1.er piso."),
  ("Sie möchten ein Fahrrad leihen.",["Erdgeschoss","Untergeschoss","anderes Stockwerk"],0,"Planta baja."),
  ("Sie haben ein Meeting mit Kollegen.",["1. Stock","Erdgeschoss","anderes Stockwerk"],2,"Konferenzräume, 5.º."),
  ("Sie möchten schwimmen.",["Untergeschoss","5. Stock","anderes Stockwerk"],0,"Sótano."),
  ("Ihre Kinder sollen spielen, während Sie essen.",["1. Stock","5. Stock","anderes Stockwerk"],0,"Kinderspielzimmer, 1.er piso.")]),
 (("Junge Firma bringt Essen mit dem Lastenrad","""Seit einem Jahr liefert die Firma „Grünkurier“ in Leipzig Essen aus Restaurants nicht mit dem Auto, sondern mit Lastenrädern. Die vier Gründer sind alle unter 30. „Wir wollten zeigen, dass es auch ohne Abgase geht“, sagt Mitgründerin Lisa Brandt.

Heute arbeiten 25 Fahrerinnen und Fahrer für die Firma, die meisten sind Studierende. Sie verdienen mehr als den Mindestlohn und bekommen Regenkleidung von der Firma. Über 40 Restaurants machen schon mit.

Probleme gibt es im Winter: Bei Schnee und Eis ist das Fahren gefährlich. An solchen Tagen liefert „Grünkurier“ nur in der Innenstadt. Im nächsten Jahr möchte die Firma auch in Halle starten."""),
 [("Die Firma liefert mit dem Auto.",False,"Con bicicletas de carga."),
  ("Die Gründer sind jung.",True,"Todos menores de 30."),
  ("Die Fahrer müssen ihre Regenkleidung selbst kaufen.",False,"La da la empresa."),
  ("Bei Schnee liefert die Firma nicht in die ganze Stadt.",True,"Solo al centro."),
  ("Die Firma arbeitet schon in Halle.",False,"Empezará el año que viene.")]),
 ("""a  Biete Mathe-Nachhilfe für Klasse 7–10, auch online.
b  Spanischkurs für Reisende: 6 Abende, nur das Wichtigste.
c  Tagesmutter hat noch 2 Plätze frei für Kinder unter 3.
d  Suche Tandempartner: Ich spreche Französisch, möchte Deutsch üben.
e  Malkurs für Kinder ab 8, Samstagvormittag.
f  Schwimmkurs für Erwachsene, die Angst vor Wasser haben.
g  Computerkurs: Fotos bearbeiten am PC.
h  Kochkurs: Indisch für Anfänger, Freitag.""",
 [("Sie fahren nächsten Monat nach Spanien und möchten ein paar Sätze lernen.","b","Español para viajeros."),
  ("Sie möchten Französisch sprechen üben.","d","Tándem francés-alemán."),
  ("Ihr Kind ist ein Jahr alt und Sie gehen wieder arbeiten.","c","Madre de día para menores de 3."),
  ("Sie möchten Ihre Urlaubsfotos am Computer schöner machen.","g","Edición de fotos."),
  ("Sie möchten Chinesisch kochen lernen.","x","Solo hay cocina india. x.")])),

TA2(11,((("in der Bibliothek","""STADTBIBLIOTHEK

Erdgeschoss: Ausleihe · Rückgabe · Anmeldung · Zeitungen
1. Stock: Romane · Krimis · Hörbücher
2. Stock: Kinder- und Jugendbücher · Spiele · Vorlesestunde
3. Stock: Sachbücher · Lernzentrum · PC-Plätze · Drucker""")),
 [("Sie möchten einen spannenden Krimi lesen.",["1. Stock","3. Stock","anderes Stockwerk"],0,"Krimis, 1.er piso."),
  ("Sie möchten ein Brettspiel für Ihre Familie ausleihen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],2,"Spiele, 2.º piso."),
  ("Sie möchten Bücher zurückgeben.",["Erdgeschoss","2. Stock","anderes Stockwerk"],0,"Rückgabe, planta baja."),
  ("Sie brauchen einen Computer mit Internet.",["2. Stock","3. Stock","anderes Stockwerk"],1,"PC-Plätze, 3.º."),
  ("Sie möchten ein Buch über Gartenarbeit.",["1. Stock","3. Stock","anderes Stockwerk"],1,"Sachbücher, 3.º.")]),
 (("Rentnerin läuft Marathon","""Mit 74 Jahren ist Hildegard Brenner aus Köln am Sonntag ihren ersten Marathon gelaufen. Für die 42 Kilometer brauchte sie fünf Stunden und 38 Minuten. Sie war die älteste Frau im Rennen.

Mit dem Laufen hat Frau Brenner erst vor sechs Jahren angefangen, nachdem ihr Mann gestorben war. „Ich wollte nicht nur zu Hause sitzen“, sagt sie. Zuerst ist sie nur zehn Minuten im Park gelaufen, dann immer länger. Heute trainiert sie viermal pro Woche mit einer Laufgruppe.

Ihr Arzt war am Anfang nicht begeistert. Nach vielen Untersuchungen hat er aber gesagt, dass sie gesund ist. Das nächste Ziel hat Frau Brenner schon: Im Herbst möchte sie in Berlin laufen."""),
 [("Frau Brenner ist schon mehrere Marathons gelaufen.",False,"Fue el primero."),
  ("Sie war die älteste Läuferin.",True,"La mujer de más edad."),
  ("Sie läuft schon seit ihrer Jugend.",False,"Desde hace seis años."),
  ("Ihr Arzt hatte zuerst Bedenken.",True,"No estaba entusiasmado."),
  ("Im Herbst läuft sie in Köln.",False,"En Berlín.")]),
 ("""a  Wohnungsauflösung: Möbel, Bücher, Geschirr günstig abzugeben, Sa 9–14 Uhr.
b  Familie sucht Au-pair aus dem Ausland ab September.
c  Krankenhaus sucht Nachtwächter.
d  Seniorentanz jeden Donnerstag, 15 Uhr, Gemeindesaal.
e  Gebrauchte Fahrräder – alle repariert, mit Garantie.
f  Elterncafé für Eltern mit Babys, Mi 10 Uhr.
g  Nähmaschine zu verkaufen, kaum benutzt.
h  Sprachschule sucht Lehrer für Deutsch als Fremdsprache.""",
 [("Ihre Mutter (78) möchte gern tanzen gehen.","d","Baile para mayores."),
  ("Sie sind Deutschlehrerin und suchen eine Stelle.","h","Profesores de DaF."),
  ("Sie suchen billig Teller und Tassen.","a","Liquidación de piso."),
  ("Sie haben gerade ein Baby bekommen und möchten andere Eltern treffen.","f","Café para padres con bebés."),
  ("Sie suchen eine Arbeit am Tag in einem Krankenhaus.","x","Solo vigilante nocturno. x.")])),
]
TELC_A2_LESEN+=[
TA2(12,((("im Krankenhaus","""KLINIKUM SÜD · WEGWEISER

Erdgeschoss: Notaufnahme · Aufnahme · Kiosk · Cafeteria
1. Stock: Röntgen · Labor · Chirurgie
2. Stock: Kinderklinik · Geburtsstation
3. Stock: Innere Medizin · Kardiologie (Herz)
4. Stock: Verwaltung · Sozialdienst · Seelsorge""")),
 [("Ihre Freundin hat gerade ein Kind bekommen. Sie möchten sie besuchen.",["2. Stock","3. Stock","anderes Stockwerk"],0,"Geburtsstation, 2.º."),
  ("Sie möchten für einen Patienten eine Zeitschrift kaufen.",["Erdgeschoss","4. Stock","anderes Stockwerk"],0,"Kiosk, planta baja."),
  ("Ihr Vater hat Herzprobleme und liegt im Krankenhaus.",["2. Stock","3. Stock","anderes Stockwerk"],1,"Kardiologie, 3.º."),
  ("Sie haben Fragen zur Rechnung.",["Erdgeschoss","3. Stock","anderes Stockwerk"],2,"Verwaltung, 4.º."),
  ("Der Arzt möchte ein Bild von Ihrer Lunge.",["1. Stock","Erdgeschoss","anderes Stockwerk"],0,"Röntgen, 1.er piso.")]),
 (("Kinder bauen ihren eigenen Spielplatz","""Was wünschen sich Kinder auf einem Spielplatz? Das hat die Stadt Würzburg nicht Erwachsene entscheiden lassen, sondern die Kinder selbst. Für den neuen Spielplatz im Stadtteil Zellerau haben 60 Kinder zwischen sechs und zwölf Jahren Bilder gemalt und kleine Modelle gebaut.

Viele Kinder wünschten sich eine große Rutsche, ein Baumhaus und einen Platz mit Wasser zum Spielen. „Wir haben fast alles gebaut“, sagt Stadtplanerin Eva Krause. Nur einen Swimmingpool, den sich einige Kinder gewünscht hatten, gab es nicht – das war zu teuer.

Beim Bauen haben die Kinder an zwei Samstagen mitgeholfen: Sie haben Blumen gepflanzt und die Holzbänke bunt angemalt. Am Sonntag wurde der Spielplatz eröffnet, mit Musik, Würstchen und Eis. Die Stadt will das Projekt wiederholen: Nächstes Jahr bekommt der Stadtteil Heuchelhof einen neuen Spielplatz, und auch dort sollen die Kinder mitplanen."""),
 [("Erwachsene haben entschieden, wie der Spielplatz aussieht.",False,"Lo decidieron los niños."),
  ("Die Kinder haben Bilder und Modelle gemacht.",True,"Dibujos y maquetas."),
  ("Auf dem Spielplatz gibt es einen Swimmingpool.",False,"Demasiado caro."),
  ("Die Kinder haben bei der Arbeit geholfen.",True,"Plantaron flores y pintaron bancos."),
  ("Im Stadtteil Heuchelhof gibt es schon einen solchen Spielplatz.",False,"Lo tendrá el año que viene.")]),
 ("""a  Babyschwimmen: Kurse für Babys ab 4 Monaten mit Mama oder Papa.
b  Sportverein sucht Trainer für Kinderfußball.
c  Kinderfriseur „Schnipp“: mit Spielecke, ohne Termin.
d  Kindergeburtstag im Zoo: Führung und Kuchen für bis zu 12 Kinder.
e  Gebrauchter Kindersitz fürs Auto, 15 €.
f  Musikgarten: Singen und Musik für Kinder von 1 bis 4.
g  Laternenbasteln für Familien, 2. November, Gemeindehaus.
h  Theater für Kinder: „Der kleine Drache“, So 11 Uhr.""",
 [("Ihre Tochter hat bald Geburtstag und möchte mit Freunden Tiere sehen.","d","Cumpleaños en el zoo."),
  ("Sie möchten mit Ihrem Baby (6 Monate) ins Wasser.","a","Natación para bebés."),
  ("Ihr Sohn (3) singt gern.","f","Música para niños de 1 a 4."),
  ("Sie möchten am Sonntagvormittag mit den Kindern etwas ansehen.","h","Teatro infantil, domingo 11 h."),
  ("Sie suchen einen Kinderwagen.","x","La e es una silla de coche. x.")])),

TA2(13,((("im Kaufhaus","""KAUFHAUS BREUER

Erdgeschoss: Parfümerie · Schmuck · Handtaschen · Information
1. Stock: Damenmode · Damenschuhe · Bademode
2. Stock: Herrenmode · Herrenschuhe · Anzüge
3. Stock: Kinder · Spielzeug · Schulbedarf
4. Stock: Haushalt · Elektro · Restaurant · Toiletten""")),
 [("Sie möchten für Ihren Mann einen Anzug kaufen.",["1. Stock","2. Stock","anderes Stockwerk"],1,"2.º piso."),
  ("Sie brauchen einen Bikini für den Urlaub.",["1. Stock","Erdgeschoss","anderes Stockwerk"],0,"Bademode, 1.er piso."),
  ("Sie suchen einen Wasserkocher.",["3. Stock","4. Stock","anderes Stockwerk"],1,"Elektro, 4.º."),
  ("Ihre Tochter braucht eine Schultasche.",["Erdgeschoss","2. Stock","anderes Stockwerk"],2,"Schulbedarf, 3.º."),
  ("Sie möchten ein Parfüm verschenken.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Parfümerie, planta baja.")]),
 (("Mehr Menschen fahren mit dem Zug in den Urlaub","""Immer mehr Deutsche fahren mit dem Zug in den Urlaub. Das zeigt eine neue Umfrage. Letztes Jahr ist jeder fünfte Urlauber mit der Bahn gereist, vor zehn Jahren war es nur jeder zehnte. Die meisten fahren aber immer noch mit dem Auto.

Die Gründe für den Zug sind verschieden: Viele finden das Reisen mit der Bahn entspannter, weil man unterwegs lesen oder schlafen kann. Andere möchten etwas für die Umwelt tun. Besonders beliebt sind Nachtzüge, zum Beispiel nach Wien, Rom oder Amsterdam. Man steigt am Abend ein und ist am Morgen am Ziel.

Aber es gibt auch Kritik: Viele Befragte finden die Tickets zu teuer, besonders für Familien. Außerdem kommen die Züge oft zu spät. Die Bahn verspricht, im nächsten Jahr mehr Nachtzüge einzusetzen und günstige Familientickets anzubieten."""),
 [("Heute fahren mehr Menschen mit dem Zug in den Urlaub als früher.",True,"Uno de cada cinco frente a uno de cada diez."),
  ("Die meisten Deutschen reisen mit dem Zug.",False,"La mayoría todavía en coche."),
  ("Im Zug kann man sich ausruhen.",True,"Leer o dormir."),
  ("Nachtzüge fahren nur innerhalb von Deutschland.",False,"A Viena, Roma, Ámsterdam."),
  ("Familien finden die Bahn günstig.",False,"Muchos la ven cara.")]),
 ("""a  Weinfest am Rhein: Fr–So, Musik und Essen, Eintritt frei.
b  Stadtführung „Geheimnisse der Altstadt“, jeden Abend 20 Uhr.
c  Fahrradtour für Familien, 15 km, So 10 Uhr, Treffpunkt Rathaus.
d  Konzert in der Kirche: Bach und Mozart, Sa 19 Uhr.
e  Kochabend: Spanische Tapas, Do 18.30 Uhr, Anmeldung nötig.
f  Kunstausstellung junger Maler, Galerie Raum, bis 30. Juni.
g  Lesung: Krimiautor Tom Bach, Mi 20 Uhr, Buchhandlung Kapitel.
h  Kino unter freiem Himmel: jeden Freitag im Juli und August.""",
 [("Sie möchten im Sommer draußen einen Film sehen.","h","Cine al aire libre."),
  ("Sie möchten mit Ihren Kindern Rad fahren.","c","Excursión familiar en bici."),
  ("Sie hören gern klassische Musik.","d","Bach y Mozart."),
  ("Sie möchten mehr über Ihre Stadt erfahren.","b","Visita guiada por el casco antiguo."),
  ("Sie möchten am Montagabend tanzen gehen.","x","Nada de baile el lunes. x.")])),

TA2(14,((("im Bürgerzentrum","""BÜRGERZENTRUM MITTE

Erdgeschoss: Information · Café · Saal (Vermietung für Feiern)
1. Stock: Beratungsstelle für Migranten · Rechtsberatung
2. Stock: Jugendtreff · Musikraum · Werkstatt
3. Stock: Volkshochschule (Sprachkurse, Computerkurse)""")),
 [("Sie möchten Ihren 40. Geburtstag mit vielen Gästen feiern.",["Erdgeschoss","2. Stock","anderes Stockwerk"],0,"Saal, planta baja."),
  ("Sie möchten einen Englischkurs besuchen.",["1. Stock","3. Stock","anderes Stockwerk"],1,"VHS, 3.º."),
  ("Ihr Sohn (15) möchte nach der Schule andere Jugendliche treffen.",["2. Stock","Erdgeschoss","anderes Stockwerk"],0,"Jugendtreff, 2.º."),
  ("Sie sind neu in Deutschland und brauchen Hilfe bei Formularen.",["1. Stock","3. Stock","anderes Stockwerk"],0,"Beratungsstelle für Migranten, 1.º."),
  ("Sie möchten einen Kaffee trinken.",["1. Stock","2. Stock","anderes Stockwerk"],2,"Café, planta baja.")]),
 (("Supermarkt ohne Kasse","""In Hamburg hat der erste Supermarkt ohne Kasse eröffnet. Die Kunden scannen ihre Waren mit dem Handy, packen sie direkt in die Tasche und bezahlen über eine App. Wenn sie den Laden verlassen, bekommen sie die Rechnung aufs Handy.

Der Supermarkt ist rund um die Uhr geöffnet, auch am Sonntag. Mitarbeiter sind nur tagsüber da, um die Regale aufzufüllen. In der Nacht kontrollieren Kameras den Laden. Wer kein Smartphone hat, kann eine Kundenkarte benutzen, die man vorher im Internet bestellt.

Viele junge Leute finden das praktisch. Ältere Kunden sind skeptisch. „Ich möchte mit einem Menschen sprechen und nicht mit einer App“, sagt Rentnerin Erna Schulz. Die Firma möchte in den nächsten zwei Jahren 50 weitere Läden dieser Art eröffnen, vor allem in Bahnhöfen."""),
 [("In diesem Supermarkt bezahlt man mit dem Handy.",True,"Con una app."),
  ("Der Supermarkt ist am Sonntag geschlossen.",False,"Abre 24 h, también domingos."),
  ("In der Nacht arbeiten keine Mitarbeiter im Laden.",True,"Solo de día; de noche, cámaras."),
  ("Ohne Smartphone kann man dort nicht einkaufen.",False,"Hay tarjeta de cliente."),
  ("Frau Schulz findet das System gut.",False,"Prefiere hablar con personas.")]),
 ("""a  Schlüsseldienst: Türöffnung in 30 Minuten, Tag und Nacht.
b  Sprachcafé: Deutsch sprechen mit Muttersprachlern, Di 18 Uhr.
c  Kinderbetreuung im Fitnessstudio, Mo–Fr 9–12 Uhr.
d  Flohmarkt für Bücher und Schallplatten, So 8–14 Uhr, Marktplatz.
e  Fahrschule: Intensivkurs in den Ferien, Führerschein in 3 Wochen.
f  Gruppe für Frauen: Radfahren lernen, Sa 10 Uhr.
g  Handwerker für kleine Reparaturen im Haushalt.
h  Hausaufgabenhilfe Englisch, Klasse 5–7.""",
 [("Sie sind Erwachsene und haben nie Fahrrad fahren gelernt.","f","Grupo de mujeres que aprenden bici."),
  ("Sie möchten Sport machen, haben aber ein kleines Kind.","c","Cuidado infantil en el gimnasio."),
  ("Sie haben Ihren Schlüssel verloren und stehen vor der Tür.","a","Cerrajero."),
  ("Sie möchten schnell den Führerschein machen.","e","Curso intensivo."),
  ("Sie suchen einen Mathe-Lehrer für Ihren Sohn.","x","La h es de inglés. x.")])),
]
TELC_A2_LESEN+=[
TA2(15,((("am Flughafen","""FLUGHAFEN · TERMINAL 1

Ebene 0: Ankunft · Gepäckausgabe · Autovermietung · Taxi
Ebene 1: Check-in · Gepäckaufgabe · Reisebüros · Apotheke
Ebene 2: Sicherheitskontrolle · Abflug · Duty-Free · Restaurants
Ebene 3: Besucherterrasse · Konferenzzentrum""")),
 [("Sie möchten am Flughafen ein Auto mieten.",["Ebene 0","Ebene 1","andere Ebene"],0,"Autovermietung, nivel 0."),
  ("Sie möchten Flugzeuge beim Starten beobachten.",["Ebene 2","Ebene 3","andere Ebene"],1,"Besucherterrasse, nivel 3."),
  ("Sie haben Ihren Koffer noch nicht aufgegeben.",["Ebene 1","Ebene 2","andere Ebene"],0,"Gepäckaufgabe, nivel 1."),
  ("Ihr Koffer ist nach der Landung nicht angekommen.",["Ebene 1","Ebene 3","andere Ebene"],2,"Gepäckausgabe, nivel 0."),
  ("Sie möchten vor dem Abflug noch etwas essen.",["Ebene 2","Ebene 0","andere Ebene"],0,"Restaurants, nivel 2.")]),
 (("Wenn der Strom aus dem Dorf kommt","""Das Dorf Feldheim in Brandenburg hat nur 130 Einwohner, ist aber in ganz Deutschland bekannt. Der Grund: Das Dorf produziert seinen eigenen Strom und seine eigene Wärme – mit Windrädern, Sonnenenergie und einer Biogasanlage. Die Einwohner bezahlen dafür deutlich weniger als andere Haushalte in Deutschland.

Angefangen hat alles vor über 20 Jahren mit ein paar Windrädern. Später haben die Bürger zusammen ein eigenes Stromnetz gebaut. Jeder Haushalt hat dafür 3000 Euro bezahlt. „Das war viel Geld, aber es hat sich gelohnt“, sagt Bürgermeister Michael Knape.

Heute kommen jedes Jahr tausende Besucher aus der ganzen Welt nach Feldheim, um sich das Projekt anzusehen. Für sie gibt es sogar ein kleines Informationszentrum. Die Führungen macht meistens eine Rentnerin aus dem Dorf, die selbst von Anfang an dabei war."""),
 [("Feldheim ist ein großes Dorf.",False,"130 habitantes."),
  ("Die Leute in Feldheim bezahlen weniger für Strom.",True,"Mucho menos."),
  ("Das Projekt hat mit Sonnenenergie begonnen.",False,"Con aerogeneradores."),
  ("Jeder Haushalt hat Geld für das Stromnetz bezahlt.",True,"3000 € cada uno."),
  ("Die Führungen macht der Bürgermeister.",False,"Una jubilada del pueblo.")]),
 ("""a  Russischkurs für Anfänger, VHS, Mo 19 Uhr.
b  Reiseführer gesucht für Busreisen nach Polen, Polnischkenntnisse nötig.
c  Biete Zimmer an Studentin, Mithilfe im Garten erwünscht.
d  Hochzeitsfotograf: Ihre schönsten Bilder, faire Preise.
e  Gesucht: Person zum Blumengießen während unseres Urlaubs.
f  Musiker für Feiern: Klavier und Gesang.
g  Brautkleider – neu und gebraucht, Termin nach Vereinbarung.
h  Auto zu verkaufen, 8 Jahre alt, TÜV neu.""",
 [("Sie heiraten bald und suchen jemanden, der Fotos macht.","d","Fotógrafo de bodas."),
  ("Sie sprechen Polnisch und reisen gern.","b","Guía de viajes a Polonia."),
  ("Sie möchten für Ihre Hochzeit Musik.","f","Música para fiestas."),
  ("Sie studieren und arbeiten gern draußen.","c","Habitación a cambio de ayudar en el jardín."),
  ("Sie suchen ein Motorrad.","x","Solo un coche. x.")])),

TA2(16,((("in der Volkshochschule","""VOLKSHOCHSCHULE · HAUS DER BILDUNG

Erdgeschoss: Anmeldung · Kasse · Infothek · Bistro
1. Stock: Deutsch als Fremdsprache · Integrationskurse · Prüfungen
2. Stock: Fremdsprachen (Englisch, Spanisch, Italienisch …)
3. Stock: Gesundheit (Yoga, Kochen) · Kunst (Malen, Fotografie)
4. Stock: Beruf und EDV (Computer, Buchhaltung)""")),
 [("Sie möchten Ihre B1-Prüfung anmelden.",["1. Stock","Erdgeschoss","anderes Stockwerk"],0,"Prüfungen, 1.er piso."),
  ("Sie möchten einen Fotokurs machen.",["2. Stock","3. Stock","anderes Stockwerk"],1,"Fotografie, 3.º."),
  ("Sie möchten den Kurs bar bezahlen.",["Erdgeschoss","4. Stock","anderes Stockwerk"],0,"Kasse, planta baja."),
  ("Sie möchten lernen, wie man Excel benutzt.",["2. Stock","3. Stock","anderes Stockwerk"],2,"EDV, 4.º."),
  ("Sie möchten Italienisch lernen.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Fremdsprachen, 2.º.")]),
 (("Junge Leute retten altes Kino","""Zwölf Jahre lang war das „Lichtspielhaus“ in Gotha geschlossen. Jetzt zeigt es wieder Filme – dank einer Gruppe junger Leute aus der Stadt. Die zehn Freunde, alle zwischen 20 und 30, haben das alte Kino gemietet und zwei Jahre lang renoviert. Die meiste Arbeit haben sie selbst gemacht, abends und am Wochenende.

Das Geld für neue Technik und Sitze haben sie über das Internet gesammelt: Über 600 Menschen haben gespendet, insgesamt 80 000 Euro. Wer mehr als 100 Euro gegeben hat, bekam einen Sitz mit seinem Namen.

Im Programm sind nicht nur neue Filme, sondern auch alte Klassiker. Einmal im Monat gibt es einen Abend für Senioren mit Kaffee und Kuchen. Die jungen Leute arbeiten ohne Bezahlung. „Wir wollen kein Geld verdienen, wir wollen, dass Gotha wieder ein Kino hat“, sagt Mitgründer Felix Rau."""),
 [("Das Kino war lange geschlossen.",True,"Doce años."),
  ("Eine Firma hat das Kino renoviert.",False,"Lo hicieron los propios jóvenes."),
  ("Viele Menschen haben Geld gegeben.",True,"Más de 600 personas."),
  ("Im Kino laufen nur neue Filme.",False,"También clásicos."),
  ("Die jungen Leute verdienen mit dem Kino gut.",False,"Trabajan sin cobrar.")]),
 ("""a  Reinigungskraft für Büro gesucht, Mo–Fr 18–20 Uhr.
b  Verkäuferin für Bäckerei, Wochenende.
c  Lagerhelfer, Vollzeit, Staplerschein erwünscht.
d  Fahrer für Pizza-Lieferservice, abends, Führerschein nötig.
e  Pflegehelfer für Altenheim, auch Quereinsteiger.
f  Bürokraft mit sehr guten Englischkenntnissen, Teilzeit.
g  Erzieherin für Kita, Vollzeit, Ausbildung nötig.
h  Gärtnerhelfer für Frühjahr und Sommer.""",
 [("Sie möchten nur am Samstag und Sonntag arbeiten.","b","Panadería el fin de semana."),
  ("Sie haben keine Ausbildung, möchten aber mit alten Menschen arbeiten.","e","También sin experiencia previa."),
  ("Sie suchen eine Arbeit nach Ihrem Job am Tag, nicht mit dem Auto.","a","Limpieza por la tarde."),
  ("Sie sprechen gut Englisch und möchten halbtags arbeiten.","f","Oficina a tiempo parcial."),
  ("Sie suchen eine Arbeit als Koch.","x","Ningún anuncio busca cocinero. x.")])),

TA2(17,((("im Zoo","""ZOO · ORIENTIERUNG

Eingang Nord: Kasse · Bollerwagen-Verleih · Zooshop
Bereich A: Affenhaus · Kinderzoo (Ziegen streicheln) · Spielplatz
Bereich B: Elefanten · Giraffen · Restaurant „Savanne“
Bereich C: Aquarium · Pinguine · Robbenvorführung (11 und 15 Uhr)
Bereich D: Tropenhaus (Schlangen, Vögel) · Erste Hilfe""")),
 [("Ihre Kinder möchten Tiere anfassen.",["Bereich A","Bereich B","anderer Bereich"],0,"Kinderzoo, A."),
  ("Sie möchten Fische sehen.",["Bereich B","Bereich C","anderer Bereich"],1,"Aquarium, C."),
  ("Ihr Kind hat sich am Knie verletzt.",["Bereich A","Bereich C","anderer Bereich"],2,"Erste Hilfe, D."),
  ("Sie brauchen einen Wagen für Ihre kleinen Kinder.",["Eingang Nord","Bereich A","anderer Bereich"],0,"Bollerwagen-Verleih en la entrada."),
  ("Sie möchten zu Mittag essen.",["Bereich B","Bereich D","anderer Bereich"],0,"Restaurant Savanne, B.")]),
 (("Schulstart eine Stunde später","""An einem Gymnasium in Bochum beginnt der Unterricht für die älteren Schüler seit einem Jahr erst um 9 Uhr statt um 8 Uhr. Die Schule möchte damit testen, ob die Jugendlichen besser lernen, wenn sie länger schlafen können.

Die ersten Ergebnisse sind positiv. Die Schüler sind im Unterricht weniger müde und kommen seltener zu spät. Auch die Noten sind ein bisschen besser geworden. „Jugendliche sind abends lange wach, das ist biologisch so“, erklärt Schulleiter Dr. Frank Lenz. „Es hat keinen Sinn, sie um 7 Uhr aus dem Bett zu holen.“

Es gibt aber auch Nachteile: Die Schüler haben jetzt eine Stunde später Schluss und weniger Zeit für Sport und Hobbys am Nachmittag. Für die jüngeren Schüler bleibt alles wie bisher, weil viele Eltern früh zur Arbeit müssen."""),
 [("Alle Schüler fangen jetzt später an.",False,"Solo los mayores."),
  ("Die Schüler sind im Unterricht wacher.",True,"Menos cansados."),
  ("Die Noten sind schlechter geworden.",False,"Algo mejores."),
  ("Die Schüler haben am Nachmittag weniger Freizeit.",True,"Salen una hora más tarde."),
  ("Für die jüngeren Schüler ändert sich nichts.",True,"«bleibt alles wie bisher».")]),
 ("""a  Fitnesskurs für Mütter mit Kinderwagen, im Park, Di 10 Uhr.
b  Laufschuhe – Beratung und Laufanalyse im Fachgeschäft.
c  Nordic Walking für Senioren, Do 9 Uhr.
d  Volleyball am Strand, Freizeitgruppe sucht Mitspieler, So 14 Uhr.
e  Selbstverteidigung für Frauen, Wochenendkurs.
f  Schachclub sucht neue Mitglieder, alle Altersgruppen.
g  Tischtennisplatte zu verschenken.
h  Tanzschule: Hip-Hop für Jugendliche 12–16.""",
 [("Ihre Tochter (14) tanzt gern zu moderner Musik.","h","Hip-hop para 12–16."),
  ("Sie haben ein Baby und möchten wieder Sport machen.","a","Fitness con carrito."),
  ("Sie möchten am Sonntag im Sand Ball spielen.","d","Vóley playa."),
  ("Sie möchten lernen, wie man sich schützt.","e","Defensa personal."),
  ("Sie suchen einen Tennispartner.","x","Nadie busca tenis. x.")])),
]
TELC_A2_LESEN+=[
TA2(18,((("im Baumarkt","""BAUMARKT HAMMER

Halle 1: Farben · Tapeten · Pinsel · Kasse
Halle 2: Werkzeug · Schrauben · Elektro (Lampen, Kabel)
Halle 3: Holz · Zuschnitt-Service · Türen und Fenster
Außenbereich: Garten · Pflanzen · Erde · Grills""")),
 [("Sie brauchen eine neue Glühbirne.",["Halle 1","Halle 2","anderer Bereich"],1,"Elektro, Halle 2."),
  ("Sie möchten ein Holzbrett in der richtigen Größe sägen lassen.",["Halle 2","Halle 3","anderer Bereich"],1,"Zuschnitt-Service, Halle 3."),
  ("Sie möchten Ihr Schlafzimmer blau streichen.",["Halle 1","Außenbereich","anderer Bereich"],0,"Farben, Halle 1."),
  ("Sie suchen Tomatenpflanzen für den Balkon.",["Halle 1","Halle 3","anderer Bereich"],2,"Pflanzen, en el exterior."),
  ("Sie brauchen einen Hammer.",["Halle 2","Außenbereich","anderer Bereich"],0,"Werkzeug, Halle 2.")]),
 (("Handy weg – und trotzdem glücklich","""Eine Woche ohne Handy: Das haben 25 Schülerinnen und Schüler einer Realschule in Kassel ausprobiert. Die Idee hatte ihre Lehrerin, Frau Albers. Am Montag haben alle ihr Smartphone in eine Kiste gelegt, am Freitag haben sie es zurückbekommen.

Die ersten zwei Tage waren schwer. „Ich wusste nicht, wann der Bus kommt, und konnte meinen Freunden nicht schreiben“, erzählt Leon (14). Einige Schüler haben sich deshalb wieder mit Papier und Stift verabredet. Nach ein paar Tagen fanden die meisten es aber gar nicht schlimm. Viele haben mehr gelesen, Sport gemacht oder mit ihrer Familie gespielt.

Am Ende haben alle einen kurzen Text über ihre Erfahrungen geschrieben. Fast alle sagen, dass sie ihr Handy jetzt weniger benutzen wollen. Nur zwei Schüler fanden die Woche „total langweilig“. Nächstes Jahr soll die ganze Schule mitmachen."""),
 [("Die Schüler hatten eine Woche lang kein Handy.",True,"De lunes a viernes."),
  ("Die Idee kam von den Schülern.",False,"De la profesora."),
  ("Am Anfang war es für die Schüler einfach.",False,"Los dos primeros días fueron duros."),
  ("Viele Schüler haben in der Woche andere Dinge gemacht.",True,"Leer, deporte, jugar en familia."),
  ("Alle Schüler fanden die Woche gut.",False,"Dos la encontraron aburrida.")]),
 ("""a  Elterntreff: Gespräche über Schule und Erziehung, 1. Mittwoch im Monat.
b  Mittagstisch für Senioren, Mo–Fr, 4,50 €.
c  Erste-Hilfe-Kurs am Kind, Sa 9–15 Uhr.
d  Kindergeburtstage im Kletterpark ab 8 Jahren.
e  Hilfe beim Ausfüllen von Formularen, kostenlos, Do 14–17 Uhr.
f  Gebrauchte Schulbücher kaufen und verkaufen, Ende August.
g  Familienberatung bei Problemen in der Familie.
h  Ausflug für Alleinerziehende mit Kindern, Sonntag.""",
 [("Sie möchten lernen, was Sie tun müssen, wenn Ihr Kind einen Unfall hat.","c","Primeros auxilios infantiles."),
  ("Sie verstehen einen Brief vom Amt nicht.","e","Ayuda con formularios."),
  ("Sie suchen günstig Bücher für die Schule.","f","Libros escolares usados."),
  ("Sie erziehen Ihr Kind allein und möchten am Wochenende etwas unternehmen.","h","Excursión para familias monoparentales."),
  ("Sie suchen einen Kindergartenplatz.","x","Ningún anuncio. x.")])),

TA2(19,((("in der Stadtverwaltung","""STADTHAUS · BÜROS

Erdgeschoss: Bürgerservice · Kasse · Fundbüro
1. Stock: Jugendamt · Elterngeld · Kita-Plätze
2. Stock: Kfz-Zulassung · Führerscheinstelle
3. Stock: Umweltamt · Abfallberatung · Grünflächen""")),
 [("Sie haben im Bus Ihren Schirm verloren.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Fundbüro, planta baja."),
  ("Sie haben ein Auto gekauft und brauchen ein Kennzeichen.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Kfz-Zulassung, 2.º."),
  ("Sie suchen einen Kita-Platz für Ihren Sohn.",["Erdgeschoss","3. Stock","anderes Stockwerk"],2,"Kita-Plätze, 1.er piso."),
  ("Sie haben eine Frage zu Ihrer Mülltonne.",["2. Stock","3. Stock","anderes Stockwerk"],1,"Abfallberatung, 3.º."),
  ("Sie möchten Elterngeld beantragen.",["1. Stock","Erdgeschoss","anderes Stockwerk"],0,"1.er piso.")]),
 (("Bus fährt auf Bestellung","""Auf dem Land fahren Busse oft nur selten – und dann meistens fast leer. Der Landkreis Ostholstein probiert deshalb etwas Neues: einen Bus, den man per App oder Telefon bestellen kann. Er hat keinen festen Fahrplan, sondern holt die Fahrgäste an einer Haltestelle in der Nähe ihrer Wohnung ab.

Der Rufbus fährt täglich von 6 bis 23 Uhr. Eine Fahrt kostet so viel wie ein normales Busticket. Man muss ihn mindestens 30 Minuten vorher bestellen. Besonders ältere Menschen und Jugendliche nutzen das Angebot, sagt Projektleiterin Anja Möller. „Früher mussten Eltern ihre Kinder überall mit dem Auto hinfahren. Jetzt können die Jugendlichen allein zum Sport oder ins Kino.“

Das Projekt läuft noch bis Ende nächsten Jahres. Danach entscheidet der Landkreis, ob es weitergeht."""),
 [("Der Rufbus hat einen festen Fahrplan.",False,"Sin horario fijo."),
  ("Mit dem Rufbus zu fahren, ist teurer als mit dem normalen Bus.",False,"Cuesta lo mismo."),
  ("Man muss den Bus vorher bestellen.",True,"30 minutos antes como mínimo."),
  ("Jugendliche benutzen den Rufbus oft.",True,"Para ir al deporte o al cine."),
  ("Der Rufbus fährt sicher für immer.",False,"Se decidirá tras el proyecto.")]),
 ("""a  Hörgeräte-Akustik: kostenloser Hörtest.
b  Zahnarzt: Termine auch am Samstag.
c  Brillen-Outlet: zweite Brille gratis.
d  Fußpflege – auch mit Hausbesuch.
e  Apotheke: Lieferung nach Hause am selben Tag.
f  Massagepraxis: Gutscheine zum Verschenken.
g  Pflegedienst: Hilfe beim Waschen und Anziehen.
h  Diätberatung: gesund abnehmen in der Gruppe.""",
 [("Sie haben Zahnschmerzen, können aber nur am Wochenende zum Arzt.","b","Dentista también sábados."),
  ("Ihre Großmutter kann nicht mehr gut hören.","a","Prueba auditiva gratis."),
  ("Sie möchten ein paar Kilo verlieren.","h","Asesoramiento dietético."),
  ("Sie sind krank und können Ihre Medikamente nicht selbst abholen.","e","Reparto a domicilio."),
  ("Sie suchen einen Augenarzt.","x","Solo hay una óptica, no un oftalmólogo. x.")])),

TA2(20,((("im Kulturzentrum","""KULTURZENTRUM ALTE FABRIK

Erdgeschoss: Kasse · Bar · Konzertsaal
1. Stock: Kino · Ausstellungsraum
2. Stock: Tanzstudio · Theaterwerkstatt
3. Stock: Ateliers (Malen, Töpfern) · Büro der Leitung""")),
 [("Sie möchten Karten für ein Konzert kaufen.",["Erdgeschoss","1. Stock","anderes Stockwerk"],0,"Kasse, planta baja."),
  ("Sie möchten Töpfern lernen.",["2. Stock","3. Stock","anderes Stockwerk"],1,"Ateliers, 3.º."),
  ("Sie möchten Bilder in einer Ausstellung sehen.",["1. Stock","2. Stock","anderes Stockwerk"],0,"Ausstellungsraum, 1.º."),
  ("Sie möchten Ballett tanzen.",["1. Stock","3. Stock","anderes Stockwerk"],2,"Tanzstudio, 2.º."),
  ("Sie möchten mit der Leiterin des Zentrums sprechen.",["Erdgeschoss","3. Stock","anderes Stockwerk"],1,"Büro der Leitung, 3.º.")]),
 (("Ein Café, in dem man nichts bezahlen muss","""In der Innenstadt von Dortmund gibt es ein besonderes Café: Im „Café Herzlich“ steht auf der Karte kein Preis. Jeder Gast bezahlt, so viel er möchte – oder so viel er kann. Wer kein Geld hat, kann auch eine Stunde helfen, zum Beispiel beim Abwaschen.

Gegründet hat das Café ein Verein, der sich gegen Einsamkeit engagiert. „Viele Menschen trauen sich nicht in ein normales Café, weil sie Angst haben, dass es zu teuer ist“, sagt Vereinsvorsitzende Ingrid Becker. Hier sitzen Studierende neben Rentnern und Obdachlose neben Geschäftsleuten.

Funktioniert das? Erstaunlich gut, sagt Becker. Die meisten Gäste bezahlen mehr, als ein Kaffee normalerweise kostet. Das Café bekommt außerdem Kuchen von einer Bäckerei, die nicht alles verkauft hat. Die Bedienung machen Freiwillige, nur die Köchin bekommt ein Gehalt."""),
 [("Im „Café Herzlich“ gibt es feste Preise.",False,"No hay precios."),
  ("Man kann auch mit Arbeit bezahlen.",True,"Ayudando una hora."),
  ("Das Café ist nur für arme Menschen.",False,"Hay gente de todo tipo."),
  ("Viele Gäste zahlen mehr als in einem normalen Café.",True,"La mayoría paga más."),
  ("Alle Mitarbeiter arbeiten ohne Bezahlung.",False,"La cocinera cobra.")]),
 ("""a  Junge Familie sucht Haus zum Kaufen, mit Garten.
b  Biete Garage zur Miete, 60 € im Monat.
c  Ferienhaus in Dänemark, direkt am Meer, für 6 Personen.
d  Wohnungstausch: biete 3 Zimmer in Köln, suche 2 Zimmer in Bonn.
e  Senioren-WG hat ein Zimmer frei.
f  Gartengrundstück zu verpachten, mit kleiner Hütte.
g  Möbliertes Zimmer für Monteure, wochenweise.
h  Umzugskartons zu verschenken.""",
 [("Sie ziehen bald um und brauchen Kisten.","h","Cajas gratis."),
  ("Sie arbeiten drei Wochen auf einer Baustelle in der Stadt.","g","Habitación por semanas para operarios."),
  ("Sie möchten Ihr Auto nicht mehr auf der Straße parken.","b","Garaje en alquiler."),
  ("Sie möchten im Sommer mit Freunden ans Meer.","c","Casa de vacaciones junto al mar."),
  ("Sie suchen eine Wohnung in Hamburg.","x","Ninguno en Hamburgo. x.")])),
]
