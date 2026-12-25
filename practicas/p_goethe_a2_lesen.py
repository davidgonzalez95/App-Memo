# Goethe A2 · Lesen · prácticas por Teil (20 por Teil), contenido propio distinto de los Modellsätze.
# Las explicaciones nombran las opciones por su contenido porque el orden se baraja (Teil 1 y 3).
from pbase import *
K1="Sie lesen in einer Zeitung diesen Text. Wählen Sie für die Aufgaben 1 bis 5 die richtige Lösung a, b oder c."
K2="Sie sind %s. Lesen Sie die Aufgaben 6 bis 10 und den Wegweiser. In welches Stockwerk gehen Sie? Wählen Sie die richtige Lösung a, b oder c."
K3="Sie lesen eine E-Mail. Wählen Sie für die Aufgaben 11 bis 15 die richtige Lösung a, b oder c."
K4="Sechs Personen suchen im Internet %s. Lesen Sie die Aufgaben 16 bis 20 und die Anzeigen a bis f. Welche Anzeige passt zu welcher Person? Für eine Aufgabe gibt es keine Lösung. Markieren Sie dann ein X."
def T1(k,tit,txt,items): return P("goethe","A2","lesen",1,k,10,L.teil("Teil 1",K1,[L.baraja(p,o,c,e,k*100+i) for i,(p,o,c,e) in enumerate(items)],texto=tit+"\n\n"+txt.strip()))
def T2(k,lugar,txt,items,wo="In welches Stockwerk gehen Sie?"): return P("goethe","A2","lesen",2,k,7,L.teil("Teil 2",(K2%lugar).replace("In welches Stockwerk gehen Sie?",wo),[L.it(p,o,c,e) for p,o,c,e in items],texto=txt.strip()))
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
  ("Am liebsten leihen die Leute …",["Bücher für Kinder und Krimis.","Filme und Spiele für Erwachsene.","Kochbücher."],0,"«Am beliebtesten sind Kinderbücher und Krimis»."),
  ("Ein bestimmtes Buch …",["kann man bestellen und bekommt es eine Woche später.","muss man immer selbst in der Buchhandlung in der Stadt abholen.","kostet zwölf Euro."],0,"Se pide por internet o teléfono y lo trae la semana siguiente. Los 12 euros son el carné anual."),
  ("Die Händler auf dem Markt …",["möchten, dass der Bus woanders parkt.","verkaufen jetzt auch Bücher.","freuen sich über mehr Kunden."],0,"Dicen que ocupa demasiado sitio; la ciudad busca otro aparcamiento.")]),
T1(2,"Opa lernt Smartphone","""Wie schreibe ich eine Nachricht? Wie mache ich ein Foto und schicke es meinen Enkeln? Solche Fragen hören die Schülerinnen und Schüler der Realschule Am Bach jeden Mittwochnachmittag. Dann kommen Senioren aus dem Stadtteil in die Schule und lernen von den Jugendlichen, wie ihr Handy funktioniert.

Die Idee hatte die Lehrerin Petra Haas. „Meine Mutter hat mich jeden Abend angerufen, weil sie mit ihrem neuen Telefon nicht zurechtkam“, erzählt sie lachend. „Da habe ich gedacht: Meine Schüler können das viel besser erklären als ich.“

Der Kurs kostet nichts. Die Schüler bekommen dafür kein Geld, aber eine Bescheinigung für ihre Bewerbungen. Für den 15-jährigen Malik ist das nicht das Wichtigste. „Herr Kowalski hat mir gestern erzählt, wie er als Kind ohne Strom gelebt hat. Das war spannender als jede Geschichtsstunde.“

Im Moment gibt es zwölf Plätze. Weil so viele Senioren kommen möchten, plant die Schule einen zweiten Kurs am Freitag.""",
 [("Im Kurs lernen ältere Menschen, …",["wie sie ihr Handy benutzen.","wie man einen Computer repariert.","wie man Fotos druckt."],0,"Aprenden a usar el móvil."),
  ("Frau Haas hatte die Idee, weil …",["ihre Mutter oft Hilfe mit dem Telefon brauchte.","ihre Schüler zu viel mit dem Handy spielten.","sie selbst ein neues Telefon hatte."],0,"Su madre la llamaba cada noche."),
  ("Die Schüler …",["bekommen ein Papier für ihre Bewerbungen.","bekommen von den Senioren zehn Euro pro Stunde.","müssen den Kurs machen."],0,"Una Bescheinigung (certificado)."),
  ("Malik findet am Kurs besonders interessant, …",["was die Senioren von früher erzählen.","dass er Geld verdient.","dass er an diesem Tag keine Hausaufgaben hat."],0,"Las historias de cuando el señor era niño."),
  ("Die Schule möchte …",["noch einen Kurs anbieten.","den Kurs teurer machen.","nur noch Jugendliche einladen."],0,"Un segundo curso el viernes.")]),
T1(3,"Tauschen statt kaufen","""Ein Werkzeug, das man nur zweimal im Jahr braucht, muss man nicht kaufen – das findet Jonas Weber. Der 31-jährige Ingenieur hat im Keller seines Wohnhauses in Leipzig einen kleinen Raum eingerichtet: Hier stehen Bohrmaschinen, Leitern, ein Zelt, eine Nähmaschine und sogar ein Rasenmäher. Alle Nachbarn können die Dinge kostenlos ausleihen.

„Am Anfang habe ich nur meine eigenen Sachen hingestellt“, sagt Weber. „Dann haben andere Nachbarn auch etwas gebracht.“ Heute gibt es über 80 Dinge. Was man ausleihen will, schreibt man in eine Liste an der Tür. Nach spätestens einer Woche muss man es zurückbringen.

Probleme gab es bisher kaum. Nur einmal war eine Bohrmaschine kaputt. Der Nachbar hat sie aber selbst reparieren lassen.

Jetzt möchten auch Bewohner aus anderen Häusern in der Straße mitmachen. Dafür ist der Keller aber zu klein. Weber hat deshalb bei der Stadt gefragt, ob er einen leeren Laden an der Ecke nutzen darf. Eine Antwort hat er noch nicht.""",
 [("Jonas Weber meint, man soll …",["selten benutzte Dinge nicht kaufen.","alle Werkzeuge selbst haben.","alte Sachen wegwerfen."],0,"Lo que se usa dos veces al año no hace falta comprarlo."),
  ("Die ersten Sachen im Raum …",["gehörten Jonas Weber.","hat die Stadt bezahlt.","kamen aus einem Laden."],0,"Al principio solo puso sus cosas."),
  ("Wer etwas ausleihen möchte, …",["schreibt es auf eine Liste.","muss jedes Mal etwas bezahlen.","ruft Herrn Weber an."],0,"Se apunta en una lista en la puerta."),
  ("Die kaputte Bohrmaschine …",["hat der Nachbar reparieren lassen.","hat Herr Weber weggeworfen.","war schon vor dem Ausleihen lange kaputt."],0,"El vecino la mandó arreglar."),
  ("Herr Weber sucht …",["einen größeren Raum.","neue und bessere Werkzeuge.","Hilfe im Keller."],0,"Pregunta por un local vacío porque el sótano es pequeño.")]),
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
 [("Frau Böhm …",["arbeitet ohne Geld an der Schule.","ist Lehrerin an der Schule.","kocht zu Hause für ihre vielen Enkel."],0,"Es voluntaria (ehrenamtlich)."),
  ("Manche Kinder frühstücken nicht zu Hause, weil …",["ihre Eltern früh zur Arbeit gehen.","das Essen zu teuer ist.","sie zu spät aufstehen."],0,"Los padres trabajan temprano."),
  ("Zum Frühstück gibt es …",["keine Süßigkeiten.","nur Müsli und Milch.","warmes Essen."],0,"«Süßigkeiten gibt es nicht»."),
  ("Das Essen …",["bezahlt ein Geschäft aus dem Ort.","bezahlen die Eltern.","kaufen die Lehrer."],0,"Lo paga un supermercado."),
  ("In den Ferien …",["gibt es noch kein Frühstück.","kommen mehr Kinder.","ist das Frühstück im Jugendzentrum."],0,"No hay desayuno; buscan sitio. El centro juvenil es solo una idea.")]),
T1(6,"Hilfe beim Umzug von Tieren","""Wenn eine neue Straße gebaut wird, haben nicht nur Menschen Probleme. Auch Frösche und Kröten müssen über die Straße, wenn sie im Frühling zu ihren Seen wandern. Viele werden dabei von Autos überfahren.

In Bergheim helfen deshalb jedes Jahr im März Freiwillige. Sie bauen kleine Zäune neben der Straße. Die Tiere können nicht darüber springen und fallen in Eimer. Morgens und abends tragen die Helfer die Eimer über die Straße und lassen die Tiere frei.

„Im letzten Jahr haben wir über 4000 Tiere gerettet“, sagt Organisator Felix Brand. Mitmachen kann jeder ab zehn Jahren. Kinder müssen aber mit einem Erwachsenen kommen. Man braucht eine Taschenlampe und gelbe Kleidung, damit die Autofahrer einen sehen.

Die Gemeinde plant jetzt einen Tunnel unter der Straße. Dann brauchen die Tiere keine Hilfe mehr. Bis dahin dauert es aber noch mindestens zwei Jahre.""",
 [("Viele Frösche sterben, weil …",["sie über die Straße müssen.","die Seen zu kalt sind.","es dort keine Zäune gibt."],0,"Los atropellan al cruzar."),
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
  ("Das Geld in der Kasse …",["ist für neues Werkzeug.","bekommen am Ende die Helfer.","ist für den Kuchen."],0,"Con él compran herramientas."),
  ("Manche Geräte kann man nicht reparieren, weil …",["es keine Teile dafür gibt.","sie zu alt sind.","die Helfer keine Zeit haben."],0,"No hay piezas de recambio."),
  ("Den Kuchen …",["bringen die Gäste mit.","kauft der Verein.","backt Frau Huber."],0,"Lo hacen los visitantes.")]),
T1(8,"Wohnen mit Studenten","""Gertrud Mayer ist 79 Jahre alt und wohnt allein in einem großen Haus in Freiburg. Seit einem Jahr ist sie nicht mehr allein: Der Student Tomás aus Chile wohnt bei ihr. Er bezahlt keine Miete. Dafür hilft er im Haushalt: Er kauft ein, mäht den Rasen und bringt den Müll raus.

Das Projekt heißt „Wohnen für Hilfe“. Die Regel ist einfach: Pro Quadratmeter Zimmer hilft der Student eine Stunde im Monat. Tomás hat ein Zimmer mit 20 Quadratmetern, also hilft er 20 Stunden im Monat. Pflege, zum Beispiel beim Waschen, gehört aber nicht dazu.

„Am Anfang war ich unsicher“, sagt Frau Mayer. „Ein fremder Mann in meinem Haus! Aber Tomás ist sehr höflich und ruhig.“ Am liebsten kochen die beiden am Sonntag zusammen. Dann lernt Frau Mayer chilenische Gerichte und Tomás lernt deutsche.

Im Sommer ist Tomás mit dem Studium fertig. Frau Mayer möchte dann wieder einen Studenten aufnehmen.""",
 [("Tomás …",["bezahlt für sein Zimmer kein Geld.","bezahlt eine kleine Miete.","wohnt in einem Studentenwohnheim."],0,"No paga alquiler."),
  ("Wie lange hilft Tomás im Monat?",["20 Stunden","eine Stunde","jeden Tag"],0,"Una hora por metro cuadrado: 20 m²."),
  ("Zu Tomás' Aufgaben gehört nicht …",["Frau Mayer beim Waschen zu helfen.","der Einkauf.","die Arbeit im Garten von Frau Mayer."],0,"El cuidado personal no entra."),
  ("Am Sonntag …",["kochen die beiden zusammen.","besucht Tomás seine Familie.","geht Frau Mayer in die Kirche."],0,"Cocinan juntos."),
  ("Nach dem Sommer …",["möchte Frau Mayer wieder mit einem Studenten wohnen.","zieht Frau Mayer in ein Altenheim in der Nähe ihrer Kinder.","bleibt Tomás bei Frau Mayer."],0,"Quiere acoger a otro estudiante.")]),
T1(9,"Ein Garten auf dem Dach","""Auf dem Dach des Kaufhauses Lindner mitten in der Stadt wachsen seit diesem Frühling Tomaten, Salat und Kräuter. Den Garten haben Mitarbeiter des Kaufhauses zusammen mit Schülern einer nahen Schule angelegt.

„Viele Kinder in der Stadt wissen nicht, wie Gemüse wächst“, sagt die Biologielehrerin Anja Roth. Zweimal pro Woche kommen ihre Schüler auf das Dach, gießen die Pflanzen und lernen dabei viel über die Natur. Was sie ernten, verkauft das Kaufhaus im Restaurant im fünften Stock. Das Geld bekommt die Schule für Ausflüge.

Ganz einfach war es nicht: Zuerst musste ein Fachmann prüfen, ob das Dach die schwere Erde tragen kann. Außerdem ist es oben sehr windig. Deshalb gibt es jetzt eine Wand aus Glas.

Am Samstag dürfen auch Kunden den Garten besuchen. Der Eintritt ist frei, man muss sich aber vorher an der Information im Erdgeschoss anmelden.""",
 [("Den Garten haben … gemacht.",["Mitarbeiter und Schüler","nur Schüler","Kunden des Kaufhauses"],0,"Empleados junto con alumnos."),
  ("Die Schüler kommen …",["zweimal in der Woche.","jeden Tag.","nur am Samstagvormittag."],0,"Dos veces por semana."),
  ("Mit dem Geld aus dem Restaurant …",["macht die Schule Ausflüge.","kauft das Kaufhaus Pflanzen.","bezahlt man die Lehrerin."],0,"Para excursiones."),
  ("Die Glaswand gibt es, weil …",["es auf dem Dach viel Wind gibt.","das Dach schwer ist.","Kunden nicht hineingehen sollen."],0,"Hace mucho viento."),
  ("Kunden, die den Garten sehen möchten, …",["müssen sich anmelden.","müssen Eintritt bezahlen.","können jeden Tag kommen."],0,"Inscribirse en información; solo el sábado."),]),
