# telc Deutsch B1 · Modellsatz 1 propio con el formato real:
# Leseverstehen 3 Teile/20 + Sprachbausteine 2 Teile/20 (90 min juntos), Hören 3 Teile/20 (~30 min).
L10=["a","b","c","d","e","f","g","h","i","j"]
L12X=["a","b","c","d","e","f","g","h","i","j","k","l","x"]
L15=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o"]
ABC=["a","b","c"]

telc_lesen={"id":"telc-b1-lesen-1","examen":"telc","nivel":"B1","modulo":"lesen","titulo":"Modellsatz 1","minutos":60,"teile":[
{"titulo":"Teil 1 · Globalverstehen","consigna":"Lesen Sie zuerst die zehn Überschriften. Lesen Sie dann die fünf Texte und entscheiden Sie, welche Überschrift (a–j) am besten zu welchem Text (1–5) passt.","texto":"""Überschriften
a  Weniger Fahrgäste trotz günstiger Preise
b  Ein Dorf rettet seinen Laden
c  Neue Regeln für Hunde im Park
d  Mehr Geld für Lehrlinge
e  Wenn das Handy beim Lernen stört
f  Supermarkt schließt nach 40 Jahren
g  Stadt sucht freiwillige Baumpaten
h  Bahnfahren am Wochenende billiger
i  Schulen verbieten Handys ab Herbst
j  Bäume werden gefällt

1
In Großengottern war der letzte Lebensmittelladen vor zwei Jahren geschlossen worden. Die Bewohner, vor allem die älteren, mussten seitdem für jeden Liter Milch zwölf Kilometer in die nächste Stadt fahren. Jetzt haben sich 140 Bürgerinnen und Bürger zusammengetan, Anteile gekauft und das Geschäft als Genossenschaft wieder eröffnet. Verkauft wird vor allem, was Bauern aus der Region liefern.

2
Ein Forscherteam der Universität Bonn hat untersucht, wie sich Mobiltelefone auf die Konzentration im Unterricht auswirken. Das Ergebnis: Schon wenn das Handy ausgeschaltet auf dem Tisch liegt, schneiden die Jugendlichen in Tests schlechter ab, als wenn es in der Tasche oder im Spind bleibt. Die Forscher empfehlen deshalb klare Regeln an den Schulen.

3
Viele junge Bäume in der Innenstadt haben die heißen Sommer der letzten Jahre nicht überlebt. Das Grünflächenamt kann nicht überall regelmäßig gießen. Deshalb bittet die Stadt jetzt Anwohnerinnen und Anwohner, die Pflege eines Baumes vor ihrer Haustür zu übernehmen. Wer mitmacht, bekommt eine Gießkanne und ein kleines Schild mit seinem Namen.

4
Seit Januar bekommen Auszubildende in Deutschland im ersten Lehrjahr mindestens 682 Euro im Monat. Das ist deutlich mehr als bisher. Die Gewerkschaften begrüßen die Erhöhung, viele kleine Handwerksbetriebe sind dagegen skeptisch. Sie befürchten, dass sie sich weniger Lehrlinge leisten können.

5
Obwohl das Monatsticket für Busse und Bahnen in der Region seit dem Sommer nur noch 29 Euro kostet, sind im vergangenen Halbjahr weniger Menschen mit dem öffentlichen Nahverkehr gefahren als im Vorjahr. Der Verkehrsverbund erklärt das mit den vielen Baustellen und Verspätungen. Viele Pendler seien wieder aufs Auto umgestiegen.""",
 "items":[
 it("Text 1",L10,1,"Un pueblo reabre su tienda como cooperativa. La f es la trampa: habla de cerrar, no de salvar."),
 it("Text 2",L10,4,"El móvil molesta aunque esté apagado en la mesa. La i dice algo distinto: no compara con «sin móvil»."),
 it("Text 3",L10,6,"La ciudad busca vecinos que cuiden un árbol: Baumpaten. La j (talar) no aparece."),
 it("Text 4",L10,3,"Los aprendices cobran más."),
 it("Text 5",L10,0,"Menos viajeros aunque el abono es barato. La h no encaja: no habla del fin de semana.")]},
{"titulo":"Teil 2 · Detailverstehen","consigna":"Lesen Sie den Text und die Aufgaben 6–10. Entscheiden Sie, welche Lösung (a, b oder c) richtig ist.","texto":"""Zu Hause ist, wo meine Pflanzen sind

Als Jana Werner vor fünf Jahren aus einem Dorf in Sachsen nach Frankfurt zog, fühlte sie sich in ihrer kleinen Wohnung im vierten Stock zunächst sehr einsam. „Ich kannte niemanden, und auf dem Balkon standen nur zwei leere Blumenkästen vom Vormieter“, erzählt die 31-jährige Krankenpflegerin. Weil sie von zu Hause gewohnt war, Gemüse im eigenen Garten zu haben, begann sie, auf dem Balkon Tomaten und Kräuter anzupflanzen.

Bald merkte sie, dass sie nicht die Einzige war. Auf vielen Balkonen in ihrer Straße wuchsen Pflanzen, aber jeder machte es für sich. Also hängte Jana einen Zettel im Treppenhaus auf: „Wer hat Lust, Samen und Erfahrungen zu tauschen?“ Zum ersten Treffen kamen acht Nachbarn, heute sind es über dreißig.

Inzwischen hat die Gruppe mehr erreicht als nur einen Austausch. Die Hausverwaltung erlaubte ihr vor zwei Jahren, eine ungenutzte Rasenfläche hinter dem Haus in einen Gemeinschaftsgarten umzuwandeln. Das Geld für Erde, Holz und Werkzeug sammelten die Mitglieder selbst, ein Baumarkt spendete außerdem zwei Regentonnen. „Am Anfang hatten einige Nachbarn Angst, dass es zu laut wird oder dass Ratten kommen“, sagt Jana. „Inzwischen sind gerade sie oft dabei, wenn wir im Sommer zusammen grillen.“

Wichtig ist der Gruppe, dass jeder mitmachen kann, auch ohne Erfahrung. Jeden zweiten Samstag gibt es eine kleine Gartensprechstunde, bei der ein pensionierter Gärtner Fragen beantwortet. Kinder aus dem nahen Kindergarten kommen einmal pro Woche vorbei und haben ein eigenes Beet mit Erdbeeren.

Jana arbeitet im Schichtdienst und hat nicht immer Zeit. „Das Schöne ist, dass wir uns gegenseitig helfen. Wenn ich Nachtdienst habe, gießt jemand anderes meine Pflanzen.“ Zurück aufs Dorf möchte sie nicht mehr. „Ich habe hier jetzt etwas, was ich früher nur vom Land kannte: Nachbarn, die man wirklich kennt.\"""",
 "items":[
 it("Als Jana nach Frankfurt kam, …",["hatte sie schon viele Bekannte dort.","war sie anfangs allein.","wohnte sie in einem Haus mit Garten."],1,"«fühlte sie sich … sehr einsam», «ich kannte niemanden»."),
 it("Jana hat mit dem Gärtnern angefangen, weil …",["sie das aus ihrer Heimat kannte.","der Vormieter es ihr empfohlen hatte.","sie Geld sparen wollte."],0,"Estaba acostumbrada a tener huerto en casa."),
 it("Den Gemeinschaftsgarten …",["hat die Hausverwaltung bezahlt.","haben die Nachbarn mit eigenem Geld eingerichtet.","hat ein Baumarkt gebaut."],1,"El dinero lo reunieron los miembros; el Baumarkt solo regaló dos bidones."),
 it("Die Nachbarn, die zuerst skeptisch waren, …",["haben sich beschwert.","sind heute oft dabei.","wohnen nicht mehr im Haus."],1,"«Inzwischen sind gerade sie oft dabei»."),
 it("Was sagt Jana über ihr Leben heute?",["Sie möchte in ein paar Jahren wieder aufs Land ziehen.","Sie hat keine Zeit mehr für den Garten.","Sie hat in der Stadt eine echte Nachbarschaft gefunden."],2,"«Nachbarn, die man wirklich kennt»; no quiere volver al pueblo.")]},
{"titulo":"Teil 3 · Selektives Verstehen","consigna":"Lesen Sie zuerst die Situationen 11–20 und dann die Anzeigen a–l. Welche Anzeige passt zu welcher Situation? Sie können jede Anzeige nur einmal benutzen. Für eine Situation gibt es keine passende Anzeige. In diesem Fall markieren Sie x.","texto":"""a  Gitarrenunterricht für Erwachsene – Anfänger und Wiedereinsteiger. Abends ab 19 Uhr, auch online. Musikschule Klangwerk, Tel. 0611 48 22 90
b  Nachhilfe Mathematik und Physik, Klassen 5–10. Studentin kommt zu Ihnen nach Hause. 15 € pro Stunde.
c  Ferienwohnung an der Ostsee, 2 Zimmer, 4 Personen, Haustiere erlaubt. Noch frei im August.
d  Gebrauchte Kinderfahrräder, alle geprüft und repariert. Fahrradwerkstatt „Speiche“, Mo–Fr 10–18 Uhr.
e  Kochkurs „Schnelle Küche nach Feierabend“ – 4 Abende, max. 8 Personen. Volkshochschule, Anmeldung online.
f  Wir suchen Aushilfen für unser Café am Wochenende. Erfahrung nicht nötig. Café Lindenblüte, Marktplatz 3.
g  Umzugshilfe mit Transporter – auch kurzfristig und am Wochenende. Faire Preise. Tel. 0170 33 51 84
h  Deutschkurs für Berufstätige, Niveau B1, samstags 9–13 Uhr, Sprachschule Lingua.
i  Schwimmkurs für Kinder ab 5 Jahren, mittwochs 15 Uhr, Hallenbad Nord.
j  Hotel am See: Wochenende für zwei mit Wellness und Abendessen, 189 €. Keine Haustiere.
k  Fahrradtour durch die Weinberge – geführte Tagestour mit Weinprobe, jeden Sonntag. Leihräder vorhanden.
l  Zu verschenken: Küchentisch und vier Stühle, gut erhalten. Nur Selbstabholung.""",
 "items":[
 it("Ihre Tochter (12) hat Probleme in Mathe.",L12X,1,"Nachhilfe Mathematik, cursos 5–10."),
 it("Sie möchten nach der Arbeit Gitarre lernen.",L12X,0,"Para adultos, por la tarde desde las 19 h."),
 it("Sie suchen einen Urlaub am Meer mit Ihrem Hund.",L12X,2,"Ostsee, mascotas permitidas. La j es la trampa: «Keine Haustiere»."),
 it("Sie ziehen am Samstag um und haben kein Auto.",L12X,6,"Mudanzas con furgoneta, también en fin de semana."),
 it("Ihr Sohn braucht ein Fahrrad, aber es soll nicht teuer sein.",L12X,3,"Bicis infantiles de segunda mano."),
 it("Sie möchten Ihr Deutsch für den Beruf verbessern, haben aber unter der Woche keine Zeit.",L12X,7,"Curso B1 para trabajadores, los sábados."),
 it("Sie suchen einen Nebenjob für Samstag und Sonntag.",L12X,5,"Café busca ayudantes el fin de semana."),
 it("Sie brauchen Möbel für Ihre erste Wohnung und haben wenig Geld.",L12X,11,"Mesa y sillas gratis."),
 it("Sie möchten einen Tanzkurs für Paare besuchen.",L12X,12,"Ningún anuncio de baile: x."),
 it("Sie wollen lernen, wie man nach der Arbeit schnell und gesund kocht.",L12X,4,"Kochkurs «Schnelle Küche nach Feierabend».")]}]}

