import json
R,F="richtig","falsch"
def rf(p,c): return {"p":p,"o":["Richtig","Falsch"],"c":0 if c==R else 1}
examenes=[
 {"id":"telc","nombre":"telc Deutsch","niveles":{"B1":{"info":"Parte escrita · 150 min","minutos":150,"partes":[
   {"id":"lesen","nombre":"Lesen","sub":"Leseverstehen · 3 partes"},
   {"id":"sprach","nombre":"Sprachbausteine","sub":"Gramática y vocabulario · 2 partes"},
   {"id":"hoeren","nombre":"Hören","sub":"Hörverstehen · 3 partes"},
   {"id":"schreiben","nombre":"Schreiben","sub":"Un correo · con respuesta modelo"}]}}},
 {"id":"goethe","nombre":"Goethe-Zertifikat","niveles":{}},
 {"id":"osd","nombre":"ÖSD","niveles":{}}]
ej=[]
def E(id,parte,titulo,consigna,**k):
    d={"id":"telc-b1-"+id,"examen":"telc","nivel":"B1","parte":parte,"titulo":titulo,"consigna":consigna}; d.update(k); ej.append(d)

E("lesen-1","lesen","Teil 1 · Überschriften",
 "Lesen Sie die fünf Texte. Welche Überschrift passt zu welchem Text?",
 texto="""1  Ab dem 1. März fahren die Busse der Linie 12 am Wochenende nur noch alle 30 Minuten. Grund sind die hohen Kosten und die geringe Zahl der Fahrgäste an Samstagen und Sonntagen. Die Stadt will im Herbst prüfen, ob sich die Situation verbessert hat.

2  Immer mehr junge Menschen in Deutschland kochen wieder selbst. Eine Umfrage zeigt: Fast die Hälfte der 18- bis 29-Jährigen bereitet mindestens viermal pro Woche ein warmes Essen zu. Als Gründe nennen sie vor allem Geld sparen und gesünder leben.

3  Die Stadtbibliothek bleibt wegen Renovierungsarbeiten vom 10. bis 24. Juli geschlossen. Ausgeliehene Bücher können in dieser Zeit in den Rückgabekasten neben dem Haupteingang geworfen werden. Mahngebühren fallen in diesen zwei Wochen nicht an.

4  Wer im Sommer Rad fährt, sollte genug trinken und die Mittagshitze meiden. Ärzte raten außerdem, auch bei kurzen Strecken einen Helm zu tragen. Die meisten Unfälle passieren nämlich nicht auf langen Touren, sondern im Stadtverkehr.

5  Die Firma Kramer sucht dringend Auszubildende. Obwohl das Unternehmen gute Bezahlung und flexible Arbeitszeiten anbietet, sind in diesem Jahr noch zwölf Stellen frei. Viele Schulabgänger wollen lieber studieren, sagt der Geschäftsführer.""",
 preguntas=[
  {"p":"Text 1","o":["Neue Buslinie in der Innenstadt","Weniger Busse am Wochenende","Busfahren wird teurer"],"c":1},
  {"p":"Text 2","o":["Junge Leute stehen wieder am Herd","Restaurants haben weniger Gäste","Studenten essen lieber in der Mensa"],"c":0},
  {"p":"Text 3","o":["Bibliothek bekommt einen neuen Eingang","Höhere Gebühren für verspätete Bücher","Bibliothek macht zwei Wochen Pause"],"c":2},
  {"p":"Text 4","o":["Radwege in der Stadt werden ausgebaut","Sicher und gesund Rad fahren im Sommer","Ärzte fahren lieber mit dem Rad"],"c":1},
  {"p":"Text 5","o":["Betrieb findet nicht genug Lehrlinge","Firma Kramer muss Mitarbeiter entlassen","Mehr Studienplätze in der Region"],"c":0}])

