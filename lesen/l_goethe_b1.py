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

Die meisten Firmen sind zufrieden. In drei von vier Unternehmen blieb die Produktivität gleich, in einigen stieg sie sogar leicht. Die Mitarbeitenden gaben an, sich besser erholt zu fühlen und seltener krank zu sein. Allerdings berichteten vor allem Beschäftigte mit Kundenkontakt, dass sie an den vier Arbeitstagen stärker unter Druck standen. Viele nutzten den freien Tag für Sport, Arzttermine oder die Familie. Eine Mitarbeiterin erzählte, sie habe zum ersten Mal seit Jahren wieder ein ganzes Buch gelesen.

Nicht alle Teilnehmer wollen das Modell behalten. Eine Bäckerei-Kette aus Hessen kehrte zur Fünftagewoche zurück, weil sie die Öffnungszeiten der Filialen nicht mit weniger Personal abdecken konnte. Die Forscher betonen deshalb, dass die Viertagewoche nicht für jede Branche geeignet sei. Besonders gut funktioniere sie in Büros, in denen die Arbeit gut planbar ist. Wer dagegen Kunden bedient oder Kranke pflegt, kann seine Aufgaben nicht einfach auf einen anderen Tag legen. In einem Jahr wollen die Forscher noch einmal nachfragen, wie es den Firmen geht.""",
  [("Bei der Studie …",["haben Firmen ein halbes Jahr lang die Viertagewoche getestet.","haben Mitarbeitende weniger Geld bekommen.","hat die Universität Münster vier Tage pro Woche geschlossen."],"Seis meses, 45 empresas, con el mismo sueldo."),
   ("Die Mitarbeitenden …",["waren nach eigenen Angaben seltener krank.","haben in allen Firmen mehr geschafft.","hatten an den Arbeitstagen weniger Stress."],"Dicen estar más descansados y enfermar menos. El aumento de productividad fue solo en algunas; el estrés subió en los de trato con clientes."),
   ("Die Bäckerei-Kette …",["konnte mit dem neuen Modell nicht genug Personal in den Läden haben.","möchte die Viertagewoche weiter behalten.","war das erfolgreichste Unternehmen der Studie."],"No podía cubrir el horario de las tiendas con menos personal.")]),
 ("Leihen statt kaufen – auch für Kinder","""Kinder wachsen schnell, und ihre Kleidung passt oft schon nach wenigen Monaten nicht mehr. Ein junges Unternehmen aus Freiburg bietet deshalb ein Abo für Kinderkleidung an: Eltern bezahlen eine monatliche Gebühr und bekommen ein Paket mit zehn bis fünfzehn Kleidungsstücken in der passenden Größe. Ist das Kind herausgewachsen, schicken sie die Sachen zurück und bekommen die nächste Größe. Die Idee hatte Svenja Lohr, als sie nach der Geburt ihres Sohnes drei Kisten mit fast neuen Hosen und Pullovern im Keller stehen hatte, die ihm längst zu klein waren.

Die Kleidung ist aus Bio-Baumwolle und wird nach jeder Rückgabe professionell gereinigt und kontrolliert. Kleine Flecken sind kein Problem, nur stark beschädigte Stücke müssen bezahlt werden. Nach durchschnittlich vier Familien wird ein Teil aussortiert und zu Putzlappen verarbeitet. Wer ein Lieblingsstück gefunden hat und es gar nicht mehr hergeben möchte, kann es auch behalten und zu einem günstigen Preis kaufen. Das passiert vor allem bei Pullovern mit Tieren.

Billig ist das Modell nicht: Das kleinste Paket kostet 29 Euro im Monat. Gründerin Svenja Lohr rechnet aber vor, dass Familien am Ende trotzdem sparen, weil sie viel weniger neu kaufen. Bisher haben 3.000 Familien ein Abo abgeschlossen. Als Nächstes will die Firma auch Spielzeug verleihen.""",
  [("Die Firma …",["verleiht Kleidung, bis das Kind eine andere Größe braucht.","verkauft gebrauchte Kinderkleidung in eigenen Läden in ganz Deutschland.","näht Kinderkleidung nach Maß."],"Suscripción: cuando ya no vale la talla, se devuelve y llega la siguiente."),
   ("Wenn ein Kleidungsstück einen kleinen Fleck hat, …",["müssen die Eltern nichts bezahlen.","wird es sofort aussortiert.","müssen die Eltern es selbst waschen."],"Las manchas pequeñas no son problema; solo se pagan las piezas muy dañadas."),
   ("Nach Meinung von Frau Lohr …",["geben Familien mit dem Abo insgesamt weniger Geld aus.","ist das Abo für die meisten Familien mit mehreren Kindern viel zu teuer.","sollten Familien lieber Spielzeug leihen."],"«dass Familien am Ende trotzdem sparen». Que es caro lo admite el texto, pero no es su conclusión.")])),
 ("""a  Volkshochschule Mitte
Bewerbungstraining: Lebenslauf, Anschreiben, Vorstellungsgespräch. Drei Samstage, 9–13 Uhr. Am letzten Termin üben wir mit einer Personalchefin aus einem großen Betrieb. Bitte bringen Sie Ihre Unterlagen mit.

b  Gitarrenschule Saitenwind
Einzelunterricht für Erwachsene, auch für Wiedereinsteiger. Termine nach Absprache, auch abends. Ob Pop, Rock oder Klassik, das bestimmen Sie. Unser Studio liegt direkt an der Haltestelle Rathaus.

c  Familienbildungsstätte
Geburtsvorbereitung für Paare, sechs Abende, Kosten übernimmt die Krankenkasse. Eine erfahrene Hebamme beantwortet Ihre Fragen und zeigt Übungen zum Atmen. Bequeme Kleidung und warme Socken mitbringen.

d  Sprachtandem.de
Kostenlose Plattform: Finden Sie Muttersprachler, mit denen Sie sich zum Sprechen treffen. Sie helfen einer Person bei Ihrer Sprache, und sie hilft Ihnen bei ihrer. Über vierzig Sprachen sind möglich.

e  Seniorenbüro
Wir suchen Ehrenamtliche, die älteren Menschen vorlesen oder mit ihnen spazieren gehen. Zwei Stunden pro Woche genügen. Vor dem ersten Besuch laden wir Sie zu einem Gespräch bei Kaffee ein.

f  Schwimmschule Delfin
Kraulkurs für Erwachsene, die schon schwimmen können und ihre Technik verbessern wollen. Sonntags 8 Uhr. Eine Trainerin filmt Sie unter Wasser und zeigt Ihnen, was Sie besser machen können. Bitte eine Schwimmbrille mitbringen.

g  Stadtwerke
Energieberatung zu Hause: Wir zeigen Ihnen, wie Sie Strom und Heizkosten sparen. 20 €. Unser Berater schaut sich Fenster, Heizung und Geräte an. Sie bekommen danach einen kurzen Bericht mit Tipps.

h  Repair-Café Ost
Jeden 1. Samstag: Wir reparieren mit Ihnen kaputte Elektrogeräte, Fahrräder und Kleidung – kostenlos. Dazu gibt es Kaffee und Kuchen gegen eine Spende. Wer selbst gut reparieren kann, darf gern mitmachen.

i  Fotostudio Blende
Professionelle Bewerbungsfotos, auch kurzfristig, Mo–Sa. Wir beraten Sie auch bei Kleidung und Frisur. Die Bilder können Sie nach einer Stunde mitnehmen.

j  Fahrradschule Kettenblatt
Radfahren lernen für Erwachsene, die es als Kind nie gelernt haben. Kleine Gruppen. Wir üben auf einem ruhigen Platz ohne Verkehr. Räder und Helme bekommen Sie von uns.""",
  ("Ihre Kollegin möchte endlich Fahrrad fahren lernen.","j"),
  [("Ein Freund hat lange keine Bewerbung mehr geschrieben und möchte sich gut vorbereiten.","a","Entrenamiento para solicitudes: CV, carta y entrevista. La i solo hace fotos."),
   ("Ihre Schwester ist schwanger und möchte sich mit ihrem Partner auf die Geburt vorbereiten.","c","Preparación al parto para parejas."),
   ("Ihr Nachbar hat früher Gitarre gespielt und möchte wieder anfangen, kann aber nur nach der Arbeit.","b","Clases individuales, también para quien retoma, por la tarde."),
   ("Sie möchten Ihr Spanisch verbessern, ohne Geld für einen Kurs auszugeben.","d","Tándem gratuito."),
   ("Ihr Toaster funktioniert nicht mehr, und Sie möchten ihn nicht wegwerfen.","h","Repair-Café, gratis."),
   ("Ihre Heizkosten waren im letzten Winter sehr hoch.","g","Asesoramiento energético a domicilio."),
   ("Ihre Mutter (68) möchte schwimmen lernen.","0","La f es para quien ya sabe nadar. No hay anuncio: 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zu einem Artikel über Haustiere in Mietwohnungen.","dafür, dass Vermieter Haustiere verbieten dürfen"),
  ("Ralf, 58","Ich vermiete zwei Wohnungen. Nach einem Mieter mit drei Katzen musste ich den ganzen Boden erneuern lassen. Ich muss als Vermieter selbst entscheiden können, wer bei mir wohnt – mit oder ohne Tier. Das hat mich damals fast viertausend Euro gekostet. Vorher war ich in dieser Frage viel großzügiger, das können Sie mir glauben.",True),
  [("Jana, 29","Für viele Menschen, die allein leben, ist ein Hund wie ein Familienmitglied. Es kann nicht sein, dass ein Vermieter darüber bestimmt, ob man ein Tier haben darf oder nicht. Mein eigener Hund hat mir nach meiner Scheidung sehr geholfen. Wegen ihm bin ich jeden Morgen aufgestanden und habe im Park sogar neue Freunde gefunden.",False,"Que el arrendador no decida eso: Nein."),
   ("Dieter Krohn, 63","Ein kleiner Hamster oder ein Vogel stört niemanden, das sollte immer erlaubt sein. Aber bei großen Hunden in einer kleinen Stadtwohnung muss der Vermieter Nein sagen dürfen. Da geht es auch um die Nachbarn. In unserem Haus hat eine Familie einen Hund, der fast so groß ist wie ein Pony. Im Aufzug passt neben ihm niemand mehr hinein, das ist doch kein Zustand.",True,"Distingue, pero en perros grandes el arrendador debe poder decir que no: Ja."),
   ("Selin, 34","Ich habe zwei Jahre nach einer Wohnung gesucht, in der mein Hund erlaubt ist. Das war ein Albtraum. Solche Verbote sollten gesetzlich verboten werden. Sobald ich am Telefon gesagt habe, dass ich einen Hund habe, war das Gespräch oft schon zu Ende. Dabei ist Bruno zwölf Jahre alt und schläft fast den ganzen Tag.",False,"Quiere prohibir esas prohibiciones: Nein."),
   ("Markus, 45","Ich verstehe beide Seiten. Am Ende ist es aber das Eigentum des Vermieters, und wer sich ein Tier wünscht, muss eben eine andere Wohnung suchen. Wenn ich jemandem mein Auto leihe, darf ich ja auch sagen, dass darin nicht geraucht wird. Das finden alle normal, warum also nicht bei einer Wohnung?",True,"«es ist das Eigentum des Vermieters»: Ja."),
   ("Gisela Brandt, 71","Seit mein Mann gestorben ist, ist meine Katze meine einzige Gesellschaft. Mein Vermieter wollte sie erst nicht erlauben – zum Glück hat er sich überzeugen lassen. Kein Mensch sollte so etwas entscheiden dürfen. Sie schläft auf dem Sessel, in dem er früher gesessen hat. Manche Leute lachen darüber, aber für mich ist es ein Trost, wenn abends jemand da ist.",False,"Nein: nadie debería poder decidirlo."),
   ("Tobias, 22","Mieter mit Tieren sollten einfach eine höhere Kaution zahlen. Dann sind mögliche Schäden abgedeckt, und ein generelles Verbot ist nicht nötig. Wer nichts kaputt macht, bekommt beim Auszug sein Geld zurück. Meine Freundin hat genau so einen Vertrag, und in fünf Jahren gab es nicht ein einziges Problem.",False,"Propone una fianza mayor en lugar de prohibir: Nein."),
   ("Heike, 50","Ich wohne in einem Haus mit zwölf Parteien. Seit nebenan ein Hund wohnt, der den ganzen Tag bellt, kann ich im Homeoffice kaum arbeiten. Der Vermieter muss die anderen Mieter schützen können. Ich habe schon dreimal freundlich mit den Besitzern gesprochen. Sie sind tagsüber bei der Arbeit und merken gar nicht, wie laut es ist. Irgendwann hilft eben nur noch ein Nein.",True,"Ja: el arrendador debe poder proteger al resto.")]),
 (("Teilnahmebedingungen · Sommerkurse Musikschule Klangraum","""1. Anmeldung
Die Anmeldung erfolgt schriftlich über das Formular auf unserer Internetseite. Sie ist erst gültig, wenn die Kursgebühr auf unserem Konto eingegangen ist. Danach erhalten Sie innerhalb von drei Tagen eine Bestätigung per E-Mail. Für Teilnehmende unter 18 Jahren meldet sich bitte ein Elternteil an.

2. Kursgebühren und Ermäßigung
Ein einwöchiger Kurs kostet 180 €. Schüler, Studierende und Inhaber des Stadtpasses erhalten 20 % Ermäßigung. Ein entsprechender Nachweis ist bei der Anmeldung beizufügen. Geschwister, die gleichzeitig teilnehmen, zahlen zusammen nur einmal den vollen Preis, für jedes weitere Kind 50 %. Das Mittagessen ist nicht im Preis enthalten, kann aber in unserer Cafeteria gekauft werden.

3. Rücktritt
Bei Abmeldung bis vier Wochen vor Kursbeginn erstatten wir die Gebühr abzüglich 20 € Bearbeitungsgebühr. Danach ist keine Erstattung mehr möglich, es sei denn, Sie finden selbst eine Ersatzperson. Die Abmeldung muss schriftlich bei uns eingehen; ein Anruf genügt nicht. Bei Krankheit gelten dieselben Regeln.

4. Instrumente
Eigene Instrumente sind mitzubringen. Klaviere und Schlagzeuge stehen in den Übungsräumen zur Verfügung. Für die übrigen Instrumente ist eine Leihe gegen Gebühr möglich, solange der Vorrat reicht. Bitte geben Sie deshalb schon im Formular an, wenn Sie ein Instrument leihen möchten. Für Schäden, die während der Woche entstehen, sind die Teilnehmenden selbst verantwortlich.

5. Ausfall von Kursen
Findet ein Kurs wegen zu geringer Teilnehmerzahl nicht statt, wird die volle Gebühr zurückgezahlt. Wir informieren Sie darüber spätestens zehn Tage vor dem geplanten Beginn. Auf Wunsch können Sie auch in einen anderen Kurs wechseln, wenn dort noch Plätze frei sind.""","Sie möchten Ihre Kinder für einen Sommerkurs anmelden."),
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
 (("Stadt plant Gebühr für Lieferdienste","""Weil immer mehr Lieferwagen in zweiter Reihe parken und so den Verkehr blockieren, will die Stadt Köln ab dem kommenden Jahr eine Gebühr für Paketdienste einführen. Wer in der Innenstadt Pakete ausliefert, soll künftig pro Fahrzeug und Tag fünf Euro bezahlen. Fahrzeuge mit Elektromotor und Lastenräder sind davon ausgenommen. Vor allem am Vormittag stehen in den engen Straßen oft mehrere Fahrzeuge hintereinander, und Busse kommen nicht mehr vorbei. Auch für Radfahrer ist die Situation gefährlich.

Mit dem Geld will die Stadt sogenannte Mikro-Depots finanzieren: kleine Lager am Rand der Innenstadt, von denen aus die Pakete mit Lastenrädern weitergebracht werden. In Teilen der Südstadt wird das seit einem Jahr getestet, mit guten Ergebnissen. Anwohner berichten, dass es dort ruhiger geworden ist. Ein Fahrer erzählt, er sei mit dem Rad sogar schneller, weil er nicht mehr lange nach einem Platz zum Halten suchen müsse.

Die Paketdienste kritisieren den Plan. Die zusätzlichen Kosten würden am Ende die Kunden bezahlen, warnt ein Sprecher des Branchenverbands. Außerdem gebe es noch gar nicht genug Lastenräder und Fahrer. Die Stadt will die Pläne im März im Stadtrat diskutieren.""",
  [("Die Gebühr soll eingeführt werden, weil …",["Lieferwagen den Verkehr behindern.","die Stadt neue Lieferwagen kaufen will.","zu viele Menschen online bestellen."],"Aparcan en doble fila y bloquean el tráfico."),
   ("Keine Gebühr bezahlen sollen …",["Elektrofahrzeuge.","alle Paketdienste in der Südstadt.","Lieferwagen, die nur einmal am Tag kommen."],"Vehículos eléctricos y bicis de carga están exentos."),
   ("Die Paketdienste befürchten, dass …",["die Kunden mehr bezahlen müssen.","die Mikro-Depots zu klein sind.","der Stadtrat den Plan ablehnt."],"«Die zusätzlichen Kosten würden am Ende die Kunden bezahlen».")]),
 ("Wenn Opa wieder zur Schule geht","""An der Gesamtschule Ost in Kassel sitzen seit diesem Schuljahr regelmäßig auch Rentnerinnen und Rentner im Klassenzimmer. Sie sind keine Lehrer, sondern sogenannte „Zeitzeugen“: Menschen, die von ihrem Leben erzählen, zum Beispiel von der Zeit der deutschen Teilung oder von ihrer Arbeit in Berufen, die es heute kaum noch gibt. Eine ehemalige Telefonistin bringt zum Beispiel ihr altes Telefon mit, und ein früherer Bergmann zeigt den Helm, den er dreißig Jahre lang getragen hat.

Die Idee stammt von einem Geschichtslehrer, der feststellte, dass seine Schüler zwar viele Jahreszahlen kannten, sich aber kaum vorstellen konnten, wie das Leben damals wirklich war. Inzwischen gehören 15 Senioren zum Projekt. Sie bereiten ihre Besuche gemeinsam mit den Lehrkräften vor, damit sie zum Unterrichtsstoff passen.

Die Schüler sind begeistert, berichtet die Schulleitung. Besonders beliebt seien die Fragestunden, in denen die Jugendlichen alles fragen dürfen. Auch für die Älteren lohne sich das Projekt: Viele hätten erzählt, dass sie sich wieder gebraucht fühlen. Andere Schulen in der Region haben bereits Interesse angemeldet. Manche wollen wissen, wie man sich ohne Handy verabredet hat, andere fragen nach der ersten Liebe. Eine 82-Jährige bekam nach ihrem Besuch einen Brief, den die ganze Klasse unterschrieben hatte.""",
  [("Die Senioren kommen in die Schule, um …",["über ihre eigenen Erfahrungen zu sprechen.","als Lehrer zu arbeiten.","selbst etwas über Geschichte zu lernen."],"Son testigos que cuentan su vida."),
   ("Der Geschichtslehrer hatte die Idee, weil …",["die Schüler sich das Leben früher schlecht vorstellen konnten.","die Schüler bei einem Test fast keine wichtigen Jahreszahlen kannten.","es zu wenige Lehrer gab."],"Sabían fechas pero no imaginaban cómo era la vida."),
   ("Für die Senioren ist das Projekt wichtig, weil …",["sie das Gefühl haben, nützlich zu sein.","sie dafür bezahlt werden.","sie dadurch neue Freunde in anderen Schulen finden."],"«dass sie sich wieder gebraucht fühlen».")])),
 ("""a  Stadtbibliothek
Lesepaten gesucht: Lesen Sie einmal pro Woche mit Grundschulkindern. Keine Vorkenntnisse nötig. Sie sollten nur gern vorlesen und etwas Geduld haben. Die Treffen dauern eine Stunde und finden am Vormittag statt.

b  Theater am Markt
Statisten für das Sommerstück gesucht. Proben abends, Aufführungen im Juli. Keine Bezahlung, aber Freikarten. Erfahrung brauchen Sie nicht, nur Spaß am Spielen. Kostüme bekommen Sie von uns. Erstes Treffen am 3. März.

c  Laufclub Grün-Weiß
Lauftreff für Einsteiger: In 10 Wochen von 0 auf 5 Kilometer. Dienstags und donnerstags 18 Uhr. Unsere Trainer laufen mit und achten darauf, dass niemand zu schnell beginnt. Treffpunkt ist der Parkplatz am Stadtwald.

d  Pflegedienst Sonne
Aushilfen für Wochenenddienste gesucht, auch ohne Ausbildung. Führerschein erforderlich. Sie besuchen ältere Menschen, bringen das Essen und helfen im Haushalt. Wir bieten faire Bezahlung und ein nettes Team.

e  Möbelbörse
Wir holen gut erhaltene Möbel kostenlos bei Ihnen ab und geben sie an Familien mit wenig Geld weiter. Schicken Sie uns einfach ein paar Fotos. Kaputte Stücke können wir leider nicht annehmen.

f  Kochschule Würze
Kurs „Gesund essen mit Diabetes“: vier Abende mit Ernährungsberaterin. Sie lernen, wie man richtig einkauft und Zucker ersetzt. Alle Rezepte bekommen Sie zum Mitnehmen.

g  Nachhilfebörse
Studierende geben günstig Nachhilfe in allen Fächern, auch Prüfungsvorbereitung Abitur. Der Unterricht findet bei Ihnen zu Hause oder online statt. Den ersten Termin können Sie unverbindlich ausprobieren.

h  Kinderturnen TSV
Bewegung und Spiel für Kinder von 2 bis 4 Jahren mit einem Elternteil. Samstagvormittag. Wir klettern, rollen und singen zusammen. Turnschuhe sind nicht nötig, rutschfeste Socken reichen aus.

i  Hausmeisterservice Ernst
Kleinreparaturen, Gartenpflege, Winterdienst – auch für Privathaushalte. Wir kommen einmalig oder regelmäßig, ganz wie Sie wünschen. Den Preis nennen wir Ihnen vor der Arbeit.

j  Sprachschule Babel
Prüfungsvorbereitung Goethe-Zertifikat B2, Intensivkurs in den Sommerferien. Vier Wochen lang üben Sie täglich Lesen, Hören, Schreiben und Sprechen. Am Ende machen Sie einen Probetest.""",
  ("Ein Freund ist gerade umgezogen und hat einen alten Schrank, den er nicht mehr braucht.","e"),
  [("Ihr Vater hat Zucker und möchte lernen, was er essen darf.","f","Cocina saludable con diabetes."),
   ("Ihre Freundin möchte gern einmal auf der Bühne stehen, ohne Schauspielerin zu sein.","b","Figurantes para la obra de verano."),
   ("Ihr Neffe schreibt bald seine Abiturprüfungen und hat Probleme in Mathe.","g","Clases de refuerzo, también Abitur."),
   ("Ein Kollege hat nie Sport gemacht und möchte mit dem Joggen anfangen.","c","De 0 a 5 km en 10 semanas."),
   ("Ihre Nachbarin ist 75 und schafft die Gartenarbeit nicht mehr.","i","Servicio de mantenimiento, también jardín privado."),
   ("Ihr Sohn (3) soll sich mehr bewegen.","h","Gimnasia para 2–4 años con un adulto."),
   ("Eine Bekannte möchte am Wochenende etwas Geld verdienen, hat aber keinen Führerschein.","0","El servicio de cuidados exige carné. No hay anuncio: 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Supermärkte nachts geöffnet sein?“","dafür, dass Supermärkte auch nachts öffnen"),
  ("Lukas, 26","Ich arbeite oft bis spät in der Nacht. Wenn ich um elf nach Hause komme, ist alles zu. Ein Supermarkt, der rund um die Uhr offen ist, wäre für mich perfekt. Im Moment esse ich um diese Zeit entweder eine kalte Pizza oder gar nichts. Am Wochenende muss ich dann alles auf einmal einkaufen, und es ist furchtbar voll.",True),
  [("Brigitte, 61","Ich habe 30 Jahre im Einzelhandel gearbeitet. Wer soll denn nachts an der Kasse sitzen? Die Angestellten haben auch ein Recht auf ein normales Leben. Schon die Schicht bis 22 Uhr war hart, meine Kinder habe ich dann oft nur beim Frühstück gesehen. Meinen jungen Kolleginnen möchte ich so etwas nicht wünschen.",False,"Defiende a los empleados: Nein."),
   ("Ahmet, 34","In vielen Ländern ist das ganz normal, und niemand beschwert sich. Warum sollte es bei uns nicht funktionieren? Wer nicht nachts arbeiten will, muss es ja nicht. Als ich bei meinem Onkel in Istanbul war, haben wir um Mitternacht noch Tomaten und Käse geholt. Auf der Straße war es lebendig, und ich fand das richtig schön.",True,"Ja: en otros países es normal."),
   ("Claudia, 45","Ich verstehe die Idee, aber in unserer Straße gibt es schon genug Lärm. Lieferwagen um drei Uhr morgens brauche ich wirklich nicht. Schon jetzt werde ich jeden Morgen um sechs wach, wenn die ersten Kisten ausgeladen werden. Mehr Verkehr und laute Kunden vor meinem Schlafzimmer wären für mich zu viel.",False,"Le preocupa el ruido: Nein."),
   ("Jens, 39","Automatische Läden ohne Personal wären eine gute Lösung: Man bezahlt an der Kasse selbst, und niemand muss nachts arbeiten. So hätten alle etwas davon. In dem Dorf, in dem meine Eltern leben, gibt es so etwas schon. Man öffnet die Tür mit einer Karte, nimmt sich, was man braucht, und alles funktioniert ohne Probleme.",True,"A favor, con tiendas automáticas: Ja."),
   ("Paula, 19","Ehrlich gesagt kaufe ich nachts sowieso nicht ein. Aber ich finde, jeder sollte selbst entscheiden können, wann er einkauft. Also: warum nicht? Mein Mitbewohner zum Beispiel lernt am besten nachts und bekommt dann immer Hunger auf Joghurt. Er würde sich bestimmt freuen, und mich stört es überhaupt nicht.",True,"«warum nicht?»: Ja."),
   ("Werner, 70","Früher haben die Geschäfte am Samstag um 14 Uhr geschlossen, und wir sind trotzdem satt geworden. Man muss nicht alles jederzeit haben können. Meine Frau hat am Freitag einen Zettel geschrieben, und damit kamen wir gut durch das Wochenende. Wenn etwas gefehlt hat, haben wir eben bei den Nachbarn geklingelt.",False,"No hace falta tenerlo todo siempre: Nein."),
   ("Sabine, 52","Als Krankenschwester im Nachtdienst würde ich mich freuen, nach der Schicht noch frisches Brot kaufen zu können. Aber ich fürchte, dann müssen noch mehr Menschen nachts arbeiten – und das wünsche ich keinem. Ich weiß nämlich genau, wie sich das anfühlt: Man schläft schlecht, sieht seine Freunde kaum und feiert Geburtstage immer erst eine Woche später. Dann kaufe ich mein Brot lieber am Nachmittag.",False,"Le vendría bien, pero no lo quiere por los trabajadores: Nein.")]),
 (("Hausordnung · Studentenwohnheim Am Campus","""§ 1 Besuch
Besuch ist jederzeit willkommen. Übernachtungsgäste dürfen höchstens drei Nächte hintereinander bleiben und müssen vorher beim Hausmeister angemeldet werden. Bitte achten Sie darauf, dass Ihre Gäste die Regeln des Hauses kennen und ab 22 Uhr leise sind.

§ 2 Gemeinschaftsküche
Jede Etage hat eine gemeinsame Küche. Benutztes Geschirr ist sofort zu spülen. Lebensmittel im Kühlschrank müssen mit Namen und Datum beschriftet sein; nicht beschriftete Lebensmittel werden jeden Montag entsorgt. Am Wochenende putzt jeweils eine andere Wohngruppe den Raum gründlich. Der Plan dafür hängt an der Küchentür. Die Fenster sind nach dem Kochen kurz zu öffnen.

§ 3 Waschraum
Die Waschmaschinen im Erdgeschoss können täglich von 7 bis 22 Uhr benutzt werden. Bezahlt wird mit der Wohnheimkarte. Ein Waschgang kostet zwei Euro. Wäsche, die länger als einen Tag im Raum liegen bleibt, kommt in einen Korb beim Hausmeister und kann dort abgeholt werden.

§ 4 Fahrräder
Fahrräder dürfen nicht in den Zimmern oder Fluren abgestellt werden. Im Hof gibt es überdachte Fahrradständer. Abgemeldete oder nicht mehr genutzte Fahrräder werden einmal im Semester entfernt. Vorher hängt der Hausmeister einen Zettel an die Räder, damit die Besitzer noch zwei Wochen Zeit haben, sich zu melden.

§ 5 Auszug
Der Auszug muss mindestens zwei Monate vorher schriftlich mitgeteilt werden. Das Zimmer ist gereinigt und mit allen Möbeln zu übergeben. Die Kaution wird innerhalb von vier Wochen nach dem Auszug zurückgezahlt. Vor der Übergabe kontrolliert der Hausmeister mit Ihnen gemeinsam, ob etwas beschädigt ist. Kosten für Reparaturen werden von der Kaution abgezogen. Alle Schlüssel sind an diesem Tag zurückzugeben.""","Sie ziehen in ein Studentenwohnheim."),
  [("Ihr Bruder möchte Sie eine Woche besuchen und bei Ihnen schlafen. Das …",["geht nicht, weil Gäste maximal drei Nächte bleiben dürfen.","geht, wenn Sie ihn vorher beim Hausmeister anmelden und eine Gebühr bezahlen.","ist ohne Anmeldung erlaubt."],"Máximo tres noches seguidas."),
   ("Lebensmittel im Kühlschrank ohne Namen …",["werden am Montag weggeworfen.","darf jeder essen.","müssen am Montag aus dem Kühlschrank genommen werden."],"«werden jeden Montag entsorgt»."),
   ("Ihr Fahrrad können Sie …",["im Hof abstellen.","in Ihrem Zimmer abstellen.","im Flur abstellen."],"Bicicleteros cubiertos en el patio."),
   ("Sie möchten Ende Juli ausziehen. Sie müssen …",["spätestens Ende Mai Bescheid geben.","bis spätestens Ende Juni Bescheid geben.","die Möbel mitnehmen."],"Dos meses antes, por escrito. Los muebles se quedan.")])),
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
 (("Mehr Geld für Pflegekräfte – aber nicht genug","""Seit Januar verdienen Pflegekräfte in Altenheimen im Durchschnitt rund zehn Prozent mehr. Das ist das Ergebnis eines neuen Gesetzes, nach dem alle Heime ihre Beschäftigten nach Tarif bezahlen müssen. Für viele Pflegerinnen und Pfleger bedeutet das mehrere Hundert Euro mehr im Monat. „Am Monatsende bleibt jetzt endlich etwas übrig“, sagt eine Pflegerin aus Erfurt. Sie hat sich davon zum ersten Mal seit drei Jahren einen Urlaub am Meer geleistet.

Die Gewerkschaften begrüßen die Entwicklung, halten sie aber für nicht ausreichend. Das Hauptproblem sei nicht nur das Gehalt, sondern die Belastung: Zu wenige Kolleginnen und Kollegen müssten zu viele Bewohner versorgen. Viele junge Leute brächen ihre Ausbildung deshalb ab. In manchen Nächten sei eine einzige Person für mehr als vierzig Menschen zuständig. Für ein Gespräch oder einen Spaziergang bleibe da keine Zeit, und das mache viele traurig.

Für die Bewohner hat die Reform eine unangenehme Folge: Weil die Heime höhere Löhne zahlen, steigen auch die Kosten für einen Heimplatz. Viele Familien müssen jetzt deutlich mehr bezahlen. Die Regierung hat angekündigt, die Familien in Zukunft stärker zu unterstützen, hat aber noch keine konkreten Pläne vorgelegt.""",
  [("Pflegekräfte bekommen mehr Geld, weil …",["ein Gesetz das verlangt.","die Heime mehr Bewohner haben.","viele Pflegekräfte gestreikt haben."],"Una ley obliga a pagar según convenio."),
   ("Die Gewerkschaften meinen, dass …",["die Arbeit immer noch zu anstrengend ist.","die Pflegekräfte jetzt genug verdienen.","die Ausbildung zu lang ist."],"El problema principal es la carga de trabajo."),
   ("Für Familien von Heimbewohnern …",["wird ein Heimplatz teurer.","gibt es schon mehr Unterstützung vom Staat.","ändert sich nichts."],"Suben los costes; el apoyo del gobierno aún no tiene planes concretos.")]),
 ("Schulgarten statt Pausenhof","""Wo früher grauer Asphalt war, wachsen an der Grundschule Lindenberg heute Kartoffeln, Bohnen und Sonnenblumen. Vor zwei Jahren haben Eltern, Lehrer und Kinder gemeinsam einen Teil des Schulhofs aufgerissen und in einen Garten verwandelt. Das Geld dafür kam von einer Stiftung und aus einem Schulfest.

Jede Klasse hat ein eigenes Beet, um das sie sich kümmert. Im Unterricht wird der Garten ganz selbstverständlich genutzt: In Mathe werden Beete vermessen, in Sachkunde lernen die Kinder, welche Insekten für die Pflanzen wichtig sind. Was geerntet wird, kocht die Schulküche einmal pro Woche zu einem gemeinsamen Mittagessen. Am beliebtesten ist die Kartoffelsuppe im Herbst. Kinder, die zu Hause kein Gemüse mögen, essen hier manchmal zwei Teller, weil sie die Möhren selbst aus der Erde geholt haben.

Schwierig ist nur die Zeit der Sommerferien. Sechs Wochen lang müsste jemand gießen. Bisher haben das Familien übernommen, die sich in einen Plan eingetragen haben. Weil es im letzten Sommer aber zu wenige Freiwillige gab, ist ein Teil der Ernte vertrocknet. Die Schule sucht jetzt nach einer automatischen Bewässerung. Die ist allerdings teuer. Deshalb verkaufen die Kinder im Juni auf dem Wochenmarkt Marmelade und kleine Pflanzen. Etwa die Hälfte des Geldes haben sie auf diese Weise schon zusammen.""",
  [("Den Garten …",["haben Eltern, Lehrer und Schüler zusammen angelegt.","hat eine Stiftung gebaut.","gibt es schon seit vielen Jahren, aber niemand hat ihn benutzt."],"Todos juntos hace dos años; la fundación solo aportó dinero."),
   ("Im Unterricht …",["wird der Garten in verschiedenen Fächern benutzt.","dürfen die Kinder wegen der Unfallgefahr nicht in den Garten.","lernen die Kinder kochen."],"Matemáticas, ciencias naturales…"),
   ("Im letzten Sommer …",["haben nicht genug Familien geholfen.","gab es eine automatische Bewässerung.","war die Ernte besonders gut."],"Pocos voluntarios: parte de la cosecha se secó.")])),
 ("""a  Mitfahrzentrale Rhein
Fahrgemeinschaften für Pendler in der Region – kostenlos registrieren und mitfahren. Geben Sie Start, Ziel und Uhrzeit ein, und Sie sehen sofort, wer dieselbe Strecke fährt. So teilen Sie sich das Benzin.

b  Bürgerbüro
Neu: Termine für Personalausweis und Reisepass jetzt auch samstags von 9 bis 12 Uhr. Bitte buchen Sie online einen Termin und bringen Sie ein aktuelles Foto mit. Ohne Termin müssen Sie lange warten.

c  Weinhaus Rebstock
Weinproben für Gruppen ab 8 Personen, mit kleinem Essen. Reservierung nötig. Unser Winzer erklärt Ihnen, wie aus Trauben ein guter Tropfen wird. Danach zeigen wir Ihnen gern den alten Keller.

