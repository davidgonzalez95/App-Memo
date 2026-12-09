# Goethe B1 · Lesen · prácticas por Teil (20 por Teil), contenido propio distinto de los Modellsätze.
# Teil 1 blog (6 × R/F), Teil 2 un artículo (3 × a/b/c, se barajan), Teil 3 siete situaciones y diez anuncios (una = 0),
# Teil 4 siete opiniones (Ja/Nein), Teil 5 normas (4 × a/b/c, se barajan).
from pbase import *
K1="Lesen Sie den Text und die Aufgaben 1 bis 6. Wählen Sie: Sind die Aussagen Richtig oder Falsch?"
K2="Lesen Sie den Text aus der Presse und die Aufgaben 7 bis 9. Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c."
K3="Lesen Sie die Situationen 13 bis 19 und die Anzeigen a bis j. Welche Anzeige passt zu welcher Situation? Sie können jede Anzeige nur einmal verwenden. Für eine Situation gibt es keine passende Anzeige. Wählen Sie hier 0."
K4="Lesen Sie die Texte 20 bis 26. Wählen Sie: Ist die Person %s?"
K5="Lesen Sie die Aufgaben 27 bis 30 und den Text dazu. %s Wählen Sie bei jeder Aufgabe die richtige Lösung a, b oder c."
def T1(k,txt,items): assert len(items)==6; return P("goethe","B1","lesen",1,k,12,L.teil("Teil 1",K1,[L.rf(p,v,e) for p,v,e in items],texto=txt.strip()))
def T2(k,tit,txt,items): assert len(items)==3; return P("goethe","B1","lesen",2,k,10,L.teil("Teil 2",K2,[L.baraja(p,o,0,e,k*1000+i) for i,(p,o,e) in enumerate(items)],texto=tit+"\n\n"+txt.strip()))
def T3(k,ads,items):
    assert len(ads)==10 and len(items)==7 and sum(1 for _,c,_ in items if c=="0")==1
    l3=list("abcdefghij")+["0"]
    return P("goethe","B1","lesen",3,k,12,L.teil("Teil 3",K3,[L.it(p,l3,l3.index(c),e) for p,c,e in items],texto="\n\n".join("%s  %s"%(l,t) for l,t in zip("abcdefghij",ads))))
def T4(k,intro,frage,ops):
    assert len(ops)==7
    txt=intro+"".join("\n\n%d · %s\n%s"%(20+i,nm,tx) for i,(nm,tx,v,e) in enumerate(ops))
    return P("goethe","B1","lesen",4,k,12,L.teil("Teil 4",K4%frage,[L.it(nm.split(",")[0],["Ja","Nein"],0 if v else 1,e) for nm,tx,v,e in ops],texto=txt))
def T5(k,tit,txt,ctx,items): assert len(items)==4; return P("goethe","B1","lesen",5,k,10,L.teil("Teil 5",K5%ctx,[L.baraja(p,o,0,e,k*1000+50+i) for i,(p,o,e) in enumerate(items)],texto=tit+"\n\n"+txt.strip()))

