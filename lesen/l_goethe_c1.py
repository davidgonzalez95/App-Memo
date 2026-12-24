# Goethe-Zertifikat C1 · Lesen, Modellsätze 2–20 (mismo formato que goethe-c1-lesen-1, 65 min)
# T1 texto con huecos (0)–(8), 4 opciones · T2 texto largo, 7 abc · T3 frases a–j para huecos 16–23 (2 sobran)
# T4 tres expertos a/b/c, 7 afirmaciones + ejemplo, dos no encajan (0)
from base import it, baraja, modelo, teil

def C1(n,t1,t2,t3,t4):
    (tit1,txt1,bsp1,i1)=t1; (tit2,txt2,i2)=t2; (tit3,txt3,frases,i3)=t3; (tema4,exp4,(bst,bl),i4)=t4
    assert len(i1)==8 and len(i2)==7 and len(frases)==10 and len(i3)==8 and len(exp4)==3 and len(i4)==7
    for k in range(0,9): assert txt1.count("(%d) ___"%k)==1,("T1",k)
    for k in range(16,24): assert txt3.count("(%d) ___"%k)==1,("T3",k)
    s=n*1000+300
    T1=teil("Teil 1","Lesen Sie den Text. Wählen Sie für jede Lücke die richtige Lösung. Zeit: circa 10 Minuten.",
        [baraja("(%d)"%(k+1),o,0,e,s+k) for k,(o,e) in enumerate(i1)],texto=tit1+"\n\n"+txt1,
        beispiel=baraja("(0)",bsp1,0,"",s+99))
    T2=teil("Teil 2","Lesen Sie den Text. Wählen Sie bei jeder Aufgabe die richtige Lösung. Zeit: circa 20 Minuten.",
        [baraja(p,o,0,e,s+20+k) for k,(p,o,e) in enumerate(i2)],texto=tit2+"\n\n"+txt2)
    A10=list("abcdefghij")
    cs3=[c for c,e in i3]; assert len(set(cs3))==8
    T3=teil("Teil 3","Lesen Sie den Text. Welche Sätze a bis j passen in die Lücken 16 bis 23? Zwei Sätze passen nicht. Zeit: circa 20 Minuten.",
        [it("Lücke %d"%(16+k),A10,A10.index(c),e) for k,(c,e) in enumerate(i3)],
        texto=tit3+"\n\n"+txt3+"\n\n\n"+"\n".join("%s  %s"%(l,f) for l,f in zip(A10,frases)))
    O4=["a","b","c","0"]
    cs4=[c for p,c,e in i4]; assert cs4.count("0")==2, cs4
    T4=teil("Teil 4","Drei Fachleute äußern sich in einer Fachzeitschrift zum Thema „"+tema4+"“. Wählen Sie bei jeder Aussage: Wer äußert das? Zwei Aussagen passen nicht. Markieren Sie in diesem Fall 0. Zeit: circa 15 Minuten.",
        [it(p,O4,O4.index(c),e) for p,c,e in i4],texto="\n\n".join("%s · %s\n%s"%(l,nm,tx) for l,(nm,tx) in zip("abc",exp4)),
        beispiel=it(bst,[bl],0,""))
    return modelo("goethe","C1",n,65,[T1,T2,T3,T4])

import random as _r
def T3(tit,txt,ok,falsos,semilla):
    """ok: 8 (frase, explicación) en orden de huecos; falsos: 2 frases que sobran. Baraja a–j con semilla fija."""
    fr=[f for f,e in ok]+list(falsos); idx=list(range(10)); _r.Random(semilla).shuffle(idx)
    frases=[fr[i] for i in idx]; A=list("abcdefghij")
    return (tit,txt,frases,[(A[idx.index(k)],e) for k,(f,e) in enumerate(ok)])

