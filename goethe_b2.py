# Goethe-Zertifikat B2 · Modellsatz 1 propio (Lesen 5 Teile/30, Hören 4 Teile/30, Schreiben 2 Teile)
def it(p,o,c,exp="",**k):
    d={"p":p,"o":o,"c":c,"exp":exp}; d.update(k); return d
RF=["Richtig","Falsch"]
def rf(p,v,exp="",**k): return it(p,RF,0 if v else 1,exp,**k)
def A(id,veces,lineas,titulo=None): return {"id":id,"veces":veces,"lineas":lineas,"titulo":titulo}
P4=["a","b","c","d"]
H8=["a","b","c","d","e","f","g","h"]

b2_lesen={"id":"goethe-b2-lesen-1","examen":"goethe","nivel":"B2","modulo":"lesen","titulo":"Modellsatz 1","minutos":65,"teile":[
{"titulo":"Teil 1","consigna":"Sie lesen in einem Forum Beiträge zum Thema „Stadt oder Land?“. Auf welche der vier Personen (a–d) treffen die Aussagen 1 bis 9 zu? Die Personen können mehrmals gewählt werden.","texto":"""a · Miriam, 38
Vor drei Jahren sind wir von Berlin in ein kleines Dorf in Brandenburg gezogen, und ich habe es keinen Tag bereut. Da ich als Grafikerin fast nur von zu Hause aus arbeite, war der Umzug kein Problem. Als wir ankamen, standen gleich die Nachbarn vor der Tür und haben beim Tragen der Möbel geholfen – so etwas hatte ich in zwölf Jahren Berlin nicht erlebt. Natürlich geht ohne Auto hier nichts, und ab und zu fehlen mir das Theater und die Konzerte, für die ich früher nur zehn Minuten fahren musste. Aber unsere Kinder können draußen spielen, ohne dass ich ständig Angst haben muss. Meine Tochter hat im ersten Sommer schwimmen gelernt, im See hinter der Kirche, und mein Sohn kennt inzwischen jede Kuh mit Namen. Meine Berliner Freundinnen hatten vorhergesagt, dass ich spätestens nach dem ersten Winter zurückkomme. Stattdessen sitzen sie jetzt im August bei uns im Garten und fragen, ob im Ort noch ein Haus frei ist. Man muss es allerdings mögen, dass abends um neun wirklich gar nichts mehr passiert.

b · Thomas, 45
Ich bin in einem Dorf in Niedersachsen aufgewachsen und mit neunzehn zum Studium nach Hamburg gegangen. Zurück wollte ich nie. Auf dem Dorf wusste jeder alles über jeden; wenn man mit den falschen Leuten gesehen wurde, sprach am nächsten Tag die halbe Nachbarschaft darüber. In der Stadt kann ich leben, wie ich will, und niemanden interessiert es. Ärgerlich ist allerdings die Miete: Für meine Zweizimmerwohnung geht inzwischen fast die Hälfte meines Gehalts drauf. Mein Bruder wohnt bis heute zwei Häuser neben meinen Eltern und schüttelt über mich den Kopf. Wenn ich ihn besuche, freue ich mich über die gute Luft und das Frühstück, aber spätestens am Sonntagnachmittag werde ich unruhig. Hier in Hamburg gehe ich abends um elf noch schnell etwas essen, treffe in meiner Straße Menschen aus der ganzen Welt, und keiner fragt, warum ich mit Mitte vierzig nicht verheiratet bin.

c · Ilse, 71
Vierzig Jahre habe ich in Köln gewohnt, aber als mein Mann gestorben ist, bin ich in die Kleinstadt zurückgezogen, in der ich als Kind gelebt habe. Hier kenne ich die Leute, man hilft sich gegenseitig, und beim Bäcker hat man immer Zeit für ein Gespräch. Was mir allerdings Sorgen macht: Unser Hausarzt hört nächstes Jahr auf, und bisher hat sich niemand gefunden, der die Praxis übernimmt. Der nächste Facharzt ist schon jetzt vierzig Kilometer entfernt. Meine Tochter hatte zuerst Bedenken und meinte, man könne nicht einfach an einen Ort zurückgehen, den man vor so langer Zeit verlassen hat. Natürlich ist vieles anders als früher: Aus der Schule ist ein Museum geworden, und das Kino gibt es nicht mehr. Aber wenn ich über den Markt gehe, sprechen mich Leute an, mit denen ich in derselben Klasse gesessen habe. Das tut mir gut, gerade an den langen Winterabenden.

d · Kai, 21
Ich studiere in Leipzig, wohne aber noch bei meinen Eltern auf dem Dorf. Jeden Tag pendle ich über eine Stunde mit dem Zug, und der ist gefühlt jeden zweiten Tag zu spät. Ehrlich gesagt würde ich sofort in die Stadt ziehen, aber dafür müsste ich neben dem Studium noch viel mehr jobben, und das schaffe ich zeitlich nicht. Was mich hier hält, ist vor allem mein Fußballverein: Fast alle meine Freunde kenne ich von dort. Zweimal die Woche ist Training, sonntags wird gespielt, und danach sitzen wir noch stundenlang zusammen. Meine Kommilitonen verstehen nicht, warum ich nach der Vorlesung immer gleich zum Bahnhof renne. Auf Partys bin ich jedenfalls derjenige, der als Erster geht, weil die letzte Bahn kurz vor Mitternacht fährt. Immerhin schaffe ich unterwegs einen großen Teil meiner Lektüre, wenn ich einen Sitzplatz bekomme und neben mir niemand telefoniert.""",
 "beispiel":it("Wer arbeitet meistens von zu Hause aus?",P4,0),
 "items":[
 it("Wer schätzt es, dass sich in der Stadt niemand für das Privatleben der anderen interessiert?",P4,1,"Thomas: en el pueblo todos sabían todo; en la ciudad «niemanden interessiert es»."),
 it("Wer macht sich Sorgen um die medizinische Versorgung?",P4,2,"Ilse: su médico se jubila y nadie coge la consulta."),
 it("Wer würde gern umziehen, schafft es aber im Moment nicht?",P4,3,"Kai se mudaría «sofort», pero tendría que trabajar más."),
 it("Wer hat beim Umzug Hilfe bekommen?",P4,0,"Miriam: los vecinos ayudaron a llevar los muebles."),
 it("Wer gibt einen großen Teil seines Einkommens für die Wohnung aus?",P4,1,"Thomas: casi la mitad del sueldo."),
 it("Wer ärgert sich über Verspätungen?",P4,3,"Kai: el tren llega tarde «jeden zweiten Tag»."),
 it("Wer vermisst manchmal das kulturelle Angebot der Stadt?",P4,0,"Miriam echa de menos el teatro y los conciertos."),
 it("Wer ist an den Ort seiner Kindheit zurückgekehrt?",P4,2,"Ilse volvió a la pequeña ciudad donde vivió de niña."),
 it("Wer hat seine Freunde vor allem über einen Verein gefunden?",P4,3,"Kai: casi todos sus amigos son del club de fútbol.")]},
{"titulo":"Teil 2","consigna":"Lesen Sie den Text. Welche Sätze a bis h passen in die Lücken 10 bis 15? Zwei Sätze passen nicht.","texto":"""Abschalten auf Zeit

Smartphone abgeben, Laptop zu Hause lassen: Immer mehr Menschen buchen sogenannte Digital-Detox-Urlaube. (10) ___ Die Teilnehmenden geben ihre Geräte am ersten Tag an der Rezeption ab und bekommen sie erst bei der Abreise zurück. Auch Armbanduhren mit Internetverbindung und Lesegeräte müssen in das kleine Schließfach, für das nur die Leitung einen Schlüssel besitzt.

Marion Fuchs leitet seit vier Jahren ein solches Camp im Schwarzwald. „Die ersten zwei Tage sind für fast alle schwierig“, erzählt sie. (11) ___ Danach aber, so Fuchs, verändere sich etwas: Die Gäste schliefen besser, redeten mehr miteinander und nähmen ihre Umgebung bewusster wahr. Ein Gast habe ihr einmal gesagt, er habe zum ersten Mal seit Jahren wieder bemerkt, wie laut die Vögel am Morgen singen.

Das Programm ist bewusst einfach gehalten. Es gibt gemeinsame Wanderungen, Kochkurse und Abende am Lagerfeuer. (12) ___ „Viele merken erst hier, wie oft sie sonst aus reiner Gewohnheit aufs Handy schauen“, sagt Fuchs. Für dringende Fälle gibt es im Büro ein altes Festnetztelefon mit Wählscheibe. Benutzt wird es erstaunlich selten.

Wissenschaftler sehen den Trend mit gemischten Gefühlen. (13) ___ Der Psychologe Jan Berger von der Universität Tübingen warnt jedoch davor, zu viel zu erwarten: „Eine Woche ohne Handy ändert wenig, wenn man danach genauso weitermacht wie vorher.“ Er vergleicht das mit einer Diät: Auch da sei nicht die erste Woche das Problem, sondern die Zeit danach.

(14) ___ Fuchs gibt ihren Gästen deshalb zum Abschied ein paar Tipps mit: das Handy nachts nicht im Schlafzimmer laden, Benachrichtigungen ausschalten, feste handyfreie Zeiten einplanen. Manche schreiben ihr noch Monate später eine Postkarte und berichten, was davon sie tatsächlich durchgehalten haben und was nicht.

Billig ist das Angebot übrigens nicht: Eine Woche im Camp kostet rund 900 Euro. (15) ___ Offenbar sind viele bereit, für etwas Ruhe tief in die Tasche zu greifen. Eine Lehrerin aus Stuttgart hat gerade zum dritten Mal gebucht. Eigentlich, sagt sie lachend, könnte sie ihr Handy ja auch zu Hause ausschalten. Nur mache sie es dort eben nie.


a  Trotzdem ist das Camp fast das ganze Jahr ausgebucht.
b  Viele greifen ständig in die Tasche, obwohl ihr Handy gar nicht mehr da ist.
c  Wer möchte, kann aber auch einfach in der Hängematte liegen und lesen.
d  Studien zeigen zwar, dass Pausen vom Bildschirm Stress verringern können.
e  Entscheidend sei vielmehr, was nach der Rückkehr in den Alltag passiere.
f  Das Prinzip ist einfach: eine Woche ganz ohne Internet.
g  Die meisten Teilnehmer sind jünger als dreißig Jahre.
h  Im Winter ist das Camp deshalb geschlossen.""",
 "items":[
 it("Lücke 10",H8,5,"Tras «Digital-Detox-Urlaube» se explica el principio; la frase siguiente lo desarrolla."),
 it("Lücke 11",H8,1,"Explica por qué los dos primeros días son difíciles."),
 it("Lücke 12",H8,2,"«aber auch»: alternativa al programa de actividades."),
 it("Lücke 13",H8,3,"«zwar» anuncia el «jedoch» de la frase siguiente: sí, pero…"),
 it("Lücke 14",H8,4,"«deshalb» de la frase siguiente: los consejos para la vuelta a la rutina."),
 it("Lücke 15",H8,0,"«Trotzdem»: aunque es caro, está lleno. g y h no encajan en ningún hueco.")]},
{"titulo":"Teil 3","consigna":"Lesen Sie den Text und die Aufgaben 16 bis 21. Welche Antwort ist richtig?","texto":"""Pepe rollt durch die Flure

Im Seniorenheim „Haus am See“ in Garbsen bei Hannover rollt seit einem Jahr ein ungewöhnlicher Mitarbeiter durch die Flure. „Pepe“, wie die Bewohner den knapp einen Meter großen Roboter getauft haben, bringt Getränke, erinnert an Termine und spielt mit den Bewohnern Gedächtnisspiele. Das Heim nimmt an einem Forschungsprojekt der Technischen Universität Braunschweig teil, das untersucht, wie Roboter das Pflegepersonal entlasten können.

Die Skepsis war anfangs groß – allerdings weniger bei den Bewohnern als bei den Pflegekräften. „Viele hatten Angst, dass hier Stellen gestrichen werden sollen“, erzählt Heimleiterin Karin Vogt. Diese Sorge habe sich nicht bestätigt: Kein Arbeitsplatz sei weggefallen. Stattdessen übernehme der Roboter Wege und Routineaufgaben, sodass mehr Zeit für Gespräche und echte Pflege bleibe. Pro Schicht spare das Team nach eigenen Berechnungen etwa anderthalb Stunden.

Die Bewohner haben sich schnell an Pepe gewöhnt. Die 87-jährige Hedwig Brauer gibt zu, dass sie am Anfang nicht mit ihm reden wollte. „Inzwischen warte ich jeden Nachmittag auf ihn, weil wir dann zusammen Quiz spielen“, sagt sie lachend. Einen Menschen könne er aber natürlich nicht ersetzen.

Ganz ohne Probleme läuft der Alltag mit dem Roboter allerdings nicht. Teppiche und Türschwellen sind für ihn schwer zu überwinden, und bei Dialekt versteht er oft nur die Hälfte. Außerdem darf Pepe aus rechtlichen Gründen keine Medikamente verteilen – entgegen dem, was viele Besucher glauben.

Ob solche Roboter bald in vielen Heimen stehen, ist offen. Ein Gerät kostet derzeit rund 30.000 Euro, dazu kommen Wartung und Software. Das Forschungsteam hofft, dass die Preise in den nächsten Jahren deutlich sinken. Bis dahin bleibt Pepe vor allem eines: ein Experiment.""",
 "items":[
 it("Der Roboter im Seniorenheim …",["ersetzt eine Pflegekraft.","ist Teil eines wissenschaftlichen Projekts.","wurde von den Bewohnern gemeinsam ausgesucht und gekauft."],1,"El centro participa en un proyecto de investigación de la TU Braunschweig."),
 it("Am Anfang waren vor allem …",["die Bewohner gegen den Roboter.","die Pflegekräfte besorgt.","die Angehörigen begeistert."],1,"«weniger bei den Bewohnern als bei den Pflegekräften»: temían perder su puesto."),
 it("Durch den Roboter …",["arbeiten deutlich weniger Menschen in diesem Heim.","hat das Personal mehr Zeit für die Bewohner.","dauern die Schichten länger."],1,"Ningún puesto desapareció; ahorran hora y media por turno para hablar y cuidar."),
 it("Frau Brauer …",["spricht bis heute nicht mit dem Roboter.","findet den Roboter besser als die Pflegekräfte.","freut sich inzwischen auf die Spiele mit ihm."],2,"Al principio no quería hablar con él; ahora lo espera para jugar al quiz."),
 it("Der Roboter …",["versteht nicht alle Menschen gut.","verteilt die Medikamente.","fährt problemlos über Teppiche."],0,"Con dialecto entiende la mitad. La trampa: no puede repartir medicamentos."),
 it("Warum ist unklar, ob es bald mehr solche Roboter gibt?",["Weil die Bewohner sie nicht mögen.","Weil sie noch sehr teuer sind.","Weil das Projekt beendet wird."],1,"Unos 30.000 € más mantenimiento.")]},
{"titulo":"Teil 4","consigna":"Sie lesen in einer Zeitung Kommentare zum Thema „Autofreie Innenstädte“. Welche Aussage a bis h passt zu welchem Kommentar 22 bis 27? Eine Aussage passt nicht. Die Aussage aus dem Beispiel können Sie nicht mehr wählen.","texto":"""Aussagen
a  Autofreie Innenstädte schaden dem Einzelhandel.
b  Ohne Autos wird die Luft in der Stadt besser.
c  Für Menschen, die nicht gut gehen können, muss es Ausnahmen geben.
d  Zuerst muss der öffentliche Nahverkehr besser werden.
e  Andere Länder zeigen, dass es funktioniert.
f  Die Entscheidung sollten die Bürger selbst treffen.
g  Mehr Platz für Fußgänger macht die Stadt lebendiger.
h  Elektroautos lösen das Problem.

Beispiel · Lea, Freiburg
In Kopenhagen und Utrecht hat man vor Jahren angefangen, die Zentren für Autos zu sperren. Heute möchte dort niemand mehr zurück. Warum sollte das bei uns nicht klappen?

22 · Herbert, Kassel
Ich habe seit zwanzig Jahren ein Schuhgeschäft in der Altstadt. Seit die Parkplätze vor der Tür weggefallen sind, kommen deutlich weniger Kunden. Viele fahren jetzt lieber ins Einkaufszentrum am Stadtrand, wo man kostenlos parken kann.

23 · Selin, Dortmund
Ich würde mein Auto sofort stehen lassen. Aber der Bus in mein Viertel fährt abends nur einmal pro Stunde und am Sonntag gar nicht. Solange sich das nicht ändert, ist ein Autoverbot unfair.

24 · Robert, Bremen
Meine Mutter sitzt im Rollstuhl. Für sie ist das Auto die einzige Möglichkeit, zum Arzt in der Innenstadt zu kommen. Ich bin nicht grundsätzlich gegen autofreie Zonen, aber man darf solche Menschen nicht vergessen.

25 · Anja, Münster
Seit unsere Hauptstraße eine Fußgängerzone ist, sitzen die Leute draußen in Cafés, Kinder spielen, und abends ist mehr los als früher. Ich hätte nie gedacht, wie sehr sich die Atmosphäre verändern würde.

26 · Peter, Augsburg
Solche Entscheidungen werden viel zu oft im Rathaus getroffen, ohne dass man die Betroffenen fragt. Eine Bürgerbefragung wäre der richtige Weg – egal, wie das Ergebnis aussieht.

27 · Maria, Stuttgart
Ich wohne an einer der meistbefahrenen Straßen der Stadt. Im Sommer kann ich die Fenster kaum öffnen, so schlecht ist die Luft. Jedes Auto weniger ist für mich ein Gewinn.""",
 "beispiel":it("Lea",["e"],0),
 "items":[
 it("Herbert",["a","b","c","d","f","g","h"],0,"Su tienda tiene menos clientes desde que quitaron el aparcamiento."),
 it("Selin",["a","b","c","d","f","g","h"],3,"Dejaría el coche si el autobús fuera mejor."),
 it("Robert",["a","b","c","d","f","g","h"],2,"Su madre va en silla de ruedas: hacen falta excepciones."),
 it("Anja",["a","b","c","d","f","g","h"],5,"Cafés, niños jugando, más vida: g."),
 it("Peter",["a","b","c","d","f","g","h"],4,"Que decidan los ciudadanos con una consulta."),
 it("Maria",["a","b","c","d","f","g","h"],1,"El aire de su calle es malísimo. La h no encaja con nadie.")]},
{"titulo":"Teil 5","consigna":"Sie lesen die Teilnahmebedingungen einer Sprachreise. Welche Überschrift a bis h passt zu welchem Paragrafen 28 bis 30? Vier Überschriften passen nicht. Die Überschrift aus dem Beispiel können Sie nicht mehr wählen.","texto":"""Überschriften
a  Anmeldung und Bezahlung
b  Unterkunft bei Gastfamilien
c  Rücktritt durch den Teilnehmer
d  Versicherung
e  Mindestteilnehmerzahl
f  Anreise
g  Bescheinigung am Kursende
h  Kursänderungen durch den Veranstalter

Teilnahmebedingungen · Sprachreisen „Lingua Plus“

§ 0 (Beispiel)
Die Anmeldung erfolgt online oder schriftlich. Nach Eingang der Anmeldung erhalten Sie eine Bestätigung und die Rechnung. Eine Anzahlung von 20 % ist innerhalb von 14 Tagen fällig, der Restbetrag spätestens vier Wochen vor Kursbeginn.

§ 28
Sie können jederzeit vor Beginn der Reise schriftlich zurücktreten. Bei einem Rücktritt bis 30 Tage vor Kursbeginn berechnen wir 10 % des Reisepreises, danach 50 %. Wir empfehlen, eine Reiserücktrittsversicherung abzuschließen.

§ 29
Die Teilnehmenden wohnen in sorgfältig ausgewählten Familien in Einzelzimmern mit Frühstück und Abendessen. Besondere Wünsche, etwa vegetarische Ernährung oder Allergien, teilen Sie uns bitte bei der Anmeldung mit.

§ 30
Wer mindestens 80 % des Unterrichts besucht hat, erhält am letzten Kurstag eine Bestätigung über das erreichte Sprachniveau. Für einen offiziellen Sprachnachweis kann zusätzlich eine externe Prüfung abgelegt werden.""",
 "beispiel":it("§ 0",["a"],0),
 "items":[
 it("§ 28",["b","c","d","e","f","g","h"],1,"Trata de cancelar la reserva. La d es la trampa: el seguro solo se recomienda al final."),
 it("§ 29",["b","c","d","e","f","g","h"],0,"Alojamiento en familias."),
 it("§ 30",["b","c","d","e","f","g","h"],5,"El certificado del último día.")]}]}