E("lesen-2","lesen","Teil 2 · Erfahrungsbericht",
 "Lesen Sie den Text und lösen Sie die Aufgaben. Welche Antwort ist richtig?",
 texto="""Mein Jahr als Au-pair in Hamburg

Als ich vor einem Jahr nach Hamburg kam, konnte ich zwar etwas Deutsch, aber im Alltag habe ich am Anfang kaum etwas verstanden. Die Familie Brandt, bei der ich gewohnt habe, hat zwei Kinder: Lena ist sechs und Max ist neun Jahre alt. Meine Aufgabe war es, die Kinder morgens zur Schule zu bringen, nachmittags mit ihnen Hausaufgaben zu machen und manchmal abends zu babysitten, wenn die Eltern ausgingen.

Die ersten Wochen waren schwierig. Ich hatte oft Heimweh und habe jeden Abend mit meiner Mutter in Valencia telefoniert. Besonders das Wetter war für mich ungewohnt: Es hat viel geregnet und im Winter wurde es schon um vier Uhr dunkel. Geholfen hat mir ein Sprachkurs an der Volkshochschule. Dort habe ich zweimal pro Woche Deutsch gelernt und andere Au-pairs kennengelernt. Mit zwei von ihnen bin ich bis heute befreundet.

Mit den Kindern habe ich am meisten gelernt. Max hat mich immer korrigiert, wenn ich einen Artikel falsch benutzt habe, und Lena wollte jeden Abend, dass ich ihr eine Geschichte vorlese. So habe ich viele neue Wörter gelernt, ohne es zu merken.

Natürlich gab es auch Probleme. Einmal habe ich vergessen, Lena vom Schwimmkurs abzuholen. Frau Brandt war zuerst sehr wütend, aber am Abend haben wir in Ruhe darüber gesprochen. Danach haben wir einen Wochenplan an den Kühlschrank gehängt, und so etwas ist nie wieder passiert.

Heute studiere ich in Valencia Germanistik. Ohne mein Jahr in Hamburg hätte ich diesen Weg wahrscheinlich nicht gewählt.""",
 preguntas=[
  {"p":"Am Anfang ihres Au-pair-Jahres …","o":["hat die Autorin im Alltag wenig verstanden.","konnte sie noch gar kein Deutsch.","hat sie bei zwei Familien gewohnt."],"c":0},
  {"p":"Zu ihren Aufgaben gehörte es, …","o":["für die ganze Familie zu kochen.","den Kindern bei den Hausaufgaben zu helfen.","jeden Abend zu babysitten."],"c":1},
  {"p":"In der Volkshochschule …","o":["hat sie Freundschaften geschlossen.","hat sie selbst Spanisch unterrichtet.","hatte sie jeden Tag Unterricht."],"c":0},
  {"p":"Nachdem sie Lena vergessen hatte, …","o":["musste sie die Familie verlassen.","hat die Familie einen Wochenplan gemacht.","hat Frau Brandt nicht mehr mit ihr gesprochen."],"c":1},
  {"p":"Was sagt die Autorin über ihr Studium?","o":["Sie studiert jetzt in Hamburg.","Das Au-pair-Jahr hat ihre Studienwahl beeinflusst.","Nach dem Studium möchte sie wieder Au-pair werden."],"c":1}])

E("lesen-3","lesen","Teil 3 · Anzeigen",
 "Lesen Sie die Situationen und die Anzeigen. Welche Anzeige passt zu welcher Situation?",
 texto="""A  Gitarrenunterricht für Anfänger und Fortgeschrittene, auch online. Die erste Stunde ist kostenlos.

B  Sprachcafé jeden Donnerstag ab 19 Uhr im Café Mondo: Deutsch sprechen mit Muttersprachlern. Ohne Anmeldung, Eintritt frei.

C  Möbliertes Zimmer in WG, 14 m², ab sofort frei, 390 € warm, nur für Nichtraucher. Fünf Minuten zur Uni.

D  Fahrradwerkstatt: Reparatur und Verkauf gebrauchter Räder. Mo–Fr 10–18 Uhr, Sa 10–14 Uhr. Kleine Reparaturen sofort.

E  Babysitter gesucht! Für unsere Tochter (4) suchen wir eine zuverlässige Person für zwei Abende pro Woche. Gute Bezahlung.

F  2-Zimmer-Wohnung mit Balkon, 68 m², 820 € kalt, frei ab 1. Mai. Haustiere erlaubt.""",
 preguntas=[
  {"p":"Sie möchten Ihr Deutsch verbessern, haben aber wenig Geld.","o":["A","B","E"],"c":1},
  {"p":"Ihr Fahrrad ist kaputt und Sie brauchen es morgen.","o":["C","D","F"],"c":1},
  {"p":"Sie suchen ein günstiges Zimmer in der Nähe der Universität.","o":["B","C","F"],"c":1},
  {"p":"Sie möchten neben dem Studium abends etwas Geld verdienen.","o":["A","D","E"],"c":2},
  {"p":"Sie ziehen mit Ihrem Partner und Ihrem Hund in die Stadt.","o":["C","E","F"],"c":2}])

