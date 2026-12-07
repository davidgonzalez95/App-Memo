# Goethe-Zertifikat B1 · Lesen · Modellsätze 2–20 propios. 65 minutos, 30 ítems.
# Teil 1 blog (~300 palabras, 6 × R/F), Teil 2 dos artículos de prensa (~250 palabras, 3 × a/b/c cada uno),
# Teil 3 siete situaciones y diez anuncios a–j (una sin anuncio = 0), Teil 4 siete opiniones (Ja/Nein),
# Teil 5 normas/condiciones (4 × a/b/c). Nivel calibrado: conectores (obwohl, nachdem, während), pasiva,
# Konjunktiv II, relativas; trampas que exigen entender la frase entera, no solo encontrar la palabra.
from base import *

def B1(n,t1,t2,t3,t4,t5):
    txt1,bsp1,i1=t1; (ti1,tx1,q1),(ti2,tx2,q2)=t2; ads,(bp,bl),i3=t3; (intro,frage),(bn,btx,bv),i4=t4; (tit5,txt5,ctx5),i5=t5
    s=n*1000
    l3=[x for x in "abcdefghij" if x!=bl]+["0"]
    t4txt=intro+"\n\nBeispiel · "+bn+"\n"+btx+"".join("\n\n%d · %s\n%s"%(20+i,nm,tx) for i,(nm,tx,v,e) in enumerate(i4))
    return modelo("goethe","B1",n,65,[
        teil("Teil 1","Lesen Sie den Text und die Aufgaben 1 bis 6. Wählen Sie: Sind die Aussagen Richtig oder Falsch?",[rf(p,v,e) for p,v,e in i1],texto=txt1,beispiel=rf(*bsp1)),
        teil("Teil 2","Lesen Sie die Texte aus der Presse und die Aufgaben 7 bis 12. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
             [baraja(p,o,0,e,s+i) for i,(p,o,e) in enumerate(q1+q2)],texto="Text 1 · "+ti1+"\n\n"+tx1+"\n\n\nText 2 · "+ti2+"\n\n"+tx2),
        teil("Teil 3","Lesen Sie die Situationen 13 bis 19 und die Anzeigen a bis j. Welche Anzeige passt zu welcher Situation? Sie können jede Anzeige nur einmal verwenden. Die Anzeige aus dem Beispiel können Sie nicht mehr verwenden. Für eine Situation gibt es keine passende Anzeige. Wählen Sie hier 0.",
             [it(p,l3,l3.index(c),e) for p,c,e in i3],texto=ads,beispiel=it(bp,[bl],0)),
        teil("Teil 4","Lesen Sie die Texte 20 bis 26. Wählen Sie: Ist die Person "+frage+"?",
             [it(nm.split(",")[0],["Ja","Nein"],0 if v else 1,e) for nm,tx,v,e in i4],texto=t4txt,beispiel=it(bn.split(",")[0],["Ja","Nein"],0 if bv else 1)),
        teil("Teil 5","Lesen Sie die Aufgaben 27 bis 30 und den Text dazu. "+ctx5+" Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c.",
             [baraja(p,o,0,e,s+50+i) for i,(p,o,e) in enumerate(i5)],texto=tit5+"\n\n"+txt5)])