T1(10,"Der Bürgermeister fährt Rad","""Seit einem Jahr hat der Bürgermeister von Lindau kein Dienstauto mehr. Thomas Krüger fährt mit dem Fahrrad zu seinen Terminen – auch im Winter und bei Regen. „Wenn ich von den Bürgern verlange, dass sie das Auto stehen lassen, muss ich selbst ein Vorbild sein“, sagt er.

Ganz ohne Probleme ist das nicht. Für weite Fahrten, zum Beispiel in die Landeshauptstadt, nimmt Krüger den Zug. Und einmal kam er zu einer wichtigen Sitzung zu spät, weil er einen Platten hatte. „Seitdem habe ich immer Werkzeug dabei“, lacht er.

Das gesparte Geld – etwa 30.000 Euro im Jahr – nutzt die Stadt für neue Radwege. Zwei Kilometer sind schon fertig, weitere sollen nächstes Jahr kommen.

Nicht alle finden die Idee gut. Einige Ladenbesitzer in der Innenstadt haben Angst, dass weniger Kunden kommen, wenn es weniger Parkplätze gibt. Die Stadt will deshalb im Herbst mit ihnen sprechen.""",
 [("Herr Krüger fährt Fahrrad, weil …",["er ein gutes Beispiel geben will.","er kein Auto hat.","er für seine Gesundheit Sport machen muss."],0,"Quiere ser un ejemplo (Vorbild)."),
  ("Für weite Reisen …",["fährt er mit dem Zug.","nimmt er ein Taxi.","leiht er sich meistens ein Auto."],0,"Toma el tren."),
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
  ("Im Herbst …",["helfen die Kinder auf einem Bauernhof.","bauen die Kinder einen Garten an der Schule.","gibt es ein Sommerfest."],0,"Ayudan en la cosecha."),
  ("Den Garten …",["bezahlt das Geld vom Sommerfest.","schenkt der Bauernhof der Schule.","gibt es schon."],0,"Los padres recaudan en la fiesta.")]),
T1(13,"Ein Hotel, in dem alle arbeiten können","""Das Hotel „Lichtblick“ in Bamberg sieht aus wie viele andere Hotels: 30 Zimmer, ein Restaurant, ein kleiner Garten. Aber hier arbeiten 15 Menschen mit Behinderung zusammen mit 10 Kollegen ohne Behinderung.

„Unsere Gäste merken das oft gar nicht“, sagt Hotelchef Markus Fink. „Und wenn doch, finden sie es toll.“ Die Mitarbeiter arbeiten an der Rezeption, in der Küche und beim Putzen. Jeder macht das, was er gut kann.

Lena Vogt, 24, arbeitet seit zwei Jahren im Frühstücksraum. „Früher war ich in einer Werkstatt und habe den ganzen Tag Schrauben sortiert“, erzählt sie. „Hier spreche ich mit Menschen aus der ganzen Welt.“

Das Hotel bekommt etwas Geld von der Stadt, muss aber wie jedes andere Hotel Gewinn machen. Im letzten Jahr hat das funktioniert: Fast immer waren alle Zimmer besetzt. Jetzt plant Herr Fink ein zweites Hotel in Nürnberg.""",
 [("Im Hotel arbeiten …",["Menschen mit und ohne Behinderung zusammen.","nur Menschen mit Behinderung.","nur Studenten."],0,"15 con discapacidad y 10 sin."),
  ("Die Gäste …",["finden das Hotel meistens gut.","beschweren sich oft.","sind nur aus Bamberg."],0,"Lo encuentran genial."),
  ("Frau Vogt …",["hatte früher eine weniger interessante Arbeit.","arbeitet jeden Vormittag an der Rezeption.","kommt aus dem Ausland."],0,"Antes clasificaba tornillos."),
  ("Das Hotel …",["muss Geld verdienen.","bekommt alles von der Stadt.","hat kein Restaurant."],0,"Debe tener beneficios."),
  ("Herr Fink möchte …",["noch ein Hotel eröffnen.","das Hotel verkaufen.","noch mehr Zimmer bauen."],0,"Un segundo hotel en Núremberg.")]),
T1(14,"Weniger Müll im Supermarkt","""Im Supermarkt von Familie Arslan in Bremen gibt es fast keine Verpackungen. Nudeln, Reis, Nüsse und sogar Öl stehen in großen Behältern. Die Kunden bringen ihre eigenen Gläser und Dosen mit und füllen ein, so viel sie brauchen.

„Viele ältere Kunden sagen: Das ist wie früher!“, lacht Inhaberin Derya Arslan. Wer keine Gläser dabeihat, kann im Laden welche kaufen oder kostenlos gebrauchte nehmen, die andere Kunden gebracht haben.

Billiger ist das Einkaufen hier nicht immer. „Unsere Produkte sind meistens bio und kommen aus der Region. Das kostet etwas mehr“, erklärt Frau Arslan. Dafür muss man nicht mehr kaufen, als man wirklich braucht.

Am Anfang kamen vor allem junge Leute. Inzwischen kaufen auch Familien und Rentner hier ein. Seit Kurzem bringt Frau Arslan Bestellungen sogar mit dem Lastenrad nach Hause – natürlich auch ohne Plastik.""",
 [("Im Supermarkt …",["füllen die Kunden die Waren in eigene Gefäße.","gibt es alle Waren nur in Plastikverpackungen.","kann man nur Obst kaufen."],0,"Traen sus tarros."),
  ("Wer kein Glas dabeihat, …",["kann ein gebrauchtes bekommen.","kann nichts kaufen.","bekommt eine Plastiktüte."],0,"Puede coger uno usado gratis."),
  ("Die Preise …",["sind manchmal höher als im normalen Supermarkt.","sind immer niedriger als in jedem Supermarkt.","sind für Rentner billiger."],0,"No siempre es más barato: bio y regional."),
  ("Heute kaufen hier …",["Menschen jeden Alters ein.","nur junge Leute ein.","nur Familien ein."],0,"Familias y jubilados también."),
  ("Frau Arslan liefert jetzt …",["mit einem Fahrrad.","mit dem Auto.","nur am Wochenende."],0,"Con bici de carga (Lastenrad).")]),
T1(15,"Ein Dorf rettet seinen Laden","""Als der letzte Lebensmittelladen in Oberwald vor zwei Jahren schloss, mussten die 600 Einwohner zum Einkaufen zwölf Kilometer weit fahren. Für viele Ältere ohne Auto war das ein großes Problem.

Dann hatte die Bürgermeisterin eine Idee: Die Einwohner kaufen den Laden zusammen. 180 Familien haben je 100 Euro bezahlt. Heute gehört ihnen der „Dorfladen Oberwald“. Zwei Verkäuferinnen sind fest angestellt, außerdem helfen Freiwillige.

Im Laden gibt es nicht nur Lebensmittel. Man kann auch Pakete abgeben, Zeitungen kaufen und Kaffee trinken. „Der Laden ist wieder ein Treffpunkt für das ganze Dorf“, sagt die Bürgermeisterin.

Viele Produkte kommen von Bauern aus der Umgebung: Eier, Milch, Honig und Kartoffeln. Nur am Sonntag ist der Laden geschlossen. Gewinn macht er noch nicht, aber er verliert auch kein Geld mehr.""",
 [("Nach dem Schließen des Ladens …",["mussten die Leute weit zum Einkaufen fahren.","gab es jeden Tag einen Bus zum Supermarkt.","zogen viele Leute weg."],0,"Doce kilómetros."),
  ("Der neue Laden …",["gehört den Familien im Dorf.","gehört der Bürgermeisterin.","gehört einem Supermarkt."],0,"Lo compraron 180 familias."),
  ("Im Laden kann man auch …",["Pakete abgeben.","Kleidung kaufen.","zum Arzt gehen."],0,"Paquetes, prensa y café."),
  ("Viele Lebensmittel …",["kommen von Bauern aus der Nähe.","kommen mit dem Flugzeug aus dem Ausland.","sind sehr billig."],0,"De agricultores de la zona."),
  ("Finanziell …",["verliert der Laden kein Geld mehr.","macht der Laden viel Gewinn.","hat der Laden immer noch große Probleme."],0,"No gana todavía, pero ya no pierde.")]),
T1(16,"Lernen im Wald","""Kein Klassenzimmer, keine Tische, keine Tafel: Die Schüler der Klasse 3b in Würzburg haben jeden Donnerstag Unterricht im Wald. Bei jedem Wetter sind sie von acht bis zwölf Uhr draußen.

„Im Wald lernen die Kinder Mathe mit Stöcken und Steinen“, erklärt Lehrerin Julia Sommer. „Sie messen Bäume, zählen Blätter und schreiben Geschichten über Tiere.“ Die Kinder lieben den Waldtag. Viele sind danach müde, aber glücklich.

Am Anfang hatten einige Eltern Angst, dass ihre Kinder krank werden. „Aber das Gegenteil ist passiert“, sagt Frau Sommer. „Die Kinder sind seltener erkältet als früher.“ Wichtig ist nur die richtige Kleidung: Regenjacke, Gummistiefel und im Winter eine warme Mütze.

Die Schule möchte das Projekt ausbauen. Ab dem nächsten Schuljahr sollen alle dritten Klassen einen Waldtag bekommen. Dafür sucht die Schule noch einen zweiten Förster, der die Lehrer begleitet.""",
 [("Die Klasse 3b ist im Wald …",["einmal pro Woche.","jeden Tag außer Freitag.","nur im Sommer."],0,"Cada jueves."),
  ("Im Wald lernen die Kinder …",["auch Mathematik.","nur über Tiere.","nur Sport."],0,"Matemáticas con palos y piedras."),
  ("Einige Eltern dachten zuerst, …",["dass die Kinder krank werden.","dass die Kinder nichts lernen.","dass der Wald zu weit ist."],0,"Temían que enfermaran."),
  ("Heute …",["sind die Kinder weniger oft erkältet.","haben viele Kinder Schnupfen.","bleiben die Kinder bei Regen drin."],0,"Lo contrario."),
  ("Die Schule sucht …",["noch einen Förster.","neue Lehrer.","Regenjacken für Kinder."],0,"Un segundo guarda forestal.")]),
T1(17,"Mit 70 zum ersten Mal am Computer","""Helga Peters ist 72 Jahre alt und hat vor zwei Jahren zum ersten Mal einen Computer benutzt. Heute schreibt sie jeden Tag E-Mails an ihre Enkel in Kanada und macht Videoanrufe mit ihrer Schwester in Spanien.

Gelernt hat sie es im „Internet-Café 60 plus“ im Bürgerhaus. Dort helfen Jugendliche älteren Menschen zweimal pro Woche beim Umgang mit Computer, Tablet und Handy. „Die Jungen sind sehr geduldig“, sagt Frau Peters. „Sie erklären alles zehnmal, wenn es sein muss.“

Inzwischen hilft Frau Peters selbst anderen Senioren. „Viele haben Angst, etwas kaputt zu machen“, erzählt sie. „Ich sage dann: Das habe ich am Anfang auch gedacht.“

Das Internet-Café ist kostenlos. Die Computer hat eine Firma aus der Stadt geschenkt. Das einzige Problem: Es gibt nur sechs Computer, aber oft kommen zwanzig Leute. Deshalb bittet das Bürgerhaus um Spenden für weitere Geräte.""",
 [("Frau Peters benutzt den Computer, um …",["mit ihrer Familie im Ausland Kontakt zu haben.","einzukaufen.","für eine Firma im Ausland von zu Hause zu arbeiten."],0,"Escribe a sus nietos y llama a su hermana."),
  ("Die Jugendlichen im Internet-Café …",["erklären alles mit viel Geduld.","verkaufen Computer.","sind Lehrer."],0,"Muy pacientes."),
  ("Heute …",["hilft Frau Peters auch anderen.","hat Frau Peters keine Angst mehr vor Hunden.","arbeitet Frau Peters im Café."],0,"Ayuda a otros mayores."),
  ("Die Computer …",["hat eine Firma geschenkt.","hat das Bürgerhaus gekauft.","bringen die Senioren mit."],0,"Regalo de una empresa."),
  ("Das Bürgerhaus braucht …",["mehr Computer.","mehr Jugendliche.","einen größeren Raum."],0,"Solo hay seis; pide donaciones.")]),
T1(18,"Ein Schwimmbad für alle","""Lange war das alte Hallenbad in Sonnberg geschlossen. Die Stadt hatte kein Geld für die Reparatur. Doch die Bürger wollten nicht aufgeben: Sie gründeten einen Verein, sammelten Spenden und arbeiteten an vielen Wochenenden selbst im Bad.

Nach drei Jahren war es so weit: Im Oktober wurde das Bad wieder eröffnet. Heute arbeiten dort zwei bezahlte Bademeister und viele Freiwillige, zum Beispiel an der Kasse oder im Café.

Besonders wichtig ist das Bad für die Schulen. „Vorher mussten die Kinder für den Schwimmunterricht mit dem Bus in die nächste Stadt fahren. Das hat jedes Mal eine Stunde gedauert“, erzählt Vereinschef Paul Krause.

Der Eintritt ist günstig: Erwachsene zahlen drei Euro, Kinder einen Euro. Am Montag ist das Bad geschlossen, weil an diesem Tag geputzt wird. Im nächsten Jahr will der Verein eine Sauna bauen.""",
 [("Das Bad war geschlossen, weil …",["die Stadt kein Geld hatte.","es zu wenig Besucher gab.","es zu alt war, um es zu reparieren."],0,"No había dinero para la reparación."),
  ("Die Bürger …",["haben bei der Reparatur selbst geholfen.","haben ein neues Bad gebaut.","haben die Stadt vor Gericht verklagt und gewonnen."],0,"Trabajaron los fines de semana."),
  ("Im Bad arbeiten …",["auch Leute ohne Lohn.","nur ausgebildete Bademeister.","Schüler."],0,"Muchos voluntarios."),
  ("Früher hatten die Schulkinder Schwimmunterricht …",["in einer anderen Stadt.","im See.","in einem See in der Nähe."],0,"En la ciudad vecina, una hora en bus."),
  ("Am Montag …",["wird das Bad gereinigt.","ist das Bad nur für Kinder.","ist der Eintritt frei."],0,"Día de limpieza.")]),