E("sprach-1","sprach","Teil 1 · E-Mail",
 "Lesen Sie die E-Mail. Welches Wort passt in die Lücke?",
 texto="""Liebe Frau Weber,

vielen Dank für Ihre E-Mail. Leider kann ich am Montag nicht (1) ___ Besprechung kommen, (2) ___ ich an diesem Tag einen Arzttermin habe. Könnten wir das Treffen vielleicht (3) ___ Mittwoch verschieben? Ich habe den ganzen Tag Zeit, am liebsten wäre mir aber der Vormittag.

Die Unterlagen, (4) ___ Sie mir geschickt haben, habe ich schon gelesen. Ich finde die Ideen sehr interessant und freue mich (5) ___, mit Ihnen darüber zu sprechen. Bitte geben Sie mir Bescheid, (6) ___ der neue Termin für Sie passt.

Mit freundlichen Grüßen
Daniel Ortega""",
 preguntas=[
  {"p":"(1)","o":["zur","zum","in"],"c":0},
  {"p":"(2)","o":["denn","weil","deshalb"],"c":1},
  {"p":"(3)","o":["am","auf","für"],"c":1},
  {"p":"(4)","o":["die","denen","deren"],"c":0},
  {"p":"(5)","o":["darauf","davon","daran"],"c":0},
  {"p":"(6)","o":["dass","ob","wenn"],"c":1}])

E("sprach-2","sprach","Teil 2 · Brief an einen Freund",
 "Lesen Sie den Text. Welches Wort passt in die Lücke?",
 texto="""Hallo Jonas,

endlich habe ich Zeit, dir zu schreiben! Seit zwei Wochen wohne ich jetzt in Leipzig. Die Wohnung ist kleiner (1) ___ meine alte, aber sie liegt sehr zentral. Zur Arbeit brauche ich nur zehn Minuten (2) ___ Fuß.

Am Anfang war alles ein bisschen chaotisch, (3) ___ die Möbel erst drei Tage später gekommen sind. Meine Nachbarn sind sehr nett: Gestern hat mir die Frau von gegenüber (4) ___, wo man hier am besten einkaufen kann.

Hast du Lust, mich bald zu besuchen? Am (5) ___ wäre das erste Wochenende im Juni, dann habe ich Urlaub. Schreib mir, (6) ___ du kommen kannst!

Liebe Grüße
Sara""",
 preguntas=[
  {"p":"(1)","o":["als","wie","dann"],"c":0},
  {"p":"(2)","o":["mit","zu","auf"],"c":1},
  {"p":"(3)","o":["obwohl","damit","weil"],"c":2},
  {"p":"(4)","o":["erklärt","gefragt","gewusst"],"c":0},
  {"p":"(5)","o":["meisten","besten","mehr"],"c":1},
  {"p":"(6)","o":["dass","ob","weil"],"c":1}])

E("hoeren-1","hoeren","Teil 1 · Durchsagen",
 "Sie hören fünf kurze Texte. Sind die Aussagen richtig oder falsch?",
 audio=["1.","Achtung, eine Information für alle Reisenden: Der ICE 578 nach Frankfurt fährt heute nicht von Gleis 7, sondern von Gleis 12 ab. Die Abfahrtszeit bleibt unverändert: 14 Uhr 35.",
  "2.","Und nun das Wetter: Morgen bleibt es im Norden bewölkt, aber trocken. Im Süden scheint die Sonne bei Temperaturen bis 24 Grad. Erst am Wochenende kommt Regen.",
  "3.","Liebe Kundinnen und Kunden, heute ist Ihr Supermarkt bis 22 Uhr für Sie geöffnet. In unserer Obstabteilung bekommen Sie alle Äpfel heute zum halben Preis.",
  "4.","M: Hallo Petra, hier ist Klaus. Das mit dem Kino heute Abend klappt leider nicht, ich muss länger arbeiten. Wollen wir stattdessen am Freitag gehen? Ruf mich doch kurz zurück.",
  "5.","F: Sie sind verbunden mit der Praxis Doktor Yilmaz. Wir sind bis zum 15. August im Urlaub. In dringenden Fällen wenden Sie sich bitte an die Praxis Doktor Lange in der Gartenstraße 4."],
 preguntas=[rf("Der Zug nach Frankfurt fährt später ab.",F),rf("Morgen regnet es im Norden.",F),rf("Heute sind Äpfel billiger.",R),
  rf("Klaus möchte am Freitag ins Kino gehen.",R),rf("Die Praxis Dr. Yilmaz ist bis Mitte August geschlossen.",R)])