C1_LESEN=[]
C1_LESEN+=[
C1(2,
 ("Das Ende der Handschrift?",
  """Ob Einkaufszettel, Glückwunschkarte oder Vorlesungsnotizen – immer seltener greifen Menschen zum Stift. Viele Erwachsene schreiben (0) ___ noch ihre Unterschrift von Hand. Bildungsforscher sehen diese Entwicklung mit Sorge, (1) ___ das Schreiben mit der Hand weit mehr ist als eine überholte Kulturtechnik.

Studien legen nahe, dass handschriftliche Notizen das Behalten von Inhalten fördern. Wer mitschreibt, kann nicht jedes Wort festhalten und ist (2) ___ gezwungen, das Gehörte zusammenzufassen und zu verarbeiten. Beim Tippen auf der Tastatur hingegen neigen viele dazu, Vorträge nahezu wörtlich (3) ___, ohne den Inhalt wirklich zu durchdringen.

Auch für die Entwicklung von Kindern spielt die Handschrift eine wichtige Rolle. Neurowissenschaftler konnten zeigen, dass beim Schreiben von Hand andere und vor allem mehr Hirnareale (4) ___ werden als beim Tippen. Insbesondere beim Lesenlernen scheint das Nachzeichnen von Buchstaben (5) ___ zu sein.

Dennoch wäre es verfehlt, die Digitalisierung (6) ___ zu verteufeln. Gerade Kinder mit motorischen Schwierigkeiten profitieren davon, Texte am Computer verfassen zu können. Entscheidend sei, so die Forschenden, (7) ___ beide Fähigkeiten gezielt gefördert werden.

In Finnland, das lange als Vorreiter der digitalen Bildung galt, wird inzwischen wieder mehr Wert auf die Handschrift gelegt. Ob andere Länder diesem Beispiel folgen, bleibt (8) ___.""",
  ["allenfalls","häufig","gelegentlich","besonders"],
  [(["zumal","denn","sodass","obgleich"],"«zumal» (máxime cuando) añade una razón de peso con verbo al final. «denn» exige el verbo en segunda posición; «sodass» y «obgleich» no tienen sentido."),
   (["folglich","dennoch","allerdings","hingegen"],"Consecuencia lógica: no puede anotarlo todo, por tanto resume."),
   (["mitzuschreiben","abzuschreiben","umzuschreiben","vorzuschreiben"],"«mitschreiben» = tomar apuntes de lo que se oye. «abschreiben» es copiar un texto escrito."),
   (["aktiviert","betrieben","ausgelöst","bedient"],"Áreas cerebrales «werden aktiviert». Las otras no se combinan con «Hirnareale»."),
   (["förderlich","behilflich","hinderlich","ersichtlich"],"«förderlich sein» = favorecer. «behilflich» exige una persona en dativo; «hinderlich» es lo contrario."),
   (["pauschal","überhaupt","ausdrücklich","eigentlich"],"«pauschal verteufeln» = demonizar en bloque."),
   (["dass","ob","wenn","wie"],"«Entscheidend sei, dass…»: completiva. «ob» introduce una duda que aquí no hay."),
   (["abzuwarten","abgewartet","zu warten","wartend"],"Fórmula fija: «bleibt abzuwarten».")]),
 ("Die Ökonomie der Aufmerksamkeit",
  """Es ist eine der knappsten Ressourcen unserer Zeit, und doch wird kaum über sie gesprochen: unsere Aufmerksamkeit. Jede App, jede Plattform, jeder Nachrichtendienst konkurriert um sie – und zwar mit wachsendem Erfolg. Durchschnittlich, so eine Untersuchung der Universität Bonn, entsperren Smartphone-Nutzer ihr Gerät mehr als achtzig Mal am Tag. Viele dieser Griffe zum Handy geschehen, ohne dass ein konkreter Anlass bestünde.

Der Begriff „Aufmerksamkeitsökonomie“ geht auf den Psychologen und Nobelpreisträger Herbert A. Simon zurück. Bereits 1971 schrieb er, ein Überfluss an Informationen erzeuge einen Mangel an Aufmerksamkeit. Was damals eine theoretische Überlegung war, ist heute Geschäftsmodell. Digitale Plattformen verdienen ihr Geld nicht in erster Linie mit dem Verkauf von Produkten, sondern damit, dass Nutzerinnen und Nutzer möglichst lange auf ihren Seiten verweilen. Je mehr Zeit diese dort verbringen, desto mehr Werbung kann eingeblendet und desto mehr Daten können gesammelt werden.

Um die Verweildauer zu erhöhen, setzen die Unternehmen auf Mechanismen, die aus der Verhaltenspsychologie bekannt sind. Dazu gehört etwa das endlose Scrollen, bei dem es keinen natürlichen Endpunkt mehr gibt, an dem man innehalten könnte. Auch Benachrichtigungen, die in unregelmäßigen Abständen eintreffen, wirken nach dem Prinzip der variablen Belohnung, das man von Spielautomaten kennt: Weil man nie weiß, ob die nächste Nachricht interessant sein wird, schaut man immer wieder nach.

Kritiker sprechen in diesem Zusammenhang von einer gezielten Manipulation. Ehemalige Mitarbeiter großer Technologiekonzerne haben öffentlich eingeräumt, dass bei der Gestaltung der Produkte bewusst Schwächen der menschlichen Psyche ausgenutzt würden. Die Unternehmen selbst weisen diesen Vorwurf zurück und betonen, man wolle den Menschen lediglich relevante Inhalte bieten.

Die Folgen der permanenten Ablenkung sind Gegenstand intensiver Forschung. Unstrittig ist, dass häufige Unterbrechungen die Konzentrationsfähigkeit beeinträchtigen. Wer bei einer anspruchsvollen Aufgabe durch eine Nachricht gestört wird, braucht nach Untersuchungen im Schnitt über zwanzig Minuten, um wieder vollständig in die Tätigkeit zurückzufinden. Umstrittener ist die These, die Aufmerksamkeitsspanne des Menschen sei insgesamt geschrumpft. Viele Forschende halten sie für überzogen: Nicht die Fähigkeit zur Konzentration sei verloren gegangen, sondern die Bereitschaft, sie aufzubringen, wenn ständig verlockende Alternativen bereitstehen.

Als Reaktion hat sich eine regelrechte Gegenbewegung formiert. Ratgeber zum „digitalen Minimalismus“ verkaufen sich gut, und Apps, die die Nutzung anderer Apps begrenzen, erfreuen sich wachsender Beliebtheit – eine Ironie, die den Anbietern durchaus bewusst ist. Auch die Politik ist aufmerksam geworden. Die Europäische Union verpflichtet große Plattformen inzwischen, Risiken für die psychische Gesundheit ihrer Nutzer zu bewerten und zu begrenzen.

Ob solche Maßnahmen ausreichen, ist fraglich. Der Medienwissenschaftler Prof. Jonas Reiter plädiert dafür, das Problem grundsätzlicher anzugehen: „Solange das Geschäftsmodell darauf beruht, Aufmerksamkeit zu verkaufen, werden die Anreize immer in dieselbe Richtung gehen.“ Erforderlich sei eine gesellschaftliche Debatte darüber, welchen Wert wir unserer Aufmerksamkeit beimessen – und wem wir sie überlassen wollen.""",
  [("Laut der Untersuchung der Universität Bonn …",["greifen viele Menschen ohne bestimmten Grund zum Smartphone.","benutzen die meisten ihr Smartphone nur für wichtige Nachrichten.","hat sich die Nutzungsdauer in den letzten Jahren verdoppelt."],"Muchos gestos se producen sin motivo concreto."),
   ("Herbert A. Simon …",["beschrieb schon früh den Zusammenhang zwischen Informationsflut und Aufmerksamkeit.","entwickelte das Geschäftsmodell digitaler Plattformen.","untersuchte die Wirkung von Werbung auf Kinder."],"Exceso de información = escasez de atención (1971)."),
   ("Digitale Plattformen verdienen vor allem daran, dass …",["Nutzer möglichst viel Zeit auf ihnen verbringen.","Nutzer regelmäßig teure Produkte über sie kaufen.","Nutzer für Inhalte bezahlen."],"Tiempo de permanencia = publicidad y datos."),
   ("Unregelmäßige Benachrichtigungen wirken, weil …",["man nicht vorhersehen kann, ob sich das Nachsehen lohnt.","sie besonders laut sind.","sie in den meisten Fällen wirklich wichtige Informationen enthalten."],"Recompensa variable, como en las tragaperras."),
   ("Die Unternehmen …",["bestreiten, ihre Nutzer zu manipulieren.","geben zu, psychologische Schwächen auszunutzen.","haben ihre Produkte inzwischen verändert."],"Lo admitieron ex empleados; las empresas lo rechazan."),
   ("Viele Forschende sind der Ansicht, dass …",["die Menschen sich weniger konzentrieren wollen, nicht weniger können.","die Aufmerksamkeitsspanne nachweislich kürzer geworden ist.","Unterbrechungen die Konzentration kaum beeinflussen."],"No se ha perdido la capacidad sino la disposición."),
   ("Prof. Reiter hält es für notwendig, …",["das zugrunde liegende Geschäftsmodell in Frage zu stellen.","Smartphones für Jugendliche zu verbieten.","mehr und bessere Apps zu entwickeln, die die Nutzung begrenzen."],"Mientras se venda atención, los incentivos no cambiarán.")]),
 ("Lob der Pause",
  """Wer viel leisten will, muss viel arbeiten – so lautet eine verbreitete Überzeugung. Pausen gelten in vielen Unternehmen noch immer als verlorene Zeit. (16) ___ Die Arbeitspsychologie zeichnet allerdings ein anderes Bild.

Zahlreiche Studien belegen, dass die Leistungsfähigkeit im Laufe eines Arbeitstages kontinuierlich abnimmt, wenn keine Erholungsphasen eingelegt werden. (17) ___ Besonders deutlich zeigt sich das bei Tätigkeiten, die hohe Konzentration erfordern, etwa in der Flugsicherung oder im Operationssaal.

Entscheidend ist dabei nicht nur die Länge, sondern auch der Zeitpunkt der Pause. (18) ___ Wer dagegen erst dann innehält, wenn er bereits völlig erschöpft ist, braucht deutlich länger, um sich zu regenerieren.

Auch die Art der Pause spielt eine Rolle. (19) ___ Wer in der Mittagspause am Schreibtisch sitzen bleibt und nebenbei E-Mails liest, erholt sich kaum. Wirksamer sind Bewegung an der frischen Luft oder Gespräche mit Kolleginnen und Kollegen, die nichts mit der Arbeit zu tun haben.

Dass Pausen in der Praxis dennoch häufig ausfallen, hat verschiedene Gründe. (20) ___ Hinzu kommt eine Arbeitskultur, in der ständige Verfügbarkeit als Zeichen von Engagement gilt.

Einige Unternehmen versuchen gegenzusteuern. (21) ___ Andere haben Ruheräume eingerichtet oder bieten kurze Bewegungseinheiten am Vormittag an.

Fachleute warnen allerdings davor, Pausen allein als Mittel zur Produktivitätssteigerung zu betrachten. (22) ___ Wer sie nur einlegt, um anschließend noch mehr zu schaffen, verkennt ihren eigentlichen Zweck.

Letztlich geht es um ein verändertes Verständnis von Leistung. (23) ___ Diese Einsicht scheint sich langsam auch in den Chefetagen durchzusetzen.""",
  ["Kurze, regelmäßige Unterbrechungen sind wirksamer als eine einzige lange Pause.",
   "Viele Beschäftigte fürchten, bei Vorgesetzten den Eindruck mangelnder Belastbarkeit zu erwecken.",
   "Fehler häufen sich, und die Arbeit dauert länger.",
   "Wer durcharbeitet, so die Annahme, schafft mehr.",
   "Nicht jede Unterbrechung führt zu echter Erholung.",
   "Pausen sind ein Grundbedürfnis und kein Werkzeug.",
   "In einigen Firmen werden Besprechungen nach 45 Minuten automatisch beendet.",
   "Wer gut für sich sorgt, leistet auf Dauer mehr als jemand, der sich verausgabt.",
   "Die Mittagspause ist gesetzlich vorgeschrieben.",
   "Gerade Führungskräfte machen besonders viele Pausen."],
  [("d","Desarrolla la creencia: quien no para, rinde más. Luego «allerdings» la contradice."),
   ("c","Consecuencia del descenso del rendimiento; luego «Besonders deutlich»."),
   ("a","Momento de la pausa: cortas y regulares; «dagegen» opone el esperar al agotamiento."),
   ("e","No toda pausa descansa; luego el ejemplo del escritorio."),
   ("b","Primer motivo; «Hinzu kommt» añade la cultura laboral."),
   ("g","Medida concreta de empresas; «Andere» añade más."),
   ("f","Las pausas no son herramienta; luego quien las usa para rendir más."),
   ("h","Nueva idea de rendimiento; «Diese Einsicht» la retoma.")]),
 ("Ehrenamt in der Krise?",
  [("Prof. Dr. Klaus Behrendt, Soziologe","Von einer Krise des Ehrenamts zu sprechen, halte ich für irreführend. Die Zahl der Engagierten ist in den letzten zwanzig Jahren insgesamt sogar gestiegen. Was sich verändert hat, ist die Form: Statt sich jahrzehntelang an einen Verein zu binden, engagieren sich Menschen heute lieber projektbezogen und zeitlich begrenzt. Darauf sind viele traditionelle Organisationen nicht vorbereitet."),
   ("Gabriele Fink, Vorsitzende eines Sportvereins","Wir finden zwar noch Leute, die mal beim Sommerfest helfen. Aber für den Vorstand meldet sich niemand mehr. Das liegt vor allem an der Bürokratie: Datenschutz, Steuerrecht, Haftungsfragen – als Ehrenamtliche ist man damit schlicht überfordert. Ohne professionelle Unterstützung werden viele kleine Vereine in den nächsten Jahren aufgeben müssen."),
   ("Dr. Selin Arslan, Politikwissenschaftlerin","In der Diskussion wird oft übersehen, wer sich überhaupt engagiert. Menschen mit hohem Bildungsabschluss und sicherem Einkommen sind deutlich überrepräsentiert. Wer Schicht arbeitet oder zwei Jobs hat, hat schlicht keine Zeit. Wenn die Politik das Ehrenamt stärken will, muss sie auch über Arbeitszeiten und soziale Sicherheit sprechen.")],
  ("Die Zahl der Ehrenamtlichen ist nicht gesunken.","a"),
  [("Viele Vereine haben sich noch nicht an neue Formen des Engagements angepasst.","a","Behrendt: las organizaciones tradicionales no están preparadas."),
   ("Leitungsfunktionen sind besonders schwer zu besetzen.","b","Fink: nadie se presenta para la junta."),
   ("Ehrenamtliches Engagement ist sozial ungleich verteilt.","c","Arslan: sobrerrepresentación de personas con estudios e ingresos."),
   ("Ehrenamtliche sollten für ihre Arbeit bezahlt werden.","0","Nadie lo propone."),
   ("Die rechtlichen Anforderungen schrecken Freiwillige ab.","b","Fink: protección de datos, fiscalidad, responsabilidad."),
   ("Die Förderung des Ehrenamts hängt mit der Arbeitsmarktpolitik zusammen.","c","Arslan: horarios y seguridad social."),
   ("Junge Menschen engagieren sich weniger als ältere.","0","No se menciona la edad.")])),
]
C1_LESEN+=[
C1(3,
 ("Die Rückkehr der Nachtzüge",
  """Lange Zeit schien das Schicksal der Nachtzüge in Europa besiegelt. Billigflieger boten Verbindungen zu Preisen an, mit denen die Bahn (0) ___ konkurrieren konnte. Viele Strecken wurden eingestellt, und die Deutsche Bahn zog sich 2016 vollständig aus dem Geschäft zurück.

Inzwischen hat sich das Blatt gewendet. Angesichts der Klimakrise suchen immer mehr Reisende nach Alternativen zum Flugzeug, (1) ___ sie dafür längere Reisezeiten in Kauf nehmen müssen. Die Österreichischen Bundesbahnen haben diese Entwicklung früh erkannt und ihr Angebot (2) ___ ausgebaut.

Der Erfolg hat jedoch seine Schattenseiten. Die Nachfrage übersteigt das Angebot bei Weitem, sodass Tickets für beliebte Verbindungen oft Monate im Voraus (3) ___ sind. Zudem klagen Fahrgäste über veraltete Wagen und häufige Verspätungen, die sich (4) ___ darauf zurückführen lassen, dass die Züge mehrere Länder mit unterschiedlichen Vorschriften durchqueren.

Ein grundlegendes Problem bleibt der Preis. Während Fluggesellschaften (5) ___ Kerosinsteuer zahlen, müssen Bahnunternehmen in jedem Land Gebühren für die Nutzung der Schienen entrichten. Umweltverbände fordern deshalb, diese Ungleichbehandlung zu beenden.

Die Europäische Kommission hat (6) ___ angekündigt, grenzüberschreitende Verbindungen stärker zu fördern. Ob die Mittel ausreichen, um die Nachtzüge dauerhaft konkurrenzfähig zu machen, wird sich erst in einigen Jahren (7) ___. Für viele Reisende jedoch steht schon jetzt fest: Wer einmal im Schlafwagen aufgewacht ist, (8) ___ ungern wieder in ein Flugzeug.""",
  ["kaum","gern","stets","bereits"],
  [(["auch wenn","weil","damit","sobald"],"Concesiva: aunque tengan que aceptar viajes más largos."),
   (["konsequent","vorsichtig","zögerlich","widerwillig"],"Reconocieron la tendencia pronto y ampliaron de forma decidida."),
   (["ausgebucht","ausverkauft","besetzt","belegt"],"Para billetes/plazas reservadas se dice «ausgebucht». «ausverkauft» se usa para mercancías o entradas de espectáculos, y «belegt» para habitaciones o asientos concretos."),
   (["unter anderem","überhaupt","keineswegs","ohnehin"],"Entre otras causas. «keineswegs» contradiría la frase."),
   (["keine","nicht","kein","ohne"],"«keine Kerosinsteuer»: negación del sustantivo femenino en acusativo."),
   (["zwar","daher","sonst","trotzdem"],"«zwar … ob die Mittel ausreichen…»: concesión seguida de duda."),
   (["zeigen","beweisen","bewähren","verhalten"],"Fórmula: «Ob …, wird sich zeigen» (ya se verá si…). «sich bewähren» (dar buen resultado) y «sich verhalten» necesitan un sujeto concreto, no una oración con «ob»; «sich beweisen» es demostrar la propia valía."),
   (["steigt","fliegt","geht","kommt"],"«in ein Flugzeug steigen» = subir a un avión.")]),
 ("Die Grenzen der Optimierung",
  """Schlaf-Tracker am Handgelenk, Ernährungs-Apps auf dem Smartphone, Lernprogramme, die den Fortschritt in Prozent anzeigen: Das eigene Leben zu vermessen und zu verbessern, ist für viele Menschen zum selbstverständlichen Bestandteil des Alltags geworden. Die Bewegung, die unter dem Schlagwort „Quantified Self“ bekannt wurde, verspricht, durch Daten zu mehr Gesundheit, Produktivität und Zufriedenheit zu gelangen.

Auf den ersten Blick klingt das überzeugend. Wer weiß, wie viele Schritte er täglich geht, bewegt sich nachweislich mehr. Wer seine Ausgaben in einer App erfasst, behält seine Finanzen besser im Blick. Unzählige Erfahrungsberichte zeugen davon, dass Menschen durch Selbstvermessung Gewohnheiten verändert haben, die sie zuvor jahrelang erfolglos bekämpft hatten.

Doch Sozialwissenschaftler beobachten die Entwicklung zunehmend kritisch. Die Soziologin Prof. Miriam Kessler spricht von einer „Ökonomisierung des Selbst“: Was früher Privatsache war – wie viel man schläft, isst oder liest –, werde nun nach Kriterien der Effizienz bewertet. Das Leben erscheine als Projekt, das es zu managen gelte, und jeder Tag, an dem man sein Ziel verfehle, als persönliches Versagen.

Hinzu kommt, dass die gemessenen Werte oft weniger aussagekräftig sind, als es den Anschein hat. Viele Geräte arbeiten mit Schätzungen, deren Genauigkeit wissenschaftlich kaum überprüft ist. Die angezeigten Zahlen vermitteln eine Präzision, die sie nicht besitzen. Gleichzeitig bleiben wesentliche Aspekte des Wohlbefindens unberücksichtigt, weil sie sich nicht messen lassen: die Qualität einer Freundschaft etwa oder das Gefühl, etwas Sinnvolles zu tun.

Psychologen warnen zudem vor einem Phänomen, das sie als „Messparadox“ bezeichnen. Je stärker sich Menschen auf bestimmte Kennzahlen konzentrieren, desto eher verlieren sie das eigentliche Ziel aus den Augen. Wer ausschließlich auf die Zahl der Schritte achtet, läuft womöglich sinnlos im Kreis, statt sich an einem Spaziergang zu erfreuen. Und wer seinen Schlaf übermäßig kontrolliert, entwickelt nicht selten gerade dadurch Schlafprobleme.

Nicht zu unterschätzen ist schließlich die Frage, wer von den gesammelten Daten profitiert. Gesundheitsdaten sind für Versicherungen, Arbeitgeber und Werbetreibende von erheblichem Wert. Einige Krankenkassen bieten bereits Bonusprogramme an, bei denen Versicherte für nachgewiesene Bewegung belohnt werden. Datenschützer befürchten, dass aus solchen Anreizen langfristig ein Zwang werden könnte – und dass diejenigen, die sich der Vermessung verweigern, am Ende benachteiligt werden.

Kessler plädiert deshalb nicht für einen vollständigen Verzicht, sondern für einen reflektierten Umgang. Selbstvermessung könne ein hilfreiches Werkzeug sein, solange man sich bewusst mache, was sie leisten könne und was nicht. „Daten können uns etwas über uns erzählen“, sagt sie. „Aber sie sollten nicht bestimmen, wer wir sein wollen.\"""",
  [("Die „Quantified Self“-Bewegung verspricht, …",["das eigene Leben mithilfe von Daten zu verbessern.","Menschen im Alltag wieder unabhängiger von Technik zu machen.","Krankheiten zuverlässig vorherzusagen."],"Más salud y productividad a través de datos."),
   ("Erfahrungsberichte zeigen, dass Selbstvermessung …",["helfen kann, hartnäckige Gewohnheiten zu ändern.","meistens nach kurzer Zeit aufgegeben wird.","nur bei sportlichen Menschen funktioniert."],"Hábitos que antes no lograban cambiar."),
   ("Prof. Kessler kritisiert, dass …",["private Lebensbereiche nach wirtschaftlichen Maßstäben beurteilt werden.","die Geräte zu teuer sind.","zu wenige Menschen ihre Daten erfassen."],"«Ökonomisierung des Selbst»."),
   ("Die angezeigten Werte …",["erscheinen genauer, als sie tatsächlich sind.","sind wissenschaftlich gut belegt.","erfassen inzwischen alle Aspekte des Wohlbefindens."],"Precisión aparente."),
   ("Mit dem „Messparadox“ ist gemeint, dass …",["die Konzentration auf Zahlen vom eigentlichen Ziel ablenken kann.","man mehr misst, als man auswerten kann.","Messgeräte das Verhalten nicht beeinflussen."],"Se pierde de vista el objetivo real."),
   ("Datenschützer befürchten, dass …",["Menschen, die keine Daten teilen, künftig Nachteile haben könnten.","Krankenkassen ihre Bonusprogramme für gesunde Mitglieder bald wieder abschaffen.","Arbeitgeber keine Daten bekommen."],"De incentivo a obligación."),
   ("Kessler empfiehlt, …",["Selbstvermessung bewusst und kritisch einzusetzen.","ganz auf Tracker zu verzichten.","nur medizinisch geprüfte Geräte zu nutzen."],"Uso reflexivo.")]),
 ("Sprachen, die verschwinden",
  """Von den rund 7.000 Sprachen, die heute weltweit gesprochen werden, ist nach Schätzungen von Sprachwissenschaftlern etwa die Hälfte vom Aussterben bedroht. (16) ___ Viele von ihnen werden nur noch von wenigen älteren Menschen beherrscht.

Die Ursachen sind vielfältig. (17) ___ Wer Arbeit finden oder eine höhere Schule besuchen will, muss meist die Sprache der Mehrheit beherrschen. Eltern sprechen deshalb mit ihren Kindern häufig nicht mehr die eigene Muttersprache, um ihnen bessere Chancen zu ermöglichen.

Mit jeder Sprache geht mehr verloren als nur ein Kommunikationsmittel. (18) ___ So kennen manche indigene Sprachen Dutzende Begriffe für Pflanzen, die in der Wissenschaft noch gar nicht beschrieben sind.

Inzwischen gibt es weltweit Bemühungen, bedrohte Sprachen zu dokumentieren. (19) ___ Linguisten reisen in entlegene Regionen, nehmen Gespräche auf und erstellen Wörterbücher und Grammatiken.

Dokumentation allein genügt jedoch nicht. (20) ___ Eine Sprache lebt nur, wenn sie im Alltag gesprochen und an die nächste Generation weitergegeben wird.

Dass eine Wiederbelebung möglich ist, zeigt das Beispiel des Hebräischen. (21) ___ Heute sprechen es mehrere Millionen Menschen als Muttersprache.

Auch in Europa gibt es ermutigende Entwicklungen. (22) ___ In Wales etwa wird an vielen Schulen auf Walisisch unterrichtet, und die Zahl der Sprecher steigt wieder.

Eine wichtige Rolle spielen dabei auch digitale Medien. (23) ___ Junge Menschen nutzen soziale Netzwerke zunehmend, um sich in ihrer Minderheitensprache auszutauschen.""",
  ["Jahrhundertelang wurde es fast ausschließlich in religiösen Zusammenhängen verwendet.",
   "Oft haben sie nicht einmal eine Schrift.",
   "Häufig spielen wirtschaftliche Zwänge eine entscheidende Rolle.",
   "Sprachen enthalten Wissen über Natur, Geschichte und Lebensweisen.",
   "Dabei kommen auch moderne Aufnahmetechniken zum Einsatz.",
   "Entscheidend ist, dass die Sprecher selbst ihre Sprache wieder verwenden.",
   "Mehrere Regionalsprachen werden durch gezielte Bildungsprogramme gefördert.",
   "Es gibt Apps, Podcasts und Videos in Sprachen, die nur wenige Tausend Sprecher haben.",
   "Englisch wird inzwischen auf allen Kontinenten unterrichtet.",
   "Die meisten Sprachen sind bereits ausgestorben."],
  [("b","Desarrolla la amenaza: muchas ni siquiera tienen escritura; luego los hablantes mayores."),
   ("c","Causa económica; luego el ejemplo del trabajo."),
   ("d","Qué se pierde: conocimiento; luego el ejemplo de las plantas."),
   ("e","Técnicas de grabación; luego los lingüistas que graban."),
   ("f","No basta documentar; los hablantes deben usarla."),
   ("a","Historia del hebreo antes del «Heute»."),
   ("g","Programas educativos; luego Gales."),
   ("h","Apps y vídeos; luego las redes sociales.")]),
 ("Wohnen im Alter",
  [("Dr. Hannah Vogt, Gerontologin","Die meisten älteren Menschen möchten so lange wie möglich in ihrer eigenen Wohnung bleiben. Das ist verständlich, aber oft sind diese Wohnungen nicht dafür geeignet: Treppen, enge Bäder, fehlende Aufzüge. Wir müssen viel früher anfangen, Wohnraum altersgerecht zu planen – idealerweise schon beim Neubau, nicht erst, wenn ein Sturz passiert ist."),
   ("Martin Krause, Architekt","Gemeinschaftliche Wohnformen wie Mehrgenerationenhäuser sind ein großartiges Modell, aber sie sind kein Selbstläufer. Damit das Zusammenleben funktioniert, braucht es Räume für Begegnung – und jemanden, der sich darum kümmert. Viele Projekte scheitern nicht am Bau, sondern daran, dass niemand die Gemeinschaft organisiert."),
   ("Renate Lindner, Seniorenbeirat","Wir reden viel über barrierefreie Wohnungen, aber kaum über Einsamkeit. Viele ältere Menschen leben allein und haben tagelang keinen Kontakt. Eine Wohnung kann noch so gut ausgestattet sein – wenn niemand vorbeikommt, nützt das wenig. Nachbarschaftshilfe und Treffpunkte im Viertel sind mindestens ebenso wichtig.")],
  ("Ältere Menschen wollen meist in ihrer gewohnten Umgebung bleiben.","a"),
  [("Altersgerechtes Bauen sollte frühzeitig berücksichtigt werden.","a","Vogt: ya en la construcción nueva."),
   ("Gemeinschaftliches Wohnen gelingt nur mit sozialer Betreuung.","b","Krause: alguien debe organizar la comunidad."),
   ("Soziale Isolation wird in der Debatte vernachlässigt.","c","Lindner: se habla poco de soledad."),
   ("Pflegeheime sind die beste Lösung für Hochbetagte.","0","Nadie lo dice."),
   ("Viele Projekte scheitern an organisatorischen Fragen.","b","Krause: no fallan por la obra sino por la organización."),
   ("Die Mieten für Seniorenwohnungen sind zu hoch.","0","No se mencionan precios."),
   ("Kontakte im Wohnumfeld sind genauso wichtig wie die Ausstattung.","c","Lindner: ayuda vecinal y puntos de encuentro.")])),
]
C1_LESEN+=[
C1(4,
 ("Gärtnern in der Stadt",
  """Wo früher Brachflächen und Parkplätze das Bild bestimmten, wachsen heute in vielen Großstädten Tomaten, Kräuter und Sonnenblumen. Urban Gardening, das gemeinschaftliche Gärtnern mitten in der Stadt, hat sich in den vergangenen Jahren (0) ___ einer Nischenbewegung zu einem festen Bestandteil der Stadtkultur entwickelt.

Den Beteiligten geht es dabei nur selten in erster Linie um die Ernte. (1) ___ steht vielmehr das gemeinsame Tun: Menschen unterschiedlicher Herkunft und unterschiedlichen Alters kommen miteinander ins Gespräch, (2) ___ sie sich sonst vermutlich nie begegnet wären.

Auch ökologisch, so betonen Befürworter, seien die Gärten ein Gewinn. Sie bieten Insekten Nahrung, (3) ___ zur Abkühlung überhitzter Stadtviertel bei und machen Kindern anschaulich, woher Lebensmittel eigentlich kommen.

Nicht alle teilen diese Begeisterung. Stadtplaner geben zu (4) ___, dass Gemeinschaftsgärten häufig nur auf Zeit geduldet werden. Sobald ein Investor Interesse an dem Grundstück zeigt, müssen die Beete (5) ___ weichen. Dass die Gärten auf diese Weise ungewollt zur Aufwertung eines Viertels beitragen und damit (6) ___ steigende Mieten begünstigen, gehört zu den Widersprüchen der Bewegung.

Manche Städte haben inzwischen reagiert und Flächen dauerhaft für das gemeinschaftliche Gärtnern (7) ___. Ob dies ausreicht, um die Gärten langfristig zu sichern, hängt nicht zuletzt vom Engagement der Gärtnerinnen und Gärtner selbst (8) ___.""",
  ["von","durch","seit","zwischen"],
  [(["Im Vordergrund","Im Hintergrund","Im Vorfeld","Im Rückblick"],"«im Vordergrund stehen» = ser lo principal. «Im Hintergrund» dice lo contrario; «im Vorfeld» (de antemano) y «im Rückblick» (en retrospectiva) no tienen sentido aquí."),
   (["denen","die","deren","welche"],"«begegnen» rige dativo: «Menschen …, denen sie sonst nie begegnet wären». «die/welche» serían acusativo o nominativo; «deren» es posesivo."),
   (["tragen","führen","leisten","wirken"],"Colocación: «zu etwas beitragen» → «tragen … zur Abkühlung … bei». Solo «tragen» forma el verbo separable con «bei» al final."),
   (["bedenken","betrachten","vermuten","behaupten"],"Fórmula fija: «zu bedenken geben» (advertir, hacer notar). Las otras no forman expresión con «zu … geben»."),
   (["Neubauten","Neubau","Neubauen","Neubaus"],"«weichen» rige dativo; plural dativo: «Neubauten». Las otras formas no son correctas en dativo plural."),
   (["indirekt","beiläufig","eindeutig","absichtlich"],"El texto dice «ungewollt», así que favorecen las subidas de alquiler de forma indirecta. «absichtlich» contradice «ungewollt»."),
   (["ausgewiesen","angewiesen","hingewiesen","verwiesen"],"«Flächen ausweisen» = destinar oficialmente un terreno a un uso. «angewiesen sein» = depender de; «hinweisen» = señalar."),
   (["ab","an","nach","auf"],"Fórmula: «abhängen von» → «hängt … vom Engagement … ab».")]),
 ("Wem glauben wir?",
  """Während der Corona-Pandemie standen Virologinnen und Epidemiologen plötzlich im Rampenlicht. Ihre Einschätzungen wurden in Talkshows diskutiert, ihre Studien in Nachrichtensendungen zitiert, ihre Namen kannte bald jedes Kind. Zugleich wurden manche von ihnen zur Zielscheibe von Hass und Drohungen. Die Pandemie hat damit eine Frage in den Mittelpunkt gerückt, die Wissenschaftssoziologen schon lange beschäftigt: Wie entsteht Vertrauen in die Wissenschaft – und wodurch geht es verloren?

Umfragen zeichnen zunächst ein beruhigendes Bild. Das sogenannte Wissenschaftsbarometer, eine jährliche Befragung in Deutschland, zeigt, dass eine deutliche Mehrheit der Bevölkerung der Wissenschaft eher oder voll vertraut. Dieser Wert war in den ersten Monaten der Pandemie sogar sprunghaft gestiegen, ging danach allerdings wieder zurück. Auffällig ist zudem, dass das Vertrauen stark davon abhängt, um welches Thema es geht. Während Aussagen zum Klimawandel inzwischen von den meisten akzeptiert werden, ist die Skepsis etwa bei der Gentechnik nach wie vor groß.

Fachleute weisen darauf hin, dass Vertrauen nicht mit blindem Glauben verwechselt werden dürfe. Wissenschaft sei gerade dadurch gekennzeichnet, dass ihre Ergebnisse vorläufig seien und durch neue Erkenntnisse revidiert werden könnten. Für Laien sei dies allerdings schwer nachzuvollziehen. Wenn Forschende im Abstand weniger Wochen unterschiedliche Empfehlungen aussprechen, entsteht schnell der Eindruck, sie wüssten selbst nicht, wovon sie reden. Tatsächlich handelt es sich häufig um einen ganz normalen Vorgang: Die Datenlage hat sich geändert, also werden die Schlussfolgerungen angepasst.

Eine wichtige Rolle spielt deshalb die Wissenschaftskommunikation. Lange Zeit galt es in vielen Disziplinen als unfein, sich allzu sehr um die Öffentlichkeit zu bemühen; wer häufig in den Medien auftrat, setzte sich dem Verdacht aus, es mit der eigenen Forschung nicht so genau zu nehmen. Diese Haltung hat sich gewandelt. Inzwischen erwarten viele Förderorganisationen, dass Forschende ihre Ergebnisse auch einem breiteren Publikum verständlich machen. Doch Kommunikation ist nicht gleich Kommunikation. Studien zeigen, dass es dem Vertrauen eher schadet, wenn Unsicherheiten verschwiegen werden und sich eine scheinbar sichere Aussage später als falsch erweist. Wer dagegen offen sagt, was man weiß und was nicht, wird auf Dauer als glaubwürdiger wahrgenommen.

Schließlich ist Vertrauen auch eine Frage der Unabhängigkeit. Wird bekannt, dass eine Studie von einem Unternehmen finanziert wurde, das ein Interesse an einem bestimmten Ergebnis hat, sinkt die Glaubwürdigkeit erheblich – unabhängig davon, ob die Forschung methodisch einwandfrei war. Transparenz über Geldgeber und mögliche Interessenkonflikte gilt deshalb als eine der wirksamsten Maßnahmen, um Misstrauen vorzubeugen.

Dass sich ein Teil der Bevölkerung dennoch dauerhaft von wissenschaftlichen Erkenntnissen abwendet, lässt sich durch bessere Kommunikation allein kaum verhindern. Untersuchungen legen nahe, dass dieses Misstrauen oft mit einem generellen Gefühl einhergeht, von Politik und Institutionen nicht ernst genommen zu werden. Die Wissenschaft, so das Fazit vieler Fachleute, kann zur Lösung dieses Problems beitragen – lösen kann sie es nicht.""",
  [("Während der Pandemie wurden einige Forschende …",["sowohl bekannt als auch angefeindet.","von den Medien weitgehend ignoriert.","zu politischen Entscheidungsträgern."],"Fama y a la vez hostilidad (Hass und Drohungen)."),
   ("Das Wissenschaftsbarometer zeigt, dass …",["das Vertrauen je nach Forschungsfeld unterschiedlich ausfällt.","das Vertrauen seit der Pandemie dauerhaft gestiegen ist.","die Mehrheit der Wissenschaft misstraut."],"Clima sí, transgénicos no. La subida inicial «ging wieder zurück»: trampa de «dauerhaft»."),
   ("Wechselnde Empfehlungen von Forschenden …",["werden von Laien leicht als Inkompetenz missverstanden.","sind für Fachleute ein sicheres Zeichen für schlechte Forschung.","kommen in der Wissenschaft nur selten vor."],"Para el lego parece que no saben de qué hablan, pero es un proceso normal."),
   ("Früher galt eine starke Medienpräsenz von Forschenden …",["als verdächtig.","als Voraussetzung für Fördergelder.","als selbstverständlich."],"Se sospechaba que no se tomaban en serio su investigación. Lo de las ayudas es la situación actual."),
   ("Vertrauensfördernd ist es laut Studien, …",["auch Wissenslücken offen anzusprechen.","nur gesicherte Ergebnisse zu veröffentlichen.","Unsicherheiten möglichst nicht zu erwähnen."],"Quien dice lo que se sabe y lo que no, resulta más creíble."),
   ("Wenn eine Studie von einem interessierten Unternehmen bezahlt wurde, …",["leidet ihre Glaubwürdigkeit selbst bei sauberer Methodik.","ist sie in der Regel auch methodisch fehlerhaft oder unvollständig.","wird sie meist nicht veröffentlicht."],"«unabhängig davon, ob die Forschung methodisch einwandfrei war»."),
   ("Dauerhaftes Misstrauen gegenüber der Wissenschaft …",["hat oft Ursachen, die außerhalb der Wissenschaft liegen.","lässt sich in den meisten Fällen durch gute Kommunikation beseitigen.","betrifft vor allem junge Menschen."],"Se asocia a sentirse ignorado por la política y las instituciones; la comunicación sola no basta.")]),
 T3("Die Kunst des Scheiterns",
  """In Deutschland, so heißt es oft, habe man ein schwieriges Verhältnis zum Scheitern. (16) ___ Wer etwa mit einem Unternehmen in die Insolvenz geht, gilt schnell als gescheitert – nicht nur geschäftlich, sondern auch persönlich.

Ganz anders scheint die Lage in den USA zu sein. (17) ___ Dort, so die verbreitete Vorstellung, sei ein gescheitertes Projekt eher ein Beleg für Mut und Erfahrung.

Psychologen halten diese Gegenüberstellung für zu einfach. (18) ___ Auch in den USA hätten Menschen, die beruflich scheitern, mit erheblichen sozialen und finanziellen Folgen zu kämpfen.

Unbestritten ist jedoch, dass der Umgang mit Fehlern viel darüber aussagt, ob Menschen bereit sind, Neues zu wagen. (19) ___ Wer dagegen weiß, dass ein Misserfolg nicht das Ende bedeutet, probiert eher etwas aus.

In einigen Städten haben sich deshalb sogenannte „Fuck-up Nights“ etabliert. (20) ___ Das Publikum erfährt dabei, dass auch erfolgreiche Menschen Rückschläge erlebt haben.

Auch Unternehmen entdecken das Thema für sich. (21) ___ Denn wenn Mitarbeitende Fehler aus Angst verschweigen, kann das Unternehmen nicht aus ihnen lernen.

Kritiker warnen allerdings vor einer Verklärung des Scheiterns. (22) ___ Wer seine Existenz verloren hat, dem hilft es wenig, wenn man ihm erklärt, er habe nun eine wertvolle Erfahrung gemacht.

Am Ende, so der Tenor vieler Fachleute, gehe es weder darum, Fehler zu feiern, noch darum, sie zu fürchten. (23) ___""",
  [("Misserfolge werden hierzulande eher verschwiegen als offen besprochen.","Tesis general; luego el ejemplo de la insolvencia."),
   ("Unternehmensgründer erzählen dort angeblich gern von ihren Pleiten.","Contraste con EE. UU.; «Dort» retoma la idea."),
   ("Das Bild der fehlerfreundlichen amerikanischen Kultur sei ein Klischee.","Matiza la oposición; luego «Auch in den USA…» lo concreta."),
   ("Wer Angst vor dem Scheitern hat, geht kaum Risiken ein.","Contraste con «Wer dagegen weiß…»."),
   ("Bei diesen Abenden berichten Menschen auf der Bühne von ihren größten Misserfolgen.","«diesen Abenden» retoma las «Fuck-up Nights»."),
   ("Manche führen eine offene Fehlerkultur als ausdrückliches Ziel ein.","Las empresas; «Denn …» justifica por qué."),
   ("Scheitern könne existenzielle Folgen haben, die man nicht beschönigen dürfe.","Advertencia; luego el ejemplo de quien lo perdió todo."),
   ("Entscheidend sei, aus ihnen die richtigen Schlüsse zu ziehen.","Conclusión: ni celebrar ni temer, sino aprender.")],
  ["Die Zahl der Unternehmensgründungen ist in Deutschland zuletzt stark gestiegen.",
   "Erfolgreiche Menschen sprechen grundsätzlich nicht über ihre Fehler."],4316),
 ("Arbeiten im Homeoffice",
  [("Prof. Dr. Jana Seidel, Arbeitspsychologin","Das Homeoffice hat vielen Beschäftigten mehr Selbstbestimmung gebracht, und das wirkt sich nachweislich positiv auf die Zufriedenheit aus. Die Kehrseite ist eine schleichende Entgrenzung: Wer zu Hause arbeitet, beantwortet abends noch schnell eine E-Mail und findet nur schwer einen Feierabend. Ohne klare Regeln – sowohl individuell als auch im Team – wird aus der Freiheit leicht eine Belastung."),
   ("Thomas Rehm, Personalleiter eines Maschinenbauunternehmens","Für uns war die Umstellung anfangs ein Experiment, inzwischen möchten wir sie nicht mehr missen. Wir sparen Bürofläche und können Fachkräfte einstellen, die nicht in der Region wohnen. Allerdings merken wir, dass vor allem neue Kolleginnen und Kollegen Schwierigkeiten haben, im Unternehmen anzukommen. Wie man hier tickt, lernt man nun einmal nicht in Videokonferenzen."),
   ("Dr. Leonie Brandt, Stadtforscherin","Die Debatte wird meist aus der Perspektive der Unternehmen geführt. Dabei verändert das Homeoffice auch unsere Städte. In den Innenstädten stehen Büroflächen leer, Cafés und Kantinen verlieren Kundschaft, während Wohnviertel am Stadtrand plötzlich tagsüber belebt sind. Darauf ist die Stadtplanung bisher kaum eingestellt – hier liegt aber auch eine Chance, Quartiere neu zu denken.")],
  ("Die Arbeit zu Hause erhöht die Zufriedenheit vieler Beschäftigter.","a"),
  [("Die Trennung zwischen Arbeit und Freizeit verschwimmt zunehmend.","a","Seidel: «Entgrenzung», cuesta terminar la jornada."),
   ("Das Homeoffice ermöglicht es, Personal über die Region hinaus zu gewinnen.","b","Rehm: contratar a gente que no vive en la región."),
   ("Die Folgen für das städtische Leben werden bisher zu wenig beachtet.","c","Brandt: el debate se centra en las empresas, pero cambian las ciudades."),
   ("Die Produktivität im Homeoffice ist geringer als im Büro.","0","Nadie habla de productividad."),
   ("Neue Mitarbeitende lernen die Unternehmenskultur schwerer kennen.","b","Rehm: los nuevos tardan en integrarse."),
   ("Feste Absprachen helfen, Überlastung zu vermeiden.","a","Seidel: sin reglas claras la libertad se vuelve carga."),
   ("Der Staat sollte das Homeoffice steuerlich stärker fördern.","0","Nadie habla de impuestos.")])),
]
C1_LESEN+=[
C1(5,
 ("Bibliotheken im Wandel",
  """Totgesagte leben länger: Diese Redensart trifft wohl auf kaum eine Einrichtung so (0) ___ zu wie auf die öffentliche Bibliothek. Als vor zwanzig Jahren das Internet seinen Siegeszug antrat, prophezeiten viele, Bibliotheken würden schon bald (1) ___ sein. Wer brauche noch Bücherregale, wenn sich jede Information per Mausklick abrufen lasse?

Die Realität sieht anders aus. In vielen Städten (2) ___ sich die Besucherzahlen auf hohem Niveau, einige Häuser verzeichnen sogar Zuwächse. Allerdings kommen die Menschen längst nicht mehr nur, um Bücher (3) ___. Sie lernen, arbeiten, treffen sich, nutzen 3D-Drucker oder besuchen Sprachcafés.

Bibliotheken haben sich zu sogenannten „Dritten Orten“ entwickelt – Räumen also, die weder Wohnung noch Arbeitsplatz sind und in denen man sich aufhalten kann, (4) ___ etwas konsumieren zu müssen. Gerade in Zeiten, in denen öffentliche Räume zunehmend kommerzialisiert werden, (5) ___ diese Funktion an Bedeutung.

Dieser Wandel bleibt nicht ohne Kritik. Manche Bibliothekarinnen und Bibliothekare (6) ___, dass die eigentliche Kernaufgabe, nämlich Wissen und Literatur zugänglich zu machen, in den Hintergrund gerate. Andere halten dem entgegen, dass sich die Aufgabe nicht verändert habe, (7) ___ lediglich die Mittel, mit denen sie erfüllt werde.

Fest steht: Die Bibliothek der Zukunft wird mehr sein als ein Bücherlager. Wie viel mehr, darüber wird (8) ___ gestritten.""",
  ["treffend","eindringlich","gewaltig","geläufig"],
  [(["überflüssig","überflüssiger","überfällig","überdrüssig"],"«überflüssig» = innecesario. «überfällig» = que ya debería haber ocurrido; «überdrüssig» = harto de algo; el comparativo no encaja."),
   (["halten","bleiben","stehen","liegen"],"«sich auf hohem Niveau halten» = mantenerse. «bleiben» y «stehen» no son reflexivos con este sentido."),
   (["auszuleihen","zu verleihen","einzulösen","zu entlehnen"],"El usuario «leiht aus» (toma prestado). «verleihen» es lo que hace la biblioteca; «einlösen» es canjear (un vale); «entlehnen» se usa para palabras tomadas de otra lengua."),
   (["ohne","statt","um","anstatt"],"«ohne … zu» = sin tener que. «statt/anstatt … zu» = en lugar de, sin sentido aquí; «um … zu» = para."),
   (["gewinnt","erhält","nimmt","steigt"],"Colocación: «an Bedeutung gewinnen». «steigt» no admite «an Bedeutung» como complemento."),
   (["beklagen","bezweifeln","verleugnen","verweigern"],"«beklagen, dass …» = lamentar. Con «bezweifeln» la frase diría lo contrario de la crítica; «verleugnen/verweigern» no encajan con una oración con «dass»."),
   (["sondern","aber","sowie","doch"],"«nicht …, sondern …»: corrección tras una negación."),
   (["noch","kaum","nie","selten"],"«darüber wird noch gestritten» = todavía se discute. El párrafo anterior muestra que hay debate, así que «kaum/nie/selten» lo contradicen.")]),
 ("Die wahren Kosten der Mode",
  """Ein T-Shirt für fünf Euro, eine Jeans für fünfzehn: Kleidung war in Europa noch nie so billig wie heute. Gleichzeitig kaufen die Menschen so viel wie nie zuvor. Nach Angaben der Europäischen Umweltagentur hat sich der Kleidungskonsum pro Kopf innerhalb von zwei Jahrzehnten nahezu verdoppelt, während die durchschnittliche Tragedauer eines Kleidungsstücks deutlich gesunken ist. Manche Teile werden nur ein- oder zweimal getragen, bevor sie im Müll oder in einer Altkleidersammlung landen.

Möglich wurde diese Entwicklung durch ein Geschäftsmodell, das unter dem Begriff „Fast Fashion“ bekannt geworden ist. Statt wie früher zwei Kollektionen pro Jahr bringen große Modeketten heute alle paar Wochen neue Ware in die Läden. Einige Online-Händler gehen noch weiter und stellen täglich Tausende neuer Artikel ins Netz. Die schnelle Abfolge erzeugt bei den Kundinnen und Kunden das Gefühl, ständig etwas zu verpassen – ein Effekt, der durchaus gewollt ist.

Die ökologischen Folgen sind erheblich. Die Textilindustrie gehört zu den größten Verbrauchern von Wasser weltweit; für die Herstellung eines einzigen Baumwoll-T-Shirts werden je nach Anbaugebiet mehrere Tausend Liter benötigt. Hinzu kommen Chemikalien beim Färben und Veredeln, die in vielen Produktionsländern ungefiltert in Flüsse gelangen. Synthetische Fasern wie Polyester, die inzwischen den Großteil der Kleidung ausmachen, setzen beim Waschen zudem Mikroplastik frei.

Auch die sozialen Bedingungen stehen seit Langem in der Kritik. Spätestens seit dem Einsturz einer Textilfabrik in Bangladesch im Jahr 2013, bei dem über tausend Menschen ums Leben kamen, ist einer breiten Öffentlichkeit bewusst, unter welchen Umständen ein Teil der Kleidung hergestellt wird. Seither haben sich viele Unternehmen zu besseren Standards verpflichtet, und es wurden verbindliche Abkommen zum Gebäudeschutz geschlossen. Gewerkschaften berichten jedoch, dass sich an den niedrigen Löhnen wenig geändert habe.

Was also tun? Die Antworten reichen von freiwilligen Siegeln über Secondhand-Plattformen bis hin zu gesetzlichen Vorgaben. Die Europäische Union plant unter anderem, Hersteller stärker für die Entsorgung ihrer Produkte in die Verantwortung zu nehmen und die Vernichtung unverkaufter Ware einzuschränken. Kritiker bezweifeln allerdings, dass solche Maßnahmen ausreichen, solange der Preis das wichtigste Kaufargument bleibt.

Bemerkenswert ist, dass viele Verbraucherinnen und Verbraucher in Umfragen angeben, nachhaltige Mode zu bevorzugen – an der Kasse aber anders entscheiden. Konsumforscher erklären diese Lücke zwischen Einstellung und Verhalten unter anderem damit, dass die Folgen des Kaufs weit weg und abstrakt erscheinen, der Preisvorteil dagegen unmittelbar spürbar ist. Wer etwas ändern wolle, müsse daher nicht nur informieren, sondern das nachhaltige Verhalten auch bequemer und attraktiver machen.""",
  [("In den letzten zwanzig Jahren …",["kaufen die Menschen mehr Kleidung und tragen sie kürzer.","ist Kleidung in Europa teurer geworden.","werden Kleidungsstücke länger getragen als früher."],"Consumo casi duplicado y menor tiempo de uso."),
   ("Die häufigen neuen Kollektionen sollen …",["bei den Kunden den Eindruck erwecken, etwas zu verpassen.","die Lagerkosten der Händler senken.","den Kundinnen durch ein übersichtliches Angebot die Auswahl erleichtern."],"Sensación de perderse algo, «durchaus gewollt»."),
   ("Kleidung aus synthetischen Fasern …",["gibt beim Waschen Mikroplastik ab.","verbraucht bei der Herstellung mehr Wasser als Baumwolle.","wird nur noch selten produziert."],"Poliéster libera microplástico. El agua se dice del algodón; y es la mayoría de la ropa."),
   ("Seit dem Fabrikeinsturz 2013 …",["wurden Sicherheitsstandards verbessert, die Löhne aber kaum.","sind die Löhne der Näherinnen in Bangladesch deutlich gestiegen.","produzieren viele Firmen nicht mehr in Bangladesch."],"Acuerdos de seguridad sí, salarios bajos siguen."),
   ("Die EU will unter anderem …",["Hersteller stärker für die Entsorgung verantwortlich machen.","den Verkauf von Fast Fashion in ganz Europa vollständig verbieten.","Secondhand-Plattformen staatlich betreiben."],"Responsabilidad en la eliminación y limitar destruir lo no vendido."),
   ("Kritiker meinen, dass die geplanten Maßnahmen …",["wenig bewirken, solange vor allem der Preis zählt.","für die Verbraucher am Ende viel zu hohe Kosten verursachen.","bereits erfolgreich umgesetzt wurden."],"Mientras el precio sea el argumento principal."),
   ("Die Diskrepanz zwischen Einstellung und Kaufverhalten erklären Forscher damit, dass …",["der Preisvorteil konkreter ist als die Folgen des Kaufs.","nachhaltige Mode in den meisten Geschäften nur schwer zu finden ist.","Verbraucher in Umfragen bewusst lügen."],"Consecuencias lejanas y abstractas, ahorro inmediato.")]),
 T3("Mit zwei Sprachen aufwachsen",
  """Noch vor wenigen Jahrzehnten rieten Kinderärzte und Lehrkräfte Eltern häufig davon ab, ihre Kinder zweisprachig zu erziehen. (16) ___ Diese Sorge gilt heute als widerlegt.

Zahlreiche Studien zeigen, dass Kinder problemlos mit zwei oder mehr Sprachen aufwachsen können. (17) ___ Dabei handelt es sich jedoch um eine vorübergehende Erscheinung, die sich in der Regel bis zum Schulalter ausgleicht.

Auch das Vermischen der Sprachen, das viele Eltern beunruhigt, ist kein Grund zur Sorge. (18) ___ Im Gegenteil: Fachleute sehen darin ein Zeichen dafür, dass die Kinder beide Systeme geschickt nutzen.

Umstrittener ist die Frage, ob Zweisprachigkeit auch geistige Vorteile mit sich bringt. (19) ___ Neuere Untersuchungen mit größeren Stichproben konnten diese Ergebnisse jedoch nicht immer bestätigen.

Für den Erfolg der zweisprachigen Erziehung kommt es vor allem auf die Menge und die Qualität des Sprachkontakts an. (20) ___ Ein Kind, das eine Sprache nur gelegentlich hört, wird sie kaum aktiv beherrschen.

Lange Zeit wurde Eltern empfohlen, sich strikt an das Prinzip „eine Person – eine Sprache“ zu halten. (21) ___ Wichtiger als feste Regeln sei, dass die Eltern in der Sprache mit dem Kind sprechen, in der sie sich selbst wohlfühlen.

Eine besondere Herausforderung stellt die Pubertät dar. (22) ___ Viele Eltern berichten, dass ihre Kinder sich dann weigern, die Familiensprache zu verwenden.

Wie gut die zweite Sprache langfristig erhalten bleibt, hängt nicht zuletzt von ihrem gesellschaftlichen Ansehen ab. (23) ___ Sprachen mit geringem Prestige werden dagegen häufig schon in der zweiten Generation aufgegeben.""",
  [("Man befürchtete, die Kinder würden dadurch überfordert und keine der beiden Sprachen richtig lernen.","La sorpresa antigua; «Diese Sorge» la retoma."),
   ("Zwar verfügen zweisprachige Kinder anfangs oft über einen kleineren Wortschatz in jeder einzelnen Sprache.","«Zwar» anuncia una concesión; «vorübergehende Erscheinung» la retoma."),
   ("Es ist vielmehr ein normaler Bestandteil des zweisprachigen Spracherwerbs.","Explica por qué mezclar no preocupa; luego «Im Gegenteil» refuerza."),
   ("Einige Studien deuteten darauf hin, dass zweisprachige Kinder sich besser konzentrieren können.","«diese Ergebnisse» remite a estudios previos con resultados positivos."),
   ("Als Faustregel gilt, dass ein Kind mindestens ein Drittel seiner Wachzeit mit einer Sprache in Berührung kommen sollte.","Concreta «Menge»; el ejemplo siguiente lo ilustra en negativo."),
   ("Inzwischen sehen Sprachwissenschaftler das deutlich gelassener.","Relativiza la regla antigua; luego dice lo más importante."),
   ("In dieser Phase wollen Jugendliche oft vor allem nicht auffallen.","Explica la pubertad; «dann» remite a esa fase."),
   ("Wird eine Sprache in der Umgebung geschätzt, geben Familien sie eher weiter.","Prestigio alto; contraste con «dagegen» en lo de bajo prestigio.")],
  ["Zweisprachige Erwachsene verdienen im Durchschnitt mehr als einsprachige.",
   "Besonders schwierig ist es, Kindern die Grammatik einer Fremdsprache zu erklären."],5316),
 ("Die Vier-Tage-Woche",
  [("Dr. Felix Hartmann, Arbeitsökonom","Die bisherigen Pilotprojekte sind vielversprechend, aber man sollte sie nicht überbewerten. Teilgenommen haben vor allem Firmen, die ohnehin offen für Neues waren und bei denen sich die Arbeit gut verdichten lässt. Ob sich die Ergebnisse auf ein Krankenhaus oder eine Fabrik mit Schichtbetrieb übertragen lassen, ist völlig offen."),
   ("Sabine Wolf, Geschäftsführerin einer Werbeagentur","Wir arbeiten seit zwei Jahren vier Tage bei vollem Lohn. Die Bewerberzahl hat sich verdreifacht, und die Krankmeldungen sind deutlich zurückgegangen. Natürlich mussten wir uns umstellen: weniger Meetings, klarere Prioritäten. Aber ehrlich gesagt hätten wir das auch ohne die verkürzte Woche schon längst tun sollen."),
   ("Ahmet Yılmaz, Gewerkschaftssekretär","Für uns ist die Vier-Tage-Woche kein Selbstzweck. Entscheidend ist, dass die Arbeitszeit tatsächlich sinkt und nicht einfach dieselbe Arbeit in weniger Tage gepresst wird. Zehn-Stunden-Tage sind für viele Beschäftigte, gerade in körperlich anstrengenden Berufen, keine Erleichterung, sondern eine zusätzliche Belastung.")],
  ("Die Ergebnisse der Modellversuche sind nur eingeschränkt aussagekräftig.","a"),
  [("Die verkürzte Woche hat das Unternehmen für Bewerber attraktiver gemacht.","b","Wolf: se triplicaron las candidaturas."),
   ("Längere Arbeitstage können die Belastung sogar erhöhen.","c","Yılmaz: jornadas de diez horas son una carga adicional."),
   ("Die Umstellung hat Abläufe verbessert, die ohnehin verbesserungswürdig waren.","b","Wolf: deberían haberlo hecho mucho antes."),
   ("Die Vier-Tage-Woche führt zu höheren Kosten für den Staat.","0","Nadie habla del Estado."),
   ("Nicht jede Branche eignet sich gleichermaßen für das Modell.","a","Hartmann: hospital o fábrica por turnos, totalmente abierto."),
   ("Eine echte Verkürzung der Arbeitszeit ist die wichtigste Bedingung.","c","Yılmaz: lo decisivo es que baje de verdad."),
   ("Beschäftigte sollten selbst wählen dürfen, an welchem Tag sie frei haben.","0","Nadie lo plantea.")])),
]
C1_LESEN+=[
C1(6,
 ("Wenn die Nacht verschwindet",
  """Wer in einer deutschen Großstadt lebt, hat die Milchstraße vermutlich noch nie mit eigenen Augen gesehen. Schuld daran ist die sogenannte Lichtverschmutzung, (0) ___ man die übermäßige künstliche Aufhellung des Nachthimmels versteht.

Nach Schätzungen nimmt die Helligkeit des Nachthimmels weltweit um mehrere Prozent pro Jahr zu. Straßenlaternen, beleuchtete Werbetafeln und angestrahlte Gebäude tragen (1) ___ ebenso bei wie hell erleuchtete Gewächshäuser und Industrieanlagen.

Die Folgen reichen weit über den Verlust des Sternenhimmels hinaus. Insekten werden von künstlichen Lichtquellen (2) ___ angezogen, dass sie bis zur Erschöpfung um die Lampen kreisen. Zugvögel verlieren die Orientierung, und auch beim Menschen kann zu viel Licht in der Nacht den Schlaf-wach-Rhythmus (3) ___ bringen.

Dabei ließe sich das Problem (4) ___ geringem Aufwand deutlich verringern. Lampen, die nur nach unten strahlen, warmweißes statt kaltweißes Licht und Bewegungsmelder würden bereits viel bewirken. Manche Gemeinden haben sich deshalb als sogenannte „Sternenstädte“ (5) ___ lassen und sich verpflichtet, ihre Beleuchtung entsprechend umzurüsten.

Dass solche Maßnahmen (6) ___ auf Widerstand stoßen, hat vor allem mit dem Sicherheitsempfinden zu tun. Viele Menschen fühlen sich in hell beleuchteten Straßen sicherer, auch wenn Studien keinen eindeutigen Zusammenhang zwischen Beleuchtung und Kriminalität (7) ___ konnten.

Die Dunkelheit, so fordern Naturschützer, müsse als schützenswertes Gut anerkannt werden – nicht als Mangel, den es (8) ___ jeden Preis zu beseitigen gilt.""",
  ["unter der","mit der","bei der","nach der"],
  [(["dazu","daran","darauf","davon"],"«zu etwas beitragen» → «tragen dazu bei». Las otras preposiciones no van con «beitragen»."),
   (["derart","sehr","viel","besonders"],"Correlación «derart …, dass …» (hasta tal punto que). «sehr/besonders» no admiten «dass» consecutivo."),
   (["aus dem Takt","außer Kraft","in Verruf","zur Geltung"],"«aus dem Takt bringen» = desajustar un ritmo. «außer Kraft» va con «setzen» (anular una ley); «in Verruf bringen» = desacreditar; «zur Geltung bringen» = realzar."),
   (["mit","bei","durch","von"],"«mit geringem Aufwand» = con poco esfuerzo."),
   (["zertifizieren","bescheinigen","beglaubigen","versichern"],"«sich als … zertifizieren lassen» = obtener un certificado. «bescheinigen/beglaubigen» se aplican a documentos; «versichern» = asegurar."),
   (["dennoch","deshalb","folglich","somit"],"Concesión: aunque bastaría poco esfuerzo, encuentran resistencia. «deshalb/folglich/somit» expresan consecuencia."),
   (["nachweisen","nachweislich","beweisen lassen","vorweisen"],"«einen Zusammenhang nachweisen können». «nachweislich» es adverbio; «vorweisen» = mostrar un documento; «beweisen lassen konnten» no es gramatical."),
   (["um","für","zu","auf"],"Fórmula fija: «um jeden Preis» (a toda costa).")]),
 ("Die Unzuverlässigkeit der Erinnerung",
  """Wir neigen dazu, unser Gedächtnis für eine Art Archiv zu halten, in dem Erlebtes abgelegt und bei Bedarf unverändert wieder hervorgeholt wird. Die Gedächtnisforschung zeichnet jedoch ein anderes Bild. Erinnerungen, so der heutige Wissensstand, werden bei jedem Abruf neu zusammengesetzt – und dabei immer auch ein wenig verändert.

Besonders eindrücklich hat dies die US-amerikanische Psychologin Elizabeth Loftus gezeigt. In einem ihrer bekanntesten Experimente sahen Versuchspersonen den Film eines Autounfalls. Anschließend wurden sie gefragt, wie schnell die Autos gefahren seien, als sie „zusammenstießen“ – oder, in einer anderen Gruppe, als sie „ineinanderkrachten“. Wer die zweite Formulierung gehört hatte, schätzte die Geschwindigkeit nicht nur höher ein, sondern gab eine Woche später auch häufiger an, zerbrochenes Glas gesehen zu haben. Im Film war jedoch keines zu sehen gewesen.

In weiteren Studien gelang es Loftus und anderen Forschenden sogar, Menschen vollständig erfundene Kindheitserlebnisse einzupflanzen. Den Teilnehmenden wurde erzählt, sie hätten sich als Kinder in einem Einkaufszentrum verlaufen; die Geschichte wurde ihnen als Erinnerung von Familienangehörigen präsentiert. Ein beträchtlicher Teil der Versuchspersonen „erinnerte“ sich daraufhin an das Ereignis und schmückte es mit eigenen Details aus.

Diese Befunde haben weitreichende Konsequenzen, insbesondere für die Justiz. Zeugenaussagen galten lange als besonders überzeugendes Beweismittel. Inzwischen weiß man, dass auch Zeugen, die fest von ihrer Aussage überzeugt sind, sich irren können. In den USA wurde eine Reihe von Verurteilungen nachträglich aufgehoben, nachdem DNA-Analysen die Unschuld der Verurteilten belegt hatten – in vielen dieser Fälle hatten Augenzeugen die falsche Person identifiziert. Die Art, wie Befragungen durchgeführt werden, ist seither in vielen Ländern überarbeitet worden: Suggestivfragen sollen vermieden, Gegenüberstellungen nach festen Regeln durchgeführt werden.

Ist unser Gedächtnis also schlicht fehlerhaft? Viele Forschende widersprechen dieser Deutung. Das Gedächtnis sei nicht dafür gemacht, die Vergangenheit möglichst exakt abzubilden, sondern dafür, uns in der Gegenwart und Zukunft handlungsfähig zu machen. Dafür sei es sinnvoll, Erfahrungen zu verallgemeinern, Unwichtiges zu vergessen und neue Informationen mit bereits vorhandenem Wissen zu verknüpfen. Dieselben Prozesse, die uns flexibel machen, machen uns eben auch anfällig für Verzerrungen.

Für den Alltag folgt daraus vor allem eines: eine gewisse Bescheidenheit. Wer sich ganz sicher ist, sich richtig zu erinnern, hat damit noch keinen Beweis in der Hand. Das Gefühl der Gewissheit, so zeigen Studien, sagt über die Richtigkeit einer Erinnerung erstaunlich wenig aus.""",
  [("Nach heutigem Wissensstand werden Erinnerungen …",["beim Abrufen jedes Mal neu gebildet und dabei verändert.","wie in einem Archiv unverändert gespeichert.","mit der Zeit vollständig gelöscht."],"Se reconstruyen en cada evocación. El archivo es la idea que el texto refuta."),
   ("Im Experiment mit dem Autounfall beeinflusste die Wortwahl …",["auch spätere Erinnerungen an Details.","nur die Schätzung der Geschwindigkeit.","die Erinnerung nicht messbar."],"No solo la velocidad: una semana después «veían» cristales rotos."),
   ("Die Teilnehmenden der Studie mit dem Einkaufszentrum …",["ergänzten ein erfundenes Ereignis durch eigene Einzelheiten.","erkannten die Geschichte sofort als erfunden.","hatten sich tatsächlich als Kinder verlaufen."],"Lo adornaron con detalles propios."),
   ("In den USA wurden Urteile aufgehoben, weil …",["DNA-Analysen falsche Zeugenaussagen widerlegten.","Zeugen ihre Aussagen zurückgezogen hatten.","Richter Suggestivfragen gestellt hatten."],"El ADN demostró la inocencia; los testigos habían identificado mal."),
   ("Als Konsequenz aus der Forschung …",["wurden Regeln für Zeugenbefragungen geändert.","werden Zeugenaussagen vor Gericht nicht mehr zugelassen.","müssen Zeugen ihre Aussagen schriftlich machen."],"Se revisó cómo se interroga; no se prohíben los testimonios."),
   ("Viele Forschende sehen die Fehleranfälligkeit des Gedächtnisses als …",["Nebenwirkung seiner Anpassungsfähigkeit.","Zeichen einer Erkrankung.","vermeidbare Folge mangelnden Trainings."],"Los mismos procesos que nos hacen flexibles nos hacen vulnerables."),
   ("Das subjektive Gefühl, sich sicher zu erinnern, …",["ist kein verlässlicher Hinweis auf die Richtigkeit.","beweist in der Regel auch die Richtigkeit der Erinnerung.","nimmt mit dem Alter ab."],"Dice sorprendentemente poco sobre la exactitud.")]),
 T3("Lob der Langeweile",
  """Kaum etwas versuchen wir so konsequent zu vermeiden wie Langeweile. (16) ___ Das Smartphone ist dabei zum ständigen Begleiter geworden.

Ein bekanntes Experiment der Universität Virginia hat gezeigt, wie unangenehm vielen Menschen das Nichtstun ist. (17) ___ Ein erheblicher Teil von ihnen zog es vor, sich selbst leichte Stromschläge zu versetzen, statt einfach nur nachzudenken.

Psychologen unterscheiden mehrere Arten von Langeweile. (18) ___ Sie kann aber auch Ausdruck eines Mangels an Sinn sein, etwa bei Tätigkeiten, die man als nutzlos empfindet.

Für die Forschung ist vor allem interessant, was Langeweile bewirkt. (19) ___ Wer sich langweilt, sucht nach neuen Reizen und Aufgaben.

In einer britischen Studie sollten Versuchspersonen zunächst eine äußerst eintönige Aufgabe erledigen. (20) ___ Dabei schnitten sie deutlich besser ab als eine Vergleichsgruppe, die zuvor keine langweilige Tätigkeit verrichtet hatte.

Fachleute vermuten, dass das Gehirn in Phasen ohne äußere Anregung keineswegs untätig ist. (21) ___ Auf diese Weise entstehen mitunter überraschende Einfälle.

Problematisch wird Langeweile allerdings, wenn sie chronisch wird. (22) ___ Betroffene greifen dann häufiger zu ungesunden Strategien, um sie zu bekämpfen.

Wer also beim nächsten Warten an der Bushaltestelle nicht sofort zum Handy greift, tut sich möglicherweise etwas Gutes. (23) ___""",
  [("Jede Wartezeit, jede Pause wird mit Beschäftigung gefüllt.","Desarrolla la evitación; el móvil como compañero."),
   ("Die Teilnehmenden sollten eine Viertelstunde allein in einem Raum sitzen, ohne etwas zu tun.","Describe el experimento; «von ihnen» remite a los participantes."),
   ("Sie kann durch fehlende Abwechslung entstehen.","Primer tipo; «aber auch» introduce el segundo."),
   ("Offenbar wirkt sie wie ein Signal, das zur Veränderung antreibt.","Qué provoca: señal de cambio; luego se buscan estímulos."),
   ("Danach mussten sie möglichst viele Verwendungsmöglichkeiten für einen Plastikbecher finden.","«Danach» y «Dabei» enlazan con la segunda tarea creativa."),
   ("Es nutzt sie vielmehr, um Erfahrungen zu verarbeiten und Gedanken frei zu verknüpfen.","El cerebro no está inactivo; «Auf diese Weise» retoma la asociación libre."),
   ("Dauerhafte Langeweile hängt Studien zufolge mit Depressionen und Suchtverhalten zusammen.","Lo crónico; luego las estrategias poco sanas."),
   ("Vielleicht kommt ihm dabei sogar eine gute Idee.","Cierre: conecta con la creatividad.")],
  ["Smartphones wurden ursprünglich für die Arbeit entwickelt.",
   "Langeweile tritt vor allem bei älteren Menschen auf."],6316),
 ("Künstliche Intelligenz in der Schule",
  [("Prof. Dr. Miriam Schulte, Bildungsforscherin","Schülerinnen und Schüler nutzen KI-Programme längst, ob die Schule es erlaubt oder nicht. Verbote halte ich daher für wirkungslos. Viel wichtiger ist, dass Lehrkräfte die Aufgaben verändern: Wer nur abfragt, was sich in Sekunden generieren lässt, prüft am Ende nicht das Wissen der Lernenden, sondern die Leistungsfähigkeit der Software."),
   ("Jörg Petersen, Gymnasiallehrer","Ich sehe in der KI durchaus Potenzial, zum Beispiel wenn Schüler sich Sachverhalte noch einmal anders erklären lassen. Was mich beunruhigt, ist das Schreiben. Einen Gedanken in eigenen Worten zu entwickeln, ist mühsam – aber genau diese Mühe ist der Lernprozess. Wenn wir sie wegrationalisieren, verlieren die Jugendlichen eine grundlegende Fähigkeit."),
   ("Dr. Elena Marković, Datenschutzbeauftragte","In der Diskussion um didaktische Chancen geht oft unter, wohin die Eingaben der Schülerinnen und Schüler eigentlich fließen. Viele Anwendungen stammen von kommerziellen Anbietern, deren Server außerhalb Europas stehen. Bevor Schulen solche Werkzeuge einsetzen, müssen sie klären, ob personenbezogene Daten geschützt sind – das ist bisher kaum der Fall.")],
  ("Ein Verbot von KI-Werkzeugen an Schulen ginge an der Realität vorbei.","a"),
  [("KI kann helfen, Lerninhalte auf andere Weise zu verstehen.","b","Petersen: que se lo expliquen de otra forma."),
   ("Prüfungsformen müssen an die neuen Möglichkeiten angepasst werden.","a","Schulte: cambiar las tareas."),
   ("Die Anstrengung beim Formulieren ist ein wesentlicher Teil des Lernens.","b","Petersen: ese esfuerzo es el aprendizaje."),
   ("Die Frage der Datensicherheit ist an Schulen meist ungeklärt.","c","Marković: hasta ahora apenas se aclara."),
   ("Lehrkräfte werden durch KI langfristig überflüssig.","0","Nadie lo afirma."),
   ("Der Nutzen der KI wird in der öffentlichen Debatte überschätzt.","0","Nadie habla del debate público en esos términos."),
   ("Viele Programme gehören Unternehmen, die nicht in Europa ansässig sind.","c","Marković: servidores fuera de Europa.")])),
]
C1_LESEN+=[
C1(7,
 ("Das stille Sterben der Insekten",
  """Als im Jahr 2017 eine Studie aus Krefeld veröffentlicht wurde, (0) ___ sie weit über Fachkreise hinaus für Aufsehen. Ehrenamtliche Insektenkundler hatten über fast drei Jahrzehnte hinweg in Naturschutzgebieten Fluginsekten gefangen und gewogen. Das Ergebnis: Die Biomasse war (1) ___ mehr als 75 Prozent zurückgegangen.

Die Studie hatte (2) ___ deshalb so großes Gewicht, weil die Untersuchungsgebiete eigentlich geschützt waren. Wenn selbst dort die Insekten verschwinden, so die Überlegung, wie mag es dann erst in der intensiv genutzten Agrarlandschaft (3) ___?

Über die Ursachen wird nach wie vor diskutiert. Als Hauptverdächtige gelten der Verlust von Lebensräumen, der Einsatz von Pestiziden sowie die Überdüngung. Auch der Klimawandel und die zunehmende Lichtverschmutzung (4) ___ eine Rolle spielen.

Die Folgen eines anhaltenden Rückgangs wären gravierend. Rund drei Viertel der weltweit wichtigsten Nutzpflanzen sind zumindest teilweise auf die Bestäubung durch Tiere (5) ___. Zudem dienen Insekten zahlreichen Vögeln, Fledermäusen und Amphibien als Nahrung.

Inzwischen hat die Politik reagiert. Ein Aktionsprogramm (6) ___ unter anderem vor, den Einsatz bestimmter Pflanzenschutzmittel einzuschränken und mehr Blühflächen zu schaffen. Landwirtschaftsverbände warnen jedoch vor Einbußen und fordern, die Betriebe für zusätzliche Leistungen im Naturschutz (7) ___ zu entschädigen.

Auch jeder Einzelne kann etwas beitragen – etwa (8) ___ man im eigenen Garten auf Schottersteine verzichtet und heimische Pflanzen wachsen lässt.""",
  ["sorgte","machte","führte","erregte"],
  [(["um","von","auf","bei"],"Disminución porcentual: «um 75 Prozent zurückgehen»."),
   (["vor allem","überhaupt","dagegen","jedoch"],"«vor allem deshalb, weil …» = sobre todo porque. «dagegen/jedoch» marcan contraste inexistente."),
   (["aussehen","ausfallen","aussagen","ausgehen"],"«Wie sieht es … aus?» = ¿cómo será la situación? Fórmula impersonal con «es»."),
   (["dürften","wollen","brauchen","lassen"],"«dürften» = probablemente (suposición prudente, en línea con «wird diskutiert»). «wollen» no tiene sentido con sujetos no humanos; «brauchen» exigiría «zu» y negación; «lassen» no encaja."),
   (["angewiesen","abhängig","bedürftig","verwiesen"],"«auf etwas angewiesen sein». «abhängig» va con «von»; «bedürftig» con genitivo; «verwiesen» = remitido."),
   (["sieht","stellt","legt","hält"],"Verbo separable «vorsehen»: «sieht … vor» = prevé."),
   (["angemessen","angenommen","angeblich","anständig"],"«angemessen entschädigen» = indemnizar adecuadamente. «angeblich» = supuestamente, no encaja en una exigencia."),
   (["indem","sodass","damit","obwohl"],"«indem» indica el modo (cómo contribuir). «sodass» = consecuencia, «damit» = finalidad, «obwohl» = concesión: ninguno responde a «¿cómo?».")]),
 ("Gemeinsam statt allein: Die Renaissance der Genossenschaften",
  """Sie gelten als etwas verstaubt, als Relikt des 19. Jahrhunderts: Genossenschaften. Dabei erleben sie in Deutschland seit einigen Jahren eine bemerkenswerte Wiederbelebung. Ob Dorfläden, Energieprojekte, Wohnungsbau oder sogar Kneipen – immer häufiger schließen sich Bürgerinnen und Bürger zusammen, um gemeinsam ein Unternehmen zu gründen und zu betreiben.

Die Idee ist so einfach wie wirkungsvoll. Mehrere Personen erwerben Anteile an einem Unternehmen, das ihnen anschließend gemeinsam gehört. Anders als bei einer Aktiengesellschaft hat dabei jedes Mitglied grundsätzlich eine Stimme – unabhängig davon, wie viele Anteile es besitzt. Ziel ist nicht in erster Linie die Gewinnmaximierung, sondern die Förderung der Mitglieder, etwa durch günstigen Wohnraum oder eine sichere Versorgung.

Ihren Ursprung hat die Genossenschaftsidee in der Not. Mitte des 19. Jahrhunderts gründeten Hermann Schulze-Delitzsch und Friedrich Wilhelm Raiffeisen unabhängig voneinander die ersten Genossenschaften, um Handwerkern und Bauern den Zugang zu Krediten zu ermöglichen, die ihnen die Banken verweigerten. Das Prinzip der Selbsthilfe war so erfolgreich, dass die UNESCO die Genossenschaftsidee 2016 als immaterielles Kulturerbe der Menschheit anerkannte.

Dass Genossenschaften gerade jetzt wieder an Zulauf gewinnen, hat verschiedene Gründe. In vielen ländlichen Regionen schließen Geschäfte, Gaststätten und Arztpraxen, weil sie sich für private Betreiber nicht mehr rechnen. Bewohner, die sich damit nicht abfinden wollen, nehmen die Versorgung selbst in die Hand. In den Städten wiederum suchen Menschen angesichts steigender Mieten nach Alternativen zum freien Wohnungsmarkt. Und in der Energiewende haben sich Hunderte Bürgerenergiegenossenschaften gegründet, die Solar- oder Windparks betreiben.

Hinzu kommt ein Bedürfnis nach Mitbestimmung, das sich nicht allein ökonomisch erklären lässt. Wer Mitglied einer Genossenschaft ist, entscheidet über deren Geschicke mit und identifiziert sich in der Regel stärker mit dem Unternehmen als ein gewöhnlicher Kunde. Soziologen sehen darin eine Reaktion auf das Gefühl, wirtschaftlichen Entwicklungen ohnmächtig ausgeliefert zu sein.

Allerdings ist die genossenschaftliche Organisation kein Selbstläufer. Die demokratischen Entscheidungsprozesse können langwierig sein, und nicht selten hängt der Erfolg an einigen wenigen Engagierten, die einen Großteil der Arbeit leisten. Lassen diese in ihrem Einsatz nach oder ziehen sie sich zurück, gerät das Projekt schnell in Schwierigkeiten. Zudem unterliegen Genossenschaften einer regelmäßigen Pflichtprüfung durch einen Verband, die gerade für kleine Projekte mit erheblichen Kosten verbunden ist.

Dennoch fällt die Bilanz insgesamt positiv aus. Genossenschaften gelten als die Rechtsform mit der geringsten Insolvenzquote in Deutschland. Fachleute führen dies unter anderem auf die Prüfungspflicht zurück, aber auch darauf, dass die Mitglieder eher an langfristiger Stabilität als an schnellen Gewinnen interessiert sind.""",
  [("In einer Genossenschaft …",["hat jedes Mitglied unabhängig von seinen Anteilen gleiches Stimmrecht.","richtet sich das Stimmrecht der Mitglieder nach der Zahl ihrer jeweiligen Anteile.","steht die Gewinnmaximierung im Vordergrund."],"Una persona, un voto. Lo de los votos según participaciones es la sociedad anónima."),
   ("Die ersten Genossenschaften entstanden, um …",["Menschen ohne Zugang zu Bankkrediten zu helfen.","den Handel zwischen Stadt und Land zu fördern.","staatliche Banken zu ersetzen."],"Crédito para artesanos y campesinos rechazados por los bancos."),
   ("Auf dem Land werden Genossenschaften gegründet, weil …",["Einrichtungen schließen, die sich privat nicht mehr lohnen.","die Mieten dort stark gestiegen sind.","der Staat dies seit einigen Jahren mit viel Geld fördert."],"Cierres por falta de rentabilidad. Los alquileres son el motivo urbano."),
   ("Soziologen deuten das Interesse an Genossenschaften auch als …",["Antwort auf ein Gefühl der wirtschaftlichen Machtlosigkeit.","Rückkehr zu traditionellen Familienstrukturen auf dem Land.","Folge staatlicher Werbekampagnen."],"Reacción al sentimiento de impotencia."),
   ("Eine Schwierigkeit vieler Genossenschaften besteht darin, dass …",["sie oft von wenigen besonders aktiven Mitgliedern abhängen.","sie keine Kredite aufnehmen dürfen.","die einfachen Mitglieder bei Entscheidungen zu wenig Mitspracherecht haben."],"Dependencia de unos pocos comprometidos."),
   ("Die vorgeschriebene Prüfung durch einen Verband …",["belastet kleine Genossenschaften finanziell, trägt aber zur Stabilität bei.","wurde inzwischen abgeschafft.","ist für kleine Projekte kostenlos."],"Cara para los pequeños, pero se cita como causa de la baja insolvencia."),
   ("Insgesamt gelten Genossenschaften als …",["besonders selten von Insolvenz betroffen.","wirtschaftlich wenig erfolgreich.","vor allem für Großstädte geeignet."],"La forma jurídica con menor tasa de insolvencia.")]),
 T3("Warum wir schlafen",
  """Ein Drittel unseres Lebens verbringen wir im Schlaf. (16) ___ Warum Lebewesen überhaupt schlafen, gehört dennoch zu den großen offenen Fragen der Biologie.

Aus evolutionärer Sicht ist Schlaf zunächst rätselhaft. (17) ___ Dennoch ist bisher kein Tier mit einem Gehirn bekannt, das gänzlich ohne Schlaf auskommt.

Eine der einflussreichsten Theorien besagt, dass Schlaf dem Gedächtnis dient. (18) ___ Inhalte, die tagsüber gelernt wurden, werden dabei gefestigt und mit vorhandenem Wissen verknüpft.

Eine weitere Funktion wurde erst vor gut zehn Jahren entdeckt. (19) ___ Dadurch werden unter anderem Eiweißablagerungen beseitigt, die mit Demenzerkrankungen in Verbindung gebracht werden.

Wie viel Schlaf ein Mensch braucht, ist individuell verschieden. (20) ___ Nur ein sehr kleiner Teil der Bevölkerung kommt dauerhaft mit deutlich weniger aus, ohne Schaden zu nehmen.

Viele Menschen in Industrieländern schlafen jedoch regelmäßig zu wenig. (21) ___ Hinzu kommen lange Arbeitszeiten und der abendliche Blick auf Bildschirme.

Die Folgen sind nicht zu unterschätzen. (22) ___ Bereits eine Nacht mit stark verkürztem Schlaf beeinträchtigt die Reaktionsfähigkeit ähnlich wie ein leichter Alkoholrausch.

Schlafforscher fordern deshalb, Schlaf nicht länger als verlorene Zeit zu betrachten. (23) ___""",
  [("Und doch wissen wir erstaunlich wenig über ihn.","Contraste con la duración; «dennoch» en la frase siguiente continúa la idea."),
   ("Ein schlafendes Tier kann weder Nahrung suchen noch sich vor Feinden schützen.","Por qué es un enigma evolutivo; «Dennoch» lo contrapone."),
   ("Im Schlaf werden Erlebnisse des Tages im Gehirn gewissermaßen noch einmal abgespielt.","Explica la teoría; «dabei» remite a esa reproducción."),
   ("Während wir schlafen, wird das Gehirn intensiver von Flüssigkeit durchspült als im Wachzustand.","La función descubierta; «Dadurch» se refiere al lavado."),
   ("Die meisten Erwachsenen benötigen jedoch zwischen sieben und neun Stunden.","Concreta la cifra; luego la minoría que necesita menos."),
   ("Ein Grund dafür ist, dass Schlaf häufig als Zeitverschwendung gilt.","Primera causa; «Hinzu kommen» añade otras."),
   ("Schlafmangel erhöht das Risiko für Herz-Kreislauf-Erkrankungen und Übergewicht.","Consecuencias; luego el ejemplo de una sola noche."),
   ("Er sei vielmehr eine Investition in Gesundheit und Leistungsfähigkeit.","Cierre: «Er» = el sueño, en Konjunktiv I.")],
  ["Träume lassen sich bis heute nicht wissenschaftlich untersuchen.",
   "Kinder schlafen in der Regel weniger als Erwachsene."],7316),
 ("Tourismus in historischen Städten",
  [("Dr. Paula Engel, Tourismusforscherin","Von „Overtourism“ zu sprechen, greift oft zu kurz. Das Problem sind selten die Touristenzahlen an sich, sondern ihre Konzentration: auf wenige Straßen, wenige Wochen im Jahr, wenige Stunden am Tag. Wer die Ströme besser verteilt, etwa durch Zeitfenster oder die Bewerbung weniger bekannter Viertel, kann viel erreichen, ohne den Tourismus zu begrenzen."),
   ("Luca Ferrante, Bürgerinitiative Altstadt","Für die Bewohner ist die Grenze längst überschritten. In unserem Viertel sind die meisten Wohnungen zu Ferienapartments geworden, der Bäcker hat einem Souvenirladen Platz gemacht. Ohne strenge Regeln für die Kurzzeitvermietung wird die Altstadt zu einer Kulisse, in der niemand mehr wohnt."),
   ("Katrin Möller, Stadtkämmerin","Man darf nicht vergessen, dass zahlreiche Arbeitsplätze am Tourismus hängen. Gleichzeitig verursacht er Kosten, etwa für Reinigung und Infrastruktur, die bislang die Allgemeinheit trägt. Eine Abgabe für Tagesgäste halte ich deshalb für fair – sie sollte aber zweckgebunden sein und den Bewohnern zugutekommen.")],
  ("Nicht die Menge der Besucher, sondern ihre ungleiche Verteilung ist das Hauptproblem.","a"),
  [("Der Wohnraum für Einheimische wird zunehmend verdrängt.","b","Ferrante: los pisos se han vuelto apartamentos turísticos."),
   ("Besucher sollten an den Kosten beteiligt werden, die sie verursachen.","c","Möller: tasa para visitantes de un día."),
   ("Weniger bekannte Stadtteile sollten stärker beworben werden.","a","Engel: promocionar barrios menos conocidos."),
   ("Kreuzfahrtschiffe sollten aus der Innenstadt verbannt werden.","0","Nadie menciona cruceros."),
   ("Die Einnahmen aus einer Abgabe sollten den Einwohnern nützen.","c","Möller: «zweckgebunden», en beneficio de los vecinos."),
   ("Die Versorgung der Bewohner mit Alltagsgeschäften leidet.","b","Ferrante: la panadería sustituida por una tienda de souvenirs."),
   ("Die Zahl der Touristen sollte gesetzlich begrenzt werden.","0","Engel propone justo no limitar; nadie lo pide.")])),
]
C1_LESEN+=[
C1(8,
 ("Museen im digitalen Zeitalter",
  """Noch vor wenigen Jahren hätte kaum ein Museumsdirektor daran gedacht, die eigenen Bestände kostenlos im Internet (0) ___ zu stellen. Zu groß war die Sorge, dann würde niemand mehr ins Museum kommen.

Inzwischen hat ein Umdenken (1) ___. Zahlreiche Häuser haben ihre Sammlungen digitalisiert und Hunderttausende Abbildungen online veröffentlicht, viele davon in hoher Auflösung und frei (2) ___ Nutzungsrechte. Die befürchteten Besucherrückgänge sind (3) ___ ausgeblieben; manche Museen berichten sogar, dass gerade jüngere Menschen über digitale Angebote den Weg in die Ausstellung finden.

Die Digitalisierung (4) ___ allerdings auch Fragen auf. Wer ein Gemälde nur auf dem Bildschirm betrachtet, erlebt weder seine tatsächliche Größe noch die Struktur der Farbe. Kritiker befürchten, dass das Original zunehmend an Bedeutung verliert, (5) ___ es jederzeit auf jedem Smartphone abrufbar ist.

Hinzu kommt ein ganz praktisches Problem: Die Digitalisierung ist teuer, und die Mittel dafür müssen meist (6) ___ Rahmen befristeter Projekte eingeworben werden. Ist ein Projekt abgeschlossen, fehlt oft das Geld, um die Daten dauerhaft zu pflegen. Experten warnen deshalb vor einem „digitalen Vergessen“: Dateiformate veralten, Speichermedien werden unlesbar, und was heute mühsam erfasst wurde, könnte in zwanzig Jahren (7) ___ verloren sein.

Die Museen stehen damit vor einer doppelten Aufgabe. Sie müssen nicht nur ihre Objekte bewahren, sondern zunehmend auch deren digitale Abbilder – eine Aufgabe, (8) ___ sie personell und finanziell bislang kaum gewachsen sind.""",
  ["zur Verfügung","zu Verfügung","in Verfügung","zur Verfügbarkeit"],
  [(["eingesetzt","angesetzt","umgesetzt","besetzt"],"Fórmula: «ein Umdenken hat eingesetzt» = ha comenzado un cambio de mentalidad."),
   (["von","ohne","aus","für"],"«frei von Nutzungsrechten» = libre de derechos. «frei» rige «von»."),
   (["weitgehend","weitgehender","weithin bekannt","weitläufig"],"«weitgehend ausgeblieben» = en gran medida no se han producido. «weitläufig» = extenso (espacio); el comparativo y «weithin bekannt» no encajan."),
   (["wirft","stellt","bringt","legt"],"Colocación: «Fragen aufwerfen». «stellt … auf» = monta, establece."),
   (["sobald","bevor","obwohl","damit"],"«sobald» = en cuanto (está disponible en cualquier móvil). «obwohl» invierte la lógica; «bevor» y «damit» (finalidad) no tienen sentido."),
   (["im","in","am","zum"],"Fórmula fija: «im Rahmen» (en el marco de)."),
   (["unwiederbringlich","unweigerlich","unwiderstehlich","unverzüglich"],"«unwiederbringlich verloren» = perdido para siempre. «unverzüglich» = sin demora; «unwiderstehlich» = irresistible."),
   (["der","die","denen","deren"],"«einer Aufgabe gewachsen sein» rige dativo: «eine Aufgabe, der sie … gewachsen sind».")]),
 ("Die Macht der Erwartung",
  """Dass Zuckerpillen wirken können, ist seit Langem bekannt. In klinischen Studien wird die Wirksamkeit neuer Medikamente deshalb stets mit der eines Scheinpräparats verglichen, das keinen Wirkstoff enthält. Lange galt der sogenannte Placeboeffekt dabei vor allem als Störfaktor, den es herauszurechnen gilt. Inzwischen interessiert sich die Forschung zunehmend für den Effekt selbst – und kommt zu bemerkenswerten Ergebnissen.

Mithilfe bildgebender Verfahren konnte gezeigt werden, dass Placebos im Gehirn messbare Veränderungen hervorrufen. Bei Schmerzpatienten etwa werden körpereigene Substanzen ausgeschüttet, die ähnlich wie Schmerzmittel wirken. Der Placeboeffekt ist also keineswegs bloße Einbildung, sondern hat eine biologische Grundlage. Entscheidend ist dabei die Erwartung: Wer davon ausgeht, dass eine Behandlung hilft, bei dem setzt der Körper Mechanismen in Gang, die tatsächlich Linderung verschaffen können.

Wie stark dieser Effekt ist, hängt von zahlreichen Faktoren ab. Größere Tabletten wirken in Studien stärker als kleine, Spritzen stärker als Tabletten, teure Präparate stärker als billige. Auch die Zuwendung der Ärztin oder des Arztes spielt eine wichtige Rolle. Patienten, die sich ernst genommen und gut informiert fühlen, sprechen nachweislich besser auf eine Behandlung an.

Das Gegenstück zum Placebo ist der sogenannte Noceboeffekt. Wer erwartet, dass ein Medikament Nebenwirkungen hat, entwickelt diese häufiger – selbst wenn er nur ein Scheinpräparat erhalten hat. In Studien klagten Teilnehmende der Placebogruppe nicht selten über genau die Beschwerden, die im Beipackzettel des echten Medikaments aufgeführt waren. Fachleute schätzen, dass ein erheblicher Teil der Nebenwirkungen, über die Patientinnen und Patienten berichten, auf diesen Effekt zurückzuführen ist.

Für die Medizin ergibt sich daraus ein Dilemma. Ärzte sind verpflichtet, über mögliche Risiken aufzuklären. Doch genau diese Aufklärung kann Beschwerden auslösen. Einige Forschende plädieren deshalb dafür, die Art der Information zu überdenken: Statt etwa zu sagen, dass zehn Prozent der Patienten unter Kopfschmerzen leiden, könne man betonen, dass neunzig Prozent das Medikament gut vertragen.

Besonders überraschend sind Studien zu sogenannten offenen Placebos. Dabei wird den Patienten ausdrücklich gesagt, dass sie ein Präparat ohne Wirkstoff erhalten. Dennoch berichteten Teilnehmende mit chronischen Rückenschmerzen oder Reizdarm von einer spürbaren Besserung. Wie dies zu erklären ist, ist noch nicht abschließend geklärt. Diskutiert wird unter anderem, dass schon das Ritual der Einnahme eine Wirkung entfalten kann. Ein Ersatz für wirksame Therapien, darin sind sich die Fachleute einig, sind Placebos jedoch nicht.""",
  [("Früher wurde der Placeboeffekt in der Forschung vor allem …",["als Störgröße betrachtet.","als Heilmethode eingesetzt.","völlig ignoriert."],"Se consideraba un factor perturbador que había que descontar."),
   ("Untersuchungen des Gehirns zeigen, dass Placebos …",["körperliche Prozesse tatsächlich beeinflussen.","nur bei eingebildeten Krankheiten wirken.","keine messbaren Veränderungen bewirken."],"Liberan sustancias propias con efecto analgésico."),
   ("Die Wirkung eines Placebos wird unter anderem verstärkt, wenn …",["sich Patienten von ihrem Arzt gut betreut fühlen.","die Tablette besonders klein ist.","das Präparat wenig kostet."],"Atención médica; las pastillas grandes y caras funcionan mejor, no las pequeñas o baratas."),
   ("Der Noceboeffekt bedeutet, dass …",["negative Erwartungen Beschwerden hervorrufen können.","Placebos keine Nebenwirkungen haben.","Nebenwirkungen nur bei echten Medikamenten auftreten."],"Quien espera efectos secundarios los desarrolla."),
   ("Das Dilemma der Ärzte besteht darin, dass …",["die notwendige Aufklärung selbst Beschwerden verursachen kann.","sie nach geltendem Recht auch in Ausnahmefällen keine Placebos verschreiben dürfen.","Patienten Beipackzettel selten lesen."],"La información obligatoria puede provocar síntomas."),
   ("Einige Forschende schlagen vor, …",["Informationen über Risiken anders zu formulieren.","auf Beipackzettel zu verzichten.","den Patienten mögliche Nebenwirkungen zu verschweigen."],"Enfatizar el 90 % que lo tolera bien; no ocultar."),
   ("Zu offenen Placebos heißt es im Text, dass …",["sie trotz des Wissens der Patienten wirken können.","sie wirksame Therapien ersetzen können.","ihre Wirkung inzwischen vollständig erklärt ist."],"Funcionan aunque el paciente lo sabe; no sustituyen terapias ni está aclarado.")]),
 T3("Der Wald im Stress",
  """Lange galt der deutsche Wald als Inbegriff von Beständigkeit. (16) ___ Heute zeigen die jährlichen Waldzustandsberichte ein alarmierendes Bild.

Nur noch ein kleiner Teil der Bäume gilt als vollkommen gesund. (17) ___ Besonders betroffen ist die Fichte, die vielerorts großflächig abgestorben ist.

Dass gerade die Fichte so stark leidet, hat historische Gründe. (18) ___ Sie wuchs schnell und lieferte begehrtes Bauholz – doch an vielen dieser Standorte ist es ihr heute schlicht zu warm und zu trocken.

Geschwächte Fichten sind zudem ein leichtes Opfer für den Borkenkäfer. (19) ___ In heißen Sommern kann er sich so explosionsartig vermehren.

Was soll an die Stelle der abgestorbenen Wälder treten? (20) ___ Andere setzen auf Baumarten aus wärmeren Regionen, etwa die Douglasie aus Nordamerika.

Fachleute raten vor allem zu Mischwäldern. (21) ___ Fällt eine Art aus, bleiben die anderen bestehen.

Doch auch Mischwälder brauchen Zeit. (22) ___ Die Entscheidungen, die Förster heute treffen, prägen daher die Landschaft für Generationen.

Der Wald ist dabei nicht nur Opfer, sondern auch Hoffnungsträger. (23) ___ Ob er diese Rolle in Zukunft noch erfüllen kann, hängt davon ab, wie gut der Umbau gelingt.""",
  [("Die Bilder vom „Waldsterben“ der Achtzigerjahre schienen längst vergessen.","Contraste con el «Heute»: antes se había olvidado la alarma."),
   ("Bei der Mehrheit sind die Kronen deutlich gelichtet.","Desarrolla el diagnóstico antes de la picea."),
   ("Nach dem Zweiten Weltkrieg wurde sie in großem Stil auch in Gegenden gepflanzt, in denen sie natürlicherweise kaum vorkäme.","Razón histórica; «Sie wuchs schnell» y «diese Standorte» la retoman."),
   ("Unter günstigen Bedingungen bildet er mehrere Generationen pro Jahr.","Explica el «so» de la multiplicación explosiva."),
   ("Manche Forstleute vertrauen darauf, dass sich der Wald von selbst erneuert.","Primera respuesta; «Andere» introduce la segunda."),
   ("Sie gelten als widerstandsfähiger, weil sich das Risiko auf mehrere Arten verteilt.","Por qué mezclados; luego «Fällt eine Art aus…»."),
   ("Bis ein Baum ausgewachsen ist, vergehen oft mehr als hundert Jahre.","Tiempo; por eso las decisiones duran generaciones."),
   ("Er bindet große Mengen Kohlendioxid und ist damit ein wichtiger Klimaschützer.","«Hoffnungsträger»; luego «diese Rolle»."),],
  ["Die Holzpreise sind in den letzten Jahren deutlich gesunken.",
   "Der Borkenkäfer ist erst vor wenigen Jahren nach Europa eingeschleppt worden."],8316),
 ("Weniger Fleisch essen?",
  [("Prof. Dr. Ulrike Hahn, Ernährungswissenschaftlerin","Aus gesundheitlicher Sicht ist die Sache eindeutig: Die meisten Menschen in Deutschland essen etwa doppelt so viel Fleisch, wie empfohlen wird. Ein völliger Verzicht ist dafür gar nicht nötig. Wer seinen Konsum halbiert und dafür mehr Hülsenfrüchte und Gemüse isst, tut seiner Gesundheit bereits einen großen Gefallen."),
   ("Bernd Kühn, Landwirt","Ich habe nichts dagegen, wenn weniger Fleisch gegessen wird – solange es dann besseres Fleisch ist. Das Problem ist, dass der Handel uns zwingt, immer billiger zu produzieren. Wer mehr Tierwohl will, muss auch bereit sein, dafür zu bezahlen. Davon sind viele Verbraucher aber weit entfernt, auch wenn sie in Umfragen etwas anderes sagen."),
   ("Dr. Sina Rothe, Klimaforscherin","Die Tierhaltung verursacht einen erheblichen Teil der landwirtschaftlichen Treibhausgasemissionen. Appelle an den Einzelnen allein werden allerdings wenig ändern. Solange klimaschädliche Produkte durch Subventionen künstlich billig gehalten werden, sendet die Politik die falschen Signale.")],
  ("Der durchschnittliche Fleischkonsum liegt deutlich über den Empfehlungen.","a"),
  [("Es braucht keine vegetarische Ernährung, um gesünder zu leben.","a","Hahn: no hace falta renunciar del todo."),
   ("Die Zahlungsbereitschaft der Kunden entspricht nicht ihren Aussagen.","b","Kühn: en encuestas dicen otra cosa."),
   ("Staatliche Förderung verzerrt die Preise.","c","Rothe: subvenciones que abaratan artificialmente."),
   ("Der Druck der Supermärkte führt zu immer niedrigeren Preisen.","b","Kühn: el comercio obliga a producir más barato."),
   ("Fleischersatzprodukte sind oft ungesünder als Fleisch.","0","Nadie habla de sustitutos."),
   ("Freiwillige Verhaltensänderungen reichen nicht aus.","c","Rothe: los llamamientos individuales cambian poco."),
   ("Fleisch sollte in Schulkantinen nicht mehr angeboten werden.","0","Nadie lo propone.")])),
]
C1_LESEN+=[
C1(9,
 ("Warum wir lügen",
  """Ehrlichkeit gilt in nahezu allen Kulturen als Tugend. Und doch lügen Menschen, wie Studien zeigen, (0) ___ häufig – nach manchen Schätzungen mehrmals täglich. Die meisten dieser Unwahrheiten sind allerdings harmlos: Man lobt das misslungene Essen der Gastgeberin oder behauptet, es gehe einem gut, (1) ___ man eigentlich schlecht geschlafen hat.

Psychologen bezeichnen solche Äußerungen als „soziale Lügen“. Sie dienen nicht dem eigenen Vorteil, sondern sollen das Zusammenleben (2) ___ und andere vor Kränkungen bewahren. Wer konsequent auf sie verzichtet, (3) ___ schnell als taktlos.

Anders verhält es sich bei Lügen, mit denen sich jemand Vorteile verschafft. Interessanterweise lügen auch hier die meisten Menschen nur in (4) ___ Umfang. In Experimenten, in denen Teilnehmende unbeobachtet ein Würfelergebnis melden sollten, das ihre Bezahlung bestimmte, übertrieben viele zwar ein wenig, kaum jemand aber (5) ___ das höchstmögliche Ergebnis an. Offenbar möchten wir uns selbst trotz kleiner Schummeleien weiterhin als ehrliche Menschen (6) ___.

Lügen zu erkennen, fällt den meisten übrigens schwer. Entgegen einer verbreiteten Annahme verrät sich ein Lügner selten durch einen ausweichenden Blick. In Studien lagen selbst Polizisten und Richter bei der Einschätzung, ob jemand die Wahrheit sagt, kaum häufiger richtig, als es (7) ___ reinem Zufall zu erwarten wäre.

Ganz ohne Lügen, so das Fazit vieler Forschender, käme unsere Gesellschaft wohl nicht aus. Entscheidend sei, (8) ___ welchem Zweck sie eingesetzt werden.""",
  ["erstaunlich","erstaunt","staunend","erstaunlicher"],
  [(["obwohl","sodass","damit","weil"],"Concesión: dice que está bien aunque durmió mal."),
   (["erleichtern","erleichtert","leicht machen","erleichternd"],"Tras «sollen» va infinitivo: «erleichtern». «leicht machen» necesitaría otra estructura («leichter machen»)."),
   (["gilt","hält","wird","sieht"],"«als … gelten» = ser considerado. «hält» exigiría «für»; «wird» exigiría adjetivo sin «als»."),
   (["begrenztem","begrenzten","begrenzter","begrenzt"],"«in begrenztem Umfang»: dativo masculino sin artículo → terminación fuerte «-em»."),
   (["gab","stellte","teilte","nannte"],"«ein Ergebnis angeben» → «gab … an». «anstellen» y «anteilen» no tienen ese sentido y «nennen» no lleva «an»."),
   (["betrachten","beachten","achten","schätzen"],"«sich als … betrachten» = verse a sí mismo como. «beachten/achten» no admiten «als»."),
   (["bei","durch","mit","an"],"«bei reinem Zufall» = si fuera puro azar (dativo). «durch» exigiría acusativo «reinen»; «mit/an» no encajan."),
   (["zu","für","aus","um"],"«zu welchem Zweck» = con qué fin. «für» exigiría acusativo («welchen»); «aus/um» no forman esta expresión.")]),
 ("Fachkräfte gesucht",
  """In kaum einer Debatte über die Zukunft der deutschen Wirtschaft fehlt er: der Fachkräftemangel. Handwerksbetriebe finden keine Auszubildenden, Krankenhäuser keine Pflegekräfte, Schulen keine Lehrerinnen und Lehrer. Nach Berechnungen von Wirtschaftsforschungsinstituten könnten in den kommenden Jahren mehrere Millionen Arbeitskräfte fehlen. Die Ursache liegt vor allem in der Demografie: Die geburtenstarken Jahrgänge der Fünfziger- und Sechzigerjahre gehen nach und nach in Rente, während deutlich weniger junge Menschen nachrücken.

Dabei ist der Begriff selbst nicht unumstritten. Einige Ökonomen weisen darauf hin, dass von einem echten Mangel nur dann die Rede sein könne, wenn Stellen trotz steigender Löhne unbesetzt bleiben. In manchen Branchen, in denen besonders laut über fehlendes Personal geklagt werde, seien die Gehälter jedoch über Jahre kaum gestiegen. Hier handle es sich weniger um einen Mangel an Arbeitskräften als um einen Mangel an attraktiven Arbeitsbedingungen.

Unbestritten ist, dass sich die Lage regional und nach Berufen stark unterscheidet. Während Ingenieure in Süddeutschland händeringend gesucht werden, finden Geisteswissenschaftlerinnen in manchen Großstädten nur schwer eine passende Stelle. Auch innerhalb einzelner Berufe gibt es große Unterschiede: In der Altenpflege ist der Bedarf deutlich größer als in der Krankenpflege.

Zur Lösung des Problems werden verschiedene Wege diskutiert. Ein naheliegender Ansatz besteht darin, das vorhandene Potenzial im Inland besser zu nutzen. Viele Frauen arbeiten in Teilzeit, häufig nicht ganz freiwillig, sondern weil Betreuungsplätze für Kinder fehlen. Auch ältere Beschäftigte könnten länger im Beruf bleiben, wenn die Bedingungen stimmten. Zudem verlassen jedes Jahr zahlreiche Jugendliche die Schule ohne Abschluss – ein Potenzial, das bislang weitgehend ungenutzt bleibt.

Ein zweiter Ansatz ist die gezielte Zuwanderung. Deutschland hat in den vergangenen Jahren die Regeln für die Einwanderung von Fachkräften mehrfach gelockert. Dennoch kommen weniger qualifizierte Arbeitskräfte als erhofft. Als Hindernisse gelten neben der Sprache vor allem die langwierige Anerkennung ausländischer Abschlüsse und die schleppende Bearbeitung von Visumsanträgen. Hinzu kommt, dass Deutschland mit anderen Industrieländern um dieselben Köpfe konkurriert – und dabei nicht immer als besonders einladend wahrgenommen wird.

Schließlich setzen viele Unternehmen auf Technik. Automatisierung und künstliche Intelligenz sollen Tätigkeiten übernehmen, für die sich keine Arbeitskräfte mehr finden. In der Industrie ist dies bereits weit fortgeschritten. In personennahen Dienstleistungen wie der Pflege oder der Kinderbetreuung sind die Möglichkeiten dagegen begrenzt. Fachleute sind sich deshalb einig, dass keine der Maßnahmen allein ausreichen wird.""",
  [("Der Fachkräftemangel ist vor allem darauf zurückzuführen, dass …",["mehr Menschen in Rente gehen, als junge nachkommen.","immer weniger Menschen eine Ausbildung machen wollen.","viele Fachkräfte ins Ausland abwandern."],"Demografía: jubilación de los baby boomers."),
   ("Einige Ökonomen kritisieren, dass …",["manche Branchen über Mangel klagen, ohne die Löhne zu erhöhen.","die Zahlen zum Fachkräftemangel gefälscht seien.","die Löhne in Deutschland insgesamt zu hoch seien."],"Falta de buenas condiciones más que de trabajadores."),
   ("Der Bedarf an Fachkräften …",["unterscheidet sich je nach Region und Beruf erheblich.","ist in allen Berufen etwa gleich groß.","ist in Großstädten am größten."],"Diferencias regionales y por profesión."),
   ("Viele Frauen arbeiten in Teilzeit, weil …",["es oft an Kinderbetreuung mangelt.","sie grundsätzlich weniger arbeiten wollen.","Vollzeitstellen schlechter bezahlt werden."],"«nicht ganz freiwillig», faltan plazas de guardería."),
   ("Trotz erleichterter Einwanderungsregeln …",["bleibt die Zuwanderung von Fachkräften hinter den Erwartungen zurück.","kommen nach Ansicht des Textes viel zu viele unqualifizierte Arbeitskräfte ins Land.","haben andere Länder ihre Regeln verschärft."],"Llegan menos de los esperados."),
   ("Als Hindernis für die Zuwanderung nennt der Text unter anderem …",["bürokratische Verzögerungen.","zu niedrige Löhne in vielen Berufen.","fehlende Wohnungen."],"Reconocimiento de títulos y visados lentos."),
   ("Automatisierung …",["kann vor allem in der Pflege nur begrenzt helfen.","wird das Problem nach Ansicht der Fachleute allein lösen.","ist in der Industrie bisher kaum verbreitet."],"Límites en servicios personales; ninguna medida basta sola.")]),
 T3("Musik im Kopf",
  """Kaum eine Tätigkeit beansprucht das Gehirn so umfassend wie das Musizieren. (16) ___ Gleichzeitig müssen Bewegungen der Finger oder der Stimme millisekundengenau koordiniert werden.

Neurowissenschaftler haben festgestellt, dass sich die Gehirne von Berufsmusikern messbar von denen anderer Menschen unterscheiden. (17) ___ Je früher jemand mit dem Instrumentalunterricht begonnen hat, desto ausgeprägter sind diese Unterschiede.

Lange wurde daraus geschlossen, dass Musik auch andere Fähigkeiten fördere. (18) ___ Eine Studie aus den Neunzigerjahren schien zu zeigen, dass Studierende nach dem Hören einer Mozart-Sonate bessere Ergebnisse in räumlichen Denkaufgaben erzielten.

Der sogenannte Mozart-Effekt löste einen regelrechten Boom aus. (19) ___ Spätere Untersuchungen konnten den Effekt jedoch kaum bestätigen; er war, wenn überhaupt, gering und nur von kurzer Dauer.

Anders verhält es sich offenbar beim aktiven Musizieren. (20) ___ Allerdings ist schwer zu klären, ob dies an der Musik selbst liegt oder daran, dass musizierende Kinder häufiger aus bildungsnahen Familien stammen.

Unstrittig ist dagegen die Bedeutung der Musik in der Therapie. (21) ___ Menschen mit Demenz etwa erinnern sich oft noch an Lieder aus ihrer Jugend, wenn andere Erinnerungen längst verblasst sind.

Auch nach einem Schlaganfall kann Musik helfen. (22) ___ Einige Betroffene, die nicht mehr sprechen können, sind dennoch in der Lage, bekannte Lieder mitzusingen.

Musik, so lässt sich zusammenfassen, ist kein Wundermittel. (23) ___""",
  [("Melodie, Rhythmus und Harmonie werden in verschiedenen Hirnregionen zugleich verarbeitet.","Concreta el «umfassend»; «Gleichzeitig» añade la coordinación."),
   ("Bestimmte Bereiche, etwa für die Steuerung der Hände, sind bei ihnen größer ausgebildet.","Concreta las diferencias; luego «diese Unterschiede»."),
   ("Besonders bekannt wurde eine These, die bis heute nachwirkt.","Introduce el estudio de los noventa."),
   ("Eltern spielten ihren Babys klassische Musik vor, und Firmen verkauften entsprechende CDs.","Ejemplo del boom antes del «jedoch»."),
   ("Kinder, die über Jahre ein Instrumentspiel lernen, schneiden in manchen Tests tatsächlich besser ab.","Resultado positivo; luego la duda sobre la causa («dies»)."),
   ("In der Behandlung verschiedener Erkrankungen wird sie erfolgreich eingesetzt.","Uso terapéutico; luego el ejemplo de la demencia."),
   ("Sprache und Gesang werden nämlich teilweise in unterschiedlichen Bereichen des Gehirns gesteuert.","Explica por qué pueden cantar sin hablar."),
   ("Sie kann jedoch auf vielfältige Weise zu Wohlbefinden und Gesundheit beitragen.","Cierre que matiza «kein Wundermittel».")],
  ["Mozart selbst hatte nie Unterricht in Musiktheorie erhalten.",
   "Wer laute Musik hört, kann sich nicht konzentrieren."],9316),
 ("Lebenslanges Lernen",
  [("Prof. Dr. Petra Kranz, Weiterbildungsforscherin","Alle reden vom lebenslangen Lernen, aber die Weiterbildung erreicht vor allem diejenigen, die ohnehin gut ausgebildet sind. Geringqualifizierte nehmen deutlich seltener teil – obwohl gerade ihre Arbeitsplätze durch den technischen Wandel am stärksten gefährdet sind. Solange wir das nicht ändern, vergrößert Weiterbildung die Ungleichheit eher, als dass sie sie verringert."),
   ("Markus Feld, Ausbildungsleiter bei einem Logistikkonzern","Die klassischen Seminare, bei denen man drei Tage in einem Hotel sitzt, haben ausgedient. Unsere Beschäftigten lernen heute in kurzen Einheiten direkt am Arbeitsplatz, oft mit dem Tablet. Das Wissen wird sofort angewendet und bleibt deshalb viel besser hängen."),
   ("Dr. Annette Lorenz, Neurologin","Die Vorstellung, ab einem gewissen Alter könne man nichts Neues mehr lernen, ist schlicht falsch. Das Gehirn bleibt bis ins hohe Alter veränderbar. Ältere lernen anders, oft langsamer, aber gründlicher, weil sie Neues mit vorhandenem Wissen verknüpfen können. Wer geistig aktiv bleibt, schützt sich zudem ein Stück weit vor kognitivem Abbau.")],
  ("Weiterbildung kommt oft denen zugute, die sie am wenigsten brauchen.","a"),
  [("Lernen im Arbeitsalltag ist wirksamer als mehrtägige Kurse.","b","Feld: unidades cortas en el puesto de trabajo."),
   ("Lernfähigkeit ist keine Frage des Alters.","c","Lorenz: el cerebro sigue siendo moldeable."),
   ("Der Staat sollte Weiterbildung vollständig finanzieren.","0","Nadie habla de financiación pública."),
   ("Wer seine Kenntnisse direkt anwendet, behält sie besser.","b","Feld: se aplica en seguida y se retiene mejor."),
   ("Menschen mit geringer Qualifikation sind vom Wandel besonders bedroht.","a","Kranz: sus puestos son los más amenazados."),
   ("Ältere Menschen profitieren von ihrer Erfahrung beim Lernen.","c","Lorenz: conectan lo nuevo con lo que ya saben."),
   ("Online-Kurse haben eine hohe Abbruchquote.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(10,
 ("Weniger ist mehr?",
  """Ausmisten liegt im Trend. Ratgeber, die dazu (0) ___, sich von überflüssigen Dingen zu trennen, stehen seit Jahren auf den Bestsellerlisten, und in sozialen Netzwerken zeigen Menschen stolz ihre fast leeren Wohnungen. Der Minimalismus verspricht nicht nur mehr Ordnung, sondern auch mehr Freiheit: Wer weniger besitzt, so die Botschaft, (1) ___ weniger Sorgen.

Tatsächlich besitzt ein durchschnittlicher Haushalt in Mitteleuropa Schätzungen zufolge mehrere Tausend Gegenstände, von (2) ___ viele kaum oder nie benutzt werden. Psychologen bestätigen, dass Unordnung als belastend empfunden werden kann. Ein aufgeräumtes Umfeld, so ihre Erkenntnis, erleichtert es manchen Menschen, sich zu konzentrieren.

Kritiker halten den Trend dennoch für widersprüchlich. Minimalismus müsse man sich erst einmal leisten können, (3) ___ sie. Wer wenig Geld hat, hebe Dinge auf, weil er nicht sicher sein könne, sie bei Bedarf neu kaufen zu können. Zudem werde das Ausmisten (4) ___ selbst zum Konsumprodukt: Es gibt Kurse, Beratungen und spezielle Aufbewahrungssysteme, die teuer verkauft werden.

Auch ökologisch ist die Bilanz nicht (5) ___ positiv. Wer regelmäßig aussortiert und anschließend neu kauft, verbraucht unter Umständen mehr Ressourcen als jemand, der seine Dinge lange behält. Nachhaltig ist Minimalismus nur dann, wenn er mit einem (6) ___ Kaufverhalten einhergeht.

Vielleicht liegt der eigentliche Wert der Bewegung darin, dass sie zum Nachdenken (7) ___: darüber, was wir wirklich brauchen, und darüber, (8) ___ wir unser Glück von Besitz abhängig machen.""",
  ["auffordern","aufhören","anfordern","abraten"],
  [(["hat","macht","nimmt","bereitet"],"«Sorgen haben». «Sorgen machen» exige reflexivo («macht sich Sorgen»); «bereiten» exige un dativo de persona; «Sorgen nehmen» no existe."),
   (["denen","welchen","deren","die"],"«von denen viele» = de los cuales muchos (dativo plural tras «von»)."),
   (["argumentieren","argumentiert","Argumente","argumentierend"],"Inciso de cita: «…, argumentieren sie». Hace falta un verbo conjugado en 3.ª plural."),
   (["mittlerweile","ehemals","damals","zuvor"],"«mittlerweile» = a estas alturas, con presente. «ehemals/damals/zuvor» remiten al pasado y chocan con «werde … zum Konsumprodukt» (hoy hay cursos y asesorías)."),
   (["zwangsläufig","zwanghaft","gezwungen","erzwungen"],"«nicht zwangsläufig» = no necesariamente. «zwanghaft» = compulsivo."),
   (["bewussten","bewusst","bewusstem","bewusster"],"«mit einem bewussten Kaufverhalten»: dativo neutro con artículo indefinido → «-en»."),
   (["anregt","anregen","regt","erregt"],"Verbo en subordinada (con «dass»): «anregt» (separable unido al final). «regt» quedaría sin partícula; «erregt» = excita."),
   (["inwieweit","sodass","damit","obwohl"],"«darüber, inwieweit …» = hasta qué punto. Las otras conjunciones no introducen una pregunta indirecta.")]),
 ("Die Stadt der kurzen Wege",
  """Paris hat es vorgemacht, viele andere Städte wollen nachziehen: Unter dem Schlagwort „15-Minuten-Stadt“ wird ein Planungsprinzip diskutiert, nach dem alle wichtigen Ziele des Alltags – Arbeitsplatz, Schule, Supermarkt, Arzt, Park – innerhalb einer Viertelstunde zu Fuß oder mit dem Fahrrad erreichbar sein sollen. Die Idee stammt von dem Stadtforscher Carlos Moreno und ist im Grunde nicht neu. Bis weit ins 20. Jahrhundert waren die meisten Städte genau so organisiert.

Erst mit dem Siegeszug des Autos änderte sich das. Nach dem Zweiten Weltkrieg setzte sich in der Stadtplanung das Leitbild der funktionalen Trennung durch: Wohnen hier, Arbeiten dort, Einkaufen am Stadtrand. Die Wege dazwischen sollten mit dem Auto zurückgelegt werden. Die Folgen sind bis heute sichtbar: breite Straßen, große Parkplätze, Pendlerströme und Stadtviertel, die tagsüber oder abends wie ausgestorben wirken.

Die Befürworter der 15-Minuten-Stadt versprechen sich von der Rückkehr zur Nähe zahlreiche Vorteile. Weniger Autoverkehr bedeute weniger Lärm, bessere Luft und mehr Platz für Grünflächen und Begegnung. Zudem stärke die Durchmischung der Viertel den lokalen Handel und das soziale Miteinander. Wer seine Nachbarn beim Bäcker trifft, so die Überlegung, fühlt sich seinem Viertel stärker verbunden.

Doch das Konzept hat auch heftige Gegner. In sozialen Netzwerken wurde es teilweise als Versuch dargestellt, die Bewegungsfreiheit der Menschen einzuschränken und sie in ihren Vierteln „einzusperren“. Solche Behauptungen entbehren jeder Grundlage; niemand will verbieten, das eigene Viertel zu verlassen. Ernst zu nehmen ist dagegen eine andere Kritik: Werden Stadtviertel durch neue Grünflächen und gute Versorgung attraktiver, steigen häufig auch die Mieten. Die Gefahr besteht, dass am Ende nur noch Wohlhabende in den Genuss der kurzen Wege kommen.

Hinzu kommt, dass sich das Modell nicht ohne Weiteres auf alle Städte übertragen lässt. Paris ist dicht bebaut und verfügt über ein ausgezeichnetes Nahverkehrsnetz. In Städten mit großen Einfamilienhausgebieten am Rand fehlt dagegen schlicht die Bevölkerungsdichte, die nötig wäre, damit sich Geschäfte und Praxen in jedem Viertel lohnen. Auch lassen sich viele Arbeitsplätze, etwa in Industrie oder Logistik, nicht beliebig in Wohnviertel verlagern.

Fachleute sehen die 15-Minuten-Stadt deshalb weniger als starres Modell denn als Orientierung. Es gehe nicht darum, jede Stadt nach einem einheitlichen Muster umzubauen, sondern darum, bei Planungsentscheidungen die Nähe wieder stärker zu berücksichtigen.""",
  [("Die Idee der 15-Minuten-Stadt …",["entspricht der Organisation vieler Städte vor dem Autozeitalter.","wurde zuerst in Paris erfunden.","ist ein völlig neues Konzept, für das es kein Vorbild gibt."],"«im Grunde nicht neu»; Moreno es el autor de la idea, París la aplicó."),
   ("Nach dem Zweiten Weltkrieg …",["wurden Wohnen, Arbeiten und Einkaufen räumlich getrennt.","wurden Städte für Fußgänger umgebaut.","entstanden in den Innenstädten vor allem gemischte Stadtviertel."],"Separación funcional pensada para el coche."),
   ("Befürworter erwarten, dass gemischte Viertel …",["die Bindung der Bewohner an ihre Umgebung stärken.","den Autoverkehr in den Städten vollständig ersetzen.","vor allem den Großhandel fördern."],"Se sienten más unidos a su barrio."),
   ("Die Behauptung, man wolle Menschen in ihren Vierteln „einsperren“, …",["ist laut Text unbegründet.","wird von Stadtplanern bestätigt.","stammt von Carlos Moreno."],"«entbehren jeder Grundlage»."),
   ("Als berechtigte Kritik nennt der Text, dass …",["attraktivere Viertel teurer werden könnten.","Grünflächen zu viel Platz beanspruchen.","der lokale Handel darunter leidet."],"Subida de alquileres: solo los ricos disfrutarían."),
   ("In Städten mit vielen Einfamilienhäusern am Rand …",["leben zu wenige Menschen für eine wohnortnahe Versorgung.","ist der Nahverkehr besonders gut ausgebaut.","lässt sich das Modell nach Meinung der Fachleute besonders leicht umsetzen."],"Falta densidad de población."),
   ("Fachleute empfehlen, …",["das Prinzip der Nähe bei Planungen stärker zu beachten.","alle größeren Städte möglichst schnell nach dem Pariser Vorbild umzubauen.","auf das Konzept ganz zu verzichten."],"Orientación, no modelo rígido.")]),
 T3("Was ist komisch?",
  """Lachen gehört zu den ältesten Ausdrucksformen des Menschen. (16) ___ Auch Menschenaffen geben bei Spiel und Balgerei lachähnliche Laute von sich.

Worüber wir lachen, ist dagegen stark von Kultur und Zeit geprägt. (17) ___ Viele Witze, über die sich unsere Großeltern amüsierten, empfinden wir heute als unverständlich oder sogar anstößig.

Philosophen haben immer wieder versucht zu erklären, was Humor ausmacht. (18) ___ Danach lachen wir, wenn etwas plötzlich nicht zu unseren Erwartungen passt.

Eine ältere Theorie sieht im Lachen vor allem einen Ausdruck von Überlegenheit. (19) ___ Diese Form des Humors kann verletzend sein, wenn sie sich gegen Schwächere richtet.

Wieder andere betonen die entlastende Funktion des Humors. (20) ___ Nicht zufällig gibt es gerade in schwierigen Berufen, etwa bei Rettungskräften, einen ausgeprägten schwarzen Humor.

Interessanterweise lachen Menschen in Gesellschaft deutlich häufiger als allein. (21) ___ Lachen dient also offenbar weniger der Reaktion auf Witziges als der Pflege sozialer Beziehungen.

Dies erklärt auch, warum Lachen ansteckend ist. (22) ___ So entsteht in einer Gruppe rasch eine gemeinsame Stimmung.

Ob Humor gesund ist, wird ebenfalls erforscht. (23) ___ Belege dafür, dass Lachen das Leben verlängert, gibt es allerdings bislang nicht.""",
  [("Säuglinge lachen bereits, lange bevor sie sprechen können.","Antigüedad del reír; «Auch» añade los simios."),
   ("Was in einer Epoche als lustig gilt, kann in einer anderen befremden.","Concreta lo cultural y temporal; luego el ejemplo de los abuelos."),
   ("Weit verbreitet ist heute die sogenannte Inkongruenztheorie.","«Danach» remite a esa teoría."),
   ("Man lacht demnach über Fehler und Missgeschicke anderer.","Desarrolla la superioridad; «Diese Form»."),
   ("Lachen könne helfen, Anspannung abzubauen und belastende Situationen zu bewältigen.","Función de alivio; luego el humor negro de los sanitarios."),
   ("Die meisten Lacher folgen dabei gar nicht auf Pointen, sondern auf ganz gewöhnliche Bemerkungen.","Por eso sirve más a las relaciones que al chiste."),
   ("Wer andere lachen hört, beginnt oft unwillkürlich mitzulachen.","Contagio; «So» crea un ambiente común."),
   ("Einige Studien deuten darauf hin, dass es Stress reduziert und das Schmerzempfinden senkt.","Investigaciones; luego «allerdings» limita."),],
  ["Komiker gehören zu den bestbezahlten Künstlern.",
   "Tiere sind grundsätzlich nicht zu Gefühlen fähig."],10316),
 ("Kinder und Bildschirme",
  [("Dr. Katharina Wendt, Kinderärztin","In meiner Praxis sehe ich immer mehr Kleinkinder mit Sprachentwicklungsstörungen, und in vielen Fällen spielt ein hoher Medienkonsum eine Rolle. Kinder unter drei Jahren lernen Sprache im Austausch mit Menschen, nicht vor dem Bildschirm. Ich rate Eltern deshalb, in diesem Alter möglichst ganz auf Bildschirmmedien zu verzichten."),
   ("Prof. Dr. Jens Albrecht, Medienpädagoge","Pauschale Bildschirmzeiten sagen wenig aus. Eine Stunde Videotelefonat mit der Oma ist etwas anderes als eine Stunde automatisch abgespielter Kurzvideos. Entscheidend ist, was Kinder tun und ob Erwachsene sie dabei begleiten. Medienkompetenz entsteht nicht durch Verbote, sondern durch gemeinsames Ausprobieren und Reflektieren."),
   ("Sandra Becker, Elternvertreterin","Wir Eltern stehen ständig unter Druck: Lassen wir unser Kind nicht ans Tablet, wird es ausgegrenzt; lassen wir es, gelten wir als verantwortungslos. Was uns fehlt, sind klare und vor allem alltagstaugliche Empfehlungen. Außerdem sollten wir ehrlich sein: Die Kinder machen nach, was sie bei uns sehen – und wir hängen selbst ständig am Handy.")],
  ("Bei Kleinkindern kann zu viel Mediennutzung die Sprachentwicklung beeinträchtigen.","a"),
  [("Die Art der Mediennutzung ist wichtiger als ihre Dauer.","b","Albrecht: lo decisivo es qué hacen."),
   ("Das Verhalten der Eltern prägt den Medienumgang der Kinder.","c","Becker: los niños imitan lo que ven."),
   ("Für die Jüngsten wäre der vollständige Verzicht am besten.","a","Wendt: renunciar del todo antes de los tres años."),
   ("Schulen sollten Smartphones grundsätzlich verbieten.","0","Nadie habla de colegios."),
   ("Eltern fühlen sich von widersprüchlichen Erwartungen unter Druck gesetzt.","c","Becker: hagan lo que hagan, se les critica."),
   ("Kinder sollten Medien gemeinsam mit Erwachsenen entdecken.","b","Albrecht: probar y reflexionar juntos."),
   ("Computerspiele fördern das logische Denken.","0","Nadie lo afirma.")])),
]
C1_LESEN+=[
C1(11,
 ("Eine Bohne erobert die Welt",
  """Für viele Menschen beginnt der Tag erst mit der ersten Tasse Kaffee. Dass das Getränk heute so selbstverständlich zum Alltag gehört, ist das Ergebnis einer langen und (0) ___ Geschichte.

Der Legende nach soll ein Ziegenhirte im Hochland des heutigen Äthiopien beobachtet haben, dass seine Tiere nach dem Verzehr bestimmter roter Früchte (1) ___ munter wurden. Historisch belegt ist, dass Kaffee im 15. Jahrhundert im Jemen getrunken wurde, wo Sufi-Mönche ihn nutzten, um bei nächtlichen Gebeten wach zu (2) ___.

Von der Arabischen Halbinsel aus verbreitete sich der Kaffee rasch über die islamische Welt. In Städten wie Kairo und Istanbul entstanden die ersten Kaffeehäuser, die sich schon bald zu Orten des Austauschs (3) ___. Den Herrschern waren sie allerdings nicht immer geheuer: Mehrfach wurden Kaffeehäuser verboten, (4) ___ man in ihnen Brutstätten politischer Unruhe vermutete.

Im 17. Jahrhundert erreichte das Getränk Europa. Auch hier stieß es zunächst auf Misstrauen, (5) ___ es sich schließlich durchsetzte. In London, Paris und Wien wurden Kaffeehäuser zu Treffpunkten von Händlern, Schriftstellern und Wissenschaftlern; manche Historiker sehen in ihnen sogar eine Keimzelle der bürgerlichen Öffentlichkeit.

Die Kehrseite dieser Erfolgsgeschichte (6) ___ in den Anbaugebieten. Um die wachsende Nachfrage zu befriedigen, legten europäische Kolonialmächte in Asien, Afrika und Lateinamerika riesige Plantagen an, auf denen unter (7) ___ Bedingungen gearbeitet wurde. Bis heute erhalten viele Kaffeebauern nur einen Bruchteil des Preises, den die Kundschaft in den Industrieländern (8) ___ eine Tasse bezahlt.""",
  ["wechselvollen","gewechselt","gewechselten","wechselhaften Wetters"],
  [(["auffallend","auffällig werdend","aufgefallen","auffällt"],"Adverbio que intensifica: «auffallend munter» (llamativamente animados)."),
   (["bleiben","halten","machen","stellen"],"«wach bleiben» = mantenerse despierto. «wach halten/machen» exigirían objeto («sich wach halten»); «wach stellen» no existe."),
   (["entwickelten","entwickelt","entwickelnd","entwickeln"],"Pretérito en subordinada de relativo: «die sich … entwickelten». Es pasado como el resto del párrafo."),
   (["weil","obwohl","damit","sodass"],"Causa: se prohibían porque se sospechaba de ellos."),
   (["bevor","nachdem","seit","während"],"«stieß zunächst auf Misstrauen, bevor es sich schließlich durchsetzte»: orden temporal con «zunächst … schließlich». «nachdem» invierte el orden."),
   (["zeigte sich","bewies","stellte","erschien"],"«zeigte sich» = se manifestaba. «bewies» y «stellte» exigen objeto; «erschien in den Anbaugebieten» no tiene sentido figurado aquí."),
   (["menschenunwürdigen","menschenwürdigen","menschlichen","unmenschlich"],"Plantaciones coloniales: condiciones indignas. «menschenwürdigen» dice lo contrario; «unmenschlich» sin terminación no concuerda."),
   (["für","um","pro","an"],"«für eine Tasse bezahlen». «pro» va sin artículo («pro Tasse»).")]),
 ("Mitreden erwünscht",
  """Wenn in einer Stadt ein neues Stadion, eine Umgehungsstraße oder ein großes Wohngebiet geplant wird, lässt der Widerstand selten lange auf sich warten. Anwohnerinnen und Anwohner gründen Initiativen, sammeln Unterschriften und ziehen notfalls vor Gericht. Für Verwaltungen und Investoren bedeutet das häufig jahrelange Verzögerungen. Viele Kommunen setzen deshalb inzwischen auf frühzeitige Bürgerbeteiligung: Bevor Entscheidungen getroffen werden, sollen die Betroffenen ihre Wünsche und Bedenken einbringen können.

Die Formen sind vielfältig. Sie reichen von Informationsveranstaltungen und Online-Umfragen über Planungswerkstätten bis hin zu sogenannten Bürgerräten. Bei Letzteren werden die Teilnehmenden per Los ausgewählt, und zwar so, dass sie hinsichtlich Alter, Geschlecht, Bildung und Wohnort möglichst die gesamte Bevölkerung abbilden. Über mehrere Wochenenden hinweg lassen sie sich von Fachleuten informieren, diskutieren und erarbeiten schließlich Empfehlungen für die Politik.

Befürworter sehen in solchen Verfahren eine wichtige Ergänzung der repräsentativen Demokratie. Sie erreichten Menschen, die sich sonst kaum politisch beteiligen, und könnten verhärtete Fronten aufbrechen. Studien zeigen tatsächlich, dass Teilnehmende ihre Positionen im Laufe der Beratungen häufig verändern und anschließend mehr Verständnis für Gegenargumente aufbringen.

Kritiker geben jedoch zu bedenken, dass Beteiligung nicht automatisch zu mehr Gerechtigkeit führt. Bei offenen Veranstaltungen, an denen jeder teilnehmen kann, sind gut gebildete, ältere und wohlhabende Menschen meist deutlich überrepräsentiert. Wer im Schichtdienst arbeitet oder kleine Kinder betreut, hat schlicht keine Zeit, an abendlichen Diskussionsrunden teilzunehmen. Die Interessen dieser Gruppen geraten so leicht aus dem Blick.

Ein weiteres Problem ist die Frage der Verbindlichkeit. In den meisten Fällen haben die Ergebnisse von Beteiligungsverfahren lediglich empfehlenden Charakter. Folgt die Politik den Vorschlägen nicht, fühlen sich die Beteiligten schnell getäuscht. Die Enttäuschung kann dann größer sein, als wenn man sie gar nicht erst gefragt hätte. Fachleute raten deshalb, von Anfang an offen zu kommunizieren, welcher Spielraum tatsächlich besteht und was mit den Ergebnissen geschieht.

Schließlich warnen manche davor, die Beteiligung als Mittel zur Akzeptanzbeschaffung zu missbrauchen. Werden Bürgerinnen und Bürger erst dann einbezogen, wenn die wesentlichen Entscheidungen bereits gefallen sind, verkommt das Verfahren zur Fassade. Echte Beteiligung, so ihr Fazit, setze voraus, dass auch tatsächlich noch etwas zu entscheiden ist.""",
  [("Viele Kommunen beteiligen Bürger frühzeitig, um …",["langwierige Konflikte bei Bauprojekten zu vermeiden.","Kosten für Gutachten zu sparen.","die Zahl der Gerichte zu verringern."],"Evitar años de retrasos por oposición."),
   ("Die Mitglieder eines Bürgerrats …",["werden so ausgelost, dass sie die Bevölkerung repräsentieren.","werden von den Parteien nach dem letzten Wahlergebnis bestimmt.","bewerben sich freiwillig um einen Platz."],"Por sorteo, representando a la población."),
   ("Studien zu Beteiligungsverfahren zeigen, dass die Teilnehmenden …",["ihre Meinung oft ändern und anderen Positionen offener begegnen.","trotz langer Diskussionen fast immer an ihren ursprünglichen Positionen festhalten.","das Interesse an Politik verlieren."],"Cambian de postura y entienden más los contraargumentos."),
   ("Bei offenen Veranstaltungen …",["sind bestimmte gesellschaftliche Gruppen unterrepräsentiert.","nehmen vor allem junge Familien teil.","ist die Beteiligung der Bevölkerung grundsätzlich ausgewogen."],"Faltan quienes trabajan a turnos o cuidan niños."),
   ("Wenn die Politik die Vorschläge nicht umsetzt, …",["kann das zu größerer Frustration führen, als wenn niemand gefragt worden wäre.","müssen die Verfahren wiederholt werden.","ist das rechtlich unzulässig."],"La decepción puede ser mayor que no preguntar."),
   ("Fachleute empfehlen, …",["den tatsächlichen Entscheidungsspielraum von Anfang an klarzustellen.","die Ergebnisse solcher Verfahren grundsätzlich für alle verbindlich zu machen.","nur Fachleute an Verfahren zu beteiligen."],"Comunicar el margen real desde el principio."),
   ("Zur „Fassade“ wird Beteiligung, wenn …",["die Entscheidungen bereits vorher feststehen.","zu viele Menschen gleichzeitig daran teilnehmen.","sie online durchgeführt wird."],"Si lo esencial ya está decidido.")]),
 T3("Die Macht der Gewohnheit",
  """Ein großer Teil dessen, was wir täglich tun, geschieht nicht aufgrund bewusster Entscheidungen. (16) ___ Wir putzen die Zähne, nehmen denselben Weg zur Arbeit und greifen in der Pause zum gleichen Snack.

Gewohnheiten entlasten das Gehirn. (17) ___ Auf diese Weise bleibt Kapazität für neue und schwierige Aufgaben.

Forscher beschreiben Gewohnheiten häufig als eine Art Schleife. (18) ___ Auf diesen Auslöser folgt eine Routine, die schließlich mit einer Belohnung endet.

Wer eine schlechte Gewohnheit ablegen will, scheitert oft an reiner Willenskraft. (19) ___ Erfolgversprechender ist es, den Auslöser zu verändern oder die Routine durch eine andere zu ersetzen.

Wie lange es dauert, eine neue Gewohnheit zu etablieren, ist umstritten. (20) ___ Eine britische Studie kam dagegen zu dem Ergebnis, dass es im Durchschnitt mehr als zwei Monate dauert.

Dabei hängt viel von der Art der Gewohnheit ab. (21) ___ Regelmäßiger Sport dagegen erfordert deutlich mehr Zeit, bis er zur Selbstverständlichkeit wird.

Hilfreich ist es, neue Gewohnheiten an bestehende zu knüpfen. (22) ___ Die vertraute Handlung dient dann als Erinnerung.

Auch die Umgebung spielt eine wichtige Rolle. (23) ___ Wer dagegen Obst sichtbar auf den Tisch stellt, greift häufiger danach.""",
  [("Vieles erledigen wir gewissermaßen auf Autopilot.","Desarrolla la idea; luego los ejemplos."),
   ("Abläufe, die automatisch ablaufen, erfordern kaum Aufmerksamkeit.","Explica el alivio; «Auf diese Weise»."),
   ("Am Anfang steht ein Reiz, etwa ein Ort, eine Uhrzeit oder ein Gefühl.","Primer elemento; «diesen Auslöser»."),
   ("Denn der Auslöser bleibt bestehen und ruft die alte Routine immer wieder hervor.","Por qué fracasa la voluntad."),
   ("In Ratgebern ist oft von 21 Tagen die Rede.","Primera cifra; «dagegen» la contrasta."),
   ("Ein Glas Wasser nach dem Aufstehen wird schnell zur Routine.","Hábito fácil; «dagegen» el deporte."),
   ("Wer etwa nach dem Zähneputzen täglich eine Minute meditiert, vergisst es seltener.","Ejemplo; «die vertraute Handlung»."),
   ("Wer Süßigkeiten griffbereit aufbewahrt, isst mehr davon.","Ejemplo negativo; «dagegen» la fruta.")],
  ["Gewohnheiten werden ausschließlich in der Kindheit erworben.",
   "Die Willenskraft ist bei allen Menschen gleich stark ausgeprägt."],11316),
 ("Erben in Deutschland",
  [("Prof. Dr. Thomas Engler, Ökonom","Jedes Jahr werden in Deutschland Vermögen in dreistelliger Milliardenhöhe vererbt, und der Großteil davon geht an Menschen, die ohnehin wohlhabend sind. Erbschaften tragen damit erheblich dazu bei, dass sich Ungleichheit über Generationen verfestigt. Eine höhere Besteuerung großer Erbschaften wäre aus meiner Sicht nur folgerichtig."),
   ("Claudia Neumann, Familienunternehmerin","Bei uns steckt das Vermögen nicht auf einem Konto, sondern in Maschinen, Gebäuden und Arbeitsplätzen. Müssten wir beim Generationswechsel hohe Steuern zahlen, hieße das im Zweifel, Teile des Betriebs zu verkaufen. Die bestehenden Ausnahmen für Unternehmen sind deshalb kein Privileg, sondern sichern Beschäftigung."),
   ("Dr. Lena Hoffmann, Soziologin","Über Erbschaften wird in Familien erstaunlich wenig gesprochen. Dabei führen sie häufig zu Streit, vor allem wenn Geschwister sich ungerecht behandelt fühlen. Wer seinen Nachlass frühzeitig und transparent regelt, erspart den Hinterbliebenen viel Kummer.")],
  ("Vor allem Wohlhabende profitieren von Erbschaften.","a"),
  [("Unternehmensvermögen ist nicht ohne Weiteres verfügbar.","b","Neumann: está en máquinas y edificios."),
   ("Erbschaften belasten häufig die Beziehungen in der Familie.","c","Hoffmann: generan disputas."),
   ("Die Erbschaftsteuer sollte vollständig abgeschafft werden.","0","Nadie lo pide; Neumann defiende excepciones."),
   ("Steuerliche Vergünstigungen für Betriebe dienen dem Erhalt von Arbeitsplätzen.","b","Neumann: aseguran empleo."),
   ("Große Erbschaften sollten stärker besteuert werden.","a","Engler: sería lógico."),
   ("Es ist ratsam, die Verteilung des Erbes rechtzeitig festzulegen.","c","Hoffmann: regular a tiempo."),
   ("Immer mehr Menschen vererben ihr Vermögen an gemeinnützige Organisationen.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(12,
 ("Die Rückkehr des Wolfes",
  """Mehr als hundert Jahre lang galt der Wolf in Deutschland als ausgerottet. Seit um die Jahrtausendwende die ersten Tiere aus Polen (0) ___ sind, hat sich der Bestand stetig vergrößert. Inzwischen leben in vielen Bundesländern wieder Rudel, vor allem im Nordosten.

Für Naturschützer ist die Rückkehr des Wolfes ein Erfolg. Sie zeige, dass sich selbst große Raubtiere in einer dicht besiedelten Kulturlandschaft behaupten können, (1) ___ man sie lässt. Der Wolf ist in der Europäischen Union streng geschützt und darf nur in (2) ___ Ausnahmefällen getötet werden.

Weniger begeistert sind viele Weidetierhalter. Immer wieder reißen Wölfe Schafe, Ziegen und gelegentlich auch Kälber. Zwar werden Schutzmaßnahmen wie Elektrozäune und Herdenschutzhunde vom Staat (3) ___, doch ihr Aufbau und Unterhalt bedeuten für die Betriebe einen erheblichen Mehraufwand. Manche Schäfer haben ihren Beruf bereits (4) ___.

Die Debatte wird mit großer Leidenschaft geführt. Während die einen eine Regulierung des Bestands fordern, (5) ___ die anderen davor, das Tier erneut zu verdrängen. Wissenschaftler mahnen zur Sachlichkeit: Für Menschen gehe von gesunden Wölfen nur eine äußerst geringe Gefahr aus. Problematisch seien vor allem einzelne Tiere, die ihre Scheu verloren hätten, weil sie (6) ___ gefüttert worden seien.

Ein dauerhaftes Nebeneinander von Mensch und Wolf, darin sind sich die meisten Fachleute (7) ___, ist möglich. Es setzt jedoch voraus, dass die Lasten nicht allein von den Tierhaltern (8) ___ werden.""",
  ["eingewandert","eingewandelt","eingewiesen","zugewandert worden"],
  [(["sofern","sodass","sowohl","sogar"],"«sofern man sie lässt» = siempre que se les deje. «sodass» indica consecuencia; «sowohl» y «sogar» no son conjunciones subordinantes."),
   (["eng begrenzten","eng begrenzte","enger begrenzt","eng begrenzter"],"«in … Ausnahmefällen» = dativo plural → «eng begrenzten»."),
   (["bezuschusst","bezuschussen","zugeschossen","bezahlbar"],"Pasiva: «werden … bezuschusst» (subvencionadas). «zugeschossen» no se usa así en pasiva con «vom Staat»."),
   (["aufgegeben","abgegeben","ausgegeben","angegeben"],"«den Beruf aufgeben» = abandonar el oficio."),
   (["warnen","drohen","mahnen","bitten"],"«warnen davor, …» = advertir contra. «mahnen» rige «zu» (mahnen zur Vorsicht)."),
   (["von Menschen","bei Menschen","mit Menschen","unter Menschen"],"Agente de la pasiva: «von Menschen gefüttert»."),
   (["einig","einig sein","einigen","geeinigt"],"«sich einig sein»: aquí ya está «sind» → «einig»."),
   (["getragen","gebracht","gehalten","gezogen"],"«Lasten tragen» = soportar cargas; pasiva «getragen werden».")]),
 ("Wahr oder falsch?",
  """Falschmeldungen sind kein Phänomen des digitalen Zeitalters. Gerüchte, Propaganda und erfundene Geschichten hat es zu allen Zeiten gegeben. Neu ist jedoch die Geschwindigkeit, mit der sie sich verbreiten, und die Reichweite, die sie erzielen können. Eine vielzitierte Studie des Massachusetts Institute of Technology kam zu dem Ergebnis, dass falsche Nachrichten auf der Plattform Twitter im Durchschnitt deutlich schneller und weiter geteilt wurden als wahre. Verantwortlich dafür waren nach Ansicht der Forschenden nicht in erster Linie automatisierte Programme, sondern Menschen.

Warum teilen Menschen Informationen, die sich als falsch herausstellen? Die naheliegende Antwort lautet, dass sie diese für wahr halten. Untersuchungen zeigen jedoch, dass viele Nutzerinnen und Nutzer sehr wohl in der Lage sind, wahre von falschen Schlagzeilen zu unterscheiden, wenn man sie ausdrücklich danach fragt. Im Alltag denken sie aber schlicht nicht darüber nach. Beim schnellen Scrollen zählt vor allem, ob eine Nachricht überraschend, empörend oder unterhaltsam ist – und genau diese Eigenschaften weisen erfundene Meldungen besonders häufig auf.

Hinzu kommt der Wunsch, die eigene Weltsicht bestätigt zu sehen. Informationen, die zu den eigenen Überzeugungen passen, werden bereitwilliger geglaubt und weitergegeben als solche, die ihnen widersprechen. Diese Neigung ist nicht neu, doch Algorithmen, die Nutzern bevorzugt Inhalte anzeigen, die denen ähneln, mit denen sie bereits interagiert haben, können sie verstärken.

Was hilft gegen die Verbreitung von Falschinformationen? Faktenchecks, wie sie inzwischen viele Redaktionen anbieten, sind ein wichtiges Instrument. Ihre Wirkung ist allerdings begrenzt, da sie meist erst erscheinen, wenn eine Falschmeldung bereits weite Kreise gezogen hat. Zudem erreichen sie oft nicht dieselben Menschen wie die ursprüngliche Meldung.

Vielversprechender erscheinen Ansätze, die früher ansetzen. Bereits ein kurzer Hinweis, der Nutzer vor dem Teilen dazu auffordert, über die Richtigkeit einer Meldung nachzudenken, senkt in Experimenten die Bereitschaft, Falsches weiterzuverbreiten. Andere Forschende setzen auf eine Art Impfung: Wer im Vorfeld typische Manipulationstechniken kennenlernt, etwa in Form eines kurzen Spiels, erkennt diese später leichter wieder.

Langfristig führt nach Ansicht vieler Fachleute kein Weg an der Medienbildung vorbei. Diese müsse jedoch mehr leisten, als Schülerinnen und Schülern Listen mit vertrauenswürdigen Quellen an die Hand zu geben. Es gehe vielmehr darum, eine grundsätzliche Haltung zu vermitteln: die Bereitschaft, innezuhalten und nachzuprüfen, bevor man urteilt.""",
  [("Neu an Falschmeldungen im digitalen Zeitalter ist laut Text …",["wie schnell und weit sie sich verbreiten.","dass sie überhaupt existieren.","dass sie vor allem von Programmen verbreitet werden."],"Velocidad y alcance; los responsables eran personas, no bots."),
   ("Viele Menschen teilen Falschmeldungen, weil …",["sie im Moment des Teilens nicht über deren Richtigkeit nachdenken.","sie wahr und falsch grundsätzlich nicht unterscheiden können.","sie dafür bezahlt werden."],"Pueden distinguir si se les pregunta, pero no lo piensan."),
   ("Falschmeldungen verbreiten sich unter anderem gut, weil sie …",["oft überraschend oder empörend sind.","meist von bekannten Medien stammen.","besonders sachlich formuliert sind."],"Rasgos que favorecen compartir."),
   ("Algorithmen können die Neigung zur Selbstbestätigung …",["verstärken.","verhindern.","erst hervorrufen."],"La tendencia no es nueva, pero la refuerzan."),
   ("Die Wirkung von Faktenchecks ist begrenzt, weil sie …",["oft zu spät kommen und ein anderes Publikum erreichen.","häufig selbst Fehler enthalten.","von den Plattformen nach kurzer Zeit wieder gelöscht werden."],"Llegan tarde y no al mismo público."),
   ("In Experimenten verringerte sich die Verbreitung von Falschmeldungen, wenn …",["Nutzer vor dem Teilen zum Nachdenken angeregt wurden.","Falschmeldungen vollständig gelöscht wurden.","Nutzer für das Teilen von Nachrichten einen kleinen Betrag bezahlen mussten."],"Un breve aviso antes de compartir."),
   ("Medienbildung sollte nach Ansicht von Fachleuten vor allem …",["eine kritisch prüfende Grundhaltung fördern.","Listen zuverlässiger Quellen vermitteln.","den Umgang mit sozialen Netzwerken verbieten."],"Más que listas: actitud de detenerse y comprobar.")]),
 T3("Die Stärke der Stillen",
  """In vielen westlichen Gesellschaften gilt Extrovertiertheit als Ideal. (16) ___ Wer dagegen eher zurückhaltend ist, wird schnell als schüchtern oder gar unsozial wahrgenommen.

Dabei ist Introvertiertheit keineswegs dasselbe wie Schüchternheit. (17) ___ Introvertierte Menschen dagegen fühlen sich in Gesellschaft durchaus wohl, brauchen danach aber Zeit für sich, um neue Energie zu tanken.

Schätzungen zufolge ist etwa ein Drittel bis die Hälfte der Bevölkerung eher introvertiert. (18) ___ Die meisten Menschen bewegen sich irgendwo zwischen den beiden Polen.

In Schule und Beruf haben es Introvertierte nicht immer leicht. (19) ___ Auch in Bewerbungsgesprächen und Teambesprechungen setzen sich oft diejenigen durch, die am lautesten reden.

Dabei bringen gerade Introvertierte Fähigkeiten mit, die in vielen Bereichen gefragt sind. (20) ___ Zudem denken sie häufig gründlich nach, bevor sie eine Entscheidung treffen.

Studien zur Führung kommen zu überraschenden Ergebnissen. (21) ___ Sie hören ihnen zu und lassen deren Ideen eher gelten.

Manche Unternehmen haben daraus Konsequenzen gezogen. (22) ___ Außerdem werden in Besprechungen Ideen zunächst schriftlich gesammelt, bevor diskutiert wird.

Introvertierten selbst raten Psychologen, sich nicht zu verbiegen. (23) ___ Entscheidend sei, bewusst Ruhepausen einzuplanen.""",
  [("Wer offen auf andere zugeht und gern im Mittelpunkt steht, wird bewundert.","Concreta el ideal; luego el contraste con los reservados."),
   ("Schüchterne Menschen haben Angst vor dem Urteil anderer.","Define la timidez; «dagegen» los introvertidos."),
   ("Reine Typen sind allerdings selten.","Matiza la cifra; luego «entre los dos polos»."),
   ("Mündliche Beteiligung fließt in vielen Fächern stark in die Note ein.","Ejemplo escolar; «Auch» añade el trabajo."),
   ("Sie können sich zum Beispiel gut über längere Zeit auf eine Aufgabe konzentrieren.","Primera capacidad; «Zudem» añade otra."),
   ("Introvertierte Chefs erzielen mit sehr eigenständigen Mitarbeitern oft bessere Ergebnisse.","«ihnen/deren» remiten a esos empleados."),
   ("Sie richten etwa ruhige Rückzugsräume ein.","Primera medida; «Außerdem» la segunda."),
   ("Sie könnten durchaus auch in geselligen Situationen glänzen.","No reprimirse; luego planificar pausas.")],
  ["Introvertierte Menschen haben in der Regel weniger Freunde.",
   "Extrovertierte erzielen in Prüfungen grundsätzlich bessere Noten."],12316),
 ("Nachhaltig konsumieren",
  [("Dr. Martina Seifert, Konsumforscherin","Der Einzelne wird mit der Verantwortung für nachhaltigen Konsum oft allein gelassen. Im Supermarkt soll er zwischen Dutzenden Siegeln unterscheiden, deren Bedeutung kaum jemand kennt. Wir brauchen einheitliche, verlässliche Kennzeichnungen – und Produkte, die besonders schädlich sind, sollten gar nicht erst in die Regale kommen."),
   ("Florian Wagner, Gründer eines Unverpacktladens","Viele denken, nachhaltig einkaufen sei teuer und umständlich. Unsere Erfahrung ist eine andere: Wer nur kauft, was er wirklich braucht, spart am Ende oft Geld. Natürlich verlangt das eine gewisse Umstellung, aber nach ein paar Wochen ist das für die meisten Kundinnen und Kunden ganz selbstverständlich."),
   ("Prof. Dr. Henrik Lange, Umweltökonom","Konsumentscheidungen sind wichtig, aber man sollte ihre Wirkung nicht überschätzen. Ein Großteil der Emissionen entsteht in Bereichen, auf die Verbraucher kaum Einfluss haben, etwa in der Industrie oder bei der Energieerzeugung. Entscheidend ist deshalb ein verlässlicher politischer Rahmen, etwa ein CO2-Preis, der klimafreundliche Produkte automatisch günstiger macht.")],
  ("Verbraucher sind mit der Vielzahl an Gütesiegeln überfordert.","a"),
  [("Nachhaltiger Konsum kann sich finanziell lohnen.","b","Wagner: se ahorra dinero."),
   ("Der Einfluss individueller Kaufentscheidungen ist begrenzt.","c","Lange: no hay que sobrestimarlo."),
   ("Besonders umweltschädliche Waren sollten nicht verkauft werden dürfen.","a","Seifert: no deberían llegar a las estanterías."),
   ("Die Gewöhnung an neue Einkaufsgewohnheiten geht recht schnell.","b","Wagner: tras unas semanas es natural."),
   ("Bioprodukte schmecken besser als konventionelle.","0","Nadie habla de sabor."),
   ("Preise sollten die Klimafolgen von Produkten widerspiegeln.","c","Lange: precio del CO2."),
   ("Unverpackte Lebensmittel sind hygienisch bedenklich.","0","Nadie lo dice.")])),
]
C1_LESEN+=[
C1(13,
 ("Das Tagebuch – ein Auslaufmodell?",
  """Über Jahrhunderte hinweg haben Menschen ihre Gedanken, Erlebnisse und Gefühle (0) ___ Papier gebracht. Manche dieser Tagebücher sind zu bedeutenden historischen Zeugnissen geworden, die uns Einblicke in Epochen gewähren, (1) ___ es sonst kaum persönliche Quellen gibt.

Heute, so könnte man meinen, hat das Tagebuch ausgedient. Wer etwas erlebt, (2) ___ es in sozialen Netzwerken mit der Welt. Doch zwischen einem öffentlichen Beitrag und einem privaten Tagebucheintrag besteht ein grundlegender Unterschied: Wer für andere schreibt, wählt aus, beschönigt und inszeniert sich (3) ___. Das Tagebuch dagegen richtet sich an niemanden außer an den Schreibenden selbst.

Gerade darin sehen Psychologen seinen Wert. Studien des amerikanischen Sozialpsychologen James Pennebaker haben gezeigt, dass Menschen, die über belastende Erlebnisse schreiben, sich langfristig besser fühlen und (4) ___ seltener krank werden. Das Schreiben zwingt dazu, ungeordnete Gefühle in Worte zu fassen und (5) ___ eine Struktur zu geben.

Wichtig sei dabei nicht die sprachliche Qualität, (6) ___ die Ehrlichkeit. Wer sich beim Schreiben selbst zensiert, (7) ___ sich um einen Teil der Wirkung.

Vielleicht erklärt das, warum Tagebücher trotz aller digitalen Alternativen nicht verschwunden sind. Im Gegenteil: Notizbücher mit Leitfragen für jeden Tag verkaufen sich (8) ___ gut.""",
  ["zu","über","an","in"],
  [(["aus denen","an denen","um die","mit denen"],"Épocas «de las que» no hay fuentes: «aus denen es … Quellen gibt» (fuentes procedentes de esa época). Las otras preposiciones no tienen sentido con «Quellen geben»."),
   (["teilt","mitteilt","verteilt","beteiligt"],"«etwas mit jemandem teilen» = compartir. «mitteilen» exige dativo de persona sin «mit»."),
   (["vorteilhaft","vorteilig","vorzüglich","vorläufig"],"«sich vorteilhaft inszenieren» = presentarse de forma favorable."),
   (["sogar","trotzdem","dagegen","hingegen"],"Intensifica: se sienten mejor e incluso enferman menos. «trotzdem/dagegen/hingegen» marcan un contraste que no existe."),
   (["ihnen","sie","ihr","ihrer"],"«den Gefühlen eine Struktur geben»: dativo plural → «ihnen»."),
   (["sondern","aber","doch","jedoch"],"«nicht …, sondern …»."),
   (["bringt","nimmt","bietet","gibt"],"Fórmula: «sich um etwas bringen» = privarse de algo."),
   (["erstaunlich","erstaunt","erstaunend","staunend"],"Adverbio de grado: «erstaunlich gut».")]),
 ("Unsichtbare Teilchen, sichtbare Folgen",
  """Plastik ist aus unserem Alltag kaum wegzudenken. Es ist leicht, billig, formbar und langlebig – gerade diese Langlebigkeit wird jedoch zunehmend zum Problem. Denn Kunststoffe verschwinden nicht, wenn sie weggeworfen werden. Sie zerfallen lediglich in immer kleinere Teile. Partikel, die kleiner als fünf Millimeter sind, werden als Mikroplastik bezeichnet.

Mikroplastik entsteht auf unterschiedlichen Wegen. Ein Teil wird gezielt hergestellt, etwa als Zusatz in Kosmetika oder Reinigungsmitteln; diese Verwendung ist in der Europäischen Union inzwischen weitgehend verboten. Der weitaus größere Teil entsteht jedoch unbeabsichtigt: durch den Abrieb von Autoreifen, beim Waschen synthetischer Kleidung oder beim Zerfall von Verpackungen, die in die Umwelt gelangt sind. In Deutschland gilt der Reifenabrieb als die mit Abstand größte Quelle.

Inzwischen lässt sich Mikroplastik praktisch überall nachweisen: in Flüssen und Meeren, in Böden, in der Luft, im ewigen Eis der Arktis – und im menschlichen Körper. Forscher haben Partikel im Blut, in der Lunge und in der Plazenta gefunden. Wie sie dorthin gelangen, ist teilweise noch unklar; als Hauptwege gelten die Nahrung, das Trinkwasser und die Atemluft.

Welche Folgen das für die Gesundheit hat, lässt sich bislang nur schwer abschätzen. Laborversuche deuten darauf hin, dass Mikroplastik Entzündungen auslösen und Zellen schädigen kann. Zudem können sich an den Partikeln Schadstoffe anlagern, die auf diese Weise in den Körper gelangen. Allerdings wurden in vielen Versuchen deutlich höhere Konzentrationen eingesetzt, als sie in der Umwelt vorkommen. Zudem fehlt es an einheitlichen Messmethoden, was den Vergleich verschiedener Studien erschwert. Eine Gefahr für die Gesundheit sei deshalb weder belegt noch ausgeschlossen, heißt es in einer Stellungnahme des Bundesinstituts für Risikobewertung.

Besser untersucht sind die Auswirkungen auf Tiere. Meeresbewohner verwechseln Plastikteile mit Nahrung; im Magen von Seevögeln, Fischen und Muscheln wurden große Mengen gefunden. Bei manchen Arten beeinträchtigt dies nachweislich Wachstum und Fortpflanzung.

Da sich Mikroplastik, einmal in der Umwelt, kaum wieder entfernen lässt, setzen Fachleute vor allem auf Vermeidung. Dazu gehören neben einer Reduzierung von Einwegverpackungen auch technische Lösungen wie Filter für Waschmaschinen oder Reifen, die weniger Abrieb erzeugen. Eine Patentlösung, darin sind sich die Experten einig, gibt es nicht.""",
  [("Mikroplastik entsteht laut Text vor allem dadurch, dass …",["größere Kunststoffteile allmählich zerfallen und sich abreiben.","es Kosmetika und Reinigungsmitteln von den Herstellern gezielt beigemischt wird.","Plastik in der Umwelt vollständig abgebaut wird."],"La mayor parte es involuntaria: abrasión y desintegración. Lo de cosméticos es menor y está casi prohibido."),
   ("In Deutschland ist die wichtigste Quelle für Mikroplastik …",["der Abrieb von Autoreifen.","das Waschen synthetischer Kleidung.","Verpackungsmüll."],"«mit Abstand größte Quelle»."),
   ("Im menschlichen Körper …",["wurden bereits Partikel in verschiedenen Organen gefunden.","konnte bisher kein Mikroplastik nachgewiesen werden.","gelangt Mikroplastik ausschließlich über die Nahrung."],"Sangre, pulmón, placenta; varias vías."),
   ("Die Ergebnisse der Laborversuche sind nur begrenzt aussagekräftig, weil …",["oft höhere Mengen verwendet wurden als in der Natur.","nur an Tieren geforscht wurde.","die Partikel zu klein für Messungen sind."],"Concentraciones mucho más altas que en el medio."),
   ("Das Bundesinstitut für Risikobewertung hält eine Gesundheitsgefahr für …",["bisher weder bewiesen noch widerlegt.","inzwischen eindeutig nachgewiesen und messbar.","ausgeschlossen."],"«weder belegt noch ausgeschlossen»."),
   ("Bei Tieren …",["sind negative Folgen bereits nachgewiesen.","wurde Mikroplastik bisher kaum gefunden.","führt Mikroplastik zu schnellerem Wachstum."],"Afecta crecimiento y reproducción."),
   ("Als wichtigste Strategie gegen Mikroplastik gilt …",["es gar nicht erst entstehen zu lassen.","es aus den Meeren herauszufiltern.","ein vollständiges Verbot von Kunststoffen."],"Evitar, porque no se puede retirar.")]),
 T3("Macht Geld glücklich?",
  """Die Frage, ob Geld glücklich macht, beschäftigt Philosophen seit der Antike. (16) ___ Die Antworten fallen allerdings differenzierter aus, als es Sprichwörter vermuten lassen.

Unbestritten ist, dass Armut unglücklich macht. (17) ___ Wer nicht weiß, wie er die nächste Miete bezahlen soll, lebt unter permanentem Stress.

Lange galt die Annahme, dass zusätzliches Einkommen ab einer gewissen Schwelle nicht mehr glücklicher macht. (18) ___ Darüber hinaus, so die Forscher, steige zwar die Lebenszufriedenheit, nicht aber das alltägliche Wohlbefinden.

Neuere Untersuchungen stellen diese Schwelle infrage. (19) ___ Allerdings fällt der Zuwachs immer geringer aus, je mehr man bereits besitzt.

Mindestens ebenso wichtig wie die Höhe des Einkommens ist der Vergleich mit anderen. (20) ___ Steigt das Einkommen aller gleichermaßen, nimmt das Glück kaum zu.

Hinzu kommt ein Gewöhnungseffekt. (21) ___ Nach einiger Zeit wird der neue Wohlstand zur Normalität.

Interessant ist auch, wofür Menschen ihr Geld ausgeben. (22) ___ Die Erinnerung an eine Reise etwa bereitet oft länger Freude als ein neues Sofa.

Am glücklichsten scheinen übrigens diejenigen zu sein, die Geld für andere ausgeben. (23) ___""",
  [("Inzwischen wird sie auch von Ökonomen und Psychologen empirisch untersucht.","Pasa de la filosofía a la investigación; «Die Antworten» siguen."),
   ("Fehlt es am Nötigsten, leidet das Wohlbefinden erheblich.","Desarrolla la pobreza; ejemplo del alquiler."),
   ("Eine bekannte Studie bezifferte diese Grenze auf ein Jahreseinkommen von etwa 75.000 Dollar.","Concreta el umbral; «Darüber hinaus»."),
   ("Ihnen zufolge steigt das Wohlbefinden auch bei höheren Einkommen weiter an.","Cuestiona el umbral; «Allerdings» lo matiza."),
   ("Menschen sind vor allem dann zufrieden, wenn sie mehr verdienen als ihr Umfeld.","Comparación; si todos suben, no aumenta."),
   ("Eine Gehaltserhöhung sorgt zunächst für Freude, die jedoch bald nachlässt.","Habituación; «Nach einiger Zeit»."),
   ("Ausgaben für Erlebnisse machen dauerhaft glücklicher als Ausgaben für Dinge.","Introduce el contraste viaje-sofá."),
   ("Schon kleine Geschenke oder Spenden heben in Experimenten die Stimmung messbar.","Prueba de la frase anterior.")],
  ["Lottogewinner sind in der Regel unglücklicher als vor dem Gewinn.",
   "Reiche Menschen arbeiten meist weniger als arme."],13316),
 ("Wohnungsnot in den Städten",
  [("Dr. Robert Klein, Immobilienökonom","Die Ursache der hohen Mieten ist eigentlich einfach: Es wird zu wenig gebaut. Genehmigungsverfahren dauern Jahre, Bauvorschriften werden immer strenger, und Bauland ist knapp. Solange das Angebot nicht deutlich steigt, werden alle anderen Maßnahmen nur Symptome bekämpfen."),
   ("Ingrid Schäfer, Mieterverein","Neubau allein hilft nicht, wenn vor allem teure Eigentumswohnungen entstehen. Was fehlt, sind bezahlbare Wohnungen für Menschen mit normalem Einkommen. Die Zahl der Sozialwohnungen ist in den letzten Jahrzehnten dramatisch gesunken, weil die Bindungen ausgelaufen sind und kaum neue hinzukamen."),
   ("Prof. Dr. Hanna Ritter, Stadtplanerin","Wir diskutieren fast nur über Neubau und übersehen, wie viel Wohnraum bereits vorhanden ist. Viele ältere Menschen leben allein in großen Wohnungen, weil ein Umzug in eine kleinere Wohnung teurer wäre. Wer hier Anreize zum Tausch schafft und leerstehende Büros umnutzt, gewinnt Wohnraum, ohne neue Flächen zu versiegeln.")],
  ("Der Mangel an Neubauten ist die Hauptursache steigender Mieten.","a"),
  [("Bürokratische Hürden verzögern den Wohnungsbau.","a","Klein: los permisos tardan años."),
   ("Es sollte mehr in den sozialen Wohnungsbau investiert werden.","b","Schäfer: faltan viviendas asequibles y sociales."),
   ("Der vorhandene Wohnungsbestand wird nicht optimal genutzt.","c","Ritter: personas solas en pisos grandes."),
   ("Ausländische Investoren treiben die Preise in die Höhe.","0","Nadie lo menciona."),
   ("Leerstehende Gewerbeflächen könnten zu Wohnungen umgebaut werden.","c","Ritter: oficinas vacías."),
   ("Der Neubau entspricht oft nicht dem tatsächlichen Bedarf.","b","Schäfer: se construyen pisos caros."),
   ("Mietpreise sollten staatlich festgelegt werden.","0","Nadie lo pide.")])),
]
C1_LESEN+=[
C1(14,
 ("Leben zwischen zwei Orten",
  """Jeden Morgen machen sich in Deutschland Millionen Menschen auf den Weg zur Arbeit, der sie über die Grenzen ihres Wohnorts hinausführt. Die Zahl der Pendlerinnen und Pendler hat in den vergangenen Jahrzehnten (0) ___ zugenommen, ebenso die durchschnittliche Länge der Strecken.

Die Gründe dafür sind vielfältig. In den Ballungsräumen sind Wohnungen für viele (1) ___ geworden, während auf dem Land die gut bezahlten Arbeitsplätze fehlen. Manche Paare arbeiten zudem an unterschiedlichen Orten und wählen einen Wohnort, der (2) ___ beiden Arbeitsplätzen liegt.

Für die Betroffenen hat das tägliche Pendeln seinen Preis. Studien zeigen, dass Menschen mit langen Arbeitswegen häufiger unter Stress, Schlafstörungen und Rückenschmerzen (3) ___. Auch die Zufriedenheit mit dem eigenen Leben sinkt (4) ___ der Länge des Arbeitswegs. Ökonomen sprechen in diesem Zusammenhang vom „Pendlerparadox“: Menschen nehmen lange Wege in Kauf, (5) ___ sie sich davon ein besseres Leben versprechen – und werden dadurch am Ende unzufriedener.

Die Möglichkeit, zumindest an einigen Tagen von zu Hause aus zu arbeiten, hat die Lage für manche (6) ___ entspannt. Für Beschäftigte in der Pflege, im Handel oder in der Produktion ändert sich jedoch wenig.

Verkehrsplaner fordern deshalb, den öffentlichen Nahverkehr im Umland auszubauen, damit Pendler nicht zwangsläufig (7) ___ das Auto angewiesen sind. Andere setzen auf Arbeitsplätze in sogenannten Coworking-Räumen auf dem Land, die einen Teil der Wege überflüssig machen (8) ___.""",
  ["deutlich","deutliche","verdeutlicht","undeutlich"],
  [(["unerschwinglich","unermesslich","unerbittlich","unersetzlich"],"«unerschwinglich» = inasequible por caro. Las otras no describen precios."),
   (["zwischen","unter","gegen","mitten"],"Vivir a medio camino «zwischen» dos lugares de trabajo."),
   (["leiden","erleiden","verleiden","beleiden"],"«unter etwas leiden» = padecer. «erleiden» es transitivo sin «unter»."),
   (["mit","nach","bei","von"],"«mit zunehmender Länge» / «sinkt mit der Länge» = en función de."),
   (["weil","damit","obwohl","sodass"],"Aceptan trayectos largos porque esperan una vida mejor. «obwohl» invierte la lógica; «damit/sodass» no encajan con «sich versprechen»."),
   (["spürbar","spürend","gespürt","spürsam"],"Adverbio: «spürbar entspannt» (notablemente)."),
   (["auf","an","für","von"],"«auf etwas angewiesen sein»."),
   (["sollen","wollen","brauchen","lassen"],"Finalidad atribuida: espacios que «sollen» hacer innecesarios parte de los trayectos. «wollen» no se usa con cosas; «brauchen» exigiría «zu»; «lassen» no tiene sentido.")]),
 ("Herkunft als Schicksal?",
  """Kaum ein Befund der Bildungsforschung ist so gut belegt und zugleich so beharrlich wie dieser: In Deutschland hängt der Bildungserfolg von Kindern in hohem Maße davon ab, welchen Bildungsabschluss ihre Eltern haben. Von hundert Kindern aus Akademikerfamilien beginnen fast achtzig ein Studium; von hundert Kindern, deren Eltern keinen Hochschulabschluss haben, sind es nur etwa ein Viertel. An diesem Verhältnis hat sich in den vergangenen Jahrzehnten wenig geändert, obwohl die Zahl der Studierenden insgesamt stark gestiegen ist.

Die Ursachen für diese Ungleichheit setzen früh ein. Bereits vor der Einschulung unterscheiden sich Kinder deutlich in ihrem Wortschatz und ihren Vorkenntnissen, je nachdem, wie viel in der Familie vorgelesen, gesprochen und gespielt wird. Kindertagesstätten können diese Unterschiede teilweise ausgleichen – allerdings nur, wenn sie über ausreichend und gut qualifiziertes Personal verfügen, woran es vielerorts mangelt.

Eine besondere Rolle spricht die Forschung dem Übergang von der Grundschule auf die weiterführende Schule zu, der in den meisten Bundesländern bereits nach der vierten Klasse erfolgt. Studien zeigen, dass Kinder aus bildungsfernen Familien bei gleichen Leistungen seltener eine Empfehlung für das Gymnasium erhalten. Zudem entscheiden sich ihre Eltern auch bei einer entsprechenden Empfehlung häufiger für eine andere Schulform, etwa weil sie befürchten, ihr Kind könnte überfordert sein, oder weil sie selbst keine Erfahrungen mit dem Gymnasium haben.

Auch später setzen sich die Unterschiede fort. Akademikerkinder erhalten bei schulischen Schwierigkeiten häufiger Unterstützung, sei es durch die Eltern selbst oder durch bezahlte Nachhilfe. Bei der Studienwahl profitieren sie von Kenntnissen über das Hochschulsystem, von Kontakten und nicht zuletzt von finanzieller Absicherung. Studierende der ersten Generation brechen ihr Studium dagegen häufiger ab – oft nicht wegen mangelnder Leistungen, sondern aus finanziellen Gründen oder weil sie sich an der Universität fremd fühlen.

Welche Maßnahmen helfen könnten, ist umstritten. Einige Fachleute plädieren für ein längeres gemeinsames Lernen, also eine spätere Aufteilung der Kinder auf unterschiedliche Schulformen. Andere halten dies für weniger entscheidend als die Qualität des Unterrichts und eine gezielte Förderung, etwa durch zusätzliche Mittel für Schulen in benachteiligten Stadtteilen. Inzwischen gibt es auch Mentoring-Programme, in denen Studierende Schülerinnen und Schüler aus nichtakademischen Familien beraten und ermutigen.

Einig sind sich die meisten Fachleute darin, dass ungleiche Bildungschancen nicht nur ungerecht, sondern auch wirtschaftlich unvernünftig sind. In einer alternden Gesellschaft, in der Fachkräfte fehlen, könne man es sich schlicht nicht leisten, Talente ungenutzt zu lassen.""",
  [("Der Anteil der Akademikerkinder, die studieren, …",["ist etwa dreimal so hoch wie bei Kindern aus anderen Familien.","hat sich in den letzten Jahren an den anderer Kinder angeglichen.","ist in den letzten Jahrzehnten stark gesunken."],"80 frente a 25 de cada 100; la relación apenas ha cambiado."),
   ("Kindertagesstätten können Unterschiede ausgleichen, wenn …",["sie genug gut ausgebildetes Personal haben.","die Kinder sie möglichst früh und ganztags besuchen.","die Eltern sich stark beteiligen."],"Personal suficiente y cualificado."),
   ("Beim Übergang auf die weiterführende Schule …",["erhalten Kinder aus bildungsfernen Familien trotz gleicher Leistungen seltener eine Gymnasialempfehlung.","entscheiden allein die Noten über die Schulform.","wählen fast alle Eltern unabhängig von ihrer eigenen Ausbildung die Schulform, die von der Schule empfohlen wird."],"A igual rendimiento, menos recomendaciones."),
   ("Eltern ohne höhere Bildung entscheiden sich manchmal gegen das Gymnasium, weil …",["sie eine Überforderung ihres Kindes befürchten.","das Gymnasium Schulgeld kostet.","die Lehrkräfte ihnen in Gesprächen meist davon abraten."],"Temen que el niño no pueda."),
   ("Studierende der ersten Generation brechen ihr Studium häufiger ab, …",["oft aus Gründen, die nicht mit ihrer Leistung zusammenhängen.","weil sie schlechtere Noten haben.","weil sie sich aus Unsicherheit häufiger für besonders schwierige Fächer entscheiden."],"Dinero o sentirse extraños, no rendimiento."),
   ("Über geeignete Gegenmaßnahmen …",["gibt es unterschiedliche Ansichten.","herrscht unter Fachleuten Einigkeit.","wird kaum diskutiert."],"«ist umstritten»."),
   ("Ungleiche Bildungschancen sind nach Ansicht der Fachleute auch …",["ökonomisch nachteilig.","unvermeidlich.","ein Phänomen, das nur Deutschland betrifft."],"«wirtschaftlich unvernünftig».")]),
 T3("Die Lust am Wissen",
  """Kleine Kinder stellen nach Schätzungen von Entwicklungspsychologen bis zu hundert Fragen am Tag. (16) ___ Mit zunehmendem Alter nimmt diese Fragelust jedoch bei vielen deutlich ab.

Neugier gilt als eine der wichtigsten Triebfedern menschlichen Lernens. (17) ___ Das Gehirn belohnt uns gewissermaßen dafür, dass wir etwas Neues erfahren.

Hirnforscher haben untersucht, was im Kopf neugieriger Menschen geschieht. (18) ___ Bemerkenswerterweise erinnerten sie sich anschließend auch besser an Gesichter, die ihnen nebenbei gezeigt wurden.

Neugier fördert offenbar das Lernen insgesamt. (19) ___ Wer sich für ein Thema interessiert, nimmt auch Informationen am Rande leichter auf.

Allerdings braucht Neugier bestimmte Bedingungen, um sich zu entfalten. (20) ___ Wer dagegen gar nichts über ein Thema weiß, kann sich auch kaum dafür interessieren.

Die Schule steht hier vor einer schwierigen Aufgabe. (21) ___ Für spontane Fragen bleibt da wenig Raum.

Manche Lehrkräfte versuchen deshalb, Unterricht mit offenen Fragen zu beginnen. (22) ___ Erst danach wird erklärt, wie es sich tatsächlich verhält.

Auch Erwachsene können ihre Neugier pflegen. (23) ___ Fachleute empfehlen, sich bewusst Themen zuzuwenden, mit denen man sich noch nie beschäftigt hat.""",
  [("Viele davon beginnen mit „Warum“.","Desarrolla las preguntas; luego «jedoch»."),
   ("Wenn wir neugierig sind, schüttet das Gehirn den Botenstoff Dopamin aus.","Explica la recompensa del cerebro."),
   ("Versuchspersonen lösten dafür Quizfragen, deren Antworten sie besonders gern wissen wollten.","«sie» = los sujetos; luego recordaron caras."),
   ("Der Zustand der Neugier verbessert nicht nur das Behalten der gesuchten Antwort.","«nicht nur»; luego información periférica."),
   ("Am stärksten ist sie, wenn wir bereits etwas wissen, aber eine Lücke spüren.","Condición; «dagegen» quien no sabe nada."),
   ("Lehrpläne geben häufig genau vor, welche Inhalte in welcher Zeit zu behandeln sind.","«da» remite a ese currículo cerrado."),
   ("Die Schülerinnen und Schüler stellen zunächst Vermutungen an.","«Erst danach»."),
   ("Dazu gehört etwa, sich von den eigenen Gewohnheiten zu lösen.","Primera recomendación; luego temas nuevos.")],
  ["Neugierige Kinder sind in der Schule meist unkonzentriert.",
   "Erwachsene lernen grundsätzlich schneller als Kinder."],14316),
 ("Profisport und Geld",
  [("Prof. Dr. Andreas Fuchs, Sportökonom","Die Gehälter im Spitzenfußball sind in den letzten zwanzig Jahren explodiert, weil die Einnahmen aus Fernsehrechten explodiert sind. Das ist schlicht Marktlogik. Problematisch ist eher, dass sich das Geld bei wenigen Vereinen konzentriert. Wenn jedes Jahr derselbe Verein Meister wird, verliert der Wettbewerb seinen Reiz."),
   ("Nina Bauer, Fanvertreterin","Viele Fans fühlen sich ihrem Verein entfremdet. Anstoßzeiten werden nach den Wünschen der Fernsehsender festgelegt, Eintrittskarten werden immer teurer, und bei manchen Klubs entscheiden Investoren statt Mitglieder. Fußball war immer ein Teil der Identität einer Stadt – das droht verloren zu gehen."),
   ("Jens Wolter, ehemaliger Leichtathlet","Man darf nicht vergessen, dass die Millionen nur in sehr wenigen Sportarten fließen. Ich kenne Olympiateilnehmer, die neben dem Training Vollzeit arbeiten müssen. Wenn ein Bruchteil der Fernsehgelder aus dem Fußball in den Breitensport flösse, wäre schon viel gewonnen.")],
  ("Die hohen Gehälter lassen sich mit den gestiegenen Medieneinnahmen erklären.","a"),
  [("Die Bindung zwischen Anhängern und Klubs wird schwächer.","b","Bauer: alienación de los aficionados."),
   ("Sportler in weniger populären Disziplinen leben oft in finanziell schwierigen Verhältnissen.","c","Wolter: atletas olímpicos que trabajan a tiempo completo."),
   ("Eine ungleiche Verteilung der Gelder gefährdet die Spannung.","a","Fuchs: siempre el mismo campeón."),
   ("Mitglieder sollten in den Vereinen das letzte Wort haben.","b","Bauer critica que decidan inversores en lugar de socios."),
   ("Doping ist eine Folge des finanziellen Drucks.","0","Nadie habla de dopaje."),
   ("Einnahmen aus dem Fußball sollten anderen Sportarten zugutekommen.","c","Wolter: una fracción para el deporte de base."),
   ("Frauenfußball wird zu wenig im Fernsehen gezeigt.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(15,
 ("Streit um die Uhrzeit",
  """Zweimal im Jahr wird in Europa an der Uhr gedreht. Was ursprünglich eingeführt wurde, um Energie zu sparen, (0) ___ heute bei vielen Menschen auf Ablehnung. In einer Online-Umfrage der Europäischen Kommission sprachen sich 2018 über achtzig Prozent der Teilnehmenden (1) ___ aus, die Zeitumstellung abzuschaffen.

Die erhoffte Energieersparnis ist tatsächlich gering. Zwar wird abends weniger Licht benötigt, dafür wird morgens in den kühleren Monaten mehr geheizt. Die Effekte heben sich (2) ___ weitgehend auf.

Mediziner verweisen zudem auf gesundheitliche Folgen. Vor allem die Umstellung im Frühjahr, bei der eine Stunde Schlaf verloren geht, bringe den inneren Rhythmus vieler Menschen (3) ___ Wochen durcheinander. In den Tagen danach (4) ___ sich Untersuchungen zufolge Herzinfarkte und Verkehrsunfälle.

Obwohl das Europäische Parlament 2019 für ein Ende der Zeitumstellung gestimmt hat, wird (5) ___ weiter an der Uhr gedreht. Der Grund: Die Mitgliedstaaten konnten sich nicht darauf einigen, ob künftig dauerhaft die Sommer- oder die Winterzeit gelten soll. Würden die Länder unterschiedlich entscheiden, (6) ___ ein Flickenteppich verschiedener Zeitzonen, der Handel und Verkehr erschweren würde.

Schlafforscher plädieren (7) ___ für die Winterzeit, da sie dem natürlichen Tag-Nacht-Rhythmus besser entspreche. Viele Bürger wünschen sich hingegen lange, helle Sommerabende. Wie die Frage (8) ___ entschieden wird, ist derzeit völlig offen.""",
  ["stößt","geht","fällt","bricht"],
  [(["dafür","dagegen","darüber","davon"],"«sich für etwas aussprechen» → «sprachen sich … dafür aus» (a favor de abolirla)."),
   (["gegenseitig","gemeinsam","zusammen","einander"],"«sich gegenseitig aufheben» = anularse mutuamente. «einander» no se combina con «sich»."),
   (["für","seit","vor","um"],"Duración: «für Wochen durcheinanderbringen». «seit Wochen» exigiría pasado continuado."),
   (["häufen","häuft","häufig","Häufung"],"«sich häufen» = acumularse, aumentar; sujeto plural."),
   (["bis heute","bis gestern","seit morgen","vorher"],"«bis heute» = hasta hoy; coherente con el presente «wird gedreht»."),
   (["entstünde","entsteht","entstand","entstanden"],"Condicional irreal (Konjunktiv II) en correlación con «Würden die Länder …»."),
   (["mehrheitlich","mehrdeutig","mehrmalig","mehrstimmig"],"«mehrheitlich» = en su mayoría. «mehrdeutig» = ambiguo; «mehrmalig» es solo adjetivo; «mehrstimmig» = a varias voces (música)."),
   (["letztlich","letzte","zuletzt gesehen","letztere"],"«letztlich» = finalmente.")]),
 ("Mundart mit Zukunft?",
  """Wer von Hamburg nach München reist, durchquert nicht nur verschiedene Landschaften, sondern auch verschiedene Sprachräume. Kaum ein Land in Europa ist so reich an Dialekten wie Deutschland. Sprachwissenschaftler unterscheiden grob zwischen niederdeutschen, mitteldeutschen und oberdeutschen Mundarten, die sich wiederum in zahlreiche regionale Varianten aufgliedern. Manche dieser Dialekte unterscheiden sich so stark voneinander, dass ihre Sprecher sich gegenseitig kaum verstehen würden, wenn sie nicht auf das Hochdeutsche ausweichen könnten.

Lange Zeit galten Dialekte als Merkmal der Ungebildeten. In der Schule wurde Kindern das Dialektsprechen vielerorts regelrecht abgewöhnt, weil man befürchtete, es behindere den Erwerb der Standardsprache und damit den sozialen Aufstieg. Viele Eltern sprachen mit ihren Kindern deshalb bewusst Hochdeutsch, auch wenn sie untereinander weiterhin Mundart redeten. Diese Entwicklung hat dazu geführt, dass in manchen Regionen, insbesondere im Norden, nur noch ein kleiner Teil der jüngeren Generation den traditionellen Dialekt beherrscht.

Neuere Forschungen zeichnen allerdings ein differenzierteres Bild. Kinder, die mit Dialekt und Hochdeutsch aufwachsen, haben einer Untersuchung zufolge in der Schule keine Nachteile; manche Studien deuten sogar darauf hin, dass sie ähnlich wie mehrsprachige Kinder von einem besseren Sprachbewusstsein profitieren. Entscheidend sei, dass sie zwischen den Varietäten sicher wechseln können.

Auch das Ansehen der Dialekte hat sich gewandelt. In Umfragen bewerten viele Deutsche Mundarten inzwischen positiv; sie werden mit Heimat, Wärme und Authentizität verbunden. Werbung, Popmusik und Fernsehen greifen gezielt auf regionale Sprachfärbungen zurück. Allerdings gilt diese Wertschätzung nicht für alle Dialekte gleichermaßen. Während etwa das Bairische häufig als sympathisch empfunden wird, schneiden das Sächsische und manche städtische Varietäten in Befragungen regelmäßig schlecht ab – ein Urteil, das mehr über gesellschaftliche Vorurteile als über die Sprachen selbst aussagt.

Was die Zukunft der Dialekte betrifft, sind sich die Fachleute uneins. Einige sehen sie langfristig auf dem Rückzug, weil die Mobilität zunimmt und Kinder über Medien vor allem mit der Standardsprache in Kontakt kommen. Andere weisen darauf hin, dass Sprache sich ständig verändert. Statt der kleinräumigen Ortsdialekte entstünden großräumigere Regionalsprachen, die zwar dem Hochdeutschen näher stehen, aber dennoch deutlich regional gefärbt sind. Das Verschwinden alter Mundarten bedeute daher nicht das Ende sprachlicher Vielfalt, sondern ihren Wandel.

Initiativen, die sich für den Erhalt bestimmter Dialekte einsetzen, gibt es dennoch zahlreiche. Sie bieten Kurse an, sammeln Wörterbücher und bringen Mundart auf die Theaterbühne. Ob sich ein Dialekt auf diese Weise am Leben erhalten lässt, hängt nach Ansicht von Sprachwissenschaftlern jedoch vor allem davon ab, ob er im Alltag der Familien weiterhin gesprochen wird.""",
  [("Manche deutschen Dialekte …",["sind untereinander kaum verständlich.","werden nur noch in Städten gesprochen.","unterscheiden sich kaum vom Hochdeutschen."],"Sin el alemán estándar casi no se entenderían."),
   ("Früher wurde Kindern der Dialekt abgewöhnt, weil man …",["Nachteile für ihre Bildung und Karriere befürchtete.","ihn für eine eigene Sprache hielt.","die Lehrkräfte ihn nicht verstanden."],"Temían que frenara el estándar y el ascenso social."),
   ("Kinder, die Dialekt und Hochdeutsch sprechen, …",["haben in der Schule keine Nachteile.","haben deutlich schlechtere Schulnoten.","sprechen später meist nur noch Dialekt."],"Sin desventajas; posible ventaja en conciencia lingüística."),
   ("Die positive Einstellung gegenüber Dialekten …",["gilt nicht für alle Mundarten in gleichem Maße.","ist bei allen Dialekten gleich stark.","ist vor allem bei jüngeren Menschen verbreitet."],"El sajón sale mal parado."),
   ("Die negative Bewertung mancher Dialekte beruht laut Text vor allem auf …",["Vorurteilen.","ihrer schweren Verständlichkeit.","ihrer geringen Verbreitung."],"Dice más sobre prejuicios que sobre las lenguas."),
   ("Einige Fachleute erwarten, dass …",["neue, großräumigere Regionalsprachen entstehen.","alle Dialekte innerhalb einer Generation verschwinden.","das Hochdeutsche verdrängt wird."],"Lenguas regionales más amplias."),
   ("Damit ein Dialekt erhalten bleibt, ist es nach Ansicht der Sprachwissenschaft am wichtigsten, dass …",["er in den Familien gesprochen wird.","er in Theaterstücken verwendet wird.","es ein Wörterbuch für ihn gibt."],"Uso cotidiano familiar.")]),
 T3("Die Kunst des Vergessens",
  """Vergessen hat einen schlechten Ruf. (16) ___ Wer einen Namen nicht mehr weiß oder den Schlüssel verlegt hat, ärgert sich über sein lückenhaftes Gedächtnis.

Die Forschung sieht das Vergessen inzwischen jedoch mit anderen Augen. (17) ___ Ohne die Fähigkeit, Unwichtiges zu verwerfen, wären wir mit Informationen schlicht überlastet.

Einen eindrucksvollen Beleg dafür liefert die Geschichte eines russischen Journalisten aus den Zwanzigerjahren. (18) ___ Gerade deshalb fiel es ihm jedoch schwer, Zusammenhänge zu erkennen und abstrakt zu denken.

Vergessen hilft uns also, das Wesentliche herauszufiltern. (19) ___ Wer sich an jedes einzelne Detail eines Hundes erinnert, erkennt einen anderen Hund vielleicht nicht als solchen.

Auch für die seelische Gesundheit ist Vergessen bedeutsam. (20) ___ Menschen, die belastende Ereignisse nicht verblassen lassen können, leiden häufiger unter Ängsten und Depressionen.

Interessanterweise lässt sich Vergessen bis zu einem gewissen Grad steuern. (21) ___ Die betreffenden Inhalte wurden später tatsächlich schlechter erinnert.

Das bedeutet nicht, dass Vergessen immer harmlos ist. (22) ___ Bei Erkrankungen wie Alzheimer geht weit mehr verloren als Unwichtiges.

Es kommt also auf das richtige Maß an. (23) ___""",
  [("Meist wird es als Versagen betrachtet.","Desarrolla la mala fama."),
   ("Sie betrachtet es als aktiven und durchaus nützlichen Prozess.","Nueva visión; luego por qué es útil."),
   ("Er konnte sich lange Zahlenreihen und Wortlisten noch Jahre später fehlerfrei merken.","«ihm» = el periodista; «Gerade deshalb» le costaba abstraer."),
   ("Erst wenn Einzelheiten verblassen, können wir verallgemeinern.","Explica el filtrado; luego el ejemplo del perro."),
   ("Es ermöglicht, schmerzhafte Erfahrungen mit der Zeit zu verarbeiten.","Salud mental; luego los que no pueden olvidar."),
   ("In Experimenten wurden Teilnehmende aufgefordert, bestimmte Wörter bewusst zu vergessen.","Experimento; «Die betreffenden Inhalte»."),
   ("Krankhaftes Vergessen kann die Persönlichkeit eines Menschen zerstören.","Lo patológico; luego Alzheimer."),
   ("Ein gutes Gedächtnis ist eines, das weiß, was es behalten muss und was nicht.","Cierre: la justa medida.")],
  ["Ältere Menschen vergessen grundsätzlich mehr als jüngere.",
   "Namen kann man sich mithilfe von Eselsbrücken besser merken."],15316),
 ("Lebensmittel im Müll",
  [("Dr. Sabine Hof, Ernährungswissenschaftlerin","Der größte Teil der Lebensmittelverschwendung findet in privaten Haushalten statt, nicht im Handel. Viele Menschen kaufen zu viel ein oder werfen Produkte weg, sobald das Mindesthaltbarkeitsdatum erreicht ist. Dabei ist dieses Datum kein Verfallsdatum – die meisten Lebensmittel sind danach noch lange genießbar. Hier ist Aufklärung gefragt."),
   ("Uwe Brenner, Filialleiter eines Supermarkts","Wir geben schon heute einen großen Teil der unverkauften Ware an die Tafeln weiter. Aber das ist mit Aufwand verbunden, und nicht alles wird abgenommen. Ein Gesetz, das Supermärkte zur Abgabe zwingt, wie es in Frankreich existiert, würde uns ehrlich gesagt eher entlasten, weil es klare Regeln schafft."),
   ("Carla Mendes, Aktivistin","Die Politik setzt viel zu sehr auf Freiwilligkeit. Dass es in Deutschland immer noch strafbar sein kann, weggeworfene Lebensmittel aus Containern zu holen, ist absurd. Gleichzeitig wird bei der Ernte aussortiert, was nicht der Norm entspricht – krumme Gurken, zu kleine Äpfel. Darüber spricht kaum jemand.")],
  ("Verbraucher sind für einen Großteil der Verschwendung verantwortlich.","a"),
  [("Das Mindesthaltbarkeitsdatum wird häufig falsch verstanden.","a","Hof: no es fecha de caducidad."),
   ("Eine gesetzliche Pflicht könnte für den Handel eine Erleichterung sein.","b","Brenner: una ley daría reglas claras."),
   ("Bereits auf dem Feld gehen Lebensmittel aus optischen Gründen verloren.","c","Mendes: pepinos torcidos."),
   ("Das Retten weggeworfener Lebensmittel sollte nicht bestraft werden.","c","Mendes: absurdo que sea delito."),
   ("Lebensmittel sind in Deutschland zu billig.","0","Nadie habla de precios."),
   ("Die Weitergabe von Waren an soziale Einrichtungen ist aufwendig.","b","Brenner: implica esfuerzo."),
   ("Restaurants verschwenden mehr als Supermärkte.","0","Nadie menciona restaurantes.")])),
]
C1_LESEN+=[
C1(16,
 ("Zurück zur Natur – barfuß",
  """Barfußlaufen erlebt eine Renaissance. In Parks werden eigene Barfußpfade angelegt, und Hersteller bieten Schuhe an, die das Gehen ohne Schuhe (0) ___ sollen. Hinter dem Trend steht die Überzeugung, dass moderne Schuhe dem Fuß mehr schaden (1) ___ nützen.

Tatsächlich ist der menschliche Fuß ein (2) ___ Gebilde aus 26 Knochen, über 30 Gelenken und zahlreichen Muskeln und Sehnen. Wer ständig in festen, gepolsterten Schuhen läuft, so argumentieren Orthopäden, (3) ___ einen Teil dieser Muskulatur kaum noch. Die Folge könnten Fehlstellungen und Beschwerden sein, (4) ___ Auswirkungen bis in Knie und Rücken reichen.

Studien an Bevölkerungsgruppen, die traditionell barfuß gehen, scheinen dies zu bestätigen. Ihre Füße sind breiter, die Muskulatur ist kräftiger, und Fehlstellungen wie der Hallux valgus kommen (5) ___ vor.

Dennoch raten Fachleute davon ab, von heute auf morgen auf Schuhe zu verzichten. Wer jahrzehntelang Schuhe getragen hat, muss die Füße erst langsam an die neue Belastung (6) ___. Wird der Umstieg zu schnell vollzogen, drohen Überlastungsschäden. Für Menschen mit Diabetes, bei denen Verletzungen am Fuß oft unbemerkt bleiben, ist Barfußlaufen (7) ___ ungeeignet.

Für alle anderen gilt: Gelegentlich barfuß über eine Wiese zu gehen, schadet nicht – (8) ___ tut es den meisten Füßen gut.""",
  ["nachahmen","nachholen","nachsehen","nachgehen"],
  [(["als","wie","so","dass"],"Comparativo: «mehr schaden als nützen»."),
   (["komplexes","komplexer","komplexen","komplex"],"«ein … Gebilde»: neutro con artículo indefinido en nominativo → «komplexes»."),
   (["beansprucht","beantragt","beachtet","beauftragt"],"«Muskeln beanspruchen» = hacer trabajar. Las otras no tienen sentido con músculos."),
   (["deren","dessen","die","denen"],"Relativo en genitivo plural (Beschwerden → «deren Auswirkungen»). «dessen» es masculino/neutro singular."),
   (["seltener","selten","seltenen","am seltensten"],"Comparación implícita con quienes llevan zapatos: «seltener vor»."),
   (["gewöhnen","gewöhnt","angewöhnen","entwöhnen"],"«etwas an etwas gewöhnen» → infinitivo tras «muss»."),
   (["grundsätzlich","grundverschieden","grundlos","gründlich"],"«grundsätzlich ungeeignet» = en principio no apto."),
   (["im Gegenteil","im Vergleich","im Voraus","im Grunde genommen nicht"],"«…, schadet nicht – im Gegenteil: es tut bien». «im Vergleich» necesitaría un término de comparación; «im Voraus» = de antemano; la última contradice."),]),
 ("Woher kommen gute Ideen?",
  """Kreativität gilt als eine der Schlüsselkompetenzen des 21. Jahrhunderts. Unternehmen suchen kreative Mitarbeiter, Schulen wollen kreatives Denken fördern, und Ratgeber versprechen, jeder könne lernen, kreativer zu werden. Doch was genau ist Kreativität eigentlich, und wie entsteht sie?

Die Psychologie definiert Kreativität meist als die Fähigkeit, etwas hervorzubringen, das zugleich neu und nützlich ist. Beide Kriterien sind wichtig: Eine Idee, die zwar originell, aber völlig unbrauchbar ist, gilt nicht als kreativ, ebenso wenig wie eine nützliche Lösung, die lediglich Bekanntes wiederholt. Was als nützlich gilt, hängt allerdings vom jeweiligen Zusammenhang ab – in der Kunst gelten andere Maßstäbe als in der Technik.

Lange hielt sich die Vorstellung, Kreativität sei eine Gabe, die nur wenigen Genies vorbehalten sei. Die Forschung hat dieses Bild gründlich revidiert. Zwar unterscheiden sich Menschen in ihrem kreativen Potenzial, doch spielen Wissen, Übung und Umgebung eine mindestens ebenso große Rolle wie angeborene Begabung. Untersuchungen zu herausragenden Leistungen in Wissenschaft und Kunst zeigen, dass ihnen in aller Regel jahrelange intensive Beschäftigung mit dem jeweiligen Gebiet vorausging. Der berühmte Geistesblitz kommt selten aus dem Nichts.

Wie aber entsteht dieser Geistesblitz? Viele kreative Menschen berichten, dass ihnen die entscheidende Idee gerade dann kam, als sie nicht aktiv an dem Problem arbeiteten – beim Spaziergang, unter der Dusche oder kurz vor dem Einschlafen. Die Forschung spricht in diesem Zusammenhang von Inkubation: Nachdem man sich intensiv mit einer Aufgabe beschäftigt hat, arbeitet das Gehirn in einer Phase der Entspannung unbewusst weiter und verknüpft Informationen auf neue Weise. Voraussetzung ist allerdings, dass zuvor tatsächlich gründlich nachgedacht wurde.

Auch das Umfeld beeinflusst die Kreativität. Ein gewisses Maß an Freiheit und die Möglichkeit, Fehler zu machen, ohne Sanktionen fürchten zu müssen, wirken sich förderlich aus. Zu viel Druck dagegen engt das Denken ein. Interessanterweise sind auch Einschränkungen nicht immer hinderlich: Wer mit begrenzten Mitteln oder unter klaren Vorgaben arbeiten muss, findet mitunter besonders originelle Lösungen.

Ein populärer Mythos betrifft das Brainstorming in Gruppen. Die Methode, bei der alle Teilnehmenden unzensiert Ideen äußern sollen, ist in Unternehmen weit verbreitet. Studien zeigen jedoch, dass Einzelpersonen, die zunächst allein nachdenken, in der Summe oft mehr und bessere Ideen hervorbringen als Gruppen. In der Gruppe orientieren sich viele an den ersten Vorschlägen, halten sich aus Sorge vor Kritik zurück oder überlassen das Reden den Lautesten. Fachleute empfehlen daher, Phasen des individuellen Nachdenkens mit gemeinsamen Diskussionen zu kombinieren.""",
  [("Als kreativ gilt eine Idee nach psychologischer Definition, wenn sie …",["sowohl originell als auch brauchbar ist.","vor allem originell ist.","in Kunst und Technik gleichermaßen anerkannt wird."],"Nueva y útil a la vez."),
   ("Die Forschung hat gezeigt, dass Kreativität …",["stark von Wissen, Übung und Umfeld abhängt.","fast ausschließlich angeboren ist.","bei Genies ohne Vorbereitung entsteht."],"Revisó la idea del genio."),
   ("Herausragenden kreativen Leistungen ging meistens …",["eine lange intensive Beschäftigung mit dem Fachgebiet voraus.","ein zufälliger Einfall voraus.","eine besondere Ausbildung in Kreativitätstechniken voraus."],"Años de dedicación."),
   ("Unter „Inkubation“ versteht man, dass …",["das Gehirn nach intensiver Arbeit in Ruhephasen unbewusst weiterarbeitet.","man schwierige Probleme grundsätzlich am besten nachts im Schlaf löst.","man ohne Vorarbeit auf neue Ideen kommt."],"Requiere haber pensado antes."),
   ("Einschränkungen bei Mitteln oder Vorgaben …",["können besonders originelle Lösungen hervorbringen.","verhindern grundsätzlich kreative Lösungen.","sind für Kreativität notwendig."],"«nicht immer hinderlich», «mitunter»."),
   ("Studien zum Brainstorming zeigen, dass …",["allein nachdenkende Personen oft insgesamt bessere Ergebnisse erzielen.","Gruppen immer mehr Ideen hervorbringen.","die Methode in den meisten Unternehmen inzwischen kaum noch verwendet wird."],"En suma, más y mejores ideas individualmente."),
   ("Fachleute empfehlen, …",["Einzelarbeit und Gruppendiskussion zu verbinden.","auf Gruppenarbeit ganz zu verzichten.","nur die Lautesten sprechen zu lassen."],"Combinar ambas fases.")]),
 T3("Rituale im Alltag",
  """Ob das gemeinsame Abendessen am Sonntag, der Kaffee am Morgen oder das Gute-Nacht-Lied für die Kinder: Unser Alltag ist voller Rituale. (16) ___ Dabei erfüllen sie wichtige Funktionen.

Rituale geben Halt und Orientierung. (17) ___ Das wirkt beruhigend, gerade in unsicheren Zeiten.

Anders als bloße Gewohnheiten sind Rituale mit einer besonderen Bedeutung aufgeladen. (18) ___ Ein Händedruck zur Begrüßung etwa drückt Respekt aus.

Besonders wichtig sind Rituale an Übergängen im Leben. (19) ___ Sie helfen dabei, eine Veränderung bewusst zu vollziehen und anzuerkennen.

Studien zeigen, dass Rituale sogar messbare Wirkungen haben können. (20) ___ Selbst dann, wenn die Teilnehmenden wussten, dass das Ritual willkürlich erfunden worden war.

Auch für Familien sind Rituale bedeutsam. (21) ___ Kinder, die mit festen Abläufen aufwachsen, entwickeln Untersuchungen zufolge häufiger ein stabiles Selbstwertgefühl.

In einer zunehmend individualisierten Gesellschaft verlieren manche traditionellen Rituale an Bedeutung. (22) ___ So feiern immer mehr Menschen etwa Trennungen oder den Abschluss einer Therapie.

Rituale müssen also nicht alt sein, um zu wirken. (23) ___""",
  [("Viele davon vollziehen wir, ohne groß darüber nachzudenken.","Desarrolla los ejemplos; «Dabei» introduce sus funciones."),
   ("Sie strukturieren die Zeit und machen sie vorhersehbar.","Concreta el apoyo; «Das wirkt beruhigend»."),
   ("Sie verweisen auf etwas, das über die Handlung selbst hinausgeht.","Significado; luego el apretón de manos."),
   ("Hochzeiten, Taufen und Beerdigungen markieren solche Einschnitte.","Ejemplos de transiciones; «Sie helfen»."),
   ("In einem Experiment waren Versuchspersonen nach einem kurzen Ritual weniger nervös vor einer Rede.","Efecto medible; «Selbst dann»."),
   ("Sie stärken das Gefühl der Zusammengehörigkeit.","Familia; luego los niños."),
   ("Gleichzeitig entstehen neue, die besser zu heutigen Lebensformen passen.","Contraste; luego «So» con los nuevos."),
   ("Entscheidend ist, dass sie für die Beteiligten Sinn ergeben.","Cierre.")],
  ["Religiöse Rituale werden heute von niemandem mehr praktiziert.",
   "Rituale sind vor allem für ältere Menschen wichtig."],16316),
 ("Generationen am Arbeitsplatz",
  [("Dr. Kerstin Albers, Organisationspsychologin","Die viel zitierten Unterschiede zwischen den Generationen sind meiner Ansicht nach deutlich kleiner, als es Ratgeber und Medien darstellen. Untersuchungen zeigen, dass sich die Wünsche an den Arbeitsplatz über Altersgruppen hinweg stark ähneln: sinnvolle Aufgaben, Anerkennung, faire Bezahlung. Wer in Schubladen denkt, schafft Konflikte, die es ohne diese Etiketten gar nicht gäbe."),
   ("Tobias Krüger, 26, Softwareentwickler","Meine Generation gilt als bequem, weil wir nicht bereit sind, für die Karriere alles andere aufzugeben. Dabei arbeiten wir genauso viel, nur anders. Was mich frustriert, sind starre Hierarchien, in denen Erfahrung mehr zählt als gute Argumente."),
   ("Gisela Hartwig, 61, Abteilungsleiterin","In meinem Team arbeiten Menschen zwischen zwanzig und sechzig, und ich erlebe das als Bereicherung. Die Jüngeren bringen neue Arbeitsweisen ein, die Älteren wissen, wie man mit Krisen umgeht. Damit beide voneinander lernen, braucht es aber bewusst gemischte Teams, sonst bleibt jeder unter sich.")],
  ("Die Unterschiede zwischen den Generationen werden übertrieben.","a"),
  [("Jüngere werden zu Unrecht als wenig leistungsbereit dargestellt.","b","Krüger: trabajan igual, de otra forma."),
   ("Altersgemischte Teams müssen gezielt zusammengestellt werden.","c","Hartwig: equipos mezclados a propósito."),
   ("Zuschreibungen nach Generationen können selbst Konflikte erzeugen.","a","Albers: pensar en cajones crea conflictos."),
   ("Ältere Mitarbeitende sollten früher in Rente gehen können.","0","Nadie lo dice."),
   ("Erfahrung sollte nicht automatisch über Argumente gestellt werden.","b","Krüger: jerarquías rígidas."),
   ("Die Älteren bringen besondere Kompetenzen in schwierigen Situationen mit.","c","Hartwig: saben manejar crisis."),
   ("Jüngere wechseln häufiger den Arbeitgeber als Ältere.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(17,
 ("Moore – unterschätzte Klimaschützer",
  """Sie gelten als unwirtlich, schwer zugänglich und wenig spektakulär: Moore. Dabei (0) ___ sie eine Schlüsselrolle im Klimaschutz. Obwohl sie nur etwa drei Prozent der weltweiten Landfläche bedecken, speichern sie doppelt so viel Kohlenstoff wie alle Wälder der Erde (1) ___.

Das Geheimnis liegt im Wasser. Weil Moore dauerhaft nass sind, werden abgestorbene Pflanzenreste nicht vollständig zersetzt, sondern lagern sich als Torf ab. Über Jahrtausende sind so mächtige Schichten (2) ___, in denen große Mengen Kohlenstoff gebunden sind.

In Deutschland wurde der größte Teil der Moore in den vergangenen Jahrhunderten trockengelegt, um Flächen für Landwirtschaft und Siedlungen zu (3) ___ oder Torf abzubauen. Die Folgen wurden lange unterschätzt: Sobald der Torf mit Sauerstoff in Berührung kommt, beginnt er sich zu zersetzen und (4) ___ das gespeicherte Kohlendioxid wieder frei. Entwässerte Moore sind (5) ___ von Kohlenstoffspeichern zu bedeutenden Emissionsquellen geworden.

Die Wiedervernässung gilt deshalb als eine der wirksamsten Klimaschutzmaßnahmen. Sie ist allerdings leichter gefordert als umgesetzt. Viele Moorflächen werden heute als Weiden oder Äcker genutzt, und die Landwirte, die davon leben, (6) ___ verständlicherweise Bedenken. Gefragt sind deshalb neue Nutzungsformen, etwa der Anbau von Schilf oder Rohrkolben, die (7) ___ nassen Bedingungen gedeihen und als Baustoff verwendet werden können.

Bis sich ein Moor vollständig regeneriert hat, vergehen allerdings Jahrhunderte. Umso wichtiger sei es, so Fachleute, die noch intakten Moore (8) ___ zu schützen.""",
  ["spielen","machen","tragen","leisten"],
  [(["zusammen","gemeinsam mit","zusammengenommen sind","insgesamt hat"],"«alle Wälder der Erde zusammen» = todos juntos."),
   (["entstanden","entstehen","entstand","entstünden"],"Perfecto: «sind … entstanden»."),
   (["gewinnen","erwerben","verdienen","verlieren"],"«Flächen gewinnen» = ganar terreno (para cultivo)."),
   (["setzt","lässt","hält","stellt"],"«freisetzen» → «setzt … frei»."),
   (["somit","zumal","sodass","indem"],"Adverbio consecutivo en posición 3: «sind somit … geworden». Las conjunciones subordinantes exigirían el verbo al final."),
   (["äußern","sagen","sprechen","reden"],"«Bedenken äußern» = expresar reparos. «sagen/sprechen/reden» no se combinan con «Bedenken» como objeto."),
   (["unter","zu","in","mit"],"«unter … Bedingungen» = en condiciones. Es la preposición fija con «Bedingungen»."),
   (["konsequent","konsequenz","konsequenterweise nicht","inkonsequent"],"«konsequent schützen» = proteger de forma decidida.")]),
 ("Wem vertrauen wir noch?",
  """Das Vertrauen in die Medien ist in Deutschland ein vieldiskutiertes Thema. Spätestens seit der Begriff „Lügenpresse“ auf Demonstrationen skandiert wurde, ist klar, dass ein Teil der Bevölkerung den etablierten Nachrichtenmedien zutiefst misstraut. Doch wie groß ist dieser Teil tatsächlich, und worauf beruht das Misstrauen?

Langzeitstudien der Universität Mainz zeichnen ein differenziertes Bild. Ihnen zufolge vertraut eine stabile Mehrheit der Bevölkerung den etablierten Medien bei wichtigen Themen eher oder voll und ganz. Besonders hoch ist das Vertrauen in den öffentlich-rechtlichen Rundfunk und in regionale Tageszeitungen, deutlich niedriger in Boulevardmedien und soziale Netzwerke. Zugleich gibt es eine Minderheit von etwa einem Fünftel bis einem Viertel der Befragten, die den Medien grundsätzlich misstraut – und dieses Lager hat sich in den vergangenen Jahren verfestigt.

Bemerkenswert ist, dass Misstrauen gegenüber den Medien selten allein steht. Wer Journalisten misstraut, misstraut häufig auch Politikerinnen, Wissenschaftlern und staatlichen Institutionen. Forschende sprechen daher von einem allgemeinen Misstrauen gegenüber dem „System“, das sich nicht allein durch Fehler der Medien erklären lässt. Gleichwohl räumen auch selbstkritische Journalisten ein, dass es solche Fehler gegeben hat. Insbesondere in der Berichterstattung über die Flüchtlingsbewegungen im Jahr 2015 hätten viele Medien anfangs zu einseitig berichtet und Probleme zu wenig thematisiert.

Ein weiterer Faktor ist das veränderte Mediennutzungsverhalten. Immer mehr Menschen informieren sich vor allem über soziale Netzwerke, in denen journalistische Inhalte neben privaten Meinungen, Werbung und gezielten Falschinformationen stehen. Die Grenzen zwischen geprüfter Nachricht und bloßer Behauptung verschwimmen. Zudem erreichen Inhalte, die starke Emotionen auslösen, dort besonders viele Menschen – eine Logik, der sich auch seriöse Medien nicht ganz entziehen können, wenn sie wahrgenommen werden wollen.

Wie können Medien verlorenes Vertrauen zurückgewinnen? Viele Redaktionen setzen auf mehr Transparenz. Sie erklären, wie sie arbeiten, nach welchen Kriterien sie Themen auswählen und wie sie Fehler korrigieren. Andere suchen verstärkt den direkten Dialog mit ihrem Publikum, etwa in Leserkonferenzen oder Diskussionsveranstaltungen vor Ort. Ob solche Maßnahmen auch die grundsätzlich Misstrauischen erreichen, ist allerdings fraglich.

Fachleute warnen zudem davor, auf das Misstrauen mit Anbiederung zu reagieren. Aufgabe des Journalismus sei es nicht, es allen recht zu machen, sondern sorgfältig zu recherchieren und auch unbequeme Wahrheiten zu berichten. Glaubwürdigkeit entstehe auf Dauer nur durch Qualität.""",
  [("Laut den Mainzer Langzeitstudien …",["vertraut die Mehrheit den etablierten Medien.","misstraut die Mehrheit den Medien grundsätzlich.","ist das Vertrauen in soziale Netzwerke am höchsten."],"Mayoría estable que confía."),
   ("Die Gruppe der grundsätzlich Misstrauischen …",["ist in den letzten Jahren stabiler geworden.","ist deutlich kleiner geworden.","umfasst etwa die Hälfte der Bevölkerung."],"«hat sich verfestigt»."),
   ("Misstrauen gegenüber Medien geht häufig einher mit …",["Misstrauen gegenüber Politik, Wissenschaft und Staat.","besonders großem Vertrauen in die Wissenschaft und ihre Methoden.","Interesse an Boulevardmedien."],"Desconfianza general hacia el «sistema»."),
   ("Selbstkritische Journalisten geben zu, dass …",["über die Flüchtlingsbewegungen 2015 zunächst einseitig berichtet wurde.","sie bewusst Falschmeldungen verbreitet haben.","die Medien politisch gesteuert werden."],"Al principio, cobertura unilateral."),
   ("In sozialen Netzwerken …",["verschwimmen die Grenzen zwischen Nachricht und Meinung.","werden vor allem geprüfte Nachrichten verbreitet.","haben emotionale Inhalte wenig Erfolg."],"Se mezclan noticias, opiniones, publicidad y bulos."),
   ("Ob Transparenz und Dialog grundsätzlich Misstrauische überzeugen, …",["ist zweifelhaft.","ist durch Studien belegt.","hängt vom Alter ab."],"«ist allerdings fraglich»."),
   ("Fachleute raten Medien, …",["auf gründliche Recherche statt auf Gefälligkeit zu setzen.","sich stärker nach den Wünschen der Kritiker zu richten.","auf soziale Netzwerke ganz zu verzichten."],"No complacer, calidad.")]),
 T3("Allein unter vielen",
  """Einsamkeit galt lange als Problem älterer Menschen. (16) ___ Inzwischen zeigen Studien jedoch, dass sich auch viele junge Erwachsene häufig einsam fühlen.

Einsamkeit ist nicht dasselbe wie Alleinsein. (17) ___ Umgekehrt kann man sich inmitten vieler Menschen einsam fühlen.

Die gesundheitlichen Folgen chronischer Einsamkeit sind erheblich. (18) ___ Manche Forscher vergleichen die Risiken sogar mit denen des Rauchens.

Warum Einsamkeit so belastend ist, erklären Evolutionsbiologen mit unserer Vergangenheit. (19) ___ Das Gefühl der Einsamkeit war demnach ein Warnsignal, das dazu antrieb, die Nähe anderer zu suchen.

Problematisch wird es, wenn Einsamkeit zum Dauerzustand wird. (20) ___ Betroffene ziehen sich dann oft noch weiter zurück, was das Problem verstärkt.

Einige Länder haben das Thema inzwischen zur politischen Aufgabe erklärt. (21) ___ Auch in Deutschland gibt es seit einigen Jahren eine Strategie gegen Einsamkeit.

Die Maßnahmen reichen von Begegnungsorten bis hin zu Telefonangeboten. (22) ___ Ärzte können dabei etwa Kurse oder Vereinsaktivitäten verordnen.

Fachleute betonen allerdings, dass es keine einfachen Lösungen gibt. (23) ___""",
  [("Man stellte sich darunter vor allem Witwen und Witwer vor, deren Kinder weit weg wohnten.","Desarrolla la idea antigua; luego «jedoch»."),
   ("Wer allein lebt, muss sich keineswegs einsam fühlen.","Distinción; «Umgekehrt»."),
   ("Sie erhöht das Risiko für Herz-Kreislauf-Erkrankungen, Depressionen und Demenz.","Concreta las consecuencias; luego la comparación."),
   ("Für unsere Vorfahren war es lebensgefährlich, von der Gruppe getrennt zu sein.","Explicación evolutiva; «demnach»."),
   ("Dann neigen Menschen dazu, andere als bedrohlich wahrzunehmen.","Mecanismo; luego se retiran."),
   ("Großbritannien etwa hat als erstes Land ein eigenes Ministerium dafür eingerichtet.","Ejemplo de país; «Auch in Deutschland»."),
   ("In manchen Ländern gibt es zudem sogenannte soziale Rezepte.","«dabei» remite a las recetas sociales."),
   ("Nicht jeder einsame Mensch wünscht sich dieselbe Art von Kontakt.","Por qué no hay soluciones simples.")],
  ["Ältere Menschen nutzen soziale Netzwerke häufiger als junge.",
   "Einsamkeit ist in ländlichen Regionen völlig unbekannt."],17316),
 ("Bedingungsloses Grundeinkommen",
  [("Prof. Dr. Martin Haas, Ökonom","Ein Grundeinkommen, das wirklich zum Leben reicht, ist schlicht nicht finanzierbar. Wir reden über Summen, die einen Großteil des Bundeshaushalts übersteigen würden. Die Steuern müssten so stark steigen, dass Arbeit für viele unattraktiv würde."),
   ("Lisa Brandt, Initiative für ein Grundeinkommen","Die Erfahrungen aus Modellprojekten widerlegen die Sorge, Menschen würden aufhören zu arbeiten. Die meisten Teilnehmenden arbeiten weiter, viele bilden sich fort oder engagieren sich ehrenamtlich. Was sich verändert, ist vor allem das Gefühl: Die Existenzangst verschwindet."),
   ("Dr. Paul Reuter, Sozialrechtler","Unser Sozialsystem ist zu kompliziert, das stimmt. Aber ein Grundeinkommen für alle wäre ungerecht, weil Menschen mit besonderem Bedarf, etwa wegen einer Behinderung, mehr brauchen als andere. Sinnvoller wäre es, die bestehenden Leistungen zu vereinfachen und die Kontrollen abzubauen, die viele Menschen als demütigend empfinden.")],
  ("Die Kosten eines existenzsichernden Grundeinkommens wären zu hoch.","a"),
  [("Ein einheitlicher Betrag wird unterschiedlichen Bedürfnissen nicht gerecht.","c","Reuter: necesidades especiales."),
   ("Die Ergebnisse von Pilotprojekten sprechen für das Grundeinkommen.","b","Brandt: refutan el temor."),
   ("Hohe Steuern könnten die Arbeitsbereitschaft verringern.","a","Haas: el trabajo sería poco atractivo."),
   ("Das Grundeinkommen sollte zunächst nur für junge Menschen eingeführt werden.","0","Nadie lo propone."),
   ("Die Angst um die eigene Existenz nimmt durch das Grundeinkommen ab.","b","Brandt: desaparece la angustia."),
   ("Bestehende Sozialleistungen sollten weniger bürokratisch werden.","c","Reuter: simplificar y reducir controles."),
   ("Die Digitalisierung wird viele Arbeitsplätze vernichten.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(18,
 ("Bücher für die Ohren",
  """Ob beim Joggen, beim Autofahren oder beim Bügeln: Immer mehr Menschen hören Bücher, statt sie zu lesen. Der Markt für Hörbücher wächst seit Jahren (0) ___, vor allem dank Streamingdiensten, bei denen man für einen monatlichen Beitrag (1) ___ viele Titel hören kann.

Unter Literaturliebhabern ist umstritten, ob Hören als „richtiges“ Lesen gelten (2) ___. Kritiker bemängeln, beim Hören schweife die Aufmerksamkeit leichter ab, (3) ___ man nebenbei anderen Tätigkeiten nachgehe. Zudem lasse sich eine schwierige Passage nicht so einfach noch einmal lesen.

Studien zum Textverständnis kommen zu (4) ___ Ergebnissen. Bei erzählenden Texten scheint es kaum einen Unterschied zu machen, ob man sie liest oder hört. Bei komplexen Sachtexten (5) ___ schneiden Leser in manchen Untersuchungen etwas besser ab, weil sie ihr Tempo selbst bestimmen und zurückblättern können.

Befürworter halten dem entgegen, dass das Hören eine der ältesten Formen der Literaturvermittlung ist. Lange bevor es Bücher gab, wurden Geschichten mündlich (6) ___. Eine gute Sprecherin oder ein guter Sprecher könne einem Text (7) ___ eine zusätzliche Dimension verleihen.

Für viele Menschen ist die Frage ohnehin zweitrangig. Sie hören Bücher nicht anstelle des Lesens, sondern in Situationen, in denen Lesen gar nicht möglich wäre – und kommen (8) ___ überhaupt erst wieder dazu, sich mit Literatur zu beschäftigen.""",
  ["kontinuierlich","kontinuierliche","kontinuierlicher","kontinuität"],
  [(["beliebig","beliebt","belieben","beliebige"],"«beliebig viele» = tantos como se quiera."),
   (["dürfe","darf man","dürften sie","dürfen es"],"Discurso indirecto: «ob Hören als … gelten dürfe» (Konjunktiv I)."),
   (["zumal","zumindest","zuvor","zugleich"],"«zumal» = máxime cuando (razón adicional) con verbo al final."),
   (["unterschiedlichen","unterschiedliche","unterschiedlich","unterschiedlicher"],"«zu … Ergebnissen»: dativo plural sin artículo → «-en»."),
   (["hingegen","indessen nicht","außerdem","ebenfalls"],"Contraste con los textos narrativos: «hingegen». «außerdem/ebenfalls» indican adición."),
   (["überliefert","überholt","überlassen","übersetzt"],"«mündlich überliefern» = transmitir oralmente (tradición)."),
   (["sogar","kaum","nie","bloß"],"Refuerza el argumento a favor: «sogar» (incluso)."),
   (["auf diese Weise","auf diesem Weg nicht","in dieser Hinsicht kaum","auf keinen Fall"],"«auf diese Weise» = de este modo vuelven a la literatura.")]),
 ("Teilen statt besitzen",
  """Warum ein Auto kaufen, das die meiste Zeit ungenutzt am Straßenrand steht? Warum eine Bohrmaschine anschaffen, die man im Durchschnitt nur wenige Minuten im Jahr verwendet? Diese Fragen stehen am Anfang dessen, was seit einigen Jahren als „Sharing Economy“ bezeichnet wird. Die Grundidee: Dinge werden nicht mehr von jedem Einzelnen besessen, sondern gemeinsam genutzt. Das spart Geld, Platz und Ressourcen – so jedenfalls die Hoffnung.

Ganz neu ist dieses Prinzip nicht. Bibliotheken, Waschsalons oder Maschinenringe in der Landwirtschaft beruhen seit jeher auf gemeinschaftlicher Nutzung. Neu ist vor allem die Rolle des Internets. Digitale Plattformen bringen Anbieter und Nutzer zusammen, die sich nicht kennen, und schaffen durch Bewertungssysteme das nötige Vertrauen. Auf diese Weise lassen sich Wohnungen, Autos, Fahrräder oder Werkzeuge mit wenigen Klicks teilen.

Anfangs wurde die Sharing Economy von vielen als Gegenentwurf zur Wegwerfgesellschaft gefeiert. Inzwischen fällt die Bilanz gemischter aus. Einige der bekanntesten Plattformen haben sich zu globalen Konzernen entwickelt, deren Geschäftsmodell mit dem ursprünglichen Gedanken des Teilens wenig zu tun hat. So werden auf Plattformen zur Vermittlung von Ferienunterkünften in beliebten Städten viele Wohnungen nicht mehr gelegentlich untervermietet, sondern dauerhaft und gewerblich an Touristen vergeben. Dem regulären Wohnungsmarkt gehen sie damit verloren.

Auch der ökologische Nutzen ist nicht in jedem Fall gegeben. Studien zum Carsharing zeigen, dass ein geteiltes Auto mehrere private Fahrzeuge ersetzen kann – vorausgesetzt, die Nutzer verzichten tatsächlich auf ein eigenes Auto. Bei frei im Stadtgebiet abgestellten Leihfahrzeugen und E-Scootern fällt die Rechnung dagegen häufig ungünstiger aus. Sie ersetzen oft nicht Autofahrten, sondern Wege, die sonst zu Fuß oder mit öffentlichen Verkehrsmitteln zurückgelegt worden wären. Hinzu kommt, dass die Fahrzeuge regelmäßig eingesammelt, aufgeladen und wieder verteilt werden müssen.

Schließlich werfen manche Plattformen arbeitsrechtliche Fragen auf. Wer über eine App Fahrdienste oder Lieferungen anbietet, gilt häufig als selbstständig und hat damit keinen Anspruch auf Mindestlohn, bezahlten Urlaub oder Lohnfortzahlung im Krankheitsfall. Gerichte in mehreren europäischen Ländern haben inzwischen entschieden, dass es sich in vielen Fällen um Scheinselbstständigkeit handelt.

Trotz dieser Probleme sehen viele Fachleute im Teilen nach wie vor ein großes Potenzial. Entscheidend sei, zwischen gemeinschaftlichen Initiativen und rein kommerziellen Angeboten zu unterscheiden und Letztere klaren Regeln zu unterwerfen. Gerade kleine, lokale Projekte wie Leihläden oder Nachbarschaftsplattformen kämen dem ursprünglichen Gedanken oft am nächsten.""",
  [("Die Grundidee der Sharing Economy ist, dass …",["Gegenstände von vielen gemeinsam genutzt werden.","Gegenstände möglichst günstig gekauft werden.","Unternehmen ihre Produkte verleihen müssen."],"Uso compartido en lugar de posesión."),
   ("Neu an der heutigen Sharing Economy ist vor allem, dass …",["Fremde über Internetplattformen miteinander teilen.","überhaupt geteilt wird.","öffentliche Bibliotheken ihre Angebote um Geräte erweitern."],"El papel de internet y las valoraciones."),
   ("Bei einigen Vermittlungsplattformen für Ferienwohnungen …",["werden Wohnungen dem normalen Mietmarkt entzogen.","werden nur selten Wohnungen angeboten.","teilen Bewohner ihre Wohnungen gelegentlich."],"Alquiler turístico permanente y comercial."),
   ("Carsharing ist ökologisch sinnvoll, wenn …",["die Nutzer dafür auf ein eigenes Auto verzichten.","die Autos frei im Stadtgebiet abgestellt werden.","die Fahrzeuge elektrisch betrieben werden."],"«vorausgesetzt»."),
   ("E-Scooter ersetzen häufig …",["Wege zu Fuß oder mit Bus und Bahn.","längere Fahrten mit dem eigenen Auto.","Fahrten mit dem Taxi."],"No sustituyen el coche."),
   ("Gerichte haben in mehreren Ländern festgestellt, dass …",["viele Plattformarbeiter in Wirklichkeit nicht selbstständig sind.","Plattformen für Fahrdienste und Lieferungen grundsätzlich verboten werden müssen.","Fahrdienste keine Versicherung brauchen."],"Falsos autónomos."),
   ("Fachleute empfehlen, …",["kommerzielle Plattformen stärker zu regulieren.","auf das Teilen ganz zu verzichten.","nur noch große Plattformen zuzulassen."],"Reglas claras para lo comercial.")]),
 T3("Wenn gut nicht gut genug ist",
  """Perfektionismus wird häufig als Tugend betrachtet. (16) ___ Psychologen sehen das differenzierter.

Sie unterscheiden zwischen einem gesunden Streben nach Exzellenz und einem problematischen Perfektionismus. (17) ___ Problematisch wird es, wenn der eigene Wert vom fehlerlosen Ergebnis abhängig gemacht wird.

Studien zufolge hat der Perfektionismus in den vergangenen Jahrzehnten zugenommen. (18) ___ Besonders stark gestiegen ist dabei der Eindruck, dass andere perfekte Leistungen erwarten.

Als mögliche Ursachen nennen Forschende den wachsenden Leistungsdruck in Schule und Beruf. (19) ___ Dort präsentieren Menschen vor allem ihre Erfolge und ihr scheinbar makelloses Leben.

Die Folgen können erheblich sein. (20) ___ Zudem schieben Perfektionisten Aufgaben häufig vor sich her, aus Angst, ihren eigenen Ansprüchen nicht zu genügen.

Paradoxerweise führt Perfektionismus nicht unbedingt zu besseren Ergebnissen. (21) ___ Wer zu lange an Details feilt, verliert den Blick für das Ganze.

Was können Betroffene tun? (22) ___ So kann man etwa bewusst eine E-Mail mit einem kleinen Tippfehler abschicken und beobachten, was passiert.

Meist, so die Erfahrung, passiert nichts. (23) ___""",
  [("Wer hohe Ansprüche an sich stellt, gilt als fleißig und zuverlässig.","Desarrolla la virtud; luego la visión matizada."),
   ("Wer hohe Ziele verfolgt und sich über Erfolge freut, handelt durchaus gesund.","Lo sano; «Problematisch wird es»."),
   ("Das zeigt eine Auswertung von Befragungen junger Menschen aus mehreren Jahrzehnten.","Fuente; «dabei»."),
   ("Auch soziale Medien werden als Faktor diskutiert.","«Dort» = redes sociales."),
   ("Perfektionismus geht häufig mit Ängsten, Erschöpfung und Depressionen einher.","Consecuencias; «Zudem»."),
   ("Der Zeitaufwand steht oft in keinem Verhältnis zum Ertrag.","Por qué no mejora; luego los detalles."),
   ("Therapeuten empfehlen, gezielt kleine Unvollkommenheiten zuzulassen.","«So» con el ejemplo del correo."),
   ("Diese Erfahrung kann helfen, die eigenen Maßstäbe zu überprüfen.","Cierre.")],
  ["Perfektionisten sind beruflich grundsätzlich erfolgreicher.",
   "Kinder sind von Perfektionismus nicht betroffen."],18316),
 ("Fremdsprachen in der Grundschule",
  [("Prof. Dr. Ines Krüger, Sprachdidaktikerin","Je früher, desto besser – dieser Grundsatz gilt beim Fremdsprachenlernen nur eingeschränkt. Kinder, die in der Schule zwei Stunden pro Woche Englisch haben, lernen nicht automatisch besser als solche, die später beginnen. Entscheidend sind die Menge des Kontakts und die Qualität des Unterrichts."),
   ("Michael Sauer, Grundschullehrer","Viele meiner Kolleginnen und Kollegen unterrichten Englisch, ohne es studiert zu haben. Das merkt man an der Aussprache und an der Sicherheit im Unterricht. Wenn wir Fremdsprachen schon in der Grundschule ernst nehmen, brauchen wir auch entsprechend ausgebildetes Personal."),
   ("Elif Demir, Mutter von zwei Kindern","Meine Kinder wachsen mit Türkisch und Deutsch auf. In der Schule zählt aber nur Englisch, ihre Herkunftssprache spielt keine Rolle. Dabei könnte man sie gezielt fördern – andere Länder machen das längst und nutzen die Mehrsprachigkeit als Chance.")],
  ("Ein früher Beginn allein garantiert keinen besseren Lernerfolg.","a"),
  [("Es fehlt an qualifizierten Lehrkräften für den Fremdsprachenunterricht.","b","Sauer: muchos no lo han estudiado."),
   ("Die Sprachen von Kindern aus Zuwandererfamilien sollten im Unterricht berücksichtigt werden.","c","Demir: fomentar la lengua de origen."),
   ("Die Qualität des Unterrichts ist ein entscheidender Faktor.","a","Krüger: cantidad de contacto y calidad."),
   ("Kinder lernen Fremdsprachen am besten durch Lieder und Spiele.","0","Nadie lo dice."),
   ("Mangelnde Ausbildung zeigt sich zum Beispiel an der Aussprache.","b","Sauer: se nota en la pronunciación."),
   ("Andere Staaten gehen mit Mehrsprachigkeit vorbildlicher um.","c","Demir: otros países lo hacen hace tiempo."),
   ("In der Grundschule sollte statt Englisch Französisch unterrichtet werden.","0","Nadie lo propone.")])),
]
C1_LESEN+=[
C1(19,
 ("Bäume in der Stadt",
  """An heißen Sommertagen merkt man es besonders deutlich: Unter einem großen Baum ist es spürbar kühler als auf einem asphaltierten Platz. Stadtbäume spenden nicht nur Schatten, sondern kühlen ihre Umgebung (0) ___ durch Verdunstung. Wissenschaftler haben gemessen, dass begrünte Straßen an Hitzetagen um mehrere Grad kühler sein können als Straßen (1) ___ Bäume.

Darüber hinaus filtern Bäume Feinstaub aus der Luft, speichern Regenwasser und bieten Vögeln und Insekten Lebensraum. Auch auf die Menschen (2) ___ sich das Grün positiv aus: Studien zeigen, dass Bewohner begrünter Viertel seltener unter Stress leiden.

Doch die Bäume selbst stehen unter Druck. Der begrenzte Wurzelraum, verdichtete Böden, Streusalz im Winter und zunehmend trockene Sommer (3) ___ ihnen zu. Viele Städte verzeichnen deshalb einen Rückgang ihres Baumbestands. Bäume, die gefällt werden müssen, werden zwar meist durch Neupflanzungen ersetzt, doch es dauert Jahrzehnte, (4) ___ ein junger Baum die Leistung eines alten erbringt.

Stadtplaner setzen deshalb auf neue Konzepte. Statt einzelne Bäume in enge Gruben zu pflanzen, werden größere, (5) ___ verbundene Wurzelräume angelegt, in denen Regenwasser gespeichert werden kann. Zudem wird mit Baumarten experimentiert, die mit Hitze und Trockenheit besser (6) ___ kommen.

Nicht immer stößt mehr Grün auf ungeteilte Zustimmung. Anwohner beschweren sich über herabfallendes Laub, verschattete Wohnungen oder wegfallende Parkplätze. Fachleute halten (7) ___, dass die Vorteile die Nachteile bei Weitem überwiegen – und dass die Städte im Klimawandel (8) ___ ihre Bäume schlicht nicht auskommen werden.""",
  ["zusätzlich","zusätzliche","zusätzlicher","Zusatz"],
  [(["ohne","außer","statt","gegen"],"«Straßen ohne Bäume»: «ohne» + acusativo."),
   (["wirkt","schlägt","zeigt","stellt"],"«sich auswirken auf» → «wirkt sich … aus»."),
   (["setzen","machen","geben","stellen"],"«jemandem zusetzen» = afectar, hacer daño."),
   (["bis","seit","bevor","nachdem"],"«es dauert …, bis …» = tarda hasta que."),
   (["unterirdisch","unterirdische","unterirdischen","unterirdischer"],"Adverbio delante de participio-adjetivo: «unterirdisch verbundene» (conectados bajo tierra)."),
   (["zurecht","zurück","heran","herum"],"«mit etwas zurechtkommen» = arreglárselas."),
   (["dagegen","dafür","darauf","davon"],"«dagegenhalten» = replicar, objetar."),
   (["ohne","mit","bei","durch"],"«ohne etwas auskommen» = arreglárselas sin.")]),
 ("Lernen bis ins hohe Alter",
  """Noch bis in die zweite Hälfte des 20. Jahrhunderts herrschte in der Hirnforschung die Überzeugung vor, das erwachsene Gehirn sei weitgehend festgelegt. Nervenzellen, so die Annahme, würden nach der Kindheit nur noch abgebaut, aber nicht mehr neu gebildet. Wer im Alter vergesslicher werde, erlebe einen unaufhaltsamen Verfall.

Heute weiß man, dass dieses Bild zu pessimistisch war. Das Gehirn bleibt ein Leben lang veränderbar – Fachleute sprechen von Neuroplastizität. Verbindungen zwischen Nervenzellen werden gestärkt, wenn sie häufig genutzt werden, und abgeschwächt, wenn sie brachliegen. In bestimmten Regionen, etwa im Hippocampus, der für das Gedächtnis eine zentrale Rolle spielt, entstehen offenbar sogar im Erwachsenenalter neue Nervenzellen, wenngleich das Ausmaß dieser Neubildung in der Forschung umstritten ist.

Eindrucksvoll belegt wurde die Plastizität des erwachsenen Gehirns durch eine Studie an Londoner Taxifahrern. Um ihre Lizenz zu erhalten, müssen diese in einer mehrjährigen Ausbildung Tausende Straßen und Sehenswürdigkeiten auswendig lernen. Bei erfolgreichen Absolventen war ein Teil des Hippocampus messbar vergrößert. In einer weiteren Studie zeigte sich, dass Erwachsene, die drei Monate lang Jonglieren übten, Veränderungen in Hirnregionen aufwiesen, die für die Verarbeitung von Bewegungen zuständig sind. Nach einer Trainingspause bildeten sich diese Veränderungen teilweise wieder zurück.

Dennoch ist nicht zu bestreiten, dass sich das Gehirn mit dem Alter verändert. Die Verarbeitungsgeschwindigkeit nimmt ab, und es fällt schwerer, mehrere Dinge gleichzeitig zu tun oder sich neue Namen zu merken. Andere Fähigkeiten bleiben dagegen lange stabil oder verbessern sich sogar. Dazu gehören der Wortschatz, das Allgemeinwissen und die Fähigkeit, komplexe Situationen auf der Grundlage von Erfahrung einzuschätzen.

Was hält das Gehirn fit? Die Antwort der Forschung fällt erstaunlich alltagsnah aus. Körperliche Bewegung gilt als einer der wichtigsten Faktoren, da sie die Durchblutung des Gehirns fördert. Ebenso bedeutsam sind soziale Kontakte und geistige Herausforderungen. Weniger eindeutig ist die Studienlage bei sogenannten Gehirnjogging-Apps. Wer regelmäßig mit ihnen übt, wird zwar in den trainierten Aufgaben besser; ob sich dies auch auf andere Fähigkeiten im Alltag überträgt, ist jedoch zweifelhaft.

Besonders wirksam scheinen Tätigkeiten zu sein, die neu sind und mehrere Fähigkeiten zugleich beanspruchen – etwa das Erlernen einer Fremdsprache oder eines Musikinstruments. Dass man dabei langsamer vorankommt als ein Kind, sollte niemanden entmutigen. Entscheidend ist nicht das Tempo, sondern die Herausforderung.""",
  [("Früher ging man in der Hirnforschung davon aus, dass …",["im erwachsenen Gehirn keine neuen Nervenzellen entstehen.","das Gehirn sich ein Leben lang verändert.","Vergesslichkeit im Alter vermeidbar ist."],"Se creía que solo había pérdida."),
   ("Die Neubildung von Nervenzellen im Erwachsenenalter …",["ist in ihrem Umfang wissenschaftlich umstritten.","ist eindeutig widerlegt.","findet im gesamten Gehirn statt."],"«wenngleich das Ausmaß … umstritten ist»."),
   ("Die Studie an Londoner Taxifahrern zeigte, dass …",["intensives Lernen die Struktur des Gehirns verändern kann.","erfahrene Taxifahrer ein deutlich schlechteres Gedächtnis haben als andere.","nur junge Menschen die Prüfung bestehen."],"Hipocampo agrandado."),
   ("Nach einer Pause im Jonglier-Training …",["gingen die Veränderungen im Gehirn teilweise zurück.","blieben die Veränderungen vollständig erhalten.","verbesserten sich die Fähigkeiten weiter."],"Retroceso parcial."),
   ("Mit zunehmendem Alter …",["bleiben manche Fähigkeiten stabil oder verbessern sich.","lassen alle geistigen Fähigkeiten in gleichem Maße nach.","wird der Wortschatz kleiner."],"Vocabulario y experiencia se mantienen."),
   ("Zu Gehirnjogging-Apps heißt es, dass …",["unklar ist, ob ihr Nutzen über die geübten Aufgaben hinausgeht.","sie die wirksamste Methode gegen das Altern des Gehirns sind.","sie keinerlei Wirkung haben."],"Mejoran lo entrenado; transferencia dudosa."),
   ("Besonders wirksam sind laut Text Tätigkeiten, die …",["neu sind und verschiedene Fähigkeiten fordern.","schnell zu erlernen sind.","man schon als Kind ausgeübt hat."],"Novedad y varias capacidades.")]),
 T3("Die Sehnsucht nach früher",
  """Ein altes Lied im Radio, der Geruch von Omas Küche, ein Foto aus der Schulzeit – und plötzlich ist sie da: die Nostalgie. (16) ___ Der Begriff setzt sich aus den griechischen Wörtern für „Heimkehr“ und „Schmerz“ zusammen.

Ursprünglich galt Nostalgie als Krankheit. (17) ___ Ein Schweizer Arzt beschrieb sie im 17. Jahrhundert bei Söldnern, die fern der Heimat an Heimweh litten.

Heute sieht die Psychologie das Gefühl deutlich positiver. (18) ___ Menschen, die nostalgisch gestimmt sind, fühlen sich Studien zufolge stärker mit anderen verbunden.

Nostalgie tritt besonders häufig in Phasen der Unsicherheit auf. (19) ___ Die Erinnerung an bessere Zeiten kann dann Halt geben.

In Experimenten wurde Nostalgie gezielt ausgelöst, etwa durch Lieder aus der Jugend der Teilnehmenden. (20) ___ Zudem bewerteten sie ihr Leben als sinnvoller.

Allerdings hat Nostalgie auch Schattenseiten. (21) ___ Die Vergangenheit erscheint dann rosiger, als sie tatsächlich war.

Auch Werbung und Politik nutzen das Gefühl gezielt. (22) ___ Parolen, die eine Rückkehr zu früheren Verhältnissen versprechen, finden oft großen Anklang.

Nostalgie ist also weder gut noch schlecht. (23) ___""",
  [("Das bittersüße Gefühl kennt fast jeder.","Desarrolla «sie»; luego la etimología."),
   ("Man hielt sie für ein ernstes Leiden, an dem man sogar sterben könne.","Concreta la enfermedad; luego el médico suizo."),
   ("Sie gilt inzwischen als Gefühl, das das Selbstwertgefühl stärken kann.","Visión positiva; luego la conexión social."),
   ("Etwa nach einem Umzug oder dem Verlust eines nahestehenden Menschen.","Ejemplos de inseguridad; «dann»."),
   ("Anschließend fühlten sie sich weniger einsam.","Resultado; «Zudem»."),
   ("Sie kann dazu verleiten, die Gegenwart abzuwerten.","Lado negativo; luego la idealización."),
   ("Produkte im Retro-Design verkaufen sich oft besonders gut.","Publicidad; luego la política."),
   ("Entscheidend ist, wie man mit ihr umgeht.","Cierre.")],
  ["Jüngere Menschen empfinden grundsätzlich keine Nostalgie.",
   "Die meisten Erinnerungen an die Kindheit sind falsch."],19316),
 ("Online-Bewertungen",
  [("Dr. Sven Richter, Verbraucherschützer","Bewertungen sind für viele Kunden inzwischen die wichtigste Entscheidungshilfe. Umso problematischer ist, dass ein erheblicher Teil gefälscht ist. Es gibt regelrechte Agenturen, die positive Rezensionen verkaufen. Die Plattformen müssten viel konsequenter prüfen, ob hinter einer Bewertung tatsächlich ein Kauf steht."),
   ("Anna Schmid, Inhaberin eines Restaurants","Eine einzige negative Bewertung kann uns wochenlang Gäste kosten, auch wenn sie unfair ist. Manche Gäste drohen sogar mit schlechten Bewertungen, um einen Rabatt zu bekommen. Wir haben kaum Möglichkeiten, uns dagegen zu wehren, weil die Plattformen Beschwerden oft monatelang nicht bearbeiten."),
   ("Prof. Dr. Laura Weiß, Konsumpsychologin","Viele Menschen lesen Bewertungen nicht so kritisch, wie sie glauben. Wir lassen uns stark von der Gesamtzahl der Sterne leiten und schauen kaum, wie viele Bewertungen es gibt oder wie alt sie sind. Interessanterweise wirken Produkte mit ausschließlich Fünf-Sterne-Bewertungen auf manche Kunden sogar verdächtig.")],
  ("Gekaufte Bewertungen sind ein verbreitetes Problem.","a"),
  [("Kunden setzen Bewertungen manchmal als Druckmittel ein.","b","Schmid: amenazan para obtener descuento."),
   ("Verbraucher überschätzen ihre eigene Urteilsfähigkeit.","c","Weiß: no leen tan críticamente como creen."),
   ("Plattformen sollten überprüfen, ob Bewerter das Produkt wirklich gekauft haben.","a","Richter: comprobar la compra."),
   ("Bewertungen sollten nur mit vollem Namen veröffentlicht werden dürfen.","0","Nadie lo propone."),
   ("Ein makelloses Bewertungsprofil kann Misstrauen wecken.","c","Weiß: solo cinco estrellas parece sospechoso."),
   ("Betroffene Betriebe fühlen sich von den Plattformen allein gelassen.","b","Schmid: no tramitan las quejas."),
   ("Negative Bewertungen werden häufiger gelesen als positive.","0","Nadie lo menciona.")])),
]
C1_LESEN+=[
C1(20,
 ("Wasser – ein knappes Gut?",
  """Deutschland galt lange als wasserreiches Land. Dass Wasser auch hierzulande knapp werden könnte, (0) ___ bis vor wenigen Jahren kaum jemand für möglich. Die trockenen Sommer seit 2018 haben dieses Bild jedoch ins Wanken (1) ___.

In mehreren Regionen sind die Grundwasserstände deutlich gesunken. Einige Gemeinden mussten an heißen Tagen dazu aufrufen, auf das Bewässern von Gärten und das Befüllen von Pools zu (2) ___. Landwirte, (3) ___ Ernten unter der Dürre litten, fordern zunehmend das Recht, ihre Felder mit Grundwasser zu bewässern – was wiederum die Konkurrenz um die knappe Ressource verschärft.

Fachleute betonen, dass es weniger an Wasser insgesamt mangelt (4) ___ an seiner Verteilung über das Jahr. Die Niederschläge fallen zunehmend als Starkregen, der schnell abfließt, (5) ___ in den Boden zu sickern. Gleichzeitig sind große Flächen versiegelt, sodass Regenwasser in die Kanalisation geleitet wird.

Als Gegenmaßnahme wird das Konzept der „Schwammstadt“ diskutiert. Dabei sollen Städte so umgebaut werden, dass sie Regenwasser wie ein Schwamm aufnehmen, speichern und bei Bedarf wieder (6) ___. Begrünte Dächer, Mulden und entsiegelte Flächen spielen dabei eine zentrale Rolle.

Auch die Industrie, die einen erheblichen Teil des Wassers verbraucht, steht in der Pflicht. Kritiker bemängeln, dass Unternehmen für die Entnahme großer Mengen Grundwasser vielerorts nur geringe Gebühren (7) ___ müssen. Eine nationale Wasserstrategie soll nun Abhilfe schaffen. Ob sie hält, was sie verspricht, wird sich (8) ___ in der Praxis zeigen müssen.""",
  ["hielt","nahm","sah","glaubte"],
  [(["gebracht","gesetzt","gestellt","gelegt"],"Fórmula: «ins Wanken bringen» = hacer tambalear."),
   (["verzichten","verzichtet","entbehren","sparen"],"«auf etwas verzichten» → infinitivo con «zu». «entbehren/sparen» no rigen «auf»."),
   (["deren","dessen","die","denen"],"Relativo genitivo plural (Landwirte → «deren Ernten»)."),
   (["als","wie","so","sondern"],"Comparativo con «weniger … als». «sondern» exigiría una negación."),
   (["statt","damit","sodass","weil"],"«statt in den Boden zu sickern» = en lugar de filtrarse. «damit/sodass/weil» no van con infinitivo con «zu»."),
   (["abgeben","ausgeben","aufgeben","angeben"],"«Wasser wieder abgeben» = liberar."),
   (["entrichten","errichten","berichten","verrichten"],"«Gebühren entrichten» = pagar tasas (registro formal)."),
   (["erst","bereits","schon","noch nie"],"«wird sich erst in der Praxis zeigen» = solo se verá en la práctica.")]),
 ("Spielen ist nicht nur Kindersache",
  """Wenn von Spiel die Rede ist, denken die meisten an Kinder. Für sie gilt das Spielen als selbstverständlicher und wichtiger Teil der Entwicklung: Sie erproben Rollen, lernen Regeln einzuhalten, schulen ihre Motorik und ihre Fantasie. Bei Erwachsenen dagegen wird Spielen häufig als Zeitvertreib betrachtet, der allenfalls in der Freizeit seinen Platz hat – und dort auch nur, wenn alle Pflichten erledigt sind.

Spielforscher halten diese Sichtweise für verkürzt. Der Psychologe Stuart Brown etwa, der jahrzehntelang zum Thema geforscht hat, ist überzeugt, dass Spiel auch für Erwachsene eine wesentliche Quelle von Kreativität, Lebensfreude und sozialer Bindung ist. Wer im Erwachsenenalter das Spielen ganz aufgebe, verliere einen Teil seiner Fähigkeit, flexibel auf Neues zu reagieren. Brown stützt diese These unter anderem auf Interviews mit Tausenden Menschen, in denen sich zeigte, dass Personen mit wenig spielerischen Aktivitäten häufiger über Antriebslosigkeit und Erschöpfung klagten.

Was aber ist Spiel überhaupt? Eine allgemein anerkannte Definition gibt es nicht. Viele Forschende nennen jedoch einige gemeinsame Merkmale: Spiel geschieht freiwillig, es wird um seiner selbst willen betrieben und nicht, um einen äußeren Zweck zu erfüllen, und es findet in einem gewissen Schutzraum statt, in dem Fehler keine ernsthaften Folgen haben. Ob jemand Brettspiele spielt, Theater improvisiert oder mit Freunden herumalbert, ist dabei zweitrangig.

Gerade der letzte Punkt erscheint vielen Fachleuten bedeutsam. Im Spiel können Menschen Verhaltensweisen ausprobieren, die sie im Alltag nicht wagen würden. Sie können scheitern, ohne dass dies Konsequenzen hätte, und dadurch lernen. Manche Unternehmen versuchen, sich diese Eigenschaft zunutze zu machen, indem sie spielerische Elemente in die Arbeit einbauen – etwa Punktesysteme oder Ranglisten. Kritiker sehen darin jedoch einen Widerspruch: Wenn das Spiel einem betrieblichen Ziel untergeordnet werde, verliere es gerade seine Freiwilligkeit und damit seinen eigentlichen Charakter.

Erwachsene, die spielen, stoßen in ihrem Umfeld nicht selten auf Unverständnis. Wer in seiner Freizeit Rollenspiele betreibt oder mit Begeisterung Lego baut, muss sich mitunter den Vorwurf gefallen lassen, nicht erwachsen geworden zu sein. Die Spieleindustrie verzeichnet dennoch seit Jahren wachsende Umsätze gerade bei erwachsener Kundschaft, und Spieleabende erfreuen sich in vielen Städten großer Beliebtheit.

Vielleicht, so vermuten manche Soziologen, ist das Bedürfnis nach Spiel gerade in einer Arbeitswelt gewachsen, die von Effizienz und Messbarkeit geprägt ist. Das Spiel bietet einen Raum, in dem nichts gemessen werden muss – und gerade darin liegt sein Wert.""",
  [("Bei Erwachsenen gilt Spielen häufig als …",["nebensächliche Beschäftigung nach getaner Arbeit.","wichtiger Teil der Persönlichkeitsentwicklung.","Mittel gegen Stress im Beruf."],"Pasatiempo cuando se han hecho las obligaciones."),
   ("Stuart Brown vertritt die Ansicht, dass Erwachsene, die nie spielen, …",["an Anpassungsfähigkeit verlieren.","beruflich erfolgreicher sind.","weniger unter Stress leiden."],"Pierden flexibilidad ante lo nuevo."),
   ("Zu den häufig genannten Merkmalen des Spiels gehört, dass …",["es keinem äußeren Zweck dient.","es feste Regeln hat.","es in der Regel in Gruppen stattfindet."],"Por sí mismo, no por un fin externo."),
   ("Der „Schutzraum“ des Spiels ermöglicht es, …",["Neues ohne ernsthafte Folgen auszuprobieren.","Konflikte mit anderen zu vermeiden.","Leistung genau zu messen."],"Fallar sin consecuencias."),
   ("Kritiker meinen, dass spielerische Elemente in Unternehmen …",["dem Wesen des Spiels widersprechen.","die Produktivität deutlich steigern.","bei Mitarbeitern unbeliebt sind."],"Pierde la voluntariedad."),
   ("Erwachsene, die spielen, …",["werden manchmal als unreif angesehen.","sind eine kleine, schrumpfende Gruppe.","werden von der Industrie kaum beachtet."],"Reproche de no haber madurado; ventas crecientes."),
   ("Manche Soziologen erklären das wachsende Bedürfnis nach Spiel mit …",["einer Arbeitswelt, in der alles gemessen wird.","mehr Freizeit als früher.","dem wachsenden Einfluss der Werbung auf Erwachsene."],"Eficiencia y medición.")]),
 T3("Mut zur Lücke",
  """Wer etwas lernt, möchte meist alles wissen. (16) ___ Doch in vielen Situationen ist dieser Anspruch weder realistisch noch sinnvoll.

Die Menge an verfügbarem Wissen wächst schneller, als ein Mensch es je aufnehmen könnte. (17) ___ Wer dennoch versucht, alles zu lesen, verliert sich leicht in Details.

Lernforscher raten deshalb, Schwerpunkte zu setzen. (18) ___ Erst wenn diese sitzen, lohnt es sich, Einzelheiten zu vertiefen.

Auch in Prüfungen kann der bewusste Verzicht klug sein. (19) ___ Wer dagegen versucht, jeden Randaspekt abzudecken, lernt oft nichts richtig.

Im Beruf gilt Ähnliches. (20) ___ Entscheidend ist, zu wissen, wo man nachschlagen und wen man fragen kann.

Mut zur Lücke bedeutet allerdings nicht Oberflächlichkeit. (21) ___ Es geht vielmehr darum, Prioritäten bewusst zu setzen.

Manchen Menschen fällt dies besonders schwer. (22) ___ Für sie fühlt sich jede Lücke wie ein persönliches Versagen an.

Dabei kann gerade das Eingeständnis von Nichtwissen eine Stärke sein. (23) ___""",
  [("Jede offene Frage erscheint dann wie ein Makel.","Desarrolla la exigencia; luego «Doch»."),
   ("Selbst Fachleute überblicken heute oft nur einen kleinen Ausschnitt ihres Gebiets.","Desarrolla la explosión del saber; «dennoch»."),
   ("Zunächst sollten die grundlegenden Zusammenhänge verstanden werden.","«diese» = las bases; luego los detalles."),
   ("Wer die zentralen Themen gründlich beherrscht, schneidet meist besser ab.","Contraste con «dagegen»."),
   ("Niemand kann alle Vorschriften und Verfahren im Kopf haben.","Concreta el trabajo; luego saber dónde mirar."),
   ("Wer Wichtiges weglässt, weil er keine Lust hat, handelt fahrlässig.","Delimita el concepto; «vielmehr»."),
   ("Vor allem Perfektionisten neigen dazu, sich mit Halbwissen nicht abfinden zu können.","«Für sie»."),
   ("Wer zugibt, etwas nicht zu wissen, wirkt oft glaubwürdiger als jemand, der immer eine Antwort parat hat.","Cierre: la fuerza de admitirlo.")],
  ["Prüfungen sollten grundsätzlich abgeschafft werden.",
   "Das Internet hat das Lernen überflüssig gemacht."],20316),
 ("Die Zukunft des Bargelds",
  [("Dr. Frank Weber, Bankenvolkswirt","Der Anteil der Barzahlungen sinkt seit Jahren, die Pandemie hat diese Entwicklung noch beschleunigt. Für Händler ist Bargeld inzwischen teurer als viele Kartenzahlungen, weil es gezählt, transportiert und gesichert werden muss. Ich gehe davon aus, dass Bargeld langfristig zu einem Nischenzahlungsmittel wird."),
   ("Marianne Koch, Seniorenverband","Viele ältere Menschen kommen mit Apps und Karten nicht zurecht oder misstrauen ihnen. Wenn Geschäfte kein Bargeld mehr annehmen, werden sie vom Alltag ausgeschlossen. Wir fordern deshalb ein Recht darauf, überall bar bezahlen zu können."),
   ("Prof. Dr. Jonas Lehmann, Datenschutzexperte","Mit jeder elektronischen Zahlung entsteht eine Datenspur. Wer bar bezahlt, hinterlässt keine. In einer Gesellschaft ohne Bargeld ließe sich detailliert nachvollziehen, wer wann was gekauft hat. Das ist ein Freiheitsverlust, der in der Debatte oft unterschätzt wird.")],
  ("Barzahlungen werden immer seltener.","a"),
  [("Die Abschaffung des Bargelds würde bestimmte Gruppen benachteiligen.","b","Koch: los mayores quedarían excluidos."),
   ("Bargeld schützt die Privatsphäre.","c","Lehmann: no deja rastro."),
   ("Für den Handel verursacht Bargeld hohe Kosten.","a","Weber: contar, transportar, asegurar."),
   ("Kryptowährungen werden das Bargeld ersetzen.","0","Nadie las menciona."),
   ("Die Annahme von Bargeld sollte gesetzlich vorgeschrieben werden.","b","Koch: derecho a pagar en efectivo en todas partes."),
   ("Die Gefahren der Überwachung werden zu wenig beachtet.","c","Lehmann: se subestima."),
   ("Banken sollten keine Gebühren für Kartenzahlungen verlangen.","0","Nadie lo pide.")])),
]
