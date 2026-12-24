# Goethe-Zertifikat B1 · Modellsatz 1 propio (formato oficial: Lesen 5 Teile/30, Hören 4 Teile/30, Schreiben 3 Aufgaben)
def it(p,o,c,exp="",**k):
    d={"p":p,"o":o,"c":c,"exp":exp}; d.update(k); return d
RF=["Richtig","Falsch"]; JN=["Ja","Nein"]
def rf(p,v,exp=""): return it(p,RF,0 if v else 1,exp)
def jn(p,v,exp=""): return it(p,JN,0 if v else 1,exp)
def A(id,veces,lineas,titulo=None): return {"id":id,"veces":veces,"lineas":lineas,"titulo":titulo}

T3OPC=["a","b","c","e","f","g","h","i","j","0"]
def t3(letra): return T3OPC.index(letra)

b1_lesen={"id":"goethe-b1-lesen-1","examen":"goethe","nivel":"B1","modulo":"lesen","titulo":"Modellsatz 1","minutos":65,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie den Text und die Aufgaben 1 bis 6. Wählen Sie: Sind die Aussagen Richtig oder Falsch?","texto":"""Liebe Leserinnen und Leser,

endlich habe ich wieder Zeit für meinen Blog! Die letzten drei Wochen war ich in Norwegen, und zwar nicht im Urlaub, sondern als Helferin auf einem Bauernhof. Die Idee hatte eigentlich meine Freundin Jana. Sie hatte im Internet von einer Organisation gelesen, die Freiwillige an Bauernhöfe in ganz Europa vermittelt. Man arbeitet etwa fünf Stunden am Tag und bekommt dafür Essen und ein Bett. Geld gibt es keins. Am Ende konnte Jana leider nicht mitkommen, weil sie kurz vorher eine neue Stelle bekommen hatte. Also bin ich allein gefahren.

Der Hof liegt an einem Fjord, ungefähr eine Stunde vom nächsten Dorf entfernt. Die Familie Solberg hat dort Schafe und Ziegen und macht ihren eigenen Käse. Am Anfang war die Arbeit für mich ziemlich anstrengend: um sechs Uhr aufstehen, Tiere füttern, Ställe sauber machen … Nach einer Woche hatte ich mich aber daran gewöhnt, und das Melken hat mir sogar richtig Spaß gemacht.

Mit der Familie habe ich Englisch gesprochen. Die beiden Kinder haben mir jeden Abend ein paar norwegische Wörter beigebracht, aber ehrlich gesagt habe ich die meisten schon wieder vergessen.

Das Wetter war übrigens viel besser, als ich gedacht hatte. Es hat nur an zwei Tagen geregnet. An meinem freien Tag bin ich mit dem Boot zu einem Gletscher gefahren – das war der schönste Moment der ganzen Reise.

Nächstes Jahr möchte ich auf jeden Fall wieder so etwas machen, vielleicht in Irland. Wer Fragen hat, kann mir gern schreiben!

Eure Paula""",
 "beispiel":rf("Paula war drei Wochen in Norwegen.",True),
 "items":[
 rf("Paula hat in Norwegen Urlaub gemacht.",False,"«nicht im Urlaub, sondern als Helferin auf einem Bauernhof»."),
 rf("Für ihre Arbeit auf dem Hof hat Paula kein Geld bekommen.",True,"«Essen und ein Bett. Geld gibt es keins»."),
 rf("Paula und Jana sind zusammen nach Norwegen gefahren.",False,"Jana tuvo un trabajo nuevo y no pudo ir: «Also bin ich allein gefahren»."),
 rf("Die Arbeit war für Paula die ganze Zeit sehr anstrengend.",False,"Al principio sí, pero «nach einer Woche hatte ich mich daran gewöhnt». La trampa es «die ganze Zeit»."),
 rf("Paula spricht jetzt gut Norwegisch.",False,"Hablaba inglés y ha olvidado casi todas las palabras noruegas."),
 rf("Der Ausflug zum Gletscher hat Paula am besten gefallen.",True,"«das war der schönste Moment der ganzen Reise».")]},
{"titulo":"Teil 2","consigna":"Lesen Sie die Texte aus der Presse und die Aufgaben 7 bis 12. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.","texto":"""Text 1 · Immer mehr Deutsche arbeiten zu Hause

Seit einigen Jahren arbeiten in Deutschland deutlich mehr Menschen ganz oder teilweise von zu Hause aus. Nach einer neuen Studie der Universität Mannheim ist es inzwischen fast ein Viertel aller Beschäftigten. Vor zehn Jahren waren es nur etwa fünf Prozent.

Die meisten Befragten sind mit dieser Lösung zufrieden. Sie sparen den Weg zur Arbeit und können ihren Tag flexibler planen. Besonders Eltern mit kleinen Kindern schätzen diese Freiheit. Allerdings berichten viele auch von Problemen: Fast die Hälfte gibt an, dass sie zu Hause länger arbeitet als im Büro, weil es schwer ist, nach Feierabend wirklich abzuschalten. Außerdem fehlt vielen der Kontakt zu den Kollegen. „Mein Laptop steht auf dem Küchentisch, da schaue ich eben auch abends noch einmal hinein“, sagt eine Teilnehmerin der Studie. In der Kaffeepause mit dem eigenen Kühlschrank zu sprechen, sei auf Dauer langweilig.

Die Forscher empfehlen deshalb eine Mischung: zwei bis drei Tage im Büro, den Rest zu Hause. Viele Firmen haben ihre Regeln bereits entsprechend geändert. Einige große Unternehmen verkleinern sogar ihre Büros, weil nie alle Mitarbeiter gleichzeitig da sind. Wer an einem bestimmten Tag einen Schreibtisch braucht, meldet sich dort vorher über eine App an. Das spart Miete, gefällt aber nicht allen: Manche vermissen ihren festen Platz mit den Familienfotos.


Text 2 · Bohrmaschine statt Roman

Bohrmaschine, Leiter oder Nähmaschine: Seit diesem Monat kann man in der Stadtbibliothek Freiburg nicht nur Bücher, sondern auch Werkzeuge und Haushaltsgeräte ausleihen. Die Idee kam von einer Gruppe Studierender, die im letzten Jahr eine Umfrage gemacht hatte. Das Ergebnis: Eine Bohrmaschine wird im Durchschnitt nur dreizehn Minuten in ihrem ganzen Leben benutzt.

„Viele Dinge kauft man für eine einzige Reparatur, danach liegen sie jahrelang im Keller“, erklärt Bibliotheksleiterin Sabine Roth. Das Angebot ist für alle Bibliothekskunden kostenlos, man muss die Geräte nur nach einer Woche zurückbringen. Wer möchte, kann sich vorher von einem Mitarbeiter zeigen lassen, wie das Gerät funktioniert. Eine Anleitung mit Bildern liegt jedem Gerät bei. Geht etwas kaputt, soll man es einfach sagen: Ein Rentner, der früher Elektriker war, repariert die Sachen einmal im Monat.

Die Nachfrage ist groß: In den ersten zwei Wochen wurden alle Bohrmaschinen mehrmals ausgeliehen. Die Bibliothek will das Angebot deshalb erweitern. Ab dem Sommer sollen auch Spiele und Campingausrüstung dazukommen. Eine junge Frau hat sich gerade die Nähmaschine geholt, um Vorhänge für ihre erste Wohnung zu machen. Einen Roman hat sie bei dieser Gelegenheit übrigens auch gleich mitgenommen.""",
 "items":[
 it("In Text 1 geht es darum, …",["wie man ein Büro zu Hause einrichtet.","welche Vor- und Nachteile die Arbeit zu Hause hat.","warum Firmen kein Homeoffice erlauben."],1,"Habla de lo bueno (ahorrar el camino, flexibilidad) y de lo malo (trabajar más, falta de contacto)."),
 it("Heute arbeitet …",["etwa ein Viertel der Beschäftigten mindestens teilweise zu Hause.","nur noch jeder Zwanzigste im Büro.","die Hälfte aller Eltern mit kleinen Kindern an fünf Tagen pro Woche im Homeoffice."],0,"«fast ein Viertel aller Beschäftigten». El 5 % es de hace diez años; «die Hälfte» es otro dato."),
 it("Ein Problem im Homeoffice ist, dass …",["viele Menschen weniger arbeiten.","die Arbeitszeit oft länger wird.","der Weg zur Arbeit länger dauert."],1,"«dass sie zu Hause länger arbeitet als im Büro»."),
 it("Die Idee für das neue Angebot hatten …",["ältere Mitarbeiter der Bibliothek.","junge Leute von der Universität.","Handwerker aus der Stadt."],1,"«eine Gruppe Studierender». La directora solo lo explica."),
 it("Wer ein Gerät ausleihen will, …",["muss eine Gebühr bezahlen.","muss vorher einen Kurs besuchen.","kann es eine Woche behalten."],2,"«nach einer Woche zurückbringen». La explicación es opcional («Wer möchte») y es gratis."),
 it("Was plant die Bibliothek?",["Sie will mehr verschiedene Dinge anbieten.","Sie will keine Bohrmaschinen mehr verleihen.","Sie will ab dem Sommer Geld verlangen."],0,"«Ab dem Sommer sollen auch Spiele und Campingausrüstung dazukommen».")]},
{"titulo":"Teil 3","consigna":"Lesen Sie die Situationen 13 bis 19 und die Anzeigen a bis j. Welche Anzeige passt zu welcher Situation? Sie können jede Anzeige nur einmal verwenden. Die Anzeige aus dem Beispiel können Sie nicht mehr verwenden. Für eine Situation gibt es keine passende Anzeige. Wählen Sie hier 0.","texto":"""a  Sprachschule Lingua
Intensivkurse Englisch für Berufstätige, abends und samstags. Kleine Gruppen, höchstens acht Personen. Mit Vorbereitung auf Gespräche mit Kunden und Kollegen. Eine Probestunde ist kostenlos, der nächste Kurs beginnt im März.

b  Kochschule Pfeffer
Vegetarisch kochen für Anfänger: vier Abende, mittwochs 18–21 Uhr. Alle Zutaten inklusive. Sie kochen in kleinen Teams und essen danach gemeinsam. Bitte bringen Sie eine Schürze mit.

c  Babysitter-Service Sonnenschein
Wir vermitteln zuverlässige Babysitter, auch kurzfristig und am Wochenende. Alle sprechen mindestens zwei Sprachen und haben einen Kurs in Erster Hilfe gemacht. Rufen Sie uns an, auch abends.

d  Fahrschule Müller
Führerschein in den Sommerferien: Intensivkurs in drei Wochen. Theorie am Vormittag, Fahrstunden am Nachmittag. Anmeldung ab 17 Jahren, bitte bis Ende Mai.

e  Tanzschule Rhythmus
Salsa für Paare, freitags 20 Uhr. Auch ohne Vorkenntnisse. In acht Wochen lernen Sie die wichtigsten Schritte. Danach können Sie bei unserer großen Sommerparty mittanzen.

f  Umzüge Stark
Wir helfen beim Umzug – mit Transporter und Möbelpackern. Günstige Preise unter der Woche. Auch Kartons können Sie bei uns leihen. Schicken Sie uns eine Liste Ihrer Sachen, dann nennen wir Ihnen den Preis.

g  Computerhilfe 60plus
Geduldige Studierende erklären Seniorinnen und Senioren Handy und Computer – bei Ihnen zu Hause. Sie bestimmen das Tempo und dürfen alles dreimal fragen. Die erste halbe Stunde kostet nichts.

h  Fitnessstudio Aktiv
Rückenkurs mit Physiotherapeutin, dienstags 10 Uhr. Wird von vielen Krankenkassen bezahlt. Wir üben mit Matten und kleinen Bällen. Bitte bringen Sie bequeme Kleidung und ein Handtuch mit.

i  Markthalle
Möbel, Lampen und Geschirr aus zweiter Hand – jeden Samstag. Über fünfzig Verkäufer erwarten Sie von 8 bis 14 Uhr. Große Stücke bringen wir gegen einen kleinen Aufpreis nach Hause.

j  Nachhilfe Schulfit
Mathe und Deutsch für Schülerinnen und Schüler der Klassen 5 bis 10, in kleinen Gruppen. Der Unterricht findet zweimal pro Woche am Nachmittag statt. Unsere Lehrkräfte sprechen auch regelmäßig mit den Eltern.""",
 "beispiel":it("Ihre Nachbarin möchte endlich Auto fahren lernen, hat aber nur im August Zeit.",["d"],0),
 "items":[
 it("Ihr Onkel (72) hat ein neues Smartphone und weiß nicht, wie man es benutzt.",T3OPC,t3("g"),"Ayuda con el móvil para mayores, en casa."),
 it("Eine Kollegin hat oft Rückenschmerzen und möchte etwas dagegen tun.",T3OPC,t3("h"),"Rückenkurs con fisioterapeuta."),
 it("Ein Freund zieht in eine neue Wohnung und braucht noch günstige Möbel.",T3OPC,t3("i"),"Muebles de segunda mano. La f es la trampa: ayuda con la mudanza, pero no vende muebles."),
 it("Ihre Schwester und ihr Mann möchten zusammen ein neues Hobby anfangen.",T3OPC,t3("e"),"Salsa para parejas y sin experiencia previa."),
 it("Ein Bekannter möchte Spanisch lernen, hat aber nur am Wochenende Zeit.",T3OPC,t3("0"),"La a es de inglés, no de español: ninguna encaja."),
 it("Ihr Sohn (14) hat schlechte Noten in Mathematik.",T3OPC,t3("j"),"Clases de matemáticas para cursos 5 a 10."),
 it("Ein Freund isst kein Fleisch mehr und möchte lernen, gesunde Gerichte zu kochen.",T3OPC,t3("b"),"Cocina vegetariana para principiantes.")]},
{"titulo":"Teil 4","consigna":"Lesen Sie die Texte 20 bis 26. Wählen Sie: Ist die Person für ein Handyverbot an Schulen?","texto":"""In einer Zeitschrift lesen Sie Kommentare zu einem Artikel über Handyverbote an Schulen.

Beispiel · Markus, 42
Als Vater sehe ich jeden Tag, wie sehr mein Sohn am Handy hängt. In der Schule sollte er sich auf den Unterricht konzentrieren. Deshalb finde ich ein Verbot richtig. Zu Hause gibt es bei uns auch Regeln: Beim Essen und nach neun Uhr abends liegt das Gerät im Flur. Das hat am Anfang Streit gegeben, jetzt klappt es gut.

20 · Lena, 16
Ich verstehe die Lehrer, aber ein komplettes Verbot ist übertrieben. Wir benutzen das Handy auch im Unterricht, zum Beispiel als Wörterbuch oder für kurze Recherchen. Man sollte lieber lernen, vernünftig damit umzugehen. Neulich haben wir in Erdkunde zum Beispiel eine Karte mit den Vulkanen in Italien gesucht und in fünf Minuten mehr gelernt als sonst in einer ganzen Stunde.

21 · Bernd Abel, 55, Lehrer
Seit unsere Schule die Handys morgens einsammelt, reden die Schüler in den Pausen wieder miteinander. Das ist ein großer Gewinn, und ich möchte nicht mehr zurück. Am Anfang haben sich viele beschwert, auch einige Eltern. Heute spielen die Kleinen in der großen Pause wieder Fußball, und im Lehrerzimmer ist die Stimmung besser.

22 · Sandra, 38
Mein Kind hat einen langen Schulweg. Ich muss es erreichen können, wenn der Bus ausfällt oder etwas passiert. Ein Verbot macht mir ehrlich gesagt Angst. Letzten Winter stand meine Tochter fast eine Stunde im Schnee an der Haltestelle. Zum Glück konnte sie mich anrufen, und ich habe sie sofort abgeholt.

23 · Tobias, 19
Ich bin froh, dass ich in meiner Schulzeit noch kein Smartphone hatte. Bei meinen jüngeren Geschwistern sehe ich, wie schwer es ihnen fällt, sich länger auf etwas zu konzentrieren. Die Schule sollte ein Ort ohne Handy sein. Mein kleiner Bruder schaut beim Lesen nach jeder Seite nach, ob ihm jemand geschrieben hat. Für ein dünnes Buch hat er so fast drei Monate gebraucht.

24 · Aylin Kaya, 47
Verbote bringen nichts, die Kinder finden immer einen Weg. Viel wichtiger ist, dass die Eltern zu Hause ein gutes Vorbild sind. Bei uns in der Familie schaltet deshalb auch mein Mann sein Telefon aus, wenn wir zusammen am Tisch sitzen. Dann muss man gar nicht mehr viel diskutieren.

25 · Jonas, 15
Klar nervt es manchmal, aber ehrlich: Ohne Handy lerne ich im Unterricht mehr. Seit es bei uns verboten ist, sind meine Noten besser geworden. In den ersten zwei Wochen war es komisch, und ich habe ständig in meine leere Tasche gegriffen. Jetzt vergesse ich manchmal sogar nach der Schule, es wieder einzuschalten.

26 · Dr. Ute Weiß, 51, Psychologin
Studien zeigen, dass Handys in der Klasse die Konzentration stören. Ich halte es trotzdem für falsch, sie ganz zu verbieten. Klare Regeln für bestimmte Zeiten wären die bessere Lösung. Man könnte zum Beispiel vereinbaren, dass alle ihr Gerät in der großen Pause benutzen dürfen, sonst aber nicht. An einigen Schulen funktioniert das bereits sehr gut.""",
 "beispiel":jn("Markus",True),
 "items":[
 jn("Lena",False,"«ein komplettes Verbot ist übertrieben»."),
 jn("Bernd Abel",True,"Desde que recogen los móviles hablan en el recreo: «ich möchte nicht mehr zurück»."),
 jn("Sandra",False,"Necesita localizar a su hijo: «Ein Verbot macht mir Angst»."),
 jn("Tobias",True,"«Die Schule sollte ein Ort ohne Handy sein»."),
 jn("Aylin Kaya",False,"«Verbote bringen nichts»."),
 jn("Jonas",True,"Aunque le molesta, dice que aprende más y saca mejores notas."),
 jn("Dr. Ute Weiß",False,"Trampa: da un argumento a favor, pero luego dice «trotzdem für falsch, sie ganz zu verbieten».")]},
{"titulo":"Teil 5","consigna":"Lesen Sie die Aufgaben 27 bis 30 und den Text dazu. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.","texto":"""Hausordnung · Wohnanlage Lindenhof

1. Ruhezeiten
Von 22 bis 7 Uhr sowie sonntags und an Feiertagen ganztägig ist auf Ruhe zu achten. Musik und Fernseher sind in dieser Zeit auf Zimmerlautstärke zu stellen. Möchten Sie ausnahmsweise länger feiern, informieren Sie bitte Ihre Nachbarn einige Tage vorher mit einem Aushang.

2. Treppenhaus und Keller
Fahrräder, Kinderwagen und Schuhe dürfen nicht im Treppenhaus abgestellt werden. Für Fahrräder steht der Fahrradraum im Keller zur Verfügung; Kinderwagen können im Raum neben dem Eingang abgestellt werden. Diese Regel gilt aus Gründen der Sicherheit, denn das Treppenhaus ist bei einem Brand der einzige Fluchtweg. Gegenstände, die dort länger stehen, werden vom Hausmeister entfernt.

3. Müll
Der Müll ist nach Papier, Verpackungen, Bio- und Restmüll zu trennen. Sperrmüll (z. B. alte Möbel) darf nicht neben die Mülltonnen gestellt werden; er wird nach Anmeldung bei der Stadt kostenlos abgeholt. Die Tonnen werden dienstags geleert. Glas gehört in die Container am Supermarkt und nicht in den Restmüll.

4. Grillen
Grillen auf den Balkonen ist nur mit Elektrogrills erlaubt. Im Garten hinter dem Haus darf von Mai bis September auch mit Holzkohle gegrillt werden. Achten Sie bitte darauf, dass der Rauch niemanden stört, und räumen Sie den Platz danach auf.

5. Waschküche
Die Waschmaschinen im Keller können von 7 bis 20 Uhr benutzt werden. Bitte tragen Sie sich vorher in den Plan an der Tür ein. Pro Haushalt sind höchstens zwei Termine in der Woche möglich. Leeren Sie die Maschine gleich nach dem Ende, damit die nächste Person pünktlich beginnen kann.

6. Schäden
Schäden in der Wohnung oder im Haus melden Sie bitte sofort der Hausverwaltung (Tel. 0761 / 23 45 67). In dringenden Fällen, zum Beispiel bei einem Wasserschaden am Wochenende, erreichen Sie unseren Notdienst unter der Nummer, die im Eingang aushängt.""",
 "items":[
 it("Wo dürfen Kinderwagen stehen?",["im Treppenhaus","im Fahrradraum","in einem Raum neben dem Eingang"],2,"Punto 2: «Kinderwagen können im Raum neben dem Eingang abgestellt werden». El cuarto de bicis es la trampa."),
 it("Alte Möbel …",["darf man am Abend vorher neben die Mülltonnen stellen.","werden abgeholt, wenn man das bei der Stadt anmeldet.","muss man selbst wegbringen."],1,"«nach Anmeldung bei der Stadt kostenlos abgeholt»."),
 it("Mit Holzkohle grillen darf man …",["auf dem Balkon.","im Sommer im Garten.","gar nicht."],1,"De mayo a septiembre en el jardín. En el balcón solo eléctrica."),
 it("Wer die Waschmaschine benutzen möchte, …",["muss sich vorher in einen Plan eintragen.","kann das auch spät am Abend tun.","muss vorher bei der Hausverwaltung anrufen."],0,"«Bitte tragen Sie sich vorher in den Plan an der Tür ein». Solo hasta las 20 h.")]}]}

b1_hoeren={"id":"goethe-b1-hoeren-1","examen":"goethe","nivel":"B1","modulo":"hoeren","titulo":"Modellsatz 1","minutos":40,"teile":[
{"titulo":"Teil 1","consigna":"Sie hören nun fünf kurze Texte. Sie hören jeden Text zweimal. Zu jedem Text lösen Sie zwei Aufgaben. Wählen Sie bei jeder Aufgabe die richtige Lösung.",
 "items":[
 rf("Martin ruft an, weil sich die Uhrzeit geändert hat.",True,"El partido empieza a las 14:30 y no a las 15:00.") | {"audio":A("b1h1-1",2,[["M1","Hallo Sabine, hier ist Martin. Du, wegen Samstag: Das Fußballspiel fängt nicht um drei an, sondern schon um halb drei. Ich hole dich dann um zwei ab, nicht um halb drei, wie wir gesagt hatten. Ach, und kannst du bitte deine Kamera mitbringen? Meine ist kaputt. Bis Samstag! Ach so, und zieh dich warm an, im Stadion ist es immer so windig. Danach können wir noch irgendwo etwas essen."]],"Text 1")},
 it("Martin holt Sabine ab um …",["14 Uhr.","14.30 Uhr.","15 Uhr."],0,"«Ich hole dich dann um zwei ab». 14:30 es el partido y la hora antigua de recogida."),
 rf("Auf der A5 gibt es einen Stau wegen einer Baustelle.",False,"El atasco es por un accidente («nach einem Unfall»).") | {"audio":A("b1h1-2",2,[["N1","Und jetzt die Verkehrsmeldungen. Auf der A5 zwischen Karlsruhe und Freiburg gibt es nach einem Unfall einen Stau von etwa zwölf Kilometern. Die Polizei empfiehlt, ab Offenburg über die B3 zu fahren. In der Freiburger Innenstadt ist wegen des Weihnachtsmarktes die Kaiser-Joseph-Straße bis Sonntag für Autos gesperrt. Nutzen Sie bitte die Parkplätze am Stadtrand, von dort fahren alle zehn Minuten Straßenbahnen ins Zentrum. Wir wünschen Ihnen eine gute Fahrt."]],"Text 2")},
 it("Was ist in der Freiburger Innenstadt?",["Ein Unfall.","Eine Straße ist gesperrt.","Der Weihnachtsmarkt ist geschlossen."],1,"La Kaiser-Joseph-Straße está cerrada a los coches por el mercado navideño."),
 rf("Der Zug fährt heute nicht weiter als bis Frankfurt.",True,"«endet dieser Zug heute in Frankfurt».") | {"audio":A("b1h1-3",2,[["F2","Sehr geehrte Fahrgäste, in wenigen Minuten erreichen wir Frankfurt Hauptbahnhof. Wegen einer Störung endet dieser Zug heute in Frankfurt. Reisende nach Würzburg und Nürnberg nehmen bitte den ICE 725 um 16 Uhr 12 von Gleis 9. Ihre Fahrkarten bleiben gültig. Das Bordrestaurant ist ab sofort geschlossen. Bei Fragen wenden Sie sich bitte an unsere Mitarbeiter am Bahnsteig. Wir bitten um Entschuldigung und wünschen Ihnen trotzdem eine angenehme Weiterreise."]],"Text 3")},
 it("Fahrgäste nach Nürnberg sollen …",["eine neue Fahrkarte kaufen.","einen anderen Zug nehmen.","im Bordrestaurant warten."],1,"El ICE 725 de las 16:12. Los billetes siguen valiendo; el restaurante cierra."),
 rf("Im Museum kann man sehen, wie die Menschen früher gearbeitet haben.",True,"Artesanos enseñan cómo se hacía el pan y los cestos.") | {"audio":A("b1h1-4",2,[["M2","Sie wollten schon immer wissen, wie das Leben vor hundert Jahren war? Dann besuchen Sie am kommenden Wochenende das Freilichtmuseum Neuhausen. Bei den Aktionstagen zeigen Handwerker, wie man früher Brot gebacken und Körbe geflochten hat. Kinder unter zwölf haben freien Eintritt, Erwachsene zahlen acht Euro. Das Museum ist am Samstag und Sonntag von zehn bis achtzehn Uhr geöffnet. Am besten kommen Sie mit dem Bus, denn der Parkplatz ist klein."]],"Text 4")},
 it("Wie viel bezahlt ein Kind von zehn Jahren?",["nichts","8 Euro","4 Euro"],0,"«Kinder unter zwölf haben freien Eintritt»."),
 rf("Der Techniker kommt wie geplant am Dienstag.",False,"Está enfermo; proponen el jueves.") | {"audio":A("b1h1-5",2,[["F3","Guten Tag, Herr Peters, hier spricht Frau Lang von der Firma Elektro Hansen. Sie hatten uns wegen Ihrer Waschmaschine angerufen. Unser Techniker kann leider nicht wie geplant am Dienstag kommen, er ist krank. Wir schlagen Donnerstag zwischen acht und zwölf Uhr vor. Wenn Ihnen das nicht passt, rufen Sie uns bitte bis morgen Mittag an. Sonst kommt der Techniker am Donnerstag. Bitte räumen Sie den Platz vor der Maschine frei. Auf Wiederhören."]],"Text 5")},
 it("Was soll Herr Peters tun, wenn er am Donnerstag keine Zeit hat?",["Nichts.","Bis morgen Mittag anrufen.","Eine E-Mail schreiben."],1,"«rufen Sie uns bitte bis morgen Mittag an». Si no hace nada, el técnico viene el jueves.")]},
{"titulo":"Teil 2","consigna":"Sie hören einen Text. Sie hören den Text einmal. Dazu lösen Sie fünf Aufgaben. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c. Sie nehmen an einer Führung durch ein Museum teil.",
 "audio":A("b1h2",1,[["F1","Herzlich willkommen im Schokoladenmuseum! Mein Name ist Anna Weber, und ich begleite Sie heute durch unsere Ausstellung. Die Führung dauert etwa eine Stunde. Bevor wir anfangen, noch ein paar Informationen: Ihre Jacken und Taschen können Sie unten in den Schließfächern lassen. Die kosten nichts, Sie brauchen nur eine Ein-Euro-Münze, die Sie danach zurückbekommen. Fotografieren ist überall erlaubt, nur nicht mit Blitz. Und noch eine Bitte: Essen und Trinken ist in den Ausstellungsräumen nicht erlaubt, auch wenn es dort überall so gut riecht. Wer eine Pause braucht, findet am Eingang ein kleines Café mit Blick auf den Fluss."],["F1","Wir beginnen im ersten Stock mit der Geschichte des Kakaos. Sie werden sehen, dass die Menschen in Mittelamerika Kakao schon vor über dreitausend Jahren getrunken haben, allerdings nicht süß, sondern scharf, mit Chili. Danach gehen wir ins Gewächshaus, wo echte Kakaobäume wachsen. Dort ist es sehr warm und feucht, also wundern Sie sich nicht, wenn Ihre Brille beschlägt. Das ist in einer Minute wieder vorbei. Vorher sehen Sie noch einige alte Tassen und Kannen, aus denen reiche Familien in Europa vor dreihundert Jahren ihre Schokolade getrunken haben. Damals war sie so teuer, dass sich normale Menschen sie gar nicht leisten konnten. Viele haben sie nur in der Apotheke bekommen, als Medizin gegen Müdigkeit und Bauchschmerzen. Erst als es Maschinen und billigeren Zucker gab, wurde aus dem Luxus ein Produkt für alle."],["F1","Im zweiten Stock zeige ich Ihnen dann unsere kleine Schokoladenfabrik. Hier können Sie zusehen, wie Schokolade hergestellt wird, und natürlich auch probieren. Am Ende der Führung können Sie in unserem Shop im Erdgeschoss Ihre eigene Schokolade gestalten. Das dauert etwa zwanzig Minuten und kostet sechs Euro. Wenn Sie das machen möchten, sagen Sie mir bitte schon jetzt Bescheid, damit ich Plätze reservieren kann. Beim letzten Mal waren nämlich alle schnell vergeben, und einige Kinder waren sehr enttäuscht. Sie können zwischen weißer, heller und dunkler Schokolade wählen und dann Nüsse, Früchte oder sogar getrocknete Blumen darauf legen. Danach muss alles eine Viertelstunde kalt werden. In dieser Zeit können Sie sich noch einen kurzen Film über die Arbeit der Kakaobauern in Ghana ansehen, den ich Ihnen sehr empfehle. So, gibt es jetzt noch Fragen? Nein? Dann folgen Sie mir bitte, hier vorne geht es die Treppe hinauf. Für den Kinderwagen gibt es links einen Aufzug."]],"Führung"),
 "items":[
 it("Die Schließfächer …",["kosten einen Euro.","sind kostenlos.","sind im ersten Stock."],1,"Hace falta una moneda de un euro, pero se devuelve: «Die kosten nichts»."),
 it("Im Museum darf man …",["nicht fotografieren.","ohne Blitz fotografieren.","nur im Shop fotografieren."],1,"«Fotografieren ist überall erlaubt, nur nicht mit Blitz»."),
 it("Die Menschen in Mittelamerika haben Kakao früher …",["mit Zucker getrunken.","scharf getrunken.","nur gegessen."],1,"«nicht süß, sondern scharf, mit Chili»."),
 it("Im Gewächshaus …",["ist es kalt.","darf man keine Brille tragen.","ist die Luft warm und feucht."],2,"«sehr warm und feucht»: por eso se empañan las gafas."),
 it("Wer seine eigene Schokolade machen möchte, …",["soll es der Führerin gleich sagen.","muss zwanzig Euro bezahlen.","muss in den zweiten Stock gehen."],0,"«sagen Sie mir bitte schon jetzt Bescheid». Cuesta 6 € y dura 20 minutos, en la planta baja.")]},
{"titulo":"Teil 3","consigna":"Sie hören ein Gespräch. Sie hören das Gespräch einmal. Dazu lösen Sie sieben Aufgaben. Wählen Sie: Sind die Aussagen Richtig oder Falsch? Sie sitzen in einem Café und hören, wie sich zwei Bekannte unterhalten.",
 "audio":A("b1h3",1,[["M1","Clara! Schön, dich zu sehen. Wie geht's dir denn in München?"],["F1","Hallo Jan! Ganz gut, danke. Am Anfang war es nicht leicht. Ich kannte dort ja niemanden, und die Wohnungssuche war schrecklich. Manchmal bin ich am Sonntag allein durch die Stadt gelaufen und habe mich gefragt, ob das wirklich eine gute Idee war."],["M1","Hast du jetzt eine Wohnung?"],["F1","Ja, endlich. Die ersten zwei Monate habe ich bei einer Kollegin gewohnt. Jetzt habe ich eine kleine Zweizimmerwohnung, nicht weit vom Büro. Ziemlich teuer, aber ich kann zu Fuß zur Arbeit gehen. Fünfundvierzig Besichtigungen, stell dir das vor! Bei einer standen über hundert Leute auf der Treppe. Am Ende hat mir eine ältere Dame geholfen, die im gleichen Haus wohnt wie meine Kollegin. Ihr Neffe ist gerade ausgezogen, und sie hat einfach den Vermieter angerufen."],["M1","Da hast du ja richtig Glück gehabt."],["F1","Ja, ohne sie würde ich wahrscheinlich immer noch suchen."],["M1","Und die Arbeit? Gefällt sie dir?"],["F1","Sehr. Das Team ist super, und ich kann viel selbst entscheiden. Nur die Arbeitszeiten sind manchmal lang, besonders wenn wir ein Projekt abschließen müssen. Letzten Monat habe ich zweimal bis zehn Uhr abends am Schreibtisch gesessen. Aber dafür kann ich dann an einem anderen Tag später kommen. In meiner alten Firma musste ich bei jeder Kleinigkeit den Chef fragen, das fehlt mir überhaupt nicht."],["M1","Und was machst du in deiner Freizeit?"],["F1","Ich habe angefangen, in einem Chor zu singen. Da habe ich auch die meisten meiner Freunde kennengelernt. Und am Wochenende fahre ich oft in die Berge. Wir proben immer mittwochs, und danach gehen alle noch in ein kleines Lokal um die Ecke."],["M1","Du und singen? In der Schule wolltest du doch nie!"],["F1","Ich weiß, ich habe es selbst nicht geglaubt. Eine Nachbarin hat mich einfach mitgenommen. Im Dezember treten wir sogar in einer Kirche auf, und ich habe jetzt schon furchtbare Angst davor."],["M1","Das klingt toll. Ich bin ein bisschen neidisch. Bei mir ist alles wie immer. Aufstehen, arbeiten, essen, schlafen. Sogar das Café hier an der Ecke hat noch die gleichen Stühle."],["F1","Ach komm, Jan, du hast doch gerade eine Weiterbildung angefangen, oder?"],["M1","Ja, zum Projektmanager. Aber das ist neben der Arbeit ganz schön viel. Ich lerne jeden Abend. Und am Samstag ist auch noch oft Unterricht. Meine Freundin beschwert sich schon, dass sie mich kaum noch sieht. Aber im Juni habe ich die Prüfung, dann ist es zum Glück vorbei."],["F1","Und danach? Bekommst du dann eine bessere Stelle?"],["M1","Das hoffe ich. Mein Chef hat so etwas gesagt, aber versprochen hat er nichts. Wenn nicht, muss ich mich eben woanders bewerben."],["F1","Du, wenn du mal eine Pause brauchst: Besuch mich doch in München! Ich habe jetzt ein Gästezimmer … na ja, eigentlich ist es mein Arbeitszimmer, aber da steht ein Sofa."],["M1","Gern, vielleicht im Frühling. Bis dahin habe ich wenigstens den schwersten Teil hinter mir. Darf ich Lisa mitbringen?"],["F1","Natürlich, ich habe sie ja ewig nicht gesehen! Dann zeige ich euch den See, und wir gehen wandern. Nur schnarchen darfst du nicht, die Wände sind ganz dünn."],["M1","Das kann ich leider nicht versprechen! So, jetzt musst du mir aber noch erzählen, wie lange du hier bist."],["F1","Bis Sonntag. Meine Eltern haben mich ganz für sich reserviert, aber morgen Abend könnte ich mich für zwei Stunden davonschleichen."]],"Gespräch"),
 "items":[
 rf("Clara hatte in München zuerst Probleme, eine Wohnung zu finden.",True,"«die Wohnungssuche war schrecklich»."),
 rf("Clara wohnt zurzeit bei einer Kollegin.",False,"Eso fueron los dos primeros meses; ahora tiene su piso."),
 rf("Clara braucht für den Weg zur Arbeit kein Verkehrsmittel.",True,"«ich kann zu Fuß zur Arbeit gehen»."),
 rf("Clara arbeitet nie länger als acht Stunden am Tag.",False,"«die Arbeitszeiten sind manchmal lang»."),
 rf("Clara hat ihre Freunde vor allem im Chor kennengelernt.",True,"«Da habe ich auch die meisten meiner Freunde kennengelernt»."),
 rf("Jan macht zurzeit eine Weiterbildung.",True,"«zum Projektmanager … Ich lerne jeden Abend»."),
 rf("Clara hat ein eigenes Gästezimmer.",False,"Se corrige: «eigentlich ist es mein Arbeitszimmer» con un sofá.")]},
{"titulo":"Teil 4","consigna":"Sie hören eine Diskussion. Sie hören die Diskussion zweimal. Dazu lösen Sie acht Aufgaben. Ordnen Sie die Aussagen zu: Wer sagt was? Die Moderatorin der Radiosendung „Forum am Abend“ diskutiert mit Bernd Ludwig, Lehrer, und Petra Kern, Unternehmerin, über ein Pflichtjahr für junge Leute.",
 "audio":A("b1h4",2,[["F1","Guten Abend und willkommen zu „Forum am Abend“. Unser Thema heute: Sollte ein soziales Jahr nach der Schule Pflicht für alle werden? Bei mir sind Bernd Ludwig, Lehrer an einem Gymnasium, und Petra Kern, Inhaberin einer Softwarefirma. Herr Ludwig, Sie sind für eine Pflicht. Warum?"],["M1","Ja, ich finde, ein Pflichtjahr würde unserer Gesellschaft guttun. Viele meiner Schüler wissen nach dem Abitur nicht, was sie studieren sollen. Ein Jahr im Krankenhaus oder im Altenheim hilft ihnen, sich selbst besser kennenzulernen. Jedes Jahr im Mai sitzen sie vor mir und zucken mit den Schultern. Dann fangen sie irgendetwas an, und nach zwei Semestern brechen sie es wieder ab."],["F1","Frau Kern, Sie sehen das anders."],["F2","Ja. Ich halte nichts von Zwang. Wer freiwillig in einem Krankenhaus arbeitet, macht das mit Motivation. Wer gezwungen wird, nicht unbedingt. Außerdem suchen wir in meiner Branche dringend Fachkräfte. Das merkt am Ende auch der Patient im Bett. Wenn junge Leute ein Jahr später ins Berufsleben einsteigen, ist das für die Wirtschaft ein Problem."],["F1","Das Argument mit der Wirtschaft höre ich oft. Aber gerade in der Pflege fehlen doch auch Leute."],["M1","Genau. Und ich meine nicht, dass die jungen Leute ausgebildete Pflegekräfte ersetzen sollen. Sie sollen helfen, zum Beispiel mit älteren Menschen spazieren gehen oder ihnen vorlesen. Dafür hat das Personal heute keine Zeit. Meine Mutter lebt seit zwei Jahren in einem Heim. Wenn dort jemand eine halbe Stunde mit ihr Karten spielt, erzählt sie noch eine Woche später davon."],["F1","Aber was sagen Sie einem Achtzehnjährigen, der mit alten Menschen einfach nichts anfangen kann?"],["M1","Dem sage ich, dass es viele Möglichkeiten gibt. Er kann in einem Sportverein mit Kindern trainieren, im Wald Bäume pflanzen oder bei der Feuerwehr mitmachen."],["F2","Das verstehe ich. Trotzdem: Man sollte lieber die Berufe in der Pflege besser bezahlen. Mir gefällt nicht, dass die Jungen nun ein Problem lösen sollen, das die Politik zwanzig Jahre lang nicht gelöst hat. Dann hätten wir auch genug Personal."],["F1","In einer Umfrage haben sich übrigens über sechzig Prozent der Deutschen für ein Pflichtjahr ausgesprochen. Bei den jungen Leuten selbst war es allerdings nur ein Drittel. Herr Ludwig, enttäuscht Sie das?"],["M1","Nein, überhaupt nicht. Mit achtzehn möchte man endlich frei sein, das war bei mir auch so. Aber fragen Sie die jungen Leute nach dem Jahr! Fast alle, die freiwillig ein soziales Jahr gemacht haben, sagen, dass es eine wichtige Erfahrung war. Eine frühere Schülerin von mir wollte immer Architektin werden. Nach zwölf Monaten in einem Krankenhaus hat sie sich für Medizin entschieden."],["F2","Da bin ich ganz bei Ihnen: Die Erfahrung ist wertvoll. Ich selbst habe nach der Schule ein Jahr in einem Kindergarten in Chile gearbeitet. Aber eben freiwillig. Ich habe dort in drei Monaten mehr Spanisch gelernt als in fünf Schuljahren, und ich habe gelernt, mit sehr wenig auszukommen. Hätte mich damals der Staat dorthin geschickt, dann wäre ich sicher mit schlechter Laune angekommen."],["F1","Im Moment bekommen die Freiwilligen nur ein kleines Taschengeld und können davon kaum ein Zimmer bezahlen. Wäre es vielleicht eine Lösung, das freiwillige Jahr attraktiver zu machen, zum Beispiel mit mehr Geld?"],["F2","Mit Geld allein wird man junge Leute nicht gewinnen. Besser wären Vorteile beim Studium, etwa bei der Vergabe von Studienplätzen. Und in der Schule müsste man viel früher darüber sprechen, nicht erst ein paar Wochen vor dem Abschluss."],["F1","Herr Ludwig, tun Sie das denn an Ihrer Schule?"],["M1","Ja, wir laden jeden Herbst ehemalige Schüler ein, die von ihrem Jahr erzählen. Das wirkt besser als jede Broschüre. Das wäre vielleicht ein Anfang. Aber wissen Sie, wer zu solchen Abenden kommt? Immer dieselben zwanzig, die sich sowieso schon engagieren."],["F1","Frau Kern, würden Sie jemanden einstellen, der so ein Jahr gemacht hat?"],["F2","Sofort! Solche Bewerber sind meistens selbstständiger als andere. Ich habe gerade eine junge Frau eingestellt, die vorher auf einer Insel Vögel gezählt hat, und sie ist hervorragend."],["M1","Sehen Sie, da haben wir doch etwas gemeinsam. Aber ich bleibe dabei: Nur mit einer Pflicht erreichen wir wirklich alle."],["F1","Dann danke ich Ihnen beiden für das Gespräch und wünsche unseren Hörerinnen und Hörern noch einen schönen Abend."]],"Diskussion"),
 "beispiel":it("Junge Menschen lernen in einem sozialen Jahr viel über sich selbst.",["Moderatorin","Bernd Ludwig","Petra Kern"],1),
 "items":[
 it("Wer etwas freiwillig macht, ist motivierter.",["Moderatorin","Bernd Ludwig","Petra Kern"],2,"Kern: «Wer freiwillig … macht das mit Motivation»."),
 it("Wenn junge Leute später anfangen zu arbeiten, fehlen den Firmen Mitarbeiter.",["Moderatorin","Bernd Ludwig","Petra Kern"],2,"Kern habla de los Fachkräfte que faltan en su sector."),
 it("Die jungen Helfer sollen keine Fachkräfte ersetzen.",["Moderatorin","Bernd Ludwig","Petra Kern"],1,"Ludwig: «nicht, dass die jungen Leute ausgebildete Pflegekräfte ersetzen sollen»."),
 it("Pflegeberufe sollten besser bezahlt werden.",["Moderatorin","Bernd Ludwig","Petra Kern"],2,"Kern: «die Berufe in der Pflege besser bezahlen»."),
 it("Die meisten Deutschen sind für ein Pflichtjahr, die jungen Leute aber nicht.",["Moderatorin","Bernd Ludwig","Petra Kern"],0,"Es el dato de la encuesta que da la moderadora."),
 it("Fast alle Freiwilligen sehen ihr Jahr später positiv.",["Moderatorin","Bernd Ludwig","Petra Kern"],1,"Ludwig: «Fast alle … sagen, dass es eine wichtige Erfahrung war»."),
 it("Ich habe selbst im Ausland mit Kindern gearbeitet.",["Moderatorin","Bernd Ludwig","Petra Kern"],2,"Kern trabajó un año en una guardería en Chile."),
 it("Mit mehr Geld könnte man das freiwillige Jahr interessanter machen.",["Moderatorin","Bernd Ludwig","Petra Kern"],0,"Lo propone la moderadora; Kern lo rechaza («Mit Geld allein…») y prefiere ventajas en el estudio.")]}]}

REV_B1G=["Están todos los puntos de la tarea","Registro correcto: du con amigos, Sie en la carta formal","Conectores y orden del verbo (weil, dass, deshalb, außerdem, trotzdem)","Aufgabe 2: opinión con argumentos (Meiner Meinung nach…, einerseits… andererseits…)","Número de palabras cercano al pedido"]
b1_schreiben={"id":"goethe-b1-schreiben-1","examen":"goethe","nivel":"B1","modulo":"schreiben","titulo":"Modellsatz 1","minutos":60,"teile":[
{"titulo":"Aufgabe 1","consigna":"Sie sind vor kurzem in eine neue Wohnung umgezogen. Ihre Freundin Maria hat Sie noch nicht besucht. Schreiben Sie Maria eine E-Mail (circa 80 Wörter). Schreiben Sie etwas zu allen drei Punkten. Achten Sie auf den Textaufbau (Anrede, Einleitung, Reihenfolge der Inhaltspunkte, Schluss). Zeit: 20 Minuten.","escribir":{"puntos":["Beschreiben Sie: Wie ist die neue Wohnung?","Begründen Sie: Warum sind Sie umgezogen?","Machen Sie einen Vorschlag für ein Treffen."],"palabras":[70,100],"modelo":"Liebe Maria,\nwie geht es dir? Ich habe mich lange nicht gemeldet, weil ich vor drei Wochen umgezogen bin. Meine alte Wohnung war zu klein, und der Weg zur Arbeit hat fast eine Stunde gedauert. Jetzt wohne ich nur zehn Minuten vom Büro entfernt. Die neue Wohnung hat drei Zimmer, einen kleinen Balkon und eine helle Küche. Am meisten gefällt mir, dass direkt vor dem Haus ein Park liegt. Hast du Lust, mich am nächsten Wochenende zu besuchen? Dann koche ich für uns!\nLiebe Grüße\nAna","revision":REV_B1G}},
{"titulo":"Aufgabe 2","consigna":"Sie haben im Fernsehen eine Diskussionssendung zum Thema „Handys in der Schule“ gesehen. Im Online-Gästebuch der Sendung finden Sie folgende Meinung:\n\nLena: „Handys haben in der Schule nichts zu suchen. Die Schüler sind sowieso den ganzen Tag online. Wenigstens im Unterricht sollten sie sich auf etwas anderes konzentrieren.“\n\nSchreiben Sie nun Ihre Meinung (circa 80 Wörter). Zeit: 25 Minuten.","escribir":{"puntos":["Reagieren Sie auf Lenas Meinung.","Nennen Sie Argumente für und gegen ein Verbot.","Sagen Sie, was Sie vorschlagen."],"palabras":[70,100],"modelo":"Ich verstehe Lenas Meinung, aber ich sehe das etwas anders. Natürlich stört ein Handy im Unterricht, wenn die Schüler damit spielen oder Nachrichten schreiben. Andererseits kann man mit dem Handy auch viel lernen, zum Beispiel mit Wörterbüchern oder Lern-Apps. Außerdem müssen Eltern ihre Kinder in einem Notfall erreichen können. Meiner Meinung nach sollte man Handys deshalb nicht ganz verbieten. Besser wären klare Regeln: Im Unterricht bleibt das Handy in der Tasche, außer die Lehrerin erlaubt es.","revision":REV_B1G}},
{"titulo":"Aufgabe 3","consigna":"Ihre Kursleiterin, Frau Brenner, hat Sie zu einem Kursausflug am Samstag eingeladen. Sie können aber nicht kommen. Schreiben Sie an Frau Brenner. Entschuldigen Sie sich höflich und berichten Sie, warum Sie nicht kommen können. Schreiben Sie eine E-Mail (circa 40 Wörter). Vergessen Sie nicht die Anrede und den Gruß am Schluss. Zeit: 15 Minuten.","escribir":{"puntos":["Entschuldigen Sie sich höflich.","Berichten Sie, warum Sie nicht kommen können."],"palabras":[35,55],"modelo":"Sehr geehrte Frau Brenner,\nvielen Dank für die Einladung zum Kursausflug. Leider kann ich am Samstag nicht mitkommen, weil meine Schwester an diesem Tag heiratet. Das tut mir sehr leid. Ich wünsche Ihnen und der Gruppe viel Spaß!\nMit freundlichen Grüßen\nCarlos Ruiz","revision":REV_B1G}}]}
SETS_B1=[b1_lesen,b1_hoeren,b1_schreiben]
