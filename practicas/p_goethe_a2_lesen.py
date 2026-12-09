# Goethe A2 · Lesen · prácticas por Teil (20 por Teil), contenido propio distinto de los Modellsätze.
# Las explicaciones nombran las opciones por su contenido porque el orden se baraja (Teil 1 y 3).
from pbase import *
K1="Sie lesen in einer Zeitung diesen Text. Wählen Sie für die Aufgaben 1 bis 5 die richtige Lösung a, b oder c."
K2="Sie sind %s. Lesen Sie die Aufgaben 6 bis 10 und den Wegweiser. In welches Stockwerk gehen Sie? Wählen Sie die richtige Lösung a, b oder c."
K3="Sie lesen eine E-Mail. Wählen Sie für die Aufgaben 11 bis 15 die richtige Lösung a, b oder c."
K4="Sechs Personen suchen im Internet %s. Lesen Sie die Aufgaben 16 bis 20 und die Anzeigen a bis f. Welche Anzeige passt zu welcher Person? Für eine Aufgabe gibt es keine Lösung. Markieren Sie dann ein X."
def T1(k,tit,txt,items): return P("goethe","A2","lesen",1,k,10,L.teil("Teil 1",K1,[L.baraja(p,o,c,e,k*100+i) for i,(p,o,c,e) in enumerate(items)],texto=tit+"\n\n"+txt.strip()))
def T2(k,lugar,txt,items): return P("goethe","A2","lesen",2,k,7,L.teil("Teil 2",K2%lugar,[L.it(p,o,c,e) for p,o,c,e in items],texto=txt.strip()))
def T3(k,txt,items): return P("goethe","A2","lesen",3,k,8,L.teil("Teil 3",K3,[L.baraja(p,o,c,e,k*100+50+i) for i,(p,o,c,e) in enumerate(items)],texto=txt.strip()))
def T4(k,quien,txt,items):
    letras=list("abcdef")+["X"]
    assert len(items)==5 and sum(1 for _,c,_ in items if c=="X")==1
    return P("goethe","A2","lesen",4,k,8,L.teil("Teil 4",K4%quien,[L.it(p,letras,letras.index(c),e) for p,c,e in items],texto=txt.strip()))