d  Fahrradverleih Speiche
E-Bikes und Tandems tageweise mieten. Auch Kindersitze und Anhänger. Einen Helm bekommen Sie kostenlos dazu. Am Wochenende sollten Sie rechtzeitig reservieren, denn dann ist viel los.

e  Hundeschule Pfotenglück
Welpenkurse und Einzeltraining für Hunde mit Problemen. Wir kommen auf Wunsch auch nach Hause und sehen uns an, warum Ihr Tier sich so verhält. Erstes Gespräch gratis.

f  Gesundheitszentrum
Raucherentwöhnung in der Gruppe: sechs Abende, wird von vielen Krankenkassen bezuschusst. Sie lernen, was Sie statt der Zigarette tun können, und unterstützen sich gegenseitig. Der nächste Kurs startet im April.

g  Tanzschule Balance
Hochzeitstanz-Crashkurs: In zwei Stunden fit für den ersten Tanz. Auch Eltern und Trauzeugen dürfen mitkommen. Bringen Sie am besten Ihre Musik und die Schuhe mit, die Sie tragen wollen.

h  Nähwerkstatt Faden
Offene Werkstatt: Nähmaschinen nutzen und Hilfe von Profis bekommen, Do 17–21 Uhr. Stoffe können Sie mitbringen oder bei uns kaufen. Eine Stunde kostet acht Euro, Tee und Kekse sind inklusive.

i  Musikverein Harmonie
Blasorchester sucht Trompeter und Posaunisten. Proben mittwochs. Noten lesen sollten Sie können. Nach der Probe sitzen wir oft noch zusammen, und im Sommer fahren wir auf Konzertreise.

j  Sprachcafé Babel
Englisch sprechen in lockerer Runde, jeden Montag, ohne Anmeldung. Jede Woche gibt es ein anderes Thema, von Reisen bis Kochen. Sie bezahlen nur, was Sie trinken.""",
  ("Ihre Freunde heiraten in drei Wochen und können nicht tanzen.","g"),
  [("Ihr Kollege möchte endlich mit dem Rauchen aufhören.","f","Deshabituación tabáquica en grupo."),
   ("Sie fahren jeden Tag 40 Kilometer zur Arbeit und möchten Kosten sparen.","a","Coche compartido para trayectos diarios."),
   ("Ihr Pass läuft ab, und Sie haben nur am Wochenende Zeit.","b","Citas también los sábados."),
   ("Sie möchten für Ihren Verein einen besonderen Ausflug organisieren, bei dem man Wein probieren kann.","c","Cata para grupos de 8 o más."),
   ("Ihr Hund bellt ständig, wenn er allein ist.","e","Entrenamiento individual para perros con problemas."),
   ("Sie möchten sich einen Rock nähen, haben aber keine Nähmaschine.","h","Taller abierto con máquinas."),
   ("Ihre Tochter spielt Geige und sucht ein Orchester.","0","El Musikverein busca trompeta y trombón. No hay anuncio: 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte es ein Tempolimit auf Autobahnen geben?“","für ein Tempolimit"),
  ("Thomas, 47","Ich fahre beruflich viel und sehe jeden Tag, wie gefährlich die Raser sind. 130 km/h würden reichen, und es gäbe weniger schwere Unfälle. Erst gestern kam von hinten jemand mit Lichthupe angeflogen, während ich gerade einen Lastwagen überholt habe. Meine Hände haben danach noch eine halbe Stunde lang gezittert.",True),
  [("Susanne, 39","Die meisten Autobahnen sind sowieso voll, da kann man gar nicht schneller als 120 fahren. Ein Gesetz dafür brauchen wir also nicht. Ich fahre jeden Tag von Bochum nach Köln und bin schon froh, wenn es überhaupt vorwärtsgeht. Über wirklich schnelles Fahren kann ich da nur müde lachen.",False,"No hace falta ley: Nein."),
   ("Kemal, 28","Deutschland ist fast das einzige Land in Europa ohne Limit. Das ist doch absurd. Es geht um Sicherheit und um die Umwelt. Meine Verwandten in der Türkei fragen mich immer wieder, ob das wirklich stimmt. Wenn sie uns besuchen, wollen sie deshalb auf keinen Fall selbst am Steuer sitzen.",True,"Ja."),
   ("Rüdiger, 66","Ich bin mein ganzes Leben schnell gefahren und hatte nie einen Unfall. Gefährlich sind nicht die schnellen Fahrer, sondern die schlechten. Neulich ist vor mir einer mit 90 auf der linken Spur gefahren und hat dabei telefoniert. Um solche Leute sollte sich die Polizei kümmern und nicht um mich.",False,"Nein."),
   ("Martina, 51","Seit ich weiß, wie viel CO₂ man mit Tempo 120 sparen könnte, bin ich überzeugt. Lieber ein paar Minuten später ankommen. Mein Mann war zuerst dagegen, aber wir haben es im Urlaub einmal ausprobiert. Wir haben weniger getankt, uns weniger gestritten und waren am Ende trotzdem pünktlich in Kiel.",True,"Ja."),
   ("Felix, 22","Ich habe kein eigenes Auto, und es ist mir ehrlich gesagt egal. Sollen die Autofahrer das unter sich ausmachen. Ich fahre mit dem Zug zu meinen Eltern, und da kann ich das Tempo sowieso nicht beeinflussen. Dass sich alle so darüber aufregen, verstehe ich nicht.",False,"Le da igual: no está a favor. Nein."),
   ("Anna Weber, 44, Polizistin","Bei Unfällen mit sehr hoher Geschwindigkeit sind die Folgen fast immer schlimm. Aus meiner beruflichen Erfahrung kann ich nur sagen: Ein Limit würde Leben retten. Manchmal muss ich nachts bei einer Familie klingeln und ihr sagen, was passiert ist. Diese Gespräche vergisst man nie. Meistens hätte ein bisschen weniger Tempo schon gereicht.",True,"Ja."),
   ("Holger, 58","Statt eines festen Limits sollte man flexible Schilder aufstellen, die je nach Verkehr und Wetter die Geschwindigkeit anzeigen. Das ist intelligenter als ein starres Verbot. Auf dem Weg zu meiner Arbeit gibt es das schon. Bei Regen steht dort 80, am Sonntagmorgen ist dagegen alles frei. Das versteht jeder, und deshalb halten sich auch fast alle daran.",False,"Prefiere señales variables en vez de un límite fijo: Nein.")]),
 (("Allgemeine Geschäftsbedingungen · Fitnessstudio FitLine","""1. Mitgliedschaft
Die Mitgliedschaft beginnt mit dem Tag der Anmeldung und läuft mindestens zwölf Monate. Danach verlängert sie sich automatisch um jeweils einen Monat, wenn sie nicht gekündigt wird. Mitglied werden können alle Personen ab 16 Jahren. Unter 18 Jahren ist die Unterschrift eines Elternteils notwendig. Die Mitgliedskarte ist persönlich und darf nicht an andere weitergegeben werden.

2. Beitrag
Der Monatsbeitrag beträgt 34,90 €. Schüler, Studierende und Auszubildende zahlen gegen Nachweis 24,90 €. Bei Anmeldung wird einmalig eine Startgebühr von 19 € fällig. Der Beitrag wird jeweils am Monatsanfang vom Konto abgebucht. Die Startgebühr gilt für alle Mitglieder in gleicher Höhe und wird mit dem ersten Beitrag bezahlt.

3. Pause der Mitgliedschaft
Bei Krankheit (mit ärztlichem Attest), Schwangerschaft oder einem Auslandsaufenthalt von mindestens vier Wochen kann die Mitgliedschaft unterbrochen werden. Die Laufzeit verlängert sich entsprechend. Der Antrag ist spätestens eine Woche vorher mit den nötigen Unterlagen an der Theke abzugeben. Für die Zeit der Unterbrechung wird kein Beitrag berechnet.

4. Kündigung
Die Kündigung muss schriftlich erfolgen. Nach Ablauf der Mindestlaufzeit beträgt die Kündigungsfrist einen Monat. Sie können uns dafür einen Brief oder eine E-Mail schicken. Bitte geben Sie immer Ihre Mitgliedsnummer an. Sie erhalten von uns danach eine Bestätigung.