T1(19,"Ein Fahrrad für jeden","""In der Werkstatt „Rad & Tat“ in Dortmund stehen über hundert alte Fahrräder. Die Leute haben sie gespendet, weil sie sie nicht mehr brauchen. Jeden Samstag reparieren Freiwillige die Räder – zusammen mit jungen Menschen, die neu in Deutschland sind.

„Viele Geflüchtete haben kein Geld für ein Busticket“, sagt Organisator Karim Haddad. „Mit dem Fahrrad können sie zum Deutschkurs oder zur Arbeit fahren.“ Wer ein Rad möchte, muss bei der Reparatur mithelfen. So lernt er gleichzeitig, wie man es selbst repariert.

Auch Deutsch lernen die Teilnehmer in der Werkstatt. „Schraube, Reifen, Kette – diese Wörter vergisst hier niemand“, lacht Haddad.

Bis heute hat der Verein über 600 Fahrräder verschenkt. Jetzt sucht er dringend einen größeren Raum, denn die alte Garage ist zu klein. Außerdem braucht er Helfer, die Erfahrung mit Elektrorädern haben.""",
 [("Die Fahrräder in der Werkstatt …",["haben Leute geschenkt.","hat der Verein gekauft.","sind neu."],0,"Donadas."),
  ("Herr Haddad sagt, die Räder helfen, …",["zum Kurs oder zur Arbeit zu kommen.","mehr Sport zu machen und gesund zu bleiben.","Geld zu verdienen."],0,"Para ir al curso o al trabajo."),
  ("Wer ein Fahrrad bekommen möchte, …",["muss bei der Reparatur helfen.","muss vorher zehn Euro bezahlen.","muss Deutsch sprechen."],0,"Tiene que ayudar a repararla."),
  ("In der Werkstatt lernen die Teilnehmer auch …",["neue deutsche Wörter.","Auto fahren.","einfache Gerichte kochen."],0,"Tornillo, rueda, cadena…"),
  ("Der Verein braucht …",["einen größeren Ort.","mehr alte Fahrräder.","Geld für Tickets."],0,"Un local más grande y expertos en e-bikes.")]),
T1(20,"Briefe gegen die Einsamkeit","""Wann haben Sie den letzten Brief mit der Hand geschrieben? Für die Schüler der Gesamtschule Lindenhof ist das kein Problem: Jede Woche schreiben sie Briefe an Bewohner des Altenheims „Abendrot“.

Das Projekt begann während einer Grippewelle, als im Altenheim keine Besucher erlaubt waren. „Viele alte Menschen waren damals sehr einsam“, erzählt die Deutschlehrerin Sabine Kurz. Ihre Schüler schrieben die ersten Briefe als Hausaufgabe. Die Senioren antworteten – und so entstanden richtige Brieffreundschaften.

Heute schreiben 45 Schüler regelmäßig. Sie erzählen von der Schule, ihren Hobbys und ihren Familien. Die Senioren berichten von ihrer Kindheit und geben manchmal Tipps für die Liebe.

Einmal im Jahr treffen sich alle zu einem großen Fest im Altenheim. „Das ist immer sehr emotional“, sagt Frau Kurz. „Manche haben sich ein Jahr lang geschrieben und sehen sich zum ersten Mal.“""",
 [("Die Schüler schreiben Briefe an …",["ältere Menschen in einem Heim.","Schüler in anderen Ländern.","ihre Großeltern."],0,"A residentes del asilo."),
  ("Das Projekt begann, als …",["man im Altenheim niemanden besuchen durfte.","die Schule einen Wettbewerb für die besten Briefe machte.","die Senioren um Briefe baten."],0,"Durante una ola de gripe sin visitas."),
  ("Die ersten Briefe …",["waren eine Aufgabe für die Schule.","haben die Senioren geschrieben.","waren E-Mails."],0,"Como deberes."),
  ("Die Senioren schreiben über …",["ihre Kindheit.","das Essen im Heim.","Politik."],0,"Su infancia y consejos de amor."),
  ("Beim Fest …",["treffen sich manche zum ersten Mal.","bekommen die Schüler Noten für die Briefe.","schreiben alle Briefe."],0,"Se ven por primera vez.")]),
]

