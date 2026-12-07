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
 (("Mit 60 noch einmal neu anfangen","""Als Monika Brandt mit 59 Jahren ihren Job als Sachbearbeiterin bei einer Versicherung verlor, glaubte sie nicht, noch einmal eine feste Stelle zu finden. Das Unternehmen hatte ihre Abteilung nach einer Fusion aufgelöst, und auf ihre Bewerbungen bekam sie fast nur Absagen – oder gar keine Antwort. „Man hat mir das Gefühl gegeben, zum alten Eisen zu gehören“, erinnert sie sich. „Dabei fühlte ich mich überhaupt nicht alt.“

Heute, drei Jahre später, arbeitet Monika Brandt als Alltagsbegleiterin in einem Seniorenheim in Kassel. Sie liest den Bewohnern vor, geht mit ihnen spazieren, organisiert Spielenachmittage und hört zu, wenn jemand reden möchte. Die Weiterbildung, die sie dafür benötigte, dauerte nur wenige Monate und wurde von der Agentur für Arbeit finanziert. „Ich verdiene weniger als früher“, sagt sie, „aber ich gehe jeden Morgen gern zur Arbeit. Das war bei der Versicherung schon lange nicht mehr so.“

Fälle wie ihrer sind kein Einzelfall. Der Anteil der Beschäftigten über 55 ist in Deutschland in den vergangenen zwanzig Jahren deutlich gestiegen. Das hat mehrere Gründe: Das Rentenalter wurde schrittweise angehoben, viele ältere Menschen sind gesünder als früher, und angesichts des Fachkräftemangels sind Unternehmen zunehmend bereit, auch ältere Bewerber einzustellen. Trotzdem haben es Arbeitslose über 55 nach wie vor schwer. Sie bleiben im Durchschnitt deutlich länger ohne Job als jüngere.

Arbeitsmarktforscher sehen die Ursachen vor allem in Vorurteilen. Ältere Beschäftigte gelten als weniger flexibel, häufiger krank und teurer. Studien widerlegen das weitgehend: Zwar sind ältere Arbeitnehmer im Durchschnitt etwas länger krank, dafür aber seltener. Sie wechseln seltener den Arbeitgeber und bringen Erfahrung mit, die gerade in Krisensituationen wertvoll ist. Auch die Annahme, sie könnten mit neuer Technik nicht umgehen, trifft in dieser Allgemeinheit nicht zu.

Einige Unternehmen haben das erkannt und werben gezielt um ältere Bewerber. Ein Logistikkonzern in Nordrhein-Westfalen etwa bietet spezielle Teilzeitmodelle für Menschen ab 60 an, ein Möbelhaus setzt in der Kundenberatung bewusst auf erfahrene Mitarbeitende. „Unsere Kunden schätzen es, von jemandem beraten zu werden, der selbst schon mehrere Wohnungen eingerichtet hat“, sagt die Filialleiterin.

Für Monika Brandt war der Neuanfang trotz allem kein leichter Weg. Die ersten Wochen im neuen Beruf seien emotional anstrengend gewesen, vor allem der Umgang mit schwer kranken Bewohnern. Geholfen habe ihr der Austausch mit Kolleginnen, die ähnliche Erfahrungen gemacht hätten. Bis zur Rente möchte sie bleiben – und vielleicht danach als Ehrenamtliche weitermachen."""),
  [("Nach dem Verlust ihrer Stelle …",["fühlte sich Monika Brandt von Arbeitgebern zu alt eingeschätzt.","wollte Monika Brandt früher in Rente gehen.","fand Monika Brandt schnell eine neue Arbeit."],"«zum alten Eisen» = la daban por demasiado mayor."),
   ("Ihre heutige Tätigkeit …",["macht ihr mehr Freude als ihre frühere Arbeit.","wird besser bezahlt als die frühere.","erforderte eine lange Ausbildung."],"Gana menos, pero va contenta; la formación fue de pocos meses."),
   ("Ältere Arbeitslose …",["brauchen im Durchschnitt länger, um eine neue Stelle zu finden.","werden heute genauso schnell eingestellt wie jüngere.","sind häufiger krank als jüngere."],"Siguen más tiempo en paro."),
   ("Laut Studien …",["sind ältere Beschäftigte zwar länger, aber weniger oft krank.","können ältere Menschen schlechter mit Technik umgehen.","wechseln ältere Menschen häufiger die Stelle."],"Bajas más largas pero menos frecuentes."),
   ("In den ersten Wochen im neuen Beruf …",["war für sie besonders die Arbeit mit sehr kranken Menschen belastend.","hatte sie Probleme mit ihren Kolleginnen.","wollte sie wieder aufhören."],"El trato con residentes muy enfermos; los compañeros la ayudaron.")]),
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
 (("Der lange Weg zur Anerkennung","""Als Dr. Rania Haddad vor sechs Jahren aus Syrien nach Deutschland kam, hatte sie bereits zehn Jahre als Kinderärztin in Damaskus gearbeitet. Doch ihr Abschluss wurde hier zunächst nicht anerkannt. Bevor sie wieder als Ärztin praktizieren durfte, musste sie Deutsch auf hohem Niveau lernen, eine Fachsprachprüfung ablegen und eine sogenannte Kenntnisprüfung bestehen, in der überprüft wurde, ob ihr Wissen deutschen Standards entspricht. „Fast vier Jahre hat das gedauert“, erzählt die 44-Jährige. „In dieser Zeit habe ich als Reinigungskraft und später als Pflegehelferin gearbeitet.“

Ihr Fall ist typisch. Jedes Jahr kommen Tausende ausländische Fachkräfte nach Deutschland, deren Qualifikationen hier nicht automatisch gelten. Besonders in reglementierten Berufen wie Medizin, Pflege oder Lehramt ist der Weg zur Anerkennung lang und kompliziert. Zuständig sind je nach Beruf und Bundesland unterschiedliche Behörden, die Verfahren unterscheiden sich, und viele Antragsteller wissen nicht, wo sie anfangen sollen.

Dabei ist der Bedarf enorm. In Krankenhäusern, Pflegeheimen und Schulen fehlen Zehntausende Fachkräfte. Die Bundesregierung hat deshalb in den vergangenen Jahren mehrere Gesetze verabschiedet, die die Anerkennung beschleunigen sollen. Seit Kurzem können Antragsteller zum Beispiel schon im Herkunftsland mit dem Verfahren beginnen, und in vielen Fällen ist eine teilweise Anerkennung möglich, sodass man unter Aufsicht arbeiten kann, während man fehlende Kenntnisse nachholt.

Kritiker bemängeln jedoch, dass sich in der Praxis wenig geändert habe. Die Behörden seien überlastet, Bearbeitungszeiten von über einem Jahr keine Seltenheit. Hinzu kommen hohe Kosten: Für Übersetzungen, Beglaubigungen, Prüfungen und Sprachkurse müssen Antragsteller oft mehrere Tausend Euro aufbringen. Nicht alle können sich das leisten. Manche geben auf und arbeiten dauerhaft unter ihrer Qualifikation, etwa als Taxifahrer oder in der Gastronomie.

Für Rania Haddad hat sich die Mühe gelohnt. Seit zwei Jahren arbeitet sie in einer Kinderklinik in Hannover und hat gerade die Facharztprüfung bestanden. Sie engagiert sich inzwischen in einem Verein, der andere Zugewanderte beim Anerkennungsverfahren berät. „Viele verlieren auf dem Weg den Mut“, sagt sie. „Ich möchte ihnen zeigen, dass es möglich ist – und ihnen die Fehler ersparen, die ich gemacht habe.“"""),
  [("Bevor Dr. Haddad als Ärztin arbeiten durfte, …",["musste sie unter anderem ihr medizinisches Wissen nachweisen.","musste sie noch einmal Medizin studieren.","arbeitete sie bereits als Assistenzärztin."],"La Kenntnisprüfung comprobaba sus conocimientos."),
   ("Das Anerkennungsverfahren ist schwierig, weil …",["je nach Beruf und Region verschiedene Stellen zuständig sind.","es nur in Berlin durchgeführt wird.","die meisten Anträge abgelehnt werden."],"Distintas autoridades y procedimientos."),
   ("Die neuen Gesetze ermöglichen es, …",["unter Aufsicht zu arbeiten, während man Lücken schließt.","ohne Deutschkenntnisse zu arbeiten.","die Prüfungen ganz zu überspringen."],"Reconocimiento parcial."),
   ("Kritiker weisen darauf hin, dass …",["das Verfahren für viele Antragsteller zu teuer ist.","die Gesetze zu streng sind.","es genug Fachkräfte gibt."],"Miles de euros en traducciones y pruebas."),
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
 (("Die Stadt der Zukunft wird grün","""Wer an einem heißen Sommertag durch die Innenstadt von Frankfurt läuft, spürt den Unterschied sofort: Auf versiegelten Plätzen aus Beton und Asphalt staut sich die Hitze, während es unter den Bäumen im Park mehrere Grad kühler ist. Messungen zeigen, dass die Temperatur in dicht bebauten Stadtvierteln nachts bis zu zehn Grad höher sein kann als im Umland. Fachleute sprechen vom „Wärmeinsel-Effekt“.

Mit dem Klimawandel wird dieses Problem dringlicher. Hitzewellen treten häufiger auf und dauern länger. Für ältere Menschen, Kleinkinder und chronisch Kranke kann das lebensgefährlich sein. Nach Schätzungen des Robert-Koch-Instituts sind in Deutschland in den vergangenen Sommern jeweils mehrere Tausend Menschen an den Folgen von Hitze gestorben.

Städte reagieren mit unterschiedlichen Maßnahmen. Paris hat Hunderte Schulhöfe entsiegelt und mit Bäumen und Wasserflächen in „Klimainseln“ verwandelt, die an heißen Tagen auch für Anwohner geöffnet sind. Wien setzt auf Sprühnebelanlagen und mobile Bäume in Pflanzkübeln. In Deutschland fördern viele Kommunen Dach- und Fassadenbegrünungen, die nicht nur kühlen, sondern auch Regenwasser speichern.

Allerdings stoßen diese Maßnahmen an Grenzen. Bäume brauchen Jahrzehnte, bis sie genügend Schatten spenden, und in heißen Sommern benötigen sie selbst viel Wasser. Viele junge Stadtbäume sind in den Dürrejahren eingegangen. Zudem ist der Platz in den Innenstädten knapp: Unter vielen Straßen verlaufen Leitungen, die keine tiefen Wurzeln zulassen. Und nicht zuletzt kosten Begrünungsprojekte Geld, das vielen Kommunen fehlt.

Experten fordern deshalb, Hitzeschutz schon bei der Stadtplanung mitzudenken. Neue Wohnviertel sollten so angelegt werden, dass kühle Luft aus dem Umland ungehindert in die Stadt strömen kann. Helle Fassaden und Dächer reflektieren das Sonnenlicht, statt es aufzunehmen. Auch kleinere Maßnahmen können helfen: In mehreren Städten gibt es inzwischen Karten, die kühle Orte wie Kirchen, Bibliotheken oder Museen verzeichnen, in denen sich Menschen an heißen Tagen aufhalten können.

Eines ist klar: Die Anpassung an die Hitze wird zu einer der großen Aufgaben der kommenden Jahrzehnte. Wie gut Städte sie bewältigen, entscheidet mit darüber, ob sie lebenswert bleiben."""),
  [("Der „Wärmeinsel-Effekt“ bedeutet, dass …",["es in Städten deutlich wärmer ist als in der Umgebung.","es in Parks wärmer ist als auf Plätzen.","Städte im Winter wärmer sind."],"Hasta diez grados más por la noche."),
   ("Hitze ist besonders gefährlich für …",["Menschen mit gesundheitlichen Risiken.","Sportler.","Menschen, die im Freien arbeiten."],"Mayores, niños pequeños y enfermos crónicos."),
   ("In Paris …",["wurden Schulhöfe in kühle Orte umgestaltet.","gibt es Sprühnebelanlagen.","wurden mobile Bäume aufgestellt."],"Patios convertidos en «islas climáticas»; la niebla es Viena."),
   ("Probleme bei der Begrünung entstehen unter anderem, weil …",["unter den Straßen oft kein Platz für Wurzeln ist.","Bäume in der Stadt zu schnell wachsen.","die Bürger dagegen sind."],"Tuberías bajo las calles."),
   ("Experten empfehlen, …",["den Hitzeschutz bereits beim Bau neuer Viertel zu berücksichtigen.","nur noch dunkle Dächer zu bauen.","Menschen bei Hitze in Museen zu schicken."],"Planificarlo desde el principio; los mapas son una medida menor.")]),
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

Die ersten Wochen waren die schwersten. Weber meldete sich von allen Newslettern der Online-Shops ab, löschte die Apps von ihrem Handy und mied Einkaufsstraßen. „Ich habe gemerkt, wie oft ich aus reiner Gewohnheit eingekauft habe“, sagt sie. Statt neue Dinge zu kaufen, lernte sie, kaputte Sachen zu reparieren, lieh sich Werkzeug von Nachbarn und tauschte Kleidung mit Freundinnen.

Was als persönliches Experiment begann, wurde bald öffentlich. Weber berichtete in einem Blog über ihre Erfahrungen, und schnell fanden sich Tausende Leserinnen und Leser, die es ihr nachmachen wollten. Viele schrieben ihr, dass sie sich durch ständigen Konsum gestresst fühlten, aber nicht wüssten, wie sie aus dem Kreislauf ausbrechen könnten.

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

Einer von ihnen ist Tobias Keller. Nach vier Semestern Betriebswirtschaft hatte der 24-Jährige genug von Hörsälen und Excel-Tabellen. „Ich wollte etwas mit meinen Händen machen und am Ende des Tages sehen, was ich geschafft habe“, sagt er. Heute ist er im zweiten Lehrjahr bei einem Schreinerbetrieb in Ulm. Seine Eltern waren anfangs skeptisch. „Mein Vater hat gefragt, ob ich mir das gut überlegt habe. Inzwischen ist er stolz auf mich.“

Für die Betriebe ist der Trend ein Glücksfall. Im Handwerk fehlen nach Angaben des Zentralverbands mehr als 200.000 Fachkräfte, und jedes Jahr bleiben Zehntausende Ausbildungsplätze unbesetzt. Viele Meisterinnen und Meister finden keinen Nachfolger für ihren Betrieb. Gleichzeitig ist die Nachfrage nach handwerklichen Leistungen hoch: Wer einen Dachdecker oder Installateur braucht, muss oft monatelang warten.

Die Verdienstmöglichkeiten sind besser als ihr Ruf. Zwar liegen die Gehälter während der Ausbildung oft unter denen in der Industrie, doch nach der Meisterprüfung können Handwerker gut verdienen, insbesondere wenn sie sich selbstständig machen. Einer Studie zufolge verdienen Meister im Laufe ihres Berufslebens im Durchschnitt nicht weniger als viele Akademiker. Zudem ist die Meisterausbildung in mehreren Bundesländern inzwischen kostenlos.

Trotzdem bleiben Hürden. Viele Betriebe sind klein und können nicht die gleichen Zusatzleistungen bieten wie große Unternehmen, etwa flexible Arbeitszeiten oder Homeoffice. Die körperliche Arbeit ist anstrengend, und auf Baustellen muss man bei jedem Wetter draußen sein. Frauen sind in vielen Gewerken nach wie vor eine Minderheit; manche berichten von Vorurteilen, sowohl bei Kollegen als auch bei Kunden.

Die Handwerkskammern setzen deshalb auf Imagekampagnen und Berufsorientierung in den Schulen. Ziel ist es, schon Jugendlichen zu zeigen, dass eine Ausbildung kein Plan B ist, sondern ein Weg mit vielen Perspektiven."""),
  [("In den letzten Jahren …",["entscheiden sich mehr Abiturienten für eine Ausbildung im Handwerk.","studieren weniger junge Menschen als früher.","wurden viele Handwerksbetriebe geschlossen."],"Sube el número de bachilleres en FP."),
   ("Tobias Keller …",["hat sein Studium abgebrochen, weil er praktischer arbeiten wollte.","wurde von seinen Eltern zur Ausbildung gedrängt.","arbeitet als Meister in einem Betrieb."],"Quería trabajar con las manos."),
   ("Viele Handwerksbetriebe …",["finden niemanden, der sie später übernimmt.","haben zu wenige Aufträge.","stellen keine Auszubildenden ein."],"Sin sucesores."),
   ("Über die Bezahlung im Handwerk heißt es, dass …",["Meister langfristig ähnlich viel verdienen können wie Akademiker.","Auszubildende mehr verdienen als in der Industrie.","Selbstständige meistens weniger verdienen."],"No menos que muchos universitarios."),
   ("Ein Nachteil kleiner Betriebe ist, dass …",["sie oft weniger flexible Arbeitsbedingungen anbieten können.","sie keine Frauen einstellen.","sie keine Meisterprüfung anbieten."],"Sin horarios flexibles ni teletrabajo.")]),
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

Eine davon ist die Grundschule am Lindenhof in Mannheim. Statt zu Hause üben die Kinder in sogenannten Lernzeiten in der Schule, die fest im Stundenplan verankert sind. Lehrkräfte sind anwesend und helfen, wenn jemand nicht weiterkommt. „Früher haben die Kinder zu Hause oft stundenlang an Aufgaben gesessen, die sie nicht verstanden haben“, sagt die Schulleiterin. „Und dann hat entweder ein Elternteil geholfen oder eben nicht.“

Genau hier sehen Bildungsforscher das Problem. Studien zeigen, dass Kinder aus Akademikerfamilien bei den Hausaufgaben deutlich mehr Unterstützung bekommen als andere. Eltern mit wenig Zeit, geringer Schulbildung oder schlechten Deutschkenntnissen können ihren Kindern oft nicht helfen. Hausaufgaben vergrößern so die Unterschiede, die die Schule eigentlich verringern soll.

Auch der Nutzen ist umstritten. Für Grundschüler konnten Wissenschaftler kaum positive Effekte auf die Leistungen nachweisen. In höheren Klassen sieht das anders aus: Hier verbessern Hausaufgaben die Ergebnisse durchaus – allerdings nur, wenn sie sinnvoll gestellt und von den Lehrkräften besprochen werden. Bloßes Abschreiben oder stupide Wiederholung bringt wenig.

Kritiker der Abschaffung geben zu bedenken, dass Schülerinnen und Schüler auch lernen müssen, selbstständig zu arbeiten und sich ihre Zeit einzuteilen. Diese Fähigkeiten seien spätestens im Studium oder in der Ausbildung unerlässlich. Zudem hätten Eltern ohne Hausaufgaben kaum noch Einblick, was ihre Kinder in der Schule lernen.

An der Mannheimer Grundschule hat man darauf reagiert. Einmal pro Woche bekommen die Kinder eine kleine Aufgabe mit nach Hause, die sie gemeinsam mit ihren Eltern erledigen sollen – etwa ein Interview mit den Großeltern oder ein Experiment in der Küche. „Es geht dabei nicht um Leistung, sondern um Gespräch“, sagt die Schulleiterin. Die Rückmeldungen der Eltern seien überwiegend positiv."""),
  [("An der Grundschule am Lindenhof …",["üben die Kinder während der Schulzeit mit Unterstützung von Lehrkräften.","bekommen die Kinder mehr Hausaufgaben als früher.","helfen Eltern bei den Lernzeiten."],"Tiempos de estudio en la escuela."),
   ("Bildungsforscher kritisieren, dass Hausaufgaben …",["Kinder aus weniger gebildeten Familien benachteiligen.","zu wenig Zeit in Anspruch nehmen.","in Akademikerfamilien abgelehnt werden."],"Aumentan las desigualdades."),
   ("In höheren Klassen …",["können Hausaufgaben die Leistungen verbessern, wenn sie gut gemacht sind.","haben Hausaufgaben keinen Nutzen.","sollten Hausaufgaben abgeschafft werden."],"Si se plantean bien y se corrigen."),
   ("Gegner der Abschaffung argumentieren, dass …",["Schüler lernen müssen, allein zu arbeiten.","Kinder sonst zu viel Freizeit haben.","Lehrkräfte entlastet werden müssen."],"Autonomía y gestión del tiempo."),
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
