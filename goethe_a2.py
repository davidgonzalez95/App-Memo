# Goethe-Zertifikat A2 · Modellsatz propio (Lesen 1 y 2 de David, Schreiben 1 y 2 de David, Hören 1 nuevo)
L3=["a","b","c"]
def it(p,o,c,exp="",**k):
    d={"p":p,"o":o,"c":c,"exp":exp}; d.update(k); return d

LESEN_CONS1="Sie lesen in einer Zeitung diesen Text. Wählen Sie für die Aufgaben 1 bis 5 die richtige Lösung a, b oder c."
LESEN_CONS3="Sie lesen eine E-Mail. Wählen Sie für die Aufgaben 11 bis 15 die richtige Lösung a, b oder c."

lesen1={"id":"goethe-a2-lesen-1","examen":"goethe","nivel":"A2","modulo":"lesen","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":LESEN_CONS1,"texto":"""Ein Dorf rettet seinen Laden

Wer in Kleinbrunn Milch oder Brot kaufen wollte, musste lange Zeit ins Auto steigen: Der nächste Supermarkt liegt zwölf Kilometer entfernt, und der Bus fährt nur dreimal am Tag. Als vor zwei Jahren auch noch die Bäckerei schloss, das letzte Geschäft im Ort, hatte Martina Holler (52) genug. „Viele ältere Leute hier haben kein Auto mehr. Für sie war das ein echtes Problem.“

Holler lud zu einer Versammlung ins Gemeindehaus ein und war überrascht, wie viele Leute kamen. Die Idee: Das Dorf eröffnet seinen eigenen Laden. 140 Familien kauften Anteile zu je 100 Euro, die Gemeinde übernimmt die Miete für das alte Schulgebäude. Seit März letzten Jahres ist der „Dorfladen Kleinbrunn“ geöffnet.

Zwei Verkäuferinnen sind fest angestellt. Außerdem helfen etwa 30 Freiwillige, die dafür kein Geld bekommen: Sie räumen Regale ein und holen Ware ab. Wenn eine Verkäuferin krank ist, sitzen sie auch an der Kasse. Obst, Gemüse, Eier und Käse kommen von Bauernhöfen aus der Region. „Manches ist bei uns etwas teurer als im Supermarkt“, gibt Holler zu, „aber dafür weiß man, woher es kommt.“

Im ersten Jahr hat der Laden noch kein Geld verdient. Inzwischen sieht es besser aus: Vom Gewinn dieses Jahres soll eine neue Kühltheke gekauft werden, damit es ab dem Frühjahr auch Fleisch und Wurst gibt. Und der Laden ist längst mehr als ein Geschäft: „Hier trifft man sich, trinkt einen Kaffee und erfährt, was im Dorf los ist.“""",
 "beispiel":it("Der nächste Supermarkt …",["ist zwölf Kilometer von Kleinbrunn entfernt.","ist mit dem Bus gut zu erreichen.","hat vor zwei Jahren geschlossen."],0),
 "items":[
 it("Martina Holler wollte etwas ändern, weil …",["man im Dorf nirgends mehr Lebensmittel kaufen konnte.","sie selbst kein Auto mehr hatte.","der Bus am Wochenende nicht mehr in die Stadt fuhr."],0,"La panadería era «das letzte Geschäft im Ort»: ya no quedaba ninguna tienda. La b es la trampa: los que no tienen coche son los mayores, no ella. El bus sigue pasando tres veces al día (c)."),
 it("Der Dorfladen …",["gehört der Gemeinde.","wurde mit dem Geld vieler Familien aus dem Dorf gegründet.","ist in einem neuen Gebäude."],1,"140 familias compraron participaciones. La a es la trampa: la Gemeinde solo paga el alquiler. El edificio es la antigua escuela (c)."),
 it("Die Freiwilligen …",["bekommen einen kleinen Lohn.","arbeiten nur dann, wenn eine der Verkäuferinnen krank ist.","machen verschiedene Arbeiten, ohne bezahlt zu werden."],2,"Reponen y recogen mercancía siempre, y además cobran en caja cuando falta una vendedora: varios trabajos, «kein Geld». La b es la trampa del «nur»."),
 it("Über die Produkte sagt Frau Holler:",["Sie sind billiger als im Supermarkt.","Einige kosten mehr, aber man kennt ihre Herkunft.","Fleisch und Wurst kommen von Bauernhöfen aus der Region."],1,"«etwas teurer … dafür weiß man, woher es kommt». La c es la trampa: la carne todavía no se vende, llegará en primavera."),
 it("Was ändert sich im Frühjahr?",["Der Laden verdient zum ersten Mal Geld.","Der Laden verkauft mehr Produkte.","Der Laden zieht in ein größeres Gebäude."],1,"Con la nueva vitrina habrá carne y embutido: más productos. La a es la trampa: el beneficio ya llegó este año.")]},
{"titulo":"Teil 2","consigna":"Sie sind im Rathaus. Lesen Sie die Aufgaben 6 bis 10 und den Wegweiser. In welches Stockwerk gehen Sie? Wählen Sie die richtige Lösung a, b oder c.","texto":"""Rathaus Neustadt · Wegweiser

3. OG   Standesamt (Geburten, Hochzeiten, Sterbefälle) · Stadtbibliothek · Kantine (Mo–Fr 11.30–14 Uhr, auch für Besucher)
2. OG   Ausländerbehörde (Aufenthaltstitel, Visum) · Jobcenter-Beratung · Wohngeldstelle
1. OG   Bürgeramt (An- und Ummeldung, Personalausweis, Reisepass) · Fundbüro · Kfz-Zulassungsstelle
EG      Information · Stadtkasse · Tourist-Information
UG      Archiv · Fahrradgarage · Toiletten""",
 "beispiel":it("Sie haben im Bus Ihren Regenschirm vergessen.",["1. OG","EG","anderes Stockwerk"],0),
 "items":[
 it("Sie sind gerade nach Neustadt gezogen und müssen der Stadt Ihre neue Adresse mitteilen.",["EG","1. OG","anderes Stockwerk"],1,"Comunicar la nueva dirección = Anmeldung / Ummeldung, Bürgeramt, 1. OG. La c es la trampa de la Wohngeldstelle (palabra «Wohnung»)."),
 it("Sie kommen aus Brasilien. Ihre Erlaubnis, in Deutschland zu leben, ist bald nicht mehr gültig.",["1. OG","2. OG","anderes Stockwerk"],1,"Permiso para vivir en Alemania = Aufenthaltstitel, Ausländerbehörde, 2. OG. La a es la trampa del Reisepass."),
 it("Sie haben ein gebrauchtes Auto gekauft und brauchen dafür ein Nummernschild.",["UG","2. OG","anderes Stockwerk"],2,"Matrícula = Kfz-Zulassungsstelle, 1. OG, que no está entre a y b. La a es la trampa de la Fahrradgarage."),
 it("Ihr Sohn ist letzte Woche zur Welt gekommen. Sie brauchen ein Dokument, auf dem steht, wann und wo er geboren ist.",["3. OG","1. OG","anderes Stockwerk"],0,"Certificado de nacimiento = Standesamt (Geburten), 3. OG."),
 it("Sie haben um 13 Uhr einen Termin im Rathaus und möchten vorher noch etwas essen, ohne das Gebäude zu verlassen.",["3. OG","EG","anderes Stockwerk"],0,"Kantine, 3. OG, de 11.30 a 14 h y «auch für Besucher». La b es la trampa: en el EG no hay nada para comer.")]},
{"titulo":"Teil 3","consigna":LESEN_CONS3,"texto":"""Von: lukas.berg@mail.de · An: sara.n@mail.de · Betreff: Dein Besuch

Liebe Sara,

danke für deine lange Nachricht! Ich antworte erst heute, weil ich seit dem 1. Oktober eine neue Stelle habe und abends meistens zu müde zum Schreiben war. In den ersten Wochen musste ich jeden Tag bis sieben bleiben, weil mir die Kollegen alles erklärt haben. Inzwischen bin ich meistens schon um halb sechs fertig.

Eigentlich wollte ich mit dem Rad zur Arbeit fahren, das sind nur 25 Minuten. Aber auf der Strecke gibt es seit September eine Baustelle, und die Straße ist gesperrt. Deshalb nehme ich jetzt die S-Bahn, auch wenn ich damit 40 Minuten brauche.

Jetzt zu deinem Besuch: Am 7. November geht es bei mir leider nicht, da habe ich einen Kurs, den meine Firma bezahlt, und den kann ich nicht verschieben. Wie wäre es eine Woche später? Dann könnten wir am Sonntag auf den Flohmarkt am Hafen gehen, den gibt es nur einmal im Monat.

Schlafen kannst du auf unserem Sofa im Wohnzimmer … oder nein, warte: Tina ist an dem Wochenende bei ihrer Schwester in Leipzig. Dann kannst du sogar in ihrem Zimmer schlafen!

Sag mir bitte bis Freitag Bescheid, ob dir das passt. Dann kaufe ich am Samstag die Karten für das Konzert, von dem ich dir erzählt habe.

Liebe Grüße
Lukas""",
 "beispiel":it("Lukas antwortet spät, weil …",["er nach der Arbeit müde war.","er im Urlaub war.","er Saras Nachricht nicht bekommen hat."],0),
 "items":[
 it("In seiner neuen Stelle …",["muss Lukas jeden Tag bis 19 Uhr arbeiten.","hat Lukas jetzt früher Feierabend als am Anfang.","erklärt Lukas den Kollegen die Arbeit."],1,"«Inzwischen … um halb sechs fertig». La a es el dato dicho y corregido (solo las primeras semanas). En la c es al revés."),
 it("Zur Arbeit fährt Lukas im Moment …",["mit dem Fahrrad, weil es schneller ist.","mit dem Auto.","mit der S-Bahn, obwohl er damit länger braucht."],2,"S-Bahn aunque tarda 40 min y no 25. La a es la trampa del «eigentlich»: la calle está cortada."),
 it("Lukas möchte, dass Sara …",["eine Woche später kommt als geplant.","am 7. November kommt.","am Sonntag zum Flohmarkt fährt, ohne ihn."],0,"«Wie wäre es eine Woche später?». La b es justo la fecha que no puede."),
 it("Sara wird bei ihrem Besuch …",["im Wohnzimmer schlafen.","in Tinas Zimmer schlafen.","bei Tinas Schwester schlafen."],1,"Primero dice el sofá y luego se corrige: «Dann kannst du sogar in ihrem Zimmer schlafen»."),
 it("Was soll Sara bis Freitag tun?",["Karten für ein Konzert am nächsten Wochenende kaufen.","Lukas sagen, ob sie an dem Termin kommen kann.","Lukas von dem Konzert erzählen."],1,"«Sag mir bitte bis Freitag Bescheid, ob dir das passt». Las entradas las compra Lukas, el sábado.")]},
{"titulo":"Teil 4","consigna":"Sechs Personen suchen im Internet nach einer Arbeit. Lesen Sie die Aufgaben 16 bis 20 und die Anzeigen a bis f. Welche Anzeige passt zu welcher Person? Für eine Aufgabe gibt es keine Lösung. Markieren Sie dann ein X. Die Anzeige aus dem Beispiel können Sie nicht mehr wählen.","texto":"""a  Café Mondschein
Wir suchen Servicekräfte für Samstag und Sonntag, 10–18 Uhr. Gern auch Studierende.

b  Pizzeria Da Gino
Fahrer/in für unseren Lieferservice gesucht, Mo–Fr 18–23 Uhr. Ein Firmenauto stellen wir. Führerschein Klasse B nötig.

c  Grundschule am Park
Lesepaten gesucht! Lesen Sie einmal pro Woche zwischen 9 und 11 Uhr mit Kindern der 2. Klasse. Ehrenamtlich, ohne Bezahlung.

d  Reisebüro Sonnenweg
Bürokraft für 20 Stunden pro Woche (vormittags). Sie beraten Kunden am Telefon auf Englisch und Spanisch.

e  Tierheim Hamburg
Für Juli und August suchen wir Helfer für unsere Hunde und Katzen. Unterkunft im Haus ist möglich.

f  LernOnline
Nachhilfelehrer/innen für Mathematik gesucht. Unterricht per Video vom eigenen Schreibtisch, Zeiten frei wählbar.""",
 "beispiel":it("Carla studiert und hat nur am Wochenende Zeit für einen Job.",["a"],0),
 "items":[
 it("Herr Demir ist Rentner. Er möchte vormittags etwas mit Kindern machen. Geld ist ihm dabei nicht wichtig.",["b","c","d","e","f","X"],1,"Mañanas, con niños, «ohne Bezahlung». La f también es con niños, pero es de pago y de matemáticas."),
 it("Lea sitzt gern am Steuer und sucht eine Arbeit für den Abend. In einem Restaurant bedienen möchte sie nicht.",["b","c","d","e","f","X"],0,"«sitzt gern am Steuer» = le gusta conducir, por la noche. La a es servir mesas."),
 it("Paul spricht Englisch und Spanisch. Er sucht eine Stelle im Büro, aber nur für den halben Tag.",["b","c","d","e","f","X"],2,"Oficina, 20 horas por la mañana, inglés y español."),
 it("Frau Kim aus Köln möchte im Sommer ein paar Wochen in einem anderen Land arbeiten, am liebsten mit Tieren.",["b","c","d","e","f","X"],5,"La e es en verano y con animales, pero en Hamburgo: no es otro país para alguien de Colonia."),
 it("Tom ist Mathelehrer. Er möchte von zu Hause aus arbeiten, weil er nachmittags auf seine kleine Tochter aufpasst.",["b","c","d","e","f","X"],4,"Clases de matemáticas por vídeo desde casa, horario libre.")]}]}