E("hoeren-2","hoeren","Teil 2 · Interview",
 "Sie hören ein Interview im Radio. Sind die Aussagen richtig oder falsch?",
 audio=["F: Herzlich willkommen bei Radio Mitte. Heute ist Thomas Berger bei uns. Er hat vor drei Jahren in unserer Stadt ein Repair-Café gegründet. Herr Berger, was ist ein Repair-Café?",
  "M: Bei uns können Leute kaputte Sachen mitbringen, zum Beispiel Toaster, Lampen oder Kleidung. Ehrenamtliche Helfer reparieren die Sachen dann zusammen mit ihnen. Das Ziel ist, weniger wegzuwerfen.",
  "F: Und was kostet das?",
  "M: Die Reparatur selbst ist kostenlos. Wer möchte, kann etwas in unsere Kasse geben. Davon kaufen wir Werkzeug und Ersatzteile.",
  "F: Wer sind die Helfer?",
  "M: Ganz verschiedene Menschen. Viele sind Rentner, die früher als Elektriker oder Schneiderin gearbeitet haben. Aber es kommen auch Studenten, die einfach gern basteln.",
  "F: Klappt jede Reparatur?",
  "M: Leider nein. Ungefähr sechzig Prozent der Sachen können wir reparieren. Für manche Geräte gibt es keine Ersatzteile mehr, oder sie sind so gebaut, dass man sie nicht öffnen kann.",
  "F: Wann und wo kann man Sie besuchen?",
  "M: Wir treffen uns jeden ersten Samstag im Monat von zehn bis vierzehn Uhr im Gemeindehaus in der Lindenstraße. Eine Anmeldung ist nicht nötig.",
  "F: Vielen Dank für das Gespräch, Herr Berger."],
 preguntas=[rf("Im Repair-Café reparieren Helfer die Sachen gemeinsam mit den Besuchern.",R),rf("Eine Reparatur kostet zehn Euro.",F),
  rf("Unter den Helfern sind auch frühere Handwerker.",R),rf("Fast alle Geräte können repariert werden.",F),rf("Man muss sich vorher anmelden.",F)])

E("hoeren-3","hoeren","Teil 3 · Gespräche im Alltag",
 "Sie hören fünf kurze Gespräche. Sind die Aussagen richtig oder falsch?",
 audio=["1.","F: Entschuldigung, wie komme ich zum Rathaus?","M: Gehen Sie hier geradeaus bis zur Ampel und dann links. Nach etwa zweihundert Metern sehen Sie es auf der rechten Seite.",
  "2.","M: Ich hätte gern zwei Brötchen und ein Stück Apfelkuchen.","F: Den Apfelkuchen haben wir leider nicht mehr. Möchten Sie vielleicht Käsekuchen?","M: Ja, gern.",
  "3.","F: Hast du schon die Karten für das Konzert gekauft?","M: Nein, online war alles ausverkauft. Aber an der Abendkasse gibt es vielleicht noch welche.",
  "4.","M: Frau Schulz, können Sie morgen schon um acht Uhr im Büro sein? Der Kunde aus München kommt früher.","F: Das ist kein Problem, ich nehme einfach den früheren Bus.",
  "5.","F: Guten Tag, ich möchte diese Jacke umtauschen. Sie ist mir zu klein.","M: Haben Sie den Kassenbon dabei?","F: Ja, hier bitte.","M: Dann suchen Sie sich gern eine andere Größe aus."],
 preguntas=[rf("Das Rathaus ist auf der linken Seite.",F),rf("Der Mann kauft Käsekuchen.",R),rf("Die beiden haben schon Konzertkarten.",F),
  rf("Frau Schulz kommt morgen früher ins Büro.",R),rf("Die Frau bekommt ihr Geld zurück.",F)])

