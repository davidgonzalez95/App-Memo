# telc Deutsch B2 · Leseverstehen, Modellsätze 2–20 (mismo formato que telc-b2-lesen-1, 60 min)
# Teil 1 Globalverstehen: titulares a–j, textos 1–5 · Teil 2 Detailverstehen: artículo ~500 palabras, 5 abc
# Teil 3 Selektives Verstehen: situaciones 11–20, anuncios a–l, una sin anuncio (x)
from base import it, baraja, modelo, teil

L10=list("abcdefghij")
L12X=list("abcdefghijkl")+["x"]

def TB2(n,t1,t2,t3):
    heads,txts=t1; (tit,art),i2=t2; ads,i3=t3
    assert len(heads)==10 and len(txts)==5 and len(i2)==5 and len(ads)==12 and len(i3)==10
    s=n*1000+900
    cs1=[c for t,c,e in txts]; assert len(set(cs1))==5
    tx1="\n".join("%s  %s"%(l,h) for l,h in zip(L10,heads))+"\n\n"+"\n\n".join("%d\n%s"%(i+1,t) for i,(t,c,e) in enumerate(txts))
    T1=teil("Teil 1 · Globalverstehen","Lesen Sie die Überschriften a–j und die Texte 1–5. Finden Sie für jeden Text die passende Überschrift. Fünf Überschriften passen nicht.",
        [it("Text %d"%(i+1),L10,L10.index(c),e) for i,(t,c,e) in enumerate(txts)],texto=tx1)
    T2=teil("Teil 2 · Detailverstehen","Lesen Sie den Text und lösen Sie die Aufgaben 6–10. Welche Antwort (a, b oder c) ist richtig?",
        [baraja(p,o,0,e,s+i) for i,(p,o,e) in enumerate(i2)],texto=tit+"\n\n"+art)
    cs=[c for p,c,e in i3]; assert cs.count("x")==1 and len(set(cs))==10, cs
    T3=teil("Teil 3 · Selektives Verstehen","Lesen Sie die Situationen 11–20 und die Anzeigen a–l. Welche Anzeige passt zu welcher Situation? Jede Anzeige kann nur einmal gewählt werden. Für eine Situation gibt es keine passende Anzeige. Markieren Sie dann x.",
        [it(p,L12X,L12X.index(c),e) for p,c,e in i3],texto="\n".join("%s  %s"%(l,a) for l,a in zip(L12X,ads)))
    return modelo("telc","B2",n,60,[T1,T2,T3])

