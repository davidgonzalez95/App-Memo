# telc Deutsch A1 (Start Deutsch 1), A2, B2 y C1 Hochschule · Modellsatz 1 propio con el formato real.
def campo(p,acc,exp=""): return {"p":p,"o":[],"c":0,"r":acc,"exp":exp}
RFN=["Richtig","Falsch","Nicht im Text"]
A5=["a","b","c","d","e"]
H8=["a","b","c","d","e","f","g","h"]
I9=["a","b","c","d","e","f","g","h","i"]
J10=["a","b","c","d","e","f","g","h","i","j"]
L12X=["a","b","c","d","e","f","g","h","i","j","k","l","x"]
L15=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o"]
H8X=["a","b","c","d","e","f","g","h","x"]
REV_T=["Anrede y despedida adecuadas","Cada punto elegido tiene al menos dos frases","Conectores (außerdem, deshalb, allerdings, trotzdem)","Verbo al final en las subordinadas","Longitud mínima"]

# ---------------- telc A1 · Start Deutsch 1 ----------------
ta1_hoeren={"id":"telc-a1-hoeren-1","examen":"telc","nivel":"A1","modulo":"hoeren","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Was ist richtig? Kreuzen Sie an: a, b oder c. Sie hören jeden Text zweimal.",
 "items":[
 it("Wann kommt Tom nach Hause?",["um 6 Uhr","um 7 Uhr","um 8 Uhr"],1,"«nicht um sechs, sondern um sieben».",audio=A("ta1h1-1",2,[["M1","Hallo Mama, hier ist Tom. Ich komme heute später, nicht um sechs, sondern um sieben. Ich esse dann zu Hause. Tschüss! Ich muss noch einen Brief für meinen Chef schreiben. Kannst du mir bitte etwas in den Kühlschrank stellen? Und sag Papa, sein Auto ist fertig. Bis später!"]])),
 it("Was kauft die Frau?",["🍎 Äpfel","🍌 Bananen","🍊 Orangen"],0,"Los plátanos no están buenos; coge manzanas.",audio=A("ta1h1-2",2,[["F1","Ich hätte gern ein Kilo Bananen, bitte."],["M2","Oh, die Bananen sind heute nicht so gut. Aber die Äpfel sind sehr frisch."],["F1","Gut, dann nehme ich ein Kilo Äpfel."],["M2","Rote oder grüne?"],["F1","Rote, bitte."],["M2","Gern. Das macht drei Euro. Brauchen Sie eine Tüte?"],["F1","Nein danke. Auf Wiedersehen!"]]),img=True),
 it("Wo ist die Toilette?",["im ersten Stock","im Erdgeschoss","im Keller"],2,"«unten im Keller».",audio=A("ta1h1-3",2,[["M1","Entschuldigung, wo ist hier die Toilette?"],["F2","Die Toilette ist unten im Keller. Gehen Sie die Treppe hier runter."],["M1","Danke. Muss ich etwas bezahlen?"],["F2","Nein, sie ist kostenlos."],["M1","Sehr gut. Und hat das Café oben noch offen?"],["F2","Ja, bis sechs Uhr."]])),
 it("Wie viel kostet die Jacke?",["49 Euro","59 Euro","95 Euro"],1,"Costaba 95; ahora 59.",audio=A("ta1h1-4",2,[["F1","Was kostet die Jacke?"],["M2","Sie hat 95 Euro gekostet, aber heute ist sie im Angebot: nur 59 Euro."],["F1","Oh, das ist günstig! Kann ich sie anprobieren?"],["M2","Natürlich. Dort hinten links ist ein Spiegel."],["F1","Danke. Haben Sie sie auch in Rot?"],["M2","Nein, nur in Blau."]])),
 it("Wie kommt Anna zur Arbeit?",["🚌 mit dem Bus","🚲 mit dem Fahrrad","🚗 mit dem Auto"],1,"Hoy va en bici porque el coche está en el taller.",audio=A("ta1h1-5",2,[["M1","Anna, fährst du heute mit dem Auto?"],["F2","Nein, das Auto ist kaputt. Es ist in der Werkstatt. Ich fahre mit dem Fahrrad. Der Bus ist zu voll."],["M1","Ist das nicht weit?"],["F2","Nein, zwanzig Minuten. Und es ist gesund!"],["M1","Aber heute ist es so kalt."],["F2","Das macht nichts, ich habe Handschuhe."]]),img=True),
 it("Welche Telefonnummer hat die Praxis?",["0341 22 58","0341 22 85","0341 28 52"],0,"«zweiundzwanzig, achtundfünfzig».",audio=A("ta1h1-6",2,[["F1","Guten Tag! Unsere Praxis ist umgezogen. Wir sind jetzt in der Parkstraße. Die neue Nummer von der Praxis Doktor Klein ist null drei vier eins, zweiundzwanzig, achtundfünfzig. Ich wiederhole: null drei vier eins, zweiundzwanzig, achtundfünfzig. Rufen Sie uns bitte zwischen acht und zwölf Uhr an."]]))]},
{"titulo":"Teil 2","consigna":"Kreuzen Sie an: Richtig oder Falsch? Sie hören jeden Text einmal.",
 "items":[
 rf("Der Zug nach München hat Verspätung.",True,"Llega 20 minutos tarde.",audio=A("ta1h2-1",1,[["N1","Achtung an Gleis 5: Der ICE nach München hat heute circa 20 Minuten Verspätung. Wir bitten um Entschuldigung. Der Zug kommt aus Berlin und fährt heute erst um zehn Uhr fünfunddreißig ab. Bitte bleiben Sie auf Gleis fünf. Heißen Kaffee bekommen Sie am Kiosk."]])),
 rf("Das Geschäft schließt in zehn Minuten.",False,"Cierra en quince minutos.",audio=A("ta1h2-2",1,[["F2","Liebe Kundinnen und Kunden, unser Geschäft schließt in fünfzehn Minuten. Bitte kommen Sie jetzt zur Kasse. Morgen ist Feiertag, dann haben wir nicht geöffnet. Am Freitag sind wir ab neun Uhr wieder für Sie da. Vielen Dank für Ihren Einkauf!"]])),
 rf("Pauls Eltern sollen zum Ausgang kommen.",False,"Tienen que ir al punto de información, no a la salida.",audio=A("ta1h2-3",1,[["M3","Liebe Eltern, der kleine Paul sucht seine Mama und seinen Papa. Paul wartet an der Information im Erdgeschoss. Bitte kommen Sie zur Information. Er ist drei Jahre alt und hat einen kleinen Bären dabei. Die Information ist gleich neben dem Aufzug. Vielen Dank."]])),
 rf("Der Flug nach Wien geht von Gate B12.",True,"«Flug nach Wien … Gate B12».",audio=A("ta1h2-4",1,[["F1","Letzter Aufruf für alle Gäste nach Wien. Bitte kommen Sie sofort zu Gate zwölf. Ich wiederhole: Der Flug nach Wien startet von Gate zwölf. Zeigen Sie dort bitte Ihre Bordkarte. Wir schließen in fünf Minuten. Vielen Dank."]]))]},
{"titulo":"Teil 3","consigna":"Was ist richtig? Kreuzen Sie an: a, b oder c. Sie hören jeden Text zweimal.",
 "items":[
 it("Wann ist der Termin?",["am Montag","am Dienstag","am Mittwoch"],2,"El lunes no puede; el miércoles a las 10.",audio=A("ta1h3-1",2,[["F2","Guten Tag, hier ist die Zahnarztpraxis Berger. Sie haben am Montag einen Termin. Leider ist der Arzt an dem Tag nicht in der Praxis. Können Sie am Mittwoch um 10 Uhr kommen? Bitte rufen Sie zurück. Wir sind bis siebzehn Uhr da. Möchten Sie lieber eine andere Zeit? Dann finden wir sicher etwas. Vielen Dank und auf Wiederhören!"]])),
 it("Wo treffen sich Maria und Jan?",["vor dem Kino","im Café","am Bahnhof"],1,"«im Café am Markt».",audio=A("ta1h3-2",2,[["M1","Hallo Maria, hier ist Jan. Der Film fängt erst um neun an. Wir treffen uns vorher im Café am Markt, okay? Um acht. Bis dann! Die Karten habe ich schon im Internet gekauft. Mein Bruder kommt auch, er trifft uns dann im Kino. Zieh dich warm an, es ist kalt heute. Ich freue mich!"]])),
 it("Was soll Herr Koch mitbringen?",["seinen Pass","ein Foto","50 Euro"],0,"El pasaporte; la foto ya la tienen.",audio=A("ta1h3-3",2,[["F1","Guten Tag, Herr Koch, hier ist das Bürgeramt. Ihr Foto haben wir schon. Bringen Sie am Freitag bitte noch Ihren Pass mit. Danke! Unser Büro ist im zweiten Stock, Zimmer zwanzig. Wir haben von acht bis zwölf Uhr offen. Der neue Ausweis ist dann in drei Wochen fertig. Sie können ihn später bezahlen. Auf Wiederhören!"]])),
 it("Wie ist das Wetter am Wochenende?",["sonnig","kalt und regnerisch","warm und windig"],0,"Sol y 25 grados.",audio=A("ta1h3-4",2,[["M3","Und jetzt das Wetter: Heute regnet es noch, aber am Wochenende scheint die Sonne. Es wird warm, bis 25 Grad. Fahren Sie also an den See oder machen Sie ein Picknick! Erst am Montag kommen wieder ein paar Wolken. Und jetzt spielen wir noch ein bisschen Musik für Sie. Einen schönen Tag!"]])),
 it("Was möchte Sabine?",["Eva soll sie anrufen.","Eva soll ein Buch mitbringen.","Eva soll ihr eine E-Mail schreiben."],1,"Que le traiga el libro de alemán.",audio=A("ta1h3-5",2,[["F2","Hallo Eva, Sabine hier. Hast du mein Deutschbuch? Bring es bitte morgen in den Kurs mit. Danke! Ich habe es dir letzte Woche gegeben, weißt du noch? Wir schreiben am Freitag doch den Test, und ich muss noch viel lernen. Nach dem Kurs können wir einen Kaffee trinken. Bis morgen!"]]))]}]}

