# Goethe-Zertifikat A1 (Start Deutsch 1) · Modellsatz 1 propio
def it(p,o,c,exp="",**k):
    d={"p":p,"o":o,"c":c,"exp":exp}; d.update(k); return d
RF=["Richtig","Falsch"]
def rf(p,v,exp="",**k): return it(p,RF,0 if v else 1,exp,**k)
def A(id,veces,lineas,titulo=None): return {"id":id,"veces":veces,"lineas":lineas,"titulo":titulo}
def campo(p,resp,exp=""): return {"p":p,"o":[],"r":resp,"c":0,"exp":exp}

a1_lesen={"id":"goethe-a1-lesen-1","examen":"goethe","nivel":"A1","modulo":"lesen","titulo":"Modellsatz 1","minutos":25,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie die zwei Texte und die Aufgaben 1 bis 5. Sind die Aussagen Richtig oder Falsch?","texto":"""Text 1

Liebe Anna,

ich bin jetzt in Hamburg! Die Reise war lang, aber gut. Ich wohne bei meiner Tante Eva, sie hat eine große Wohnung mit Garten. Morgen beginnt mein Deutschkurs. Er ist jeden Tag von 9 bis 12 Uhr, am Nachmittag habe ich frei. Am Samstag fahre ich mit Eva an die Ostsee. Kommst du im Mai nach Hamburg? Dann zeige ich dir die Stadt.

Viele Grüße
Laura


Text 2

Hallo Peter,
ich bin beim Arzt und komme erst um 18 Uhr nach Hause. Bitte kauf noch Brot und Milch. Das Geld liegt auf dem Tisch in der Küche. Und ruf bitte Oma an, sie hat heute Geburtstag!
Mama""",
 "beispiel":rf("Laura ist in Hamburg.",True),
 "items":[
 rf("Laura wohnt in einem Hotel.",False,"Vive en casa de su tía Eva."),
 rf("Der Deutschkurs ist am Nachmittag.",False,"Es de 9 a 12; por la tarde está libre."),
 rf("Am Samstag fährt Laura an die Ostsee.",True,"«Am Samstag fahre ich mit Eva an die Ostsee»."),
 rf("Das Geld ist in der Küche.",True,"«auf dem Tisch in der Küche»."),
 rf("Peter soll Oma besuchen.",False,"Tiene que llamarla («ruf bitte Oma an»), no visitarla.")]},
{"titulo":"Teil 2","consigna":"Lesen Sie die Texte und die Aufgaben 6 bis 10. Wo finden Sie Informationen? Wählen Sie a oder b.",
 "items":[
 it("Sie möchten am Sonntag mit dem Zug von Berlin nach Leipzig fahren.",["www.bahn.de\nFahrpläne, Tickets und Angebote für ganz Deutschland","www.berlin-bus.de\nStadtbus Berlin: Linien und Preise"],0,"Tren entre ciudades = la Bahn. La b es solo el autobús urbano de Berlín."),
 it("Sie suchen einen Deutschkurs am Abend.",["Volkshochschule\nDeutsch A1: Montag und Mittwoch, 18.30–20 Uhr","Sprachschule Hallo\nDeutsch A1: Montag bis Freitag, 9–12 Uhr"],0,"Por la tarde-noche: lunes y miércoles a las 18:30."),
 it("Sie möchten am Wochenende schwimmen gehen.",["Hallenbad Nord\nMontag–Freitag 7–21 Uhr, Samstag und Sonntag geschlossen","Freizeitbad Aqua\nTäglich 10–22 Uhr"],1,"La a cierra el fin de semana; la b abre todos los días."),
 it("Ihr Kind ist krank. Sie brauchen am Samstag einen Arzt.",["Dr. Kraus, Kinderarzt\nSprechstunde Montag–Freitag 8–12 Uhr","Ärztlicher Bereitschaftsdienst\nAm Wochenende und an Feiertagen: Tel. 116 117"],1,"El pediatra no abre el sábado; el servicio de guardia sí."),
 it("Sie möchten ein gebrauchtes Fahrrad kaufen.",["Fahrrad Meyer\nNeue Fahrräder ab 399 €","Flohmarkt am Rathaus\nJeden Samstag: Möbel, Kleidung, Fahrräder"],1,"Gebraucht = de segunda mano: el mercadillo. La a vende bicis nuevas.")]},
{"titulo":"Teil 3","consigna":"Lesen Sie die Texte und die Aufgaben 11 bis 15. Sind die Aussagen Richtig oder Falsch?",
 "items":[
 rf("An der Tür der Bäckerei:\n„Heute geschlossen! Ab morgen wieder ab 6 Uhr für Sie da.“\n\nSie können heute in der Bäckerei Brot kaufen.",False,"Hoy está cerrada."),
 rf("An der Arztpraxis:\n„Praxis Dr. Lehmann – Wir sind umgezogen! Neue Adresse: Bahnhofstraße 12, 2. Stock.“\n\nDie Praxis ist jetzt in der Bahnhofstraße.",True,"«Neue Adresse: Bahnhofstraße 12»."),
 rf("Im Bus:\n„Fahrkarten bitte beim Fahrer kaufen. Wir nehmen keine 50-Euro-Scheine.“\n\nSie können im Bus eine Fahrkarte kaufen.",True,"Se compran al conductor (pero no con billetes de 50)."),
 rf("Im Supermarkt:\n„Flaschenautomat kaputt – bitte Flaschen an der Kasse abgeben.“\n\nSie geben die Flaschen am Automaten zurück.",False,"La máquina está rota: se devuelven en caja."),
 rf("In der Sprachschule:\n„Kurs A1 heute nicht in Raum 3, sondern in Raum 7!“\n\nDer Kurs ist heute in Raum 7.",True,"«nicht in Raum 3, sondern in Raum 7».")]}]}

a1_hoeren={"id":"goethe-a1-hoeren-1","examen":"goethe","nivel":"A1","modulo":"hoeren","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Was ist richtig? Wählen Sie die richtige Lösung a, b oder c. Sie hören jeden Text zweimal.",
 "items":[
 it("Wie spät ist es?",["15.15 Uhr","14.45 Uhr","15.30 Uhr"],0,"«Viertel nach drei» = 15:15. «Viertel vor» sería 14:45.",audio=A("a1h1-1",2,[["F1","Entschuldigung, wie spät ist es?"],["M1","Es ist Viertel nach drei."],["F1","Oh, schon so spät! Danke."],["M1","Müssen Sie zum Zug?"],["F1","Nein, zum Arzt. Mein Termin ist um halb vier. Wie komme ich zur Gartenstraße?"],["M1","Das ist nicht weit. Gehen Sie hier geradeaus und dann links."],["F1","Vielen Dank! Auf Wiedersehen."]],"Text 1")),
 it("Was kauft der Mann?",["🍎","🍎🍌","🍌"],1,"Un kilo de manzanas «und zwei Bananen».",img=True,audio=A("a1h1-2",2,[["F2","Guten Tag! Was möchten Sie, bitte?"],["M2","Ich möchte bitte ein Kilo Äpfel."],["F2","Gern. Noch etwas?"],["M2","Ja, und zwei Bananen, bitte."],["F2","Das macht zusammen vier Euro zwanzig. Brauchen Sie eine Tasche?"],["M2","Nein danke, ich habe eine Tasche dabei. Hier sind fünf Euro."],["F2","Und achtzig Cent zurück. Schönen Tag noch!"]],"Text 2")),
 it("Wohin fährt die Frau?",["nach Nürnberg","nach München","nach Hamburg"],1,"Dice Núremberg, pero se corrige: «nein, Entschuldigung, nach München».",audio=A("a1h1-3",2,[["M3","Guten Morgen. Bitte schön?"],["F3","Guten Morgen. Eine Fahrkarte nach Nürnberg, bitte … nein, Entschuldigung, nach München."],["M3","Einfach oder hin und zurück?"],["F3","Hin und zurück, bitte."],["M3","Fahren Sie heute?"],["F3","Ja, jetzt gleich. Wann fährt der nächste Zug?"],["M3","In zwanzig Minuten, von Gleis acht. Das macht neunundachtzig Euro."],["F3","Kann ich mit Karte bezahlen?"],["M3","Ja, natürlich."]],"Text 3")),
 it("Welches Zimmer hat Herr Klein?",["204","214","240"],1,"«Zimmer 214, im zweiten Stock».",audio=A("a1h1-4",2,[["M1","Guten Tag, mein Name ist Klein. Ich habe ein Zimmer reserviert."],["F1","Ja, Herr Klein. Sie haben Zimmer 214, im zweiten Stock. Hier ist Ihr Schlüssel."],["M1","Danke. Gibt es im Zimmer Internet?"],["F1","Ja, das Internet ist kostenlos. Frühstück gibt es von sieben bis zehn Uhr hier unten im Restaurant."],["M1","Sehr gut. Und wo ist der Aufzug?"],["F1","Gleich hier rechts."]],"Text 4")),
 it("Wie ist das Wetter morgen?",["☀️","🌧️","❄️"],1,"«es regnet morgen».",img=True,audio=A("a1h1-5",2,[["F2","Fahren wir morgen an den See? Dort können wir schwimmen und ein Picknick machen."],["M2","Ich weiß nicht. Im Radio sagen sie, morgen regnet es."],["F2","Schade! Dann gehen wir ins Kino. Kennst du einen guten Film?"],["M2","Ja, im Kino am Markt läuft ein lustiger Film aus Frankreich. Er beginnt um fünf."],["F2","Super. Dann treffen wir uns um halb fünf vor dem Kino."]],"Text 5")),
 it("Was trinkt die Frau?",["☕","🍵","🥛"],1,"No toma café: «Ich nehme einen Tee», sin leche.",img=True,audio=A("a1h1-6",2,[["M3","Hallo Eva, komm rein! Schön, dass du da bist."],["F1","Hallo Jan! Oh, deine Wohnung ist wirklich schön."],["M3","Möchtest du einen Kaffee?"],["F1","Nein danke, Kaffee trinke ich nicht. Ich nehme einen Tee."],["M3","Mit Milch?"],["F1","Nein, ohne Milch. Aber mit Zucker, bitte."],["M3","Gern. Ich habe auch Kuchen. Möchtest du ein Stück?"],["F1","Ja, sehr gern! Ich habe heute noch nichts gegessen."]],"Text 6"))]},
{"titulo":"Teil 2","consigna":"Sind die Aussagen Richtig oder Falsch? Sie hören jeden Text einmal.",
 "items":[
 rf("Der Zug nach Dortmund fährt von Gleis 5.",False,"Hoy sale de la vía 8.",audio=A("a1h2-1",1,[["N1","Achtung an Gleis fünf: Der Zug nach Dortmund, Abfahrt zehn Uhr zwanzig, fährt heute nicht hier ab. Er fährt heute von Gleis acht. Ich wiederhole: Der Zug nach Dortmund fährt heute von Gleis acht. Bitte gehen Sie jetzt zu Gleis acht."]],"Text 7")),
 rf("Das Geschäft schließt bald.",True,"«in 15 Minuten».",audio=A("a1h2-2",1,[["F2","Liebe Kundinnen und Kunden, unser Geschäft schließt in 15 Minuten. Bitte kommen Sie zur Kasse. Haben Sie noch eine Frage? Unsere Kollegen an der Information helfen Ihnen gern. Morgen sind wir ab neun Uhr wieder für Sie da. Wir wünschen Ihnen einen schönen Abend!"]],"Text 8")),
 rf("Herr Weber soll in den ersten Stock kommen.",False,"A la información de la planta baja (Erdgeschoss).",audio=A("a1h2-3",1,[["F3","Herr Thomas Weber, bitte kommen Sie zur Information im Erdgeschoss. Ihre Frau wartet dort auf Sie. Ich wiederhole: Herr Thomas Weber, bitte zur Information. Sie finden uns im Erdgeschoss, direkt neben der Kasse. Vielen Dank."]],"Text 9")),
 rf("Der Flug nach Madrid hat Verspätung.",True,"«30 Minuten Verspätung».",audio=A("a1h2-4",1,[["M2","Eine Information für alle Gäste nach Madrid: Ihr Flug startet heute nicht pünktlich. Er hat leider dreißig Minuten Verspätung. Bitte gehen Sie jetzt zu Ausgang zwölf. Dort bekommen Sie kostenlos Wasser und Kaffee. Wir bitten um Entschuldigung."]],"Text 10"))]},
{"titulo":"Teil 3","consigna":"Was ist richtig? Wählen Sie die richtige Lösung a, b oder c. Sie hören jeden Text zweimal.",
 "items":[
 it("Wann möchte Mia Jonas treffen?",["morgen","am Donnerstag","am Freitag"],1,"Mañana trabaja: propone el jueves.",audio=A("a1h3-1",2,[["F1","Hallo Jonas, hier ist Mia. Wir wollten morgen zusammen Deutsch lernen. Aber ich habe leider keine Zeit, ich muss arbeiten. Eine Kollegin ist krank. Können wir uns am Donnerstag treffen? Vielleicht um fünf bei mir? Ich mache uns dann einen Tee. Ruf mich bitte an! Tschüss!"]],"Text 11")),
 it("Wie viel kostet die Reparatur?",["140 Euro","214 Euro","240 Euro"],2,"«240 Euro»: zweihundertvierzig.",audio=A("a1h3-2",2,[["M1","Guten Tag, Frau Schneider, hier ist die Autowerkstatt Brandt. Ihr Auto ist fertig. Sie können es heute bis 18 Uhr abholen. Die Reparatur kostet 240 Euro. Bitte bringen Sie Ihren Autoschlüssel mit, denn wir haben nur einen. Morgen ist Samstag, da haben wir leider geschlossen. Haben Sie noch Fragen? Dann rufen Sie uns bitte an. Auf Wiederhören!"]],"Text 12")),
 it("Wann soll der Vater Lukas abholen?",["um 16 Uhr","um 16.30 Uhr","um 17.30 Uhr"],1,"«um halb fünf» = 16:30. Las 16:00 son cuando acaba el deporte.",audio=A("a1h3-3",2,[["M3","Hallo Papa, ich bin's, Lukas. Ich bin noch in der Schule, wir haben heute Sport bis 16 Uhr. Kannst du mich um halb fünf abholen? Der Bus fährt heute nicht, und meine Tasche ist so schwer. Ich warte vor der Sporthalle auf dich. Und Papa, ich habe großen Hunger! Bis später."]],"Text 13")),
 it("Was soll Frau Öztürk mitbringen?",["ihre Versichertenkarte","Geld","ein Foto"],0,"«Bitte bringen Sie Ihre Versichertenkarte mit».",audio=A("a1h3-4",2,[["F2","Guten Tag! Hier ist die Zahnarztpraxis Doktor Kern. Frau Öztürk, Sie haben morgen um 10 Uhr einen Termin. Bitte bringen Sie Ihre Versichertenkarte mit. Sie müssen nicht bezahlen. Bitte kommen Sie zehn Minuten früher, dann haben Sie noch Zeit für das Formular. Können Sie nicht kommen? Dann rufen Sie uns bitte heute noch an. Vielen Dank!"]],"Text 14")),
 it("Was soll Sandra mitbringen?",["🥗","🍷","🎂"],0,"Una ensalada; bebidas ya tienen.",img=True,audio=A("a1h3-5",2,[["M2","Hallo Sandra, hier ist Tim. Wir machen am Samstag eine Party. Kannst du einen Salat mitbringen? Getränke haben wir genug. Meine Schwester backt einen Kuchen. Die Party beginnt um sieben Uhr. Wir feiern im Garten, also zieh dich bitte warm an. Du kannst auch gern deinen Freund mitbringen. Bis Samstag!"]],"Text 15"))]}]}

a1_schreiben={"id":"goethe-a1-schreiben-1","examen":"goethe","nivel":"A1","modulo":"schreiben","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Ihre Freundin Sofia Rossi möchte mit ihrem Sohn Marco (8 Jahre) einen Schwimmkurs machen. Sofia wohnt in der Gartenstraße 5, 80331 München. Sie kommt aus Italien. Der Kurs soll am Samstag sein, und Sofia bezahlt mit Karte. Füllen Sie das Formular für Sofia aus. Schreiben Sie die fünf fehlenden Informationen.","texto":"Anmeldung · Schwimmkurse im Freizeitbad Aqua",
 "beispiel":{"p":"Name","o":[],"r":["Sofia Rossi"],"c":0},
 "items":[
 campo("Anzahl der Personen",["2","zwei"],"Ella y su hijo Marco."),
 campo("Postleitzahl, Wohnort",["80331 München","80331, München","München","80331"]),
 campo("Herkunftsland",["Italien"]),
 campo("Kurstag",["Samstag","am Samstag"]),
 it("Zahlung",["bar","mit Karte"],1,"«Sofia bezahlt mit Karte».")]},
{"titulo":"Teil 2","consigna":"Sie möchten mit Ihrer Freundin Julia am Sonntag ins Kino gehen. Schreiben Sie Julia eine Nachricht (circa 30 Wörter). Schreiben Sie zu jedem Punkt ein bis zwei Sätze. Vergessen Sie nicht Anrede und Gruß.","escribir":{"puntos":["Warum schreiben Sie?","Wann und wo treffen Sie sich?","Was machen Sie nach dem Kino?"],"palabras":[25,40],"modelo":"Liebe Julia,\nhast du am Sonntag Zeit? Ich möchte gern ins Kino gehen. Es gibt einen neuen Film mit Tom Hanks. Wir treffen uns um 18 Uhr vor dem Kino. Danach können wir zusammen essen gehen.\nViele Grüße\nAna","revision":["Están los tres puntos","Saludo (Liebe/Lieber…,) y despedida (Viele Grüße)","Verbo en segunda posición (Danach können wir…)","Unas 30 palabras"]}}]}
SETS_A1=[a1_lesen,a1_hoeren,a1_schreiben]