PRACTICAS=[
T1(1,"""Hallo ihr Lieben,

viele von euch wissen, dass ich seit Jahren davon geträumt habe, einen eigenen Gemüsegarten zu haben. Da ich in einer Wohnung mitten in der Stadt wohne, schien das lange unmöglich. Doch im März habe ich endlich ein Stück Land in einem Gemeinschaftsgarten am Stadtrand bekommen – nach fast zwei Jahren auf der Warteliste!

Am Anfang war ich ziemlich naiv. Ich dachte, man steckt ein paar Samen in die Erde und wartet. Leider haben die Schnecken in der ersten Woche fast alle meine Salatpflanzen gefressen. Zum Glück hat mir meine Beetnachbarin Ingrid, die schon seit über zwanzig Jahren gärtnert, viele Tipps gegeben. Ohne sie hätte ich vermutlich schon im April aufgegeben.

Was mich am meisten überrascht hat: Der Garten ist nicht nur ein Ort für Gemüse, sondern auch für Begegnungen. Jeden Samstag kochen wir zusammen mit dem, was gerade reif ist, und jeder bringt etwas mit. So habe ich Leute kennengelernt, die ich sonst nie getroffen hätte – einen pensionierten Busfahrer, eine Studentin aus Ghana und eine Familie aus Syrien.

Natürlich kostet der Garten auch Zeit. Im Sommer muss ich fast jeden Abend gießen, weil es kaum regnet. Mein Freund findet, dass ich zu wenig Zeit für ihn habe. Deshalb habe ich ihm vorgeschlagen, einfach mitzukommen. Inzwischen hat er die Kartoffeln übernommen – und ist stolzer darauf als ich auf meine Tomaten!

Bis bald
Eure Hanna""",
 [("Hanna hat lange auf ihr Stück Land gewartet.",True,"Casi dos años en lista de espera."),
  ("Die ersten Salatpflanzen sind gut gewachsen.",False,"Los caracoles se los comieron."),
  ("Ingrid hat Hanna geholfen, nicht aufzugeben.",True,"Sin ella habría abandonado."),
  ("Im Garten hat Hanna Menschen aus verschiedenen Lebensbereichen kennengelernt.",True,"Conductor jubilado, estudiante, familia."),
  ("Im Sommer muss Hanna selten gießen.",False,"Casi cada noche."),
  ("Hannas Freund interessiert sich inzwischen auch für den Garten.",True,"Se ocupa de las patatas.")]),
T1(2,"""Liebe Leserinnen und Leser,

vor drei Monaten habe ich etwas gemacht, wovor ich lange Angst hatte: Ich habe meinen sicheren Job in einer Versicherung gekündigt, um als freiberufliche Fotografin zu arbeiten. Viele Freunde haben mich für verrückt gehalten. Meine Mutter hat eine ganze Woche nicht mit mir gesprochen.

Ehrlich gesagt waren die ersten Wochen schwieriger, als ich gedacht hatte. Ich hatte zwar ein paar Aufträge von Bekannten, aber die meisten wollten nur wenig bezahlen. Einmal habe ich eine ganze Hochzeit fotografiert und dafür nur 200 Euro bekommen. Inzwischen habe ich gelernt, nein zu sagen, wenn ein Angebot zu schlecht ist.

Was mir besonders geholfen hat, war ein Kurs für Selbstständige bei der Handelskammer. Dort habe ich gelernt, wie man Rechnungen schreibt, Steuern plant und sich im Internet präsentiert. Seitdem habe ich eine eigene Website und bekomme regelmäßig Anfragen – vor allem von kleinen Firmen, die Fotos für ihre Produkte brauchen.

Am meisten genieße ich die Freiheit. Ich kann selbst entscheiden, wann ich arbeite. Allerdings arbeite ich jetzt oft auch am Wochenende, weil Hochzeiten und Feste nun mal samstags stattfinden. Das hatte ich unterschätzt.

Und meine Mutter? Sie hat letzte Woche ihre Freundinnen gefragt, ob jemand eine Fotografin braucht. Ich glaube, sie ist inzwischen ein bisschen stolz auf mich.

Herzliche Grüße
Sonja""",
 [("Sonja hat ihre Arbeit bei der Versicherung selbst beendet.",True,"Ella renunció (gekündigt)."),
  ("Sonjas Mutter war sofort einverstanden.",False,"No le habló en una semana."),
  ("Am Anfang hat Sonja für manche Aufträge zu wenig Geld bekommen.",True,"200 € por una boda."),
  ("Im Kurs hat Sonja vor allem Fotografieren gelernt.",False,"Facturas, impuestos, presencia online."),
  ("Heute fragen vor allem Privatpersonen nach Fotos.",False,"Sobre todo pequeñas empresas."),
  ("Sonja arbeitet jetzt manchmal am Wochenende.",True,"Bodas en sábado.")]),
T1(3,"""Hallo zusammen,

heute möchte ich euch von meinem Experiment erzählen: Einen Monat lang habe ich versucht, keinen Plastikmüll zu produzieren. Die Idee kam mir, als ich bemerkt habe, dass unser gelber Sack jede Woche voller war als der normale Müll.

Der Einkauf war die größte Herausforderung. Im Supermarkt ist fast alles in Plastik verpackt, sogar Gurken! Deshalb bin ich auf den Wochenmarkt ausgewichen und habe meine eigenen Stoffbeutel mitgenommen. Für Nudeln, Reis und Nüsse habe ich einen sogenannten Unverpackt-Laden entdeckt, wo man alles in mitgebrachte Gläser füllt. Das war allerdings etwas teurer als im Supermarkt.

Schwierig wurde es bei Kosmetik. Mein Shampoo gibt es nur in Plastikflaschen. Nach einigem Suchen habe ich ein festes Shampoo gefunden, das wie Seife aussieht. Meine Haare mussten sich erst daran gewöhnen, aber jetzt bin ich sehr zufrieden.

Ganz ohne Plastik habe ich es nicht geschafft. Als meine Tochter krank war, brauchte ich Medikamente – und die gibt es natürlich nicht ohne Verpackung. Auch beim Geburtstag meines Sohnes gab es Luftballons. Das war mir aber egal.

Mein Fazit: Der gelbe Sack war am Ende des Monats nur zu einem Viertel voll. Ich werde nicht alles beibehalten, aber Markt und Stoffbeutel bleiben auf jeden Fall.

Bis bald
Eure Melanie""",
 [("Melanie hatte die Idee, weil sie viel Plastikmüll bemerkt hat.",True,"La bolsa amarilla siempre llena."),
  ("Im Supermarkt hat sie leicht Produkte ohne Verpackung gefunden.",False,"Casi todo en plástico."),
  ("Im Unverpackt-Laden war es billiger als im Supermarkt.",False,"Algo más caro."),
  ("Mit dem festen Shampoo war sie von Anfang an zufrieden.",False,"El pelo tuvo que acostumbrarse."),
  ("In manchen Situationen hat sie Plastik akzeptiert.",True,"Medicinas y globos."),
  ("Melanie möchte einige Gewohnheiten behalten.",True,"Mercado y bolsas de tela.")]),
T1(4,"""Liebe Freunde,

ich bin gerade von meinem ersten Freiwilligeneinsatz zurück: Drei Wochen habe ich auf einem Bauernhof in Norwegen gearbeitet. Für Arbeit habe ich kein Geld bekommen, dafür aber Essen und ein Bett. Das Ganze habe ich über eine Internetseite organisiert, auf der Bauernhöfe Helfer suchen.

Die Familie, bei der ich gewohnt habe, hatte 40 Schafe, ein paar Hühner und einen riesigen Gemüsegarten. Mein Tag begann um sechs Uhr mit dem Füttern der Tiere. Danach habe ich meistens im Garten gearbeitet oder Zäune repariert. Am Anfang taten mir abends alle Muskeln weh – ich arbeite ja normalerweise im Büro!

Was ich nicht erwartet hatte: Die Familie hat mich behandelt, als wäre ich ein Familienmitglied. Abends haben wir zusammen gekocht, und die Kinder haben mir ein paar Wörter Norwegisch beigebracht. Englisch sprachen alle sehr gut, deshalb gab es keine Probleme mit der Kommunikation.

An meinen freien Tagen bin ich in den Bergen gewandert. Die Landschaft ist unglaublich, auch wenn es fast jeden Tag geregnet hat.

Würde ich es wieder machen? Auf jeden Fall! Nächstes Jahr möchte ich auf einen Weinbauernhof in Italien. Meine Kollegin möchte sogar mitkommen.

Viele Grüße
Tobias""",
 [("Tobias hat für seine Arbeit auf dem Hof Geld bekommen.",False,"Solo comida y cama."),
  ("Den Aufenthalt hat er über das Internet gefunden.",True,"Una web de granjas."),
  ("Die körperliche Arbeit war für ihn am Anfang anstrengend.",True,"Le dolían los músculos."),
  ("Mit der Familie hatte er Probleme bei der Verständigung.",False,"Todos hablaban bien inglés."),
  ("Das Wetter in Norwegen war meistens schön.",False,"Llovía casi a diario."),
  ("Tobias plant einen ähnlichen Aufenthalt in Italien.",True,"Viñedo en Italia.")]),
T1(5,"""Hallo liebe Community,

seit einem halben Jahr bin ich in Rente, und viele haben mich gefragt: Wird dir nicht langweilig? Die ehrliche Antwort: In den ersten Wochen schon. Nach 42 Jahren im Beruf wusste ich plötzlich nicht mehr, was ich mit meinen Tagen anfangen sollte. Ich habe viel ferngesehen und bin oft erst mittags aufgestanden.

Dann hat mir meine Tochter einen Flyer von der Stadtbibliothek gegeben. Dort suchte man ältere Menschen, die Kindern mit Migrationshintergrund beim Lesen helfen. Ich war zuerst skeptisch, weil ich keine Lehrerin bin. Aber man braucht keine Ausbildung, nur Geduld und Freude am Lesen.

Jetzt gehe ich zweimal pro Woche in eine Grundschule und lese mit drei Kindern. Mein Lieblingsschüler ist der achtjährige Amir. Als ich ihn kennengelernt habe, konnte er kaum einen Satz lesen. Letzte Woche hat er mir stolz eine ganze Geschichte vorgelesen. Ich hätte fast geweint.

Außerdem habe ich mit Yoga angefangen – in einem Kurs speziell für Senioren. Am Anfang kam ich kaum mit den Händen bis zu den Knien, aber es wird jeden Monat besser.

Mein Rat an alle neuen Rentner: Wartet nicht, bis euch die Decke auf den Kopf fällt. Sucht euch eine Aufgabe!

Eure Gisela""",
 [("Gisela hatte nach dem Ende ihrer Arbeit zuerst wenig zu tun.",True,"Se aburría al principio."),
  ("Die Idee mit der Bibliothek kam von ihrer Tochter.",True,"Le dio el folleto."),
  ("Für die Arbeit mit den Kindern braucht man eine pädagogische Ausbildung.",False,"No hace falta."),
  ("Gisela arbeitet jeden Tag in der Schule.",False,"Dos veces por semana."),
  ("Amir kann heute besser lesen als am Anfang.",True,"Leyó una historia entera."),
  ("Beim Yoga hat Gisela keine Fortschritte gemacht.",False,"Mejora cada mes.")]),
T1(6,"""Hallo zusammen,

heute ein etwas persönlicherer Beitrag: Vor einem Jahr bin ich mit meinem Mann und unseren zwei Kindern von München aufs Land gezogen, in ein kleines Dorf im Allgäu. Viele Freunde haben gesagt, das halten wir keine sechs Monate durch.

Der wichtigste Grund war die Miete. Für unsere Dreizimmerwohnung in München haben wir fast die Hälfte unseres Einkommens bezahlt. Hier haben wir für das gleiche Geld ein ganzes Haus mit Garten gefunden. Mein Mann kann zum Glück meistens von zu Hause arbeiten. Ich fahre zweimal pro Woche in die Stadt ins Büro – das dauert mit dem Zug leider fast zwei Stunden.

Die Kinder waren am Anfang traurig, weil sie ihre Freunde vermisst haben. Inzwischen sind sie im Fußballverein und in der Feuerwehrjugend und haben mehr Freunde als vorher. Was ihnen fehlt, ist das Kino – das nächste ist 30 Kilometer entfernt.

Für mich war die größte Umstellung das Einkaufen. Im Dorf gibt es nur einen kleinen Laden, der um 18 Uhr schließt. Ich muss jetzt viel besser planen. Dafür kenne ich nach einem Jahr mehr Nachbarn als nach zehn Jahren in München.

Bereuen wir die Entscheidung? Nein. Aber ich würde jedem raten, es vorher einmal für ein paar Wochen auszuprobieren.

Eure Julia""",
 [("Die Familie ist vor allem wegen der hohen Miete umgezogen.",True,"El principal motivo."),
  ("Julias Mann muss jeden Tag ins Büro fahren.",False,"Trabaja casi siempre desde casa."),
  ("Julias Weg ins Büro ist lang.",True,"Casi dos horas en tren."),
  ("Die Kinder haben auf dem Land weniger Freunde.",False,"Más que antes."),
  ("Im Dorf kann man bis spät abends einkaufen.",False,"Cierra a las 18 h."),
  ("Julia empfiehlt, so einen Umzug vorher zu testen.",True,"Probar unas semanas.")]),
T1(7,"""Liebe Leser,

wie einige von euch wissen, habe ich vor zwei Jahren mit dem Rauchen aufgehört. Heute möchte ich erzählen, wie ich es geschafft habe – denn es war mein fünfter Versuch.

Bei den ersten vier Versuchen habe ich es immer allein probiert. Meistens habe ich nach zwei, drei Wochen wieder angefangen, oft auf Partys oder wenn ich Stress im Job hatte. Beim fünften Mal habe ich etwas anders gemacht: Ich habe an einem Kurs meiner Krankenkasse teilgenommen. Wir waren zehn Leute und haben uns acht Wochen lang einmal pro Woche getroffen.

Das Wichtigste, was ich dort gelernt habe: Man muss wissen, in welchen Situationen man rauchen möchte, und für diese Situationen eine Alternative haben. Bei mir war das zum Beispiel der Kaffee nach dem Mittagessen. Statt zu rauchen, bin ich ab sofort eine Runde um den Block gegangen.

Die ersten Wochen waren hart. Ich war nervös und habe viel mehr gegessen als sonst – fünf Kilo habe ich zugenommen. Inzwischen habe ich sie durch Joggen aber wieder verloren.

Und das Geld! Ich habe ausgerechnet, dass ich in zwei Jahren fast 4000 Euro gespart habe. Davon mache ich im Sommer eine Reise nach Kanada.

Bleibt stark!
Euer Markus""",
 [("Markus hat beim ersten Versuch aufgehört zu rauchen.",False,"Fue el quinto intento."),
  ("Bei den früheren Versuchen hat er keine Hilfe gehabt.",True,"Siempre solo."),
  ("Der Kurs dauerte acht Wochen.",True,"Una vez por semana, ocho semanas."),
  ("Nach dem Mittagessen geht Markus jetzt spazieren.",True,"Una vuelta a la manzana."),
  ("In den ersten Wochen hat Markus abgenommen.",False,"Engordó cinco kilos."),
  ("Mit dem gesparten Geld kauft Markus ein Auto.",False,"Un viaje a Canadá.")]),
T1(8,"""Hallo ihr,

ich muss euch unbedingt von unserem Familienurlaub erzählen, denn er war ganz anders als geplant. Eigentlich wollten wir zwei Wochen an die Ostsee fahren. Doch drei Tage vor der Abfahrt rief die Vermieterin an: Im Ferienhaus gab es einen Wasserschaden, wir konnten nicht kommen.

Natürlich waren alle enttäuscht. Die Kinder haben geweint, und wir hatten schon Urlaub genommen. Ein neues Ferienhaus zu finden war mitten in der Hauptsaison unmöglich. Da hatte mein Mann eine verrückte Idee: Wir machen Urlaub zu Hause – aber richtig.

Wir haben jeden Tag so geplant, als wären wir Touristen in unserer eigenen Stadt. Wir haben eine Stadtführung gemacht, waren in Museen, in denen wir noch nie waren, und haben in Restaurants gegessen, an denen wir sonst nur vorbeigehen. An einem Tag haben wir sogar im Garten gezeltet.

Das Beste daran: Wir hatten keinen Stress mit langen Autofahrten oder Staus. Und weil wir kein Geld für die Unterkunft ausgeben mussten, konnten wir uns mehr Ausflüge leisten. Die Kinder fanden den Kletterpark am See am besten.

Die Vermieterin hat uns übrigens das ganze Geld zurückgezahlt und für nächstes Jahr einen Rabatt angeboten. Ob wir das annehmen? Vielleicht. Aber Urlaub zu Hause machen wir bestimmt wieder.

Eure Petra""",
 [("Der Urlaub an der Ostsee fiel wegen eines Schadens im Haus aus.",True,"Daños por agua."),
  ("Die Familie hat schnell ein anderes Ferienhaus gefunden.",False,"Era imposible."),
  ("Die Idee mit dem Urlaub zu Hause hatte Petras Mann.",True,"Lo dice."),
  ("Die Familie hat in der eigenen Stadt Neues entdeckt.",True,"Museos y restaurantes nuevos."),
  ("Die Ausflüge waren teurer, als eine Unterkunft gekostet hätte.",False,"Pudieron permitirse más excursiones porque ahorraron."),
  ("Petra weiß noch nicht, ob sie das Angebot der Vermieterin annimmt.",True,"«Vielleicht».")]),
T1(9,"""Liebe Community,

viele haben gefragt, wie es mit meinem Hund Bruno weitergeht, den ich im Winter aus dem Tierheim geholt habe. Hier also ein kleines Update.

Bruno ist ein Mischling, etwa vier Jahre alt, und hatte offensichtlich keine einfache Vergangenheit. In den ersten Wochen hatte er Angst vor fast allem: vor Männern, vor Fahrrädern und vor allem vor lauten Geräuschen. Wenn ein Lastwagen vorbeifuhr, versteckte er sich zitternd unter dem Tisch.

Auf Empfehlung des Tierheims habe ich eine Hundetrainerin engagiert. Sie hat mir erklärt, dass ich Bruno nicht zwingen darf, sondern ihm Zeit geben muss. Wir haben in kleinen Schritten geübt: zuerst ruhige Wege im Park, dann belebtere Straßen. Jedes Mal, wenn er ruhig blieb, gab es eine Belohnung.

Nach vier Monaten kann ich sagen: Bruno ist ein anderer Hund. Er spielt mit anderen Hunden und lässt sich sogar von meinem Nachbarn streicheln. Nur bei Gewitter versteckt er sich immer noch – aber das tun ja auch viele Menschen.

Die Trainerin war nicht billig, das gebe ich zu. Insgesamt habe ich fast 600 Euro bezahlt. Aber es hat sich gelohnt.

Wer überlegt, einen Hund aus dem Tierheim zu holen: Habt Geduld! Es lohnt sich.

Eure Laura""",
 [("Bruno ist ein junger Welpe.",False,"Unos cuatro años."),
  ("Am Anfang hatte Bruno vor vielen Dingen Angst.",True,"Hombres, bicis, ruidos."),
  ("Die Trainerin hat empfohlen, Bruno zu zwingen.",False,"Darle tiempo, no forzarlo."),
  ("Laura und Bruno haben zuerst an ruhigen Orten geübt.",True,"Caminos tranquilos primero."),
  ("Heute hat Bruno überhaupt keine Angst mehr.",False,"Con tormenta todavía se esconde."),
  ("Laura findet, dass das Geld für die Trainerin gut investiert war.",True,"«es hat sich gelohnt».")]),
T1(10,"""Hallo zusammen,

ich war letzte Woche zum ersten Mal Blutspenden und möchte euch davon erzählen, weil ich vorher so viele Fragen hatte.

Ehrlich gesagt hatte ich ziemlich Angst vor der Nadel. Eine Kollegin, die regelmäßig spendet, hat mich überredet, mitzukommen. Sie meinte, dass im Sommer immer zu wenig Blut da ist, weil viele Spender im Urlaub sind.

Zuerst musste ich einen Fragebogen über meine Gesundheit ausfüllen. Dann hat eine Ärztin meinen Blutdruck gemessen und mit mir über meine Antworten gesprochen. Weil ich vor drei Monaten in Asien war, gab es eine kurze Diskussion – aber das Land war kein Risikogebiet, deshalb durfte ich spenden.

Die Spende selbst dauerte nur ungefähr zehn Minuten. Der Stich war viel weniger schlimm, als ich gedacht hatte. Danach musste ich mich noch eine Viertelstunde ausruhen und bekam einen Imbiss: belegte Brötchen und Saft. Mir war ein bisschen schwindelig, aber nach dem Essen ging es mir sofort besser.

Was mich beeindruckt hat: Mit einer Spende kann man bis zu drei kranken Menschen helfen. Männer dürfen übrigens sechsmal im Jahr spenden, Frauen nur viermal.

Ich habe schon meinen nächsten Termin. Und diesmal nehme ich meinen Bruder mit.

Euer Kai""",
 [("Kai hatte vor dem Blutspenden keine Angst.",False,"Le daba miedo la aguja."),
  ("Laut der Kollegin fehlt im Sommer oft Blut.",True,"Muchos donantes de vacaciones."),
  ("Wegen seiner Reise durfte Kai nicht spenden.",False,"Sí pudo: no era zona de riesgo."),
  ("Die Spende selbst dauerte nicht lange.",True,"Unos diez minutos."),
  ("Nach der Spende ging es Kai sofort sehr gut.",False,"Algo mareado; mejoró tras comer."),
  ("Frauen dürfen seltener spenden als Männer.",True,"Cuatro frente a seis.")]),
]
PRACTICAS+=[
T1(11,"""Hallo ihr Lieben,

endlich habe ich es getan: Ich habe einen Tanzkurs angefangen – mit 45 Jahren und zwei linken Füßen, wie meine Frau immer sagt. Eigentlich war der Kurs ihr Geburtstagsgeschenk an mich. Ich war, ehrlich gesagt, nicht begeistert.

Die erste Stunde war eine Katastrophe. Ich bin meiner Frau dreimal auf die Füße getreten und habe die Schritte ständig verwechselt. Die anderen Paare waren alle jünger und schienen viel schneller zu lernen. Am liebsten wäre ich nach einer halben Stunde nach Hause gegangen.

Doch die Tanzlehrerin war sehr geduldig. Sie hat mir erklärt, dass Männer beim Tanzen führen müssen und deshalb am Anfang oft mehr Probleme haben. Nach der dritten Stunde hat es plötzlich „klick“ gemacht. Seitdem macht es mir richtig Spaß.

Wir üben jetzt sogar zu Hause im Wohnzimmer, wenn die Kinder im Bett sind. Mein Sohn hat uns einmal dabei erwischt und sich kaputtgelacht. Inzwischen möchte er auch einen Kurs machen – allerdings Hip-Hop.

Im Dezember gibt die Tanzschule einen Ball. Meine Frau hat schon ein Kleid gekauft, und ich brauche einen neuen Anzug. Ich hätte nie gedacht, dass ich mich einmal darauf freuen würde.

Euer Stefan""",
 [("Stefan wollte selbst einen Tanzkurs machen.",False,"Fue regalo de su mujer y no le entusiasmaba."),
  ("In der ersten Stunde hatte er große Schwierigkeiten.",True,"Una catástrofe."),
  ("Die anderen Teilnehmer waren älter als Stefan.",False,"Eran más jóvenes."),
  ("Laut der Lehrerin haben Männer am Anfang oft mehr Probleme.",True,"Porque llevan."),
  ("Stefans Sohn möchte denselben Tanzkurs machen.",False,"Quiere hip-hop."),
  ("Stefan freut sich auf den Ball.",True,"Nunca pensó que le haría ilusión.")]),
T1(12,"""Liebe Leserinnen,

heute geht es um ein Thema, das viele von uns kennen: Wie viel Zeit verbringen unsere Kinder am Bildschirm? Bei uns war es irgendwann zu viel. Mein Sohn (12) saß nach der Schule stundenlang vor dem Computer, meine Tochter (9) schaute ständig Videos auf dem Tablet.

Verbote haben nicht funktioniert – es gab nur Streit. Deshalb haben wir uns als Familie zusammengesetzt und gemeinsam Regeln aufgestellt. Wichtig war mir, dass auch für uns Eltern Regeln gelten. Denn ehrlich gesagt schaue ich selbst zu oft aufs Handy.

Unsere Regeln: Unter der Woche maximal eine Stunde Bildschirm am Tag, am Wochenende zwei. Beim Essen liegen alle Handys in einer Kiste im Flur. Und ab 20 Uhr gibt es keine Bildschirme mehr im Kinderzimmer.

Am Anfang haben die Kinder protestiert. Aber nach ein paar Wochen haben sie neue Hobbys gefunden. Mein Sohn hat wieder angefangen, Gitarre zu spielen, und meine Tochter baut stundenlang mit Lego. Wir spielen jetzt auch öfter zusammen Brettspiele.

Natürlich klappt nicht alles perfekt. Wenn die Kinder krank sind, machen wir Ausnahmen. Und mein Mann vergisst die Handykiste regelmäßig. Aber insgesamt ist die Stimmung zu Hause viel besser.

Eure Sabine""",
 [("Verbote haben bei Sabines Familie das Problem gelöst.",False,"Solo hubo peleas."),
  ("Die Regeln gelten auch für die Eltern.",True,"Lo quería ella."),
  ("Am Wochenende dürfen die Kinder länger am Bildschirm sein.",True,"Dos horas."),
  ("Während des Essens haben alle ihr Handy dabei.",False,"En una caja en el pasillo."),
  ("Die Kinder haben sich neue Beschäftigungen gesucht.",True,"Guitarra y Lego."),
  ("Sabines Mann hält sich immer an die Regeln.",False,"Se olvida a menudo.")]),
T1(13,"""Hallo zusammen,

ich bin gerade aus Japan zurück, wo ich zwei Wochen bei meiner Brieffreundin Yuki gewohnt habe. Wir schreiben uns seit der Schulzeit, also seit fast fünfzehn Jahren, aber gesehen hatten wir uns noch nie.

Ich war ziemlich nervös vor dem Treffen. Was, wenn wir uns nicht verstehen? Doch schon am Flughafen haben wir uns umarmt, als würden wir uns ewig kennen. Yuki wohnt mit ihrem Mann in einer kleinen Wohnung in Osaka. Ich habe auf einer Matte auf dem Boden geschlafen – am Anfang ungewohnt, aber nach zwei Nächten hatte ich mich daran gewöhnt.

Am meisten beeindruckt hat mich die Höflichkeit der Menschen. Als ich im Zug meinen Schirm vergessen hatte, hat ihn ein Mitarbeiter mir zwei Stationen später gebracht. Das kann ich mir in Deutschland kaum vorstellen.

Schwieriger war das Essen. Ich esse nicht gern Fisch, und in Japan ist Fisch fast überall dabei. Yuki hat aber extra für mich vegetarisch gekocht. Am liebsten mochte ich die Nudelsuppen.

Die Sprache war natürlich ein Problem. Außer „Danke“ und „Guten Tag“ kann ich kein Japanisch. Zum Glück spricht Yuki sehr gut Deutsch, weil sie in Tokio Germanistik studiert hat.

Im nächsten Sommer kommt sie zu mir nach Hamburg. Ich freue mich schon!

Eure Anne""",
 [("Anne und Yuki kennen sich seit ihrer Schulzeit persönlich.",False,"Se escribían, pero nunca se habían visto."),
  ("Vor dem Treffen war Anne unsicher.",True,"Estaba nerviosa."),
  ("Das Schlafen auf dem Boden war für Anne lange ein Problem.",False,"Se acostumbró en dos noches."),
  ("Anne hat ihren Schirm zurückbekommen.",True,"Se lo llevó un empleado."),
  ("Anne hat in Japan viel Fisch gegessen.",False,"No le gusta; Yuki cocinó vegetariano."),
  ("Yuki kann gut Deutsch.",True,"Estudió germanística.")]),
T1(14,"""Liebe Freunde,

vor einem Jahr habe ich beschlossen, mein altes Auto zu verkaufen und mir stattdessen ein Lastenrad anzuschaffen. Ich wohne mit meinen zwei kleinen Kindern in Köln, und die meisten Wege sind kürzer als fünf Kilometer.

Das Lastenrad war nicht billig: Mit Elektromotor hat es fast 5000 Euro gekostet. Allerdings hat die Stadt einen Teil bezahlt, weil es ein Förderprogramm gibt. Und das Geld für Versicherung, Benzin und Reparaturen des Autos spare ich jetzt.

Jeden Morgen bringe ich die Kinder mit dem Rad in die Kita und fahre dann weiter zur Arbeit. Die Kinder lieben es! Sie sitzen vorne in der Kiste, und wenn es regnet, gibt es ein Dach aus Plastik. Nur bei Schnee und Glatteis nehmen wir die Straßenbahn.

Der Einkauf funktioniert erstaunlich gut. In die Kiste passen bis zu 80 Kilo, also auch Getränkekisten. Nur für große Möbel oder Ausflüge aufs Land leihe ich mir ab und zu ein Auto über Carsharing.

Was mich stört: In vielen Straßen gibt es keine richtigen Radwege, und Autofahrer überholen oft viel zu knapp. Deshalb engagiere ich mich jetzt in einer Initiative für bessere Radwege.

Fazit: Ich vermisse mein Auto kein bisschen.

Eure Nina""",
 [("Nina hat sich ein Lastenrad gekauft, weil ihre Wege meistens kurz sind.",True,"Menos de cinco km."),
  ("Die Stadt hat einen Teil des Preises übernommen.",True,"Programa de ayudas."),
  ("Bei Regen fährt Nina mit der Straßenbahn.",False,"Hay un techo; tranvía solo con nieve o hielo."),
  ("Für Möbel benutzt sie manchmal ein Auto.",True,"Carsharing."),
  ("Nina findet die Radwege in Köln sehr gut.",False,"Faltan carriles."),
  ("Nina möchte wieder ein Auto kaufen.",False,"No lo echa de menos.")]),
T1(15,"""Hallo zusammen,

heute erzähle ich euch von meiner Erfahrung mit einem Sprachtandem. Ich lerne seit zwei Jahren Spanisch, aber beim Sprechen war ich immer sehr unsicher. In meinem Kurs an der Volkshochschule hatten wir zu wenig Zeit zum Reden.

Über eine Internetseite habe ich Lucía gefunden. Sie kommt aus Madrid, studiert in Frankfurt und möchte ihr Deutsch verbessern. Wir treffen uns einmal pro Woche in einem Café: Eine Stunde sprechen wir Deutsch, eine Stunde Spanisch.

Am Anfang war es etwas seltsam, mit einer fremden Person zu sprechen. Aber Lucía ist sehr offen, und wir haben schnell gemerkt, dass wir ähnliche Interessen haben – vor allem Filme und Kochen. Inzwischen kochen wir manchmal zusammen bei mir zu Hause, und sie erklärt mir dabei spanische Wörter.

Was ich gelernt habe: Fehler sind nicht schlimm. Lucía korrigiert mich nur, wenn ich darum bitte oder wenn sie etwas nicht versteht. Sonst würden wir uns nur unterbrechen.

Mein Spanisch hat sich in drei Monaten mehr verbessert als im ganzen letzten Jahr. Im Herbst will ich Lucía in Madrid besuchen, wenn sie in den Semesterferien bei ihrer Familie ist.

Und das Beste: Es kostet nichts außer einem Kaffee!

Euer Daniel""",
 [("Daniel hatte im Kurs genug Gelegenheit zum Sprechen.",False,"Poco tiempo para hablar."),
  ("Lucía lernt in Frankfurt.",True,"Estudia allí."),
  ("In jedem Treffen sprechen sie beide Sprachen.",True,"Una hora cada idioma."),
  ("Lucía verbessert jeden Fehler sofort.",False,"Solo si se lo pide o no entiende."),
  ("Daniel hat im Tandem schneller gelernt als im Kurs.",True,"Más en tres meses que en un año."),
  ("Für das Tandem muss Daniel bezahlen.",False,"Solo un café.")]),
T1(16,"""Liebe Leserinnen und Leser,

seit drei Monaten arbeite ich nur noch vier Tage pro Woche. Mein Arbeitgeber, eine kleine Softwarefirma, hat das als Test für alle Mitarbeiter eingeführt – bei gleichem Gehalt.

Natürlich war ich zuerst begeistert. Ein langes Wochenende jede Woche! Aber ich hatte auch Sorgen: Wie soll ich meine Arbeit in vier Tagen schaffen? Tatsächlich musste ich meine Arbeit besser organisieren. Wir haben weniger Besprechungen, und die, die bleiben, dauern höchstens 30 Minuten. Außerdem schalte ich jetzt morgens zwei Stunden mein E-Mail-Programm aus, um konzentriert zu arbeiten.

Mein freier Tag ist der Freitag. Am Anfang habe ich ihn mit Hausarbeit verbracht. Inzwischen nutze ich ihn für Dinge, für die ich früher nie Zeit hatte: Ich habe einen Töpferkurs angefangen und besuche öfter meine Eltern, die zwei Stunden entfernt wohnen.

Nicht alle Kollegen sind glücklich. Im Kundenservice ist es schwierig, weil Kunden auch freitags anrufen. Dort arbeiten die Kollegen deshalb in zwei Gruppen mit unterschiedlichen freien Tagen.

Ende des Jahres entscheidet die Firma, ob die Vier-Tage-Woche bleibt. Ich hoffe es sehr – zurück zu fünf Tagen kann ich mir nicht mehr vorstellen.

Herzliche Grüße
Thomas""",
 [("Thomas verdient jetzt weniger Geld.",False,"Mismo sueldo."),
  ("Thomas hatte am Anfang auch Bedenken.",True,"¿Cómo hacerlo en cuatro días?"),
  ("Die Besprechungen sind jetzt kürzer.",True,"Máximo 30 minutos."),
  ("An seinem freien Tag macht Thomas inzwischen nur Hausarbeit.",False,"Eso al principio; ahora cerámica y visitas."),
  ("Im Kundenservice haben nicht alle am selben Tag frei.",True,"Dos grupos."),
  ("Es ist schon sicher, dass die Vier-Tage-Woche bleibt.",False,"Se decide a final de año.")]),
T1(17,"""Hallo zusammen,

letzten Monat habe ich etwas erlebt, das mich bis heute beschäftigt: Ich habe mein Portemonnaie in der S-Bahn verloren. Darin waren mein Ausweis, meine Bankkarte, 80 Euro und – das Schlimmste – ein Foto meiner verstorbenen Großmutter.

Ich habe sofort die Bankkarte sperren lassen und bin zum Fundbüro gegangen. Dort hat man mir wenig Hoffnung gemacht. „Mit Bargeld kommt selten etwas zurück“, hat die Frau gesagt. Ich habe trotzdem eine Verlustanzeige ausgefüllt und einen neuen Ausweis beantragt.

Eine Woche später klingelte es an meiner Tür. Ein junger Mann stand dort, vielleicht 17 Jahre alt, mit meinem Portemonnaie in der Hand. Er hatte die Adresse auf meinem Ausweis gefunden und war extra mit dem Fahrrad quer durch die Stadt gefahren. Alles war noch da, sogar das Geld.

Ich wollte ihm 50 Euro Finderlohn geben, aber er hat abgelehnt. „Meine Mutter hätte mich umgebracht, wenn ich das Geld genommen hätte“, hat er gelacht. Schließlich hat er wenigstens ein Stück Kuchen gegessen.

Den neuen Ausweis musste ich trotzdem bezahlen, weil der alte schon als verloren gemeldet war. Aber das war mir egal. Ich hatte mein Foto zurück – und den Glauben an die Menschen.

Eure Renate""",
 [("Am wichtigsten war Renate ein Foto im Portemonnaie.",True,"«das Schlimmste»."),
  ("Im Fundbüro war man optimistisch.",False,"Le dieron poca esperanza."),
  ("Der junge Mann hat das Portemonnaie zur Polizei gebracht.",False,"Fue a su casa."),
  ("Das Geld fehlte.",False,"Estaba todo."),
  ("Der junge Mann wollte kein Geld annehmen.",True,"Rechazó la recompensa."),
  ("Renate musste den neuen Ausweis bezahlen.",True,"El antiguo constaba como perdido.")]),
T1(18,"""Liebe Community,

seit Januar bin ich Mitglied in einem Laufverein, und im Oktober bin ich meinen ersten Halbmarathon gelaufen – 21 Kilometer! Vor einem Jahr konnte ich nicht einmal zwei Kilometer ohne Pause laufen.

Angefangen hat alles mit einer Wette. Mein Kollege meinte, ich würde es niemals schaffen, weil ich so ungern Sport mache. Das hat mich so geärgert, dass ich mich noch am selben Abend im Verein angemeldet habe.

Das Training war am Anfang sehr hart. Der Trainer hat einen Plan gemacht: abwechselnd eine Minute laufen und zwei Minuten gehen. Jede Woche wurden die Laufphasen länger. Nach drei Monaten konnte ich 30 Minuten am Stück laufen.

Am meisten geholfen hat mir die Gruppe. Wenn es geregnet hat oder ich müde war, wäre ich allein bestimmt zu Hause geblieben. Aber ich wusste: Die anderen warten auf mich.

Am Tag des Rennens war ich furchtbar aufgeregt und konnte kaum etwas frühstücken. Nach 15 Kilometern taten mir die Beine weh, aber die Zuschauer am Straßenrand haben mich angefeuert. Ich brauchte zwei Stunden und zwanzig Minuten – nicht schnell, aber ich war im Ziel!

Und die Wette? Mein Kollege musste mich zum Essen einladen. Nächstes Jahr will er mitlaufen.

Euer Felix""",
 [("Felix war schon vor einem Jahr ein guter Läufer.",False,"No corría ni 2 km."),
  ("Eine Wette war der Grund für den Vereinsbeitritt.",True,"Su compañero le retó."),
  ("Am Anfang ist Felix nur gelaufen, ohne Pausen.",False,"Alternaba correr y caminar."),
  ("Die Gruppe hat Felix motiviert.",True,"Le esperaban."),
  ("Vor dem Rennen hat Felix viel gefrühstückt.",False,"Casi nada."),
  ("Felix' Kollege möchte nächstes Jahr auch laufen.",True,"Quiere correr.")]),
T1(19,"""Hallo zusammen,

meine Wohnung ist 38 Quadratmeter groß, und lange hatte ich das Gefühl, darin zu ersticken. Überall standen Kisten, die Schränke waren voll, und trotzdem fand ich nie, was ich suchte. Im Frühling habe ich beschlossen: Jetzt wird ausgemistet!

Ich bin nach einer einfachen Methode vorgegangen: Jeden Tag ein Bereich, zum Beispiel eine Schublade oder ein Regal. Bei jedem Gegenstand habe ich mich gefragt: Habe ich das im letzten Jahr benutzt? Wenn nicht, kam es weg.

Am schwierigsten war es bei Büchern und Kleidung. Viele Sachen hatten einen persönlichen Wert, zum Beispiel ein Pullover, den meine Oma gestrickt hat. Den habe ich natürlich behalten. Aber die zwanzig T-Shirts, die ich nie anziehe, habe ich in die Kleiderspende gebracht.

Verkauft habe ich vor allem Elektrogeräte und Möbel – insgesamt für fast 700 Euro im Internet. Davon habe ich mir ein neues, kleineres Sofa gekauft, das viel besser in die Wohnung passt.

Das Ergebnis: Meine Wohnung wirkt doppelt so groß. Ich putze schneller und fühle mich viel ruhiger. Mein neues Motto: Für jedes neue Teil, das ins Haus kommt, muss ein altes gehen.

Eure Miriam""",
 [("Miriam fühlte sich in ihrer Wohnung eingeengt.",True,"Se sentía ahogada."),
  ("Sie hat an einem Tag die ganze Wohnung aufgeräumt.",False,"Un área cada día."),
  ("Alle persönlichen Dinge hat sie weggegeben.",False,"Se quedó el jersey de la abuela."),
  ("Kleidung hat sie verschenkt.",True,"A la donación de ropa."),
  ("Mit dem Geld vom Verkauf hat sie ein Möbelstück gekauft.",True,"Un sofá más pequeño."),
  ("Miriam kauft jetzt gar nichts Neues mehr.",False,"Por cada cosa nueva, una fuera.")]),
T1(20,"""Liebe Leserinnen und Leser,

vor kurzem bin ich 30 geworden, und zu meinem Geburtstag habe ich mir etwas Besonderes geschenkt: einen Fallschirmsprung. Ich habe furchtbare Höhenangst, und genau deshalb wollte ich es machen.

Der Tag begann mit einer Schulung von etwa einer Stunde. Wir haben gelernt, wie man sich beim Sprung hält und wie man landet. Ich bin nicht allein gesprungen, sondern mit einem erfahrenen Springer, der hinter mir befestigt war – einem sogenannten Tandemsprung.

Im Flugzeug war ich so nervös, dass meine Hände zitterten. Als die Tür aufging und ich nach unten sah, wollte ich nur noch zurück. Aber da war es schon zu spät: Mein Tandempartner hat gezählt, und wir sind gesprungen.

Die ersten Sekunden waren unbeschreiblich – laut, windig und unglaublich schnell. Erst als sich der Fallschirm geöffnet hatte, konnte ich die Aussicht genießen. Man sieht die Felder, Dörfer und sogar die Alpen in der Ferne.

Die Landung war weicher, als ich gedacht hatte. Danach war ich den ganzen Tag wie im Rausch. Ein Video vom Sprung habe ich auch gekauft, auch wenn es mit 90 Euro ziemlich teuer war.

Ob meine Höhenangst jetzt weg ist? Leider nein. Auf einer Leiter bekomme ich immer noch weiche Knie.

Eure Carla""",
 [("Carla wollte den Sprung machen, obwohl sie Höhenangst hat.",True,"Precisamente por eso."),
  ("Vor dem Sprung gab es eine kurze Vorbereitung.",True,"Una hora de formación."),
  ("Carla ist allein gesprungen.",False,"Salto en tándem."),
  ("Im Flugzeug war Carla ganz ruhig.",False,"Le temblaban las manos."),
  ("Das Video war billig.",False,"90 euros, caro."),
  ("Seit dem Sprung hat Carla keine Höhenangst mehr.",False,"Sigue teniéndola.")]),
]