E("schreiben-1","schreiben","Aufgabe A · Deutschkurs",
 "Sie haben bei einer Sprachschule einen Deutschkurs gebucht, können aber am ersten Kurstag nicht kommen. Schreiben Sie eine E-Mail an die Sprachschule (etwa 150 Wörter). Schreiben Sie zu allen vier Punkten etwas und vergessen Sie Anrede und Gruß nicht.",
 puntos=["Grund, warum Sie nicht kommen können","Frage nach den Hausaufgaben","Bitte um die Unterlagen vom ersten Tag","Frage, ob Sie in einen anderen Kurs wechseln können"],
 modelo="""Sehr geehrte Damen und Herren,

ich habe mich für den Deutschkurs B1 angemeldet, der am kommenden Montag beginnt. Leider kann ich am ersten Kurstag nicht teilnehmen, weil ich an diesem Tag beruflich nach Hamburg fahren muss. Das tut mir sehr leid. Ich habe den Termin erst gestern bekommen und kann ihn leider nicht verschieben.

Könnten Sie mir bitte sagen, welche Hausaufgaben wir für die zweite Stunde machen sollen? Ich möchte gut vorbereitet sein und nicht schon am Anfang etwas verpassen.

Außerdem wäre ich Ihnen dankbar, wenn Sie mir die Unterlagen vom ersten Tag per E-Mail schicken könnten.

Ich habe noch eine Frage: Mein Arbeitgeber hat mir gesagt, dass ich in Zukunft öfter montags auf Dienstreise sein werde. Wäre es möglich, in einen Kurs am Dienstag und Donnerstag zu wechseln?

Vielen Dank im Voraus für Ihre Hilfe.

Mit freundlichen Grüßen
Ana López""")

E("schreiben-2","schreiben","Aufgabe B · Beschwerde an ein Hotel",
 "Sie haben drei Nächte in einem Hotel verbracht und waren nicht zufrieden. Schreiben Sie eine E-Mail an das Hotel (etwa 150 Wörter). Schreiben Sie zu allen vier Punkten etwas und vergessen Sie Anrede und Gruß nicht.",
 puntos=["Grund Ihres Aufenthalts","Probleme mit dem Zimmer","Probleme mit dem Frühstück","Was Sie jetzt vom Hotel erwarten"],
 modelo="""Sehr geehrte Damen und Herren,

vom 3. bis 6. Oktober habe ich in Ihrem Hotel übernachtet, weil ich an einer Konferenz in Ihrer Stadt teilgenommen habe. Leider war ich mit meinem Aufenthalt nicht zufrieden.

Auf Ihrer Internetseite steht, dass alle Zimmer ruhig sind. Mein Zimmer lag aber direkt an der Straße, und wegen des Verkehrs konnte ich nachts kaum schlafen. Außerdem kam aus der Dusche nur kaltes Wasser. Ich habe das an der Rezeption gemeldet, aber niemand ist gekommen.

Auch das Frühstück war enttäuschend. Schon um halb neun gab es kein Brot und keinen Kaffee mehr, obwohl das Frühstück bis zehn Uhr angeboten wird.

Ich habe für drei Nächte 360 Euro bezahlt. Deshalb erwarte ich, dass Sie mir einen Teil des Preises zurückerstatten. Ich hoffe auf eine baldige Antwort.

Mit freundlichen Grüßen
Markus Feld""")

revision=["Anrede y despedida formales (Sehr geehrte… / Mit freundlichen Grüßen)","He respondido a los cuatro puntos","Uso siempre «Sie» (Ihnen, Ihr…)","Verbo al final en las subordinadas (weil, dass, ob, wenn)","Párrafos y conectores (außerdem, deshalb, leider)","Unas 150 palabras"]
json.dump({"examenes":examenes,"ejercicios":ej,"revision":revision},open('/home/claude/memo-app/res/raw/examenes.json','w'),ensure_ascii=False,indent=1)
print(len(ej))