# Teil 2: Wegweiser. Opciones [planta, planta, "anderes Stockwerk"]; la posición correcta varía a mano (A2 no se baraja).
AS="anderes Stockwerk"
PRACTICAS+=[
T2(1,"im Rathaus","""Rathaus Neustadt · Wegweiser

3. OG   Standesamt (Heiraten, Geburten) · Fundbüro
2. OG   Bauamt · Umweltamt · Abfallberatung
1. OG   Bürgerbüro (Pass, Personalausweis, Anmeldung) · Kfz-Zulassung
EG      Information · Kasse · Stadtbibliothek (Kinder)
UG      Archiv · Toiletten""",
 [("Sie sind umgezogen und möchten Ihre neue Adresse melden.",["1. OG","2. OG",AS],0,"Anmeldung en el Bürgerbüro, 1.ª planta."),
  ("Sie haben im Bus Ihren Schirm vergessen.",["2. OG","EG",AS],2,"Fundbüro está en la 3.ª planta."),
  ("Sie möchten wissen, wie man Müll richtig trennt.",["2. OG","3. OG",AS],0,"Abfallberatung, 2.ª."),
  ("Sie möchten Ihr neues Auto anmelden.",["EG","1. OG",AS],1,"Kfz-Zulassung, 1.ª."),
  ("Sie möchten mit Ihrem Kind Bücher ausleihen.",["UG","3. OG",AS],2,"La biblioteca infantil está en la planta baja.")]),
T2(2,"in einem Krankenhaus","""Klinikum Am Park · Wegweiser

4. OG   Kinderklinik · Geburtsstation
3. OG   Innere Medizin · Herz
2. OG   Chirurgie · Orthopädie (Knochen, Gelenke)
1. OG   Augenklinik · Hals-Nasen-Ohren
EG      Anmeldung · Notaufnahme · Cafeteria · Kiosk
UG      Röntgen · Labor""",
 [("Ihre Schwester hat ein Baby bekommen. Sie möchten sie besuchen.",["3. OG","4. OG",AS],1,"Geburtsstation, 4.ª."),
  ("Ihr Knie tut nach dem Fußball weh.",["2. OG","1. OG",AS],0,"Orthopädie, 2.ª."),
  ("Sie möchten eine Zeitung kaufen.",["EG","UG",AS],0,"Kiosk en planta baja."),
  ("Der Arzt schickt Sie zum Röntgen.",["EG","2. OG",AS],2,"Röntgen está en el sótano (UG)."),
  ("Sie haben seit Wochen Ohrenschmerzen.",["3. OG","1. OG",AS],1,"Hals-Nasen-Ohren, 1.ª.")]),
T2(3,"in einer Volkshochschule","""Volkshochschule Mitte · Raumplan

3. OG   Sprachen: Englisch, Spanisch, Italienisch · Deutsch als Fremdsprache
2. OG   Computer- und Bürokurse · Bewerbungstraining
1. OG   Kunst und Musik: Malen, Töpfern, Gitarre
EG      Anmeldung · Kasse · Cafeteria
UG      Küche (Kochkurse) · Gymnastikraum (Yoga, Rückenkurs)""",
 [("Sie möchten Ihre Bewerbung verbessern.",["2. OG","3. OG",AS],0,"Bewerbungstraining, 2.ª."),
  ("Sie möchten einen Yogakurs machen.",["1. OG","EG",AS],2,"Gymnastikraum en el UG."),
  ("Sie möchten den Kurs bezahlen.",["EG","2. OG",AS],0,"Kasse, planta baja."),
  ("Sie möchten Töpfern lernen.",["3. OG","1. OG",AS],1,"Kunst, 1.ª."),
  ("Sie möchten Ihr Deutsch verbessern.",["2. OG","3. OG",AS],1,"Deutsch als Fremdsprache, 3.ª.")]),
T2(4,"in einem Möbelhaus","""Möbel Krone · Wegweiser

3. OG   Schlafzimmer · Betten · Matratzen · Kinderzimmer
2. OG   Wohnzimmer · Sofas · Teppiche · Lampen
1. OG   Küchen · Esszimmer · Geschirr und Gläser
EG      Kasse · Lieferservice · Restaurant · Kinderspielecke
UG      Garten- und Balkonmöbel · Lager (Abholung)""",
 [("Sie suchen einen neuen Teppich für das Wohnzimmer.",["2. OG","3. OG",AS],0,"Teppiche, 2.ª."),
  ("Sie möchten Stühle für Ihren Balkon.",["1. OG","EG",AS],2,"Balkonmöbel en el UG."),
  ("Ihr Kind braucht ein neues Bett.",["2. OG","3. OG",AS],1,"Kinderzimmer, 3.ª."),
  ("Sie möchten, dass man Ihnen das Sofa nach Hause bringt.",["EG","2. OG",AS],0,"Lieferservice, planta baja. La 2.ª es donde están los sofás: trampa."),
  ("Sie brauchen neue Teller.",["1. OG","UG",AS],0,"Geschirr, 1.ª.")]),
T2(5,"in einer Universität","""Universität · Hauptgebäude

4. OG   Institut für Sprachen · Sprachenzentrum
3. OG   Institut für Geschichte · Seminarräume 301–320
2. OG   Studienberatung · Prüfungsamt
1. OG   Bibliothek · Lesesaal · Kopierer
EG      Information · Mensa · Studentenwerk (Wohnheime, BAföG)
UG      Garderobe · Schließfächer · Fahrradkeller""",
 [("Sie möchten wissen, welches Fach Sie studieren sollen.",["2. OG","3. OG",AS],0,"Studienberatung, 2.ª."),
  ("Sie suchen ein Zimmer im Wohnheim.",["1. OG","4. OG",AS],2,"Studentenwerk, planta baja."),
  ("Sie möchten Ihre Tasche einschließen.",["UG","EG",AS],0,"Schließfächer, UG."),
  ("Ihr Seminar ist in Raum 312.",["4. OG","3. OG",AS],1,"Seminarräume 301–320, 3.ª."),
  ("Sie möchten ein paar Seiten kopieren.",["2. OG","EG",AS],2,"Kopierer en la 1.ª.")]),
T2(6,"in einem Sportgeschäft","""SportWelt · Wegweiser

3. OG   Wintersport: Ski, Snowboard, Schlitten · Skiservice
2. OG   Fahrräder · Fahrradzubehör · Fahrradwerkstatt
1. OG   Laufschuhe · Fitness · Yoga · Schwimmen
EG      Fußball · Tennis · Kasse · Kundenservice
UG      Camping · Wandern · Kletterwand""",
 [("Sie möchten einen neuen Badeanzug kaufen.",["1. OG","EG",AS],0,"Schwimmen, 1.ª."),
  ("Ihr Fahrrad hat einen Platten.",["UG","2. OG",AS],1,"Fahrradwerkstatt, 2.ª."),
  ("Sie möchten ein Zelt kaufen.",["3. OG","EG",AS],2,"Camping en el UG."),
  ("Sie möchten Ihre Ski vor dem Urlaub prüfen lassen.",["3. OG","2. OG",AS],0,"Skiservice, 3.ª."),
  ("Sie möchten Schuhe umtauschen, die zu klein sind.",["EG","1. OG",AS],0,"Kundenservice, planta baja. La 1.ª es donde se venden: trampa.")]),
T2(7,"in einem Einkaufszentrum","""Einkaufszentrum Rheinpark

2. OG   Kino · Restaurants · Fitnessstudio
1. OG   Mode für Damen und Herren · Schuhe · Optiker
EG      Supermarkt · Bäckerei · Apotheke · Post
UG      Parkhaus · Autowäsche · Toiletten""",
 [("Sie brauchen eine neue Brille.",["1. OG","EG",AS],0,"Optiker, 1.ª."),
  ("Sie möchten ein Paket abschicken.",["2. OG","EG",AS],1,"Post, planta baja."),
  ("Sie möchten Ihr Auto waschen lassen.",["EG","2. OG",AS],2,"Autowäsche, UG."),
  ("Sie möchten nach dem Einkaufen einen Film sehen.",["2. OG","1. OG",AS],0,"Kino, 2.ª."),
  ("Sie brauchen Medikamente gegen Husten.",["UG","1. OG",AS],2,"Apotheke, planta baja.")]),
T2(8,"in einem Hotel","""Hotel Bergblick · Hausplan

5. OG   Wellness: Sauna, Massage · Dachterrasse
4. OG–2. OG   Gästezimmer
1. OG   Konferenzräume · Business-Center (Drucker, Computer)
EG      Rezeption · Restaurant · Bar · Gepäckraum
UG      Schwimmbad · Fitnessraum · Garage""",
 [("Sie möchten vor dem Frühstück schwimmen.",["UG","5. OG",AS],0,"Schwimmbad, UG."),
  ("Sie müssen Ihre Flugtickets ausdrucken.",["EG","1. OG",AS],1,"Business-Center, 1.ª."),
  ("Sie möchten nach dem Check-out Ihren Koffer abgeben.",["EG","UG",AS],0,"Gepäckraum, planta baja."),
  ("Sie möchten eine Massage.",["1. OG","UG",AS],2,"Wellness, 5.ª."),
  ("Sie haben eine Besprechung mit Kollegen.",["1. OG","5. OG",AS],0,"Konferenzräume, 1.ª.")]),
T2(9,"in einem Bürgerhaus","""Bürgerhaus Süd · Angebote

3. OG   Seniorentreff · Spielenachmittag · Internet-Café 60 plus
2. OG   Beratung: Mieterberatung · Schuldnerberatung · Migrationsberatung
1. OG   Jugendzentrum · Musikraum · Tischtennis
EG      Café · Saal für Feiern (Vermietung) · Information
UG      Fahrradwerkstatt · Kleiderkammer""",
 [("Sie haben Probleme mit Ihrem Vermieter.",["2. OG","3. OG",AS],0,"Mieterberatung, 2.ª."),
  ("Sie möchten Ihren Geburtstag im Bürgerhaus feiern.",["EG","1. OG",AS],0,"Saal für Feiern, planta baja."),
  ("Ihr Sohn (15) möchte Tischtennis spielen.",["3. OG","EG",AS],2,"Jugendzentrum, 1.ª."),
  ("Sie brauchen warme Kleidung für den Winter, haben aber wenig Geld.",["UG","2. OG",AS],0,"Kleiderkammer, UG."),
  ("Ihre Oma möchte lernen, wie man E-Mails schreibt.",["1. OG","3. OG",AS],1,"Internet-Café 60 plus, 3.ª.")]),
T2(10,"in einer Bibliothek","""Stadtbibliothek · Wegweiser

3. OG   Sachbücher · Lernplätze · Gruppenräume
2. OG   Romane · Krimis · Bücher in anderen Sprachen
1. OG   Kinder- und Jugendbibliothek · Spiele
EG      Ausleihe und Rückgabe · Zeitungen und Zeitschriften · Café
UG      Filme · Musik-CDs · Hörbücher""",
 [("Sie möchten ein Buch auf Türkisch lesen.",["2. OG","3. OG",AS],0,"Bücher in anderen Sprachen, 2.ª."),
  ("Sie möchten mit Ihrer Lerngruppe in Ruhe arbeiten.",["1. OG","3. OG",AS],1,"Gruppenräume, 3.ª."),
  ("Sie möchten ein Hörbuch für die Autofahrt.",["EG","2. OG",AS],2,"Hörbücher, UG."),
  ("Sie möchten Bücher zurückgeben.",["EG","UG",AS],0,"Rückgabe, planta baja."),
  ("Ihre Tochter (8) sucht ein Spiel.",["UG","1. OG",AS],1,"Spiele, 1.ª.")]),
T2(11,"in einem Kaufhaus","""Kaufhaus Merkur · Wegweiser

4. OG   Elektro: Handys, Computer, Fernseher · Reparaturannahme
3. OG   Haushalt · Küche · Bettwäsche
2. OG   Kinder: Mode, Spielwaren · Babyausstattung
1. OG   Damenmode · Herrenmode · Änderungsschneiderei
EG      Parfüm · Uhren · Taschen · Kundendienst
UG      Lebensmittel · Feinkost · Getränke""",
 [("Ihre Hose ist zu lang und muss kürzer gemacht werden.",["1. OG","EG",AS],0,"Änderungsschneiderei, 1.ª."),
  ("Sie brauchen einen Kinderwagen.",["3. OG","2. OG",AS],1,"Babyausstattung, 2.ª."),
  ("Ihr Laptop ist kaputt.",["EG","3. OG",AS],2,"Reparaturannahme, 4.ª."),
  ("Sie möchten ein Parfüm für Ihre Mutter.",["EG","UG",AS],0,"Parfüm, planta baja."),
  ("Sie suchen italienischen Käse.",["UG","3. OG",AS],0,"Feinkost, UG.")]),
T2(12,"in einem Ärztehaus","""Ärztehaus am Bahnhof

4. OG   Dr. Sommer – Zahnärztin
3. OG   Dr. Yilmaz – Kinderarzt · Physiotherapie
2. OG   Dr. Brandt – Hausarzt · Labor
1. OG   Dr. Weiß – Augenärztin · Dr. Roth – Hautarzt
EG      Apotheke · Sanitätshaus (Rollstühle, Krücken)""",
 [("Ihre Tochter hat Fieber.",["3. OG","2. OG",AS],0,"Kinderarzt, 3.ª."),
  ("Sie haben einen Ausschlag auf der Haut.",["1. OG","4. OG",AS],0,"Hautarzt, 1.ª."),
  ("Nach einem Unfall brauchen Sie Krücken.",["2. OG","3. OG",AS],2,"Sanitätshaus, planta baja."),
  ("Ein Zahn tut weh.",["1. OG","4. OG",AS],1,"Zahnärztin, 4.ª."),
  ("Ihr Rücken tut weh. Der Arzt hat Ihnen Massagen verschrieben.",["3. OG","EG",AS],0,"Physiotherapie, 3.ª.")]),
T2(13,"in einem Museum","""Stadtmuseum · Plan

3. OG   Moderne Kunst · Fotografie
2. OG   Geschichte der Stadt: Mittelalter bis heute
1. OG   Naturkunde: Tiere, Pflanzen, Steine · Kinderwerkstatt
EG      Kasse · Museumsshop · Garderobe · Café
UG      Sonderausstellung „Spielzeug aus 100 Jahren“ · Toiletten""",
 [("Sie möchten Ihren Mantel abgeben.",["EG","UG",AS],0,"Garderobe, planta baja."),
  ("Sie möchten alte Puppen und Eisenbahnen sehen.",["1. OG","UG",AS],1,"La exposición de juguetes está en el UG."),
  ("Sie interessieren sich für Fotos.",["2. OG","EG",AS],2,"Fotografie, 3.ª."),
  ("Ihre Kinder möchten selbst etwas basteln.",["1. OG","3. OG",AS],0,"Kinderwerkstatt, 1.ª."),
  ("Sie möchten wissen, wie die Stadt früher aussah.",["2. OG","1. OG",AS],0,"Geschichte der Stadt, 2.ª.")]),
T2(14,"in einem Baumarkt","""Baumarkt Profi · Wegweiser

2. OG   Bad und Sanitär · Fliesen · Küchen
1. OG   Farben und Tapeten · Bodenbeläge · Lampen
EG      Werkzeug · Schrauben · Holzzuschnitt · Kasse · Infotheke
Außen   Gartencenter: Pflanzen, Erde, Grillgeräte""",
 [("Sie möchten Ihr Schlafzimmer neu streichen.",["1. OG","2. OG",AS],0,"Farben, 1.ª."),
  ("Sie brauchen ein Brett, das man Ihnen auf die richtige Länge schneidet.",["2. OG","EG",AS],1,"Holzzuschnitt, planta baja."),
  ("Sie möchten Blumen für Ihren Balkon.",["EG","1. OG",AS],2,"Gartencenter fuera."),
  ("Ihre Dusche tropft. Sie brauchen ein neues Teil.",["2. OG","1. OG",AS],0,"Sanitär, 2.ª."),
  ("Sie suchen eine neue Lampe für den Flur.",["EG","1. OG",AS],1,"Lampen, 1.ª.")]),
T2(15,"in einem Bahnhof","""Hauptbahnhof · Übersicht

1. OG   Reisezentrum (Fahrkarten, Beratung) · Lounge · Fundbüro
EG      Gleise 1–12 · Information · Bäckerei · Blumen · Apotheke
UG      U-Bahn · S-Bahn · Schließfächer · Toiletten · Supermarkt""",
 [("Sie möchten eine Fahrkarte am Schalter kaufen.",["1. OG","EG",AS],0,"Reisezentrum, 1.ª."),
  ("Sie möchten Ihren Koffer für ein paar Stunden einschließen.",["EG","UG",AS],1,"Schließfächer, UG."),
  ("Sie haben im Zug Ihre Jacke vergessen.",["EG","1. OG",AS],1,"Fundbüro, 1.ª."),
  ("Sie möchten Blumen für Ihre Gastgeberin kaufen.",["EG","UG",AS],0,"Blumen, planta baja."),
  ("Sie möchten mit der U-Bahn weiterfahren.",["1. OG","EG",AS],2,"U-Bahn, UG.")]),
T2(16,"in einem Jobcenter","""Agentur für Arbeit · Wegweiser

3. OG   Berufsberatung für Jugendliche · Ausbildung
2. OG   Arbeitsvermittlung · Bewerbungshilfe · Computerplätze
1. OG   Geldleistungen · Anträge
EG      Empfang · Wartebereich · Kinderecke""",
 [("Sie möchten Geld beantragen, weil Sie keine Arbeit haben.",["1. OG","2. OG",AS],0,"Geldleistungen y Anträge, 1.ª."),
  ("Ihre Tochter sucht einen Ausbildungsplatz.",["2. OG","3. OG",AS],1,"Ausbildung, 3.ª."),
  ("Sie möchten im Internet Stellenanzeigen suchen.",["2. OG","EG",AS],0,"Computerplätze, 2.ª."),
  ("Sie haben einen Termin und möchten sich melden.",["1. OG","EG",AS],1,"Empfang, planta baja."),
  ("Sie möchten einen Deutschkurs machen.",["3. OG","2. OG",AS],2,"No aparece en el plano.")]),
T2(17,"in einem Zoo","""Tierpark Waldhausen · Bereiche

Nord   Afrika: Löwen, Giraffen, Zebras · Restaurant „Savanne“
Ost    Aquarium · Pinguine · Robben
Süd    Streichelzoo · Spielplatz · Ponyreiten
West   Haupteingang · Kasse · Souvenirladen · Toiletten""",
 [("Ihre Kinder möchten Ziegen streicheln.",["Süd","Ost","anderer Bereich"],0,"Streichelzoo, sur."),
  ("Sie möchten die Fütterung der Robben sehen.",["Nord","Ost","anderer Bereich"],1,"Robben, este."),
  ("Sie möchten zu Mittag essen.",["Nord","West","anderer Bereich"],0,"Restaurant, norte."),
  ("Sie möchten ein Andenken kaufen.",["Süd","West","anderer Bereich"],1,"Souvenirladen, oeste."),
  ("Sie möchten Affen sehen.",["Nord","Süd","anderer Bereich"],2,"No hay monos en el plano.")],wo="In welchen Bereich gehen Sie?"),
T2(18,"in einem Bürogebäude","""Haus der Wirtschaft

5. OG   Steuerberatung Klar & Partner
4. OG   Rechtsanwälte Berger & Lang
3. OG   Übersetzungsbüro Lingua · Sprachschule
2. OG   Versicherung Sicher AG
1. OG   Reisebüro Fernweh · Fotostudio
EG      Bank · Café""",
 [("Sie brauchen Passfotos.",["1. OG","EG",AS],0,"Fotostudio, 1.ª."),
  ("Ihr Zeugnis muss ins Deutsche übersetzt werden.",["4. OG","3. OG",AS],1,"Übersetzungsbüro, 3.ª."),
  ("Sie möchten eine Hausratversicherung abschließen.",["5. OG","2. OG",AS],1,"Versicherung, 2.ª."),
  ("Sie möchten einen Urlaub buchen.",["1. OG","3. OG",AS],0,"Reisebüro, 1.ª."),
  ("Sie brauchen einen Arzt.",["EG","4. OG",AS],2,"No hay médico.")]),
T2(19,"in einem Schwimmbad","""Freizeitbad Aquaria

2. OG   Sauna · Dampfbad · Ruheraum (ab 16 Jahren)
1. OG   Sportbecken (25 m) · Sprungturm · Schwimmkurse
EG      Kasse · Umkleiden · Erlebnisbecken mit Rutsche · Kinderbecken
UG      Fitnessraum · Massage · Kiosk""",
 [("Sie möchten 1000 Meter schwimmen.",["1. OG","EG",AS],0,"Sportbecken, 1.ª."),
  ("Ihr Sohn (4) möchte im Wasser spielen.",["1. OG","EG",AS],1,"Kinderbecken, planta baja."),
  ("Sie möchten nach dem Schwimmen etwas trinken.",["UG","2. OG",AS],0,"Kiosk, UG."),
  ("Sie möchten in die Sauna.",["UG","1. OG",AS],2,"Sauna, 2.ª."),
  ("Sie möchten sich umziehen.",["EG","2. OG",AS],0,"Umkleiden, planta baja.")]),
T2(20,"in einer Messe","""Messe „Gesund leben“ · Hallenplan

Halle 1   Ernährung: Bio-Lebensmittel, Kochvorführungen
Halle 2   Sport und Bewegung · Fahrräder · Laufschuhe
Halle 3   Wohnen: gesunde Möbel, Betten, Pflanzen
Halle 4   Vorträge · Kinderbetreuung · Erste Hilfe""",
 [("Sie möchten einen Vortrag über Schlaf hören.",["Halle 4","Halle 3","andere Halle"],0,"Vorträge, sala 4."),
  ("Sie möchten sehen, wie ein Koch gesund kocht.",["Halle 2","Halle 1","andere Halle"],1,"Kochvorführungen, sala 1."),
  ("Sie suchen eine neue Matratze.",["Halle 3","Halle 4","andere Halle"],0,"Betten, sala 3."),
  ("Ihre Kinder sollen betreut werden, während Sie die Messe besuchen.",["Halle 1","Halle 2","andere Halle"],2,"Kinderbetreuung, sala 4."),
  ("Sie möchten neue Laufschuhe testen.",["Halle 2","Halle 3","andere Halle"],0,"Laufschuhe, sala 2.")],wo="In welche Halle gehen Sie?"),
]