ta1_lesen={"id":"telc-a1-lesen-1","examen":"telc","nivel":"A1","modulo":"lesen","titulo":"Modellsatz 1","minutos":25,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie die zwei Texte. Kreuzen Sie an: Richtig oder Falsch?","texto":"""Liebe Oma,
wie geht es dir? Ich bin jetzt in Hamburg. Meine Wohnung ist klein, aber schön. Sie hat ein Zimmer, eine Küche und einen Balkon. Ich arbeite in einem Hotel an der Rezeption. Die Arbeit ist interessant, aber ich muss oft am Wochenende arbeiten. Im Dezember habe ich Urlaub. Dann komme ich zu dir!
Viele Grüße
deine Lena

Hallo Herr Weiß,
morgen ist kein Unterricht. Die Lehrerin ist krank. Der nächste Kurs ist am Donnerstag, wie immer um 18 Uhr. Bitte machen Sie die Hausaufgaben auf Seite 34.
Viele Grüße
Ines Bauer, Sprachschule Lingua""",
 "items":[
 rf("Lenas Wohnung hat zwei Zimmer.",False,"Un solo cuarto, cocina y balcón."),
 rf("Lena arbeitet oft am Wochenende.",True,"«oft am Wochenende»."),
 rf("Lena besucht die Oma im Dezember.",True,"En diciembre tiene vacaciones y va."),
 rf("Morgen gibt es keinen Kurs.",True,"La profesora está enferma."),
 rf("Der Kurs am Donnerstag beginnt später.",False,"«wie immer um 18 Uhr».")]},
{"titulo":"Teil 2","consigna":"Lesen Sie die Aufgaben und die Texte. Wo finden Sie Informationen? Kreuzen Sie an: a oder b.",
 "items":[
 it("Sie möchten am Sonntag schwimmen gehen.",["stadtbad-nord.de · Öffnungszeiten: Mo–Sa 7–21 Uhr","hallenbad-mitte.de · Täglich geöffnet, auch sonntags 9–18 Uhr"],1,"Solo el b abre en domingo."),
 it("Sie suchen eine Wohnung mit Garten.",["Wohnung, 3 Zimmer, Garten, 850 € · wohnen-heute.de","Wohnung, 2 Zimmer, Balkon, 600 € · zuhause24.de"],0,"Jardín solo en a."),
 it("Sie möchten einen Deutschkurs am Abend machen.",["VHS: Deutsch A1, Mo + Mi 18–20 Uhr","Sprachschule Plus: Deutsch A1, Mo–Fr 9–12 Uhr"],0,"18–20 h es por la tarde-noche."),
 it("Sie wollen mit dem Zug nach Berlin fahren.",["bahn.de · Fahrkarten und Fahrpläne","flughafen-berlin.de · Flüge und Parken"],0,"El tren es bahn.de."),
 it("Sie brauchen am Samstag einen Arzt.",["Praxis Dr. Kühn · Mo–Fr 8–12 Uhr","Ärztlicher Notdienst · Wochenende und Feiertage, Tel. 116 117"],1,"El fin de semana: servicio de urgencias.")]},
{"titulo":"Teil 3","consigna":"Lesen Sie die Texte. Kreuzen Sie an: Richtig oder Falsch?",
 "items":[
 rf("An der Tür der Bäckerei: «Heute wegen Krankheit geschlossen.» Sie können heute dort Brot kaufen.",False,"Hoy está cerrada."),
 rf("Im Bus: «Fahrkarten bitte beim Fahrer kaufen.» Sie können im Bus eine Fahrkarte kaufen.",True,"Al conductor."),
 rf("Im Kaufhaus: «Kinderkleidung: 2. Stock.» Kinderkleidung finden Sie im Erdgeschoss.",False,"En la segunda planta."),
 rf("An der Arztpraxis: «Bitte klingeln und warten.» Sie gehen einfach hinein.",False,"Hay que llamar y esperar."),
 rf("Am Kino: «Montag: alle Filme 5 Euro.» Am Montag ist das Kino billiger.",True,"Lunes, todas a 5 €.")]}]}

ta1_schreiben={"id":"telc-a1-schreiben-1","examen":"telc","nivel":"A1","modulo":"schreiben","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Ihr Freund Ahmet Yilmaz möchte mit seiner Frau und seinem Sohn (4 Jahre) im Juli eine Woche Urlaub im Hotel Seeblick machen. Sie füllen das Formular für ihn aus. Fünf Informationen fehlen.","texto":"""Ahmet Yilmaz wohnt in der Bergstraße 12 in 50667 Köln. Er möchte vom 7. bis 14. Juli kommen. Die Familie möchte ein Zimmer mit Frühstück. Bezahlen möchte Ahmet mit Kreditkarte.""",
 "beispiel":campo("Name",["Yilmaz"]),
 "items":[
 campo("Personen (Anzahl)",["3","drei"],"Él, su mujer y su hijo."),
 campo("Wohnort",["Köln","50667 Köln"]),
 campo("Anreise (Datum)",["7. Juli","7.7.","07.07.","7. 7.","7.7"]),
 campo("Verpflegung",["Frühstück","mit Frühstück"]),
 it("Zahlungsweise",["bar","Kreditkarte","Überweisung"],1,"«mit Kreditkarte».")]},
{"titulo":"Teil 2","consigna":"Sie haben morgen Geburtstag und machen eine Party. Schreiben Sie Ihrer Kollegin Petra eine E-Mail. Schreiben Sie zu jedem Punkt ein bis zwei Sätze (circa 30 Wörter). Vergessen Sie nicht Anrede und Gruß.","escribir":{"puntos":["Einladung","Wann und wo?","Was soll Petra mitbringen?"],"palabras":[25,40],"modelo":"Liebe Petra,\nmorgen habe ich Geburtstag und ich mache eine Party. Kommst du auch? Die Party ist am Samstag um 19 Uhr bei mir zu Hause. Kannst du bitte einen Salat mitbringen?\nViele Grüße\nDavid","revision":["Anrede (Liebe Petra) y saludo final","Los tres puntos","Verbo en segunda posición; pregunta con el verbo delante","Unas 30 palabras"]}}]}

# ---------------- telc A2 ----------------
ta2_hoeren={"id":"telc-a2-hoeren-1","examen":"telc","nivel":"A2","modulo":"hoeren","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Sie hören eine Nachricht auf dem Anrufbeantworter. Ergänzen Sie die Notizen. Sie hören den Text zweimal.",
 "audio":A("ta2h1",2,[["F2","Hallo, hier ist Claudia von der Theatergruppe. Ich habe Informationen für unser Treffen nächste Woche. Wir treffen uns diesmal nicht am Dienstag, sondern am Donnerstag. Wir beginnen um halb acht, also um 19 Uhr 30. Der Raum ist auch neu: Wir sind im Gemeindehaus in der Kirchstraße, Raum 14. Bitte bring das Textheft mit, wir lesen das zweite Stück. Und noch etwas: Wir sammeln für das Kostüm von Mia, jeder bezahlt 5 Euro. Bis Donnerstag!"]],"Anrufbeantworter"),
 "items":[
 campo("Tag",["Donnerstag","am Donnerstag"],"No martes, sino jueves."),
 campo("Uhrzeit",["19:30","19.30","19 Uhr 30","halb acht","19:30 Uhr","19.30 Uhr"]),
 campo("Raum",["14","Raum 14"]),
 campo("Mitbringen",["Textheft","das Textheft"]),
 campo("Geld (Euro)",["5","fünf","5 Euro","5 €"])]},
{"titulo":"Teil 2","consigna":"Sie hören ein Gespräch. Wählen Sie die richtige Lösung a, b oder c. Sie hören den Text einmal.",
 "audio":A("ta2h2",1,[["M1","Hallo Sophie! Lange nicht gesehen. Wie war dein Urlaub in Italien?"],["F1","Hallo Markus! Eigentlich wollten wir nach Italien, aber das Hotel war plötzlich ausgebucht. Wir waren dann in Kroatien. Und das nur drei Tage vor der Reise! Ein Freund hat uns dann den Tipp gegeben."],["M1","Ah, schön. Seid ihr geflogen?"],["F1","Nein, wir sind mit dem Auto gefahren. Das war billiger und wir konnten unterwegs viel sehen. Die Fahrt hat zwölf Stunden gedauert. Aber mit den Kindern ging es ganz gut. Wir haben oft Pause gemacht und eine Nacht in Slowenien geschlafen."],["M1","Puh, lang! Und das Wetter?"],["F1","Die erste Woche war super heiß, über dreißig Grad. In der zweiten Woche hat es dann leider oft geregnet. Zum Glück hatten wir für alle Jacken dabei."],["M1","Was habt ihr dann gemacht?"],["F1","Wir waren viel in Museen und haben Ausflüge in kleine Städte gemacht. Das Essen war fantastisch, vor allem der Fisch. Eine Stadt war über tausend Jahre alt, mit ganz engen Straßen. Den haben die Leute morgens selbst gefangen, und abends lag er schon auf unserem Teller."],["M1","Fahrt ihr nächstes Jahr wieder hin?"],["F1","Vielleicht. Mein Mann möchte lieber in die Berge, nach Österreich. Mal sehen. Die Kinder wollen natürlich wieder baden. Wir haben ja noch ein paar Monate Zeit. Und du, Markus? Was hast du im Sommer gemacht?"],["M1","Ich war nur zu Hause, wir haben die Küche neu gebaut."],["F1","Oh, das klingt nicht nach Urlaub!"],["M1","Nein, wirklich nicht. Aber jetzt ist sie fertig. Kommt doch am Samstag zum Essen, dann kannst du mir die Fotos zeigen."],["F1","Sehr gern, wir bringen eine Flasche Wein mit."]],"Gespräch"),
 "items":[
 it("Wo war Sophie im Urlaub?",["in Italien","in Kroatien","in Österreich"],1,"Italia estaba lleno; fueron a Croacia."),
 it("Wie sind sie gereist?",["mit dem Flugzeug","mit dem Zug","mit dem Auto"],2,"En coche, más barato."),
 it("Wie war das Wetter in der zweiten Woche?",["sehr heiß","oft regnerisch","kalt und windig"],1,"La primera semana calor; la segunda, lluvia."),
 it("Was hat Sophie bei Regen gemacht?",["Sie war im Hotel.","Sie hat Museen besucht.","Sie ist nach Hause gefahren."],1,"Museos y excursiones."),
 it("Wohin möchte Sophies Mann nächstes Jahr?",["nach Kroatien","ans Meer","in die Berge"],2,"«lieber in die Berge, nach Österreich».")]},
{"titulo":"Teil 3","consigna":"Sie hören fünf kurze Texte. Was macht die Person? Wählen Sie für jeden Text das passende Bild a–i. Vier Bilder passen nicht. Sie hören jeden Text zweimal.",
 "bilder":["🏋️","🎹","🍰","🛒","📞","🧹","🐕","🎮","📚"],
 "items":[
 it("Text 1 · Herr Lange",I9,6,"Sale con el perro.",audio=A("ta2h3-1",2,[["M2","Jeden Morgen um sechs gehe ich mit Bello raus, eine Stunde im Park. Danach frühstücke ich. Im Winter ist es noch ganz dunkel, aber das ist ihm egal. Er wartet schon an der Tür, wenn mein Wecker klingelt. Meine Frau schläft dann natürlich noch."]])),
 it("Text 2 · Frau Öztürk",I9,2,"Hace una tarta para el cumpleaños.",audio=A("ta2h3-2",2,[["F2","Mein Sohn hat morgen Geburtstag. Ich backe gerade einen Schokoladenkuchen, den mag er am liebsten. Er wird acht, und zehn Kinder kommen. Hoffentlich reicht einer für alle! Jetzt muss er noch zwanzig Minuten in den Ofen, es riecht schon wunderbar."]])),
 it("Text 3 · Jonas",I9,1,"Practica piano.",audio=A("ta2h3-3",2,[["M1","Ich übe jeden Tag eine halbe Stunde Klavier. Am Samstag habe ich ein kleines Konzert in der Musikschule. Da spiele ich zwei kurze Stücke. Meine Finger sind manchmal noch zu langsam, aber meine Lehrerin sagt, es wird schön. Oma und Opa kommen auch."]])),
 it("Text 4 · Frau Richter",I9,5,"Limpia la casa porque vienen invitados.",audio=A("ta2h3-4",2,[["F1","Heute Abend kommen Gäste. Ich muss noch die ganze Wohnung putzen, die Küche ist noch ganz schmutzig. Ich habe nur noch zwei Stunden, und mein Mann kommt erst um sechs. Das Bad ist schon fertig, aber der Boden sieht furchtbar aus. Also, los geht es!"]])),
 it("Text 5 · Lukas",I9,8,"Estudia para el examen; los videojuegos, después.",audio=A("ta2h3-5",2,[["M3","Am Montag schreibe ich eine Prüfung. Ich lerne den ganzen Tag. Computerspiele gibt es erst danach. Mathe ist für mich das schwerste Fach, ich habe schon das ganze Heft voll geschrieben. Mein Freund hat angerufen, aber ich habe keine Zeit für ihn."]]))]}]}

ta2_lesen={"id":"telc-a2-lesen-1","examen":"telc","nivel":"A2","modulo":"lesen","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie die Informationstafel im Einkaufszentrum. Wohin gehen Sie? Wählen Sie a, b oder c.","texto":"""EINKAUFSZENTRUM ALSTERPARK

Untergeschoss: Supermarkt · Getränkemarkt · Parkhaus
Erdgeschoss: Apotheke · Blumen · Bäckerei · Information · Schlüsseldienst
1. Stock: Damenmode · Herrenmode · Schuhe · Optiker
2. Stock: Elektronik · Handys · Bücher · Schreibwaren
3. Stock: Restaurants · Kinderspielplatz · Friseur · Toiletten""",
 "items":[
 it("Ihre Brille ist kaputt.",["Erdgeschoss","1. Stock","anderes Stockwerk"],1,"Optiker en la 1.ª planta."),
 it("Sie möchten Ihrer Mutter Blumen schenken.",["Erdgeschoss","2. Stock","anderes Stockwerk"],0,"Flores en la planta baja."),
 it("Sie brauchen ein Ladekabel für Ihr Handy.",["1. Stock","2. Stock","anderes Stockwerk"],1,"Electrónica y móviles, 2.ª planta."),
 it("Sie möchten sich die Haare schneiden lassen.",["1. Stock","2. Stock","anderes Stockwerk"],2,"Peluquería en la 3.ª: «anderes Stockwerk»."),
 it("Sie haben Ihren Schlüssel verloren und brauchen einen neuen.",["Erdgeschoss","Untergeschoss","anderes Stockwerk"],0,"Schlüsseldienst en la planta baja.")]},
{"titulo":"Teil 2","consigna":"Lesen Sie den Zeitungstext. Sind die Aussagen richtig oder falsch?","texto":"""Oma-Opa-Service hilft Familien

Seit drei Jahren gibt es in Kassel den „Leih-Oma-Service“. Ältere Menschen, deren Enkel weit weg wohnen, passen auf Kinder aus anderen Familien auf. Die Idee hatte Brigitte Hahn, 68. „Meine eigenen Enkel leben in Kanada. Ich habe die Kinder vermisst“, sagt sie.

Heute machen 45 „Leih-Omas“ und 12 „Leih-Opas“ mit. Sie holen die Kinder vom Kindergarten ab, lesen ihnen vor oder gehen mit ihnen auf den Spielplatz. Geld bekommen sie dafür nicht, nur die Fahrtkosten bezahlen die Eltern.

Viele Familien stehen auf der Warteliste. „Wir suchen dringend noch mehr Helfer, besonders Männer“, sagt Hahn. Wer mitmachen möchte, muss zuerst an einem kostenlosen Erste-Hilfe-Kurs teilnehmen.""",
 "items":[
 rf("Den Service gibt es seit drei Jahren.",True,"«Seit drei Jahren»."),
 rf("Frau Hahns Enkel wohnen in Kassel.",False,"Viven en Canadá."),
 rf("Die Leih-Omas bekommen Geld für ihre Arbeit.",False,"No cobran; solo el transporte."),
 rf("Es gibt mehr Familien als Helfer.",True,"Hay familias en lista de espera."),
 rf("Neue Helfer müssen einen Kurs bezahlen.",False,"El curso de primeros auxilios es gratis.")]},
{"titulo":"Teil 3","consigna":"Lesen Sie die Situationen 11–15 und die Anzeigen a–h. Welche Anzeige passt? Für eine Situation gibt es keine Anzeige. Markieren Sie dann x.","texto":"""a  Second-Hand-Laden „Kinderkiste“: Kleidung und Spielzeug für Kinder bis 10 Jahre. Mo–Sa 10–18 Uhr.
b  Englisch für Senioren – langsam und mit Spaß. Dienstags 10 Uhr, Seniorentreff Mitte.
c  Fahrradreparatur schnell und günstig – auch samstags. Radwerk, Hauptstraße 8.
d  Yoga im Park – jeden Sonntag 9 Uhr, kostenlos, bei Regen im Gemeindesaal.
e  Pizzeria Roma: Mittagstisch Mo–Fr 12–14 Uhr, Pizza oder Pasta mit Getränk 8,50 €.
f  Schwimmkurs für Erwachsene, die nicht schwimmen können. Kleine Gruppen. Hallenbad Ost.
g  Zimmer frei in Studenten-WG, 320 € warm, ab 1. März.
h  Wir reparieren Handys und Tablets – in einer Stunde fertig! Handydoktor, Bahnhofstraße.""",
 "items":[
 it("Ihr Fahrradreifen ist kaputt.",H8X,2,"Radwerk."),
 it("Sie möchten günstig mittags essen gehen.",H8X,4,"Menú del mediodía."),
 it("Sie sind 40 und haben nie schwimmen gelernt.",H8X,5,"Curso para adultos que no saben nadar."),
 it("Sie suchen eine Wohnung für Ihre Familie.",H8X,8,"La g es una habitación en piso de estudiantes: no sirve. x."),
 it("Ihre Tochter braucht billige Winterkleidung.",H8X,0,"Ropa infantil de segunda mano.")]}]}

ta2_schreiben={"id":"telc-a2-schreiben-1","examen":"telc","nivel":"A2","modulo":"schreiben","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1","consigna":"Ihre Freundin Elena Popescu möchte sich in der Stadtbibliothek anmelden. Sie helfen ihr und füllen das Formular aus. Fünf Informationen fehlen.","texto":"""Elena ist am 3. Mai 1994 in Bukarest geboren. Sie wohnt seit Januar in der Gartenstraße 5, 34117 Kassel. Ihre Handynummer ist 0176 554 32 18. Sie möchte vor allem Romane und Bücher zum Deutschlernen ausleihen. Sie ist Studentin, deshalb bezahlt sie nur 10 Euro im Jahr statt 20 Euro.""",
 "beispiel":campo("Familienname",["Popescu"]),
 "items":[
 campo("Geburtsort",["Bukarest"]),
 campo("Straße, Hausnummer",["Gartenstraße 5","Gartenstr. 5"]),
 campo("Telefon",["0176 554 32 18","0176 5543218","01765543218"]),
 campo("Interessen",["Romane","Romane und Deutschlernen","Romane, Deutschlernen","Romane und Bücher zum Deutschlernen"]),
 campo("Jahresgebühr (Euro)",["10","10 Euro","10 €"],"Es estudiante: 10 €.")]},
{"titulo":"Teil 2","consigna":"Sie können am Samstag nicht zum Geburtstag Ihres Nachbarn Herrn Wagner kommen. Schreiben Sie ihm eine kurze Nachricht (circa 40 Wörter). Wählen Sie drei der vier Punkte. Vergessen Sie nicht Anrede und Gruß.","escribir":{"puntos":["Dank für die Einladung","Warum können Sie nicht kommen?","Geschenk","Neuer Termin für einen Besuch"],"palabras":[35,55],"modelo":"Lieber Herr Wagner,\nvielen Dank für Ihre Einladung zum Geburtstag. Leider kann ich am Samstag nicht kommen, denn meine Schwester heiratet in Spanien. Darf ich Sie nächste Woche besuchen? Ich bringe dann ein kleines Geschenk mit.\nViele Grüße\nDavid González","revision":["Anrede y saludo","Tres de los cuatro puntos","«Sie» en todo el texto","denn / weil bien usados","Unas 40 palabras"]}}]}

# ---------------- telc B2 ----------------
tb2_lesen={"id":"telc-b2-lesen-1","examen":"telc","nivel":"B2","modulo":"lesen","titulo":"Modellsatz 1","minutos":60,"teile":[
{"titulo":"Teil 1 · Globalverstehen","consigna":"Lesen Sie die Überschriften a–j und die Texte 1–5. Finden Sie für jeden Text die passende Überschrift. Fünf Überschriften passen nicht.","texto":"""a  Pendler zahlen drauf
b  Ärzte warnen vor zu viel Sport
c  Wenn der Nachwuchs fehlt
d  Mehr Bewegung im Büro
e  Neues Leben für alte Geräte
f  Elektroschrott wird teurer
g  Weniger Krankmeldungen dank Gleitzeit
h  Leere Kirchen, volle Säle
i  Handwerk sucht Frauen
j  Konzerte nur noch online

1
In vielen Städten stehen Kirchen inzwischen fast leer, weil immer weniger Menschen den Gottesdienst besuchen. Statt sie abzureißen, gehen manche Gemeinden neue Wege: In Leipzig finden in einer ehemaligen Kirche heute Konzerte und Lesungen statt, in Aachen ist eine Kletterhalle entstanden. Die Veranstaltungen sind oft ausverkauft. Nicht alle Gläubigen sind von dieser Entwicklung begeistert. Viele Gemeinden betonen jedoch, dass die Gebäude auf diese Weise erhalten bleiben und wieder zu Treffpunkten für das ganze Viertel werden, statt jahrelang leer zu stehen und zu verfallen.

2
In sogenannten Repair-Cafés helfen Ehrenamtliche dabei, kaputte Toaster, Lampen oder Kaffeemaschinen wieder in Gang zu bringen. Bundesweit gibt es inzwischen über tausend solcher Treffpunkte. Die Organisatoren wollen nicht nur Müll vermeiden, sondern auch zeigen, dass sich Reparieren oft lohnt. Wer mit einem defekten Gerät kommt, soll möglichst selbst mit anpacken und dabei etwas lernen. Bezahlt wird nichts, eine Spende für Werkzeug und Ersatzteile ist aber willkommen. Nach Angaben der Initiatoren gelingt die Reparatur in etwa zwei von drei Fällen.

3
Bäckereien, Metzgereien und Elektrobetriebe schlagen Alarm: Jedes Jahr bleiben tausende Ausbildungsplätze unbesetzt. Viele Betriebe finden keinen Nachfolger, wenn der Chef in Rente geht. Die Kammern werben deshalb verstärkt an Schulen für eine Ausbildung im Handwerk. Dabei sind die Aussichten gut: Wer heute eine Lehre beginnt, hat später beste Chancen, einen eigenen Betrieb zu übernehmen. Trotzdem entscheiden sich viele Jugendliche lieber für ein Studium, oft auch auf Wunsch der Eltern.

4
Stehschreibtische, Treppen statt Aufzug und kurze Gymnastikpausen: Immer mehr Unternehmen versuchen, ihre Beschäftigten im Arbeitsalltag in Bewegung zu bringen. Studien zeigen, dass langes Sitzen das Risiko für Rückenschmerzen und Herzerkrankungen deutlich erhöht. Einige Firmen gehen noch weiter und bieten Lauf-Meetings an, bei denen Besprechungen im Gehen stattfinden. Fachleute begrüßen solche Angebote, weisen aber darauf hin, dass sie freiwillig bleiben sollten.

5
Seit Anfang des Jahres können Arbeitnehmer pro Kilometer Arbeitsweg weniger von der Steuer absetzen als bisher. Gleichzeitig sind die Preise für Benzin und Bahntickets gestiegen. Besonders betroffen sind Menschen auf dem Land, die täglich weite Strecken fahren müssen. Für sie gibt es oft keine Alternative zum Auto, da Busse und Bahnen nur selten fahren. Sozialverbände fordern deshalb einen Ausgleich für Geringverdiener, die Regierung verweist dagegen auf die angespannte Haushaltslage.""",
 "items":[
 it("Text 1",J10,7,"Iglesias vacías convertidas en salas llenas."),
 it("Text 2",J10,4,"Repair-Cafés. La f habla de precio, no de reparar."),
 it("Text 3",J10,2,"Faltan aprendices y sucesores. La i (mujeres) no aparece."),
 it("Text 4",J10,3,"Moverse más en la oficina. La b dice lo contrario."),
 it("Text 5",J10,0,"Los que van al trabajo pagan más.")]},
{"titulo":"Teil 2 · Detailverstehen","consigna":"Lesen Sie den Text und lösen Sie die Aufgaben 6–10. Welche Antwort (a, b oder c) ist richtig?","texto":"""Ein Dorf kauft ein – bei sich selbst

Als im Frühjahr 2019 der letzte Lebensmittelladen in Wennigsdorf schloss, schien das Schicksal des Ortes besiegelt. Die Bäckerei hatte schon Jahre zuvor aufgegeben, die Sparkassenfiliale war durch einen Geldautomaten ersetzt worden, und der Bus in die Kreisstadt fuhr nur noch dreimal am Tag. „Für junge Familien mit Auto war das ärgerlich, aber machbar“, erinnert sich Gerda Lohmann, die seit über fünfzig Jahren im Dorf lebt. „Für uns Ältere war es eine Katastrophe. Wer nicht mehr selbst fahren kann, war plötzlich auf die Hilfe der Nachbarn angewiesen, und das ist auf Dauer kein schönes Gefühl.“

Dass es heute wieder einen Laden gibt, ist vor allem einer Idee zu verdanken, die auf einer Bürgerversammlung im Gemeindehaus entstand. Statt auf einen Investor zu warten, der ohnehin nicht kommen würde, beschlossen die Einwohnerinnen und Einwohner, das Geschäft selbst zu betreiben. Sie gründeten eine Genossenschaft, und innerhalb weniger Wochen hatten über 200 Menschen Anteile zu je 100 Euro gezeichnet. Das reichte zwar nicht für alles, aber zusammen mit einem Zuschuss aus einem Förderprogramm des Landes konnten die Räume der alten Bäckerei umgebaut und die erste Ware eingekauft werden.

Heute arbeiten im „Dorfladen Wennigsdorf“ zwei Teilzeitkräfte, die vom Umsatz bezahlt werden, sowie rund zwanzig Ehrenamtliche, die an der Kasse aushelfen, Regale auffüllen oder die Buchhaltung machen. Das Sortiment ist kleiner als in einem Supermarkt, deckt aber den täglichen Bedarf ab. Besonders stolz ist man auf die regionalen Produkte: Eier, Kartoffeln und Honig stammen von Höfen aus der Umgebung, das Brot liefert eine Bäckerei aus dem Nachbarort. „Die Preise liegen etwas über denen im Discounter“, gibt Geschäftsführer Jonas Wendt offen zu. „Aber die meisten Kunden rechnen anders. Sie sparen sich die Fahrt in die Stadt, und sie wissen, dass ihr Geld im Ort bleibt.“

Mindestens so wichtig wie der Einkauf ist für viele der soziale Aspekt. In einer Ecke stehen ein paar Tische, an denen es Kaffee gibt, und vormittags ist dort selten ein Platz frei. Hier werden Neuigkeiten ausgetauscht, Fahrgemeinschaften verabredet und Hilfe für den Garten organisiert. „Der Laden ist so etwas wie unser neuer Marktplatz geworden“, sagt Gerda Lohmann.

Ganz ohne Sorgen ist das Projekt allerdings nicht. Die Ehrenamtlichen werden älter, und es ist schwierig, Jüngere für feste Dienste zu gewinnen, weil diese oft in der Stadt arbeiten. Außerdem schwanken die Umsätze stark: Im Sommer, wenn Urlauber im Ort sind, läuft das Geschäft gut, im Winter dagegen reichen die Einnahmen manchmal gerade so, um die Kosten zu decken. Wendt setzt deshalb auf neue Ideen. Seit einem Jahr können Kundinnen und Kunden online bestellen und ihre Einkäufe abends aus einem Abholschrank holen, und auch ein kleiner Paketdienst wurde eingerichtet.

Wennigsdorf ist kein Einzelfall. Nach Schätzungen von Fachverbänden gibt es in Deutschland inzwischen mehrere Hundert solcher Läden, die von Bürgerinnen und Bürgern getragen werden. Nicht alle überleben die ersten Jahre. Wo es aber gelingt, zeigt sich, dass ein Dorfladen mehr sein kann als ein Geschäft: ein Ort, an dem eine Gemeinschaft beweist, dass sie ihre Zukunft selbst in die Hand nehmen kann.""",
 "items":[
 it("Die Schließung des letzten Ladens war besonders problematisch für …",["junge Familien mit Kindern.","ältere Menschen ohne Auto.","Touristen."],1,"Para las familias con coche era molesto pero factible; para los mayores sin coche, una catástrofe."),
 it("Der Laden konnte eröffnet werden, weil …",["ein Investor das Gebäude gekauft hat.","Einwohner Anteile gekauft haben und das Land Geld gegeben hat.","die Bäckerei ihre Räume kostenlos zur Verfügung gestellt hat."],1,"Participaciones de 100 € de más de 200 vecinos más una subvención del Land. No hubo inversor."),
 it("Was sagt Jonas Wendt über die Preise?",["Sie sind im Dorfladen meistens sogar niedriger als im Discounter in der Stadt.","Sie sind etwas höher, aber das stört die meisten Kunden nicht.","Viele Kunden beschweren sich darüber."],1,"«etwas über denen im Discounter … die meisten Kunden rechnen anders»."),
 it("Ein Problem des Ladens ist, dass …",["die regionalen Produkte zu teuer sind.","es an jüngeren Ehrenamtlichen fehlt.","im Sommer zu wenig verkauft wird."],1,"Los voluntarios envejecen y cuesta encontrar jóvenes. En verano se vende bien; el problema es el invierno."),
 it("Was erfährt man über andere Dorfläden in Deutschland?",["Es gibt sie nur in Wennigsdorf.","Sie sind alle wirtschaftlich erfolgreich.","Es gibt mehrere Hundert, aber nicht alle bestehen lange."],2,"«mehrere Hundert … Nicht alle überleben die ersten Jahre».")]},
{"titulo":"Teil 3 · Selektives Verstehen","consigna":"Lesen Sie die Situationen 11–20 und die Anzeigen a–l. Welche Anzeige passt zu welcher Situation? Jede Anzeige kann nur einmal gewählt werden. Für eine Situation gibt es keine passende Anzeige. Markieren Sie dann x.","texto":"""a  Zeitmanagement für Führungskräfte – zweitägiges Seminar, auch als Inhouse-Schulung buchbar.
b  Übersetzungsbüro Kern: beglaubigte Übersetzungen von Zeugnissen und Urkunden, Englisch, Spanisch, Türkisch, Arabisch.
c  Coworking-Space „Werkbank“: Schreibtische tage- oder monatsweise, schnelles WLAN, Konferenzraum inklusive.
d  Bewerbungsfotos ohne Termin – in 15 Minuten fertig, digital und als Abzug. Fotostudio Lichtblick.
e  Steuerberatung für Studierende und Berufseinsteiger – erste Beratung kostenlos.
f  Möbel-Taxi: Wir transportieren Ihre Möbel, auch einzelne Stücke. Abends und am Wochenende.
g  Online-Kurs „Präsentieren ohne Lampenfieber“ – 6 Wochen, flexible Zeiten, mit Video-Feedback.
h  Kinderbetreuung bei Konferenzen und Messen – qualifizierte Erzieherinnen kommen zu Ihrem Veranstaltungsort.
i  Tanzschule Schritt für Schritt: Hochzeitstanz-Crashkurs für Paare an zwei Wochenenden.
j  Gebrauchte Laptops mit 12 Monaten Garantie – geprüft und neu aufgesetzt. ReTech, Lindenstraße 4.
k  Mietrecht kompakt: Beratung bei Problemen mit dem Vermieter. Für Mitglieder kostenlos. Mieterverein.
l  Gesprächskreis Deutsch für Fortgeschrittene (B2–C1), donnerstags 19 Uhr, Stadtbücherei.""",
 "items":[
 it("Ihr Abschlusszeugnis aus Spanien muss für eine Bewerbung übersetzt werden.",L12X,1,"Traducciones juradas."),
 it("Sie arbeiten selbstständig und suchen einen ruhigen Arbeitsplatz außerhalb Ihrer Wohnung.",L12X,2,"Coworking."),
 it("Ihr Vermieter will die Kaution nicht zurückzahlen.",L12X,10,"Mieterverein."),
 it("Sie halten nächsten Monat einen Vortrag und sind sehr nervös.",L12X,6,"Presentar sin miedo escénico."),
 it("Sie brauchen kurzfristig ein Foto für Ihre Bewerbung.",L12X,3,"Fotos sin cita en 15 minutos."),
 it("Sie heiraten bald und möchten beim Fest gut aussehen, wenn Sie tanzen.",L12X,8,"Crashkurs de baile nupcial."),
 it("Ihr Laptop ist kaputt und Sie haben wenig Geld für einen neuen.",L12X,9,"Portátiles usados con garantía."),
 it("Sie möchten Ihr Deutsch im Gespräch mit anderen verbessern.",L12X,11,"Grupo de conversación B2–C1."),
 it("Sie suchen einen Babysitter für Samstagabend zu Hause.",L12X,12,"La h es para congresos, no en casa: x."),
 it("Sie haben Ihre erste Stelle und wissen nicht, wie die Steuererklärung funktioniert.",L12X,4,"Asesoría fiscal para principiantes.")]}]}

tb2_sprach={"id":"telc-b2-sprach-1","examen":"telc","nivel":"B2","modulo":"sprach","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Teil 1","consigna":"Lesen Sie den folgenden Text und entscheiden Sie, welches Wort (a, b oder c) in die Lücken 1–10 passt.","texto":"""Sehr geehrte Damen und Herren,

ich beziehe mich auf Ihre Anzeige, (1) ___ Sie in der Süddeutschen Zeitung vom 12. Oktober veröffentlicht haben, und bewerbe mich um die Stelle als Projektassistentin.

(2) ___ meines Studiums der Betriebswirtschaft habe ich bereits Erfahrungen im Projektmanagement gesammelt. In meinem Praktikum bei der Firma Lenz AG war ich unter anderem (3) ___ zuständig, Termine mit Kunden zu koordinieren und Besprechungen vorzubereiten.

Besonders reizt mich an Ihrer Stelle, dass ich (4) ___ internationalen Team arbeiten könnte. Ich spreche fließend Englisch und Spanisch, (5) ___ ich ein Jahr in Madrid gelebt habe.

Zurzeit arbeite ich als Werkstudentin, (6) ___ könnte ich ab dem 1. Januar bei Ihnen anfangen. (7) ___ Sie weitere Unterlagen benötigen, sende ich Ihnen diese gern zu.

Über eine Einladung zu einem persönlichen Gespräch (8) ___ ich mich sehr freuen. Ich bin sicher, dass ich Ihr Team mit meinen Kenntnissen gut (9) ___ kann.

Mit freundlichen Grüßen
Laura Sánchez

Anlagen: Lebenslauf, Zeugnisse (10) ___ Praktikumsbescheinigung""",
 "items":[
 it("(1)",["die","der","denen"],0,"Relativo de «die Anzeige», acusativo."),
 it("(2)",["Während","Wegen","Seit"],0,"«Während meines Studiums» (genitivo)."),
 it("(3)",["dazu","dafür","damit"],1,"«für etwas zuständig sein» → «dafür zuständig, … zu …»."),
 it("(4)",["im","in einem","in einen"],1,"«in einem internationalen Team» (dativo, indeterminado)."),
 it("(5)",["deshalb","da","denn"],1,"«da» + verbo al final; «denn» llevaría verbo en 2.ª posición."),
 it("(6)",["trotzdem","deshalb","dabei"],0,"«trotzdem könnte ich … anfangen»: aunque trabajo, puedo empezar."),
 it("(7)",["Falls","Ob","Wenn auch"],0,"Condicional: por si necesitan más documentos."),
 it("(8)",["werde","würde","wurde"],1,"Konjunktiv II de cortesía."),
 it("(9)",["unterstützen","beitragen","helfen"],0,"«das Team unterstützen» (acusativo)."),
 it("(10)",["sowie","sowohl","als auch"],0,"Enumeración: «… sowie …»." )]},
{"titulo":"Teil 2","consigna":"Lesen Sie den folgenden Text und entscheiden Sie, welches Wort aus dem Kasten (a–o) in die Lücken 11–20 passt. Sie können jedes Wort im Kasten nur einmal verwenden. Nicht alle Wörter passen in den Text.","texto":"""a ANGEBOT   b AUFWAND   c BEDINGUNG   d BELIEBT   e BEREIT   f DABEI   g ERFAHRUNGEN   h ERHÄLT   i HÄLFTE   j JEDOCH   k MÖGLICHKEIT   l NACHFRAGE   m SELTEN   n UMSO   o ZUFRIEDEN

Wohnen für Hilfe

In vielen Universitätsstädten ist die (11) ___ nach günstigen Zimmern deutlich größer als das (12) ___. Gleichzeitig leben zahlreiche ältere Menschen allein in großen Wohnungen. Das Projekt „Wohnen für Hilfe“ bringt beide Gruppen zusammen.

Das Prinzip ist einfach: Die Studierenden zahlen keine oder nur eine geringe Miete. Als Gegenleistung sind sie (13) ___, im Haushalt zu helfen – zum Beispiel beim Einkaufen, im Garten oder bei der Arbeit am Computer. Als Faustregel gilt: Pro Quadratmeter Wohnraum leistet man eine Stunde Hilfe im Monat. Pflegearbeiten gehören (14) ___ ausdrücklich nicht dazu.

Die (15) ___ der Teilnehmenden sind überwiegend positiv. „Am Anfang war ich skeptisch“, erzählt die 81-jährige Gertrud Weiß. „Heute bin ich sehr (16) ___. Mein Mitbewohner kocht sogar manchmal für uns beide.“ Für die Studierenden bedeutet das Modell nicht nur eine finanzielle Entlastung, sondern auch die (17) ___, von der Lebenserfahrung der Älteren zu profitieren.

Wichtige (18) ___ für den Erfolg ist, dass beide Seiten gut zueinander passen. Die Vermittlungsstellen führen deshalb mit allen Interessierten ausführliche Gespräche. Dieser (19) ___ lohnt sich: Abgebrochen werden die Wohnpartnerschaften nur (20) ___.""",
 "items":[
 it("(11)",L15,11,"«die Nachfrage nach» = demanda."),
 it("(12)",L15,0,"«das Angebot»: oferta frente a demanda."),
 it("(13)",L15,4,"«bereit sein, … zu …»."),
 it("(14)",L15,9,"«jedoch» en medio de la frase."),
 it("(15)",L15,6,"«Die Erfahrungen … sind positiv»."),
 it("(16)",L15,14,"«sehr zufrieden»."),
 it("(17)",L15,10,"«die Möglichkeit, … zu profitieren»."),
 it("(18)",L15,2,"«Wichtige Bedingung … ist, dass…»."),
 it("(19)",L15,1,"«Dieser Aufwand lohnt sich» (masculino: dieser)."),
 it("(20)",L15,12,"«nur selten». beliebt, dabei, erhält, Hälfte y umso sobran.")]}]}

tb2_hoeren={"id":"telc-b2-hoeren-1","examen":"telc","nivel":"B2","modulo":"hoeren","titulo":"Modellsatz 1","minutos":20,"teile":[
{"titulo":"Teil 1 · Globalverstehen","consigna":"Sie hören Nachrichten. Sie hören den Text einmal. Entscheiden Sie, ob die Aussagen 1–5 richtig oder falsch sind. Lesen Sie jetzt die Aussagen. Dazu haben Sie 30 Sekunden Zeit.",
 "audio":A("tb2h1",1,[["M3","Guten Abend, meine Damen und Herren. Hier sind die Nachrichten."],["M3","Berlin. Die Bundesregierung will die Zahl der Ladestationen für Elektroautos bis 2030 verdreifachen. Kritik kommt von den Kommunen: Sie fürchten, auf einem Großteil der Kosten sitzen zu bleiben."],["M3","Hamburg. Der Hafen hat im vergangenen Jahr weniger Container umgeschlagen als im Vorjahr. Als Grund nennt die Hafengesellschaft die schwache Nachfrage aus Asien. Für das laufende Jahr rechnet sie wieder mit einem leichten Wachstum. Die Gewerkschaft fordert, die Zeit zu nutzen und die Anlagen zu modernisieren."],["M3","München. Nach monatelangen Verhandlungen haben sich die Beschäftigten im öffentlichen Nahverkehr und die Arbeitgeber geeinigt. Die geplanten Streiks für kommende Woche sind damit abgesagt. Die Beschäftigten bekommen in zwei Schritten mehr Lohn, außerdem einen zusätzlichen freien Tag. Die Mitglieder der Gewerkschaft müssen dem Ergebnis noch zustimmen."],["M3","Genf. Eine Studie der Weltgesundheitsorganisation zeigt, dass weltweit immer mehr Kinder kurzsichtig werden. Die Forscher machen dafür vor allem fehlendes Tageslicht verantwortlich, nicht in erster Linie die Bildschirmnutzung. Sie empfehlen, dass Kinder jeden Tag mindestens zwei Stunden im Freien verbringen. Auch Schulen könnten ihren Beitrag leisten, etwa mit Unterricht auf dem Hof."],["M3","Und nun das Wetter: Morgen im Norden Regen, im Süden zunächst sonnig, am Nachmittag einzelne Gewitter. Temperaturen zwischen 18 und 26 Grad."]],"Nachrichten"),
 "items":[
 rf("Die Kommunen begrüßen die Pläne für mehr Ladestationen ohne Einschränkung.",False,"Temen cargar con los costes."),
 rf("Der Hamburger Hafen erwartet in diesem Jahr wieder mehr Container.",True,"«rechnet … mit einem leichten Wachstum»."),
 rf("Im Münchner Nahverkehr wird nächste Woche gestreikt.",False,"Hubo acuerdo; huelgas canceladas."),
 rf("Laut der Studie sind vor allem Bildschirme schuld an der Kurzsichtigkeit.",False,"Sobre todo la falta de luz diurna."),
 rf("Im Süden kann es morgen Gewitter geben.",True,"Por la tarde, tormentas aisladas.")]},
{"titulo":"Teil 2 · Detailverstehen","consigna":"Sie hören ein Interview. Sie hören den Text einmal. Entscheiden Sie, ob die Aussagen 6–15 richtig oder falsch sind. Lesen Sie jetzt die Aussagen. Dazu haben Sie 60 Sekunden Zeit.",
 "audio":A("tb2h2",1,[["F1","In unserer Sendung „Berufswege“ begrüße ich heute Daniel Osei. Er ist Fluglotse am Flughafen Frankfurt. Herr Osei, wie wird man Fluglotse?"],["M1","Man bewirbt sich bei der Deutschen Flugsicherung und durchläuft ein ziemlich hartes Auswahlverfahren. Getestet werden zum Beispiel Konzentration, räumliches Vorstellungsvermögen und Englisch. Von hundert Bewerbern schaffen es nur etwa fünf. Ich selbst habe mich damals ehrlich gesagt nur beworben, weil ein Freund mir davon erzählt hatte. Eigentlich wollte ich Maschinenbau studieren."],["F1","Und dann?"],["M1","Dann folgt eine Ausbildung von etwa drei bis vier Jahren, zum großen Teil am Simulator. Man wird übrigens schon in der Ausbildung bezahlt, das wissen viele nicht. Dafür muss man allerdings bereit sein, für die Ausbildung umzuziehen, und man erfährt erst spät, an welchem Flughafen man danach arbeitet. Ich hatte Glück und durfte in meiner Heimat bleiben."],["F1","Was lernt man denn am Simulator genau?"],["M1","Im Grunde alles, was später im Ernstfall passieren kann: Flugzeuge in der richtigen Reihenfolge zur Landung führen, Abstände einhalten, auf Notfälle reagieren. Die Ausbilder spielen dabei die Piloten und bauen immer wieder Überraschungen ein, zum Beispiel einen Passagier, der medizinische Hilfe braucht. Am Anfang ist man nach einer Stunde völlig erschöpft, aber mit der Zeit bekommt man Routine."],["F1","Wie sieht ein normaler Arbeitstag aus?"],["M1","Einen normalen Tag gibt es eigentlich nicht. Ich arbeite im Schichtdienst, auch nachts und an Feiertagen. Nach spätestens zwei Stunden am Radar muss man eine Pause machen, weil die Konzentration sonst nachlässt. Das ist gesetzlich vorgeschrieben. Danach übernimmt eine Kollegin oder ein Kollege meinen Platz. Diese Übergabe ist ein wichtiger Moment, denn man muss in kurzer Zeit alles weitergeben, was gerade in der Luft passiert. In den Pausen gehe ich meistens an die frische Luft oder trinke einen Kaffee, aber auf ein Display schaue ich dann bewusst nicht."],["F1","Ist der Beruf so stressig, wie viele denken?"],["M1","Es gibt stressige Momente, klar, zum Beispiel bei Gewitter, wenn viele Flugzeuge umgeleitet werden müssen. Aber ich empfinde das eher als Herausforderung. Stressiger finde ich ehrlich gesagt den Schichtdienst, weil das Familienleben darunter leidet. An normalen Tagen kenne ich dagegen jeden Handgriff. Und man ist ja nie allein, neben mir sitzt immer jemand, der mithört und im Zweifel eingreift."],["F1","Haben Sie Kinder?"],["M1","Ja, zwei Töchter. Meine Frau arbeitet als Lehrerin, wir müssen alles genau planen. An unserem Kühlschrank hängt ein großer Kalender mit vier Farben. Schwierig wird es vor allem an Weihnachten, wenn ich arbeiten muss. Dann feiern wir eben zwei Tage später, die Mädchen haben sich inzwischen daran gewöhnt."],["F1","Und wie schalten Sie nach der Arbeit ab?"],["M1","Mit Sport. Ich laufe viel, am liebsten früh am Morgen nach einer Nachtschicht, bevor ich schlafen gehe. Das klingt seltsam, aber es hilft mir, den Kopf frei zu bekommen. Und ich spreche zu Hause wenig über die Arbeit, das ist eine bewusste Entscheidung."],["F1","Spielt Technik eine immer größere Rolle?"],["M1","Ja, die Systeme werden immer besser und nehmen uns Routinearbeit ab. Dass Computer uns bald ganz ersetzen, glaube ich aber nicht. Gerade in unvorhergesehenen Situationen braucht man Menschen, die schnell entscheiden. Wir hatten einmal einen Piloten, der wegen eines technischen Problems kaum noch zu verstehen war. Da hilft kein Programm, da muss man zuhören, nachfragen und ruhig bleiben."],["F1","Was würden Sie jungen Leuten raten, die sich für den Beruf interessieren?"],["M1","Sie sollten sich nicht von der Auswahlquote abschrecken lassen. Und sie sollten ihr Englisch trainieren, denn die gesamte Kommunikation mit den Piloten läuft auf Englisch. Außerdem finde ich es wichtig, dass man Fehler zugeben kann. Wer immer recht haben will, ist bei uns falsch. Wir besprechen jede kritische Situation hinterher offen im Team, und zwar nicht, um jemanden zu bestrafen, sondern um daraus zu lernen."]],"Interview"),
 "items":[
 rf("Nur wenige Bewerber bestehen das Auswahlverfahren.",True,"Unos cinco de cada cien."),
 rf("Während der Ausbildung bekommt man kein Gehalt.",False,"Se cobra ya durante la formación."),
 rf("Die Ausbildung findet überwiegend im Flugzeug statt.",False,"Sobre todo en el simulador."),
 rf("Herr Osei arbeitet nie an Feiertagen.",False,"También noches y festivos."),
 rf("Nach zwei Stunden am Radar ist eine Pause Pflicht.",True,"«gesetzlich vorgeschrieben»."),
 rf("Bei Gewitter fühlt sich Herr Osei überfordert.",False,"Lo ve más como un reto."),
 rf("Den Schichtdienst findet er belastender als die Arbeit selbst.",True,"Sufre la vida familiar."),
 rf("Seine Frau arbeitet ebenfalls im Schichtdienst.",False,"Es profesora."),
 rf("Herr Osei glaubt, dass Computer die Fluglotsen bald ersetzen.",False,"Lo descarta."),
 rf("Mit Piloten wird auf Englisch kommuniziert.",True,"Toda la comunicación en inglés.")]},
{"titulo":"Teil 3 · Selektives Verstehen","consigna":"Sie hören fünf kurze Texte. Sie hören jeden Text einmal. Entscheiden Sie, ob die Aussagen 16–20 richtig oder falsch sind. Lesen Sie jetzt die Aussagen. Dazu haben Sie 30 Sekunden Zeit.",
 "items":[
 rf("Die Hotline ist am Wochenende nicht erreichbar.",False,"Sábado también, de 9 a 14 h.",audio=A("tb2h3-1",1,[["F2","Willkommen bei der Kundenhotline von Telenova. Unsere Mitarbeiter sind montags bis freitags von 8 bis 20 Uhr und samstags von 9 bis 14 Uhr für Sie da. Für Störungsmeldungen drücken Sie bitte die Eins. Wenn Sie Fragen zu Ihrem Vertrag oder zu einer Rechnung haben, wählen Sie die Zwei. Viele Anliegen können Sie auch jederzeit in unserer App erledigen."]])),
 rf("Reisende nach Basel sollen in Karlsruhe umsteigen.",True,"«bitte in Karlsruhe in den Regionalexpress umsteigen».",audio=A("tb2h3-2",1,[["N1","Information zum ICE 73 nach Basel: Wegen einer Streckensperrung endet dieser Zug heute in Karlsruhe. Reisende nach Basel steigen bitte in Karlsruhe in den Regionalexpress auf Gleis 3 um. Dieser wartet auf Ihre Ankunft. Die Fahrzeit nach Basel verlängert sich dadurch um etwa vierzig Minuten. Wir bitten um Entschuldigung."]])),
 rf("Der Vortrag wird verschoben.",False,"Solo cambia de sala; misma hora.",audio=A("tb2h3-3",1,[["M2","Hinweis für alle Teilnehmenden der Tagung: Der Vortrag von Professor Lindner findet wie geplant um 11 Uhr statt, allerdings nicht in Saal A, sondern im Raum 2.14 im zweiten Stock. Die Pause mit Kaffee und Kuchen bleibt im Foyer im Erdgeschoss. Alle anderen Vorträge finden in den Räumen statt, die in Ihrem Programm stehen."]])),
 rf("Die Apotheke hat heute bis 22 Uhr Notdienst.",False,"El servicio de guardia lo hace otra farmacia, toda la noche.",audio=A("tb2h3-4",1,[["F1","Sie sind verbunden mit der Löwen-Apotheke. Wir haben heute ab 18 Uhr geschlossen. Den Notdienst übernimmt heute die Stern-Apotheke am Marktplatz, sie ist die ganze Nacht geöffnet. In lebensbedrohlichen Fällen wählen Sie bitte sofort den Notruf. Morgen früh sind wir ab halb neun wieder persönlich für Sie da."]])),
 rf("Die Kunden bekommen im Möbelhaus heute ein kostenloses Frühstück.",True,"Desayuno gratis hasta las 11.",audio=A("tb2h3-5",1,[["M3","Liebe Kundinnen und Kunden, zur Eröffnung unseres neuen Restaurants im ersten Stock laden wir Sie heute bis 11 Uhr zu einem kostenlosen Frühstück ein. Genießen Sie frische Brötchen, Kaffee und Saft mit Blick über die Stadt. Unsere Abteilung für Küchen und Esszimmer finden Sie übrigens gleich nebenan."]]))]}]}

REV_B2T=["Betreff, Anrede, Einleitung y Schluss","Tres Leitpunkte (o dos + uno propio), cada uno con más de una frase","Registro formal (Sie) sin fallos","Conectores B2 (zudem, allerdings, aus diesem Grund, dennoch)","Mínimo 150 palabras"]
tb2_schreiben=[
{"id":"telc-b2-schreiben-1","examen":"telc","nivel":"B2","modulo":"schreiben","titulo":"Aufgabe A","minutos":30,"teile":[
{"titulo":"Aufgabe A · Bitte um Informationen","consigna":"Sie haben im Internet eine Anzeige für ein Wochenendseminar „Fotografie für Fortgeschrittene“ gelesen. Schreiben Sie an den Veranstalter. Behandeln Sie drei der vier Leitpunkte (oder zwei und einen eigenen Aspekt). Schreiben Sie mindestens 150 Wörter.","escribir":{"puntos":["Grund für Ihr Interesse","Ihre Vorkenntnisse","Kosten und Leistungen","Unterkunft und Anreise"],"palabras":[150,220],"modelo":"Betreff: Anfrage zum Seminar „Fotografie für Fortgeschrittene“\n\nSehr geehrte Damen und Herren,\n\nauf Ihrer Internetseite habe ich die Anzeige für Ihr Wochenendseminar gelesen und interessiere mich sehr für eine Teilnahme.\n\nIch fotografiere seit etwa fünf Jahren in meiner Freizeit, vor allem Landschaften und Architektur. Mit den Grundfunktionen meiner Spiegelreflexkamera komme ich gut zurecht, allerdings möchte ich lernen, bei schwierigen Lichtverhältnissen bessere Ergebnisse zu erzielen. Deshalb hat mich der Schwerpunkt Nachtfotografie in Ihrem Programm besonders angesprochen.\n\nBevor ich mich anmelde, hätte ich noch einige Fragen zu den Kosten. Ist im Preis von 290 Euro auch die Verpflegung enthalten? Außerdem würde ich gern wissen, ob ich eine eigene Ausrüstung mitbringen muss oder ob Stative und Objektive zur Verfügung gestellt werden.\n\nDa ich aus Stuttgart anreise, wäre ich Ihnen zudem dankbar, wenn Sie mir eine günstige Unterkunft in der Nähe empfehlen könnten.\n\nÜber eine baldige Antwort würde ich mich sehr freuen.\n\nMit freundlichen Grüßen\nDavid González","revision":REV_B2T}}]},
{"id":"telc-b2-schreiben-2","examen":"telc","nivel":"B2","modulo":"schreiben","titulo":"Aufgabe B","minutos":30,"teile":[
{"titulo":"Aufgabe B · Beschwerde","consigna":"Sie haben bei einem Online-Händler eine Waschmaschine bestellt. Bei der Lieferung gab es Probleme. Schreiben Sie eine Beschwerde. Behandeln Sie drei der vier Leitpunkte (oder zwei und einen eigenen Aspekt). Schreiben Sie mindestens 150 Wörter.","escribir":{"puntos":["Was ist passiert?","Folgen für Sie","Ihre Erwartungen an den Händler","Was Sie tun, wenn nichts passiert"],"palabras":[150,220],"modelo":"Betreff: Beschwerde über die Lieferung meiner Bestellung Nr. 48213\n\nSehr geehrte Damen und Herren,\n\nam 3. November habe ich bei Ihnen eine Waschmaschine bestellt, die laut Bestätigung am 10. November zwischen 8 und 12 Uhr geliefert werden sollte. Ich habe mir dafür extra einen Tag Urlaub genommen, doch der Lieferdienst ist nicht gekommen. Erst zwei Tage später wurde das Gerät gebracht, und zwar mit einer deutlichen Delle an der Seite.\n\nFür mich hatte das unangenehme Folgen: Ich habe einen Urlaubstag umsonst verbraucht und musste über eine Woche lang meine Wäsche im Waschsalon waschen, was zusätzliche Kosten verursacht hat.\n\nIch erwarte daher, dass Sie mir innerhalb von sieben Tagen ein einwandfreies Gerät liefern und die beschädigte Maschine kostenlos abholen. Darüber hinaus halte ich eine angemessene Entschädigung für den verlorenen Urlaubstag für gerechtfertigt.\n\nSollte ich bis zum 30. November keine Antwort erhalten, werde ich mich an die Verbraucherzentrale wenden.\n\nMit freundlichen Grüßen\nDavid González","revision":REV_B2T}}]}]

# ---------------- telc C1 Hochschule ----------------
tc1_lesen={"id":"telc-c1-lesen-1","examen":"telc","nivel":"C1","modulo":"lesen","titulo":"Modellsatz 1","minutos":60,"teile":[
{"titulo":"Teil 1 · Textrekonstruktion","consigna":"Lesen Sie den Text. Welcher Satz a–h passt in welche Lücke 1–6? Zwei Sätze passen nicht.","texto":"""Plagiat im Zeitalter der Sprachmodelle

Seit Studierende Texte mit wenigen Klicks von KI-Programmen erzeugen lassen können, stehen die Hochschulen vor einer neuen Herausforderung. (1) ___ Doch die Hoffnung, solche Texte mithilfe von Software zuverlässig zu erkennen, hat sich bislang nicht erfüllt. Die Anbieter werben zwar mit beeindruckenden Trefferquoten, doch halten diese einer unabhängigen Überprüfung nur selten stand.

Mehrere Studien haben gezeigt, dass Erkennungsprogramme sowohl übersehen, was maschinell erzeugt wurde, als auch menschliche Texte fälschlich als KI-Produkt einstufen. (2) ___ Eine Universität, die sich allein auf solche Werkzeuge verlässt, riskiert also, Unschuldige zu beschuldigen. Für die Betroffenen ist ein solcher Verdacht kaum zu entkräften, denn wie soll jemand beweisen, dass er einen Satz ohne fremde Hilfe geschrieben hat? Mehrere Prüfungsausschüsse mussten entsprechende Verfahren bereits ergebnislos einstellen.

Einige Hochschulen haben daraus Konsequenzen gezogen. (3) ___ Stattdessen werden mündliche Prüfungsanteile ausgebaut oder Hausarbeiten durch Lernportfolios ersetzt, in denen der Arbeitsprozess dokumentiert wird. Notizen, verworfene Gliederungen und erste Fassungen werden damit selbst zum Gegenstand der Beurteilung. Der Aufwand für die Betreuenden ist allerdings beträchtlich, zumal in Fächern mit mehreren Hundert Anfängern.

Andere gehen noch einen Schritt weiter und beziehen die neuen Werkzeuge ausdrücklich in die Lehre ein. (4) ___ Ziel sei es, so eine Hamburger Dozentin, die Studierenden zu einem kritischen Umgang mit maschinell erzeugten Inhalten zu befähigen. Manche Teilnehmende stellten dabei überrascht fest, wie oberflächlich ein auf den ersten Blick überzeugender Absatz sein kann, sobald man jede einzelne Behauptung nachprüft.

Kritiker halten dem entgegen, dass grundlegende Fähigkeiten wie das selbstständige Formulieren eines Gedankengangs verloren gehen könnten. (5) ___ Wer nie gelernt habe, einen Text zu strukturieren, könne auch die Qualität eines maschinellen Entwurfs kaum beurteilen. Sie verweisen auf den Taschenrechner, der das Kopfrechnen ja auch nicht überflüssig gemacht habe, wenn man erkennen wolle, ob ein Ergebnis überhaupt stimmen kann.

Eine einheitliche Linie ist bislang nicht in Sicht. (6) ___ Bis dahin bleibt es den einzelnen Lehrenden überlassen, Regeln für ihre Veranstaltungen festzulegen. Für Studierende bedeutet das, dass sie sich zu Beginn jedes Semesters aufs Neue erkundigen müssen, was in welchem Seminar erlaubt ist. Im Zweifelsfall hilft nur eine offene Nachfrage.


a  Besonders häufig betroffen sind dabei Personen, die nicht in ihrer Muttersprache schreiben.
b  Sie verzichten bei der Bewertung bewusst auf den Einsatz von Erkennungssoftware.
c  Viele Lehrende befürchten, dass schriftliche Hausarbeiten ihre Aussagekraft verlieren.
d  Die Kultusministerkonferenz will jedoch im kommenden Jahr gemeinsame Empfehlungen vorlegen.
e  So sollen Studierende etwa einen KI-Entwurf überarbeiten und ihre Änderungen begründen.
f  Gerade das Schreiben sei schließlich eine Form des Denkens.
g  Die meisten Studierenden lehnen KI-Programme grundsätzlich ab.
h  Plagiate hat es an Universitäten schon immer gegeben.""",
 "items":[
 it("Lücke 1",H8,2,"El problema: los trabajos escritos pierden valor; sigue «Doch die Hoffnung…»."),
 it("Lücke 2",H8,0,"Falsos positivos, sobre todo con no nativos; sigue «also… Unschuldige»."),
 it("Lücke 3",H8,1,"Renuncian al software; «Stattdessen…»."),
 it("Lücke 4",H8,4,"Ejemplo de uso en la docencia."),
 it("Lücke 5",H8,5,"«Schreiben ist Denken» explica la crítica."),
 it("Lücke 6",H8,3,"Habrá recomendaciones comunes; «Bis dahin…». g y h sobran.")]},
{"titulo":"Teil 2 · Selektives Verstehen","consigna":"Lesen Sie den Text. In welchem Abschnitt (a–e) finden Sie die Informationen 7–12? Die Abschnitte können mehrmals gewählt werden.","texto":"""Studieren mit Kind

a
Rund sechs Prozent der Studierenden in Deutschland haben mindestens ein Kind. Sie sind im Durchschnitt älter als ihre Kommilitonen und häufiger erwerbstätig. Viele haben vor dem Studium bereits eine Ausbildung abgeschlossen. In der öffentlichen Wahrnehmung kommen sie dennoch kaum vor: Wer an Studierende denkt, hat meist junge Menschen vor Augen, die nach dem Abitur direkt an die Hochschule wechseln. Statistisch erfasst wird die Gruppe ohnehin erst seit einigen Jahren, sodass belastbare Vergleiche über längere Zeiträume fehlen. Dabei sind die Lebensläufe ausgesprochen unterschiedlich. Neben der alleinerziehenden Mutter, die abends ihre Hausarbeiten schreibt, gibt es den Vater, der sich nach einigen Jahren als Tischler für Architektur eingeschrieben hat, oder das Paar, das sich in der Vorlesung kennengelernt und noch vor dem Abschluss Nachwuchs bekommen hat.

b
Die größte Schwierigkeit ist für die meisten die Zeit. Lehrveranstaltungen am späten Nachmittag oder Blockseminare am Wochenende lassen sich kaum mit den Öffnungszeiten von Kitas vereinbaren. Wer keine Großeltern in der Nähe hat, ist auf private Betreuung angewiesen, die schnell teuer wird. Hinzu kommt, dass Kinder krank werden, und zwar selten zu einem passenden Zeitpunkt. Eine verpasste Pflichtveranstaltung kann dann bedeuten, dass ein ganzes Modul wiederholt werden muss. Eine Studentin der Biologie schildert, wie sie morgens um sechs mit den Vokabeln beginnt, weil die Wohnung nur dann still ist. Um acht bringt sie ihre Tochter in die Einrichtung, um drei muss sie wieder dort sein, und alles, was dazwischen nicht erledigt ist, wandert in die späten Abendstunden. Verabredungen mit Kommilitonen kommen in diesem Plan nicht vor.

c
Einige Hochschulen haben reagiert. An der Universität Göttingen etwa gibt es eine Kita mit flexiblen Betreuungszeiten bis 20 Uhr, und Studierende mit Kind dürfen sich bei der Wahl der Seminare bevorzugt anmelden. Außerdem können sie Prüfungsfristen auf Antrag verlängern. Andere Hochschulen richten Eltern-Kind-Räume ein, in denen man mit dem Kind arbeiten oder es stillen kann, oder vernetzen studierende Eltern über eigene Beratungsstellen. Solche Angebote hängen allerdings stark vom Engagement Einzelner ab und sind von Standort zu Standort sehr unterschiedlich. Manchmal helfen schon kleine Gesten, die kein Geld kosten. Eine Dozentin in Leipzig stellt ihre Folien grundsätzlich vorab ins Netz und hat nichts dagegen, wenn in der letzten Reihe ein Kleinkind malt. Andernorts wird dieselbe Situation als Störung empfunden, und die Betroffenen verlassen peinlich berührt den Saal.

d
Finanziell ist die Lage oft angespannt. Zwar erhalten Studierende mit Kind beim BAföG einen Zuschlag, der jedoch nach Ansicht von Sozialverbänden die tatsächlichen Kosten bei weitem nicht deckt. Hinzu kommt, dass viele Wohnheime keine familiengerechten Wohnungen anbieten. Viele Betroffene müssen deshalb neben dem Studium mehr arbeiten, als ihnen eigentlich lieb ist, was wiederum Zeit kostet, die für das Lernen fehlt. Beratungsstellen empfehlen, frühzeitig alle möglichen Unterstützungsleistungen zu prüfen, da viele Anspruchsberechtigte ihre Ansprüche gar nicht kennen. Gerade im ersten Jahr nach der Geburt kommen Ausgaben zusammen, mit denen kaum jemand gerechnet hat, vom Kinderwagen bis zur größeren Waschmaschine. Rücklagen sind selten vorhanden, und nicht jeder kann oder möchte die eigenen Eltern um Hilfe bitten. Wer sich durch die verschiedenen Anträge arbeitet, braucht zudem starke Nerven, denn jede Behörde verlangt andere Nachweise.

e
Trotz aller Hürden schließen Studierende mit Kind ihr Studium nicht seltener ab als andere – sie brauchen im Durchschnitt allerdings zwei Semester länger. Viele berichten, dass sie durch die Doppelbelastung gelernt hätten, ihre Zeit besonders effizient zu nutzen. Einige Hochschulen werten diese Erfahrungen inzwischen systematisch aus, um ihre Angebote zu verbessern. Ein Ziel ist dabei, Studieren mit Kind nicht länger als Ausnahme, sondern als einen von vielen möglichen Lebensentwürfen zu begreifen. Auch im späteren Berufsleben kann sich der ungewöhnliche Weg als günstig erweisen, etwa weil die Familienplanung beim Einstieg bereits abgeschlossen ist. Rückblickend sagen etliche Absolventinnen, sie würden es wieder so machen, wünschten sich jedoch, man hätte sie seltener gefragt, wie sie das bloß alles schafften.""",
 "items":[
 it("Wo erfährt man, wie lange Studierende mit Kind für ihr Studium brauchen?",A5,4,"Dos semestres más."),
 it("Wo steht, dass eine Hochschule bei der Seminarwahl Vorrang gewährt?",A5,2,"Göttingen."),
 it("Wo wird erwähnt, dass es an geeignetem Wohnraum fehlt?",A5,3,"Residencias sin pisos familiares."),
 it("Wo erfährt man etwas über die berufliche Vorerfahrung der Studierenden?",A5,0,"Muchos con formación profesional previa."),
 it("Wo werden Betreuungskosten als Problem genannt?",A5,1,"Cuidado privado caro."),
 it("Wo wird eine positive Nebenwirkung der Doppelbelastung beschrieben?",A5,4,"Gestionan mejor el tiempo.")]},
{"titulo":"Teil 3 · Detailverstehen","consigna":"Lesen Sie den Text. Entscheiden Sie bei den Aussagen 13–23: Richtig, Falsch oder Nicht im Text. Wählen Sie bei Aufgabe 24 die passende Überschrift.","texto":"""Seit einigen Jahren wird an deutschen Hochschulen intensiv über die Frage diskutiert, ob Anwesenheitspflichten in Lehrveranstaltungen sinnvoll sind. In mehreren Bundesländern wurden sie gesetzlich weitgehend abgeschafft, in anderen dürfen Hochschulen weiterhin selbst entscheiden. Die Debatte wird dabei mit erstaunlicher Leidenschaft geführt, und zwar keineswegs nur zwischen Studierenden und Lehrenden, sondern auch innerhalb der Kollegien selbst. Mancher Professor erinnert sich gern an die Zeiten, in denen man vormittags im Café über Philosophie stritt und trotzdem etwas geworden ist. Andere halten genau diese Erinnerung für verklärt und verweisen darauf, dass über diejenigen, die damals im Café sitzen geblieben sind, heute eben niemand mehr spricht.

Befürworter der Abschaffung argumentieren, Studierende seien erwachsen und könnten selbst beurteilen, wie sie am besten lernen. Zudem müssten viele neben dem Studium arbeiten, um ihren Lebensunterhalt zu finanzieren. Eine starre Präsenzpflicht benachteilige daher vor allem Studierende aus Familien mit geringem Einkommen. Hinzu komme, dass Anwesenheitslisten einen erheblichen Verwaltungsaufwand verursachten und leicht zu umgehen seien: Wer einen Kommilitonen bittet, für ihn zu unterschreiben, werde kaum je entdeckt. Statt die Anwesenheit zu kontrollieren, solle man die Zeit lieber in die Verbesserung der Lehre investieren. Ein weiteres Argument betrifft die Haltung, die sich hinter der Kontrolle verbirgt. Wer mit neunzehn wählen, Verträge unterschreiben und Auto fahren dürfe, dem könne man auch zutrauen, über einen Dienstagvormittag selbst zu bestimmen. Eine Studentin formuliert es zugespitzt: Sie habe sich an einer Universität eingeschrieben, um denken zu lernen, und nicht, um auf einer Liste abgehakt zu werden. Körperlich anwesend zu sein, bedeute im Übrigen noch lange nicht, auch zuzuhören.

Die Gegenseite verweist auf Untersuchungen, nach denen regelmäßige Teilnahme mit besseren Prüfungsergebnissen einhergeht. Allerdings ist umstritten, ob die Anwesenheit selbst die Ursache ist oder ob ohnehin motivierte Studierende einfach häufiger kommen. Eine Studie der Universität Bielefeld fand nach Berücksichtigung der Vorleistungen nur noch einen geringen Effekt. Andere Forschende weisen darauf hin, dass sich solche Effekte je nach Fach stark unterscheiden können. In mathematisch geprägten Studiengängen, in denen Inhalte aufeinander aufbauen, scheint regelmäßige Teilnahme eine größere Rolle zu spielen als in Fächern, in denen sich vieles auch aus Büchern erarbeiten lässt. Hinzu kommt, dass sich Lernerfolg nicht allein an Noten ablesen lässt. Ob jemand ein Argument verteidigen, einen Einwand aufgreifen oder die eigene Meinung revidieren kann, wird in einer Klausur selten geprüft. Untersuchungen, die ausschließlich Punktzahlen miteinander vergleichen, erfassen daher womöglich gerade das nicht, worauf es vielen Lehrenden ankommt.

Unstrittig ist dagegen, dass bestimmte Formate ohne Anwesenheit kaum funktionieren. Bei Laborübungen, Sprachkursen oder Seminaren, die von der Diskussion leben, sei die Präsenz Teil des Lernens selbst, betont der Hochschuldidaktiker Martin Krebs. Er plädiert dafür, die Frage nicht pauschal, sondern je nach Lehrform zu entscheiden. Als Beispiel nennt er einen Gesprächskreis zur Literatur der Gegenwart, in dem von achtzehn Angemeldeten regelmäßig sechs erschienen. Die übrigen zwölf hätten nicht nur sich selbst um etwas gebracht, sondern auch die sechs, denen nun die Gegenstimmen fehlten. Bei einer Einführung vor vierhundert Zuhörern falle ein leerer Platz dagegen niemandem auf. Wer beide Situationen mit demselben Paragrafen regeln wolle, werde zwangsläufig einer von ihnen nicht gerecht.

Krebs sieht zudem die Lehrenden in der Pflicht. Wer Vorlesungen halte, die sich nicht von einer Aufzeichnung unterschieden, dürfe sich über leere Hörsäle nicht wundern. Gute Lehre müsse einen Mehrwert bieten, den man nur vor Ort erhalte – etwa durch Fragen, Übungen oder den direkten Austausch. Dazu gehöre auch, Studierende aktiv einzubinden, statt neunzig Minuten lang Folien vorzulesen. Nicht zuletzt verweist er auf den sozialen Aspekt: Gerade Studienanfängerinnen und -anfänger fänden über gemeinsame Veranstaltungen Anschluss, Lerngruppen und Freundschaften. Wer nur zu Hause vor dem Bildschirm sitze, laufe Gefahr, sich isoliert zu fühlen und das Studium früher abzubrechen. In seinen eigenen Kursen beginnt er jede Sitzung mit einer Frage, auf die er selbst keine fertige Antwort hat. Das koste ihn anfangs Überwindung, gibt er zu, weil man als Lehrender gern den Eindruck erwecke, alles im Griff zu haben. Die Beteiligung sei seither jedoch spürbar gestiegen, und auch er gehe an den meisten Tagen klüger nach Hause, als er gekommen sei.

Inzwischen experimentieren einige Hochschulen mit hybriden Modellen, bei denen Vorlesungen aufgezeichnet werden, während kleinere Übungsgruppen in Präsenz stattfinden. Erste Auswertungen zeigen eine hohe Zufriedenheit bei den Studierenden; wie sich das Modell auf den Studienerfolg auswirkt, ist jedoch noch nicht abschließend untersucht. Fest steht nur, dass die Frage nach der Anwesenheit weit über organisatorische Details hinausreicht. Letztlich geht es darum, was eine Hochschule sein will: ein Ort, an dem Wissen vermittelt wird, oder ein Ort, an dem Menschen gemeinsam denken lernen.""",
 "items":[
 it("In allen Bundesländern ist die Anwesenheitspflicht abgeschafft.",RFN,1,"En algunos; en otros deciden las universidades."),
 it("Befürworter der Abschaffung verweisen auf die finanzielle Situation vieler Studierender.",RFN,0,"Muchos tienen que trabajar."),
 it("Studierende aus einkommensschwachen Familien studieren häufiger in Teilzeit.",RFN,2,"No se dice."),
 it("Es ist erwiesen, dass Anwesenheit die Ursache für bessere Noten ist.",RFN,1,"Es discutible: correlación, no causa."),
 it("Die Bielefelder Studie fand einen deutlichen Zusammenhang zwischen Anwesenheit und Noten.",RFN,1,"Solo un efecto pequeño."),
 it("Bei Sprachkursen ist Anwesenheit nach Krebs besonders wichtig.",RFN,0,"La presencia es parte del aprendizaje."),
 it("Krebs fordert eine einheitliche Regelung für alle Lehrveranstaltungen.",RFN,1,"Según el formato, no en bloque."),
 it("Krebs ist selbst Professor in Bielefeld.",RFN,2,"No se dice dónde trabaja."),
 it("Laut Krebs sind manche Lehrende mitverantwortlich für leere Hörsäle.",RFN,0,"Clases que no aportan más que una grabación."),
 it("In hybriden Modellen finden alle Veranstaltungen online statt.",RFN,1,"Los grupos pequeños son presenciales."),
 it("Die Auswirkungen hybrider Modelle auf den Studienerfolg sind bereits gut erforscht.",RFN,1,"«noch nicht abschließend untersucht»."),
 it("Welche Überschrift passt am besten zum Text?",["Hörsäle bleiben leer – Hochschulen schließen Gebäude","Präsenz oder Freiheit? Eine Debatte ohne einfache Antwort","Neue Studie beweist: Wer fehlt, fällt durch"],1,"Recoge los dos lados y la respuesta matizada.")]}]}

tc1_sprach={"id":"telc-c1-sprach-1","examen":"telc","nivel":"C1","modulo":"sprach","titulo":"Modellsatz 1","minutos":30,"teile":[
{"titulo":"Sprachbausteine","consigna":"Lesen Sie den Text und entscheiden Sie, welche Lösung (a, b, c oder d) in die Lücken 1–22 passt.","texto":"""Die Universität als Lebensraum

Die Zeiten, (1) ___ Hochschulen ausschließlich als Orte der Wissensvermittlung verstanden wurden, sind vorbei. (2) ___ der wachsenden Studierendenzahlen und veränderter Lebensgewohnheiten müssen Universitäten heute weit mehr leisten als Vorlesungen und Prüfungen. Sie werden (3) ___ zu Lebensräumen, in denen gelernt, gearbeitet, (4) ___ auch gewohnt und gefeiert wird.

Dies (5) ___ sich besonders deutlich an der Gestaltung der Campusse. Wo früher graue Betonbauten (6) ___, entstehen heute offene Lernlandschaften mit flexiblen Arbeitsplätzen. Bibliotheken, die lange Zeit Orte absoluter Stille waren, bieten (7) ___ Gruppenräume an, in denen diskutiert werden darf.

Auch die Bedürfnisse der Studierenden haben sich verändert. Viele (8) ___ neben dem Studium einer Erwerbstätigkeit nach oder haben familiäre Verpflichtungen. (9) ___ gewinnen digitale Angebote an Bedeutung, die ein zeit- und ortsunabhängiges Lernen (10) ___.

(11) ___ birgt diese Entwicklung auch Risiken. Experten warnen, dass der persönliche Austausch, (12) ___ für die akademische Sozialisation unverzichtbar sei, zu kurz kommen könnte. (13) ___ gerade Studienanfänger seien darauf angewiesen, Kontakte zu Kommilitonen und Lehrenden zu knüpfen.

Die Hochschulen stehen somit vor der Aufgabe, ein Gleichgewicht (14) ___ Präsenz und digitalen Formaten zu finden. (15) ___ ihnen das gelingt, wird nicht zuletzt davon abhängen, (16) ___ ausreichend finanzielle Mittel zur Verfügung stehen. Denn moderne Lernräume und eine zuverlässige digitale Infrastruktur sind teuer, und die (17) ___ Haushalte vieler Länder lassen nur wenig Spielraum.

Einige Universitäten setzen deshalb (18) ___ Kooperationen mit Unternehmen und Stiftungen. Kritiker sehen darin (19) ___ Gefahr für die Unabhängigkeit der Forschung. Befürworter halten (20) ___, dass klare vertragliche Regeln eine Einflussnahme verhindern könnten.

Fest steht: Die Universität der Zukunft wird sich (21) ___ der heutigen deutlich unterscheiden – wie genau, (22) ___ sich erst in den kommenden Jahren zeigen.""",
 "items":[
 it("(1)",["an denen","in denen","wo","wenn"],1,"«Die Zeiten, in denen…»."),
 it("(2)",["Trotz","Angesichts","Statt","Anlässlich"],1,"«Angesichts» + genitivo = ante, en vista de."),
 it("(3)",["zunehmend","zunehmende","zugenommen","zunehmenden"],0,"Adverbio: cada vez más."),
 it("(4)",["aber","sondern","teilweise","weder"],0,"«gelernt, gearbeitet, aber auch gewohnt»: «aber auch» añade el último elemento."),
 it("(5)",["zeigt","stellt","weist","macht"],0,"«sich zeigen an»."),
 it("(6)",["dominierten","dominieren","dominierte","dominiert"],0,"Pretérito, plural."),
 it("(7)",["mittlerweile","bislang","ehemals","seinerzeit"],0,"«mittlerweile» = hoy en día, a estas alturas."),
 it("(8)",["gehen","kommen","halten","stehen"],0,"«einer Tätigkeit nachgehen»."),
 it("(9)",["Folglich","Trotzdem","Vielmehr","Hingegen"],0,"Consecuencia."),
 it("(10)",["ermöglichen","erlauben es","befähigen","gestatten es"],0,"«die ein … Lernen ermöglichen»."),
 it("(11)",["Allerdings","Somit","Daher","Folglich"],0,"Contraste: sin embargo."),
 it("(12)",["was","der","welches","dem"],1,"Relativo de «der Austausch», nominativo."),
 it("(13)",["Doch","Insbesondere","Zwar","Weder"],0,"«Doch gerade Studienanfänger…»: contraste con lo anterior. «Insbesondere gerade» sería redundante."),
 it("(14)",["zwischen","aus","von","unter"],0,"«ein Gleichgewicht zwischen … und …»."),
 it("(15)",["Ob","Dass","Wenn","Wie"],0,"«Ob ihnen das gelingt, wird … abhängen»."),
 it("(16)",["ob","dass","wenn","weil"],0,"«davon abhängen, ob…»."),
 it("(17)",["angespannten","entspannten","ausgeglichenen","überschüssigen"],0,"Presupuestos ajustados → poco margen."),
 it("(18)",["auf","an","für","um"],0,"«auf etwas setzen» = apostar por."),
 it("(19)",["eine","einer","einen","ein"],0,"«darin eine Gefahr sehen» (acusativo femenino)."),
 it("(20)",["dagegen","dafür","davon","darüber"],0,"«dagegenhalten» = replicar."),
 it("(21)",["von","mit","gegen","zu"],0,"«sich von etwas unterscheiden»."),
 it("(22)",["wird","hat","ist","darf"],0,"Futuro: «wird sich zeigen».")]}]}

tc1_hoeren={"id":"telc-c1-hoeren-1","examen":"telc","nivel":"C1","modulo":"hoeren","titulo":"Modellsatz 1","minutos":40,"teile":[
{"titulo":"Teil 1 · Globalverstehen","consigna":"Sie hören acht Personen, die über ihr erstes Semester sprechen. Welche Aussage a–j passt zu welcher Person 1–8? Zwei Aussagen passen nicht. Sie hören die Texte einmal.","texto":"""a  Ich hatte mir das Studium theoretischer vorgestellt.
b  Die Wohnungssuche hat mich mehr Kraft gekostet als das Studium.
c  Ich habe zu spät gemerkt, wie wichtig Lerngruppen sind.
d  Ohne meinen Nebenjob könnte ich nicht studieren.
e  Ich habe mein Fach schon nach wenigen Wochen gewechselt.
f  Die Größe der Universität hat mich anfangs überfordert.
g  Mir fehlt der persönliche Kontakt zu den Dozenten.
h  Ich bin froh, vorher eine Ausbildung gemacht zu haben.
i  Ich studiere nur, weil meine Eltern es wollten.
j  Ich habe gelernt, mir meine Zeit selbst einzuteilen.""",
 "items":[
 it("Person 1",J10,5,"Se perdió los primeros días; 40.000 estudiantes.",audio=A("tc1h1-1",1,[["F1","Am ersten Tag habe ich den Hörsaal nicht gefunden, am zweiten bin ich im falschen Gebäude gelandet. Bei vierzigtausend Studierenden fühlt man sich am Anfang wirklich verloren. Ich stand mit meinem Lageplan im Regen, und drei Leute haben mir drei verschiedene Wege erklärt. Heute lache ich darüber, damals hätte ich am liebsten den nächsten Zug nach Hause genommen."]])),
 it("Person 2",J10,1,"Tres meses en el sofá de un amigo.",audio=A("tc1h1-2",1,[["M1","Drei Monate habe ich auf dem Sofa eines Freundes geschlafen, bis ich endlich ein WG-Zimmer gefunden hatte. Dagegen waren die Klausuren fast ein Spaziergang. Ich habe bestimmt siebzig Mails geschrieben und mich in fremden Küchen vorgestellt wie bei einem Bewerbungsgespräch. Abends war ich so erledigt, dass ich über meinen Büchern eingeschlafen bin."]])),
 it("Person 3",J10,2,"Se unió a un grupo de estudio demasiado tarde.",audio=A("tc1h1-3",1,[["F2","Ich habe das ganze Semester allein gelernt und mich gewundert, warum die anderen so viel besser vorbereitet waren. Erst kurz vor den Prüfungen habe ich mich einer Gruppe angeschlossen. Das mache ich nie wieder so. In zwei Nachmittagen habe ich dort mehr verstanden als in den drei Monaten davor, einfach weil jemand die richtigen Fragen gestellt hat. Fürs nächste Semester haben wir uns schon verabredet."]])),
 it("Person 4",J10,7,"Ya era electricista y ahora estudia ingeniería.",audio=A("tc1h1-4",1,[["M2","Ich war vier Jahre Elektriker, bevor ich mit dem Ingenieurstudium angefangen habe. Viele Dinge, die meine Kommilitonen nur aus Büchern kennen, habe ich schon in der Hand gehabt. Das hilft enorm. Wenn der Professor von Spannung und Widerstand spricht, sehe ich sofort einen Schaltkasten vor mir. Dafür musste ich mir die höhere Mathematik mühsam wieder aneignen, das gebe ich gern zu."]])),
 it("Person 5",J10,0,"Esperaba teoría y hay mucha práctica.",audio=A("tc1h1-5",1,[["F1","Ich dachte, Psychologie besteht vor allem aus Büchern und Theorien. Stattdessen machen wir ständig Experimente, werten Daten aus und führen Interviews. Damit hatte ich ehrlich gesagt nicht gerechnet. Letzte Woche saß ich zum Beispiel vier Stunden im Labor und habe gemessen, wie schnell Leute auf einen Ton reagieren. Mir gefällt das sogar besser, ich musste mich nur erst umstellen."]])),
 it("Person 6",J10,6,"Vorlesungen con 600 personas: ve al profesor solo de lejos y en las tutorías apenas consigue turno.",audio=A("tc1h1-6",1,[["M3","In meinen Vorlesungen sitzen sechshundert Leute. Den Professor sehe ich nur von weitem, und in den Sprechstunden ist es so voll, dass man kaum drankommt. In der Schule war das ganz anders. Da wusste jeder Lehrer, dass ich nervös werde, wenn ich an die Tafel muss. Hier könnte ich vier Wochen lang fehlen, und es würde vermutlich keinem einzigen Lehrenden auffallen."]])),
 it("Person 7",J10,4,"De Derecho a Historia tras tres semanas.",audio=A("tc1h1-7",1,[["F2","Eigentlich habe ich mit Jura angefangen. Aber nach drei Wochen wusste ich, dass das nichts für mich ist, und bin zu Geschichte gewechselt. Die beste Entscheidung bisher. Meine Mitbewohnerin meinte, ich solle mir wenigstens ein Semester Zeit geben. Aber wenn man schon beim Einband des Gesetzbuchs müde wird, braucht man eigentlich keine weitere Bedenkzeit."]])),
 it("Person 8",J10,9,"Nadie le dice cuándo estudiar; aprendió a organizarse.",audio=A("tc1h1-8",1,[["M1","In der Schule hat mir immer jemand gesagt, wann ich was lernen muss. An der Uni ist das niemandem wichtig. Das war hart, aber inzwischen habe ich einen festen Wochenplan und komme gut zurecht. Montags und donnerstags sitze ich an den Übungen, der Freitagnachmittag ist frei, daran halte ich mich eisern. Am Anfang habe ich dagegen oft erst um Mitternacht mit einer Aufgabe begonnen."]]))]},
{"titulo":"Teil 2 · Detailverstehen","consigna":"Sie hören ein Interview. Wählen Sie bei den Aufgaben 9–18 die richtige Lösung a, b oder c. Sie hören das Interview einmal.",
 "audio":A("tc1h2",1,[["M1","Willkommen bei „Campus Radio“. Mein Gast ist heute Professorin Dr. Ruth Albers, Meeresbiologin an der Universität Kiel. Sie ist gerade von einer zweimonatigen Expedition in die Arktis zurückgekehrt. Frau Albers, was haben Sie dort untersucht?"],["F1","Wir haben uns angesehen, wie sich das schmelzende Meereis auf das Plankton auswirkt. Plankton ist die Grundlage der gesamten Nahrungskette im Meer. Wenn sich dort etwas verändert, hat das Folgen bis hin zu Fischen, Robben und Eisbären."],["M1","Plankton klingt für viele Hörerinnen und Hörer erst einmal unspektakulär. Warum gerade Plankton?"],["F1","Weil es so etwas wie ein Frühwarnsystem ist. Die winzigen Algen und Krebstiere reagieren sehr schnell auf Veränderungen bei Temperatur, Licht und Salzgehalt. Bei großen Tieren sieht man Veränderungen oft erst nach Jahren, beim Plankton schon nach wenigen Wochen. Außerdem bindet es enorme Mengen Kohlendioxid, spielt also auch für das Klima selbst eine wichtige Rolle."],["M1","Und, verändert sich etwas?"],["F1","Ja, und zwar schneller, als wir erwartet hatten. Weil das Eis früher im Jahr verschwindet, beginnt die Planktonblüte früher. Das klingt zunächst nicht dramatisch. Das Problem ist, dass viele Tiere ihren Rhythmus nicht so schnell anpassen. Die Jungtiere schlüpfen dann zu einem Zeitpunkt, an dem die Nahrung schon wieder knapp ist. Man kann sich das wie eine Verabredung vorstellen, zu der alle seit Tausenden von Jahren pünktlich erscheinen. Und nun kommt das Essen auf einmal drei Wochen vor den Gästen auf den Tisch."],["M1","Wie muss man sich so eine Expedition vorstellen?"],["F1","Wir waren mit vierzig Forschenden aus sieben Ländern auf einem Forschungsschiff. Man arbeitet in Schichten, oft auch nachts, denn im Sommer ist es dort ja ohnehin rund um die Uhr hell. Das Schwierigste ist eigentlich nicht die Kälte, sondern dass man so lange auf engem Raum zusammenlebt. Man teilt sich eine Kabine, die kaum größer ist als ein Abstellraum, und nach fünf Wochen weiß man genau, wer beim Frühstück wie laut kaut. Da braucht es viel Humor. Bei uns gab es sonntags einen Filmabend, und der war wichtiger für die Stimmung als jede Dienstbesprechung."],["M1","Und wie hält man über zwei Monate den Kontakt nach Hause?"],["F1","Das ist heute viel einfacher als früher. Wir hatten eine Satellitenverbindung, allerdings sehr langsam und teuer, deshalb gab es für jeden nur ein paar Minuten am Tag. Für Videotelefonate reicht das nicht, aber kurze Nachrichten an die Familie gingen. Viele Kolleginnen und Kollegen haben das sogar genossen, endlich einmal nicht ständig erreichbar zu sein."],["M1","Gab es gefährliche Momente?"],["F1","Einmal ist ein Sturm aufgezogen, als ein Team gerade auf dem Eis Proben nahm. Wir mussten die Arbeit abbrechen und alle schnell zurück aufs Schiff holen. Passiert ist zum Glück nichts. Eisbären haben wir übrigens oft gesehen, aber immer aus sicherer Entfernung. Einer hat sich allerdings mehrere Stunden lang sehr für unsere Messgeräte interessiert und eines davon als Kissen benutzt. Das Gerät hat danach übrigens tadellos weiter funktioniert."],["M1","Was passiert jetzt mit den Proben?"],["F1","Die werden in den nächsten Monaten in Kiel und bei unseren Partnern ausgewertet. Erste Ergebnisse erwarten wir im Frühjahr. Alle Daten werden anschließend öffentlich zugänglich gemacht, damit auch andere Forschungsgruppen damit arbeiten können."],["M1","Wie viele Proben kommen bei so einer Fahrt eigentlich zusammen?"],["F1","Mehrere Tausend. Wasserproben aus verschiedenen Tiefen, Eiskerne, Sedimente vom Meeresboden. Alles muss sofort beschriftet und gekühlt werden, ein Teil sogar bei minus achtzig Grad. Wenn da etwas verwechselt wird, ist die Arbeit von Wochen verloren. Deshalb ist die Dokumentation an Bord fast so wichtig wie die eigentliche Forschung."],["M1","Sie unterrichten auch. Wie bringen Sie Ihre Forschung in die Lehre?"],["F1","Zwei meiner Masterstudierenden waren an Bord. Für sie war das eine unglaubliche Erfahrung. Außerdem biete ich im nächsten Semester ein Seminar an, in dem die Studierenden mit unseren echten Daten arbeiten. Die eine hatte vorher noch nie ein Schiff betreten und war die ersten vier Tage furchtbar seekrank. Am fünften stand sie an Deck, hat eine Wasserprobe gezogen und gesagt, sie wolle nie wieder etwas anderes machen."],["M1","Was wünschen Sie sich von der Politik?"],["F1","Langfristige Finanzierung. Klimaforschung braucht Messreihen über Jahrzehnte. Wenn Projekte nur für drei Jahre bewilligt werden, verlieren wir genau die Kontinuität, die wir brauchen. Das ist, als würde man einem Arzt erlauben, drei Jahre lang Fieber zu messen, und ihm dann genau in dem Augenblick das Thermometer wegnehmen, in dem sich etwas tut. Viele meiner jungen Kolleginnen hangeln sich außerdem von einem befristeten Vertrag zum nächsten, und einige der besten haben wir so schon verloren."],["M1","Werden Sie wieder in die Arktis fahren?"],["F1","Ich hoffe es. Die nächste Expedition ist für in zwei Jahren geplant, aber noch nicht finanziert. Meine Familie hofft vermutlich ein bisschen weniger. Mein Sohn hat mich bei der Rückkehr am Kai mit einem Schild empfangen, auf dem stand: „Dich kenne ich doch.“"]],"Interview"),
 "items":[
 it("Frau Albers hat in der Arktis untersucht, …",["wie sich Eisbären im Sommer an der Küste ernähren.","wie das Meereis das Plankton beeinflusst.","wie schnell das Wasser wärmer wird."],1,"Hielo marino → plancton."),
 it("Die Veränderungen sind …",["langsamer als erwartet.","schneller als erwartet.","bisher kaum messbar."],1,"«schneller, als wir erwartet hatten»."),
 it("Das Problem für viele Tiere ist, dass …",["es im Frühjahr und Sommer viel weniger Plankton gibt.","sie ihren Rhythmus nicht schnell genug anpassen.","sie in kälteres Wasser ziehen."],1,"Las crías nacen cuando ya escasea la comida."),
 it("An Bord waren Forschende aus …",["vierzig Ländern.","sieben Ländern.","drei Ländern."],1,"Cuarenta personas de siete países."),
 it("Am schwierigsten fand Frau Albers …",["die große Kälte an Deck.","die Nachtschichten.","das enge Zusammenleben."],2,"«nicht die Kälte, sondern…»."),
 it("Während des Sturms …",["wurde ein Teammitglied bei der Arbeit schwer verletzt.","musste die Arbeit auf dem Eis abgebrochen werden.","kam ein Eisbär sehr nahe."],1,"Volvieron todos al barco; nadie herido."),
 it("Erste Ergebnisse erwartet man …",["im Frühjahr.","in zwei Jahren.","nächste Woche."],0,"En primavera."),
 it("Die Daten …",["bleiben im Institut in Kiel.","werden veröffentlicht.","werden verkauft."],1,"«öffentlich zugänglich»."),
 it("Im nächsten Semester …",["fährt sie mit einem neuen Team wieder in die Arktis.","arbeiten Studierende mit den Expeditionsdaten.","gibt sie keine Seminare."],1,"Seminario con datos reales."),
 it("Von der Politik wünscht sie sich vor allem …",["mehr Forschungsschiffe.","eine langfristige Finanzierung.","deutlich strengere Klimagesetze."],1,"Series de mediciones durante décadas.")]},
{"titulo":"Teil 3 · Informationstransfer","consigna":"Sie hören einen Vortrag. Ergänzen Sie die Notizen 19–28 mit Stichworten. Sie hören den Vortrag einmal.",
 "audio":A("tc1h3",1,[["M2","Meine Damen und Herren, in meinem Vortrag geht es um das Thema Lernen im Schlaf – und zwar nicht im Sinne von Kopfhörern unter dem Kopfkissen, sondern darum, was im Gehirn passiert, während wir schlafen."],["M2","Lassen Sie mich mit einer Frage beginnen: Wie viele von Ihnen haben in der letzten Prüfungsphase weniger als sechs Stunden pro Nacht geschlafen? Ich sehe, das sind einige. Das ist kein Vorwurf, im Gegenteil. Umfragen zeigen, dass ein großer Teil der Studierenden in Prüfungszeiten deutlich zu wenig schläft. Genau deshalb lohnt es sich, einmal genauer hinzusehen. Mir selbst ging es im Studium übrigens genauso. Ich habe damals mit Stolz erzählt, dass ich vor der Statistikprüfung nur drei Stunden im Bett war. Durchgefallen bin ich trotzdem, und heute weiß ich wenigstens, warum."],["M2","Lange glaubte man, Schlaf sei vor allem eine Phase der Erholung für den Körper. Heute wissen wir, dass das Gehirn nachts sehr aktiv ist. Besonders wichtig ist dabei der Tiefschlaf. In dieser Phase werden Informationen, die wir tagsüber aufgenommen haben, vom Hippocampus in die Großhirnrinde übertragen, also gewissermaßen vom Kurzzeit- ins Langzeitgedächtnis."],["M2","Man kann sich diesen Vorgang ein wenig wie das nächtliche Aufräumen in einer Bibliothek vorstellen. Tagsüber werden die Bücher, also die neuen Informationen, zunächst irgendwo abgelegt. Nachts werden sie sortiert, mit dem verknüpft, was schon da ist, und an den richtigen Platz gestellt. Unwichtiges wird dabei übrigens auch aussortiert. Vergessen ist also nicht nur ein Fehler des Gehirns, sondern zum Teil durchaus gewollt. Der Bibliothekar arbeitet allerdings nur, wenn das Licht aus ist und keine Besucher mehr durch die Gänge laufen. Wer ihm die Schicht verkürzt, der findet am nächsten Morgen Bücherstapel auf dem Fußboden vor und wundert sich, dass er nichts wiederfindet."],["M2","In einem bekannten Experiment lernten Versuchspersonen am Abend Wortpaare. Die eine Hälfte schlief danach acht Stunden, die andere blieb wach. Am nächsten Morgen konnte die Schlafgruppe sich an etwa zwanzig Prozent mehr Wortpaare erinnern. Spannend ist, dass der Unterschied nach einigen Tagen nicht kleiner, sondern eher größer wurde. Was im Schlaf gefestigt wurde, bleibt also auch langfristig besser erhalten."],["M2","Interessant ist auch die Rolle des Traumschlafs, auch REM-Schlaf genannt. Er scheint weniger für Fakten als für Bewegungsabläufe und für das Verarbeiten von Gefühlen wichtig zu sein. Musiker, die abends ein neues Stück üben, spielen es nach einer Nacht oft fehlerfreier. Eine Geigerin hat mir erzählt, dass sie schwierige Stellen inzwischen absichtlich über Nacht liegen lässt. Am Abend verhaspelt sie sich noch bei jedem dritten Versuch, und am nächsten Morgen, sagt sie, wissen die Finger plötzlich von allein, wohin sie müssen."],["M2","Was folgt daraus für Studierende? Erstens: Wer die Nacht vor der Prüfung durchlernt, schadet sich eher. Zweitens: Es lohnt sich, schwierigen Stoff am Abend zu wiederholen, kurz vor dem Schlafengehen. Drittens: Auch ein Mittagsschlaf von etwa sechzig bis neunzig Minuten kann die Gedächtnisleistung verbessern, wenn er eine Tiefschlafphase enthält. Ich weiß, dass diese Ratschläge schlicht klingen, und niemand verdient damit Geld. Aber stellen Sie sich vor, ein Unternehmen würde eine Pille verkaufen, die kostenlos ist, die gut schmeckt, die nachweislich das Gedächtnis verbessert und nebenbei auch noch die Laune. Man würde uns die Türen einrennen."],["M2","Ein Wort noch zu Bildschirmen: Das bläuliche Licht von Smartphones und Laptops verzögert die Ausschüttung des Schlafhormons Melatonin. Wer bis Mitternacht am Laptop sitzt und dann sofort ins Bett geht, braucht oft länger zum Einschlafen. Hier hilft es schon, das Gerät eine halbe Stunde vorher wegzulegen oder wenigstens den Nachtmodus einzuschalten. Ähnliches gilt für Kaffee und Energydrinks am späten Nachmittag, deren Wirkung viele deutlich unterschätzen. Meine eigenen Studierenden haben das einmal zwei Wochen lang ausprobiert und Tagebuch geführt. Die erste Hälfte des Versuchs bestand vor allem aus Klagen. In der zweiten schrieb einer, er habe zum ersten Mal seit dem Abitur vor dem Wecker die Augen geöffnet und sei darüber richtig erschrocken."],["M2","Zum Schluss eine Warnung: Alkohol unterdrückt den REM-Schlaf. Die Party nach dem Lernen ist also keine gute Idee. Ich danke Ihnen für Ihre Aufmerksamkeit und freue mich jetzt auf Ihre Fragen."]],"Vortrag"),
 "items":[
 campo("Früher galt Schlaf vor allem als Erholung für den …",["Körper","den Körper"]),
 campo("Wichtigste Schlafphase für Fakten:",["Tiefschlaf","der Tiefschlaf"]),
 campo("Informationen wandern vom Hippocampus in die …",["Großhirnrinde","die Großhirnrinde"]),
 campo("Experiment: Versuchspersonen lernten abends …",["Wortpaare"]),
 campo("Ergebnis der Schlafgruppe: … Prozent mehr",["20","zwanzig","20 %"]),
 campo("REM-Schlaf ist wichtig für Bewegungsabläufe und …",["Gefühle","das Verarbeiten von Gefühlen","Emotionen"]),
 campo("Beispielgruppe für Bewegungsabläufe:",["Musiker"]),
 campo("Schwierigen Stoff wiederholen: am …",["Abend","Abend vor dem Schlafen"]),
 campo("Mittagsschlaf: … bis … Minuten",["60 bis 90","60-90","60–90","sechzig bis neunzig"]),
 campo("Alkohol unterdrückt den …",["REM-Schlaf","Traumschlaf"])]}]}

REV_C1T=["Introducción con el tema y tu tesis","Las dos citas comentadas y tu posición argumentada","Ejemplos concretos; contraargumento y réplica","Conectores C1 y nominalizaciones naturales","Conclusión clara","Unas 350 palabras"]
tc1_schreiben=[
{"id":"telc-c1-schreiben-1","examen":"telc","nivel":"C1","modulo":"schreiben","titulo":"Thema 1","minutos":70,"teile":[
{"titulo":"Thema 1 · Studiengebühren","consigna":"Schreiben Sie eine Erörterung zum Thema „Sollten Hochschulen Studiengebühren erheben?“. Gehen Sie auf beide Aussagen ein und begründen Sie Ihre eigene Position. Schreiben Sie circa 350 Wörter.","texto":"„Wer von einem Studium profitiert, sollte sich auch an den Kosten beteiligen. Gebühren verbessern die Qualität der Lehre.“\n\n„Bildung ist ein Grundrecht. Studiengebühren schrecken gerade Kinder aus Nichtakademikerfamilien ab.“","escribir":{"puntos":["Einleitung ins Thema","Auseinandersetzung mit beiden Aussagen","Eigene Position mit Begründung und Beispielen","Schluss"],"palabras":[320,400],"modelo":"Die Frage, ob Studierende für ihr Studium bezahlen sollten, wird in Deutschland seit Jahrzehnten kontrovers diskutiert. Nachdem mehrere Bundesländer allgemeine Studiengebühren eingeführt und wenige Jahre später wieder abgeschafft haben, ist die Debatte keineswegs abgeschlossen.\n\nBefürworter argumentieren, dass Akademikerinnen und Akademiker im Laufe ihres Berufslebens deutlich mehr verdienen als Menschen ohne Hochschulabschluss. Es sei daher gerecht, wenn sie einen Teil der Kosten selbst trügen, anstatt diese vollständig der Allgemeinheit aufzubürden. Zudem könnten die Einnahmen gezielt in bessere Betreuung, modernere Bibliotheken oder zusätzliche Tutorien fließen.\n\nDem steht jedoch das Argument gegenüber, dass Bildung kein Privileg sein dürfe. Untersuchungen zeigen, dass Jugendliche aus Familien ohne akademischen Hintergrund ohnehin seltener ein Studium aufnehmen. Schon geringe Gebühren können für sie eine zusätzliche Hürde darstellen, zumal die Kosten sofort anfallen, während der finanzielle Nutzen eines Studiums erst Jahre später sichtbar wird.\n\nMeiner Ansicht nach wiegt dieses zweite Argument schwerer. Ein Bildungssystem, das Talente aus finanziellen Gründen verliert, schadet nicht nur den Betroffenen, sondern der gesamten Gesellschaft, die auf gut ausgebildete Fachkräfte angewiesen ist. Gleichwohl halte ich die Forderung nach einer besseren Ausstattung der Hochschulen für berechtigt. Eine mögliche Lösung wären nachgelagerte Gebühren, wie es sie etwa in Australien gibt: Absolventen zahlen erst dann einen Beitrag, wenn ihr Einkommen eine bestimmte Grenze überschreitet. So würde niemand vom Studium abgehalten, und dennoch beteiligten sich diejenigen an den Kosten, die tatsächlich davon profitieren.\n\nEin Blick ins Ausland bestätigt diese Einschätzung. In England sind die Gebühren in den letzten zwanzig Jahren auf über 9.000 Pfund pro Jahr gestiegen, und viele Absolventen beginnen ihr Berufsleben mit Schulden von mehr als 40.000 Pfund. Zwar ist die Zahl der Studierenden insgesamt nicht gesunken, doch junge Menschen aus ärmeren Familien entscheiden sich häufiger für kürzere oder vermeintlich sichere Studiengänge. Wer dagegen behauptet, Gebühren würden Studierende dazu motivieren, ihr Studium zügiger abzuschließen, übersieht, dass viele gerade wegen der Kosten nebenbei arbeiten müssen und dadurch eher länger studieren.\n\nZusammenfassend lässt sich sagen, dass allgemeine Studiengebühren mehr Probleme schaffen als lösen. Statt den Zugang zu erschweren, sollte die Politik nach Modellen suchen, die Chancengleichheit und eine solide Finanzierung der Hochschulen miteinander verbinden.","revision":REV_C1T}}]},
{"id":"telc-c1-schreiben-2","examen":"telc","nivel":"C1","modulo":"schreiben","titulo":"Thema 2","minutos":70,"teile":[
{"titulo":"Thema 2 · Auslandssemester","consigna":"Schreiben Sie eine Erörterung zum Thema „Sollte ein Auslandssemester für alle Studierenden verpflichtend sein?“. Gehen Sie auf beide Aussagen ein und begründen Sie Ihre eigene Position. Schreiben Sie circa 350 Wörter.","texto":"„Ein Semester im Ausland erweitert den Horizont wie keine andere Erfahrung im Studium. Es sollte selbstverständlich sein.“\n\n„Nicht jeder kann es sich leisten, ins Ausland zu gehen. Eine Pflicht würde soziale Unterschiede verstärken.“","escribir":{"puntos":["Einleitung ins Thema","Auseinandersetzung mit beiden Aussagen","Eigene Position mit Begründung und Beispielen","Schluss"],"palabras":[320,400],"modelo":"Ein Semester in Madrid, Lyon oder Toronto gehört für viele Studierende heute fast schon zum Lebenslauf dazu. Dennoch geht nur etwa ein Drittel der deutschen Studierenden während des Studiums ins Ausland. Sollte man diese Erfahrung deshalb zur Pflicht machen?\n\nFür eine Verpflichtung spricht zunächst, dass ein Auslandsaufenthalt Kompetenzen vermittelt, die sich im Hörsaal kaum erwerben lassen: Man lernt eine Fremdsprache im Alltag, muss sich in einem unbekannten System zurechtfinden und begegnet anderen Sichtweisen auf das eigene Fach. Arbeitgeber schätzen genau diese Eigenständigkeit und interkulturelle Erfahrung.\n\nAllerdings darf man die finanziellen und persönlichen Hürden nicht unterschätzen. Trotz Förderprogrammen wie Erasmus reichen die Stipendien in teuren Städten oft nicht aus. Wer neben dem Studium arbeiten muss, verliert für ein halbes Jahr seinen Job; wer Kinder hat oder Angehörige pflegt, kann häufig gar nicht weg. Eine Pflicht würde diese Gruppen benachteiligen oder sogar vom Studium abhalten.\n\nIch halte eine generelle Verpflichtung deshalb für den falschen Weg, wohl aber eine deutlich stärkere Förderung. Die Hochschulen sollten Auslandsaufenthalte so in die Studienpläne einbauen, dass keine Zeit verloren geht, und die Anerkennung von Leistungen vereinfachen. Darüber hinaus wäre es sinnvoll, die Stipendien an die Lebenshaltungskosten im Gastland anzupassen. Für diejenigen, die nicht reisen können, könnten internationale Projekte an der Heimatuniversität oder virtuelle Austauschprogramme eine Alternative bieten.\n\nEin Beispiel aus meinem eigenen Umfeld zeigt, wie unterschiedlich die Voraussetzungen sind. Eine Kommilitonin konnte dank eines Stipendiums ein Semester in Kopenhagen verbringen und kam mit guten Dänischkenntnissen und vielen neuen Kontakten zurück. Ein Freund hingegen musste seinen Plan aufgeben, weil er seine kranke Mutter nicht allein lassen wollte. Hätte es eine Pflicht gegeben, hätte er im schlimmsten Fall sein Studium abbrechen müssen. Gerade solche Fälle machen deutlich, dass Mobilität gefördert, aber nicht erzwungen werden sollte, zumal sich internationale Erfahrungen auch auf anderen Wegen sammeln lassen, etwa durch ein Praktikum im Ausland nach dem Abschluss.\n\nAbschließend lässt sich festhalten, dass der Wert eines Auslandssemesters unbestritten ist. Ziel sollte jedoch nicht sein, Studierende zu verpflichten, sondern allen die gleiche Chance zu geben, diese Erfahrung zu machen.","revision":REV_C1T}}]}]

TELC_RESTO=[ta1_hoeren,ta1_lesen,ta1_schreiben,ta2_hoeren,ta2_lesen,ta2_schreiben,tb2_lesen,tb2_sprach,tb2_hoeren]+tb2_schreiben+[tc1_lesen,tc1_sprach,tc1_hoeren]+tc1_schreiben