telc_sprach={"id":"telc-b1-sprach-1","examen":"telc","nivel":"B1","modulo":"sprach","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie den folgenden Brief und entscheiden Sie, welches Wort (a, b oder c) in die Lücken 1–10 passt.","texto":"""Liebe Sabine,

vielen Dank für deinen Brief, (1) ___ ich mich sehr gefreut habe. Entschuldige, dass ich erst jetzt antworte, aber in den letzten Wochen hatte ich wirklich viel zu tun.

Wie du weißt, habe ich im Mai eine neue Stelle angefangen. Die Arbeit gefällt mir gut, (2) ___ der Weg ist ziemlich lang: Ich brauche jeden Morgen fast eine Stunde. Deshalb überlege ich, ob ich (3) ___ umziehen soll. Eine Kollegin hat mir erzählt, (4) ___ in ihrem Haus bald eine Wohnung frei wird.

Am Wochenende war ich mit meinem Bruder in den Bergen. Das Wetter war leider nicht so gut, (5) ___ wir sind trotzdem jeden Tag gewandert. Am Sonntag sind wir sogar (6) ___ den höchsten Berg der Gegend gestiegen.

Hast du Lust, mich im Herbst zu besuchen? Dann könnten wir zusammen auf das Weinfest gehen, (7) ___ du letztes Jahr so toll fandest. Ich würde mich (8) ___ freuen! Schreib mir einfach, (9) ___ es dir passt.

Viele Grüße, auch an (10) ___ Familie

deine Katrin""",
 "items":[
 it("(1)",["über den","auf den","für den"],0,"«sich über etwas freuen» (algo ya recibido). «auf» es para algo futuro."),
 it("(2)",["denn","aber","weil"],1,"Contraste: me gusta, pero el camino es largo."),
 it("(3)",["sehr","bald","oft"],1,"«ob ich bald umziehen soll»."),
 it("(4)",["was","ob","dass"],2,"«erzählt, dass…»: información, no pregunta."),
 it("(5)",["aber","sondern","deshalb"],0,"«aber … trotzdem»: «sondern» exige negación previa."),
 it("(6)",["in","auf","an"],1,"«auf einen Berg steigen»."),
 it("(7)",["das","dem","den"],0,"Relativo de «das Weinfest», acusativo: «das du toll fandest»."),
 it("(8)",["sehr","viel","gern"],0,"«Ich würde mich sehr freuen»."),
 it("(9)",["wann","dass","als"],0,"Pregunta indirecta de tiempo: «wann es dir passt». «dass» no encaja tras «schreib mir einfach» con «passt»."),
 it("(10)",["dein","deine","deiner"],1,"«an + Akkusativ», die Familie → deine Familie.")]},
{"titulo":"Teil 2","consigna":"Lesen Sie den folgenden Text und entscheiden Sie, welches Wort aus dem Kasten (a–o) in die Lücken 11–20 passt. Sie können jedes Wort im Kasten nur einmal verwenden. Nicht alle Wörter passen in den Text.","texto":"""a ALLERDINGS   b BEVOR   c DAFÜR   d DAMIT   e DESHALB   f GENUG   g INZWISCHEN   h LASSEN   i MEISTEN   j NACHDEM   k OB   l SEIT   m SOGAR   n WÄHREND   o WORAN

Zu Fuß zur Schule

(11) ___ einigen Jahren beobachten Lehrer und Polizei ein Problem: Immer mehr Eltern bringen ihre Kinder mit dem Auto zur Schule. Vor vielen Schulen gibt es (12) ___ jeden Morgen ein Verkehrschaos, das gerade für die Kinder gefährlich ist, die zu Fuß kommen.

Die Grundschule am Lindenhof hat (13) ___ gesorgt, dass es morgens weniger Autos gibt: mit dem „Laufbus“. Die Kinder treffen sich an festen Haltestellen und gehen gemeinsam zur Schule, begleitet von einem Erwachsenen. Die (14) ___ Eltern waren zuerst skeptisch. (15) ___ sie aber gesehen hatten, wie gut das funktioniert, haben viele ihre Meinung geändert.

(16) ___ machen über achtzig Kinder mit. Die Lehrerinnen berichten, dass die Kinder morgens wacher und konzentrierter sind. Manche Eltern erzählen (17) ___, dass ihre Kinder jetzt auch am Wochenende lieber zu Fuß gehen.

Damit das Projekt funktioniert, braucht die Schule (18) ___ Eltern und Großeltern, die als Begleiter mitmachen. Das ist (19) ___ nicht immer einfach: Die Schule sucht immer wieder neue Freiwillige. Wer Interesse hat, kann sich im Sekretariat melden, (20) ___ das neue Schuljahr beginnt.""",
 "items":[
 it("(11)",L15,11,"«Seit einigen Jahren»."),
 it("(12)",L15,4,"Consecuencia de que tantos padres vayan en coche: «gibt es deshalb jeden Morgen ein Verkehrschaos»."),
 it("(13)",L15,2,"«dafür sorgen, dass…» = encargarse de que…"),
 it("(14)",L15,8,"«Die meisten Eltern»."),
 it("(15)",L15,9,"Pluscuamperfecto «gesehen hatten» → «Nachdem»."),
 it("(16)",L15,6,"«Inzwischen» = entretanto, a estas alturas."),
 it("(17)",L15,12,"«sogar» = incluso."),
 it("(18)",L15,5,"«genug Eltern» = suficientes padres."),
 it("(19)",L15,0,"Matiz de contraste: «Das ist allerdings nicht immer einfach» = eso sí, no siempre es fácil."),
 it("(20)",L15,1,"«bevor das neue Schuljahr beginnt». damit, lassen, ob, während y woran sobran.")]}]}