# Teil 3: un correo, 5 preguntas a/b/c (se barajan).
def M(de,a,betreff,cuerpo): return "Von: %s · An: %s · Betreff: %s\n\n%s"%(de,a,betreff,cuerpo.strip())
PRACTICAS+=[
T3(1,M("lena.krause@web.de","tom.becker@gmx.de","Umzug","""Lieber Tom,

endlich habe ich eine neue Wohnung gefunden! Sie liegt in der Südstadt, nur zehn Minuten zu Fuß vom Bahnhof. Sie hat zwei Zimmer und einen kleinen Balkon. Die Miete ist etwas höher als jetzt, aber dafür brauche ich kein Auto mehr.

Ich ziehe am Samstag, dem 14., um. Kannst du mir helfen? Mein Bruder hat einen Transporter, aber er kann erst ab 11 Uhr. Wir fangen also um elf an. Die schweren Sachen, also den Schrank und die Waschmaschine, tragen zum Glück Leute von einer Firma.

Zum Mittagessen bestelle ich Pizza für alle. Und am Abend lade ich alle Helfer ins Restaurant ein.

Kannst du vielleicht auch deine Bohrmaschine mitbringen? Ich muss ein paar Lampen aufhängen.

Sag mir bitte bis Mittwoch Bescheid.

Liebe Grüße
Lena"""),
 [("Die neue Wohnung …",["ist nah am Bahnhof.","ist billiger als die alte.","hat einen Garten."],0,"Diez minutos a pie de la estación. Es más cara."),
  ("Lena braucht kein Auto mehr, weil …",["sie alles zu Fuß erreichen kann.","ihr Bruder eines hat und es ihr oft leiht.","sie keinen Führerschein hat."],0,"Por la ubicación; deducido de «dafür brauche ich kein Auto mehr»."),
  ("Der Umzug beginnt um elf Uhr, weil …",["Lenas Bruder vorher keine Zeit hat.","die Firma erst dann kommt.","Tom morgens arbeitet."],0,"El hermano no puede antes de las 11."),
  ("Den Schrank …",["trägt eine Firma.","trägt Tom.","nimmt Lena nicht mit."],0,"Lo llevan los de una empresa."),
  ("Tom soll …",["eine Bohrmaschine mitbringen.","Pizza bestellen.","einen Transporter leihen."],0,"Para colgar lámparas.")]),
T3(2,M("p.schmidt@sprachschule-lingua.de","ana.morales@mail.de","Ihr Deutschkurs","""Liebe Frau Morales,

vielen Dank für Ihre Anmeldung zum Kurs Deutsch A2. Leider ist der Abendkurs am Dienstag und Donnerstag schon voll. Wir können Ihnen zwei andere Möglichkeiten anbieten:

Es gibt noch Plätze im Vormittagskurs von Montag bis Freitag, 9 bis 12 Uhr. Dieser Kurs dauert nur sechs Wochen, weil man jeden Tag lernt. Oder Sie warten auf den nächsten Abendkurs. Er beginnt im Oktober.

Die Kursgebühr ist für beide Kurse gleich: 320 Euro inklusive Buch. Wenn Sie sich bis zum 20. August anmelden, bekommen Sie zehn Prozent Rabatt.

Bitte bringen Sie zum ersten Kurstag Ihr Zertifikat A1 mit. Wenn Sie kein Zertifikat haben, machen wir vorher einen kurzen Test.

Mit freundlichen Grüßen
Petra Schmidt
Sprachschule Lingua"""),
 [("Frau Morales kann nicht in den Abendkurs, weil …",["es keine Plätze mehr gibt.","der Kurs zu teuer ist.","sie abends in einem Restaurant arbeitet."],0,"Está lleno."),
  ("Der Vormittagskurs …",["ist kürzer, weil er jeden Tag stattfindet.","kostet weniger.","beginnt schon Anfang Oktober um acht Uhr."],0,"Seis semanas porque es diario."),
  ("Im Preis ist … enthalten.",["das Buch","eine Prüfung","das Mittagessen"],0,"«inklusive Buch»."),
  ("Einen Rabatt bekommt man, wenn …",["man sich früh anmeldet.","man zwei Kurse macht.","man ein Zertifikat hat."],0,"Hasta el 20 de agosto."),
  ("Ohne Zertifikat A1 …",["muss man einen kleinen Test machen.","kann man nicht teilnehmen.","bezahlt man für den Kurs mehr Geld."],0,"Hacen un test antes.")]),
T3(3,M("oma.helga@t-online.de","jonas.weber@gmx.de","Dein Besuch","""Lieber Jonas,

ich freue mich so, dass du mich in den Herbstferien besuchst! Opa und ich haben schon viel geplant.

Du kommst ja mit dem Zug am Montag um 15.20 Uhr an. Opa holt dich am Bahnhof ab. Er wartet am Ausgang neben der Bäckerei, nicht am Gleis, weil er nicht so gut Treppen steigen kann.

Am Dienstag fahren wir zusammen in den Freizeitpark. Nimm bitte deine Regenjacke mit, das Wetter soll nicht so gut werden. Am Mittwoch möchte Opa mit dir angeln gehen. Er hat schon eine Angel für dich gekauft!

Dein Zimmer ist das alte Zimmer von deiner Mama. Wir haben ein neues Bett hineingestellt. Handtücher und Bettwäsche brauchst du nicht mitzubringen.

Ruf mich bitte an, wenn du im Zug sitzt.

Viele liebe Grüße und bis bald
Deine Oma"""),
 [("Opa wartet …",["am Ausgang.","am Gleis.","im Auto."],0,"Junto a la panadería, porque le cuestan las escaleras."),
  ("Am Dienstag …",["fahren sie in einen Freizeitpark.","gehen sie angeln.","holt Opa Jonas ab."],0,"Parque de atracciones."),
  ("Jonas soll eine Regenjacke mitnehmen, weil …",["das Wetter schlecht wird.","er angeln geht.","es am Abend im Park kalt ist."],0,"«das Wetter soll nicht so gut werden»."),
  ("Die Angel …",["hat Opa gekauft.","soll Jonas mitbringen.","gehört Mama."],0,"Ya la ha comprado."),
  ("Jonas muss … nicht mitbringen.",["Handtücher","eine Regenjacke","sein Handy"],0,"Toallas y ropa de cama no.")]),
T3(4,M("info@fitnessstudio-aktiv.de","m.yilmaz@web.de","Ihre Mitgliedschaft","""Sehr geehrter Herr Yilmaz,

vielen Dank für Ihre E-Mail. Sie möchten Ihre Mitgliedschaft kündigen, weil Sie umziehen. Das verstehen wir natürlich.

Ihr Vertrag läuft bis zum 31. Dezember. Normalerweise kann man nicht vorher kündigen. Bei einem Umzug in eine andere Stadt machen wir aber eine Ausnahme. Bitte schicken Sie uns dafür eine Kopie Ihrer neuen Meldebescheinigung. Dann endet Ihr Vertrag am Ende des Monats, in dem Sie umziehen.

Übrigens: Wir haben auch ein Studio in Hannover, Ihrer neuen Stadt. Wenn Sie möchten, können Sie dort ohne Anmeldegebühr weiter trainieren. Ihr Preis bleibt dann gleich.

Ihre Schlüsselkarte geben Sie bitte an der Rezeption ab. Dann bekommen Sie Ihre 20 Euro Pfand zurück.

Mit freundlichen Grüßen
Ihr Team vom Fitnessstudio Aktiv"""),
 [("Herr Yilmaz möchte kündigen, weil …",["er in eine andere Stadt zieht.","ihm der Vertrag zu teuer ist.","er krank ist."],0,"Se muda a Hannover."),
  ("Er kann früher kündigen, wenn …",["er eine Kopie der Meldebescheinigung schickt.","er für die Kündigung eine Gebühr von 50 Euro bezahlt.","er bis Dezember wartet."],0,"Es la excepción por mudanza."),
  ("In Hannover kann Herr Yilmaz …",["ohne zusätzliche Kosten weitertrainieren.","billiger trainieren.","nur mit einer neuen Anmeldung und Gebühr trainieren."],0,"Sin cuota de alta, mismo precio."),
  ("Die Schlüsselkarte …",["soll er an der Rezeption abgeben.","darf er behalten.","muss er per Post schicken."],0,"En recepción."),
  ("Die 20 Euro …",["bekommt er zurück.","muss er bezahlen.","sind die Kündigungsgebühr."],0,"Fianza (Pfand) devuelta.")]),
T3(5,M("katrin.lorenz@firma-nord.de","alle@firma-nord.de","Sommerfest","""Liebe Kolleginnen und Kollegen,

unser Sommerfest ist dieses Jahr am Freitag, dem 7. Juli. Wir feiern nicht wie letztes Jahr in der Kantine, sondern im Garten des Restaurants „Seeblick“ direkt am See.

Wir fahren um 15 Uhr mit einem Bus von der Firma ab. Wer mit dem Fahrrad kommen möchte, kann das gern machen – es gibt einen guten Radweg am Fluss entlang. Zurück fährt der Bus um 22 Uhr.

Partner und Kinder sind herzlich eingeladen. Für die Kinder gibt es einen Zauberer und eine Hüpfburg. Bitte sagt mir bis zum 25. Juni, wie viele Personen ihr mitbringt.

Essen und Getränke bezahlt die Firma. Wer vegetarisch isst, schreibt es bitte in die Liste neben der Kaffeemaschine.

Und wer Lust hat: Wir suchen noch Leute für eine kleine Band. Meldet euch bei Herrn Kraus aus der IT.

Viele Grüße
Katrin"""),
 [("Das Fest ist dieses Jahr …",["in einem Restaurant am See.","in der Kantine.","im Garten der Firma."],0,"Restaurante Seeblick."),
  ("Wer nicht mit dem Bus fahren möchte, …",["kann mit dem Fahrrad kommen.","muss selbst ein Taxi bezahlen.","kann nicht mitkommen."],0,"Hay carril bici."),
  ("Für Kinder gibt es …",["einen Zauberer.","ein eigenes Essen.","einen Bus."],0,"Mago y castillo hinchable."),
  ("Wer kein Fleisch isst, …",["schreibt das auf eine Liste.","schreibt Katrin eine E-Mail.","bringt eigenes Essen mit."],0,"Lista junto a la cafetera."),
  ("Herr Kraus …",["sucht Musiker.","organisiert das Essen.","fährt den Bus."],0,"Para la banda.")]),
T3(6,M("j.hoffmann@praxis-hoffmann.de","s.costa@gmx.de","Ihr Termin","""Sehr geehrte Frau Costa,

leider müssen wir Ihren Termin am Donnerstag, dem 12. März, um 10 Uhr absagen. Dr. Hoffmann ist an diesem Tag auf einer Fortbildung.

Wir können Ihnen folgende neue Termine anbieten: Montag, 16. März, um 8.30 Uhr oder Mittwoch, 18. März, um 14 Uhr. Bitte rufen Sie uns an oder antworten Sie auf diese E-Mail.

Wenn Ihre Beschwerden schlimmer werden, können Sie natürlich auch ohne Termin in die offene Sprechstunde kommen. Sie ist jeden Morgen von 8 bis 9 Uhr. Dort müssen Sie aber manchmal lange warten.

Bitte denken Sie daran, Ihre Versichertenkarte und die Ergebnisse vom Labor mitzubringen. Nüchtern müssen Sie dieses Mal nicht kommen.

Mit freundlichen Grüßen
Julia Hoffmann
Praxis Dr. Hoffmann"""),
 [("Der Termin fällt aus, weil …",["der Arzt nicht in der Praxis ist.","Frau Costa krank ist.","die Praxis renoviert wird."],0,"Está en un curso (Fortbildung)."),
  ("Frau Costa soll …",["einen der neuen Termine wählen.","am Montag einfach kommen.","einen anderen Arzt suchen."],0,"Elegir llamando o respondiendo."),
  ("Ohne Termin …",["kann man morgens in die Praxis kommen.","wird man nicht behandelt.","kommt man immer sofort beim Arzt dran."],0,"Consulta abierta de 8 a 9."),
  ("Frau Costa muss … mitbringen.",["die Laborergebnisse","ein Foto und den Ausweis","ihr Frühstück"],0,"Tarjeta y resultados."),
  ("Dieses Mal …",["darf Frau Costa vorher essen.","muss Frau Costa nüchtern sein.","muss Frau Costa Blut abgeben."],0,"No hace falta ir en ayunas.")]),
T3(7,M("mia.berger@gmx.de","sara.klein@web.de","Wochenende","""Liebe Sara,

wie geht es dir? Ich habe eine tolle Idee für das Wochenende: Wollen wir zusammen nach Hamburg fahren? Meine Cousine wohnt dort und ist am Wochenende verreist. Wir können in ihrer Wohnung schlafen – das kostet also nichts!

Ich möchte gern am Samstag früh mit dem Zug fahren. Mit dem Wochenendticket kostet die Fahrt nur 15 Euro pro Person. Am Samstag könnten wir eine Hafenrundfahrt machen und abends in ein Musical gehen. Karten für das Musical müssen wir aber vorher kaufen. Ich habe nachgeschaut: Es gibt noch Plätze für 49 Euro.

Am Sonntag ist Flohmarkt an der Elbe. Du suchst doch schon lange einen alten Spiegel, oder?

Wir müssen den Schlüssel bei der Nachbarin meiner Cousine abholen. Sie ist nur bis 18 Uhr zu Hause.

Schreib mir bald!
Mia"""),
 [("Die beiden können in Hamburg …",["kostenlos übernachten.","im Hotel schlafen.","bei Mias Eltern wohnen."],0,"En casa de la prima, gratis."),
  ("Die Zugfahrt …",["ist mit einem besonderen Ticket billig.","dauert sehr lange.","kostet 49 Euro."],0,"15 € con el billete de fin de semana."),
  ("Musicalkarten …",["sollen sie vorher kaufen.","gibt es keine mehr.","bekommen sie von der Cousine."],0,"Hay que comprarlas antes."),
  ("Auf dem Flohmarkt …",["kann Sara vielleicht einen Spiegel finden.","verkauft Mia ihre alten Sachen und Möbel.","treffen sie die Cousine."],0,"Busca un espejo antiguo."),
  ("Den Schlüssel …",["müssen sie vor 18 Uhr abholen.","hat Mia schon.","liegt unter der Matte."],0,"La vecina está hasta las 18 h.")]),
T3(8,M("hausverwaltung@wohnbau-sued.de","mieter.haus7@wohnbau-sued.de","Bauarbeiten im Haus","""Liebe Mieterinnen und Mieter,

ab Montag, dem 3. Mai, bekommt unser Haus neue Fenster. Die Arbeiten dauern etwa drei Wochen. In jeder Wohnung arbeiten die Handwerker nur einen Tag. Den genauen Tag für Ihre Wohnung finden Sie auf dem Plan im Treppenhaus.

An diesem Tag muss jemand von 7 bis 16 Uhr in der Wohnung sein oder den Schlüssel beim Hausmeister abgeben. Bitte stellen Sie Möbel und Pflanzen mindestens einen Meter von den Fenstern weg.

Während der Arbeiten kann es laut und staubig werden. Leider kann man den Aufzug in dieser Zeit nicht benutzen, weil die Handwerker ihn für die Fenster brauchen.

Die Kosten bezahlt der Vermieter. Ihre Miete wird nicht höher. Wir hoffen aber, dass Ihre Heizkosten mit den neuen Fenstern sinken.

Bei Fragen erreichen Sie den Hausmeister, Herrn Pohl, unter 0171 223 44 18.

Ihre Hausverwaltung"""),
 [("In jeder Wohnung arbeiten die Handwerker …",["einen Tag.","drei Wochen.","nur am Wochenende."],0,"Un día por piso."),
  ("Wer an dem Tag nicht zu Hause ist, …",["gibt den Schlüssel dem Hausmeister.","muss mit der Firma einen neuen Termin machen.","bekommt neue Fenster später."],0,"Dejar la llave al conserje."),
  ("Die Mieter sollen …",["Möbel von den Fenstern wegstellen.","die Fenster putzen.","die Wohnung verlassen."],0,"Al menos un metro."),
  ("Den Aufzug …",["brauchen die Handwerker.","kann man normal benutzen.","repariert man auch."],0,"No se puede usar."),
  ("Die Miete …",["bleibt gleich.","wird höher.","wird niedriger."],0,"No sube; quizá baje la calefacción.")]),
T3(9,M("lukas.meier@gmail.com","fam.ortega@web.de","Babysitter","""Liebe Familie Ortega,

ich habe Ihre Anzeige im Supermarkt gesehen. Sie suchen einen Babysitter für Ihre zwei Kinder, und ich möchte mich gern vorstellen.

Ich heiße Lukas, bin 19 Jahre alt und studiere im ersten Semester Grundschullehramt. Ich habe zwei kleine Geschwister und passe schon seit Jahren auf sie auf. Außerdem habe ich letzten Sommer in einem Ferienlager gearbeitet.

Ich habe meistens am Dienstag- und Donnerstagabend Zeit und auch am Wochenende. Montags habe ich bis 20 Uhr Uni. Ich habe kein Auto, aber ich wohne nur zwei Straßen von Ihnen entfernt.

Einen Erste-Hilfe-Kurs habe ich im letzten Jahr gemacht. Das Zertifikat kann ich gern mitbringen.

Vielleicht können wir uns einmal treffen? Dann können die Kinder mich auch kennenlernen.

Viele Grüße
Lukas Meier"""),
 [("Lukas hat die Anzeige …",["im Supermarkt gesehen.","im Internet gelesen.","von Freunden bekommen."],0,"En el súper."),
  ("Lukas hat Erfahrung mit Kindern, weil …",["er jüngere Geschwister hat.","er schon als Lehrer arbeitet.","er selbst Kinder hat."],0,"Cuida de sus hermanos pequeños."),
  ("Am Montagabend …",["hat Lukas keine Zeit.","kann Lukas am besten.","arbeitet Lukas im Ferienlager."],0,"Tiene clase hasta las 20 h."),
  ("Lukas braucht kein Auto, weil …",["er in der Nähe wohnt.","die Familie ihn abholt.","er mit dem Bus fährt."],0,"Vive a dos calles."),
  ("Lukas möchte …",["die Familie persönlich treffen.","am liebsten sofort anfangen.","mehr Geld."],0,"Quiere conocerlos.")]),
T3(10,M("reisen@sonnenreisen.de","h.brandt@gmx.de","Ihre Reise nach Mallorca","""Sehr geehrter Herr Brandt,

vielen Dank für Ihre Buchung. Hier noch einige wichtige Informationen zu Ihrer Reise vom 2. bis 9. September.

Ihr Flug geht um 6.10 Uhr ab Düsseldorf. Bitte seien Sie zwei Stunden vorher am Flughafen. Pro Person dürfen Sie einen Koffer mit maximal 20 Kilo mitnehmen. Für ein Fahrrad oder Golfgepäck müssen Sie extra bezahlen.

Am Flughafen in Palma wartet ein Bus auf Sie. Die Fahrt zum Hotel dauert etwa 45 Minuten. Ihr Zimmer ist ab 14 Uhr frei. Vorher können Sie Ihr Gepäck an der Rezeption lassen und schon an den Pool gehen.

Leider ist das Hotelrestaurant wegen Renovierung bis zum 5. September geschlossen. In dieser Zeit bekommen Sie Gutscheine für ein Restaurant in der Nähe.

Wir wünschen Ihnen eine schöne Reise!
Ihr Team von Sonnenreisen"""),
 [("Herr Brandt soll … am Flughafen sein.",["um 4.10 Uhr","um 6.10 Uhr","um 5.10 Uhr"],0,"Dos horas antes de las 6:10."),
  ("Für ein Fahrrad …",["muss man mehr bezahlen.","gibt es keinen Platz.","braucht man kein Ticket."],0,"Pago extra."),
  ("Vom Flughafen zum Hotel …",["fährt ein Bus.","muss man ein Taxi nehmen.","geht man zu Fuß."],0,"Un autobús espera."),
  ("Vor 14 Uhr …",["können die Gäste schon den Pool benutzen.","dürfen die Gäste nicht ins Hotel.","ist das Zimmer schon frei."],0,"Dejan maletas y van a la piscina."),
  ("Bis zum 5. September …",["essen die Gäste in einem anderen Restaurant.","ist das ganze Hotel geschlossen.","gibt es kein Frühstück."],0,"Vales para otro restaurante.")]),
]
PRACTICAS+=[
T3(11,M("anna.wolf@gmx.de","nachbarn.lindenweg5@web.de","Unser Hoffest","""Liebe Nachbarinnen und Nachbarn,

wir wohnen jetzt schon fast ein Jahr zusammen in diesem Haus, aber viele von uns kennen sich kaum. Deshalb möchte ich ein kleines Hoffest organisieren: am Samstag, dem 17. Juni, ab 16 Uhr.

Jeder bringt etwas zu essen mit, zum Beispiel einen Salat oder einen Kuchen. Den Grill stellt Herr Novak aus dem zweiten Stock zur Verfügung. Getränke kaufe ich, das Geld teilen wir am Ende.

Ich habe schon mit der Vermieterin gesprochen. Sie findet die Idee gut und erlaubt das Fest bis 22 Uhr. Danach müssen wir leise sein.

Ich brauche noch Hilfe beim Aufbauen der Tische. Wer hat am Samstag um 14 Uhr Zeit? Und hat jemand vielleicht eine Musikbox?

Wenn es regnet, feiern wir im Fahrradkeller. Der ist groß genug.

Viele Grüße
Anna Wolf, 1. Stock"""),
 [("Anna organisiert das Fest, weil …",["die Nachbarn sich besser kennenlernen sollen.","sie Geburtstag hat.","sie im nächsten Monat aus dem Haus auszieht."],0,"Muchos apenas se conocen."),
  ("Die Getränke …",["bezahlen am Ende alle zusammen.","bezahlt Anna allein.","bringt jeder selbst mit."],0,"Ella compra y se reparte."),
  ("Die Vermieterin …",["erlaubt das Fest bis 22 Uhr.","kommt am Abend auch selbst zum Fest.","ist gegen das Fest."],0,"Hasta las 22 h."),
  ("Anna sucht Leute, die …",["beim Aufbauen helfen.","grillen können.","Kuchen backen."],0,"Montar las mesas a las 14 h."),
  ("Bei schlechtem Wetter …",["feiern sie im Keller.","fällt das Fest aus.","feiern sie bei Anna."],0,"En el sótano de bicis.")]),
T3(12,M("tim.schulz@web.de","p.koch@musikschule-ton.de","Gitarrenunterricht","""Sehr geehrter Herr Koch,

mein Sohn Felix (11) nimmt seit einem Jahr Gitarrenunterricht bei Ihnen. Er ist sehr zufrieden und übt jeden Tag.

Ab September hat Felix aber am Mittwochnachmittag Fußballtraining. Deshalb kann er nicht mehr zu seiner Stunde am Mittwoch um 16 Uhr kommen. Gibt es vielleicht einen Termin am Montag oder Freitag?

Felix möchte außerdem gern in der Schulband der Musikschule spielen. Seine Lehrerin, Frau Engel, meint, er ist gut genug dafür. Wie kann er sich anmelden, und kostet das extra?

Noch eine Frage: Felix braucht eine größere Gitarre. Kann man bei Ihnen eine Gitarre mieten, oder sollen wir eine kaufen?

Vielen Dank für Ihre Antwort.

Mit freundlichen Grüßen
Tim Schulz"""),
 [("Felix …",["übt jeden Tag Gitarre.","möchte aufhören.","spielt seit fünf Jahren."],0,"Practica cada día."),
  ("Felix kann nicht mehr am Mittwoch kommen, weil …",["er dann Sport macht.","er Schule hat.","die Lehrerin keine Zeit hat."],0,"Entrenamiento de fútbol."),
  ("Herr Schulz fragt nach …",["einem neuen Termin.","einer neuen Lehrerin.","einem Gruppenkurs."],0,"Lunes o viernes."),
  ("Frau Engel findet, dass Felix …",["in der Band mitspielen kann.","mehr üben muss.","eine neue Gitarre braucht."],0,"Es suficientemente bueno."),
  ("Herr Schulz möchte wissen, …",["ob man eine Gitarre mieten kann.","wo man Noten kauft.","wann die Ferien sind."],0,"Alquilar o comprar.")]),
T3(13,M("sophie.lang@gmx.de","marie.lang@web.de","Mamas Geburtstag","""Liebe Marie,

in drei Wochen hat Mama ihren 60. Geburtstag. Hast du schon eine Idee für ein Geschenk? Ich habe mir etwas überlegt: Wir schenken ihr zusammen eine Reise nach Wien. Sie wollte doch immer schon einmal dorthin!

Ich habe ein schönes Hotel in der Nähe vom Zentrum gefunden. Zwei Nächte mit Frühstück kosten 280 Euro für zwei Personen. Papa kann natürlich mitfahren. Wenn wir die Zugfahrt dazu nehmen, sind es ungefähr 450 Euro. Das sind für jede von uns 225 Euro. Ist dir das zu viel?

Die Feier soll am Samstag bei Mama und Papa im Garten sein. Ich backe die Torte. Kannst du vielleicht ein Fotobuch machen? Du hast doch so viele alte Fotos.

Bitte verrate Mama nichts! Ruf mich am besten am Abend an, dann können wir alles besprechen.

Liebe Grüße
Sophie"""),
 [("Sophie möchte der Mutter … schenken.",["eine Reise","ein Fotobuch allein","ein Hotelzimmer in der Stadt"],0,"Un viaje a Viena."),
  ("Die Mutter …",["wollte schon lange nach Wien.","war schon oft in Wien.","fährt nicht gern Zug."],0,"Siempre quiso ir."),
  ("Jede Schwester soll ungefähr … bezahlen.",["225 Euro","450 Euro","280 Euro"],0,"La mitad de 450."),
  ("Marie soll …",["ein Fotobuch machen.","die Torte backen.","das Hotel buchen."],0,"Con fotos antiguas."),
  ("Sophie möchte, dass …",["die Mutter nichts erfährt.","Marie ihr eine E-Mail schreibt.","die Feier im Restaurant ist."],0,"Es una sorpresa.")]),
T3(14,M("kundenservice@lieferfrisch.de","n.ivanova@web.de","Ihre Bestellung Nr. 48213","""Sehr geehrte Frau Ivanova,

vielen Dank für Ihre Nachricht. Es tut uns sehr leid, dass Ihre Lieferung gestern nicht vollständig war.

Die Erdbeeren und der Joghurt waren leider nicht mehr da. Wir hätten Sie vorher informieren müssen. Das Geld für diese Produkte bekommen Sie natürlich zurück. Es ist in drei bis fünf Tagen auf Ihrem Konto.

Sie schreiben auch, dass die Eier kaputt waren. Bitte schicken Sie uns ein Foto davon. Dann bekommen Sie auch dafür Ihr Geld zurück.

Als kleine Entschuldigung schenken wir Ihnen einen Gutschein über 10 Euro für Ihre nächste Bestellung. Den Code finden Sie unten. Er gilt bis Ende des Monats.

Übrigens: Ab nächster Woche liefern wir auch am Sonntag.

Mit freundlichen Grüßen
Ihr Kundenservice

Gutscheincode: SORRY10"""),
 [("In der Lieferung fehlten …",["Erdbeeren und Joghurt.","Eier.","fast alle bestellten Produkte."],0,"No quedaban fresas ni yogur."),
  ("Das Geld für die fehlenden Produkte …",["kommt in ein paar Tagen.","bekommt sie bar.","gibt es als Gutschein."],0,"3–5 días en la cuenta."),
  ("Für die kaputten Eier soll Frau Ivanova …",["ein Foto schicken.","die Eier zurückschicken.","anrufen."],0,"Una foto."),
  ("Den Gutschein …",["kann sie nur diesen Monat benutzen.","bekommt sie per Post.","kann sie immer benutzen."],0,"Válido hasta fin de mes."),
  ("Neu ist, dass …",["auch sonntags geliefert wird.","die Lieferung kostenlos ist.","man im Laden abholen kann."],0,"Entregas en domingo.")]),
T3(15,M("ben.kraus@gmx.de","ali.hassan@web.de","Fußball am Samstag","""Hallo Ali,

am Samstag spielt unsere Mannschaft gegen den SV Rotbach. Das Spiel ist nicht wie immer bei uns, sondern in Rotbach. Wir treffen uns deshalb schon um 12.30 Uhr am Vereinsheim und fahren mit Autos zusammen hin.

Kannst du vielleicht mit deinem Auto fahren? Wir brauchen noch einen Fahrer. Das Benzingeld teilen wir natürlich.

Der Trainer sagt, du spielst am Samstag von Anfang an, weil Max verletzt ist. Super, oder?

Bitte bring dein rotes Trikot mit. Rotbach spielt auch in Blau, deshalb tragen wir dieses Mal Rot.

Nach dem Spiel gehen wir in Rotbach noch zusammen essen. Wer nicht mitkommen will, kann mit Peter früher zurückfahren.

Bis Samstag!
Ben"""),
 [("Das Spiel ist …",["in einem anderen Ort.","auf dem eigenen Platz.","am Sonntag."],0,"En Rotbach."),
  ("Ali soll …",["mit seinem Auto fahren.","den Trainer anrufen.","Benzin kaufen."],0,"Falta un conductor."),
  ("Ali spielt von Anfang an, weil …",["ein anderer Spieler verletzt ist.","er so gut trainiert hat.","der Trainer krank ist."],0,"Max está lesionado."),
  ("Die Mannschaft trägt Rot, weil …",["die andere Mannschaft auch Blau trägt.","Rot die Vereinsfarbe ist.","die blauen Trikots schmutzig sind."],0,"Para distinguirse."),
  ("Nach dem Spiel …",["kann man mit Peter früher zurückfahren.","fahren alle sofort nach Hause.","gibt es ein Training."],0,"Quien no quiera cenar vuelve con Peter.")]),
T3(16,M("info@tierheim-pfote.de","l.mueller@gmx.de","Ihr Interesse an Bruno","""Liebe Frau Müller,

vielen Dank für Ihr Interesse an unserem Hund Bruno. Bruno ist ein sehr freundlicher Hund, etwa fünf Jahre alt. Er mag Kinder und andere Hunde, aber leider keine Katzen.

Bruno braucht viel Bewegung. Er sollte jeden Tag mindestens zwei Stunden draußen sein. Eine Wohnung ohne Garten ist kein Problem, wenn Sie gern spazieren gehen.

Bevor Sie Bruno mitnehmen können, möchten wir Sie gern kennenlernen. Kommen Sie doch zu einem Spaziergang mit Bruno vorbei! Wir haben Dienstag bis Samstag von 14 bis 17 Uhr geöffnet.

Für Bruno bezahlen Sie eine Schutzgebühr von 250 Euro. Er ist geimpft und hat einen Chip. Außerdem bekommen Sie Futter für die erste Woche.

Bitte bedenken Sie: In Ihrer Stadt müssen Sie für einen Hund Steuern bezahlen.

Herzliche Grüße
Ihr Team vom Tierheim"""),
 [("Bruno …",["mag keine Katzen.","mag keine Kinder.","ist noch sehr jung."],0,"Con gatos no."),
  ("Bruno braucht …",["viele Spaziergänge.","einen großen Garten.","einen zweiten Hund."],0,"Dos horas diarias fuera."),
  ("Zuerst soll Frau Müller …",["mit Bruno spazieren gehen.","250 Euro überweisen.","ein Formular mit der Post schicken."],0,"Para conocerse."),
  ("Für 250 Euro …",["bekommt man auch Futter für eine Woche.","bekommt man einen Kurs.","bekommt man eine Hundesteuer-Marke."],0,"Vacunado, chip y comida."),
  ("Das Tierheim erinnert Frau Müller daran, dass …",["sie Hundesteuer zahlen muss.","Hunde in Wohnungen verboten sind.","Bruno krank ist."],0,"Impuesto de perros.")]),
T3(17,M("eva.roth@schule-am-park.de","eltern.4b@schule-am-park.de","Klassenfahrt","""Liebe Eltern der Klasse 4b,

vom 12. bis 14. Juni fahren wir auf Klassenfahrt in die Jugendherberge am Waldsee. Wir fahren mit dem Bus. Treffpunkt ist um 8 Uhr vor der Schule.

Die Kinder schlafen in Zimmern mit sechs Betten. Bettwäsche gibt es in der Herberge, aber Handtücher müssen die Kinder selbst mitbringen. Bitte packen Sie auch Gummistiefel und eine Taschenlampe ein. Handys bleiben bitte zu Hause – die Kinder dürfen Sie aber jeden Abend mit meinem Handy anrufen.

Die Fahrt kostet 120 Euro. Wenn das für Ihre Familie schwierig ist, sprechen Sie bitte mit mir. Der Förderverein der Schule kann helfen.

Am Mittwochabend gibt es ein Lagerfeuer. Wer Gitarre spielen kann, darf sein Instrument mitnehmen.

Bitte geben Sie mir bis Freitag den Zettel mit Ihrer Unterschrift zurück.

Viele Grüße
Eva Roth, Klassenlehrerin"""),
 [("Die Kinder müssen … mitbringen.",["Handtücher","Bettwäsche","ihr Handy"],0,"Toallas sí; sábanas hay."),
  ("Die Kinder können ihre Eltern …",["mit dem Handy der Lehrerin anrufen.","nicht anrufen.","mit ihrem eigenen Handy anrufen."],0,"Cada noche con el de la profesora."),
  ("Wenn eine Familie die Fahrt nicht bezahlen kann, …",["kann der Förderverein helfen.","muss das Kind in dieser Woche zu Hause bleiben.","bezahlt die Schule alles."],0,"Hablar con ella."),
  ("Am Mittwochabend …",["gibt es ein Feuer.","fahren sie zurück.","gehen sie schwimmen."],0,"Hoguera."),
  ("Die Eltern sollen bis Freitag …",["einen unterschriebenen Zettel abgeben.","das Geld bezahlen.","eine Taschenlampe kaufen."],0,"El papel firmado.")]),
T3(18,M("k.weber@autohaus-weber.de","j.alves@gmx.de","Ihr Auto","""Sehr geehrter Herr Alves,

Ihr Auto ist fertig. Wir haben die Bremsen und die Reifen gewechselt. Die Klimaanlage konnten wir leider noch nicht reparieren, weil ein Ersatzteil fehlt. Es kommt nächste Woche.

Sie können Ihr Auto ab heute 16 Uhr abholen. Wir haben montags bis freitags bis 18 Uhr geöffnet, samstags bis 13 Uhr. Wenn Sie erst nach 18 Uhr kommen können, legen wir den Schlüssel in unseren Schlüsselkasten. Sie bekommen dann einen Code per SMS.

Die Rechnung beträgt 640 Euro. Sie können bar, mit Karte oder später per Überweisung bezahlen.

Für die Reparatur der Klimaanlage machen wir dann einen neuen Termin. Sie dauert etwa zwei Stunden. Wenn Sie möchten, können Sie in unserem Kundencafé warten.

Mit freundlichen Grüßen
Klaus Weber"""),
 [("Die Klimaanlage …",["ist noch nicht repariert.","ist neu.","funktioniert wieder."],0,"Falta una pieza."),
  ("Herr Alves kann das Auto am Samstag …",["bis 13 Uhr abholen.","nicht abholen.","bis 18 Uhr abholen."],0,"Sábados hasta las 13 h."),
  ("Wer spät kommt, …",["bekommt einen Code für den Schlüssel.","muss bis Montag warten.","muss anrufen."],0,"Caja de llaves con código."),
  ("Die Rechnung …",["kann man auch später überweisen.","muss man sofort bar bezahlen.","kommt per Post."],0,"Tres formas."),
  ("Während der nächsten Reparatur kann Herr Alves …",["im Café warten.","ein anderes Auto bekommen.","nach Hause fahren."],0,"Café para clientes.")]),
T3(19,M("julia.nowak@gmx.de","kathi.bauer@web.de","Mein neuer Job","""Liebe Kathi,

stell dir vor: Ich habe den Job in der Buchhandlung bekommen! Ab dem 1. März arbeite ich dort 30 Stunden pro Woche. Ich bin so glücklich, denn im Büro war ich überhaupt nicht zufrieden.

Am Anfang verdiene ich etwas weniger als vorher. Aber die Arbeit macht mir viel mehr Spaß, und ich kann mit dem Fahrrad hinfahren. Das Büro war ja eine Stunde mit dem Bus entfernt.

Meine Chefin ist sehr nett. Sie möchte, dass ich mich um die Kinderbücher kümmere. Einmal im Monat soll ich sogar eine Lesestunde für Kinder machen!

Das bedeutet leider auch, dass ich jeden zweiten Samstag arbeiten muss. Unser Lauftreff am Samstagmorgen klappt dann nicht mehr immer. Vielleicht können wir an diesen Wochenenden am Sonntag laufen?

Lass uns bald feiern! Hast du am Freitag Zeit?

Liebe Grüße
Julia"""),
 [("Julia …",["war in ihrem alten Job unzufrieden.","hat in der Buchhandlung gekündigt.","arbeitet jetzt Vollzeit im Büro."],0,"En la oficina no estaba contenta."),
  ("Der neue Arbeitsweg …",["ist kürzer als vorher.","dauert ungefähr eine Stunde.","ist mit dem Bus."],0,"Va en bici; antes 1 h en bus."),
  ("Julia ist verantwortlich für …",["die Kinderbücher.","die Kasse.","die Bestellungen."],0,"Libros infantiles."),
  ("Einmal im Monat …",["liest Julia Kindern vor.","hat Julia frei.","arbeitet Julia am Sonntag."],0,"Hora del cuento."),
  ("Julia schlägt vor, …",["manchmal am Sonntag zu laufen.","nicht mehr zu laufen.","in Zukunft am Samstagabend zu laufen."],0,"Los fines de semana que trabaje.")]),
T3(20,M("stadtbibliothek@neustadt.de","r.santos@gmx.de","Ihre Ausleihe","""Sehr geehrter Herr Santos,

die Leihfrist für folgende Medien ist am 2. November abgelaufen:
– „Deutsch für den Beruf“ (Buch)
– „Spaziergänge durch Berlin“ (Hörbuch)

Bitte bringen Sie die Medien bald zurück. Für jeden Tag Verspätung kostet jedes Medium 50 Cent.

Wenn Sie die Medien noch brauchen, können Sie die Leihfrist einmal um vier Wochen verlängern. Das geht online mit Ihrer Ausweisnummer oder am Telefon. Das Hörbuch können Sie leider nicht verlängern, weil eine andere Person es reserviert hat.

Bitte beachten Sie: Wegen einer Veranstaltung ist die Bibliothek am Freitag, dem 10. November, schon um 14 Uhr geschlossen. Sie können die Medien aber jederzeit in den Rückgabekasten neben dem Eingang werfen.

Mit freundlichen Grüßen
Ihre Stadtbibliothek"""),
 [("Herr Santos hat die Medien …",["zu spät zurückgebracht.","verloren.","noch nicht abgeholt."],0,"El plazo venció el 2 de noviembre."),
  ("Für jeden Tag Verspätung …",["muss er pro Medium bezahlen.","bekommt er eine Warnung.","darf er nichts mehr ausleihen."],0,"50 céntimos por medio."),
  ("Das Hörbuch …",["kann er nicht verlängern.","kann er online verlängern.","gehört ihm jetzt."],0,"Está reservado."),
  ("Am 10. November …",["schließt die Bibliothek früher.","ist die Bibliothek länger offen.","gibt es eine Lesung für Kinder."],0,"Cierra a las 14 h."),
  ("Den Rückgabekasten …",["kann man immer benutzen.","gibt es nicht mehr.","benutzt man nur am Freitag."],0,"«jederzeit».")]),
]