B1_LESEN=[]
B1_LESEN+=[
B1(2,("""Hallo zusammen,

heute melde ich mich mit einem Thema, über das ich lange nachgedacht habe: Seit genau einem Jahr lebe ich ohne eigenes Auto. Viele von euch haben mich gefragt, wie das funktioniert, deshalb erzähle ich euch heute, wie es mir ergangen ist.

Eigentlich war es keine freiwillige Entscheidung. Mein alter Wagen ist letzten Herbst auf der Autobahn einfach stehen geblieben, und die Reparatur hätte mehr gekostet, als das Auto noch wert war. Ich wollte mir sofort ein neues kaufen, aber dann hat mein Bruder vorgeschlagen, es erst einmal drei Monate ohne zu versuchen. Er lebt schon seit Jahren autofrei in Leipzig.

Die ersten Wochen waren tatsächlich nicht leicht. Ich wohne zwar in der Stadt, arbeite aber in einem Gewerbegebiet am Stadtrand, wo der Bus nur alle 40 Minuten fährt. Oft kam ich zu spät oder stand im Regen an der Haltestelle. Nachdem ich mir ein gebrauchtes E-Bike gekauft hatte, wurde alles viel einfacher. Für die zwölf Kilometer brauche ich jetzt eine halbe Stunde, also kaum länger als früher mit dem Auto im Berufsverkehr.

Für größere Einkäufe oder Ausflüge benutze ich Carsharing. Am Anfang fand ich es kompliziert, das Auto immer vorher reservieren zu müssen, inzwischen ist es Routine. Und das Beste: Ich spare im Monat ungefähr 250 Euro, weil ich keine Versicherung, keine Steuer und keine Reparaturen mehr bezahle.

Natürlich gibt es auch Nachteile. Meine Eltern wohnen auf dem Land, und sie zu besuchen ist ohne Auto ziemlich umständlich. Für Familienfeste leihe ich mir deshalb manchmal den Wagen einer Freundin.

Würde ich mir wieder ein eigenes Auto kaufen? Im Moment eher nicht. Aber falls ich irgendwann Kinder habe, sehe ich das vielleicht anders.

Bis bald
eure Miriam""",
 ("Miriam lebt seit einem Jahr ohne Auto.",True),
 [("Miriam hat ihr Auto verkauft, weil sie Geld sparen wollte.",False,"El coche se averió y la reparación costaba más de lo que valía. El ahorro vino después."),
  ("Die Idee, zuerst ohne Auto zu leben, kam von ihrem Bruder.",True,"«dann hat mein Bruder vorgeschlagen, es erst einmal drei Monate ohne zu versuchen»."),
  ("Am Anfang hatte Miriam Probleme, pünktlich zur Arbeit zu kommen.",True,"El autobús pasa cada 40 minutos: «Oft kam ich zu spät»."),
  ("Mit dem E-Bike braucht Miriam viel länger als früher mit dem Auto.",False,"«kaum länger als früher mit dem Auto im Berufsverkehr»."),
  ("Das Carsharing findet Miriam immer noch kompliziert.",False,"Al principio sí; «inzwischen ist es Routine»."),
  ("Für Besuche bei ihren Eltern leiht sich Miriam immer das Auto einer Freundin.",False,"Solo «manchmal» y para fiestas familiares. Es la trampa del «immer».")]),
 (("Wenn der Chef die Viertagewoche testet","""Vier Tage arbeiten, drei Tage frei – und das bei gleichem Gehalt: Was für viele Beschäftigte wie ein Traum klingt, haben in den vergangenen sechs Monaten 45 deutsche Unternehmen ausprobiert. Nun liegen die Ergebnisse der Studie vor, die von der Universität Münster begleitet wurde.

Die meisten Firmen sind zufrieden. In drei von vier Unternehmen blieb die Produktivität gleich, in einigen stieg sie sogar leicht. Die Mitarbeitenden gaben an, sich besser erholt zu fühlen und seltener krank zu sein. Allerdings berichteten vor allem Beschäftigte mit Kundenkontakt, dass sie an den vier Arbeitstagen stärker unter Druck standen.

Nicht alle Teilnehmer wollen das Modell behalten. Eine Bäckerei-Kette aus Hessen kehrte zur Fünftagewoche zurück, weil sie die Öffnungszeiten der Filialen nicht mit weniger Personal abdecken konnte. Die Forscher betonen deshalb, dass die Viertagewoche nicht für jede Branche geeignet sei. Besonders gut funktioniere sie in Büros, in denen die Arbeit gut planbar ist.""",
  [("Bei der Studie …",["haben Firmen ein halbes Jahr lang die Viertagewoche getestet.","haben Mitarbeitende weniger Geld bekommen.","hat die Universität Münster vier Tage pro Woche geschlossen."],"Seis meses, 45 empresas, con el mismo sueldo."),
   ("Die Mitarbeitenden …",["waren nach eigenen Angaben seltener krank.","haben in allen Firmen mehr geschafft.","hatten an den Arbeitstagen weniger Stress."],"Dicen estar más descansados y enfermar menos. El aumento de productividad fue solo en algunas; el estrés subió en los de trato con clientes."),
   ("Die Bäckerei-Kette …",["konnte mit dem neuen Modell nicht genug Personal in den Läden haben.","möchte die Viertagewoche weiter behalten.","war das erfolgreichste Unternehmen der Studie."],"No podía cubrir el horario de las tiendas con menos personal.")]),
 ("Leihen statt kaufen – auch für Kinder","""Kinder wachsen schnell, und ihre Kleidung passt oft schon nach wenigen Monaten nicht mehr. Ein junges Unternehmen aus Freiburg bietet deshalb ein Abo für Kinderkleidung an: Eltern bezahlen eine monatliche Gebühr und bekommen ein Paket mit zehn bis fünfzehn Kleidungsstücken in der passenden Größe. Ist das Kind herausgewachsen, schicken sie die Sachen zurück und bekommen die nächste Größe.

Die Kleidung ist aus Bio-Baumwolle und wird nach jeder Rückgabe professionell gereinigt und kontrolliert. Kleine Flecken sind kein Problem, nur stark beschädigte Stücke müssen bezahlt werden. Nach durchschnittlich vier Familien wird ein Teil aussortiert und zu Putzlappen verarbeitet.

Billig ist das Modell nicht: Das kleinste Paket kostet 29 Euro im Monat. Gründerin Svenja Lohr rechnet aber vor, dass Familien am Ende trotzdem sparen, weil sie viel weniger neu kaufen. Bisher haben 3.000 Familien ein Abo abgeschlossen. Als Nächstes will die Firma auch Spielzeug verleihen.""",
  [("Die Firma …",["verleiht Kleidung, bis das Kind eine andere Größe braucht.","verkauft gebrauchte Kinderkleidung.","näht Kinderkleidung nach Maß."],"Suscripción: cuando ya no vale la talla, se devuelve y llega la siguiente."),
   ("Wenn ein Kleidungsstück einen kleinen Fleck hat, …",["müssen die Eltern nichts bezahlen.","wird es sofort aussortiert.","müssen die Eltern es selbst waschen."],"Las manchas pequeñas no son problema; solo se pagan las piezas muy dañadas."),
   ("Nach Meinung von Frau Lohr …",["geben Familien mit dem Abo insgesamt weniger Geld aus.","ist das Abo für die meisten Familien zu teuer.","sollten Familien lieber Spielzeug leihen."],"«dass Familien am Ende trotzdem sparen». Que es caro lo admite el texto, pero no es su conclusión.")])),
 ("""a  Volkshochschule Mitte
Bewerbungstraining: Lebenslauf, Anschreiben, Vorstellungsgespräch. Drei Samstage, 9–13 Uhr.

b  Gitarrenschule Saitenwind
Einzelunterricht für Erwachsene, auch für Wiedereinsteiger. Termine nach Absprache, auch abends.

c  Familienbildungsstätte
Geburtsvorbereitung für Paare, sechs Abende, Kosten übernimmt die Krankenkasse.

d  Sprachtandem.de
Kostenlose Plattform: Finden Sie Muttersprachler, mit denen Sie sich zum Sprechen treffen.

e  Seniorenbüro
Wir suchen Ehrenamtliche, die älteren Menschen vorlesen oder mit ihnen spazieren gehen.

f  Schwimmschule Delfin
Kraulkurs für Erwachsene, die schon schwimmen können und ihre Technik verbessern wollen. Sonntags 8 Uhr.

g  Stadtwerke
Energieberatung zu Hause: Wir zeigen Ihnen, wie Sie Strom und Heizkosten sparen. 20 €.

h  Repair-Café Ost
Jeden 1. Samstag: Wir reparieren mit Ihnen kaputte Elektrogeräte, Fahrräder und Kleidung – kostenlos.

i  Fotostudio Blende
Professionelle Bewerbungsfotos, auch kurzfristig, Mo–Sa.

j  Fahrradschule Kettenblatt
Radfahren lernen für Erwachsene, die es als Kind nie gelernt haben. Kleine Gruppen.""",
  ("Ihre Kollegin möchte endlich Fahrrad fahren lernen.","j"),
  [("Ein Freund hat lange keine Bewerbung mehr geschrieben und möchte sich gut vorbereiten.","a","Entrenamiento para solicitudes: CV, carta y entrevista. La i solo hace fotos."),
   ("Ihre Schwester ist schwanger und möchte sich mit ihrem Partner auf die Geburt vorbereiten.","c","Preparación al parto para parejas."),
   ("Ihr Nachbar hat früher Gitarre gespielt und möchte wieder anfangen, kann aber nur nach der Arbeit.","b","Clases individuales, también para quien retoma, por la tarde."),
   ("Sie möchten Ihr Spanisch verbessern, ohne Geld für einen Kurs auszugeben.","d","Tándem gratuito."),
   ("Ihr Toaster funktioniert nicht mehr, und Sie möchten ihn nicht wegwerfen.","h","Repair-Café, gratis."),
   ("Ihre Heizkosten waren im letzten Winter sehr hoch.","g","Asesoramiento energético a domicilio."),
   ("Ihre Mutter (68) möchte schwimmen lernen.","0","La f es para quien ya sabe nadar. No hay anuncio: 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zu einem Artikel über Haustiere in Mietwohnungen.","dafür, dass Vermieter Haustiere verbieten dürfen"),
  ("Ralf, 58","Ich vermiete zwei Wohnungen. Nach einem Mieter mit drei Katzen musste ich den ganzen Boden erneuern lassen. Ich muss als Vermieter selbst entscheiden können, wer bei mir wohnt – mit oder ohne Tier.",True),
  [("Jana, 29","Für viele Menschen, die allein leben, ist ein Hund wie ein Familienmitglied. Es kann nicht sein, dass ein Vermieter darüber bestimmt, ob man ein Tier haben darf oder nicht.",False,"Que el arrendador no decida eso: Nein."),
   ("Dieter Krohn, 63","Ein kleiner Hamster oder ein Vogel stört niemanden, das sollte immer erlaubt sein. Aber bei großen Hunden in einer kleinen Stadtwohnung muss der Vermieter Nein sagen dürfen. Da geht es auch um die Nachbarn.",True,"Distingue, pero en perros grandes el arrendador debe poder decir que no: Ja."),
   ("Selin, 34","Ich habe zwei Jahre nach einer Wohnung gesucht, in der mein Hund erlaubt ist. Das war ein Albtraum. Solche Verbote sollten gesetzlich verboten werden.",False,"Quiere prohibir esas prohibiciones: Nein."),
   ("Markus, 45","Ich verstehe beide Seiten. Am Ende ist es aber das Eigentum des Vermieters, und wer sich ein Tier wünscht, muss eben eine andere Wohnung suchen.",True,"«es ist das Eigentum des Vermieters»: Ja."),
   ("Gisela Brandt, 71","Seit mein Mann gestorben ist, ist meine Katze meine einzige Gesellschaft. Mein Vermieter wollte sie erst nicht erlauben – zum Glück hat er sich überzeugen lassen. Kein Mensch sollte so etwas entscheiden dürfen.",False,"Nein: nadie debería poder decidirlo."),
   ("Tobias, 22","Mieter mit Tieren sollten einfach eine höhere Kaution zahlen. Dann sind mögliche Schäden abgedeckt, und ein generelles Verbot ist nicht nötig.",False,"Propone una fianza mayor en lugar de prohibir: Nein."),
   ("Heike, 50","Ich wohne in einem Haus mit zwölf Parteien. Seit nebenan ein Hund wohnt, der den ganzen Tag bellt, kann ich im Homeoffice kaum arbeiten. Der Vermieter muss die anderen Mieter schützen können.",True,"Ja: el arrendador debe poder proteger al resto.")]),
 (("Teilnahmebedingungen · Sommerkurse Musikschule Klangraum","""1. Anmeldung
Die Anmeldung erfolgt schriftlich über das Formular auf unserer Internetseite. Sie ist erst gültig, wenn die Kursgebühr auf unserem Konto eingegangen ist.

2. Kursgebühren und Ermäßigung
Ein einwöchiger Kurs kostet 180 €. Schüler, Studierende und Inhaber des Stadtpasses erhalten 20 % Ermäßigung. Ein entsprechender Nachweis ist bei der Anmeldung beizufügen. Geschwister, die gleichzeitig teilnehmen, zahlen zusammen nur einmal den vollen Preis, für jedes weitere Kind 50 %.

3. Rücktritt
Bei Abmeldung bis vier Wochen vor Kursbeginn erstatten wir die Gebühr abzüglich 20 € Bearbeitungsgebühr. Danach ist keine Erstattung mehr möglich, es sei denn, Sie finden selbst eine Ersatzperson.

4. Instrumente
Eigene Instrumente sind mitzubringen. Klaviere und Schlagzeuge stehen in den Übungsräumen zur Verfügung. Für die übrigen Instrumente ist eine Leihe gegen Gebühr möglich, solange der Vorrat reicht.

5. Ausfall von Kursen
Findet ein Kurs wegen zu geringer Teilnehmerzahl nicht statt, wird die volle Gebühr zurückgezahlt.""","Sie möchten Ihre Kinder für einen Sommerkurs anmelden."),
  [("Wann ist die Anmeldung gültig?",["wenn das Geld bezahlt ist","wenn man das Formular abgeschickt hat","wenn man einen Nachweis geschickt hat"],"«erst gültig, wenn die Kursgebühr … eingegangen ist»."),
   ("Zwei Geschwister machen gleichzeitig einen Kurs. Sie bezahlen …",["270 €.","360 €.","288 €."],"Uno paga el precio completo (180 €) y el segundo el 50 % (90 €): 270 €."),
   ("Drei Wochen vor Kursbeginn wird Ihr Kind krank. Sie …",["bekommen kein Geld zurück, außer jemand anderes nimmt den Platz.","bekommen 160 € zurück.","bekommen die ganze Gebühr zurück."],"Pasadas las cuatro semanas no hay devolución, salvo si encuentra sustituto. Los 160 € serían antes de ese plazo."),
   ("Ihr Kind spielt Geige. Es …",["sollte eine eigene Geige mitbringen.","kann im Übungsraum auf einer Geige spielen.","bekommt kostenlos eine Geige."],"Hay que traer el instrumento; solo pianos y baterías están en las salas. El alquiler, si lo hay, se paga.")])),
]
B1_LESEN+=[
B1(3,("""Liebe Leserinnen und Leser,

lange habt ihr nichts von mir gehört, und das hat einen Grund: Ich habe die letzten sechs Wochen in einem Kloster in Bayern verbracht. Keine Sorge, ich bin nicht Nonne geworden! Das Kloster bietet sogenannte „Auszeiten“ an, also Aufenthalte für Menschen, die mal Abstand vom Alltag brauchen.

Auf die Idee bin ich gekommen, nachdem ich im Frühjahr monatelang fast jeden Abend bis zehn Uhr im Büro gesessen hatte. Irgendwann konnte ich nicht mehr richtig schlafen und war ständig gereizt. Meine Ärztin hat mir dringend geraten, eine Pause zu machen. Zum Glück hat mein Chef verstanden, dass es so nicht weitergehen konnte, und mir unbezahlten Urlaub gegeben.

Der Tagesablauf im Kloster war streng: Um halb sechs wurde man von einer Glocke geweckt, und das Frühstück fand schweigend statt. Am Anfang fand ich das fast unerträglich – ich rede nämlich gern und viel! Nach ein paar Tagen habe ich aber gemerkt, wie gut mir die Stille tut. Vormittags habe ich im Klostergarten mitgearbeitet, nachmittags hatte ich frei. Handys waren nicht verboten, aber es gab im ganzen Gebäude kein WLAN, und das hat mir mehr geholfen als jedes Verbot.

Was mich überrascht hat: Die anderen Gäste waren nicht, wie ich erwartet hatte, vor allem ältere Leute. Die meisten waren zwischen 30 und 45, viele mit ähnlichen Geschichten wie meiner.

Jetzt bin ich wieder zu Hause und arbeite seit einer Woche wieder. Ich versuche, einige Gewohnheiten beizubehalten: Ich lasse mein Handy abends in der Küche liegen und gehe jeden Morgen eine halbe Stunde spazieren. Ob ich das schaffe, wenn der Stress zurückkommt? Ich werde euch berichten!

Eure Katrin""",
 ("Katrin war sechs Wochen in einem Kloster.",True),
 [("Katrin wollte im Kloster Nonne werden.",False,"«Keine Sorge, ich bin nicht Nonne geworden!»: fue a una «Auszeit»."),
  ("Katrin hat vor ihrer Auszeit sehr viel gearbeitet.",True,"Casi cada noche hasta las diez en la oficina."),
  ("Während ihres Aufenthalts hat Katrin weiter Gehalt bekommen.",False,"Fue «unbezahlter Urlaub»."),
  ("Das Schweigen beim Frühstück hat Katrin von Anfang an gefallen.",False,"Al principio le parecía «fast unerträglich»; luego le sentó bien."),
  ("Im Kloster durfte man kein Handy benutzen.",False,"No estaban prohibidos; simplemente no había wifi."),
  ("Die meisten anderen Gäste waren jünger, als Katrin gedacht hatte.",True,"Esperaba gente mayor; la mayoría tenía entre 30 y 45.")]),
 (("Stadt plant Gebühr für Lieferdienste","""Weil immer mehr Lieferwagen in zweiter Reihe parken und so den Verkehr blockieren, will die Stadt Köln ab dem kommenden Jahr eine Gebühr für Paketdienste einführen. Wer in der Innenstadt Pakete ausliefert, soll künftig pro Fahrzeug und Tag fünf Euro bezahlen. Fahrzeuge mit Elektromotor und Lastenräder sind davon ausgenommen.

Mit dem Geld will die Stadt sogenannte Mikro-Depots finanzieren: kleine Lager am Rand der Innenstadt, von denen aus die Pakete mit Lastenrädern weitergebracht werden. In Teilen der Südstadt wird das seit einem Jahr getestet, mit guten Ergebnissen.

Die Paketdienste kritisieren den Plan. Die zusätzlichen Kosten würden am Ende die Kunden bezahlen, warnt ein Sprecher des Branchenverbands. Außerdem gebe es noch gar nicht genug Lastenräder und Fahrer. Die Stadt will die Pläne im März im Stadtrat diskutieren.""",
  [("Die Gebühr soll eingeführt werden, weil …",["Lieferwagen den Verkehr behindern.","die Stadt neue Lieferwagen kaufen will.","zu viele Menschen online bestellen."],"Aparcan en doble fila y bloquean el tráfico."),
   ("Keine Gebühr bezahlen sollen …",["Elektrofahrzeuge.","alle Paketdienste in der Südstadt.","Lieferwagen, die nur einmal am Tag kommen."],"Vehículos eléctricos y bicis de carga están exentos."),
   ("Die Paketdienste befürchten, dass …",["die Kunden mehr bezahlen müssen.","die Mikro-Depots zu klein sind.","der Stadtrat den Plan ablehnt."],"«Die zusätzlichen Kosten würden am Ende die Kunden bezahlen».")]),
 ("Wenn Opa wieder zur Schule geht","""An der Gesamtschule Ost in Kassel sitzen seit diesem Schuljahr regelmäßig auch Rentnerinnen und Rentner im Klassenzimmer. Sie sind keine Lehrer, sondern sogenannte „Zeitzeugen“: Menschen, die von ihrem Leben erzählen, zum Beispiel von der Zeit der deutschen Teilung oder von ihrer Arbeit in Berufen, die es heute kaum noch gibt.

Die Idee stammt von einem Geschichtslehrer, der feststellte, dass seine Schüler zwar viele Jahreszahlen kannten, sich aber kaum vorstellen konnten, wie das Leben damals wirklich war. Inzwischen gehören 15 Senioren zum Projekt. Sie bereiten ihre Besuche gemeinsam mit den Lehrkräften vor, damit sie zum Unterrichtsstoff passen.

Die Schüler sind begeistert, berichtet die Schulleitung. Besonders beliebt seien die Fragestunden, in denen die Jugendlichen alles fragen dürfen. Auch für die Älteren lohne sich das Projekt: Viele hätten erzählt, dass sie sich wieder gebraucht fühlen. Andere Schulen in der Region haben bereits Interesse angemeldet.""",
  [("Die Senioren kommen in die Schule, um …",["über ihre eigenen Erfahrungen zu sprechen.","als Lehrer zu arbeiten.","selbst etwas über Geschichte zu lernen."],"Son testigos que cuentan su vida."),
   ("Der Geschichtslehrer hatte die Idee, weil …",["die Schüler sich das Leben früher schlecht vorstellen konnten.","die Schüler keine Jahreszahlen kannten.","es zu wenige Lehrer gab."],"Sabían fechas pero no imaginaban cómo era la vida."),
   ("Für die Senioren ist das Projekt wichtig, weil …",["sie das Gefühl haben, nützlich zu sein.","sie dafür bezahlt werden.","sie dadurch neue Freunde in anderen Schulen finden."],"«dass sie sich wieder gebraucht fühlen».")])),
 ("""a  Stadtbibliothek
Lesepaten gesucht: Lesen Sie einmal pro Woche mit Grundschulkindern. Keine Vorkenntnisse nötig.

b  Theater am Markt
Statisten für das Sommerstück gesucht. Proben abends, Aufführungen im Juli. Keine Bezahlung, aber Freikarten.

c  Laufclub Grün-Weiß
Lauftreff für Einsteiger: In 10 Wochen von 0 auf 5 Kilometer. Dienstags und donnerstags 18 Uhr.

d  Pflegedienst Sonne
Aushilfen für Wochenenddienste gesucht, auch ohne Ausbildung. Führerschein erforderlich.

e  Möbelbörse
Wir holen gut erhaltene Möbel kostenlos bei Ihnen ab und geben sie an Familien mit wenig Geld weiter.

f  Kochschule Würze
Kurs „Gesund essen mit Diabetes“: vier Abende mit Ernährungsberaterin.

g  Nachhilfebörse
Studierende geben günstig Nachhilfe in allen Fächern, auch Prüfungsvorbereitung Abitur.

h  Kinderturnen TSV
Bewegung und Spiel für Kinder von 2 bis 4 Jahren mit einem Elternteil. Samstagvormittag.

i  Hausmeisterservice Ernst
Kleinreparaturen, Gartenpflege, Winterdienst – auch für Privathaushalte.

j  Sprachschule Babel
Prüfungsvorbereitung Goethe-Zertifikat B2, Intensivkurs in den Sommerferien.""",
  ("Ein Freund ist gerade umgezogen und hat einen alten Schrank, den er nicht mehr braucht.","e"),
  [("Ihr Vater hat Zucker und möchte lernen, was er essen darf.","f","Cocina saludable con diabetes."),
   ("Ihre Freundin möchte gern einmal auf der Bühne stehen, ohne Schauspielerin zu sein.","b","Figurantes para la obra de verano."),
   ("Ihr Neffe schreibt bald seine Abiturprüfungen und hat Probleme in Mathe.","g","Clases de refuerzo, también Abitur."),
   ("Ein Kollege hat nie Sport gemacht und möchte mit dem Joggen anfangen.","c","De 0 a 5 km en 10 semanas."),
   ("Ihre Nachbarin ist 75 und schafft die Gartenarbeit nicht mehr.","i","Servicio de mantenimiento, también jardín privado."),
   ("Ihr Sohn (3) soll sich mehr bewegen.","h","Gimnasia para 2–4 años con un adulto."),
   ("Eine Bekannte möchte am Wochenende etwas Geld verdienen, hat aber keinen Führerschein.","0","El servicio de cuidados exige carné. No hay anuncio: 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Supermärkte nachts geöffnet sein?“","dafür, dass Supermärkte auch nachts öffnen"),
  ("Lukas, 26","Ich arbeite oft bis spät in der Nacht. Wenn ich um elf nach Hause komme, ist alles zu. Ein Supermarkt, der rund um die Uhr offen ist, wäre für mich perfekt.",True),
  [("Brigitte, 61","Ich habe 30 Jahre im Einzelhandel gearbeitet. Wer soll denn nachts an der Kasse sitzen? Die Angestellten haben auch ein Recht auf ein normales Leben.",False,"Defiende a los empleados: Nein."),
   ("Ahmet, 34","In vielen Ländern ist das ganz normal, und niemand beschwert sich. Warum sollte es bei uns nicht funktionieren? Wer nicht nachts arbeiten will, muss es ja nicht.",True,"Ja: en otros países es normal."),
   ("Claudia, 45","Ich verstehe die Idee, aber in unserer Straße gibt es schon genug Lärm. Lieferwagen um drei Uhr morgens brauche ich wirklich nicht.",False,"Le preocupa el ruido: Nein."),
   ("Jens, 39","Automatische Läden ohne Personal wären eine gute Lösung: Man bezahlt an der Kasse selbst, und niemand muss nachts arbeiten. So hätten alle etwas davon.",True,"A favor, con tiendas automáticas: Ja."),
   ("Paula, 19","Ehrlich gesagt kaufe ich nachts sowieso nicht ein. Aber ich finde, jeder sollte selbst entscheiden können, wann er einkauft. Also: warum nicht?",True,"«warum nicht?»: Ja."),
   ("Werner, 70","Früher haben die Geschäfte am Samstag um 14 Uhr geschlossen, und wir sind trotzdem satt geworden. Man muss nicht alles jederzeit haben können.",False,"No hace falta tenerlo todo siempre: Nein."),
   ("Sabine, 52","Als Krankenschwester im Nachtdienst würde ich mich freuen, nach der Schicht noch frisches Brot kaufen zu können. Aber ich fürchte, dann müssen noch mehr Menschen nachts arbeiten – und das wünsche ich keinem.",False,"Le vendría bien, pero no lo quiere por los trabajadores: Nein.")]),
 (("Hausordnung · Studentenwohnheim Am Campus","""§ 1 Besuch
Besuch ist jederzeit willkommen. Übernachtungsgäste dürfen höchstens drei Nächte hintereinander bleiben und müssen vorher beim Hausmeister angemeldet werden.

§ 2 Gemeinschaftsküche
Jede Etage hat eine gemeinsame Küche. Benutztes Geschirr ist sofort zu spülen. Lebensmittel im Kühlschrank müssen mit Namen und Datum beschriftet sein; nicht beschriftete Lebensmittel werden jeden Montag entsorgt.

§ 3 Waschraum
Die Waschmaschinen im Erdgeschoss können täglich von 7 bis 22 Uhr benutzt werden. Bezahlt wird mit der Wohnheimkarte.

§ 4 Fahrräder
Fahrräder dürfen nicht in den Zimmern oder Fluren abgestellt werden. Im Hof gibt es überdachte Fahrradständer. Abgemeldete oder nicht mehr genutzte Fahrräder werden einmal im Semester entfernt.

§ 5 Auszug
Der Auszug muss mindestens zwei Monate vorher schriftlich mitgeteilt werden. Das Zimmer ist gereinigt und mit allen Möbeln zu übergeben. Die Kaution wird innerhalb von vier Wochen nach dem Auszug zurückgezahlt.""","Sie ziehen in ein Studentenwohnheim."),
  [("Ihr Bruder möchte Sie eine Woche besuchen und bei Ihnen schlafen. Das …",["geht nicht, weil Gäste maximal drei Nächte bleiben dürfen.","geht, wenn Sie ihn beim Hausmeister anmelden.","ist ohne Anmeldung erlaubt."],"Máximo tres noches seguidas."),
   ("Lebensmittel im Kühlschrank ohne Namen …",["werden am Montag weggeworfen.","darf jeder essen.","müssen am Montag aus dem Kühlschrank genommen werden."],"«werden jeden Montag entsorgt»."),
   ("Ihr Fahrrad können Sie …",["im Hof abstellen.","in Ihrem Zimmer abstellen.","im Flur abstellen."],"Bicicleteros cubiertos en el patio."),
   ("Sie möchten Ende Juli ausziehen. Sie müssen …",["spätestens Ende Mai Bescheid geben.","bis Ende Juni Bescheid geben.","die Möbel mitnehmen."],"Dos meses antes, por escrito. Los muebles se quedan.")])),
]
B1_LESEN+=[
B1(4,("""Hallo ihr Lieben,

viele von euch wissen, dass ich seit Jahren davon träume, einmal über die Alpen zu wandern. Diesen Sommer habe ich es endlich gemacht – zusammen mit meiner Schwester Hanna, die eigentlich gar nicht gern wandert. Dass sie trotzdem mitgekommen ist, lag vor allem daran, dass ihr Mann sie mit unserem Plan ein bisschen aufgezogen hatte. Sie wollte ihm beweisen, dass sie es schafft.

Wir sind in Oberstdorf gestartet und nach elf Tagen in Meran angekommen. Übernachtet haben wir auf Berghütten, in denen man oft mit zehn oder fünfzehn fremden Leuten in einem Raum schläft. Ich hatte vorher ein bisschen Angst davor, aber eigentlich war es lustig. Am Abend saßen alle zusammen, und wir haben Wanderer aus ganz Europa kennengelernt.

Die schwierigste Etappe war am vierten Tag. Wegen eines Unwetters war der normale Weg gesperrt, und wir mussten einen Umweg von fast fünf Stunden gehen. Hanna wollte schon aufgeben, aber ein älteres Ehepaar aus Holland hat uns die ganze Zeit begleitet und Mut gemacht. Mit den beiden schreiben wir uns übrigens immer noch.

Was ich unterschätzt hatte, war das Gewicht des Rucksacks. Ich hatte viel zu viel eingepackt, unter anderem drei Bücher, von denen ich kein einziges gelesen habe. In Meran habe ich dann ein Paket mit allen überflüssigen Sachen nach Hause geschickt.

Am Ende war Hanna übrigens stolzer als ich. Sie spricht schon davon, nächstes Jahr den Jakobsweg in Spanien zu gehen. Ihr Mann hat inzwischen gefragt, ob er mitkommen darf.

Bis bald,
eure Lea""",
 ("Lea ist im Sommer über die Alpen gewandert.",True),
 [("Hanna wandert sehr gern.",False,"«die eigentlich gar nicht gern wandert»."),
  ("Hanna ist mitgegangen, weil sie ihrem Mann etwas zeigen wollte.",True,"Quería demostrarle que podía."),
  ("Lea fand es schlimm, mit vielen fremden Menschen zu schlafen.",False,"Antes le daba algo de miedo, pero «eigentlich war es lustig»."),
  ("Am vierten Tag mussten die Schwestern einen anderen Weg nehmen.",True,"El camino estaba cortado por una tormenta."),
  ("Lea hat unterwegs viel gelesen.",False,"No leyó ninguno de los tres libros."),
  ("Leas Schwager möchte bei der nächsten Wanderung dabei sein.",True,"El marido de Hanna pregunta si puede ir. Schwager = cuñado.")]),
 (("Mehr Geld für Pflegekräfte – aber nicht genug","""Seit Januar verdienen Pflegekräfte in Altenheimen im Durchschnitt rund zehn Prozent mehr. Das ist das Ergebnis eines neuen Gesetzes, nach dem alle Heime ihre Beschäftigten nach Tarif bezahlen müssen. Für viele Pflegerinnen und Pfleger bedeutet das mehrere Hundert Euro mehr im Monat.

Die Gewerkschaften begrüßen die Entwicklung, halten sie aber für nicht ausreichend. Das Hauptproblem sei nicht nur das Gehalt, sondern die Belastung: Zu wenige Kolleginnen und Kollegen müssten zu viele Bewohner versorgen. Viele junge Leute brächen ihre Ausbildung deshalb ab.

Für die Bewohner hat die Reform eine unangenehme Folge: Weil die Heime höhere Löhne zahlen, steigen auch die Kosten für einen Heimplatz. Viele Familien müssen jetzt deutlich mehr bezahlen. Die Regierung hat angekündigt, die Familien in Zukunft stärker zu unterstützen, hat aber noch keine konkreten Pläne vorgelegt.""",
  [("Pflegekräfte bekommen mehr Geld, weil …",["ein Gesetz das verlangt.","die Heime mehr Bewohner haben.","viele Pflegekräfte gestreikt haben."],"Una ley obliga a pagar según convenio."),
   ("Die Gewerkschaften meinen, dass …",["die Arbeit immer noch zu anstrengend ist.","die Pflegekräfte jetzt genug verdienen.","die Ausbildung zu lang ist."],"El problema principal es la carga de trabajo."),
   ("Für Familien von Heimbewohnern …",["wird ein Heimplatz teurer.","gibt es schon mehr Unterstützung vom Staat.","ändert sich nichts."],"Suben los costes; el apoyo del gobierno aún no tiene planes concretos.")]),
 ("Schulgarten statt Pausenhof","""Wo früher grauer Asphalt war, wachsen an der Grundschule Lindenberg heute Kartoffeln, Bohnen und Sonnenblumen. Vor zwei Jahren haben Eltern, Lehrer und Kinder gemeinsam einen Teil des Schulhofs aufgerissen und in einen Garten verwandelt. Das Geld dafür kam von einer Stiftung und aus einem Schulfest.

Jede Klasse hat ein eigenes Beet, um das sie sich kümmert. Im Unterricht wird der Garten ganz selbstverständlich genutzt: In Mathe werden Beete vermessen, in Sachkunde lernen die Kinder, welche Insekten für die Pflanzen wichtig sind. Was geerntet wird, kocht die Schulküche einmal pro Woche zu einem gemeinsamen Mittagessen.

Schwierig ist nur die Zeit der Sommerferien. Sechs Wochen lang müsste jemand gießen. Bisher haben das Familien übernommen, die sich in einen Plan eingetragen haben. Weil es im letzten Sommer aber zu wenige Freiwillige gab, ist ein Teil der Ernte vertrocknet. Die Schule sucht jetzt nach einer automatischen Bewässerung.""",
  [("Den Garten …",["haben Eltern, Lehrer und Schüler zusammen angelegt.","hat eine Stiftung gebaut.","gibt es schon seit vielen Jahren."],"Todos juntos hace dos años; la fundación solo aportó dinero."),
   ("Im Unterricht …",["wird der Garten in verschiedenen Fächern benutzt.","dürfen die Kinder nicht in den Garten.","lernen die Kinder kochen."],"Matemáticas, ciencias naturales…"),
   ("Im letzten Sommer …",["haben nicht genug Familien geholfen.","gab es eine automatische Bewässerung.","war die Ernte besonders gut."],"Pocos voluntarios: parte de la cosecha se secó.")])),
 ("""a  Mitfahrzentrale Rhein
Fahrgemeinschaften für Pendler in der Region – kostenlos registrieren und mitfahren.

b  Bürgerbüro
Neu: Termine für Personalausweis und Reisepass jetzt auch samstags von 9 bis 12 Uhr.

c  Weinhaus Rebstock
Weinproben für Gruppen ab 8 Personen, mit kleinem Essen. Reservierung nötig.

d  Fahrradverleih Speiche
E-Bikes und Tandems tageweise mieten. Auch Kindersitze und Anhänger.

e  Hundeschule Pfotenglück
Welpenkurse und Einzeltraining für Hunde mit Problemen.

f  Gesundheitszentrum
Raucherentwöhnung in der Gruppe: sechs Abende, wird von vielen Krankenkassen bezuschusst.

g  Tanzschule Balance
Hochzeitstanz-Crashkurs: In zwei Stunden fit für den ersten Tanz.

h  Nähwerkstatt Faden
Offene Werkstatt: Nähmaschinen nutzen und Hilfe von Profis bekommen, Do 17–21 Uhr.

i  Musikverein Harmonie
Blasorchester sucht Trompeter und Posaunisten. Proben mittwochs.

j  Sprachcafé Babel
Englisch sprechen in lockerer Runde, jeden Montag, ohne Anmeldung.""",
  ("Ihre Freunde heiraten in drei Wochen und können nicht tanzen.","g"),
  [("Ihr Kollege möchte endlich mit dem Rauchen aufhören.","f","Deshabituación tabáquica en grupo."),
   ("Sie fahren jeden Tag 40 Kilometer zur Arbeit und möchten Kosten sparen.","a","Coche compartido para trayectos diarios."),
   ("Ihr Pass läuft ab, und Sie haben nur am Wochenende Zeit.","b","Citas también los sábados."),
   ("Sie möchten für Ihren Verein einen besonderen Ausflug organisieren, bei dem man Wein probieren kann.","c","Cata para grupos de 8 o más."),
   ("Ihr Hund bellt ständig, wenn er allein ist.","e","Entrenamiento individual para perros con problemas."),
   ("Sie möchten sich einen Rock nähen, haben aber keine Nähmaschine.","h","Taller abierto con máquinas."),
   ("Ihre Tochter spielt Geige und sucht ein Orchester.","0","El Musikverein busca trompeta y trombón. No hay anuncio: 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte es ein Tempolimit auf Autobahnen geben?“","für ein Tempolimit"),
  ("Thomas, 47","Ich fahre beruflich viel und sehe jeden Tag, wie gefährlich die Raser sind. 130 km/h würden reichen, und es gäbe weniger schwere Unfälle.",True),
  [("Susanne, 39","Die meisten Autobahnen sind sowieso voll, da kann man gar nicht schneller als 120 fahren. Ein Gesetz dafür brauchen wir also nicht.",False,"No hace falta ley: Nein."),
   ("Kemal, 28","Deutschland ist fast das einzige Land in Europa ohne Limit. Das ist doch absurd. Es geht um Sicherheit und um die Umwelt.",True,"Ja."),
   ("Rüdiger, 66","Ich bin mein ganzes Leben schnell gefahren und hatte nie einen Unfall. Gefährlich sind nicht die schnellen Fahrer, sondern die schlechten.",False,"Nein."),
   ("Martina, 51","Seit ich weiß, wie viel CO₂ man mit Tempo 120 sparen könnte, bin ich überzeugt. Lieber ein paar Minuten später ankommen.",True,"Ja."),
   ("Felix, 22","Ich habe kein eigenes Auto, und es ist mir ehrlich gesagt egal. Sollen die Autofahrer das unter sich ausmachen.",False,"Le da igual: no está a favor. Nein."),
   ("Anna Weber, 44, Polizistin","Bei Unfällen mit sehr hoher Geschwindigkeit sind die Folgen fast immer schlimm. Aus meiner beruflichen Erfahrung kann ich nur sagen: Ein Limit würde Leben retten.",True,"Ja."),
   ("Holger, 58","Statt eines festen Limits sollte man flexible Schilder aufstellen, die je nach Verkehr und Wetter die Geschwindigkeit anzeigen. Das ist intelligenter als ein starres Verbot.",False,"Prefiere señales variables en vez de un límite fijo: Nein.")]),
 (("Allgemeine Geschäftsbedingungen · Fitnessstudio FitLine","""1. Mitgliedschaft
Die Mitgliedschaft beginnt mit dem Tag der Anmeldung und läuft mindestens zwölf Monate. Danach verlängert sie sich automatisch um jeweils einen Monat, wenn sie nicht gekündigt wird.

2. Beitrag
Der Monatsbeitrag beträgt 34,90 €. Schüler, Studierende und Auszubildende zahlen gegen Nachweis 24,90 €. Bei Anmeldung wird einmalig eine Startgebühr von 19 € fällig.

3. Pause der Mitgliedschaft
Bei Krankheit (mit ärztlichem Attest), Schwangerschaft oder einem Auslandsaufenthalt von mindestens vier Wochen kann die Mitgliedschaft unterbrochen werden. Die Laufzeit verlängert sich entsprechend.

4. Kündigung
Die Kündigung muss schriftlich erfolgen. Nach Ablauf der Mindestlaufzeit beträgt die Kündigungsfrist einen Monat.

5. Kurse und Sauna
Alle Kurse sind im Beitrag enthalten. Für die Nutzung der Sauna wird ein Zuschlag von 5 € pro Monat erhoben.""","Sie möchten sich in einem Fitnessstudio anmelden."),
  [("Sie sind Student. Im ersten Monat bezahlen Sie …",["43,90 €.","24,90 €.","34,90 €."],"24,90 € de cuota reducida + 19 € de alta = 43,90 €."),
   ("Sie fahren für drei Wochen in Urlaub. Sie …",["können die Mitgliedschaft nicht unterbrechen.","können die Mitgliedschaft unterbrechen.","bekommen einen Monat geschenkt."],"La pausa por estancia en el extranjero exige al menos cuatro semanas."),
   ("Nach den ersten zwölf Monaten …",["können Sie mit einer Frist von einem Monat kündigen.","endet die Mitgliedschaft automatisch.","verlängert sich die Mitgliedschaft um ein Jahr."],"Se prorroga mes a mes; preaviso de un mes."),
   ("Wenn Sie in die Sauna gehen möchten, …",["zahlen Sie im Monat etwas mehr.","ist das im Beitrag enthalten.","müssen Sie einen Kurs buchen."],"Recargo de 5 € al mes.")])),
]
B1_LESEN+=[
B1(5,("""Liebe Leserinnen und Leser,

heute möchte ich euch von meinem neuen Hobby erzählen, das mein Leben ziemlich verändert hat: Ich spiele seit einem halben Jahr in einer Theatergruppe für Erwachsene. Wer mich kennt, weiß, wie verrückt das ist. Früher konnte ich nicht einmal bei einer Geburtstagsfeier eine kurze Rede halten, ohne rot zu werden.

Angefangen hat alles mit einem Zettel in der Bäckerei. Eine Laientheatergruppe suchte neue Mitglieder, „besonders Männer“. Ich habe den Zettel drei Wochen lang jeden Morgen gesehen, bis meine Frau gesagt hat: „Jetzt ruf da endlich an!“ Beim ersten Treffen wäre ich am liebsten gleich wieder gegangen. Alle anderen schienen sich schon ewig zu kennen und machten seltsame Übungen, bei denen man laut schreien oder wie ein Tier über den Boden kriechen musste.

Trotzdem bin ich geblieben, und heute bin ich froh darüber. Die Leiterin der Gruppe, eine pensionierte Deutschlehrerin, hat eine unglaubliche Geduld. Sie hat mir am Anfang nur ganz kleine Rollen gegeben, bei denen ich kaum etwas sagen musste. Inzwischen spiele ich in unserem neuen Stück sogar eine der Hauptrollen: einen schlecht gelaunten Hotelbesitzer.

Das Textlernen ist für mich das Schwierigste. Ich übe meistens im Auto auf dem Weg zur Arbeit, was meine Kollegen sehr amüsiert, wenn sie mich an der Ampel reden sehen.

Die Premiere ist am 14. März im Gemeindesaal. Der Eintritt ist frei, aber wir freuen uns über Spenden für die neuen Kostüme. Ich bin schon jetzt furchtbar nervös. Aber auch das gehört wohl dazu.

Euer Bernd""",
 ("Bernd spielt Theater.",True),
 [("Bernd hatte früher keine Probleme, vor anderen zu sprechen.",False,"Se ponía rojo incluso en un cumpleaños."),
  ("Bernd hat sich sofort nach dem Lesen des Zettels gemeldet.",False,"Lo vio tres semanas hasta que su mujer le animó."),
  ("Beim ersten Treffen fühlte sich Bernd nicht wohl.",True,"«wäre ich am liebsten gleich wieder gegangen»."),
  ("Die Leiterin hat Bernd zuerst kleine Rollen gegeben.",True,"Papeles pequeños con poco texto."),
  ("Bernd lernt seinen Text meistens zu Hause.",False,"En el coche, de camino al trabajo."),
  ("Für die Premiere muss man eine Eintrittskarte kaufen.",False,"La entrada es libre; se piden donativos.")]),
 (("Wenn der Arzt per Video kommt","""Seit einigen Jahren dürfen Ärztinnen und Ärzte in Deutschland Patienten auch per Videosprechstunde behandeln. Doch obwohl die Technik längst funktioniert, nutzen bisher nur wenige Praxen dieses Angebot regelmäßig. Das zeigt eine Umfrage unter 2.000 Hausärzten.

Als Hauptgrund nannten die Ärzte den zusätzlichen Aufwand: Die Termine müssten anders organisiert werden, und viele ältere Patienten hätten Probleme mit der Technik. Außerdem könne man bei einer Videosprechstunde viele Untersuchungen nicht machen, etwa den Blutdruck messen oder die Lunge abhören.

Gute Erfahrungen machen dagegen Psychotherapeuten und Hautärzte. Bei ihnen reiche es oft, mit dem Patienten zu sprechen oder sich ein Foto der Haut anzusehen. Gerade für Menschen auf dem Land, die sonst lange Wege zum Facharzt hätten, sei die Videosprechstunde eine große Erleichterung.""",
  [("Die Umfrage zeigt, dass …",["die Videosprechstunde noch selten genutzt wird.","die Technik noch nicht funktioniert.","die meisten Ärzte gern per Video behandeln."],"Pocos consultorios la usan con regularidad."),
   ("Viele Hausärzte finden die Videosprechstunde schwierig, weil …",["sie manche Untersuchungen nicht machen können.","sie zu wenig Geld dafür bekommen.","sie keine Kamera haben."],"No se puede tomar la tensión ni auscultar."),
   ("Für Menschen auf dem Land …",["ist das Angebot besonders hilfreich.","gibt es keine Videosprechstunde.","ist die Technik zu kompliziert."],"Evita largos viajes al especialista.")]),
 ("Ein Dorf kauft seine Kneipe","""Als die letzte Gaststätte im Dorf Hallerbach schließen sollte, wollten die 400 Einwohner das nicht einfach hinnehmen. „Ohne Kneipe stirbt ein Dorf“, sagt Bürgermeister Klaus Wendt. Innerhalb von drei Monaten gründeten die Bewohner eine Genossenschaft und sammelten 180.000 Euro, um das Gebäude zu kaufen.

Heute gehört der „Goldene Hirsch“ 230 Mitgliedern. Jeder hat mindestens einen Anteil von 500 Euro gekauft, manche auch mehrere. Bewirtschaftet wird die Gaststätte von einem jungen Paar aus der Stadt, das die Räume von der Genossenschaft pachtet. Die Mitglieder helfen ehrenamtlich bei Festen und kleinen Reparaturen.

Gewinn macht die Kneipe bisher kaum. Doch darum gehe es auch nicht, betont Wendt. Wichtiger sei, dass die Menschen wieder einen Ort hätten, an dem sie sich treffen. Inzwischen finden hier auch Chorproben, Vereinssitzungen und einmal im Monat ein Kinoabend statt.""",
  [("Die Einwohner haben die Kneipe gekauft, weil …",["sie ihnen als Treffpunkt wichtig ist.","sie damit Geld verdienen wollten.","der Bürgermeister es verlangt hat."],"«Ohne Kneipe stirbt ein Dorf»."),
   ("Die Gaststätte wird geführt …",["von einem Paar, das nicht aus dem Dorf kommt.","von den Mitgliedern der Genossenschaft.","vom Bürgermeister."],"Una pareja joven de la ciudad, que la arrienda."),
   ("Heute …",["wird die Kneipe auch für andere Veranstaltungen genutzt.","verdient die Genossenschaft viel Geld.","gibt es jeden Abend Kino."],"Coro, reuniones, cine una vez al mes.")])),
 ("""a  Seniorenresidenz Abendrot
Tag der offenen Tür: Besichtigung der Wohnungen und Beratung, Samstag 10–16 Uhr.

b  Malkurs im Freien
Aquarellmalen in der Natur, für Anfänger und Fortgeschrittene, Juni bis August.

c  Babysitterbörse
Geprüfte Babysitter mit Erste-Hilfe-Kurs, auch spontan am Abend.

d  Second-Hand-Kaufhaus
Gut erhaltene Kinderkleidung, Möbel und Elektrogeräte zu kleinen Preisen.

e  Stadtführungen „Krimi-Tour“
Auf den Spuren berühmter Kriminalfälle durch die Altstadt. Freitags 20 Uhr.

f  Schuldnerberatung der Caritas
Kostenlose und vertrauliche Hilfe, wenn Sie Ihre Rechnungen nicht mehr bezahlen können.

g  Fahrschule Grünpfeil
Auffrischungsstunden für Menschen, die lange nicht Auto gefahren sind.

h  Internetcafé 50+
Hilfe beim Online-Banking und bei Videoanrufen, Di und Do nachmittags.

i  Chor „Klangfarben“
Wir singen Pop und Jazz. Neue Stimmen willkommen, Vorsingen nicht nötig.

j  Tierheim Pfötchen
Katzen suchen ein neues Zuhause. Besuchszeiten Mi–So 14–17 Uhr.""",
  ("Ihre Freundin hat seit zehn Jahren kein Auto mehr gefahren und hat jetzt Angst.","g"),
  [("Ein Bekannter hat viele Schulden und weiß nicht mehr weiter.","f","Asesoría de deudas gratuita."),
   ("Ihre Eltern überlegen, in eine Wohnung für ältere Menschen zu ziehen.","a","Jornada de puertas abiertas."),
   ("Ihr Onkel möchte seine Enkel in Australien per Video anrufen, weiß aber nicht wie.","h","Ayuda con videollamadas."),
   ("Sie möchten im Sommer draußen malen lernen.","b","Acuarela en la naturaleza."),
   ("Ihre Kollegin singt gern, möchte aber nicht vorsingen müssen.","i","Coro sin prueba."),
   ("Sie möchten eine Katze bei sich aufnehmen.","j","Gatos en adopción."),
   ("Ihr Nachbar sucht eine Wohnung für sich und seine zwei Kinder.","0","Nadie ofrece pisos familiares. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Hausaufgaben abgeschafft werden?“","für die Abschaffung von Hausaufgaben"),
  ("Petra, 41","Meine Kinder sitzen jeden Nachmittag zwei Stunden an den Hausaufgaben, und ich muss oft helfen, obwohl ich selbst müde von der Arbeit bin. Schluss damit!",True),
  [("Herr Kühn, 56, Lehrer","Ohne Übung zu Hause lernen die Kinder einfach weniger. Vokabeln und Rechnen muss man wiederholen. In der Schule fehlt dafür die Zeit.",False,"Nein."),
   ("Emma, 13","Ich finde Hausaufgaben nervig, aber manchmal verstehe ich erst zu Hause, was wir in der Stunde gemacht haben. Ganz ohne wäre es auch nicht gut.",False,"Nein: sin deberes tampoco."),
   ("Oliver, 38","Hausaufgaben machen die Unterschiede zwischen den Kindern größer. Wer Eltern hat, die helfen können, ist im Vorteil. Die Arbeit gehört in die Schule.",True,"Ja."),
   ("Nadine, 45","In Ganztagsschulen sollten die Kinder ihre Aufgaben in der Schule machen, mit Lehrern, die helfen. Danach muss Freizeit sein. Zu Hause gibt es bei uns keine Hausaufgaben mehr – und das ist gut so.",True,"Ja."),
   ("Jan, 17","Ehrlich gesagt mache ich die meisten Hausaufgaben im Bus fünf Minuten vor der Schule. Gelernt habe ich dabei noch nie etwas. Also weg damit.",True,"Ja."),
   ("Prof. Dr. Ilse Mahler, Bildungsforscherin","Studien zeigen, dass gut gemachte Hausaufgaben vor allem älteren Schülern helfen. Man sollte sie nicht abschaffen, sondern verbessern.",False,"Mejorarlos, no eliminarlos: Nein."),
   ("Günter, 70","Wir hatten früher auch Hausaufgaben, und es hat uns nicht geschadet. Ich verstehe die ganze Diskussion nicht.",False,"Nein.")]),
 (("Benutzungsordnung · Stadtbibliothek Neustadt","""1. Bibliotheksausweis
Der Ausweis wird gegen Vorlage eines Personalausweises ausgestellt. Kinder unter 14 Jahren brauchen die Unterschrift eines Elternteils. Die Jahresgebühr beträgt 15 €; Kinder, Jugendliche bis 18 Jahre und Studierende sind befreit.

2. Leihfristen
Bücher können vier Wochen, DVDs und Spiele zwei Wochen ausgeliehen werden. Eine Verlängerung ist zweimal möglich, online oder an der Theke, wenn keine Vormerkung vorliegt.

3. Gebühren bei Überschreitung
Für jeden angefangenen Tag nach Ablauf der Leihfrist werden pro Medium 0,50 € berechnet. Nach drei Wochen Überschreitung wird der Ausweis gesperrt.

4. Verlust und Beschädigung
Verlorene oder beschädigte Medien sind zu ersetzen. Die Bibliothek kann statt eines Ersatzexemplars den Wiederbeschaffungswert verlangen.

5. Kopien und Internet
Die Nutzung der Internetplätze ist für Ausweisinhaber eine Stunde täglich kostenlos. Kopien kosten 0,10 € pro Seite.""","Sie möchten die Stadtbibliothek benutzen."),
  [("Ihre Tochter ist 12 und möchte einen Ausweis. Sie …",["braucht die Unterschrift von Mutter oder Vater.","muss 15 € im Jahr bezahlen.","kann keinen eigenen Ausweis bekommen."],"Menores de 14 necesitan la firma de un progenitor; menores de 18 no pagan."),
   ("Eine DVD können Sie höchstens …",["sechs Wochen behalten.","zwei Wochen behalten.","vier Wochen behalten."],"2 semanas + 2 prórrogas de 2 = 6 semanas, si no está reservada."),
   ("Sie bringen zwei Bücher drei Tage zu spät zurück. Sie zahlen …",["3 €.","1,50 €.","0,50 €."],"0,50 € × 3 días × 2 libros = 3 €."),
   ("Die Internetplätze …",["können Sie täglich eine Stunde ohne Kosten nutzen.","kosten 0,10 € pro Stunde.","sind nur für Studierende."],"Una hora diaria gratis con carné.")])),

B1(6,("""Hallo zusammen,

wer meinen Blog schon länger liest, weiß, dass ich seit drei Jahren als Krankenpflegerin in Hamburg arbeite. Vor ein paar Monaten habe ich eine Entscheidung getroffen, die viele meiner Freunde überrascht hat: Ich habe meine Stelle im Krankenhaus gekündigt und arbeite jetzt in einem Hospiz.

Ein Hospiz ist ein Ort, an dem schwer kranke Menschen ihre letzten Wochen oder Monate verbringen. „Ist das nicht furchtbar traurig?“, werde ich oft gefragt. Natürlich gibt es traurige Momente. Aber es gibt auch erstaunlich viel Freude und sogar Humor. Letzte Woche hat ein Bewohner seinen 90. Geburtstag gefeiert, mit Torte, Sekt und einem Akkordeonspieler, den seine Enkel organisiert hatten.

Der größte Unterschied zum Krankenhaus ist die Zeit. Im Krankenhaus musste ich oft zwölf Patienten gleichzeitig versorgen und kam kaum dazu, mit jemandem zu sprechen. Im Hospiz kümmern sich viel mehr Pflegekräfte um weniger Menschen. Ich kann mich zu jemandem ans Bett setzen und einfach zuhören.

Leicht ist die Arbeit trotzdem nicht. Am Anfang habe ich abends oft geweint. Geholfen haben mir die Gespräche im Team: Einmal pro Woche treffen wir uns mit einer Psychologin und sprechen über das, was uns belastet. Außerdem achte ich jetzt viel mehr darauf, in meiner Freizeit Dinge zu tun, die mir guttun – ich habe zum Beispiel wieder mit dem Klavierspielen angefangen.

Verdient habe ich im Krankenhaus übrigens etwas mehr. Bereut habe ich den Wechsel aber keinen einzigen Tag.

Eure Johanna""",
 ("Johanna ist Krankenpflegerin.",True),
 [("Johanna arbeitet immer noch im Krankenhaus.",False,"Lo dejó y trabaja en un hospicio."),
  ("Im Hospiz gibt es nach Johannas Erfahrung nur traurige Momente.",False,"También alegría y humor."),
  ("Den Akkordeonspieler hatte das Hospiz bestellt.",False,"Lo organizaron los nietos."),
  ("Im Hospiz hat Johanna mehr Zeit für die einzelnen Menschen.",True,"Más personal para menos pacientes."),
  ("Mit ihren Gefühlen ist Johanna am Anfang allein geblieben.",False,"Le ayudaron las reuniones semanales con una psicóloga."),
  ("Im Hospiz verdient Johanna weniger als vorher.",True,"«Verdient habe ich im Krankenhaus übrigens etwas mehr».")]),
 (("Zu viele Touristen in der Altstadt","""Die Altstadt von Heidelberg gehört zu den beliebtesten Reisezielen in Deutschland. Rund 14 Millionen Besucher kommen jedes Jahr – viele davon nur für ein paar Stunden mit dem Reisebus. Für die Bewohner wird das zunehmend zum Problem: Enge Gassen sind verstopft, Lärm und Müll nehmen zu, und viele Wohnungen werden inzwischen als Ferienwohnungen vermietet.

Die Stadt will nun gegensteuern. Künftig dürfen Reisebusse nicht mehr direkt in die Altstadt fahren, sondern müssen auf einem Parkplatz am Stadtrand halten. Von dort aus geht es mit einem Shuttle weiter. Außerdem soll die Vermietung von Ferienwohnungen strenger kontrolliert werden.

Die Geschäfte in der Altstadt sehen die Pläne mit gemischten Gefühlen. Einerseits verstehen sie die Sorgen der Anwohner, andererseits leben viele von ihnen von den Tagesgästen. Die Stadt betont, man wolle keine Touristen vertreiben, sondern den Besuch für alle angenehmer machen.""",
  [("Viele Touristen in Heidelberg …",["bleiben nur kurz in der Stadt.","übernachten in der Altstadt.","kommen mit dem eigenen Auto."],"Muchos vienen solo unas horas en autobús."),
   ("In Zukunft …",["müssen Reisebusse außerhalb der Altstadt parken.","dürfen keine Touristen mehr in die Altstadt.","gibt es keine Ferienwohnungen mehr."],"Aparcamiento a las afueras y lanzadera."),
   ("Die Geschäftsleute …",["haben Verständnis, fürchten aber weniger Kunden.","sind ganz gegen die Pläne.","haben die Pläne vorgeschlagen."],"Sentimientos encontrados: entienden a los vecinos, pero viven de los turistas.")]),
 ("Unterricht im Wald","""Kein Klassenzimmer, keine Tafel, kein Pausengong: Im Waldkindergarten „Eichhörnchen“ in Lüneburg verbringen 20 Kinder zwischen drei und sechs Jahren den ganzen Vormittag draußen – bei Sonne, Regen und Schnee. Nur bei Sturm oder großer Kälte ziehen sie sich in einen beheizten Bauwagen zurück.

Spielzeug gibt es kaum. Stattdessen bauen die Kinder Hütten aus Ästen, beobachten Käfer oder balancieren auf Baumstämmen. Die Erzieherinnen sind überzeugt, dass die Kinder dabei viel lernen: Sie werden geschickter, kreativer und sind seltener krank als Kinder in normalen Kindergärten.

Wissenschaftlich bewiesen ist das allerdings nur teilweise. Eine Studie der Universität Heidelberg fand zwar heraus, dass Waldkinder sich besser bewegen können. In anderen Bereichen, etwa beim Zählen oder bei der Sprache, gab es aber keine großen Unterschiede. Die Nachfrage ist trotzdem groß: Auf der Warteliste stehen über 60 Familien.""",
  [("Die Kinder sind …",["fast immer draußen.","nur bei schönem Wetter draußen.","nachmittags im Bauwagen."],"Fuera con sol, lluvia y nieve; dentro solo con tormenta o mucho frío."),
   ("Die Studie hat gezeigt, dass Waldkinder …",["körperlich geschickter sind.","besser zählen können.","besser sprechen."],"Se mueven mejor; en contar y lenguaje no hay grandes diferencias."),
   ("Im Text steht, dass …",["viele Familien einen Platz möchten.","der Kindergarten neue Kinder sucht.","die Erzieherinnen die Studie gemacht haben."],"Más de 60 familias en lista de espera.")])),
 ("""a  Vereinsheim TuS
Raum für Feiern bis 50 Personen zu mieten, mit Küche. Nur für Mitglieder.

b  Catering Gaumenfreude
Wir liefern Buffets für Firmenfeiern und private Feste ab 20 Personen.

c  Partyservice Jung
Hüpfburg, Popcornmaschine und Zauberer für Kindergeburtstage.

d  Fotobox-Verleih
Spaß auf jeder Party: Fotobox mit Sofortdruck für ein Wochenende.

e  DJ Max
Musik für Hochzeiten und Geburtstage, Schwerpunkt 80er und 90er.

f  Gasthaus Linde
Saal für bis zu 120 Gäste, Menü oder Buffet, eigener Parkplatz.

g  Konditorei Zucker
Hochzeits- und Geburtstagstorten nach Ihren Wünschen. Bestellung zwei Wochen vorher.

h  Getränkemarkt Durst
Getränke auf Kommission: Was Sie nicht brauchen, nehmen wir zurück. Lieferung kostenlos.

i  Mietmöbel Event
Stehtische, Bierbänke und Zelte für Feiern im Garten.

j  Floristik Blütenzauber
Blumenschmuck für Tisch und Raum, auch für Trauerfeiern.""",
  ("Ihre Freunde feiern ihre Hochzeit mit 100 Gästen und suchen einen Raum.","f"),
  [("Sie feiern im Garten und brauchen Tische und Bänke.","i","Muebles y carpas en alquiler."),
   ("Ihr Sohn wird sechs und Sie möchten eine besondere Kinderparty.","c","Castillo hinchable, mago…"),
   ("Sie wissen nicht, wie viele Getränke Sie für Ihre Feier brauchen.","h","Bebidas en depósito: devuelven lo que sobra."),
   ("Ihre Firma macht ein Sommerfest und braucht Essen für 40 Mitarbeiter.","b","Bufés para empresas."),
   ("Sie möchten zum 50. Geburtstag Ihrer Schwester Musik von damals spielen lassen.","e","DJ de los 80 y 90."),
   ("Sie möchten für Ihre Feier morgen eine Torte bestellen.","0","La pastelería necesita dos semanas. 0."),
   ("Sie wollen, dass Ihre Gäste lustige Erinnerungsfotos mitnehmen können.","d","Fotomatón con impresión.")]),
 (("In einem Forum lesen Sie Meinungen zum Thema „Sollte man Kindern ab 10 ein Smartphone geben?“","dafür, dass Kinder mit 10 ein Smartphone bekommen"),
  ("Melanie, 40","Meine Tochter fährt seit diesem Jahr allein mit dem Bus zur Schule. Ich bin einfach ruhiger, wenn sie mich anrufen kann. Deshalb hat sie ein Smartphone bekommen.",True),
  [("Stefan, 44","Mit zehn sind Kinder viel zu jung für das Internet. Ein einfaches Handy zum Telefonieren reicht völlig.",False,"Nein: basta un móvil sencillo."),
   ("Leyla, 36","Alle Kinder in der Klasse meines Sohnes haben eins. Wenn er keins hat, ist er bei den Gruppen-Chats ausgeschlossen. Das möchte ich ihm nicht antun.",True,"Ja."),
   ("Carsten, 50","Wir haben bis 14 gewartet und es nie bereut. Unsere Kinder lesen viel und treffen ihre Freunde draußen.",False,"Nein."),
   ("Jasmin, 29, Erzieherin","Das Alter ist nicht entscheidend, sondern die Begleitung. Wenn Eltern klare Regeln machen und sich auskennen, spricht nichts gegen ein Smartphone mit zehn.",True,"Ja, con normas."),
   ("Manfred, 67","Ich sehe meine Enkel nur noch mit gesenktem Kopf. Je später sie so ein Gerät bekommen, desto besser.",False,"Nein."),
   ("Sophie, 15","Ich habe meins mit zehn bekommen und war am Anfang fast süchtig. Heute würde ich meinen Eltern raten, noch ein paar Jahre zu warten.",False,"Nein: esperar."),
   ("Thomas, 42","Kinder müssen den Umgang mit digitalen Medien lernen, und das geht nur, wenn sie sie benutzen. Mit zehn ist ein gutes Alter, um damit anzufangen.",True,"Ja.")]),
 (("Reisebedingungen · Busreisen Sonnenschein","""1. Buchung und Bezahlung
Mit der Buchung ist eine Anzahlung von 20 % des Reisepreises fällig. Der Rest muss spätestens vier Wochen vor Reisebeginn bezahlt sein.

2. Rücktritt
Treten Sie von der Reise zurück, berechnen wir folgende Gebühren: bis 30 Tage vor Abreise 10 %, bis 7 Tage vor Abreise 50 %, danach 80 % des Reisepreises. Wir empfehlen den Abschluss einer Reiserücktrittsversicherung.

3. Gepäck
Pro Person sind ein Koffer (max. 20 kg) und ein Handgepäckstück erlaubt. Fahrräder können nur nach vorheriger Anmeldung und gegen eine Gebühr von 25 € mitgenommen werden.

4. Sitzplätze
Die Sitzplätze werden in der Reihenfolge der Buchung vergeben. Wünsche nach einem bestimmten Platz versuchen wir zu berücksichtigen, können sie aber nicht garantieren.

5. Änderungen
Muss das Programm wegen schlechten Wetters oder aus anderen Gründen geändert werden, bemühen wir uns um einen gleichwertigen Ersatz.""","Sie möchten eine Busreise buchen."),
  [("Wann müssen Sie den ganzen Preis bezahlt haben?",["einen Monat vor der Reise","bei der Buchung","am ersten Reisetag"],"El resto, a más tardar cuatro semanas antes."),
   ("Sie sagen die Reise zehn Tage vor Abreise ab. Sie zahlen …",["die Hälfte des Preises.","10 % des Preises.","80 % des Preises."],"Entre 30 y 7 días antes: 50 %."),
   ("Ihr Fahrrad …",["müssen Sie vorher anmelden und extra bezahlen.","können Sie kostenlos mitnehmen.","darf nicht mit."],"Aviso previo y 25 €."),
   ("Einen Platz ganz vorne im Bus …",["können Sie sich wünschen, aber nicht sicher bekommen.","bekommen Sie, wenn Sie extra bezahlen.","bekommen alle, die früh buchen."],"Se intenta, pero no se garantiza.")])),
]
B1_LESEN+=[
B1(7,("""Liebe Freundinnen und Freunde dieses Blogs,

heute gibt es endlich den versprochenen Bericht über unser Experiment: einen ganzen Monat ohne Plastik einkaufen. Mein Mann Florian war am Anfang skeptisch, die Kinder fanden die Idee dagegen sofort toll – vor allem, weil sie in der Schule gerade das Thema Plastik im Meer behandelt hatten.

Die erste Woche war ehrlich gesagt chaotisch. Im Supermarkt ist fast alles in Plastik verpackt, sogar Gurken und Bananen. Wir sind deshalb auf den Wochenmarkt ausgewichen und haben einen Unverpackt-Laden entdeckt, der nur zehn Minuten mit dem Fahrrad entfernt ist. Dort bringt man eigene Gläser und Dosen mit und füllt Nudeln, Reis oder Müsli selbst ab.

Am schwierigsten waren nicht die Lebensmittel, sondern die Dinge im Bad. Zahnpasta ohne Plastiktube? Gibt es tatsächlich, in Tablettenform, aber unsere Tochter fand den Geschmack furchtbar. Nach ein paar Tagen haben wir dort eine Ausnahme gemacht.

Überrascht hat mich, wie viel Zeit das Ganze kostet. Statt einmal pro Woche in den Supermarkt zu fahren, waren wir plötzlich in drei verschiedenen Läden. Teurer war es dagegen kaum, weil wir viel weniger Fertigprodukte gekauft und mehr selbst gekocht haben.

Nach dem Monat haben wir Bilanz gezogen: Statt drei gelben Säcken haben wir nur einen halben gebraucht. Ganz so streng wie im Experiment machen wir es jetzt nicht mehr. Aber den Unverpackt-Laden besuchen wir weiterhin jede Woche, und Florian ist inzwischen der größte Fan.

Bis bald
eure Ines""",
 ("Ines' Familie hat einen Monat ohne Plastik eingekauft.",True),
 [("Florian fand die Idee sofort gut.",False,"Era escéptico al principio."),
  ("Die Kinder hatten das Thema schon in der Schule besprochen.",True,"Estaban estudiando el plástico en el mar."),
  ("Der Unverpackt-Laden liegt weit von der Wohnung entfernt.",False,"A diez minutos en bici."),
  ("Bei der Zahnpasta hat die Familie die Regel nicht eingehalten.",True,"A la hija no le gustaban las pastillas: hicieron una excepción."),
  ("Das Einkaufen ohne Plastik war viel teurer.",False,"«Teurer war es dagegen kaum»."),
  ("Die Familie kauft heute noch genauso ein wie während des Experiments.",False,"«Ganz so streng … machen wir es jetzt nicht mehr».")]),
 (("Immer mehr Menschen arbeiten nach der Rente weiter","""Fast jeder fünfte Rentner in Deutschland arbeitet weiter, obwohl er bereits Rente bezieht. Vor zwanzig Jahren war es nur jeder zehnte. Das geht aus einer aktuellen Studie des Statistischen Bundesamts hervor.

Die Gründe sind unterschiedlich. Etwa ein Drittel der Befragten gab an, das Geld zu brauchen, weil die Rente nicht reicht. Die Mehrheit arbeitet aber vor allem, weil sie Freude an der Arbeit hat und den Kontakt zu anderen Menschen nicht verlieren möchte. Besonders häufig arbeiten Rentner im Handel, in der Landwirtschaft und als Berater.

Arbeitgeber schätzen die Erfahrung der Älteren, zumal in vielen Branchen Fachkräfte fehlen. Die Regierung will das Weiterarbeiten nun noch attraktiver machen: Ab dem nächsten Jahr sollen Rentner unbegrenzt hinzuverdienen dürfen, ohne dass ihre Rente gekürzt wird.""",
  [("Heute arbeiten …",["mehr Rentner als vor zwanzig Jahren.","alle Rentner weiter.","weniger Rentner als früher."],"Uno de cada cinco frente a uno de cada diez."),
   ("Die meisten Rentner arbeiten weiter, weil …",["ihnen die Arbeit Spaß macht.","ihre Rente zu niedrig ist.","ihr Arbeitgeber es verlangt."],"Un tercio por dinero; la mayoría por gusto y contacto social."),
   ("Ab dem nächsten Jahr …",["dürfen Rentner so viel verdienen, wie sie wollen.","wird die Rente erhöht.","müssen Rentner länger arbeiten."],"Ingresos adicionales ilimitados sin recorte.")]),
 ("Die Brücke der Bücher","""In der kleinen Stadt Wolfhagen gibt es seit Kurzem eine ungewöhnliche Brücke: Auf beiden Seiten des Geländers hängen wetterfeste Holzkästen mit Büchern. Wer vorbeikommt, darf sich ein Buch nehmen und ein anderes hineinlegen. Die Idee hatten zwei Schülerinnen der Realschule, die das Projekt im Rahmen eines Wettbewerbs entwickelt haben.

Die Stadt war zunächst zurückhaltend: Man befürchtete, dass die Kästen beschädigt oder mit Müll gefüllt werden könnten. Erst als die Schülerinnen versprachen, sich jede Woche um die Kästen zu kümmern, gab der Bürgermeister seine Zustimmung.

Ein halbes Jahr später ist die Bilanz positiv. Die Kästen sind fast immer gut gefüllt, es gab nur einmal einen kleinen Schaden. Besonders gefragt sind Kinderbücher und Krimis. Inzwischen haben die beiden Schülerinnen für ihr Projekt einen Preis des Landes Hessen gewonnen. Mit dem Preisgeld wollen sie zwei weitere Kästen am Bahnhof aufstellen.""",
  [("Die Idee zu den Bücherkästen …",["kam von zwei Jugendlichen.","hatte der Bürgermeister.","stammt aus einem anderen Land."],"Dos alumnas de la Realschule."),
   ("Die Stadt hat das Projekt erlaubt, nachdem …",["die Schülerinnen versprochen hatten, die Kästen zu pflegen.","die Schülerinnen einen Preis gewonnen hatten.","andere Städte gute Erfahrungen gemacht hatten."],"Prometieron cuidarlas cada semana."),
   ("Mit dem Preisgeld …",["sollen neue Bücherkästen gebaut werden.","wird die Brücke repariert.","kaufen die Schülerinnen Kinderbücher."],"Dos cajas más en la estación.")])),
 ("""a  Kletterwald Hochseil
Klettern zwischen Bäumen für Familien mit Kindern ab 6 Jahren. April bis Oktober.

b  Saunalandschaft Thermalis
Zwölf Saunen, Ruhebereiche, Massage. Mittwochs Damensauna.

c  Fotokurs „Nachtfotografie“
Mit der eigenen Kamera die Stadt bei Nacht entdecken. Zwei Abende.

d  Kanuverleih Lahn
Boote für 2–3 Personen, Tagestouren mit Rücktransport zum Start.

e  Golfclub Grüne Wiese
Schnupperkurs für Einsteiger: Schläger werden gestellt. Samstag.

f  Escape Room „Das Labor“
Rätselspiel für 3–6 Personen, ab 16 Jahren. Abends und am Wochenende.

g  Planetarium
Sternenshows für Kinder ab 5 und Erwachsene, auch Vorträge über das Weltall.

h  Bauernhofcafé Mühle
Selbst gebackener Kuchen, Spielplatz und Streicheltiere. Nur am Wochenende.

i  Lasertag-Arena
Für Kindergeburtstage ab 10 Jahren, mit Pizza und Getränken.

j  Volkssternwarte
Beobachtung des Himmels mit Teleskopen, bei klarem Himmel freitags ab 21 Uhr.""",
  ("Sie möchten mit Freunden einen Fluss hinunterfahren.","d"),
  [("Ihre Nichte (12) möchte ihren Geburtstag mit Freunden besonders feiern.","i","Láser tag para cumpleaños desde 10."),
   ("Ein Kollege interessiert sich für Sterne und möchte selbst durch ein Teleskop schauen.","j","Observatorio con telescopios."),
   ("Sie möchten mit Ihren Kindern (4 und 7) am Sonntag Tiere sehen und Kuchen essen.","h","Café con animales los fines de semana."),
   ("Ihre Freundin möchte sich entspannen, aber nur unter Frauen.","b","Sauna femenina los miércoles."),
   ("Sie haben eine neue Kamera und möchten lernen, im Dunkeln zu fotografieren.","c","Fotografía nocturna."),
   ("Sie möchten mit vier Kollegen nach der Arbeit gemeinsam Rätsel lösen.","f","Escape room para 3–6."),
   ("Ihr Vater möchte im Winter Tennis spielen.","0","Nadie ofrece tenis. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Kinder im Haushalt mithelfen?“","dafür, dass Kinder regelmäßig im Haushalt helfen"),
  ("Renate, 62","Bei uns musste jedes Kind feste Aufgaben übernehmen: Tisch decken, Müll rausbringen, Zimmer aufräumen. Das hat meinen Kindern nicht geschadet, im Gegenteil.",True),
  [("Daniel, 35","Kinder haben heute so viel Stress in der Schule. Zu Hause sollen sie sich erholen und spielen dürfen, nicht putzen.",False,"Nein."),
   ("Fatma, 42","Meine Söhne müssen genauso wie meine Tochter kochen und waschen lernen. Sonst stehen sie später als Erwachsene hilflos in der Küche.",True,"Ja."),
   ("Bettina, 38","Ich mache es lieber selbst, dann geht es schneller und wird ordentlich. Die Diskussionen jeden Tag kosten mich mehr Kraft als die Arbeit.",False,"Nein."),
   ("Prof. Georg Lind, Pädagoge","Kinder, die zu Hause Verantwortung übernehmen, entwickeln mehr Selbstvertrauen. Wichtig ist, dass die Aufgaben zum Alter passen.",True,"Ja."),
   ("Lisa, 16","Ich finde es fair, dass jeder in der Familie etwas macht. Aber es nervt, wenn meine Eltern ständig kontrollieren, ob alles perfekt ist.",True,"Le parece justo colaborar: Ja."),
   ("Andreas, 47","Wir haben eine Putzfrau, und meine Kinder sollen sich auf die Schule konzentrieren. Haushalt lernen sie noch früh genug, wenn sie ausziehen.",False,"Nein."),
   ("Helga, 75","Es kommt darauf an, wie man es macht. Mit meinen Enkeln backe ich gern zusammen, aber zwingen würde ich sie zu nichts.",False,"No obligaría a nada: Nein.")]),
 (("Mietvertrag · Auszug: Pflichten des Mieters","""§ 7 Schönheitsreparaturen
Der Mieter ist nicht verpflichtet, die Wohnung beim Auszug zu streichen, wenn er sie unrenoviert übernommen hat. Dübellöcher sind fachgerecht zu verschließen.

§ 8 Haustiere
Kleintiere wie Fische oder Hamster dürfen ohne Erlaubnis gehalten werden. Für Hunde und Katzen ist die schriftliche Zustimmung des Vermieters erforderlich.

§ 9 Untervermietung
Die Untervermietung eines Zimmers ist nur mit Erlaubnis des Vermieters zulässig. Die Vermietung der Wohnung an Feriengäste ist grundsätzlich untersagt.

§ 10 Reparaturen
Kleinere Reparaturen bis 100 € pro Fall trägt der Mieter, höchstens jedoch 300 € im Jahr. Größere Schäden sind dem Vermieter unverzüglich zu melden.

§ 11 Treppenhausreinigung
Die Reinigung des Treppenhauses erfolgt im wöchentlichen Wechsel durch die Mieter. Der Plan hängt im Eingangsbereich aus.""","Sie haben einen neuen Mietvertrag bekommen."),
  [("Sie möchten einen Hund halten. Sie …",["brauchen die schriftliche Erlaubnis des Vermieters.","dürfen das ohne Erlaubnis.","dürfen keinen Hund halten."],"Para perros y gatos hace falta permiso por escrito."),
   ("Während Ihres Urlaubs möchten Sie die Wohnung an Touristen vermieten. Das …",["ist nicht erlaubt.","ist mit Erlaubnis möglich.","ist ohne Erlaubnis möglich."],"Alquiler turístico prohibido por principio."),
   ("Der Wasserhahn in der Küche ist kaputt. Die Reparatur kostet 80 €. Wer bezahlt?",["Sie selbst.","der Vermieter.","Sie und der Vermieter zusammen."],"Reparaciones pequeñas hasta 100 € las paga el inquilino."),
   ("Das Treppenhaus …",["putzen die Mieter abwechselnd.","putzt eine Firma.","putzt der Vermieter."],"Por turnos semanales.")])),

B1(8,("""Hallo ihr alle,

vor einem Jahr habe ich hier geschrieben, dass ich etwas Verrücktes vorhabe: Mit 52 Jahren noch einmal eine Ausbildung zu machen. Heute kann ich euch sagen, wie das erste Jahr gelaufen ist.

Zur Erinnerung: Ich habe 25 Jahre als Sachbearbeiterin bei einer Versicherung gearbeitet. Als meine Abteilung aufgelöst wurde, bekam ich zwar eine Stelle in einer anderen Abteilung angeboten, aber ich wollte etwas völlig Neues. Ich habe mich deshalb für eine Ausbildung zur Tischlerin entschieden – ein Beruf, von dem ich schon als Mädchen geträumt habe.

Leicht war der Anfang nicht. In der Berufsschule sitze ich mit Jugendlichen zusammen, die meine Kinder sein könnten. Am ersten Tag hat mich ein Mitschüler gefragt, ob ich die neue Lehrerin bin. Inzwischen verstehen wir uns aber gut, und manche fragen mich sogar um Rat, wenn sie Probleme mit ihrem Chef haben.

Körperlich ist die Arbeit anstrengender, als ich gedacht hatte. Nach den ersten Wochen in der Werkstatt hatte ich abends Rückenschmerzen und konnte kaum noch die Treppe hochgehen. Seitdem gehe ich zweimal pro Woche zum Schwimmen, und es geht viel besser.

Finanziell muss ich mich natürlich einschränken: Das Ausbildungsgehalt ist nur ein Bruchteil meines alten Gehalts. Zum Glück hatten mein Mann und ich etwas gespart, und unsere Kinder sind schon aus dem Haus.

Mein erstes eigenes Möbelstück, einen kleinen Nachttisch aus Eiche, habe ich letzte Woche fertig gemacht. Er ist nicht perfekt, aber ich bin unheimlich stolz darauf.

Herzliche Grüße
Monika""",
 ("Monika macht eine Ausbildung.",True),
 [("Monika hat ihre Stelle bei der Versicherung verloren, ohne ein neues Angebot zu bekommen.",False,"Le ofrecieron otro puesto, pero quería algo nuevo."),
  ("Tischlerin wollte Monika schon als Kind werden.",True,"«schon als Mädchen geträumt»."),
  ("Ein Mitschüler hat Monika am Anfang für eine Lehrerin gehalten.",True,"Le preguntó si era la nueva profesora."),
  ("Die körperliche Arbeit war für Monika von Anfang an kein Problem.",False,"Tenía dolor de espalda."),
  ("Monika verdient in der Ausbildung ungefähr so viel wie früher.",False,"Solo una fracción."),
  ("Monika findet ihren Nachttisch perfekt.",False,"«nicht perfekt, aber … stolz».")]),
 (("Lebensmittel retten per App","""In Deutschland landen jedes Jahr rund elf Millionen Tonnen Lebensmittel im Müll. Ein großer Teil davon stammt aus Restaurants, Bäckereien und Supermärkten, die am Abend übrig gebliebene Ware wegwerfen. Eine App will das ändern: Betriebe können dort Überraschungstüten mit Lebensmitteln anbieten, die sie nicht mehr verkaufen können. Kunden reservieren eine Tüte, holen sie zu einer bestimmten Uhrzeit ab und bezahlen etwa ein Drittel des normalen Preises.

Seit dem Start vor fünf Jahren wurden nach Angaben des Unternehmens über 20 Millionen Tüten verkauft. Besonders beliebt sei die App bei Studierenden und jungen Familien.

Kritiker merken allerdings an, dass das Grundproblem nicht gelöst wird: Viele Betriebe produzierten weiterhin zu viel. Einige Bäckereien hätten sogar angefangen, extra für die App zu backen. Das Unternehmen bestreitet das und betont, solche Fälle seien Ausnahmen.""",
  [("Mit der App …",["können Kunden übrig gebliebene Lebensmittel billig kaufen.","können Restaurants Lebensmittel bestellen.","bekommen Kunden kostenlos Essen."],"Bolsas sorpresa a un tercio del precio."),
   ("Die Kunden …",["wissen vorher nicht genau, was in der Tüte ist.","bekommen die Tüte nach Hause geliefert.","können jederzeit die Tüte abholen."],"Son «Überraschungstüten» y se recogen a una hora fija."),
   ("Die Kritiker meinen, dass …",["manche Betriebe weiterhin zu viel produzieren.","die App zu teuer ist.","die App nur Studierenden hilft."],"El problema de fondo sigue.")]),
 ("Wenn der Wolf zurückkommt","""Lange galt der Wolf in Deutschland als ausgestorben. Inzwischen leben hier wieder über 1.500 Tiere, vor allem im Osten und Norden des Landes. Was Naturschützer als Erfolg feiern, bereitet vielen Landwirten Sorgen: Immer wieder werden Schafe und Ziegen von Wölfen getötet.

Der Staat zahlt den Tierhaltern zwar eine Entschädigung, wenn nachgewiesen ist, dass ein Wolf verantwortlich war. Außerdem gibt es Geld für spezielle Zäune und Herdenschutzhunde. Doch viele Schäfer sagen, dass die Zäune im hügeligen Gelände kaum aufzubauen seien und die Hunde teuer in der Haltung.

Die Politik diskutiert deshalb, ob einzelne Wölfe, die immer wieder Herden angreifen, leichter geschossen werden dürfen. Naturschutzverbände lehnen das nicht grundsätzlich ab, fordern aber, dass jeder Fall genau geprüft wird.""",
  [("Heute gibt es in Deutschland …",["wieder viele Wölfe.","keine Wölfe mehr.","nur im Süden Wölfe."],"Más de 1.500, sobre todo en el este y el norte."),
   ("Viele Schäfer finden die Schutzmaßnahmen …",["schwer umzusetzen.","sehr wirksam.","zu billig."],"Vallas difíciles en terreno montañoso y perros caros."),
   ("Die Naturschutzverbände …",["sind unter bestimmten Bedingungen bereit, das Schießen zu akzeptieren.","sind gegen jedes Schießen von Wölfen.","wollen alle Wölfe schießen lassen."],"No lo rechazan por principio, piden revisión de cada caso.")])),
 ("""a  Kinderchor der Musikschule
Für Kinder von 6 bis 10 Jahren, Probe freitags 15 Uhr. Kostenlos.

b  Kfz-Werkstatt Huber
Reifenwechsel ohne Termin, Mo–Sa. Winterreifen-Einlagerung möglich.

c  Bürgerverein Ost
Sucht Freiwillige für das Straßenfest im September: Aufbau, Getränkestand, Kinderprogramm.

d  Wohnungsbaugenossenschaft
Neue barrierefreie Wohnungen für Senioren, mit Gemeinschaftsraum.

e  Physiotherapie Bewegung
Rückenkurs am Abend, Kosten übernimmt die Krankenkasse teilweise.

f  Zahnarztpraxis Weiß
Neue Patienten willkommen, Termine auch am Samstagvormittag.

g  Steuerberatung Klar
Hilfe bei der Steuererklärung für Arbeitnehmer und Rentner.

h  Sprachschule Lingua
Business-Englisch für Berufstätige, online, abends.

i  Malerbetrieb Farbe
Streichen, Tapezieren, Bodenbeläge. Kostenloser Kostenvoranschlag.

j  Schuhmacher Sohle
Reparatur von Schuhen und Taschen, Schlüsseldienst.""",
  ("Sie möchten Ihr Wohnzimmer neu tapezieren lassen und wissen, was es kostet.","i"),
  [("Ihre Absätze sind kaputt.","j","Zapatero."),
   ("Sie arbeiten unter der Woche und brauchen einen Zahnarzt.","f","Citas también el sábado."),
   ("Ihre Kollegin muss für ihren Job Englisch verbessern, kann aber nur abends.","h","Inglés de negocios online por la tarde."),
   ("Sie möchten Ihren Nachbarn helfen, ein Fest zu organisieren.","c","Voluntarios para la fiesta de la calle."),
   ("Sie möchten Ihre Winterreifen montieren lassen, ohne vorher anzurufen.","b","Sin cita."),
   ("Ihre Tochter (8) singt gern.","a","Coro infantil 6–10."),
   ("Sie möchten Ihre Wohnung verkaufen.","0","Nadie compra o vende pisos. 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollten Städte mehr Geld für Radwege ausgeben?“","dafür, mehr Geld für Radwege auszugeben"),
  ("Johannes, 31","Ich fahre jeden Tag mit dem Rad zur Arbeit und fühle mich oft in Lebensgefahr, weil es keinen Radweg gibt. Natürlich muss die Stadt investieren.",True),
  [("Erika, 66","Ich kann nicht mehr Rad fahren und bin auf mein Auto angewiesen. Warum soll mein Geld in Radwege fließen, die ich nie benutzen werde?",False,"Nein."),
   ("Mehmet, 40","Jeder Radfahrer ist ein Auto weniger im Stau. Davon profitieren auch die Autofahrer. Gute Radwege sind deshalb im Interesse aller.",True,"Ja."),
   ("Claudia Hartmann, 54, Stadträtin","Wir haben dringendere Probleme: Schulen mit kaputten Toiletten und zu wenig Kita-Plätze. Radwege sind schön, aber nicht jetzt.",False,"Nein: hay prioridades."),
   ("Paul, 19","In meiner Stadt hört der Radweg plötzlich mitten auf der Straße auf. Lieber weniger neue Radwege, aber dafür die bestehenden endlich richtig verbinden – und dafür braucht es mehr Geld.",True,"Pide más dinero para conectar: Ja."),
   ("Ingrid, 49","In den Niederlanden sieht man, was möglich ist. Dort fahren auch Kinder und Senioren sicher Rad. Wenn wir das auch wollen, müssen wir endlich mehr investieren.",True,"Ja: «müssen wir endlich mehr investieren»."),
   ("Wolfgang, 58","Die Radfahrer halten sich sowieso an keine Regeln. Solange das so ist, sehe ich nicht ein, für sie Millionen auszugeben.",False,"Nein."),
   ("Sarah, 27","Ich fahre gern Rad, aber ehrlich gesagt gibt es bei uns genug Radwege. Das Problem ist eher, dass sie im Winter nicht geräumt werden.",False,"Hay suficientes: Nein.")]),
 (("Teilnahmebedingungen · Stadtlauf 10 km","""1. Anmeldung
Die Anmeldung ist bis zum 30. April online möglich. Nachmeldungen am Veranstaltungstag kosten 10 € zusätzlich, sofern noch Startplätze frei sind.

2. Startgebühr
Erwachsene zahlen 25 €, Jugendliche unter 18 Jahren 12 €. In der Gebühr enthalten sind ein Funktions-T-Shirt und die Zeitmessung.

3. Teilnahme von Jugendlichen
Teilnehmende unter 16 Jahren dürfen nur mit schriftlicher Erlaubnis der Eltern starten.

4. Absage durch Teilnehmende
Eine Rückerstattung der Gebühr ist nicht möglich. Der Startplatz kann aber bis zum 10. Mai kostenlos auf eine andere Person übertragen werden.

5. Absage durch den Veranstalter
Muss der Lauf wegen Unwetters abgesagt werden, wird die Gebühr nicht zurückgezahlt. Die Teilnehmenden erhalten jedoch einen Gutschein für den Lauf im nächsten Jahr.""","Sie möchten am Stadtlauf teilnehmen."),
  [("Sie melden sich erst am Tag des Laufs an. Sie bezahlen als Erwachsener …",["35 €.","25 €.","10 €."],"25 € + 10 € de recargo."),
   ("Ihr Sohn ist 15. Er …",["braucht eine Erlaubnis von Ihnen.","darf nicht teilnehmen.","bezahlt 25 €."],"Menores de 16 con permiso escrito; paga 12 €."),
   ("Sie sind krank und können nicht laufen. Sie …",["können Ihren Platz einer anderen Person geben.","bekommen das Geld zurück.","bekommen einen Gutschein."],"Se puede transferir gratis hasta el 10 de mayo."),
   ("Wenn der Lauf wegen eines Sturms ausfällt, …",["können Sie im nächsten Jahr ohne neue Gebühr laufen.","bekommen Sie das Geld zurück.","findet er eine Woche später statt."],"Vale para el año siguiente.")])),
]
B1_LESEN+=[
B1(9,("""Liebe Leute,

ich melde mich aus Lissabon! Seit drei Monaten wohne und arbeite ich hier – und zwar nicht im Urlaub, sondern als sogenannte „digitale Nomadin“. Meine Firma in München hat mir erlaubt, ein halbes Jahr lang aus dem Ausland zu arbeiten, solange ich meine Aufgaben erledige und zu den wichtigen Videokonferenzen da bin.

Die Wohnungssuche war schwieriger als erwartet. Die Mieten in Lissabon sind in den letzten Jahren stark gestiegen, und viele Einheimische können sich das Leben im Zentrum kaum noch leisten. Ich habe deshalb bewusst kein Apartment über eine Ferienplattform gemietet, sondern wohne als Untermieterin bei einer älteren Portugiesin, Dona Amélia, in einem Viertel etwas außerhalb.

Das war die beste Entscheidung überhaupt. Dona Amélia spricht kein Wort Deutsch und nur wenig Englisch, also musste ich schnell Portugiesisch lernen. Inzwischen kann ich mich ganz gut mit ihr unterhalten, auch wenn sie manchmal über meine Aussprache lacht. Sonntags kocht sie für die ganze Familie, und ich bin immer eingeladen.

Arbeiten tue ich meistens in einem Coworking-Space, weil das Internet bei Dona Amélia sehr langsam ist. Dort habe ich Leute aus der ganzen Welt kennengelernt. Der Nachteil: Wegen der Zeitverschiebung beginnen manche Meetings mit meinen Kollegen in München erst, wenn ich eigentlich schon Feierabend machen möchte.

Ende März muss ich zurück. Ich freue mich auf meine Freunde, aber Dona Amélia werde ich sehr vermissen.

Liebe Grüße
Vanessa""",
 ("Vanessa lebt im Moment in Lissabon.",True),
 [("Vanessa macht in Lissabon Urlaub.",False,"Trabaja desde allí."),
  ("Vanessa darf ein halbes Jahr im Ausland arbeiten.",True,"Su empresa se lo permite seis meses."),
  ("Vanessa hat eine Ferienwohnung über das Internet gemietet.",False,"Vive como subinquilina con Dona Amélia."),
  ("Dona Amélia spricht gut Englisch.",False,"Solo un poco."),
  ("Vanessa arbeitet meistens nicht zu Hause.",True,"En un coworking, porque el internet en casa es lento."),
  ("Wegen der Zeitverschiebung muss Vanessa manchmal länger arbeiten.",True,"Algunas reuniones empiezan cuando querría terminar.")]),
 (("Kinder sollen später in die Schule","""Sollten Kinder erst mit sieben Jahren eingeschult werden? Darüber diskutieren derzeit Bildungspolitiker in mehreren Bundesländern. Hintergrund ist eine Studie, nach der Kinder, die beim Schulstart etwas älter sind, in den ersten Schuljahren bessere Noten erreichen und seltener eine Klasse wiederholen müssen.

Befürworter argumentieren, dass Kinder heute oft zu früh unter Leistungsdruck geraten. Ein zusätzliches Jahr im Kindergarten gebe ihnen Zeit, sich in Ruhe zu entwickeln. Kritiker halten dagegen, dass es dafür gar nicht genug Kita-Plätze gebe. Außerdem profitierten gerade Kinder aus sozial schwachen Familien davon, möglichst früh in die Schule zu kommen.

Schon heute können Eltern ihre Kinder ein Jahr zurückstellen lassen, wenn ein Arzt bestätigt, dass das Kind noch nicht schulreif ist. Diese Möglichkeit wird nach Angaben des Kultusministeriums immer häufiger genutzt.""",
  [("Laut der Studie …",["haben ältere Schulanfänger am Anfang bessere Noten.","sollten alle Kinder mit sechs in die Schule.","wiederholen ältere Kinder öfter eine Klasse."],"Mejores notas y menos repeticiones."),
   ("Die Kritiker meinen, dass …",["Kinder aus ärmeren Familien eher früh in die Schule sollten.","Kinder zu viel Druck haben.","es zu viele Kita-Plätze gibt."],"Beneficia a niños de familias desfavorecidas entrar pronto; y faltan plazas."),
   ("Schon jetzt …",["können Kinder unter bestimmten Bedingungen später eingeschult werden.","werden alle Kinder mit sieben eingeschult.","entscheiden Ärzte, wann ein Kind in die Schule kommt."],"Con certificado médico se puede retrasar un año; deciden los padres.")]),
 ("Ein Hotel für Insekten","""Auf dem Dach des Rathauses in Bad Kreuznach summt es: Seit dem Frühjahr stehen dort sechs Bienenvölker, und am Rand der Dachterrasse hängen mehrere Insektenhotels aus Holz und Bambus. Das Projekt gehört zu einem Programm der Stadt, mit dem mehr Lebensraum für Insekten geschaffen werden soll.

Betreut werden die Bienen von einem Imker aus dem Ort, der ehrenamtlich zweimal pro Woche nach dem Rechten sieht. Der Honig wird auf dem Wochenmarkt verkauft, das Geld fließt in neue Blühwiesen am Stadtrand. Dort hat die Stadt im letzten Jahr über zwei Hektar Rasen in bunte Blumenwiesen umgewandelt, die nur noch zweimal im Jahr gemäht werden.

Nicht alle Bürger sind begeistert. Einige beschweren sich, die Wiesen sähen unordentlich aus. Die Stadt will deshalb Schilder aufstellen, die erklären, warum die Wiesen so wild aussehen dürfen.""",
  [("Auf dem Rathausdach …",["leben Bienen.","wächst eine Blumenwiese.","wird Honig verkauft."],"Seis colmenas y hoteles de insectos."),
   ("Der Imker …",["arbeitet ohne Bezahlung.","ist bei der Stadt angestellt.","verkauft den Honig für sich selbst."],"Ehrenamtlich; el dinero va a nuevas praderas."),
   ("Die Stadt will Schilder aufstellen, weil …",["manche Bürger die Wiesen nicht schön finden.","die Wiesen öfter gemäht werden sollen.","Bienen gefährlich sind."],"Algunos dicen que parecen desordenadas.")])),
 ("""a  Kochkurs „Orientalische Küche“
Vier Abende, mit Einkauf auf dem Markt. Vegetarische Gerichte.

b  Wanderverein Höhenweg
Geführte Tageswanderungen jeden zweiten Sonntag, auch für Familien mit Kindern.

c  Imkerei Honigtopf
Schnupperkurs Bienenhaltung: drei Samstage im Frühjahr.

d  Nachbarschaftshilfe
Wir suchen Menschen, die älteren Nachbarn beim Einkaufen helfen.

e  Second-Hand-Fahrräder
Geprüfte gebrauchte Räder mit sechs Monaten Garantie.

f  Yoga am Morgen
Vor der Arbeit: Mo, Mi, Fr 6.30–7.30 Uhr im Stadtpark, bei Regen in der Halle.

g  Spieleabend im Café Würfel
Brettspiele für Erwachsene, jeden Donnerstag, neue Gesichter willkommen.

h  Gitarrenkurs für Jugendliche
12–16 Jahre, in kleinen Gruppen, Leihgitarren vorhanden.

i  Stadtgärtnerei
Gemeinschaftsgarten: Beete für Hobbygärtner zu vergeben.

j  Erste-Hilfe-Kurs
Für den Führerschein, Samstag 8–16 Uhr.""",
  ("Ihr Freund möchte vor der Arbeit Sport machen.","f"),
  [("Ihre Tochter (14) möchte Gitarre spielen, hat aber kein Instrument.","h","Grupo 12–16, guitarras de préstamo."),
   ("Ein Kollege ist neu in der Stadt und möchte abends Leute kennenlernen.","g","Noche de juegos, nuevas caras bienvenidas."),
   ("Sie möchten Gemüse anbauen, haben aber keinen Garten.","i","Huerto comunitario."),
   ("Sie brauchen für Ihre Führerscheinprüfung noch einen Kurs.","j","Primeros auxilios para el carné."),
   ("Ihre Familie möchte am Wochenende in der Natur unterwegs sein.","b","Excursiones guiadas, también familias."),
   ("Ihre Schwester isst kein Fleisch und möchte neue Rezepte lernen.","a","Cocina oriental vegetariana."),
   ("Sie möchten ein neues E-Bike kaufen.","0","Solo bicis de segunda mano. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollte Fleisch teurer werden?“","dafür, dass Fleisch teurer wird"),
  ("Andrea, 37","Billiges Fleisch bedeutet fast immer schlechte Bedingungen für die Tiere. Wenn es teurer wird, essen wir weniger, aber besseres Fleisch.",True),
  [("Hans, 61","Für viele Familien mit wenig Geld ist Fleisch jetzt schon ein Luxus. Höhere Preise würden genau die Falschen treffen.",False,"Nein."),
   ("Jonas, 24","Ich bin Student und esse kaum Fleisch. Wenn es teurer wird, ist mir das recht – Gemüse ist sowieso gesünder.",True,"Ja."),
   ("Marion Keller, 50, Landwirtin","Wir Bauern bekommen für unser Fleisch viel zu wenig Geld. Ein höherer Preis wäre nur fair, wenn er auch wirklich bei uns ankommt.",True,"Ja, si llega a los ganaderos."),
   ("Kevin, 33","Ich arbeite auf dem Bau und brauche ordentlich etwas zu essen. Ich lasse mir doch nicht vom Staat vorschreiben, was ich esse.",False,"Nein."),
   ("Dr. Petra Ziegler, Ärztin","Aus medizinischer Sicht essen die meisten Deutschen zu viel Fleisch. Ein höherer Preis könnte helfen, das zu ändern.",True,"Ja."),
   ("Gerd, 72","Statt die Preise zu erhöhen, sollte man lieber die Tierhaltung kontrollieren. Höhere Preise allein ändern nichts.",False,"Nein: controles en vez de precios."),
   ("Elif, 28","Ich verstehe die Argumente, aber ich habe drei Kinder. Ich kann mir einfach nicht leisten, dass Lebensmittel noch teurer werden.",False,"Nein.")]),
 (("Nutzungsbedingungen · Carsharing Stadtmobil","""1. Registrierung
Voraussetzung für die Nutzung ist ein gültiger Führerschein, den Sie seit mindestens einem Jahr besitzen. Die Registrierung kostet einmalig 29 €.

2. Buchung
Fahrzeuge können über die App bis zu 30 Tage im Voraus gebucht werden. Eine Stornierung ist bis eine Stunde vor Fahrtbeginn kostenlos.

3. Preise
Pro Stunde berechnen wir 3,50 €, zusätzlich 0,30 € pro Kilometer. Benzin ist im Preis enthalten. Tanken Sie unterwegs, bezahlen Sie mit der Tankkarte im Fahrzeug.

4. Rückgabe
Das Fahrzeug muss pünktlich an seinem Stellplatz zurückgegeben werden. Bei Verspätung berechnen wir 10 € pro angefangene halbe Stunde.

5. Sauberkeit
Rauchen und der Transport von Tieren ohne Transportbox sind nicht erlaubt. Bei starker Verschmutzung berechnen wir eine Reinigungsgebühr von 50 €.""","Sie möchten sich bei einem Carsharing-Anbieter anmelden."),
  [("Sie haben Ihren Führerschein seit sechs Monaten. Sie …",["können sich noch nicht registrieren.","können sich für 29 € registrieren.","können das Auto nur eine Stunde nutzen."],"Hace falta un año de carné."),
   ("Sie fahren zwei Stunden und 50 Kilometer. Das kostet …",["22 €.","7 €.","15 €."],"2 × 3,50 € + 50 × 0,30 € = 22 €."),
   ("Sie müssen unterwegs tanken. Sie …",["bezahlen mit einer Karte, die im Auto liegt.","bezahlen selbst und bekommen das Geld zurück.","dürfen nicht tanken."],"Tarjeta de combustible del coche."),
   ("Sie möchten Ihren Hund mitnehmen. Das …",["ist in einer Box erlaubt.","ist nicht erlaubt.","kostet 50 € extra."],"Solo con transportín.")])),
]
B1_LESEN+=[
B1(10,("""Hallo zusammen,

heute erzähle ich euch von einem Wochenende, das ganz anders verlaufen ist als geplant. Eigentlich wollten mein Freund Tim und ich nur zwei Tage an die Ostsee fahren, um ein bisschen auszuspannen. Tim hatte ein kleines Hotel in Warnemünde gebucht, direkt am Strand.

Schon die Anreise war ein Abenteuer. Unser Zug hatte in Berlin eine Stunde Verspätung, und wir haben den Anschlusszug verpasst. Statt um 16 Uhr sind wir erst kurz vor Mitternacht angekommen. Die Rezeption war natürlich schon geschlossen, aber zum Glück hatte uns die Besitzerin per SMS einen Code für einen Schlüsselkasten geschickt.

Am Samstagmorgen dann die nächste Überraschung: Es stürmte so stark, dass man kaum am Strand stehen konnte. Baden war undenkbar. Wir haben deshalb spontan ein Fahrrad geliehen und sind ins Landesinnere gefahren, wo der Wind schwächer war. Dabei haben wir ein winziges Dorf mit einer alten Windmühle entdeckt, in der heute ein Café ist. Der Besitzer hat uns erzählt, dass seine Familie die Mühle seit fünf Generationen besitzt. Sein Rhabarberkuchen war der beste, den ich je gegessen habe.

Am Sonntag schien dann endlich die Sonne. Wir haben den ganzen Vormittag am Strand gelegen, und Tim ist sogar ins Wasser gegangen – bei 14 Grad! Ich habe mich nur bis zu den Knien getraut.

Fazit: Wenig von dem, was wir geplant hatten, hat geklappt. Und trotzdem war es eines unserer schönsten Wochenenden. Die Windmühle besuchen wir bestimmt wieder.

Eure Clara""",
 ("Clara und Tim sind an die Ostsee gefahren.",True),
 [("Das Hotel hatte Clara gebucht.",False,"Lo reservó Tim."),
  ("Clara und Tim sind später angekommen als geplant.",True,"Casi a medianoche en vez de a las 16 h."),
  ("Als sie ankamen, war noch jemand an der Rezeption.",False,"Estaba cerrada; usaron un código."),
  ("Am Samstag sind die beiden wegen des Wetters Rad gefahren.",True,"Por el temporal se fueron en bici al interior."),
  ("Das Café in der Windmühle gehört einer Familie, die neu im Dorf ist.",False,"La familia la tiene desde hace cinco generaciones."),
  ("Clara ist am Sonntag nicht schwimmen gegangen.",True,"Solo hasta las rodillas.")]),
 (("Weniger Geld für Bargeld","""Immer weniger Menschen in Deutschland bezahlen mit Bargeld. Nach einer Untersuchung der Bundesbank wurde im vergangenen Jahr erstmals weniger als die Hälfte aller Einkäufe bar bezahlt. Vor allem bei größeren Beträgen greifen die Kunden inzwischen zur Karte oder zum Smartphone.

Für die Banken hat das Folgen: Sie schließen immer mehr Geldautomaten, weil deren Betrieb teuer ist. Besonders auf dem Land müssen Menschen deshalb teilweise lange Wege zurücklegen, um Bargeld abzuheben. Einige Supermärkte bieten deshalb an, an der Kasse Geld auszuzahlen.

Verbraucherschützer warnen davor, das Bargeld ganz abzuschaffen. Ältere Menschen kämen mit digitalen Zahlungen oft nicht zurecht, und Bargeld schütze die Privatsphäre: Wer bar bezahlt, hinterlässt keine Daten. Die Bundesbank betont, dass es Bargeld auch in Zukunft geben werde.""",
  [("Im letzten Jahr …",["wurde weniger als die Hälfte der Einkäufe bar bezahlt.","haben alle mit Karte bezahlt.","wurde mehr bar bezahlt als früher."],"Por primera vez menos de la mitad."),
   ("Weil es weniger Geldautomaten gibt, …",["kann man in manchen Supermärkten an der Kasse Geld bekommen.","werden neue Banken eröffnet.","bezahlen auf dem Land alle mit Karte."],"Algunos supermercados entregan efectivo en caja."),
   ("Verbraucherschützer finden Bargeld wichtig, weil …",["man damit keine Spuren hinterlässt.","es billiger ist.","Karten oft nicht funktionieren."],"Protege la privacidad.")]),
 ("Mit dem Rollstuhl in die Berge","""Wandern in den Alpen – für Menschen im Rollstuhl schien das lange unmöglich. Ein Verein aus Garmisch-Partenkirchen will das ändern. Er hat spezielle Geländerollstühle angeschafft, die von zwei Helfern gezogen und geschoben werden und auch über steinige Wege fahren können.

Seit zwei Jahren bietet der Verein jeden Sommer Touren an. Die Teilnehmer melden sich vorher an, die Helfer sind Freiwillige, viele davon Studierende aus München. Die Rollstühle werden kostenlos verliehen, nur für die Bergbahn muss man selbst bezahlen.

Die Nachfrage ist größer als das Angebot. Im letzten Sommer mussten viele Interessierte abgelehnt werden, weil es nicht genug Helfer gab. Der Verein sucht deshalb weitere Freiwillige. Besondere Kenntnisse braucht man nicht, nur eine gute Kondition: Eine Tour dauert bis zu sechs Stunden.""",
  [("Mit den speziellen Rollstühlen …",["können Menschen mit Behinderung in den Bergen wandern.","kann man allein in die Berge fahren.","kann man mit der Bergbahn fahren."],"Dos ayudantes tiran y empujan por caminos pedregosos."),
   ("Die Teilnehmer …",["müssen die Fahrt mit der Bergbahn bezahlen.","müssen die Rollstühle mieten.","bezahlen die Helfer."],"Las sillas son gratis; el teleférico, no."),
   ("Der Verein sucht Helfer, die …",["körperlich fit sind.","Medizin studieren.","Erfahrung mit Rollstühlen haben."],"No hacen falta conocimientos, solo buena forma física.")])),
 ("""a  Theater im Hof
Improvisationstheater zum Mitmachen, Workshop für Anfänger am Wochenende.

b  Tierpension Waldblick
Hunde und Katzen in Urlaubsbetreuung, mit großem Auslauf.

c  Schreibwerkstatt
Kreatives Schreiben: Geschichten und Gedichte, fünf Abende, Leitung: eine Autorin.

d  Fahrradtouren Weinland
Geführte Radtouren mit Weinprobe, auch mit E-Bike.

e  Elternschule
Kurs „Erste Hilfe am Kind“: Was tun bei Fieber, Verbrennungen, Unfällen?

f  Umzugsfirma Blitz
Komplettservice inklusive Ein- und Auspacken. Auch Klaviertransport.

g  Fotostudio Moment
Familienfotos im Studio oder draußen, auch Babyfotos.

h  Computerclub 60+
Fotos am Computer bearbeiten und Fotobücher erstellen.

i  Nähcafé
Kleider ändern und reparieren lassen, während Sie Kaffee trinken.

j  Kanuschule Wildwasser
Kajakkurse für Anfänger, nur Mai–September.""",
  ("Ihre Tante (68) möchte aus ihren Urlaubsfotos ein Buch machen.","h"),
  [("Ihre Freunde ziehen um und haben ein Klavier.","f","Mudanza con transporte de piano."),
   ("Sie schreiben gern Geschichten und möchten von einer Profi lernen.","c","Taller de escritura con una autora."),
   ("Sie fahren in Urlaub und können Ihre Katze nicht mitnehmen.","b","Residencia de mascotas."),
   ("Ihre Hose ist zu lang, und Sie haben selbst keine Zeit, sie zu kürzen.","i","Arreglos mientras toma café."),
   ("Sie haben gerade ein Baby bekommen und möchten wissen, was man bei Notfällen tun muss.","e","Primeros auxilios infantiles."),
   ("Sie möchten mit Ihren Eltern Rad fahren und Wein probieren.","d","Rutas en bici con cata."),
   ("Sie möchten im Dezember Kajak fahren lernen.","0","Solo de mayo a septiembre. 0.")]),
 (("In einem Online-Magazin lesen Sie Kommentare zum Thema „Sollte das Wahlalter auf 16 gesenkt werden?“","dafür, dass man schon mit 16 wählen darf"),
  ("Leonie, 17","Die Politik entscheidet über unsere Zukunft, zum Beispiel beim Klima. Es ist nur fair, dass wir mitbestimmen dürfen.",True),
  [("Bernhard, 63","Mit 16 sind die meisten noch nicht reif genug, um die Folgen ihrer Entscheidung zu verstehen. Ich bin dagegen.",False,"Nein."),
   ("Aylin, 34, Lehrerin","Ich erlebe täglich, wie gut informiert viele meiner Schülerinnen und Schüler sind. Manche wissen über Politik mehr als ihre Eltern. Sie sollten unbedingt wählen dürfen.",True,"Ja: «Sie sollten unbedingt wählen dürfen»."),
   ("Kurt, 45","In einigen Bundesländern darf man bei Kommunalwahlen schon mit 16 wählen, und die Erfahrungen sind gut. Das sollte auch bei Bundestagswahlen gelten.",True,"Ja."),
   ("Nina, 16","Ehrlich gesagt interessiere ich mich noch nicht für Politik, und vielen meiner Freunde geht es genauso. Ich würde lieber mit 18 wählen.",False,"Nein."),
   ("Dr. Thomas Berg, Politikwissenschaftler","Studien zeigen: Wer früh wählt, bleibt oft ein Leben lang politisch interessiert. Das spricht klar für das Wahlrecht ab 16.",True,"Ja."),
   ("Monika, 55","Mit 16 darf man noch keinen Vertrag unterschreiben und kein Auto fahren. Warum soll man dann über die Regierung entscheiden?",False,"Nein."),
   ("Erik, 20","Ich hätte mit 16 wahrscheinlich gewählt, was meine Eltern wählen. Das ist doch keine eigene Entscheidung.",False,"Nein.")]),
 (("Hausordnung · Kleingartenverein Sonnenland","""1. Ruhezeiten
Lärmende Arbeiten (Rasenmähen, Sägen) sind werktags von 13 bis 15 Uhr sowie nach 19 Uhr und an Sonn- und Feiertagen ganztägig verboten.

2. Bepflanzung
Mindestens ein Drittel der Gartenfläche ist für den Anbau von Obst und Gemüse zu nutzen. Bäume dürfen eine Höhe von vier Metern nicht überschreiten.

3. Gartenlaube
Die Laube darf nicht als dauernde Wohnung genutzt werden. Übernachtungen sind gelegentlich erlaubt.

4. Wasser
Das Wasser wird über einen eigenen Zähler abgerechnet. Im Winter (November bis März) ist die Wasserleitung abgestellt.

5. Gemeinschaftsarbeit
Jedes Mitglied leistet im Jahr fünf Stunden Gemeinschaftsarbeit, z. B. Hecken schneiden oder Wege pflegen. Für jede nicht geleistete Stunde sind 15 € zu zahlen.""","Sie haben einen Kleingarten gepachtet."),
  [("Am Sonntagnachmittag möchten Sie den Rasen mähen. Das …",["ist nicht erlaubt.","ist ab 15 Uhr erlaubt.","ist bis 19 Uhr erlaubt."],"Domingos y festivos, prohibido todo el día."),
   ("In Ihrem Garten …",["müssen Sie auch Obst oder Gemüse anbauen.","dürfen Sie nur Blumen pflanzen.","dürfen keine Bäume stehen."],"Al menos un tercio para frutas y verduras."),
   ("In der Gartenlaube …",["dürfen Sie ab und zu übernachten.","dürfen Sie das ganze Jahr wohnen.","dürfen Sie nie übernachten."],"Ocasionalmente sí."),
   ("Sie haben nur zwei Stunden Gemeinschaftsarbeit gemacht. Sie zahlen …",["45 €.","30 €.","75 €."],"Faltan 3 horas × 15 € = 45 €.")])),

B1(11,("""Liebe Leserinnen und Leser,

viele von euch haben nach meinem letzten Beitrag gefragt, wie es mit unserer Hausgemeinschaft weitergegangen ist. Zur Erinnerung: Wir wohnen in einem Mehrfamilienhaus mit acht Parteien, und bis vor einem Jahr kannte sich dort kaum jemand. Man hat sich im Treppenhaus gegrüßt, mehr nicht.

Das hat sich geändert, als im letzten Winter die Heizung im ganzen Haus drei Tage lang ausgefallen ist. Frau Yilmaz aus dem Erdgeschoss hat damals alle Nachbarn zu sich eingeladen, weil sie als Einzige einen Kamin hat. Wir saßen zu zwanzig in ihrem Wohnzimmer, haben Suppe gegessen und uns zum ersten Mal richtig unterhalten.

Danach haben wir eine Chatgruppe gegründet. Am Anfang ging es nur um praktische Dinge: Wer kann ein Paket annehmen? Wer leiht mir eine Bohrmaschine? Inzwischen organisieren wir jeden ersten Samstag im Monat ein Frühstück im Hof, im Winter im Keller, den wir gemeinsam renoviert haben.

Natürlich gibt es auch Konflikte. Herr Brandt aus dem dritten Stock fand die Chatgruppe anfangs übertrieben und wollte nicht mitmachen. Seit wir ihm aber geholfen haben, als er nach einer Knieoperation nicht einkaufen konnte, ist er einer der Aktivsten. Er hat sogar einen Plan für die Gartenarbeit im Hof gemacht.

Was ich daraus gelernt habe? Manchmal braucht es ein kleines Unglück, damit Menschen zusammenfinden. Ich hoffe aber, dass die Heizung trotzdem nicht so bald wieder kaputtgeht!

Eure Sabine""",
 ("Sabine wohnt in einem Haus mit acht Wohnungen.",True),
 [("Früher haben sich die Nachbarn gut gekannt.",False,"Solo se saludaban."),
  ("Als die Heizung kaputt war, haben sich die Nachbarn bei Frau Yilmaz getroffen.",True,"Tenía la única chimenea."),
  ("In der Chatgruppe ging es von Anfang an um gemeinsame Feste.",False,"Al principio solo cosas prácticas."),
  ("Im Winter frühstücken die Nachbarn im Keller.",True,"El sótano que renovaron juntos."),
  ("Herr Brandt war von Anfang an begeistert von der Chatgruppe.",False,"Al principio le parecía exagerado."),
  ("Herr Brandt hat sich nach einer Operation von den Nachbarn helfen lassen.",True,"Le hicieron la compra tras la operación de rodilla.")]),
 (("Junge Menschen ziehen aufs Land","""Jahrzehntelang zog es junge Menschen in die Großstädte. Nun scheint sich der Trend langsam umzukehren. Laut einer Studie des Instituts für Raumforschung sind im vergangenen Jahr mehr 25- bis 35-Jährige aus Städten wie München, Hamburg und Frankfurt aufs Land gezogen als umgekehrt.

Hauptgrund sind die hohen Mieten in den Städten. Viele junge Familien finden dort keine bezahlbare Wohnung mit genug Platz für Kinder. Möglich wird der Umzug oft dadurch, dass sie zumindest an einigen Tagen von zu Hause arbeiten können.

Nicht alle Regionen profitieren jedoch. Beliebt sind vor allem Dörfer und Kleinstädte, die nicht mehr als eine Stunde von einer Großstadt entfernt sind und einen Bahnanschluss haben. Abgelegene Regionen verlieren dagegen weiter Einwohner.""",
  [("Im letzten Jahr …",["sind mehr junge Leute aus der Stadt aufs Land gezogen als in die Stadt.","sind alle jungen Leute in die Städte gezogen.","sind die Mieten in den Städten gefallen."],"El saldo fue favorable al campo."),
   ("Der Umzug aufs Land ist oft möglich, weil …",["man teilweise von zu Hause arbeiten kann.","es auf dem Land mehr Arbeit gibt.","die Firmen aufs Land ziehen."],"Teletrabajo parcial."),
   ("Besonders beliebt sind Orte, die …",["nicht weit von einer Großstadt liegen.","ganz abgelegen sind.","keinen Bahnhof haben."],"A menos de una hora y con tren.")]),
 ("Lernen mit dem Großvater","""Am Gymnasium Rosenhöhe in Bielefeld gibt es ein ungewöhnliches Fach: „Generationen“. Einmal pro Woche besuchen Schülerinnen und Schüler der zehnten Klasse ein Seniorenheim in der Nachbarschaft. Dort spielen sie mit den Bewohnern, helfen ihnen mit dem Smartphone oder hören sich ihre Lebensgeschichten an.

Die Idee entstand, als eine Lehrerin bemerkte, dass viele Jugendliche kaum Kontakt zu älteren Menschen hatten. Manche hatten ihre Großeltern nie kennengelernt oder sahen sie nur selten, weil sie weit entfernt wohnen.

Am Ende des Schuljahres schreiben die Jugendlichen einen Bericht über eine Person, die sie im Heim kennengelernt haben. Einige dieser Texte wurden letztes Jahr in einem kleinen Buch veröffentlicht. Viele Schüler besuchen „ihre“ Senioren auch nach dem Ende des Projekts weiter.""",
  [("Im Fach „Generationen“ …",["verbringen Jugendliche Zeit mit älteren Menschen.","lernen Jugendliche, wie man Senioren pflegt.","besuchen Senioren die Schule."],"Visitan una residencia."),
   ("Die Lehrerin hatte die Idee, weil …",["viele Jugendliche wenig Kontakt zu Älteren hatten.","die Senioren das gewünscht hatten.","die Schüler das Heim kannten."],"Muchos no tenían contacto con mayores."),
   ("Nach dem Projekt …",["bleiben viele Jugendliche mit den Senioren in Kontakt.","schreiben alle Schüler ein Buch.","arbeiten viele Schüler im Seniorenheim."],"Siguen visitándolos.")])),
 ("""a  Stadtbibliothek
Vorlesestunde für Kinder von 3 bis 6 Jahren, jeden Mittwoch 16 Uhr.

b  Kunstschule Pinsel
Malkurse für Erwachsene, auch für Menschen, die nie gemalt haben.

c  Volkshochschule
Kurs „Deutsch für den Beruf“, Niveau B2, abends.

d  Fitnessstudio Vital
Probetraining kostenlos, Kinderbetreuung während des Trainings.

e  Seniorentreff
Tanznachmittag jeden Dienstag mit Live-Musik, Kaffee und Kuchen.

f  Reisebüro Fernweh
Gruppenreisen für Alleinreisende, auch ohne Einzelzimmerzuschlag.

g  Schuldnerberatung
Kostenlose Beratung bei Geldproblemen, Termin nötig.

h  Hundefriseur Wuff
Waschen, Schneiden, Krallen schneiden.

i  Repair-Café
Elektrogeräte und Fahrräder reparieren, jeden letzten Samstag im Monat.

j  Gemeinschaftsgarten Grün
Mitmachen erwünscht! Gartenwerkzeug wird gestellt.""",
  ("Ihre Kollegin muss für ihre Arbeit besser Deutsch sprechen.","c"),
  [("Ihr Onkel ist verwitwet und möchte gern verreisen, aber nicht allein.","f","Viajes en grupo para quien viaja solo."),
   ("Ihre Mutter (72) tanzt gern.","e","Baile los martes."),
   ("Sie möchten Sport machen, wissen aber nicht, wer in der Zeit auf Ihren kleinen Sohn aufpasst.","d","Gimnasio con cuidado infantil."),
   ("Ein Freund hat noch nie gemalt, möchte es aber probieren.","b","Pintura para adultos principiantes."),
   ("Ihr Toaster ist kaputt.","i","Repair-Café."),
   ("Ihre Tochter (5) hört gern Geschichten.","a","Lectura para 3–6."),
   ("Sie möchten Ihren Hund trainieren lassen.","0","Solo peluquería canina. 0.")]),
 (("In einer Zeitung lesen Sie Meinungen zum Thema „Sollte Sonntagsarbeit verboten werden?“","dafür, Sonntagsarbeit möglichst zu verbieten"),
  ("Gertrud, 66","Der Sonntag gehört der Familie. Wenn alle am Sonntag arbeiten müssen, gibt es keinen gemeinsamen freien Tag mehr.",True),
  [("Ali, 31, Kellner","Ich arbeite gern am Sonntag, weil ich dann mehr verdiene. Unter der Woche habe ich dafür frei. Ein Verbot würde mir schaden.",False,"Nein."),
   ("Christine, 48, Krankenschwester","Krankenhäuser müssen natürlich auch sonntags arbeiten. Aber Geschäfte? Die sollten zu bleiben.",True,"Ja, salvo lo imprescindible."),
   ("Frank, 39","Ich finde, jeder sollte selbst entscheiden, wann er arbeitet und einkauft. Der Staat muss sich da nicht einmischen.",False,"Nein."),
   ("Pfarrer Michael Roth","Der Mensch braucht einen Tag der Ruhe. Die immer weiter wachsende Sonntagsarbeit macht mir große Sorgen.",True,"Ja."),
   ("Jessica, 22, Studentin","Ohne Sonntagsjobs könnte ich mein Studium nicht finanzieren. Für Leute wie mich wäre ein Verbot eine Katastrophe.",False,"Nein."),
   ("Uwe, 57","Früher hatten wir den Sonntag frei und haben trotzdem gut gelebt. Heute rennen alle nur noch dem Geld hinterher. Ich wäre für strengere Regeln.",True,"Ja."),
   ("Lara, 35","Ich arbeite in der IT und manchmal muss ich am Sonntag ein Problem lösen. Das gehört einfach dazu.",False,"Nein.")]),
 (("Teilnahmebedingungen · Sprachreise nach Malta","""1. Leistungen
Im Preis enthalten sind 20 Unterrichtsstunden pro Woche, Unterkunft in einer Gastfamilie mit Halbpension sowie der Transfer vom und zum Flughafen. Der Flug ist nicht enthalten.

2. Unterkunft
Die Unterbringung erfolgt im Doppelzimmer mit einem anderen Teilnehmer. Ein Einzelzimmer ist gegen einen Aufpreis von 80 € pro Woche möglich.

3. Altersgrenze
Teilnehmende müssen mindestens 18 Jahre alt sein. Für Jugendliche zwischen 14 und 17 Jahren bieten wir ein eigenes Programm an.

4. Einstufung
Vor Kursbeginn ist online ein Einstufungstest zu machen. Wer den Test nicht macht, wird am ersten Kurstag eingestuft und verliert dadurch einen Teil des Unterrichts.

5. Zertifikat
Am Ende des Kurses erhalten alle Teilnehmenden, die mindestens 80 % des Unterrichts besucht haben, ein Zertifikat.""","Sie möchten eine Sprachreise buchen."),
  [("Was müssen Sie selbst organisieren?",["den Flug","den Weg vom Flughafen","das Abendessen"],"El vuelo no está incluido."),
   ("Sie möchten allein in einem Zimmer schlafen. Sie …",["müssen mehr bezahlen.","bekommen das automatisch.","können das nicht."],"80 € más por semana."),
   ("Ihre Tochter ist 16. Sie …",["kann an einem anderen Programm teilnehmen.","kann mit Ihnen den Kurs machen.","darf nicht nach Malta."],"Programa propio para 14–17."),
   ("Ein Zertifikat bekommen Sie, wenn Sie …",["regelmäßig am Unterricht teilgenommen haben.","den Einstufungstest gemacht haben.","eine Prüfung bestanden haben."],"Al menos 80 % de asistencia.")])),
]
B1_LESEN+=[
B1(12,("""Hallo ihr Lieben,

endlich komme ich dazu, von unserem großen Familienprojekt zu berichten: Wir haben einen alten Bauernhof gekauft! Viele von euch haben auf Instagram schon Fotos gesehen und gefragt, ob wir verrückt geworden sind. Die Antwort ist: vielleicht ein bisschen.

Den Hof haben wir eher zufällig gefunden. Wir waren auf der Suche nach einem Haus mit Garten in der Nähe von Kassel, weil unsere Wohnung in der Stadt für uns vier einfach zu klein geworden war. Dann hat uns eine Bekannte erzählt, dass ein Bauer in ihrem Dorf seinen Hof verkaufen möchte, weil keines seiner Kinder ihn übernehmen will. Der Preis war erstaunlich niedrig – allerdings aus gutem Grund: Das Dach war undicht, die Heizung uralt, und in der Scheune wohnten mehr Mäuse als in einem Zoo.

Seit dem Kauf im März haben wir fast jedes Wochenende dort verbracht und gearbeitet. Das neue Dach hat eine Firma gemacht, aber vieles andere machen wir selbst: Wände streichen, Böden abschleifen, den Garten von Brombeeren befreien. Mein Mann hat dafür extra einen Kurs im Baumarkt besucht.

Unsere Kinder fanden die Idee am Anfang gar nicht gut, vor allem unser 14-jähriger Sohn, der seine Freunde nicht verlassen wollte. Inzwischen hat er im Dorf den Fußballverein entdeckt und ist zufrieden. Unsere Tochter wünscht sich jetzt unbedingt Hühner.

Einziehen wollen wir im Herbst, wenn die neue Heizung eingebaut ist. Bis dahin gibt es noch viel zu tun – Helfer sind herzlich willkommen, es gibt dafür Kuchen und Kaffee!

Eure Tanja""",
 ("Tanjas Familie hat einen Bauernhof gekauft.",True),
 [("Die Familie suchte gezielt einen Bauernhof.",False,"Buscaban casa con jardín; el Hof apareció por casualidad."),
  ("Der Bauer hat den Hof verkauft, weil seine Kinder ihn nicht wollten.",True,"Ninguno de sus hijos quería quedárselo."),
  ("Der Hof war in einem sehr guten Zustand.",False,"Tejado con goteras, calefacción vieja, ratones."),
  ("Das Dach hat die Familie selbst repariert.",False,"Lo hizo una empresa."),
  ("Tanjas Sohn wollte am Anfang nicht umziehen.",True,"No quería dejar a sus amigos."),
  ("Die Familie wohnt schon auf dem Hof.",False,"Se mudan en otoño.")]),
 (("Pflanzen auf dem Balkon gegen Hitze","""In vielen Großstädten wird es im Sommer immer heißer. Besonders in dicht bebauten Vierteln steigen die Temperaturen nachts kaum unter 25 Grad. Forscher der Technischen Universität Berlin haben nun untersucht, wie Bewohner selbst etwas dagegen tun können.

Ihr Ergebnis: Pflanzen auf Balkonen und an Fassaden können die Temperatur in der Wohnung um bis zu drei Grad senken. Am wirksamsten seien Kletterpflanzen wie wilder Wein oder Efeu, die die Hauswand vor direkter Sonne schützen. Aber auch große Blumenkästen und Kübelpflanzen helfen.

Einige Städte unterstützen die Bürger bereits. In Hamburg gibt es zum Beispiel Zuschüsse von bis zu 1.000 Euro für begrünte Fassaden. Voraussetzung ist allerdings, dass der Hauseigentümer zustimmt – und das ist nicht immer leicht, weil manche befürchten, die Pflanzen könnten die Wand beschädigen.""",
  [("Die Forscher haben untersucht, …",["wie Menschen ihre Wohnungen kühler machen können.","warum Städte heißer werden.","welche Pflanzen am schönsten sind."],"Qué pueden hacer los vecinos contra el calor."),
   ("Am besten helfen …",["Pflanzen, die an der Wand hochwachsen.","kleine Blumen auf dem Fensterbrett.","Bäume vor dem Haus."],"Trepadoras como hiedra o parra virgen."),
   ("Um in Hamburg Geld zu bekommen, …",["muss der Besitzer des Hauses einverstanden sein.","muss man den Balkon renovieren.","muss man in einem neuen Haus wohnen."],"Se necesita el permiso del propietario.")]),
 ("Ein Kaufhaus für Gebrauchtes","""In Tübingen hat das erste Kaufhaus Deutschlands eröffnet, in dem es ausschließlich gebrauchte Waren gibt. Auf drei Etagen werden Möbel, Kleidung, Bücher, Elektrogeräte und Spielsachen verkauft – alles Dinge, die Bürger abgegeben haben.

Betrieben wird das Kaufhaus von der Stadt gemeinsam mit einem sozialen Verein. Dort arbeiten auch Menschen, die lange arbeitslos waren und hier eine neue Chance bekommen. Elektrogeräte werden vor dem Verkauf in einer eigenen Werkstatt geprüft und, wenn nötig, repariert. Dafür gibt es ein Jahr Garantie.

Das Angebot kommt gut an: In den ersten drei Monaten kamen über 40.000 Kunden. Nicht nur Menschen mit wenig Geld kaufen hier ein, sondern auch viele, die bewusst nachhaltig leben wollen. Die Stadt hofft, dass so auch weniger Sperrmüll anfällt.""",
  [("Im Kaufhaus …",["gibt es nur Sachen, die schon jemand benutzt hat.","kann man Sachen tauschen.","gibt es neue Möbel zu günstigen Preisen."],"Exclusivamente artículos usados."),
   ("Die Elektrogeräte …",["werden vorher kontrolliert.","sind alle neu.","haben keine Garantie."],"Revisados en un taller propio, con garantía de un año."),
   ("Die Kunden …",["kommen aus verschiedenen Gründen.","haben alle wenig Geld.","sind vor allem Studierende."],"Tanto gente con poco dinero como gente que quiere consumir sostenible.")])),
 ("""a  Ferienwohnung Seeblick
Für 2–4 Personen, Haustiere erlaubt, Mindestaufenthalt eine Woche.

b  Jugendherberge Burg
Klassenfahrten und Gruppenreisen, Programm mit Ritterspielen.

c  Hotel Bergfrieden
Wellnesshotel nur für Erwachsene, Massage und Yoga inklusive.

d  Campingplatz Waldsee
Stellplätze für Wohnmobile, Strom und Wasser, ganzjährig geöffnet.

e  Pension Stadtmitte
Günstige Einzelzimmer für Geschäftsreisende, Frühstück ab 6 Uhr.

f  Bauernhofurlaub Familie Huber
Kinder helfen im Stall, Ponyreiten inklusive. Nur in den Ferien.

g  Berghütte Gipfelglück
Übernachtung im Schlafsaal, nur für Wanderer mit Reservierung.

h  Hausboot Havel
Boot mieten ohne Führerschein, für bis zu sechs Personen.

i  Schlosshotel
Hochzeiten und Feiern mit bis zu 150 Gästen, eigene Kapelle.

j  Seniorenreisen Sonnenschein
Betreute Reisen mit Arzt an Bord, Busreisen in ganz Europa.""",
  ("Ihre Kollegin muss oft beruflich in die Stadt und sucht ein günstiges Zimmer.","e"),
  [("Ihre Großeltern möchten verreisen, aber nur mit medizinischer Begleitung.","j","Viajes con médico a bordo."),
   ("Sie wollen mit Ihrem Hund eine Woche am See verbringen.","a","Admite mascotas, mínimo una semana."),
   ("Eine Lehrerin plant mit ihrer Klasse einen Ausflug mit Übernachtung.","b","Viajes escolares."),
   ("Freunde möchten mit ihrem Wohnmobil im Winter Urlaub machen.","d","Camping abierto todo el año."),
   ("Sie möchten mit fünf Freunden auf dem Wasser Urlaub machen.","h","Casa flotante hasta seis personas."),
   ("Ihr Bruder möchte im Schloss heiraten.","i","Bodas con capilla."),
   ("Sie möchten mit Ihren Kindern (3 und 6) ein ruhiges Wellnesswochenende machen.","0","El hotel wellness es solo para adultos. 0.")]),
 (("In einem Forum lesen Sie Meinungen zum Thema „Sollten Schulen Uniformen einführen?“","für Schuluniformen"),
  ("Maria, 42","In der Klasse meiner Tochter gibt es einen richtigen Wettbewerb um teure Markenkleidung. Mit einer Uniform wäre dieses Problem gelöst.",True),
  [("Lukas, 15","Ich will selbst entscheiden, was ich anziehe. Kleidung ist ein Teil meiner Persönlichkeit.",False,"Nein."),
   ("Herr Schulz, 58, Schulleiter","Wir haben vor drei Jahren einheitliche T-Shirts eingeführt. Seitdem fühlen sich die Schüler mehr als Gemeinschaft. Ich kann das nur empfehlen.",True,"Ja."),
   ("Sabrina, 36","Eine Uniform kostet auch Geld, und Kinder wachsen schnell. Für Familien mit wenig Geld wäre das eine zusätzliche Belastung.",False,"Nein."),
   ("Kim, 17","Ehrlich gesagt fände ich es praktisch. Morgens nicht überlegen müssen, was man anzieht – das spart Zeit und Nerven.",True,"Ja."),
   ("Dr. Anna Hoffmann, Psychologin","Mobbing wegen Kleidung verschwindet nicht durch Uniformen, es verlagert sich nur auf Schuhe, Handys oder Frisuren.",False,"Nein."),
   ("Thomas, 49","Ich war auf einer Schule in England und hatte eine Uniform. Das war für mich nie ein Problem, im Gegenteil: Wir waren stolz darauf.",True,"Ja."),
   ("Jana, 14","Bei uns gibt es keine Uniform, aber ich finde es auch so okay. Ich sehe keinen Grund, etwas zu ändern.",False,"Nein.")]),
 (("Regeln für die Nutzung · Gemeinschaftsraum Wohnanlage Lindenstraße","""1. Reservierung
Der Gemeinschaftsraum kann von allen Mietern für private Feiern reserviert werden. Die Reservierung erfolgt über die Liste beim Hausmeister, höchstens drei Monate im Voraus.

2. Kosten
Die Nutzung ist kostenlos. Es wird jedoch eine Kaution von 100 € verlangt, die nach der Kontrolle des Raums zurückgezahlt wird.

3. Zeiten
Feiern müssen um 22 Uhr enden. Am Freitag und Samstag ist eine Verlängerung bis 24 Uhr möglich, wenn die Fenster geschlossen bleiben.

4. Reinigung
Der Raum ist bis 12 Uhr am folgenden Tag gereinigt zu übergeben. Putzmittel stehen im Schrank zur Verfügung.

5. Musik
Musik ist nur in Zimmerlautstärke erlaubt. Die Nutzung einer Musikanlage ist nicht gestattet.""","Sie möchten in Ihrer Wohnanlage eine Feier machen."),
  [("Sie möchten den Raum für eine Feier in fünf Monaten reservieren. Das …",["ist noch nicht möglich.","ist sofort möglich.","kostet 100 €."],"Máximo tres meses antes."),
   ("Die Kaution …",["bekommen Sie zurück, wenn alles in Ordnung ist.","ist die Miete für den Raum.","müssen Sie nicht bezahlen."],"Se devuelve tras revisar la sala."),
   ("Sie feiern an einem Samstag. Sie können …",["bis Mitternacht feiern, wenn die Fenster zu bleiben.","bis 22 Uhr feiern.","so lange feiern, wie Sie möchten."],"Viernes y sábado hasta las 24 h con ventanas cerradas."),
   ("Sie möchten einen DJ mit Musikanlage. Das …",["ist nicht erlaubt.","ist bis 22 Uhr erlaubt.","müssen Sie beim Hausmeister anmelden."],"Equipos de música no permitidos.")])),
]
B1_LESEN+=[
B1(13,("""Liebe Leserinnen und Leser,

ich muss euch heute etwas gestehen: Ich war jahrelang süchtig nach Online-Shopping. Fast jeden Abend habe ich auf dem Sofa gesessen und mich durch Online-Shops geklickt. Kleidung, Deko, Küchengeräte – vieles davon habe ich nie benutzt, manches nicht einmal ausgepackt. Erst als ich am Ende eines Monats mein Konto überzogen hatte, ist mir klar geworden, dass es so nicht weitergehen kann.

Ich habe mir deshalb eine Regel gemacht: Ein Jahr lang kaufe ich nichts, was ich nicht wirklich brauche. Lebensmittel, Medikamente und notwendige Reparaturen sind natürlich erlaubt. Für alles andere gilt: 30 Tage warten. Wenn ich es nach einem Monat immer noch haben möchte, darf ich es kaufen.

Das Ergebnis hat mich selbst überrascht. Von den 23 Dingen, die ich mir in den ersten sechs Monaten notiert hatte, wollte ich nach 30 Tagen nur noch vier haben. Bei allen anderen hatte ich schon vergessen, warum ich sie so dringend wollte.

Am schwersten war es in den ersten Wochen, wenn ich gestresst von der Arbeit kam. Statt zu shoppen, gehe ich jetzt spazieren oder rufe eine Freundin an. Außerdem habe ich alle Newsletter von Online-Shops abbestellt und die Apps vom Handy gelöscht.

In sechs Monaten habe ich über 1.500 Euro gespart. Einen Teil davon habe ich für einen Kurs ausgegeben, auf den ich schon lange Lust hatte: Töpfern. Und das macht mich glücklicher als jedes neue Kleid.

Eure Stefanie""",
 ("Stefanie hat viel im Internet eingekauft.",True),
 [("Stefanie hat alle Sachen, die sie gekauft hat, benutzt.",False,"Muchas nunca las usó."),
  ("Stefanie hat gemerkt, dass sie ein Problem hat, als sie kein Geld mehr auf dem Konto hatte.",True,"Se quedó en descubierto."),
  ("Während des Jahres kauft Stefanie überhaupt nichts.",False,"Alimentos, medicinas y lo necesario sí."),
  ("Die meisten Dinge auf ihrer Liste wollte Stefanie nach einem Monat nicht mehr.",True,"Solo 4 de 23."),
  ("Am Anfang war es leicht für Stefanie, nichts zu kaufen.",False,"Lo más difícil fueron las primeras semanas."),
  ("Mit dem gesparten Geld hat Stefanie neue Kleider gekauft.",False,"Un curso de cerámica.")]),
 (("Ärzte auf dem Land fehlen","""In vielen ländlichen Regionen Deutschlands wird es immer schwieriger, einen Hausarzt zu finden. Nach Angaben der Kassenärztlichen Vereinigung sind derzeit über 5.000 Hausarztpraxen unbesetzt, die meisten davon auf dem Land. Viele Ärzte gehen in den nächsten Jahren in Rente, und junge Mediziner bleiben lieber in der Stadt.

Um das zu ändern, haben mehrere Bundesländer eine sogenannte Landarztquote eingeführt. Ein Teil der Medizinstudienplätze wird an Bewerber vergeben, die sich verpflichten, nach dem Studium mindestens zehn Jahre auf dem Land zu arbeiten. Dafür brauchen sie keine Spitzennoten im Abitur.

Einige Gemeinden versuchen es mit eigenen Ideen: Sie bauen Praxen und vermieten sie günstig, oder sie helfen den Partnern der Ärzte bei der Jobsuche. Ob das reicht, ist unklar. Experten fordern außerdem mehr Telemedizin, damit Patienten nicht für jede Kleinigkeit weit fahren müssen.""",
  [("Viele Praxen auf dem Land sind leer, weil …",["junge Ärzte lieber in der Stadt arbeiten.","es zu viele Ärzte gibt.","die Patienten in die Stadt fahren."],"Los jóvenes prefieren la ciudad y muchos se jubilan."),
   ("Bei der Landarztquote …",["müssen Studierende später auf dem Land arbeiten.","bekommen Landärzte mehr Geld.","müssen Bewerber sehr gute Noten haben."],"Se comprometen a 10 años en zona rural; no necesitan notas altas."),
   ("Manche Gemeinden …",["unterstützen auch die Familien der Ärzte.","bezahlen das Studium.","haben schon genug Ärzte."],"Ayudan a la pareja a encontrar trabajo.")]),
 ("Kino im Altersheim","""Einmal im Monat verwandelt sich der Speisesaal des Seniorenheims „Haus Abendsonne“ in Freiburg in einen Kinosaal. Dann werden die Tische zur Seite geschoben, eine große Leinwand aufgebaut und Popcorn verteilt. Gezeigt werden meistens alte Filme aus den 1950er- und 1960er-Jahren, die die Bewohner aus ihrer Jugend kennen.

Organisiert wird das Kino von einer Gruppe Studierender der Universität Freiburg. Die Idee entstand, als einer von ihnen seine Großmutter im Heim besuchte und merkte, wie wenig Abwechslung es dort gab.

Für viele Bewohner ist der Kinoabend der Höhepunkt des Monats. Manche singen bei bekannten Liedern mit, andere erzählen nach dem Film, wo sie ihn zum ersten Mal gesehen haben. Die Studierenden wollen das Projekt jetzt auf weitere Heime ausweiten, suchen dafür aber noch Unterstützer, die Technik spenden.""",
  [("Im Seniorenheim werden …",["vor allem Filme gezeigt, die die Bewohner von früher kennen.","nur neue Filme gezeigt.","jede Woche Filme gezeigt."],"Películas de los 50 y 60, una vez al mes."),
   ("Die Idee hatte …",["ein Student, dessen Großmutter dort wohnt.","die Leiterin des Heims.","eine Bewohnerin."],"Visitaba a su abuela."),
   ("Die Studierenden brauchen …",["Hilfe, um mehr Heime zu besuchen.","mehr Popcorn.","neue Filme."],"Buscan quien done equipos técnicos.")])),
 ("""a  Ferienkurs Programmieren
Für Kinder von 9 bis 13 Jahren: eigene Spiele programmieren, eine Woche in den Sommerferien.

b  Elternberatung
Hilfe bei Problemen in der Pubertät, kostenlos und vertraulich.

c  Fahrradwerkstatt für Kinder
Kinder lernen, ihr Fahrrad selbst zu reparieren. Samstags.

d  Schwimmverein
Seepferdchen-Kurse für Kinder ab 5 Jahren. Warteliste!

e  Musikschule
Instrumentenkarussell: Kinder ab 6 probieren in einem Jahr vier Instrumente aus.

f  Theaterwerkstatt
Für Jugendliche ab 14: Wir schreiben und spielen unser eigenes Stück.

g  Kindergeburtstag im Museum
Rätseltour durch das Naturkundemuseum mit Dinosauriern, für 6- bis 10-Jährige.

h  Nachhilfe Mathe
Einzelunterricht für Oberstufenschüler, Prüfungsvorbereitung.

i  Kinderkochschule
Kochen für Kinder ab 8, gesund und lecker, Mittwochnachmittag.

j  Waldjugend
Natur entdecken mit Förster: Tiere beobachten, Bäume pflanzen, ab 10 Jahren.""",
  ("Ihr Neffe (11) spielt gern Computerspiele und möchte selbst eins machen.","a"),
  [("Ihre Tochter (15) möchte auf der Bühne stehen.","f","Teatro juvenil desde 14."),
   ("Ihr Sohn (7) liebt Dinosaurier und hat bald Geburtstag.","g","Cumpleaños en el museo con dinosaurios."),
   ("Ihre Freundin hat Probleme mit ihrem 14-jährigen Sohn und braucht Rat.","b","Asesoramiento para padres."),
   ("Ihr Kind (6) weiß noch nicht, welches Instrument es lernen möchte.","e","Prueba cuatro instrumentos."),
   ("Ihr Sohn (12) interessiert sich für Tiere und ist gern draußen.","j","Naturaleza con un guardabosques."),
   ("Ihre Tochter (9) möchte lernen, wie man Gemüse zubereitet.","i","Escuela de cocina infantil."),
   ("Ihr Sohn (4) soll schwimmen lernen.","0","El curso es desde los 5. 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte das Rauchen in der Öffentlichkeit ganz verboten werden?“","für ein Rauchverbot im öffentlichen Raum"),
  ("Birgit, 45","Ich habe Asthma, und an jeder Bushaltestelle steht jemand mit einer Zigarette. Ein Verbot würde vielen Menschen wie mir helfen.",True),
  [("Klaus, 61","Ich rauche seit 40 Jahren und störe niemanden, wenn ich draußen rauche. Irgendwann muss auch mal Schluss mit den Verboten sein.",False,"Nein."),
   ("Mia, 23","Ich bin Nichtraucherin, aber ein komplettes Verbot geht mir zu weit. Auf Spielplätzen und an Haltestellen – ja. Im Park – nein.",False,"No a un veto total: Nein."),
   ("Dr. Jens Albrecht, Lungenarzt","Auch Rauch im Freien schadet, vor allem Kindern. Jedes Verbot, das Menschen vom Rauchen abhält, rettet Leben.",True,"Ja."),
   ("Peter, 37","Raucher zahlen hohe Steuern. Man kann sie nicht immer weiter an den Rand drängen.",False,"Nein."),
   ("Sandra, 52","Ich habe selbst lange geraucht und erst aufgehört, als es fast überall verboten war. Verbote helfen also wirklich – ich bin dafür.",True,"Ja."),
   ("Leon, 19","Ich sehe überall Zigarettenkippen auf dem Boden. Wenn man nicht mehr draußen rauchen darf, wären die Städte endlich sauberer.",True,"Ja."),
   ("Angelika, 68","Wer will das denn kontrollieren? Die Polizei hat Wichtigeres zu tun. Ein Gesetz, das niemand durchsetzt, ist sinnlos.",False,"Nein.")]),
 (("Garantiebedingungen · Fahrradhaus Speiche","""1. Dauer
Auf alle neuen Fahrräder geben wir zwei Jahre Garantie ab dem Kaufdatum. Für Akkus von E-Bikes gilt eine Garantie von einem Jahr.

2. Voraussetzungen
Die Garantie gilt nur, wenn das Fahrrad nach 300 Kilometern oder spätestens drei Monaten zur kostenlosen ersten Inspektion in unser Geschäft gebracht wird.

3. Ausschlüsse
Nicht von der Garantie erfasst sind Verschleißteile wie Reifen, Bremsbeläge und Ketten sowie Schäden durch Unfälle oder falsche Benutzung.

4. Ablauf
Im Garantiefall bringen Sie das Fahrrad mit dem Kassenbon in unser Geschäft. Die Reparatur erfolgt in der Regel innerhalb von fünf Werktagen. Auf Wunsch stellen wir Ihnen in dieser Zeit ein Leihfahrrad zur Verfügung.

5. Abholservice
Gegen eine Gebühr von 20 € holen wir Ihr Fahrrad im Stadtgebiet bei Ihnen zu Hause ab.""","Sie haben ein neues E-Bike gekauft."),
  [("Der Akku Ihres E-Bikes geht nach 18 Monaten kaputt. Die Garantie …",["gilt nicht mehr.","gilt noch.","gilt nur mit Inspektion."],"Batería: un año."),
   ("Damit Sie Garantie haben, müssen Sie …",["das Fahrrad nach einiger Zeit kontrollieren lassen.","das Fahrrad jedes Jahr zur Inspektion bringen.","für die Inspektion bezahlen."],"Primera revisión gratuita a los 300 km o tres meses."),
   ("Ihre Bremsbeläge sind nach einem Jahr abgefahren. Sie …",["müssen die Reparatur selbst bezahlen.","bekommen neue Bremsbeläge gratis.","bekommen ein neues Fahrrad."],"Piezas de desgaste excluidas."),
   ("Während der Reparatur …",["können Sie ein anderes Fahrrad bekommen.","müssen Sie zu Fuß gehen.","müssen Sie 20 € bezahlen."],"Bici de préstamo si se pide. Los 20 € son la recogida.")])),
]