b2_hoeren={"id":"goethe-b2-hoeren-1","examen":"goethe","nivel":"B2","modulo":"hoeren","titulo":"Modellsatz 1","minutos":40,"teile":[
{"titulo":"Teil 1","consigna":"Sie hören fünf Texte. Sie hören jeden Text einmal. Zu jedem Text lösen Sie zwei Aufgaben. Wählen Sie bei jeder Aufgabe die richtige Lösung.",
 "items":[
 rf("Die Fortbildung im März findet nicht statt.",True,"El proveedor la ha cancelado por falta de participantes.",audio=A("b2h1-1",1,[["F1","Hallo Herr Seidel, hier ist Nicole Brandt aus der Personalabteilung. Es geht um Ihre Fortbildung im März. Leider hat der Anbieter den Termin abgesagt, weil sich zu wenige Teilnehmer angemeldet haben. Es gibt aber einen Ersatztermin im Mai, allerdings in Köln statt hier in Düsseldorf. Die Reisekosten würde die Firma natürlich übernehmen. Wenn Sie Interesse haben, müssten Sie sich bis Ende der Woche verbindlich anmelden, am besten direkt über das Online-Portal. Bei Fragen erreichen Sie mich unter der Durchwahl 218."]],"Text 1")),
 it("Was soll Herr Seidel tun, wenn er teilnehmen möchte?",["Frau Brandt bis Freitag zurückrufen.","Sich bis Ende der Woche online anmelden.","Die Reisekosten im Voraus bezahlen."],1,"«bis Ende der Woche verbindlich anmelden … über das Online-Portal». Llamar es solo si tiene preguntas."),
 rf("Die Bienen konnten echte Menschen voneinander unterscheiden.",False,"«zumindest auf Fotos»: solo con fotos.",audio=A("b2h1-2",1,[["M2","Wussten Sie, dass Bienen Gesichter erkennen können? Forscher der Universität Würzburg haben herausgefunden, dass Honigbienen sich menschliche Gesichter merken können, zumindest auf Fotos. Die Tiere wurden mit Zuckerwasser belohnt, wenn sie zu einem bestimmten Bild flogen. Noch zwei Tage später fanden sie das richtige Gesicht unter mehreren anderen. Die Wissenschaftler hoffen, mit diesen Ergebnissen Computerprogramme zur Gesichtserkennung zu verbessern, denn das Gehirn einer Biene ist winzig und arbeitet trotzdem sehr effizient."]],"Text 2")),
 it("Die Forscher möchten mit den Ergebnissen …",["Bienen besser schützen.","Software verbessern.","mehr Honig produzieren."],1,"Programas de reconocimiento facial."),
 rf("Die Lesung fällt aus.",False,"No se cancela: cambia de sala y de hora.",audio=A("b2h1-3",1,[["F2","Sehr geehrte Besucherinnen und Besucher der Buchmesse, wegen einer technischen Störung muss die Halle 3 vorübergehend geschlossen werden. Die Lesung, die um 14 Uhr in Halle 3 stattfinden sollte, wird in den Saal Europa im Kongresszentrum verlegt. Beginn ist nun 14 Uhr 30. Bitte nutzen Sie den Ausgang Ost; der Weg zum Kongresszentrum ist ausgeschildert. Wir bitten um Ihr Verständnis."]],"Text 3")),
 it("Die Lesung beginnt …",["um 14 Uhr in Halle 3.","um 14.30 Uhr im Kongresszentrum.","um 14.30 Uhr am Ausgang Ost."],1,"Sala Europa del Kongresszentrum a las 14:30. La salida Este es solo el camino."),
 rf("Die Frist von 14 Tagen beginnt mit dem Tag der Bestellung.",False,"Empieza cuando recibes la mercancía.",audio=A("b2h1-4",1,[["M3","Und nun unser Verbrauchertipp: Wer im Internet einkauft, hat in der Regel vierzehn Tage Zeit, die Ware ohne Angabe von Gründen zurückzuschicken. Diese Frist beginnt aber nicht mit der Bestellung, sondern erst, wenn Sie die Ware erhalten haben. Achtung: Bei individuell angefertigten Produkten, etwa einem Kalender mit eigenen Fotos, gilt das Widerrufsrecht nicht. Und auch bei Flugtickets oder Konzertkarten für einen festen Termin können Sie nicht einfach widerrufen."]],"Text 4")),
 it("Kein Widerrufsrecht gibt es zum Beispiel bei …",["Kleidung.","einem Fotokalender.","Elektrogeräten."],1,"Productos personalizados, como un calendario con tus fotos."),
 rf("Die Besichtigung ist um fünf Uhr.",False,"Se corrige: «um halb sechs, nicht um fünf».",audio=A("b2h1-5",1,[["M1","Hey Jana, Tobi hier. Du, das mit der Wohnungsbesichtigung morgen klappt doch. Der Vermieter hat zurückgerufen, wir können um halb sechs kommen, nicht um fünf. Ich schaffe es aber erst direkt nach der Arbeit, also treffen wir uns am besten gleich vor dem Haus, nicht an der U-Bahn. Und denk bitte an die Gehaltsnachweise. Die will er unbedingt sehen, sonst brauchen wir gar nicht erst hinzugehen."]],"Text 5")),
 it("Was soll Jana mitbringen?",["die Miete für den ersten Monat","Nachweise über ihr Einkommen","den Mietvertrag"],1,"Gehaltsnachweise = nóminas, justificantes de ingresos.")]},
{"titulo":"Teil 2","consigna":"Sie hören im Radio ein Interview. Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
 "audio":A("b2h2",2,[["M1","In unserer Reihe „Neue Wege“ spreche ich heute mit Lena Hartmann. Sie hat vor fünf Jahren in Freiburg einen der ersten Unverpackt-Läden Deutschlands eröffnet. Frau Hartmann, wie sind Sie auf die Idee gekommen?"],["F1","Ehrlich gesagt aus Ärger. Ich war damals Lehrerin und habe mit meiner Klasse ein Projekt über Plastikmüll gemacht. Die Schüler sollten eine Woche lang ihren Müll sammeln. Am Ende waren alle schockiert, und ich am meisten. Ich wollte etwas ändern, aber in den Supermärkten gab es kaum Alternativen."],["M1","Und dann haben Sie gleich Ihren Job gekündigt?"],["F1","Nein, so mutig war ich nicht. Ich bin zuerst auf eine halbe Stelle gegangen und habe den Laden am Anfang mit einer Freundin zusammen geführt. Erst nach zwei Jahren, als klar war, dass es funktioniert, habe ich die Schule ganz verlassen."],["M1","Wie funktioniert das Einkaufen bei Ihnen?"],["F1","Die Kunden bringen ihre eigenen Gläser oder Dosen mit, wiegen sie leer, füllen Nudeln, Reis, Müsli oder auch Waschmittel ab und bezahlen nach Gewicht. Wer keine Behälter dabeihat, kann bei uns Pfandgläser bekommen."],["M1","Sind Ihre Produkte nicht teurer als im Supermarkt?"],["F1","Manche ja, das liegt vor allem daran, dass fast alles bei uns Bio-Qualität hat. Aber man kauft auch genau die Menge, die man braucht. Viele Kunden erzählen mir, dass sie viel weniger Lebensmittel wegwerfen als früher und am Ende sogar Geld sparen."],["M1","Wer sind Ihre Kunden?"],["F1","Am Anfang waren es fast nur Studierende und junge Familien. Inzwischen kommen aber auch viele ältere Leute. Die sagen oft: So haben wir früher auch eingekauft, beim Krämer um die Ecke."],["M1","Was war die größte Schwierigkeit?"],["F1","Die Lieferanten. Viele Hersteller liefern nur in kleinen Plastikpackungen. Wir mussten lange suchen, bis wir Partner gefunden hatten, die uns große Säcke oder Mehrwegbehälter schicken. Daran arbeiten wir bis heute."],["M1","Und Ihre Pläne?"],["F1","Eine Kette möchte ich nicht aufbauen. Aber ich berate inzwischen Leute, die selbst einen Laden eröffnen wollen. Das macht mir fast genauso viel Spaß wie früher das Unterrichten."]],"Interview"),
 "items":[
 it("Frau Hartmann kam auf die Idee für ihren Laden …",["weil sie in einem Supermarkt gearbeitet hat.","durch ein Projekt mit ihrer Schulklasse.","weil ihre Schüler einen Laden eröffnen wollten."],1,"El proyecto sobre basura plástica con su clase."),
 it("Ihren Beruf als Lehrerin …",["hat sie schon nach wenigen Wochen aufgegeben.","hat sie nach zwei Jahren ganz aufgegeben.","übt sie immer noch in Teilzeit aus."],1,"Primero media jornada; «erst nach zwei Jahren … die Schule ganz verlassen»."),
 it("Wer keine eigenen Behälter mitbringt, …",["kann nicht einkaufen.","muss an der Kasse Plastiktüten kaufen.","kann Gläser gegen Pfand bekommen."],2,"«kann bei uns Pfandgläser bekommen»."),
 it("Viele Kunden sparen Geld, weil …",["die Produkte billiger sind.","sie weniger Lebensmittel wegwerfen.","sie keine Bio-Produkte kaufen."],1,"Algunos productos son más caros, pero compran lo justo y tiran menos."),
 it("Ältere Kunden …",["kommen selten in den Laden.","erinnert der Laden an früher.","beschweren sich über die Preise."],1,"«So haben wir früher auch eingekauft»."),
 it("Was ist bis heute schwierig?",["Lieferanten zu finden, die ohne Plastik liefern.","Kunden zu gewinnen.","Mitarbeiter zu finden, die auch am Samstag arbeiten."],0,"«Die Lieferanten … Daran arbeiten wir bis heute».")]},
{"titulo":"Teil 3","consigna":"Sie hören eine Diskussion im Radio. Sie hören den Text einmal. Wer sagt was? Die Gäste sind Katrin Sommer, Unternehmensberaterin, und Derya Yilmaz von der Gewerkschaft.",
 "audio":A("b2h3",1,[["M1","Willkommen bei „Arbeitswelten“. Immer mehr Unternehmen testen die Vier-Tage-Woche. Darüber spreche ich heute mit Katrin Sommer, Unternehmensberaterin, und Derya Yilmaz von der Gewerkschaft. Frau Yilmaz, ist die Vier-Tage-Woche die Zukunft?"],["F2","Für viele Beschäftigte wäre sie ein großer Gewinn. Die Menschen sind heute erschöpfter als früher, die Zahl der Krankschreibungen wegen Stress steigt seit Jahren. Ein zusätzlicher freier Tag gibt Zeit für Familie und Erholung. Wichtig ist für uns aber: bei vollem Lohn."],["M1","Frau Sommer, können sich Unternehmen das leisten?"],["F1","Einige ja. Ich begleite gerade drei Firmen, die das testen, und in zwei davon ist die Produktivität sogar gestiegen. Die Leute machen weniger Pausen und weniger überflüssige Meetings. Aber das gilt nicht für jede Branche. In einem Krankenhaus oder im Einzelhandel kann man nicht einfach einen Tag schließen."],["M1","Dort bräuchte man also mehr Personal."],["M1","Wie sieht so ein Test in der Praxis eigentlich aus,Frau Sommer?"],["F1","Meistens läuft er über sechs Monate. Vorher schauen wir gemeinsam mit den Teams,welche Aufgaben wirklich nötig sind und wo Zeit verloren geht. Oft sind das lange Abstimmungsrunden oder E-Mails,die man sich sparen könnte. Wichtig ist,dass die Kunden nichts davon merken: Irgendjemand muss am Freitag erreichbar sein,also wechseln sich die Kolleginnen und Kollegen ab."],["F1","Genau, und das gibt es in vielen Bereichen schlicht nicht."],["F2","Das ist richtig, aber gerade deshalb müssen diese Berufe attraktiver werden. Junge Leute wählen heute ihren Arbeitgeber auch danach aus, wie viel Freizeit sie haben."],["M1","In Großbritannien hat ein großer Versuch mit über sechzig Firmen gezeigt, dass die meisten danach bei der Vier-Tage-Woche geblieben sind."],["F1","Das stimmt. Allerdings haben vor allem Firmen mitgemacht, die ohnehin offen dafür waren. Das Ergebnis lässt sich nicht einfach auf alle übertragen."],["M1","Frau Yilmaz,was sagen denn die Beschäftigten selbst,mit denen Sie sprechen?"],["F2","Die Rückmeldungen sind sehr positiv. Viele erzählen,dass sie Arzttermine oder Behördengänge jetzt am freien Tag erledigen und das Wochenende wirklich für sich haben. Eine Kollegin aus einer Druckerei hat mir gesagt,sie habe zum ersten Mal seit Jahren das Gefühl,nicht ständig hinterherzulaufen. Natürlich gibt es auch Kritik,etwa wenn an vier Tagen so viel Arbeit wartet,dass die Tage sehr lang werden."],["F2","Ich würde mir wünschen, dass der Staat solche Pilotprojekte finanziell unterstützt, damit auch kleinere Betriebe es ausprobieren können."],["M1","Und was ist mit Beschäftigten, die gar nicht weniger arbeiten wollen?"],["F1","Die gibt es durchaus. Gerade Führungskräfte haben oft Sorge, dass sie ihr Pensum in vier Tagen nicht schaffen. Flexibilität ist deshalb wichtiger als ein starres Modell für alle."],["F2","Da stimme ich zu: Niemand sollte gezwungen werden."]],"Diskussion"),
 "beispiel":it("Viele Firmen probieren das Modell zurzeit aus.",["Moderator","Katrin Sommer","Derya Yilmaz"],0),
 "items":[
 it("Immer mehr Menschen werden wegen Stress krank.",["Moderator","Katrin Sommer","Derya Yilmaz"],2,"Yilmaz: las bajas por estrés suben desde hace años."),
 it("In manchen Firmen arbeiten die Leute in vier Tagen effektiver.",["Moderator","Katrin Sommer","Derya Yilmaz"],1,"Sommer: en dos de tres empresas subió la productividad."),
 it("Berufe mit Personalmangel müssen interessanter werden.",["Moderator","Katrin Sommer","Derya Yilmaz"],2,"Yilmaz: «müssen diese Berufe attraktiver werden»."),
 it("Ein Versuch im Ausland war überwiegend erfolgreich.",["Moderator","Katrin Sommer","Derya Yilmaz"],0,"El moderador cuenta el experimento británico."),
 it("Die Ergebnisse dieses Versuchs gelten nicht für alle Firmen.",["Moderator","Katrin Sommer","Derya Yilmaz"],1,"Sommer: participaron empresas que ya estaban abiertas a ello."),
 it("Kleine Betriebe sollten beim Ausprobieren Geld vom Staat bekommen.",["Moderator","Katrin Sommer","Derya Yilmaz"],2,"Yilmaz pide que el Estado financie los proyectos piloto.")]},
{"titulo":"Teil 4","consigna":"Sie hören einen Vortrag. Sie hören den Text zweimal. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
 "audio":A("b2h4",2,[["F1","Guten Tag, meine Damen und Herren. In meinem heutigen Vortrag geht es um ein Thema, das uns alle betrifft: den Schlaf. Etwa ein Drittel unseres Lebens verbringen wir schlafend, und trotzdem wissen viele erstaunlich wenig darüber. Ich möchte Ihnen heute einige Ergebnisse der Schlafforschung vorstellen und mit ein paar Irrtümern aufräumen. Am Ende gebe ich Ihnen außerdem einige praktische Tipps mit auf den Weg."],["F1","Beginnen wir mit einer weit verbreiteten Annahme: dass jeder Mensch acht Stunden Schlaf braucht. Tatsächlich ist der Schlafbedarf sehr individuell. Die meisten Erwachsenen brauchen zwischen sieben und neun Stunden, manche kommen aber auch mit sechs gut zurecht. Entscheidend ist nicht die Zahl, sondern ob man sich tagsüber ausgeruht fühlt."],["F1","Ein zweiter Punkt betrifft den sogenannten Chronotyp. Manche Menschen sind von Natur aus Frühaufsteher, andere Nachtmenschen. Das ist zu einem großen Teil genetisch bedingt und lässt sich durch Disziplin kaum ändern. Problematisch wird es, wenn Schule oder Arbeit früh beginnen: Gerade Jugendliche sind biologisch eher Nachtmenschen, müssen aber oft schon um acht im Klassenzimmer sitzen. In einigen Ländern hat man deshalb den Schulbeginn verschoben. Dort, wo die Schule später anfängt, berichten Lehrkräfte von aufmerksameren Schülerinnen und Schülern, und auch die Zahl der Fehltage geht zurück."],["F1","Kurz gesagt gibt es übrigens auch einen Unterschied zwischen der Dauer und der Qualität des Schlafs. Wer acht Stunden im Bett liegt,aber ständig aufwacht,ist am nächsten Morgen oft weniger erholt als jemand,der sieben Stunden am Stück schläft. In Schlaflaboren misst man deshalb nicht nur,wie lange jemand schläft,sondern auch,wie oft der Schlaf unterbrochen wird und wie lange die Tiefschlafphasen dauern."],["F1","Kommen wir zu den Störfaktoren. Häufig wird das blaue Licht von Bildschirmen als Hauptursache für schlechten Schlaf genannt. Die Forschung zeigt jedoch, dass der Inhalt wichtiger ist als das Licht: Wer kurz vor dem Schlafengehen aufregende Nachrichten liest oder sich über E-Mails ärgert, schläft schlechter ein, ganz egal, ob mit oder ohne Blaufilter."],["F1","Ein ähnlicher Effekt gilt übrigens für Sport. Bewegung am Tag ist eines der besten Mittel für einen guten Schlaf. Wer jedoch spät abends noch sehr intensiv trainiert,bringt den Kreislauf so in Schwung,dass das Einschlafen schwerfällt. Ein ruhiger Spaziergang nach dem Abendessen ist dagegen ideal."],["F1","Auch Alkohol wird oft unterschätzt. Viele glauben, ein Glas Wein helfe beim Einschlafen. Das stimmt zwar, aber in der zweiten Nachthälfte wird der Schlaf unruhiger, man wacht häufiger auf und ist am nächsten Morgen weniger erholt."],["F1","Was hilft also? Am wirksamsten ist Regelmäßigkeit: jeden Tag zur ungefähr gleichen Zeit aufstehen, auch am Wochenende. Ein kurzer Mittagsschlaf von höchstens zwanzig Minuten kann die Leistungsfähigkeit steigern; wer länger schläft, fühlt sich danach oft benommen. Hilfreich ist außerdem ein kühles, dunkles und ruhiges Schlafzimmer. Die ideale Temperatur liegt bei etwa achtzehn Grad, also deutlich kühler, als viele denken."],["F1","Und wenn man nachts wach liegt? Dann rate ich, nach etwa zwanzig Minuten aufzustehen und etwas Ruhiges zu tun, zum Beispiel zu lesen, bis man wieder müde wird. Wer sich im Bett wälzt und auf die Uhr schaut, verbindet das Bett mit Stress."],["F1","Zum Schluss noch eine gute Nachricht: Eine einzelne schlechte Nacht ist kein Grund zur Sorge. Unser Körper kann Schlafmangel bis zu einem gewissen Grad ausgleichen. Problematisch wird es erst, wenn der Schlaf über Wochen gestört ist. Dann sollte man ärztlichen Rat suchen."]],"Vortrag"),
 "items":[
 it("Wie viel Schlaf braucht ein Erwachsener laut der Referentin?",["genau acht Stunden","das ist von Mensch zu Mensch verschieden","jede Nacht mindestens neun oder zehn Stunden"],1,"«Der Schlafbedarf ist sehr individuell». Las ocho horas son la creencia que desmiente."),
 it("Der Chronotyp …",["lässt sich durch Disziplin ändern.","ist zum großen Teil angeboren.","spielt bei Jugendlichen keine Rolle."],1,"«zu einem großen Teil genetisch bedingt»."),
 it("Jugendliche …",["sind eher Frühaufsteher.","brauchen weniger Schlaf als Erwachsene.","haben oft Probleme mit dem frühen Schulbeginn."],2,"Son más bien nocturnos, pero entran a las ocho."),
 it("Beim Einschlafen stört vor allem, …",["dass Bildschirme blaues Licht haben.","was man vor dem Schlafen am Bildschirm liest.","dass man keinen Blaufilter benutzt."],1,"«der Inhalt wichtiger ist als das Licht»."),
 it("Alkohol am Abend …",["verbessert die Schlafqualität.","macht den Schlaf in der zweiten Nachthälfte schlechter.","hilft nicht beim Einschlafen."],1,"Ayuda a dormirse («Das stimmt zwar»), pero luego el sueño es más inquieto."),
 it("Am meisten hilft es, …",["am Wochenende ein paar Stunden länger zu schlafen.","mittags lange zu schlafen.","jeden Tag zur gleichen Zeit aufzustehen."],2,"«Am wirksamsten ist Regelmäßigkeit», también el fin de semana."),
 it("Wenn man nachts nicht schlafen kann, sollte man …",["ganz ruhig im Bett liegen bleiben.","nach einer Weile aufstehen.","auf die Uhr schauen."],1,"Levantarse tras unos veinte minutos y hacer algo tranquilo."),
 it("Zum Arzt sollte man gehen, wenn …",["man eine Nacht schlecht geschlafen hat.","man über Wochen schlecht schläft.","man mittags müde ist."],1,"«wenn der Schlaf über Wochen gestört ist».")]}]}