PRACTICAS=[
T1(1,"Ein Bus voller Bücher","""Seit drei Monaten hält jeden Dienstag ein bunter Bus auf dem Marktplatz von Hohenfeld. Es ist kein normaler Bus: Drinnen stehen über 3000 Bücher, Spiele und Filme. Die Stadtbibliothek hat ihn gekauft, weil viele Dörfer in der Region keine eigene Bibliothek haben.

„Früher mussten die Leute 25 Kilometer in die Stadt fahren, um sich ein Buch zu leihen“, erzählt die Fahrerin und Bibliothekarin Sandra Lenz. „Für ältere Menschen ohne Auto war das fast unmöglich.“ Jetzt kommen jeden Dienstag zwischen 40 und 60 Besucher. Am beliebtesten sind Kinderbücher und Krimis.

Der Ausweis ist für Kinder kostenlos, Erwachsene bezahlen zwölf Euro im Jahr. Wer ein bestimmtes Buch möchte, kann es im Internet oder am Telefon bestellen. Frau Lenz bringt es dann in der nächsten Woche mit.

Nicht alle sind zufrieden: Die Händler auf dem Wochenmarkt finden, dass der Bus zu viel Platz braucht. Die Stadt sucht deshalb jetzt einen neuen Parkplatz in der Nähe der Kirche.""",
 [("Die Stadtbibliothek hat den Bus gekauft, weil …",["es in vielen Dörfern keine Bibliothek gibt.","die Bibliothek in der Stadt zu klein ist.","die Bücher zu teuer waren."],0,"Muchos pueblos no tienen biblioteca propia."),
  ("Früher …",["war der Weg zur Bibliothek für viele zu weit.","kam schon einmal pro Monat ein Bus.","gab es auf dem Marktplatz eine Bibliothek."],0,"Tenían que ir 25 km a la ciudad."),
  ("Am liebsten leihen die Leute …",["Bücher für Kinder und Krimis.","Filme und Spiele.","Kochbücher."],0,"«Am beliebtesten sind Kinderbücher und Krimis»."),
  ("Ein bestimmtes Buch …",["kann man bestellen und bekommt es eine Woche später.","muss man selbst in der Stadt abholen.","kostet zwölf Euro."],0,"Se pide por internet o teléfono y lo trae la semana siguiente. Los 12 euros son el carné anual."),
  ("Die Händler auf dem Markt …",["möchten, dass der Bus woanders parkt.","verkaufen jetzt auch Bücher.","freuen sich über mehr Kunden."],0,"Dicen que ocupa demasiado sitio; la ciudad busca otro aparcamiento.")]),
T1(2,"Opa lernt Smartphone","""Wie schreibe ich eine Nachricht? Wie mache ich ein Foto und schicke es meinen Enkeln? Solche Fragen hören die Schülerinnen und Schüler der Realschule Am Bach jeden Mittwochnachmittag. Dann kommen Senioren aus dem Stadtteil in die Schule und lernen von den Jugendlichen, wie ihr Handy funktioniert.

Die Idee hatte die Lehrerin Petra Haas. „Meine Mutter hat mich jeden Abend angerufen, weil sie mit ihrem neuen Telefon nicht zurechtkam“, erzählt sie lachend. „Da habe ich gedacht: Meine Schüler können das viel besser erklären als ich.“

Der Kurs kostet nichts. Die Schüler bekommen dafür kein Geld, aber eine Bescheinigung für ihre Bewerbungen. Für den 15-jährigen Malik ist das nicht das Wichtigste. „Herr Kowalski hat mir gestern erzählt, wie er als Kind ohne Strom gelebt hat. Das war spannender als jede Geschichtsstunde.“

Im Moment gibt es zwölf Plätze. Weil so viele Senioren kommen möchten, plant die Schule einen zweiten Kurs am Freitag.""",
 [("Im Kurs lernen ältere Menschen, …",["wie sie ihr Handy benutzen.","wie man einen Computer repariert.","wie man Fotos druckt."],0,"Aprenden a usar el móvil."),
  ("Frau Haas hatte die Idee, weil …",["ihre Mutter oft Hilfe mit dem Telefon brauchte.","ihre Schüler zu viel mit dem Handy spielten.","sie selbst ein neues Telefon hatte."],0,"Su madre la llamaba cada noche."),
  ("Die Schüler …",["bekommen ein Papier für ihre Bewerbungen.","bekommen zehn Euro pro Stunde.","müssen den Kurs machen."],0,"Una Bescheinigung (certificado)."),
  ("Malik findet am Kurs besonders interessant, …",["was die Senioren von früher erzählen.","dass er Geld verdient.","dass er keine Hausaufgaben hat."],0,"Las historias de cuando el señor era niño."),
  ("Die Schule möchte …",["noch einen Kurs anbieten.","den Kurs teurer machen.","nur noch Jugendliche einladen."],0,"Un segundo curso el viernes.")]),
T1(3,"Tauschen statt kaufen","""Ein Werkzeug, das man nur zweimal im Jahr braucht, muss man nicht kaufen – das findet Jonas Weber. Der 31-jährige Ingenieur hat im Keller seines Wohnhauses in Leipzig einen kleinen Raum eingerichtet: Hier stehen Bohrmaschinen, Leitern, ein Zelt, eine Nähmaschine und sogar ein Rasenmäher. Alle Nachbarn können die Dinge kostenlos ausleihen.

„Am Anfang habe ich nur meine eigenen Sachen hingestellt“, sagt Weber. „Dann haben andere Nachbarn auch etwas gebracht.“ Heute gibt es über 80 Dinge. Was man ausleihen will, schreibt man in eine Liste an der Tür. Nach spätestens einer Woche muss man es zurückbringen.

Probleme gab es bisher kaum. Nur einmal war eine Bohrmaschine kaputt. Der Nachbar hat sie aber selbst reparieren lassen.

Jetzt möchten auch Bewohner aus anderen Häusern in der Straße mitmachen. Dafür ist der Keller aber zu klein. Weber hat deshalb bei der Stadt gefragt, ob er einen leeren Laden an der Ecke nutzen darf. Eine Antwort hat er noch nicht.""",
 [("Jonas Weber meint, man soll …",["selten benutzte Dinge nicht kaufen.","alle Werkzeuge selbst haben.","alte Sachen wegwerfen."],0,"Lo que se usa dos veces al año no hace falta comprarlo."),
  ("Die ersten Sachen im Raum …",["gehörten Jonas Weber.","hat die Stadt bezahlt.","kamen aus einem Laden."],0,"Al principio solo puso sus cosas."),
  ("Wer etwas ausleihen möchte, …",["schreibt es auf eine Liste.","muss etwas bezahlen.","ruft Herrn Weber an."],0,"Se apunta en una lista en la puerta."),
  ("Die kaputte Bohrmaschine …",["hat der Nachbar reparieren lassen.","hat Herr Weber weggeworfen.","war schon vorher kaputt."],0,"El vecino la mandó arreglar."),
  ("Herr Weber sucht …",["einen größeren Raum.","neue Werkzeuge.","Hilfe im Keller."],0,"Pregunta por un local vacío porque el sótano es pequeño.")]),
T1(4,"Im Winter schwimmen? Ja, bitte!","""Draußen sind es zwei Grad, das Wasser im See hat vier Grad. Trotzdem stehen jeden Sonntagmorgen um neun Uhr etwa zwanzig Menschen in Badekleidung am Ufer des Ammersees. Sie gehören zum Verein „Eisbären“, der seit fünf Jahren im Winter schwimmen geht.

„Natürlich ist es am Anfang furchtbar kalt“, lacht Vereinschefin Monika Graf, 58. „Aber danach fühlt man sich fantastisch. Ich war seit Jahren nicht mehr erkältet.“ Länger als zwei oder drei Minuten bleibt aber niemand im Wasser. Danach gibt es heißen Tee und Kuchen im Vereinshaus.

Ärzte warnen: Nicht jeder sollte im Winter schwimmen. Wer Probleme mit dem Herzen hat, muss vorher zum Arzt gehen. Neue Mitglieder dürfen außerdem nie allein ins Wasser, sondern immer nur mit einer erfahrenen Person.

Wer es ausprobieren möchte, kann an einem Sonntag einfach vorbeikommen. Wichtig sind eine Mütze und warme Schuhe für danach.""",
 [("Die „Eisbären“ schwimmen im Winter …",["jeden Sonntag.","jeden Tag.","nur bei Sonne."],0,"Cada domingo a las nueve."),
  ("Frau Graf sagt, …",["dass sie kaum noch krank ist.","dass sie das Wasser nicht mag.","dass sie lange im Wasser bleibt."],0,"No se resfría desde hace años."),
  ("Nach dem Schwimmen …",["trinken die Mitglieder Tee.","schwimmen sie noch einmal.","gehen sie sofort nach Hause."],0,"Té y pastel en la casa del club."),
  ("Menschen mit Herzproblemen …",["sollen zuerst mit einem Arzt sprechen.","dürfen nicht in den Verein.","schwimmen nur im Sommer."],0,"Deben ir antes al médico."),
  ("Neue Mitglieder …",["gehen mit erfahrenen Schwimmern ins Wasser.","müssen eine Prüfung machen.","dürfen nur zuschauen."],0,"Nunca solos.")]),
T1(5,"Frühstück für Schulkinder","""Jeden Morgen um sieben Uhr schließt Renate Böhm die Tür der Grundschule in Neustadt auf. Die 67-Jährige ist nicht Lehrerin, sondern ehrenamtliche Helferin. Zusammen mit fünf anderen Rentnerinnen macht sie Frühstück für Kinder, die zu Hause nichts essen.

„Viele Eltern arbeiten früh und haben keine Zeit“, erklärt Frau Böhm. „Und manche Kinder haben morgens einfach keinen Hunger, aber in der Pause dann schon.“ Es gibt Brot, Käse, Obst und Müsli. Süßigkeiten gibt es nicht.

Das Essen bezahlt ein Supermarkt aus dem Ort, der es auch jeden Montag bringt. Die Kinder müssen nichts bezahlen. Etwa 35 Kinder kommen jeden Tag.

Die Lehrer sind sehr froh über das Projekt. „Die Kinder sind im Unterricht viel ruhiger und können sich besser konzentrieren“, sagt die Schulleiterin. Ein Problem gibt es aber: In den Ferien gibt es kein Frühstück. Frau Böhm sucht deshalb einen anderen Ort, zum Beispiel das Jugendzentrum.""",
 [("Frau Böhm …",["arbeitet ohne Geld an der Schule.","ist Lehrerin an der Schule.","kocht für ihre Enkel."],0,"Es voluntaria (ehrenamtlich)."),
  ("Manche Kinder frühstücken nicht zu Hause, weil …",["ihre Eltern früh zur Arbeit gehen.","das Essen zu teuer ist.","sie zu spät aufstehen."],0,"Los padres trabajan temprano."),
  ("Zum Frühstück gibt es …",["keine Süßigkeiten.","nur Müsli.","warmes Essen."],0,"«Süßigkeiten gibt es nicht»."),
  ("Das Essen …",["bezahlt ein Geschäft aus dem Ort.","bezahlen die Eltern.","kaufen die Lehrer."],0,"Lo paga un supermercado."),
  ("In den Ferien …",["gibt es noch kein Frühstück.","kommen mehr Kinder.","ist das Frühstück im Jugendzentrum."],0,"No hay desayuno; buscan sitio. El centro juvenil es solo una idea.")]),
T1(6,"Hilfe beim Umzug von Tieren","""Wenn eine neue Straße gebaut wird, haben nicht nur Menschen Probleme. Auch Frösche und Kröten müssen über die Straße, wenn sie im Frühling zu ihren Seen wandern. Viele werden dabei von Autos überfahren.

In Bergheim helfen deshalb jedes Jahr im März Freiwillige. Sie bauen kleine Zäune neben der Straße. Die Tiere können nicht darüber springen und fallen in Eimer. Morgens und abends tragen die Helfer die Eimer über die Straße und lassen die Tiere frei.

„Im letzten Jahr haben wir über 4000 Tiere gerettet“, sagt Organisator Felix Brand. Mitmachen kann jeder ab zehn Jahren. Kinder müssen aber mit einem Erwachsenen kommen. Man braucht eine Taschenlampe und gelbe Kleidung, damit die Autofahrer einen sehen.

Die Gemeinde plant jetzt einen Tunnel unter der Straße. Dann brauchen die Tiere keine Hilfe mehr. Bis dahin dauert es aber noch mindestens zwei Jahre.""",
 [("Viele Frösche sterben, weil …",["sie über die Straße müssen.","die Seen zu kalt sind.","es keine Zäune gibt."],0,"Los atropellan al cruzar."),
  ("Die Helfer …",["tragen die Tiere über die Straße.","fangen die Tiere mit Netzen.","bauen einen Tunnel."],0,"Llevan los cubos al otro lado."),
  ("Kinder können helfen, …",["wenn ein Erwachsener mitkommt.","wenn sie älter als 14 sind.","nur am Wochenende."],0,"Desde los diez años con un adulto."),
  ("Die Helfer brauchen …",["Kleidung, die man gut sieht.","einen Eimer von zu Hause.","ein Auto."],0,"Ropa amarilla y linterna."),
  ("Der Tunnel …",["ist noch nicht fertig.","ist schon da.","ist zu teuer."],0,"Faltan al menos dos años.")]),
T1(7,"Ein Café, in dem man reparieren kann","""Einmal im Monat wird das Gemeindehaus in Kirchdorf zur Werkstatt. Beim „Reparatur-Café“ bringen Leute kaputte Toaster, Lampen, Fahrräder oder Kleidung mit. Ehrenamtliche Helfer – Elektriker, Schneiderinnen, Fahrradmechaniker – reparieren sie zusammen mit den Besitzern.

„Wir wollen nicht nur reparieren, sondern zeigen, wie es geht“, sagt Organisatorin Lisa Huber. „Viele Leute denken, sie können das nicht. Aber oft ist es ganz einfach.“ Die Reparatur ist kostenlos. Wer möchte, kann etwas Geld in eine Kasse legen. Davon kauft der Verein Werkzeug.

Nicht alles kann man retten. „Bei manchen modernen Geräten bekommt man keine Ersatzteile“, ärgert sich Frau Huber. Trotzdem gehen etwa zwei Drittel der Sachen repariert nach Hause.

Und natürlich gibt es auch Kaffee und Kuchen. Den Kuchen backen die Besucher selbst. Das nächste Reparatur-Café ist am Samstag, dem 8. April, von 14 bis 17 Uhr.""",
 [("Im Reparatur-Café …",["reparieren Besucher ihre Sachen mit Hilfe.","kann man neue Geräte kaufen.","arbeiten nur Elektriker."],0,"Arreglan junto con los dueños."),
  ("Frau Huber möchte, dass die Leute …",["lernen, selbst zu reparieren.","mehr Geld spenden.","neue Sachen kaufen."],0,"Quieren enseñar cómo se hace."),
  ("Das Geld in der Kasse …",["ist für neues Werkzeug.","bekommen die Helfer.","ist für den Kuchen."],0,"Con él compran herramientas."),
  ("Manche Geräte kann man nicht reparieren, weil …",["es keine Teile dafür gibt.","sie zu alt sind.","die Helfer keine Zeit haben."],0,"No hay piezas de recambio."),
  ("Den Kuchen …",["bringen die Gäste mit.","kauft der Verein.","backt Frau Huber."],0,"Lo hacen los visitantes.")]),
T1(8,"Wohnen mit Studenten","""Gertrud Mayer ist 79 Jahre alt und wohnt allein in einem großen Haus in Freiburg. Seit einem Jahr ist sie nicht mehr allein: Der Student Tomás aus Chile wohnt bei ihr. Er bezahlt keine Miete. Dafür hilft er im Haushalt: Er kauft ein, mäht den Rasen und bringt den Müll raus.

Das Projekt heißt „Wohnen für Hilfe“. Die Regel ist einfach: Pro Quadratmeter Zimmer hilft der Student eine Stunde im Monat. Tomás hat ein Zimmer mit 20 Quadratmetern, also hilft er 20 Stunden im Monat. Pflege, zum Beispiel beim Waschen, gehört aber nicht dazu.

„Am Anfang war ich unsicher“, sagt Frau Mayer. „Ein fremder Mann in meinem Haus! Aber Tomás ist sehr höflich und ruhig.“ Am liebsten kochen die beiden am Sonntag zusammen. Dann lernt Frau Mayer chilenische Gerichte und Tomás lernt deutsche.

Im Sommer ist Tomás mit dem Studium fertig. Frau Mayer möchte dann wieder einen Studenten aufnehmen.""",
 [("Tomás …",["bezahlt für sein Zimmer kein Geld.","bezahlt eine kleine Miete.","wohnt in einem Studentenwohnheim."],0,"No paga alquiler."),
  ("Wie lange hilft Tomás im Monat?",["20 Stunden","eine Stunde","jeden Tag"],0,"Una hora por metro cuadrado: 20 m²."),
  ("Zu Tomás' Aufgaben gehört nicht …",["Frau Mayer beim Waschen zu helfen.","der Einkauf.","die Gartenarbeit."],0,"El cuidado personal no entra."),
  ("Am Sonntag …",["kochen die beiden zusammen.","besucht Tomás seine Familie.","geht Frau Mayer in die Kirche."],0,"Cocinan juntos."),
  ("Nach dem Sommer …",["möchte Frau Mayer wieder mit einem Studenten wohnen.","zieht Frau Mayer in ein Altenheim.","bleibt Tomás bei Frau Mayer."],0,"Quiere acoger a otro estudiante.")]),
T1(9,"Ein Garten auf dem Dach","""Auf dem Dach des Kaufhauses Lindner mitten in der Stadt wachsen seit diesem Frühling Tomaten, Salat und Kräuter. Den Garten haben Mitarbeiter des Kaufhauses zusammen mit Schülern einer nahen Schule angelegt.

„Viele Kinder in der Stadt wissen nicht, wie Gemüse wächst“, sagt die Biologielehrerin Anja Roth. Zweimal pro Woche kommen ihre Schüler auf das Dach, gießen die Pflanzen und lernen dabei viel über die Natur. Was sie ernten, verkauft das Kaufhaus im Restaurant im fünften Stock. Das Geld bekommt die Schule für Ausflüge.

Ganz einfach war es nicht: Zuerst musste ein Fachmann prüfen, ob das Dach die schwere Erde tragen kann. Außerdem ist es oben sehr windig. Deshalb gibt es jetzt eine Wand aus Glas.

Am Samstag dürfen auch Kunden den Garten besuchen. Der Eintritt ist frei, man muss sich aber vorher an der Information im Erdgeschoss anmelden.""",
 [("Den Garten haben … gemacht.",["Mitarbeiter und Schüler","nur Schüler","Kunden des Kaufhauses"],0,"Empleados junto con alumnos."),
  ("Die Schüler kommen …",["zweimal in der Woche.","jeden Tag.","nur am Samstag."],0,"Dos veces por semana."),
  ("Mit dem Geld aus dem Restaurant …",["macht die Schule Ausflüge.","kauft das Kaufhaus Pflanzen.","bezahlt man die Lehrerin."],0,"Para excursiones."),
  ("Die Glaswand gibt es, weil …",["es auf dem Dach viel Wind gibt.","das Dach schwer ist.","Kunden nicht hineingehen sollen."],0,"Hace mucho viento."),
  ("Kunden, die den Garten sehen möchten, …",["müssen sich anmelden.","müssen Eintritt bezahlen.","können jeden Tag kommen."],0,"Inscribirse en información; solo el sábado."),]),
T1(10,"Der Bürgermeister fährt Rad","""Seit einem Jahr hat der Bürgermeister von Lindau kein Dienstauto mehr. Thomas Krüger fährt mit dem Fahrrad zu seinen Terminen – auch im Winter und bei Regen. „Wenn ich von den Bürgern verlange, dass sie das Auto stehen lassen, muss ich selbst ein Vorbild sein“, sagt er.

Ganz ohne Probleme ist das nicht. Für weite Fahrten, zum Beispiel in die Landeshauptstadt, nimmt Krüger den Zug. Und einmal kam er zu einer wichtigen Sitzung zu spät, weil er einen Platten hatte. „Seitdem habe ich immer Werkzeug dabei“, lacht er.

Das gesparte Geld – etwa 30.000 Euro im Jahr – nutzt die Stadt für neue Radwege. Zwei Kilometer sind schon fertig, weitere sollen nächstes Jahr kommen.

Nicht alle finden die Idee gut. Einige Ladenbesitzer in der Innenstadt haben Angst, dass weniger Kunden kommen, wenn es weniger Parkplätze gibt. Die Stadt will deshalb im Herbst mit ihnen sprechen.""",
 [("Herr Krüger fährt Fahrrad, weil …",["er ein gutes Beispiel geben will.","er kein Auto hat.","er Sport machen muss."],0,"Quiere ser un ejemplo (Vorbild)."),
  ("Für weite Reisen …",["fährt er mit dem Zug.","nimmt er ein Taxi.","leiht er ein Auto."],0,"Toma el tren."),
  ("Einmal kam Herr Krüger zu spät, weil …",["sein Fahrrad kaputt war.","es stark geregnet hat.","der Zug Verspätung hatte."],0,"Pinchó una rueda."),
  ("Das gesparte Geld …",["bezahlt neue Radwege.","bekommen die Geschäfte.","ist für neue Parkplätze."],0,"Para carriles bici."),
  ("Manche Geschäftsleute …",["sind gegen weniger Parkplätze.","fahren jetzt auch Rad.","haben neue Kunden."],0,"Temen perder clientes.")]),
]
PRACTICAS+=[
T1(11,"Musik im Treppenhaus","""Jeden ersten Freitag im Monat wird das Treppenhaus der Gartenstraße 12 in Kassel zum Konzertsaal. Die Idee hatte Ole Brandt, ein junger Cellist, der im dritten Stock wohnt. „Im Treppenhaus ist der Klang wunderbar“, erzählt er. „Und viele Nachbarn kannten sich vorher gar nicht.“

Zuerst spielte Ole allein. Inzwischen machen auch andere Hausbewohner mit: Eine Rentnerin singt, zwei Kinder spielen Flöte. Die Zuschauer sitzen auf den Treppen, und jeder bringt etwas zu trinken mit.

Am Anfang gab es auch Kritik. Ein älterer Herr aus dem Erdgeschoss fand die Musik zu laut. Ole hat mit ihm gesprochen. Jetzt endet das Konzert immer um 21 Uhr – und der Nachbar kommt selbst jedes Mal.

Weil inzwischen auch Leute aus anderen Häusern kommen, ist es oft zu voll. Ole möchte deshalb im Sommer ein Konzert im Hof machen. Dafür braucht er aber noch die Erlaubnis vom Vermieter.""",
 [("Ole Brandt spielt im Treppenhaus, weil …",["die Musik dort gut klingt.","er keine Wohnung hat.","der Vermieter es möchte."],0,"El sonido es maravilloso."),
  ("Heute spielen …",["auch andere Bewohner mit.","nur Profis.","nur Ole."],0,"Una jubilada canta, dos niños tocan la flauta."),
  ("Der Nachbar aus dem Erdgeschoss …",["kommt jetzt selbst zu den Konzerten.","ist ausgezogen.","hat die Polizei gerufen."],0,"Ahora acaba a las 21 h y él va."),
  ("Die Zuschauer …",["bringen Getränke mit.","bezahlen Eintritt.","sitzen auf Stühlen."],0,"Cada uno trae algo de beber."),
  ("Für das Konzert im Hof …",["muss der Vermieter ja sagen.","braucht Ole mehr Musiker.","sucht Ole Stühle."],0,"Necesita el permiso del casero.")]),
T1(12,"Kinder kochen für Kinder","""In der Kita „Sonnenschein“ in Rostock gibt es seit einem halben Jahr etwas Besonderes: Einmal pro Woche kochen die Kinder das Mittagessen selbst. Natürlich nicht allein – die Köchin Martina Lehmann hilft ihnen.

„Die Kinder schneiden Gemüse, waschen Salat und rühren die Suppe“, erzählt sie. „Messer sind kein Problem, wenn man ihnen zeigt, wie man sie benutzt.“ Die Kinder sind zwischen vier und sechs Jahre alt.

Die Eltern waren zuerst skeptisch. Inzwischen sind viele begeistert: „Mein Sohn hat früher nie Gemüse gegessen“, erzählt eine Mutter. „Jetzt isst er alles, was er selbst gekocht hat.“

Das Gemüse kommt von einem Bauernhof in der Nähe. Im Herbst fahren die Kinder dorthin und helfen bei der Ernte. Nächstes Jahr möchte die Kita einen eigenen kleinen Garten anlegen. Das Geld dafür sammeln die Eltern auf dem Sommerfest.""",
 [("Wie oft kochen die Kinder?",["einmal pro Woche","jeden Tag","einmal im Monat"],0,"Una vez por semana."),
  ("Frau Lehmann meint, Messer …",["sind kein Problem, wenn man es richtig erklärt.","sind für Kinder verboten.","benutzt nur sie."],0,"Si se les enseña."),
  ("Eine Mutter erzählt, dass ihr Sohn …",["jetzt Gemüse isst.","nicht mehr kochen will.","sich geschnitten hat."],0,"Ahora come todo lo que cocina."),
  ("Im Herbst …",["helfen die Kinder auf einem Bauernhof.","bauen die Kinder einen Garten.","gibt es ein Sommerfest."],0,"Ayudan en la cosecha."),
  ("Den Garten …",["bezahlt das Geld vom Sommerfest.","schenkt der Bauernhof.","gibt es schon."],0,"Los padres recaudan en la fiesta.")]),
T1(13,"Ein Hotel, in dem alle arbeiten können","""Das Hotel „Lichtblick“ in Bamberg sieht aus wie viele andere Hotels: 30 Zimmer, ein Restaurant, ein kleiner Garten. Aber hier arbeiten 15 Menschen mit Behinderung zusammen mit 10 Kollegen ohne Behinderung.

„Unsere Gäste merken das oft gar nicht“, sagt Hotelchef Markus Fink. „Und wenn doch, finden sie es toll.“ Die Mitarbeiter arbeiten an der Rezeption, in der Küche und beim Putzen. Jeder macht das, was er gut kann.

Lena Vogt, 24, arbeitet seit zwei Jahren im Frühstücksraum. „Früher war ich in einer Werkstatt und habe den ganzen Tag Schrauben sortiert“, erzählt sie. „Hier spreche ich mit Menschen aus der ganzen Welt.“

Das Hotel bekommt etwas Geld von der Stadt, muss aber wie jedes andere Hotel Gewinn machen. Im letzten Jahr hat das funktioniert: Fast immer waren alle Zimmer besetzt. Jetzt plant Herr Fink ein zweites Hotel in Nürnberg.""",
 [("Im Hotel arbeiten …",["Menschen mit und ohne Behinderung zusammen.","nur Menschen mit Behinderung.","nur Studenten."],0,"15 con discapacidad y 10 sin."),
  ("Die Gäste …",["finden das Hotel meistens gut.","beschweren sich oft.","sind nur aus Bamberg."],0,"Lo encuentran genial."),
  ("Frau Vogt …",["hatte früher eine weniger interessante Arbeit.","arbeitet an der Rezeption.","kommt aus dem Ausland."],0,"Antes clasificaba tornillos."),
  ("Das Hotel …",["muss Geld verdienen.","bekommt alles von der Stadt.","hat kein Restaurant."],0,"Debe tener beneficios."),
  ("Herr Fink möchte …",["noch ein Hotel eröffnen.","das Hotel verkaufen.","mehr Zimmer bauen."],0,"Un segundo hotel en Núremberg.")]),
T1(14,"Weniger Müll im Supermarkt","""Im Supermarkt von Familie Arslan in Bremen gibt es fast keine Verpackungen. Nudeln, Reis, Nüsse und sogar Öl stehen in großen Behältern. Die Kunden bringen ihre eigenen Gläser und Dosen mit und füllen ein, so viel sie brauchen.

„Viele ältere Kunden sagen: Das ist wie früher!“, lacht Inhaberin Derya Arslan. Wer keine Gläser dabeihat, kann im Laden welche kaufen oder kostenlos gebrauchte nehmen, die andere Kunden gebracht haben.

Billiger ist das Einkaufen hier nicht immer. „Unsere Produkte sind meistens bio und kommen aus der Region. Das kostet etwas mehr“, erklärt Frau Arslan. Dafür muss man nicht mehr kaufen, als man wirklich braucht.

Am Anfang kamen vor allem junge Leute. Inzwischen kaufen auch Familien und Rentner hier ein. Seit Kurzem bringt Frau Arslan Bestellungen sogar mit dem Lastenrad nach Hause – natürlich auch ohne Plastik.""",
 [("Im Supermarkt …",["füllen die Kunden die Waren in eigene Gefäße.","gibt es nur Plastikverpackungen.","kann man nur Obst kaufen."],0,"Traen sus tarros."),
  ("Wer kein Glas dabeihat, …",["kann ein gebrauchtes bekommen.","kann nichts kaufen.","bekommt eine Plastiktüte."],0,"Puede coger uno usado gratis."),
  ("Die Preise …",["sind manchmal höher als im normalen Supermarkt.","sind immer niedriger.","sind für Rentner billiger."],0,"No siempre es más barato: bio y regional."),
  ("Heute kaufen hier …",["Menschen jeden Alters ein.","nur junge Leute ein.","nur Familien ein."],0,"Familias y jubilados también."),
  ("Frau Arslan liefert jetzt …",["mit einem Fahrrad.","mit dem Auto.","nur am Wochenende."],0,"Con bici de carga (Lastenrad).")]),
T1(15,"Ein Dorf rettet seinen Laden","""Als der letzte Lebensmittelladen in Oberwald vor zwei Jahren schloss, mussten die 600 Einwohner zum Einkaufen zwölf Kilometer weit fahren. Für viele Ältere ohne Auto war das ein großes Problem.

Dann hatte die Bürgermeisterin eine Idee: Die Einwohner kaufen den Laden zusammen. 180 Familien haben je 100 Euro bezahlt. Heute gehört ihnen der „Dorfladen Oberwald“. Zwei Verkäuferinnen sind fest angestellt, außerdem helfen Freiwillige.

Im Laden gibt es nicht nur Lebensmittel. Man kann auch Pakete abgeben, Zeitungen kaufen und Kaffee trinken. „Der Laden ist wieder ein Treffpunkt für das ganze Dorf“, sagt die Bürgermeisterin.

Viele Produkte kommen von Bauern aus der Umgebung: Eier, Milch, Honig und Kartoffeln. Nur am Sonntag ist der Laden geschlossen. Gewinn macht er noch nicht, aber er verliert auch kein Geld mehr.""",
 [("Nach dem Schließen des Ladens …",["mussten die Leute weit zum Einkaufen fahren.","gab es einen Bus zum Supermarkt.","zogen viele Leute weg."],0,"Doce kilómetros."),
  ("Der neue Laden …",["gehört den Familien im Dorf.","gehört der Bürgermeisterin.","gehört einem Supermarkt."],0,"Lo compraron 180 familias."),
  ("Im Laden kann man auch …",["Pakete abgeben.","Kleidung kaufen.","zum Arzt gehen."],0,"Paquetes, prensa y café."),
  ("Viele Lebensmittel …",["kommen von Bauern aus der Nähe.","kommen aus dem Ausland.","sind sehr billig."],0,"De agricultores de la zona."),
  ("Finanziell …",["verliert der Laden kein Geld mehr.","macht der Laden viel Gewinn.","hat der Laden große Probleme."],0,"No gana todavía, pero ya no pierde.")]),
T1(16,"Lernen im Wald","""Kein Klassenzimmer, keine Tische, keine Tafel: Die Schüler der Klasse 3b in Würzburg haben jeden Donnerstag Unterricht im Wald. Bei jedem Wetter sind sie von acht bis zwölf Uhr draußen.

„Im Wald lernen die Kinder Mathe mit Stöcken und Steinen“, erklärt Lehrerin Julia Sommer. „Sie messen Bäume, zählen Blätter und schreiben Geschichten über Tiere.“ Die Kinder lieben den Waldtag. Viele sind danach müde, aber glücklich.

Am Anfang hatten einige Eltern Angst, dass ihre Kinder krank werden. „Aber das Gegenteil ist passiert“, sagt Frau Sommer. „Die Kinder sind seltener erkältet als früher.“ Wichtig ist nur die richtige Kleidung: Regenjacke, Gummistiefel und im Winter eine warme Mütze.

Die Schule möchte das Projekt ausbauen. Ab dem nächsten Schuljahr sollen alle dritten Klassen einen Waldtag bekommen. Dafür sucht die Schule noch einen zweiten Förster, der die Lehrer begleitet.""",
 [("Die Klasse 3b ist im Wald …",["einmal pro Woche.","jeden Tag.","nur im Sommer."],0,"Cada jueves."),
  ("Im Wald lernen die Kinder …",["auch Mathematik.","nur über Tiere.","nur Sport."],0,"Matemáticas con palos y piedras."),
  ("Einige Eltern dachten zuerst, …",["dass die Kinder krank werden.","dass die Kinder nichts lernen.","dass der Wald zu weit ist."],0,"Temían que enfermaran."),
  ("Heute …",["sind die Kinder weniger oft erkältet.","haben viele Kinder Schnupfen.","bleiben die Kinder bei Regen drin."],0,"Lo contrario."),
  ("Die Schule sucht …",["noch einen Förster.","neue Lehrer.","Regenjacken."],0,"Un segundo guarda forestal.")]),
T1(17,"Mit 70 zum ersten Mal am Computer","""Helga Peters ist 72 Jahre alt und hat vor zwei Jahren zum ersten Mal einen Computer benutzt. Heute schreibt sie jeden Tag E-Mails an ihre Enkel in Kanada und macht Videoanrufe mit ihrer Schwester in Spanien.

Gelernt hat sie es im „Internet-Café 60 plus“ im Bürgerhaus. Dort helfen Jugendliche älteren Menschen zweimal pro Woche beim Umgang mit Computer, Tablet und Handy. „Die Jungen sind sehr geduldig“, sagt Frau Peters. „Sie erklären alles zehnmal, wenn es sein muss.“

Inzwischen hilft Frau Peters selbst anderen Senioren. „Viele haben Angst, etwas kaputt zu machen“, erzählt sie. „Ich sage dann: Das habe ich am Anfang auch gedacht.“

Das Internet-Café ist kostenlos. Die Computer hat eine Firma aus der Stadt geschenkt. Das einzige Problem: Es gibt nur sechs Computer, aber oft kommen zwanzig Leute. Deshalb bittet das Bürgerhaus um Spenden für weitere Geräte.""",
 [("Frau Peters benutzt den Computer, um …",["mit ihrer Familie im Ausland Kontakt zu haben.","einzukaufen.","zu arbeiten."],0,"Escribe a sus nietos y llama a su hermana."),
  ("Die Jugendlichen im Internet-Café …",["erklären alles mit viel Geduld.","verkaufen Computer.","sind Lehrer."],0,"Muy pacientes."),
  ("Heute …",["hilft Frau Peters auch anderen.","hat Frau Peters keine Angst mehr vor Hunden.","arbeitet Frau Peters im Café."],0,"Ayuda a otros mayores."),
  ("Die Computer …",["hat eine Firma geschenkt.","hat das Bürgerhaus gekauft.","bringen die Senioren mit."],0,"Regalo de una empresa."),
  ("Das Bürgerhaus braucht …",["mehr Computer.","mehr Jugendliche.","einen größeren Raum."],0,"Solo hay seis; pide donaciones.")]),
T1(18,"Ein Schwimmbad für alle","""Lange war das alte Hallenbad in Sonnberg geschlossen. Die Stadt hatte kein Geld für die Reparatur. Doch die Bürger wollten nicht aufgeben: Sie gründeten einen Verein, sammelten Spenden und arbeiteten an vielen Wochenenden selbst im Bad.

Nach drei Jahren war es so weit: Im Oktober wurde das Bad wieder eröffnet. Heute arbeiten dort zwei bezahlte Bademeister und viele Freiwillige, zum Beispiel an der Kasse oder im Café.

Besonders wichtig ist das Bad für die Schulen. „Vorher mussten die Kinder für den Schwimmunterricht mit dem Bus in die nächste Stadt fahren. Das hat jedes Mal eine Stunde gedauert“, erzählt Vereinschef Paul Krause.

Der Eintritt ist günstig: Erwachsene zahlen drei Euro, Kinder einen Euro. Am Montag ist das Bad geschlossen, weil an diesem Tag geputzt wird. Im nächsten Jahr will der Verein eine Sauna bauen.""",
 [("Das Bad war geschlossen, weil …",["die Stadt kein Geld hatte.","es zu wenig Besucher gab.","es zu alt war, um es zu reparieren."],0,"No había dinero para la reparación."),
  ("Die Bürger …",["haben bei der Reparatur selbst geholfen.","haben ein neues Bad gebaut.","haben die Stadt verklagt."],0,"Trabajaron los fines de semana."),
  ("Im Bad arbeiten …",["auch Leute ohne Lohn.","nur Bademeister.","Schüler."],0,"Muchos voluntarios."),
  ("Früher hatten die Schulkinder Schwimmunterricht …",["in einer anderen Stadt.","im See.","gar nicht."],0,"En la ciudad vecina, una hora en bus."),
  ("Am Montag …",["wird das Bad gereinigt.","ist das Bad nur für Kinder.","ist der Eintritt frei."],0,"Día de limpieza.")]),
T1(19,"Ein Fahrrad für jeden","""In der Werkstatt „Rad & Tat“ in Dortmund stehen über hundert alte Fahrräder. Die Leute haben sie gespendet, weil sie sie nicht mehr brauchen. Jeden Samstag reparieren Freiwillige die Räder – zusammen mit jungen Menschen, die neu in Deutschland sind.

„Viele Geflüchtete haben kein Geld für ein Busticket“, sagt Organisator Karim Haddad. „Mit dem Fahrrad können sie zum Deutschkurs oder zur Arbeit fahren.“ Wer ein Rad möchte, muss bei der Reparatur mithelfen. So lernt er gleichzeitig, wie man es selbst repariert.

Auch Deutsch lernen die Teilnehmer in der Werkstatt. „Schraube, Reifen, Kette – diese Wörter vergisst hier niemand“, lacht Haddad.

Bis heute hat der Verein über 600 Fahrräder verschenkt. Jetzt sucht er dringend einen größeren Raum, denn die alte Garage ist zu klein. Außerdem braucht er Helfer, die Erfahrung mit Elektrorädern haben.""",
 [("Die Fahrräder in der Werkstatt …",["haben Leute geschenkt.","hat der Verein gekauft.","sind neu."],0,"Donadas."),
  ("Herr Haddad sagt, die Räder helfen, …",["zum Kurs oder zur Arbeit zu kommen.","Sport zu machen.","Geld zu verdienen."],0,"Para ir al curso o al trabajo."),
  ("Wer ein Fahrrad bekommen möchte, …",["muss bei der Reparatur helfen.","muss zehn Euro bezahlen.","muss Deutsch sprechen."],0,"Tiene que ayudar a repararla."),
  ("In der Werkstatt lernen die Teilnehmer auch …",["neue deutsche Wörter.","Auto fahren.","kochen."],0,"Tornillo, rueda, cadena…"),
  ("Der Verein braucht …",["einen größeren Ort.","mehr alte Fahrräder.","Geld für Tickets."],0,"Un local más grande y expertos en e-bikes.")]),
T1(20,"Briefe gegen die Einsamkeit","""Wann haben Sie den letzten Brief mit der Hand geschrieben? Für die Schüler der Gesamtschule Lindenhof ist das kein Problem: Jede Woche schreiben sie Briefe an Bewohner des Altenheims „Abendrot“.

Das Projekt begann während einer Grippewelle, als im Altenheim keine Besucher erlaubt waren. „Viele alte Menschen waren damals sehr einsam“, erzählt die Deutschlehrerin Sabine Kurz. Ihre Schüler schrieben die ersten Briefe als Hausaufgabe. Die Senioren antworteten – und so entstanden richtige Brieffreundschaften.

Heute schreiben 45 Schüler regelmäßig. Sie erzählen von der Schule, ihren Hobbys und ihren Familien. Die Senioren berichten von ihrer Kindheit und geben manchmal Tipps für die Liebe.

Einmal im Jahr treffen sich alle zu einem großen Fest im Altenheim. „Das ist immer sehr emotional“, sagt Frau Kurz. „Manche haben sich ein Jahr lang geschrieben und sehen sich zum ersten Mal.“""",
 [("Die Schüler schreiben Briefe an …",["ältere Menschen in einem Heim.","Schüler in anderen Ländern.","ihre Großeltern."],0,"A residentes del asilo."),
  ("Das Projekt begann, als …",["man im Altenheim niemanden besuchen durfte.","die Schule einen Wettbewerb machte.","die Senioren um Briefe baten."],0,"Durante una ola de gripe sin visitas."),
  ("Die ersten Briefe …",["waren eine Aufgabe für die Schule.","haben die Senioren geschrieben.","waren E-Mails."],0,"Como deberes."),
  ("Die Senioren schreiben über …",["ihre Kindheit.","das Essen im Heim.","Politik."],0,"Su infancia y consejos de amor."),
  ("Beim Fest …",["treffen sich manche zum ersten Mal.","bekommen die Schüler Noten.","schreiben alle Briefe."],0,"Se ven por primera vez.")]),
]
