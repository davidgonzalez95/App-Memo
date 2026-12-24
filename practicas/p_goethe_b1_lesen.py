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

# Teil 2: un artículo, 3 preguntas (la correcta es la primera; se baraja).
PRACTICAS+=[
T2(1,"Mehr Ruhe im Klassenzimmer","""Seit Beginn des Schuljahres tragen die Schülerinnen und Schüler der Gesamtschule Nordstadt während der Stillarbeit Kopfhörer – allerdings ohne Musik. Die sogenannten Lärmschutz-Kopfhörer sollen helfen, sich besser zu konzentrieren. Die Idee stammt von einer Lehrerin, die beobachtet hatte, dass besonders Kinder mit Konzentrationsproblemen unter dem ständigen Geräuschpegel leiden.

Zunächst wurden die Kopfhörer nur in zwei Klassen getestet. Die Ergebnisse waren so positiv, dass der Förderverein der Schule jetzt für alle fünften und sechsten Klassen Kopfhörer gekauft hat. Die Kinder dürfen selbst entscheiden, ob sie sie benutzen.

Nicht alle Eltern sind überzeugt. Einige befürchten, dass sich ihre Kinder isolieren und weniger miteinander sprechen. Die Schulleitung betont jedoch, dass die Kopfhörer nur in Phasen eingesetzt werden, in denen ohnehin jeder allein arbeitet. Bei Gruppenarbeit bleiben sie im Schrank.

Ein Experte der Universität begrüßt das Projekt grundsätzlich, warnt aber davor, es als Lösung für alle Probleme zu sehen. „Wichtiger wäre es, die Klassen zu verkleinern“, sagt er.""",
 [("Die Kopfhörer sollen …",["den Schülern beim Konzentrieren helfen.","den Schülern Musik vorspielen.","nur im Sportunterricht benutzt werden."],"Sin música, para concentrarse."),
  ("Die Kopfhörer für die fünften und sechsten Klassen …",["hat der Förderverein bezahlt.","müssen die Eltern kaufen.","hat die Stadt den Schülern geschenkt."],"Los compró la asociación."),
  ("Der Experte meint, dass …",["kleinere Klassen wichtiger wären.","die Kopfhörer allen Problemen helfen.","man das Projekt beenden sollte."],"Reducir el tamaño de las clases.")]),
T2(2,"Leihen statt kaufen: Die Bibliothek der Dinge","""In der Stadtbibliothek von Marburg kann man seit einem Jahr nicht nur Bücher ausleihen, sondern auch Nähmaschinen, Bohrmaschinen, Zelte und sogar Musikinstrumente. Die sogenannte „Bibliothek der Dinge“ umfasst inzwischen mehr als 200 Gegenstände.

Die Idee dahinter: Viele Geräte werden nur selten gebraucht. Eine Bohrmaschine etwa wird im Durchschnitt nur wenige Minuten im Jahr benutzt. Warum sollte also jeder Haushalt eine eigene besitzen? Das Angebot soll Geld sparen und gleichzeitig die Umwelt schonen.

Die Ausleihe funktioniert wie bei Büchern: Mit dem Bibliotheksausweis kann man die Dinge für zwei Wochen mitnehmen. Für teure Geräte wie Beamer oder Kameras muss man allerdings eine Kaution hinterlegen.

Besonders gefragt sind laut Bibliotheksleiterin Petra Schuster Gartengeräte im Frühling und Raclette-Geräte vor Silvester. Viele der Gegenstände wurden von Bürgern gespendet. Kaputte Sachen werden einmal im Monat von Freiwilligen eines Repair-Cafés repariert.

Wegen des großen Erfolgs plant die Bibliothek nun, das Angebot zu erweitern – allerdings fehlt es an Platz.""",
 [("Die „Bibliothek der Dinge“ möchte …",["dass Menschen weniger Geräte kaufen müssen.","alte Bücher verkaufen.","neue Geräte für die Hersteller testen und verkaufen."],"Ahorrar y cuidar el medio ambiente."),
  ("Für teure Geräte …",["muss man Geld als Sicherheit hinterlegen.","braucht man keinen Ausweis.","gibt es nur eine sehr kurze Leihfrist von zwei Tagen."],"Fianza (Kaution)."),
  ("Viele Gegenstände …",["stammen von Bürgern.","hat die Bibliothek neu gekauft.","sind kaputt."],"Fueron donados.")]),
T2(3,"Ein Dorf kämpft um seinen Bahnhof","""Seit über hundert Jahren hält der Zug in Kleinwalden. Doch nach den Plänen der Bahngesellschaft soll damit im nächsten Jahr Schluss sein. Zu wenige Fahrgäste, heißt es zur Begründung. Tatsächlich steigen täglich im Durchschnitt nur etwa 60 Menschen ein und aus.

Die Bewohner wollen das nicht akzeptieren. Innerhalb von zwei Wochen haben sie über 2000 Unterschriften gesammelt – mehr, als das Dorf Einwohner hat, denn auch Menschen aus den Nachbarorten haben unterschrieben. Viele Schüler und Pendler sind auf die Verbindung angewiesen, weil der Bus nur dreimal am Tag fährt.

Bürgermeister Klaus Arendt hat inzwischen einen Vorschlag gemacht: Die Gemeinde will das alte Bahnhofsgebäude renovieren und dort ein Café mit Fahrradverleih eröffnen. So soll der Bahnhof für Touristen attraktiver werden, die in der Region wandern oder Rad fahren.

Die Bahngesellschaft hat angekündigt, die Entscheidung noch einmal zu prüfen. Eine Antwort wird im Herbst erwartet.""",
 [("Die Bahngesellschaft möchte den Halt schließen, weil …",["ihn zu wenige Menschen nutzen.","das Gebäude zu alt ist.","die Strecke repariert werden muss."],"Pocos pasajeros."),
  ("Die Unterschriften kamen …",["auch aus anderen Orten.","nur von Schülern.","nur aus dem Dorf Kleinwalden."],"Más firmas que habitantes."),
  ("Der Bürgermeister möchte …",["den Bahnhof für Touristen interessanter machen.","einen neuen Bus einrichten.","den Bahnhof verkaufen."],"Café y alquiler de bicis.")]),
T2(4,"Wenn der Chef zum Kollegen wird","""Immer mehr Unternehmen in Deutschland verzichten auf klassische Hierarchien. Statt eines Chefs, der alles entscheidet, organisieren sich die Mitarbeiter in Teams selbst. Ein Beispiel ist eine Softwarefirma in Leipzig mit 80 Beschäftigten: Dort gibt es keine Abteilungsleiter mehr. Wichtige Entscheidungen, etwa über neue Projekte oder sogar über Gehälter, werden gemeinsam getroffen.

Die Mitarbeiter sind überwiegend zufrieden. Sie schätzen es, mitbestimmen zu können und mehr Verantwortung zu tragen. Allerdings berichten einige auch, dass Entscheidungen manchmal sehr lange dauern, weil alle mitdiskutieren wollen.

Arbeitspsychologin Dr. Sandra Lenz sieht in dem Modell Chancen, aber auch Risiken. „Nicht jeder Mensch möchte ständig Verantwortung übernehmen“, sagt sie. „Manche fühlen sich ohne klare Anweisungen unsicher.“ Außerdem funktioniere das Modell eher in kleinen Firmen als in großen Konzernen.

Wichtig sei vor allem, dass die Regeln klar sind: Wer darf was entscheiden, und was passiert, wenn man sich nicht einigt?""",
 [("In der Firma in Leipzig …",["entscheiden die Mitarbeiter gemeinsam.","gibt es mehr Chefs als früher.","bestimmt der Chef die Gehälter."],"Decisiones conjuntas."),
  ("Ein Nachteil des Modells ist, dass …",["Entscheidungen lange dauern können.","die Mitarbeiter weniger verdienen.","es keine Teams mehr gibt."],"Todos quieren discutir."),
  ("Dr. Lenz meint, dass …",["nicht alle gern Verantwortung tragen.","das Modell in großen Firmen besser funktioniert.","Regeln nicht wichtig sind."],"Lo dice expresamente.")]),
T2(5,"Kinder an den Herd","""Was essen Kinder eigentlich gern? Wer meint, nur Pommes und Pizza, sollte einmal die Kochschule „Kleine Köche“ in Dresden besuchen. Dort lernen Kinder zwischen sechs und zwölf Jahren, gesunde Gerichte selbst zuzubereiten – und sie essen sie mit Begeisterung.

Gründerin Lisa Möller ist Ernährungsberaterin. „Kinder probieren viel eher etwas Neues, wenn sie es selbst gekocht haben“, erklärt sie. In ihren Kursen schneiden die Kinder Gemüse, kneten Teig und lernen, wie man Gewürze verwendet. Scharfe Messer sind erlaubt, allerdings erst nach einer Einführung.

Die Kurse finden nachmittags und in den Ferien statt. Für Familien mit wenig Geld gibt es vergünstigte Plätze, die von einer Stiftung finanziert werden.

Viele Eltern berichten, dass ihre Kinder auch zu Hause mehr helfen wollen. Eine Mutter erzählt, dass ihr Sohn seit dem Kurs jeden Sonntag das Frühstück vorbereitet. Möller plant nun, auch Kurse für Eltern und Kinder gemeinsam anzubieten.""",
 [("Laut Frau Möller probieren Kinder Neues eher, wenn …",["sie es selbst zubereitet haben.","es süß ist.","es ihre Eltern jeden Tag zu Hause kochen."],"Lo dice."),
  ("Scharfe Messer dürfen die Kinder …",["nach einer Erklärung benutzen.","gar nicht benutzen.","nur zu Hause benutzen."],"Tras una introducción."),
  ("Frau Möller möchte in Zukunft …",["gemeinsame Kurse für Familien anbieten.","nur noch Kurse in den Sommerferien machen.","die Preise erhöhen."],"Padres e hijos juntos.")]),
T2(6,"Zu Fuß über die Alpen","""Immer mehr Menschen entdecken das Weitwandern für sich: Statt einzelner Tagestouren laufen sie mehrere Tage oder sogar Wochen am Stück. Besonders beliebt ist die Alpenüberquerung von Oberstdorf nach Meran, für die man etwa sechs Tage braucht.

Die Bergsportverbände beobachten diesen Trend mit gemischten Gefühlen. Einerseits freut man sich, dass mehr Menschen die Natur genießen. Andererseits sind die Hütten auf den beliebten Routen im Sommer oft komplett ausgebucht. Wer spontan kommt, findet häufig keinen Schlafplatz.

Zudem unterschätzen viele Wanderer die Anforderungen. „Manche kommen in Turnschuhen und ohne Regenjacke“, berichtet ein Hüttenwirt. Die Zahl der Rettungseinsätze ist in den letzten Jahren deutlich gestiegen.

Die Verbände raten deshalb, sich gut vorzubereiten: Kondition aufbauen, die Hütten früh reservieren und das Wetter im Blick behalten. Außerdem empfehlen sie, die Tour lieber im September als im Juli oder August zu machen. Dann ist es ruhiger und die Temperaturen sind angenehmer.""",
 [("Die Bergsportverbände finden den Trend …",["teils positiv, teils problematisch.","nur positiv.","völlig falsch."],"Sentimientos encontrados."),
  ("Ein Problem ist, dass …",["manche Wanderer schlecht ausgerüstet sind.","es in den Bergen zu wenige Wanderwege gibt.","die Hütten zu teuer sind."],"Zapatillas y sin chubasquero."),
  ("Die Verbände empfehlen …",["im September zu wandern.","ohne Reservierung zu kommen.","nur im Juli zu wandern."],"Más tranquilo."),]),
T2(7,"Neues Leben für alte Handys","""In deutschen Schubladen liegen nach Schätzungen über 200 Millionen alte Handys. Viele davon funktionieren noch. Ein Start-up aus Köln will das ändern: Es kauft gebrauchte Smartphones an, repariert sie und verkauft sie mit einem Jahr Garantie weiter.

Die Preise liegen meist 30 bis 50 Prozent unter denen neuer Geräte. Besonders junge Leute und Familien nutzen das Angebot. „Für Kinder reicht oft ein älteres Modell“, sagt Gründer Malte Brenner.

Geräte, die nicht mehr repariert werden können, werden fachgerecht recycelt. Denn in Handys stecken wertvolle Metalle wie Gold und Kupfer, die wiederverwendet werden können.

Das Unternehmen hat inzwischen 40 Mitarbeiter, darunter viele Menschen, die vorher lange arbeitslos waren. Sie werden im Betrieb zu Technikern ausgebildet.

Eine Herausforderung bleibt der Datenschutz. Viele Menschen haben Angst, dass ihre persönlichen Daten auf dem alten Handy gelesen werden. Das Unternehmen garantiert deshalb, alle Daten vollständig zu löschen, und gibt dafür ein Zertifikat.""",
 [("Das Start-up …",["verkauft reparierte Handys weiter.","produziert eigene neue Handys.","verschenkt alte Handys."],"Compra, repara y revende."),
  ("Handys, die man nicht mehr reparieren kann, …",["werden recycelt.","landen im Müll.","werden zurückgeschickt."],"Reciclaje."),
  ("Viele Menschen sorgen sich um …",["ihre persönlichen Daten.","die Garantie.","den Preis."],"Protección de datos.")]),
T2(8,"Senioren gehen online","""Fast jeder dritte Mensch über 70 nutzt in Deutschland kein Internet. Das hat Folgen: Termine beim Amt, Bankgeschäfte oder Zugtickets lassen sich immer häufiger nur noch online erledigen. Wer nicht digital ist, wird schnell abgehängt.

In Augsburg gibt es deshalb seit zwei Jahren sogenannte „Digital-Paten“. Das sind Freiwillige, meist selbst im Rentenalter, die anderen Senioren zu Hause helfen. Sie richten Tablets ein, erklären Videoanrufe und zeigen, wie man sicher im Internet einkauft.

„Ältere Menschen lernen lieber von Gleichaltrigen“, sagt Projektleiterin Ute Wagner. „Da trauen sie sich eher, Fragen zu stellen, die ihnen peinlich sind.“

Das Angebot ist kostenlos. Finanziert wird es von der Stadt und einer örtlichen Bank. Inzwischen gibt es 50 Paten, aber die Warteliste ist lang.

Besonders wichtig ist den Organisatoren das Thema Sicherheit. Immer wieder versuchen Betrüger, älteren Menschen im Internet Geld abzunehmen. Deshalb gibt es jeden Monat einen Vortrag zu diesem Thema in der Stadtbücherei.""",
 [("Viele ältere Menschen haben Nachteile, weil …",["vieles nur noch online geht.","sie kein Telefon haben.","die Ämter geschlossen sind."],"Trámites online."),
  ("Die Digital-Paten sind …",["meist selbst ältere Menschen.","Studenten von der Universität.","Bankmitarbeiter."],"Jubilados en su mayoría."),
  ("Jeden Monat gibt es …",["einen Vortrag über Betrug im Internet.","einen Kurs für alle neuen Digital-Paten.","ein Fest in der Bücherei."],"Sobre estafas.")]),
T2(9,"Ein Museum zum Anfassen","""„Bitte nicht berühren“ – dieses Schild sucht man im neuen Technikmuseum in Bremen vergeblich. Hier sollen die Besucher alles ausprobieren: Sie können an einem alten Flugzeug-Cockpit sitzen, Roboter steuern oder eine Brücke aus Holzklötzen bauen.

Das Konzept richtet sich vor allem an Familien und Schulklassen. „Kinder lernen am besten, wenn sie selbst etwas tun“, erklärt Museumsdirektor Jan Holt. Für jede Station gibt es Erklärungen in vier Sprachen und für Kinder in besonders einfacher Sprache.

Seit der Eröffnung im März kamen bereits 80.000 Besucher – doppelt so viele wie erwartet. Am Wochenende bilden sich lange Schlangen vor dem Eingang. Das Museum empfiehlt deshalb, Tickets vorab im Internet zu kaufen.

Kritik gibt es vor allem an den Preisen: Eine Familienkarte kostet 38 Euro. Das Museum verweist darauf, dass Schulklassen kostenlos kommen dürfen. Außerdem ist der Eintritt am ersten Mittwoch im Monat für alle frei.""",
 [("Im Museum dürfen die Besucher …",["die Ausstellungsstücke benutzen.","nichts anfassen.","nur fotografieren."],"Todo se puede tocar."),
  ("Seit März …",["kamen mehr Besucher als geplant.","ist das Museum fast leer.","gibt es keine Führungen mehr für Schulklassen."],"El doble de lo esperado."),
  ("Schulklassen …",["zahlen keinen Eintritt.","müssen 38 Euro zahlen.","dürfen nur mittwochs kommen."],"Gratis.")]),
T2(10,"Hitze in der Stadt","""Die Sommer in Deutschland werden heißer. Besonders in den Städten steigen die Temperaturen stark, weil Beton und Asphalt die Wärme speichern. In Frankfurt wurden im vergangenen Juli an mehreren Tagen über 38 Grad gemessen.

Die Stadt reagiert mit verschiedenen Maßnahmen. Auf Spielplätzen werden Sonnensegel aufgehängt, und in der Innenstadt sollen 500 neue Bäume gepflanzt werden. Außerdem gibt es eine Karte im Internet, auf der kühle Orte wie Kirchen, Bibliotheken und Parks eingezeichnet sind.

Besonders gefährdet sind ältere Menschen, die allein leben. Ein Pilotprojekt setzt deshalb auf Nachbarschaftshilfe: Freiwillige rufen an heißen Tagen bei Senioren an und fragen, ob sie genug trinken und ob sie etwas brauchen.

Experten fordern noch mehr. „Wir müssen die Städte grundsätzlich anders planen“, sagt eine Stadtplanerin. „Mehr Grünflächen, helle Dächer und Wasser in der Stadt.“ Das koste viel Geld, aber nichts zu tun, werde langfristig teurer.""",
 [("In Städten ist es besonders heiß, weil …",["Beton und Asphalt Wärme speichern.","es weniger Wind gibt.","die Sonne dort viel stärker scheint."],"Almacenan calor."),
  ("Die Karte im Internet zeigt …",["Orte, an denen es kühl ist.","die Temperatur jeder Straße.","neue Bäume."],"Lugares frescos."),
  ("Die Stadtplanerin meint, dass …",["Nichtstun auf Dauer mehr kostet.","die Maßnahmen bis heute völlig ausreichen.","Bäume nicht helfen."],"Lo dice.")]),
]
PRACTICAS+=[
T2(11,"Weniger Fleisch in der Kantine","""Die Kantine eines großen Versicherungsunternehmens in Hannover hat ihr Angebot umgestellt: An drei Tagen pro Woche gibt es nur noch vegetarische Gerichte. Fleisch und Fisch werden nur noch montags und donnerstags angeboten.

Die Entscheidung hat zunächst für Aufregung gesorgt. Einige Mitarbeiter beschwerten sich, sie wollten selbst bestimmen, was sie essen. Die Firmenleitung betont jedoch, dass niemand gezwungen werde: Wer an den vegetarischen Tagen Fleisch essen möchte, könne sich etwas mitbringen.

Nach einem halben Jahr fällt die Bilanz überraschend positiv aus. Die Zahl der Essen ist kaum gesunken, und in einer Umfrage gaben zwei Drittel der Mitarbeiter an, mit dem neuen Angebot zufrieden zu sein. Viele loben die größere Auswahl an Gemüsegerichten.

Hintergrund der Umstellung sind Klimaschutz und Gesundheit. Die Kantine spart nach eigenen Angaben jährlich mehrere Tonnen CO2. Außerdem sind die Gerichte im Durchschnitt 50 Cent günstiger geworden, weil Gemüse billiger ist als Fleisch.""",
 [("An drei Tagen pro Woche …",["gibt es kein Fleisch in der Kantine.","ist die Kantine geschlossen.","gibt es nur Fisch."],"Solo vegetariano."),
  ("Mitarbeiter, die Fleisch essen möchten, …",["können eigenes Essen mitbringen.","müssen mehr bezahlen.","dürfen nicht in die Kantine."],"Lo dice la dirección."),
  ("Nach sechs Monaten …",["sind die meisten Mitarbeiter zufrieden.","essen viel weniger Leute in der Kantine.","gibt es wieder jeden Tag Fleisch."],"Dos tercios contentos.")]),
T2(12,"Die Rückkehr der Wölfe","""Vor über hundert Jahren galt der Wolf in Deutschland als ausgerottet. Heute leben wieder mehr als 1000 Tiere im Land, vor allem im Osten und Norden. Für Naturschützer ist das ein großer Erfolg.

Viele Schäfer sehen das anders. Immer wieder werden Schafe von Wölfen gerissen. Zwar bezahlt der Staat Entschädigungen und unterstützt den Bau von Elektrozäunen. Doch die Schäfer klagen über viel Bürokratie und zusätzliche Arbeit.

Auch manche Dorfbewohner haben Angst, besonders wenn Wölfe in der Nähe von Häusern gesehen werden. Experten beruhigen jedoch: Wölfe sind normalerweise scheu und meiden Menschen. Angriffe auf Menschen hat es in Deutschland seit der Rückkehr der Tiere nicht gegeben.

Wichtig sei, Wölfe nicht zu füttern, damit sie sich nicht an Menschen gewöhnen. Wer einem Wolf begegnet, sollte stehen bleiben, laut sprechen und langsam zurückgehen – auf keinen Fall weglaufen.""",
 [("Für Naturschützer ist die Rückkehr der Wölfe …",["positiv.","gefährlich.","unwichtig."],"Un gran éxito."),
  ("Die Schäfer kritisieren vor allem …",["den Aufwand mit Formularen und Zäunen.","dass es keine Hilfe vom Staat gibt.","die Naturschützer."],"Burocracia y trabajo extra."),
  ("Wenn man einen Wolf sieht, soll man …",["nicht weglaufen.","ihn füttern.","schnell wegrennen."],"Quedarse y retroceder despacio.")]),
T2(13,"Wohnen auf kleinstem Raum","""Zwölf Quadratmeter, darin Bett, Küche, Bad und Schreibtisch: So sieht das Leben in einem sogenannten Mikroapartment aus. In vielen Großstädten werden solche Wohnungen immer beliebter, vor allem bei Studenten und Berufsanfängern.

Der Grund liegt auf der Hand: Normale Wohnungen sind in Städten wie München oder Frankfurt für viele kaum noch bezahlbar. Ein Mikroapartment ist zwar pro Quadratmeter oft teurer, insgesamt aber günstiger als eine größere Wohnung. Meist sind die Apartments möbliert, und Internet und Strom sind in der Miete enthalten.

Viele Gebäude bieten zusätzlich Gemeinschaftsräume an: eine große Küche, einen Fitnessraum oder eine Dachterrasse. So soll niemand vereinsamen.

Kritiker sehen den Trend skeptisch. Sie bemängeln, dass Investoren vor allem an hohen Gewinnen interessiert seien. Familien profitierten davon gar nicht, denn für sie werde weiterhin zu wenig gebaut. Ein Mieterverband fordert deshalb, dass Städte beim Bau neuer Wohnungen stärker auf eine Mischung achten.""",
 [("Mikroapartments sind beliebt, weil …",["sie insgesamt weniger kosten.","sie besonders groß sind.","sie auf dem Land liegen."],"Más baratos en total."),
  ("In der Miete ist oft … enthalten.",["Internet","ein Auto","ein Parkplatz"],"Internet y luz."),
  ("Kritiker meinen, dass …",["für Familien zu wenig gebaut wird.","Mikroapartments zu billig sind.","es zu viele Gemeinschaftsräume gibt."],"Lo dicen.")]),
T2(14,"Freiwilliges Jahr nach der Schule","""Rund 100.000 junge Menschen machen in Deutschland jedes Jahr nach der Schule einen Freiwilligendienst. Sie arbeiten zwölf Monate in Krankenhäusern, Kindergärten, Altenheimen oder Umweltprojekten. Dafür bekommen sie ein kleines Taschengeld und sind sozialversichert.

Für viele ist das Jahr eine Chance, sich beruflich zu orientieren. „Ich wusste nach dem Abitur nicht, was ich studieren soll“, erzählt die 19-jährige Lea, die in einer Behindertenwerkstatt arbeitet. „Jetzt weiß ich: Ich will Sozialarbeit studieren.“

Doch nicht alle können sich ein Freiwilligenjahr leisten. Das Taschengeld beträgt höchstens etwa 600 Euro im Monat – für junge Menschen, die nicht mehr bei den Eltern wohnen, oft zu wenig. Verbände fordern deshalb eine bessere Bezahlung.

Auch die Einrichtungen profitieren. Sie loben das Engagement der Freiwilligen, betonen aber, dass diese keine ausgebildeten Fachkräfte ersetzen können und sollen.""",
 [("Die Freiwilligen bekommen …",["ein Taschengeld.","ein volles Gehalt.","kein Geld."],"Pequeña asignación."),
  ("Lea hat durch das Jahr …",["ihren Berufswunsch gefunden.","ihr Studium beendet.","einen festen Job bekommen."],"Quiere estudiar trabajo social."),
  ("Die Einrichtungen sagen, dass Freiwillige …",["keine Fachkräfte ersetzen sollen.","besser als Fachkräfte arbeiten.","zu teuer sind."],"Lo subrayan.")]),
T2(15,"Wenn das Handy das Portemonnaie ersetzt","""Bargeld verliert in Deutschland an Bedeutung. Noch vor zehn Jahren wurde der Großteil aller Einkäufe bar bezahlt, heute ist es weniger als die Hälfte. Immer mehr Menschen zahlen mit Karte oder mit dem Smartphone.

Vor allem jüngere Menschen schätzen das kontaktlose Bezahlen. Es geht schnell, und man braucht kein Kleingeld. Auch viele Geschäfte freuen sich, weil sie weniger Bargeld zählen und zur Bank bringen müssen.

Doch es gibt auch Bedenken. Datenschützer warnen, dass beim digitalen Bezahlen Informationen über das Kaufverhalten gesammelt werden können. Ältere Menschen fühlen sich oft unsicher mit der neuen Technik. Und was passiert, wenn das Netz ausfällt oder der Akku leer ist?

Eine Umfrage zeigt: Die Mehrheit der Deutschen möchte auch in Zukunft die Wahl haben. Verbraucherschützer fordern deshalb, dass Geschäfte weiterhin Bargeld annehmen müssen.""",
 [("Heute bezahlen die Deutschen …",["seltener bar als früher.","fast immer nur mit Bargeld.","nur mit dem Handy."],"Menos de la mitad en efectivo."),
  ("Geschäfte finden digitales Bezahlen gut, weil …",["sie weniger mit Bargeld arbeiten müssen.","es billiger für die Kunden ist.","sie mehr verkaufen."],"Menos dinero que contar."),
  ("Verbraucherschützer möchten, dass …",["man weiterhin bar bezahlen kann.","Bargeld abgeschafft wird.","nur noch mit Karte gezahlt wird."],"Que se siga aceptando.")]),
T2(16,"Ein Bauernhof mitten in der Stadt","""Kühe, Ziegen und Hühner – mitten in einem Wohngebiet von Stuttgart. Der Stadtbauernhof „Grünes Herz“ existiert seit über 30 Jahren und ist ein beliebtes Ziel für Familien und Schulklassen.

Kinder können hier lernen, woher Milch und Eier kommen, Tiere füttern und im Garten mithelfen. Viele Stadtkinder haben noch nie eine Kuh aus der Nähe gesehen. „Manche glauben, Milch wird in der Fabrik gemacht“, erzählt Leiterin Anna Berger lachend.

Der Hof wird von einem Verein betrieben und finanziert sich durch Spenden, Mitgliedsbeiträge und einen kleinen Hofladen. Dort gibt es Eier, Honig und Gemüse aus eigenem Anbau.

Doch die Zukunft des Hofes ist unsicher. Das Grundstück gehört der Stadt, die dort eigentlich Wohnungen bauen möchte. Eltern und Lehrer haben eine Petition gestartet, um den Hof zu retten. Bisher haben über 15.000 Menschen unterschrieben. Der Gemeinderat will im Dezember entscheiden.""",
 [("Auf dem Hof lernen Kinder, …",["woher Lebensmittel kommen.","wie man Fabriken baut.","wie man reitet."],"Leche y huevos."),
  ("Der Hof finanziert sich unter anderem durch …",["einen eigenen Laden.","die Stadt.","Eintrittsgeld."],"Tienda de la granja."),
  ("Die Zukunft des Hofes ist unsicher, weil …",["die Stadt dort Wohnungen bauen will.","es seit zwei Jahren zu wenige Besucher gibt.","die Tiere krank sind."],"Quiere construir viviendas.")]),
T2(17,"Lesen gegen Langeweile im Wartezimmer","""In vielen Arztpraxen liegen alte Zeitschriften, die niemand mehr lesen möchte. Eine Kinderärztin aus Münster hatte deshalb eine andere Idee: Sie hat in ihrem Wartezimmer ein Regal mit Kinderbüchern aufgestellt, die die Familien mit nach Hause nehmen dürfen.

Die Bücher stammen aus Spenden. Eltern bringen Bücher, die ihre Kinder nicht mehr lesen, und andere nehmen sie mit. „Das Regal ist nie leer“, freut sich die Ärztin. Besonders wichtig ist ihr, dass auch Bücher in anderen Sprachen dabei sind, zum Beispiel auf Türkisch, Arabisch und Russisch.

Hintergrund ist eine Studie, nach der in vielen Familien kaum vorgelesen wird. Dabei ist Vorlesen sehr wichtig für die Sprachentwicklung von Kindern. Die Ärztin gibt deshalb bei den Vorsorgeuntersuchungen auch Tipps zum Vorlesen.

Inzwischen haben mehrere Praxen in der Stadt die Idee übernommen. Eine Buchhandlung unterstützt das Projekt mit neuen Büchern.""",
 [("Im Wartezimmer können Familien …",["Bücher mitnehmen.","Zeitschriften kaufen.","nur vor Ort lesen."],"Se los pueden llevar."),
  ("Die Bücher …",["werden von Familien gespendet.","kauft die Ärztin.","sind nur auf Deutsch."],"Donaciones; también otros idiomas."),
  ("Die Ärztin möchte, dass Eltern …",["ihren Kindern mehr vorlesen.","weniger Bücher kaufen.","öfter in die Praxis kommen."],"Consejos sobre leer en voz alta.")]),
T2(18,"Nachtzüge kehren zurück","""Lange Zeit schien es, als hätten Nachtzüge keine Zukunft. Viele Verbindungen wurden eingestellt, weil Billigflüge günstiger waren. Doch jetzt erleben die Züge eine Renaissance: Neue Linien verbinden Deutschland mit Städten wie Wien, Paris, Amsterdam und Stockholm.

Viele Reisende wählen den Nachtzug aus Umweltgründen. Eine Zugfahrt verursacht deutlich weniger CO2 als ein Flug. Außerdem spart man eine Hotelnacht und kommt morgens ausgeschlafen mitten in der Stadt an – zumindest in der Theorie.

Denn nicht immer läuft alles glatt. Reisende beklagen sich über Verspätungen, alte Wagen und kaputte Klimaanlagen. Auch die Preise sind nicht immer niedrig: Für ein Bett im Schlafwagen zahlt man oft mehr als für einen Flug.

Die Bahnunternehmen versprechen Besserung. Bis 2028 sollen neue, modernere Züge eingesetzt werden. Experten fordern zudem, dass die Politik Zugreisen günstiger macht, etwa durch niedrigere Gebühren für die Nutzung der Schienen.""",
 [("Früher wurden viele Nachtzüge eingestellt, weil …",["Fliegen billiger war.","sie zu langsam waren.","niemand nachts reisen wollte."],"Vuelos baratos."),
  ("Viele Menschen nehmen den Nachtzug, weil …",["er umweltfreundlicher ist.","er fast immer pünktlich ankommt.","er sehr billig ist."],"Menos CO2."),
  ("Reisende kritisieren unter anderem …",["alte Wagen.","zu wenig Platz für Fahrräder.","das Essen."],"Vagones viejos.")]),
T2(19,"Sport im Büro","""Rückenschmerzen gehören zu den häufigsten Gründen, warum Arbeitnehmer krank zu Hause bleiben. Viele Unternehmen versuchen deshalb, ihre Mitarbeiter in Bewegung zu bringen.

Ein Logistikunternehmen in Nürnberg bietet seit einem Jahr eine „bewegte Pause“ an: Jeden Tag um 11 Uhr kommt eine Physiotherapeutin für 15 Minuten ins Büro und macht mit den Mitarbeitern einfache Übungen. Die Teilnahme ist freiwillig und zählt als Arbeitszeit.

Anfangs machten nur wenige mit, weil es ihnen peinlich war, vor den Kollegen Sport zu treiben. Inzwischen nehmen etwa 70 Prozent teil. Die Zahl der Krankheitstage wegen Rückenproblemen ist um ein Drittel gesunken.

Zusätzlich hat das Unternehmen höhenverstellbare Schreibtische angeschafft, an denen man auch im Stehen arbeiten kann. „Die beste Haltung ist immer die nächste“, sagt die Physiotherapeutin. Wichtig sei vor allem, nicht stundenlang in derselben Position zu bleiben.""",
 [("Die „bewegte Pause“ …",["gilt als Arbeitszeit.","müssen alle machen.","dauert eine Stunde."],"Voluntaria y cuenta como trabajo."),
  ("Am Anfang machten wenige mit, weil …",["es ihnen unangenehm war.","sie keine Zeit hatten.","sie Rückenschmerzen hatten."],"Les daba vergüenza."),
  ("Die Physiotherapeutin rät, …",["oft die Position zu wechseln.","den ganzen Tag im Stehen zu arbeiten.","nur zu sitzen."],"La mejor postura es la siguiente.")]),
T2(20,"Ein Festival ohne Müll","""Nach großen Musikfestivals sehen die Wiesen oft aus wie eine Müllhalde: Zelte, Flaschen, Plastikbecher. Ein Festival in Schleswig-Holstein will zeigen, dass es auch anders geht.

Die Veranstalter haben ein Pfandsystem eingeführt: Für jedes Zelt zahlen die Besucher zehn Euro Pfand, die sie zurückbekommen, wenn sie ihr Zelt wieder mitnehmen. Getränke gibt es nur in Mehrwegbechern, und an den Essensständen werden Teller und Besteck gespült statt weggeworfen.

Das Ergebnis kann sich sehen lassen: Die Müllmenge ist um 70 Prozent gesunken. Auch die Kosten für die Reinigung des Geländes sind deutlich niedriger.

Nicht alles funktioniert perfekt. Manche Besucher lassen ihr Zelt trotzdem zurück und verzichten lieber auf das Pfand. Die Zelte werden dann gesammelt und an Obdachlosenprojekte gespendet.

Die Organisatoren hoffen, dass andere Festivals dem Beispiel folgen. Mehrere Veranstalter haben bereits Interesse gezeigt.""",
 [("Das Pfand für die Zelte bekommt man zurück, wenn …",["man das Zelt wieder mitnimmt.","man das Zelt am Ende für andere spendet.","man früh abreist."],"Lo dice."),
  ("Teller und Besteck …",["werden gewaschen und wiederverwendet.","sind aus Papier.","bringen die Besucher mit."],"Se lavan."),
  ("Zurückgelassene Zelte …",["bekommen Projekte für Obdachlose.","werden noch auf dem Gelände verbrannt.","verkauft das Festival."],"Donadas.")]),
]