lesen2={"id":"goethe-a2-lesen-2","examen":"goethe","nivel":"A2","modulo":"lesen","titulo":"Modellsatz 2","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":LESEN_CONS1,"texto":"""Eine Bibliothek auf Rädern

Im Landkreis Hohenau gibt es seit zehn Jahren keine Bibliothek mehr: Aus Geldmangel wurden damals alle drei Büchereien geschlossen. Das änderte sich im vergangenen Herbst, als der Kreis einen alten Linienbus kaufte und zum „Bücherbus“ umbauen ließ. Seitdem ist Jens Albrecht (47) mit ihm unterwegs.

Jeden Tag steht der Bus an einer anderen Stelle, und jedes Dorf wird einmal pro Woche besucht. Albrecht, der früher in einer Buchhandlung gearbeitet hat, war selbst überrascht: „Am Anfang dachte ich, es kämen vor allem ältere Leute. Aber die meisten Kunden sind Eltern mit kleinen Kindern.“

Das Ausleihen ist kostenlos, man braucht nur seinen Personalausweis. Die Bücher darf man vier Wochen behalten. Wer ein Buch nicht zurückbringt, muss zwar nichts bezahlen, kann aber erst wieder etwas leihen, wenn er es abgegeben hat. Ist ein gewünschtes Buch nicht im Bus, kann man es bestellen; beim nächsten Besuch wird es mitgebracht.

Im Bus stehen rund 3.000 Bücher. Computer gibt es noch nicht, obwohl viele Kunden danach gefragt haben. „Dafür fehlt uns bis jetzt das Geld“, sagt Albrecht. Im nächsten Jahr soll aber ein zweiter Bus für den Süden des Kreises dazukommen.""",
 "beispiel":it("Der Bücherbus …",["wurde aus einem alten Linienbus gemacht.","wurde vor zehn Jahren gekauft.","fährt nur in die größeren Orte."],0),
 "items":[
 it("Der Bücherbus wurde eingeführt, weil …",["viele Kunden mehr Computer in den Büchereien verlangt hatten.","der Kreis einen alten Bus loswerden wollte.","die Büchereien im Kreis aus Geldmangel geschlossen worden waren."],2,"«Aus Geldmangel wurden alle drei Büchereien geschlossen». La a es la trampa: lo de los ordenadores sale al final y no es el motivo."),
 it("Jedes Dorf …",["bekommt jeden Tag Besuch vom Bus.","sieht den Bus einmal pro Woche.","hat eine eigene Haltestelle für den Bus."],1,"«Jedes Dorf wird einmal pro Woche besucht». La a es la trampa: cada día está en un sitio distinto."),
 it("Über die Kunden sagt Herr Albrecht:",["Es kommen mehr Familien mit kleinen Kindern, als er erwartet hatte.","Die meisten Kunden sind ältere Leute.","Es kommen weniger Eltern, als er gedacht hatte."],0,"Pensaba que vendrían sobre todo mayores, y la mayoría son padres con niños. La b es lo que pensaba al principio."),
 it("Wer ein Buch leihen will, …",["zahlt eine kleine Gebühr.","muss das letzte Buch zurückgegeben haben und seinen Ausweis zeigen.","kann nur Bücher nehmen, die im Bus sind."],1,"Carnet de identidad y haber devuelto el anterior. La a: es gratis. La c es la trampa de «bestellen»."),
 it("Was ist für das nächste Jahr geplant?",["Computer im Bus.","Die drei Büchereien öffnen wieder.","Ein zweiter Bücherbus."],2,"«Im nächsten Jahr … ein zweiter Bus». La a es la trampa: los ordenadores se han pedido, pero falta dinero.")]},
{"titulo":"Teil 2","consigna":"Sie sind im Kaufhaus. Lesen Sie die Aufgaben 6 bis 10 und den Wegweiser. In welches Stockwerk gehen Sie? Wählen Sie die richtige Lösung a, b oder c.","texto":"""Kaufhaus Merkur · Wegweiser

3. OG   Sport (Kleidung, Schuhe, Zelte, Fahrräder) · Fotostudio (Passbilder, Bewerbungsfotos) · Reisebüro
2. OG   Elektronik (Fernseher, Handys, Computer) · Reparaturservice (Handys, Uhren) · Kundenservice (Umtausch, Reklamationen)
1. OG   Damenmode · Herrenmode · Kinderkleidung · Änderungsschneiderei (Kleidung ändern)
EG      Kosmetik · Parfüm · Schmuck · Information · Café
UG      Lebensmittel · Haushaltswaren · Getränke · Zugang zum Parkhaus""",
 "beispiel":it("Sie haben Hunger und möchten eine Pause machen.",["EG","2. OG","anderes Stockwerk"],0),
 "items":[
 it("Ihre Jacke ist zu lang. Sie möchten sie kürzer machen lassen.",["1. OG","3. OG","anderes Stockwerk"],0,"Acortar la chaqueta = Änderungsschneiderei, 1. OG. La b es la trampa de «Sport (Kleidung)»."),
 it("Der Bildschirm Ihres Handys ist kaputt. Sie möchten das Gerät nicht wegwerfen.",["EG","2. OG","anderes Stockwerk"],1,"Reparaturservice (Handys), 2. OG."),
 it("Sie brauchen ein Foto für Ihren neuen Reisepass.",["UG","2. OG","anderes Stockwerk"],2,"Fotostudio (Passbilder), 3. OG, que no está entre las dos opciones. La b es la trampa de la «Elektronik»."),
 it("Sie planen eine Wanderung und suchen feste Schuhe.",["1. OG","3. OG","anderes Stockwerk"],1,"Sport (Schuhe), 3. OG. La a es la trampa de la moda."),
 it("Zum Geburtstag Ihrer Mutter möchten Sie eine Halskette kaufen.",["EG","1. OG","anderes Stockwerk"],0,"Collar = Schmuck, EG. La b es la trampa de Damenmode.")]},
{"titulo":"Teil 3","consigna":LESEN_CONS3,"texto":"""Von: eva.sommer@mail.de · An: paul.k@mail.de · Betreff: Mein Umzug

Lieber Paul,

wie du sicher schon gehört hast, ziehe ich um. Die neue Wohnung ist zwar nur 55 Quadratmeter groß, aber sie hat einen Balkon, und die Miete ist 100 Euro niedriger als bei der alten. Ursprünglich wollte ich schon im Oktober umziehen, doch der Vermieter hat mir den Schlüssel erst letzte Woche gegeben, weil die Wohnung vorher noch gestrichen werden musste.

Der Umzug ist am Samstag, den 28. November. Ich habe einen Transporter gemietet, aber ich brauche noch Hilfe beim Tragen. Meine Schwester und ihr Freund kommen schon um neun Uhr. Wenn du auch kommen könntest, wäre das toll! Du musst nicht den ganzen Tag bleiben: Ab zwei Uhr ist das Wichtigste geschafft. Zum Dank lade ich alle, die geholfen haben, am Abend in ein Restaurant ein.

Eine Bitte noch: Dein Bruder hat doch einen Schrank, den er nicht mehr braucht. Ich könnte ihn gut gebrauchen, aber nur, wenn er nicht höher als 1,80 Meter ist, weil die Decke in der neuen Wohnung ziemlich niedrig ist. Frag ihn bitte, wie hoch der Schrank ist, und schreib mir bis Mittwoch.

Viele Grüße
Eva""",
 "beispiel":it("Evas neue Wohnung …",["hat einen Balkon.","ist größer als die alte.","liegt im Erdgeschoss."],0),
 "items":[
 it("Die neue Wohnung …",["hat keinen Balkon, ist aber billiger.","kostet weniger Miete als die alte.","ist 100 Quadratmeter groß."],1,"La renta es 100 € más baja. La a: sí tiene balcón. La c copia mal los 55 m²."),
 it("Eva zieht nicht schon im Oktober um, weil …",["sie für diesen Monat keinen Transporter gefunden hat.","die Miete im Oktober zu hoch war.","die Wohnung vorher gestrichen werden musste."],2,"«die Wohnung vorher noch gestrichen werden musste»."),
 it("Am Umzugstag …",["fängt die Hilfe erst um 14 Uhr an.","kommen Evas Schwester und ihr Freund schon am Morgen.","muss Paul bis zum Abend helfen."],1,"«um neun Uhr». La a es la trampa: a las 14:00 ya está lo más importante hecho."),
 it("Was soll Paul tun?",["Einen Schrank mitbringen.","Bis Mittwoch zum Umzug kommen.","Seinen Bruder nach der Höhe des Schranks fragen."],2,"«Frag ihn bitte, wie hoch der Schrank ist». La b mezcla el miércoles (fecha para responder) con el día del traslado."),
 it("Der Schrank …",["ist zwei Meter hoch, passt aber trotzdem sehr gut in das Zimmer.","kommt nur in Frage, wenn er höchstens 1,80 Meter hoch ist.","ist zu breit für die Wohnung."],1,"Solo sirve si no pasa de 1,80 m porque el techo es bajo.")]},
{"titulo":"Teil 4","consigna":"Sechs Personen suchen im Internet einen Kurs. Lesen Sie die Aufgaben 16 bis 20 und die Anzeigen a bis f. Welche Anzeige passt zu welcher Person? Für eine Aufgabe gibt es keine Lösung. Markieren Sie dann ein X. Die Anzeige aus dem Beispiel können Sie nicht mehr wählen.","texto":"""a  Volkshochschule
Italienisch kochen: 8 Abende, jeden Dienstag 19–21.30 Uhr, ab 18 Jahren, 96 Euro.

b  Sportverein Wasserwelle
Schwimmkurs für Erwachsene, die noch nie geschwommen sind. Samstags um 10 Uhr, 10 Termine.

c  Musikschule Klangraum
Gitarre für Anfänger: Einzelunterricht, ein Instrument können Sie bei uns leihen.

d  Fotoclub Blende
Fotokurs für Hobbyfotografen. Jeden Donnerstag um 18 Uhr. Bitte bringen Sie Ihre eigene Kamera mit.

e  Seniorentreff Mitte
Tanznachmittag für Menschen ab 65: mittwochs um 15 Uhr, Eintritt frei.

f  Online-Akademie
Spanisch per Video: Sie lernen jederzeit und überall, 20 Euro im Monat.""",
 "beispiel":it("Herr Weiß ist 70 Jahre alt und tanzt gern. Er möchte nachmittags unter Leute kommen.",["e"],0),
 "items":[
 it("Anna hat nie Schwimmen gelernt. Sie möchte das endlich nachholen, aber unter der Woche hat sie keine Zeit.",["a","b","c","d","f","X"],1,"Natación para adultos que nunca han nadado, los sábados."),
 it("Max wollte schon immer Gitarre spielen. Er hat kein Instrument und möchte nicht in einer Gruppe lernen.",["a","b","c","d","f","X"],2,"Clases individuales y se puede alquilar el instrumento."),
 it("Lara arbeitet abends oft lange. Sie möchte Spanisch lernen, wann immer sie Zeit hat, am liebsten zu Hause.",["a","b","c","d","f","X"],4,"Español en vídeo, cuando quieras, desde casa."),
 it("Tim hat sich gerade eine Kamera gekauft und möchte besser fotografieren. Er hat nur donnerstagabends Zeit.",["a","b","c","d","f","X"],3,"Fotografía los jueves a las 18:00, y ya tiene cámara."),
 it("Sofia möchte italienisch kochen lernen, aber sie kann nur am Wochenende.",["a","b","c","d","f","X"],5,"La a es cocina italiana, pero los martes por la noche.")]}]}