TELC_B2_LESEN=[]
TELC_B2_LESEN+=[
TB2(2,
 (["Wenn Lehrer fehlen, unterrichten Quereinsteiger",
   "Schulen schließen wegen Lehrermangels",
   "Bauern setzen auf Drohnen",
   "Landwirtschaft verliert Flächen",
   "Ein Gefängnis als Hotel",
   "Hotels klagen über fehlendes Personal",
   "Kälte, die heilt?",
   "Winterschwimmer verunglücken häufiger",
   "Wenn das Navi in die Irre führt",
   "Weniger Unfälle durch Assistenzsysteme"],
  [("""Ingenieure, Chemikerinnen, Musiker: An Berliner Schulen unterrichten inzwischen Tausende Menschen, die ursprünglich einen ganz anderen Beruf gelernt haben. Ohne sie könnte der Unterricht in vielen Fächern nicht mehr stattfinden, denn ausgebildete Lehrkräfte fehlen vor allem in Mathematik, Physik und Musik. Die Quereinsteiger werden berufsbegleitend pädagogisch qualifiziert. Kritiker bemängeln allerdings, dass sie anfangs oft ins kalte Wasser geworfen werden und kaum Unterstützung erhalten. Einige geben nach wenigen Monaten wieder auf.""","a","Quienes vienen de otras profesiones dan clase. La b es exagerada: no se cierra ninguna escuela."),
   ("""Wo früher Häftlinge ihre Strafe absaßen, übernachten heute Touristen: Das ehemalige Gefängnis in Kaiserslautern ist nach aufwendigem Umbau ein Hotel. Die Gitter vor den Fenstern sind geblieben, ebenso die schweren Zellentüren – allerdings lassen sie sich jetzt von innen öffnen. Die Gäste schätzen den besonderen Charakter des Hauses, und an Wochenenden ist es oft monatelang im Voraus ausgebucht.""","e","Una cárcel convertida en hotel. La f no aparece."),
   ("""Mit kleinen Fluggeräten überwachen immer mehr Landwirte ihre Felder aus der Luft. Kameras erkennen, wo Pflanzen krank sind oder zu wenig Wasser bekommen. Dünger und Pflanzenschutzmittel können so gezielt nur dort eingesetzt werden, wo sie wirklich nötig sind. Das spart Kosten und schont die Umwelt. Für kleinere Betriebe sind die Geräte allerdings noch zu teuer.""","c","Drones en el campo. La d (pérdida de superficie) no aparece."),
   ("""Eisbaden liegt im Trend: Im Winter steigen immer mehr Menschen in Seen oder Flüsse mit Temperaturen nahe dem Gefrierpunkt. Anhänger berichten von gestärkten Abwehrkräften, besserer Laune und weniger Stress. Wissenschaftlich belegt ist davon bislang wenig. Ärzte warnen zudem, dass das kalte Wasser für Menschen mit Herzproblemen gefährlich sein kann, und raten Anfängern, nur kurz und nie allein ins Wasser zu gehen.""","g","¿Frío que cura? Beneficios dudosos. La h es trampa: no habla de más accidentes."),
   ("""Weil ihr Navigationsgerät sie auf einen Waldweg schickte, blieb eine Familie aus den Niederlanden im Schwarzwald mit ihrem Wohnmobil stecken. Die Feuerwehr musste das Fahrzeug mit einem Traktor bergen. Solche Fälle häufen sich, berichtet die Polizei. Viele Fahrer vertrauen der Technik blind und ignorieren Verkehrsschilder, die eindeutig auf ein Fahrverbot hinweisen.""","i","El navegador lleva por mal camino. La j dice lo contrario.")]),
 (("Mit 60 noch einmal neu anfangen","""Als Monika Brandt mit 59 Jahren ihren Job als Sachbearbeiterin bei einer Versicherung verlor, glaubte sie nicht, noch einmal eine feste Stelle zu finden. Das Unternehmen hatte ihre Abteilung nach einer Fusion aufgelöst, und auf ihre Bewerbungen bekam sie fast nur Absagen – oder gar keine Antwort. „Man hat mir das Gefühl gegeben, zum alten Eisen zu gehören“, erinnert sie sich. „Dabei fühlte ich mich überhaupt nicht alt.“ Nach vierzig Berufsjahren saß sie plötzlich morgens am Küchentisch und wusste nicht, wie sie den Tag füllen sollte. Freunde rieten ihr, sich ein Hobby zu suchen. Das machte sie eher wütend.

Heute, drei Jahre später, arbeitet Monika Brandt als Alltagsbegleiterin in einem Seniorenheim in Kassel. Sie liest den Bewohnern vor, geht mit ihnen spazieren, organisiert Spielenachmittage und hört zu, wenn jemand reden möchte. Die Weiterbildung, die sie dafür benötigte, dauerte nur wenige Monate und wurde von der Agentur für Arbeit finanziert. „Ich verdiene weniger als früher“, sagt sie, „aber ich gehe jeden Morgen gern zur Arbeit. Das war bei der Versicherung schon lange nicht mehr so.“

Fälle wie ihrer sind kein Einzelfall. Der Anteil der Beschäftigten über 55 ist in Deutschland in den vergangenen zwanzig Jahren deutlich gestiegen. Das hat mehrere Gründe: Das Rentenalter wurde schrittweise angehoben, viele ältere Menschen sind gesünder als früher, und angesichts des Fachkräftemangels sind Unternehmen zunehmend bereit, auch ältere Bewerber einzustellen. Trotzdem haben es Arbeitslose über 55 nach wie vor schwer. Sie bleiben im Durchschnitt deutlich länger ohne Job als jüngere.

Arbeitsmarktforscher sehen die Ursachen vor allem in Vorurteilen. Ältere Beschäftigte gelten als weniger flexibel, häufiger krank und teurer. Studien widerlegen das weitgehend: Zwar sind ältere Arbeitnehmer im Durchschnitt etwas länger krank, dafür aber seltener. Sie wechseln seltener den Arbeitgeber und bringen Erfahrung mit, die gerade in Krisensituationen wertvoll ist. Auch die Annahme, sie könnten mit neuer Technik nicht umgehen, trifft in dieser Allgemeinheit nicht zu. Fachleute empfehlen Betrieben deshalb, Teams aus verschiedenen Generationen zu bilden, in denen beide Seiten voneinander lernen können.

Einige Unternehmen haben das erkannt und werben gezielt um ältere Bewerber. Ein Logistikkonzern in Nordrhein-Westfalen etwa bietet spezielle Teilzeitmodelle für Menschen ab 60 an, ein Möbelhaus setzt in der Kundenberatung bewusst auf erfahrene Mitarbeitende. „Unsere Kunden schätzen es, von jemandem beraten zu werden, der selbst schon mehrere Wohnungen eingerichtet hat“, sagt die Filialleiterin.

Für Monika Brandt war der Neuanfang trotz allem kein leichter Weg. Die ersten Wochen im neuen Beruf seien emotional anstrengend gewesen, vor allem der Umgang mit schwer kranken Bewohnern. Geholfen habe ihr der Austausch mit Kolleginnen, die ähnliche Erfahrungen gemacht hätten. Bis zur Rente möchte sie bleiben – und vielleicht danach als Ehrenamtliche weitermachen."""),
  [("Nach dem Verlust ihrer Stelle …",["fühlte sich Monika Brandt von Arbeitgebern zu alt eingeschätzt.","wollte Monika Brandt am liebsten sofort und für immer in Rente gehen.","fand Monika Brandt schnell eine neue Arbeit."],"«zum alten Eisen» = la daban por demasiado mayor."),
   ("Ihre heutige Tätigkeit …",["macht ihr mehr Freude als ihre frühere Arbeit.","wird deutlich besser bezahlt als die frühere.","erforderte eine lange Ausbildung."],"Gana menos, pero va contenta; la formación fue de pocos meses."),
   ("Ältere Arbeitslose …",["brauchen im Durchschnitt länger, um eine neue Stelle zu finden.","werden wegen des Fachkräftemangels heute genauso schnell eingestellt wie jüngere.","sind häufiger krank als jüngere."],"Siguen más tiempo en paro."),
   ("Laut Studien …",["sind ältere Beschäftigte zwar länger, aber weniger oft krank.","können ältere Menschen schlechter mit Technik umgehen.","wechseln ältere Beschäftigte deutlich häufiger die Stelle als jüngere."],"Bajas más largas pero menos frecuentes."),
   ("In den ersten Wochen im neuen Beruf …",["war für sie besonders die Arbeit mit sehr kranken Menschen belastend.","hatte sie wegen ihres Alters große Probleme mit einigen ihrer Kolleginnen.","wollte sie wieder aufhören."],"El trato con residentes muy enfermos; los compañeros la ayudaron.")]),
 (["Sprachkurs „Business English“ – abends, kleine Gruppen, mit Zertifikat.",
   "Fachanwältin für Arbeitsrecht: Kündigungen, Abfindungen, Zeugnisse.",
   "Umzugsberatung für Senioren: Wir planen und organisieren alles.",
   "Kinderbetreuung bei Geschäftsreisen – flexibel, auch über Nacht.",
   "Rhetorikseminar für Frauen in Führungspositionen, Wochenendkurs.",
   "Fahrradleasing über den Arbeitgeber – steuerlich gefördert.",
   "Ergonomische Büromöbel: höhenverstellbare Tische zur Miete.",
   "Selbsthilfegruppe für Angehörige von Demenzkranken, monatlich.",
   "Gründungsberatung der IHK: Businessplan, Finanzierung, Förderprogramme.",
   "Hundetagesstätte: Betreuung Ihres Hundes während der Arbeitszeit.",
   "Coaching bei Burn-out: diskret, auch online.",
   "Abendgymnasium: Abitur nachholen in drei Jahren."],
  [("Ihr Arbeitgeber hat Ihnen gekündigt, und Sie halten die Kündigung für unrechtmäßig.","b","Abogada laboralista."),
   ("Sie möchten sich mit einem eigenen Café selbstständig machen.","i","Asesoramiento para emprendedores."),
   ("Sie müssen in Ihrem neuen Job oft auf Englisch verhandeln.","a","Business English."),
   ("Sie haben ständig Rückenschmerzen vom Sitzen am Schreibtisch zu Hause.","g","Mesas regulables en alquiler."),
   ("Ihre Mutter muss aus ihrem großen Haus in eine kleine Wohnung ziehen.","c","Mudanzas para mayores."),
   ("Sie fühlen sich seit Monaten erschöpft und können sich nicht mehr konzentrieren.","k","Coaching contra el burn-out."),
   ("Sie möchten mit dem Rad zur Arbeit fahren und suchen eine günstige Finanzierung.","f","Leasing de bici vía empresa."),
   ("Sie haben vor Jahren die Schule ohne Abschluss verlassen und möchten studieren.","l","Bachillerato nocturno."),
   ("Ihr Vater ist an Demenz erkrankt, und Sie fühlen sich mit der Situation allein.","h","Grupo de apoyo para familiares."),
   ("Sie suchen eine Betreuung für Ihre Katze, während Sie im Büro sind.","x","La guardería es solo para perros: x.")])),
]
TELC_B2_LESEN+=[
TB2(3,
 (["Zu viel Licht in der Nacht",
   "Städte schalten Straßenlaternen ab",
   "Bauen mit Holz statt Beton",
   "Baukosten steigen weiter",
   "Kinder lernen schwimmen zu spät",
   "Schwimmbäder in Not",
   "Mehr Menschen arbeiten im Alter",
   "Rente reicht immer seltener",
   "Wenn Pflanzen Musik hören",
   "Gärtnern macht glücklich"],
  [("""In vielen Gemeinden sind die Hallenbäder in einem schlechten Zustand. Die Gebäude stammen oft aus den Siebzigerjahren und müssten dringend saniert werden, doch dafür fehlt das Geld. Jedes Jahr schließen deshalb Dutzende Bäder in Deutschland. Vereine und Schulen finden kaum noch Wasserzeiten, und die Wartelisten für Schwimmkurse werden immer länger.""","f","Piscinas en apuros. La e es una consecuencia, no el tema central."),
   ("""Ob Rasenmähen, Unkraut jäten oder Tomaten ernten: Wer regelmäßig im Garten arbeitet, ist laut einer britischen Untersuchung zufriedener und weniger gestresst als andere. Die Forscher erklären das mit der Bewegung an der frischen Luft, dem Kontakt zur Natur und dem Erfolgserlebnis, wenn etwas wächst. Schon ein kleiner Balkongarten kann positive Effekte haben.""","j","Jardinería y felicidad. La i es inventada."),
   ("""Ein achtstöckiges Wohnhaus komplett aus Holz – vor einigen Jahren wäre das in Deutschland noch undenkbar gewesen. Inzwischen erlauben die meisten Bundesländer solche Gebäude. Holz speichert CO₂, wächst nach und lässt sich vorfertigen, was die Bauzeit verkürzt. Auch Bedenken wegen des Brandschutzes gelten heute als weitgehend ausgeräumt.""","c","Construir con madera. La d (costes) no aparece."),
   ("""Immer mehr Rentnerinnen und Rentner in Deutschland gehen einer bezahlten Arbeit nach. Viele tun das, weil sie Spaß daran haben oder den Kontakt zu Kollegen vermissen. Eine wachsende Zahl ist jedoch auf das zusätzliche Geld angewiesen, weil die gesetzliche Rente nicht zum Leben reicht. Besonders betroffen sind Frauen, die lange in Teilzeit gearbeitet haben.""","g","Más gente trabaja jubilada. La h es solo uno de los motivos."),
   ("""Laternen, beleuchtete Werbung und angestrahlte Gebäude sorgen dafür, dass es in Städten nie richtig dunkel wird. Biologen warnen vor den Folgen: Nachtaktive Insekten werden vom Licht angezogen und sterben in großer Zahl, Zugvögel verlieren die Orientierung. Auch beim Menschen kann künstliches Licht in der Nacht den Schlaf stören.""","a","Contaminación lumínica. La b es una medida que no se menciona.")]),
 (("Der lange Weg zur Anerkennung","""Als Dr. Rania Haddad vor sechs Jahren aus Syrien nach Deutschland kam, hatte sie bereits zehn Jahre als Kinderärztin in Damaskus gearbeitet. Doch ihr Abschluss wurde hier zunächst nicht anerkannt. Bevor sie wieder als Ärztin praktizieren durfte, musste sie Deutsch auf hohem Niveau lernen, eine Fachsprachprüfung ablegen und eine sogenannte Kenntnisprüfung bestehen, in der überprüft wurde, ob ihr Wissen deutschen Standards entspricht. „Fast vier Jahre hat das gedauert“, erzählt die 44-Jährige. „In dieser Zeit habe ich als Reinigungskraft und später als Pflegehelferin gearbeitet.“ Wenn sie abends müde nach Hause kam, setzte sie sich noch an ihre Fachbücher. Schwer sei ihr vor allem gefallen, im Krankenhaus zu putzen und dabei zu hören, wie Kollegen über Fälle sprachen, die sie selbst oft behandelt hatte.

Ihr Fall ist typisch. Jedes Jahr kommen Tausende ausländische Fachkräfte nach Deutschland, deren Qualifikationen hier nicht automatisch gelten. Besonders in reglementierten Berufen wie Medizin, Pflege oder Lehramt ist der Weg zur Anerkennung lang und kompliziert. Zuständig sind je nach Beruf und Bundesland unterschiedliche Behörden, die Verfahren unterscheiden sich, und viele Antragsteller wissen nicht, wo sie anfangen sollen. Hinzu kommt, dass wichtige Informationen häufig nur in schwer verständlicher Amtssprache vorliegen und manche Unterlagen aus dem Herkunftsland kaum zu beschaffen sind, etwa wenn dort Krieg herrscht.

Dabei ist der Bedarf enorm. In Krankenhäusern, Pflegeheimen und Schulen fehlen Zehntausende Fachkräfte. Die Bundesregierung hat deshalb in den vergangenen Jahren mehrere Gesetze verabschiedet, die die Anerkennung beschleunigen sollen. Seit Kurzem können Antragsteller zum Beispiel schon im Herkunftsland mit dem Verfahren beginnen, und in vielen Fällen ist eine teilweise Anerkennung möglich, sodass man unter Aufsicht arbeiten kann, während man fehlende Kenntnisse nachholt.

Kritiker bemängeln jedoch, dass sich in der Praxis wenig geändert habe. Die Behörden seien überlastet, Bearbeitungszeiten von über einem Jahr keine Seltenheit. Hinzu kommen hohe Kosten: Für Übersetzungen, Beglaubigungen, Prüfungen und Sprachkurse müssen Antragsteller oft mehrere Tausend Euro aufbringen. Nicht alle können sich das leisten. Manche geben auf und arbeiten dauerhaft unter ihrer Qualifikation, etwa als Taxifahrer oder in der Gastronomie. Den Krankenhäusern und Schulen gehen damit Menschen verloren, die sie eigentlich dringend bräuchten.

Für Rania Haddad hat sich die Mühe gelohnt. Seit zwei Jahren arbeitet sie in einer Kinderklinik in Hannover und hat gerade die Facharztprüfung bestanden. Sie engagiert sich inzwischen in einem Verein, der andere Zugewanderte beim Anerkennungsverfahren berät. „Viele verlieren auf dem Weg den Mut“, sagt sie. „Ich möchte ihnen zeigen, dass es möglich ist – und ihnen die Fehler ersparen, die ich gemacht habe.“"""),
  [("Bevor Dr. Haddad als Ärztin arbeiten durfte, …",["musste sie unter anderem ihr medizinisches Wissen nachweisen.","musste sie noch einmal Medizin studieren.","arbeitete sie bereits als Assistenzärztin."],"La Kenntnisprüfung comprobaba sus conocimientos."),
   ("Das Anerkennungsverfahren ist schwierig, weil …",["je nach Beruf und Region verschiedene Stellen zuständig sind.","es nur in Berlin durchgeführt wird.","die meisten Anträge aus dem Ausland am Ende abgelehnt werden."],"Distintas autoridades y procedimientos."),
   ("Die neuen Gesetze ermöglichen es, …",["unter Aufsicht zu arbeiten, während man Lücken schließt.","in den meisten Berufen ganz ohne Deutschkenntnisse zu arbeiten.","die Prüfungen ganz zu überspringen."],"Reconocimiento parcial."),
   ("Kritiker weisen darauf hin, dass …",["das Verfahren für viele Antragsteller zu teuer ist.","die neuen Gesetze für Fachkräfte zu streng sind.","es genug Fachkräfte gibt."],"Miles de euros en traducciones y pruebas."),
   ("Heute …",["hilft Dr. Haddad anderen bei ihrem Antrag.","arbeitet Dr. Haddad wieder als Pflegehelferin.","möchte Dr. Haddad nach Syrien zurückkehren."],"Asesora en una asociación.")]),
 (["Sprachtandem: Spanisch gegen Deutsch, Treffen im Café.",
   "Hausverwaltung sucht Hausmeister, Wohnung kann gestellt werden.",
   "Seminar „Erfolgreich verhandeln“ – auch für Gehaltsgespräche.",
   "Ferienwohnung an der Nordsee, Hunde willkommen, ab sofort frei.",
   "Notar Dr. Kühn: Testamente, Erbverträge, Immobilienkauf.",
   "Yoga für Schwangere, dienstags 18 Uhr, Hebammenpraxis.",
   "Gebrauchtwagen-Check vor dem Kauf – unabhängig, in 30 Minuten.",
   "Schuldnerberatung der Caritas – kostenlos und vertraulich.",
   "Familienfotograf: Fotos zu Hause oder im Park.",
   "Weinseminar für Einsteiger, 3 Abende mit Verkostung.",
   "Nachhilfe Latein für Gymnasiasten, auch online.",
   "Eventlocation für Firmenfeiern bis 200 Personen."],
  [("Sie möchten ein Haus kaufen und brauchen einen Termin für den Vertrag.","e","Notario."),
   ("Sie haben ein Vorstellungsgespräch und wollen ein höheres Gehalt erreichen.","c","Negociar salario."),
   ("Sie möchten einen gebrauchten Wagen kaufen, verstehen aber nichts von Technik.","g","Revisión independiente."),
   ("Sie haben hohe Schulden und wissen nicht mehr weiter.","h","Asesoría de deudas."),
   ("Ihre Firma plant eine große Weihnachtsfeier.","l","Local para eventos."),
   ("Sie möchten Ihr Spanisch verbessern und dafür nichts bezahlen.","a","Tándem."),
   ("Sie sind im fünften Monat schwanger und suchen leichte Bewegung.","f","Yoga prenatal."),
   ("Ihr Sohn hat Probleme in einer alten Sprache.","k","Latín."),
   ("Sie suchen für den Urlaub eine Unterkunft, in die Ihr Hund mitkommen darf.","d","Perros bienvenidos."),
   ("Sie möchten lernen, wie man selbst Bier braut.","x","Hay cata de vinos, no de cerveza: x.")])),
TB2(4,
 (["Ein Leben ohne Plastik",
   "Plastikmüll im Meer nimmt zu",
   "Hilfe für Menschen, die zu viel sammeln",
   "Flohmärkte werden immer beliebter",
   "Die Rückkehr der Straßenbahn",
   "Busfahrer dringend gesucht",
   "Jugendliche gründen ein Café",
   "Cafés verdrängen Buchläden",
   "Wenn Hunde im Büro helfen",
   "Hundesteuer wird erhöht"],
  [("""Jahrzehntelang wurden in Westdeutschland Straßenbahnlinien stillgelegt, weil sie als altmodisch galten. Nun erleben sie ein Comeback: In mehreren Städten werden neue Strecken gebaut oder alte wieder in Betrieb genommen. Straßenbahnen können mehr Fahrgäste befördern als Busse und fahren elektrisch. Allerdings sind die Baukosten hoch, und während der Bauzeit leiden Anwohner und Geschäfte unter Lärm und Umleitungen.""","e","Vuelve el tranvía. La f no aparece."),
   ("""Messie-Syndrom nennen Fachleute das zwanghafte Sammeln und Horten von Gegenständen. Betroffene können sich von nichts trennen, bis ihre Wohnung unbewohnbar wird. Oft schämen sie sich so sehr, dass sie niemanden mehr hereinlassen. In mehreren Städten gibt es inzwischen spezielle Beratungsstellen und Selbsthilfegruppen, die Betroffenen und Angehörigen helfen.""","c","Ayuda para acumuladores compulsivos. La d es trampa temática."),
   ("""Eine Gruppe von Schülerinnen und Schülern aus Freiburg hat in einem leer stehenden Ladenlokal ein Café eröffnet. Die Jugendlichen kümmern sich um Einkauf, Buchhaltung und Service, unterstützt von zwei Lehrkräften. Der Gewinn fließt in Klassenfahrten und soziale Projekte. Für viele ist es die erste echte Berufserfahrung.""","g","Jóvenes abren un café. La h es inventada."),
   ("""Familie Krause versucht seit einem Jahr, im Haushalt komplett auf Plastik zu verzichten. Sie kaufen im Unverpackt-Laden ein, nehmen eigene Dosen zum Metzger mit und haben Zahnbürsten aus Bambus. Ganz gelungen ist es noch nicht: Bei Medikamenten oder Elektrogeräten ist Plastik kaum zu vermeiden. Doch ihr Müll hat sich um drei Viertel verringert.""","a","Vida sin plástico. La b (mar) no se menciona."),
   ("""In einer Hamburger Agentur dürfen die Mitarbeitenden ihre Hunde mitbringen. Die Geschäftsführung hat beobachtet, dass das Arbeitsklima seitdem entspannter ist und die Beschäftigten öfter an die frische Luft gehen. Allerdings gibt es klare Regeln: Hunde, die bellen oder aggressiv sind, müssen zu Hause bleiben, und in Besprechungsräumen sind sie tabu.""","i","Perros que ayudan en la oficina. La j no aparece.")]),
 (("Die Stadt der Zukunft wird grün","""Wer an einem heißen Sommertag durch die Innenstadt von Frankfurt läuft, spürt den Unterschied sofort: Auf versiegelten Plätzen aus Beton und Asphalt staut sich die Hitze, während es unter den Bäumen im Park mehrere Grad kühler ist. Messungen zeigen, dass die Temperatur in dicht bebauten Stadtvierteln nachts bis zu zehn Grad höher sein kann als im Umland. Fachleute sprechen vom „Wärmeinsel-Effekt“. Die aufgeheizten Mauern geben die Wärme nach Sonnenuntergang nur langsam wieder ab. Wer dort im Dachgeschoss wohnt, findet in solchen Nächten kaum Schlaf, auch wenn alle Fenster offen stehen.

Mit dem Klimawandel wird dieses Problem dringlicher. Hitzewellen treten häufiger auf und dauern länger. Für ältere Menschen, Kleinkinder und chronisch Kranke kann das lebensgefährlich sein. Nach Schätzungen des Robert-Koch-Instituts sind in Deutschland in den vergangenen Sommern jeweils mehrere Tausend Menschen an den Folgen von Hitze gestorben.

Städte reagieren mit unterschiedlichen Maßnahmen. Paris hat Hunderte Schulhöfe entsiegelt und mit Bäumen und Wasserflächen in „Klimainseln“ verwandelt, die an heißen Tagen auch für Anwohner geöffnet sind. Wien setzt auf Sprühnebelanlagen und mobile Bäume in Pflanzkübeln. In Deutschland fördern viele Kommunen Dach- und Fassadenbegrünungen, die nicht nur kühlen, sondern auch Regenwasser speichern. Auch Trinkbrunnen, an denen man kostenlos seine Flasche füllen kann, werden vielerorts wieder in Betrieb genommen.

Allerdings stoßen diese Maßnahmen an Grenzen. Bäume brauchen Jahrzehnte, bis sie genügend Schatten spenden, und in heißen Sommern benötigen sie selbst viel Wasser. Viele junge Stadtbäume sind in den Dürrejahren eingegangen. Zudem ist der Platz in den Innenstädten knapp: Unter vielen Straßen verlaufen Leitungen, die keine tiefen Wurzeln zulassen. Und nicht zuletzt kosten Begrünungsprojekte Geld, das vielen Kommunen fehlt. Einige Gemeinden bitten deshalb die Anwohner um Hilfe: Wer möchte, übernimmt eine Patenschaft und gießt den Baum vor der eigenen Haustür. In manchen Straßen ist daraus sogar ein kleiner Wettbewerb entstanden.

Experten fordern deshalb, Hitzeschutz schon bei der Stadtplanung mitzudenken. Neue Wohnviertel sollten so angelegt werden, dass kühle Luft aus dem Umland ungehindert in die Stadt strömen kann. Helle Fassaden und Dächer reflektieren das Sonnenlicht, statt es aufzunehmen. Auch kleinere Maßnahmen können helfen: In mehreren Städten gibt es inzwischen Karten, die kühle Orte wie Kirchen, Bibliotheken oder Museen verzeichnen, in denen sich Menschen an heißen Tagen aufhalten können.

Eines ist klar: Die Anpassung an die Hitze wird zu einer der großen Aufgaben der kommenden Jahrzehnte. Wie gut Städte sie bewältigen, entscheidet mit darüber, ob sie lebenswert bleiben."""),
  [("Der „Wärmeinsel-Effekt“ bedeutet, dass …",["es in Städten deutlich wärmer ist als in der Umgebung.","es in Parks wärmer ist als auf Plätzen.","Städte im Winter wärmer sind."],"Hasta diez grados más por la noche."),
   ("Hitze ist besonders gefährlich für …",["Menschen mit gesundheitlichen Risiken.","Sportler.","Menschen, die im Freien arbeiten."],"Mayores, niños pequeños y enfermos crónicos."),
   ("In Paris …",["wurden Schulhöfe in kühle Orte umgestaltet.","gibt es Sprühnebelanlagen.","wurden auf Plätzen mobile Bäume aufgestellt."],"Patios convertidos en «islas climáticas»; la niebla es Viena."),
   ("Probleme bei der Begrünung entstehen unter anderem, weil …",["unter den Straßen oft kein Platz für Wurzeln ist.","Bäume in der Stadt viel zu schnell und zu hoch wachsen.","die Bürger dagegen sind."],"Tuberías bajo las calles."),
   ("Experten empfehlen, …",["den Hitzeschutz bereits beim Bau neuer Viertel zu berücksichtigen.","nur noch dunkle Dächer zu bauen.","ältere Menschen an besonders heißen Tagen in kühle Museen zu schicken."],"Planificarlo desde el principio; los mapas son una medida menor.")]),
 (["Wohnungstausch-Börse der Stadt: groß gegen klein.",
   "Kleiderreparatur und Änderungsschneiderei, Express in 24 Stunden.",
   "Mentoring-Programm für Studentinnen in technischen Fächern.",
   "Hochzeitsplanung: Location, Catering, Musik aus einer Hand.",
   "Aquarellkurs für Senioren, vormittags im Gemeindezentrum.",
   "Bauernhofkindergarten: Plätze für Kinder ab 3 frei.",
   "Fahrsicherheitstraining für Senioren, ADAC.",
   "Lerncoaching für Erwachsene: effektiv lernen im Beruf.",
   "E-Bike-Verleih mit Tourenvorschlägen, auch Kindersitze.",
   "Patientenverfügung und Vorsorgevollmacht: Informationsabend.",
   "Pilzwanderung mit Experten, Sonntag 9 Uhr.",
   "Mediation bei Nachbarschaftsstreit – neutral und vertraulich."],
  [("Ihre Wohnung ist nach dem Auszug der Kinder zu groß.","a","Intercambio de vivienda."),
   ("Sie studieren Maschinenbau und fühlen sich als Frau in Ihrem Studiengang allein.","c","Mentoring para estudiantes en carreras técnicas."),
   ("Sie streiten seit Monaten mit Ihrem Nachbarn über Lärm.","l","Mediación."),
   ("Ihr Vater (78) fühlt sich beim Autofahren unsicher.","g","Entrenamiento para mayores."),
   ("Sie möchten regeln, wer für Sie entscheidet, wenn Sie schwer krank werden.","j","Testamento vital."),
   ("Sie sammeln gern Pilze, sind sich aber oft unsicher.","k","Excursión con experto."),
   ("Ihr Kleid für die Feier morgen ist zu weit.","b","Arreglos exprés."),
   ("Sie möchten, dass Ihr Kind viel draußen ist und Tiere erlebt.","f","Guardería en granja."),
   ("Sie müssen für eine Fortbildung viel auswendig lernen und kommen nicht voran.","h","Coaching de aprendizaje."),
   ("Sie suchen jemanden, der Ihr Badezimmer neu fliest.","x","Ningún anuncio de reformas: x.")])),
]
TELC_B2_LESEN+=[
TB2(5,
 (["Wenn die Großeltern weit weg sind",
   "Großeltern auf Zeit",
   "Bienen in der Stadt",
   "Das Insektensterben geht weiter",
   "Kantinen setzen auf regionale Produkte",
   "Mittagessen wird teurer",
   "Ein Dorf wehrt sich gegen Windräder",
   "Bürger verdienen an der Energiewende",
   "Lesen lernen mit dem Hund",
   "Schulen verbieten Haustiere"],
  [("""In der Gemeinde Wildpoldsried im Allgäu gehören die Windräder zum Teil den Einwohnern. Über eine Genossenschaft haben sich Hunderte Bürgerinnen und Bürger beteiligt und erhalten jedes Jahr eine Rendite. Die Gemeinde produziert inzwischen ein Vielfaches des Stroms, den sie selbst verbraucht. Proteste gegen die Anlagen gibt es hier kaum – wer mitverdient, sieht sie mit anderen Augen.""","h","Los vecinos ganan con la energía. La g es lo contrario."),
   ("""Auf den Dächern von Hotels, Banken und Kaufhäusern stehen in vielen Großstädten Bienenstöcke. Die Tiere finden in Parks, Gärten und auf Balkonen eine überraschend große Vielfalt an Blüten, oft mehr als auf dem Land mit seinen Monokulturen. Der Stadthonig ist bei Kunden beliebt. Biologen weisen allerdings darauf hin, dass Honigbienen nicht bedroht sind, wohl aber viele Wildbienenarten.""","c","Abejas urbanas. La d es demasiado general."),
   ("""Das Projekt „Leihgroßeltern“ bringt Familien ohne Großeltern in der Nähe mit älteren Menschen zusammen, die gern Zeit mit Kindern verbringen. Die Senioren holen die Kinder von der Kita ab, lesen vor oder backen gemeinsam. Bezahlt wird nicht, es geht um Beziehung. Viele Kontakte halten über Jahre.""","b","Abuelos prestados. La a describe el problema, no el proyecto."),
   ("""Kinder, die Schwierigkeiten beim Lesen haben, lesen an einer Grundschule in Bremen einmal pro Woche einem Hund vor. Der ausgebildete Schulhund hört geduldig zu, unterbricht nicht und korrigiert keine Fehler. Die Lehrkräfte beobachten, dass die Kinder dadurch Selbstvertrauen gewinnen und lieber lesen.""","i","Aprender a leer con un perro. La j es lo contrario."),
   ("""In den Kantinen der Landesverwaltung in Baden-Württemberg kommen Kartoffeln, Gemüse und Fleisch inzwischen zu mehr als der Hälfte aus der Region. Die Lieferanten sind Bauernhöfe in einem Umkreis von hundert Kilometern. Die Preise für die Gäste sind dadurch nur leicht gestiegen, die Zufriedenheit dagegen deutlich.""","e","Comedores con productos regionales. La f es trampa: el precio subió poco y no es el tema.")]),
 (("Ein Jahr ohne Einkaufen","""Kleidung, Elektronik, Deko: Für die 34-jährige Lehrerin Julia Weber war Shoppen lange Zeit ein fester Bestandteil ihres Lebens. „Wenn ich einen schlechten Tag hatte, habe ich mir etwas gekauft“, erzählt sie. „Das Glücksgefühl hielt aber meistens nur bis zum Auspacken.“ Als sie beim Umzug feststellte, dass sie Dutzende Kleidungsstücke besaß, die sie noch nie getragen hatte, beschloss sie, ein Jahr lang nichts Neues zu kaufen – abgesehen von Lebensmitteln, Hygieneartikeln und Dingen, die kaputtgehen und unbedingt ersetzt werden müssen.

Die ersten Wochen waren die schwersten. Weber meldete sich von allen Newslettern der Online-Shops ab, löschte die Apps von ihrem Handy und mied Einkaufsstraßen. „Ich habe gemerkt, wie oft ich aus reiner Gewohnheit eingekauft habe“, sagt sie. Statt neue Dinge zu kaufen, lernte sie, kaputte Sachen zu reparieren, lieh sich Werkzeug von Nachbarn und tauschte Kleidung mit Freundinnen. Im Freundeskreis stieß sie nicht nur auf Verständnis. Eine Freundin, mit der sie früher jeden Samstag durch die Geschäfte gezogen war, fühlte sich zunächst persönlich kritisiert. Inzwischen gehen die beiden stattdessen gemeinsam schwimmen.

Was als persönliches Experiment begann, wurde bald öffentlich. Weber berichtete in einem Blog über ihre Erfahrungen, und schnell fanden sich Tausende Leserinnen und Leser, die es ihr nachmachen wollten. Viele schrieben ihr, dass sie sich durch ständigen Konsum gestresst fühlten, aber nicht wüssten, wie sie aus dem Kreislauf ausbrechen könnten. Andere stellten ganz praktische Fragen, zum Beispiel, was man auf eine Hochzeit mitbringt, wenn man nichts kaufen möchte. Webers Antwort: einen selbst gebackenen Kuchen und einen Gutschein für drei Abende Babysitten.

Konsumforscher beobachten das Phänomen mit Interesse. Bewegungen wie „Minimalismus“ oder „Buy Nothing“ haben in den vergangenen Jahren viele Anhänger gefunden, vor allem unter jungen, gut gebildeten Menschen in Großstädten. Allerdings, so die Wirtschaftspsychologin Prof. Anke Fischer, müsse man sich Verzicht auch leisten können. „Wer wenig Geld hat, verzichtet ohnehin – nicht aus Überzeugung, sondern aus Notwendigkeit.“ Zudem sei fraglich, wie dauerhaft solche Experimente das Verhalten veränderten.

Bei Julia Weber hat sich tatsächlich etwas verändert. Nach dem Jahr hat sie zwar wieder angefangen einzukaufen, aber deutlich weniger und bewusster. Sie fragt sich vor jedem Kauf, ob sie das Produkt wirklich braucht, und wartet bei größeren Anschaffungen mindestens eine Woche. Rund 3.000 Euro hat sie in dem Jahr gespart. Das Geld hat sie für eine Reise nach Norwegen ausgegeben – „das einzige, was ich wirklich vermisst hatte, waren Erlebnisse“."""),
  [("Julia Weber hat früher eingekauft, …",["um ihre Stimmung zu verbessern.","weil sie viel Geld verdiente.","weil sie oft umgezogen ist."],"Compraba en los días malos."),
   ("Während des Experiments durfte sie …",["kaputte Dinge ersetzen, wenn es nötig war.","überhaupt nichts kaufen.","gebrauchte Kleidung kaufen."],"Excepto alimentos, higiene y reposiciones imprescindibles."),
   ("Ihr Blog …",["hat viele Menschen angesprochen, die ähnlich fühlten.","wurde von Online-Shops kritisiert.","sollte Geld einbringen."],"Miles de lectores querían imitarla."),
   ("Prof. Fischer gibt zu bedenken, dass …",["Verzicht für Menschen mit wenig Geld keine freie Wahl ist.","Minimalismus nur in Kleinstädten verbreitet ist.","Verzicht unglücklich macht."],"Por necesidad, no por convicción."),
   ("Nach dem Jahr …",["kauft Julia Weber überlegter ein.","kauft Julia Weber gar nichts mehr.","hat sie ihre alten Gewohnheiten wieder aufgenommen."],"Menos y más consciente.")]),
 (["Erste-Hilfe-Kurs für Eltern: Notfälle bei Babys und Kleinkindern.",
   "Online-Kurs „Excel für Fortgeschrittene“, Zertifikat inklusive.",
   "Reisepartner gesucht: Radtour entlang der Donau im Juni.",
   "Kindergarten am Park: freie Plätze für Kinder ab 3 Jahren.",
   "Rechtsschutzversicherung: Beratung ohne Kosten.",
   "Malerbetrieb: Fassaden, Innenräume, auch Tapezierarbeiten.",
   "Schreibwerkstatt für Biografien: Ihre Lebensgeschichte als Buch.",
   "Babyschwimmen ab 3 Monaten.",
   "Stammtisch für Expats, jeden ersten Freitag.",
   "Hundeschule: Kurse für Welpen und Problemhunde.",
   "Kurs „Smartphone für Senioren“ in der Volkshochschule.",
   "Tagesmutter mit Plätzen für Kinder unter 3."],
  [("Sie sind neu in der Stadt, kommen aus Kanada und suchen Kontakt zu anderen Zugezogenen.","i","Quedadas para expatriados."),
   ("Ihr Großvater möchte seine Erinnerungen für die Enkel aufschreiben.","g","Taller de biografías."),
   ("Ihr Baby ist drei Monate alt, und Sie möchten wissen, was im Notfall zu tun ist.","a","Primeros auxilios para bebés."),
   ("Sie müssen für Ihre Arbeit komplexe Tabellen erstellen.","b","Excel avanzado."),
   ("Sie möchten im Sommer mit dem Rad verreisen, aber nicht allein.","c","Compañero de viaje."),
   ("Ihr junger Hund zerkaut alles in der Wohnung.","j","Cursos para cachorros."),
   ("Ihre Mutter (75) möchte mit ihren Enkeln Videoanrufe machen.","k","Smartphone para mayores."),
   ("Sie gehen nach der Elternzeit wieder arbeiten und brauchen Betreuung für Ihre einjährige Tochter.","l","Madre de día; el Kindergarten es desde 3 años."),
   ("Die Wände Ihrer neuen Wohnung müssen gestrichen werden.","f","Pintores."),
   ("Sie möchten Ihr Haus gegen Einbruch sichern lassen.","x","Ningún servicio de seguridad: x.")])),
]
TELC_B2_LESEN+=[
TB2(6,
 (["Ein Supermarkt ohne Personal",
   "Kassiererinnen streiken",
   "Wenn Kinder zu viel Zucker essen",
   "Limonade wird teurer",
   "Theater für alle",
   "Theater müssen sparen",
   "Ein Leben im Wohnwagen",
   "Campingplätze sind ausgebucht",
   "Nachts im Museum",
   "Museen gehen online"],
  [("""Im Dorf Altenbeken gibt es seit Kurzem einen Lebensmittelladen, der rund um die Uhr geöffnet hat, aber ohne Verkäufer auskommt. Die Kunden öffnen die Tür mit einer App, scannen ihre Waren selbst und bezahlen per Karte. Kameras überwachen den Laden. Für die Bewohner ist das Angebot ein Gewinn, denn der nächste Supermarkt ist zwanzig Kilometer entfernt.""","a","Supermercado sin personal. La b no aparece."),
   ("""Einmal im Monat bleiben die Türen des Naturkundemuseums bis Mitternacht geöffnet. Mit Taschenlampen erkunden die Besucher die Ausstellungen, hören Gruselgeschichten über Dinosaurier und können Fledermäuse beobachten. Die Abende sind bei Familien und jungen Erwachsenen gleichermaßen beliebt und schnell ausverkauft.""","i","Noches en el museo. La j es otra cosa."),
   ("""Laut einer neuen Studie nehmen Kinder in Deutschland im Durchschnitt doppelt so viel Zucker zu sich wie empfohlen. Ein großer Teil stammt aus Getränken und Frühstücksflocken, die speziell für Kinder beworben werden. Kinderärzte fordern deshalb strengere Regeln für Werbung und eine klarere Kennzeichnung.""","c","Demasiado azúcar. La d (precio) no aparece."),
   ("""Weil ihm die Mieten in München zu teuer wurden, lebt Thomas Bauer seit drei Jahren in einem umgebauten Wohnwagen auf einem Stellplatz am Stadtrand. Er hat dort Strom, eine kleine Küche und eine Dusche. Im Winter ist es manchmal ungemütlich, aber er spart jeden Monat über 1.000 Euro. Inzwischen hat er mehrere Nachbarn, die ähnlich wohnen.""","g","Vivir en caravana. La h no aparece."),
   ("""Das Stadttheater Gera bietet für Menschen mit geringem Einkommen Karten für einen Euro an. Außerdem gibt es Vorstellungen mit Gebärdensprache und Audiodeskription für Blinde. Die Intendantin möchte damit Menschen erreichen, die bisher nie ins Theater gegangen sind. Die Bilanz nach einem Jahr ist positiv.""","e","Teatro para todos. La f es trampa.")]),
 (("Die Wiederentdeckung des Handwerks","""Lange Zeit galt eine Ausbildung im Handwerk in vielen Familien als zweite Wahl. Wer gute Noten hatte, sollte studieren – so lautete die gängige Meinung. Doch inzwischen zeichnet sich ein Wandel ab. Die Zahl der Abiturientinnen und Abiturienten, die sich für eine Lehre als Tischler, Elektroniker oder Zimmerin entscheiden, steigt seit einigen Jahren. Auch Studienabbrecher wechseln immer häufiger ins Handwerk.

Einer von ihnen ist Tobias Keller. Nach vier Semestern Betriebswirtschaft hatte der 24-Jährige genug von Hörsälen und Excel-Tabellen. „Ich wollte etwas mit meinen Händen machen und am Ende des Tages sehen, was ich geschafft habe“, sagt er. Heute ist er im zweiten Lehrjahr bei einem Schreinerbetrieb in Ulm. Seine Eltern waren anfangs skeptisch. „Mein Vater hat gefragt, ob ich mir das gut überlegt habe. Inzwischen ist er stolz auf mich.“ Leicht fiel ihm der Wechsel trotzdem nicht. In der Berufsschule war er deutlich älter als die meisten anderen, und in den ersten Wochen taten ihm abends alle Muskeln weh. Sein erstes selbst gebautes Möbelstück, ein etwas schiefer Hocker, steht heute in seiner Küche.

Für die Betriebe ist der Trend ein Glücksfall. Im Handwerk fehlen nach Angaben des Zentralverbands mehr als 200.000 Fachkräfte, und jedes Jahr bleiben Zehntausende Ausbildungsplätze unbesetzt. Viele Meisterinnen und Meister finden keinen Nachfolger für ihren Betrieb. Gleichzeitig ist die Nachfrage nach handwerklichen Leistungen hoch: Wer einen Dachdecker oder Installateur braucht, muss oft monatelang warten.

Die Verdienstmöglichkeiten sind besser als ihr Ruf. Zwar liegen die Gehälter während der Ausbildung oft unter denen in der Industrie, doch nach der Meisterprüfung können Handwerker gut verdienen, insbesondere wenn sie sich selbstständig machen. Einer Studie zufolge verdienen Meister im Laufe ihres Berufslebens im Durchschnitt nicht weniger als viele Akademiker. Zudem ist die Meisterausbildung in mehreren Bundesländern inzwischen kostenlos. Wer den Titel besitzt, darf außerdem selbst Lehrlinge ausbilden und in vielen Fällen sogar ohne Abitur studieren.

Trotzdem bleiben Hürden. Viele Betriebe sind klein und können nicht die gleichen Zusatzleistungen bieten wie große Unternehmen, etwa flexible Arbeitszeiten oder Homeoffice. Die körperliche Arbeit ist anstrengend, und auf Baustellen muss man bei jedem Wetter draußen sein. Frauen sind in vielen Gewerken nach wie vor eine Minderheit; manche berichten von Vorurteilen, sowohl bei Kollegen als auch bei Kunden.

Die Handwerkskammern setzen deshalb auf Imagekampagnen und Berufsorientierung in den Schulen. Ziel ist es, schon Jugendlichen zu zeigen, dass eine Ausbildung kein Plan B ist, sondern ein Weg mit vielen Perspektiven."""),
  [("In den letzten Jahren …",["entscheiden sich mehr Abiturienten für eine Ausbildung im Handwerk.","studieren weniger junge Menschen als früher.","wurden vor allem auf dem Land sehr viele Handwerksbetriebe geschlossen."],"Sube el número de bachilleres en FP."),
   ("Tobias Keller …",["hat sein Studium abgebrochen, weil er praktischer arbeiten wollte.","wurde von seinen Eltern zur Ausbildung gedrängt.","arbeitet als Meister in einem Betrieb."],"Quería trabajar con las manos."),
   ("Viele Handwerksbetriebe …",["finden niemanden, der sie später übernimmt.","haben zu wenige Aufträge.","stellen seit einigen Jahren keine Auszubildenden mehr ein."],"Sin sucesores."),
   ("Über die Bezahlung im Handwerk heißt es, dass …",["Meister langfristig ähnlich viel verdienen können wie Akademiker.","Auszubildende mehr verdienen als in der Industrie.","Selbstständige meistens weniger verdienen."],"No menos que muchos universitarios."),
   ("Ein Nachteil kleiner Betriebe ist, dass …",["sie oft weniger flexible Arbeitsbedingungen anbieten können.","sie keine Frauen einstellen.","sie den Beschäftigten keinen Weg zur Meisterprüfung anbieten können."],"Sin horarios flexibles ni teletrabajo.")]),
 (["Wohnberatung: Umbau der Wohnung für ältere oder behinderte Menschen.",
   "Lauftreff für Anfänger: In 8 Wochen zu 5 Kilometern.",
   "Hausaufgabenhilfe für Grundschüler, nachmittags.",
   "Tauschring: Leistungen tauschen statt bezahlen.",
   "Gitarrenunterricht für Erwachsene, auch Wiedereinsteiger.",
   "Vortrag: Wie schütze ich mich vor Betrug im Internet?",
   "Ferienbetreuung für Kinder von 6–12 in den Sommerferien.",
   "Ernährungsberatung bei Lebensmittelunverträglichkeiten.",
   "Kfz-Werkstatt: Reifenwechsel ohne Termin.",
   "Integrationskurs mit Kinderbetreuung, vormittags.",
   "Jobmesse für Pflegeberufe, Stadthalle, Samstag.",
   "Tanzkurs Tango für Paare, Freitagabend."],
  [("Ihre Mutter sitzt seit Kurzem im Rollstuhl, und ihr Bad muss angepasst werden.","a","Adaptación de la vivienda."),
   ("Sie möchten Deutsch lernen, haben aber ein kleines Kind zu Hause.","j","Curso con cuidado infantil."),
   ("Sie vertragen keine Milchprodukte und wissen nicht, was Sie essen sollen.","h","Asesoría nutricional por intolerancias."),
   ("Sie haben eine Bestellung im Internet bezahlt, aber nie etwas bekommen.","f","Fraude en internet."),
   ("Sie möchten nach Jahren ohne Sport wieder anfangen zu laufen.","b","Running para principiantes."),
   ("Sie arbeiten in den Sommerferien und wissen nicht, wohin mit Ihrem Sohn (8).","g","Campamento urbano."),
   ("Sie können gut kochen und suchen jemanden, der Ihnen dafür den Garten macht.","d","Banco de tiempo."),
   ("Sie sind ausgebildete Krankenpflegerin und suchen eine neue Stelle.","k","Feria de empleo sanitario."),
   ("Sie brauchen Winterreifen, haben aber keine Zeit für einen Termin.","i","Cambio de neumáticos sin cita."),
   ("Ihre Tochter (15) möchte Schlagzeug lernen.","x","Solo hay guitarra para adultos: x.")])),
TB2(7,
 (["Weniger Schnee, weniger Skifahrer",
   "Skigebiete erfinden sich neu",
   "Wenn das Internet zum Problem wird",
   "Jugendliche verbringen weniger Zeit online",
   "Ein Gefühl von Heimat",
   "Immer mehr Menschen ziehen aufs Land",
   "Leben mit einem fremden Herzen",
   "Organspenden gehen zurück",
   "Mieten in Universitätsstädten explodieren",
   "Studenten wohnen bei Senioren"],
  [("""Seit seiner Herztransplantation vor sieben Jahren lebt der 52-jährige Peter Hahn ein ganz normales Leben. Er arbeitet wieder als Lehrer, fährt Rad und reist. Täglich muss er Medikamente nehmen, damit sein Körper das Organ nicht abstößt. Dem unbekannten Spender ist er unendlich dankbar. Jedes Jahr an seinem „zweiten Geburtstag“ zündet er eine Kerze an.""","g","Vivir con un corazón ajeno. La h es trampa temática."),
   ("""Viele Skigebiete in den Mittelgebirgen haben kaum noch zuverlässige Schneewinter. Statt nur auf Kunstschnee zu setzen, bauen einige ihr Angebot um: Im Sommer locken Mountainbike-Strecken, Sommerrodelbahnen und Kletterparks. Die Lifte bringen nun Wanderer statt Skifahrer nach oben.""","b","Las estaciones se reinventan. La a es la causa, no la idea."),
   ("""Über zwei Millionen Jugendliche in Deutschland gelten laut einer Studie als suchtgefährdet, was die Nutzung sozialer Medien betrifft. Sie vernachlässigen Schule und Freunde, schlafen zu wenig und werden unruhig, wenn sie offline sind. Fachkliniken berichten von steigenden Anfragen.""","c","Internet como problema. La d es lo contrario."),
   ("""In Leipzig vermittelt ein Verein Studierende an ältere Menschen, die allein in großen Wohnungen leben. Die Studierenden zahlen kaum Miete, helfen dafür aber im Haushalt, gehen einkaufen oder leisten Gesellschaft. Für beide Seiten lohnt sich das: Die einen sparen Geld, die anderen sind weniger allein.""","j","Estudiantes con mayores. La i es solo el contexto."),
   ("""Was ist Heimat? Für die Ausstellung im Stadtmuseum Stuttgart haben Menschen aus über vierzig Ländern Gegenstände mitgebracht, die für sie mit diesem Begriff verbunden sind: ein Kochtopf aus Syrien, ein Foto aus Italien, ein Fußballtrikot aus Ghana. Die Ausstellung zeigt, dass Heimat für jeden etwas anderes bedeutet.""","e","Un sentimiento de hogar. La f no aparece.")]),
 (("Sind Hausaufgaben noch zeitgemäß?","""Kaum ein Thema sorgt in Schulen und Familien für so viel Streit wie die Hausaufgaben. Für die einen sind sie unverzichtbar, um das Gelernte zu festigen. Für die anderen sind sie eine Belastung, die Familienabende vergiftet und soziale Unterschiede verstärkt. Einige Schulen in Deutschland haben die klassischen Hausaufgaben inzwischen ganz abgeschafft.

Eine davon ist die Grundschule am Lindenhof in Mannheim. Statt zu Hause üben die Kinder in sogenannten Lernzeiten in der Schule, die fest im Stundenplan verankert sind. Lehrkräfte sind anwesend und helfen, wenn jemand nicht weiterkommt. „Früher haben die Kinder zu Hause oft stundenlang an Aufgaben gesessen, die sie nicht verstanden haben“, sagt die Schulleiterin. „Und dann hat entweder ein Elternteil geholfen oder eben nicht.“ Am Nachmittag haben die Schülerinnen und Schüler dafür wirklich frei. Manche Eltern mussten sich daran erst gewöhnen: In den ersten Monaten riefen einige im Sekretariat an, weil sie glaubten, ihr Kind verschweige ihnen etwas.

Genau hier sehen Bildungsforscher das Problem. Studien zeigen, dass Kinder aus Akademikerfamilien bei den Hausaufgaben deutlich mehr Unterstützung bekommen als andere. Eltern mit wenig Zeit, geringer Schulbildung oder schlechten Deutschkenntnissen können ihren Kindern oft nicht helfen. Hausaufgaben vergrößern so die Unterschiede, die die Schule eigentlich verringern soll.

Auch der Nutzen ist umstritten. Für Grundschüler konnten Wissenschaftler kaum positive Effekte auf die Leistungen nachweisen. In höheren Klassen sieht das anders aus: Hier verbessern Hausaufgaben die Ergebnisse durchaus – allerdings nur, wenn sie sinnvoll gestellt und von den Lehrkräften besprochen werden. Bloßes Abschreiben oder stupide Wiederholung bringt wenig. Auf die Menge kommt es dabei offenbar nicht an. Wer täglich zwei Stunden am Schreibtisch sitzt, lernt nicht automatisch mehr als jemand, der sich zwanzig Minuten lang konzentriert mit einer guten Aufgabe beschäftigt.

Kritiker der Abschaffung geben zu bedenken, dass Schülerinnen und Schüler auch lernen müssen, selbstständig zu arbeiten und sich ihre Zeit einzuteilen. Diese Fähigkeiten seien spätestens im Studium oder in der Ausbildung unerlässlich. Zudem hätten Eltern ohne Hausaufgaben kaum noch Einblick, was ihre Kinder in der Schule lernen.

An der Mannheimer Grundschule hat man darauf reagiert. Einmal pro Woche bekommen die Kinder eine kleine Aufgabe mit nach Hause, die sie gemeinsam mit ihren Eltern erledigen sollen – etwa ein Interview mit den Großeltern oder ein Experiment in der Küche. „Es geht dabei nicht um Leistung, sondern um Gespräch“, sagt die Schulleiterin. Die Rückmeldungen der Eltern seien überwiegend positiv."""),
  [("An der Grundschule am Lindenhof …",["üben die Kinder während der Schulzeit mit Unterstützung von Lehrkräften.","bekommen die Kinder für zu Hause deutlich mehr Hausaufgaben als früher.","helfen Eltern bei den Lernzeiten."],"Tiempos de estudio en la escuela."),
   ("Bildungsforscher kritisieren, dass Hausaufgaben …",["Kinder aus weniger gebildeten Familien benachteiligen.","zu wenig Zeit in Anspruch nehmen.","vor allem in Akademikerfamilien immer häufiger abgelehnt werden."],"Aumentan las desigualdades."),
   ("In höheren Klassen …",["können Hausaufgaben die Leistungen verbessern, wenn sie gut gemacht sind.","haben Hausaufgaben keinen Nutzen.","sollten Hausaufgaben nach Ansicht der Forscher vollständig abgeschafft werden."],"Si se plantean bien y se corrigen."),
   ("Gegner der Abschaffung argumentieren, dass …",["Schüler lernen müssen, allein zu arbeiten.","Kinder sonst am Nachmittag zu viel Freizeit haben.","Lehrkräfte entlastet werden müssen."],"Autonomía y gestión del tiempo."),
   ("Die wöchentliche Aufgabe für zu Hause soll …",["den Austausch in der Familie fördern.","die Leistungen der Kinder überprüfen.","die Eltern über den Lehrplan informieren."],"«nicht um Leistung, sondern um Gespräch».")]),
 (["Reparaturservice für Smartphones, Displaytausch sofort.",
   "Gästeführung „Jüdisches Leben in der Altstadt“, sonntags.",
   "Kinderflohmarkt in der Turnhalle, Standanmeldung online.",
   "Fortbildung „Erste Hilfe am Arbeitsplatz“, für Betriebe.",
   "Gartenservice: Hecke, Rasen, Laub – auch einmalig.",
   "Verein sucht Ehrenamtliche für die Begleitung von Geflüchteten.",
   "Paarberatung bei Beziehungskrisen, auch am Abend.",
   "Fahrschule: Intensivkurs Motorrad in den Ferien.",
   "Coworking mit Kinderbetreuung im selben Haus.",
   "Musikschule: Klavierunterricht für Kinder ab 6.",
   "Kurs „Brot backen wie früher“ im Holzofen.",
   "Bewerbungscoaching für Hochschulabsolventen."],
  [("Sie arbeiten selbstständig und suchen einen Arbeitsplatz, an dem Ihr Kind betreut wird.","i","Coworking con guardería."),
   ("Sie möchten sich ehrenamtlich für Zugewanderte engagieren.","f","Voluntariado con refugiados."),
   ("Sie interessieren sich für die Geschichte Ihrer Stadt.","b","Visita guiada histórica."),
   ("Sie und Ihr Partner streiten ständig und möchten Hilfe von außen.","g","Asesoría de pareja."),
   ("Sie haben gerade Ihr Studium beendet und bekommen nur Absagen.","l","Coaching para recién titulados."),
   ("Ihr Betrieb muss mehrere Mitarbeitende in Erster Hilfe schulen lassen.","d","Formación de empresa."),
   ("Sie möchten am Wochenende lernen, wie man traditionelles Brot macht.","k","Pan en horno de leña."),
   ("Sie möchten im Sommer den Führerschein für ein Zweirad machen.","h","Curso intensivo de moto."),
   ("Sie fahren drei Wochen in den Urlaub, und Ihr Rasen muss gemäht werden.","e","Servicio de jardín."),
   ("Sie möchten gebrauchte Kinderkleidung kaufen, ohne das Haus zu verlassen.","x","El mercadillo es presencial: x.")])),
]
TELC_B2_LESEN+=[
TB2(8,
 (["Kleine Läden, große Ideen",
   "Innenstädte veröden",
   "Wenn Roboter Pakete bringen",
   "Paketboten unter Druck",
   "Ein Festival ohne Müll",
   "Festivals werden teurer",
   "Schlafen gegen Stress",
   "Zu wenig Schlaf macht krank",
   "Das Comeback der Brettspiele",
   "Videospiele machen aggressiv"],
  [("""Monopoly, Scrabble, aber auch neue, komplexe Strategiespiele: Brettspiele erleben einen Boom. Die Umsätze der Branche sind in den letzten Jahren kräftig gestiegen, und in vielen Städten eröffnen Spielecafés, in denen man aus Hunderten Spielen wählen kann. Experten sehen darin eine Gegenbewegung zur digitalen Welt: Die Menschen sehnen sich nach gemeinsamer Zeit am Tisch.""","i","Vuelven los juegos de mesa. La j no aparece."),
   ("""Wer dauerhaft weniger als sechs Stunden pro Nacht schläft, hat ein erhöhtes Risiko für Herzkrankheiten, Diabetes und Depressionen. Das zeigt eine große Langzeitstudie mit über 100.000 Teilnehmenden. Die Forscher raten, Schlaf ebenso ernst zu nehmen wie Ernährung und Bewegung.""","h","Dormir poco enferma. La g es trampa: no trata de estrés."),
   ("""Auf einem Musikfestival in Schleswig-Holstein gibt es seit diesem Jahr kein Einweggeschirr mehr. Getränke werden in Pfandbechern ausgegeben, Essen auf Mehrwegtellern. Wer sein Zelt nach dem Festival zurücklässt, zahlt eine Strafe. Die Müllmenge ist dadurch um mehr als zwei Drittel gesunken.""","e","Festival sin basura. La f no aparece."),
   ("""In einem Vorort von Hamburg testet ein Logistikunternehmen kleine Lieferroboter, die Pakete selbstständig über den Gehweg zu den Kunden fahren. Die Empfänger öffnen das Fach mit einem Code. Bisher läuft der Test ohne größere Probleme, auch wenn die Roboter bei Treppen oder Schnee an ihre Grenzen stoßen.""","c","Robots repartidores. La d es trampa temática."),
   ("""Während große Ketten Filialen schließen, eröffnen in vielen Innenstädten kleine, spezialisierte Geschäfte: ein Laden nur für Tee, eine Werkstatt für Fahrräder mit Café, ein Unverpackt-Laden. Sie setzen auf Beratung, Atmosphäre und Veranstaltungen – Dinge, die der Onlinehandel nicht bieten kann.""","a","Tiendas pequeñas con ideas. La b es solo el contexto.")]),
 (("Wenn Kinder zu Übersetzern werden","""Für die zwölfjährige Elif ist es normal, ihre Mutter zum Arzt, zur Bank oder zum Elternabend ihres kleinen Bruders zu begleiten. Ihre Eltern sind vor fünfzehn Jahren aus der Türkei nach Deutschland gekommen und sprechen nur wenig Deutsch. Elif dagegen ist hier geboren und spricht beide Sprachen fließend. Also übersetzt sie – Briefe vom Amt, Gespräche mit dem Vermieter, Diagnosen beim Arzt. Manchmal weiß sie nicht, wie ein Wort auf Türkisch heißt, das sie auf Deutsch gerade erst gehört hat. Dann beschreibt sie es, so gut sie kann, und hofft, dass sie richtig verstanden worden ist.

Fachleute sprechen von „Sprachmittlerkindern“. Wie viele es in Deutschland gibt, ist nicht genau bekannt, Schätzungen gehen aber von mehreren Hunderttausend aus. Die Aufgabe kann Kinder stolz machen und ihr Selbstbewusstsein stärken. Häufig ist sie aber auch eine große Belastung. „Kinder geraten dabei in eine Rolle, die eigentlich den Erwachsenen zusteht“, erklärt die Migrationsforscherin Dr. Sevgi Arslan. „Sie tragen Verantwortung für Dinge, die sie oft nicht verstehen und emotional nicht verarbeiten können.“

Besonders problematisch sei das bei medizinischen Themen. Wenn ein Kind seiner Mutter eine schwere Diagnose übersetzen muss, kann das traumatisch sein. Zudem fehlen Kindern oft die Fachbegriffe, sodass Missverständnisse entstehen. In Krankenhäusern ist es deshalb eigentlich vorgeschrieben, professionelle Dolmetscher einzusetzen. In der Praxis geschieht das jedoch häufig nicht, weil sie nicht schnell genug verfügbar sind oder weil niemand die Kosten übernehmen will.

Auch die Schule leidet manchmal. Sprachmittlerkinder fehlen öfter im Unterricht, weil Termine bei Behörden meist vormittags stattfinden. Lehrkräfte bemerken das oft nicht oder fragen nicht nach. Elif erzählt, dass sie in der fünften Klasse mehrmals eine Mathearbeit verpasst hat, weil sie mit ihrer Mutter zum Jobcenter musste. Darüber gesprochen hat sie mit niemandem. Es sei ihr peinlich gewesen, sagt sie, und sie habe auch nicht gewollt, dass jemand schlecht über ihre Eltern denke.

Einige Städte haben reagiert. In Berlin und Köln gibt es Dolmetscherpools, auf die Ämter und Arztpraxen kostenlos zugreifen können. Andere Kommunen setzen auf Videodolmetschen per Tablet. Außerdem bieten viele Volkshochschulen spezielle Deutschkurse für Eltern an, die zeitlich auf die Schulzeiten der Kinder abgestimmt sind.

Dr. Arslan betont jedoch, dass es nicht darum gehe, Kindern das Übersetzen ganz zu verbieten. „Bei alltäglichen Dingen ist es völlig in Ordnung, wenn ein Kind hilft. Problematisch wird es, wenn es um ernste, belastende Themen geht – dort brauchen Familien professionelle Unterstützung.\""""),
  [("Elif übersetzt für ihre Eltern, weil …",["diese nur wenig Deutsch sprechen.","sie Dolmetscherin werden möchte.","ihre Eltern keine Zeit haben."],"Sus padres hablan poco alemán."),
   ("Dr. Arslan meint, dass das Übersetzen für Kinder …",["eine Verantwortung bedeutet, die nicht zu ihrem Alter passt.","in fast allen Fällen positive Auswirkungen auf ihre Entwicklung hat.","verboten werden sollte."],"Un papel propio de adultos."),
   ("In Krankenhäusern …",["werden trotz Vorschrift oft keine professionellen Dolmetscher eingesetzt.","übersetzen seit einigen Jahren nur noch speziell ausgebildete Fachkräfte.","sind Kinder als Übersetzer verboten."],"No están disponibles o nadie paga."),
   ("Elif hat in der Schule manchmal gefehlt, weil …",["sie ihre Mutter zu Terminen begleiten musste.","sie krank war.","sie vor den Klassenarbeiten in Mathematik große Angst hatte."],"Fue al Jobcenter con su madre."),
   ("Laut Dr. Arslan ist es in Ordnung, wenn Kinder …",["bei einfachen Alltagsangelegenheiten übersetzen.","beim Arzt übersetzen.","gar nicht übersetzen."],"Sí en lo cotidiano, no en temas serios.")]),
 (["Selbstverteidigung für Jugendliche, Wochenendkurs.",
   "Ferienjob im Freizeitpark: Ab 16 Jahren, Sommer.",
   "Patientenberatung: Hilfe bei Problemen mit Ärzten und Kliniken.",
   "Zahnarztpraxis mit Kinderzimmer, auch für Angstpatienten.",
   "Gebärdensprachkurs für Anfänger, abends.",
   "Hauswirtschaftliche Hilfe für Senioren: Putzen, Einkaufen, Kochen.",
   "Familienrechtsberatung: Trennung, Sorgerecht, Unterhalt.",
   "Sportverein: Rollstuhlbasketball, Training dienstags.",
   "Volkshochschule: Deutschkurs für Eltern, während die Kinder in der Schule sind.",
   "Kochkurs vegane Küche für Einsteiger.",
   "Lernbegleitung für Kinder mit Lese-Rechtschreib-Schwäche.",
   "Seniorenreisen mit Begleitung: Busreise an den Gardasee."],
  [("Sie trennen sich von Ihrem Partner und möchten das Sorgerecht für Ihre Kinder klären.","g","Asesoría de familia."),
   ("Ihre Kollegin ist gehörlos, und Sie möchten sich mit ihr unterhalten.","e","Lengua de signos."),
   ("Ihr Sohn (17) möchte in den Ferien Geld verdienen.","b","Trabajo de verano."),
   ("Sie sitzen im Rollstuhl und möchten Mannschaftssport treiben.","h","Baloncesto en silla de ruedas."),
   ("Ihr Großvater (85) schafft den Haushalt nicht mehr allein.","f","Ayuda doméstica para mayores."),
   ("Ihre Tochter (9) macht viele Fehler beim Schreiben, obwohl sie fleißig übt.","k","Dislexia."),
   ("Sie sind der Meinung, dass bei Ihrer Operation ein Fehler gemacht wurde.","c","Asesoría al paciente."),
   ("Sie möchten Deutsch lernen und haben vormittags Zeit.","i","Curso para padres por la mañana."),
   ("Ihre Eltern möchten verreisen, trauen sich aber nicht allein.","l","Viajes acompañados."),
   ("Sie suchen einen Kurs für Fotografie.","x","Ningún curso de foto: x.")])),
TB2(9,
 (["Kühe auf der Weide statt im Stall",
   "Milchpreis fällt erneut",
   "Wohnen im Container",
   "Neue Wohnungen sind zu teuer",
   "Bargeld verschwindet",
   "Banken erhöhen Gebühren",
   "Kinder entdecken die Natur",
   "Schulen ohne Pausenhof",
   "Ein Chor für Menschen mit Demenz",
   "Musiker finden keine Proberäume"],
  [("""Immer mehr Geschäfte akzeptieren nur noch Kartenzahlung, und Banken bauen ihre Geldautomaten ab. Vor allem auf dem Land wird es schwieriger, an Bargeld zu kommen. Verbraucherschützer warnen, dass ältere Menschen und Menschen ohne Bankkonto dadurch benachteiligt werden.""","e","Desaparece el efectivo. La f no aparece."),
   ("""Einmal pro Woche treffen sich im Gemeindehaus zwanzig Menschen mit Demenz und ihre Angehörigen zum gemeinsamen Singen. Viele Betroffene können sich an Lieder aus ihrer Jugend erstaunlich gut erinnern, auch wenn sie den Namen ihrer Kinder vergessen haben. Die Angehörigen berichten, dass die Proben für alle eine Wohltat sind.""","i","Coro para personas con demencia. La j es trampa."),
   ("""Weil Wohnraum knapp ist, hat die Stadt Bremen auf einer Brachfläche Wohnungen aus umgebauten Schiffscontainern aufgestellt. Jede Einheit hat 30 Quadratmeter, Küche und Bad. Gedacht sind sie vor allem für Studierende und Auszubildende. Die Miete liegt deutlich unter dem örtlichen Durchschnitt.""","c","Vivir en contenedores. La d es trampa: son baratos."),
   ("""Ein Biohof in Niedersachsen lässt seine 120 Milchkühe von Frühjahr bis Herbst auf der Weide grasen. Der Bauer sagt, die Tiere seien gesünder und lebten länger. Die Milch verkauft er zu einem höheren Preis direkt an eine Molkerei, die mit „Weidemilch“ wirbt.""","a","Vacas en el prado. La b no aparece."),
   ("""In einer Kita in Freiburg verbringen die Kinder den ganzen Tag draußen im Wald, bei jedem Wetter. Spielzeug gibt es kaum, dafür Stöcke, Steine und Matsch. Studien zeigen, dass Kinder aus Waldkindergärten motorisch geschickter sind und seltener krank werden.""","g","Los niños descubren la naturaleza. La h no aparece.")]),
 (("Die Vier-Tage-Woche im Test","""Weniger arbeiten, gleich viel verdienen – was nach einem Traum klingt, ist für die Beschäftigten von 45 deutschen Unternehmen ein halbes Jahr lang Wirklichkeit gewesen. In einem wissenschaftlich begleiteten Pilotprojekt haben die Firmen die Vier-Tage-Woche getestet: Die Mitarbeitenden arbeiteten bei vollem Lohnausgleich durchschnittlich 32 statt 40 Stunden pro Woche. Nun liegen die Ergebnisse vor.

Die Bilanz fällt überwiegend positiv aus. Die Beschäftigten berichteten von weniger Stress, besserem Schlaf und mehr Zeit für Familie und Hobbys. Die Zahl der Krankheitstage ging zurück. Erstaunlicher noch: In den meisten Unternehmen blieb die Produktivität stabil oder stieg sogar leicht. „Die Leute arbeiten konzentrierter, weil sie wissen, dass sie weniger Zeit haben“, erklärt die Projektleiterin Prof. Carola Neumann von der Universität Münster. Eine Teilnehmerin erzählt, sie habe den freien Tag anfangs vor allem zum Putzen und Einkaufen genutzt. Erst nach einigen Wochen habe sie angefangen, wieder Gitarre zu spielen. Ihr Wochenende sei dadurch endlich ein richtiges Wochenende geworden.

Allerdings mussten die Firmen dafür ihre Abläufe verändern. Besprechungen wurden verkürzt oder ganz gestrichen, E-Mails reduziert, und Aufgaben wurden klarer verteilt. Einige Unternehmen führten feste Zeiten ein, in denen niemand gestört werden durfte. Wo das nicht gelang, stieg der Druck auf die Beschäftigten: Manche berichteten, dass sie die gleiche Arbeit nun in weniger Zeit erledigen mussten und dadurch eher erschöpfter waren als vorher. Ein Geschäftsführer berichtet, man habe zuerst einmal alle regelmäßigen Termine aus dem Kalender gelöscht und dann nur diejenigen wieder eingetragen, die wirklich jemand vermisst habe. Übrig geblieben sei etwa ein Drittel.

Nicht alle Branchen eignen sich gleichermaßen. Am besten funktionierte das Modell in Büros, in der IT und in Agenturen. In der Produktion oder in Betrieben mit Kundenkontakt, etwa im Handel, war die Umsetzung schwieriger, weil dort Schichten besetzt sein müssen. Einige dieser Firmen lösten das, indem sie zusätzliches Personal einstellten – was jedoch die Kosten erhöhte. Andere ließen ihre Beschäftigten abwechselnd an verschiedenen Tagen zu Hause bleiben, was eine sehr genaue Planung erforderte.

Von den 45 teilnehmenden Unternehmen wollen 38 die Vier-Tage-Woche beibehalten. Arbeitgeberverbände bleiben dennoch skeptisch. Angesichts des Fachkräftemangels könne sich die deutsche Wirtschaft eine generelle Verkürzung der Arbeitszeit nicht leisten, argumentieren sie. Gewerkschaften dagegen sehen in dem Modell eine Chance, Berufe attraktiver zu machen und so neue Fachkräfte zu gewinnen. Wer recht hat, wird sich wohl erst in einigen Jahren zeigen."""),
  [("Im Pilotprojekt …",["arbeiteten die Beschäftigten weniger, ohne weniger Geld zu bekommen.","bekamen die Beschäftigten für weniger Stunden auch weniger Lohn.","arbeiteten die Beschäftigten länger an vier Tagen."],"32 horas con salario completo."),
   ("In den meisten Unternehmen …",["blieb die Leistung gleich oder verbesserte sich.","sank die Produktivität nach einigen Monaten deutlich.","stieg die Zahl der Krankmeldungen."],"Productividad estable o al alza."),
   ("Wenn sich die Abläufe nicht änderten, …",["fühlten sich manche Beschäftigte stärker belastet.","wurde das Projekt abgebrochen.","arbeiteten die Beschäftigten freitags trotzdem."],"Misma carga en menos tiempo."),
   ("In der Produktion und im Handel …",["mussten zum Teil neue Mitarbeitende eingestellt werden.","funktionierte das Modell am besten.","wurde das Modell nicht getestet."],"Más personal, más costes."),
   ("Arbeitgeberverbände befürchten, dass …",["der Wirtschaft dann noch mehr Arbeitskräfte fehlen.","die Beschäftigten unzufriedener werden.","die Gewerkschaften danach auch noch mehr Lohn fordern."],"Por la escasez de personal.")]),
 (["Sprachreise nach Malta für Erwachsene, Englisch B1–C1.",
   "Kunstschule: Zeichnen nach Modell, Mittwochabend.",
   "Pflegestützpunkt: Beratung zu Pflegegrad und Leistungen.",
   "Fitnessstudio nur für Frauen, Kinderbetreuung inklusive.",
   "Verbraucherzentrale: Energieberatung zu Hause.",
   "Klettergruppe für Jugendliche, Ausrüstung wird gestellt.",
   "Fotokurs „Porträt“ für Fortgeschrittene.",
   "Mietrechtsberatung: Nebenkostenabrechnung prüfen lassen.",
   "Urlaub mit Pferden: Reiterferien für Kinder.",
   "Krabbelgruppe für Babys von 6–12 Monaten.",
   "Gebrauchte Fahrräder, geprüft, mit Garantie.",
   "Webdesign-Kurs für Einsteiger, 5 Abende."],
  [("Ihre Heizkosten sind sehr hoch, und Sie wissen nicht, wie Sie sparen können.","e","Asesoría energética."),
   ("Sie möchten Sport machen, haben aber niemanden, der auf Ihr Kind aufpasst.","d","Gimnasio con guardería."),
   ("Ihre Mutter braucht Pflege, und Sie wissen nicht, welche Hilfen ihr zustehen.","c","Punto de apoyo a la dependencia."),
   ("Ihre Nebenkostenabrechnung kommt Ihnen viel zu hoch vor.","h","Revisión de gastos de comunidad."),
   ("Sie möchten eine eigene Homepage für Ihr kleines Geschäft gestalten.","l","Diseño web."),
   ("Ihr Sohn (14) ist sehr sportlich und mag Höhe.","f","Escalada juvenil."),
   ("Sie fotografieren gern Menschen und möchten besser werden.","g","Retrato avanzado."),
   ("Sie möchten im Urlaub Ihr Englisch verbessern.","a","Viaje lingüístico."),
   ("Sie suchen für Ihr Baby Kontakt zu Gleichaltrigen.","j","Grupo de bebés."),
   ("Ihre Tochter (10) möchte segeln lernen.","x","Hay equitación, no vela: x.")])),
]
TELC_B2_LESEN+=[
TB2(10,
 (["Ein Krankenhaus für Kuscheltiere",
   "Kinder haben Angst vor dem Arzt",
   "Grüne Dächer gegen Hitze",
   "Solaranlagen auf jedem Dach",
   "Wenn Senioren zur Schule gehen",
   "Lehrer im Ruhestand helfen aus",
   "Vom Acker auf den Teller",
   "Bauern geben auf",
   "Ein Jahr ohne Flugzeug",
   "Billigflüge werden teurer"],
  [("""Weil an vielen Schulen Lehrkräfte fehlen, kehren pensionierte Lehrerinnen und Lehrer stundenweise in den Unterricht zurück. In Nordrhein-Westfalen sind es bereits mehrere Tausend. Sie übernehmen Vertretungsstunden, Förderunterricht oder Arbeitsgemeinschaften. Viele tun das nicht nur wegen des Geldes, sondern weil ihnen der Kontakt zu den Jugendlichen gefehlt hat.""","f","Profesores jubilados que ayudan. La e es trampa: no son alumnos."),
   ("""Einmal im Jahr verwandelt sich der Hörsaal der Medizinischen Fakultät in ein „Teddybärkrankenhaus“. Kinder bringen ihre kranken Kuscheltiere mit, und Medizinstudierende untersuchen sie, röntgen sie und legen Verbände an. Ziel ist es, den Kindern spielerisch die Angst vor Ärzten und Krankenhäusern zu nehmen.""","a","Hospital de peluches. La b es la causa, no el tema."),
   ("""Auf einem Bauernhof bei Kassel können Schulklassen erleben, wie Lebensmittel entstehen. Die Kinder säen, ernten Kartoffeln und kochen anschließend gemeinsam. Viele haben vorher nicht gewusst, dass Pommes aus Kartoffeln gemacht werden. Die Lehrkräfte berichten, dass die Kinder danach bewusster essen.""","g","Del campo al plato. La h no aparece."),
   ("""Familie Schuster aus Mainz hat ein Jahr lang komplett aufs Fliegen verzichtet – auch im Urlaub. Statt nach Spanien ging es mit dem Zug nach Südfrankreich und mit dem Rad an die Ostsee. „Wir haben gemerkt, dass die Reise selbst zum Erlebnis werden kann“, sagt die Mutter. Auch nach dem Experiment wollen sie weitgehend auf Flüge verzichten.""","i","Un año sin volar. La j no aparece."),
   ("""Begrünte Dächer können die Temperatur in Gebäuden im Sommer um mehrere Grad senken. Außerdem speichern sie Regenwasser und bieten Insekten Lebensraum. Hamburg fördert deshalb die Begrünung mit Zuschüssen; bei Neubauten mit Flachdach ist sie inzwischen Pflicht.""","c","Tejados verdes contra el calor. La d (solar) no aparece.")]),
 (("Die Kunst des Reparierens","""Der Toaster funktioniert nicht mehr, der Reißverschluss der Jacke klemmt, das Fahrrad hat einen Platten – früher hätten viele Menschen in solchen Fällen einfach etwas Neues gekauft. Doch immer mehr Menschen wollen das nicht mehr. In Deutschland gibt es inzwischen über 1.000 sogenannte Repair-Cafés, in denen Ehrenamtliche gemeinsam mit Besuchern kaputte Gegenstände reparieren.

Das erste Repair-Café wurde 2009 in Amsterdam gegründet. Die Idee: Menschen, die handwerklich geschickt sind, geben ihr Wissen weiter, statt dass Dinge auf dem Müll landen. Die Besucher sollen nicht nur ihre Geräte zurückbekommen, sondern lernen, wie sie es beim nächsten Mal selbst machen können. Kosten entstehen nur für Ersatzteile, über eine Spende für Kaffee und Kuchen freut man sich aber. Wer kommt, zieht am Eingang eine Nummer und wartet bei einem Stück Apfelkuchen, bis er an der Reihe ist. Vorher sollte man allerdings überlegen, ob man das Gerät allein tragen kann: Kühlschränke und Waschmaschinen sind in den meisten Cafés nicht willkommen.

Im Repair-Café im Kölner Stadtteil Ehrenfeld sitzt jeden zweiten Samstag der pensionierte Elektriker Hans-Jürgen Weber. Vor ihm liegt ein Radio aus den Siebzigerjahren, das einer jungen Frau gehört. „Das hat meinem Opa gehört“, erzählt sie. Nach einer halben Stunde läuft es wieder. Weber lächelt. „Das ist der schönste Moment“, sagt er. „Wenn die Leute merken, dass Dinge einen Wert haben.“ Nicht immer geht es so schnell. Am Nebentisch beugen sich zwei Männer schon seit dem Mittag über eine Kaffeemaschine, deren Einzelteile inzwischen den ganzen Tisch bedecken. Aufgeben wollen sie trotzdem nicht.

Doch nicht alles lässt sich reparieren. Viele moderne Geräte sind so konstruiert, dass man sie kaum öffnen kann: Die Teile sind verklebt statt verschraubt, Akkus fest eingebaut, Ersatzteile nicht erhältlich. Verbraucherschützer kritisieren das seit Langem. Sie vermuten, dass Hersteller absichtlich Produkte bauen, die schnell kaputtgehen, damit Kunden Neues kaufen. Beweisen lässt sich das allerdings selten.

Die Europäische Union hat reagiert. Ein neues Gesetz, das sogenannte Recht auf Reparatur, verpflichtet Hersteller, für bestimmte Geräte wie Waschmaschinen, Kühlschränke oder Smartphones jahrelang Ersatzteile anzubieten. Außerdem sollen Reparaturen günstiger werden. In einigen Ländern wie Österreich gibt es bereits einen staatlichen Reparaturbonus, der einen Teil der Kosten übernimmt.

Für die Ehrenamtlichen in den Repair-Cafés geht es um mehr als um Technik. „Wir wollen zeigen, dass man nicht alles wegwerfen muss“, sagt Weber. „Und nebenbei lernen sich hier Menschen kennen, die sich sonst nie begegnet wären.\""""),
  [("In Repair-Cafés …",["helfen Freiwillige dabei, kaputte Dinge zu reparieren.","werden gebrauchte Geräte verkauft.","arbeiten professionelle Handwerker gegen Bezahlung."],"Voluntarios con los visitantes."),
   ("Die Besucher sollen …",["selbst lernen, wie man repariert.","ihre Geräte abgeben und später abholen.","eine feste Gebühr bezahlen."],"Aprender para la próxima vez."),
   ("Das Radio der jungen Frau …",["hatte einen besonderen persönlichen Wert für sie.","konnte auch nach mehreren Versuchen nicht repariert werden.","war ein neues Gerät."],"Era de su abuelo."),
   ("Viele moderne Geräte sind schwer zu reparieren, weil …",["man sie nicht leicht öffnen kann.","sie zu teuer sind.","die Repair-Cafés keine Werkzeuge haben."],"Piezas pegadas y baterías fijas."),
   ("Das neue EU-Gesetz …",["sorgt dafür, dass Ersatzteile länger verfügbar sind.","verbietet den Verkauf neuer Geräte.","bezahlt alle Reparaturen."],"Repuestos durante años.")]),
 (["Seminar „Gelassen bleiben im Job“, zwei Tage.",
   "Kochkurs für Männer: Grundlagen der Küche.",
   "Beratung zur Studienfinanzierung: BAföG, Stipendien, Kredite.",
   "Tierpension für Katzen, Kleintiere und Vögel.",
   "Kurs „Fit für die Rente“: Finanzen im Alter planen.",
   "Nordic Walking für Senioren, wöchentlich.",
   "Literaturkreis für Krimiliebhaber, monatlich.",
   "Theater-Workshop für Erwachsene ohne Vorkenntnisse.",
   "Kanutour auf der Mecklenburgischen Seenplatte, geführt.",
   "Übersetzungsdienst für medizinische Unterlagen.",
   "Gemeinschaftsgarten sucht neue Mitglieder.",
   "Eltern-Kind-Turnen für 1- bis 3-Jährige."],
  [("Sie möchten studieren, wissen aber nicht, wie Sie das bezahlen sollen.","c","Financiación de estudios."),
   ("Sie gehen in zwei Jahren in Rente und möchten wissen, wie viel Geld Sie dann haben.","e","Planificar finanzas para la jubilación."),
   ("Ihr Wellensittich muss während Ihres Urlaubs versorgt werden.","d","Residencia también para pájaros."),
   ("Sie lesen gern spannende Bücher und möchten darüber sprechen.","g","Club de novela negra."),
   ("Sie wohnen in einer Wohnung ohne Balkon und möchten Gemüse anbauen.","k","Huerto comunitario."),
   ("Sie haben Ihre Arztberichte aus Polen und brauchen sie auf Deutsch.","j","Traducción médica."),
   ("Sie sind oft gestresst bei der Arbeit und reagieren gereizt.","a","Seminario para mantener la calma."),
   ("Sie möchten im Urlaub auf dem Wasser die Natur erleben.","i","Ruta en canoa."),
   ("Ihr Mann kann nicht kochen und möchte es endlich lernen.","b","Cocina para hombres."),
   ("Ihre Tochter (5) möchte gern Ballett tanzen.","x","El gimnasio es para 1–3 años: x.")])),
TB2(11,
 (["Mehr Platz für Fahrräder",
   "Radfahrer leben gefährlich",
   "Das Ende der Zeitung?",
   "Lokale Nachrichten gefragt wie nie",
   "Ein Zoo ohne Gitter",
   "Zoos stehen in der Kritik",
   "Allein unter vielen",
   "Senioren sind einsamer als Junge",
   "Ein Herz für alte Rassen",
   "Haustiere werden immer teurer"],
  [("""Bunte Bentheimer Schweine, Rotes Höhenvieh, Thüringer Waldziegen: Viele Nutztierrassen, die früher auf deutschen Höfen lebten, sind heute vom Aussterben bedroht. Ein Verein in Brandenburg hat es sich zur Aufgabe gemacht, sie zu erhalten. Auf seinem Hof leben über 300 Tiere alter Rassen, die robust und an das regionale Klima angepasst sind.""","i","Razas antiguas. La j no aparece."),
   ("""Obwohl sie ständig online vernetzt sind, fühlen sich viele junge Erwachsene einsam. Laut einer Umfrage gibt fast jeder Dritte zwischen 18 und 29 an, häufig niemanden zum Reden zu haben. Experten sprechen von einem unterschätzten Problem, das die psychische Gesundheit stark beeinträchtigen kann.""","g","Solos entre muchos. La h dice lo contrario."),
   ("""Die Auflagen gedruckter Tageszeitungen sinken seit Jahren. Erstaunlicherweise wächst aber das Interesse an Nachrichten aus der eigenen Region. Lokale Online-Portale und Podcasts über das Geschehen in der Stadt haben Zehntausende Abonnenten. Die Menschen wollen wissen, was vor ihrer Haustür passiert.""","d","Las noticias locales interesan. La c es demasiado general."),
   ("""Kopenhagen, Amsterdam und jetzt auch Paris: Immer mehr europäische Städte bauen breite, geschützte Radwege und nehmen dafür den Autos Fahrspuren weg. In Paris hat sich die Zahl der Radfahrenden innerhalb weniger Jahre verdoppelt. Auch deutsche Städte ziehen nach, wenn auch langsamer.""","a","Más espacio para bicis. La b no aparece."),
   ("""Im Wildpark in der Lüneburger Heide leben Wölfe, Luchse und Bären in großen, naturnahen Gehegen ohne sichtbare Zäune. Besucher beobachten die Tiere von Holzstegen und Aussichtstürmen aus. Manchmal sieht man sie stundenlang nicht – genau das sei gewollt, sagt der Parkleiter.""","e","Zoo sin rejas. La f es trampa.")]),
 (("Die neue Lust am Land","""Jahrzehntelang zogen junge Menschen vom Land in die Städte. Wer studieren oder Karriere machen wollte, verließ das Dorf. Inzwischen deutet sich eine Trendwende an. Seit einigen Jahren ziehen wieder mehr Menschen aus den Großstädten in ländliche Regionen, vor allem Familien mit Kindern und Menschen zwischen 30 und 50 Jahren.

Die Gründe sind vielfältig. Die Mieten in Städten wie München, Hamburg oder Frankfurt sind für viele kaum noch bezahlbar. Auf dem Land bekommt man für das gleiche Geld oft ein Haus mit Garten. Hinzu kommt, dass seit der Pandemie viele Beschäftigte zumindest teilweise von zu Hause arbeiten können und nicht mehr täglich ins Büro pendeln müssen. Und nicht zuletzt suchen viele nach mehr Ruhe, Natur und einem Gefühl von Gemeinschaft.

Anna und Felix Bergmann haben den Schritt vor zwei Jahren gewagt. Mit ihren beiden Kindern sind sie von Berlin in ein Dorf in der Uckermark gezogen, wo sie einen alten Bauernhof renoviert haben. Anna arbeitet als Übersetzerin von zu Hause aus, Felix fährt zweimal pro Woche in sein Büro in Berlin. „Wir haben es keine Sekunde bereut“, sagt Anna. „Die Kinder sind den ganzen Tag draußen, und wir kennen alle Nachbarn.“ Geschenkt wurde ihnen allerdings nichts. Fast ein Jahr lang wohnten sie auf einer Baustelle, im ersten Winter war nur die Küche beheizt. Als im Februar das Dach undicht wurde, standen am nächsten Morgen drei Nachbarn mit Leiter und Werkzeug vor der Tür.

Doch nicht alles ist ideal. Das Internet war anfangs so langsam, dass Anna kaum arbeiten konnte; erst nach einem Jahr wurde das Dorf ans Glasfasernetz angeschlossen. Der nächste Kinderarzt ist 30 Kilometer entfernt, und der Bus fährt nur zweimal am Tag. Ohne Auto geht hier nichts. Auch kulturelle Angebote vermissen die Bergmanns manchmal.

Für die Dörfer kann der Zuzug ein Segen sein. Schulen und Kitas, die schon vor der Schließung standen, haben wieder genug Kinder. Neue Bewohner gründen Cafés, Hofläden oder Coworking-Räume. Allerdings gibt es auch Spannungen. Manche Alteingesessene fühlen sich von den Zugezogenen überrollt, die mit städtischen Vorstellungen kommen und das Dorfleben verändern wollen. Zudem steigen durch die Nachfrage auch auf dem Land die Immobilienpreise. In einem Ort führte zum Beispiel die Beschwerde eines neuen Bewohners über die Kirchenglocken zu einem Streit, der monatelang dauerte.

Fachleute betonen, dass die Entwicklung nur gelingen kann, wenn die Infrastruktur mitwächst. Schnelles Internet, gute Verkehrsanbindungen und eine ausreichende medizinische Versorgung seien entscheidend, damit das Leben auf dem Land auch langfristig attraktiv bleibe."""),
  [("In den letzten Jahren …",["ziehen wieder mehr Menschen aus der Stadt aufs Land.","ziehen vor allem junge Studierende aufs Land.","verlassen immer mehr Familien die Dörfer."],"Sobre todo familias y gente de 30 a 50."),
   ("Ein Grund für den Umzug ist, dass …",["viele nicht mehr jeden Tag ins Büro müssen.","die Löhne auf dem Land höher sind.","es auf dem Land mehr Arbeitsplätze gibt."],"Teletrabajo."),
   ("Die Familie Bergmann …",["hatte am Anfang Probleme mit der Internetverbindung.","bereut den Umzug aufs Land inzwischen sehr.","kann ohne Auto gut leben."],"Internet lento el primer año."),
   ("Manche alte Dorfbewohner …",["haben das Gefühl, dass die Neuen zu viel verändern wollen.","freuen sich, dass die Preise für Häuser im Dorf steigen.","sind in die Stadt gezogen."],"Se sienten arrollados."),
   ("Laut Fachleuten ist entscheidend, dass …",["die Versorgung auf dem Land verbessert wird.","weniger Menschen aufs Land ziehen.","die Städte günstiger werden."],"Infraestructura: internet, transporte, médicos.")]),
 (["Gesprächskreis für Menschen, die sich einsam fühlen.",
   "Fahrradwerkstatt zum Selbermachen, Werkzeug vorhanden.",
   "Fernstudium Betriebswirtschaft berufsbegleitend.",
   "Tagesausflug: Weinberge an der Mosel, mit Weinprobe.",
   "Kinderschwimmkurs „Seepferdchen“, Anmeldung jetzt.",
   "Hilfe beim Ausfüllen von Behördenformularen.",
   "Möbelhaus: Küchenplanung kostenlos.",
   "Ferienhaus auf dem Bauernhof, Kinder dürfen mithelfen.",
   "Laufschuhe-Analyse auf dem Laufband.",
   "Ausbildung zum Lokführer – Quereinsteiger willkommen.",
   "Konzertabo für klassische Musik, 6 Abende.",
   "Babysitter-Vermittlung mit geprüften Betreuerinnen."],
  [("Sie möchten neben Ihrem Job einen Studienabschluss machen.","c","Estudios a distancia."),
   ("Sie verstehen den Antrag auf Wohngeld nicht.","f","Ayuda con formularios."),
   ("Ihr Sohn (5) soll schwimmen lernen.","e","Cursillo infantil."),
   ("Sie möchten Ihr Fahrrad selbst reparieren, haben aber kein Werkzeug.","b","Taller de autoservicio."),
   ("Sie haben seit dem Umzug kaum Kontakte und fühlen sich allein.","a","Grupo para personas solas."),
   ("Sie möchten beruflich etwas ganz Neues machen und lieben Züge.","j","Formación de maquinista."),
   ("Sie möchten Urlaub mit den Kindern machen, wo es Tiere gibt.","h","Casa en granja."),
   ("Sie gehen gern in Konzerte und möchten regelmäßig Karten haben.","k","Abono de conciertos."),
   ("Sie planen eine neue Küche.","g","Planificación gratis."),
   ("Sie suchen eine Haushaltshilfe für zwei Stunden pro Woche.","x","Hay canguros, no ayuda doméstica: x.")])),
]
TELC_B2_LESEN+=[
TB2(12,
 (["Wenn Eltern zu viel helfen",
   "Studenten brechen häufiger ab",
   "Ein Dorf voller Bücher",
   "Bibliotheken schließen am Wochenende",
   "Pflanzen statt Pillen?",
   "Apotheken verschwinden vom Land",
   "Der Wald als Klassenzimmer",
   "Wälder leiden unter Trockenheit",
   "Kunst aus dem 3D-Drucker",
   "Häuser aus dem Drucker"],
  [("""In der Nähe von Ingolstadt ist das erste Wohnhaus Deutschlands entstanden, dessen Wände ein riesiger 3D-Drucker Schicht für Schicht aus Beton gefertigt hat. Der Bau ging schneller als bei einem herkömmlichen Haus und verursachte weniger Abfall. Noch sind die Kosten allerdings hoch, und die Technik muss sich erst bewähren.""","j","Casas impresas. La i es trampa: no es arte."),
   ("""Sie rufen beim Professor an, wenn die Note schlecht ist, oder begleiten ihre Kinder zum Bewerbungsgespräch: Sogenannte Helikopter-Eltern sind kein Phänomen der Grundschule mehr. Hochschulen berichten, dass sich Eltern zunehmend in das Studium ihrer erwachsenen Kinder einmischen. Psychologen warnen, dass junge Menschen so nicht lernen, selbstständig zu werden.""","a","Padres que ayudan demasiado. La b no aparece."),
   ("""Immer mehr Menschen greifen bei leichten Beschwerden zu pflanzlichen Mitteln: Kamillentee bei Bauchweh, Baldrian bei Schlafproblemen. Ärzte halten das grundsätzlich für sinnvoll, warnen aber, dass auch pflanzliche Präparate Nebenwirkungen haben und mit anderen Medikamenten in Wechselwirkung treten können.""","e","¿Plantas en lugar de pastillas? La f no aparece."),
   ("""Das walisische Städtchen Hay-on-Wye hat rund 1.500 Einwohner – und über zwanzig Buchhandlungen. Antiquariate reihen sich aneinander, sogar in der alten Burg werden Bücher verkauft. Jedes Jahr kommen zum Literaturfestival Zehntausende Besucher. Nach diesem Vorbild gibt es inzwischen auch in Deutschland einige „Bücherdörfer“.""","c","Pueblo de libros. La d no aparece."),
   ("""Einmal pro Woche findet der Unterricht der Klasse 3b nicht im Schulgebäude, sondern im Stadtwald statt. Mathe wird mit Tannenzapfen geübt, im Sachunterricht bestimmen die Kinder Pflanzen und Tierspuren. Die Lehrerin beobachtet, dass sich die Kinder draußen besser konzentrieren und mehr miteinander sprechen.""","g","El bosque como aula. La h es trampa temática.")]),
 (("Wenn der Arzt per Video kommt","""Halsschmerzen, Hautausschlag oder eine Frage zum Rezept: Für viele Beschwerden muss man heute nicht mehr in eine Arztpraxis gehen. Seit einigen Jahren dürfen Ärztinnen und Ärzte in Deutschland ihre Patienten auch per Video behandeln. Was während der Pandemie einen Boom erlebte, ist inzwischen für viele Menschen selbstverständlich geworden. Man bucht einen Termin im Internet, klickt zur vereinbarten Zeit auf einen Link und sitzt kurz darauf dem Arzt gegenüber, zumindest auf dem Bildschirm. Das Rezept kommt anschließend direkt auf das Handy.

Die Vorteile liegen auf der Hand. Patienten sparen sich die Anfahrt und das Warten im vollen Wartezimmer, wo sie sich womöglich noch mit anderen Krankheiten anstecken. Besonders für Menschen auf dem Land, wo der nächste Facharzt oft weit entfernt ist, und für Berufstätige, die tagsüber kaum Zeit haben, ist die Videosprechstunde eine Erleichterung. Auch chronisch Kranke, die regelmäßig Kontrolltermine haben, profitieren.

Doch die Telemedizin hat Grenzen. Viele Untersuchungen sind per Video schlicht nicht möglich: Der Arzt kann weder die Lunge abhören noch den Bauch abtasten oder Blut abnehmen. „Die Videosprechstunde ist eine Ergänzung, kein Ersatz“, betont der Hausarzt Dr. Martin Krüger aus Leipzig. Er nutzt sie vor allem für Folgetermine, Befundbesprechungen und Krankschreibungen bei leichten Erkältungen. Bei unklaren Beschwerden bittet er die Patienten in die Praxis. Einmal, erzählt er, habe ihm eine Patientin nur einen harmlosen Husten beschrieben. Etwas an ihrer Atmung habe ihm nicht gefallen, und er habe sie noch am selben Tag zu sich gebeten. Es sei eine Lungenentzündung gewesen.

Kritiker weisen außerdem auf technische und soziale Hürden hin. Nicht alle Patienten haben ein geeignetes Gerät oder eine stabile Internetverbindung. Ältere Menschen, die die Telemedizin oft besonders gut gebrauchen könnten, sind mit der Technik häufig überfordert. Zudem gibt es Bedenken beim Datenschutz: Gesundheitsdaten sind besonders sensibel, und nicht alle Plattformen erfüllen die hohen Sicherheitsanforderungen.

Hinzu kommt, dass sich neue Anbieter auf dem Markt etablieren, die ausschließlich Online-Behandlungen anbieten. Patienten werden dort oft von Ärzten behandelt, die sie nicht kennen und die keinen Zugriff auf ihre Krankengeschichte haben. Ärzteverbände warnen, dass dadurch die Qualität der Versorgung leiden könne.

Trotz aller Einwände gehen Experten davon aus, dass die Telemedizin weiter wachsen wird. Entscheidend sei, sie sinnvoll in die bestehende Versorgung einzubinden – und dafür zu sorgen, dass niemand ausgeschlossen wird."""),
  [("Videosprechstunden …",["sind für viele Patienten inzwischen normal geworden.","sind erst seit der Pandemie erlaubt.","werden nur von Fachärzten angeboten."],"Se han vuelto habituales."),
   ("Besonders profitieren davon Menschen, die …",["weit von einem Facharzt entfernt wohnen.","aus Angst schon lange keinen Arzt mehr besucht haben.","keine Krankenversicherung haben."],"Zonas rurales."),
   ("Dr. Krüger nutzt die Videosprechstunde vor allem für …",["Termine, bei denen keine körperliche Untersuchung nötig ist.","alle neuen Patienten.","schwere Erkrankungen."],"Seguimientos y resfriados leves."),
   ("Ein Problem ist, dass gerade ältere Menschen …",["oft Schwierigkeiten mit der Technik haben.","lieber per Video behandelt werden.","keine Hilfe brauchen."],"Desbordados por la tecnología."),
   ("Ärzteverbände kritisieren reine Online-Anbieter, weil …",["die Ärzte dort die Vorgeschichte der Patienten nicht kennen.","sie zu teuer sind.","sie keine Rezepte ausstellen dürfen."],"Sin acceso al historial.")]),
 (["Hörgeräteakustiker: Hörtest kostenlos, auch Hausbesuche.",
   "Seminar „Konflikte im Team lösen“ für Führungskräfte.",
   "Gitarrenbau-Workshop: Bauen Sie Ihr eigenes Instrument.",
   "Nachbarschaftshilfe: Wir gehen mit Ihrem Hund Gassi.",
   "Kinderkochkurs in den Herbstferien, 8–12 Jahre.",
   "Ferienwohnung in Berlin-Mitte, ab drei Nächten.",
   "Vortrag „Testament richtig gestalten“, Eintritt frei.",
   "Klavier zu verschenken, nur Selbstabholung.",
   "Sprachkurs Italienisch für Fortgeschrittene, Niveau B2.",
   "Online-Nachhilfe Chemie für die Oberstufe.",
   "Reitbeteiligung gesucht: Pferd zwei Tage pro Woche.",
   "Second-Hand-Laden für Brautkleider."],
  [("Ihr Vater versteht im Gespräch immer weniger.","a","Prueba de audición."),
   ("In Ihrem Team gibt es ständig Streit, und Sie sind der Chef.","b","Conflictos en equipo."),
   ("Sie liegen nach einer Operation im Bett und können nicht mit Ihrem Hund raus.","d","Paseo de perros."),
   ("Sie reiten gern, können sich aber kein eigenes Pferd leisten.","k","Media pensión de caballo."),
   ("Sie möchten ein Instrument für Ihre Kinder, haben aber wenig Geld.","h","Piano gratis."),
   ("Ihre Tochter (10) möchte in den Ferien etwas Neues lernen und isst gern.","e","Cocina infantil."),
   ("Sie verbringen ein langes Wochenende in der Hauptstadt.","f","Apartamento en Berlín."),
   ("Sie möchten regeln, was nach Ihrem Tod mit Ihrem Vermögen passiert.","g","Charla sobre testamentos."),
   ("Sie sprechen schon gut Italienisch und möchten noch besser werden.","i","Italiano B2."),
   ("Sie suchen einen Anzug für Ihre Hochzeit.","x","La tienda es de vestidos de novia: x.")])),
TB2(13,
 (["Wenn Kinder ihre Eltern pflegen",
   "Pflegeheime suchen Personal",
   "Stadt bringt Leben in leere Läden",
   "Online-Handel wächst weiter",
   "Wenn der Kühlschrank mitdenkt",
   "Strom wird knapp",
   "Ein Stadion für den Klimaschutz",
   "Fußballfans protestieren",
   "Arbeiten, wo andere Urlaub machen",
   "Hotels in den Bergen geschlossen"],
  [("""Etwa eine halbe Million Kinder und Jugendliche in Deutschland kümmern sich regelmäßig um ein krankes Familienmitglied. Sie kaufen ein, kochen, helfen beim Anziehen oder geben Medikamente. Oft wissen Lehrer und Freunde nichts davon. Fachleute fordern mehr Unterstützung, denn viele dieser Kinder sind dauerhaft überfordert.""","a","Niños que cuidan a sus padres. La b no aparece."),
   ("""Weil in der Innenstadt immer mehr Geschäfte leer standen, hat die Stadt Hanau selbst mehrere Ladenlokale gemietet. Sie vermietet sie günstig an junge Unternehmen, Kunsthandwerker und soziale Projekte weiter. Die Idee: Die Innenstadt soll wieder lebendig werden.""","c","La ciudad alquila locales vacíos y los realquila. La d no es el tema."),
   ("""Ein Fußballverein in der zweiten Liga hat sein Stadion komplett auf erneuerbare Energien umgestellt. Auf dem Dach liefern Solarmodule Strom, Regenwasser wird für die Bewässerung des Rasens genutzt, und im Catering gibt es überwiegend vegetarische Gerichte. Die Fans reagierten überwiegend positiv.""","g","Estadio verde. La h es trampa: no hay protesta."),
   ("""Immer mehr Berufstätige verbinden Arbeit und Reisen: Sie mieten für einige Wochen eine Wohnung auf Mallorca oder in den Alpen und arbeiten von dort aus am Laptop. Einige Hotels haben sich bereits darauf eingestellt und bieten Arbeitsplätze mit schnellem Internet an. Arbeitsrechtlich ist das allerdings nicht immer unproblematisch.""","i","Trabajar donde otros veranean. La j no aparece."),
   ("""Moderne Kühlschränke erkennen, welche Lebensmittel bald ablaufen, und schicken eine Nachricht aufs Smartphone. Manche Modelle bestellen sogar automatisch Milch nach, wenn sie zur Neige geht. Verbraucherschützer sehen das kritisch: Die Geräte sammeln viele Daten über das Einkaufsverhalten.""","e","La nevera que piensa. La f no aparece.")]),
 (("Ein Leben ohne Bildschirm?","""Morgens als Erstes aufs Handy schauen, tagsüber am Computer arbeiten, abends eine Serie streamen: Die meisten Erwachsenen in Deutschland verbringen inzwischen mehr als zehn Stunden pro Tag vor Bildschirmen. Für immer mehr Menschen wird das zum Problem. Sie fühlen sich gestresst, schlafen schlecht und haben das Gefühl, kaum noch richtig abzuschalten.

Eine Gegenbewegung gewinnt deshalb an Zulauf: Digital Detox, also der bewusste Verzicht auf digitale Geräte für eine gewisse Zeit. Es gibt Hotels, in denen man sein Handy beim Einchecken abgeben muss, Wanderreisen ohne Internet und Apps – paradoxerweise –, die die Bildschirmzeit begrenzen. Manche Menschen legen jede Woche einen handyfreien Tag ein, andere verzichten für einen Monat ganz auf soziale Medien. Ein Lehrer aus Freiburg hat sich wieder einen Wecker, eine Armbanduhr und einen Stadtplan aus Papier gekauft. Anfangs habe er ständig in die leere Hosentasche gegriffen, erzählt er. Nach zwei Wochen sei das vorbei gewesen, und er habe in der Straßenbahn angefangen, wieder Bücher zu lesen.

Was bringt das? Studien zeigen, dass schon eine kurze Pause positive Effekte haben kann. In einem Experiment der Universität Bonn verzichteten Teilnehmende eine Woche lang auf Instagram und andere soziale Netzwerke. Danach fühlten sie sich zufriedener und weniger ängstlich als eine Vergleichsgruppe. Allerdings hielt der Effekt nur an, solange sie ihr Verhalten auch danach änderten. Wer nach der Pause zu den alten Gewohnheiten zurückkehrte, war bald wieder genauso gestresst wie vorher.

Psychologen raten daher weniger zu radikalen Auszeiten als zu dauerhaften kleinen Veränderungen. Benachrichtigungen ausschalten, das Handy nachts nicht im Schlafzimmer laden, beim Essen keine Geräte auf den Tisch legen – solche Regeln seien langfristig wirksamer als eine Woche im Kloster ohne WLAN. „Es geht nicht darum, Technik zu verteufeln“, sagt die Medienpsychologin Dr. Lisa Hartmann. „Es geht darum, sie bewusst zu nutzen, statt sich von ihr steuern zu lassen.“

Auch Arbeitgeber sind gefragt. In vielen Unternehmen gilt es noch immer als selbstverständlich, abends und am Wochenende E-Mails zu beantworten. Einige Firmen haben reagiert: Ein großer Autokonzern leitet E-Mails nach Feierabend nicht mehr an die Diensthandys weiter, in Frankreich gibt es sogar ein gesetzliches „Recht auf Nichterreichbarkeit“. Entscheidend ist aber auch das Vorbild der Vorgesetzten: Wenn die Chefin um elf Uhr nachts eine Nachricht verschickt, fühlen sich viele verpflichtet, sofort zu reagieren.

Ganz ohne Bildschirm wird es im modernen Leben kaum gehen. Doch die Frage, wie viel davon gut tut, stellen sich immer mehr Menschen."""),
  [("Viele Menschen haben das Gefühl, dass sie …",["wegen der vielen Bildschirmzeit nicht mehr abschalten können.","zu wenig Zeit am Computer verbringen.","ohne schnelles Internet zu Hause überhaupt nicht mehr arbeiten können."],"Estrés y mal sueño."),
   ("Beim Experiment der Universität Bonn …",["fühlten sich die Teilnehmenden nach dem Verzicht besser.","hatten die Teilnehmenden mehr Angst.","nutzten die Teilnehmenden danach überhaupt kein Handy mehr."],"Más satisfechos y menos ansiosos."),
   ("Der positive Effekt blieb nur, wenn …",["die Teilnehmenden ihr Verhalten dauerhaft änderten.","die Pause vom Internet deutlich länger als einen Monat dauerte.","die Teilnehmenden in ein Kloster gingen."],"Si cambiaban sus hábitos."),
   ("Dr. Hartmann empfiehlt, …",["Technik bewusster zu nutzen.","ganz auf das Smartphone zu verzichten.","regelmäßig Urlaub ohne Internet zu machen."],"Uso consciente."),
   ("In Frankreich …",["haben Beschäftigte das Recht, nach der Arbeit nicht erreichbar zu sein.","sind Diensthandys verboten.","dürfen Firmen ihren Beschäftigten überhaupt keine E-Mails mehr nach Hause schicken."],"«Recht auf Nichterreichbarkeit».")]),
 (["Sprachkurs Deutsch für Pflegekräfte, Fachwortschatz.",
   "Tauchkurs im Urlaub: Ägypten, Anfänger willkommen.",
   "Rechtsberatung für Selbstständige, Erstgespräch kostenlos.",
   "Mutter-Kind-Kur an der Ostsee, Beratung zum Antrag.",
   "Kleingartenverein: Parzelle mit Laube frei.",
   "Trauercafé: Austausch für Menschen, die jemanden verloren haben.",
   "Feuerwehr sucht Freiwillige ab 18 Jahren.",
   "Laptop-Reparatur: Akku- und Displaytausch.",
   "Schachclub: Training für Kinder und Erwachsene.",
   "Wanderreise ohne Handy: eine Woche im Allgäu.",
   "Wohnungsreinigung nach Umzug, Festpreis.",
   "Gesundheitskurs „Rücken stärken“ – Krankenkasse zahlt."],
  [("Sie sind Pflegekraft aus Brasilien und brauchen besseres Deutsch für den Beruf.","a","Alemán para cuidadores."),
   ("Sie fühlen sich als Mutter völlig erschöpft und brauchen eine Erholung mit Ihren Kindern.","d","Cura madre-hijo."),
   ("Sie möchten im Urlaub abschalten und eine Zeit lang nicht erreichbar sein.","j","Senderismo sin móvil."),
   ("Ihr Mann ist vor einem halben Jahr gestorben, und Sie fühlen sich allein mit Ihrer Trauer.","f","Café del duelo."),
   ("Sie möchten Ihre alte Wohnung vor der Übergabe sauber machen lassen.","k","Limpieza tras mudanza."),
   ("Sie haben Rückenschmerzen und möchten einen Kurs, der nichts kostet.","l","Lo paga la aseguradora."),
   ("Sie haben sich selbstständig gemacht und Ärger mit einem Kunden, der nicht zahlt.","c","Asesoría jurídica."),
   ("Sie möchten anderen Menschen in Notsituationen helfen.","g","Bomberos voluntarios."),
   ("Ihr Computer startet, aber der Bildschirm bleibt schwarz.","h","Reparación de portátiles."),
   ("Sie suchen einen Verein, in dem Sie Tischtennis spielen können.","x","Hay ajedrez, no tenis de mesa: x.")])),
]
TELC_B2_LESEN+=[
TB2(14,
 (["Eine Schule für Erwachsene, die nicht lesen können",
   "Kinder lesen immer weniger",
   "Weniger Fleisch, mehr Gemüse",
   "Fleischersatz wird billiger",
   "Wenn das Handy den Weg zeigt",
   "Wanderer verlaufen sich häufiger",
   "Ein Hotel nur für Fahrradfahrer",
   "Radwege in schlechtem Zustand",
   "Musikunterricht für alle",
   "Musikschulen haben Wartelisten"],
  [("""Etwa sechs Millionen Erwachsene in Deutschland können nicht richtig lesen und schreiben. Viele verstecken das jahrelang, aus Scham. In Abendkursen der Volkshochschulen lernen sie nun, was sie in der Schule verpasst haben. Der 52-jährige Bauarbeiter Klaus hat mit 50 angefangen. „Zum ersten Mal kann ich meinem Enkel ein Buch vorlesen“, sagt er.""","a","Adultos que aprenden a leer. La b es trampa temática."),
   ("""Immer mehr Menschen in Deutschland essen bewusst weniger Fleisch. Laut einer Umfrage bezeichnet sich fast die Hälfte der Befragten als „Flexitarier“. Besonders bei jüngeren Menschen ist der Fleischkonsum deutlich gesunken. Restaurants und Kantinen haben ihr Angebot an vegetarischen Gerichten entsprechend erweitert.""","c","Menos carne. La d (precio) no aparece."),
   ("""Wanderer, die sich nur auf das Smartphone verlassen, geraten in den Alpen immer häufiger in Not. Die Bergwacht berichtet von Fällen, in denen Apps Wege anzeigten, die längst gesperrt waren, oder in denen der Akku mitten auf der Tour leer war. Die Retter raten, immer eine Papierkarte dabeizuhaben.""","f","Senderistas que se pierden. La e es trampa: el móvil es la causa, no la idea."),
   ("""Am Rande des Elberadwegs hat ein Hotel eröffnet, das sich ganz auf Radreisende spezialisiert hat. Es gibt eine abschließbare Fahrradgarage, eine Werkstatt mit Werkzeug und Ersatzteilen und ein reichhaltiges Frühstück. Wer will, kann sich sein Gepäck zum nächsten Hotel transportieren lassen.""","g","Hotel para ciclistas. La h no aparece."),
   ("""Weil viele Familien sich Musikunterricht nicht leisten können, bekommt in Hamburg jedes Kind der ersten Klasse ein Jahr lang kostenlos ein Instrument und Unterricht. Das Programm wird von Stiftungen und der Stadt finanziert. Viele Kinder spielen danach weiter, einige sogar im Jugendorchester.""","i","Música para todos. La j no aparece.")]),
 (("Wenn Bewerber nicht mehr kommen","""Für Unternehmen in Deutschland war es lange selbstverständlich: Auf eine Stellenanzeige meldeten sich Dutzende Bewerber, und die Firma konnte sich den besten aussuchen. Diese Zeiten sind in vielen Branchen vorbei. Pflegeheime, Handwerksbetriebe, Restaurants und zunehmend auch Büros klagen darüber, dass sich auf offene Stellen kaum noch jemand bewirbt. Manche Lokale haben ihre Öffnungszeiten verkürzt oder schließen an zwei Tagen in der Woche, weil in der Küche oder im Service jemand fehlt.

Der wichtigste Grund ist der demografische Wandel. Die geburtenstarken Jahrgänge der Babyboomer gehen nach und nach in Rente, und es kommen deutlich weniger junge Menschen nach. Nach Berechnungen des Instituts für Arbeitsmarkt- und Berufsforschung wird die Zahl der Erwerbstätigen in den nächsten zehn Jahren um mehrere Millionen sinken, wenn nicht gegengesteuert wird.

Unternehmen müssen sich deshalb etwas einfallen lassen. Viele bieten inzwischen Leistungen, die früher undenkbar waren: Prämien für neue Mitarbeitende, Dienstfahrräder, Zuschüsse zur Kinderbetreuung oder eine Vier-Tage-Woche. Ein Bäckereibetrieb in Sachsen hat die Arbeitszeiten so umgestellt, dass niemand mehr vor fünf Uhr morgens anfangen muss – früher war Arbeitsbeginn um zwei Uhr. Seitdem hat er wieder genügend Bewerber. Ein Hotel an der Ostsee hat eigene Wohnungen für sein Personal gebaut, denn in der Ferienregion sind bezahlbare Zimmer kaum zu finden.

Auch die Art der Bewerbung verändert sich. Statt Anschreiben und Lebenslauf zu verlangen, setzen manche Firmen auf kurze Videos, Bewerbungen per Messenger oder Kennenlerntage, an denen Interessierte einfach vorbeikommen können. „Wer heute noch drei Wochen auf eine Eingangsbestätigung warten lässt, hat verloren“, sagt die Personalberaterin Sabine Lorenz. Ihrer Erfahrung nach vergleichen Interessierte heute sehr genau. Sie lesen im Internet, was frühere Beschäftigte über eine Firma schreiben, und stellen im Gespräch selbst kritische Fragen. Nicht jeder Personalchef hat sich daran schon gewöhnt.

Ein weiterer Ansatz ist die Zuwanderung. Deutschland hat die Regeln für ausländische Fachkräfte in den letzten Jahren gelockert. Doch in der Praxis gibt es noch viele Hürden: langwierige Visaverfahren, Probleme bei der Anerkennung von Abschlüssen und mangelnde Deutschkenntnisse. Viele ausländische Fachkräfte entscheiden sich deshalb für andere Länder, in denen die Verfahren schneller gehen.

Experten sind sich einig, dass es kein Patentrezept gibt. Neben Zuwanderung müssten auch Frauen, Ältere und Menschen mit Behinderung stärker in den Arbeitsmarkt einbezogen werden. Und nicht zuletzt seien bessere Bezahlung und Arbeitsbedingungen gerade in Berufen wie Pflege oder Gastronomie unverzichtbar."""),
  [("Viele Unternehmen …",["erhalten kaum noch Bewerbungen auf ihre Stellen.","haben zu viele Mitarbeitende.","stellen nur noch Teilzeitkräfte ein."],"Apenas se presenta nadie."),
   ("Die Zahl der Erwerbstätigen wird sinken, weil …",["viele ältere Menschen in Rente gehen und weniger junge nachkommen.","immer mehr gut ausgebildete Menschen zum Arbeiten dauerhaft ins Ausland ziehen.","die Wirtschaft schrumpft."],"Cambio demográfico."),
   ("Die Bäckerei in Sachsen …",["hat durch spätere Arbeitszeiten wieder Personal gefunden.","bezahlt inzwischen deutlich höhere Löhne als andere Bäckereien.","hat die Vier-Tage-Woche eingeführt."],"Ya nadie empieza antes de las cinco."),
   ("Laut Sabine Lorenz …",["müssen Unternehmen schnell auf Bewerbungen reagieren.","sind Videos keine gute Bewerbungsform.","sollten Bewerber bei der Suche mehr Geduld haben."],"Tres semanas sin respuesta = perdido."),
   ("Viele ausländische Fachkräfte entscheiden sich gegen Deutschland, weil …",["die Verfahren hier lange dauern.","die Löhne zu niedrig sind.","sie kein Englisch sprechen dürfen."],"Visados lentos y reconocimiento difícil.")]),
 (["Integrationskurs am Abend für Berufstätige.",
   "Begleitservice für Arztbesuche und Behördengänge.",
   "Graffiti-Workshop für Jugendliche, legale Wand vorhanden.",
   "Fotoservice: Passbilder sofort, biometrisch.",
   "Kinderwagen und Babyschale zu verleihen.",
   "Coaching für Wiedereinsteigerinnen nach der Elternzeit.",
   "Weinbergführung mit Verkostung, samstags.",
   "Sportabzeichen-Training für Erwachsene.",
   "Ferienwohnung mit Sauna im Bayerischen Wald.",
   "Bewerbungsfotos im Studio, auch Business-Porträts.",
   "Garten- und Landschaftsbau: Teichanlagen und Terrassen.",
   "Computerkurs für Seniorinnen, kleine Gruppen."],
  [("Sie brauchen für Ihren neuen Reisepass ein Foto.","d","Fotos de pasaporte."),
   ("Sie möchten nach drei Jahren mit den Kindern wieder in den Beruf zurück.","f","Coaching tras la baja parental."),
   ("Ihre Großmutter kann nicht mehr allein zum Arzt gehen.","b","Servicio de acompañamiento."),
   ("Ihr Sohn sprüht Bilder an Wände und hat schon Ärger mit der Polizei.","c","Graffiti legal."),
   ("Sie möchten einen Teich in Ihrem Garten anlegen lassen.","k","Paisajismo."),
   ("Sie arbeiten tagsüber und möchten Deutsch lernen.","a","Curso de integración por la noche."),
   ("Ihre Familie besucht Sie mit einem Baby für eine Woche.","e","Alquiler de carrito."),
   ("Sie möchten im Winter ein Wochenende entspannen.","i","Apartamento con sauna."),
   ("Sie möchten Ihre Fitness mit einer offiziellen Prüfung testen.","h","Insignia deportiva."),
   ("Sie suchen einen Kurs, in dem Sie Spanisch lernen können.","x","Ningún curso de español: x.")])),
TB2(15,
 (["Vom Hörsaal in die Backstube",
   "Studierende brauchen Nebenjobs",
   "Ein Dorf heizt mit der Sonne",
   "Heizkosten steigen weiter",
   "Kindern Zeit schenken",
   "Kitas schließen früher",
   "Wenn Möbel ein zweites Leben bekommen",
   "Möbelhäuser in der Krise",
   "Nachts unterwegs mit dem Bus",
   "Taxis werden teurer"],
  [("""Nach dem Master in Philosophie hat die 29-jährige Lena Brandt eine Ausbildung zur Bäckerin begonnen. Lange Arbeitstage an der Uni und unsichere Verträge hatten sie zermürbt. Heute steht sie um vier Uhr in der Backstube und ist zufriedener als je zuvor. „Am Ende des Tages sehe ich, was ich geschafft habe“, sagt sie.""","a","De la universidad a la panadería. La b no aparece."),
   ("""In einem Dorf in Schleswig-Holstein speist eine große Solarthermieanlage ein Nahwärmenetz, an das fast alle Häuser angeschlossen sind. Im Sommer wird überschüssige Wärme in einem riesigen Wasserspeicher gesammelt und im Winter genutzt. Die Bewohner zahlen dadurch deutlich weniger für Heizung als im Landesdurchschnitt.""","c","Calefacción solar. La d es lo contrario."),
   ("""Ein Verein in Nürnberg vermittelt ehrenamtliche Paten an Kinder, deren Eltern wenig Zeit haben – etwa weil sie im Schichtdienst arbeiten oder alleinerziehend sind. Die Paten gehen mit den Kindern in den Zoo, helfen bei den Hausaufgaben oder hören einfach zu. Viele Beziehungen bestehen über Jahre.""","e","Regalar tiempo a niños. La f no aparece."),
   ("""Ein alter Schrank, ein wackeliger Stuhl, ein zerkratzter Tisch: In einer Werkstatt in Leipzig werden ausrangierte Möbel restauriert, neu lackiert und weiterverkauft. Die Arbeit übernehmen Langzeitarbeitslose, die dabei handwerkliche Fähigkeiten erwerben. Die Möbel sind gefragt, vor allem bei jungen Leuten.""","g","Muebles con segunda vida. La h no aparece."),
   ("""Wer nach Mitternacht vom Konzert oder von der Kneipe nach Hause will, hat es in vielen Städten schwer. In Kassel fahren seit Kurzem am Wochenende Nachtbusse auf den wichtigsten Linien. Die Fahrgastzahlen übertreffen die Erwartungen, vor allem junge Menschen nutzen das Angebot.""","i","Buses nocturnos. La j es trampa.")]),
 (("Die Rückkehr der Wölfe","""Vor gut zwanzig Jahren wurde in Sachsen zum ersten Mal seit über einem Jahrhundert wieder ein Wolfsrudel in Deutschland nachgewiesen. Heute leben Schätzungen zufolge mehr als 1.500 Wölfe im Land, verteilt auf rund 180 Rudel, vor allem in Brandenburg, Sachsen und Niedersachsen. Für Naturschützer ist das ein großer Erfolg, für viele Landwirte und Schäfer dagegen ein wachsendes Problem.

Denn Wölfe greifen immer wieder Weidetiere an. Im vergangenen Jahr wurden nach offiziellen Zahlen mehr als 4.000 Schafe, Ziegen und Kälber getötet oder verletzt. Die betroffenen Tierhalter erhalten zwar eine Entschädigung, allerdings nur dann, wenn sie ihre Tiere vorschriftsmäßig geschützt haben, etwa mit hohen Elektrozäunen oder speziellen Herdenschutzhunden. Diese Maßnahmen sind teuer und arbeitsintensiv. Viele Schäfer, die ohnehin wenig verdienen, fühlen sich mit der Situation allein gelassen.

„Ich habe in einer Nacht zwölf Lämmer verloren“, erzählt der Schäfer Jens Hoppe aus der Lüneburger Heide. „Den Zaun hatte ich, aber der Wolf ist trotzdem darüber gesprungen.“ Hoppe überlegt, seinen Betrieb aufzugeben. Dabei sind Schafe für die Landschaftspflege wichtig: Sie halten Heideflächen und Deiche kurz und tragen so zum Naturschutz bei. Zu dem finanziellen Schaden komme die Belastung, die niemand bezahle. Seit dieser Nacht schlafe er schlecht, stehe bei jedem Geräusch auf und fahre noch einmal zur Weide hinaus. Seine Tochter, die den Hof eigentlich übernehmen wollte, sei sich inzwischen nicht mehr sicher.

Die Politik ringt um eine Lösung. Bisher ist der Wolf in der EU streng geschützt und darf nur in Ausnahmefällen getötet werden, etwa wenn ein einzelnes Tier wiederholt Schutzzäune überwindet. Mehrere Bundesländer fordern, den Schutzstatus zu lockern und Wölfe in Regionen mit vielen Angriffen gezielt zu bejagen. Naturschutzverbände lehnen das ab. Sie argumentieren, dass Abschüsse das Problem nicht lösen, weil sie die Struktur der Rudel zerstören und junge, unerfahrene Tiere dann eher leichte Beute suchen.

Wissenschaftler betonen, dass Menschen von Wölfen kaum gefährdet sind. Seit ihrer Rückkehr hat es in Deutschland keinen einzigen Angriff auf einen Menschen gegeben. Wölfe meiden in der Regel die Nähe zu Menschen. Problematisch werde es nur, wenn sie gefüttert würden und dadurch die Scheu verlören. Wer beim Spaziergang tatsächlich einem begegnet, soll stehen bleiben, laut sprechen und sich langsam zurückziehen. Hunde gehören in solchen Gebieten an die Leine.

Wie das Zusammenleben langfristig gelingen kann, ist offen. Klar ist nur, dass die Wölfe bleiben werden – und dass eine Lösung gefunden werden muss, die sowohl den Artenschutz als auch die Weidetierhaltung berücksichtigt."""),
  [("Heute leben in Deutschland …",["wieder deutlich über tausend Wölfe.","nur wenige einzelne Wölfe.","keine Wölfe mehr in Sachsen."],"Más de 1.500."),
   ("Schäfer bekommen eine Entschädigung, wenn …",["sie ihre Herde ausreichend gesichert hatten.","sie mehr als zehn Tiere verloren haben.","der Wolf erschossen wurde."],"Solo con protección reglamentaria."),
   ("Jens Hoppe …",["denkt darüber nach, nicht mehr als Schäfer zu arbeiten.","hatte keinen Zaun um seine Weide.","bekommt seit dem Angriff regelmäßig Hilfe von Naturschützern."],"Piensa dejar el negocio."),
   ("Naturschutzverbände befürchten, dass Abschüsse …",["dazu führen, dass junge Wölfe häufiger Nutztiere angreifen.","die Wölfe auf Dauer aggressiver und gefährlicher für Menschen machen.","zu teuer sind."],"Rompen la estructura de las manadas."),
   ("Für Menschen …",["geht von Wölfen nach bisherigen Erfahrungen kaum eine Gefahr aus.","sind Wölfe sehr gefährlich.","ist es verboten, in Wolfsgebieten zu wandern."],"Ningún ataque registrado.")]),
 (["Seminar „Selbstständig als Grafikdesigner“.",
   "Einkaufsservice für Menschen in Quarantäne oder Krankheit.",
   "Klettersteigkurs in den Alpen, Ausrüstung inklusive.",
   "Kinderfriseur mit Spielecke.",
   "Fundbüro der Stadt: Öffnungszeiten erweitert.",
   "Steuererklärung für Rentner: Beratung im Seniorentreff.",
   "Hausflohmarkt im ganzen Viertel, Sonntag.",
   "Pilates für Männer, abends.",
   "Musical-Reise nach Hamburg mit Hotel.",
   "Gesprächsgruppe für pflegende Angehörige.",
   "Vermietung von Partyzelten und Bierbänken.",
   "Gitarrenkurs für Kinder ab 7."],
  [("Sie haben Ihren Regenschirm im Bus vergessen.","e","Oficina de objetos perdidos."),
   ("Ihr Vater (72) bekommt Rente und weiß nicht, ob er Steuern zahlen muss.","f","Declaración para jubilados."),
   ("Sie liegen mit Grippe im Bett und haben nichts mehr zu essen.","b","Servicio de compras."),
   ("Sie möchten sich als Designerin selbstständig machen.","a","Seminario para diseñadores."),
   ("Sie feiern im Garten mit 80 Gästen und brauchen Sitzplätze.","k","Carpas y bancos."),
   ("Ihr Sohn (4) weint jedes Mal beim Haareschneiden.","d","Peluquería infantil."),
   ("Sie möchten alte Sachen verkaufen, ohne weit zu gehen.","g","Mercadillo en el barrio."),
   ("Sie möchten in den Bergen klettern, haben aber keine Erfahrung.","c","Curso de vía ferrata."),
   ("Sie pflegen Ihre Mutter und möchten mit anderen darüber sprechen.","j","Grupo de cuidadores."),
   ("Ihre Tochter (5) möchte Geige spielen.","x","Guitarra desde 7: x.")])),
]
TELC_B2_LESEN+=[
TB2(16,
 (["Leben auf dem Wasser",
   "Hochwasser bedroht Häuser",
   "Wenn Kinder kein Taschengeld bekommen",
   "Jugendliche sparen mehr als früher",
   "Ein Kino zieht um",
   "Kinos kämpfen ums Überleben",
   "Treppensteigen statt Fitnessstudio",
   "Aufzüge werden modernisiert",
   "Der Bauernhof im Hochhaus",
   "Gemüse wird teurer"],
  [("""In Berlin wächst Salat in einem ehemaligen Bürogebäude. Auf mehreren Etagen stehen Regale mit Pflanzen, die unter LED-Lampen und ohne Erde gedeihen. Das Wasser wird im Kreislauf geführt, Pestizide sind nicht nötig. Die Ernte geht an Restaurants und Supermärkte in der Nähe.""","i","Granja vertical. La j no aparece."),
   ("""Trotz Inflation legen junge Menschen in Deutschland mehr Geld zur Seite als noch vor zehn Jahren. Laut einer Umfrage spart fast die Hälfte der 14- bis 24-Jährigen regelmäßig, viele für Führerschein, Reisen oder die erste eigene Wohnung. Sparkassen beobachten auch ein wachsendes Interesse an Aktien.""","d","Los jóvenes ahorran más. La c es trampa."),
   ("""Kinos in vielen Städten haben weniger Besucher als vor der Pandemie. Hohe Energiekosten und die Konkurrenz durch Streamingdienste setzen ihnen zu. Einige Betreiber setzen nun auf besondere Erlebnisse: Kino mit Abendessen, Vorführungen mit Live-Musik oder Filmabende für Senioren am Nachmittag.""","f","Cines luchan por sobrevivir. La e es inventada."),
   ("""Wer im Alltag regelmäßig die Treppe statt den Aufzug nimmt, tut seiner Gesundheit viel Gutes. Eine Studie aus Kanada zeigt, dass schon wenige Stockwerke am Tag die Ausdauer verbessern und das Risiko für Herzkrankheiten senken. Einige Unternehmen haben ihre Treppenhäuser deshalb bewusst freundlich gestaltet.""","g","Subir escaleras. La h no aparece."),
   ("""In Hamburg leben einige Hundert Menschen dauerhaft auf Hausbooten. Die schwimmenden Häuser haben Küche, Bad und Heizung, manche sogar eine Dachterrasse. Die Liegeplätze sind allerdings rar und teuer, und die Wartelisten lang. Wer einmal auf dem Wasser gewohnt hat, will meist nicht mehr zurück.""","a","Vivir en el agua. La b es trampa temática.")]),
 (("Mehr als nur ein Spiel","""Für Millionen Menschen in Deutschland sind Videospiele ein selbstverständlicher Teil der Freizeit. Laut dem Branchenverband spielt mehr als die Hälfte der Bevölkerung zumindest gelegentlich – und zwar längst nicht nur Jugendliche. Das Durchschnittsalter der Spielenden liegt inzwischen bei über 37 Jahren, und fast die Hälfte sind Frauen.

Trotzdem haben Videospiele in der öffentlichen Diskussion oft einen schlechten Ruf. Sie gelten als Zeitverschwendung, machen angeblich süchtig oder aggressiv. Die Forschung zeichnet allerdings ein differenzierteres Bild. Einen direkten Zusammenhang zwischen gewalthaltigen Spielen und realer Gewalt konnten Studien bisher nicht überzeugend nachweisen. Dagegen zeigen mehrere Untersuchungen, dass bestimmte Spiele räumliches Denken, Reaktionsfähigkeit und Problemlösung fördern können.

Auch in anderen Bereichen werden Spiele genutzt. In der Medizin helfen sie Schlaganfallpatienten bei der Rehabilitation, in Schulen werden sogenannte Serious Games eingesetzt, um komplexe Themen wie Klimawandel oder Geschichte anschaulich zu vermitteln. Unternehmen trainieren mit Simulationen ihre Mitarbeitenden. In einem Seniorenheim in Nürnberg wird jeden Mittwoch vor dem Fernseher gekegelt. Gespielt wird mit einem Controller, den man wie eine Kugel schwingt, und auch wer im Rollstuhl sitzt, kann mitmachen. Die Stimmung sei besser als bei jedem anderen Angebot, berichtet eine Pflegerin.

Gleichzeitig gibt es reale Risiken. Die Weltgesundheitsorganisation hat „Gaming Disorder“ als Krankheit anerkannt. Betroffene verlieren die Kontrolle über ihr Spielverhalten, vernachlässigen Schule, Arbeit und Freundschaften und spielen weiter, obwohl ihnen das schadet. Experten schätzen, dass in Deutschland etwa drei Prozent der Jugendlichen betroffen sind. Kritisch sehen Fachleute auch sogenannte Lootboxen – virtuelle Überraschungspakete, die man für echtes Geld kauft und deren Inhalt vom Zufall abhängt. Sie erinnern stark an Glücksspiel.

Für Eltern ist es oft schwer, das richtige Maß zu finden. Medienpädagogen raten, sich für die Spiele der Kinder zu interessieren, statt sie pauschal zu verbieten. „Wer gemeinsam spielt, versteht, was Kinder daran fasziniert, und kann besser Grenzen setzen“, sagt die Medienpädagogin Julia Wendt. Wichtig seien klare Absprachen über Spielzeiten und das Beachten der Altersfreigaben. Statt mitten in einer spannenden Szene den Stecker zu ziehen, sollte man lieber vereinbaren, dass nach dem nächsten Level Schluss ist. Das erspare beiden Seiten viel Ärger.

Wie bei vielen Medien kommt es also auf das Wie und Wie viel an. Videospiele sind weder Teufelszeug noch reines Wundermittel – sondern ein Teil der Kultur, der ernst genommen werden will."""),
  [("Die Menschen, die Videospiele spielen, …",["sind im Durchschnitt Erwachsene.","sind fast ausschließlich Männer.","sind meistens Jugendliche."],"Media de más de 37 años."),
   ("Laut der Forschung …",["ist nicht belegt, dass gewalthaltige Spiele zu Gewalt führen.","machen alle Spiele aggressiv.","haben Spiele keine positiven Wirkungen."],"No se ha demostrado relación directa."),
   ("„Serious Games“ werden eingesetzt, um …",["schwierige Inhalte verständlich zu machen.","Geld zu verdienen.","Kinder in ihrer Freizeit zu unterhalten."],"Temas complejos de forma clara."),
   ("Lootboxen werden kritisiert, weil sie …",["Ähnlichkeit mit Glücksspiel haben.","zu teuer sind.","nur für Erwachsene sind."],"Contenido al azar por dinero real."),
   ("Julia Wendt rät Eltern, …",["sich mit den Spielen ihrer Kinder zu beschäftigen.","ihren Kindern Videospiele unter der Woche zu verbieten.","ihren Kindern keine Grenzen zu setzen."],"Jugar juntos para entender y poner límites.")]),
 (["Hausnotruf: Hilfe auf Knopfdruck, rund um die Uhr.",
   "Kinderkleiderbasar, Annahme am Freitag.",
   "Workshop „Podcast selbst produzieren“.",
   "Gartenmöbel aus Holz nach Maß.",
   "Betreuter Spieleabend für Jugendliche, gratis.",
   "Ferienkurs Mathematik für die Oberstufe.",
   "Stadtführung auf Englisch, täglich 11 Uhr.",
   "Verkehrsrechtsanwalt: Bußgeld, Führerscheinentzug.",
   "Haushaltsauflösung und Entrümpelung.",
   "Zumba-Kurs, Probestunde kostenlos.",
   "Babysitterkurs mit Zertifikat, ab 14 Jahren.",
   "Vermittlung von Au-pairs aus dem Ausland."],
  [("Ihre Mutter lebt allein und ist schon zweimal gestürzt.","a","Teleasistencia."),
   ("Sie möchten Ihre Erfahrungen als Koch in einer eigenen Sendung im Internet teilen.","c","Taller de podcasts."),
   ("Sie haben einen Strafzettel bekommen und sollen den Führerschein abgeben.","h","Abogado de tráfico."),
   ("Ihre Gäste aus den USA möchten die Stadt kennenlernen.","g","Visita en inglés."),
   ("Ihr Sohn hat im Sommer Zeit und möchte sich auf das Abitur vorbereiten.","f","Matemáticas en vacaciones."),
   ("Die Wohnung Ihrer verstorbenen Tante muss geräumt werden.","i","Vaciado de pisos."),
   ("Ihre Tochter (15) möchte auf Kinder aufpassen und Geld verdienen.","k","Curso de canguro."),
   ("Sie suchen eine junge Person aus dem Ausland, die bei Ihnen wohnt und auf die Kinder aufpasst.","l","Au-pairs."),
   ("Sie möchten Tanzen ausprobieren, ohne gleich zu bezahlen.","j","Zumba con clase de prueba gratis."),
   ("Sie möchten Ihren alten Esstisch reparieren lassen.","x","Hacen muebles de jardín nuevos, no reparan: x.")])),
TB2(17,
 (["Schulessen aus der eigenen Küche",
   "Kantinen schließen",
   "Neue Hoffnung für alte Bahnstrecken",
   "Bahn erhöht die Preise",
   "Wenn Haustiere ins Heim müssen",
   "Tierheime sind überfüllt",
   "Lernen im Alter hält jung",
   "Senioren meiden das Internet",
   "Ein Leben für den Leuchtturm",
   "Leuchttürme werden abgeschaltet"],
  [("""Nach der Pandemie haben sich viele Menschen Hunde und Katzen angeschafft. Nun geben viele ihre Tiere wieder ab, weil sie keine Zeit mehr haben oder die Kosten zu hoch sind. Die Tierheime in Deutschland sind überlastet, manche nehmen keine Tiere mehr auf. Der Tierschutzbund fordert einen verpflichtenden Sachkundenachweis für Tierhalter.""","f","Refugios llenos. La e es trampa."),
   ("""Statt Essen von einem Großcaterer zu beziehen, kocht eine Gesamtschule in Bielefeld jetzt selbst. Eine Köchin und zwei Helferinnen bereiten jeden Tag frische Mahlzeiten zu, häufig mit Gemüse aus der Region. Die Kinder dürfen bei der Planung des Speiseplans mitreden. Seitdem essen deutlich mehr Schüler in der Mensa.""","a","Comida escolar casera. La b no aparece."),
   ("""Zahlreiche Bahnstrecken auf dem Land wurden in den vergangenen Jahrzehnten stillgelegt. Jetzt sollen einige wieder in Betrieb genommen werden. Das Bundesverkehrsministerium hat dafür ein Förderprogramm aufgelegt. Bürgerinitiativen, die seit Jahren für ihre Strecken kämpfen, sehen sich bestätigt.""","c","Reactivar líneas. La d no aparece."),
   ("""Wer im Alter eine neue Sprache oder ein Instrument lernt, hält sein Gehirn fit. Das zeigt eine Studie mit über 1.000 Menschen zwischen 60 und 85 Jahren. Die Teilnehmenden, die regelmäßig etwas Neues lernten, schnitten in Gedächtnistests deutlich besser ab als die Vergleichsgruppe.""","g","Aprender rejuvenece. La h no aparece."),
   ("""Seit über dreißig Jahren kümmert sich Hans Petersen ehrenamtlich um den Leuchtturm auf einer kleinen Nordseeinsel. Er führt Besucher die 160 Stufen hinauf, erzählt Geschichten von Schiffbrüchen und repariert, was kaputtgeht. Leuchtfeuer gibt es längst automatisch, aber der Turm sei für die Insel ein Symbol, sagt er.""","i","Vida dedicada al faro. La j es trampa.")]),
 (("Die stille Revolution im Supermarkt","""Wer heute in einen Supermarkt geht, erlebt immer häufiger eine Neuerung: Statt an der Kasse in der Schlange zu stehen, scannen Kundinnen und Kunden ihre Waren selbst und bezahlen am Automaten. In manchen Filialen kann man die Produkte sogar schon beim Einkaufen mit dem Smartphone erfassen und am Ausgang einfach bezahlen. Einige Testmärkte verzichten ganz auf Kassen: Kameras und Sensoren erkennen, was jemand aus dem Regal nimmt, und buchen den Betrag automatisch vom Konto ab. In einem kleinen Ort in Hessen, in dem es jahrelang kein Geschäft mehr gab, steht heute eine Art großer Container mit Lebensmitteln, den man mit einer Karte öffnet.

Für die Handelsketten liegen die Vorteile auf der Hand. Sie sparen Personalkosten und können längere Öffnungszeiten anbieten, auch nachts oder am Sonntag, wo das rechtlich zulässig ist. Angesichts des Fachkräftemangels im Einzelhandel sehen viele Unternehmen in der Automatisierung eine Notwendigkeit. Kunden schätzen vor allem die Zeitersparnis, besonders wenn sie nur wenige Artikel kaufen.

Doch die Entwicklung stößt auch auf Kritik. Gewerkschaften befürchten, dass Tausende Arbeitsplätze an der Kasse verloren gehen. Die Unternehmen widersprechen: Die Beschäftigten würden nicht entlassen, sondern übernähmen andere Aufgaben, etwa in der Beratung oder beim Auffüllen der Regale. Ob das langfristig so bleibt, ist allerdings fraglich.

Ein weiteres Problem sind Diebstähle. Studien aus Großbritannien zeigen, dass an Selbstbedienungskassen deutlich mehr Waren nicht bezahlt werden – teils absichtlich, teils aus Versehen. Einige Händler haben deshalb Kontrollen eingeführt oder die Zahl der Artikel begrenzt, die man selbst scannen darf. Ganz neu ist das nicht: Schon früher wurde aus teuren Avocados an der Waage gelegentlich eine billigere Obstsorte. Ehrliche Kunden ärgern sich dagegen, wenn ihre Tasche am Ausgang kontrolliert wird, obwohl sie alles richtig gemacht haben.

Nicht zuletzt stellt sich die Frage, wer bei der Digitalisierung auf der Strecke bleibt. Ältere Menschen oder Personen, die mit Technik wenig vertraut sind, fühlen sich an den Automaten oft überfordert. Für viele ist der kurze Plausch mit der Kassiererin außerdem einer der wenigen sozialen Kontakte am Tag. In den Niederlanden hat eine Supermarktkette deshalb eigens „Plauderkassen“ eingerichtet, an denen sich die Mitarbeitenden bewusst Zeit für ein Gespräch nehmen.

Experten gehen davon aus, dass sich die Selbstbedienung weiter durchsetzen wird. Ganz verschwinden werden die klassischen Kassen aber wohl nicht – zumindest so lange nicht, wie es Kundinnen und Kunden gibt, die darauf Wert legen."""),
  [("In einigen Testmärkten …",["wird der Einkauf automatisch erfasst, ohne dass man an eine Kasse muss.","gibt es keine Kameras.","können Kunden nur bar bezahlen."],"Cámaras y sensores."),
   ("Die Handelsketten setzen auf Selbstbedienung, unter anderem weil …",["sie nicht genug Personal finden.","die Kunden es verlangen.","es gesetzlich vorgeschrieben ist."],"Escasez de personal."),
   ("Die Unternehmen behaupten, dass Kassenkräfte …",["andere Tätigkeiten im Markt übernehmen.","nach der Umstellung entlassen werden.","in andere Branchen wechseln."],"Asesoramiento y reposición."),
   ("An Selbstbedienungskassen …",["wird häufiger nicht bezahlt als an normalen Kassen.","gibt es weniger Diebstähle.","darf man nur wenige Artikel kaufen."],"Más hurtos; algunos limitan artículos, no todos."),
   ("Die „Plauderkassen“ in den Niederlanden sollen …",["Menschen, die Kontakt suchen, ein Gespräch ermöglichen.","schneller sein als Automaten.","älteren Menschen in Ruhe erklären, wie die Technik funktioniert."],"Tiempo para charlar.")]),
 (["Sprachcafé Arabisch–Deutsch, jeden Mittwoch.",
   "Kochkurs „Schnelle Küche für Berufstätige“.",
   "Physiotherapie mit Hausbesuchen.",
   "Kinder-Uni: Vorlesungen für 8- bis 12-Jährige.",
   "Tagesfahrt zum Weihnachtsmarkt nach Nürnberg.",
   "Fahrradcodierung gegen Diebstahl durch die Polizei.",
   "Malerarbeiten zum Festpreis, auch Treppenhäuser.",
   "Tierheim sucht Gassigeher für das Wochenende.",
   "Seniorenwohnungen mit Service, barrierefrei.",
   "Volleyballverein sucht Spielerinnen, alle Niveaus.",
   "Beratung zur Patientenverfügung, kostenlos.",
   "Kurs für werdende Väter: Wickeln, Baden, Tragen."],
  [("Sie haben nach der Arbeit wenig Zeit, möchten aber gesund kochen.","b","Cocina rápida."),
   ("Ihr Vater kann nach einem Sturz nicht zur Praxis fahren und braucht Therapie.","c","Fisio a domicilio."),
   ("Sie wohnen in der Stadt und möchten mit einem Hund spazieren gehen, haben aber keinen.","h","Paseadores para el refugio."),
   ("Sie werden bald Vater und fühlen sich unsicher.","l","Curso para futuros padres."),
   ("Ihr neues E-Bike soll besser vor Dieben geschützt werden.","f","Marcado de bicis."),
   ("Ihre Nichte (10) ist sehr neugierig und interessiert sich für Wissenschaft.","d","Universidad infantil."),
   ("Sie möchten Ihre Arabischkenntnisse im Gespräch verbessern.","a","Café de idiomas."),
   ("Ihre Eltern suchen eine kleine Wohnung, in der sie bei Bedarf Hilfe bekommen.","i","Viviendas para mayores con servicio."),
   ("Sie möchten im Dezember mit Freundinnen einen Ausflug machen.","e","Mercado navideño."),
   ("Sie möchten Ihre Küche neu einrichten lassen.","x","Hay pintores, no cocinas: x.")])),
]
TELC_B2_LESEN+=[
TB2(18,
 (["Wenn die Rente nicht reicht",
   "Rentner reisen mehr",
   "Die Stadt der Fahrräder",
   "Fahrraddiebe werden gefasst",
   "Kunst im Krankenhaus",
   "Ärzte fordern mehr Personal",
   "Ein Café für Menschen mit Behinderung",
   "Gastronomie sucht Auszubildende",
   "Weniger Müll an Schulen",
   "Schüler protestieren für das Klima"],
  [("""In einem Café in Augsburg arbeiten Menschen mit und ohne Behinderung gemeinsam. Sie bedienen, kochen und backen Kuchen. Für viele der Mitarbeitenden ist es die erste Stelle außerhalb einer Werkstatt. Die Gäste kommen nicht aus Mitleid, sondern weil Essen und Atmosphäre stimmen, sagt die Leiterin.""","g","Café inclusivo. La h no aparece."),
   ("""In den Fluren einer Klinik in Dresden hängen Bilder junger Künstler, und regelmäßig spielen Musikerinnen in der Eingangshalle. Patienten und Personal berichten, dass die Atmosphäre freundlicher geworden ist. Studien deuten darauf hin, dass Kunst sogar die Genesung unterstützen kann.""","e","Arte en el hospital. La f es trampa."),
   ("""Immer mehr Rentnerinnen und Rentner sind auf Unterstützung angewiesen. Die Zahl der Menschen über 65, die zusätzlich Grundsicherung beziehen, hat sich in zehn Jahren fast verdoppelt. Besonders betroffen sind Frauen, die wegen Kindererziehung und Teilzeit nur geringe Rentenansprüche haben.""","a","La pensión no llega. La b no aparece."),
   ("""Eine Gesamtschule in Köln hat Einwegbecher, Plastikflaschen und Alufolie aus der Mensa verbannt. Die Schülerinnen und Schüler bringen eigene Trinkflaschen und Brotdosen mit. Die Müllmenge hat sich innerhalb eines Jahres halbiert. Die Idee stammt von der Schülervertretung.""","i","Menos basura en la escuela. La j es trampa."),
   ("""In Münster werden mehr Wege mit dem Fahrrad zurückgelegt als mit dem Auto. Die Stadt hat ein dichtes Netz an Radwegen, eine riesige Fahrradgarage am Bahnhof und sogar eigene Ampeln für Radfahrer. Viele Besucher staunen über die Masse an Rädern in der Innenstadt.""","c","La ciudad de las bicis. La d no aparece.")]),
 (("Leben mit künstlicher Intelligenz","""Sie schreibt Texte, beantwortet Fragen, übersetzt in Sekunden und erstellt Bilder auf Knopfdruck: Künstliche Intelligenz ist in kurzer Zeit im Alltag vieler Menschen angekommen. Laut einer Umfrage nutzt inzwischen etwa die Hälfte der Deutschen zumindest gelegentlich KI-Anwendungen – im Beruf, in der Schule oder privat. Der eine lässt sich aus den Resten im Kühlschrank ein Rezept vorschlagen, die andere übt mit dem Programm für ein Vorstellungsgespräch auf Spanisch.

In vielen Berufen verändert die Technik bereits die Arbeit. Juristinnen lassen sich Verträge zusammenfassen, Programmierer bekommen Vorschläge für ihren Code, Ärzte nutzen KI, um Röntgenbilder auszuwerten. Unternehmen versprechen sich davon mehr Effizienz und weniger Routinearbeit. Gleichzeitig wächst die Sorge, dass Arbeitsplätze verloren gehen könnten. Ökonomen gehen allerdings davon aus, dass sich viele Berufe eher verändern als verschwinden werden.

In den Schulen hat die KI eine lebhafte Debatte ausgelöst. Schülerinnen und Schüler können sich Hausaufgaben und Aufsätze in Minuten erstellen lassen. Manche Lehrkräfte reagieren mit Verboten, andere integrieren die Technik bewusst in den Unterricht. „Wir müssen den Jugendlichen beibringen, die Ergebnisse kritisch zu prüfen“, sagt die Lehrerin Anja Roth aus Stuttgart. „Die KI macht Fehler und erfindet manchmal Dinge, die überzeugend klingen, aber falsch sind.“ In ihrer Klasse lässt sie die Jugendlichen deshalb Fehler suchen. Einmal habe das Programm einen Schriftsteller erfunden, der angeblich in Stuttgart gelebt habe, mit Geburtsjahr, Lebenslauf und drei Romanen. Die Klasse habe eine ganze Stunde gebraucht, um zu beweisen, dass es ihn nie gegeben hat.

Auch ethische Fragen stehen im Raum. KI-Systeme werden mit riesigen Datenmengen trainiert, darunter Texte und Bilder, deren Urheber nicht gefragt wurden. Künstlerinnen und Autoren fordern deshalb eine Vergütung. Zudem können KI-Systeme Vorurteile übernehmen, die in ihren Trainingsdaten enthalten sind, etwa wenn sie bei Bewerbungen Frauen benachteiligen. Und täuschend echte gefälschte Bilder und Videos erschweren es, Wahrheit und Fälschung zu unterscheiden.

Die Europäische Union hat als erste Region der Welt ein umfassendes Gesetz zur Regulierung künstlicher Intelligenz beschlossen. Es teilt KI-Anwendungen nach ihrem Risiko ein und verbietet manche ganz, etwa Systeme, die Menschen nach ihrem Verhalten bewerten. Kritiker aus der Wirtschaft befürchten, dass die Regeln Innovation bremsen, Verbraucherschützer halten sie dagegen für zu lasch.

Fest steht: Die Technik wird bleiben. Entscheidend ist, wie die Gesellschaft mit ihr umgeht."""),
  [("Laut einer Umfrage …",["nutzt etwa jeder zweite Deutsche KI-Anwendungen.","lehnen die meisten Deutschen KI ab.","nutzen fast nur junge Menschen unter dreißig KI."],"La mitad, al menos a veces."),
   ("Ökonomen erwarten, dass …",["sich viele Berufe durch KI wandeln werden.","die meisten Berufe verschwinden.","KI keine Auswirkungen auf den Arbeitsmarkt hat."],"Cambiarán más que desaparecer."),
   ("Anja Roth meint, dass Schüler …",["lernen müssen, KI-Ergebnisse zu überprüfen.","keine KI benutzen sollten.","mit Hilfe von KI in allen Fächern bessere Noten bekommen."],"Revisar críticamente."),
   ("Künstler und Autoren fordern, dass …",["sie für die Nutzung ihrer Werke bezahlt werden.","KI verboten wird.","KI ihre Werke nicht kopiert."],"Remuneración."),
   ("Das EU-Gesetz …",["ordnet KI-Systeme nach ihrer Gefährlichkeit ein.","verbietet bis auf wenige Ausnahmen alle KI-Anwendungen.","wird von allen Seiten begrüßt."],"Clasificación por riesgo; críticas de ambos lados.")]),
 (["Selbsthilfegruppe für Menschen mit Tinnitus.",
   "Urlaub auf dem Segelschiff: Mitsegeln ohne Vorkenntnisse.",
   "Second-Hand-Laden für Sportausrüstung.",
   "Mietwagen für Umzüge: Transporter ab 49 €.",
   "Workshop „Fake News erkennen“ für Jugendliche.",
   "Beratung für Existenzgründerinnen.",
   "Kurs „Erste Schritte mit KI“ für Berufstätige.",
   "Wohnungsbörse für Studierende.",
   "Tierarzt-Notdienst am Wochenende.",
   "Reparaturcafé für Elektrogeräte.",
   "Theaterabo für Schulklassen zum Sonderpreis.",
   "Singkreis für Senioren, ohne Notenkenntnisse."],
  [("Sie hören ständig ein Pfeifen im Ohr und möchten sich mit anderen Betroffenen austauschen.","a","Grupo de tinnitus."),
   ("Ihr Hund hat am Sonntag hohes Fieber.","i","Veterinario de urgencias."),
   ("Sie möchten Ihr Wissen über neue Technologien für den Beruf erweitern.","g","Primeros pasos con IA."),
   ("Ihre Klasse möchte mehrmals im Jahr ins Theater gehen.","k","Abono escolar."),
   ("Ihr Sohn soll lernen, falsche Nachrichten im Internet zu durchschauen.","e","Taller de bulos."),
   ("Sie brauchen günstige Skier für den ersten Winterurlaub.","c","Material deportivo usado."),
   ("Sie ziehen in eine andere Stadt und haben viele Möbel.","d","Furgoneta."),
   ("Ihre Kaffeemaschine ist kaputt, und Sie möchten keine neue kaufen.","j","Reparación."),
   ("Sie möchten als Frau ein eigenes Unternehmen gründen.","f","Asesoría para emprendedoras."),
   ("Sie suchen eine Wohnung für Ihre Familie mit drei Kindern.","x","La bolsa es para estudiantes: x.")])),
TB2(19,
 (["Ein Dorf ohne Autos",
   "Benzin wird knapp",
   "Ruhe für die Ohren",
   "Lärm macht krank",
   "Wenn Großstädter Bauern werden",
   "Höfe finden keine Nachfolger",
   "Weniger Zucker in Getränken",
   "Neue Steuer auf Süßigkeiten",
   "Ein Hostel für Obdachlose",
   "Wohnungslosigkeit nimmt zu"],
  [("""Nach Angaben der Bundesarbeitsgemeinschaft Wohnungslosenhilfe haben in Deutschland über 600.000 Menschen keine eigene Wohnung – deutlich mehr als vor zehn Jahren. Die meisten leben in Notunterkünften oder bei Bekannten, Zehntausende auf der Straße. Als Gründe nennen die Sozialverbände vor allem die stark gestiegenen Mieten.""","j","La falta de vivienda aumenta. La i es trampa."),
   ("""Auf der Nordseeinsel Juist sind Autos seit jeher verboten. Gäste kommen mit der Fähre, Gepäck wird mit Pferdekutschen transportiert, Einheimische fahren Rad. Für die Touristen ist gerade die Ruhe ein Grund, die Insel zu besuchen.""","a","Pueblo sin coches. La b no aparece."),
   ("""Wer dauerhaft an einer stark befahrenen Straße oder in der Einflugschneise eines Flughafens wohnt, hat ein höheres Risiko für Bluthochdruck und Herzinfarkt. Das belegen mehrere Studien. Experten fordern deshalb mehr Lärmschutz, etwa durch Tempolimits, leisere Fahrbahnbeläge und Nachtflugverbote.""","d","El ruido enferma. La c es lo contrario."),
   ("""Getränkehersteller in Großbritannien haben den Zuckergehalt ihrer Limonaden deutlich reduziert, nachdem die Regierung eine Abgabe auf stark gezuckerte Getränke eingeführt hatte. In Deutschland setzt man bisher auf freiwillige Vereinbarungen – mit geringerem Erfolg, wie eine Studie zeigt.""","g","Menos azúcar en bebidas. La h es trampa: no es sobre dulces."),
   ("""Immer mehr Menschen aus der Stadt steigen in die Landwirtschaft ein, ohne aus einer Bauernfamilie zu stammen. Sie übernehmen kleine Höfe, bauen Gemüse an und verkaufen direkt an Kunden in der Region. Oft sind sie gut ausgebildet und setzen auf ökologische Methoden.""","e","Urbanitas que se hacen agricultores. La f es el contexto.")]),
 (("Ehrenamt im Wandel","""Rund 29 Millionen Menschen in Deutschland engagieren sich ehrenamtlich – in Sportvereinen, bei der Feuerwehr, in der Flüchtlingshilfe, in Kirchengemeinden oder im Naturschutz. Ohne sie würde vieles im gesellschaftlichen Leben nicht funktionieren. Doch die Art, wie Menschen sich engagieren, verändert sich.

Viele Vereine klagen über Nachwuchsprobleme. Vor allem für Vorstandsämter finden sich kaum noch Freiwillige. Wer Kassenwart oder Vorsitzender wird, übernimmt Verantwortung, muss sich um Versicherungen, Steuern und Datenschutz kümmern und ist oft über Jahre gebunden. „Die Bürokratie schreckt viele ab“, sagt Petra Lange, die seit zwanzig Jahren einen Turnverein in Hannover leitet. „Ich verbringe mehr Zeit mit Formularen als in der Turnhalle.“

Gleichzeitig wollen sich viele Menschen durchaus engagieren – nur anders. Statt sich dauerhaft an einen Verein zu binden, bevorzugen sie zeitlich begrenzte Projekte: einmal beim Stadtlauf helfen, für ein paar Monate Nachhilfe geben, bei einer Pflanzaktion mitmachen. Plattformen im Internet vermitteln solche Einsätze. Fachleute sprechen von einem Wandel vom „Pflicht-Ehrenamt“ zum „Projekt-Ehrenamt“. Der Student Emre Kaya zum Beispiel hat im vergangenen Jahr alte Menschen beim Umgang mit dem Smartphone unterstützt, im Zoo Unterschriften gesammelt und bei einem Filmfestival Karten kontrolliert. „Ich weiß oft nicht, wo ich in sechs Monaten wohne“, sagt er. „Da kann ich niemandem etwas für fünf Jahre versprechen.“

Diese Entwicklung stellt traditionelle Vereine vor Herausforderungen. Ein Fußballverein kann seine Jugendmannschaften nicht mit Trainern betreuen, die nur ein paar Wochen bleiben. Einige Vereine haben deshalb ihre Strukturen verändert: Sie teilen Vorstandsaufgaben auf mehrere Personen auf, bieten Schulungen an oder stellen hauptamtliche Kräfte für die Verwaltung ein. Andere schließen sich mit Nachbarvereinen zusammen. Bei zwei Vereinen, die sich seit Generationen auf dem Fußballplatz als Gegner gegenüberstanden, war das für manche Mitglieder nicht leicht zu akzeptieren.

Auch die Politik hat das Problem erkannt. Die sogenannte Ehrenamtspauschale, ein steuerfreier Betrag für Freiwillige, wurde erhöht. In manchen Bundesländern gibt es eine Ehrenamtskarte, die Vergünstigungen in Museen oder Schwimmbädern bietet. Kritiker halten das jedoch für zu wenig. Sie fordern vor allem weniger Bürokratie und mehr Anerkennung – etwa bei der Rente oder bei Bewerbungen.

Petra Lange will trotz allem weitermachen. „Wenn ich sehe, wie die Kinder bei uns turnen und Freundschaften schließen, weiß ich, wofür ich das mache“, sagt sie. „Aber irgendwann brauche ich jemanden, der übernimmt.\""""),
  [("Viele Vereine haben Schwierigkeiten, …",["Menschen für Leitungsaufgaben zu finden.","in jedem Jahr genug neue Mitglieder zu bekommen.","ihre Räume zu bezahlen."],"Cargos directivos."),
   ("Petra Lange beklagt, dass …",["sie sich viel mit Verwaltungsaufgaben beschäftigen muss.","zu wenige Kinder in den Verein kommen.","sie für ihre Arbeit im Verein schon seit Jahren nicht bezahlt wird."],"Más formularios que gimnasio."),
   ("Viele Menschen engagieren sich heute lieber …",["für kurze, klar begrenzte Projekte.","viele Jahre in festen Vereinsämtern.","gar nicht mehr."],"«Projekt-Ehrenamt»."),
   ("Einige Vereine haben reagiert, indem sie …",["Aufgaben auf mehrere Schultern verteilen.","nur noch Erwachsene aufnehmen.","ihre Mitgliedsbeiträge deutlich erhöhen."],"Reparten la directiva, forman, contratan administración."),
   ("Kritiker fordern vor allem, dass …",["Ehrenamtliche weniger Papierkram haben.","Ehrenamtliche ein Gehalt bekommen.","die Ehrenamtskarte abgeschafft wird."],"Menos burocracia y más reconocimiento.")]),
 (["Treffpunkt für Alleinerziehende, mit Kinderbetreuung.",
   "Wanderung mit Lamas, 2 Stunden.",
   "Mietrechtsberatung für Studierende, kostenlos.",
   "Vortrag „Sicher im Netz“ für Seniorinnen und Senioren.",
   "Kurs „Gebärdensprache für Kinder“.",
   "Freiwilligenagentur: Ehrenamt für ein paar Stunden.",
   "Fahrradreparatur-Kurs für Frauen.",
   "Hofladen: Eier, Milch und Gemüse direkt vom Bauern.",
   "Musikschule: Schlagzeug für Jugendliche.",
   "Pflegekurs für Angehörige: Grundlagen der Pflege zu Hause.",
   "Möbelspende: Wir holen kostenlos ab.",
   "Reisebüro: Kreuzfahrten im Mittelmeer."],
  [("Sie möchten sich engagieren, aber nicht dauerhaft verpflichten.","f","Voluntariado puntual."),
   ("Sie erziehen Ihr Kind allein und suchen Kontakt zu Menschen in derselben Lage.","a","Punto de encuentro."),
   ("Ihr Vermieter will die Kaution nicht zurückzahlen, und Sie studieren.","c","Asesoría para estudiantes."),
   ("Sie möchten frische Lebensmittel aus der Region kaufen.","h","Tienda de la granja."),
   ("Ihr Sohn (14) möchte in einer Band spielen.","i","Batería para jóvenes."),
   ("Sie ziehen ins Ausland und wollen Ihre Möbel loswerden.","k","Recogida de muebles."),
   ("Ihre Mutter kommt bald aus dem Krankenhaus, und Sie wollen sie zu Hause versorgen.","j","Curso para cuidadores."),
   ("Sie möchten mit Ihren Kindern ein besonderes Naturerlebnis haben.","b","Senderismo con llamas."),
   ("Ihr Opa möchte wissen, wie er sich vor Betrug per E-Mail schützt.","d","Seguridad en la red para mayores."),
   ("Sie möchten im Urlaub eine Rundreise durch Skandinavien mit dem Bus machen.","x","El reisebüro solo tiene cruceros: x.")])),
TB2(20,
 (["Wenn Bücher wandern",
   "Buchpreise steigen",
   "Der Garten auf dem Supermarktdach",
   "Supermärkte verlängern Öffnungszeiten",
   "Sport hilft gegen Depressionen",
   "Psychotherapeuten fehlen",
   "Mit dem Zug zum Skifahren",
   "Skipässe werden teurer",
   "Ein Leben ohne Smartphone",
   "Jugendliche wollen weniger online sein"],
  [("""Wer im Bücherschrank am Marktplatz ein Buch findet, darf es mitnehmen – und später woanders wieder hineinstellen. In ganz Deutschland gibt es inzwischen Tausende solcher offenen Bücherschränke, oft in alten Telefonzellen. Manche Bücher reisen so durch mehrere Städte.""","a","Libros que viajan. La b no aparece."),
   ("""Regelmäßige Bewegung kann bei leichten bis mittelschweren Depressionen ähnlich gut wirken wie Medikamente. Das zeigt eine Auswertung von über 200 Studien. Besonders wirksam waren Laufen, Krafttraining und Yoga. Ärzte betonen aber, dass Sport bei schweren Depressionen eine Therapie nicht ersetzt.""","e","Deporte contra la depresión. La f no aparece."),
   ("""Auf dem Dach eines Supermarkts in Berlin wachsen Kräuter, Salat und Tomaten, die unten im Markt verkauft werden. Der Transportweg beträgt genau ein Stockwerk. Außerdem leben auf dem Dach Fische, deren Wasser die Pflanzen düngt.""","c","Huerto en el tejado. La d no aparece."),
   ("""Immer mehr Wintersportler reisen mit der Bahn in die Alpen. Einige Skigebiete in Österreich bieten Pakete an, bei denen Zugticket, Skipass und Gepäcktransport zusammen gebucht werden können. Die Nachfrage ist so groß, dass zusätzliche Züge eingesetzt werden.""","g","En tren a esquiar. La h es trampa."),
   ("""Laut einer Studie wünscht sich fast jeder zweite Jugendliche, weniger Zeit am Handy zu verbringen. Viele fühlen sich unter Druck gesetzt, ständig erreichbar zu sein, und vergleichen sich mit anderen in sozialen Netzwerken. Trotzdem gelingt es nur wenigen, ihr Verhalten tatsächlich zu ändern.""","j","Jóvenes quieren estar menos conectados. La i es exagerada.")]),
 (("Die Wiederentdeckung der Nachbarschaft","""Viele Jahre galt die Nachbarschaft in Großstädten als etwas, das man eher vermeidet als sucht. Man grüßte sich im Treppenhaus, wenn überhaupt, und kannte oft nicht einmal den Namen der Person, die nebenan wohnte. Doch in den letzten Jahren hat sich etwas verändert. Immer mehr Menschen wünschen sich Kontakt zu ihren Nachbarn – und organisieren ihn selbst. Manchmal genügt dafür ein kleiner Anlass: ein Paket, das man für jemanden angenommen hat, oder ein Stromausfall, bei dem sich plötzlich alle mit Kerzen im Flur treffen.

Ein wichtiger Antrieb war die Pandemie. Als Geschäfte geschlossen waren und ältere Menschen ihre Wohnungen nicht verlassen sollten, hängten viele Bewohner Zettel in den Treppenhäusern auf und boten an, für andere einzukaufen. Aus diesen spontanen Hilfsangeboten entstanden in vielen Vierteln dauerhafte Netzwerke. Online-Plattformen, auf denen sich Nachbarn vernetzen können, verzeichneten in dieser Zeit einen enormen Zuwachs.

Heute nutzen Millionen Menschen solche Plattformen. Sie verleihen Werkzeug, verschenken Möbel, suchen Babysitter oder organisieren Straßenfeste. In Leipzig hat eine Gruppe von Nachbarn einen ungenutzten Hinterhof in einen Gemeinschaftsgarten verwandelt. In München teilen sich die Bewohner eines Wohnblocks ein Lastenrad. „Man spart Geld, schont Ressourcen und lernt nebenbei Menschen kennen“, sagt die Initiatorin. Nicht alles klappt auf Anhieb. In dem Garten gab es zunächst Diskussionen darüber, wer im Sommer gießt und ob die Tomaten allen gehören oder nur denen, die sie gepflanzt haben. Inzwischen hängt am Tor ein Plan, an den sich die meisten halten.

Soziologen sehen darin eine Reaktion auf zunehmende Vereinzelung. In Deutschland lebt inzwischen in fast jedem zweiten Haushalt nur eine Person. Familie und Freunde wohnen oft weit weg. Die Nachbarschaft kann hier eine wichtige Lücke füllen, gerade im Alter oder in schwierigen Lebensphasen.

Allerdings funktioniert das nicht überall gleich gut. In Vierteln mit hoher Fluktuation, in denen Menschen nur wenige Jahre wohnen, entstehen seltener stabile Beziehungen. Auch sprachliche und kulturelle Unterschiede können Barrieren sein. Und nicht jeder möchte engen Kontakt: Manche Menschen schätzen gerade die Anonymität der Großstadt.

Einige Städte unterstützen Nachbarschaftsinitiativen inzwischen gezielt, etwa mit Quartiersmanagern, die Projekte begleiten, oder mit Räumen, in denen sich Bewohner treffen können. Fachleute betonen jedoch, dass gute Nachbarschaft nicht verordnet werden kann. Sie entsteht dort, wo Menschen aufeinander zugehen."""),
  [("In den letzten Jahren …",["suchen mehr Stadtbewohner aktiv Kontakt zu ihren Nachbarn.","ziehen mehr Menschen in Großstädte.","kennen sich Nachbarn weniger als früher."],"Lo organizan ellos mismos."),
   ("Während der Pandemie …",["entstanden in vielen Vierteln Hilfsnetzwerke, die bis heute bestehen.","wurden Nachbarschaftsplattformen verboten.","halfen in den meisten Nachbarschaften vor allem ältere Menschen den jüngeren."],"Redes duraderas."),
   ("Die Bewohner in München …",["nutzen gemeinsam ein Transportfahrrad.","haben einen Garten angelegt.","organisieren jedes Jahr ein Straßenfest."],"Comparten una bici de carga."),
   ("Soziologen erklären das Interesse an Nachbarschaft mit …",["der wachsenden Zahl allein lebender Menschen.","steigenden Mieten.","dem Wunsch nach mehr Anonymität."],"Casi la mitad de hogares unipersonales."),
   ("In Vierteln, in denen viele Menschen nur kurz wohnen, …",["entstehen weniger feste Kontakte.","gibt es mehr Nachbarschaftsinitiativen.","sind die Menschen besonders hilfsbereit."],"Alta rotación.")]),
 (["Jugendfeuerwehr sucht Mitglieder ab 10 Jahren.",
   "Stadtführung „Kriminalgeschichten der Altstadt“, abends.",
   "Sprachkurs Deutsch B2 mit Prüfungsvorbereitung.",
   "Second-Hand-Brillen für Bedürftige, Optiker am Markt.",
   "Laufgruppe für Schwangere und junge Mütter.",
   "Lastenrad-Verleih für Nachbarn, kostenlos.",
   "Schreibtisch im Coworking-Space, tageweise.",
   "Hilfe bei Bewerbungen für Menschen über 50.",
   "Escape Room für Gruppen bis 6 Personen.",
   "Steuerberatung für Kleinunternehmer.",
   "Nähkurs für Anfänger: Kleidung selbst machen.",
   "Klavierstimmer, auch am Wochenende."],
  [("Sie möchten Ihre Einkäufe ohne Auto transportieren.","f","Bici de carga gratis."),
   ("Sie arbeiten selbstständig und brauchen ab und zu einen ruhigen Arbeitsplatz.","g","Coworking por días."),
   ("Sie sind 56 und suchen nach langer Zeit eine neue Stelle.","h","Candidaturas para mayores de 50."),
   ("Ihr Sohn (11) möchte bei Bränden helfen.","a","Bomberos juveniles."),
   ("Sie möchten Ihre Kleider selbst nähen.","k","Costura."),
   ("Sie brauchen eine Brille, haben aber kaum Geld.","d","Gafas de segunda mano."),
   ("Sie müssen bald eine Deutschprüfung auf B2-Niveau ablegen.","c","Alemán B2."),
   ("Sie möchten mit Kollegen einen ungewöhnlichen Teamausflug machen.","i","Escape room."),
   ("Ihr Klavier klingt seit dem Umzug falsch.","l","Afinador."),
   ("Sie möchten nach der Geburt wieder schwimmen gehen.","x","Hay grupo de running, no natación: x.")])),
]