5. Kurse und Sauna
Alle Kurse sind im Beitrag enthalten. Für die Nutzung der Sauna wird ein Zuschlag von 5 € pro Monat erhoben. Für beliebte Kurse sollten Sie sich online einen Platz reservieren, da die Zahl der Teilnehmenden begrenzt ist. In allen Räumen sind saubere Sportschuhe und ein Handtuch Pflicht.""","Sie möchten sich in einem Fitnessstudio anmelden."),
  [("Sie sind Student. Im ersten Monat bezahlen Sie …",["43,90 €.","24,90 €.","34,90 €."],"24,90 € de cuota reducida + 19 € de alta = 43,90 €."),
   ("Sie fahren für drei Wochen in Urlaub. Sie …",["können die Mitgliedschaft nicht unterbrechen.","können die Mitgliedschaft für diese Zeit unterbrechen.","bekommen einen Monat geschenkt."],"La pausa por estancia en el extranjero exige al menos cuatro semanas."),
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

Als Hauptgrund nannten die Ärzte den zusätzlichen Aufwand: Die Termine müssten anders organisiert werden, und viele ältere Patienten hätten Probleme mit der Technik. Außerdem könne man bei einer Videosprechstunde viele Untersuchungen nicht machen, etwa den Blutdruck messen oder die Lunge abhören. „Manchmal rede ich zehn Minuten über den Ton und zwei Minuten über die Krankheit“, sagt eine Hausärztin aus Trier. Für ein neues Rezept oder eine kurze Frage findet sie das Angebot aber praktisch.

Gute Erfahrungen machen dagegen Psychotherapeuten und Hautärzte. Bei ihnen reiche es oft, mit dem Patienten zu sprechen oder sich ein Foto der Haut anzusehen. Gerade für Menschen auf dem Land, die sonst lange Wege zum Facharzt hätten, sei die Videosprechstunde eine große Erleichterung. Eine Patientin aus einem Dorf in der Eifel musste früher für jeden Termin einen halben Tag Urlaub nehmen. Heute setzt sie sich einfach in ihrer Mittagspause vor den Computer.""",
  [("Die Umfrage zeigt, dass …",["die Videosprechstunde noch selten genutzt wird.","die Technik noch nicht funktioniert.","die meisten Ärzte gern per Video behandeln."],"Pocos consultorios la usan con regularidad."),
   ("Viele Hausärzte finden die Videosprechstunde schwierig, weil …",["sie manche Untersuchungen nicht machen können.","sie zu wenig Geld dafür bekommen.","sie keine Kamera haben."],"No se puede tomar la tensión ni auscultar."),
   ("Für Menschen auf dem Land …",["ist das Angebot besonders hilfreich.","gibt es keine Videosprechstunde.","ist die Technik in den meisten Fällen zu kompliziert."],"Evita largos viajes al especialista.")]),
 ("Ein Dorf kauft seine Kneipe","""Als die letzte Gaststätte im Dorf Hallerbach schließen sollte, wollten die 400 Einwohner das nicht einfach hinnehmen. „Ohne Kneipe stirbt ein Dorf“, sagt Bürgermeister Klaus Wendt. Innerhalb von drei Monaten gründeten die Bewohner eine Genossenschaft und sammelten 180.000 Euro, um das Gebäude zu kaufen.

Heute gehört der „Goldene Hirsch“ 230 Mitgliedern. Jeder hat mindestens einen Anteil von 500 Euro gekauft, manche auch mehrere. Bewirtschaftet wird die Gaststätte von einem jungen Paar aus der Stadt, das die Räume von der Genossenschaft pachtet. Die Mitglieder helfen ehrenamtlich bei Festen und kleinen Reparaturen. Als im letzten Winter die Heizung kaputt war, standen am nächsten Morgen acht Leute mit Werkzeug vor der Tür. Am Abend konnte schon wieder warmes Essen serviert werden.

Gewinn macht die Kneipe bisher kaum. Doch darum gehe es auch nicht, betont Wendt. Wichtiger sei, dass die Menschen wieder einen Ort hätten, an dem sie sich treffen. Inzwischen finden hier auch Chorproben, Vereinssitzungen und einmal im Monat ein Kinoabend statt. Auch jüngere Familien kommen gern, seit es eine Spielecke gibt. Zwei von ihnen sind sogar neu ins Dorf gezogen und haben sich bei einem Fest in der Gaststätte dazu entschieden.""",
  [("Die Einwohner haben die Kneipe gekauft, weil …",["sie ihnen als Treffpunkt wichtig ist.","sie damit Geld verdienen wollten.","der Bürgermeister es verlangt hat."],"«Ohne Kneipe stirbt ein Dorf»."),
   ("Die Gaststätte wird geführt …",["von einem Paar, das nicht aus dem Dorf kommt.","von den Mitgliedern der Genossenschaft.","vom Bürgermeister."],"Una pareja joven de la ciudad, que la arrienda."),
   ("Heute …",["wird die Kneipe auch für andere Veranstaltungen genutzt.","verdient die Genossenschaft mit der Kneipe jedes Jahr viel Geld.","gibt es jeden Abend Kino."],"Coro, reuniones, cine una vez al mes.")])),
 ("""a  Seniorenresidenz Abendrot
Tag der offenen Tür: Besichtigung der Wohnungen und Beratung, Samstag 10–16 Uhr. Unsere Bewohner leben selbstständig, bekommen aber Hilfe, wenn sie sie brauchen. Zum Mittagessen laden wir Sie herzlich ein.

b  Malkurs im Freien
Aquarellmalen in der Natur, für Anfänger und Fortgeschrittene, Juni bis August. Wir treffen uns samstags am See oder im Botanischen Garten. Farben und Papier sind im Preis enthalten.

c  Babysitterbörse
Geprüfte Babysitter mit Erste-Hilfe-Kurs, auch spontan am Abend. Auf unserer Internetseite können Sie sich die Personen ansehen und direkt anfragen. Bezahlt wird pro Stunde.

d  Second-Hand-Kaufhaus
Gut erhaltene Kinderkleidung, Möbel und Elektrogeräte zu kleinen Preisen. Mit Ihrem Einkauf unterstützen Sie Menschen, die lange keine Arbeit hatten. Geöffnet Montag bis Samstag ab 10 Uhr.

e  Stadtführungen „Krimi-Tour“
Auf den Spuren berühmter Kriminalfälle durch die Altstadt. Freitags 20 Uhr. Unterwegs müssen Sie selbst einen kleinen Fall lösen. Festes Schuhwerk ist sinnvoll, die Tour dauert zwei Stunden.

f  Schuldnerberatung der Caritas
Kostenlose und vertrauliche Hilfe, wenn Sie Ihre Rechnungen nicht mehr bezahlen können. Wir sprechen für Sie auch mit der Bank und machen mit Ihnen einen Plan. Bitte vereinbaren Sie einen Termin.

g  Fahrschule Grünpfeil
Auffrischungsstunden für Menschen, die lange nicht Auto gefahren sind. Wir üben Autobahn, Parkhaus und Fahren bei Nacht. Unsere Lehrer sind freundlich und haben viel Geduld.

h  Internetcafé 50+
Hilfe beim Online-Banking und bei Videoanrufen, Di und Do nachmittags. Bringen Sie einfach Ihr eigenes Handy oder Tablet mit. Unsere jungen Helfer erklären alles Schritt für Schritt.

i  Chor „Klangfarben“
Wir singen Pop und Jazz. Neue Stimmen willkommen, Vorsingen nicht nötig. Wir proben montags um 19.30 Uhr in der Pauluskirche. Zweimal im Jahr geben wir ein großes Konzert.

j  Tierheim Pfötchen
Katzen suchen ein neues Zuhause. Besuchszeiten Mi–So 14–17 Uhr. Lernen Sie die Tiere zuerst in Ruhe kennen. Wir beraten Sie, welches zu Ihnen und Ihrer Wohnung passt.""",
  ("Ihre Freundin hat seit zehn Jahren kein Auto mehr gefahren und hat jetzt Angst.","g"),
  [("Ein Bekannter hat viele Schulden und weiß nicht mehr weiter.","f","Asesoría de deudas gratuita."),
   ("Ihre Eltern überlegen, in eine Wohnung für ältere Menschen zu ziehen.","a","Jornada de puertas abiertas."),
   ("Ihr Onkel möchte seine Enkel in Australien per Video anrufen, weiß aber nicht wie.","h","Ayuda con videollamadas."),
   ("Sie möchten im Sommer draußen malen lernen.","b","Acuarela en la naturaleza."),
   ("Ihre Kollegin singt gern, möchte aber nicht vorsingen müssen.","i","Coro sin prueba."),
   ("Sie möchten eine Katze bei sich aufnehmen.","j","Gatos en adopción."),
   ("Ihr Nachbar sucht eine Wohnung für sich und seine zwei Kinder.","0","Nadie ofrece pisos familiares. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Hausaufgaben abgeschafft werden?“","für die Abschaffung von Hausaufgaben"),
  ("Petra, 41","Meine Kinder sitzen jeden Nachmittag zwei Stunden an den Hausaufgaben, und ich muss oft helfen, obwohl ich selbst müde von der Arbeit bin. Schluss damit! Gestern haben wir bis halb sieben über Mathe gesessen, am Ende haben beide geweint. Für das Schwimmbad oder einen Besuch bei Oma bleibt so überhaupt keine Zeit mehr.",True),
  [("Herr Kühn, 56, Lehrer","Ohne Übung zu Hause lernen die Kinder einfach weniger. Vokabeln und Rechnen muss man wiederholen. In der Schule fehlt dafür die Zeit. Wenn ich am Montag frage, was wir am Freitag gelernt haben, sehe ich sofort, wer zu Hause noch einmal in sein Heft geschaut hat und wer nicht.",False,"Nein."),
   ("Emma, 13","Ich finde Hausaufgaben nervig, aber manchmal verstehe ich erst zu Hause, was wir in der Stunde gemacht haben. Ganz ohne wäre es auch nicht gut. Am Küchentisch kann ich alles in meinem Tempo machen und meine Schwester fragen. Eine halbe Stunde am Tag wäre in Ordnung, mehr müsste es aber wirklich nicht sein.",False,"Nein: sin deberes tampoco."),
   ("Oliver, 38","Hausaufgaben machen die Unterschiede zwischen den Kindern größer. Wer Eltern hat, die helfen können, ist im Vorteil. Die Arbeit gehört in die Schule. Mein Sohn hat einen Freund, dessen Eltern beide abends arbeiten. Der sitzt dann allein mit einer Aufgabe da, die er nicht versteht, und bekommt am nächsten Tag Ärger. Das ist nicht gerecht.",True,"Ja."),
   ("Nadine, 45","In Ganztagsschulen sollten die Kinder ihre Aufgaben in der Schule machen, mit Lehrern, die helfen. Danach muss Freizeit sein. Zu Hause gibt es bei uns keine Hausaufgaben mehr – und das ist gut so. Mein Sohn kommt um vier nach Hause, wirft den Rucksack in die Ecke und geht zum Handball. Früher hatten wir um diese Zeit immer schlechte Laune, beide.",True,"Ja."),
   ("Jan, 17","Ehrlich gesagt mache ich die meisten Hausaufgaben im Bus fünf Minuten vor der Schule. Gelernt habe ich dabei noch nie etwas. Also weg damit. Meistens schreibe ich einfach von meinem Freund Luca ab, und Luca hat es von seiner Freundin. Am Ende haben fünf Leute genau denselben Fehler, das ist doch Quatsch.",True,"Ja."),
   ("Prof. Dr. Ilse Mahler, Bildungsforscherin","Studien zeigen, dass gut gemachte Hausaufgaben vor allem älteren Schülern helfen. Man sollte sie nicht abschaffen, sondern verbessern. Wichtig ist, dass die Lehrkraft die Ergebnisse auch wirklich anschaut und bespricht. Drei interessante Aufgaben bringen mehr als eine ganze Seite, auf der man immer dasselbe rechnet.",False,"Mejorarlos, no eliminarlos: Nein."),
   ("Günter, 70","Wir hatten früher auch Hausaufgaben, und es hat uns nicht geschadet. Ich verstehe die ganze Diskussion nicht. Nach dem Mittagessen haben wir uns hingesetzt, und danach durften wir auf die Straße. Mein Vater hat nur kurz in das Heft geschaut, und damit war die Sache erledigt.",False,"Nein.")]),
 (("Benutzungsordnung · Stadtbibliothek Neustadt","""1. Bibliotheksausweis
Der Ausweis wird gegen Vorlage eines Personalausweises ausgestellt. Kinder unter 14 Jahren brauchen die Unterschrift eines Elternteils. Die Jahresgebühr beträgt 15 €; Kinder, Jugendliche bis 18 Jahre und Studierende sind befreit. Der Ausweis gilt nur für die Person, auf deren Namen er ausgestellt ist. Wenn Sie ihn verlieren, informieren Sie uns bitte sofort. Ein neuer Ausweis kostet 5 €.

2. Leihfristen
Bücher können vier Wochen, DVDs und Spiele zwei Wochen ausgeliehen werden. Eine Verlängerung ist zweimal möglich, online oder an der Theke, wenn keine Vormerkung vorliegt. Die Verlängerung gilt jeweils noch einmal für die gleiche Zeit. Lexika und aktuelle Zeitungen können nur im Lesesaal benutzt werden.

3. Gebühren bei Überschreitung
Für jeden angefangenen Tag nach Ablauf der Leihfrist werden pro Medium 0,50 € berechnet. Nach drei Wochen Überschreitung wird der Ausweis gesperrt. Eine Erinnerung per E-Mail schicken wir Ihnen als freundlichen Service zwei Tage vor dem Ende der Frist. Die Gebühren müssen aber auch dann bezahlt werden, wenn Sie keine Nachricht bekommen haben.

4. Verlust und Beschädigung
Verlorene oder beschädigte Medien sind zu ersetzen. Die Bibliothek kann statt eines Ersatzexemplars den Wiederbeschaffungswert verlangen. Bitte prüfen Sie deshalb die Medien schon beim Ausleihen und zeigen Sie uns Schäden sofort. Versuchen Sie nicht, etwas selbst zu reparieren.

5. Kopien und Internet
Die Nutzung der Internetplätze ist für Ausweisinhaber eine Stunde täglich kostenlos. Kopien kosten 0,10 € pro Seite. Wenn alle Plätze besetzt sind, tragen Sie sich bitte in die Liste an der Theke ein. Essen ist an den Computern nicht erlaubt, Wasser in geschlossenen Flaschen schon.""","Sie möchten die Stadtbibliothek benutzen."),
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
 (("Zu viele Touristen in der Altstadt","""Die Altstadt von Heidelberg gehört zu den beliebtesten Reisezielen in Deutschland. Rund 14 Millionen Besucher kommen jedes Jahr – viele davon nur für ein paar Stunden mit dem Reisebus. Für die Bewohner wird das zunehmend zum Problem: Enge Gassen sind verstopft, Lärm und Müll nehmen zu, und viele Wohnungen werden inzwischen als Ferienwohnungen vermietet. Eine Bewohnerin erzählt, dass sie am Samstag kaum mit dem Kinderwagen aus der Haustür kommt, weil dort eine Gruppe steht und Fotos macht. Einige ihrer Nachbarn sind schon weggezogen.

Die Stadt will nun gegensteuern. Künftig dürfen Reisebusse nicht mehr direkt in die Altstadt fahren, sondern müssen auf einem Parkplatz am Stadtrand halten. Von dort aus geht es mit einem Shuttle weiter. Außerdem soll die Vermietung von Ferienwohnungen strenger kontrolliert werden.

Die Geschäfte in der Altstadt sehen die Pläne mit gemischten Gefühlen. Einerseits verstehen sie die Sorgen der Anwohner, andererseits leben viele von ihnen von den Tagesgästen. Die Stadt betont, man wolle keine Touristen vertreiben, sondern den Besuch für alle angenehmer machen. Im nächsten Frühjahr soll es losgehen. Nach einem Jahr will man gemeinsam mit den Bewohnern und den Geschäften prüfen, was sich verändert hat und ob weitere Regeln nötig sind.""",
  [("Viele Touristen in Heidelberg …",["bleiben nur kurz in der Stadt.","übernachten in der Altstadt.","kommen mit dem eigenen Auto."],"Muchos vienen solo unas horas en autobús."),
   ("In Zukunft …",["müssen Reisebusse außerhalb der Altstadt parken.","dürfen keine Touristen mehr in die Altstadt.","gibt es keine Ferienwohnungen mehr."],"Aparcamiento a las afueras y lanzadera."),
   ("Die Geschäftsleute …",["haben Verständnis, fürchten aber weniger Kunden.","sind ganz gegen die Pläne.","haben die Pläne selbst vorgeschlagen und bezahlen sie auch."],"Sentimientos encontrados: entienden a los vecinos, pero viven de los turistas.")]),
 ("Unterricht im Wald","""Kein Klassenzimmer, keine Tafel, kein Pausengong: Im Waldkindergarten „Eichhörnchen“ in Lüneburg verbringen 20 Kinder zwischen drei und sechs Jahren den ganzen Vormittag draußen – bei Sonne, Regen und Schnee. Nur bei Sturm oder großer Kälte ziehen sie sich in einen beheizten Bauwagen zurück. Gute Kleidung ist deshalb wichtiger als alles andere. Im Rucksack haben die Kinder außerdem ein Frühstück, eine Flasche Tee und immer ein zweites Paar Socken dabei.

Spielzeug gibt es kaum. Stattdessen bauen die Kinder Hütten aus Ästen, beobachten Käfer oder balancieren auf Baumstämmen. Die Erzieherinnen sind überzeugt, dass die Kinder dabei viel lernen: Sie werden geschickter, kreativer und sind seltener krank als Kinder in normalen Kindergärten. Streit gibt es selten, denn Äste sind für alle genug da. Wenn die Kinder etwas Besonderes finden, zum Beispiel eine Feder, erzählen sie davon am Ende des Vormittags in der Runde.

Wissenschaftlich bewiesen ist das allerdings nur teilweise. Eine Studie der Universität Heidelberg fand zwar heraus, dass Waldkinder sich besser bewegen können. In anderen Bereichen, etwa beim Zählen oder bei der Sprache, gab es aber keine großen Unterschiede. Die Nachfrage ist trotzdem groß: Auf der Warteliste stehen über 60 Familien.""",
  [("Die Kinder sind …",["fast immer draußen.","nur bei schönem Wetter draußen.","nachmittags im Bauwagen."],"Fuera con sol, lluvia y nieve; dentro solo con tormenta o mucho frío."),
   ("Die Studie hat gezeigt, dass Waldkinder …",["körperlich geschickter sind.","besser zählen können.","besser sprechen."],"Se mueven mejor; en contar y lenguaje no hay grandes diferencias."),
   ("Im Text steht, dass …",["viele Familien einen Platz möchten.","der Kindergarten neue Kinder sucht.","die Erzieherinnen die Studie gemacht haben."],"Más de 60 familias en lista de espera.")])),
 ("""a  Vereinsheim TuS
Raum für Feiern bis 50 Personen zu mieten, mit Küche. Nur für Mitglieder. Anfragen bitte mindestens sechs Wochen vorher an das Vereinsbüro. Nach der Feier müssen Sie den Raum selbst putzen.

b  Catering Gaumenfreude
Wir liefern Buffets für Firmenfeiern und private Feste ab 20 Personen. Ob warm oder kalt, mit Fleisch oder vegetarisch: Wir beraten Sie gern. Teller und Besteck bringen wir mit.

c  Partyservice Jung
Hüpfburg, Popcornmaschine und Zauberer für Kindergeburtstage. Sie wählen ein Thema, zum Beispiel Piraten oder Weltraum, und wir kümmern uns um das ganze Programm. Für Kinder von 4 bis 10.

d  Fotobox-Verleih
Spaß auf jeder Party: Fotobox mit Sofortdruck für ein Wochenende. Lustige Hüte und Brillen sind auch dabei. Wir bauen alles auf und holen es am Montag wieder ab.

e  DJ Max
Musik für Hochzeiten und Geburtstage, Schwerpunkt 80er und 90er. Schicken Sie mir vorher Ihre Lieblingslieder, dann passe ich das Programm an. Technik und Licht bringe ich selbst mit.

f  Gasthaus Linde
Saal für bis zu 120 Gäste, Menü oder Buffet, eigener Parkplatz. Unsere Küche kocht regional und nach Jahreszeit. Für Gäste, die übernachten möchten, haben wir zwölf Zimmer.

g  Konditorei Zucker
Hochzeits- und Geburtstagstorten nach Ihren Wünschen. Bestellung zwei Wochen vorher. Kommen Sie zum Probieren vorbei: Jeden Dienstag stellen wir unsere zehn beliebtesten Sorten vor. Schnellere Aufträge sind leider nicht möglich.

h  Getränkemarkt Durst
Getränke auf Kommission: Was Sie nicht brauchen, nehmen wir zurück. Lieferung kostenlos. Auch Gläser und Kühlschränke können Sie bei uns leihen. Bezahlen müssen Sie erst nach dem Fest.

i  Mietmöbel Event
Stehtische, Bierbänke und Zelte für Feiern im Garten. Wir liefern am Tag vorher und helfen beim Aufbauen. Ein Teil unserer Sachen ist auch für Regen geeignet.

j  Floristik Blütenzauber
Blumenschmuck für Tisch und Raum, auch für Trauerfeiern. Wir arbeiten am liebsten mit Pflanzen aus der Region. Zeigen Sie uns ein Foto vom Saal, und wir machen Ihnen Vorschläge.""",
  ("Ihre Freunde feiern ihre Hochzeit mit 100 Gästen und suchen einen Raum.","f"),
  [("Sie feiern im Garten und brauchen Tische und Bänke.","i","Muebles y carpas en alquiler."),
   ("Ihr Sohn wird sechs und Sie möchten eine besondere Kinderparty.","c","Castillo hinchable, mago…"),
   ("Sie wissen nicht, wie viele Getränke Sie für Ihre Feier brauchen.","h","Bebidas en depósito: devuelven lo que sobra."),
   ("Ihre Firma macht ein Sommerfest und braucht Essen für 40 Mitarbeiter.","b","Bufés para empresas."),
   ("Sie möchten zum 50. Geburtstag Ihrer Schwester Musik von damals spielen lassen.","e","DJ de los 80 y 90."),
   ("Sie möchten für Ihre Feier morgen eine Torte bestellen.","0","La pastelería necesita dos semanas. 0."),
   ("Sie wollen, dass Ihre Gäste lustige Erinnerungsfotos mitnehmen können.","d","Fotomatón con impresión.")]),
 (("In einem Forum lesen Sie Meinungen zum Thema „Sollte man Kindern ab 10 ein Smartphone geben?“","dafür, dass Kinder mit 10 ein Smartphone bekommen"),
  ("Melanie, 40","Meine Tochter fährt seit diesem Jahr allein mit dem Bus zur Schule. Ich bin einfach ruhiger, wenn sie mich anrufen kann. Deshalb hat sie ein Smartphone bekommen. Letzte Woche ist sie eine Haltestelle zu früh ausgestiegen und wusste nicht weiter. Mit der Karte auf dem Handy hat sie den Weg dann ganz allein gefunden und war sehr stolz.",True),
  [("Stefan, 44","Mit zehn sind Kinder viel zu jung für das Internet. Ein einfaches Handy zum Telefonieren reicht völlig. So eins haben wir unserer Tochter gekauft, es hat dreißig Euro gekostet. Sie kann uns anrufen, wenn etwas ist, und mehr braucht sie im Moment wirklich nicht.",False,"Nein: basta un móvil sencillo."),
   ("Leyla, 36","Alle Kinder in der Klasse meines Sohnes haben eins. Wenn er keins hat, ist er bei den Gruppen-Chats ausgeschlossen. Das möchte ich ihm nicht antun. Neulich haben sich alle zum Eislaufen verabredet, und er hat es erst am nächsten Morgen in der Schule erfahren. Er war so traurig, dass wir noch am selben Tag eins gekauft haben.",True,"Ja."),
   ("Carsten, 50","Wir haben bis 14 gewartet und es nie bereut. Unsere Kinder lesen viel und treffen ihre Freunde draußen. Natürlich gab es Diskussionen, besonders vor Geburtstagen. Heute sind beide erwachsen, und unser Sohn hat uns vor Kurzem gesagt, dass er es bei seinen Kindern genauso machen will.",False,"Nein."),
   ("Jasmin, 29, Erzieherin","Das Alter ist nicht entscheidend, sondern die Begleitung. Wenn Eltern klare Regeln machen und sich auskennen, spricht nichts gegen ein Smartphone mit zehn. Am besten setzt man sich am Anfang jeden Abend zusammen und lässt sich zeigen, was das Kind gemacht hat. Meine kleine Schwester und ich haben es genau so gelernt.",True,"Ja, con normas."),
   ("Manfred, 67","Ich sehe meine Enkel nur noch mit gesenktem Kopf. Je später sie so ein Gerät bekommen, desto besser. Früher haben wir am Sonntag zusammen Karten gespielt oder sind in den Wald gegangen. Jetzt sitzen alle drei nebeneinander auf dem Sofa und schreiben sich gegenseitig Nachrichten.",False,"Nein."),
   ("Sophie, 15","Ich habe meins mit zehn bekommen und war am Anfang fast süchtig. Heute würde ich meinen Eltern raten, noch ein paar Jahre zu warten. Ich habe damals nachts heimlich unter der Decke gespielt und war am Morgen immer müde. Meine Eltern haben das lange nicht bemerkt, und meine Noten wurden immer schlechter.",False,"Nein: esperar."),
   ("Thomas, 42","Kinder müssen den Umgang mit digitalen Medien lernen, und das geht nur, wenn sie sie benutzen. Mit zehn ist ein gutes Alter, um damit anzufangen. Schwimmen lernt man ja auch nicht mit einem Buch, sondern im Wasser, und am Anfang steht jemand daneben. Unsere Tochter dreht jetzt kleine Filme über ihre Kaninchen und macht das richtig gut.",True,"Ja.")]),
 (("Reisebedingungen · Busreisen Sonnenschein","""1. Buchung und Bezahlung
Mit der Buchung ist eine Anzahlung von 20 % des Reisepreises fällig. Der Rest muss spätestens vier Wochen vor Reisebeginn bezahlt sein. Etwa eine Woche vor der Abfahrt schicken wir Ihnen die Reiseunterlagen mit dem genauen Treffpunkt und den Adressen der Hotels zu.

2. Rücktritt
Treten Sie von der Reise zurück, berechnen wir folgende Gebühren: bis 30 Tage vor Abreise 10 %, bis 7 Tage vor Abreise 50 %, danach 80 % des Reisepreises. Wir empfehlen den Abschluss einer Reiserücktrittsversicherung. Ein Rücktritt ist nur schriftlich möglich. Es zählt der Tag, an dem Ihre Nachricht bei uns ankommt. Statt zurückzutreten, können Sie uns auch eine andere Person nennen, die an Ihrer Stelle reist.

3. Gepäck
Pro Person sind ein Koffer (max. 20 kg) und ein Handgepäckstück erlaubt. Fahrräder können nur nach vorheriger Anmeldung und gegen eine Gebühr von 25 € mitgenommen werden. Bitte schreiben Sie Ihren Namen und Ihre Telefonnummer auf jedes Gepäckstück. Wertsachen und wichtige Medikamente gehören nicht in den Koffer, sondern in die Tasche, die Sie bei sich haben.

4. Sitzplätze
Die Sitzplätze werden in der Reihenfolge der Buchung vergeben. Wünsche nach einem bestimmten Platz versuchen wir zu berücksichtigen, können sie aber nicht garantieren. Auf längeren Fahrten machen wir mindestens alle drei Stunden eine Pause. Das Rauchen ist im Bus nicht gestattet.

5. Änderungen
Muss das Programm wegen schlechten Wetters oder aus anderen Gründen geändert werden, bemühen wir uns um einen gleichwertigen Ersatz. Für Verspätungen durch Staus können wir leider keine Verantwortung übernehmen. Mit Fragen wenden Sie sich unterwegs bitte zuerst an Ihre Reiseleitung, die während der gesamten Fahrt für Sie da ist.""","Sie möchten eine Busreise buchen."),
  [("Wann müssen Sie den ganzen Preis bezahlt haben?",["einen Monat vor der Reise","bei der Buchung","am ersten Reisetag im Bus"],"El resto, a más tardar cuatro semanas antes."),
   ("Sie sagen die Reise zehn Tage vor Abreise ab. Sie zahlen …",["die Hälfte des Preises.","10 % des Preises.","80 % des Preises."],"Entre 30 y 7 días antes: 50 %."),
   ("Ihr Fahrrad …",["müssen Sie vorher anmelden und extra bezahlen.","können Sie kostenlos mitnehmen.","darf nicht mit."],"Aviso previo y 25 €."),
   ("Einen Platz ganz vorne im Bus …",["können Sie sich wünschen, aber nicht sicher bekommen.","bekommen Sie immer, wenn Sie dafür extra bezahlen.","bekommen alle, die früh buchen."],"Se intenta, pero no se garantiza.")])),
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

Die Gründe sind unterschiedlich. Etwa ein Drittel der Befragten gab an, das Geld zu brauchen, weil die Rente nicht reicht. Die Mehrheit arbeitet aber vor allem, weil sie Freude an der Arbeit hat und den Kontakt zu anderen Menschen nicht verlieren möchte. Besonders häufig arbeiten Rentner im Handel, in der Landwirtschaft und als Berater. Eine 70-jährige Verkäuferin aus Halle steht zum Beispiel noch an zwei Tagen pro Woche in einem Schuhgeschäft. Zu Hause sei es ihr zu still, sagt sie, und viele Kunden kenne sie seit Jahrzehnten.

Arbeitgeber schätzen die Erfahrung der Älteren, zumal in vielen Branchen Fachkräfte fehlen. Die Regierung will das Weiterarbeiten nun noch attraktiver machen: Ab dem nächsten Jahr sollen Rentner unbegrenzt hinzuverdienen dürfen, ohne dass ihre Rente gekürzt wird. Gewerkschaften sehen das nicht nur positiv. Sie warnen davor, dass sich am Ende auch diejenigen zum Arbeiten verpflichtet fühlen könnten, die dafür zu krank oder einfach zu müde sind.""",
  [("Heute arbeiten …",["mehr Rentner als vor zwanzig Jahren.","alle Rentner weiter.","weniger Rentner als früher."],"Uno de cada cinco frente a uno de cada diez."),
   ("Die meisten Rentner arbeiten weiter, weil …",["ihnen die Arbeit Spaß macht.","ihre Rente zu niedrig ist.","ihr Arbeitgeber es verlangt."],"Un tercio por dinero; la mayoría por gusto y contacto social."),
   ("Ab dem nächsten Jahr …",["dürfen Rentner so viel verdienen, wie sie wollen.","wird die Rente erhöht.","müssen alle Rentner mindestens zwei Jahre länger arbeiten."],"Ingresos adicionales ilimitados sin recorte.")]),
 ("Die Brücke der Bücher","""In der kleinen Stadt Wolfhagen gibt es seit Kurzem eine ungewöhnliche Brücke: Auf beiden Seiten des Geländers hängen wetterfeste Holzkästen mit Büchern. Wer vorbeikommt, darf sich ein Buch nehmen und ein anderes hineinlegen. Die Idee hatten zwei Schülerinnen der Realschule, die das Projekt im Rahmen eines Wettbewerbs entwickelt haben.

Die Stadt war zunächst zurückhaltend: Man befürchtete, dass die Kästen beschädigt oder mit Müll gefüllt werden könnten. Erst als die Schülerinnen versprachen, sich jede Woche um die Kästen zu kümmern, gab der Bürgermeister seine Zustimmung. Seitdem kommen die beiden jeden Freitag nach der Schule vorbei. Sie sortieren, wischen den Staub weg und nehmen Zeitschriften oder alte Schulbücher heraus, die niemand mehr lesen möchte.

Ein halbes Jahr später ist die Bilanz positiv. Die Kästen sind fast immer gut gefüllt, es gab nur einmal einen kleinen Schaden. Besonders gefragt sind Kinderbücher und Krimis. Inzwischen haben die beiden Schülerinnen für ihr Projekt einen Preis des Landes Hessen gewonnen. Mit dem Preisgeld wollen sie zwei weitere Kästen am Bahnhof aufstellen. Manche Leute legen sogar kleine Zettel in die Bücher und schreiben, wie ihnen die Geschichte gefallen hat. Ein älterer Herr hat auf diese Weise schon elf Krimis gelesen und wieder zurückgebracht.""",
  [("Die Idee zu den Bücherkästen …",["kam von zwei Jugendlichen.","hatte der Bürgermeister.","stammt aus einem anderen Land."],"Dos alumnas de la Realschule."),
   ("Die Stadt hat das Projekt erlaubt, nachdem …",["die Schülerinnen versprochen hatten, die Kästen zu pflegen.","die Schülerinnen mit ihrer Idee einen Preis bei einem Wettbewerb gewonnen hatten.","andere Städte gute Erfahrungen gemacht hatten."],"Prometieron cuidarlas cada semana."),
   ("Mit dem Preisgeld …",["sollen neue Bücherkästen gebaut werden.","wird die Brücke repariert.","kaufen die Schülerinnen Kinderbücher."],"Dos cajas más en la estación.")])),
 ("""a  Kletterwald Hochseil
Klettern zwischen Bäumen für Familien mit Kindern ab 6 Jahren. April bis Oktober. Sechs verschiedene Strecken, von leicht bis schwer. Vor dem Start bekommen alle eine kurze Einführung und einen Helm.

b  Saunalandschaft Thermalis
Zwölf Saunen, Ruhebereiche, Massage. Mittwochs Damensauna. Handtücher und Bademäntel können Sie vor Ort leihen. In unserem Restaurant bekommen Sie leichte Gerichte und frische Säfte.

c  Fotokurs „Nachtfotografie“
Mit der eigenen Kamera die Stadt bei Nacht entdecken. Zwei Abende. Wir zeigen Ihnen, wie Sie auch bei wenig Licht scharfe Bilder machen. Ein Stativ können Sie bei uns leihen.

d  Kanuverleih Lahn
Boote für 2–3 Personen, Tagestouren mit Rücktransport zum Start. Schwimmwesten und wasserdichte Taschen gehören dazu. Wer nicht schwimmen kann, darf leider nicht mitfahren.

e  Golfclub Grüne Wiese
Schnupperkurs für Einsteiger: Schläger werden gestellt. Samstag. Nach drei Stunden wissen Sie, ob Ihnen dieser Sport gefällt. Danach laden wir Sie zu Kaffee und Kuchen ein.

f  Escape Room „Das Labor“
Rätselspiel für 3–6 Personen, ab 16 Jahren. Abends und am Wochenende. Sie haben sechzig Minuten Zeit, um aus dem Raum zu kommen. Bitte buchen Sie Ihren Termin online.

g  Planetarium
Sternenshows für Kinder ab 5 und Erwachsene, auch Vorträge über das Weltall. Bequeme Sessel, große Kuppel, moderne Technik: So nah waren Sie den Planeten noch nie. Karten nur an der Kasse.

h  Bauernhofcafé Mühle
Selbst gebackener Kuchen, Spielplatz und Streicheltiere. Nur am Wochenende. Bei schönem Wetter sitzen Sie im Garten unter alten Bäumen. Eier, Käse und Brot können Sie auch mitnehmen.

i  Lasertag-Arena
Für Kindergeburtstage ab 10 Jahren, mit Pizza und Getränken. Zwei Teams spielen gegeneinander, danach ist für alle der Tisch gedeckt. Eine Betreuerin ist die ganze Zeit dabei.

j  Volkssternwarte
Beobachtung des Himmels mit Teleskopen, bei klarem Himmel freitags ab 21 Uhr. Unsere Mitglieder erklären Ihnen, was Sie gerade sehen. Ziehen Sie sich warm an, denn wir stehen im Freien.""",
  ("Sie möchten mit Freunden einen Fluss hinunterfahren.","d"),
  [("Ihre Nichte (12) möchte ihren Geburtstag mit Freunden besonders feiern.","i","Láser tag para cumpleaños desde 10."),
   ("Ein Kollege interessiert sich für Sterne und möchte selbst durch ein Teleskop schauen.","j","Observatorio con telescopios."),
   ("Sie möchten mit Ihren Kindern (4 und 7) am Sonntag Tiere sehen und Kuchen essen.","h","Café con animales los fines de semana."),
   ("Ihre Freundin möchte sich entspannen, aber nur unter Frauen.","b","Sauna femenina los miércoles."),
   ("Sie haben eine neue Kamera und möchten lernen, im Dunkeln zu fotografieren.","c","Fotografía nocturna."),
   ("Sie möchten mit vier Kollegen nach der Arbeit gemeinsam Rätsel lösen.","f","Escape room para 3–6."),
   ("Ihr Vater möchte im Winter Tennis spielen.","0","Nadie ofrece tenis. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollen Kinder im Haushalt mithelfen?“","dafür, dass Kinder regelmäßig im Haushalt helfen"),
  ("Renate, 62","Bei uns musste jedes Kind feste Aufgaben übernehmen: Tisch decken, Müll rausbringen, Zimmer aufräumen. Das hat meinen Kindern nicht geschadet, im Gegenteil. Mein Sohn hat neulich für zwanzig Gäste gekocht, und alle haben nach dem Rezept gefragt. Angefangen hat das bei uns in der Küche mit einem Topf Kartoffeln.",True),
  [("Daniel, 35","Kinder haben heute so viel Stress in der Schule. Zu Hause sollen sie sich erholen und spielen dürfen, nicht putzen. Mein Sohn hat bis vier Uhr Unterricht, danach kommen noch die Hausaufgaben. Wenn ich dann mit dem Staubsauger vor seiner Tür stehe, habe ich selbst ein schlechtes Gewissen.",False,"Nein."),
   ("Fatma, 42","Meine Söhne müssen genauso wie meine Tochter kochen und waschen lernen. Sonst stehen sie später als Erwachsene hilflos in der Küche. Am Samstag ist bei uns immer ein anderes Kind der Chef in der Küche. Manchmal gibt es dann dreimal hintereinander Nudeln, aber das macht nichts. Hauptsache, sie probieren es aus.",True,"Ja."),
   ("Bettina, 38","Ich mache es lieber selbst, dann geht es schneller und wird ordentlich. Die Diskussionen jeden Tag kosten mich mehr Kraft als die Arbeit. Als meine Tochter die Spülmaschine eingeräumt hat, musste ich danach alles noch einmal machen, und zwei Gläser waren kaputt. Seitdem dürfen die Kinder lieber draußen spielen.",False,"Nein."),
   ("Prof. Georg Lind, Pädagoge","Kinder, die zu Hause Verantwortung übernehmen, entwickeln mehr Selbstvertrauen. Wichtig ist, dass die Aufgaben zum Alter passen. Ein Vierjähriger kann schon die Löffel auf den Tisch legen, ein Zehnjähriger ein einfaches Essen machen. Und natürlich sollte man sich bedanken, das vergessen viele Erwachsene leider.",True,"Ja."),
   ("Lisa, 16","Ich finde es fair, dass jeder in der Familie etwas macht. Aber es nervt, wenn meine Eltern ständig kontrollieren, ob alles perfekt ist. Ich bin zum Beispiel für das Bad zuständig, mein Bruder für den Müll, und das klappt gut. Nur wenn mein Vater mit dem Finger über das Regal fährt, bekomme ich schlechte Laune.",True,"Le parece justo colaborar: Ja."),
   ("Andreas, 47","Wir haben eine Putzfrau, und meine Kinder sollen sich auf die Schule konzentrieren. Haushalt lernen sie noch früh genug, wenn sie ausziehen. Ich selbst konnte mit zwanzig nicht einmal ein Ei kochen. Nach drei Monaten in meiner ersten eigenen Wohnung wusste ich alles, was man wissen muss. So schwer ist das nun wirklich nicht.",False,"Nein."),
   ("Helga, 75","Es kommt darauf an, wie man es macht. Mit meinen Enkeln backe ich gern zusammen, aber zwingen würde ich sie zu nichts. Ich selbst musste als Mädchen jeden Samstag die Treppe putzen, während die anderen draußen gespielt haben. Daran denke ich noch heute nicht gern zurück. Mit Freude lernt man mehr.",False,"No obligaría a nada: Nein.")]),
 (("Mietvertrag · Auszug: Pflichten des Mieters","""§ 7 Schönheitsreparaturen
Der Mieter ist nicht verpflichtet, die Wohnung beim Auszug zu streichen, wenn er sie unrenoviert übernommen hat. Dübellöcher sind fachgerecht zu verschließen. Eigene Lampen, Regale und Teppiche sind mitzunehmen. Die Räume müssen beim Auszug sauber und leer sein. Bei der Übergabe wird ein Protokoll geschrieben, das beide Seiten unterschreiben.

§ 8 Haustiere
Kleintiere wie Fische oder Hamster dürfen ohne Erlaubnis gehalten werden. Für Hunde und Katzen ist die schriftliche Zustimmung des Vermieters erforderlich. Die Zustimmung kann zurückgenommen werden, wenn sich andere Bewohner wiederholt über Lärm oder Schmutz beschweren. Besuch mit Tieren ist für kurze Zeit gestattet.

§ 9 Untervermietung
Die Untervermietung eines Zimmers ist nur mit Erlaubnis des Vermieters zulässig. Die Vermietung der Wohnung an Feriengäste ist grundsätzlich untersagt. Der Name der Person, die einzieht, ist dem Vermieter vorher mitzuteilen. Für Schäden, die sie verursacht, ist weiterhin der Mieter verantwortlich.

§ 10 Reparaturen
Kleinere Reparaturen bis 100 € pro Fall trägt der Mieter, höchstens jedoch 300 € im Jahr. Größere Schäden sind dem Vermieter unverzüglich zu melden. Bei einem Notfall außerhalb der Bürozeiten, zum Beispiel bei einem Rohrbruch, darf der Mieter direkt einen Handwerker rufen. Die Rechnung ist danach an den Vermieter zu schicken.

§ 11 Treppenhausreinigung
Die Reinigung des Treppenhauses erfolgt im wöchentlichen Wechsel durch die Mieter. Der Plan hängt im Eingangsbereich aus. Dazu gehören auch das Fenster und die Haustür. Wer in seiner Woche verreist ist, tauscht bitte rechtzeitig mit einem Nachbarn.""","Sie haben einen neuen Mietvertrag bekommen."),
  [("Sie möchten einen Hund halten. Sie …",["brauchen die schriftliche Erlaubnis des Vermieters.","dürfen das ohne Erlaubnis.","dürfen keinen Hund halten."],"Para perros y gatos hace falta permiso por escrito."),
   ("Während Ihres Urlaubs möchten Sie die Wohnung an Touristen vermieten. Das …",["ist nicht erlaubt.","ist mit Erlaubnis möglich.","ist ohne Erlaubnis möglich."],"Alquiler turístico prohibido por principio."),
   ("Der Wasserhahn in der Küche ist kaputt. Die Reparatur kostet 80 €. Wer bezahlt?",["Sie selbst.","der Vermieter.","Sie und der Vermieter zusammen."],"Reparaciones pequeñas hasta 100 € las paga el inquilino."),
   ("Das Treppenhaus …",["putzen die Mieter abwechselnd.","putzt eine Firma einmal pro Woche.","putzt der Vermieter."],"Por turnos semanales.")])),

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
 (("Lebensmittel retten per App","""In Deutschland landen jedes Jahr rund elf Millionen Tonnen Lebensmittel im Müll. Ein großer Teil davon stammt aus Restaurants, Bäckereien und Supermärkten, die am Abend übrig gebliebene Ware wegwerfen. Eine App will das ändern: Betriebe können dort Überraschungstüten mit Lebensmitteln anbieten, die sie nicht mehr verkaufen können. Kunden reservieren eine Tüte, holen sie zu einer bestimmten Uhrzeit ab und bezahlen etwa ein Drittel des normalen Preises. Mal sind es Brötchen und ein Stück Kuchen, mal ein ganzes Abendessen. Wer sehr wählerisch ist oder Allergien hat, sollte deshalb vorher besser im Geschäft nachfragen.

Seit dem Start vor fünf Jahren wurden nach Angaben des Unternehmens über 20 Millionen Tüten verkauft. Besonders beliebt sei die App bei Studierenden und jungen Familien. Eine Studentin aus Bremen erzählt, dass sie einmal acht Salate auf einmal bekommen hat. Danach hat sie spontan alle Nachbarn zum Essen eingeladen, und es wurde ein lustiger Abend.

Kritiker merken allerdings an, dass das Grundproblem nicht gelöst wird: Viele Betriebe produzierten weiterhin zu viel. Einige Bäckereien hätten sogar angefangen, extra für die App zu backen. Das Unternehmen bestreitet das und betont, solche Fälle seien Ausnahmen.""",
  [("Mit der App …",["können Kunden übrig gebliebene Lebensmittel billig kaufen.","können Restaurants Lebensmittel bestellen.","bekommen Kunden kostenlos Essen."],"Bolsas sorpresa a un tercio del precio."),
   ("Die Kunden …",["wissen vorher nicht genau, was in der Tüte ist.","bekommen die Tüte nach Hause geliefert.","können jederzeit die Tüte abholen."],"Son «Überraschungstüten» y se recogen a una hora fija."),
   ("Die Kritiker meinen, dass …",["manche Betriebe weiterhin zu viel produzieren.","die App zu teuer ist.","die App nur Studierenden hilft."],"El problema de fondo sigue.")]),
 ("Wenn der Wolf zurückkommt","""Lange galt der Wolf in Deutschland als ausgestorben. Inzwischen leben hier wieder über 1.500 Tiere, vor allem im Osten und Norden des Landes. Was Naturschützer als Erfolg feiern, bereitet vielen Landwirten Sorgen: Immer wieder werden Schafe und Ziegen von Wölfen getötet. In einer Nacht im März verlor ein Schäfer in Brandenburg elf Tiere. Die anderen seien danach so nervös gewesen, dass sie tagelang nicht fressen wollten.

Der Staat zahlt den Tierhaltern zwar eine Entschädigung, wenn nachgewiesen ist, dass ein Wolf verantwortlich war. Außerdem gibt es Geld für spezielle Zäune und Herdenschutzhunde. Doch viele Schäfer sagen, dass die Zäune im hügeligen Gelände kaum aufzubauen seien und die Hunde teuer in der Haltung. Außerdem brauchen Hunde viel Übung, bis sie wissen, was sie tun sollen. Wanderer haben manchmal Angst vor ihnen, wenn sie plötzlich laut bellend am Zaun stehen.

Die Politik diskutiert deshalb, ob einzelne Wölfe, die immer wieder Herden angreifen, leichter geschossen werden dürfen. Naturschutzverbände lehnen das nicht grundsätzlich ab, fordern aber, dass jeder Fall genau geprüft wird.""",
  [("Heute gibt es in Deutschland …",["wieder viele Wölfe.","keine Wölfe mehr.","nur im Süden Wölfe."],"Más de 1.500, sobre todo en el este y el norte."),
   ("Viele Schäfer finden die Schutzmaßnahmen …",["schwer umzusetzen.","sehr einfach und wirksam.","zu billig."],"Vallas difíciles en terreno montañoso y perros caros."),
   ("Die Naturschutzverbände …",["sind unter bestimmten Bedingungen bereit, das Schießen zu akzeptieren.","sind gegen jedes Schießen von Wölfen.","wollen alle Wölfe schießen lassen."],"No lo rechazan por principio, piden revisión de cada caso.")])),
 ("""a  Kinderchor der Musikschule
Für Kinder von 6 bis 10 Jahren, Probe freitags 15 Uhr. Kostenlos. Wir singen Lieder aus aller Welt und treten zweimal im Jahr auf. Kommen Sie einfach zu einer Probe vorbei.

b  Kfz-Werkstatt Huber
Reifenwechsel ohne Termin, Mo–Sa. Winterreifen-Einlagerung möglich. Kommen Sie einfach vorbei, meistens dauert es nicht länger als eine halbe Stunde. Kaffee gibt es bei uns umsonst.

c  Bürgerverein Ost
Sucht Freiwillige für das Straßenfest im September: Aufbau, Getränkestand, Kinderprogramm. Schon zwei Stunden helfen uns sehr. Zum Dank laden wir alle danach zu einem gemeinsamen Grillabend ein.

d  Wohnungsbaugenossenschaft
Neue barrierefreie Wohnungen für Senioren, mit Gemeinschaftsraum. Alle Wohnungen haben einen Aufzug und einen Balkon. Der Einzug ist ab Herbst möglich. Vermietet wird nur an Mitglieder.

e  Physiotherapie Bewegung
Rückenkurs am Abend, Kosten übernimmt die Krankenkasse teilweise. Unter Anleitung lernen Sie Übungen, die Sie auch im Büro machen können. Maximal zehn Personen pro Gruppe.

f  Zahnarztpraxis Weiß
Neue Patienten willkommen, Termine auch am Samstagvormittag. Wir nehmen uns Zeit, auch für Menschen mit Angst. Ein Parkplatz und die Straßenbahn sind direkt vor der Tür.

g  Steuerberatung Klar
Hilfe bei der Steuererklärung für Arbeitnehmer und Rentner. Bringen Sie einfach alle Papiere mit, wir ordnen sie gemeinsam. Beim ersten Gespräch erfahren Sie, was es kostet.

h  Sprachschule Lingua
Business-Englisch für Berufstätige, online, abends. Sie üben E-Mails, Telefongespräche und Präsentationen in Gruppen mit höchstens sechs Personen. Der Einstieg ist jederzeit möglich.

i  Malerbetrieb Farbe
Streichen, Tapezieren, Bodenbeläge. Kostenloser Kostenvoranschlag. Wir arbeiten sauber, stellen Ihre Möbel vorsichtig zur Seite und räumen am Ende alles wieder auf.

j  Schuhmacher Sohle
Reparatur von Schuhen und Taschen, Schlüsseldienst. Die meisten Arbeiten sind schon nach einem Tag fertig. In dringenden Fällen können Sie auch bei uns warten.""",
  ("Sie möchten Ihr Wohnzimmer neu tapezieren lassen und wissen, was es kostet.","i"),
  [("Ihre Absätze sind kaputt.","j","Zapatero."),
   ("Sie arbeiten unter der Woche und brauchen einen Zahnarzt.","f","Citas también el sábado."),
   ("Ihre Kollegin muss für ihren Job Englisch verbessern, kann aber nur abends.","h","Inglés de negocios online por la tarde."),
   ("Sie möchten Ihren Nachbarn helfen, ein Fest zu organisieren.","c","Voluntarios para la fiesta de la calle."),
   ("Sie möchten Ihre Winterreifen montieren lassen, ohne vorher anzurufen.","b","Sin cita."),
   ("Ihre Tochter (8) singt gern.","a","Coro infantil 6–10."),
   ("Sie möchten Ihre Wohnung verkaufen.","0","Nadie compra o vende pisos. 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollten Städte mehr Geld für Radwege ausgeben?“","dafür, mehr Geld für Radwege auszugeben"),
  ("Johannes, 31","Ich fahre jeden Tag mit dem Rad zur Arbeit und fühle mich oft in Lebensgefahr, weil es keinen Radweg gibt. Natürlich muss die Stadt investieren. Letzte Woche hat jemand plötzlich seine Autotür geöffnet, und ich bin gestürzt. Zum Glück hatte ich einen Helm auf. Mein Knie tut aber immer noch weh.",True),
  [("Erika, 66","Ich kann nicht mehr Rad fahren und bin auf mein Auto angewiesen. Warum soll mein Geld in Radwege fließen, die ich nie benutzen werde? Vor meinem Haus sind schon vier Parkplätze verschwunden, und jetzt muss ich mit meinen Einkäufen viel weiter laufen. An Leute in meinem Alter denkt offenbar niemand.",False,"Nein."),
   ("Mehmet, 40","Jeder Radfahrer ist ein Auto weniger im Stau. Davon profitieren auch die Autofahrer. Gute Radwege sind deshalb im Interesse aller. Ich fahre selbst Taxi und merke das jeden Tag. Auf der Straße, die seit letztem Jahr einen breiten Radweg hat, komme ich morgens viel schneller voran als früher.",True,"Ja."),
   ("Claudia Hartmann, 54, Stadträtin","Wir haben dringendere Probleme: Schulen mit kaputten Toiletten und zu wenig Kita-Plätze. Radwege sind schön, aber nicht jetzt. In der Grundschule am Park müssen die Kinder seit Monaten in ein anderes Gebäude gehen, wenn sie auf die Toilette wollen. Das muss zuerst in Ordnung gebracht werden.",False,"Nein: hay prioridades."),
   ("Paul, 19","In meiner Stadt hört der Radweg plötzlich mitten auf der Straße auf. Lieber weniger neue Radwege, aber dafür die bestehenden endlich richtig verbinden – und dafür braucht es mehr Geld. Man steht dann mit seinem Rad zwischen zwei Lastwagen und weiß nicht, wohin. Meine Freundin steigt an dieser Stelle immer ab und schiebt, weil sie Angst hat.",True,"Pide más dinero para conectar: Ja."),
   ("Ingrid, 49","In den Niederlanden sieht man, was möglich ist. Dort fahren auch Kinder und Senioren sicher Rad. Wenn wir das auch wollen, müssen wir endlich mehr investieren. Ich war im Sommer mit meinen Eltern dort, die sind beide über siebzig. Zu Hause fahren sie nie, aber in Utrecht wollten sie gar nicht mehr vom Rad steigen.",True,"Ja: «müssen wir endlich mehr investieren»."),
   ("Wolfgang, 58","Die Radfahrer halten sich sowieso an keine Regeln. Solange das so ist, sehe ich nicht ein, für sie Millionen auszugeben. Gestern ist mir einer bei Rot fast vor das Auto gefahren und hat auch noch geschimpft. Ohne Licht war er natürlich auch unterwegs. Und dafür soll ich bezahlen?",False,"Nein."),
   ("Sarah, 27","Ich fahre gern Rad, aber ehrlich gesagt gibt es bei uns genug Radwege. Das Problem ist eher, dass sie im Winter nicht geräumt werden. Im Januar lag dort zwei Wochen lang Eis, und alle sind auf die Straße ausgewichen. Dafür muss man nichts Neues bauen, da genügt jemand mit einem Besen und etwas Salz.",False,"Hay suficientes: Nein.")]),
 (("Teilnahmebedingungen · Stadtlauf 10 km","""1. Anmeldung
Die Anmeldung ist bis zum 30. April online möglich. Nachmeldungen am Veranstaltungstag kosten 10 € zusätzlich, sofern noch Startplätze frei sind. Ihre Anmeldung wird per E-Mail bestätigt. Die Startnummer können Sie am Tag vor dem Lauf von 14 bis 19 Uhr im Rathaus oder am Morgen des Laufs direkt am Start abholen.

2. Startgebühr
Erwachsene zahlen 25 €, Jugendliche unter 18 Jahren 12 €. In der Gebühr enthalten sind ein Funktions-T-Shirt und die Zeitmessung. Bezahlt wird bei der Anmeldung mit Karte oder per Überweisung. Wasser, Tee und Obst bekommen alle Läuferinnen und Läufer kostenlos an der Strecke und im Ziel.

3. Teilnahme von Jugendlichen
Teilnehmende unter 16 Jahren dürfen nur mit schriftlicher Erlaubnis der Eltern starten. Die Erlaubnis ist beim Abholen der Startnummer abzugeben. Ein Formular dafür finden Sie auf unserer Internetseite. Für Kinder bis 10 Jahre gibt es am Vormittag einen eigenen Lauf über einen Kilometer.

4. Absage durch Teilnehmende
Eine Rückerstattung der Gebühr ist nicht möglich. Der Startplatz kann aber bis zum 10. Mai kostenlos auf eine andere Person übertragen werden. Schreiben Sie uns dazu bitte eine E-Mail mit dem Namen und dem Geburtsdatum der neuen Person. Nach diesem Datum können wir keine Änderungen mehr annehmen.

5. Absage durch den Veranstalter
Muss der Lauf wegen Unwetters abgesagt werden, wird die Gebühr nicht zurückgezahlt. Die Teilnehmenden erhalten jedoch einen Gutschein für den Lauf im nächsten Jahr. Über eine Absage informieren wir so früh wie möglich im Internet und im Radio. Bei leichtem Regen findet der Lauf statt. Bitte achten Sie auf Ihre Gesundheit und starten Sie nur, wenn Sie sich fit fühlen.""","Sie möchten am Stadtlauf teilnehmen."),
  [("Sie melden sich erst am Tag des Laufs an. Sie bezahlen als Erwachsener …",["35 €.","25 €.","10 €."],"25 € + 10 € de recargo."),
   ("Ihr Sohn ist 15. Er …",["braucht eine Erlaubnis von Ihnen.","darf nicht teilnehmen.","bezahlt 25 €."],"Menores de 16 con permiso escrito; paga 12 €."),
   ("Sie sind krank und können nicht laufen. Sie …",["können Ihren Platz einer anderen Person geben.","bekommen das ganze Geld von uns zurück.","bekommen einen Gutschein."],"Se puede transferir gratis hasta el 10 de mayo."),
   ("Wenn der Lauf wegen eines Sturms ausfällt, …",["können Sie im nächsten Jahr ohne neue Gebühr laufen.","bekommen Sie das Geld zurück.","findet er genau eine Woche später auf derselben Strecke statt."],"Vale para el año siguiente.")])),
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

Befürworter argumentieren, dass Kinder heute oft zu früh unter Leistungsdruck geraten. Ein zusätzliches Jahr im Kindergarten gebe ihnen Zeit, sich in Ruhe zu entwickeln. Kritiker halten dagegen, dass es dafür gar nicht genug Kita-Plätze gebe. Außerdem profitierten gerade Kinder aus sozial schwachen Familien davon, möglichst früh in die Schule zu kommen. Eine Grundschullehrerin aus Kassel berichtet, dass manche ihrer Kinder am Anfang noch nie einen Stift richtig gehalten hätten. Andere könnten dagegen schon lesen und langweilten sich im Kindergarten.

Schon heute können Eltern ihre Kinder ein Jahr zurückstellen lassen, wenn ein Arzt bestätigt, dass das Kind noch nicht schulreif ist. Diese Möglichkeit wird nach Angaben des Kultusministeriums immer häufiger genutzt. Für eine Änderung der Regeln wären neue Gesetze nötig. Damit ist frühestens in zwei Jahren zu rechnen, denn die Länder müssen sich zuerst auf eine gemeinsame Linie einigen.""",
  [("Laut der Studie …",["haben ältere Schulanfänger am Anfang bessere Noten.","sollten alle Kinder mit sechs in die Schule.","wiederholen ältere Kinder viel öfter eine Klasse als jüngere."],"Mejores notas y menos repeticiones."),
   ("Die Kritiker meinen, dass …",["Kinder aus ärmeren Familien eher früh in die Schule sollten.","Kinder zu viel Druck haben.","es in den Städten inzwischen viel zu viele Plätze in den Kitas gibt."],"Beneficia a niños de familias desfavorecidas entrar pronto; y faltan plazas."),
   ("Schon jetzt …",["können Kinder unter bestimmten Bedingungen später eingeschult werden.","werden alle Kinder mit sieben eingeschult.","entscheiden allein die Ärzte, wann ein Kind zum ersten Mal in die Schule kommt."],"Con certificado médico se puede retrasar un año; deciden los padres.")]),
 ("Ein Hotel für Insekten","""Auf dem Dach des Rathauses in Bad Kreuznach summt es: Seit dem Frühjahr stehen dort sechs Bienenvölker, und am Rand der Dachterrasse hängen mehrere Insektenhotels aus Holz und Bambus. Das Projekt gehört zu einem Programm der Stadt, mit dem mehr Lebensraum für Insekten geschaffen werden soll.

Betreut werden die Bienen von einem Imker aus dem Ort, der ehrenamtlich zweimal pro Woche nach dem Rechten sieht. Der Honig wird auf dem Wochenmarkt verkauft, das Geld fließt in neue Blühwiesen am Stadtrand. Dort hat die Stadt im letzten Jahr über zwei Hektar Rasen in bunte Blumenwiesen umgewandelt, die nur noch zweimal im Jahr gemäht werden. Kinder aus der Grundschule durften schon zuschauen, wie er die Kästen öffnet, und haben eigene Schutzanzüge bekommen. Gestochen wurde bisher niemand, nur der Bürgermeister, und der lacht heute darüber.

Nicht alle Bürger sind begeistert. Einige beschweren sich, die Wiesen sähen unordentlich aus. Die Stadt will deshalb Schilder aufstellen, die erklären, warum die Wiesen so wild aussehen dürfen. Eine Rentnerin aus der Nachbarschaft hat ihre Meinung schon geändert. Im Juli habe sie dort so viele Schmetterlinge gesehen wie zuletzt als Kind, erzählt sie, und nun komme sie jeden Abend mit ihrer Kamera vorbei.""",
  [("Auf dem Rathausdach …",["leben Bienen.","wächst eine Blumenwiese.","wird Honig verkauft."],"Seis colmenas y hoteles de insectos."),
   ("Der Imker …",["arbeitet ohne Bezahlung.","ist bei der Stadt angestellt.","verkauft den Honig für sich selbst."],"Ehrenamtlich; el dinero va a nuevas praderas."),
   ("Die Stadt will Schilder aufstellen, weil …",["manche Bürger die Wiesen nicht schön finden.","die Wiesen in Zukunft viel öfter gemäht werden sollen.","Bienen gefährlich sind."],"Algunos dicen que parecen desordenadas.")])),
 ("""a  Kochkurs „Orientalische Küche“
Vier Abende, mit Einkauf auf dem Markt. Vegetarische Gerichte. Unsere Köchin kommt aus Marokko und erzählt beim Kochen viel über ihr Land. Rezeptheft und Getränke sind im Preis enthalten.

b  Wanderverein Höhenweg
Geführte Tageswanderungen jeden zweiten Sonntag, auch für Familien mit Kindern. Wir gehen langsam und machen viele Pausen. Treffpunkt ist um 9 Uhr am Bahnhof, Mittagessen bitte selbst mitbringen.

c  Imkerei Honigtopf
Schnupperkurs Bienenhaltung: drei Samstage im Frühjahr. Schutzkleidung bekommen Sie von uns. Am Ende dürfen Sie ein Glas aus eigener Arbeit mit nach Hause nehmen.

d  Nachbarschaftshilfe
Wir suchen Menschen, die älteren Nachbarn beim Einkaufen helfen. Ein bis zwei Stunden pro Woche reichen schon. Wir zahlen Ihnen die Fahrkarte und treffen uns einmal im Monat.

e  Second-Hand-Fahrräder
Geprüfte gebrauchte Räder mit sechs Monaten Garantie. Vom Kinderrad bis zum Rennrad finden Sie bei uns fast alles, nur ohne Motor. Probefahrten sind jederzeit möglich.

f  Yoga am Morgen
Vor der Arbeit: Mo, Mi, Fr 6.30–7.30 Uhr im Stadtpark, bei Regen in der Halle. Alle Übungen sind auch für Ungeübte geeignet. Bringen Sie eine Matte mit, Duschen gibt es im Sportheim nebenan.

g  Spieleabend im Café Würfel
Brettspiele für Erwachsene, jeden Donnerstag, neue Gesichter willkommen. Ab 19 Uhr erklären wir an jedem Tisch ein anderes Spiel. Sie müssen nichts mitbringen und sich nicht anmelden.

h  Gitarrenkurs für Jugendliche
12–16 Jahre, in kleinen Gruppen, Leihgitarren vorhanden. Wir spielen bekannte Lieder aus dem Radio. Der Unterricht ist dienstags um 16 Uhr, in den Ferien ist frei.

i  Stadtgärtnerei
Gemeinschaftsgarten: Beete für Hobbygärtner zu vergeben. Wasser und Werkzeug sind vorhanden. Unsere Gärtnerin zeigt Ihnen gern, was im Frühling in die Erde muss.

j  Erste-Hilfe-Kurs
Für den Führerschein, Samstag 8–16 Uhr. Bitte bringen Sie Ihren Ausweis mit. Die Bescheinigung bekommen Sie direkt am Ende des Tages.""",
  ("Ihr Freund möchte vor der Arbeit Sport machen.","f"),
  [("Ihre Tochter (14) möchte Gitarre spielen, hat aber kein Instrument.","h","Grupo 12–16, guitarras de préstamo."),
   ("Ein Kollege ist neu in der Stadt und möchte abends Leute kennenlernen.","g","Noche de juegos, nuevas caras bienvenidas."),
   ("Sie möchten Gemüse anbauen, haben aber keinen Garten.","i","Huerto comunitario."),
   ("Sie brauchen für Ihre Führerscheinprüfung noch einen Kurs.","j","Primeros auxilios para el carné."),
   ("Ihre Familie möchte am Wochenende in der Natur unterwegs sein.","b","Excursiones guiadas, también familias."),
   ("Ihre Schwester isst kein Fleisch und möchte neue Rezepte lernen.","a","Cocina oriental vegetariana."),
   ("Sie möchten ein neues E-Bike kaufen.","0","Solo bicis de segunda mano. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollte Fleisch teurer werden?“","dafür, dass Fleisch teurer wird"),
  ("Andrea, 37","Billiges Fleisch bedeutet fast immer schlechte Bedingungen für die Tiere. Wenn es teurer wird, essen wir weniger, aber besseres Fleisch. Wir kaufen nur noch einmal in der Woche beim Metzger im Dorf ein. Das Schnitzel kostet dort mehr, aber es schmeckt so gut, dass sich alle schon am Mittwoch auf den Sonntag freuen.",True),
  [("Hans, 61","Für viele Familien mit wenig Geld ist Fleisch jetzt schon ein Luxus. Höhere Preise würden genau die Falschen treffen. Meine Nachbarin hat drei Kinder und rechnet im Supermarkt jeden Euro nach. Wer viel verdient, merkt den Unterschied dagegen gar nicht und kauft einfach weiter wie immer.",False,"Nein."),
   ("Jonas, 24","Ich bin Student und esse kaum Fleisch. Wenn es teurer wird, ist mir das recht – Gemüse ist sowieso gesünder. In meiner WG kochen wir meistens Linsen, Reis und viel Gemüse, das ist billig und macht satt. Nur wenn meine Oma zu Besuch kommt, gibt es bei uns einen Braten.",True,"Ja."),
   ("Marion Keller, 50, Landwirtin","Wir Bauern bekommen für unser Fleisch viel zu wenig Geld. Ein höherer Preis wäre nur fair, wenn er auch wirklich bei uns ankommt. Wir stehen um fünf Uhr auf, auch am Sonntag, und trotzdem haben in unserem Dorf schon drei Betriebe aufgehört. Mein Sohn überlegt noch, ob er den Hof übernehmen will.",True,"Ja, si llega a los ganaderos."),
   ("Kevin, 33","Ich arbeite auf dem Bau und brauche ordentlich etwas zu essen. Ich lasse mir doch nicht vom Staat vorschreiben, was ich esse. Mein Frühstück sind zwei Brötchen mit Wurst, und mittags grillen wir auf der Baustelle. Mit einem Salat im Bauch kann ich keine Steine tragen, das hat mir noch niemand widerlegt.",False,"Nein."),
   ("Dr. Petra Ziegler, Ärztin","Aus medizinischer Sicht essen die meisten Deutschen zu viel Fleisch. Ein höherer Preis könnte helfen, das zu ändern. Viele meiner Patienten essen morgens Wurst, mittags Schnitzel und abends wieder Wurst. Wenn ich ihnen zwei Tage pro Woche ohne Fleisch empfehle, schauen sie mich ganz erschrocken an.",True,"Ja."),
   ("Gerd, 72","Statt die Preise zu erhöhen, sollte man lieber die Tierhaltung kontrollieren. Höhere Preise allein ändern nichts. Ich habe früher selbst Schweine gehalten und weiß, wie es in manchen Ställen aussieht. Da müsste viel öfter jemand vorbeikommen und nachschauen, und zwar ohne vorher anzurufen.",False,"Nein: controles en vez de precios."),
   ("Elif, 28","Ich verstehe die Argumente, aber ich habe drei Kinder. Ich kann mir einfach nicht leisten, dass Lebensmittel noch teurer werden. Letzten Monat waren Milch, Brot und Obst wieder ein paar Cent teurer, und am Ende der Woche ist mein Geldbeutel leer. Von guten Argumenten werden meine Kinder leider nicht satt.",False,"Nein.")]),
 (("Nutzungsbedingungen · Carsharing Stadtmobil","""1. Registrierung
Voraussetzung für die Nutzung ist ein gültiger Führerschein, den Sie seit mindestens einem Jahr besitzen. Die Registrierung kostet einmalig 29 €. Zur Registrierung kommen Sie bitte mit Führerschein und Ausweis in unser Büro am Hauptbahnhof. Danach erhalten Sie Ihre Zugangsdaten für die App. Diese dürfen Sie nicht an andere Personen weitergeben.

2. Buchung
Fahrzeuge können über die App bis zu 30 Tage im Voraus gebucht werden. Eine Stornierung ist bis eine Stunde vor Fahrtbeginn kostenlos. Danach müssen Sie die erste Stunde bezahlen. Wenn Sie länger fahren möchten, können Sie die Buchung unterwegs verlängern, sofern das Auto noch frei ist.

3. Preise
Pro Stunde berechnen wir 3,50 €, zusätzlich 0,30 € pro Kilometer. Benzin ist im Preis enthalten. Tanken Sie unterwegs, bezahlen Sie mit der Tankkarte im Fahrzeug. Die Rechnung kommt am Monatsende per E-Mail. Strafen für falsches Parken oder zu schnelles Fahren bezahlen Sie natürlich selbst.

4. Rückgabe
Das Fahrzeug muss pünktlich an seinem Stellplatz zurückgegeben werden. Bei Verspätung berechnen wir 10 € pro angefangene halbe Stunde. Stellen Sie das Auto mit mindestens einem Viertel vollem Tank ab und schließen Sie alle Fenster. Ist der Stellplatz besetzt, rufen Sie bitte unsere Hotline an.

5. Sauberkeit
Rauchen und der Transport von Tieren ohne Transportbox sind nicht erlaubt. Bei starker Verschmutzung berechnen wir eine Reinigungsgebühr von 50 €. Bitte schauen Sie sich das Auto vor jeder Fahrt kurz an und melden Sie Schäden sofort über die App. Vergessene Gegenstände können Sie eine Woche lang in unserem Büro abholen.""","Sie möchten sich bei einem Carsharing-Anbieter anmelden."),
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
 (("Weniger Geld für Bargeld","""Immer weniger Menschen in Deutschland bezahlen mit Bargeld. Nach einer Untersuchung der Bundesbank wurde im vergangenen Jahr erstmals weniger als die Hälfte aller Einkäufe bar bezahlt. Vor allem bei größeren Beträgen greifen die Kunden inzwischen zur Karte oder zum Smartphone. Beim Bäcker oder auf dem Flohmarkt sind Münzen dagegen noch sehr beliebt. Dort geht es meistens nur um ein paar Euro, und nicht jeder Verkäufer hat ein Kartengerät.

Für die Banken hat das Folgen: Sie schließen immer mehr Geldautomaten, weil deren Betrieb teuer ist. Besonders auf dem Land müssen Menschen deshalb teilweise lange Wege zurücklegen, um Bargeld abzuheben. Einige Supermärkte bieten deshalb an, an der Kasse Geld auszuzahlen. Ein Bewohner aus einem Dorf bei Fulda fährt einmal im Monat dreißig Kilometer mit dem Bus zur nächsten Bank. Er verbinde das inzwischen mit einem Besuch bei seiner Schwester, sagt er.

Verbraucherschützer warnen davor, das Bargeld ganz abzuschaffen. Ältere Menschen kämen mit digitalen Zahlungen oft nicht zurecht, und Bargeld schütze die Privatsphäre: Wer bar bezahlt, hinterlässt keine Daten. Die Bundesbank betont, dass es Bargeld auch in Zukunft geben werde.""",
  [("Im letzten Jahr …",["wurde weniger als die Hälfte der Einkäufe bar bezahlt.","haben alle mit Karte bezahlt.","wurde zum ersten Mal wieder mehr bar bezahlt als in den Jahren davor."],"Por primera vez menos de la mitad."),
   ("Weil es weniger Geldautomaten gibt, …",["kann man in manchen Supermärkten an der Kasse Geld bekommen.","werden neue Banken eröffnet.","bezahlen auf dem Land alle mit Karte."],"Algunos supermercados entregan efectivo en caja."),
   ("Verbraucherschützer finden Bargeld wichtig, weil …",["man damit keine Spuren hinterlässt.","es billiger ist.","Karten oft nicht funktionieren."],"Protege la privacidad.")]),
 ("Mit dem Rollstuhl in die Berge","""Wandern in den Alpen – für Menschen im Rollstuhl schien das lange unmöglich. Ein Verein aus Garmisch-Partenkirchen will das ändern. Er hat spezielle Geländerollstühle angeschafft, die von zwei Helfern gezogen und geschoben werden und auch über steinige Wege fahren können.

Seit zwei Jahren bietet der Verein jeden Sommer Touren an. Die Teilnehmer melden sich vorher an, die Helfer sind Freiwillige, viele davon Studierende aus München. Die Rollstühle werden kostenlos verliehen, nur für die Bergbahn muss man selbst bezahlen. Unterwegs machen alle zusammen eine lange Pause auf einer Hütte. Eine Teilnehmerin aus Augsburg erzählt, sie sei nach ihrem Unfall zwölf Jahre lang nicht mehr auf einem Berg gewesen und habe oben vor Freude geweint.

Die Nachfrage ist größer als das Angebot. Im letzten Sommer mussten viele Interessierte abgelehnt werden, weil es nicht genug Helfer gab. Der Verein sucht deshalb weitere Freiwillige. Besondere Kenntnisse braucht man nicht, nur eine gute Kondition: Eine Tour dauert bis zu sechs Stunden. Vor dem ersten Einsatz üben die Neuen an einem Nachmittag, wie man das Gefährt sicher über Wurzeln und Steine lenkt. Wer mitmachen möchte, kann sich per E-Mail melden.""",
  [("Mit den speziellen Rollstühlen …",["können Menschen mit Behinderung in den Bergen wandern.","kann man allein in die Berge fahren.","kann man ohne fremde Hilfe mit jeder Bergbahn auf den Gipfel fahren."],"Dos ayudantes tiran y empujan por caminos pedregosos."),
   ("Die Teilnehmer …",["müssen die Fahrt mit der Bergbahn bezahlen.","müssen die Rollstühle mieten.","bezahlen die Helfer."],"Las sillas son gratis; el teleférico, no."),
   ("Der Verein sucht Helfer, die …",["körperlich fit sind.","Medizin studieren.","Erfahrung mit Rollstühlen haben."],"No hacen falta conocimientos, solo buena forma física.")])),
 ("""a  Theater im Hof
Improvisationstheater zum Mitmachen, Workshop für Anfänger am Wochenende. Einen Text müssen Sie nicht lernen, denn alles entsteht im Moment. Am Sonntagabend zeigen wir das Ergebnis unseren Freunden.

b  Tierpension Waldblick
Hunde und Katzen in Urlaubsbetreuung, mit großem Auslauf. Sie bekommen jeden Tag ein Foto auf Ihr Handy. Für die Ferien sollten Sie den Platz früh reservieren.

c  Schreibwerkstatt
Kreatives Schreiben: Geschichten und Gedichte, fünf Abende, Leitung: eine Autorin. Sie bekommen zu jedem Text eine persönliche Rückmeldung. Am Ende drucken wir ein kleines Buch mit allen Arbeiten.

d  Fahrradtouren Weinland
Geführte Radtouren mit Weinprobe, auch mit E-Bike. Wir fahren höchstens vierzig Kilometer am Tag und haben viel Zeit. Ihr Gepäck bringt unser Bus zum Hotel.

e  Elternschule
Kurs „Erste Hilfe am Kind“: Was tun bei Fieber, Verbrennungen, Unfällen? Eine Kinderärztin erklärt alles einfach und übt mit Ihnen an einer Puppe. Ihre Kleinen dürfen Sie gern mitbringen.

f  Umzugsfirma Blitz
Komplettservice inklusive Ein- und Auspacken. Auch Klaviertransport. Wir bringen Kartons mit und bauen Schränke und Betten wieder auf. Der Preis steht vorher fest.

g  Fotostudio Moment
Familienfotos im Studio oder draußen, auch Babyfotos. Wir haben viel Geduld, auch wenn jemand nicht stillsitzen will. Die besten zwanzig Bilder bekommen Sie digital.

h  Computerclub 60+
Fotos am Computer bearbeiten und Fotobücher erstellen. Wir treffen uns mittwochs um 10 Uhr. Eigene Geräte sind nicht nötig, aber bringen Sie gern Ihre Bilder mit.

i  Nähcafé
Kleider ändern und reparieren lassen, während Sie Kaffee trinken. Kleine Arbeiten dauern etwa eine halbe Stunde. Unsere Schneiderin berät Sie auch, wenn etwas gar nicht mehr passt.

j  Kanuschule Wildwasser
Kajakkurse für Anfänger, nur Mai–September. Boot, Helm und Anzug bekommen Sie von uns. Im Winter ist die Schule geschlossen, denn der Fluss ist dann zu gefährlich.""",
  ("Ihre Tante (68) möchte aus ihren Urlaubsfotos ein Buch machen.","h"),
  [("Ihre Freunde ziehen um und haben ein Klavier.","f","Mudanza con transporte de piano."),
   ("Sie schreiben gern Geschichten und möchten von einer Profi lernen.","c","Taller de escritura con una autora."),
   ("Sie fahren in Urlaub und können Ihre Katze nicht mitnehmen.","b","Residencia de mascotas."),
   ("Ihre Hose ist zu lang, und Sie haben selbst keine Zeit, sie zu kürzen.","i","Arreglos mientras toma café."),
   ("Sie haben gerade ein Baby bekommen und möchten wissen, was man bei Notfällen tun muss.","e","Primeros auxilios infantiles."),
   ("Sie möchten mit Ihren Eltern Rad fahren und Wein probieren.","d","Rutas en bici con cata."),
   ("Sie möchten im Dezember Kajak fahren lernen.","0","Solo de mayo a septiembre. 0.")]),
 (("In einem Online-Magazin lesen Sie Kommentare zum Thema „Sollte das Wahlalter auf 16 gesenkt werden?“","dafür, dass man schon mit 16 wählen darf"),
  ("Leonie, 17","Die Politik entscheidet über unsere Zukunft, zum Beispiel beim Klima. Es ist nur fair, dass wir mitbestimmen dürfen. Wir müssen schließlich noch sechzig Jahre auf dieser Erde leben. Bei uns in der Schule reden wir oft darüber, aber am Wahltag sitzen wir dann zu Hause und schauen nur zu.",True),
  [("Bernhard, 63","Mit 16 sind die meisten noch nicht reif genug, um die Folgen ihrer Entscheidung zu verstehen. Ich bin dagegen. Wenn ich an mich selbst in diesem Alter denke, dann hatte ich nur Fußball und mein Moped im Kopf. Ich hätte wohl den Kandidaten mit dem schönsten Motorrad gewählt.",False,"Nein."),
   ("Aylin, 34, Lehrerin","Ich erlebe täglich, wie gut informiert viele meiner Schülerinnen und Schüler sind. Manche wissen über Politik mehr als ihre Eltern. Sie sollten unbedingt wählen dürfen. Vor der letzten Wahl haben sie in meiner Klasse die Programme der Parteien verglichen und zwei Stunden lang diskutiert. Ich musste sie am Ende fast aus dem Raum schieben.",True,"Ja: «Sie sollten unbedingt wählen dürfen»."),
   ("Kurt, 45","In einigen Bundesländern darf man bei Kommunalwahlen schon mit 16 wählen, und die Erfahrungen sind gut. Das sollte auch bei Bundestagswahlen gelten. Mein Neffe durfte letztes Jahr zum ersten Mal mitmachen. Er hat vorher alles gelesen und sogar meinen Bruder überredet, wieder hinzugehen, der jahrelang keine Lust mehr hatte.",True,"Ja."),
   ("Nina, 16","Ehrlich gesagt interessiere ich mich noch nicht für Politik, und vielen meiner Freunde geht es genauso. Ich würde lieber mit 18 wählen. Wenn im Fernsehen Politiker reden, schalte ich meistens um. In zwei Jahren ist das vielleicht anders. Bis dahin möchte ich mich lieber um die Schule und meine Band kümmern.",False,"Nein."),
   ("Dr. Thomas Berg, Politikwissenschaftler","Studien zeigen: Wer früh wählt, bleibt oft ein Leben lang politisch interessiert. Das spricht klar für das Wahlrecht ab 16. Außerdem wohnen Jugendliche in diesem Alter meist noch zu Hause und gehen zur Schule. Dort kann man sie gut informieren und gemeinsam mit ihnen über die Wahl sprechen.",True,"Ja."),
   ("Monika, 55","Mit 16 darf man noch keinen Vertrag unterschreiben und kein Auto fahren. Warum soll man dann über die Regierung entscheiden? Meine Enkelin ist sechzehn und ein kluges Mädchen, aber sie vergisst jeden zweiten Tag ihren Schlüssel. Zwei Jahre mehr Erfahrung tun da bestimmt jedem gut.",False,"Nein."),
   ("Erik, 20","Ich hätte mit 16 wahrscheinlich gewählt, was meine Eltern wählen. Das ist doch keine eigene Entscheidung. Beim Abendessen hat mein Vater gesagt, was richtig ist, und ich habe das geglaubt. Erst als ich ausgezogen bin, habe ich angefangen, selbst nachzudenken und auch andere Zeitungen zu lesen.",False,"Nein.")]),
 (("Hausordnung · Kleingartenverein Sonnenland","""1. Ruhezeiten
Lärmende Arbeiten (Rasenmähen, Sägen) sind werktags von 13 bis 15 Uhr sowie nach 19 Uhr und an Sonn- und Feiertagen ganztägig verboten. Auch Musik darf in dieser Zeit nur so laut sein, dass sie im Nachbargarten nicht zu hören ist. Leise Arbeiten wie Gießen oder Pflanzen sind jederzeit möglich.

2. Bepflanzung
Mindestens ein Drittel der Gartenfläche ist für den Anbau von Obst und Gemüse zu nutzen. Bäume dürfen eine Höhe von vier Metern nicht überschreiten. Auf der übrigen Fläche können Sie Blumen pflanzen oder eine Wiese anlegen. Chemische Mittel gegen Unkraut sind im ganzen Verein nicht erlaubt.

3. Gartenlaube
Die Laube darf nicht als dauernde Wohnung genutzt werden. Übernachtungen sind gelegentlich erlaubt. Bevor Sie eine neue Laube bauen oder eine vorhandene vergrößern, brauchen Sie die schriftliche Erlaubnis des Vorstands. Die Größe von 24 Quadratmetern darf dabei nicht überschritten werden.

4. Wasser
Das Wasser wird über einen eigenen Zähler abgerechnet. Im Winter (November bis März) ist die Wasserleitung abgestellt. Bitte sammeln Sie Regenwasser zum Gießen, wenn das möglich ist. Vor dem ersten Frost müssen Sie Ihre Leitungen selbst leeren, damit sie nicht kaputtgehen.

5. Gemeinschaftsarbeit
Jedes Mitglied leistet im Jahr fünf Stunden Gemeinschaftsarbeit, z. B. Hecken schneiden oder Wege pflegen. Für jede nicht geleistete Stunde sind 15 € zu zahlen. Die Termine finden an vier Samstagen statt und werden im Frühjahr am Vereinshaus ausgehängt. Wer krank ist oder aus einem anderen Grund nicht helfen kann, darf auch eine andere Person schicken.""","Sie haben einen Kleingarten gepachtet."),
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

Hauptgrund sind die hohen Mieten in den Städten. Viele junge Familien finden dort keine bezahlbare Wohnung mit genug Platz für Kinder. Möglich wird der Umzug oft dadurch, dass sie zumindest an einigen Tagen von zu Hause arbeiten können. Eine junge Grafikerin, die früher in München auf 45 Quadratmetern gewohnt hat, bezahlt nun für ein ganzes Haus dieselbe Miete. Nur das Kino um die Ecke fehle ihr manchmal, sagt sie.

Nicht alle Regionen profitieren jedoch. Beliebt sind vor allem Dörfer und Kleinstädte, die nicht mehr als eine Stunde von einer Großstadt entfernt sind und einen Bahnanschluss haben. Abgelegene Regionen verlieren dagegen weiter Einwohner. Dort schließen Schulen und Geschäfte, und in manchen Straßen steht jedes dritte Haus leer. Einige Bürgermeister versuchen nun, mit günstigen Grundstücken und schnellem Internet neue Bewohner zu gewinnen.""",
  [("Im letzten Jahr …",["sind mehr junge Leute aus der Stadt aufs Land gezogen als in die Stadt.","sind alle jungen Leute in die Städte gezogen.","sind die Mieten in den Städten gefallen."],"El saldo fue favorable al campo."),
   ("Der Umzug aufs Land ist oft möglich, weil …",["man teilweise von zu Hause arbeiten kann.","es auf dem Land inzwischen mehr und bessere Arbeit gibt.","die Firmen aufs Land ziehen."],"Teletrabajo parcial."),
   ("Besonders beliebt sind Orte, die …",["nicht weit von einer Großstadt liegen.","ganz abgelegen sind.","keinen Bahnhof haben."],"A menos de una hora y con tren.")]),
 ("Lernen mit dem Großvater","""Am Gymnasium Rosenhöhe in Bielefeld gibt es ein ungewöhnliches Fach: „Generationen“. Einmal pro Woche besuchen Schülerinnen und Schüler der zehnten Klasse ein Seniorenheim in der Nachbarschaft. Dort spielen sie mit den Bewohnern, helfen ihnen mit dem Smartphone oder hören sich ihre Lebensgeschichten an. Manchmal kochen sie auch zusammen. Dann erklärt eine Bewohnerin zum Beispiel, wie ihre Mutter früher Brot gebacken hat, und die Jugendlichen dürfen den Teig kneten und natürlich auch probieren.

Die Idee entstand, als eine Lehrerin bemerkte, dass viele Jugendliche kaum Kontakt zu älteren Menschen hatten. Manche hatten ihre Großeltern nie kennengelernt oder sahen sie nur selten, weil sie weit entfernt wohnen.

Am Ende des Schuljahres schreiben die Jugendlichen einen Bericht über eine Person, die sie im Heim kennengelernt haben. Einige dieser Texte wurden letztes Jahr in einem kleinen Buch veröffentlicht. Viele Schüler besuchen „ihre“ Senioren auch nach dem Ende des Projekts weiter. Eine Schülerin fährt inzwischen fast jeden Sonntag hin, um mit einem 88-jährigen Herrn Schach zu spielen. Gewonnen habe sie noch nie, sagt sie, aber sie werde langsam besser.""",
  [("Im Fach „Generationen“ …",["verbringen Jugendliche Zeit mit älteren Menschen.","lernen Jugendliche, wie man Senioren pflegt.","besuchen Senioren die Schule."],"Visitan una residencia."),
   ("Die Lehrerin hatte die Idee, weil …",["viele Jugendliche wenig Kontakt zu Älteren hatten.","die Senioren aus dem Heim sich das gewünscht hatten.","die Schüler das Heim kannten."],"Muchos no tenían contacto con mayores."),
   ("Nach dem Projekt …",["bleiben viele Jugendliche mit den Senioren in Kontakt.","schreiben alle Schüler ein Buch.","arbeiten viele Schüler im Seniorenheim."],"Siguen visitándolos.")])),
 ("""a  Stadtbibliothek
Vorlesestunde für Kinder von 3 bis 6 Jahren, jeden Mittwoch 16 Uhr. Danach wird gemalt oder gebastelt. Eltern können in der Zeit in unserem Café warten. Der Eintritt ist frei.

b  Kunstschule Pinsel
Malkurse für Erwachsene, auch für Menschen, die nie gemalt haben. Unsere Lehrerin zeigt Ihnen zuerst einfache Techniken. Farben, Pinsel und Papier stellen wir zur Verfügung.

c  Volkshochschule
Kurs „Deutsch für den Beruf“, Niveau B2, abends. Sie üben Gespräche mit Kollegen, Telefonieren und Berichte. Ein kurzer Test vor dem Kurs ist notwendig.

d  Fitnessstudio Vital
Probetraining kostenlos, Kinderbetreuung während des Trainings. Moderne Geräte, viele Kurse und eine kleine Sauna warten auf Sie. Unsere Betreuerinnen spielen mit Kindern ab einem Jahr.

e  Seniorentreff
Tanznachmittag jeden Dienstag mit Live-Musik, Kaffee und Kuchen. Partner müssen Sie nicht mitbringen, bei uns findet sich immer jemand. Der Eintritt kostet vier Euro.

f  Reisebüro Fernweh
Gruppenreisen für Alleinreisende, auch ohne Einzelzimmerzuschlag. Sie reisen mit höchstens fünfzehn Personen und einer erfahrenen Leitung. Vor der Abfahrt lernen sich alle bei einem Abendessen kennen.

g  Schuldnerberatung
Kostenlose Beratung bei Geldproblemen, Termin nötig. Wir ordnen mit Ihnen Ihre Briefe und Rechnungen. Alles, was Sie uns erzählen, bleibt unter uns.

h  Hundefriseur Wuff
Waschen, Schneiden, Krallen schneiden. Auch ängstliche Tiere sind bei uns in guten Händen. Bitte rufen Sie an, wir arbeiten nur nach Termin.

i  Repair-Café
Elektrogeräte und Fahrräder reparieren, jeden letzten Samstag im Monat. Unsere freiwilligen Helfer arbeiten mit Ihnen zusammen und erklären jeden Schritt. Sie zahlen nur neue Teile.

j  Gemeinschaftsgarten Grün
Mitmachen erwünscht! Gartenwerkzeug wird gestellt. Jeden Donnerstag ab 17 Uhr pflanzen und ernten wir gemeinsam. Was wächst, wird unter allen geteilt.""",
  ("Ihre Kollegin muss für ihre Arbeit besser Deutsch sprechen.","c"),
  [("Ihr Onkel ist verwitwet und möchte gern verreisen, aber nicht allein.","f","Viajes en grupo para quien viaja solo."),
   ("Ihre Mutter (72) tanzt gern.","e","Baile los martes."),
   ("Sie möchten Sport machen, wissen aber nicht, wer in der Zeit auf Ihren kleinen Sohn aufpasst.","d","Gimnasio con cuidado infantil."),
   ("Ein Freund hat noch nie gemalt, möchte es aber probieren.","b","Pintura para adultos principiantes."),
   ("Ihr Toaster ist kaputt.","i","Repair-Café."),
   ("Ihre Tochter (5) hört gern Geschichten.","a","Lectura para 3–6."),
   ("Sie möchten Ihren Hund trainieren lassen.","0","Solo peluquería canina. 0.")]),
 (("In einer Zeitung lesen Sie Meinungen zum Thema „Sollte Sonntagsarbeit verboten werden?“","dafür, Sonntagsarbeit möglichst zu verbieten"),
  ("Gertrud, 66","Der Sonntag gehört der Familie. Wenn alle am Sonntag arbeiten müssen, gibt es keinen gemeinsamen freien Tag mehr. Bei uns kommen dann Kinder und Enkel zum Kaffee, und das geht nur, weil alle Zeit haben. Unter der Woche würde ich sie nie zusammen an einen Tisch bekommen.",True),
  [("Ali, 31, Kellner","Ich arbeite gern am Sonntag, weil ich dann mehr verdiene. Unter der Woche habe ich dafür frei. Ein Verbot würde mir schaden. Am Dienstag, wenn alle anderen im Büro sitzen, gehe ich schwimmen und habe das ganze Bad für mich. Und die Gäste sind am Sonntag auch besser gelaunt.",False,"Nein."),
   ("Christine, 48, Krankenschwester","Krankenhäuser müssen natürlich auch sonntags arbeiten. Aber Geschäfte? Die sollten zu bleiben. Bei uns auf der Station geht es um kranke Menschen, da ist das selbstverständlich. Eine neue Hose kann man dagegen auch am Montag kaufen, dafür muss niemand seine Familie allein lassen.",True,"Ja, salvo lo imprescindible."),
   ("Frank, 39","Ich finde, jeder sollte selbst entscheiden, wann er arbeitet und einkauft. Der Staat muss sich da nicht einmischen. Der eine möchte in die Kirche gehen, der andere lieber Fahrrad fahren und der Dritte eben arbeiten. Solange niemand gezwungen wird, sehe ich darin überhaupt kein Problem.",False,"Nein."),
   ("Pfarrer Michael Roth","Der Mensch braucht einen Tag der Ruhe. Die immer weiter wachsende Sonntagsarbeit macht mir große Sorgen. In meiner Gemeinde sehe ich Familien, in denen immer mindestens einer fehlt. Zum Sommerfest konnten wir dieses Jahr keinen Termin finden, an dem alle Helfer frei hatten.",True,"Ja."),
   ("Jessica, 22, Studentin","Ohne Sonntagsjobs könnte ich mein Studium nicht finanzieren. Für Leute wie mich wäre ein Verbot eine Katastrophe. Von Montag bis Freitag habe ich Vorlesungen und Labor, da bleibt gar keine andere Zeit. Am Sonntag stehe ich in einer Bäckerei am Bahnhof, und davon bezahle ich mein Zimmer.",False,"Nein."),
   ("Uwe, 57","Früher hatten wir den Sonntag frei und haben trotzdem gut gelebt. Heute rennen alle nur noch dem Geld hinterher. Ich wäre für strengere Regeln. Mein Vater hat nach dem Essen eine Stunde geschlafen, danach sind wir alle spazieren gegangen. Meine Tochter dagegen bekommt am Samstagabend eine Nachricht, dass sie am nächsten Morgen kommen soll.",True,"Ja."),
   ("Lara, 35","Ich arbeite in der IT und manchmal muss ich am Sonntag ein Problem lösen. Das gehört einfach dazu. Neulich saß ich mit dem Laptop auf dem Spielplatz und habe einen Server neu gestartet, während mein Sohn gerutscht ist. Dafür bin ich dann am Montag erst um elf ins Büro gegangen.",False,"Nein.")]),
 (("Teilnahmebedingungen · Sprachreise nach Malta","""1. Leistungen
Im Preis enthalten sind 20 Unterrichtsstunden pro Woche, Unterkunft in einer Gastfamilie mit Halbpension sowie der Transfer vom und zum Flughafen. Der Flug ist nicht enthalten. Auch das Lehrbuch und ein Stadtrundgang am ersten Tag gehören dazu. Weitere Ausflüge können Sie vor Ort buchen. Bitte nennen Sie uns Ihre Ankunftszeit, sobald Sie die Reise gebucht haben.

2. Unterkunft
Die Unterbringung erfolgt im Doppelzimmer mit einem anderen Teilnehmer. Ein Einzelzimmer ist gegen einen Aufpreis von 80 € pro Woche möglich. Alle Familien wohnen höchstens dreißig Minuten von der Schule entfernt. Wenn Sie etwas nicht essen dürfen, teilen Sie uns das bitte schon bei der Anmeldung mit.

3. Altersgrenze
Teilnehmende müssen mindestens 18 Jahre alt sein. Für Jugendliche zwischen 14 und 17 Jahren bieten wir ein eigenes Programm an. Dieses findet in einem anderen Gebäude statt und wird rund um die Uhr betreut. Informationen dazu schicken wir Ihnen gern zu.

4. Einstufung
Vor Kursbeginn ist online ein Einstufungstest zu machen. Wer den Test nicht macht, wird am ersten Kurstag eingestuft und verliert dadurch einen Teil des Unterrichts. Den Link bekommen Sie zwei Wochen vor der Abreise. Der Test dauert etwa vierzig Minuten. In einer Gruppe lernen höchstens zwölf Personen mit ähnlichen Kenntnissen.

5. Zertifikat
Am Ende des Kurses erhalten alle Teilnehmenden, die mindestens 80 % des Unterrichts besucht haben, ein Zertifikat. Darauf stehen Ihr Niveau und die Zahl der Stunden. Wer krank ist, sollte sich im Büro der Schule melden und später ein ärztliches Attest zeigen.""","Sie möchten eine Sprachreise buchen."),
  [("Was müssen Sie selbst organisieren?",["den Flug","den Weg vom Flughafen","das Abendessen"],"El vuelo no está incluido."),
   ("Sie möchten allein in einem Zimmer schlafen. Sie …",["müssen mehr bezahlen.","bekommen das automatisch.","können das nicht."],"80 € más por semana."),
   ("Ihre Tochter ist 16. Sie …",["kann an einem anderen Programm teilnehmen.","kann mit Ihnen den Kurs machen.","darf in diesem Alter noch nicht nach Malta reisen."],"Programa propio para 14–17."),
   ("Ein Zertifikat bekommen Sie, wenn Sie …",["regelmäßig am Unterricht teilgenommen haben.","den Einstufungstest gemacht haben.","am Ende des Kurses eine schriftliche Prüfung bestanden haben."],"Al menos 80 % de asistencia.")])),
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
 (("Pflanzen auf dem Balkon gegen Hitze","""In vielen Großstädten wird es im Sommer immer heißer. Besonders in dicht bebauten Vierteln steigen die Temperaturen nachts kaum unter 25 Grad. Forscher der Technischen Universität Berlin haben nun untersucht, wie Bewohner selbst etwas dagegen tun können. Viele Menschen schlafen dann schlecht, und besonders für ältere Leute kann die Hitze gefährlich werden. Eine Klimaanlage ist teuer und verbraucht viel Strom.

Ihr Ergebnis: Pflanzen auf Balkonen und an Fassaden können die Temperatur in der Wohnung um bis zu drei Grad senken. Am wirksamsten seien Kletterpflanzen wie wilder Wein oder Efeu, die die Hauswand vor direkter Sonne schützen. Aber auch große Blumenkästen und Kübelpflanzen helfen.

Einige Städte unterstützen die Bürger bereits. In Hamburg gibt es zum Beispiel Zuschüsse von bis zu 1.000 Euro für begrünte Fassaden. Voraussetzung ist allerdings, dass der Hauseigentümer zustimmt – und das ist nicht immer leicht, weil manche befürchten, die Pflanzen könnten die Wand beschädigen. Außerdem braucht man Geduld. Bis eine Kletterpflanze die ganze Wand bedeckt, vergehen meistens mehrere Jahre. In dieser Zeit muss sie regelmäßig Wasser bekommen, vor allem in trockenen Wochen.""",
  [("Die Forscher haben untersucht, …",["wie Menschen ihre Wohnungen kühler machen können.","warum Städte heißer werden.","welche Pflanzen in der Wohnung am schönsten aussehen und wenig Wasser brauchen."],"Qué pueden hacer los vecinos contra el calor."),
   ("Am besten helfen …",["Pflanzen, die an der Wand hochwachsen.","kleine Blumen auf dem Fensterbrett.","Bäume vor dem Haus."],"Trepadoras como hiedra o parra virgen."),
   ("Um in Hamburg Geld zu bekommen, …",["muss der Besitzer des Hauses einverstanden sein.","muss man den Balkon renovieren.","muss man seit mindestens zwei Jahren in einem neuen Haus wohnen."],"Se necesita el permiso del propietario.")]),
 ("Ein Kaufhaus für Gebrauchtes","""In Tübingen hat das erste Kaufhaus Deutschlands eröffnet, in dem es ausschließlich gebrauchte Waren gibt. Auf drei Etagen werden Möbel, Kleidung, Bücher, Elektrogeräte und Spielsachen verkauft – alles Dinge, die Bürger abgegeben haben.

Betrieben wird das Kaufhaus von der Stadt gemeinsam mit einem sozialen Verein. Dort arbeiten auch Menschen, die lange arbeitslos waren und hier eine neue Chance bekommen. Elektrogeräte werden vor dem Verkauf in einer eigenen Werkstatt geprüft und, wenn nötig, repariert. Dafür gibt es ein Jahr Garantie. Einer von ihnen ist Mehmet Aydin, der früher Fernseher repariert hat. Nach drei Jahren ohne Stelle steht er jetzt wieder jeden Morgen an seinem Werktisch und hat sogar schon einen Praktikanten.

Das Angebot kommt gut an: In den ersten drei Monaten kamen über 40.000 Kunden. Nicht nur Menschen mit wenig Geld kaufen hier ein, sondern auch viele, die bewusst nachhaltig leben wollen. Die Stadt hofft, dass so auch weniger Sperrmüll anfällt. Und manchmal findet man dort etwas ganz Besonderes: Eine Kundin entdeckte in einem Regal genau das Puppenhaus, das ihre Eltern vor vielen Jahren weggegeben hatten. Sie hat es natürlich sofort mitgenommen.""",
  [("Im Kaufhaus …",["gibt es nur Sachen, die schon jemand benutzt hat.","kann man Sachen tauschen.","gibt es neue Möbel zu günstigen Preisen."],"Exclusivamente artículos usados."),
   ("Die Elektrogeräte …",["werden vorher kontrolliert.","sind alle neu.","haben keine Garantie."],"Revisados en un taller propio, con garantía de un año."),
   ("Die Kunden …",["kommen aus verschiedenen Gründen.","haben alle wenig Geld.","sind vor allem Studierende aus der Stadt."],"Tanto gente con poco dinero como gente que quiere consumir sostenible.")])),
 ("""a  Ferienwohnung Seeblick
Für 2–4 Personen, Haustiere erlaubt, Mindestaufenthalt eine Woche. Nur fünfzig Meter bis zum Wasser, mit kleiner Küche und Terrasse. Bettwäsche und Handtücher sind im Preis enthalten.

b  Jugendherberge Burg
Klassenfahrten und Gruppenreisen, Programm mit Ritterspielen. Vollpension und Zimmer für vier bis acht Personen. Lehrkräfte bekommen ein eigenes Zimmer, Lunchpakete sind möglich.

c  Hotel Bergfrieden
Wellnesshotel nur für Erwachsene, Massage und Yoga inklusive. Genießen Sie die Ruhe, ein großes Schwimmbad und feine Küche. Unser Paket für zwei Nächte ist besonders beliebt.

d  Campingplatz Waldsee
Stellplätze für Wohnmobile, Strom und Wasser, ganzjährig geöffnet. Duschen und Toiletten sind beheizt. In unserem kleinen Laden bekommen Sie jeden Morgen frische Brötchen.

e  Pension Stadtmitte
Günstige Einzelzimmer für Geschäftsreisende, Frühstück ab 6 Uhr. Nur drei Minuten vom Bahnhof entfernt, mit schnellem Internet und Schreibtisch in jedem Zimmer. Rechnung auf Wunsch per E-Mail.

f  Bauernhofurlaub Familie Huber
Kinder helfen im Stall, Ponyreiten inklusive. Nur in den Ferien. Sie wohnen in gemütlichen Zimmern über der alten Scheune. Morgens gibt es Milch und Eier von unseren Tieren.

g  Berghütte Gipfelglück
Übernachtung im Schlafsaal, nur für Wanderer mit Reservierung. Der Aufstieg dauert etwa vier Stunden. Abends kocht der Wirt für alle, um 22 Uhr geht das Licht aus.

h  Hausboot Havel
Boot mieten ohne Führerschein, für bis zu sechs Personen. Vor der Abfahrt üben Sie eine Stunde mit unserem Personal. Küche, Dusche und sogar ein Grill sind an Bord.

i  Schlosshotel
Hochzeiten und Feiern mit bis zu 150 Gästen, eigene Kapelle. Unser Team plant mit Ihnen das Menü, die Musik und die Blumen. Besichtigung nur nach Anmeldung.

j  Seniorenreisen Sonnenschein
Betreute Reisen mit Arzt an Bord, Busreisen in ganz Europa. Wir holen Sie zu Hause ab und tragen Ihr Gepäck. Die Tagesprogramme sind ruhig und haben viele Pausen.""",
  ("Ihre Kollegin muss oft beruflich in die Stadt und sucht ein günstiges Zimmer.","e"),
  [("Ihre Großeltern möchten verreisen, aber nur mit medizinischer Begleitung.","j","Viajes con médico a bordo."),
   ("Sie wollen mit Ihrem Hund eine Woche am See verbringen.","a","Admite mascotas, mínimo una semana."),
   ("Eine Lehrerin plant mit ihrer Klasse einen Ausflug mit Übernachtung.","b","Viajes escolares."),
   ("Freunde möchten mit ihrem Wohnmobil im Winter Urlaub machen.","d","Camping abierto todo el año."),
   ("Sie möchten mit fünf Freunden auf dem Wasser Urlaub machen.","h","Casa flotante hasta seis personas."),
   ("Ihr Bruder möchte im Schloss heiraten.","i","Bodas con capilla."),
   ("Sie möchten mit Ihren Kindern (3 und 6) ein ruhiges Wellnesswochenende machen.","0","El hotel wellness es solo para adultos. 0.")]),
 (("In einem Forum lesen Sie Meinungen zum Thema „Sollten Schulen Uniformen einführen?“","für Schuluniformen"),
  ("Maria, 42","In der Klasse meiner Tochter gibt es einen richtigen Wettbewerb um teure Markenkleidung. Mit einer Uniform wäre dieses Problem gelöst. Vor den Sommerferien wollte sie unbedingt Schuhe für 180 Euro haben, weil alle anderen sie schon hatten. Wir hatten deswegen eine ganze Woche lang jeden Abend Streit.",True),
  [("Lukas, 15","Ich will selbst entscheiden, was ich anziehe. Kleidung ist ein Teil meiner Persönlichkeit. Ich trage zum Beispiel gern alte Hemden von meinem Opa. Manche lachen darüber, aber das ist mir egal. In einer blauen Jacke wie alle anderen würde ich mich nicht wohlfühlen.",False,"Nein."),
   ("Herr Schulz, 58, Schulleiter","Wir haben vor drei Jahren einheitliche T-Shirts eingeführt. Seitdem fühlen sich die Schüler mehr als Gemeinschaft. Ich kann das nur empfehlen. Die Farbe haben die Jugendlichen damals selbst ausgesucht, das war uns wichtig. Bei Ausflügen finde ich meine Gruppen jetzt auch im größten Bahnhof sofort wieder.",True,"Ja."),
   ("Sabrina, 36","Eine Uniform kostet auch Geld, und Kinder wachsen schnell. Für Familien mit wenig Geld wäre das eine zusätzliche Belastung. Ich habe drei Söhne, und der älteste ist dieses Jahr zehn Zentimeter gewachsen. Normale Hosen bekomme ich gebraucht von Freunden, das ginge mit einer Schulkleidung nicht mehr.",False,"Nein."),
   ("Kim, 17","Ehrlich gesagt fände ich es praktisch. Morgens nicht überlegen müssen, was man anzieht – das spart Zeit und Nerven. Im Moment stehe ich oft zwanzig Minuten vor dem Schrank, verpasse dann den Bus und habe am Ende doch wieder denselben grauen Pullover an. Das ist eigentlich verrückt.",True,"Ja."),
   ("Dr. Anna Hoffmann, Psychologin","Mobbing wegen Kleidung verschwindet nicht durch Uniformen, es verlagert sich nur auf Schuhe, Handys oder Frisuren. Besser wäre es, in der Klasse offen darüber zu sprechen, warum jemand geärgert wird. In meiner Praxis erlebe ich immer wieder, dass es dabei um ganz andere Dinge geht.",False,"Nein."),
   ("Thomas, 49","Ich war auf einer Schule in England und hatte eine Uniform. Das war für mich nie ein Problem, im Gegenteil: Wir waren stolz darauf. Auch zu Hause gab es deshalb nie Diskussionen. Und am Wochenende haben wir uns doppelt gefreut, wenn wir unsere eigenen Sachen anziehen durften. Meine alte Krawatte habe ich heute noch.",True,"Ja."),
   ("Jana, 14","Bei uns gibt es keine Uniform, aber ich finde es auch so okay. Ich sehe keinen Grund, etwas zu ändern. In unserer Klasse zieht jeder an, was er will, und niemand sagt etwas dazu. Meine Freundin trägt immer Schwarz, ich mag bunte Sachen, und wir sitzen trotzdem nebeneinander.",False,"Nein.")]),
 (("Regeln für die Nutzung · Gemeinschaftsraum Wohnanlage Lindenstraße","""1. Reservierung
Der Gemeinschaftsraum kann von allen Mietern für private Feiern reserviert werden. Die Reservierung erfolgt über die Liste beim Hausmeister, höchstens drei Monate im Voraus. Bitte tragen Sie Ihren Namen, das Datum und die Zahl der Gäste ein. Es dürfen höchstens vierzig Personen im Raum sein. Können Sie den Termin nicht wahrnehmen, streichen Sie ihn bitte frühzeitig.

2. Kosten
Die Nutzung ist kostenlos. Es wird jedoch eine Kaution von 100 € verlangt, die nach der Kontrolle des Raums zurückgezahlt wird. Das Geld geben Sie beim Abholen des Schlüssels ab. Ist etwas kaputt oder schmutzig, wird ein Teil davon einbehalten.

3. Zeiten
Feiern müssen um 22 Uhr enden. Am Freitag und Samstag ist eine Verlängerung bis 24 Uhr möglich, wenn die Fenster geschlossen bleiben. An den übrigen Tagen gibt es keine Ausnahmen, auch nicht vor Feiertagen. Bitte verlassen Sie das Haus leise und sprechen Sie nicht laut im Treppenhaus.

4. Reinigung
Der Raum ist bis 12 Uhr am folgenden Tag gereinigt zu übergeben. Putzmittel stehen im Schrank zur Verfügung. Dazu gehören auch die Küche und die Toilette. Stühle und Tische sind wieder an ihren Platz zu stellen. Ihren Müll nehmen Sie bitte mit und werfen ihn in die eigenen Tonnen.

5. Musik
Musik ist nur in Zimmerlautstärke erlaubt. Die Nutzung einer Musikanlage ist nicht gestattet. Bei Beschwerden der Nachbarn kann der Hausmeister eine Feier beenden. Wer sich wiederholt nicht an die Regeln hält, darf den Raum ein Jahr lang nicht mehr reservieren.""","Sie möchten in Ihrer Wohnanlage eine Feier machen."),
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
 (("Ärzte auf dem Land fehlen","""In vielen ländlichen Regionen Deutschlands wird es immer schwieriger, einen Hausarzt zu finden. Nach Angaben der Kassenärztlichen Vereinigung sind derzeit über 5.000 Hausarztpraxen unbesetzt, die meisten davon auf dem Land. Viele Ärzte gehen in den nächsten Jahren in Rente, und junge Mediziner bleiben lieber in der Stadt. In manchen Orten hängt an der Tür nur noch ein Zettel mit der Adresse des nächsten Kollegen. Der nimmt oft keine neuen Patienten mehr an, weil sein Wartezimmer schon voll ist.

Um das zu ändern, haben mehrere Bundesländer eine sogenannte Landarztquote eingeführt. Ein Teil der Medizinstudienplätze wird an Bewerber vergeben, die sich verpflichten, nach dem Studium mindestens zehn Jahre auf dem Land zu arbeiten. Dafür brauchen sie keine Spitzennoten im Abitur.

Einige Gemeinden versuchen es mit eigenen Ideen: Sie bauen Praxen und vermieten sie günstig, oder sie helfen den Partnern der Ärzte bei der Jobsuche. Ob das reicht, ist unklar. Experten fordern außerdem mehr Telemedizin, damit Patienten nicht für jede Kleinigkeit weit fahren müssen. Eine junge Ärztin, die vor zwei Jahren aus Hannover in ein Dorf gezogen ist, möchte nicht mehr zurück. Ihre Patienten bringen ihr Äpfel und Eier mit, und sie kennt fast alle mit Namen.""",
  [("Viele Praxen auf dem Land sind leer, weil …",["junge Ärzte lieber in der Stadt arbeiten.","es zu viele Ärzte gibt.","die Patienten lieber zu Ärzten in die Stadt fahren."],"Los jóvenes prefieren la ciudad y muchos se jubilan."),
   ("Bei der Landarztquote …",["müssen Studierende später auf dem Land arbeiten.","bekommen Landärzte mehr Geld.","müssen Bewerber sehr gute Noten haben."],"Se comprometen a 10 años en zona rural; no necesitan notas altas."),
   ("Manche Gemeinden …",["unterstützen auch die Familien der Ärzte.","bezahlen jungen Menschen das ganze Studium.","haben schon genug Ärzte."],"Ayudan a la pareja a encontrar trabajo.")]),
 ("Kino im Altersheim","""Einmal im Monat verwandelt sich der Speisesaal des Seniorenheims „Haus Abendsonne“ in Freiburg in einen Kinosaal. Dann werden die Tische zur Seite geschoben, eine große Leinwand aufgebaut und Popcorn verteilt. Gezeigt werden meistens alte Filme aus den 1950er- und 1960er-Jahren, die die Bewohner aus ihrer Jugend kennen. Am Eingang bekommt jeder eine richtige Eintrittskarte, die eine Pflegerin mit einer kleinen Zange locht. Bezahlen muss man dafür nichts, aber es gehört einfach dazu.

Organisiert wird das Kino von einer Gruppe Studierender der Universität Freiburg. Die Idee entstand, als einer von ihnen seine Großmutter im Heim besuchte und merkte, wie wenig Abwechslung es dort gab. Zuerst brachte er nur seinen Laptop und ein paar Stühle mit. Zur ersten Vorstellung kamen sechs Zuschauer. Heute sind es über fünfzig, und wer spät kommt, muss hinten sitzen.

Für viele Bewohner ist der Kinoabend der Höhepunkt des Monats. Manche singen bei bekannten Liedern mit, andere erzählen nach dem Film, wo sie ihn zum ersten Mal gesehen haben. Die Studierenden wollen das Projekt jetzt auf weitere Heime ausweiten, suchen dafür aber noch Unterstützer, die Technik spenden.""",
  [("Im Seniorenheim werden …",["vor allem Filme gezeigt, die die Bewohner von früher kennen.","nur neue Filme gezeigt, die gerade auch im Kino in der Stadt laufen.","jede Woche Filme gezeigt."],"Películas de los 50 y 60, una vez al mes."),
   ("Die Idee hatte …",["ein Student, dessen Großmutter dort wohnt.","die Leiterin des Heims nach einer Reise.","eine Bewohnerin."],"Visitaba a su abuela."),
   ("Die Studierenden brauchen …",["Hilfe, um mehr Heime zu besuchen.","mehr Popcorn.","neue Filme, die für Senioren passen."],"Buscan quien done equipos técnicos.")])),
 ("""a  Ferienkurs Programmieren
Für Kinder von 9 bis 13 Jahren: eigene Spiele programmieren, eine Woche in den Sommerferien. Laptops sind vorhanden, Vorkenntnisse braucht niemand. Am Freitag zeigen die Kinder ihren Eltern, was sie gemacht haben.

b  Elternberatung
Hilfe bei Problemen in der Pubertät, kostenlos und vertraulich. Unsere Psychologinnen sprechen mit Ihnen allein oder mit der ganzen Familie. Termine sind meist innerhalb einer Woche möglich.

c  Fahrradwerkstatt für Kinder
Kinder lernen, ihr Fahrrad selbst zu reparieren. Samstags. Bitte das eigene Rad mitbringen, Werkzeug haben wir genug. Eltern dürfen zuschauen, aber nicht helfen.

d  Schwimmverein
Seepferdchen-Kurse für Kinder ab 5 Jahren. Warteliste! Der Unterricht ist zweimal pro Woche in der Halle am Ring. Jüngere können wir leider noch nicht aufnehmen.

e  Musikschule
Instrumentenkarussell: Kinder ab 6 probieren in einem Jahr vier Instrumente aus. Danach fällt die Entscheidung leichter. Die Instrumente gehören der Schule und dürfen zum Üben mit nach Hause.

f  Theaterwerkstatt
Für Jugendliche ab 14: Wir schreiben und spielen unser eigenes Stück. Ein Schauspieler unterstützt uns bei den Proben. Im Juni zeigen wir das Ergebnis drei Mal vor Publikum.

g  Kindergeburtstag im Museum
Rätseltour durch das Naturkundemuseum mit Dinosauriern, für 6- bis 10-Jährige. Danach gibt es Saft und Kuchen in unserem Café. Bitte melden Sie sich mindestens drei Wochen vorher an.

h  Nachhilfe Mathe
Einzelunterricht für Oberstufenschüler, Prüfungsvorbereitung. Unser Lehrer hat selbst viele Jahre an einem Gymnasium gearbeitet. Unterricht bei uns oder online.

i  Kinderkochschule
Kochen für Kinder ab 8, gesund und lecker, Mittwochnachmittag. Alle schneiden, rühren und probieren selbst. Am Schluss wird zusammen gegessen, und jedes Kind bekommt ein kleines Rezeptheft.

j  Waldjugend
Natur entdecken mit Förster: Tiere beobachten, Bäume pflanzen, ab 10 Jahren. Wir treffen uns jeden zweiten Samstag bei jedem Wetter. Wichtig sind gute Schuhe und Kleidung, die schmutzig werden darf.""",
  ("Ihr Neffe (11) spielt gern Computerspiele und möchte selbst eins machen.","a"),
  [("Ihre Tochter (15) möchte auf der Bühne stehen.","f","Teatro juvenil desde 14."),
   ("Ihr Sohn (7) liebt Dinosaurier und hat bald Geburtstag.","g","Cumpleaños en el museo con dinosaurios."),
   ("Ihre Freundin hat Probleme mit ihrem 14-jährigen Sohn und braucht Rat.","b","Asesoramiento para padres."),
   ("Ihr Kind (6) weiß noch nicht, welches Instrument es lernen möchte.","e","Prueba cuatro instrumentos."),
   ("Ihr Sohn (12) interessiert sich für Tiere und ist gern draußen.","j","Naturaleza con un guardabosques."),
   ("Ihre Tochter (9) möchte lernen, wie man Gemüse zubereitet.","i","Escuela de cocina infantil."),
   ("Ihr Sohn (4) soll schwimmen lernen.","0","El curso es desde los 5. 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte das Rauchen in der Öffentlichkeit ganz verboten werden?“","für ein Rauchverbot im öffentlichen Raum"),
  ("Birgit, 45","Ich habe Asthma, und an jeder Bushaltestelle steht jemand mit einer Zigarette. Ein Verbot würde vielen Menschen wie mir helfen. Wenn ich dann etwas sage, werden manche Leute richtig unfreundlich. Meistens gehe ich deshalb ein paar Meter weiter, auch wenn es gerade regnet, und warte dort auf den Bus.",True),
  [("Klaus, 61","Ich rauche seit 40 Jahren und störe niemanden, wenn ich draußen rauche. Irgendwann muss auch mal Schluss mit den Verboten sein. Im Restaurant gehe ich immer vor die Tür, auch im Winter, und meine Zigarette werfe ich ordentlich in den Müll. Mehr kann man von einem höflichen Menschen nicht erwarten.",False,"Nein."),
   ("Mia, 23","Ich bin Nichtraucherin, aber ein komplettes Verbot geht mir zu weit. Auf Spielplätzen und an Haltestellen – ja. Im Park – nein. Dort ist genug Platz, und wenn mich der Rauch stört, setze ich mich eben auf eine andere Bank. Ein bisschen Rücksicht von beiden Seiten finde ich besser als neue Gesetze.",False,"No a un veto total: Nein."),
   ("Dr. Jens Albrecht, Lungenarzt","Auch Rauch im Freien schadet, vor allem Kindern. Jedes Verbot, das Menschen vom Rauchen abhält, rettet Leben. In meiner Praxis sitzen jeden Tag Menschen, die gern schon vor zwanzig Jahren aufgehört hätten. Je seltener man raucht, desto leichter ist es, irgendwann ganz damit Schluss zu machen.",True,"Ja."),
   ("Peter, 37","Raucher zahlen hohe Steuern. Man kann sie nicht immer weiter an den Rand drängen. Mein bester Freund raucht, und auf Partys steht er inzwischen fast immer allein auf dem Balkon. Er schadet doch vor allem sich selbst, und das ist seine Entscheidung.",False,"Nein."),
   ("Sandra, 52","Ich habe selbst lange geraucht und erst aufgehört, als es fast überall verboten war. Verbote helfen also wirklich – ich bin dafür. Irgendwann war es mir einfach zu dumm, für fünf Minuten in die Kälte zu gehen. Heute kann ich wieder Treppen steigen, ohne nach dem zweiten Stock eine Pause zu machen.",True,"Ja."),
   ("Leon, 19","Ich sehe überall Zigarettenkippen auf dem Boden. Wenn man nicht mehr draußen rauchen darf, wären die Städte endlich sauberer. Beim Frühjahrsputz in unserem Viertel haben wir in zwei Stunden einen ganzen Eimer davon gesammelt, die meisten direkt neben dem Spielplatz. Das ist eklig und auch noch giftig.",True,"Ja."),
   ("Angelika, 68","Wer will das denn kontrollieren? Die Polizei hat Wichtigeres zu tun. Ein Gesetz, das niemand durchsetzt, ist sinnlos. Auch das Müllverbot im Stadtpark steht auf einem großen Schild, und daneben liegt der Müll. Ein weiteres Schild an derselben Stelle macht die Welt nicht besser.",False,"Nein.")]),
 (("Garantiebedingungen · Fahrradhaus Speiche","""1. Dauer
Auf alle neuen Fahrräder geben wir zwei Jahre Garantie ab dem Kaufdatum. Für Akkus von E-Bikes gilt eine Garantie von einem Jahr. Bitte bewahren Sie den Kassenbon gut auf, denn ohne ihn können wir das Datum nicht prüfen. Wenn Sie das Rad verkaufen, gilt die Garantie auch für den neuen Besitzer.

2. Voraussetzungen
Die Garantie gilt nur, wenn das Fahrrad nach 300 Kilometern oder spätestens drei Monaten zur kostenlosen ersten Inspektion in unser Geschäft gebracht wird. Dabei prüfen wir Schrauben, Licht und Schaltung. Bitte vereinbaren Sie dafür einen Termin, da wir vor allem im Frühling viel zu tun haben.

3. Ausschlüsse
Nicht von der Garantie erfasst sind Verschleißteile wie Reifen, Bremsbeläge und Ketten sowie Schäden durch Unfälle oder falsche Benutzung. Auch wenn Sie selbst Teile umbauen oder das Rad in einer anderen Werkstatt verändern lassen, können Sie keine Garantie mehr verlangen.

4. Ablauf
Im Garantiefall bringen Sie das Fahrrad mit dem Kassenbon in unser Geschäft. Die Reparatur erfolgt in der Regel innerhalb von fünf Werktagen. Auf Wunsch stellen wir Ihnen in dieser Zeit ein Leihfahrrad zur Verfügung. Dauert es länger, weil wir ein Teil bestellen müssen, rufen wir Sie an. Kann der Fehler nach zwei Versuchen nicht behoben werden, erhalten Sie ein neues Fahrrad desselben Modells.

5. Abholservice
Gegen eine Gebühr von 20 € holen wir Ihr Fahrrad im Stadtgebiet bei Ihnen zu Hause ab. Auch die Lieferung nach der Reparatur ist in diesem Preis enthalten. Nennen Sie uns bitte ein Zeitfenster von zwei Stunden, in dem Sie sicher zu Hause sind.""","Sie haben ein neues E-Bike gekauft."),
  [("Der Akku Ihres E-Bikes geht nach 18 Monaten kaputt. Die Garantie …",["gilt nicht mehr.","gilt noch.","gilt nur mit Inspektion."],"Batería: un año."),
   ("Damit Sie Garantie haben, müssen Sie …",["das Fahrrad nach einiger Zeit kontrollieren lassen.","das Fahrrad jedes Jahr zur Inspektion bringen.","für die Inspektion bezahlen."],"Primera revisión gratuita a los 300 km o tres meses."),
   ("Ihre Bremsbeläge sind nach einem Jahr abgefahren. Sie …",["müssen die Reparatur selbst bezahlen.","bekommen bei uns immer neue Bremsbeläge gratis.","bekommen ein neues Fahrrad."],"Piezas de desgaste excluidas."),
   ("Während der Reparatur …",["können Sie ein anderes Fahrrad bekommen.","müssen Sie zu Fuß gehen.","müssen Sie jeden Tag 20 € für ein Taxi bezahlen."],"Bici de préstamo si se pide. Los 20 € son la recogida.")])),
]
B1_LESEN+=[
B1(14,("""Hallo zusammen,

heute ein etwas persönlicherer Beitrag. Vor zwei Monaten hat meine Mutter mir eröffnet, dass sie mit 70 Jahren noch einmal heiraten möchte. Ihr zukünftiger Mann heißt Werner, sie haben sich vor einem Jahr in einem Tanzkurs für Senioren kennengelernt.

Ehrlich gesagt war ich zuerst ziemlich überrascht – und auch ein bisschen skeptisch. Mein Vater ist vor fünf Jahren gestorben, und ich konnte mir nicht vorstellen, dass meine Mutter jemals einen anderen Mann an ihrer Seite haben würde. Mein Bruder dagegen hat sich sofort für sie gefreut.

Inzwischen habe ich Werner besser kennengelernt, und ich muss zugeben: Er ist wirklich nett. Er ist pensionierter Lehrer, hat zwei erwachsene Töchter und kocht fantastisch. Vor allem sehe ich, wie glücklich meine Mutter ist. Sie lacht wieder viel mehr als in den letzten Jahren.

Die Hochzeit soll im Mai stattfinden, ganz klein, nur mit der engsten Familie. Meine Mutter wollte eigentlich gar nicht feiern, aber Werners Töchter haben darauf bestanden. Jetzt planen wir zusammen ein Essen in einem Restaurant am See. Ich habe die Aufgabe bekommen, eine Rede zu halten – und habe keine Ahnung, was ich sagen soll!

Eine Sache macht mir noch Sorgen: Die beiden wollen in Werners Haus ziehen, das zwei Stunden von mir entfernt liegt. Bis jetzt habe ich meine Mutter fast jede Woche besucht. Das wird dann nicht mehr so einfach gehen.

Habt ihr Tipps für meine Rede? Schreibt sie mir gern in die Kommentare!

Eure Nadine""",
 ("Nadines Mutter möchte wieder heiraten.",True),
 [("Nadines Mutter hat Werner bei einem Tanzkurs kennengelernt.",True,"En un curso de baile para mayores."),
  ("Nadine hat sich sofort über die Nachricht gefreut.",False,"Estaba sorprendida y escéptica; el que se alegró fue su hermano."),
  ("Werner arbeitet noch als Lehrer.",False,"Está jubilado."),
  ("Die Idee, die Hochzeit zu feiern, kam von Werners Töchtern.",True,"Ellas insistieron."),
  ("Nadine soll das Essen organisieren.",False,"Tiene que dar un discurso."),
  ("Nadine wird ihre Mutter in Zukunft wahrscheinlich seltener sehen.",True,"Se mudan a dos horas de distancia.")]),
 (("Schulen ohne Noten","""Einige Schulen in Deutschland verzichten in den ersten Klassen ganz auf Noten. Statt einer Zahl von 1 bis 6 bekommen die Kinder ausführliche schriftliche Beurteilungen, in denen steht, was sie schon gut können und woran sie noch arbeiten müssen. Die Schulen wollen damit erreichen, dass Kinder weniger Angst vor Fehlern haben und aus eigenem Interesse lernen. Zweimal im Jahr setzen sich außerdem Lehrerin, Eltern und Kind zusammen an einen Tisch. Das Kind erzählt dann selbst, was ihm Spaß macht und was es als Nächstes lernen möchte.

Eltern reagieren unterschiedlich. Viele schätzen die genauen Rückmeldungen. Andere klagen, sie wüssten nicht, wo ihr Kind im Vergleich zu anderen steht. Spätestens beim Wechsel aufs Gymnasium spielen Noten nämlich wieder eine Rolle. Ein Vater erzählt, sein Sohn habe geweint, als er in der fünften Klasse zum ersten Mal eine Vier bekommen habe. Er habe gar nicht gewusst, was die Zahl bedeutet.

Erziehungswissenschaftler sind sich nicht einig. Studien zeigen zwar, dass Kinder ohne Notendruck motivierter sind. Es gibt aber keine Hinweise darauf, dass sie am Ende mehr lernen. Wichtiger als die Frage nach Noten sei die Qualität des Unterrichts.""",
  [("Statt Noten bekommen die Kinder …",["einen Text über ihre Stärken und Schwächen.","in jedem Fach Punkte von 1 bis 100 und einen Platz in der Klasse.","nur mündliche Rückmeldungen."],"Valoraciones escritas detalladas."),
   ("Manche Eltern kritisieren, dass …",["sie ihr Kind nicht mit anderen vergleichen können.","die Beurteilungen zu kurz sind.","ihre Kinder zu viel Angst haben."],"No saben dónde está su hijo respecto a otros."),
   ("Die Forschung zeigt, dass Kinder ohne Noten …",["mehr Lust am Lernen haben.","bessere Ergebnisse erreichen.","öfter aufs Gymnasium wechseln."],"Más motivados; no hay pruebas de que aprendan más.")]),
 ("Ein Bahnhof wird zum Kulturzentrum","""Jahrelang stand das Bahnhofsgebäude von Seehausen leer. Die Züge hielten zwar weiter, aber Fahrkarten gab es nur noch am Automaten, und die Fenster waren mit Brettern vernagelt. Dann kaufte ein Verein junger Leute das Gebäude für einen symbolischen Euro von der Bahn.

Heute ist der „Kulturbahnhof“ einer der beliebtesten Treffpunkte der Region. Im ehemaligen Wartesaal gibt es ein Café, im ersten Stock Proberäume für Bands und eine kleine Bühne für Konzerte und Lesungen. Die Renovierung hat drei Jahre gedauert und wurde größtenteils von Freiwilligen erledigt. Jeden Samstag wurde gestrichen, gehämmert und geschleppt, und mittags brachte jemand einen großen Topf Suppe vorbei. Die alte Uhr in der Halle haben die Helfer behalten, sie geht aber immer zehn Minuten vor.

Finanziert wird der Betrieb durch die Einnahmen aus Café und Veranstaltungen sowie durch Spenden. Bezahlt werden nur zwei Teilzeitkräfte. Der Verein plant nun, im ehemaligen Güterschuppen eine Fahrradwerkstatt einzurichten, in der Jugendliche eine Ausbildung machen können. Bis dahin gibt es noch viel zu tun, denn im Moment lagern dort alte Möbel. Wer Lust hat, beim Aufräumen zu helfen, bekommt dafür freien Eintritt zum nächsten Konzert.""",
  [("Bevor der Verein kam, …",["wurde das Gebäude nicht mehr genutzt.","hielten keine Züge mehr in Seehausen.","war im Bahnhof ein Café."],"Estaba vacío; los trenes seguían parando."),
   ("Die Renovierung …",["haben vor allem Freiwillige gemacht.","hat am Ende die Bahn vollständig bezahlt.","hat ein Jahr gedauert."],"Tres años, sobre todo voluntarios."),
   ("Im Güterschuppen soll …",["eine Werkstatt für Jugendliche entstehen.","ein zweites Café eröffnen.","eine Bühne gebaut werden."],"Taller de bicis con formación.")])),
 ("""a  Pflegeberatung der Stadt
Kostenlose Beratung für Angehörige: Wie organisiere ich Pflege zu Hause? Wir erklären Ihnen, welche Hilfen es gibt und wer sie bezahlt. Auf Wunsch füllen wir die Anträge mit Ihnen aus.

b  Tanzschule Tango
Tango-Kurs für Paare und Singles, Mittwochabend. Nach zehn Abenden kennen Sie die wichtigsten Schritte. Bitte bringen Sie Schuhe mit glatter Sohle mit.

c  Fahrdienst „Mobil im Alter“
Wir fahren ältere Menschen zum Arzt oder zum Einkaufen. Unsere Fahrer helfen beim Einsteigen und warten, bis Sie fertig sind. Bitte rufen Sie einen Tag vorher an.

d  Hörgeräte Klangvoll
Kostenloser Hörtest und Beratung, auch Hausbesuche. Der Test dauert nur zwanzig Minuten. Danach können Sie ein Gerät vier Wochen lang zu Hause ausprobieren.

e  Selbsthilfegruppe Trauer
Treffen für Menschen, die einen Angehörigen verloren haben. Wir treffen uns jeden zweiten Dienstag in einer kleinen Runde. Man darf reden, muss aber nicht.

f  Seniorenstudium
Vorlesungen an der Universität für Menschen ab 60. Ob Literatur, Kunst oder die Zeit der Römer: Sie wählen selbst. Abitur brauchen Sie nicht, Prüfungen gibt es keine.

g  Wohnberatung
Wir helfen, Ihre Wohnung barrierefrei umzubauen. Wir kommen zu Ihnen, messen alles aus und kennen gute Handwerker. Oft bezahlt die Pflegekasse einen Teil davon.

h  Gedächtnistraining
Spielerische Übungen für ein besseres Gedächtnis, ab 65. In fröhlicher Runde lösen wir Rätsel und spielen mit Wörtern. Jeden Montagvormittag im Gemeindehaus, Kaffee inklusive.

i  Essen auf Rädern
Warme Mahlzeiten täglich nach Hause geliefert. Sie wählen jede Woche aus drei Menüs, auch ohne Salz oder Fleisch. Der Fahrer bringt das Essen bis an den Tisch.

j  Reisebüro 60+
Kreuzfahrten mit Arzt an Bord. Im Mittelmeer oder zu den Fjorden: Wir buchen Ihnen eine Kabine und den Transfer zum Hafen.""",
  ("Die Mutter Ihrer Freundin kann nicht mehr selbst kochen.","i"),
  [("Ihr Vater (75) möchte gern noch etwas über Geschichte lernen, wie an einer Uni.","f","Estudios universitarios para mayores."),
   ("Ihre Tante hört schlecht, kann aber nicht mehr gut aus dem Haus gehen.","d","Prueba auditiva con visitas a domicilio."),
   ("Ihre Großmutter kann nicht mehr Auto fahren und muss zum Zahnarzt.","c","Servicio de transporte."),
   ("Ein Bekannter hat vor Kurzem seine Frau verloren und möchte mit anderen sprechen.","e","Grupo de duelo."),
   ("Ihre Eltern brauchen eine Dusche ohne Stufe.","g","Adaptación de la vivienda."),
   ("Ihre Mutter muss bald Ihren Vater zu Hause pflegen und weiß nicht, wie.","a","Asesoramiento para cuidadores."),
   ("Ihr Onkel (70) möchte mit dem Zug durch Europa reisen.","0","Solo cruceros. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollte es mehr Kontrollen gegen Falschparker geben?“","für mehr Kontrollen gegen Falschparker"),
  ("Heinz, 70","Mit meinem Rollator komme ich oft nicht über den Gehweg, weil dort Autos parken. Es muss endlich strenger kontrolliert werden. Dann muss ich warten, bis jemand vorbeikommt und mir über die Straße hilft. Früher bin ich jeden Tag zum Bäcker gegangen, heute überlege ich mir das zweimal.",True),
  [("Sven, 36","Es gibt einfach zu wenig Parkplätze. Statt Strafzettel zu verteilen, sollte die Stadt lieber neue Parkhäuser bauen. Ich komme abends um sieben von der Arbeit und fahre oft eine halbe Stunde im Kreis. Irgendwo muss ich das Auto ja lassen, ich kann es nicht mit in die Wohnung nehmen.",False,"Nein."),
   ("Lena, 29","Ich fahre mit dem Kinderwagen und muss oft auf die Straße ausweichen. Das ist gefährlich. Falschparker müssen bestraft werden. Gestern musste ich mit dem Kleinen direkt neben einem Lastwagen gehen, weil jemand nur kurz Brötchen holen wollte. Mein Herz hat danach noch lange schnell geschlagen.",True,"Ja."),
   ("Gül, 45","Als Pflegerin muss ich oft schnell zu Patienten. Manchmal habe ich keine Wahl, als kurz falsch zu parken. Mehr Kontrollen würden meine Arbeit noch schwerer machen. Im Januar habe ich zweimal bezahlt, während ich einer alten Dame ihre Medikamente gegeben habe. Mein Chef hat mir das Geld leider nicht zurückgegeben, er sagt, das sei meine Sache.",False,"Nein."),
   ("Bernd Krause, 52, Polizist","Wir sehen jeden Tag, wie Rettungswagen wegen falsch geparkter Autos nicht durchkommen. Hier geht es um Menschenleben. Vor zwei Wochen mussten Kollegen einen Mann hundert Meter weit durch den Regen tragen, weil der Wagen nicht bis zum Haus fahren konnte. Dafür habe ich kein Verständnis mehr.",True,"Ja."),
   ("Erik, 24","Mir ist das ehrlich gesagt ziemlich egal, ich habe kein Auto. Sollen die Autofahrer selbst sehen, wie sie klarkommen. Ich gehe zu Fuß oder nehme die Straßenbahn, und die hat ihre eigenen Schienen. Wenn sich Leute auf der Straße deswegen anschreien, höre ich lieber Musik.",False,"Le da igual: Nein."),
   ("Annette, 58","Die Kontrollen gibt es schon, aber die Strafen sind viel zu niedrig. Zehn Euro schrecken niemanden ab. Höhere Strafen und mehr Kontrollen – das wäre richtig. In meiner Straße steht jeden Abend derselbe Wagen vor der Einfahrt. Der Besitzer hat mir lachend erklärt, das sei immer noch billiger als ein Platz im Parkhaus.",True,"Ja."),
   ("Oliver, 41","Die Stadt will doch nur Geld verdienen. Mit Sicherheit hat das nichts zu tun. In meiner Straße kommen sie immer nur am Monatsende, und dann gleich zu dritt. Wo es wirklich gefährlich ist, vor der Schule zum Beispiel, habe ich noch nie jemanden gesehen.",False,"Nein.")]),
 (("Kursbedingungen · Volkshochschule Nord","""1. Anmeldung
Anmeldungen sind online, telefonisch oder persönlich möglich. Ein Platz ist erst nach Zahlung der Kursgebühr sicher. Sie erhalten danach eine Bestätigung mit Raum und Uhrzeit. Sind alle Plätze vergeben, können Sie sich auf eine Warteliste setzen lassen. Wir melden uns, sobald jemand absagt.

2. Ermäßigung
Schüler, Studierende, Rentner und Menschen mit geringem Einkommen erhalten gegen Nachweis 30 % Ermäßigung. Die Ermäßigung gilt nicht für Kurse unter 20 €. Den Nachweis zeigen Sie bitte bei der Anmeldung oder schicken ihn als Foto per E-Mail. Nach Kursbeginn kann der Preis nicht mehr geändert werden.

3. Abmeldung
Eine kostenlose Abmeldung ist bis eine Woche vor Kursbeginn möglich. Danach wird die volle Gebühr fällig, auch wenn Sie nicht teilnehmen. Bitte melden Sie sich immer schriftlich ab. Es genügt nicht, der Kursleitung Bescheid zu geben oder einfach nicht zu kommen.

4. Kursausfall
Kurse mit weniger als acht Anmeldungen können abgesagt werden. In diesem Fall wird die Gebühr vollständig erstattet. Wir informieren Sie darüber einige Tage vorher per E-Mail oder Telefon. Fällt nur ein einzelner Termin aus, zum Beispiel weil die Lehrkraft krank ist, wird er am Ende des Kurses nachgeholt.

5. Material
Materialkosten (z. B. für Koch- oder Malkurse) sind nicht in der Kursgebühr enthalten und werden direkt bei der Kursleitung bezahlt. Wie hoch sie sind, steht in der Beschreibung des Kurses. Eine Teilnahmebescheinigung stellen wir Ihnen kostenlos aus, wenn Sie bei mindestens drei Vierteln der Termine anwesend waren.""","Sie möchten einen Kurs an der Volkshochschule machen."),
  [("Sie sind Rentner. Ein Kurs kostet 60 €. Sie bezahlen …",["42 €.","60 €.","30 €."],"30 % de descuento: 42 €."),
   ("Drei Tage vor Kursbeginn sagen Sie ab. Sie …",["müssen trotzdem alles bezahlen.","bekommen das Geld zurück.","müssen die Hälfte bezahlen."],"Pasado el plazo de una semana se paga todo."),
   ("Wenn sich nur fünf Personen anmelden, …",["kann der Kurs ausfallen.","findet der Kurs sicher statt.","wird der Kurs teurer."],"Menos de ocho: puede cancelarse."),
   ("Für die Lebensmittel im Kochkurs …",["bezahlen Sie extra.","bezahlen Sie nichts.","bezahlt die Volkshochschule."],"Se pagan aparte a la profesora.")])),
]
B1_LESEN+=[
B1(15,("""Liebe Freunde,

wie versprochen kommt hier mein Bericht über meinen ersten Halbmarathon! Für alle, die neu hier sind: Vor einem Jahr konnte ich nicht einmal zehn Minuten am Stück laufen. Mein Arzt hatte mir damals gesagt, dass ich mich mehr bewegen müsse, weil mein Blutdruck zu hoch war.

Angefangen habe ich mit einer App, die Laufen und Gehen abwechselt. In den ersten Wochen habe ich mich ehrlich gesagt furchtbar gefühlt und wollte mehrmals aufhören. Was mich gerettet hat, war eine Laufgruppe in meinem Viertel. Die Leute dort sind alle keine Profis, und niemand lacht, wenn man langsam ist. Zweimal pro Woche laufen wir zusammen, und danach gibt es immer einen Kaffee.

Den Halbmarathon hat mir übrigens meine Trainerin vorgeschlagen, nicht ich selbst. Ich hielt das für völlig unmöglich. Aber sie hat mir einen Plan gemacht, und nach sechs Monaten Training stand ich am Start in Hamburg.

Die ersten 15 Kilometer liefen erstaunlich gut. Dann kam der berühmte „Mann mit dem Hammer“: Meine Beine wurden schwer wie Blei, und ich musste ein paar Mal gehen. Am Ende habe ich zwei Stunden und 35 Minuten gebraucht – nicht schnell, aber ich war im Ziel! Meine Familie hat dort mit einem riesigen Plakat auf mich gewartet.

Und mein Blutdruck? Der ist inzwischen völlig normal. Mein Arzt war so beeindruckt, dass er sich jetzt selbst unserer Laufgruppe angeschlossen hat.

Euer Dirk""",
 ("Dirk ist einen Halbmarathon gelaufen.",True),
 [("Dirk hat mit dem Laufen begonnen, weil er abnehmen wollte.",False,"Por la tensión alta, por consejo médico."),
  ("Am Anfang hat Dirk das Laufen großen Spaß gemacht.",False,"Se sentía fatal y quería dejarlo."),
  ("In der Laufgruppe sind alle Mitglieder sehr schnell.",False,"Nadie es profesional."),
  ("Die Idee mit dem Halbmarathon kam von der Trainerin.",True,"Ella se lo propuso."),
  ("Dirk ist die ganze Strecke gelaufen, ohne zu gehen.",False,"Tuvo que andar algunas veces."),
  ("Dirks Arzt läuft jetzt auch mit der Gruppe.",True,"Se ha unido al grupo.")]),
 (("Weniger Plastik im Supermarkt","""Ab dem kommenden Jahr müssen Supermärkte in Deutschland Obst und Gemüse in Mengen unter 1,5 Kilogramm ohne Plastikverpackung anbieten. So sieht es ein neues Gesetz vor, das die EU beschlossen hat. Ausnahmen gibt es nur für empfindliche Waren wie Beeren oder Pilze.

Die Supermarktketten haben sich bereits darauf vorbereitet. Viele testen wiederverwendbare Netze, die Kunden an der Kasse kaufen und immer wieder benutzen können. Einige bieten auch Papiertüten an, die allerdings nach Meinung von Umweltschützern nicht unbedingt besser sind, weil ihre Herstellung viel Energie und Wasser verbraucht. Eine Kundin in Mainz hat ihre Netze immer in der Handtasche. Am Anfang habe sie sie oft zu Hause vergessen, erzählt sie, aber inzwischen sei das für sie ganz normal.

Kritik kommt auch von den Landwirten. Sie befürchten, dass unverpacktes Gemüse schneller verdirbt und mehr Lebensmittel weggeworfen werden. Studien dazu gibt es bisher kaum. Eine Gurke ohne Folie werde schon nach wenigen Tagen weich, sagt ein Gemüsebauer. Er schlägt vor, die Ware im Laden besser zu kühlen und öfter kleine Mengen zu liefern.""",
  [("Das neue Gesetz betrifft …",["Obst und Gemüse in kleineren Mengen.","alle Lebensmittel.","nur Beeren und Pilze."],"Menos de 1,5 kg; bayas y setas son excepción."),
   ("Papiertüten sind laut Umweltschützern …",["nicht automatisch umweltfreundlicher.","in jedem Fall die beste Lösung für die Umwelt.","verboten."],"Su fabricación consume mucha energía y agua."),
   ("Die Landwirte haben Angst, dass …",["mehr Gemüse kaputtgeht.","sie weniger verkaufen.","die Netze zu teuer sind."],"Que se estropee antes y se tire más.")]),
 ("Lesen lernen mit Hund","""In der Stadtbibliothek Augsburg gibt es jeden Dienstagnachmittag besondere Zuhörer: Drei speziell ausgebildete Hunde liegen auf Decken, und Kinder lesen ihnen Geschichten vor. Das Projekt richtet sich an Grundschüler, die Schwierigkeiten mit dem Lesen haben. Jedes Kind darf sich vorher ein Buch aussuchen und hat dann zwanzig Minuten Zeit. Am beliebtesten ist Labrador Bruno, der beim Zuhören manchmal seinen Kopf auf das Knie der Kinder legt.

Die Idee dahinter ist einfach: Ein Hund lacht nicht, wenn ein Kind einen Fehler macht, und er unterbricht nicht. Viele Kinder, die vor der Klasse Angst haben, trauen sich so, laut zu lesen. Die Besitzerinnen der Hunde sitzen dabei und helfen, wenn ein Wort zu schwer ist.

Die Lehrerinnen der teilnehmenden Schulen berichten von deutlichen Fortschritten. Allerdings ist die Warteliste lang, denn es gibt nur wenige Hunde, die für diese Aufgabe geeignet sind. Ein Hund muss sehr ruhig sein und auch nicht reagieren, wenn ein Kind ihn plötzlich umarmt. Eine Mutter erzählt, ihr Sohn habe früher jedes Buch sofort wieder zugemacht. Jetzt übe er sogar freiwillig zu Hause, damit Bruno am nächsten Dienstag eine besonders schöne Geschichte bekommt.""",
  [("Bei dem Projekt …",["lesen Kinder Hunden vor.","lesen Hunde Kindern vor.","lernen Kinder, wie man Hunde erzieht."],"Los niños leen a perros."),
   ("Kinder trauen sich, laut zu lesen, weil …",["der Hund sie nicht kritisiert.","keine Erwachsenen da sind.","sie vorher geübt haben."],"El perro no se ríe ni interrumpe; sí hay adultos presentes."),
   ("Das Projekt kann nicht mehr Kinder aufnehmen, weil …",["es nicht genug passende Hunde gibt.","die Bibliothek zu klein ist.","die Lehrerinnen keine Zeit haben."],"Pocos perros adecuados.")])),
 ("""a  Ferienbetreuung „Sommerspaß“
Ganztägige Betreuung für Schulkinder von 6 bis 12 in den Sommerferien. Wir basteln, spielen draußen und machen Ausflüge in den Zoo. Ein warmes Mittagessen ist inklusive, abends sind alle wieder zu Hause.

b  Nachhilfe Deutsch
Für Kinder, deren Muttersprache nicht Deutsch ist, Klassen 1–6. Wir üben Lesen, Schreiben und neue Wörter in kleinen Gruppen. Eltern bekommen Tipps, wie sie zu Hause helfen können.

c  Babysitting-Kurs
Für Jugendliche ab 14: Wie passe ich richtig auf kleine Kinder auf? Mit Zertifikat. Der Kurs dauert zwei Samstage. Danach nehmen wir Sie auf Wunsch in unsere Liste für Familien auf.

d  Kinderflohmarkt
Kinder verkaufen ihr Spielzeug selbst. Sonntag 10–14 Uhr, Schulhof. Ein Tisch kostet nichts, eine Decke auf dem Boden reicht aber auch. Bei Regen gehen wir in die Turnhalle.

e  Familienzentrum
Elterncafé für Mütter und Väter mit Babys, jeden Donnerstag. Bei Kaffee und Brötchen können Sie sich austauschen und Fragen stellen. Auf dem Boden liegen Decken und Spielsachen bereit.

f  Kinderyoga
Entspannung und Bewegung für Kinder von 4 bis 8 Jahren. Mit Tiergeschichten und leiser Musik finden auch lebhafte Kinder zur Ruhe. Mittwochs um 15.30 Uhr im Familienzentrum, erster Stock.

g  Musikgarten
Singen und Spielen mit Instrumenten für Kinder ab 18 Monaten mit Eltern. Wir klatschen, trommeln und tanzen. Eine Stunde pro Woche am Vormittag, Geschwister dürfen gern dabei sein.

h  Schachclub
Jugendgruppe ab 8 Jahren, Turniere am Wochenende. Gespielt wird mittwochs um 17 Uhr. Wer neu ist, lernt die Regeln bei unserem Trainer Herrn Novak.

i  Ferienfreizeit Ostsee
Zwei Wochen Zeltlager für Jugendliche von 13 bis 16 Jahren. Baden, Lagerfeuer und Sport am Strand. Ein erfahrenes Team begleitet die Gruppe, die Anreise ist mit dem Bus.

j  Leseclub
Kinder ab 10 lesen gemeinsam Bücher und sprechen darüber. Einmal im Monat stimmen alle ab, welcher Titel als Nächstes kommt. Die Bibliothek stellt die Exemplare kostenlos bereit.""",
  ("Ihre Kollegin muss in den Sommerferien arbeiten und weiß nicht, wo ihr Sohn (8) bleiben soll.","a"),
  [("Ihre Nachbarin (15) möchte als Babysitterin Geld verdienen, hat aber keine Erfahrung.","c","Curso con certificado desde 14."),
   ("Ihr Sohn (10) liest gern und möchte mit anderen über Bücher reden.","j","Club de lectura desde 10."),
   ("Ihr Freund ist gerade Vater geworden und möchte andere Eltern kennenlernen.","e","Café para padres con bebés."),
   ("Ihre Tochter (5) ist oft sehr unruhig.","f","Yoga infantil 4–8."),
   ("Ihr Neffe (14) möchte im Sommer mit Gleichaltrigen wegfahren.","i","Campamento 13–16."),
   ("Ihr Sohn (9) spielt gern Schach und möchte gegen andere spielen.","h","Grupo juvenil con torneos."),
   ("Ihre Tochter (3) soll schwimmen lernen.","0","Nadie ofrece natación. 0.")]),
 (("In einem Forum lesen Sie Meinungen zum Thema „Sollte es ein Verbot von Feuerwerk an Silvester geben?“","für ein Verbot von privatem Feuerwerk"),
  ("Tanja, 40","Unser Hund zittert jedes Jahr stundenlang vor Angst. Und am nächsten Morgen liegt überall Müll. Ein Verbot wäre für mich eine Erleichterung. Letztes Jahr sind wir deshalb mit ihm in eine Hütte in den Bergen gefahren. Dort war es wunderbar ruhig, aber das können wir uns nicht jedes Jahr leisten.",True),
  [("Markus, 33","Feuerwerk gehört für mich zu Silvester einfach dazu. Ich freue mich das ganze Jahr darauf, mit meinen Kindern Raketen anzuzünden. Wir gehen dafür immer auf ein freies Feld hinter dem Haus und tragen alle eine Schutzbrille. Um Mitternacht gibt es heißen Kakao, und danach räumen wir zusammen auf.",False,"Nein."),
   ("Dr. Elke Sommer, Notärztin","In der Silvesternacht behandeln wir jedes Jahr Verletzte mit schweren Verbrennungen. Private Böller sollten verboten werden. Oft trifft es junge Männer, manchmal aber auch Kinder, die am nächsten Morgen auf der Straße etwas aufheben. Wenn man das einmal gesehen hat, kauft man keine einzige Rakete mehr.",True,"Ja."),
   ("Jürgen, 65","Ein zentrales Feuerwerk, das die Stadt organisiert, wäre doch eine gute Lösung. Schön anzusehen und viel sicherer. Privat müsste man dann nichts mehr zünden. In der Stadt, in der mein Bruder lebt, macht man das schon seit drei Jahren so. Die Leute stehen zusammen am Fluss, es gibt Musik, und kurz nach halb eins gehen alle nach Hause.",True,"Ja: solo el municipal."),
   ("Anja, 27","Ich finde, man kann nicht alles verbieten. Wer sich an die Regeln hält, sollte auch weiter feiern dürfen. Bei uns im Hof machen wir das jedes Jahr um zwölf, und um halb eins ist alles vorbei und aufgeräumt. Bisher hat sich noch nie jemand über uns beschwert.",False,"Nein."),
   ("Holger, 50, Feuerwehrmann","An Silvester brennen jedes Jahr Balkone und Mülltonnen. Für uns ist das die schlimmste Nacht des Jahres. Ich bin klar für ein Verbot. Einmal mussten wir um fünf nach zwölf eine Familie mit zwei kleinen Kindern aus dem dritten Stock holen. Eine Rakete war durch das offene Fenster in die Küche geflogen.",True,"Ja."),
   ("Selin, 19","Ich mag Feuerwerk zwar nicht besonders, aber ein Verbot fände ich übertrieben. Vielleicht sollte man es einfach auf bestimmte Plätze beschränken. Mir ist es einfach zu laut, deshalb bleibe ich um Mitternacht meistens drinnen und schaue aus dem Fenster zu. Aber meine Brüder haben Spaß daran, und den möchte ich ihnen nicht nehmen.",False,"Nein: restringir lugares, no prohibir."),
   ("Ralf, 58","Ich verkaufe Feuerwerk in meinem Laden. Für mich wäre ein Verbot das Ende eines wichtigen Geschäfts. In den drei Tagen vor Silvester verdiene ich so viel wie sonst in zwei Monaten. Außerdem erkläre ich jedem Kunden genau, wie man die Sachen richtig benutzt.",False,"Nein.")]),
 (("Informationen zur Wohnungsübergabe · Hausverwaltung Meier","""1. Termin
Den Termin für die Übergabe vereinbaren Sie bitte spätestens zwei Wochen vor Ihrem Auszug mit uns. Die Übergabe findet in der Regel am letzten Werktag des Monats statt. Planen Sie dafür bitte etwa eine Stunde ein. Können Sie selbst nicht dabei sein, darf eine andere Person mit einer schriftlichen Erlaubnis von Ihnen kommen.

2. Zustand der Wohnung
Die Wohnung muss besenrein übergeben werden. Alle Einbauten, die Sie ohne unsere Zustimmung vorgenommen haben, sind zu entfernen. Bitte vergessen Sie auch Keller, Balkon und Briefkasten nicht. Löcher in den Wänden sind zu schließen. Möbel können Sie nur zurücklassen, wenn der neue Mieter sie schriftlich übernimmt.

3. Schlüssel
Bei der Übergabe sind alle Schlüssel abzugeben, auch selbst angefertigte Nachschlüssel. Fehlt ein Schlüssel, wird aus Sicherheitsgründen das Schloss auf Ihre Kosten ausgetauscht. Dazu gehören auch die Schlüssel für Briefkasten, Keller und Fahrradraum. Die Zahl der Schlüssel wird im Protokoll notiert.

4. Zählerstände
Gemeinsam lesen wir die Zählerstände für Strom, Wasser und Heizung ab. Bitte melden Sie sich selbst beim Stromanbieter ab. Die Zahlen tragen wir in das Protokoll ein, und Sie erhalten eine Kopie. Teilen Sie außerdem der Post Ihre neue Adresse mit, damit keine Briefe verloren gehen.

5. Kaution
Die Kaution wird spätestens sechs Monate nach dem Auszug zurückgezahlt, sobald die Nebenkostenabrechnung erstellt ist. Bitte nennen Sie uns dafür Ihre Kontonummer und Ihre neue Anschrift. Gibt es Schäden in der Wohnung, werden die Kosten der Reparatur vorher abgezogen.""","Sie ziehen aus Ihrer Mietwohnung aus."),
  [("Wann müssen Sie sich bei der Hausverwaltung melden?",["mindestens zwei Wochen vor dem Auszug","am letzten Tag des Monats","sechs Monate vorher"],"Concertar la cita como tarde dos semanas antes."),
   ("Ein Regal, das Sie ohne Erlaubnis an die Wand geschraubt haben, …",["müssen Sie abbauen.","dürfen Sie hängen lassen.","bezahlt die Hausverwaltung."],"Lo instalado sin permiso hay que quitarlo."),
   ("Sie haben einen Schlüssel verloren. Dann …",["müssen Sie ein neues Schloss bezahlen.","bekommen Sie die Kaution nicht.","müssen Sie einen Nachschlüssel machen lassen."],"Se cambia la cerradura a su costa."),
   ("Den Stromvertrag …",["müssen Sie selbst kündigen.","kündigt die Hausverwaltung.","übernimmt der neue Mieter."],"«melden Sie sich selbst beim Stromanbieter ab».")])),
]
B1_LESEN+=[
B1(16,("""Hallo zusammen,

heute geht es um ein Thema, das mich in den letzten Wochen sehr beschäftigt hat: mein neuer Job als Busfahrerin. Ja, richtig gelesen! Nach zwölf Jahren als Verkäuferin in einem Modegeschäft habe ich mich getraut, etwas ganz anderes zu machen.

Der Auslöser war eigentlich traurig: Mein Geschäft musste im letzten Frühjahr schließen, weil immer mehr Leute online einkaufen. Eine Weile wusste ich nicht, was ich machen soll. Dann habe ich eine Anzeige der Verkehrsbetriebe gesehen. Sie suchten Busfahrer und boten an, den Busführerschein komplett zu bezahlen. Einzige Bedingung: Man muss danach mindestens zwei Jahre bei ihnen arbeiten.

Die Ausbildung hat drei Monate gedauert und war härter, als ich gedacht hatte. Besonders das Rückwärtsfahren mit dem großen Gelenkbus hat mich fast zur Verzweiflung gebracht. Bei der ersten praktischen Prüfung bin ich durchgefallen, beim zweiten Mal hat es dann geklappt.

Jetzt fahre ich seit sechs Wochen die Linie 12 quer durch die Stadt. Was mir am meisten gefällt, sind die Fahrgäste. Es gibt eine ältere Dame, die jeden Morgen mit mir fährt und mir manchmal ein Stück Kuchen mitbringt. Weniger schön sind die Schichten: Manchmal beginne ich um halb fünf morgens, manchmal ende ich erst um Mitternacht.

Würde ich es wieder machen? Auf jeden Fall. Ich hätte nie gedacht, dass ich mit 41 noch einmal so etwas Neues lerne.

Eure Petra""",
 ("Petra arbeitet jetzt als Busfahrerin.",True),
 [("Petra hat ihre alte Stelle selbst gekündigt.",False,"La tienda cerró."),
  ("Den Führerschein für den Bus musste Petra selbst bezahlen.",False,"Lo pagó la empresa."),
  ("Petra muss mindestens zwei Jahre bei den Verkehrsbetrieben bleiben.",True,"Esa era la condición."),
  ("Petra hat die praktische Prüfung beim ersten Versuch bestanden.",False,"Suspendió la primera vez."),
  ("Eine Frau bringt Petra manchmal etwas zu essen mit.",True,"Una señora le trae tarta."),
  ("Petra hat feste Arbeitszeiten am Tag.",False,"Turnos desde las 4:30 hasta medianoche.")]),
 (("Mehr Menschen spenden Blut","""Nach Jahren mit sinkenden Zahlen spenden in Deutschland wieder mehr Menschen Blut. Das Deutsche Rote Kreuz meldet für das vergangene Jahr ein Plus von acht Prozent. Besonders erfreulich sei, dass viele junge Spender dazugekommen seien.

Ein Grund dafür sind neue Aktionen an Universitäten und in Betrieben. Statt dass die Menschen zu einem Spendezentrum fahren müssen, kommen mobile Teams direkt zu ihnen. Außerdem können Termine inzwischen online gebucht werden, sodass lange Wartezeiten wegfallen. An der Universität Mainz standen die Studierenden im Mai sogar vor der Tür Schlange, weil einige Freunde sich gemeinsam angemeldet hatten. Danach gab es für alle belegte Brötchen und Saft.

Trotzdem reicht das Blut nicht immer. Vor allem im Sommer, wenn viele Spender im Urlaub sind, und rund um Feiertage wird es knapp. Das Rote Kreuz ruft deshalb dazu auf, gerade in diesen Zeiten zu spenden. Blut spenden darf jeder gesunde Mensch zwischen 18 und 68 Jahren. Vorher muss man einen Fragebogen ausfüllen und wird kurz untersucht. Das Ganze dauert ungefähr eine Stunde, die eigentliche Spende aber nur etwa zehn Minuten. Danach sollte man viel trinken.""",
  [("Im letzten Jahr …",["haben mehr Menschen Blut gespendet.","ist die Zahl der Spender gesunken.","haben nur junge Leute gespendet."],"Un 8 % más."),
   ("Neue Aktionen …",["machen das Spenden einfacher.","finden nur in Spendezentren statt.","sind nur für Studierende."],"Equipos móviles y cita online."),
   ("Besonders wenig Blut gibt es …",["im Sommer.","im Winter.","am Wochenende."],"En verano y en torno a festivos.")]),
 ("Ein Parkplatz wird zum Park","""Wo bis vor Kurzem 60 Autos standen, wachsen jetzt Bäume, Blumen und Gräser. Die Stadt Stuttgart hat einen großen Parkplatz in der Innenstadt in einen kleinen Park umgewandelt. Es gibt Bänke, einen Trinkbrunnen und einen Spielplatz. Schon am ersten warmen Abend waren alle Bänke besetzt. Einige Nachbarn haben Tische und Stühle mitgebracht und zusammen gegessen, obwohl sie sich vorher nur vom Sehen kannten.

Die Idee kam von Anwohnern, die sich über die Hitze im Sommer beschwert hatten. Der Parkplatz lag mitten in einem Viertel mit vielen Häusern und kaum Grün. Messungen hatten gezeigt, dass es dort an heißen Tagen bis zu fünf Grad wärmer war als in anderen Stadtteilen.

Nicht alle waren mit dem Projekt einverstanden. Geschäftsleute befürchteten, dass weniger Kunden kommen, wenn sie nicht mehr parken können. Die Stadt hat deshalb in einem nahe gelegenen Parkhaus günstigere Tarife eingeführt. Nach einem halben Jahr berichten die meisten Geschäfte, dass sie keine Kunden verloren haben. Der Besitzer eines Schuhgeschäfts sagt sogar, dass die Leute heute länger vor seinem Schaufenster stehen bleiben. Er habe seine Meinung geändert und gieße im Sommer selbst die Blumen vor der Tür.""",
  [("Der Park ist entstanden, weil …",["Bewohner sich über die Hitze beklagt hatten.","der Parkplatz nicht mehr benutzt wurde.","die Stadt einen Spielplatz brauchte."],"Quejas por el calor."),
   ("Die Geschäftsleute …",["hatten Angst, Kunden zu verlieren.","haben den Park zum großen Teil bezahlt.","wollten mehr Bäume."],"Temían perder clientes por falta de aparcamiento."),
   ("Nach sechs Monaten …",["haben die meisten Geschäfte nicht weniger Kunden.","sind viele Geschäfte in der Straße für immer geschlossen.","gibt es wieder einen Parkplatz."],"No han perdido clientes.")])),
 ("""a  Hausaufgabenhilfe im Jugendzentrum
Kostenlos, Mo–Do 14–17 Uhr, für alle Schulformen. Studierende helfen bei Mathe, Deutsch und Englisch. Kommt einfach vorbei, bringt eure Hefte mit und esst mit uns zu Mittag.

b  Fahrschule Spur
Motorradführerschein in den Ferien, Intensivkurs. In zwei Wochen zur Prüfung, ab 18 Jahren. Helm und Jacke können Sie bei uns ausleihen.

c  Bewerbungscafé
Hilfe bei Lebenslauf und Anschreiben, jeden Freitag, ohne Anmeldung. Bringen Sie Ihre Unterlagen auf einem Stick mit, wir lesen alles gemeinsam durch. Drucken können Sie bei uns auch.

d  Jobbörse für Schüler
Ferienjobs und Minijobs für Jugendliche ab 15. Zeitungen austragen, Regale einräumen oder im Freibad helfen: Jede Woche gibt es neue Angebote auf unserer Internetseite.

e  Sprachreisen Jugend
Englischkurs in Irland für 14- bis 17-Jährige, mit Gastfamilie. Vormittags Unterricht, nachmittags Ausflüge ans Meer. Unsere Betreuer fliegen mit und sind immer erreichbar.

f  Berufsberatung der Arbeitsagentur
Welcher Beruf passt zu mir? Termin nach Vereinbarung. Wir machen mit Ihnen einen Test zu Ihren Stärken und sprechen über Ausbildung und Studium. Die Eltern dürfen mitkommen.

g  Jugendchor
Pop und Gospel, Proben jeden Mittwoch. Wir suchen besonders tiefe Stimmen. Im Sommer fahren wir für vier Tage zu einem Festival nach Wien.

h  Kletterhalle
Jugendgruppe ab 12 Jahren, Ausrüstung kann geliehen werden. Unsere Wand ist vierzehn Meter hoch, ein Trainer ist immer dabei. Jeden Dienstag von 17 bis 19 Uhr.

i  Erste-Hilfe-Kurs
Für den Führerschein, auch auf Englisch. Sie lernen an einem Tag, was man nach einem Unfall tun muss. Sehtest und Passfoto sind ebenfalls möglich.

j  Streetdance
Hip-Hop und Breakdance für Jugendliche, Anfänger willkommen. Unser Trainer hat schon bei vielen Shows mitgemacht. Ihr braucht nur bequeme Kleidung und saubere Turnschuhe.""",
  ("Ihr Sohn (16) möchte im Sommer etwas Geld verdienen.","d"),
  [("Ihre Tochter (17) weiß nicht, was sie nach der Schule machen soll.","f","Orientación profesional."),
   ("Ihr Neffe (15) möchte sein Englisch im Ausland verbessern.","e","Irlanda, 14–17."),
   ("Ihre Nachbarin (18) möchte Motorrad fahren lernen.","b","Carné de moto intensivo."),
   ("Ein Freund schreibt seine erste Bewerbung und braucht Hilfe.","c","Café de solicitudes."),
   ("Ihr Sohn (13) möchte einen Sport ausprobieren, bei dem man hoch hinaufkommt.","h","Escalada desde 12."),
   ("Ihre Tochter (14) tanzt gern zu moderner Musik.","j","Streetdance."),
   ("Ihr Sohn (16) möchte Schlagzeug spielen lernen.","0","Nadie enseña batería. 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte man in der Stadt Tempo 30 einführen?“","für Tempo 30 in der ganzen Stadt"),
  ("Christa, 55","Vor unserer Schule fahren die Autos viel zu schnell. Tempo 30 überall würde die Kinder schützen. Letzte Woche musste ein Mädchen aus der ersten Klasse zurückspringen, weil ein Auto nicht gebremst hat. Seitdem stehe ich morgens mit einer gelben Weste an der Straße und helfe.",True),
  [("Dennis, 32, Taxifahrer","Wenn ich überall nur 30 fahren darf, brauche ich für jede Fahrt viel länger. Das kostet die Kunden mehr Geld. Nachts, wenn die Straßen leer sind, fühlt sich das an, als würde man stehen. Letztens hat mich ein Fahrgast gefragt, ob mein Auto kaputt ist. Er wollte zum Bahnhof und hatte es eilig.",False,"Nein."),
   ("Prof. Lisa Wagner, Verkehrsforscherin","Unsere Untersuchungen zeigen: Mit Tempo 30 gibt es weniger Unfälle und weniger Lärm, und man kommt kaum später an. Ich empfehle es klar. Meistens verliert man die Zeit ja nicht beim Fahren, sondern an den Ampeln. In der Stadt, die wir ein Jahr lang beobachtet haben, waren es im Durchschnitt nur zwei Minuten.",True,"Ja."),
   ("Bernd, 60","Auf den großen Straßen sollte man weiter 50 fahren dürfen. Tempo 30 nur in Wohngebieten reicht völlig. Dort spielen Kinder, da habe ich überhaupt nichts dagegen. Aber auf der breiten Straße zum Industriegebiet gibt es nicht einmal einen Gehweg. Wen soll man dort schützen?",False,"No en toda la ciudad: Nein."),
   ("Ayşe, 37","Ich wohne an einer Hauptstraße und kann nachts wegen des Lärms kaum schlafen. Für mich wäre Tempo 30 ein Segen. Bei jedem Lastwagen wackeln bei mir die Tassen im Schrank. Im Sommer muss ich mich entscheiden, ob ich lieber frische Luft habe oder Ruhe, beides zusammen geht nicht.",True,"Ja."),
   ("Martin, 44","Die Busse würden mit Tempo 30 noch langsamer und unattraktiver. Dann fahren noch mehr Leute Auto. Ich fahre jeden Morgen mit der Linie 12 und brauche schon jetzt fünfzig Minuten. Wenn es noch länger dauert, nehme ich den Wagen, und meine Kollegen denken genauso.",False,"Nein."),
   ("Lea, 21","Ich fahre Fahrrad und fühle mich auf vielen Straßen nicht sicher. Wenn alle langsamer fahren müssen, wäre das viel besser. Wenn ein Auto mit 50 ganz nah an mir vorbeifährt, halte ich jedes Mal die Luft an. Meine Mutter ruft mich deshalb immer an, wenn ich nach dem Training später nach Hause komme.",True,"Ja."),
   ("Helmut, 72","Ich habe nichts gegen langsameres Fahren, aber wer kontrolliert das? Ohne Kontrollen bringt die Regel gar nichts. Vor meinem Haus steht seit zwei Jahren so ein Schild, und ich habe von meinem Balkon aus gezählt: Von zwanzig Autos ist genau eines langsamer gefahren, und das hat einen Parkplatz gesucht.",False,"No toma partido a favor: Nein.")]),
 (("Hinweise für Patienten · Praxis Dr. Fischer","""1. Termine
Termine vergeben wir telefonisch oder online. Bitte sagen Sie einen Termin, den Sie nicht wahrnehmen können, mindestens 24 Stunden vorher ab. Bei unentschuldigtem Fehlen können wir Ihnen 30 € in Rechnung stellen. Das gilt nicht, wenn Sie uns rechtzeitig informieren oder ein Notfall vorliegt. Bringen Sie zu jedem ersten Besuch im Quartal bitte Ihre Versichertenkarte mit.

2. Akutsprechstunde
Bei akuten Beschwerden können Sie ohne Termin in unsere offene Sprechstunde kommen: Mo–Fr 8–9 Uhr. Bitte rechnen Sie mit Wartezeiten. Patienten mit starken Schmerzen werden zuerst behandelt. In der Nacht und am Wochenende wenden Sie sich bitte an den ärztlichen Notdienst unter der Nummer 116 117.

3. Rezepte
Folgerezepte für Medikamente, die Sie regelmäßig nehmen, können Sie per E-Mail bestellen und nach zwei Werktagen abholen. Nennen Sie uns in Ihrer Nachricht den Namen, Ihr Geburtsdatum und das genaue Medikament. Für neue Medikamente ist immer ein Gespräch mit der Ärztin oder dem Arzt nötig.

4. Krankmeldungen
Eine Krankmeldung können wir nur ausstellen, wenn wir Sie untersucht haben. Telefonische Krankmeldungen sind nur bei leichten Erkältungen möglich. In diesem Fall gilt die Bescheinigung höchstens für fünf Tage. Sind Sie danach noch krank, kommen Sie bitte persönlich zu uns.

5. Urlaub
Während unseres Urlaubs vertritt uns die Praxis Dr. Schneider in der Bahnhofstraße 7. Die genauen Zeiten finden Sie auf unserer Internetseite und an der Eingangstür. Bestellen Sie Medikamente, die Sie täglich brauchen, bitte rechtzeitig vorher. E-Mails werden in dieser Zeit nicht gelesen.""","Sie sind Patient in einer Arztpraxis."),
  [("Sie haben einen Termin, können aber nicht kommen. Sie …",["sollten einen Tag vorher absagen.","müssen immer 30 € bezahlen.","müssen einen neuen Termin online machen."],"Al menos 24 horas antes; si no, pueden cobrar 30 €."),
   ("Sie haben plötzlich starke Halsschmerzen. Sie können …",["morgens ohne Termin kommen.","nur mit Termin kommen.","nur am Nachmittag kommen."],"Consulta abierta de 8 a 9 h."),
   ("Sie brauchen ein Rezept für Ihr Blutdruckmittel. Sie …",["können es per E-Mail bestellen.","müssen in die Sprechstunde kommen.","bekommen es sofort am Telefon."],"Recetas de continuación por email."),
   ("Wenn die Praxis im Urlaub ist, …",["gehen Sie zu einem anderen Arzt.","müssen Sie warten.","können Sie telefonisch eine Krankmeldung bekommen."],"Le sustituye Dr. Schneider.")])),
]
B1_LESEN+=[
B1(17,("""Liebe Leserinnen und Leser,

nach langer Pause gibt es heute wieder einen Beitrag – und zwar über unseren Urlaub in Schweden, der ganz anders war als alle Urlaube vorher. Wir sind nämlich zum ersten Mal mit einem Wohnmobil gefahren.

Eigentlich wollten mein Mann und ich wie immer eine Ferienwohnung mieten. Aber unsere Freunde Jens und Sabine hatten so von ihrem Wohnmobil-Urlaub geschwärmt, dass wir es auch ausprobieren wollten. Sie haben uns sogar ihr eigenes Fahrzeug geliehen – mit der Bitte, es heil zurückzubringen.

Die ersten Tage waren etwas chaotisch. Das Wohnmobil ist sieben Meter lang, und ich hatte Angst, durch enge Straßen zu fahren. Deshalb ist am Anfang nur mein Mann gefahren. Nach einer Woche habe ich mich dann auch getraut. Außerdem mussten wir lernen, mit wenig Platz auszukommen. Wer schon einmal versucht hat, zu zweit in einer winzigen Küche zu kochen, weiß, wovon ich spreche!

Das Schönste war die Freiheit. In Schweden darf man an vielen Orten eine Nacht frei in der Natur stehen, solange man niemanden stört. So haben wir an Seen übernachtet, an denen weit und breit kein Mensch war. Morgens sind wir direkt aus dem Bett ins Wasser gesprungen – auch wenn es nur 16 Grad warm war.

Weniger schön waren die Mücken. Trotz Mückenspray sahen wir nach drei Tagen aus, als hätten wir eine Krankheit.

Nächstes Jahr möchten wir wieder mit dem Wohnmobil verreisen. Allerdings überlegen wir, ein eigenes zu mieten. Jens und Sabine haben nämlich gemerkt, dass wir einen kleinen Kratzer gemacht haben …

Eure Birgit""",
 ("Birgit und ihr Mann waren in Schweden.",True),
 [("Birgit und ihr Mann haben schon oft Urlaub im Wohnmobil gemacht.",False,"Fue la primera vez."),
  ("Das Wohnmobil gehört Freunden.",True,"Jens y Sabine se lo prestaron."),
  ("Birgit ist von Anfang an selbst gefahren.",False,"Al principio solo condujo su marido."),
  ("In Schweden darf man an manchen Orten draußen übernachten.",True,"Una noche en la naturaleza sin molestar."),
  ("Das Wasser in den Seen war sehr warm.",False,"Solo 16 grados."),
  ("Nächstes Jahr möchten sie wieder das Wohnmobil von Jens und Sabine nehmen.",False,"Piensan alquilar uno, por el arañazo.")]),
 (("Smartphones machen Kinder kurzsichtig","""Immer mehr Kinder in Deutschland brauchen eine Brille. Augenärzte sehen den Grund vor allem darin, dass Kinder viel Zeit vor Bildschirmen verbringen und zu selten draußen sind. Eine Studie aus Hamburg zeigt, dass heute fast jedes dritte Kind im Alter von zwölf Jahren kurzsichtig ist. Vor 20 Jahren war es noch jedes fünfte. Viele Eltern bemerken das Problem erst spät, zum Beispiel wenn ihr Kind beim Fernsehen immer näher an den Bildschirm rückt oder in der Schule die Tafel nicht mehr lesen kann.

Entscheidend sei dabei nicht nur der kurze Abstand zum Bildschirm, sondern vor allem das fehlende Tageslicht, erklären die Forscher. Wer täglich mindestens zwei Stunden draußen verbringt, hat ein deutlich geringeres Risiko, kurzsichtig zu werden – auch wenn er viel liest oder am Handy ist.

Die Ärzte empfehlen deshalb, dass Kinder mehr Zeit im Freien verbringen. Einige Schulen haben bereits reagiert und verlegen den Unterricht an sonnigen Tagen teilweise nach draußen. Auch der Schulweg hilft: Wer zu Fuß geht, statt sich mit dem Auto bringen zu lassen, bekommt schon vor der ersten Stunde etwas Licht. Außerdem raten die Ärzte zu regelmäßigen Kontrollen.""",
  [("Heute sind …",["mehr Kinder kurzsichtig als früher.","weniger Kinder kurzsichtig als früher.","alle Kinder kurzsichtig."],"Uno de cada tres frente a uno de cada cinco."),
   ("Laut den Forschern ist besonders wichtig, …",["wie viel Zeit Kinder im Tageslicht verbringen.","wie nah Kinder beim Spielen am Bildschirm von Computer und Handy sitzen.","wie viel Kinder lesen."],"Sobre todo la falta de luz natural."),
   ("Manche Schulen …",["machen den Unterricht manchmal draußen.","haben Handys verboten.","geben den Kindern im Unterricht besondere Brillen."],"Clases al aire libre en días soleados.")]),
 ("Eine Stadt teilt ihre Werkzeuge","""Bohrmaschine, Leiter, Rasenmäher: Viele Dinge braucht man nur ein paarmal im Jahr. In Göttingen gibt es deshalb seit einem Jahr eine „Leihbar“. In einem ehemaligen Laden in der Innenstadt können Bürger über 400 Gegenstände ausleihen – vom Zelt über die Nähmaschine bis zum Fondue-Set.

Wer etwas ausleihen möchte, muss Mitglied werden. Der Beitrag beträgt zehn Euro im Jahr. Die Gegenstände können dann eine Woche lang kostenlos ausgeliehen werden. Viele der Dinge wurden von Bürgern gespendet, andere hat der Verein mit Geld der Stadt gekauft. Wer etwas zu spät zurückbringt, zahlt eine kleine Strafe in das Sparschwein an der Kasse. Von diesem Geld kauft das Team Kekse, die immer auf dem Tisch am Eingang stehen.

Die Leihbar wird von Freiwilligen betrieben und hat dreimal pro Woche geöffnet. Am beliebtesten sind Werkzeuge und Campingausrüstung. Neu ist eine kleine Werkstatt, in der Mitglieder mit Hilfe von Fachleuten Möbel bauen oder reparieren können. Zurzeit entsteht dort ein großer Holztisch, den eine Familie für ihren Garten braucht. Der Vater hatte vorher noch nie eine Säge in der Hand und ist jetzt jeden Donnerstag da.""",
  [("In der Leihbar …",["kann man Dinge ausleihen, die man selten braucht.","kann man gebrauchte Werkzeuge kaufen.","kann man kaputte Werkzeuge von Fachleuten reparieren lassen."],"Objetos de uso poco frecuente."),
   ("Um etwas auszuleihen, …",["muss man einen kleinen Jahresbeitrag bezahlen.","muss man selbst etwas spenden.","muss man pro Woche bezahlen."],"10 € al año; el préstamo es gratis."),
   ("In der neuen Werkstatt …",["können Mitglieder selbst Möbel bauen.","werden Werkzeuge verkauft.","arbeiten nur Fachleute."],"Con ayuda de expertos.")])),
 ("""a  Tanzschule Swing
Discofox für Paare, Anfängerkurs am Freitagabend. In sechs Wochen lernen Sie die Grundschritte und zwei Figuren. Danach können Sie auf jeder Hochzeit mitmachen.

b  Fotoclub Linse
Treffen jeden ersten Montag, gemeinsame Ausflüge zum Fotografieren. Jeder bringt drei Bilder mit, über die wir sprechen. Eine teure Kamera brauchen Sie dafür nicht.

c  Schwimmschule Welle
Aquajogging für Menschen mit Gelenkproblemen. Das Wasser ist angenehm warm, und Musik gibt es auch. Viele Krankenkassen zahlen einen Teil der Kosten.

d  Kochkurs Italien
Pasta selbst machen, Samstagnachmittag. Unser Koch zeigt Ihnen drei verschiedene Soßen. Danach essen wir gemeinsam und trinken ein Glas Wein.

e  Wanderclub Höhenluft
Mehrtägige Wanderungen in den Alpen, nur für erfahrene Wanderer. Sie sollten sechs Stunden mit einem schweren Rucksack gehen können und schon mehrere Touren gemacht haben.

f  Lauftreff City
Gemeinsam laufen, alle Niveaus, Sonntag 9 Uhr. Wir bilden drei Gruppen, von langsam bis schnell. Treffpunkt ist der Brunnen am Marktplatz, Anmeldung nicht nötig.

g  Gärtnerei Grünzeug
Kurs: Gemüse auf dem Balkon anbauen. Sie erfahren, welche Töpfe und welche Erde Sie brauchen. Drei kleine Pflanzen dürfen Sie mit nach Hause nehmen.

h  Strickcafé
Stricken und Häkeln lernen und dabei Kaffee trinken. Wolle und Nadeln können Sie bei uns kaufen oder leihen. Unsere Chefin hilft, wenn etwas nicht klappt.

i  Imkerverein
Einführung in die Bienenhaltung, vier Samstage. Sie dürfen selbst einen Kasten öffnen und lernen, was im Laufe des Jahres zu tun ist.

j  Chor Stimmband
Männerchor sucht Sänger aller Altersgruppen. Wir singen Volkslieder und Schlager. Noten müssen Sie nicht lesen können, gute Laune ist uns wichtiger.""",
  ("Ihre Freundin hat Probleme mit den Knien und möchte trotzdem Sport machen.","c"),
  [("Ihr Mann möchte gern in einem Chor singen.","j","Coro masculino."),
   ("Sie möchten mit Ihrem Partner tanzen lernen.","a","Discofox para parejas."),
   ("Ihre Mutter möchte lernen, wie man einen Schal strickt.","h","Café de punto."),
   ("Ihr Kollege fotografiert gern und sucht Gleichgesinnte.","b","Club de fotografía."),
   ("Sie wohnen in einer Wohnung und möchten Tomaten selbst anbauen.","g","Huerto en el balcón."),
   ("Ihr Onkel interessiert sich für Honig und möchte selbst Bienen haben.","i","Introducción a la apicultura."),
   ("Ihre Schwester möchte zum ersten Mal in den Bergen wandern.","0","El club de montaña es solo para expertos. 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollten Hunde in Restaurants erlaubt sein?“","dafür, dass Hunde in Restaurants erlaubt sind"),
  ("Gabi, 52","Mein Hund liegt immer ruhig unter dem Tisch. Ich verstehe nicht, warum er draußen bleiben soll. Er schläft dort meistens ein, bevor das Essen kommt. Neulich hat ein Paar am Nachbartisch erst beim Bezahlen bemerkt, dass er die ganze Zeit da war.",True),
  [("Tim, 34, Koch","In einem Restaurant geht es um Hygiene. Tiere haben dort nichts zu suchen, auch wenn sie noch so lieb sind. Letztes Jahr hat sich eine Frau beschwert, weil auf ihrem Salat ein langes braunes Haar lag. Das kam bestimmt nicht aus meiner Küche, aber der Ärger war trotzdem bei mir.",False,"Nein."),
   ("Ingrid, 68","Ich habe eine Allergie gegen Hundehaare. Wenn neben mir ein Hund liegt, muss ich gehen. Das ist nicht fair. An meinem letzten Geburtstag mussten wir nach der Vorspeise bezahlen und woanders weiterfeiern, weil meine Augen so rot waren. Der Hund war nett, aber mein Abend war vorbei.",False,"Nein."),
   ("Paolo, 45, Wirt","Bei uns sind Hunde willkommen, und viele Gäste kommen gerade deswegen. Jeder Wirt sollte das selbst entscheiden dürfen – und ich sage Ja. Wir haben immer einen Napf mit frischem Wasser an der Tür stehen, und Stammgast Rocco bekommt an seinem Geburtstag sogar eine kleine Wurst. Probleme hatten wir in zehn Jahren kaum.",True,"Ja."),
   ("Nina, 30","Ich finde, für Hunde sollte es einen eigenen Bereich geben, zum Beispiel auf der Terrasse. Dann haben alle etwas davon. In einem Lokal bei uns am See macht man das schon so. Auf der einen Seite sitzen die Leute mit ihren Tieren, auf der anderen die ohne, und alle bekommen denselben guten Kuchen.",True,"A favor con zonas: Ja."),
   ("Robert, 57","Ich gehe ins Restaurant, um in Ruhe zu essen. Bellende Hunde stören mich. Sie sollten verboten sein. Letzten Samstag saßen zwei nebeneinander, die sich nicht mochten. Meine Frau und ich konnten uns nicht mehr unterhalten, und am Ende ist auch noch ein Glas Rotwein umgefallen.",False,"Nein."),
   ("Klara, 26","In Frankreich und Italien ist das ganz normal, und niemand regt sich darüber auf. Warum nicht auch bei uns? Ich habe ein Jahr in Bologna gelebt, und in meiner Lieblingspizzeria lag immer mindestens einer neben der Heizung. Die Kinder haben ihn gestreichelt, und der Kellner ist einfach um ihn herumgegangen.",True,"Ja."),
   ("Detlef, 63","Kleine Hunde – meinetwegen. Aber große Hunde blockieren die Gänge und machen den Kellnern das Leben schwer. Die sollten verboten werden. Mein Sohn arbeitet am Wochenende als Kellner und ist mit einem vollen Tablett über einen Schäferhund gestolpert. Verletzt hat sich niemand, aber zwölf Gläser waren kaputt.",False,"Contra los grandes: Nein.")]),
 (("Regeln für das Schwimmbad · Freibad Sonnenwiese","""1. Öffnungszeiten
Das Freibad ist von Mai bis September täglich von 8 bis 20 Uhr geöffnet. Bei Gewitter wird das Becken sofort geräumt. Bitte folgen Sie dann den Anweisungen des Personals und stellen Sie sich nicht unter Bäume. Die letzte Eintrittskarte wird eine Stunde vor Schluss verkauft.

2. Eintritt
Erwachsene zahlen 5 €, Kinder von 6 bis 17 Jahren 2,50 €. Kinder unter 6 Jahren haben freien Eintritt. Ab 18 Uhr gilt für alle ein ermäßigter Abendtarif von 3 €. Karten für zehn Besuche und für die ganze Saison erhalten Sie günstiger an der Kasse. Wer das Bad verlässt, muss beim nächsten Mal neu bezahlen.

3. Kinder
Kinder unter 10 Jahren dürfen das Bad nur in Begleitung eines Erwachsenen besuchen. Auch ältere Kinder, die nicht sicher schwimmen, brauchen eine Begleitung. Im Kinderbecken achten die Eltern selbst auf ihre Kinder. Schwimmflügel können Sie kostenlos beim Bademeister leihen.

4. Sprungturm
Der Sprungturm ist nur zu bestimmten Zeiten geöffnet, die an der Kasse aushängen. Springen ist nur erlaubt, wenn das Becken darunter frei ist. Es darf immer nur eine Person auf dem Brett stehen. Vom Rand des Beckens zu springen, ist im ganzen Bad verboten.

5. Essen und Trinken
Mitgebrachte Speisen dürfen nur auf der Liegewiese verzehrt werden. Glasflaschen sind im gesamten Bad verboten. Am Kiosk bekommen Sie Eis, Getränke und kleine warme Gerichte. Bitte werfen Sie Ihren Müll in die Tonnen am Ausgang. Für verlorene Wertsachen übernimmt das Bad keine Verantwortung.""","Sie möchten ins Freibad gehen."),
  [("Sie gehen mit Ihrem Sohn (8) um 15 Uhr ins Bad. Sie zahlen zusammen …",["7,50 €.","5 €.","6 €."],"5 € + 2,50 € = 7,50 €."),
   ("Ihre Tochter (9) möchte mit einer Freundin (9) allein ins Bad. Das …",["geht nicht.","geht, wenn sie bis 18 Uhr bleiben.","kostet weniger."],"Menores de 10 solo con adulto."),
   ("Ab 18 Uhr …",["ist der Eintritt für Erwachsene billiger.","ist das Bad geschlossen.","können Kinder und Jugendliche umsonst ins Bad."],"Tarifa de tarde 3 €."),
   ("Ihr mitgebrachtes Essen …",["dürfen Sie auf der Wiese essen.","dürfen Sie überall essen.","ist im ganzen Bad verboten."],"Solo en el césped.")])),
]
B1_LESEN+=[
B1(18,("""Hallo ihr Lieben,

viele von euch haben mich gefragt, wie es mir in meinem neuen Job geht. Hier also endlich die Antwort: Seit drei Monaten arbeite ich als Erzieherin in einem Waldkindergarten in der Nähe von Freiburg.

Vorher war ich acht Jahre lang in einer ganz normalen Kita in der Stadt. Die Arbeit hat mir gefallen, aber die Räume waren eng und laut, und ich hatte abends oft Kopfschmerzen. Als ich dann die Stellenanzeige gesehen habe, habe ich nicht lange überlegt, obwohl ich im neuen Job etwas weniger verdiene.

Bei uns gibt es kein Gebäude, nur einen Bauwagen, in dem wir bei sehr schlechtem Wetter Schutz suchen. Sonst sind wir mit den 20 Kindern den ganzen Tag draußen – im Sommer genauso wie bei minus fünf Grad. Spielzeug brauchen die Kinder kaum: Aus Stöcken werden Schwerter, aus Blättern Suppe.

Am Anfang hatte ich Sorge, dass die Kinder oft krank werden. Das Gegenteil ist der Fall: Sie sind seltener erkältet als die Kinder in meiner alten Kita. Und ich übrigens auch!

Natürlich ist nicht alles perfekt. Wenn es eine Woche lang regnet, ist es anstrengend, alle Kinder warm und trocken zu halten. Und manche Eltern sind nicht begeistert, wenn ihr Kind abends schmutzig nach Hause kommt. Deshalb haben wir jetzt einen Elternabend organisiert, auf dem wir unser Konzept noch einmal genau erklären.

Ich bereue meine Entscheidung keinen Tag. Wer mag, kann mich gern einmal besuchen – aber bitte mit Gummistiefeln!

Eure Lena""",
 ("Lena arbeitet in einem Kindergarten.",True),
 [("Lena hat vorher nur kurz in einer anderen Kita gearbeitet.",False,"Fueron ocho años."),
  ("In ihrer neuen Stelle bekommt Lena mehr Geld.",False,"Gana algo menos."),
  ("Die Kinder verbringen fast die ganze Zeit im Freien.",True,"Solo van al Bauwagen con muy mal tiempo."),
  ("Die Kinder im Waldkindergarten sind öfter krank.",False,"Es al revés: se resfrían menos."),
  ("Einige Eltern sind mit dem schmutzigen Zustand ihrer Kinder unzufrieden.",True,"No les entusiasma que vuelvan sucios."),
  ("Lena möchte wieder in ihrer alten Kita arbeiten.",False,"No se arrepiente ni un día.")]),
 (("Mehr Menschen fahren mit dem Zug in den Urlaub","""Die Deutschen entdecken die Bahn als Urlaubsverkehrsmittel. Nach Angaben eines Reiseverbands ist die Zahl der Bahnreisen ins europäische Ausland im letzten Jahr um fast 20 Prozent gestiegen. Besonders beliebt sind Nachtzüge, zum Beispiel nach Wien, Rom oder Stockholm.

Viele Reisende nennen den Umweltschutz als wichtigsten Grund. Aber auch der Komfort spielt eine Rolle: Man kann lesen, arbeiten oder schlafen und kommt ohne lange Kontrollen am Flughafen direkt im Stadtzentrum an. Ein Paar aus Dortmund, das im Sommer nach Rom gefahren ist, erzählt vom Frühstück am Fenster mit Blick auf die Berge. So habe der Urlaub schon am ersten Morgen angefangen.

Kritik gibt es vor allem an den Preisen. Ein Platz im Schlafwagen ist oft teurer als ein Flug. Außerdem sind die Nachtzüge in der Hauptsaison schnell ausgebucht. Der Reiseverband rät deshalb, Tickets mehrere Monate im Voraus zu buchen. Wer etwas sparen möchte, kann statt eines Bettes auch einen Sitzplatz nehmen. Gut schlafen kann man dort allerdings nicht, deshalb gehören ein kleines Kissen und eine warme Jacke ins Gepäck.""",
  [("Im letzten Jahr …",["sind mehr Menschen mit dem Zug ins Ausland gefahren.","sind weniger Menschen geflogen als mit dem Zug gefahren.","gab es mehr Nachtzüge als früher."],"Los viajes en tren al extranjero subieron casi un 20 %. No se dice que haya más trenes ni que se vuele menos que en tren."),
   ("Viele Reisende fahren mit dem Zug, weil …",["sie die Umwelt schützen wollen.","es billiger ist als Fliegen.","die Züge sehr pünktlich sind."],"La protección del medio ambiente es el motivo principal; el precio es justo la crítica."),
   ("Der Reiseverband empfiehlt, …",["früh zu buchen.","in der Nebensaison zu reisen.","lieber am Tag zu fahren."],"Reservar con varios meses de antelación.")]),
 ("Ein Dorf rettet seinen Laden","""Als der letzte Lebensmittelladen in Wennigsen-Ost vor zwei Jahren schließen musste, war die Aufregung groß. Besonders ältere Bewohner, die kein Auto haben, wussten nicht, wie sie einkaufen sollten. Der nächste Supermarkt ist zwölf Kilometer entfernt, und der Bus fährt nur zweimal am Tag. Einige baten ihre Nachbarn um Hilfe, andere bestellten bei einem Lieferdienst, der aber nur einmal in der Woche kam. Frisches Brot gab es im Dorf plötzlich gar nicht mehr.

Ein Jahr später gründeten 180 Bewohner eine Genossenschaft und kauften das Geschäft. Jeder zahlte mindestens 100 Euro. Heute arbeiten dort zwei Angestellte und mehrere Ehrenamtliche. Viele Produkte kommen von Bauernhöfen aus der Umgebung.

Der Laden ist inzwischen mehr als nur ein Geschäft: In einer kleinen Ecke gibt es Kaffee und Kuchen, und einmal pro Woche kommt eine Mitarbeiterin der Sparkasse, bei der man Geld abheben kann. Dann ist es besonders voll, und mancher bleibt gleich den ganzen Vormittag. „Ich brauche eigentlich nur Milch“, sagt eine 79-jährige Kundin und lacht, „aber nach Hause komme ich meistens erst zum Mittagessen.“""",
  [("Der alte Laden wurde geschlossen, …",["und viele ältere Menschen hatten danach Probleme beim Einkaufen.","weil ein neuer Supermarkt mit einem großen Parkplatz direkt daneben eröffnet hat.","weil es zu wenige Kunden mit Auto gab."],"Sobre todo los mayores sin coche no sabían cómo comprar. El supermercado está a 12 km, no es nuevo."),
   ("Die Bewohner …",["haben den Laden gemeinsam gekauft.","arbeiten alle ohne Bezahlung im Laden.","bekommen 100 Euro, wenn sie dort einkaufen."],"Fundaron una cooperativa; hay dos empleados pagados además de voluntarios."),
   ("Im Laden kann man heute auch …",["einmal pro Woche Geld bekommen.","jeden Tag in einer kleinen Bank Geld bekommen.","Bauernhöfe besichtigen."],"Una empleada de la Sparkasse viene una vez por semana.")])),
 ("""a  Fahrradwerkstatt Speiche
Wir reparieren Ihr Rad – auch am Samstag. Keine Termine nötig. Einfache Arbeiten erledigen wir sofort, bei größeren rufen wir Sie vorher an und nennen den Preis.

b  Nachhilfe Plus
Mathematik und Englisch für Schüler der Klassen 5–10, Einzelunterricht bei Ihnen zu Hause. Unsere Lehrkräfte sind geduldig und haben viel Erfahrung. Die erste Stunde ist kostenlos, einen Vertrag gibt es nicht.

c  Umzugshelfer Schmidt
Wir tragen Ihre Möbel – schnell und günstig. Auch kleine Umzüge. Auf Wunsch bringen wir Kartons mit und packen auch ein. Fragen Sie nach unseren Preisen unter der Woche.

d  Volkshochschule
Kurs „Deutsch im Beruf“: Bewerbungen schreiben und Vorstellungsgespräche üben. Für Teilnehmende ab Niveau B1. Der Kurs findet zweimal pro Woche abends statt. Am Ende haben Sie eine fertige Mappe mit allen Unterlagen.

e  Sprachschule Lingua
Spanisch für Anfänger, zehn Abende, Gruppen mit max. 8 Personen. Unsere Lehrerin kommt aus Sevilla. Sie sprechen vom ersten Abend an und lernen auch etwas über Land und Küche.

f  Fahrrad-Verleih am Bahnhof
E-Bikes und Tourenräder ab 15 € pro Tag. Auch Kindersitze. Helm und Schloss gehören dazu. Unsere Karte mit den schönsten Strecken der Umgebung schenken wir Ihnen.

g  Computerhilfe Meyer
Ihr Laptop ist langsam? Wir kommen zu Ihnen nach Hause und helfen sofort. Auch bei Problemen mit Drucker oder Internet sind wir für Sie da. Sie zahlen nur, wenn wir helfen konnten.

h  Babysitter-Börse
Erfahrene Babysitter für Abende und Wochenenden. Alle mit Erste-Hilfe-Kurs. Beim ersten Treffen lernen Sie sich ohne Kosten kennen. Bezahlt wird pro Stunde, nach Mitternacht etwas mehr.

i  Musikschule Klangfarbe
Gitarrenunterricht für Kinder ab 8 Jahren, auch Leihinstrumente. Einzelunterricht oder Gruppen mit drei Schülern. Vor den Sommerferien geben alle zusammen ein kleines Konzert.

j  Möbelbörse Zweite Chance
Gebrauchte Möbel in gutem Zustand, Lieferung möglich. Unser Lager hat 600 Quadratmeter und ist donnerstags bis samstags geöffnet. Jede Woche kommen neue Stücke dazu.""",
  ("Ihre Nachbarin möchte bei einer Firma anfangen und muss sich dafür vorstellen.","d"),
  [("Ein Freund besucht Sie und möchte mit Ihnen eine Radtour machen, hat aber kein Fahrrad.","f","Alquiler de bicis en la estación. El taller solo repara."),
   ("Ihr Sohn hat schlechte Noten in Mathe.","b","Clases particulares de matemáticas."),
   ("Sie ziehen in eine neue Wohnung und brauchen noch einen Schrank.","j","Muebles de segunda mano con entrega. Los Umzugshelfer solo transportan, no venden."),
   ("Sie und Ihr Partner möchten am Samstagabend ins Kino gehen. Ihre Kinder sind 3 und 5.","h","Canguros para noches y fines de semana."),
   ("Ihre Tochter (10) möchte ein Instrument lernen, aber Sie möchten noch keins kaufen.","i","Guitarra desde 8 años con instrumentos prestados."),
   ("Ihr Computer startet nicht mehr, und Sie kennen sich mit Technik nicht aus.","g","Ayuda a domicilio con el ordenador."),
   ("Sie möchten im Urlaub in Italien besser mit den Leuten sprechen können.","0","Hay español, pero no italiano: 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollte man im Urlaub das Handy ausschalten?“","dafür, im Urlaub auf das Handy zu verzichten"),
  ("Ulrike, 41","Im Urlaub will ich mich erholen. Deshalb bleibt mein Handy zwei Wochen lang in der Schublade. Meine Mutter hat die Telefonnummer vom Hotel, das reicht für Notfälle. Am Anfang greife ich noch oft in meine Tasche, aber spätestens am dritten Tag denke ich nicht mehr daran.",True),
  [("Marco, 29","Ohne Handy würde ich mich im Ausland verlaufen. Karten, Fahrpläne, Übersetzungen – das brauche ich alles unterwegs. In Japan habe ich mit einer App sogar mit einem alten Fischer gesprochen, der kein Wort Englisch konnte. Daraus ist ein ganzer Nachmittag geworden, und das wäre anders gar nicht möglich gewesen.",False,"Lo necesita: Nein."),
   ("Brigitte, 63","Früher sind wir auch ohne Handy verreist, und es war wunderbar. Man redet mehr miteinander und schaut sich die Landschaft an statt den Bildschirm. Meine Tochter hat es im letzten Sommer auch einmal versucht. Am Abend haben wir zusammen Karten gespielt und so viel gelacht wie seit Jahren nicht mehr. Das sollten alle einmal ausprobieren.",True,"Ja."),
   ("Jonas, 35","Ich bin selbstständig. Wenn ich zwei Wochen nicht erreichbar bin, verliere ich vielleicht Kunden. Das kann ich mir nicht leisten. Einmal habe ich am Strand einen Anruf bekommen und dadurch einen Auftrag für ein ganzes halbes Jahr gewonnen. Meine Freundin war nicht begeistert, aber von irgendetwas müssen wir ja leben.",False,"Nein."),
   ("Sevgi, 24","Ich mache es so: Fotos ja, aber keine E-Mails und keine sozialen Netzwerke. Das Handy ganz auszuschalten, ist mir zu extrem. Die Bilder zeige ich meinen Freunden dann erst zu Hause bei einem Glas Wein. So habe ich unterwegs meine Ruhe und kann trotzdem nachsehen, wann der nächste Bus fährt.",False,"Lo usa a medias, no lo apaga: Nein."),
   ("Hartmut, 58","Seit ich im Urlaub das Handy zu Hause lasse, schlafe ich viel besser. Das kann ich jedem nur empfehlen. Statt am Morgen zuerst Nachrichten zu lesen, höre ich jetzt die Vögel und koche mir einen Kaffee. Meine Kollegen kommen auch ohne mich zurecht, das war für mich eine wichtige Erkenntnis.",True,"Ja."),
   ("Lisa, 31","Meine Eltern sind alt und krank. Ich muss erreichbar sein, falls etwas passiert. Vor zwei Jahren ist mein Vater gestürzt, als ich gerade in Spanien war. Weil mich die Nachbarin sofort angerufen hat, war ich am nächsten Tag bei ihm im Krankenhaus.",False,"Nein."),
   ("Uwe, 47","Am Anfang war es schwer, aber nach drei Tagen habe ich das Handy gar nicht mehr vermisst. Nächstes Jahr mache ich das wieder. Ich habe dafür zwei dicke Romane gelesen und mit meinem Sohn ein Boot aus Holz gebaut. Er hat danach gesagt, das sei der beste Urlaub gewesen, den wir je hatten.",True,"Ja.")]),
 (("Hausordnung · Studentenwohnheim Am Lindenpark","""1. Ruhezeiten
Von 22 bis 7 Uhr sowie sonntags ganztägig ist auf Ruhe zu achten. Partys in den Gemeinschaftsräumen sind bis 24 Uhr erlaubt, müssen aber eine Woche vorher beim Hausmeister angemeldet werden. Den Schlüssel bekommen Sie am Tag der Feier. Der Raum ist bis zum nächsten Mittag aufzuräumen, und leere Flaschen sind mitzunehmen.

2. Küche
Jede Etage hat eine Gemeinschaftsküche. Geschirr muss nach dem Benutzen sofort gespült werden. Lebensmittel im Kühlschrank sind mit Namen zu beschriften; nicht beschriftete Lebensmittel werden freitags entsorgt. Töpfe und Pfannen gehören allen und müssen in der Küche bleiben. Bitte schalten Sie den Herd immer aus, bevor Sie den Raum verlassen. Einmal im Monat putzen alle gemeinsam.

3. Besuch
Gäste dürfen höchstens drei Nächte hintereinander im Wohnheim übernachten. Für längere Aufenthalte ist eine Genehmigung der Verwaltung nötig. Schreiben Sie dafür mindestens zehn Tage vorher eine E-Mail. Sie sind dafür verantwortlich, dass sich Ihre Gäste an die Hausordnung halten.

4. Fahrräder
Fahrräder dürfen nur im Keller oder in den Fahrradständern vor dem Haus abgestellt werden, nicht in den Fluren. Den Schlüssel für den Keller erhalten Sie gegen eine Kaution von 10 €. Räder, die Türen oder Wege versperren, werden entfernt.

5. Auszug
Das Zimmer muss beim Auszug gereinigt und leer übergeben werden. Ein Termin für die Übergabe ist mindestens zwei Wochen vorher mit dem Hausmeister zu vereinbaren. Der Hausmeister prüft dann mit Ihnen Möbel, Fenster und Heizung. Schäden, die Sie verursacht haben, müssen Sie bezahlen. Bitte denken Sie daran, Ihren Namen vom Briefkasten zu entfernen.""","Sie wohnen seit Kurzem in einem Studentenwohnheim."),
  [("Sie möchten am Samstag im Gemeinschaftsraum Ihren Geburtstag feiern. Sie müssen …",["die Party vorher beim Hausmeister anmelden.","die Party um 22 Uhr beenden.","die Verwaltung mindestens einen Monat vorher um Erlaubnis bitten."],"Hasta las 24 h y avisando al conserje una semana antes; la administración es para visitas largas."),
   ("Ihr Joghurt im Kühlschrank ist verschwunden. Wahrscheinlich …",["stand kein Name darauf.","war er abgelaufen.","haben Sie ihn nicht gespült."],"Lo no etiquetado se tira los viernes."),
   ("Ihre Schwester möchte Sie eine Woche lang besuchen und bei Ihnen schlafen. Sie …",["brauchen dafür eine Erlaubnis.","dürfen das nicht.","müssen dem Hausmeister Bescheid sagen."],"Más de tres noches requiere permiso de la administración."),
   ("Bevor Sie ausziehen, …",["müssen Sie einen Termin mit dem Hausmeister machen.","müssen Sie die Küche putzen.","dürfen Sie Ihr Fahrrad in den Flur stellen."],"Cita para la entrega con dos semanas de antelación.")])),
]
B1_LESEN+=[
B1(19,("""Liebe Leute,

heute möchte ich euch von einem Experiment erzählen, das mein Leben ziemlich verändert hat: Ich habe ein Jahr lang keine neue Kleidung gekauft.

Angefangen hat alles, als ich beim Umzug meinen Kleiderschrank ausräumen musste. Ich habe über 60 T-Shirts gezählt, von denen ich viele noch nie getragen hatte – manche hatten sogar noch das Preisschild. Da habe ich mich wirklich geschämt.

Die Regeln für mein Experiment waren einfach: keine neuen Kleidungsstücke, auch nicht im Angebot. Erlaubt waren nur Unterwäsche und Socken sowie Kleidung aus zweiter Hand, aber höchstens fünf Teile im ganzen Jahr.

Die ersten Wochen waren schwieriger als gedacht. Jedes Mal, wenn ich an einem Schaufenster vorbeiging, wollte ich hineingehen. Also habe ich meinen Weg zur Arbeit geändert und mich von den Newslettern der Online-Shops abgemeldet. Das hat sehr geholfen.

Überrascht hat mich, wie wenig die anderen gemerkt haben. Meine Kollegen haben mich erst nach acht Monaten gefragt, warum ich so oft denselben Pullover trage. Und als ich es ihnen erklärt habe, wollten zwei von ihnen das Experiment sofort selbst machen.

Am Ende habe ich nur drei Teile aus zweiter Hand gekauft und ungefähr 1.200 Euro gespart. Von dem Geld habe ich mir einen Sprachkurs in Italien gegönnt.

Ganz aufhören werde ich mit dem Einkaufen nicht. Aber ich überlege jetzt bei jedem Teil zweimal, ob ich es wirklich brauche.

Eure Johanna""",
 ("Johanna hat ein Jahr lang keine neue Kleidung gekauft.",True),
 [("Johanna hatte viele Kleidungsstücke, die sie nie getragen hatte.",True,"Algunas aún con la etiqueta del precio."),
  ("Während des Experiments durfte Johanna gar keine Kleidung kaufen.",False,"Podía comprar ropa interior, calcetines y hasta cinco prendas de segunda mano."),
  ("Johanna ist einen anderen Weg zur Arbeit gegangen, um nicht in Versuchung zu kommen.",True,"Cambió el camino para no pasar por escaparates."),
  ("Ihre Kollegen haben sofort bemerkt, dass sie keine neue Kleidung trägt.",False,"Tardaron ocho meses en preguntar."),
  ("Johanna hat die erlaubten fünf Teile aus zweiter Hand alle gekauft.",False,"Solo compró tres."),
  ("Mit dem gesparten Geld hat sie eine Reise mit Kurs gemacht.",True,"Un curso de idiomas en Italia.")]),
 (("Immer mehr Senioren studieren","""An deutschen Universitäten sitzen immer mehr ältere Menschen im Hörsaal. Nach Angaben des Statistischen Bundesamts sind derzeit rund 40.000 Gasthörer über 60 Jahre eingeschrieben, doppelt so viele wie vor zehn Jahren. Die meisten interessieren sich für Geschichte, Philosophie oder Kunst. Einer von ihnen ist Werner Hahn, der vierzig Jahre lang als Busfahrer gearbeitet hat. Jetzt sitzt er zweimal pro Woche in einer Vorlesung über das alte Rom und macht sich genaue Notizen.

Gasthörer müssen keine Prüfungen ablegen und bekommen keinen Abschluss. Dafür zahlen sie je nach Universität zwischen 50 und 200 Euro pro Semester. Ein Abitur ist nicht nötig. Man meldet sich am Anfang des Semesters im Sekretariat an und bekommt eine Karte, mit der man auch die Bibliothek und die Mensa benutzen kann.

Bei den jüngeren Studierenden sind die Senioren meistens willkommen. Nur wenn Seminare sehr voll sind, gibt es manchmal Ärger. Einige Universitäten haben deshalb eingeführt, dass reguläre Studierende bei der Platzvergabe Vorrang haben. Sonst profitieren beide Seiten: Die Älteren erzählen, wie sie bestimmte Ereignisse selbst erlebt haben, und die Jüngeren helfen ihnen bei der Suche im Internet. Manchmal geht man danach noch zusammen Kaffee trinken.""",
  [("Heute studieren …",["mehr ältere Menschen als früher.","vor allem Senioren mit Abitur.","weniger junge Leute als vor zehn Jahren."],"El doble que hace diez años. No se necesita bachillerato."),
   ("Gasthörer …",["bezahlen eine Gebühr, machen aber keine Prüfungen.","können nach drei Jahren einen richtigen Abschluss machen.","studieren kostenlos."],"Pagan 50–200 € por semestre y no hacen exámenes."),
   ("Probleme gibt es, wenn …",["zu viele Leute an einem Seminar teilnehmen wollen.","die Senioren im Seminar den Professoren zu viele Fragen stellen.","die Gasthörer nicht bezahlen."],"Cuando los seminarios están llenos; por eso los estudiantes regulares tienen prioridad.")]),
 ("Mit dem Hund ins Büro","""Immer mehr Firmen erlauben ihren Mitarbeitern, den Hund mit zur Arbeit zu bringen. Eine Umfrage unter 500 Unternehmen ergab, dass inzwischen jedes fünfte Büro „hundefreundlich“ ist. In einer Werbeagentur in Köln liegt zum Beispiel Dackel Otto jeden Tag unter dem Schreibtisch seiner Besitzerin. Auf der Internetseite der Firma steht er sogar mit Foto beim Team.

Die Vorteile liegen laut Experten auf der Hand: Hundebesitzer müssen keinen Hundesitter bezahlen und können länger im Büro bleiben. Außerdem machen die Tiere gute Laune, und die Mitarbeiter gehen in der Mittagspause öfter an die frische Luft.

Damit es keinen Streit gibt, sollten allerdings klare Regeln gelten. Alle Kollegen müssen einverstanden sein, und es dürfen nur ruhige, gut erzogene Hunde mitkommen. Manche Firmen erlauben höchstens zwei Hunde gleichzeitig im Büro. Wichtig ist auch ein ruhiger Platz mit einer Decke und Wasser. Und wenn ein wichtiger Kunde Angst vor Tieren hat, muss an diesem Tag eine andere Lösung gefunden werden.""",
  [("In jedem fünften Büro …",["dürfen Hunde mitgebracht werden.","gibt es einen eigenen Hund.","arbeiten Hundesitter in der Mittagspause."],"Uno de cada cinco es «hundefreundlich»."),
   ("Ein Vorteil ist, dass …",["die Mitarbeiter mittags mehr nach draußen gehen.","die Mitarbeiter weniger Pausen machen.","die Firma Geld spart."],"Salen más al aire libre; el ahorro del Hundesitter es del empleado, no de la empresa."),
   ("Hunde sollten nur ins Büro kommen, wenn …",["die Kollegen nichts dagegen haben.","sie nicht größer als ein bestimmtes Maß sind.","der Chef selbst einen Hund hat."],"Todos los compañeros deben estar de acuerdo.")])),
 ("""a  Reisebüro Fernweh
Rundreisen durch Asien und Südamerika, zwei bis drei Wochen. Kleine Gruppen, erfahrene Reiseleiter und gute Hotels. Beim Infoabend am 12. Mai zeigen wir Ihnen Bilder und beantworten Fragen.

b  Campingplatz Seeblick
Zelt- und Wohnmobilplätze direkt am See, Hunde erlaubt. Mit Laden, Spielplatz und modernen Duschen. Von Juni bis August empfehlen wir, früh zu reservieren.

c  Jugendherberge Altstadt
Günstige Zimmer für Gruppen und Familien, mitten in der Stadt. Das Frühstück ist inklusive, ein warmes Abendessen können Sie dazubuchen. Museum und Theater sind zu Fuß erreichbar.

d  Wellnesshotel Bergruh
Sauna, Massagen, Yoga – Entspannung pur. Kinder unter 14 nicht erlaubt. Am Abend verwöhnt Sie unsere Küche mit einem Menü bei Kerzenlicht. Günstige Angebote für zwei Nächte finden Sie online.

e  Kletterhalle Gipfelstürmer
Kurse für Anfänger, Kinder ab 6 Jahren, Ausrüstung kann geliehen werden. Unsere Trainer achten auf die Sicherheit und machen jedem Mut. Der Einführungskurs dauert zwei Stunden.

f  Ferienbauernhof Kuhglocke
Urlaub mit Tieren: Kinder helfen im Stall und reiten auf Ponys. Die Eltern können in der Zeit wandern oder sich ausruhen. Alle Zimmer haben eine kleine Küche.

g  Kanuverleih Flussabwärts
Tagestouren auf der Lahn, Rücktransport mit dem Bus inklusive. Wir haben Boote für zwei, vier oder acht Personen. Schwimmwesten sind Pflicht und inklusive.

h  Stadtführungen „Krimi-Tour“
Abends auf den Spuren berühmter Kriminalfälle, ab 16 Jahren. Unser Führer trägt Mantel und Hut wie ein Kommissar von 1920. Treffpunkt ist um 21 Uhr am alten Gefängnis.

i  Sprachreisen Lingo
Englisch lernen in Irland, mit Wohnen in einer Gastfamilie. Für Jugendliche ab 14 und Erwachsene. Vormittags haben Sie Unterricht, nachmittags gibt es Ausflüge und Sport.

j  Busreisen Weber
Tagesfahrten zu Weihnachtsmärkten, Abfahrt ab Busbahnhof. Im November und Dezember fahren wir nach Nürnberg, Dresden und Straßburg. Der heiße Punsch auf der Rückfahrt ist gratis.""",
  ("Sie möchten mit Ihrer Familie eine Woche Urlaub machen, wo Ihre Kinder Tiere erleben.","f"),
  [("Sie möchten ein Wochenende nur mit Ihrem Partner verbringen und sich ausruhen.","d","Hotel de bienestar sin niños."),
   ("Sie möchten mit Ihren Freunden einen Tag lang auf dem Wasser verbringen.","g","Excursiones en canoa de un día."),
   ("Ihr Sohn (15) möchte in den Ferien sein Englisch verbessern.","i","Viaje lingüístico a Irlanda."),
   ("Sie machen mit Ihrem Hund Urlaub und möchten draußen schlafen.","b","Camping con perros permitidos."),
   ("Sie suchen für Ihre Schulklasse eine preiswerte Unterkunft in der Stadt.","c","Albergue juvenil para grupos."),
   ("Ihre Tochter (8) möchte gern einmal klettern, hat aber keine Ausrüstung.","e","Niños desde 6 años, se presta el equipo."),
   ("Ihre Großeltern möchten im Sommer eine Schifffahrt auf dem Rhein machen.","0","Los autobuses solo van a mercados navideños y las canoas son para remar: 0.")]),
 (("In einer Zeitung lesen Sie Kommentare zum Thema „Sollten Supermärkte Lebensmittel kurz vor dem Ablaufdatum verschenken müssen?“","dafür, dass Supermärkte diese Lebensmittel verschenken müssen"),
  ("Anja, 38","Es ist ein Skandal, wie viel Essen jeden Tag weggeworfen wird. Ein Gesetz, das das verbietet, ist längst überfällig. Als Studentin habe ich in einem Supermarkt gearbeitet und musste jeden Abend ganze Kisten mit gutem Obst in die Tonne werfen. Mitnehmen durften wir nichts. Das vergesse ich nie.",True),
  [("Klaus, 61, Filialleiter","Wir geben schon jetzt viel an die Tafel. Aber das ist freiwillig, und so soll es auch bleiben. Ein Zwang bringt nur mehr Bürokratie. Jeden Dienstag und Freitag kommt ein Wagen vorbei, und wir packen zusammen die Kisten ein. Dafür brauche ich keinen Beamten, der kommt und jeden Joghurt einzeln zählen möchte.",False,"Ya donan, pero contra la obligación: Nein."),
   ("Mia, 22","In Frankreich gibt es so ein Gesetz schon seit Jahren, und es funktioniert. Warum also nicht auch bei uns? Während meines Austauschjahrs in Lyon habe ich bei so einer Verteilung geholfen. Jeden Abend kamen Brot, Käse und Gemüse an, und nach einer Stunde war alles weg.",True,"Ja."),
   ("Bernd, 49","Wer haftet, wenn jemand von einem abgelaufenen Joghurt krank wird? Das Risiko ist mir zu groß. Ich habe selbst einen kleinen Laden, und einmal wollte mich ein Kunde wegen eines alten Salats verklagen. So etwas kostet Geld und Nerven, auch wenn man am Ende recht bekommt.",False,"Nein."),
   ("Fatma, 34","Viele Familien haben wenig Geld. Für sie wäre das eine große Hilfe. Die Supermärkte sollten dazu verpflichtet werden. Ich kenne eine Mutter mit vier Kindern, die am Ende des Monats nur noch Nudeln kocht. Zwei Straßen weiter wird zur selben Zeit frisches Gemüse weggeworfen. Das passt doch nicht zusammen.",True,"Ja."),
   ("Rolf, 70","Besser wäre es, wenn die Supermärkte gar nicht erst so viel bestellen würden. Dann müsste man auch nichts verschenken. Warum müssen abends um acht noch zehn verschiedene Sorten Brot im Regal liegen? Früher war beim Bäcker um sechs eben alles weg, und wir haben am nächsten Morgen wieder etwas bekommen.",False,"Propone otra solución: Nein."),
   ("Jana, 27","Ich arbeite ehrenamtlich bei der Tafel und sehe jeden Tag, wie wichtig diese Spenden sind. Wenn alle Märkte mitmachen müssten, könnten wir viel mehr Menschen helfen. Letzten Samstag standen fast zweihundert Leute vor unserer Tür, und schon um elf Uhr waren die Regale leer. Den Letzten in der Reihe mussten wir sagen, dass nichts mehr da ist.",True,"Ja."),
   ("Henrik, 44","Ich finde, das muss jeder Laden selbst entscheiden dürfen. Der Staat sollte sich da raushalten. Der eine Händler backt aus alten Bananen Kuchen, der andere verkauft am Abend alles zum halben Preis. Das sind gute Ideen, und keine davon kam von einer Behörde.",False,"Nein.")]),
 (("Teilnahmebedingungen · Fotowettbewerb „Unsere Stadt im Wandel“","""1. Wer darf teilnehmen?
Teilnehmen dürfen alle Personen, die in der Stadt wohnen. Jugendliche unter 18 Jahren brauchen die Erlaubnis ihrer Eltern. Mitarbeiter der Stadtverwaltung sind von der Teilnahme ausgeschlossen. Auch Schulklassen und Vereine können sich beteiligen; hier gilt jeder Schüler und jedes Mitglied als einzelner Teilnehmer. Kosten entstehen Ihnen nicht.

2. Fotos
Jede Person darf maximal drei Fotos einreichen. Die Fotos müssen in diesem Jahr aufgenommen worden sein und dürfen nicht schon in einem anderen Wettbewerb gezeigt worden sein. Erlaubt sind Bilder in Farbe und in Schwarz-Weiß. Personen dürfen nur zu erkennen sein, wenn sie damit einverstanden sind. Kleine Korrekturen am Computer sind möglich, das Motiv darf aber nicht verändert werden.

3. Einsendung
Die Fotos sind bis zum 30. September per E-Mail zu senden. Bitte geben Sie Ihren Namen, Ihre Adresse und den Ort an, an dem das Foto gemacht wurde. Schreiben Sie außerdem in zwei oder drei Sätzen, was das Bild zeigt. Sie erhalten danach eine kurze Bestätigung. Später eingesandte Bilder können wir nicht berücksichtigen.

4. Preise
Eine Jury wählt die drei besten Fotos aus. Der erste Preis ist ein Gutschein über 300 €. Alle ausgewählten Fotos werden im Rathaus ausgestellt. Der zweite und der dritte Preis sind jeweils ein Fotobuch über unsere Region. Die Gewinner werden im November per E-Mail benachrichtigt und zu einer kleinen Feier eingeladen.

5. Rechte
Mit der Teilnahme erlauben Sie der Stadt, die Fotos kostenlos in Broschüren und im Internet zu verwenden. Ihr Name wird dabei immer genannt. Ihre Adresse benutzen wir nur für den Wettbewerb und geben sie nicht an andere weiter.""","Sie möchten an einem Fotowettbewerb teilnehmen."),
  [("Ihr Sohn ist 16 und möchte mitmachen. Er …",["braucht dafür Ihre Zustimmung.","darf nicht teilnehmen.","darf nur ein Foto schicken."],"Menores de 18 con permiso de los padres."),
   ("Sie haben ein schönes Foto vom letzten Jahr. Sie …",["können es nicht einsenden.","können es einsenden, wenn es noch in keinem Wettbewerb war.","müssen den Ort angeben."],"Las fotos deben ser de este año."),
   ("Mit Ihrem Foto müssen Sie auch …",["angeben, wo es aufgenommen wurde.","eine Teilnahmegebühr zahlen.","einen Brief ans Rathaus schicken."],"Nombre, dirección y lugar de la foto, por e-mail."),
   ("Wenn Sie teilnehmen, …",["darf die Stadt Ihr Foto ohne Bezahlung benutzen.","bekommen Sie einen Gutschein.","wird Ihr Foto im Rathaus gezeigt."],"Se cede el uso gratuito; el vale y la exposición son solo para los elegidos.")])),
]
B1_LESEN+=[
B1(20,("""Hallo zusammen,

wie ihr wisst, habe ich im Frühling mit 45 Jahren angefangen, Klavier zu lernen. Jetzt, nach einem halben Jahr, möchte ich eine kleine Bilanz ziehen.

Als Kind hatte ich keinen Musikunterricht, weil meine Eltern sich das nicht leisten konnten. Später hatte ich dann immer andere Prioritäten: Ausbildung, Kinder, Hausbau. Erst als meine jüngste Tochter ausgezogen ist und ihr altes Klavier bei uns stehen geblieben ist, habe ich mich getraut.

Meine Lehrerin heißt Frau Sommer und ist ungefähr so alt wie ich. Ich hatte befürchtet, dass ich bei einer jungen Studentin landen würde, die mich nicht versteht. Aber Frau Sommer unterrichtet sehr viele Erwachsene und weiß genau, dass wir anders lernen als Kinder: langsamer, aber dafür mit mehr Geduld.

Am schwierigsten finde ich es, mit beiden Händen gleichzeitig zu spielen. Meine linke Hand macht oft einfach, was sie will! Außerdem fehlt mir manchmal die Zeit. Frau Sommer sagt, es ist besser, jeden Tag 15 Minuten zu üben als einmal pro Woche zwei Stunden. Daran versuche ich mich zu halten, auch wenn es nicht immer klappt.

Letzten Monat hatte ich meinen ersten „Auftritt“: Ich habe beim Geburtstag meiner Mutter ein einfaches Stück gespielt. Ich war furchtbar nervös und habe zweimal einen Fehler gemacht, aber meine Mutter hatte Tränen in den Augen.

Mein Ziel für das nächste Jahr: ein Stück von Bach. Frau Sommer meint, das sei realistisch.

Euer Thomas""",
 ("Thomas spielt seit einem halben Jahr Klavier.",True),
 [("Thomas hatte als Kind schon einmal Klavierunterricht.",False,"Sus padres no podían pagarlo."),
  ("Das Klavier gehörte früher seiner Tochter.",True,"Su hija menor lo dejó al irse de casa."),
  ("Thomas hat eine junge Lehrerin.",False,"Lo temía, pero tiene más o menos su edad."),
  ("Laut seiner Lehrerin sollte Thomas lieber oft und kurz üben.",True,"15 minutos al día mejor que dos horas a la semana."),
  ("Beim Geburtstag seiner Mutter hat Thomas ohne Fehler gespielt.",False,"Cometió dos errores."),
  ("Seine Lehrerin glaubt, dass er sein Ziel erreichen kann.",True,"Dice que es realista.")]),
 (("Weniger Unfälle durch Tempo 30?","""Seit einem Jahr gilt in der Innenstadt von Kassel auf fast allen Straßen Tempo 30. Jetzt hat die Stadt eine erste Bilanz gezogen: Die Zahl der Unfälle ist um 15 Prozent zurückgegangen, die Zahl der Schwerverletzten sogar um ein Drittel.

Auch der Lärm hat abgenommen, berichten Anwohner. Viele hatten erwartet, dass es mehr Staus geben würde. Messungen zeigen aber, dass Autos für eine Fahrt durch die Innenstadt im Durchschnitt nur eine Minute länger brauchen als vorher. Eine Anwohnerin erzählt, dass sie im Sommer wieder bei offenem Fenster schlafen kann. Auch ihre Kinder dürfen jetzt allein mit dem Fahrrad zur Schule fahren, was sie früher nie erlaubt hätte.

Nicht alle sind zufrieden. Der Einzelhandel befürchtet, dass weniger Kunden aus dem Umland in die Stadt kommen. Busunternehmen beschweren sich, dass ihre Fahrpläne nicht mehr stimmen. Die Stadt will die Regelung trotzdem beibehalten. Im Herbst sollen die Pläne der Buslinien überarbeitet werden. Außerdem sind an drei großen Kreuzungen neue Schilder geplant, weil manche Fahrer die Regel offenbar immer noch nicht bemerkt haben.""",
  [("Seit Tempo 30 gilt, …",["gibt es weniger schwere Unfälle.","gibt es keine Unfälle mehr.","fahren weniger Autos in die Stadt."],"Un tercio menos de heridos graves; los accidentes siguen existiendo."),
   ("Die Autofahrer …",["brauchen nur wenig länger als früher.","stehen öfter im Stau.","fahren jetzt lieber um die ganze Stadt herum."],"Solo un minuto más de media; los atascos no llegaron."),
   ("Die Busunternehmen …",["haben Probleme mit ihren Fahrplänen.","haben mehr Fahrgäste.","fordern eigene Busspuren."],"Sus horarios ya no cuadran.")]),
 ("Ein Café, in dem man Reparieren lernt","""Ein kaputter Toaster, eine Hose mit Loch, ein Fahrrad mit platten Reifen: Statt solche Dinge wegzuwerfen, bringen die Menschen in Bremen sie jeden ersten Samstag im Monat ins „Reparatur-Café“. Dort helfen ehrenamtliche Experten – Elektriker, Schneiderinnen, Fahrradmechaniker – kostenlos bei der Reparatur. Schon eine halbe Stunde vor Beginn stehen die Ersten vor der Tür. Wer warten muss, setzt sich an einen der Tische und kommt schnell mit anderen ins Gespräch.

Wichtig ist den Organisatoren, dass die Besucher selbst mitarbeiten. „Wir sind keine Werkstatt, in der man etwas abgibt und später wieder abholt“, sagt Gründerin Karin Ohlsen. „Die Leute sollen lernen, wie sie es beim nächsten Mal selbst machen können.“

Etwa zwei Drittel der Gegenstände können repariert werden. Ersatzteile müssen die Besucher allerdings selbst bezahlen. Über eine kleine Spende für Kaffee und Kuchen freut sich das Team trotzdem. Besonders gut in Erinnerung ist allen eine alte Spieluhr geblieben. Vier Leute haben sich drei Stunden lang um sie gekümmert, und als sie endlich wieder spielte, hat der ganze Raum geklatscht.""",
  [("Im Reparatur-Café …",["helfen Fachleute, ohne Geld dafür zu bekommen.","kann man gebrauchte Geräte kaufen.","arbeiten nur Elektriker."],"Expertos voluntarios y gratis; también costureras y mecánicos."),
   ("Die Besucher …",["sollen bei der Reparatur selbst helfen.","können ihre Sachen abgeben und später abholen.","müssen einen Kurs besuchen."],"La fundadora dice justo que no es un taller de dejar y recoger."),
   ("Kosten entstehen für die Besucher, wenn …",["neue Teile nötig sind.","die Reparatur nicht klappt.","sie Kaffee trinken."],"Las piezas de repuesto se pagan; el café es donativo voluntario.")])),
 ("""a  Elektro Brandt
Verkauf und Reparatur von Waschmaschinen und Kühlschränken, schneller Service. Bei einem neuen Gerät nehmen wir das alte kostenlos mit. Rufen Sie uns an, oft kommen wir noch am selben Tag.

b  Schneiderei Nadel & Faden
Änderungen und Reparaturen von Kleidung, auch Express-Service. Auch neue Reißverschlüsse und Knöpfe sind kein Problem. Normale Aufträge sind nach drei Tagen fertig.

c  Gartenbau Grün
Wir pflegen Ihren Garten: Rasen mähen, Hecke schneiden, Bäume fällen. Wir kommen regelmäßig oder nur einmal im Jahr. Äste und Blätter nehmen wir natürlich mit.

d  Malerbetrieb Farbenfroh
Wände streichen, tapezieren – auch kleine Aufträge. Wir beraten Sie zu Hause und bringen Muster mit. Am Abend können Sie den Raum schon wieder benutzen.

e  Schlüsseldienst 24
Tür zu, Schlüssel weg? Wir kommen Tag und Nacht. Sie erfahren den Preis schon am Telefon. In der Regel sind wir innerhalb von dreißig Minuten bei Ihnen.

f  Haushaltshilfe Sauber
Wir putzen Ihre Wohnung, auch einmalig nach einer Party oder einem Umzug. Unser Team bringt alle Geräte und Mittel mit. Fenster und Balkon machen wir auf Wunsch ebenfalls sauber.

g  Tierpension Pfötchen
Wir betreuen Ihre Katze oder Ihren Hund, während Sie verreist sind. Es gibt einen großen Garten, und wir spielen viel mit den Tieren. Bitte bringen Sie den Impfpass mit.

h  Fahrschule Grüne Welle
Führerschein Klasse B, Intensivkurse in den Ferien. In drei Wochen zur Prüfung für das Auto, andere Klassen bieten wir nicht an. Fahrstunden auch am Abend.

i  Computerkurse für Senioren
Internet, E-Mail, Videotelefonie – in kleinen Gruppen. Geräte sind vorhanden, Sie können aber auch Ihr eigenes mitbringen. Zu jeder Stunde gibt es ein Blatt mit großer Schrift.

j  Partyservice Lecker
Buffets für Feiern ab 20 Personen, Lieferung und Abholung. Von der Suppe bis zum Nachtisch bereiten wir alles frisch zu. Teller und Gläser können Sie dazu mieten.""",
  ("Ihre Waschmaschine ist kaputt.","a"),
  [("Sie haben eine Hose gekauft, aber sie ist zu lang.","b","Arreglos de ropa."),
   ("Sie möchten Ihr Wohnzimmer in einer neuen Farbe haben.","d","Pintores, también encargos pequeños."),
   ("Sie fahren zwei Wochen in Urlaub und wissen nicht, wohin mit Ihrer Katze.","g","Residencia para mascotas."),
   ("Ihre Oma möchte mit ihren Enkeln in Australien per Video sprechen.","i","Videollamadas para mayores."),
   ("Sie kommen spät nachts nach Hause und finden Ihren Wohnungsschlüssel nicht.","e","Cerrajero día y noche."),
   ("Sie möchten Ihren 50. Geburtstag mit 40 Gästen feiern und nicht selbst kochen.","j","Buffets desde 20 personas."),
   ("Ihr Sohn möchte den Motorradführerschein machen.","0","La autoescuela solo ofrece la clase B (coche): 0.")]),
 (("In einer Zeitschrift lesen Sie Kommentare zum Thema „Sollten alle Jugendlichen nach der Schule ein soziales Jahr machen?“","dafür, dass ein soziales Jahr Pflicht wird"),
  ("Heike, 50","In einem sozialen Jahr lernen junge Leute, Verantwortung zu übernehmen. Das sollte für alle verpflichtend sein. Meine beiden Söhne haben vorher nur an sich gedacht, wie das in dem Alter eben ist. Seit der eine mit behinderten Kindern gearbeitet hat, fragt er sogar mich, wie es mir geht.",True),
  [("Can, 19","Ich möchte direkt nach dem Abitur studieren. Ein Jahr zu verlieren, nur weil der Staat es will, finde ich falsch. Ich weiß schon seit der achten Klasse, dass ich Ingenieur werden will, und habe dafür viel gelernt. Helfen kann ich auch so: Am Samstag trainiere ich eine Kindermannschaft im Judo.",False,"Nein."),
   ("Rosemarie, 72","Unsere Altenheime und Krankenhäuser brauchen dringend Hilfe. Wenn jeder junge Mensch ein Jahr mitarbeiten müsste, wäre das für alle ein Gewinn. Als ich letztes Jahr in der Klinik lag, hat mir ein junger Mann jeden Nachmittag die Zeitung vorgelesen. Die Schwestern hätten dafür niemals Zeit gehabt. Wir schreiben uns heute noch.",True,"Ja."),
   ("Stefan, 41","Ich habe selbst ein freiwilliges Jahr gemacht, und es war toll. Aber gerade weil es freiwillig war, war ich motiviert. Mit Zwang funktioniert das nicht. In unserer Gruppe war einer dabei, den seine Eltern geschickt hatten. Er saß den ganzen Tag am Handy, und die alten Leute haben das natürlich gemerkt. Damit ist keinem geholfen.",False,"Le gustó, pero está contra la obligación: Nein."),
   ("Leonie, 17","Viele in meiner Klasse wissen nach der Schule nicht, was sie machen wollen. Ein Pflichtjahr würde ihnen helfen, das herauszufinden. Meine Schwester hat zweimal das Studienfach gewechselt und dabei viel Zeit und Geld verloren. Ein Jahr im Kindergarten oder bei der Feuerwehr hätte ihr damals bestimmt gutgetan.",True,"Ja."),
   ("Werner, 66","Wer soll das alles bezahlen? Und wer betreut die jungen Leute? Das ist nicht durchdacht. Ich habe dreißig Jahre in einem Pflegeheim gearbeitet. Wenn wir neue Praktikanten hatten, musste immer jemand danebenstehen und alles erklären. Diese Person fehlte dann bei den Bewohnern.",False,"Nein."),
   ("Amira, 35","Mein Bruder hat im sozialen Jahr gemerkt, dass er Krankenpfleger werden will. So etwas sollte jeder erleben – deshalb bin ich für eine Pflicht. Vorher wollte er unbedingt etwas mit Computern machen. Nach zwei Wochen im Krankenhaus rief er mich an und erzählte eine Stunde lang nur von seinen Patienten.",True,"Ja."),
   ("Dirk, 53","Man kann junge Menschen nicht zwingen, sich zu engagieren. Besser wäre es, das freiwillige Jahr besser zu bezahlen. Mein Sohn hätte es gern gemacht, aber von vierhundert Euro im Monat kann in unserer Stadt niemand eine Wohnung bezahlen. Er hat dann doch lieber gleich eine Ausbildung angefangen.",False,"Nein.")]),
 (("Ausleihbedingungen · Stadtbibliothek","""1. Bibliotheksausweis
Für die Ausleihe brauchen Sie einen Bibliotheksausweis. Er kostet für Erwachsene 15 € im Jahr. Kinder, Schüler und Studierende erhalten ihn kostenlos. Bitte bringen Sie zur Anmeldung Ihren Personalausweis mit, Studierende auch ihren Studentenausweis. Die Karte ist persönlich; andere Personen dürfen sie nicht benutzen. Ändert sich Ihre Adresse, teilen Sie uns das bitte bald mit.

2. Leihfrist
Bücher können vier Wochen ausgeliehen werden, DVDs und Zeitschriften eine Woche. Die Leihfrist kann zweimal online verlängert werden, wenn kein anderer Leser das Medium vorbestellt hat. Sie können bis zu zwanzig Medien gleichzeitig ausleihen. Ist ein Buch nicht da, reservieren wir es gern für Sie. Wir benachrichtigen Sie, sobald es zurückgekommen ist, und legen es eine Woche für Sie bereit.

3. Gebühren
Bei verspäteter Rückgabe werden pro Medium und Tag 0,50 € berechnet. Bei Verlust oder Beschädigung müssen Sie den Wiederbeschaffungswert ersetzen. Wenn Sie mehr als 20 € schulden, können Sie nichts mehr ausleihen, bis alles bezahlt ist. Bezahlen können Sie bar oder mit Karte.

4. Rückgabe
Außerhalb der Öffnungszeiten können Medien in den Rückgabekasten am Eingang geworfen werden. DVDs geben Sie bitte nur an der Theke zurück. Medien, die nach 18 Uhr dort liegen, gelten als am nächsten Tag zurückgegeben. Bei Fragen hilft Ihnen unser Team während der Öffnungszeiten von Dienstag bis Samstag gern weiter. Sonntags und montags ist die Bibliothek geschlossen.""","Sie möchten Bücher in der Stadtbibliothek ausleihen."),
  [("Ihre Tochter studiert. Für den Ausweis …",["muss sie nichts bezahlen.","zahlt sie 15 €.","braucht sie eine Bescheinigung der Eltern."],"Gratis para estudiantes."),
   ("Sie möchten ein Buch länger behalten. Das ist möglich, wenn …",["niemand anderes es reserviert hat.","Sie eine Gebühr bezahlen.","Sie in die Bibliothek kommen."],"Se puede prorrogar online si nadie lo ha reservado."),
   ("Sie haben am Sonntag eine DVD zurückzugeben. Sie …",["müssen warten, bis die Bibliothek geöffnet ist.","können sie in den Rückgabekasten werfen.","können sie bei einem Nachbarn abgeben."],"Los DVD solo en el mostrador, no en el buzón."),
   ("Sie haben ein Buch verloren. Sie müssen …",["das Buch bezahlen.","0,50 € pro Tag zahlen.","einen neuen Ausweis kaufen."],"Hay que pagar su valor de reposición.")])),
]