REV_A2=["Están los tres puntos (y las dos cosas de un punto doble)","du o Sie en todo el texto, también dein/Ihr y dir/Ihnen","Saludo con coma y despedida que encaja con el registro","Verbo al final después de weil; justo detrás de deshalb","Número de palabras dentro del rango"]
schreiben1={"id":"goethe-a2-schreiben-1","examen":"goethe","nivel":"A2","modulo":"schreiben","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Sie sind mit Ihrem Freund Tom im Kino verabredet und kommen zu spät. Schreiben Sie Tom eine SMS.","escribir":{"puntos":["Entschuldigen Sie sich.","Schreiben Sie, warum.","Nennen Sie eine neue Uhrzeit und einen Ort."],"palabras":[20,30],"modelo":"Hallo Tom,\nes tut mir leid, ich komme zwanzig Minuten später. Mein Bus hat Verspätung. Wollen wir uns um 20.15 Uhr direkt vor dem Kino treffen?\nBis gleich!\nAna","revision":REV_A2}},
{"titulo":"Teil 2","consigna":"Die Heizung in Ihrer Wohnung ist kaputt. Schreiben Sie Ihrer Vermieterin, Frau Schulz, eine E-Mail.","escribir":{"puntos":["Beschreiben Sie das Problem.","Schreiben Sie, warum es dringend ist.","Schlagen Sie einen Termin für den Techniker vor."],"palabras":[30,40],"modelo":"Sehr geehrte Frau Schulz,\nin meiner Wohnung funktioniert die Heizung nicht. Seit Montag ist es sehr kalt, deshalb kann ich nicht gut schlafen. Kann der Techniker am Donnerstag nach 17 Uhr kommen?\nMit freundlichen Grüßen\nDavid González","revision":REV_A2}}]}
schreiben2={"id":"goethe-a2-schreiben-2","examen":"goethe","nivel":"A2","modulo":"schreiben","titulo":"Modellsatz 2","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Ihr Zug hat Verspätung. Schreiben Sie Ihrem Kollegen Marco eine SMS.","escribir":{"puntos":["Sagen Sie, dass der Zug Verspätung hat.","Wann kommen Sie ins Büro?","Bitten Sie Marco, den Chef zu informieren."],"palabras":[20,30],"modelo":"Hallo Marco,\nmein Zug hat leider 30 Minuten Verspätung. Ich bin erst um halb zehn im Büro. Kannst du bitte dem Chef Bescheid sagen? Danke!\nAna","revision":REV_A2}},
{"titulo":"Teil 2","consigna":"Ihre Vermieterin, Frau Weber, schreibt: Am Dienstag um 10 Uhr kommt ein Handwerker in Ihre Wohnung. Antworten Sie Frau Weber.","escribir":{"puntos":["Entschuldigen Sie sich, dass Sie nicht da sind.","Fragen Sie nach einem anderen Termin.","Machen Sie einen Vorschlag, wie der Handwerker trotzdem in die Wohnung kann."],"palabras":[30,40],"modelo":"Sehr geehrte Frau Weber,\nleider bin ich am Dienstag nicht zu Hause, weil ich arbeiten muss. Geht es vielleicht am Donnerstag? Sonst kann ich meinem Nachbarn den Schlüssel geben.\nMit freundlichen Grüßen\nAna Costa","revision":REV_A2}}]}