# Teil 3: diez anuncios a–j, siete situaciones (una sin anuncio = 0).
PRACTICAS+=[
T3(1,["Spanisch-Intensivkurs in Valencia: 2 Wochen, Unterkunft in Gastfamilie, Ausflüge am Wochenende. Unterricht am Vormittag, nachmittags lernen Sie Stadt und Strand kennen.","Italienisch für Fortgeschrittene: Literatur und Film, jeden Donnerstagabend, VHS Mitte. Sie sollten schon gut sprechen und gern über Bücher diskutieren.","Englisch für den Beruf: E-Mails, Präsentationen, Verhandlungen. Kleingruppe, Samstag vormittags. Höchstens sechs Personen, die Lehrerin hat lange in einer Londoner Firma gearbeitet.","Französisch online: flexible Zeiten, Videounterricht mit Muttersprachlern. Sie wählen jede Woche neu, wann Sie lernen, auch spät am Abend.","Deutsch als Fremdsprache B1: Prüfungsvorbereitung mit Probeprüfung, Mo–Fr 9–12 Uhr. Der Kurs dauert drei Wochen, das Lehrbuch ist im Preis enthalten.","Sprachcafé: Jeden Freitag treffen sich Menschen aus aller Welt zum Plaudern. Eintritt frei. Sie müssen nichts vorbereiten, bringen Sie nur gute Laune und etwas Zeit mit.","Russisch für Anfänger: Kyrillische Schrift in 4 Wochen lernen. Danach können Sie Straßenschilder und einfache Texte lesen. Jeden Montag um 18 Uhr.","Chinesisch für Kinder (8–12 Jahre): spielerisch und mit Kalligrafie. Samstags von 10 bis 11.30 Uhr, Pinsel und Papier sind vorhanden.","Übersetzungsbüro: Zeugnisse und Urkunden, beglaubigt, schnell. Schicken Sie uns eine Kopie, und Sie bekommen den Preis noch am selben Tag.","Gebärdensprache: Grundkurs für Eltern gehörloser Kinder, 10 Abende. Der Unterricht wird von einer gehörlosen Lehrerin geleitet. Geschwister dürfen mitkommen."],
 [("Ihre Kollegin muss bald Präsentationen auf Englisch halten.","c","Inglés profesional."),
  ("Ihr Freund möchte Spanisch lernen und dabei Land und Leute kennenlernen.","a","Curso en Valencia con familia."),
  ("Ihre Nachbarin ist Schichtarbeiterin und kann nie zu festen Zeiten lernen.","d","Online flexible."),
  ("Ihr Schwager braucht seine Geburtsurkunde auf Deutsch.","i","Traducción jurada."),
  ("Sie möchten Leute aus anderen Ländern kennenlernen, ohne einen Kurs zu machen.","f","Sprachcafé."),
  ("Eine Bekannte möchte Japanisch lernen.","0","No hay japonés."),
  ("Ein Kollege hat in drei Wochen die B1-Prüfung und hat vormittags Zeit.","e","Preparación B1 por la mañana.")]),
T3(2,["Hotel Seeblick: Wellness-Wochenende für zwei, Sauna und Massage inklusive. Unser Haus nimmt nur Erwachsene auf. Zwei Nächte mit Abendessen ab 290 €.","Jugendherberge am Hafen: Mehrbettzimmer ab 25 €, Gemeinschaftsküche. Das Haus liegt direkt am Wasser und ist bei jungen Reisenden beliebt.","Ferienwohnung im Bayerischen Wald: 4 Personen, Hunde willkommen. Mit Garten und Kamin, der Wanderweg beginnt direkt vor der Tür.","Camping am Fluss: Stellplätze für Zelte und Wohnmobile, Kanuverleih. Von April bis Oktober geöffnet, warme Duschen und ein kleiner Laden sind vorhanden.","Business-Hotel am Hauptbahnhof: Tagungsräume, schnelles WLAN, Frühstück ab 6 Uhr. Zum Zentrum sind es zu Fuß nur fünf Minuten. Rechnung auf Wunsch per E-Mail.","Bauernhofurlaub: Kinder helfen im Stall, Ponyreiten inklusive. Die Eltern können in der Zeit wandern oder im Garten Kaffee trinken.","Berghütte: nur zu Fuß erreichbar, keine Duschen, einmaliger Ausblick. Bitte bringen Sie einen Schlafsack mit. Abends gibt es eine warme Suppe.","Schlosshotel: Hochzeiten und Feiern bis 150 Personen. Unsere Küche stellt mit Ihnen ein Menü zusammen, die Gäste können bei uns übernachten.","Wohnungstausch-Portal: Tauschen Sie Ihre Wohnung für den Urlaub – kostenlos. Sie melden sich an, zeigen Fotos und suchen Partner in ganz Europa.","Rollstuhlgerechtes Ferienhaus an der Nordsee: barrierefrei, Pflegedienst auf Wunsch. Der Weg zum Strand hat keine Stufen. Platz für bis zu sechs Personen."],
 [("Ihr Onkel sitzt im Rollstuhl und möchte ans Meer.","j","Accesible en el mar del Norte."),
  ("Ihre Eltern feiern goldene Hochzeit mit 100 Gästen.","h","Castillo hasta 150 personas."),
  ("Sie möchten mit Ihren Kindern Urlaub machen, bei dem sie Tiere erleben.","f","Granja."),
  ("Sie fahren mit Ihrem Hund und zwei Freunden in den Urlaub.","c","Perros bienvenidos."),
  ("Ein Kollege muss früh zu einem Termin und braucht eine Unterkunft in der Stadt.","e","Hotel de negocios con desayuno temprano."),
  ("Sie möchten im Urlaub fast nichts bezahlen und haben selbst eine Wohnung.","i","Intercambio de casa."),
  ("Ihre Schwester sucht ein Hotel mit Kinderbetreuung in Spanien.","0","No hay.")]),
T3(3,["Fahrschule Schneider: Intensivkurs Führerschein in 3 Wochen. Unterricht jeden Tag, die Prüfung machen Sie direkt danach. Neue Gruppen jeden Monat.","Fahrradwerkstatt mobil: Wir kommen zu Ihnen und reparieren vor Ort. Rufen Sie an und beschreiben Sie das Problem. Meist sind wir noch am selben Tag da.","Carsharing: Autos stundenweise mieten, über 50 Standorte in der Stadt. Sie buchen per App und zahlen nur, wenn Sie wirklich fahren. Führerschein nötig.","Motorradtouren durch die Alpen: geführte Gruppenreisen, 7 Tage. Mindestens drei Jahre Erfahrung sind notwendig. Hotels und Frühstück sind im Preis enthalten.","Gebrauchtwagenhändler: Kleinwagen ab 3000 €, mit Garantie. Alle Wagen wurden in unserer Werkstatt geprüft. Eine Probefahrt ist jederzeit möglich.","Bahn-Seniorenreisen: Busfahrten und Zugreisen für Menschen ab 60. Hotel, Ausflüge und Gepäck organisieren wir, eine Reiseleiterin ist immer dabei.","Lastenrad-Verleih: für Einkäufe und Umzüge, stundenweise. Bis zu 80 Kilo passen hinein, der Motor hilft am Berg. Einen Führerschein brauchen Sie nicht.","Kfz-Werkstatt: Ölwechsel und Inspektion, auch samstags. Bringen Sie Ihr Auto bis 8 Uhr, am Nachmittag können Sie es wieder abholen.","Flughafen-Shuttle: Abholung zu Hause, 24 Stunden. Sie nennen uns Ihre Flugnummer, wir rechnen aus, wann Sie losfahren müssen.","E-Scooter-Kurs: sicher fahren lernen für Jugendliche ab 14. Geübt wird auf einem Schulhof ohne Verkehr. Helme bekommt ihr von uns."],
 [("Ihr Nachbar möchte schnell den Führerschein machen.","a","Intensivo en 3 semanas."),
  ("Sie brauchen nur ab und zu ein Auto, möchten aber keins kaufen.","c","Carsharing."),
  ("Ihr Fahrrad ist kaputt, aber Sie haben keine Zeit, es wegzubringen.","b","Taller móvil."),
  ("Sie fliegen um 5 Uhr morgens und es fährt noch kein Bus.","i","Shuttle 24 h."),
  ("Ihre Eltern (65) möchten eine organisierte Reise machen.","f","Viajes para mayores de 60."),
  ("Sie möchten einen großen Einkauf nach Hause bringen und haben kein Auto.","g","Bici de carga."),
  ("Ihre Tochter (17) möchte Segeln lernen.","0","No hay vela.")]),
T3(4,["Kochkurs Thai-Küche: scharf und frisch, Freitagabend, 59 €. Unsere Köchin kommt aus Bangkok und zeigt Ihnen drei Gerichte mit Curry und Reis.","Backkurs für Brot ohne Hefe: Sauerteig selbst ansetzen. Am Ende nehmen Sie Ihren Laib und ein genaues Rezept mit nach Hause.","Kochen für Diabetiker: zuckerarme Rezepte mit Ernährungsberaterin. Sie erfahren, welche Lebensmittel gut für Sie sind. Die Krankenkasse zahlt oft einen Teil.","Vegane Grillparty: Kurs mit anschließendem Essen im Garten. Es gibt gegrilltes Gemüse, selbst gemachte Soßen und einen süßen Nachtisch.","Kinder-Kochclub (8–12 J.): jeden Mittwoch nach der Schule. Wir schneiden, rühren und probieren zusammen. Schürzen sind da, bitte Dosen für Reste mitbringen.","Weinseminar: 6 Weine probieren und Grundwissen erwerben. Ein Winzer von der Mosel erklärt, worauf man beim Kauf achten sollte.","Messerschleif-Service: Ihre Küchenmesser wieder scharf. Montags bringen, mittwochs abholen. Auch Scheren und Gartengeräte nehmen wir an.","Catering für Firmenfeiern: Buffet ab 30 Personen. Wir liefern pünktlich, bauen alles auf und holen das Geschirr am nächsten Tag ab.","Kochen für Männer: Grundlagen für Anfänger, Dienstagabend. Vom Spiegelei bis zum Sonntagsbraten: Nach acht Abenden schaffen Sie das auch allein.","Kaffeerösterei: Führung und Verkostung, Sa 11 Uhr. Sie sehen, wie aus grünen Bohnen braune werden, und dürfen fünf Sorten testen."],
 [("Ihr Vater hat Diabetes und möchte trotzdem gut essen.","c","Recetas para diabéticos."),
  ("Ihr Mann kann gar nicht kochen und möchte es lernen.","i","Cocina para principiantes."),
  ("Ihre Firma macht eine Weihnachtsfeier mit 60 Personen.","h","Catering."),
  ("Ein Freund trinkt gern Wein und möchte mehr darüber wissen.","f","Seminario de vinos."),
  ("Ihr Sohn (10) möchte nachmittags etwas Sinnvolles machen.","e","Club de cocina infantil."),
  ("Sie möchten lernen, wie man Pasta selbst macht.","0","No hay pasta."),
  ("Ihre Kollegin liebt asiatisches Essen.","a","Cocina tailandesa.")]),
T3(5,["Umzugsfirma Blitz: Möbeltransport, Ein- und Auspacken, Montage. Wir kommen vorher bei Ihnen vorbei und machen ein Angebot. Kartons müssen Sie selbst besorgen.","Entrümpelung: Wir räumen Keller und Dachböden leer. Was man noch gebrauchen kann, geben wir an soziale Einrichtungen. Besichtigung kostenlos.","Malerbetrieb: Wände, Decken, Tapeten – sauber und schnell. Wir decken Ihre Möbel gut ab und lüften am Ende. Termine oft schon nächste Woche.","Schlüsseldienst: Notöffnung rund um die Uhr. Den Preis nennen wir Ihnen schon am Telefon. Wir sind in zwanzig Minuten da.","Reinigungsfirma: Endreinigung nach dem Auszug. Wir putzen Fenster, Bad und Küche so gründlich, dass Ihr Vermieter zufrieden ist.","Möbel-Montage: Wir bauen Ihre neuen Möbel auf. Sie brauchen nur die Anleitung und etwas Platz, Werkzeug bringen wir mit.","Hausmeisterservice: Winterdienst und Gartenpflege. Im Winter räumen wir den Schnee, im Sommer mähen wir den Rasen.","Mietrecht-Beratung: Mieterverein, für Mitglieder kostenlos. Unsere Anwältinnen prüfen Ihre Briefe und Verträge und sagen Ihnen, was erlaubt ist.","Kistenverleih: Umzugskartons zum Leihen, Lieferung inklusive. Sie zahlen pro Woche und Stück. Wenn Sie fertig sind, holen wir alles wieder ab.","Elektriker: Lampen anschließen, Steckdosen, Notdienst. Auch kleine Aufträge sind willkommen. In der Regel kommen wir innerhalb von drei Tagen."],
 [("Sie ziehen aus und die Wohnung muss sauber übergeben werden.","e","Limpieza final."),
  ("Sie haben sich ein Regal gekauft, schaffen den Aufbau aber nicht.","f","Montaje de muebles."),
  ("Ihr Vermieter will die Miete stark erhöhen.","h","Asesoría de alquiler."),
  ("Sie brauchen Kartons für den Umzug.","i","Alquiler de cajas."),
  ("Im Keller Ihrer verstorbenen Tante steht viel altes Zeug.","b","Vaciado."),
  ("In Ihrer neuen Wohnung müssen drei Lampen angeschlossen werden.","j","Electricista."),
  ("Sie suchen eine neue Wohnung in der Innenstadt.","0","No hay inmobiliaria.")]),
T3(6,["Laufgruppe für Anfänger: 0 auf 5 km in 10 Wochen, Treffpunkt Stadtpark. Wir beginnen mit Gehen und kurzen Strecken. Jeden Dienstag um 18 Uhr.","Schwimmkurs für Erwachsene: Angst vor Wasser überwinden. Kleine Gruppe, warmes Wasser und eine Lehrerin mit sehr viel Geduld.","Klettern für Familien: Eltern und Kinder ab 6. Seile und Schuhe sind da. Sonntags von 14 bis 17 Uhr in der Kletterhalle.","Rückenschule: Übungen gegen Rückenschmerzen, Krankenkasse zahlt. Unser Physiotherapeut zeigt Ihnen auch, wie Sie im Alltag richtig sitzen und heben.","Tanzkurs Tango: auch für Singles, Partner werden zugeteilt. Zehn Abende mit Musik aus Argentinien. Bitte Schuhe mit glatter Sohle anziehen.","Fitnessstudio nur für Frauen: Kinderbetreuung vor Ort. Während Sie Sport machen, spielen unsere Betreuerinnen mit Ihren Kleinen, auch schon ab sechs Monaten.","Wassergymnastik für Senioren: Di und Do 10 Uhr. Sanfte Übungen zu Musik, gut für die Gelenke. Schwimmen müssen Sie nicht können.","Tischtennisverein: offenes Training, Schläger werden gestellt. Kommen Sie donnerstags einfach vorbei, mitspielen kostet beim ersten Mal nichts.","Selbstverteidigung für Jugendliche: 6 Termine. Ihr lernt einfache Griffe und wie man in schwierigen Situationen ruhig bleibt.","Golf-Schnupperkurs: zwei Stunden auf dem Platz, 20 €. Schläger und Bälle bekommen Sie von uns, ein Trainer zeigt Ihnen die ersten Schläge."],
 [("Ihre Mutter (72) möchte sich im Wasser bewegen.","g","Gimnasia acuática."),
  ("Ein Kollege hat seit Monaten Rückenschmerzen.","d","Escuela de espalda."),
  ("Ihre Freundin hat ein Baby und möchte trotzdem trainieren.","f","Guardería en el gimnasio."),
  ("Sie möchten anfangen zu joggen, haben aber keine Kondition.","a","Grupo para principiantes."),
  ("Ihr Freund möchte tanzen lernen, hat aber keine Partnerin.","e","Tango, se asigna pareja."),
  ("Ihre Tochter (15) möchte lernen, sich zu verteidigen.","i","Defensa personal."),
  ("Sie möchten Reiten lernen.","0","No hay equitación.")]),
T3(7,["Kunstausstellung „Licht und Schatten“: Fotografie, bis 30.6., Eintritt frei. Junge Künstlerinnen zeigen Bilder aus ihren Heimatstädten. Montags geschlossen.","Theater für Kinder: „Der kleine Drache“, Sonntag 15 Uhr. Ein lustiges Stück mit Puppen für alle ab 4 Jahren. Dauer: 50 Minuten.","Jazzkonzert im Park: Samstag ab 19 Uhr, bei Regen in der Stadthalle. Bringen Sie eine Decke mit. Getränke und Bratwurst gibt es am Eingang.","Comedy-Abend: drei Künstler, Freitag 20 Uhr, ab 18 Jahren. Die drei machen Witze über Büro, Liebe und Politik. Karten nur online.","Stadtführung „Geheimnisse der Altstadt“: Do 18 Uhr. Unser Führer erzählt, was hier vor 500 Jahren passiert ist. Treffpunkt: Rathausbrunnen.","Lesung: Krimi-Autorin liest aus ihrem neuen Roman. Danach beantwortet sie Fragen und schreibt Ihnen gern ihren Namen ins Buch.","Oper „Carmen“: Premiere am 12.5., Restkarten an der Abendkasse. Ein großer Abend mit berühmten Liedern über Liebe und Eifersucht. Beginn um 19 Uhr.","Kinoabend im Freibad: Film auf großer Leinwand, Badesachen mitbringen. Das Becken bleibt bis 23 Uhr offen. Bei Gewitter fällt der Abend aus.","Flohmarkt für Kinderkleidung und Spielzeug, Sa 9–13 Uhr. In der Turnhalle der Schillerschule, Kaffee und Kuchen verkauft die Elterngruppe.","Poetry-Slam: Junge Talente, Mittwoch im Kulturzentrum. Wer eigene Texte vorlesen möchte, meldet sich vorher an. Das Publikum wählt den Sieger."],
 [("Ihre Eltern möchten am Wochenende Musik draußen hören.","c","Jazz en el parque."),
  ("Sie möchten mit Ihrem Neffen (5) am Sonntag etwas unternehmen.","b","Teatro infantil."),
  ("Ein Freund möchte mehr über die Geschichte Ihrer Stadt erfahren.","e","Visita guiada."),
  ("Ihre Kollegin liest gern spannende Bücher.","f","Lectura de novela negra."),
  ("Sie möchten günstig Spielsachen kaufen.","i","Mercadillo infantil."),
  ("Sie suchen einen Abend mit klassischer Musik ohne Gesang.","0","La ópera tiene canto; no hay concierto clásico."),
  ("Ihr Sohn (17) schreibt Gedichte und möchte andere junge Autoren hören.","j","Poetry slam.")]),
T3(8,["Nachhilfe Mathe und Physik: Studenten helfen Schülern, Klasse 5–13. Einzeln oder zu zweit, bei uns oder bei euch zu Hause. Erste Stunde gratis.","Hausaufgabenbetreuung: Grundschüler, Mo–Fr 13–16 Uhr. Nach einem warmen Mittagessen machen wir die Aufgaben und spielen danach im Hof.","Bewerbungstraining für Schulabgänger: kostenlos, Jobcenter. Wir schreiben mit dir einen Lebenslauf und üben das Gespräch mit dem Chef.","Abendschule: Realschulabschluss für Erwachsene. Unterricht an vier Abenden pro Woche, die Prüfung ist nach zwei Jahren.","Studienberatung: Welches Studium passt zu mir? Termine online. In einem Gespräch von einer Stunde finden wir heraus, was dich interessiert und was du gut kannst.","Computerkurs für Anfänger: Word, Excel, E-Mail. Sie üben an unseren Geräten, was Sie täglich im Beruf brauchen. Acht Abende.","Lernstudio für Legasthenie: Hilfe bei Lese- und Rechtschreibschwäche. Unsere Lehrerinnen arbeiten spielerisch und ohne Druck mit Kindern ab der zweiten Klasse.","Musikschule: Klavier, Gitarre, Gesang für alle Altersgruppen. Instrumente können Sie leihen. Einmal im Jahr geben alle zusammen ein Konzert.","Sommercamp Englisch für Jugendliche: 2 Wochen in England. Vormittags Unterricht, nachmittags Sport und Ausflüge. Betreuer fliegen mit.","Prüfungsangst-Seminar: Techniken zur Entspannung. Sie lernen, ruhig zu atmen und Ihre Zeit besser einzuteilen. Zwei Samstage."],
 [("Ihre Tochter (13) hat große Probleme in Mathe.","a","Clases particulares."),
  ("Ihr Neffe weiß nach dem Abitur nicht, was er studieren soll.","e","Orientación universitaria."),
  ("Ein Bekannter (35) möchte einen Schulabschluss nachholen.","d","Escuela nocturna."),
  ("Ihr Sohn (9) schreibt viele Wörter falsch.","g","Dislexia."),
  ("Eine Freundin wird vor Prüfungen immer sehr nervös.","j","Seminario ansiedad."),
  ("Ihre Kollegin muss im Büro mit Tabellen arbeiten.","f","Excel."),
  ("Ihr Sohn möchte ein Praktikum in einer Firma finden.","0","No hay prácticas.")]),
T3(9,["Second-Hand-Mode: Markenkleidung, auch Ankauf. Bringen Sie gut erhaltene Stücke vorbei, wir zahlen sofort und bar.","Schneiderei: Änderungen in 24 Stunden. Egal, ob etwas zu weit, zu lang oder kaputt ist: Morgen können Sie es abholen.","Maßschuhe: handgefertigt, für Problemfüße. Wir messen beide Füße genau. Nach etwa sechs Wochen ist Ihr Paar fertig.","Brautmoden: Kleider kaufen oder leihen. Nehmen Sie sich Zeit und bringen Sie Ihre beste Freundin mit. Bitte Termin vereinbaren.","Outdoor-Geschäft: Wanderschuhe, Zelte, Regenjacken. Unser Team ist selbst viel in den Bergen unterwegs und berät Sie gern.","Kinderkleidung-Tauschbörse: jeden ersten Samstag im Monat. Sie bringen mit, was nicht mehr passt, und nehmen andere Größen mit. Ohne Geld.","Umstandsmode: Kleidung für Schwangere. Bequeme Hosen, Kleider und Blusen, die bis zum letzten Monat passen.","Arbeitskleidung: für Handwerk, Küche und Pflege. Jacken, Schürzen und sichere Schuhe, auf Wunsch mit dem Namen Ihrer Firma.","Kostümverleih: Karneval und Theater. Vom Piraten bis zur Königin haben wir über tausend Modelle. Leihzeit: drei Tage.","Online-Shop für große Größen: Damen und Herren. Mode von 48 bis 64, Rücksendung kostenlos. Neue Modelle jede Woche."],
 [("Ihre Hose ist zu lang und Sie brauchen sie morgen.","b","Arreglos en 24 h."),
  ("Ihre Freundin ist schwanger und passt nicht mehr in ihre Kleidung.","g","Premamá."),
  ("Sie gehen auf eine Karnevalsparty.","i","Disfraces."),
  ("Ihr Bruder fängt als Koch an.","h","Ropa de trabajo."),
  ("Ihre Kinder wachsen schnell und Sie möchten nicht ständig neu kaufen.","f","Intercambio."),
  ("Sie planen eine Wanderung in Norwegen.","e","Outdoor."),
  ("Sie suchen ein Geschäft, das Brillen repariert.","0","No hay óptica.")]),
T3(10,["Tierarztpraxis: auch Hausbesuche, Notdienst am Wochenende. Wir behandeln Hunde, Katzen und Nagetiere. Bitte rufen Sie vorher an.","Hundeschule: Welpengruppe und Einzeltraining. Sie und Ihr Tier lernen gemeinsam, zum Beispiel ruhig neben Ihnen zu gehen.","Tierpension: Katzen und Kleintiere, Urlaubsbetreuung. Jedes Tier hat ein eigenes Zimmer mit Fenster. Sie bekommen täglich ein Foto.","Tierheim: Hunde und Katzen suchen ein Zuhause. Kommen Sie nachmittags vorbei und lernen Sie unsere Bewohner in Ruhe kennen.","Zoohandlung: Aquarien und Fische, Beratung. Wir helfen Ihnen, das passende Becken auszusuchen, und prüfen kostenlos Ihr Wasser.","Hundefriseur: Waschen, Schneiden, Krallen kürzen.","Reitstall: Pferdepflege für Kinder, Ferienprogramm. Jeden Nachmittag striegeln, füttern und ein bisschen reiten, ab 8 Jahren.","Imkerkurs: Bienen halten im eigenen Garten. Sie lernen an fünf Samstagen alles vom ersten Volk bis zum vollen Glas.","Tierfotografie: Fotos Ihres Haustiers im Studio. Wir haben Geduld und Leckerlis. Die schönsten drei Bilder bekommen Sie gedruckt.","Gassi-Service: Wir gehen mit Ihrem Hund spazieren. Mittags eine Stunde im Wald, in kleinen Gruppen. Wir holen ihn bei Ihnen ab."],
 [("Ihre Katze muss während Ihres Urlaubs versorgt werden.","c","Residencia de gatos."),
  ("Ihr junger Hund zieht ständig an der Leine.","b","Escuela canina."),
  ("Sie arbeiten lange und Ihr Hund ist tagsüber allein.","j","Paseo de perros."),
  ("Ihre Nichte (10) liebt Pferde.","g","Establo infantil."),
  ("Ein Freund möchte Honig selbst produzieren.","h","Apicultura."),
  ("Sie möchten ein Tier adoptieren.","d","Refugio."),
  ("Sie suchen Futter für Ihren Papagei.","0","No hay pájaros.")]),
T3(11,["Bürgerbüro: Pass und Personalausweis, Termine online. Bitte bringen Sie ein neues Foto und Ihren alten Ausweis mit.","Schuldnerberatung: kostenlos und vertraulich. Wir ordnen mit Ihnen alle Rechnungen und sprechen mit Ihrer Bank.","Mieterverein: Beratung bei Problemen mit dem Vermieter. Zum Beispiel, wenn die Heizung nicht funktioniert oder die Miete steigt. Nur für Mitglieder.","Migrationsberatung: Hilfe bei Anträgen und Behördenbriefen. Wir erklären Ihnen alles in einfacher Sprache oder auf Arabisch, Türkisch und Englisch.","Familienberatung: bei Streit und Trennung. Wir hören beiden Seiten zu und helfen auch bei Fragen zu den Kindern.","Verbraucherzentrale: Beratung zu Verträgen und Reklamationen. Handy, Internet oder Fitnessstudio: Wir sagen Ihnen, wie Sie wieder herauskommen.","Rentenberatung: Wann kann ich in Rente gehen? Bringen Sie Ihre Unterlagen mit, wir rechnen gemeinsam aus, wie viel Sie bekommen.","Jobcenter: Hilfe bei Arbeitssuche und Weiterbildung. Wir prüfen mit Ihnen, welche Stellen passen und welche Kurse bezahlt werden.","Steuerhilfe: Lohnsteuerhilfeverein, Jahresbeitrag. Sie bringen die Belege mit, wir füllen das Formular aus und schicken es ab.","Pflegeberatung: Hilfe für Angehörige von Pflegebedürftigen. Wir informieren über Geld, Kurse und Dienste und kommen auch zu Ihnen nach Hause."],
 [("Ihr Nachbar hat hohe Schulden und weiß nicht weiter.","b","Deudas."),
  ("Ihre Mutter braucht Pflege und Sie wissen nicht, welche Hilfe es gibt.","j","Cuidados."),
  ("Sie haben einen Handyvertrag, den Sie nicht kündigen können.","f","Consumidores."),
  ("Ein Freund aus Syrien versteht einen Brief vom Amt nicht.","d","Migración."),
  ("Ihr Kollege (63) möchte wissen, wann er aufhören kann zu arbeiten.","g","Jubilación."),
  ("Sie möchten Ihre Steuererklärung nicht allein machen.","i","Ayuda fiscal."),
  ("Sie möchten heiraten und brauchen einen Termin.","0","No hay registro civil.")]),
T3(12,["Gartencenter: Pflanzen, Erde, Beratung, auch sonntags. Unser Café im Gewächshaus ist das ganze Jahr geöffnet. Große Töpfe liefern wir.","Balkongarten-Workshop: Gemüse auf kleinem Raum. Wir zeigen Ihnen, welche Sorten wenig Platz und viel Sonne brauchen. Samstag, 10 Uhr.","Baumpflege: Fällen und Schneiden, auch große Bäume. Unser Fachmann sieht sich an, ob man noch etwas retten kann. Beratung vor Ort gratis.","Teichbau: Wir planen und bauen Ihren Gartenteich. Auf Wunsch mit Fischen, Licht und kleiner Brücke. Arbeiten von März bis Oktober.","Gemeinschaftsgarten: Beete zu vergeben, Warteliste. Die Wartezeit beträgt etwa ein halbes Jahr. Werkzeug und Wasser teilen wir uns.","Rasenmäher-Reparatur: Abhol- und Bringservice. Im Frühjahr dauert es etwa eine Woche. Auch elektrische Geräte.","Blumenladen: Hochzeitsdekoration und Trauerkränze. Wir beraten Sie zu Farben und Preisen und schmücken auch Kirche und Saal.","Kompost-Kurs: Aus Küchenabfällen wird Erde. So wird Ihre Tonne nur noch halb so voll. Funktioniert auch auf dem Balkon.","Zimmerpflanzen-Hotel: Wir gießen Ihre Pflanzen im Urlaub. Bringen Sie sie zu uns, oder wir kommen zweimal pro Woche zu Ihnen.","Landschaftsarchitekt: Gärten planen und gestalten. Sie bekommen eine Zeichnung und eine Liste passender Pflanzen. Die Arbeiten machen andere Firmen."],
 [("Sie wohnen in der Stadt und haben nur einen Balkon, möchten aber Tomaten ernten.","b","Taller de balcón."),
  ("Ein alter Baum vor Ihrem Haus ist krank.","c","Poda y tala."),
  ("Sie verreisen drei Wochen und haben viele Pflanzen.","i","Hotel de plantas."),
  ("Ihre Schwester heiratet und braucht Blumen für die Feier.","g","Decoración floral."),
  ("Sie haben keinen Garten, möchten aber gern gärtnern.","e","Huerto comunitario."),
  ("Sie möchten weniger Müll produzieren.","h","Compost."),
  ("Sie möchten Ihren Garten mit Steinen pflastern lassen.","0","No hay pavimentado.")]),
T3(13,["Seniorentreff: Kaffee, Spiele und Ausflüge, Mo–Fr. Neue Gäste sind immer willkommen. Einmal im Monat fahren wir zusammen aufs Land.","Essen auf Rädern: warmes Mittagessen nach Hause. Sie wählen täglich zwischen drei Gerichten, auch vegetarisch oder ohne Zucker.","Hausnotruf: Hilfe auf Knopfdruck, 24 Stunden. Das kleine Gerät trägt man am Arm. Nach dem Drücken meldet sich sofort jemand.","Fahrdienst für Senioren: zum Arzt und zum Einkaufen. Unsere Fahrer helfen beim Einsteigen und warten auf Wunsch, bis Sie fertig sind.","Seniorenstudium: Vorlesungen an der Uni für Menschen ab 60. Sie wählen Ihre Fächer frei. Abitur ist nicht nötig, Prüfungen gibt es nicht.","Tablet-Kurs für Senioren: Videotelefonie mit den Enkeln. Kleine Gruppen, große Schrift, viel Zeit. Geräte zum Üben sind vorhanden.","Betreutes Wohnen: Apartments mit Service. Sie leben in der eigenen Wohnung und bekommen Hilfe beim Putzen und Einkaufen. Nicht für schwer Pflegebedürftige.","Gedächtnistraining: spielerisch fit im Kopf. Wir lösen Rätsel und spielen mit Wörtern, jeden Mittwoch um 10 Uhr.","Seniorenreisen: Busreisen mit Begleitung. Wir holen Sie zu Hause ab und tragen Ihre Koffer. Kurze Fahrten, viele Pausen.","Tanztee: jeden Sonntag 15 Uhr im Gemeindehaus. Eine kleine Band spielt Walzer und Schlager. Kuchen und Kaffee kosten drei Euro."],
 [("Ihr Großvater kann nicht mehr kochen.","b","Comida a domicilio."),
  ("Ihre Großmutter lebt allein und Sie haben Angst, dass sie stürzt.","c","Teleasistencia."),
  ("Ihr Opa möchte mit Ihnen per Video sprechen.","f","Curso de tablet."),
  ("Ihre Tante (68) möchte Geschichte studieren.","e","Universidad de mayores."),
  ("Ihre Mutter möchte am Wochenende tanzen gehen.","j","Baile del té."),
  ("Ihr Vater kann nicht mehr Auto fahren, muss aber regelmäßig zum Arzt.","d","Transporte."),
  ("Ihre Oma sucht einen Platz im Pflegeheim.","0","Vivienda asistida no es residencia.")]),
T3(14,["Hochzeitsplanerin: Organisation von A bis Z. Sie sagen uns, was Sie sich wünschen, und wir kümmern uns um Ort, Essen und Papiere.","Fotograf: Hochzeiten, Familien, Bewerbungsfotos. Im Studio oder draußen. Die Bilder können Sie schon am nächsten Tag abholen.","DJ für Feiern: Musik aus allen Jahrzehnten. Schicken Sie mir Ihre Lieblingslieder. Anlage und Licht bringe ich mit.","Partyservice: Buffets und Getränke für jede Feier. Ab 20 Personen, mit Tellern und Gläsern. Auf Wunsch auch mit Bedienung.","Kinderschminken und Zauberer für Kindergeburtstage. Zwei Stunden Spaß für bis zu zwölf Gäste, wir kommen zu Ihnen nach Hause.","Zeltverleih: Partyzelte, Tische und Bänke. Wir bringen alles und bauen es auf. Größen für 20 bis 100 Gäste.","Konditorei: Hochzeitstorten auf Bestellung. Drei Stockwerke mit Früchten oder Schokolade? Bitte vier Wochen vorher bestellen.","Limousinen-Service: mit Chauffeur. Wir fahren Sie zur Kirche oder zum Flughafen. Blumen am Wagen sind inklusive.","Saalvermietung: Räume für bis zu 80 Personen. Mit Küche und Parkplatz. Musik ist bis Mitternacht erlaubt.","Druckerei: Einladungskarten und Fotobücher. Sie bringen Ihren Text, wir gestalten ihn. Fertig in fünf Tagen."],
 [("Ihr Sohn wird sechs und Sie möchten eine besondere Party.","e","Mago y maquillaje."),
  ("Sie brauchen neue Fotos für Ihre Bewerbung.","b","Fotos de candidatura."),
  ("Sie feiern im Garten und brauchen Schutz vor Regen.","f","Carpas."),
  ("Sie möchten zur Hochzeit eine große Torte.","g","Pastelería."),
  ("Sie haben keine Zeit, die ganze Hochzeit selbst zu organisieren.","a","Wedding planner."),
  ("Sie möchten Einladungen drucken lassen.","j","Imprenta."),
  ("Sie suchen eine Band, die live spielt.","0","El DJ no es banda en vivo.")]),
T3(15,["Augenoptiker: Sehtest kostenlos, Brillen in einer Stunde. Über 800 Modelle, auch Sonnenbrillen. Ohne Termin, montags bis samstags.","Hörgeräte-Akustiker: Hörtest und Beratung. Moderne Geräte sind fast unsichtbar. Vier Wochen kostenlos zu Hause ausprobieren.","Zahnarzt: Angstpatienten willkommen, Behandlung im Schlaf. Wir erklären jeden Schritt und machen eine Pause, wann immer Sie möchten.","Physiotherapie: Massage und Krankengymnastik. Bitte bringen Sie das Rezept von Ihrem Arzt mit. Termine auch am Abend.","Hautarzt: Hautkrebs-Vorsorge, Termine online. Die Untersuchung dauert zehn Minuten und wird ab 35 alle zwei Jahre bezahlt.","Psychotherapie: Gesprächstherapie, kurze Wartezeit. Hilfe in schwierigen Lebensphasen, für Erwachsene. Erstes Gespräch innerhalb von zwei Wochen.","Apotheke: Lieferservice für Medikamente. Bis 14 Uhr bestellt, am selben Tag bei Ihnen. Auch Rezepte holen wir beim Arzt ab.","Heilpraktikerin: Naturheilkunde und Akupunktur. Ich nehme mir beim ersten Besuch eine ganze Stunde Zeit für Sie.","Ernährungsberatung: gesund abnehmen. Mit einem persönlichen Plan und ohne Hunger. Einzeln oder in der Gruppe.","Orthopädische Schuhe: nach Maß, auf Rezept. Wir messen Ihren Fuß am Computer. Nach drei Wochen können Sie die Schuhe abholen."],
 [("Ihr Großvater versteht beim Telefonieren schlecht.","b","Audífonos."),
  ("Sie haben große Angst vor dem Zahnarzt.","c","Pacientes con miedo."),
  ("Eine Freundin möchte zehn Kilo abnehmen.","i","Nutrición."),
  ("Ihr Kollege fühlt sich seit Monaten traurig und erschöpft.","f","Psicoterapia."),
  ("Sie sind krank und können Ihre Medikamente nicht abholen.","g","Farmacia a domicilio."),
  ("Sie sehen schlecht und brauchen schnell eine Brille.","a","Óptica en una hora."),
  ("Ihr Kind braucht einen Kinderarzt.","0","No hay pediatra.")]),
T3(16,["Möbelhaus: Sofas und Betten, Lieferung kostenlos. Mehr als 200 Modelle auf drei Etagen, mit Café und Spielecke.","Antiquitäten: alte Möbel restauriert. Tische und Schränke aus drei Jahrhunderten. Wir kaufen auch ganze Wohnungen auf.","Küchenstudio: Planung und Einbau. Bringen Sie Ihre Maße mit, und wir zeigen Ihnen Ihren neuen Raum am Computer.","Second-Hand-Möbel: günstig, nur Abholung. Schränke ab 30 €, Stühle ab 5 €. Kommen Sie am besten am Donnerstag.","Matratzen-Test: 30 Nächte probeschlafen. Gefällt sie Ihnen nicht, holen wir sie wieder ab und Sie bekommen Ihr Geld zurück.","Polsterei: alte Sessel neu beziehen. Sie wählen aus über hundert Stoffen. Wir holen das gute Stück bei Ihnen ab.","Schreinerei: Möbel nach Maß aus Holz. Ob schräge Wand oder schmale Lücke: Wir messen bei Ihnen und bauen genau passend.","Lampengeschäft: Designerleuchten. Wir beraten Sie, welches Licht in welches Zimmer passt. Auch Ersatzlampen.","Büromöbel: ergonomische Stühle. Sie dürfen jedes Modell eine Woche testen. Auch Tische, die man höher stellen kann.","Babymöbel-Verleih: Kinderbett und Wickeltisch mieten. Ab einer Woche, sauber und geprüft. Wir bringen alles und bauen es auf."],
 [("Sie schlafen schlecht und brauchen eine neue Matratze.","e","Prueba de 30 noches."),
  ("Ihr Lieblingssessel ist alt und der Stoff kaputt.","f","Tapicería."),
  ("Ihre Wohnung hat eine Ecke, in die kein normales Regal passt.","g","Carpintería a medida."),
  ("Sie arbeiten im Homeoffice und haben Rückenschmerzen vom Sitzen.","i","Silla ergonómica."),
  ("Ihre Enkelin besucht Sie mit ihrem Baby für zwei Wochen.","j","Alquiler muebles bebé."),
  ("Sie haben wenig Geld und ein Auto zum Transport.","d","Segunda mano con recogida."),
  ("Sie möchten Teppiche reinigen lassen.","0","No hay.")]),
T3(17,["Reisebüro: Last-Minute-Angebote ans Mittelmeer. Flug und Hotel schon ab 299 €. Abreise oft innerhalb weniger Tage möglich.","Sprachreisen für Erwachsene: Englisch in Irland. Vormittags Unterricht, abends Musik im Pub. Sie wohnen bei einer Familie.","Radreisen: Gepäcktransport von Hotel zu Hotel. Sie haben nur eine kleine Tasche dabei. Täglich 40 bis 60 Kilometer am Fluss entlang.","Kreuzfahrten: Fjorde in Norwegen. Zehn Tage ab Hamburg, alle Mahlzeiten inklusive. Kabinen mit oder ohne Fenster.","Städtereisen mit dem Bus: Wien, Prag, Budapest. Acht Tage mit Reiseleitung. Sie steigen ein und müssen sich um nichts kümmern.","Abenteuerreisen: Trekking in Nepal. Sie sollten sehr fit sein und zwei Wochen ohne warme Dusche leben können.","Ferienhaus-Vermittlung: Toskana und Provence. Häuser mit Garten oder Pool für vier bis zwölf Personen. Buchung ab sieben Nächten.","Reiseversicherung: Rücktritt und Krankheit. Sie bekommen Ihr Geld zurück, wenn Sie nicht fahren können. Ab 19 € pro Reise.","Visa-Service: Wir besorgen Ihr Visum. Sie schicken uns Ihren Pass, den Rest machen wir. Dauer: etwa zwei Wochen.","Wanderreisen mit Esel: für Familien mit Kindern. Das Tier trägt das Gepäck und manchmal auch jemanden mit kurzen Beinen."],
 [("Sie möchten spontan nächste Woche ans Meer fliegen.","a","Last minute."),
  ("Ihre Eltern möchten mehrere Städte sehen, aber nicht selbst fahren.","e","Bus."),
  ("Sie möchten Ihre Englischkenntnisse im Urlaub verbessern.","b","Irlanda."),
  ("Sie haben Angst, dass Sie krank werden und die Reise absagen müssen.","h","Seguro de cancelación."),
  ("Ihre Familie möchte wandern, aber die Kinder werden schnell müde.","j","Burro lleva peso; atrae a niños."),
  ("Sie möchten Fahrrad fahren, ohne Gepäck zu tragen.","c","Transporte de equipaje."),
  ("Sie suchen eine Reise ins All.","0","No hay.")]),
T3(18,["Handy-Reparatur: Displaytausch in 30 Minuten. Sie können bei einem Kaffee warten. Ein Jahr Garantie auf jedes Teil.","Computer-Notdienst: Viren entfernen, Daten retten. Wir kommen auch abends und sonntags zu Ihnen. Bezahlung nach Zeit.","Elektronikmarkt: Fernseher und Laptops. Diese Woche zehn Prozent billiger. Ihr altes Gerät nehmen wir mit.","Datenrettung: von defekten Festplatten. Verlorene Fotos und Dokumente finden wir in neun von zehn Fällen wieder.","Smart-Home-Beratung: Licht und Heizung per App. So wird es zu Hause warm, bevor Sie ankommen. Beratung bei Ihnen vor Ort.","Druckerpatronen: günstig nachfüllen. Bringen Sie die leeren mit und sparen Sie die Hälfte. Dauert zehn Minuten.","Website-Erstellung für kleine Firmen. Mit Fotos, Karte und Öffnungszeiten. Fertig in zwei Wochen, zu einem festen Preis.","Gaming-Café: Computerspiele stundenweise. Dreißig schnelle Plätze, Snacks und Turniere am Freitag. Ab 16 Jahren.","Kamera-Verleih: Profi-Kameras fürs Wochenende. Freitag abholen, Montag zurückbringen. Wir erklären Ihnen die wichtigsten Funktionen.","Handy-Kurs für Kinder: sicher im Internet. Welche Apps sind gut, was darf man posten? Für 9- bis 12-Jährige, zwei Nachmittage."],
 [("Das Display Ihres Handys ist gebrochen.","a","Cambio de pantalla."),
  ("Auf Ihrem Laptop ist ein Virus.","b","Urgencias informáticas."),
  ("Sie möchten Ihre Heizung von unterwegs steuern.","e","Hogar inteligente."),
  ("Ihr Freund eröffnet ein Café und braucht eine Internetseite.","g","Web para empresas."),
  ("Sie fotografieren eine Hochzeit und brauchen eine gute Kamera.","i","Alquiler de cámaras."),
  ("Ihre Tochter (10) bekommt ihr erstes Handy.","j","Curso para niños."),
  ("Sie suchen jemanden, der Ihr Klavier stimmt.","0","No hay.")]),
T3(19,["Bäckerei: glutenfreie Brote auf Bestellung. Wir backen sie in einem eigenen Raum. Bitte einen Tag vorher anrufen.","Metzgerei: Fleisch aus der Region, Partyservice. Grillpakete für jede Gruppe. Die Tiere kommen von drei Höfen in der Nähe.","Bioladen: Obst und Gemüse vom Bauern. Alles aus der Umgebung und ohne Chemie. Kartoffeln, Äpfel, Salate und Eier.","Feinkost: italienische Spezialitäten. Käse, Schinken, Öl und Nudeln direkt aus Parma und Bologna. Probieren erlaubt.","Unverpackt-Laden: Lebensmittel ohne Plastik. Sie bringen Ihre eigenen Gläser und Dosen mit und zahlen nach Gewicht.","Asiatischer Supermarkt: Gewürze und Reis. Auch frische Kräuter, Kokosmilch und Currypasten. Unsere Mitarbeiter geben gern Tipps.","Wochenmarkt: Di und Fr auf dem Marktplatz. Zwanzig Stände mit Blumen, Honig, Obst und Brot, von 7 bis 13 Uhr.","Lieferdienst: Lebensmittel bis vor die Tür. Sie bestellen im Internet, wir tragen alles bis in den vierten Stock.","Weinhandlung: Weine aus Deutschland, Verkostung. Schön verpackt auf Wunsch. Jeden Freitag öffnen wir fünf Flaschen zum Probieren.","Kaffeerösterei: frisch gerösteter Kaffee. Zwölf Sorten aus kleinen Betrieben. Wir mahlen ihn passend für Ihre Maschine."],
 [("Ihre Freundin verträgt kein Gluten.","a","Pan sin gluten."),
  ("Sie möchten weniger Verpackungsmüll beim Einkauf.","e","A granel."),
  ("Sie brauchen Zutaten für ein thailändisches Curry.","f","Supermercado asiático."),
  ("Sie haben ein Bein gebrochen und können nicht einkaufen gehen.","h","Entrega a domicilio."),
  ("Sie suchen ein Geschenk für einen Weinliebhaber.","i","Vinoteca."),
  ("Sie möchten Parmesan und Olivenöl kaufen.","d","Delicatessen italianos."),
  ("Sie suchen frischen Fisch.","0","No hay pescadería.")]),
T3(20,["Coworking-Space: Schreibtische tageweise mieten. Mit schnellem Internet, Drucker und Kaffee. Sie zahlen nur für die Tage, die Sie nutzen.","Übersetzungsdienst: Englisch, Französisch, Spanisch. Verträge, Briefe und Internetseiten. Eilige Texte schaffen wir über Nacht.","Steuerberater: für Selbstständige. Wir kümmern uns um Ihre Zahlen und um den Kontakt mit dem Finanzamt.","Gründungsberatung: Wie mache ich mich selbstständig? Wir prüfen Ihre Idee, rechnen mit Ihnen und zeigen, wo es Geld vom Staat gibt.","Buchhaltungsservice: Rechnungen und Belege. Sie schicken uns einmal im Monat alles zu, und wir bringen Ordnung hinein.","Marketing-Agentur: Werbung in sozialen Medien. Wir drehen kurze Filme, schreiben Texte und antworten Ihren Kunden.","Druckerei: Visitenkarten in 24 Stunden. Dickes Papier, runde Ecken, viele Farben: Sie wählen, wir drucken sofort.","Rechtsanwalt: Arbeitsrecht. Wir helfen Mitarbeitern, die Streit mit ihrem Chef haben. Erstes Gespräch 50 €.","Bewerbungsfotos: professionell, in 15 Minuten. Ohne Termin. Sie bekommen die Bilder gedruckt und als Datei.","Sekretariatsservice: Telefon und Termine für Sie. Wir melden uns mit Ihrem Firmennamen und schicken Ihnen danach eine kurze Nachricht."],
 [("Ein Freund möchte ein eigenes Geschäft eröffnen und braucht Rat.","d","Asesoría de creación."),
  ("Sie arbeiten selbstständig und möchten nicht immer zu Hause arbeiten.","a","Coworking."),
  ("Ihre Kollegin wurde ungerecht gekündigt.","h","Abogado laboral."),
  ("Sie brauchen schnell neue Visitenkarten.","g","Imprenta 24 h."),
  ("Ihre Firma soll im Internet bekannter werden.","f","Marketing."),
  ("Sie verpassen viele Anrufe, weil Sie unterwegs sind.","j","Secretaría."),
  ("Sie suchen eine Putzkraft für Ihr Büro.","0","No hay.")]),
T4(1,"In einer Zeitschrift lesen Sie Kommentare zu einem Artikel über ein Tempolimit auf Autobahnen.","für ein Tempolimit",
 [("Markus, 45, Kassel","Ich fahre beruflich jeden Tag 200 Kilometer. Mit 130 km/h wäre ich zwar etwas länger unterwegs, aber viel entspannter. Die meisten Unfälle passieren doch, weil einige viel zu schnell fahren. Letzte Woche habe ich auf der A7 schon wieder zwei zerstörte Autos am Rand gesehen. Von mir aus kann die Regel morgen kommen.",True,"Estaría más relajado; menos accidentes."),
  ("Sabine, 34, Ulm","Ich verstehe die Diskussion nicht. Auf vielen Strecken gibt es ohnehin schon Begrenzungen. Wo die Straße frei ist, sollte jeder selbst entscheiden dürfen, wie schnell er fährt. Nachts um elf, wenn außer mir kaum jemand unterwegs ist, stört das doch keinen. Mein Mann sieht das übrigens ganz anders.",False,"Que cada uno decida."),
  ("Kemal, 29, Dortmund","Ein Tempolimit spart Benzin und schützt das Klima. Andere Länder haben es längst, und dort funktioniert es problemlos. Es wird Zeit, dass wir nachziehen. Meine Cousine lebt in den Niederlanden und hat sich dort längst daran gewöhnt. Sie sagt, sie komme viel ruhiger zu Hause an.",True,"Ahorra y protege el clima."),
  ("Ute, 61, Rostock","Ich fahre selten Autobahn, aber wenn, dann habe ich Angst vor den Rasern, die von hinten mit Lichthupe kommen. Eine klare Grenze für alle würde mir das Fahren erleichtern. Letztes Mal habe ich danach auf dem Parkplatz erst einmal zehn Minuten gebraucht, bis meine Hände nicht mehr gezittert haben.",True,"Una norma clara le ayudaría."),
  ("Florian, 38, München","Unsere Autobahnen gehören zu den sichersten der Welt. Das zeigt doch, dass wir keine neuen Regeln brauchen. Mehr Kontrollen von Lkw wären viel sinnvoller. Auf meiner Strecke überholen sie sich ständig gegenseitig, und dahinter stehen alle. Darum sollte sich die Politik kümmern.",False,"No hacen falta nuevas reglas."),
  ("Jana, 23, Leipzig","Ich habe gerade meinen Führerschein gemacht und finde das schnelle Fahren eigentlich spannend. Trotzdem: Wenn ein Limit Leben rettet, ist mein Spaß weniger wichtig. Ein Freund meines Bruders ist letztes Jahr verunglückt, weil jemand mit 200 von hinten kam. Seitdem denke ich anders darüber.",True,"Si salva vidas, a favor."),
  ("Herbert, 70, Bonn","Jetzt wollen sie uns auch noch das letzte Stück Freiheit nehmen. Ich fahre seit fünfzig Jahren ohne Unfall – auch mit 180. Zu meiner Tochter nach Bremen brauche ich so nur drei Stunden. Wer langsamer fahren möchte, darf das ja gern tun, rechts ist Platz genug.",False,"Le quitan libertad.")]),
T4(2,"In einem Online-Forum diskutieren Leserinnen und Leser, ob Hausaufgaben in der Grundschule abgeschafft werden sollen.","für die Abschaffung von Hausaufgaben",
 [("Petra, 41, Kiel","Meine Tochter sitzt jeden Nachmittag zwei Stunden an den Aufgaben und weint oft. Kinder brauchen nach der Schule Zeit zum Spielen. Lernen sollte in der Schule passieren. Letzte Woche haben wir deshalb sogar den Geburtstag ihrer Freundin verpasst. So kann das nicht weitergehen.",True,"Aprender en la escuela; tiempo para jugar."),
  ("Thomas, 52, Lehrer, Göttingen","Ohne Übung zu Hause vergessen viele Kinder schnell, was sie gelernt haben. Kurze Aufgaben von zwanzig Minuten halte ich für sinnvoll. Das merke ich jedes Jahr nach den Sommerferien, wenn wir das Einmaleins fast von vorn beginnen müssen.",False,"Sin práctica se olvida."),
  ("Aylin, 36, Essen","Nicht alle Eltern können ihren Kindern helfen. Hausaufgaben machen die Unterschiede zwischen den Familien nur größer. Deshalb sollte man darauf verzichten. Ich selbst bin erst mit zwölf nach Deutschland gekommen und konnte meinen Eltern keine einzige Frage stellen. Das wünsche ich keinem Kind.",True,"Aumentan las diferencias."),
  ("Robert, 45, Erfurt","Ich habe als Kind auch Hausaufgaben gemacht, und es hat mir nicht geschadet. Kinder lernen dabei, selbstständig zu arbeiten. Bei uns gab es Aufgaben gleich nach dem Mittagessen, danach war der Nachmittag frei. Das hat gut funktioniert.",False,"Enseñan a trabajar solo."),
  ("Mia, 16, Schülerin, Mainz","In meiner Grundschule gab es eine Hausaufgabenzeit in der Schule mit Betreuung. Das war super, weil ich zu Hause dann wirklich frei hatte. So sollte es überall sein. Wir haben uns gegenseitig geholfen, und wenn etwas schwer war, kam eine Lehrerin. Um vier war dann alles fertig.",True,"Mejor en la escuela."),
  ("Gerda, 67, Oma, Trier","Ich hole meinen Enkel oft ab und sehe, wie müde er ist. Trotzdem glaube ich, dass ein bisschen Lesen und Rechnen zu Hause wichtig ist. Wir machen das meistens zusammen am Küchentisch, mit einem Glas Kakao. Nach einer Viertelstunde sind wir fertig, das schafft jeder.",False,"Algo en casa es importante."),
  ("Lukas, 33, Freiburg","Studien zeigen, dass Hausaufgaben in der Grundschule kaum etwas bringen. Warum halten wir dann daran fest? Weg damit. Mein Sohn soll am Nachmittag Fußball spielen oder sich auch einmal langweilen dürfen. Dabei lernt er mehr als mit dem fünften Arbeitsblatt.",True,"No sirven; fuera.")]),
T4(3,"Eine Zeitung fragt: Sollen Supermärkte auch sonntags öffnen dürfen?","für Sonntagsöffnung",
 [("Nadine, 27, Hamburg","Ich arbeite Schicht und habe unter der Woche kaum Zeit. Am Sonntag einzukaufen wäre für mich eine große Erleichterung. Im Moment stehe ich am Samstagabend mit hundert anderen müden Menschen an der Kasse. Das macht wirklich keinen Spaß.",True,"Le facilitaría la vida."),
  ("Wolfgang, 58, Verkäufer, Hannover","Ich arbeite schon samstags bis 20 Uhr. Der Sonntag ist der einzige Tag, den ich mit meiner Familie verbringen kann. Den möchte ich nicht verlieren. Letzten Sonntag waren wir mit den Enkeln im Zoo. Wer sagt meiner Frau, dass das bald nicht mehr geht?",False,"Quiere el domingo libre."),
  ("Elif, 31, Köln","In anderen Ländern ist das ganz normal. Niemand muss am Sonntag einkaufen, aber wer möchte, sollte die Möglichkeit haben. Bei meinen Verwandten in Izmir gehen die Leute nach dem Frühstück zusammen in die Läden, und danach trinken sie Tee. Mir gefällt das.",True,"Debería existir la opción."),
  ("Pfarrer Klaus, 64, Passau","Eine Gesellschaft braucht gemeinsame Ruhezeiten. Wenn alles immer geöffnet ist, gibt es keinen Tag mehr, an dem alle zur Ruhe kommen. Ich meine damit nicht nur die Kirche. Auch der Fußballverein und der Chor finden kaum noch einen Termin, an dem alle können.",False,"Hace falta descanso común."),
  ("Svenja, 22, Studentin, Jena","Ehrlich gesagt vergesse ich ständig etwas und muss dann zur Tankstelle, wo alles doppelt so teuer ist. Ich fände es praktisch, wenn wenigstens einige Läden sonntags offen wären. Letztes Mal habe ich dort für Butter und Nudeln fast zehn Euro bezahlt. Als Studentin tut mir das richtig weh.",True,"Sería práctico."),
  ("Dieter, 49, Ladenbesitzer, Celle","Für kleine Geschäfte wie meins wäre das das Ende. Ich kann nicht sieben Tage arbeiten, und die großen Ketten würden uns die letzten Kunden wegnehmen. Meine Frau und ich stehen von Montag bis Samstag selbst im Laden. Angestellte können wir uns nicht leisten.",False,"Sería el fin de las tiendas pequeñas."),
  ("Monika, 55, Gießen","Der Sonntag ist bei uns Familientag mit Ausflügen. Einkaufen kann man an sechs Tagen genug. Ich sehe keinen Grund für eine Änderung. Wenn man am Freitag kurz in den Kühlschrank schaut und eine Liste macht, fehlt am Wochenende auch nichts.",False,"No ve razón para cambiar.")]),
T4(4,"In einem Magazin geht es um die Frage: Soll Fleisch teurer werden, damit die Tiere besser leben?","für höhere Fleischpreise",
 [("Ralf, 50, Landwirt, Oldenburg","Ich würde meinen Tieren gern mehr Platz geben, aber bei den heutigen Preisen ist das unmöglich. Wenn die Kunden mehr bezahlen, profitieren am Ende die Tiere. Ein neuer Stall würde mich eine halbe Million Euro kosten. Mit dem, was ich heute für ein Schwein bekomme, schaffe ich das nie.",True,"Más precio, mejor para los animales."),
  ("Simone, 39, Bochum","Ich habe drei Kinder und muss genau rechnen. Für Familien wie uns wäre Fleisch dann ein Luxus. Das finde ich ungerecht. Wer gut verdient, merkt ein paar Euro mehr gar nicht. Bei uns gäbe es dann eben gar keinen Sonntagsbraten mehr.",False,"Injusto para familias."),
  ("Ben, 26, Berlin","Fleisch ist viel zu billig. Ein Kilo Hähnchen für drei Euro – da kann etwas nicht stimmen. Lieber weniger Fleisch essen, dafür besseres. Ich kaufe seit einem Jahr nur noch einmal im Monat ein Stück beim Bauern. Das kostet mehr, schmeckt aber auch ganz anders.",True,"Demasiado barato."),
  ("Hildegard, 72, Regensburg","Wir haben früher auch nur sonntags Fleisch gegessen, und es war etwas Besonderes. Ich hätte nichts dagegen, wenn es wieder so wäre. Meine Mutter hat aus den Resten am Montag noch eine Suppe gekocht. Weggeworfen wurde bei uns nichts.",True,"No le importaría."),
  ("Andreas, 44, Wuppertal","Höhere Preise allein helfen den Tieren nicht. Das Geld landet bei den Supermärkten. Wir brauchen strengere Gesetze, keine teureren Würste. Ein Bekannter von mir hat einen Hof und bekommt heute kaum mehr als vor zehn Jahren, obwohl im Laden alles teurer geworden ist.",False,"Mejor leyes que precios."),
  ("Leonie, 19, Vegetarierin, Tübingen","Ich esse kein Fleisch, aber ich finde, wer es isst, sollte den echten Preis zahlen. Auch die Umwelt leidet unter der Massentierhaltung. In meiner WG sind wir da unterschiedlicher Meinung, aber sogar mein Mitbewohner, der jeden Tag Wurst isst, gibt mir recht.",True,"Pagar el precio real."),
  ("Jürgen, 61, Metzger, Fulda","Meine Kunden kaufen schon jetzt weniger. Wenn es noch teurer wird, fahren sie über die Grenze zum Einkaufen. Das hilft niemandem. Dann muss ich schließen, und meine vier Mitarbeiter verlieren ihre Stelle. Den Betrieb hat schon mein Großvater geführt.",False,"Comprarían fuera.")]),
T4(5,"Eine Stadtzeitung fragt ihre Leser: Soll die Innenstadt autofrei werden?","für eine autofreie Innenstadt",
 [("Claudia, 37, Münster","Seit unsere Straße für Autos gesperrt ist, spielen die Kinder draußen und die Cafés haben Tische auf dem Gehweg. Das sollte in der ganzen Innenstadt so sein. Früher kannte ich nur die Familie von gegenüber. Jetzt sitzen wir im Sommer abends mit der halben Straße zusammen.",True,"Su calle mejoró."),
  ("Erwin, 74, Paderborn","Ich kann nicht mehr gut laufen. Wenn ich nicht mehr mit dem Auto in die Stadt fahren darf, komme ich zu keinem Arzt mehr. Der Bus hält zu weit weg, und mit meinem Stock brauche ich für 300 Meter eine Viertelstunde. An uns Alte denkt mal wieder niemand.",False,"No podría ir al médico."),
  ("Tim, 30, Fahrradkurier, Bremen","Jeden Tag sehe ich, wie gefährlich es für Radfahrer zwischen den Autos ist. Weniger Autos bedeuten mehr Sicherheit und bessere Luft. Letzten Monat hat mich ein Lieferwagen beim Abbiegen übersehen. Mein Rad war kaputt, und ich hatte großes Glück.",True,"Más seguridad."),
  ("Karin, 48, Boutique-Besitzerin, Lübeck","Viele meiner Kundinnen kommen aus den Dörfern mit dem Auto. Ohne Parkplätze bleiben sie weg und kaufen im Internet. Schon während der Baustelle im letzten Sommer habe ich ein Drittel weniger verkauft. Noch einmal halte ich das nicht durch.",False,"Perdería clientas."),
  ("Yusuf, 35, Mannheim","Ich war skeptisch, als man es bei uns ausprobiert hat. Aber nach einem Jahr muss ich sagen: Die Stadt ist ruhiger und schöner geworden. Ich will nicht zurück. Nur am Anfang war es etwas schwierig, bis man wusste, wo man parken kann. Jetzt steige ich am Rand in die Straßenbahn um.",True,"Ha cambiado de opinión."),
  ("Brigitte, 56, Heilbronn","Eine Fußgängerzone ist schön, aber eine ganze Innenstadt ohne Autos? Lieferanten, Handwerker, Taxis – das funktioniert einfach nicht. Als bei mir das Wasser durch die Decke kam, war ich froh, dass der Installateur direkt vor der Tür parken konnte.",False,"No funciona."),
  ("Max, 21, Student, Konstanz","Mit guten Bussen und Leihfahrrädern braucht in der Stadt niemand ein eigenes Auto. Die Straßen gehören den Menschen. Ich habe meins vor zwei Jahren verkauft und es bisher nur einmal vermisst, als ich ein Sofa abholen musste.",True,"Las calles para la gente.")]),
T4(6,"In einer Zeitschrift diskutieren Leser darüber, ob man in Restaurants Trinkgeld geben sollte.","für Trinkgeld",
 [("Sandra, 25, Kellnerin, Düsseldorf","Ohne Trinkgeld könnte ich meine Miete nicht bezahlen. Der Lohn in der Gastronomie ist niedrig, und das Trinkgeld zeigt mir, dass die Gäste zufrieden waren. An einem guten Samstag bringe ich 60 Euro extra nach Hause. Am schönsten ist es, wenn jemand dazu noch etwas Nettes sagt.",True,"Lo necesita."),
  ("Holger, 47, Würzburg","Ich finde, Restaurants sollten ihre Mitarbeiter anständig bezahlen. Warum soll ich als Gast dafür verantwortlich sein? Ich gebe aus Prinzip nichts. Beim Bäcker oder in der Apotheke lege ich ja auch nichts extra auf den Tisch, obwohl man mich dort freundlich berät.",False,"Por principio no da."),
  ("Ingrid, 66, Bamberg","Für einen guten Service gebe ich gern zehn Prozent. Das gehört für mich zur Höflichkeit. Mein Mann hat früher selbst als Kellner gearbeitet. Er weiß, wie weh die Füße nach zehn Stunden tun.",True,"Cortesía."),
  ("Paul, 29, Aachen","Ich runde normalerweise auf. Wenn die Bedienung aber unfreundlich ist, gibt es natürlich nichts. Trinkgeld muss man sich verdienen. Neulich hat uns ein junger Mann so nett beraten, dass ich ihm fünf Euro mehr gegeben habe. Er hat sich sehr gefreut.",True,"Lo da si el servicio es bueno."),
  ("Lisa, 33, Stuttgart","Ich habe in Japan gelebt, wo Trinkgeld als unhöflich gilt. Seitdem finde ich das System hier seltsam. Ein fairer Preis auf der Karte wäre ehrlicher. Beim Bezahlen muss ich jedes Mal rechnen und überlegen, ob es zu wenig oder zu viel ist. Das ist mir unangenehm.",False,"Prefiere precio justo."),
  ("Hans, 59, Koch, Augsburg","In der Küche sehen wir vom Trinkgeld meistens nichts. Es geht nur an den Service. Solange das so ist, halte ich nichts davon. Dabei stehen wir am Herd und schwitzen, damit der Teller pünktlich an den Tisch kommt. Gerecht finde ich das nicht.",False,"Injusto con la cocina."),
  ("Melanie, 40, Wiesbaden","Kleine Gesten machen den Alltag freundlicher. Ich gebe auch dem Friseur und dem Taxifahrer etwas. Vor Weihnachten bekommt auch der Paketbote einen Schein und eine Tafel Schokolade. Er trägt schließlich das ganze Jahr meine Pakete hoch.",True,"Gestos amables.")]),
T4(7,"Ein Online-Magazin fragt: Sollen Handys an Schulen ganz verboten werden?","für ein Handyverbot an Schulen",
 [("Frank, 46, Schulleiter, Kassel","Seit wir die Handys morgens einsammeln, reden die Schüler in der Pause wieder miteinander. Es gibt weniger Streit und weniger Mobbing. Auf dem Hof stehen jetzt wieder zwei Tischtennisplatten, und beide sind immer besetzt. Von mir aus bleibt das für immer so.",True,"Han mejorado las pausas."),
  ("Lea, 15, Schülerin, Halle","Wir lernen im Unterricht doch auch mit Apps. Ein komplettes Verbot ist altmodisch. Man sollte lieber lernen, vernünftig damit umzugehen. Wenn ein Wort fehlt, schlage ich es schnell nach. Und in der Pause höre ich Musik, das hilft mir gegen den Stress.",False,"Aprender a usarlo."),
  ("Martina, 42, Mutter, Potsdam","Ich möchte meinen Sohn erreichen können, wenn etwas passiert. Ein Verbot macht mir Sorgen. Im Herbst ist er mit dem Fahrrad gestürzt und konnte mich gleich anrufen. Ohne Telefon hätte er lange allein dort gesessen.",False,"Quiere poder localizarlo."),
  ("Osman, 38, Lehrer, Gelsenkirchen","Die Kinder können sich kaum noch konzentrieren, weil ständig etwas vibriert. Ich bin froh über jede Stunde ohne Handy. Letzten Dienstag war das Netz ausgefallen. Es war die beste Stunde seit Wochen, alle haben mitgemacht.",True,"Concentración."),
  ("Greta, 17, Schülerin, Lüneburg","Am Anfang fand ich das Verbot an unserer Schule schrecklich. Inzwischen genieße ich die Pause ohne Bildschirm. Ehrlich gesagt bin ich jetzt dafür. Mit zwei Mädchen aus der Parallelklasse spiele ich jetzt jeden Tag Karten. Vorher kannte ich nicht einmal ihre Namen.",True,"Ahora a favor."),
  ("Stefan, 51, Vater, Saarbrücken","Das Problem ist nicht die Schule, sondern was die Kinder zu Hause machen. Ein Verbot in der Schule ändert daran gar nichts. Mein Sohn legt sein Gerät um acht Uhr morgens ab und holt am Nachmittag alles nach. Da müssen wir Eltern etwas tun.",False,"No cambia nada."),
  ("Doris, 63, Rentnerin, Siegen","In der Schule soll gelernt werden. Telefonieren und spielen kann man danach. Ich verstehe nicht, warum man darüber überhaupt diskutiert. Zu meiner Zeit gab es im Sekretariat ein Telefon. Wenn wirklich etwas passiert ist, hat das völlig gereicht.",True,"En la escuela se aprende.")]),
T4(8,"In einer Zeitung lesen Sie Meinungen zur Frage: Sollen Großstädte Ferienwohnungen für Touristen verbieten?","für ein Verbot von Ferienwohnungen",
 [("Anna, 32, Berlin","Ich suche seit einem Jahr eine Wohnung. In meinem Haus sind vier Wohnungen nur für Touristen. Das kann nicht richtig sein. Bei der letzten Besichtigung standen achtzig Leute im Treppenhaus. Und abends sehe ich dann bei uns die leeren Fenster.",True,"Faltan pisos."),
  ("Georg, 55, Vermieter, Dresden","Ich vermiete meine kleine Wohnung an Feriengäste und bessere damit meine Rente auf. Warum sollte der Staat mir das verbieten? Ich habe dafür dreißig Jahre gespart. Mit meinen Gästen gab es noch nie Ärger, die meisten kommen sogar wieder.",False,"Complementa su pensión."),
  ("Kathrin, 44, Hamburg","Nachts rollen ständig Koffer durch das Treppenhaus und ich kenne meine Nachbarn nicht mehr. Ich bin froh, dass unsere Stadt jetzt strenge Regeln hat. Seit dem Sommer wohnt über mir endlich wieder eine Familie. Neulich haben sie mir Kuchen gebracht, so etwas gab es lange nicht mehr.",True,"Contenta con las reglas."),
  ("Mehmet, 28, Reisender, Bielefeld","Hotels sind für Familien oft zu teuer. Ferienwohnungen machen Reisen für viele erst möglich. Ein Verbot wäre ein Fehler. Mit zwei kleinen Kindern brauche ich eine Küche und eine Waschmaschine. In einem Hotelzimmer hätten wir das nicht.",False,"Viajar sería caro."),
  ("Sophie, 36, Frankfurt","Man muss nicht alles verbieten. Wer ein Zimmer in seiner eigenen Wohnung vermietet, schadet niemandem. Nur ganze Wohnungen sollte man nicht dauerhaft an Touristen geben. Meine Nachbarin macht das so, wenn ihr Sohn an der Uni ist. Sie freut sich über die Gesellschaft und das Geld.",False,"No prohibirlo todo."),
  ("Werner, 67, München","Die Mieten sind hier so hoch, dass meine Kinder weggezogen sind. Jede Wohnung, die zurück auf den Markt kommt, hilft. Meine Enkel sehe ich deshalb nur noch alle zwei Monate. Früher haben sie um die Ecke gewohnt.",True,"Cada piso ayuda."),
  ("Laura, 24, Studentin, Heidelberg","In meiner Straße wohnen kaum noch Menschen, nur noch Gäste. Wohnungen sind zum Wohnen da – das sollte ein Gesetz klarmachen. Der Bäcker hat schon zugemacht, dafür gibt es jetzt drei Läden mit Postkarten. Ich finde das traurig.",True,"Las viviendas para vivir.")]),
T4(9,"Ein Magazin fragt: Sollte jeder Mensch einmal im Leben ein soziales Jahr machen müssen?","für ein Pflichtjahr",
 [("Rainer, 60, Kiel","Ich habe damals Zivildienst im Krankenhaus gemacht und dort mehr gelernt als in der Schule. Allen jungen Menschen würde das guttun. Einer der Patienten, ein alter Lehrer, hat mir das Schachspielen beigebracht. An ihn denke ich heute noch oft.",True,"Aprendió mucho."),
  ("Emma, 18, Abiturientin, Ulm","Ich will nach der Schule direkt studieren. Wer sich engagieren will, kann das freiwillig tun. Zwang ist der falsche Weg. Ich gebe seit zwei Jahren Kindern im Nachbarhaus Nachhilfe, ganz ohne Gesetz. Einen Studienplatz habe ich auch schon.",False,"Mejor voluntario."),
  ("Sabine, 49, Pflegerin, Leipzig","In der Pflege fehlen überall Leute. Junge Helfer könnten uns entlasten und gleichzeitig sehen, wie wichtig dieser Beruf ist. Unsere letzte Helferin war neunzehn und konnte am Anfang kaum jemanden ansprechen. Heute macht sie bei uns eine Ausbildung.",True,"Ayudaría en cuidados."),
  ("Jonas, 22, Rostock","Ein Jahr ohne richtigen Lohn? Viele müssen Geld verdienen, um ihre Familie zu unterstützen. Für die wäre das unfair. Meine Mutter ist allein und arbeitet Teilzeit. Ohne mein Gehalt könnten wir die Wohnung nicht behalten.",False,"Injusto para quien necesita ingresos."),
  ("Elke, 53, Lehrerin, Kassel","Viele meiner Schüler wissen nach dem Abschluss nicht, was sie wollen. Ein Jahr in einem sozialen Bereich hilft bei der Orientierung. Ich fände es gut, wenn alle das machen müssten. Letztes Jahr haben sechs aus meiner Klasse ihr Studium nach wenigen Monaten abgebrochen. Etwas mehr Erfahrung hätte ihnen geholfen.",True,"Ayuda a orientarse."),
  ("Moritz, 30, Augsburg","Ein Pflichtjahr kostet den Staat Milliarden. Das Geld sollte man lieber in bessere Löhne für Pflegekräfte stecken. Dann würden auch genug Leute diesen Beruf lernen wollen, und man müsste niemanden dazu zwingen.",False,"Mejor pagar a profesionales."),
  ("Fatma, 41, Duisburg","Mein Sohn hat freiwillig ein Jahr in einer Behindertenwerkstatt gearbeitet und ist viel reifer geworden. Trotzdem: Er hat es gewollt, das war das Entscheidende. Pflicht halte ich für falsch. Sein Freund ist nur mitgegangen, weil seine Eltern das wollten, und war nach drei Wochen wieder zu Hause.",False,"Lo decisivo fue que quiso.")]),
T4(10,"In einem Forum geht es um die Frage, ob man Kindern ein eigenes Smartphone vor dem 12. Lebensjahr geben sollte.","für ein Smartphone vor 12",
 [("Nina, 35, Mutter, Bonn","Meine Tochter fährt allein mit dem Bus zur Schule. Mit dem Handy kann sie mich anrufen, wenn etwas ist. Das beruhigt mich sehr. Im letzten Winter ist der Bus einfach nicht gekommen. Sie hat mich sofort angerufen, und ich war in zehn Minuten da.",True,"Le tranquiliza."),
  ("Dr. Weber, 50, Kinderarzt, Köln","Ich sehe immer mehr Kinder mit Schlafproblemen und schlechten Augen. Vor zwölf brauchen Kinder kein Smartphone, ein einfaches Telefon reicht. Manche kommen morgens in meine Praxis und haben bis Mitternacht Videos gesehen. Den Eltern ist das oft gar nicht klar.",False,"Basta un móvil simple."),
  ("Tobias, 40, Vater, Erlangen","Alle in der Klasse haben eins. Wenn mein Sohn keins hat, ist er ausgeschlossen. Ich habe ihm mit zehn eins gekauft, mit klaren Regeln. Nach acht Uhr abends liegt es bei uns in der Küche, und neue Spiele sehen wir uns zuerst zusammen an. Das klappt.",True,"Le compró uno."),
  ("Christa, 64, Oma, Marburg","Kinder sollen draußen spielen und auf Bäume klettern. Die Bildschirme kommen später noch früh genug. Mein Enkel hat letzten Sommer mit mir ein Baumhaus gebaut. Da hat er nicht ein einziges Mal nach dem Tablet gefragt.",False,"Que jueguen fuera."),
  ("Lina, 13, Schülerin, Hagen","Ich habe meins mit elf bekommen und nutze es vor allem für die Schule und um mit meiner Oma zu telefonieren. Ich verstehe nicht, warum Erwachsene so viel Angst davor haben. Mein Vater schaut übrigens viel öfter auf sein Telefon als ich. Darüber redet aber komischerweise niemand.",True,"No entiende el miedo."),
  ("Sven, 43, Lehrer, Gera","Was Kinder im Internet sehen, können Eltern kaum kontrollieren. Ich rate allen Eltern, so lange wie möglich zu warten. In meiner fünften Klasse hat neulich jemand ein schlimmes Video herumgeschickt. Zwei Kinder konnten danach nicht schlafen.",False,"Esperar lo más posible."),
  ("Hanna, 29, Medienpädagogin, Mainz","Ein Verbot hilft nicht. Kinder müssen den Umgang lernen, und das geht am besten früh und mit Begleitung durch die Eltern. In meinen Kursen sitzen Achtjährige mit ihren Müttern und machen zusammen kleine Filme. Beide Seiten lernen dabei sehr viel.",True,"Aprender pronto con ayuda.")]),
T4(11,"Eine Zeitschrift fragt: Ist Homeoffice die Zukunft der Arbeit?","für Homeoffice",
 [("Julia, 34, Grafikerin, Leipzig","Ich spare jeden Tag anderthalb Stunden Fahrzeit und kann mich zu Hause viel besser konzentrieren. Ins Büro gehe ich nur noch, wenn es nötig ist. Mittags gehe ich eine Runde um den See, und danach bin ich wieder frisch. Meine Entwürfe sind seitdem deutlich besser geworden.",True,"Ahorra tiempo y se concentra."),
  ("Bernd, 57, Abteilungsleiter, Bochum","Ideen entstehen beim Kaffee in der Küche, nicht in Videokonferenzen. Seit alle zu Hause arbeiten, fehlt meinem Team der Zusammenhalt. Zwei neue Kollegen habe ich nach einem halben Jahr noch nie persönlich getroffen. So kann man keine gute Abteilung führen.",False,"Falta cohesión."),
  ("Selin, 28, Frankfurt","Meine Wohnung ist klein, ich arbeite am Küchentisch und abends kann ich nicht abschalten. Für mich ist das keine Lösung. Neben dem Computer steht noch das Geschirr vom Frühstück. Ich freue mich inzwischen auf jeden Tag, an dem ich hinausdarf.",False,"No puede desconectar."),
  ("Martin, 42, Vater, Freiburg","Endlich kann ich meine Kinder von der Schule abholen. Die Arbeit erledige ich trotzdem – nur eben zu anderen Zeiten. Meine Tochter hat neulich gesagt, dass ich jetzt viel öfter lache. Mehr muss man dazu eigentlich nicht sagen.",True,"Concilia con familia."),
  ("Gisela, 60, Buchhalterin, Kassel","Ich war skeptisch, aber nach zwei Jahren muss ich sagen: Es funktioniert. Ich möchte nie wieder fünf Tage die Woche ins Büro. Meine jüngeren Kollegen haben mir am Anfang mit der Technik geholfen. Jetzt erkläre ich es schon den anderen.",True,"Funciona."),
  ("Philipp, 25, Berufsanfänger, Hamburg","Als Neuer lerne ich am meisten, wenn ich erfahrenen Kollegen zuschaue. Zu Hause fühle ich mich allein gelassen. Wegen einer kleinen Frage ruft man niemanden an. Also sitze ich manchmal eine Stunde vor einem Problem, das im Büro in zwei Minuten gelöst wäre.",False,"Se siente solo."),
  ("Ahmed, 39, Programmierer, Nürnberg","Unsere Firma hat ihr Büro verkleinert und das Geld in bessere Technik gesteckt. Alle sind zufriedener. Ich glaube, so wird es überall kommen. Einmal im Monat treffen wir uns alle zum Essen, das reicht völlig. Ein Kollege wohnt inzwischen sogar in Portugal.",True,"Así será en todas partes.")]),
T4(12,"In einer Zeitung lesen Sie Leserbriefe zum Thema: Sollen Kinder im Kindergarten eine Fremdsprache lernen?","für Fremdsprachen im Kindergarten",
 [("Carla, 33, Erzieherin, Darmstadt","In unserer Kita singen wir englische Lieder und spielen Spiele. Die Kinder haben riesigen Spaß und lernen ganz nebenbei. Letzte Woche hat ein vierjähriger Junge auf dem Spielplatz bis zwanzig gezählt, und zwar auf Englisch. Die Eltern haben gestaunt.",True,"Aprenden jugando."),
  ("Volker, 48, Vater, Cottbus","Kinder sollen im Kindergarten spielen, nicht lernen. Für Schule ist später noch genug Zeit. Meine Kleine baut im Sand stundenlang Straßen und Brücken. Das ist für mich genau das Richtige in diesem Alter.",False,"Que jueguen."),
  ("Irina, 37, Mutter, Bremen","Mein Sohn wächst mit Russisch und Deutsch auf. Noch eine Sprache wäre für ihn zu viel. Er sollte erst einmal Deutsch richtig lernen. Zu Hause mischt er schon jetzt oft beide Sprachen in einem Satz. Das ist lustig, aber in der Schule wird es schwierig.",False,"Sería demasiado."),
  ("Prof. Lange, 55, Sprachforscherin, Potsdam","Kleine Kinder lernen Sprachen so leicht wie nie wieder. Es wäre schade, diese Zeit nicht zu nutzen. In unseren Gruppen haben Dreijährige neue Laute nach wenigen Wochen ohne Mühe nachgesprochen. Erwachsene schaffen das kaum noch.",True,"Es la mejor edad."),
  ("Kai, 30, Vater, Kiel","Ich spreche selbst schlecht Englisch und habe das immer bereut. Wenn meine Tochter früh anfängt, hat sie es später leichter. Im letzten Urlaub musste ich im Hotel mit Händen und Füßen erklären, dass die Dusche kaputt ist. Das soll ihr nicht passieren.",True,"Le será más fácil."),
  ("Renate, 62, Erzieherin, Zwickau","Uns fehlt schon jetzt Personal für das Wichtigste. Woher sollen die Englischlehrer kommen? Das ist unrealistisch. Letzten Monat war ich an vier Tagen allein mit zwanzig Kindern. Da bin ich froh, wenn alle ihre Schuhe finden.",False,"No es realista."),
  ("Daniel, 41, Wien","Bei uns in der Kita gibt es eine Erzieherin aus England. Die Kinder verstehen sie nach ein paar Monaten ohne Probleme. Ich kann das nur empfehlen. Meine Tochter sagt morgens jetzt zu unserem Kater „good morning“. Druck gibt es dabei überhaupt keinen.",True,"Lo recomienda.")]),
T4(13,"Ein Stadtmagazin fragt: Sollen Hunde in Restaurants erlaubt sein?","für Hunde in Restaurants",
 [("Petra, 50, Hundebesitzerin, Köln","Mein Hund liegt ruhig unter dem Tisch und stört niemanden. Wenn er nicht mitdarf, gehe ich eben nicht essen. Die meisten Gäste merken erst beim Aufstehen, dass er da war. Allein zu Hause lassen kann ich ihn nicht, dann jault er.",True,"Su perro no molesta."),
  ("Mario, 44, Restaurantbesitzer, Dortmund","Bei uns sind Hunde willkommen. Wir stellen sogar Wassernäpfe auf. Viele Gäste kommen gerade deshalb zu uns. Eine Stammkundin feiert hier sogar jedes Jahr den Geburtstag ihres Pudels. Beschwerden hatte ich in acht Jahren nur zwei.",True,"Son bienvenidos."),
  ("Sarah, 27, Allergikerin, Essen","Ich bekomme sofort Atemprobleme, wenn ein Hund in der Nähe ist. Ich möchte in Ruhe essen können. Neulich musste ich nach zehn Minuten gehen und habe mein Essen in einer Schachtel mitgenommen. Das ist doch nicht normal.",False,"Alergia."),
  ("Klaus, 68, Ludwigshafen","Wo gegessen wird, haben Tiere nichts verloren. Das ist eine Frage der Hygiene. Beim letzten Mal hat sich so ein Tier direkt neben meinem Teller geschüttelt. Mir war der Appetit vergangen.",False,"Higiene."),
  ("Vanessa, 35, Bielefeld","Auf der Terrasse finde ich Hunde in Ordnung, aber im Innenraum nicht. Da sitzt man zu eng zusammen. In meinem Lieblingslokal bin ich einmal fast über eine Leine gefallen, als ich zur Toilette wollte. Drinnen sollte es verboten bleiben.",False,"Dentro no."),
  ("Jens, 39, Kellner, Rostock","Die meisten Hunde benehmen sich besser als manche Kinder. Ich habe noch nie Probleme mit einem Hund gehabt. Ein alter Schäferhund kommt jeden Freitag und legt sich immer in dieselbe Ecke. Ohne ihn würde mir etwas fehlen.",True,"Se portan bien."),
  ("Ulrike, 58, Hannover","In Frankreich und Italien ist das ganz normal. Ich verstehe nicht, warum wir hier so streng sind. In Lyon hat der Kellner meinem Dackel Wasser gebracht, bevor ich selbst etwas zu trinken hatte. Das war wunderbar.",True,"Normal en otros países.")]),
T4(14,"In einem Forum diskutieren Leser: Sollte das Rauchen auf Spielplätzen und an Bushaltestellen verboten werden?","für ein Rauchverbot im Freien",
 [("Mandy, 31, Mutter, Magdeburg","Auf dem Spielplatz finde ich ständig Zigarettenstummel im Sand. Mein Kleiner steckt alles in den Mund. Ein Verbot ist dringend nötig. Letzten Sommer habe ich an einem einzigen Nachmittag elf Stück eingesammelt. Neben der Rutsche, wohlgemerkt.",True,"Colillas en la arena."),
  ("Horst, 63, Raucher, Wuppertal","Drinnen darf man schon nirgends mehr rauchen, jetzt auch noch draußen? Irgendwann reicht es. Ich stehe schon bei minus fünf Grad vor der Kneipe, damit sich niemand beschwert. Mehr kann man von mir nicht verlangen.",False,"Ya basta."),
  ("Tanja, 40, Ärztin, Mainz","Auch im Freien ist Passivrauchen schädlich, wenn man dicht nebeneinander steht, zum Beispiel an der Haltestelle. Ich unterstütze das Verbot. In meiner Praxis habe ich viele Kinder mit Husten. Manche Mütter erzählen, dass sie auf dem Schulweg jeden Tag im Rauch stehen.",True,"Lo apoya."),
  ("Rolf, 52, Nichtraucher, Kassel","Ich rauche selbst nicht, aber ich finde, man kann nicht alles verbieten. Ein bisschen Rücksicht würde reichen. Wenn mich jemand stört, sage ich freundlich Bescheid. Bisher ist jeder ohne Streit ein Stück weitergegangen.",False,"Basta con respeto."),
  ("Lena, 20, Studentin, Gießen","Wer rauchen will, kann ein paar Meter zur Seite gehen. Das ist doch keine große Sache. Ich wäre froh über klare Regeln. Dann müsste ich nicht jeden Morgen überlegen, ob ich etwas sagen soll oder lieber still bleibe und mich ärgere.",True,"Reglas claras."),
  ("Günter, 70, Halle","Wer soll das denn kontrollieren? Die Polizei hat Wichtigeres zu tun. Solche Gesetze stehen nur auf dem Papier. In unserer Straße darf man auch nicht parken, und es stehen trotzdem jeden Tag fünf Autos dort.",False,"No se puede controlar."),
  ("Eva, 45, Erzieherin, Ulm","Kinder ahmen Erwachsene nach. Wenn sie überall Raucher sehen, halten sie das für normal. Deshalb gehören Zigaretten nicht auf den Spielplatz. Neulich haben zwei Mädchen in meiner Gruppe mit Stiften gespielt, dass sie rauchen. Da war ich richtig erschrocken.",True,"Los niños imitan.")]),
T4(15,"Eine Zeitung fragt: Sollen Museen keinen Eintritt mehr kosten?","für freien Eintritt in Museen",
 [("Felix, 24, Student, Göttingen","Für Studenten sind 15 Euro pro Museum viel Geld. Kultur sollte für alle zugänglich sein, nicht nur für die, die es sich leisten können. Letztes Jahr war ich deshalb nur ein einziges Mal in einer Ausstellung, und zwar mit einer geschenkten Karte.",True,"Cultura para todos."),
  ("Dr. Krämer, 58, Museumsdirektorin, Stuttgart","Ohne Eintrittsgelder könnten wir keine großen Ausstellungen mehr zeigen. Ich halte das für unrealistisch. Allein der Transport und die Versicherung der Bilder kosten uns oft mehr als hunderttausend Euro. Wer soll das bezahlen?",False,"Sin ingresos no hay exposiciones."),
  ("Birgit, 46, Lehrerin, Chemnitz","In London sind viele Museen kostenlos, und sie sind voll mit Familien und Schulklassen. Das wünsche ich mir auch für uns. Mit meiner Klasse habe ich dort drei Museen an drei Tagen besucht. Zu Hause reicht das Geld gerade für eins im Jahr.",True,"Lo desea."),
  ("Norbert, 66, Rentner, Braunschweig","Was nichts kostet, ist nichts wert. Ein kleiner Eintritt zeigt, dass Kunst einen Wert hat. In meinem Verein war es genauso: Zu den kostenlosen Vorträgen haben sich viele angemeldet, aber nur die Hälfte ist gekommen.",False,"Lo gratis no se valora."),
  ("Aisha, 33, Mutter, Offenbach","Mit drei Kindern gehen wir selten ins Museum, weil es zu teuer ist. Ein freier Sonntag im Monat wäre schon ein Anfang – aber ganz kostenlos wäre natürlich am besten. Mein Ältester malt sehr gern und fragt mich oft, wann wir wieder zu den großen Bildern gehen.",True,"Lo mejor, gratis."),
  ("Matthias, 37, Leverkusen","Die Steuerzahler bezahlen schon genug. Wer ins Museum will, soll auch dafür bezahlen. Ich interessiere mich für Motorräder, und mein Hobby bezahlt mir auch niemand. So einfach ist das für mich.",False,"Que pague quien va."),
  ("Charlotte, 29, Künstlerin, Weimar","Museen gehören uns allen. Sie sollten offen sein wie Bibliotheken oder Parks. Als Kind bin ich nach der Schule oft allein hineingegangen, weil es damals bei uns nichts kostete. Ohne das wäre ich heute keine Malerin.",True,"Abiertos como parques.")]),
T4(16,"In einer Zeitschrift lesen Sie Kommentare zum Thema: Sollte man im Urlaub aufs Fliegen verzichten?","für den Verzicht aufs Fliegen",
 [("Jakob, 26, Freiburg","Ich bin letztes Jahr mit dem Zug nach Italien gefahren. Die Reise war Teil des Urlaubs, und ich hatte ein gutes Gewissen. Fliegen will ich nicht mehr. In Verona habe ich mit einer Familie aus Kassel Karten gespielt, bis der nächste Zug kam. Wir schreiben uns heute noch.",True,"No quiere volar más."),
  ("Silke, 43, Hannover","Mit zwei Wochen Urlaub kann ich nicht zwei Tage im Zug sitzen. Ich fliege einmal im Jahr und spare dafür an anderer Stelle. Zu Hause fahre ich mit dem Rad zur Arbeit und esse kaum Fleisch. Auf die Woche auf Kreta möchte ich aber nicht verzichten.",False,"Vuela una vez al año."),
  ("Erik, 51, Pilot, Frankfurt","Natürlich verdiene ich mein Geld mit dem Fliegen. Aber ehrlich: Für kurze Strecken innerhalb Deutschlands sollte niemand mehr ins Flugzeug steigen. Ich selbst nehme zu meinen Eltern nach Köln immer die Bahn und bin von Tür zu Tür sogar schneller.",True,"Nadie debería volar en trayectos cortos."),
  ("Maria, 38, Augsburg","Meine Familie lebt in Brasilien. Soll ich meine Mutter nie wieder sehen? Solche Forderungen kann nur stellen, wer alle Verwandten in der Nähe hat. Wir sehen uns sowieso nur alle zwei Jahre. Beim letzten Abschied hat sie lange am Flughafen gewunken.",False,"Su familia está lejos."),
  ("Lotte, 19, Bremen","Ich mache bei einer Klimagruppe mit. Wir haben uns alle vorgenommen, fünf Jahre lang nicht zu fliegen. Es geht – man muss nur wollen. Letzten Sommer waren wir mit Zelten und Rädern an der Weser unterwegs. Einen schöneren Urlaub hatte ich noch nie.",True,"Se puede."),
  ("Wilhelm, 72, Bad Homburg","Ich habe mein Leben lang gearbeitet. Jetzt möchte ich die Welt sehen, solange ich noch kann. Ein schlechtes Gewissen habe ich dabei nicht. Im Frühjahr geht es nach Neuseeland, davon habe ich schon als junger Mann geträumt. Mit dem Schiff wäre ich ein halbes Jahr unterwegs.",False,"Quiere ver el mundo."),
  ("Paula, 34, Dresden","Seit wir Kinder haben, machen wir Urlaub an der Ostsee oder in den Bergen. Das ist entspannter als jeder Flug, und die Kinder lieben es. Ich vermisse das Fliegen nicht. Einmal saßen wir mit dem Baby sechs Stunden am Flughafen fest. Danach hat mein Mann gesagt: Nie wieder.",True,"No lo echa de menos.")]),
T4(17,"Ein Online-Magazin fragt: Sollen Schulnoten abgeschafft werden?","für die Abschaffung von Noten",
 [("Susanne, 45, Grundschullehrerin, Kiel","Bei uns bekommen die Kinder bis zur vierten Klasse ausführliche Berichte statt Noten. Sie lernen mit mehr Freude und haben weniger Angst. Am Ende jedes Halbjahres spreche ich mit jedem Kind darüber, was gut war. Viele kommen richtig gern zu diesem Gespräch.",True,"Aprenden con más alegría."),
  ("Herr Brandt, 59, Personalchef, Essen","Wenn ich Bewerbungen lese, brauche ich Zahlen, die man vergleichen kann. Ohne Noten wäre das unmöglich. Auf eine Stelle melden sich bei uns oft zweihundert junge Leute. Ich habe pro Mappe ungefähr drei Minuten Zeit.",False,"Necesita comparar."),
  ("Leon, 16, Schüler, Würzburg","Ich lerne nur für die Note und vergesse danach alles. Das ist doch nicht der Sinn der Schule. Vor zwei Wochen hatte ich in Geschichte eine Eins. Frag mich heute, wann der Krieg war, und ich weiß es nicht mehr.",True,"Solo aprende para la nota."),
  ("Anja, 39, Mutter, Bochum","Eine Zwei oder eine Vier versteht jeder sofort. Lange Texte über mein Kind lese ich ehrlich gesagt nicht gern. In der Schule meiner Nichte gibt es so etwas. Meine Schwester muss nach jedem Brief bei der Lehrerin nachfragen, was gemeint ist.",False,"Prefiere números."),
  ("Paulina, 22, Lehramtsstudentin, Jena","Eine Note sagt nichts darüber, was ein Kind schon kann und was es noch üben muss. Wir brauchen bessere Rückmeldungen. In meinem Praktikum habe ich zu jeder Arbeit drei Sätze geschrieben. Die Kinder haben sie sofort gelesen und nachgefragt.",True,"No informan bien."),
  ("Dieter, 64, Rentner, Lübeck","Im Leben wird man auch ständig bewertet. Kinder müssen lernen, damit umzugehen. Mir hat eine Fünf in Latein damals sehr geholfen. Danach habe ich mich nämlich endlich hingesetzt und gelernt.",False,"La vida también evalúa."),
  ("Mira, 14, Schülerin, Hamm","Ich bin schlecht in Mathe und habe jedes Mal Bauchschmerzen vor der Arbeit. Ohne Noten hätte ich vielleicht mehr Mut, Fragen zu stellen. In Kunst sagt unser Lehrer uns nur, was wir noch versuchen können. Da melde ich mich in jeder Stunde.",True,"Tendría más valor.")]),
T4(18,"In einer Zeitung lesen Sie Meinungen zur Frage: Soll es in Kantinen einen fleischfreien Tag geben?","für einen fleischfreien Tag",
 [("Oliver, 36, Ingenieur, Ingolstadt","Ich esse gern Fleisch, aber einmal pro Woche verzichten tut niemandem weh. Unsere Kantine macht das seit einem Jahr, und das vegetarische Essen ist richtig gut. Letzten Donnerstag gab es Linsencurry, und ich habe mir sogar das Rezept geben lassen. Meine Kinder wollten auch davon.",True,"No hace daño a nadie."),
  ("Heike, 52, Sachbearbeiterin, Gera","Ich möchte selbst entscheiden, was auf meinen Teller kommt. Von der Firma lasse ich mir das nicht vorschreiben. Ich bin über fünfzig und weiß selbst, was mir guttut. An so einem Tag würde ich mir ein Brot von zu Hause mitbringen.",False,"Quiere decidir ella."),
  ("Samuel, 28, Koch, Mannheim","Für uns in der Küche ist das eine schöne Herausforderung. Wir probieren neue Rezepte aus, und die Kollegen sind oft überrascht, wie lecker es ist. Neulich hat ein Kollege dreimal nachgefragt, ob in der Soße wirklich keine Wurst war. Das war für mich das schönste Lob.",True,"Reto positivo."),
  ("Rüdiger, 61, Bauarbeiter, Kassel","Wer den ganzen Tag schwer arbeitet, braucht ein ordentliches Stück Fleisch. Salat macht mich nicht satt. Um halb sechs stehe ich auf, um sieben bin ich auf dem Gerüst. Da kann mir keiner mit Tofu kommen.",False,"Necesita carne."),
  ("Johanna, 30, Ärztin, Münster","Die meisten Menschen essen zu viel Fleisch. Ein fester Tag ohne ist ein kleiner Schritt in die richtige Richtung. Meinen Patienten rate ich das schon lange. Viele merken nach ein paar Wochen, dass sie nachmittags nicht mehr so müde sind.",True,"Paso correcto."),
  ("Peter, 47, Betriebsrat, Wolfsburg","Lieber jeden Tag eine gute vegetarische Alternative anbieten als einen Pflichttag. Mit Zwang erreicht man nur Widerstand. Bei uns haben sich schon über hundert Kollegen beschwert, als nur darüber geredet wurde. Freiwillig geht es besser.",False,"Mejor alternativa diaria."),
  ("Amelie, 25, Studentin, Kiel","In unserer Mensa gibt es montags nur vegetarisch. Am Anfang haben einige gemeckert, jetzt ist der Montag der beliebteste Tag. Man muss inzwischen früh da sein, sonst sind die Kartoffelpuffer weg. Von mir aus könnte es so einen Tag zweimal geben.",True,"El día más popular.")]),
T4(19,"Eine Zeitschrift fragt: Sollten Rentner länger arbeiten dürfen, wenn sie wollen?","für längeres Arbeiten im Alter",
 [("Heinz, 68, Schreiner, Bayreuth","Ich arbeite noch drei Tage in der Woche in meiner alten Werkstatt. Das hält mich fit, und die Jungen fragen mich gern um Rat. Letztens habe ich einem Lehrling gezeigt, wie man eine Treppe ohne eine einzige Schraube baut. Das steht in keinem Buch.",True,"Le mantiene en forma."),
  ("Gabriele, 63, Krankenschwester, Bremen","Nach vierzig Jahren Schichtdienst bin ich körperlich am Ende. Ich zähle die Tage bis zur Rente. Meine Knie machen nicht mehr mit, und nachts schlafe ich schlecht. Wer von längerer Arbeit redet, sollte eine Woche mit mir tauschen.",False,"Cuenta los días."),
  ("Matthias, 35, Personalberater, Köln","Uns fehlen überall Fachkräfte. Wer möchte, sollte ohne Hindernisse weiterarbeiten können. Das hilft allen. Letztes Jahr wollte ein erfahrener Ingenieur bei einem Kunden bleiben, aber die Formulare haben ihn verrückt gemacht. Das ist doch schade.",True,"Faltan profesionales."),
  ("Ilse, 70, Rentnerin, Erfurt","Ich habe genug gearbeitet und genieße jetzt meine Enkel und meinen Garten. Mir fehlt nichts. Morgens trinke ich in Ruhe meinen Kaffee, dann gehe ich zu meinen Tomaten. Das sollte jeder so machen können.",False,"Disfruta su jubilación."),
  ("Hakan, 45, Mönchengladbach","Mein Vater ist nach der Rente plötzlich krank geworden, weil ihm die Aufgabe fehlte. Ich finde es gut, wenn ältere Menschen weitermachen können. Er war Busfahrer und kannte jeden Fahrgast mit Namen. Zu Hause saß er dann nur noch vor dem Fernseher.",True,"Les da una tarea."),
  ("Svenja, 27, Arbeitssuchende, Halle","Ich finde seit Monaten keine Stelle. Wenn die Älteren nicht gehen, bleibt für uns Junge nichts übrig. Letzte Woche habe ich wieder eine Absage bekommen. Die Stelle macht jetzt der Mann, der eigentlich im Mai aufhören wollte.",False,"No quedan puestos para jóvenes."),
  ("Elisabeth, 66, Ärztin, Heidelberg","Ich arbeite noch zwei Tage in einer Praxis auf dem Land. Ohne mich müssten die Patienten 40 Kilometer fahren. Natürlich mache ich weiter, solange ich gesund bin. Seit drei Jahren suchen wir einen Nachfolger, aber von den jungen Kollegen möchte leider keiner aufs Dorf ziehen.",True,"Sigue mientras esté sana.")]),
T4(20,"In einem Forum geht es um die Frage: Sollen Feuerwerke an Silvester verboten werden?","für ein Feuerwerksverbot",
 [("Corinna, 41, Tierärztin, Celle","In der Silvesternacht kommen jedes Jahr Hunde und Katzen in Panik zu uns. Manche laufen weg und werden überfahren. Ich bin klar für ein Verbot. Letztes Jahr haben wir bis fünf Uhr morgens gearbeitet. Einen kleinen Terrier konnten wir leider nicht mehr retten.",True,"Por los animales."),
  ("Manfred, 55, Saarlouis","Das Feuerwerk um Mitternacht ist eine alte Tradition. Ein Abend im Jahr – das muss man aushalten können. Mein Nachbar übt das ganze Jahr Trompete, und ich sage auch nichts. Ein bisschen Toleranz gehört zum Zusammenleben.",False,"Tradición."),
  ("Ronja, 23, Studentin, Kiel","Ich finde Feuerwerk schön, aber die Böller auf der Straße sind gefährlich. Ein großes Feuerwerk von der Stadt für alle wäre die beste Lösung. Letztes Mal ist so ein Ding direkt vor meinen Füßen explodiert, und ich konnte eine Stunde lang schlecht hören. Privat sollte man das nicht mehr dürfen.",True,"Mejor uno organizado por la ciudad."),
  ("Dennis, 33, Feuerwehrmann, Gelsenkirchen","In keiner Nacht haben wir so viele Einsätze wie an Silvester. Verletzte Hände, brennende Balkone – das muss nicht sein. Meine eigene Tochter hat Silvester noch nie mit mir gefeiert, weil ich immer Dienst habe. Von mir aus kann damit Schluss sein.",True,"Demasiadas emergencias."),
  ("Erika, 74, Gotha","Als Kind habe ich mit meinem Vater Raketen angezündet. Das sind meine schönsten Erinnerungen. Das möchte ich meinen Enkeln nicht wegnehmen. Wir standen immer am selben Hügel, und meine Mutter hatte eine Kanne Punsch dabei. Letztes Jahr stand ich dort mit den Kleinen.",False,"Bonitos recuerdos."),
  ("Lars, 46, Händler, Paderborn","Für Geschäfte wie meins ist das Feuerwerk ein wichtiger Teil des Umsatzes. Ein Verbot würde Arbeitsplätze kosten. Ich verkaufe nur geprüfte Ware und berate jeden Kunden. Von dem Geld aus diesen drei Tagen bezahle ich die Miete bis März.",False,"Costaría empleos."),
  ("Miriam, 37, Mutter, Augsburg","Am Neujahrsmorgen liegt überall Müll, und die Luft ist schlechter als an jedem anderen Tag. Wir können doch auch ohne Knallerei feiern. Letztes Jahr haben wir mit den Nachbarn Laternen aufgehängt und zusammen gesungen. Die Kinder reden heute noch davon.",True,"Se puede celebrar sin.")]),
T5(1,"Benutzungsordnung der Stadtbibliothek","""
1. Ausleihe: Mit einem gültigen Leseausweis können Sie bis zu 20 Medien gleichzeitig ausleihen. Der Ausweis kostet für Erwachsene 15 Euro im Jahr; Kinder und Jugendliche bis 18 Jahre zahlen nichts. Bitte bringen Sie zur Anmeldung Ihren Personalausweis mit. Der Leseausweis ist persönlich und darf nicht an andere Personen weitergegeben werden.
2. Leihfrist: Bücher können Sie vier Wochen behalten, DVDs und Spiele eine Woche. Eine Verlängerung ist zweimal möglich, online oder an der Theke, wenn kein anderer Leser das Medium vorbestellt hat. Aktuelle Zeitungen und Lexika bleiben im Haus und können nur im Lesesaal gelesen werden.
3. Gebühren: Bei verspäteter Rückgabe zahlen Sie pro Medium und Öffnungstag 0,20 Euro. Ab einer offenen Summe von 10 Euro ist keine weitere Ausleihe möglich. Eine Erinnerung per E-Mail schicken wir Ihnen zwei Tage vor Ablauf der Frist, wenn Sie uns Ihre Adresse gegeben haben.
4. Verlust und Beschädigung: Verlorene oder beschädigte Medien müssen Sie ersetzen. Bitte versuchen Sie nicht, Schäden selbst zu reparieren, sondern melden Sie diese an der Theke. Unsere Mitarbeiter sagen Ihnen dann, was das Medium kostet oder ob es repariert werden kann.
5. Arbeitsplätze: Die Computerarbeitsplätze im ersten Stock können Sie für zwei Stunden pro Tag reservieren. Essen ist in den Räumen nicht erlaubt; Getränke in verschlossenen Flaschen sind erlaubt. Bitte telefonieren Sie nur im Eingangsbereich und stellen Sie Ihr Handy im Lesesaal auf lautlos.
""","Sie sind neu in der Stadt und möchten die Stadtbibliothek benutzen.",
 [("Wer bekommt den Leseausweis kostenlos?",["Leser unter 18 Jahren.","Alle neuen Leser im ersten Jahr.","Leser, die mehr als 20 Medien ausleihen."],"Niños y jóvenes hasta 18 no pagan."),
  ("Eine DVD …",["dürfen Sie sieben Tage behalten.","können Sie leider nicht verlängern.","müssen Sie vorbestellen."],"DVDs: una semana."),
  ("Was passiert, wenn Sie 12 Euro Gebühren nicht bezahlt haben?",["Sie können nichts mehr ausleihen.","Ihr Ausweis wird gesperrt und kostet neu 15 Euro.","Sie dürfen nur noch Bücher ausleihen."],"A partir de 10 € no se presta más."),
  ("Ein Buch ist beim Lesen kaputtgegangen. Was sollen Sie tun?",["Es an der Theke melden.","Es selbst kleben.","Ein neues Buch kaufen und abgeben."],"No repararlo; avisar en el mostrador.")]),
T5(2,"Hausordnung – Wohnanlage Lindenhof","""
Ruhezeiten: Von 22 bis 7 Uhr sowie an Sonn- und Feiertagen ganztägig ist auf die Nachtruhe bzw. Sonntagsruhe Rücksicht zu nehmen. Laute Arbeiten wie Bohren sind nur werktags von 8 bis 12 und von 14 bis 19 Uhr erlaubt. Wenn Sie eine Feier planen, informieren Sie bitte Ihre Nachbarn einige Tage vorher.
Treppenhaus: Das Treppenhaus wird wöchentlich abwechselnd von den Mietern gereinigt; der Plan hängt im Eingang. Fahrräder und Kinderwagen dürfen dort nicht abgestellt werden – nutzen Sie bitte den Fahrradkeller. Wer in seiner Woche verreist ist, tauscht bitte rechtzeitig mit einem anderen Mieter. Die Haustür ist ab 20 Uhr geschlossen zu halten.
Müll: Glas wird in die Container an der Straße gebracht, nicht in die Hoftonnen. Sperrmüll muss bei der Stadt angemeldet werden. Papier und Kartons gehören gefaltet in die blaue Tonne. Bitte stellen Sie nichts neben die Tonnen.
Grillen: Auf den Balkonen ist nur das Grillen mit Elektrogrills erlaubt. Für Holzkohle steht der Grillplatz im Hof zur Verfügung; bitte tragen Sie sich vorher in die Liste beim Hausmeister ein. Der Platz ist nach dem Essen sauber zu verlassen, und um 22 Uhr muss das Feuer aus sein.
Haustiere: Kleintiere sind erlaubt. Für Hunde und Katzen ist die schriftliche Zustimmung der Hausverwaltung nötig. Im Hof und im Treppenhaus sind Hunde an der Leine zu führen.
""","Sie ziehen in eine Wohnung im Lindenhof ein und lesen die Hausordnung.",
 [("Wann dürfen Sie in Ihrer Wohnung bohren?",["Am Mittwoch um 15 Uhr.","Am Sonntag um 10 Uhr.","Am Samstag um 13 Uhr."],"Días laborables 8–12 y 14–19 (13 h es pausa)."),
  ("Wo stellen Sie Ihr Fahrrad ab?",["Im Keller.","Im Treppenhaus.","Im Hof neben den Tonnen."],"Sótano de bicicletas."),
  ("Sie möchten mit Holzkohle grillen. Was müssen Sie tun?",["Sich beim Hausmeister eintragen.","Einen Elektrogrill kaufen.","Die Hausverwaltung schriftlich fragen."],"Lista del conserje."),
  ("Sie möchten eine Katze haben. Was gilt?",["Sie brauchen eine schriftliche Erlaubnis.","Das ist ohne Weiteres erlaubt.","Katzen sind verboten."],"Permiso por escrito.")]),
T5(3,"Teilnahmebedingungen – Sprachkurse der Volkshochschule","""
Anmeldung: Die Anmeldung ist online, telefonisch oder persönlich möglich und verbindlich. Sie erhalten keine Anmeldebestätigung; Sie werden nur benachrichtigt, wenn ein Kurs ausfällt oder voll ist. Sind alle Plätze vergeben, setzen wir Sie auf Wunsch auf eine Warteliste.
Bezahlung: Die Kursgebühr wird zwei Wochen vor Kursbeginn von Ihrem Konto abgebucht. Barzahlung ist nicht möglich. Studierende, Rentner und Arbeitssuchende erhalten gegen Nachweis 25 % Ermäßigung. Schicken Sie den Nachweis bitte zusammen mit der Anmeldung, später kann der Preis nicht mehr geändert werden. Das Lehrbuch kaufen Sie selbst.
Rücktritt: Bis zehn Tage vor Kursbeginn können Sie kostenlos zurücktreten. Danach wird die volle Gebühr fällig, außer Sie nennen eine Ersatzperson. Bitte melden Sie sich immer schriftlich ab. Es genügt nicht, der Kursleitung Bescheid zu sagen oder einfach nicht zu kommen.
Einstufung: Wenn Sie nicht wissen, welcher Kurs für Sie richtig ist, kommen Sie zur kostenlosen Beratung jeden Dienstag von 16 bis 18 Uhr. Dort machen Sie einen kurzen Test und sprechen mit einer Lehrkraft. Eine Anmeldung ist dafür nicht nötig.
Zertifikat: Eine Teilnahmebescheinigung erhalten Sie, wenn Sie mindestens 80 % der Termine besucht haben. Sie wird Ihnen nach dem letzten Termin per Post zugeschickt. Fällt eine Stunde aus, weil die Lehrkraft krank ist, wird sie später nachgeholt.
""","Sie möchten an der Volkshochschule einen Spanischkurs besuchen.",
 [("Sie haben sich angemeldet und keine Nachricht bekommen. Das bedeutet:",["Sie haben einen Platz im Kurs.","Die Anmeldung hat nicht funktioniert.","Sie müssen noch einmal anrufen."],"Solo avisan si se cancela o está lleno."),
  ("Wie bezahlen Sie den Kurs?",["Das Geld wird von Ihrem Konto genommen.","Bar am ersten Kurstag.","Per Überweisung nach Kursende."],"Domiciliación."),
  ("Fünf Tage vor Kursbeginn können Sie nicht teilnehmen. Was können Sie tun, um nicht zu zahlen?",["Eine andere Person schicken.","Kostenlos absagen.","Eine Ermäßigung beantragen."],"Persona sustituta."),
  ("Wann bekommen Sie eine Bescheinigung?",["Wenn Sie fast immer da waren.","Nach einem Test am Kursende.","Nach der Beratung am Dienstag."],"Mínimo 80 % de asistencia.")]),
T5(4,"Regeln für die Benutzung des Hallenbads","""
Eintritt: Kinder unter 7 Jahren dürfen das Bad nur in Begleitung einer Person ab 16 Jahren besuchen. Die Eintrittskarte gilt für drei Stunden; bei Überschreitung wird am Ausgang nachgezahlt. Die Kasse schließt eine Stunde vor dem Ende der Öffnungszeit. Zehnerkarten bekommen Sie günstiger und können sie auch verschenken.
Hygiene: Vor dem Baden ist gründliches Duschen ohne Badekleidung Pflicht. Straßenschuhe sind im Barfußbereich nicht erlaubt. Lange Haare sind zusammenzubinden. Badeschuhe und Handtücher können Sie an der Kasse kaufen.
Sprunganlage: Das Springen vom Drei-Meter-Brett ist nur möglich, wenn die Bademeister die Anlage geöffnet haben. Es darf immer nur eine Person auf dem Brett sein. Die Zeiten stehen auf einer Tafel am Becken. Vom Rand zu springen ist nicht erlaubt.
Bahnen: Die Bahnen 1 und 2 sind für Sportschwimmer reserviert. Hier wird im Kreis geschwommen, immer rechts. Im übrigen Becken können Sie in Ruhe baden. Mittwochs ab 18 Uhr ist das ganze Becken für Vereine reserviert.
Wertsachen: Für Wertsachen stehen kostenlose Schließfächer im Eingangsbereich bereit. Das Bad haftet nicht für Gegenstände in den Umkleiden. Den Schlüssel tragen Sie bitte am Arm. Wenn Sie ihn verlieren, kostet das 20 Euro.
Fotografieren und Filmen ist im gesamten Bad verboten. Bitte folgen Sie immer den Anweisungen unseres Personals. Wer die Regeln nicht beachtet, muss das Bad verlassen und bekommt sein Geld nicht zurück.
""","Sie gehen zum ersten Mal mit Ihrer Familie in ein Hallenbad.",
 [("Ihr Sohn ist 6. Wer muss mitkommen?",["Eine Person, die mindestens 16 ist.","Ein Elternteil.","Eine Person über 18."],"Acompañante desde 16 años."),
  ("Sie bleiben vier Stunden im Bad. Was passiert?",["Sie bezahlen beim Verlassen mehr.","Sie müssen eine neue Karte kaufen, bevor die Zeit vorbei ist.","Nichts, die Karte gilt den ganzen Tag."],"Se paga la diferencia a la salida."),
  ("Wo schwimmen Sie, wenn Sie gemütlich baden möchten?",["Nicht auf Bahn 1 oder 2.","Nur auf Bahn 1.","Auf allen Bahnen, aber rechts."],"1 y 2 reservadas a nadadores deportivos."),
  ("Wo lassen Sie Ihr Handy am besten?",["In einem Fach am Eingang.","In der Umkleide.","Beim Bademeister."],"Taquillas gratuitas en la entrada.")]),
T5(5,"Mitgliedsbedingungen – Fitnessstudio","""
Vertrag: Die Mitgliedschaft läuft mindestens zwölf Monate und verlängert sich danach automatisch um jeweils einen Monat. Sie kann mit einer Frist von einem Monat gekündigt werden; die Kündigung muss schriftlich erfolgen. Sie können uns einen Brief oder eine E-Mail schicken. Der Beitrag wird am Monatsanfang von Ihrem Konto abgebucht.
Pause: Bei Krankheit oder Schwangerschaft kann die Mitgliedschaft gegen ärztliches Attest unterbrochen werden. Die Pause wird an das Vertragsende angehängt. In dieser Zeit müssen Sie keinen Beitrag bezahlen. Für Urlaub gilt diese Regel nicht.
Kurse: Alle Gruppenkurse sind im Beitrag enthalten. Für Kurse mit begrenzter Teilnehmerzahl (z. B. Spinning) ist eine Anmeldung über die App nötig. Wer dreimal ohne Absage nicht erscheint, kann zwei Wochen lang keine Kurse buchen. Absagen können Sie bis zwei Stunden vor Beginn, ebenfalls über die App. Kommen Sie bitte pünktlich, denn nach dem Aufwärmen ist kein Einlass mehr möglich.
Training: Bitte benutzen Sie an allen Geräten ein Handtuch. Nach dem Training sind die Geräte zu reinigen. Saubere Sportschuhe sind Pflicht. Lassen Sie Ihre Tasche bitte im Schrank und nicht zwischen den Geräten.
Probetraining: Ein Probetraining ist einmal kostenlos möglich, nur nach Terminvereinbarung. Ein Trainer zeigt Ihnen dabei die wichtigsten Übungen und beantwortet Ihre Fragen. Planen Sie etwa neunzig Minuten ein.
""","Sie überlegen, Mitglied in einem Fitnessstudio zu werden.",
 [("Wie lange müssen Sie am Anfang mindestens Mitglied bleiben?",["Ein Jahr.","Einen Monat.","Bis Sie schriftlich kündigen."],"Mínimo doce meses."),
  ("Sie haben sich das Bein gebrochen. Was können Sie tun?",["Mit einer Bescheinigung vom Arzt eine Pause machen.","Sofort ohne Frist kündigen.","Die Kurse kostenlos verschieben."],"Pausa con certificado médico."),
  ("Für einen Spinningkurs …",["müssen Sie sich vorher anmelden.","müssen Sie extra bezahlen.","brauchen Sie ein Probetraining."],"Inscripción por la app."),
  ("Was passiert, wenn Sie mehrmals angemeldet sind und nicht kommen?",["Sie dürfen eine Zeit lang keine Kurse reservieren.","Sie müssen eine Gebühr bezahlen.","Ihr Vertrag wird gekündigt."],"Dos semanas sin reservar.")]),
T5(6,"Allgemeine Geschäftsbedingungen – Fahrradverleih am Bahnhof","""
Ausleihe: Für die Ausleihe benötigen Sie einen gültigen Personalausweis oder Reisepass. Kinder unter 14 Jahren können Räder nur zusammen mit einem Erwachsenen ausleihen. Wir notieren Ihren Namen und Ihre Telefonnummer. Am Wochenende sollten Sie die Räder vorher reservieren.
Preise: Ein Rad kostet 12 Euro pro Tag, ein E-Bike 25 Euro. Ab drei Tagen gibt es 10 % Rabatt. Helme verleihen wir kostenlos. Kindersitze und Taschen bekommen Sie für 3 Euro am Tag dazu. Bezahlt wird bei der Abholung, bar oder mit Karte.
Kaution: Bei der Ausleihe ist eine Kaution von 50 Euro zu hinterlegen, für E-Bikes 150 Euro. Sie erhalten die Kaution bei der Rückgabe zurück, wenn das Rad unbeschädigt ist. Bitte prüfen Sie vor der Fahrt Bremsen und Licht und zeigen Sie uns sofort, wenn etwas nicht in Ordnung ist.
Rückgabe: Die Räder sind bis 19 Uhr zurückzugeben. Eine Rückgabe außerhalb der Öffnungszeiten ist nicht möglich; in diesem Fall wird ein weiterer Tag berechnet. Wenn Sie merken, dass Sie es nicht rechtzeitig schaffen, rufen Sie uns bitte an. Die Räder müssen nicht geputzt werden.
Pannen: Bei einer Panne rufen Sie bitte unsere Servicenummer an. Reparaturen, die Sie selbst in einer Werkstatt durchführen lassen, werden nicht erstattet. Wir kommen innerhalb der Stadt zu Ihnen oder bringen Ihnen ein anderes Rad. Schließen Sie das Rad immer ab, auch bei kurzen Pausen.
""","Sie möchten im Urlaub ein Fahrrad leihen.",
 [("Was müssen Sie zur Ausleihe mitbringen?",["Einen Ausweis.","Einen Helm.","Eine Kreditkarte."],"DNI o pasaporte."),
  ("Wann bekommen Sie einen günstigeren Preis?",["Wenn Sie das Rad mehrere Tage leihen.","Wenn Sie ein E-Bike nehmen.","Wenn Sie keinen Helm brauchen."],"10 % desde tres días."),
  ("Sie bringen das Rad um 20 Uhr zurück. Was passiert?",["Sie bezahlen einen Tag mehr.","Sie verlieren die Kaution.","Sie werfen den Schlüssel in den Briefkasten."],"Se cobra otro día."),
  ("Ihr Reifen ist kaputt. Was sollen Sie tun?",["Beim Verleih anrufen.","Ihn in einer Werkstatt reparieren lassen.","Das Rad sofort zurückbringen."],"Llamar al servicio.")]),
T5(7,"Hinweise für Patientinnen und Patienten – Praxis Dr. Ahrens","""
Termine: Bitte vereinbaren Sie Termine telefonisch oder online. Ohne Termin behandeln wir nur akute Notfälle; dann müssen Sie mit längeren Wartezeiten rechnen. Bitte sagen Sie uns schon bei der Anmeldung kurz, welche Beschwerden Sie haben, damit wir genug Zeit einplanen können.
Absagen: Können Sie einen Termin nicht wahrnehmen, sagen Sie bitte spätestens 24 Stunden vorher ab. Bei wiederholtem Nichterscheinen behalten wir uns vor, keine weiteren Termine zu vergeben. So können wir den Platz an andere Patienten vergeben. Eine Nachricht auf dem Anrufbeantworter genügt.
Rezepte: Wiederholungsrezepte für Dauermedikamente können Sie telefonisch bestellen und am nächsten Werktag ab 14 Uhr abholen. Halten Sie dafür bitte den genauen Namen des Medikaments bereit. Für neue Medikamente ist immer ein Gespräch mit dem Arzt nötig.
Versichertenkarte: Bitte bringen Sie bei jedem ersten Besuch im Quartal Ihre Versichertenkarte mit. Teilen Sie uns bitte auch mit, wenn sich Ihre Adresse oder Ihre Krankenkasse geändert hat.
Telefonzeiten: Montag bis Freitag 8 bis 11 Uhr. Außerhalb dieser Zeiten ist die Praxis telefonisch nicht erreichbar; nachts und am Wochenende wenden Sie sich bitte an den ärztlichen Bereitschaftsdienst unter 116 117. Unser Urlaub und die Adresse der Vertretung stehen auf unserer Internetseite und an der Eingangstür.
""","Sie sind neu bei einer Hausarztpraxis.",
 [("Sie haben seit gestern Fieber und keinen Termin. Was gilt?",["Sie werden behandelt, müssen aber vielleicht lange warten.","Sie müssen zuerst online einen Termin machen.","Die Praxis behandelt Sie nicht."],"Urgencias sin cita, con espera."),
  ("Sie brauchen Ihre Blutdrucktabletten wieder. Was tun Sie?",["Anrufen und das Rezept am nächsten Tag holen.","Sofort in die Praxis gehen.","Einen Termin vereinbaren."],"Receta por teléfono."),
  ("Wann müssen Sie Ihre Karte zeigen?",["Beim ersten Besuch in einem Quartal.","Bei jedem Besuch.","Nur beim allerersten Besuch."],"Primera visita del trimestre."),
  ("Sie fühlen sich am Samstagabend sehr krank. Was tun Sie?",["Die 116 117 anrufen.","Die Praxis anrufen.","Bis Montag um 8 Uhr warten."],"Servicio de guardia.")]),
T5(8,"Regeln für die Teilnahme am Stadtlauf","""
Anmeldung: Die Anmeldung erfolgt ausschließlich online bis zum 30. April. Nachmeldungen am Lauftag sind nur für den 5-km-Lauf möglich und kosten 5 Euro mehr. Die Teilnahme kostet 18 Euro, darin sind Getränke an der Strecke und ein kleines Geschenk enthalten. Eine Rückzahlung ist nicht möglich.
Startnummer: Die Startnummern werden am Vortag zwischen 14 und 19 Uhr im Rathaus ausgegeben. Bringen Sie dafür die Anmeldebestätigung und einen Ausweis mit. Die Startnummer muss gut sichtbar vorne getragen werden. Wer verhindert ist, kann einen Freund mit einer schriftlichen Erlaubnis schicken.
Altersgrenzen: Für den 10-km-Lauf müssen Teilnehmer mindestens 14 Jahre alt sein. Jugendliche unter 18 brauchen eine Einverständniserklärung der Eltern. Das Formular finden Sie auf unserer Internetseite. Für Kinder unter zehn Jahren gibt es am Vormittag einen eigenen kurzen Lauf im Park.
Kleiderbeutel: Taschen können am Start abgegeben werden und stehen im Ziel zur Abholung bereit. Schreiben Sie bitte Ihre Startnummer darauf. Für Geld und Wertsachen übernehmen wir keine Verantwortung.
Abbruch: Läufer, die nach zwei Stunden das Ziel noch nicht erreicht haben, werden von der Strecke genommen. Ein Bus bringt sie zurück. Wer sich unterwegs nicht gut fühlt, wendet sich bitte sofort an unsere Helfer in den gelben Westen.
""","Sie möchten beim Stadtlauf mitlaufen.",
 [("Sie entscheiden sich erst am Lauftag. Was ist möglich?",["Die kurze Strecke laufen und mehr bezahlen.","Online noch für 10 km anmelden.","Ohne Startnummer mitlaufen."],"Solo 5 km y 5 € más."),
  ("Wann holen Sie die Startnummer ab?",["Am Tag vor dem Lauf.","Am Start, eine Stunde vorher.","Am 30. April."],"La víspera."),
  ("Ihre Tochter ist 15 und möchte 10 km laufen. Was braucht sie?",["Eine Erlaubnis der Eltern.","Nichts, sie ist alt genug.","Eine Begleitung durch einen Erwachsenen."],"Menores de 18: autorización."),
  ("Was passiert mit Ihrer Tasche?",["Sie bekommen sie am Ende der Strecke zurück.","Sie müssen sie zum Start zurückholen.","Sie bleibt im Rathaus."],"Se recoge en la meta.")]),
T5(9,"Nutzungsbedingungen – Carsharing","""
Registrierung: Für die Nutzung benötigen Sie einen Führerschein, den Sie seit mindestens einem Jahr besitzen. Die Registrierung ist kostenlos; der Führerschein wird einmalig in einer Station geprüft. Bringen Sie dafür bitte auch Ihren Personalausweis mit. Danach erhalten Sie eine Karte, mit der Sie alle unsere Autos öffnen können.
Buchung: Fahrzeuge können bis zu 30 Tage im Voraus gebucht werden. Eine Stornierung ist bis eine Stunde vor Fahrtbeginn kostenlos. Wer später absagt, bezahlt die erste Stunde. Verlängern können Sie unterwegs, wenn das Auto danach noch frei ist.
Tanken: Ist der Tank weniger als ein Viertel voll, tanken Sie bitte mit der Tankkarte im Handschuhfach. Dafür erhalten Sie eine Gutschrift von 15 Freiminuten. Die Nummer der Karte steht in der App. Strafen für falsches Parken bezahlen Sie selbst.
Rückgabe: Das Fahrzeug ist am gleichen Standort zurückzugeben, an dem die Fahrt begonnen hat. Bei verspäteter Rückgabe werden 10 Euro pro angefangene halbe Stunde berechnet. Rufen Sie uns bitte an, wenn Sie im Stau stehen, damit wir den nächsten Kunden informieren können.
Sauberkeit: Rauchen und der Transport von Tieren ohne Transportbox sind nicht gestattet. Nehmen Sie Ihren Müll mit und melden Sie Schäden schon vor der Fahrt. Vergessene Dinge heben wir vier Wochen lang auf.
""","Sie möchten in Ihrer Stadt Carsharing nutzen.",
 [("Was müssen Sie für die Anmeldung tun?",["Einmal mit dem Führerschein zu einer Station gehen.","Im Internet eine einmalige Gebühr von 30 Euro bezahlen.","Eine Probefahrt machen."],"Se revisa el carné una vez."),
  ("Sie brauchen das Auto doch nicht. Wann können Sie ohne Kosten absagen?",["Bis eine Stunde vor der Fahrt.","Bis 30 Tage vorher.","Gar nicht."],"Hasta una hora antes."),
  ("Wenn Sie tanken, …",["bekommen Sie Zeit geschenkt.","müssen Sie das Benzin selbst bezahlen.","müssen Sie den Tank ganz füllen."],"15 minutos gratis."),
  ("Wo stellen Sie das Auto nach der Fahrt ab?",["Dort, wo Sie es geholt haben.","An jeder Station in der Stadt.","Vor Ihrer Wohnung."],"Mismo lugar.")]),
T5(10,"Regeln im Kleingartenverein Sonnenblick","""
Nutzung: Mindestens ein Drittel der Gartenfläche muss für den Anbau von Obst und Gemüse genutzt werden. Das Übernachten im Gartenhaus ist nur an Wochenenden erlaubt. Auf der übrigen Fläche können Sie Blumen oder Rasen haben. Bäume dürfen nicht höher als vier Meter werden.
Gemeinschaftsarbeit: Jedes Mitglied leistet pro Jahr sechs Stunden Gemeinschaftsarbeit, zum Beispiel beim Pflegen der Wege. Wer diese Stunden nicht leistet, zahlt 15 Euro pro fehlende Stunde. Die Termine hängen ab März am Vereinshaus. Wer nicht mehr so kräftig ist, kann auch leichte Aufgaben übernehmen, zum Beispiel Kaffee kochen.
Ruhe: Rasenmähen ist werktags von 9 bis 13 und von 15 bis 19 Uhr erlaubt, samstags bis 17 Uhr, sonntags nicht. Auch andere laute Arbeiten sind nur in diesen Zeiten möglich. Musik darf im Nachbargarten nicht zu hören sein.
Wasser: Das Wasser wird im November abgestellt und im April wieder angestellt. Den Verbrauch lesen Sie bitte selbst ab und tragen ihn bis 15. Oktober in die Liste am Vereinshaus ein. Leeren Sie vor dem Winter Ihre Leitungen, damit sie bei Frost nicht kaputtgehen.
Gäste: Gäste sind willkommen. Für Feiern mit mehr als 20 Personen ist das Vereinshaus zu mieten. Es kostet 60 Euro am Tag und hat eine kleine Küche. Autos bleiben immer auf dem Parkplatz vor dem Tor.
""","Sie haben einen Kleingarten gepachtet.",
 [("Was müssen Sie in Ihrem Garten anbauen?",["Auf einem Teil Obst und Gemüse.","Nur Blumen und Rasen.","Auf der ganzen Fläche Gemüse."],"Al menos un tercio."),
  ("Sie haben im letzten Jahr nur vier Stunden mitgearbeitet. Was passiert?",["Sie bezahlen 30 Euro.","Sie müssen die Stunden nachholen.","Sie verlieren den Garten."],"2 horas × 15 €."),
  ("Wann dürfen Sie den Rasen mähen?",["Am Samstag um 16 Uhr.","Am Sonntag um 10 Uhr.","Am Montag um 14 Uhr."],"Sábado hasta las 17."),
  ("Sie möchten Ihren Geburtstag mit 30 Gästen feiern. Was tun Sie?",["Das Vereinshaus mieten.","Im Garten feiern.","Den Vorstand um Erlaubnis bitten."],"Más de 20 personas: alquilar.")]),
T5(11,"Hinweise für Gäste – Jugendherberge am See","""
Anreise: Die Zimmer sind ab 15 Uhr bezugsfertig. Gepäck können Sie schon ab 9 Uhr im Gepäckraum abstellen. Bei Anreise nach 22 Uhr informieren Sie uns bitte vorher, da die Rezeption dann nicht mehr besetzt ist. Sie bekommen dann einen Code für die Eingangstür. Für Fahrräder gibt es einen trockenen Raum hinter dem Haus.
Abreise: Am Abreisetag müssen die Zimmer bis 10 Uhr geräumt sein. Bitte ziehen Sie die Bettwäsche ab und bringen Sie sie zur Rezeption. Wenn Ihr Zug erst später fährt, dürfen Sie Ihre Taschen gern noch bei uns lassen und im Garten sitzen.
Mahlzeiten: Das Frühstück ist im Preis enthalten (7 bis 9 Uhr). Lunchpakete für Ausflüge bestellen Sie bitte bis 18 Uhr am Vortag. Ein warmes Abendessen gibt es für 9 Euro. Eigenes Essen können Sie in der Gästeküche zubereiten.
Ruhe: Ab 22 Uhr gilt Nachtruhe im ganzen Haus. Der Aufenthaltsraum ist bis Mitternacht geöffnet. Rauchen ist im ganzen Haus verboten. Für den Schlüssel bezahlen Sie 10 Euro, die Sie bei der Abreise zurückbekommen.
Mitgliedschaft: Übernachten können nur Mitglieder des Jugendherbergswerks. Eine Mitgliedschaft können Sie direkt bei der Ankunft erwerben. Sie gilt ein Jahr lang in allen Herbergen in Deutschland und in vielen anderen Ländern.
""","Sie machen mit Freunden eine Reise und übernachten in einer Jugendherberge.",
 [("Sie kommen um 11 Uhr an. Was können Sie machen?",["Ihre Taschen abgeben.","In Ihr Zimmer gehen.","Nichts, die Herberge ist geschlossen."],"Equipaje desde las 9."),
  ("Ihr Zug kommt erst um 23 Uhr an. Was sollen Sie tun?",["Vorher Bescheid sagen.","An der Rezeption klingeln.","In einem Hotel schlafen."],"Avisar antes."),
  ("Sie möchten morgen ein Lunchpaket mitnehmen. Wann bestellen Sie es?",["Heute bis zum frühen Abend.","Morgen beim Frühstück.","Bei der Ankunft."],"Hasta las 18 h del día anterior."),
  ("Sie sind kein Mitglied. Was gilt?",["Sie können bei der Ankunft Mitglied werden.","Sie dürfen nicht übernachten.","Sie zahlen pro Nacht einen höheren Preis."],"Se hace socio al llegar.")]),
T5(12,"Bedingungen für den Online-Einkauf – Möbelhaus","""
Lieferung: Kleine Artikel werden mit der Post geliefert, kostenlos ab einem Bestellwert von 50 Euro. Große Möbel liefert unsere Spedition für 49 Euro bis in die Wohnung. Den Liefertermin vereinbart die Spedition telefonisch mit Ihnen. Bitte sorgen Sie dafür, dass am vereinbarten Tag jemand zu Hause ist. Sonst müssen Sie die zweite Fahrt bezahlen.
Aufbau: Auf Wunsch bauen wir Ihre Möbel gegen eine Gebühr von 10 % des Warenwerts auf, mindestens aber für 30 Euro. Sie können den Aufbau direkt bei der Bestellung auswählen. Alte Möbel nehmen unsere Mitarbeiter leider nicht mit.
Rückgabe: Sie können Artikel innerhalb von 30 Tagen ohne Angabe von Gründen zurückgeben, wenn sie unbenutzt und nicht aufgebaut sind. Die Rücksendung kleiner Artikel ist kostenlos; große Möbel holen wir für 49 Euro ab. Bitte legen Sie die Rechnung bei und benutzen Sie die Originalverpackung. Das Geld ist nach etwa zehn Tagen wieder auf Ihrem Konto.
Mängel: Beschädigungen müssen Sie innerhalb von drei Tagen nach der Lieferung melden, am besten mit Fotos. Wir schicken Ihnen dann ein neues Teil oder machen Ihnen einen besseren Preis. Auf alle Möbel geben wir zwei Jahre Garantie.
""","Sie bestellen Möbel im Internet.",
 [("Sie bestellen Kissen für 35 Euro. Was zahlen Sie für die Lieferung?",["Versandkosten, weil Sie unter 50 Euro bleiben.","Nichts, denn die Lieferung ist bei uns immer gratis.","49 Euro."],"Gratis solo desde 50 €."),
  ("Ein Regal kostet 200 Euro. Was kostet der Aufbau?",["30 Euro.","20 Euro.","Nichts."],"10 % son 20 €, pero el mínimo es 30 €."),
  ("Sie haben einen Schrank aufgebaut und er gefällt Ihnen nicht. Was gilt?",["Sie können ihn nicht mehr zurückgeben.","Sie können ihn innerhalb von 30 Tagen zurückgeben.","Die Rückgabe kostet 49 Euro."],"Montado ya no se devuelve."),
  ("Der Tisch ist bei der Lieferung zerkratzt. Was tun Sie?",["Es schnell mit Fotos melden.","Ihn innerhalb von 30 Tagen zurückschicken.","Die Spedition anrufen."],"Avisar en tres días con fotos.")]),
T5(13,"Regeln für Studierende im Wohnheim","""
Mietzahlung: Die Miete ist bis zum dritten Werktag des Monats zu überweisen. Strom, Wasser und Internet sind in der Miete enthalten. Wer zweimal zu spät bezahlt, bekommt eine schriftliche Mahnung. Bei Problemen sprechen Sie bitte rechtzeitig mit der Verwaltung.
Küche: Jede Etage teilt sich eine Küche. Die Bewohner reinigen sie abwechselnd nach einem Plan. Lebensmittel im Kühlschrank müssen mit dem Namen beschriftet sein; unbeschriftete Lebensmittel werden freitags entsorgt. Töpfe und Teller gehören allen und müssen nach dem Kochen sofort gespült werden.
Besuch: Gäste dürfen höchstens drei Nächte hintereinander übernachten. Längere Besuche sind beim Hausmeister anzumelden. Sie sind dafür verantwortlich, dass sich Ihr Besuch an die Hausordnung hält. Ab 22 Uhr muss es auf den Fluren leise sein.
Untervermietung: Wer ein Auslandssemester macht, darf sein Zimmer untervermieten, aber nur an andere Studierende und nur mit Zustimmung der Verwaltung. Den Vertrag dafür bekommen Sie im Büro im Erdgeschoss. Für Schäden sind Sie auch in dieser Zeit verantwortlich.
Kündigung: Die Kündigung ist zum Ende eines Semesters möglich, mit einer Frist von drei Monaten. Sie muss schriftlich erfolgen. Vor dem Auszug kontrolliert der Hausmeister mit Ihnen gemeinsam das Zimmer.
""","Sie ziehen in ein Studentenwohnheim.",
 [("Was müssen Sie neben der Miete extra bezahlen?",["Nichts, alles ist inklusive.","Den Strom.","Das Internet."],"Todo incluido."),
  ("Was passiert mit Ihrem Joghurt ohne Namen?",["Er wird am Freitag weggeworfen.","Jeder darf ihn essen.","Der Hausmeister schreibt Ihnen."],"Se tira el viernes."),
  ("Ihre Schwester besucht Sie eine Woche. Was müssen Sie tun?",["Den Besuch beim Hausmeister melden.","Nichts.","Für jeden Tag eine Gebühr bezahlen."],"Más de tres noches: avisar."),
  ("Sie gehen für ein Semester nach Spanien. Was ist erlaubt?",["Das Zimmer an einen Studenten zu vermieten, wenn die Verwaltung zustimmt.","Das Zimmer ohne Erlaubnis für einige Monate an Freunde oder Verwandte zu geben.","Das Zimmer sofort zu kündigen."],"Subalquiler a estudiantes con permiso.")]),
T5(14,"Bedingungen für die Kinderbetreuung im Ferienprogramm","""
Anmeldung: Das Ferienprogramm richtet sich an Kinder von 6 bis 12 Jahren. Die Anmeldung ist wochenweise möglich und muss bis spätestens zwei Wochen vor Beginn erfolgen. Eine Woche kostet 95 Euro, Geschwister zahlen die Hälfte. Den genauen Plan mit allen Ausflügen schicken wir Ihnen per E-Mail.
Betreuungszeiten: Die Kinder werden von 8 bis 16 Uhr betreut. Eine Frühbetreuung ab 7 Uhr kann gegen einen Aufpreis von 10 Euro pro Woche gebucht werden. Bitte bringen Sie Ihr Kind bis spätestens 9 Uhr, weil die Gruppen danach oft unterwegs sind.
Verpflegung: Mittagessen ist im Preis enthalten. Bitte geben Sie Allergien bei der Anmeldung an. Ein Frühstück und Getränke geben Sie Ihrem Kind bitte mit. Denken Sie auch an Sonnencreme und an Kleidung, die schmutzig werden darf. Handys und Spielkonsolen bleiben zu Hause.
Abholung: Kinder dürfen nur von den Eltern oder von Personen abgeholt werden, die auf dem Anmeldeformular genannt sind. Soll Ihr Kind allein nach Hause gehen, brauchen wir eine schriftliche Erklärung. Wenn Sie sich verspäten, rufen Sie uns bitte sofort an.
Krankheit: Bei Krankheit wird der Beitrag nur mit ärztlichem Attest zurückerstattet. Kranke Kinder können wir nicht betreuen. Wird Ihr Kind bei uns krank, melden wir uns bei Ihnen, und Sie holen es ab.
""","Ihr Sohn soll in den Sommerferien am Ferienprogramm der Stadt teilnehmen.",
 [("Ihr Sohn soll schon um 7:30 Uhr kommen. Was gilt?",["Sie bezahlen etwas mehr.","Das ist nicht möglich.","Das ist ohne Kosten möglich."],"Desde las 7 con suplemento."),
  ("Was muss Ihr Sohn mitbringen?",["Etwas zum Frühstücken und Trinken.","Ein Mittagessen.","Nichts."],"Desayuno y bebida."),
  ("Die Nachbarin möchte Ihren Sohn abholen. Was gilt?",["Sie muss auf dem Formular stehen.","Sie muss einen Ausweis zeigen.","Das ist nicht erlaubt."],"Solo personas del formulario."),
  ("Ihr Sohn ist eine Woche krank. Wann bekommen Sie das Geld zurück?",["Wenn Sie eine Bescheinigung vom Arzt bringen.","Nie.","Immer, wenn Sie uns am selben Tag anrufen."],"Con certificado médico.")]),
T5(15,"Benutzungsordnung der Gemeinschaftswerkstatt","""
Zugang: Die Werkstatt steht allen Mitgliedern offen. Für die Benutzung der Maschinen ist eine Einweisung Pflicht; sie findet jeden ersten Samstag im Monat statt und kostet 20 Euro. Danach bekommen Sie eine Karte, auf der steht, welche Geräte Sie benutzen dürfen. Eine Mitgliedschaft kostet 15 Euro im Monat.
Öffnungszeiten: Dienstag bis Freitag 16 bis 21 Uhr, Samstag 10 bis 18 Uhr. An Feiertagen bleibt die Werkstatt geschlossen. Am Abend ist es oft voll, reservieren Sie Ihren Arbeitstisch deshalb am besten vorher online.
Material: Holz und Schrauben können Sie mitbringen oder vor Ort kaufen. Reste dürfen in der Restekiste kostenlos mitgenommen werden. Große Stücke können Sie höchstens zwei Wochen im Lager lassen. Schreiben Sie bitte Ihren Namen darauf.
Sicherheit: An den Maschinen müssen Schutzbrille und feste Schuhe getragen werden. Kinder unter 14 Jahren dürfen nur in Begleitung eines Erwachsenen und nicht an den Maschinen arbeiten. Lange Haare sind zusammenzubinden. Kleine Verletzungen melden Sie bitte sofort der Aufsicht, auch wenn sie nicht schlimm sind.
Aufräumen: Jeder räumt seinen Arbeitsplatz auf und fegt ihn, bevor er geht. Werkzeug wird an seinen Platz zurückgehängt. Ist etwas kaputt, sagen Sie bitte Bescheid. Niemand muss dafür bezahlen, wenn er ehrlich ist.
""","Sie möchten in einer offenen Werkstatt ein Regal bauen.",
 [("Was müssen Sie tun, bevor Sie die Säge benutzen?",["An einem Termin zur Einführung teilnehmen.","Ein Formular unterschreiben.","Einen Mitarbeiter fragen."],"Formación obligatoria."),
  ("Wann können Sie in der Werkstatt arbeiten?",["Am Mittwochabend.","Am Montagnachmittag.","Am Sonntagvormittag."],"Martes a viernes 16–21."),
  ("Woher bekommen Sie das Holz?",["Sie können es mitbringen oder dort kaufen.","Es ist kostenlos.","Nur aus der Restekiste neben dem Eingang."],"Traerlo o comprarlo."),
  ("Ihr Sohn (12) möchte mitkommen. Was darf er?",["Mit Ihnen kommen, aber keine Maschinen benutzen.","Allein kommen.","Mit Ihnen an der Säge arbeiten."],"Sin máquinas.")]),
T5(16,"Teilnahmebedingungen – Kochkurse","""
Anmeldung und Zahlung: Melden Sie sich bitte online an. Die Kursgebühr ist innerhalb einer Woche nach der Anmeldung zu bezahlen, sonst wird der Platz wieder freigegeben. Eine Bestätigung mit der genauen Adresse bekommen Sie per E-Mail. Die Kurse beginnen pünktlich um 18 Uhr und dauern etwa vier Stunden.
Zutaten: Alle Lebensmittel sind in der Gebühr enthalten. Getränke zum Essen werden extra berechnet. Bitte bringen Sie eine Schürze und Behälter für Reste mit. Die Rezepte erhalten Sie am Ende des Abends gedruckt.
Ernährung: Vegetarische Varianten sind bei allen Kursen möglich, wenn Sie das bei der Anmeldung angeben. Bei Allergien sprechen Sie bitte vorher mit der Kursleitung. Kinder ab zwölf Jahren können zusammen mit einem Erwachsenen teilnehmen, zahlen aber den gleichen Preis.
Absage durch Teilnehmer: Bis sieben Tage vorher erstatten wir die Gebühr abzüglich 10 Euro Bearbeitungsgebühr. Später ist keine Erstattung möglich; Sie können aber einen Gutschein für einen anderen Kurs erhalten, wenn Sie bis 48 Stunden vorher absagen. Der Gutschein ist ein Jahr gültig. Sie dürfen Ihren Platz auch einer anderen Person geben, wenn Sie uns den Namen nennen.
Absage durch die Kochschule: Bei weniger als sechs Teilnehmern kann der Kurs abgesagt werden. Sie erhalten dann den vollen Betrag zurück. Wir informieren Sie darüber spätestens zwei Tage vor dem Termin.
""","Sie möchten einen Kochkurs machen.",
 [("Was passiert, wenn Sie nach der Anmeldung zehn Tage nicht bezahlen?",["Sie verlieren Ihren Platz.","Sie zahlen eine Gebühr von 10 Euro.","Sie bezahlen bar im Kurs."],"Se libera la plaza tras una semana."),
  ("Was müssen Sie im Kurs extra bezahlen?",["Die Getränke.","Die Lebensmittel.","Die Schürze."],"Bebidas aparte."),
  ("Sie sagen drei Tage vor dem Kurs ab. Was bekommen Sie?",["Einen Gutschein.","Ihr Geld minus 10 Euro.","Nichts."],"Entre 7 días y 48 h: vale."),
  ("Es haben sich nur vier Personen angemeldet. Was kann passieren?",["Der Kurs fällt aus und Sie bekommen alles zurück.","Der Kurs wird teurer.","Sie bekommen einen Gutschein."],"Menos de seis: se cancela con reembolso.")]),
T5(17,"Regeln für die Nutzung des Gemeinschaftsraums","""
Reservierung: Der Gemeinschaftsraum im Erdgeschoss kann von allen Mietern für private Feiern reserviert werden. Die Reservierung erfolgt über die Liste beim Hausmeister, höchstens zwei Monate im Voraus. Bitte notieren Sie auch die Zahl der Gäste. Können Sie den Termin nicht nutzen, streichen Sie Ihren Namen möglichst früh wieder.
Kosten: Die Nutzung kostet 30 Euro pro Tag. Zusätzlich ist eine Kaution von 100 Euro zu zahlen, die Sie nach der Übergabe des sauberen Raums zurückerhalten. Ist etwas kaputt, wird ein Teil davon einbehalten. Beide Beträge zahlen Sie bar beim Hausmeister.
Ausstattung: Tische, Stühle und Geschirr für 40 Personen sind vorhanden. Eine Küche mit Kühlschrank und Herd darf benutzt werden. Eine Musikanlage gibt es nicht. Eigene Geräte dürfen Sie mitbringen, die Musik darf in den Wohnungen aber nicht stören.
Ende: Feiern müssen um 23 Uhr beendet sein. Danach ist der Raum bis 24 Uhr aufzuräumen. Bitte schließen Sie die Fenster, sobald es dunkel wird, und verabschieden Sie Ihre Gäste nicht laut vor dem Haus.
Schlüssel: Den Schlüssel erhalten Sie am Tag der Feier ab 10 Uhr beim Hausmeister und geben ihn am nächsten Tag bis 12 Uhr zurück. Bevor Sie gehen, schalten Sie bitte Licht und Herd aus. Ihren Müll nehmen Sie mit.
""","Sie möchten den Gemeinschaftsraum in Ihrem Haus für eine Feier nutzen.",
 [("Wie reservieren Sie den Raum?",["Sie tragen sich beim Hausmeister ein.","Sie rufen die Hausverwaltung an.","Sie reservieren online."],"Lista del conserje."),
  ("Wann bekommen Sie die 100 Euro zurück?",["Wenn Sie den Raum sauber übergeben.","Sofort nach der Feier.","Nie, denn sie gehören zur Miete für den Raum."],"Tras entregar limpio."),
  ("Sie erwarten 50 Gäste. Was müssen Sie beachten?",["Es gibt nicht für alle Geschirr und Stühle.","Sie müssen den Raum zwei Tage mieten.","Der Raum ist zu klein und darf nicht benutzt werden."],"Material para 40."),
  ("Bis wann dürfen Sie feiern?",["Bis 23 Uhr.","Bis Mitternacht.","Bis 12 Uhr am nächsten Tag."],"Fin a las 23 h.")]),
T5(18,"Informationen zum Wochenmarkt für Verkäufer","""
Standplatz: Standplätze werden für ein ganzes Jahr vergeben. Bewerbungen sind bis zum 31. Oktober für das folgende Jahr beim Ordnungsamt einzureichen. Tagesplätze werden am Markttag ab 6:30 Uhr vom Marktmeister vergeben, solange Plätze frei sind. Bringen Sie dafür bitte Ihren Gewerbeschein mit. Eine Reservierung für einzelne Tage ist nicht möglich.
Gebühren: Die Gebühr beträgt 2 Euro pro Meter Verkaufsfläche und Markttag. Strom kostet 3 Euro pro Tag extra. Die Tagesgebühr wird am Vormittag kassiert, Sie bekommen eine Quittung. Wer einen Platz für das ganze Jahr hat, bezahlt einmal im Monat.
Aufbau und Abbau: Der Aufbau ist ab 6 Uhr möglich; um 7:30 Uhr muss er abgeschlossen sein. Fahrzeuge müssen danach den Platz verlassen. Der Abbau beginnt um 13 Uhr. Kostenlose Parkplätze finden Sie hinter der Stadthalle. Bei Sturm kann der Marktmeister den Markt früher beenden.
Sauberkeit: Jeder Händler nimmt seinen Müll selbst mit. Wer seinen Platz nicht sauber hinterlässt, zahlt eine Reinigungsgebühr. Bitte benutzen Sie, wenn möglich, Papiertüten. Lebensmittel, die übrig bleiben, können Sie um 13 Uhr der Tafel geben, die mit einem Wagen vorbeikommt.
""","Sie möchten auf dem Wochenmarkt selbst gemachte Marmelade verkaufen.",
 [("Sie möchten nur einmal ausprobieren, ob sich der Verkauf lohnt. Was tun Sie?",["Am Markttag früh zum Marktmeister gehen.","Bis Oktober eine Bewerbung schicken.","Das Ordnungsamt anrufen."],"Puesto de un día."),
  ("Ihr Stand ist 3 Meter breit und Sie brauchen Strom. Was zahlen Sie pro Tag?",["9 Euro.","6 Euro.","5 Euro."],"3×2 + 3 = 9 €."),
  ("Wann muss Ihr Auto weg sein?",["Ab 7:30 Uhr.","Schon ab 6 Uhr.","Ab 13 Uhr."],"Montaje terminado a las 7:30."),
  ("Was machen Sie mit Ihrem Müll?",["Sie nehmen ihn mit nach Hause.","Sie lassen ihn am Stand.","Sie geben ihn dem Marktmeister."],"Cada uno se lo lleva.")]),
T5(19,"Teilnahmebedingungen – Stadtführungen","""
Öffentliche Führungen: Die Altstadtführung findet von April bis Oktober täglich um 11 Uhr statt, im Winter nur samstags. Treffpunkt ist der Brunnen vor dem Rathaus. Eine Anmeldung ist nicht nötig; Tickets kaufen Sie direkt bei der Stadtführerin. Die Tour dauert etwa neunzig Minuten. Bitte seien Sie zehn Minuten vorher da und ziehen Sie bequeme Schuhe an.
Preise: Erwachsene 9 Euro, Kinder ab 6 Jahren 4 Euro, Kinder unter 6 kostenlos. Mit der Gästekarte Ihres Hotels erhalten Sie 2 Euro Ermäßigung. Bezahlt wird bar. Hunde an der Leine dürfen kostenlos mitkommen.
Gruppen: Für Gruppen ab 10 Personen bieten wir private Führungen in mehreren Sprachen an. Diese müssen mindestens eine Woche vorher in der Touristeninformation gebucht werden. Möglich sind zum Beispiel Englisch, Spanisch und Polnisch. Der Preis hängt von der Größe der Gruppe ab.
Wetter: Die Führungen finden bei jedem Wetter statt. Bei Unwetter kann die Führerin die Tour abbrechen; dann erhalten Sie die Hälfte des Preises zurück. Bitte denken Sie im Sommer an Wasser und einen Hut, denn es gibt auf dem Weg nur wenig Schatten.
Barrierefreiheit: Die Altstadt hat viele Treppen. Für Rollstuhlfahrer gibt es eine eigene Route, die Sie bitte vorher anmelden. Diese ist etwas kürzer und führt durch den Schlosspark. Eine Toilette ohne Stufen befindet sich im Rathaus.
""","Sie sind im Juli als Touristin in der Stadt und möchten an einer Stadtführung teilnehmen.",
 [("Wie bekommen Sie ein Ticket?",["Sie kaufen es am Treffpunkt.","Sie buchen es eine Woche vorher.","Sie bekommen es im Hotel."],"Directamente a la guía."),
  ("Sie haben eine Gästekarte. Was kostet die Führung für Sie?",["7 Euro.","9 Euro.","4 Euro."],"9 − 2 = 7 €."),
  ("Es regnet. Was passiert?",["Die Führung findet trotzdem statt.","Sie bekommen die Hälfte zurück.","Die Führung wird verschoben."],"Con cualquier tiempo."),
  ("Ihr Vater sitzt im Rollstuhl. Was sollten Sie tun?",["Vorher Bescheid geben.","Eine private Führung buchen.","Am Brunnen nach einem Aufzug fragen."],"Ruta propia con aviso previo.")]),
T5(20,"Hinweise zur Mülltrennung – Stadtreinigung","""
Biotonne: In die braune Tonne gehören Obst- und Gemüsereste, Kaffeefilter und Gartenabfälle. Plastiktüten, auch kompostierbare, sind nicht erlaubt; bitte benutzen Sie Papiertüten. Die Tonne wird im Sommer jede Woche geleert, im Winter alle zwei Wochen. Stellen Sie sie bitte bis 6 Uhr an die Straße.
Gelbe Tonne: Hier werfen Sie Verpackungen aus Plastik, Metall und Getränkekartons ein. Die Verpackungen müssen nicht gespült werden, sollten aber leer sein. Spielzeug und andere Dinge aus Plastik, die keine Verpackung sind, gehören nicht hinein.
Papier: Kartons bitte flach zusammenfalten. Verschmutztes Papier, zum Beispiel Pizzakartons mit Essensresten, gehört in den Restmüll. Ist Ihre blaue Tonne voll, können Sie Papier auch kostenlos zum Wertstoffhof bringen.
Sperrmüll: Zweimal im Jahr holen wir kostenlos bis zu drei Kubikmeter Sperrmüll ab. Termine vereinbaren Sie online oder telefonisch. Elektrogeräte werden gesondert abgeholt. Stellen Sie die Möbel erst am Abend vorher vor das Haus. Was noch gut ist, können Sie auch im Internet verschenken.
Sondermüll: Farben, Batterien und Medikamente geben Sie bitte am Schadstoffmobil ab, das jeden ersten Mittwoch im Monat auf dem Marktplatz steht. Dort wird alles kostenlos angenommen, allerdings nur in kleinen Mengen aus privaten Haushalten. Leere Flaschen gehören in die Glascontainer.
""","Sie sind neu in Deutschland und möchten Ihren Müll richtig trennen.",
 [("Worin sammeln Sie Ihre Küchenabfälle für die braune Tonne?",["In Papiertüten.","In kompostierbaren Plastiktüten.","In gelben Säcken."],"Bolsas de papel."),
  ("Was müssen Sie mit einem leeren Joghurtbecher machen?",["Sie können ihn ungespült in die gelbe Tonne werfen.","Sie müssen ihn zuerst spülen.","Er gehört in den Restmüll."],"No hace falta lavarlo."),
  ("Wohin kommt ein fettiger Pizzakarton?",["In den Restmüll.","Ins Altpapier.","In die Biotonne."],"Papel sucio: resto."),
  ("Sie haben alte Batterien. Was tun Sie?",["Sie bringen sie zum Marktplatz.","Sie geben sie mit dem Sperrmüll ab.","Sie werfen sie in die gelbe Tonne."],"Punto móvil de residuos peligrosos.")]),
]