REV_B2=["Los cuatro puntos, cada uno en su párrafo","Introducción y cierre; conectores variados (allerdings, zudem, dennoch, aus meiner Sicht)","Registro: neutro en el foro, formal (Sie) en el mensaje","Subordinadas y verbo al final; Konjunktiv II para propuestas (wäre, könnte)","Longitud cercana a la pedida"]
b2_schreiben={"id":"goethe-b2-schreiben-1","examen":"goethe","nivel":"B2","modulo":"schreiben","titulo":"Modellsatz 1","minutos":75,"teile":[
{"titulo":"Teil 1","consigna":"Sie schreiben einen Beitrag in einem Online-Forum zum Thema „Arbeiten im Homeoffice“. Schreiben Sie circa 150 Wörter. Bearbeiten Sie dabei die vier Punkte. Denken Sie an eine Einleitung und einen Schluss. Zeit: 50 Minuten.","escribir":{"puntos":["Äußern Sie Ihre Meinung zur Arbeit im Homeoffice.","Nennen Sie Gründe, warum Firmen Homeoffice anbieten.","Nennen Sie Nachteile für die Beschäftigten.","Nennen Sie andere Möglichkeiten, Beruf und Privatleben besser zu verbinden."],"palabras":[135,175],"modelo":"Ich arbeite selbst seit drei Jahren zwei Tage pro Woche von zu Hause aus und möchte darauf nicht mehr verzichten. Meiner Meinung nach ist das Homeoffice eine große Chance, wenn es gut organisiert ist.\n\nFür die Unternehmen hat es klare Vorteile: Sie brauchen weniger Büroflächen und können Mitarbeiterinnen und Mitarbeiter halten, die sonst wegen eines langen Arbeitswegs kündigen würden. Außerdem gelten Firmen mit flexiblen Arbeitsmodellen als attraktive Arbeitgeber.\n\nAllerdings sehe ich auch Nachteile für die Beschäftigten. Viele haben zu Hause keinen ruhigen Arbeitsplatz, und die Grenze zwischen Arbeit und Freizeit verschwimmt leicht. Wer allein am Küchentisch sitzt, vermisst zudem den Austausch mit den Kollegen. Manche fühlen sich außerdem unter Druck, ständig erreichbar zu sein, auch abends oder am Wochenende.\n\nEs gibt aber auch andere Wege, Beruf und Familie besser zu vereinbaren, zum Beispiel Gleitzeit, Teilzeitmodelle oder Betriebskindergärten. Ideal wäre aus meiner Sicht eine Kombination, bei der jeder selbst entscheiden kann.","revision":REV_B2}},
{"titulo":"Teil 2","consigna":"Sie sollen nächste Woche für Ihre Firma an einer Messe in Frankfurt teilnehmen, sind aber krank geworden. Schreiben Sie Ihrer Vorgesetzten, Frau Lindner, eine Nachricht (circa 100 Wörter). Bearbeiten Sie die vier Punkte und achten Sie auf den Textaufbau. Zeit: 25 Minuten.","escribir":{"puntos":["Entschuldigen Sie sich für die kurzfristige Absage.","Erklären Sie den Grund.","Machen Sie einen Vorschlag, wer Sie vertreten kann.","Bieten Sie an, was Sie danach übernehmen."],"palabras":[85,120],"modelo":"Sehr geehrte Frau Lindner,\nleider muss ich Ihnen mitteilen, dass ich nächste Woche nicht an der Messe in Frankfurt teilnehmen kann. Ich habe eine schwere Grippe, und mein Arzt hat mich für zehn Tage krankgeschrieben. Es tut mir sehr leid, dass ich so kurzfristig absagen muss.\nIch habe bereits mit meinem Kollegen Herrn Albers gesprochen. Er kennt unsere neuen Produkte gut und wäre bereit, für mich einzuspringen. Die Präsentation und die Kundenliste schicke ich ihm noch heute.\nSobald ich wieder gesund bin, kümmere ich mich gern um die Nachbereitung der Messekontakte.\nMit freundlichen Grüßen\nLukas Meier","revision":REV_B2}}]}
SETS_B2=[b2_lesen,b2_hoeren,b2_schreiben]