def A(id,veces,lineas,titulo=None):
    return {"id":id,"veces":veces,"lineas":lineas,"titulo":titulo}
hoeren1={"id":"goethe-a2-hoeren-1","examen":"goethe","nivel":"A2","modulo":"hoeren","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Sie hören fünf kurze Texte. Sie hören jeden Text zweimal. Wählen Sie für die Aufgaben 1 bis 5 die richtige Lösung a, b oder c.",
 "items":[
 it("Wann fährt der Zug nach Köln ab?",["um 10.15 Uhr","um 10.35 Uhr","um 10.20 Uhr"],1,"Sale a las 10:15 según el horario, pero lleva «etwa 20 Minuten Verspätung»: 10:35. Trampa de números (zahlen).",audio=A("a2h1-1",2,[["N1","Information zu Gleis 3: Der Regionalexpress nach Köln, planmäßige Abfahrt 10 Uhr 15, hat heute etwa 20 Minuten Verspätung. Wir bitten um Entschuldigung. Grund dafür ist ein technisches Problem an einem Wagen. Bitte warten Sie auf dem Bahnsteig oder im Warteraum in der Halle. Reisende nach Düsseldorf können auch den Zug auf Gleis sieben nehmen."]],"Text 1")),
 it("Wann soll Frau Berger in die Praxis kommen?",["am Donnerstag um 9 Uhr","am Freitag um 10.30 Uhr","am Freitag um 11.30 Uhr"],1,"El jueves a las nueve se cancela; propone «Freitag um halb elf» = 10:30. Ojo: «halb elf» no es 11:30.",audio=A("a2h1-2",2,[["F1","Guten Tag, hier ist die Praxis Doktor Hoffmann. Frau Berger, Ihr Termin am Donnerstag um neun muss leider ausfallen. Können Sie stattdessen am Freitag um halb elf kommen? Bitte rufen Sie uns kurz zurück. Frau Doktor Hoffmann muss am Donnerstag nämlich zu einer Konferenz. Bitte bringen Sie auch die Ergebnisse vom letzten Mal mit. Unser Telefon ist heute bis siebzehn Uhr besetzt. Vielen Dank für Ihr Verständnis."]],"Text 2")),
 it("Wie wird das Wetter am Sonntag?",["sonnig","warm","Regen"],2,"«Am Sonntag wird es kühler, und am Nachmittag regnet es». Lo soleado es el sábado.",audio=A("a2h1-3",2,[["M2","Und jetzt das Wetter für das Wochenende: Am Samstag ist es noch sonnig bei 18 Grad. Am Sonntag wird es kühler, und am Nachmittag regnet es. Planen Sie Ihren Ausflug also lieber für den Samstag, zum Beispiel an den See oder in die Berge. Die neue Woche beginnt dann mit viel Wind. Und jetzt geht es weiter mit Musik."]],"Text 3")),
 it("Was ist heute billiger?",["Sportschuhe","Winterjacken","alles im dritten Stock"],1,"«alle Winterjacken zwanzig Prozent billiger». La c es la trampa: el tercer piso es solo dónde están.",audio=A("a2h1-4",2,[["F2","Liebe Kundinnen und Kunden, heute gibt es in unserer Sportabteilung im dritten Stock alle Winterjacken zwanzig Prozent billiger. Nur noch bis 18 Uhr! Sie finden Jacken für Damen, Herren und Kinder in allen Größen. Brauchen Sie auch neue Schuhe? Unsere Mitarbeiter beraten Sie gern. Und danach können Sie sich in unserem Café im Erdgeschoss ausruhen."]],"Text 4")),
 it("Wo treffen sich Tom und Julia?",["vor dem Kino","im Café","im Kino"],1,"«doch nicht vor dem Kino, sondern im Café gegenüber». Primero dice una cosa y la corrige (ablenkung).",audio=A("a2h1-5",2,[["F3","Hallo Tom, hier ist Julia. Wir treffen uns morgen doch nicht vor dem Kino, sondern im Café gegenüber. Der Film beginnt um acht, wir treffen uns also um halb acht. Bis morgen! Mein Bruder kommt übrigens auch mit. Die Karten hat er schon im Internet bestellt, du kannst ihm das Geld morgen geben. Und zieh dir etwas Warmes an, im Kino ist es immer so kalt."]],"Text 5"))]},
{"titulo":"Teil 2","consigna":"Sie hören ein Gespräch. Sie hören den Text einmal. Was hat Lisa an welchem Tag gemacht? Wählen Sie für die Aufgaben 6 bis 10 ein passendes Bild aus a bis i. Wählen Sie jeden Buchstaben nur einmal.",
 "bilder":["🏊","🥳","🛒","🎬","🚲","📚","🍳","🏥","🎸"],
 "audio":A("a2h2",1,[["M1","Hallo Lisa, du siehst müde aus. Was hast du denn diese Woche alles gemacht?"],["F1","Oh, ganz viel! Am Montag war ich mit meiner Schwester im Schwimmbad. Wir sind fast zwei Stunden geschwommen, und danach waren wir so hungrig, dass wir noch eine große Portion Pommes gegessen haben."],["M1","Und am Dienstag?"],["F1","Da wollte ich eigentlich ins Kino, aber der Film war ausverkauft. Also bin ich in die Bibliothek gegangen und habe für meinen Kurs gelernt. Dort war es schön ruhig, und ich habe endlich alle neuen Wörter wiederholt. Am Donnerstagabend war ja der Test, und ich glaube, er ist ganz gut gelaufen."],["M1","Am Mittwoch war doch die Geburtstagsparty von deiner Kollegin, oder?"],["F1","Ja, aber ich konnte nicht hingehen. Ich hatte starke Rückenschmerzen und musste zum Arzt. Er hat mir Tabletten gegeben und gesagt, dass ich nicht so viel am Computer sitzen soll. Das Geschenk für Jana hat dann eine andere Kollegin mitgenommen."],["M1","Oh, das tut mir leid. Hoffentlich geht es dir jetzt wieder besser. Und am Donnerstag?"],["F1","Am Donnerstag habe ich endlich mein neues Fahrrad abgeholt und bin gleich damit zur Arbeit gefahren. Es ist grün und fährt wirklich fantastisch! Mit dem Bus brauche ich vierzig Minuten, und jetzt war ich schon nach zwanzig Minuten im Büro."],["M1","Das freut mich für dich. Und am Freitag hattest du Gäste, hast du gesagt."],["F1","Genau. Eigentlich wollte ich vorher noch einkaufen, aber mein Mann hatte schon alles gekauft. Also habe ich nur noch gekocht. Es gab Lammfleisch mit Reis und einen großen Salat. Die Eltern von meinem Mann waren da und sind bis Mitternacht geblieben. Und danach mussten wir noch aufräumen!"],["M1","Und das Wochenende?"],["F1","Am Samstag waren wir abends auf einem Konzert im Park. Das war wunderschön. Wir haben auf einer Decke gesessen, und die Musiker haben Lieder aus Spanien gespielt. Am Sonntag habe ich dann nur noch geschlafen."],["M1","Das kann ich gut verstehen. Nächste Woche musst du dich wirklich ein bisschen ausruhen!"]]),
 "beispiel":it("Montag",["a"],0),
 "items":[
 it("Dienstag",["b","c","d","e","f","g","h","i"],4,"Quería ir al cine (d), pero las entradas estaban agotadas (ausverkauft): «in die Bibliothek» → f.",img=True),
 it("Mittwoch",["b","c","d","e","f","g","h","i"],6,"La fiesta de cumpleaños (b) es la trampa: no fue, «musste zum Arzt» → h.",img=True),
 it("Donnerstag",["b","c","d","e","f","g","h","i"],3,"«mein neues Fahrrad abgeholt» → e.",img=True),
 it("Freitag",["b","c","d","e","f","g","h","i"],5,"Quería comprar (c), pero su marido ya lo había hecho: «nur noch gekocht» → g.",img=True),
 it("Samstag",["b","c","d","e","f","g","h","i"],7,"«auf einem Konzert im Park» → i.",img=True)]},
{"titulo":"Teil 3","consigna":"Sie hören fünf kurze Gespräche. Sie hören jeden Text einmal. Wählen Sie für die Aufgaben 11 bis 15 die richtige Lösung a, b oder c.",
 "items":[
 it("Was kauft die Frau?",["🍅","🫑","🍎"],1,"No quedan tomates; se lleva «zwei Paprika». Las manzanas ya las tiene en casa.",img=True,audio=A("a2h3-1",1,[["F2","Ich hätte gern ein Kilo Tomaten, bitte."],["M2","Tut mir leid, Tomaten sind heute aus. Aber die Paprika sind sehr frisch."],["F2","Gut, dann nehme ich zwei Paprika. Äpfel habe ich noch zu Hause."],["M2","Rote oder gelbe?"],["F2","Lieber zwei grüne, bitte."],["M2","Gern. Möchten Sie noch etwas? Die Birnen sind heute im Angebot."],["F2","Nein danke, das ist alles."]],"Text 11")),
 it("Wie fährt der Mann jetzt zur Arbeit?",["🚗","🚲","🚌"],2,"Ya no va en coche; la bici era la idea, pero el camino es largo: «Jetzt nehme ich den Bus».",img=True,audio=A("a2h3-2",1,[["F3","Fährst du immer noch mit dem Auto ins Büro?"],["M1","Nein, seit dem Sommer nicht mehr. Ich wollte eigentlich mit dem Fahrrad fahren, aber der Weg ist zu weit. Jetzt nehme ich den Bus, das ist ganz bequem."],["F3","Und wie lange brauchst du?"],["M1","Eine halbe Stunde. Ich lese dabei die Nachrichten auf dem Handy."],["F3","Und das Auto?"],["M1","Das nimmt jetzt meine Frau."]],"Text 12")),
 it("Wo war der Schlüssel?",["🚗","🧥","🪴"],1,"No está en el coche ni junto a la planta: «die ganze Zeit in meiner Jackentasche».",img=True,audio=A("a2h3-3",1,[["M2","Hast du meinen Autoschlüssel gesehen? Im Auto habe ich schon geschaut."],["F1","Vielleicht liegt er neben der Pflanze am Fenster?"],["M2","Nein, da ist er auch nicht … Ach, hier! Er war die ganze Zeit in meiner Jackentasche."],["F1","Das ist ja typisch! Musst du jetzt schon los?"],["M2","Ja, in zehn Minuten muss ich beim Zahnarzt sein."],["F1","Dann viel Glück! Und fahr vorsichtig."]],"Text 13")),
 it("Was macht die Frau am Samstag?",["🥾","🏛️","📷"],1,"Quería ir de excursión, pero va a llover: «lieber ins Museum». La foto es el tema de la exposición, no lo que hace ella.",img=True,audio=A("a2h3-4",1,[["M1","Fährst du am Wochenende wieder in die Berge zum Wandern?"],["F2","Das wollte ich, aber es soll regnen. Ich glaube, ich gehe am Samstag lieber ins Museum."],["M1","Gute Idee. Da gibt es gerade eine Ausstellung über Fotografie."],["F2","Ach ja? Fotos finde ich interessant. Möchtest du vielleicht mitkommen?"],["M1","Gern! Um elf am Eingang?"],["F2","Ja, das passt mir gut."]],"Text 14")),
 it("Wie viel bezahlt die Frau für die Fahrkarte?",["12,50 €","15 €","25 €"],0,"El billete cuesta 25 €, pero con la BahnCard «nur 12,50», y ella la tiene.",audio=A("a2h3-5",1,[["F3","Eine Fahrkarte nach Hamburg, bitte."],["M3","Hin und zurück?"],["F3","Nein, nur hin."],["M3","Das macht 25 Euro. Mit BahnCard kostet es nur 12,50. Haben Sie eine BahnCard?"],["F3","Ja, hier bitte."],["M3","Danke. Der Zug fährt in zwanzig Minuten von Gleis acht."],["F3","Muss ich umsteigen?"],["M3","Nein, er fährt direkt."],["F3","Wunderbar, vielen Dank!"]],"Text 15"))]},
{"titulo":"Teil 4","consigna":"Sie hören ein Interview. Sie hören den Text zweimal. Wählen Sie für die Aufgaben 16 bis 20 Ja oder Nein.",
 "audio":A("a2h4",2,[["F1","Willkommen zu unserer Sendung „Menschen in der Stadt“. Bei mir ist heute Herr Krüger. Herr Krüger, Sie haben vor einem Jahr ein Café für Radfahrer eröffnet. Wie kam es dazu?"],["M1","Ich fahre selbst sehr viel Rad. Früher habe ich als Ingenieur gearbeitet, aber ich wollte immer etwas Eigenes machen. Und so etwas gab es in unserer Stadt noch nicht. Meine Frau war am Anfang nicht so begeistert, aber heute backt sie sogar die Kuchen für uns."],["F1","Was ist denn anders als in einem normalen Café?"],["M1","Man kann bei uns nicht nur Kaffee trinken, sondern auch kleine Reparaturen machen. Werkzeug liegt immer bereit. Wenn jemand Hilfe braucht, zeige ich ihm, wie es geht. Selbst reparieren muss man aber schon."],["F1","Und wer sind Ihre Gäste?"],["M1","Am Wochenende kommen viele Familien mit Kindern, die eine Radtour machen. Unter der Woche sind es eher Studenten, weil die Universität gleich um die Ecke ist."],["F1","Läuft das Café gut?"],["M1","Am Anfang war es schwierig. Im ersten Winter kamen kaum Gäste. Aber inzwischen habe ich zwei Mitarbeiter, und im Sommer machen wir sogar Abendkurse für Anfänger. Dort lernen die Leute zum Beispiel, wie man einen Reifen wechselt. Die Plätze sind immer sehr schnell weg."],["F1","Was planen Sie für die Zukunft?"],["M1","Ich möchte gern ein zweites Café eröffnen, aber erst in zwei, drei Jahren. Im Moment habe ich dafür keine Zeit."]]),
 "beispiel":it("Herr Krüger hat das Café vor einem Jahr eröffnet.",["Ja","Nein"],0),
 "items":[
 it("Herr Krüger war früher Ingenieur.",["Ja","Nein"],0,"«Früher habe ich als Ingenieur gearbeitet»."),
 it("Im Café reparieren die Mitarbeiter die Fahrräder für die Gäste.",["Ja","Nein"],1,"Él enseña cómo se hace, pero «selbst reparieren muss man aber schon»."),
 it("Unter der Woche kommen vor allem Familien.",["Ja","Nein"],1,"Las familias vienen el fin de semana; entre semana, estudiantes."),
 it("Im ersten Winter hatte das Café wenige Gäste.",["Ja","Nein"],0,"«Im ersten Winter kamen kaum Gäste»: kaum = casi ninguno."),
 it("Herr Krüger eröffnet bald ein zweites Café.",["Ja","Nein"],1,"Quiere, pero «erst in zwei, drei Jahren»: no pronto.")]}]}

SETS=[lesen1,lesen2,hoeren1,schreiben1,schreiben2]