# Teil 4: seis anuncios a–f, cinco personas; una no tiene anuncio (X).
def ANZ(*a): return "\n\n".join("%s  %s"%(l,t) for l,t in zip("abcdef",a))
PRACTICAS+=[
T4(1,"einen Sprachkurs",ANZ("Spanisch für den Urlaub: 5 Abende, Di 19–21 Uhr, nur 60 €.","Englisch im Beruf: E-Mails, Telefonieren, Präsentationen. Kurs am Samstag.","Italienisch für Kinder von 6–10 Jahren, mit Spielen und Liedern.","Deutsch-Intensivkurs B1, Mo–Fr vormittags, mit Prüfung am Ende.","Französisch online – lernen Sie, wann Sie wollen. Mit Videos und Lehrer-Chat.","Arabisch für Anfänger, Gruppe mit max. 6 Personen, Do 18 Uhr."),
 [("Pedro arbeitet im Büro und muss oft mit Kunden aus England telefonieren.","b","Inglés para el trabajo."),
  ("Lina möchte im Sommer nach Barcelona und ein paar Sätze sprechen können.","a","Español para las vacaciones."),
  ("Herr Kim hat unregelmäßige Arbeitszeiten und keine Zeit für feste Kurstermine.","e","Online, cuando quiera."),
  ("Frau Bauer sucht einen Russischkurs für sich.","X","No hay ruso."),
  ("Familie Berger möchte, dass ihre Tochter (8) eine neue Sprache spielerisch lernt.","c","Italiano para niños.")]),
T4(2,"eine Wohnung oder ein Zimmer",ANZ("WG-Zimmer, 14 m², in netter Studenten-WG, 380 € warm, ab sofort.","3-Zimmer-Wohnung mit Garten, ruhige Lage am Stadtrand, Haustiere erlaubt.","1-Zimmer-Apartment, möbliert, für 3–6 Monate, nahe Uni.","Große 4-Zimmer-Wohnung im Zentrum, 3. Stock ohne Aufzug, 1400 €.","Seniorengerechte 2-Zimmer-Wohnung, Erdgeschoss, barrierefrei, mit Hausnotruf.","Ferienwohnung an der Ostsee, wochenweise zu vermieten."),
 [("Marco ist Student und kommt für ein Semester in die Stadt. Er hat keine Möbel.","c","Amueblado, 3–6 meses."),
  ("Familie Öztürk hat zwei Kinder und einen Hund.","b","Jardín y mascotas."),
  ("Frau Lehmann ist 81 und kann keine Treppen mehr steigen.","e","Planta baja, sin barreras."),
  ("Herr Fischer sucht ein Büro für seine Firma.","X","Ningún anuncio es oficina."),
  ("Lea studiert und möchte nicht allein wohnen.","a","Piso compartido.")]),
T4(3,"einen Job",ANZ("Kellner/in für Wochenenden gesucht, Café am See, auch ohne Erfahrung.","Fahrer/in mit Führerschein Klasse B für Lieferungen, Vollzeit.","Nachhilfelehrer/in für Mathe und Physik, Schüler Klasse 8–10.","Krankenpfleger/in für Nachtdienst, Klinikum Nord.","Programmierer/in, Homeoffice möglich, sehr gute Englischkenntnisse.","Aushilfe im Gartencenter, Frühling und Sommer, 20 Std./Woche."),
 [("Jan studiert Physik und möchte nebenbei Schülern helfen.","c","Clases particulares."),
  ("Sara studiert unter der Woche und sucht Arbeit für Samstag und Sonntag.","a","Fin de semana en el café."),
  ("Herr Novak arbeitet gern mit Pflanzen, aber nur in Teilzeit.","f","Centro de jardinería, 20 h."),
  ("Frau Ricci sucht eine Stelle als Lehrerin an einer Grundschule.","X","No hay."),
  ("Ali hat einen Führerschein und fährt gern Auto.","b","Repartidor.")]),
T4(4,"ein Freizeitangebot",ANZ("Lauftreff jeden Sonntag 9 Uhr im Stadtpark – alle Tempos willkommen.","Kochkurs „Schnelle Küche für Berufstätige“, Mittwochabend.","Theatergruppe für Senioren sucht neue Mitglieder.","Kinderturnen für 3- bis 6-Jährige, Samstagvormittag.","Fotokurs: Bessere Bilder mit dem Handy, 2 Termine.","Chor „Klangfarben“ probt dienstags, keine Noten-Kenntnisse nötig."),
 [("Herr Weiß (70) hat früher gern Theater gespielt.","c","Teatro para mayores."),
  ("Frau Klein möchte schöne Fotos von ihren Kindern machen, hat aber keine Kamera.","e","Fotos con el móvil."),
  ("Tom arbeitet viel und hat abends wenig Zeit zum Kochen.","b","Cocina rápida para trabajadores."),
  ("Lisa singt gern, kann aber keine Noten lesen.","f","Coro sin saber leer música."),
  ("Herr Brandt möchte schwimmen lernen.","X","No hay natación.")]),
T4(5,"eine Reise",ANZ("Städtereise Prag, 3 Tage mit Bus und Hotel, ab 199 €.","Wanderwoche in den Alpen, für geübte Wanderer, Hütten-Übernachtung.","Familienurlaub auf dem Bauernhof, Kinderprogramm inklusive.","Kreuzfahrt im Mittelmeer, 10 Tage, Balkonkabine.","Radtour entlang der Donau, Gepäcktransport inklusive.","Sprachreise nach Malta für Jugendliche, Englischkurs am Vormittag."),
 [("Familie Roth möchte, dass die Kinder im Urlaub Tiere sehen.","c","Granja con programa infantil."),
  ("Frau Sommer fährt gern Fahrrad, möchte aber nicht ihren Koffer tragen.","e","Transporte de equipaje."),
  ("Herr Lang hat nur ein langes Wochenende und möchte eine Stadt kennenlernen.","a","Praga, 3 días."),
  ("Lukas (16) soll in den Ferien sein Englisch verbessern.","f","Viaje de idiomas."),
  ("Frau Becker sucht eine Reise nach Skandinavien.","X","No hay.")]),
T4(6,"Hilfe im Haushalt",ANZ("Putzhilfe, zuverlässig, 2× pro Woche, Referenzen vorhanden.","Hundesitter: Gassi gehen und Betreuung, auch am Wochenende.","Handwerker für kleine Reparaturen: Lampen, Regale, Wasserhahn.","Einkaufsservice für ältere Menschen, Lieferung bis zur Haustür.","Babysitterin, Studentin, mit Erste-Hilfe-Kurs.","Fensterputzer für Firmen und Privathaushalte."),
 [("Frau Ott (85) kann ihre Einkäufe nicht mehr tragen.","d","Servicio de compras."),
  ("Herr Kim muss jeden Tag lange arbeiten. Sein Hund ist allein.","b","Paseador de perros."),
  ("Familie Arslan geht am Samstag ins Theater und braucht jemanden für die Kinder.","e","Canguro."),
  ("Frau Neumann sucht jemanden, der ihren Garten pflegt.","X","Nadie hace jardín."),
  ("Im Bad von Herrn Peters tropft der Wasserhahn.","c","Pequeñas reparaciones.")]),
T4(7,"ein Restaurant",ANZ("Pizzeria Bella: Lieferung bis 23 Uhr, auch glutenfrei.","Gasthaus Linde: Schweinebraten und Knödel, großer Biergarten.","Sushi-Bar Tokio: Mittagsmenü 9,90 €, Mo–Fr.","Café Vital: vegane Kuchen und Frühstück bis 15 Uhr.","Restaurant Panorama im 20. Stock: Abendessen mit Blick über die Stadt, Reservierung nötig.","Familienrestaurant Löwenzahn: Spielecke, Kinderkarte."),
 [("Herr und Frau Graf feiern Hochzeitstag und möchten etwas Besonderes.","e","Vistas sobre la ciudad."),
  ("Paula isst keine tierischen Produkte und möchte am Sonntag spät frühstücken.","d","Veganos, desayuno hasta las 15 h."),
  ("Familie Yilmaz geht mit drei kleinen Kindern essen.","f","Rincón de juegos."),
  ("Herr Busch möchte abends zu Hause essen, aber nicht kochen.","a","Entrega a domicilio."),
  ("Frau Wagner sucht ein griechisches Restaurant.","X","No hay griego.")]),
T4(8,"einen Kurs für Kinder",ANZ("Schwimmkurs für Anfänger ab 5 Jahren, Hallenbad Ost.","Programmieren für Kinder ab 10: eigene Spiele erstellen.","Ballett für Mädchen und Jungen von 4–8.","Hausaufgabenhilfe Klasse 1–4, Mo–Do nach der Schule.","Waldabenteuer am Wochenende: Hütten bauen, Tiere beobachten.","Reitkurs auf dem Ponyhof, ab 7 Jahren."),
 [("Mias Sohn (11) spielt viel am Computer und möchte wissen, wie ein Spiel funktioniert.","b","Programación."),
  ("Herr Lang möchte, dass seine Tochter (6) schwimmen lernt.","a","Natación desde 5 años."),
  ("Frau Roth arbeitet bis 17 Uhr. Ihr Sohn (8) braucht nachmittags Hilfe bei der Schule.","d","Ayuda con deberes."),
  ("Ella (9) liebt Pferde.","f","Equitación."),
  ("Max (14) möchte Schlagzeug lernen.","X","No hay música.")]),
T4(9,"Möbel und Geräte",ANZ("Gebrauchtes Sofa, 3 Jahre alt, nur Abholung, 150 €.","Waschmaschine, neu, mit Lieferung und Anschluss.","Kinderbett mit Matratze, zu verschenken.","Schreibtisch und Bürostuhl, fast neu, 90 €.","Kühlschrank mit Gefrierfach, klein, ideal für Single-Küche.","Gartentisch mit 4 Stühlen, Holz."),
 [("Familie Berg bekommt ein Baby, hat aber wenig Geld.","c","Cuna gratis."),
  ("Herr Lux arbeitet ab nächster Woche zu Hause.","d","Escritorio y silla."),
  ("Frau Kim braucht eine Waschmaschine, kann sie aber nicht selbst anschließen.","b","Con instalación."),
  ("Tim sucht einen Fernseher.","X","No hay."),
  ("Sara wohnt allein und hat nur eine kleine Küche.","e","Nevera pequeña.")]),
T4(10,"einen Arzt oder eine Beratung",ANZ("Zahnarztpraxis Dr. Ruhe – Behandlung für Angstpatienten.","Ernährungsberatung: gesund abnehmen ohne Diät.","Kinderärztin, auch Hausbesuche, Sprechstunde Samstag.","Psychologische Beratung bei Stress im Job, online möglich.","Physiotherapie bei Rückenschmerzen, auch ohne Rezept.","Augenarzt, Termine innerhalb von 48 Stunden."),
 [("Herr Krüger hat seit Wochen starke Rückenschmerzen.","e","Fisioterapia."),
  ("Frau Weiß hat große Angst vor dem Zahnarzt.","a","Pacientes con miedo."),
  ("Ali hat viel Stress bei der Arbeit, aber keine Zeit, zu einer Praxis zu fahren.","d","Online."),
  ("Lena möchte ein paar Kilo verlieren.","b","Nutrición."),
  ("Herr Ott sucht einen Hautarzt.","X","No hay dermatólogo.")]),
T4(11,"ein Geschenk",ANZ("Gutscheine für Ballonfahrten – ein Erlebnis über den Wolken!","Handgemachter Schmuck aus Silber, auch mit Gravur.","Kochbücher aus aller Welt, Geschenkverpackung gratis.","Wellness-Tag im Spa: Sauna, Massage, Mittagessen.","Spielzeug aus Holz für Kinder bis 6.","Konzertkarten für Klassik und Jazz im Stadttheater."),
 [("Frau Lang möchte ihrem Mann etwas schenken, das er nie vergisst. Er liebt Abenteuer.","a","Globo."),
  ("Herr Peters sucht ein Geschenk für seinen Neffen (3).","e","Juguete de madera."),
  ("Lisa möchte ihrer Mutter einen Ring mit ihrem Namen schenken.","b","Grabado."),
  ("Max sucht ein Geschenk für seinen Freund, der gern Computerspiele spielt.","X","No hay."),
  ("Sara möchte ihrer gestressten Freundin einen Tag Entspannung schenken.","d","Spa.")]),
T4(12,"Sportangebote",ANZ("Fitnessstudio 24/7 – trainieren rund um die Uhr.","Tennisverein sucht Spieler/innen, Schnupperstunde kostenlos.","Yoga für Schwangere, Do 10 Uhr.","Klettern für Familien, Kletterhalle Nord.","Seniorengymnastik im Gemeindehaus, Mo 15 Uhr.","Fußball für Frauen, Training Mi 19 Uhr."),
 [("Frau Hofmann ist im fünften Monat schwanger.","c","Yoga para embarazadas."),
  ("Herr Kim arbeitet im Schichtdienst und möchte auch nachts trainieren.","a","24 horas."),
  ("Familie Weber möchte am Wochenende zusammen etwas Sportliches machen.","d","Escalada en familia."),
  ("Herr Graf (74) möchte sich mehr bewegen.","e","Gimnasia para mayores."),
  ("Paul möchte reiten lernen.","X","No hay.")]),
T4(13,"eine Veranstaltung",ANZ("Flohmarkt im Stadtpark, Sonntag 8–14 Uhr, Standgebühr 10 €.","Lesung: Krimi-Autorin liest aus ihrem neuen Buch, Bibliothek.","Open-Air-Kino am See, Freitag ab 21 Uhr.","Weinfest auf dem Marktplatz, mit Live-Musik.","Info-Abend: Wie finde ich einen Ausbildungsplatz?","Kinderfest mit Zauberer und Kinderschminken, Samstag."),
 [("Frau Kurz möchte alte Kinderkleidung verkaufen.","a","Mercadillo."),
  ("Tom liest gern spannende Bücher.","b","Lectura de novela negra."),
  ("Herr und Frau Lux möchten im Sommer einen Film unter freiem Himmel sehen.","c","Cine al aire libre."),
  ("Ein Vater sucht etwas für den Geburtstag seiner Tochter (6) am Samstag.","f","Fiesta infantil."),
  ("Frau Berger möchte ein Fußballspiel sehen.","X","No hay.")]),
T4(14,"ein Fahrzeug",ANZ("E-Bike, gebraucht, Akku neu, 900 €.","Kinderfahrrad 20 Zoll, blau, 60 €.","Auto, Kleinwagen, 8 Jahre alt, wenig Kilometer.","Wohnmobil zu vermieten, 4 Schlafplätze.","Motorroller 50 ccm, für Führerschein ab 16.","Lastenrad für Familien, mit Platz für 2 Kinder."),
 [("Herr Graf möchte mit seiner Familie zwei Wochen durch Italien fahren und flexibel schlafen.","d","Autocaravana."),
  ("Lena (16) möchte schneller zur Schule kommen.","e","Scooter 50 cc."),
  ("Frau Roth fährt mit ihren Kindern jeden Tag zum Kindergarten und will kein Auto.","f","Bici de carga."),
  ("Herr Lux (65) fährt gern Fahrrad, aber die Berge sind ihm zu anstrengend.","a","Bici eléctrica."),
  ("Tim sucht ein Boot.","X","No hay barcos.")]),
T4(15,"Hilfe beim Lernen",ANZ("Bewerbungstraining: Lebenslauf und Vorstellungsgespräch.","Lernhilfe für Prüfungen: Abitur Mathe und Deutsch.","Computerkurs für Senioren: Internet und E-Mail.","Führerschein-Theorie mit App und Lehrer.","Lesen und Schreiben lernen für Erwachsene – diskret und in kleinen Gruppen.","Gitarrenunterricht zu Hause."),
 [("Herr Peters (68) möchte mit seinen Enkeln E-Mails schreiben.","c","Curso para mayores."),
  ("Anna hat bald ein Vorstellungsgespräch.","a","Entrenamiento de candidaturas."),
  ("Frau Bauer kann nicht gut lesen und schämt sich dafür.","e","Discreto, grupos pequeños."),
  ("Jonas macht nächstes Jahr Abitur.","b","Preparación de examen."),
  ("Herr Kim möchte Kochen lernen.","X","No hay.")]),
T4(16,"Tiere",ANZ("Katzenbabys suchen ein liebes Zuhause, ab Juni.","Hundeschule: Kurse für Welpen und junge Hunde.","Tierpension: Ihr Haustier bei uns, wenn Sie verreisen.","Tierarzt mit Notdienst am Wochenende.","Aquarium mit Fischen abzugeben, 120 Liter.","Reitstall sucht Helfer für die Pferde am Wochenende."),
 [("Familie Lang fährt in den Urlaub und weiß nicht, wohin mit dem Hund.","c","Residencia."),
  ("Herr Ott hat einen jungen Hund, der nicht hört.","b","Escuela canina."),
  ("Mia (14) liebt Pferde, hat aber kein eigenes.","f","Ayudante en el establo."),
  ("Am Sonntag ist die Katze von Frau Kim plötzlich krank.","d","Urgencias de fin de semana."),
  ("Paul möchte einen Vogel kaufen.","X","No hay.")]),
T4(17,"Musik",ANZ("Klavierunterricht für Erwachsene, auch für Wiedereinsteiger.","Band sucht Sänger/in für Rock und Pop.","Konzert: Kinderlieder zum Mitsingen, Sonntag 11 Uhr.","Gebrauchte Gitarren und Verstärker, günstig.","Tanzkurs Salsa, auch ohne Partner.","Orchester für Jugendliche sucht Geigen und Celli."),
 [("Herr Brandt hat als Kind Klavier gespielt und möchte wieder anfangen.","a","Reentrada."),
  ("Lisa (15) spielt Cello und möchte mit anderen zusammen musizieren.","f","Orquesta juvenil."),
  ("Frau Klein möchte mit ihrer Tochter (4) am Wochenende etwas unternehmen.","c","Canciones infantiles."),
  ("Tim singt gern laut und möchte auf der Bühne stehen.","b","Banda busca cantante."),
  ("Herr Graf sucht Noten für Flöte.","X","No hay.")]),
T4(18,"Kleidung",ANZ("Second-Hand-Laden: Markenkleidung für wenig Geld.","Maßschneiderei: Anzüge und Kleider nach Maß.","Brautmoden: Hochzeitskleider zum Kaufen und Leihen.","Arbeitskleidung: Sicherheitsschuhe, Helme, Jacken.","Kinderkleidung im Tausch: Bringen Sie, was zu klein ist.","Sportbekleidung für große Größen."),
 [("Frau Ott heiratet im Mai und möchte nicht viel Geld für das Kleid ausgeben.","c","También alquiler."),
  ("Herr Kim beginnt auf einer Baustelle und braucht feste Schuhe.","d","Ropa de trabajo."),
  ("Familie Bauer hat viele Kindersachen, die nicht mehr passen.","e","Intercambio."),
  ("Herr Peters ist sehr groß und findet keine Laufhose.","f","Tallas grandes."),
  ("Frau Lux sucht eine Uhr.","X","No hay.")]),
T4(19,"Ausflüge",ANZ("Schifffahrt auf dem Rhein mit Weinprobe.","Höhlenführung, Dauer 1 Stunde, warme Kleidung empfohlen.","Kletterpark im Wald, ab 8 Jahren.","Schlossbesichtigung mit Führung auf Englisch.","Planetarium: Sternenshow für Kinder und Erwachsene.","Bauernhof-Café mit Hofladen und Spielplatz."),
 [("Freunde aus den USA besuchen Herrn Lang. Sie sprechen kein Deutsch.","d","Visita en inglés."),
  ("Max (10) ist sportlich und mag Abenteuer.","c","Parque de cuerdas."),
  ("Frau Weiß interessiert sich für Sterne.","e","Planetario."),
  ("Familie Roth möchte Kuchen essen, während die Kinder spielen.","f","Café con parque."),
  ("Herr Graf möchte ein Fußballmuseum besuchen.","X","No hay.")]),
T4(20,"einen Service",ANZ("Schlüsseldienst – 24 Stunden, auch an Feiertagen.","Umzugsfirma mit Möbelaufbau und Verpackung.","Übersetzungen: Zeugnisse und Urkunden, beglaubigt.","Fahrradreparatur: Abholung und Lieferung.","Computerhilfe: Wir kommen zu Ihnen nach Hause.","Reinigung: Teppiche und Vorhänge."),
 [("Herr Ali braucht sein Abschlusszeugnis auf Deutsch.","c","Traducción jurada."),
  ("Frau Klein ist um Mitternacht vor ihrer Tür und hat keinen Schlüssel.","a","Cerrajero 24 h."),
  ("Herr Peters hat einen Platten, aber keine Zeit, das Rad wegzubringen.","d","Recogida y entrega."),
  ("Familie Kim zieht um und möchte nichts selbst einpacken.","b","Mudanza con embalaje."),
  ("Frau Bauer sucht einen Friseur, der nach Hause kommt.","X","No hay.")]),
]