telc_hoeren={"id":"telc-b1-hoeren-1","examen":"telc","nivel":"B1","modulo":"hoeren","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1 · Globalverstehen","consigna":"Sie hören jetzt fünf kurze Texte. Sie hören jeden Text nur einmal. Entscheiden Sie beim Hören, ob die Aussagen 1–5 richtig oder falsch sind.",
 "items":[
 rf("Wegen des Sturms fahren heute keine Züge zwischen Hamburg und Bremen.",True,"«zwischen Hamburg und Bremen kein Zugverkehr möglich».",audio=A("tb1-1",1,[["N1","Und nun die Verkehrsmeldungen. Wegen umgestürzter Bäume nach dem Sturm der letzten Nacht ist zwischen Hamburg und Bremen bis heute Abend kein Zugverkehr möglich. Die Bahn hat Ersatzbusse eingerichtet, die vom Hauptbahnhof abfahren. Reisende sollten etwa eine Stunde mehr Zeit einplanen. Wer seine Fahrt lieber auf morgen verschieben möchte, kann das ohne zusätzliche Kosten tun. Aktuelle Informationen erhalten Sie an den Schaltern und in der App."]],"Text 1")),
 rf("Die Hörerin soll ihr Auto morgen in die Werkstatt bringen.",False,"El coche ya está; debe recogerlo hoy antes de las 18 h.",audio=A("tb1-2",1,[["M2","Guten Tag, Frau Schäfer, hier ist die Autowerkstatt Brenner. Ihr Wagen ist fertig, wir mussten nur die Bremsen erneuern. Sie können ihn heute noch bis 18 Uhr abholen. Morgen haben wir wegen einer Betriebsfeier leider geschlossen. Die Rechnung liegt etwas unter dem Betrag, den wir Ihnen genannt hatten. Den Schlüssel bekommen Sie wie immer vorn am Empfang. Vielen Dank und auf Wiederhören."]],"Text 2")),
 rf("Im Museum gibt es heute eine kostenlose Führung für Kinder.",True,"La visita guiada infantil de las 15 h es gratis.",audio=A("tb1-3",1,[["F2","Liebe Besucherinnen und Besucher, wir möchten Sie auf unser heutiges Programm hinweisen. Um 15 Uhr beginnt im Erdgeschoss eine Führung speziell für Kinder zwischen sechs und zehn Jahren. Die Teilnahme ist kostenlos, eine Anmeldung ist nicht nötig. Treffpunkt ist an der Kasse. Die Kinder lernen dort, wie man vor fünfhundert Jahren gewohnt und gegessen hat, und dürfen einiges auch selbst ausprobieren. Für die Erwachsenen steht in dieser Zeit unser Café im ersten Stock offen."]],"Text 3")),
 rf("Am Wochenende wird es wärmer.",False,"Al contrario: viene frío y puede nevar.",audio=A("tb1-4",1,[["M3","Und jetzt das Wetter: Heute bleibt es noch mild bei bis zu zwölf Grad. Ab morgen kommt aber kalte Luft aus dem Norden. Am Wochenende sinken die Temperaturen auf null Grad, in den Bergen kann es sogar schneien. Wer am Samstag mit dem Auto unterwegs ist, sollte deshalb vorsichtig fahren und an die Winterreifen denken. Erst in der Mitte der nächsten Woche lässt die Kälte langsam wieder nach."]],"Text 4")),
 rf("Der Sprachkurs beginnt eine Woche später.",True,"El curso empieza el 14 en vez del 7.",audio=A("tb1-5",1,[["F1","Hallo, hier ist Maria von der Volkshochschule. Ich rufe an wegen Ihres Italienischkurses. Leider ist die Kursleiterin krank, deshalb fängt der Kurs nicht am 7., sondern erst am 14. Oktober an. Uhrzeit und Raum bleiben gleich. Vielen Dank für Ihr Verständnis. Falls Sie an diesem Tag nicht kommen können, rufen Sie uns bitte kurz zurück. Das Buch für den Kurs können Sie schon jetzt in der Buchhandlung am Markt kaufen. Auf Wiederhören."]],"Text 5"))]},
{"titulo":"Teil 2 · Detailverstehen","consigna":"Sie hören jetzt ein Gespräch. Sie hören das Gespräch zweimal. Entscheiden Sie beim Hören, ob die Aussagen 6–15 richtig oder falsch sind.",
 "audio":A("tb2",2,[["F1","Herzlich willkommen zu „Menschen im Gespräch“. Heute bei mir im Studio: Herr Oliver Haas. Herr Haas, Sie haben vor drei Jahren Ihren Job in einer Bank gekündigt und sind Bäcker geworden. Warum?"],["M1","Ich habe zwölf Jahre in der Bank gearbeitet, und das Geld war gut. Aber ich saß den ganzen Tag am Computer und hatte das Gefühl, dass ich nichts Richtiges herstelle. Brot backen war schon immer mein Hobby. Irgendwann habe ich mich gefragt: Warum nicht beruflich? Am Wochenende habe ich dann für das ganze Haus gebacken, und die Nachbarn standen schon um neun mit leeren Körben vor der Tür."],["F1","Was hat Ihre Familie dazu gesagt?"],["M1","Meine Frau hat mich von Anfang an unterstützt. Meine Eltern dagegen waren ziemlich schockiert. Mein Vater meinte, ich sei verrückt, einen sicheren Arbeitsplatz aufzugeben. Heute kauft er jeden Samstag bei mir ein. Und er meckert immer noch, aber nur, wenn die Mohnbrötchen ausverkauft sind."],["F1","Mussten Sie eine neue Ausbildung machen?"],["M1","Ja, die Ausbildung dauert normalerweise drei Jahre. Weil ich schon einen Berufsabschluss hatte, durfte ich sie auf zwei Jahre verkürzen. Das war trotzdem hart: Ich war mit Ende dreißig der Älteste in der Berufsschule. Die anderen waren achtzehn oder neunzehn und haben mich am ersten Tag für den Lehrer gehalten."],["F1","Und wie sieht Ihr Alltag heute aus?"],["M1","Mein Wecker klingelt um halb drei. Um drei bin ich in der Backstube. Das klingt schlimm, aber man gewöhnt sich daran. Dafür habe ich nachmittags frei und kann meine Kinder von der Schule abholen. Das konnte ich früher nie. Schlafen gehe ich meistens schon um halb acht, noch vor meinem Jüngsten. Der liest mir dann eine Geschichte vor, und nicht umgekehrt."],["F1","Haben Sie eine eigene Bäckerei?"],["M1","Seit einem Jahr, ja. Zuerst habe ich bei einem Meister gearbeitet, um Erfahrung zu sammeln. Dann habe ich einen kleinen Laden übernommen, dessen Besitzer in Rente gegangen ist. Wir sind zu viert: zwei Bäcker und zwei Verkäuferinnen. Die erste Nacht dort vergesse ich nie: Der alte Ofen ist um vier Uhr ausgefallen, und um sechs standen die ersten Leute vor der Tür."],["F1","Und was haben Sie gemacht?"],["M1","Ich habe allen einen Kaffee geschenkt und die Wahrheit gesagt. Die meisten sind am nächsten Tag wiedergekommen."],["F1","Verdienen Sie heute weniger als früher?"],["M1","Deutlich weniger, ja. Wir mussten auch auf einiges verzichten, zum Beispiel auf den zweiten Urlaub im Jahr. Aber ich bin viel zufriedener."],["F1","Was würden Sie Menschen raten, die auch über einen Berufswechsel nachdenken?"],["M1","Nicht einfach kündigen. Erst ein Praktikum machen und schauen, ob einem die Arbeit wirklich gefällt. Ich habe vorher zwei Wochen Urlaub genommen und in einer Bäckerei mitgearbeitet. Erst danach habe ich mich entschieden. Und reden Sie vorher mit Ihrer Familie offen über das Geld."],["F1","Vielen Dank, Herr Haas. Und was haben Sie uns da in der Tüte mitgebracht?"],["M1","Ein Roggenbrot, noch warm. Das ist übrigens das Lieblingsbrot von meinem Vater."]],"Interview"),
 "items":[
 rf("Herr Haas hat in der Bank schlecht verdient.",False,"«das Geld war gut»."),
 rf("In der Bank hat ihm gefehlt, etwas mit den Händen zu produzieren.",True,"Sentía que no fabricaba «nichts Richtiges»."),
 rf("Seine Frau war gegen den Berufswechsel.",False,"Le apoyó desde el principio; los escépticos fueron sus padres."),
 rf("Sein Vater ist heute Kunde in der Bäckerei.",True,"Compra cada sábado."),
 rf("Herr Haas musste die Ausbildung nicht vollständig machen.",True,"La acortó a dos años por tener ya un título."),
 rf("In der Berufsschule waren andere Schüler älter als er.",False,"Él era el mayor."),
 rf("Durch seine Arbeitszeit hat er mehr Zeit für seine Kinder.",True,"Tiene la tarde libre y recoge a sus hijos."),
 rf("Er hat sofort nach der Ausbildung eine eigene Bäckerei eröffnet.",False,"Primero trabajó con un maestro panadero."),
 rf("Herr Haas verdient heute mehr als früher.",False,"«Deutlich weniger»."),
 rf("Vor seiner Entscheidung hat er in einer Bäckerei mitgearbeitet.",True,"Dos semanas de vacaciones trabajando en una panadería.")]},
{"titulo":"Teil 3 · Selektives Verstehen","consigna":"Sie hören jetzt fünf kurze Texte. Sie hören jeden Text zweimal. Entscheiden Sie beim Hören, ob die Aussagen 16–20 richtig oder falsch sind.",
 "items":[
 rf("Der Hörer soll Gleis 4 benutzen.",False,"El tren sale hoy de la vía 7, no de la 4.",audio=A("tb3-1",2,[["N1","Achtung an Gleis 4: Der Regionalexpress nach Würzburg, planmäßige Abfahrt 14 Uhr 12, fährt heute von Gleis 7. Ich wiederhole: Der Regionalexpress nach Würzburg fährt heute von Gleis 7. Bitte benutzen Sie den Aufzug oder die Treppe in der Mitte des Bahnsteigs. Der Zug wartet auf Reisende mit wenig Zeit."]],"Text 1")),
 rf("Die Arztpraxis ist am Mittwochnachmittag geschlossen.",True,"«Mittwochnachmittag … geschlossen».",audio=A("tb3-2",2,[["F2","Sie sind verbunden mit der Praxis Dr. Albrecht. Unsere Sprechzeiten sind Montag bis Freitag von 8 bis 12 Uhr und Montag, Dienstag und Donnerstag zusätzlich von 15 bis 18 Uhr. Mittwochnachmittag und Freitagnachmittag ist die Praxis geschlossen. In dringenden Fällen wenden Sie sich bitte an den ärztlichen Bereitschaftsdienst unter 116 117. Einen Termin können Sie auch auf unserer Internetseite vereinbaren."]],"Text 2")),
 rf("Die Wintermäntel sind heute um 50 Prozent reduziert.",False,"Los abrigos un 30 %; el 50 % es para las botas.",audio=A("tb3-3",2,[["M3","Liebe Kundinnen und Kunden, nur heute in unserer Modeabteilung im zweiten Stock: alle Wintermäntel 30 Prozent günstiger. Und in der Schuhabteilung finden Sie Winterstiefel sogar zum halben Preis. Unsere Mitarbeiterinnen beraten Sie gern bei der Auswahl. Wenn Sie danach eine Pause brauchen: Im vierten Stock serviert unser Restaurant heute Gemüsesuppe mit Brot für vier Euro."]],"Text 3")),
 rf("Thomas kann am Samstag nicht beim Umzug helfen.",False,"Sí puede, pero llega más tarde, a las 11.",audio=A("tb3-4",2,[["M1","Hallo Lena, hier ist Thomas. Wegen Samstag: Ich helfe dir natürlich beim Umzug, aber ich kann erst um elf kommen, nicht um neun. Ich muss vorher noch meine Tochter zum Fußball bringen. Fangt ruhig schon ohne mich mit den Kartons an. Ich bringe dafür den großen Wagen von meinem Bruder mit, da passt auch dein Sofa hinein. Bis dann!"]],"Text 4")),
 rf("Das Konzert im Stadtpark findet in der Stadthalle statt.",True,"Por la lluvia se traslada a la Stadthalle.",audio=A("tb3-5",2,[["F1","Eine Information für alle, die heute Abend zum Open-Air-Konzert in den Stadtpark wollten: Wegen des starken Regens wird das Konzert in die Stadthalle verlegt. Die Eintrittskarten bleiben gültig, Beginn ist wie geplant um 20 Uhr. Wer nicht kommen möchte, kann seine Karten bis Freitag an der Kasse zurückgeben."]],"Text 5"))]}]}
