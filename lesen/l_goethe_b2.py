# Goethe-Zertifikat B2 · Lesen, Modellsätze 2–20 (mismo formato que goethe-b2-lesen-1, 65 min)
# T1 foro con 4 personas a–d, 9 ítems + ejemplo · T2 texto con huecos 10–15 y frases a–h (2 sobran)
# T3 texto largo, 6 abc · T4 comentarios 22–27 y afirmaciones a–h (ejemplo + una sobra) · T5 títulos a–h para §28–30
from base import it, baraja, modelo, teil

def B2(n,t1,t2,t3,t4,t5):
    (tema1,pers,bsp1,i1)=t1; (tit2,txt2,frases,i2)=t2; (tit3,txt3,i3)=t3; (tema4,aus,(bn,btx,bl),i4)=t4; (ctx5,ues,tit5,(btx5,bl5),i5)=t5
    assert len(pers)==4 and len(i1)==9 and len(frases)==8 and len(i2)==6 and len(i3)==6 and len(aus)==8 and len(i4)==6 and len(ues)==8 and len(i5)==3
    s=n*1000+700
    A4=list("abcd"); A8=list("abcdefgh")
    tx1="\n\n".join("%s · %s\n%s"%(l,nm,tx) for l,(nm,tx) in zip(A4,pers))
    T1=teil("Teil 1","Sie lesen in einem Forum Beiträge zum Thema „"+tema1+"“. Auf welche der vier Personen (a–d) treffen die Aussagen 1 bis 9 zu? Die Personen können mehrmals gewählt werden.",
        [it(p,A4,A4.index(c),e) for p,c,e in i1],texto=tx1,beispiel=it(bsp1[0],A4,A4.index(bsp1[1]),""))
    for k in range(10,16): assert txt2.count("(%d) ___"%k)==1,k
    cs2=[c for c,e in i2]; assert len(set(cs2))==6
    T2=teil("Teil 2","Lesen Sie den Text. Welche Sätze a bis h passen in die Lücken 10 bis 15? Zwei Sätze passen nicht.",
        [it("Lücke %d"%(10+k),A8,A8.index(c),e) for k,(c,e) in enumerate(i2)],
        texto=tit2+"\n\n"+txt2+"\n\n\n"+"\n".join("%s  %s"%(l,f) for l,f in zip(A8,frases)))
    T3=teil("Teil 3","Lesen Sie den Text und die Aufgaben 16 bis 21. Welche Antwort ist richtig?",
        [baraja(p,o,0,e,s+k) for k,(p,o,e) in enumerate(i3)],texto=tit3+"\n\n"+txt3)
    L4=[l for l in A8 if l!=bl]
    cs4=[c for nm,tx,c,e in i4]; assert len(set(cs4))==6 and bl not in cs4
    tx4="Aussagen\n"+"\n".join("%s  %s"%(l,a) for l,a in zip(A8,aus))+"\n\nBeispiel · "+bn+"\n"+btx+"".join("\n\n%d · %s\n%s"%(22+k,nm,tx) for k,(nm,tx,c,e) in enumerate(i4))
    T4=teil("Teil 4","Sie lesen in einer Zeitung Kommentare zum Thema „"+tema4+"“. Welche Aussage a bis h passt zu welchem Kommentar 22 bis 27? Eine Aussage passt nicht. Die Aussage aus dem Beispiel können Sie nicht mehr wählen.",
        [it(nm.split(",")[0],L4,L4.index(c),e) for nm,tx,c,e in i4],texto=tx4,beispiel=it(bn.split(",")[0],[bl],0,""))
    L5=[l for l in A8 if l!=bl5]
    cs5=[c for tx,c,e in i5]; assert len(set(cs5))==3 and bl5 not in cs5
    tx5="Überschriften\n"+"\n".join("%s  %s"%(l,u) for l,u in zip(A8,ues))+"\n\n"+tit5+"\n\n§ 0 (Beispiel)\n"+btx5+"".join("\n\n§ %d\n%s"%(28+k,tx) for k,(tx,c,e) in enumerate(i5))
    T5=teil("Teil 5","Sie lesen "+ctx5+". Welche Überschrift a bis h passt zu welchem Paragrafen 28 bis 30? Vier Überschriften passen nicht. Die Überschrift aus dem Beispiel können Sie nicht mehr wählen.",
        [it("§ %d"%(28+k),L5,L5.index(c),e) for k,(tx,c,e) in enumerate(i5)],texto=tx5,beispiel=it("§ 0",[bl5],0,""))
    return modelo("goethe","B2",n,65,[T1,T2,T3,T4,T5])

B2_LESEN=[]
B2_LESEN+=[
B2(2,
 ("Homeoffice – Freiheit oder Falle?",
  [("Sandra, 41","Seit der Pandemie arbeite ich als Projektleiterin vier Tage pro Woche zu Hause, und zurück ins Großraumbüro möchte ich auf keinen Fall. Ich spare täglich fast zwei Stunden Pendelzeit, die ich jetzt mit meinen Kindern verbringe. Allerdings habe ich gemerkt, dass ich die Grenze zwischen Arbeit und Freizeit selbst ziehen muss: Anfangs habe ich abends um zehn noch E-Mails beantwortet. Inzwischen schalte ich den Laptop um 17 Uhr konsequent aus – auch wenn mein Chef das nicht immer gern sieht."),
   ("Jonas, 27","Ich habe meine erste Stelle mitten im Lockdown angetreten und meine Kollegen monatelang nur auf dem Bildschirm gesehen. Fachlich lief alles, aber ich hatte das Gefühl, gar nicht richtig zum Team zu gehören. Gerade als Berufsanfänger lernt man unglaublich viel, wenn man einfach zuhört, wie erfahrene Kollegen telefonieren oder Probleme lösen. Inzwischen bin ich fast jeden Tag im Büro, obwohl ich es nicht müsste. Meine WG-Küche ist außerdem kein Ort, an dem man konzentriert arbeiten kann."),
   ("Renate, 58","Als Personalchefin eines mittelständischen Unternehmens sehe ich beide Seiten. Viele Mitarbeitende sind zu Hause produktiver, das zeigen unsere Zahlen. Gleichzeitig beobachte ich, dass spontane Ideen seltener entstehen, weil man sich nicht mehr zufällig in der Kaffeeküche trifft. Wir haben uns deshalb auf zwei feste Präsenztage pro Woche geeinigt. Ehrlich gesagt war das ein Kompromiss, mit dem am Anfang niemand ganz zufrieden war – mittlerweile hat er sich aber bewährt."),
   ("Mehmet, 35","Ich bin Elektriker, für mich stellt sich die Frage gar nicht. Was mich allerdings stört, ist die Selbstverständlichkeit, mit der manche über das Thema reden, als ob alle am Schreibtisch säßen. In meiner Firma gibt es inzwischen richtig Spannungen, weil die Leute aus der Verwaltung zu Hause bleiben dürfen und wir Monteure jeden Morgen um sechs auf der Baustelle stehen. Ich fände es fair, wenn es für uns wenigstens einen Ausgleich gäbe, zum Beispiel flexiblere Arbeitszeiten.")],
  ("Wer ist für die Personalfragen einer Firma zuständig?","c"),
  [("Wer hat Schwierigkeiten gehabt, sich als Teil der Gruppe zu fühlen?","b","Jonas no se sentía parte del equipo."),
   ("Wer hat gelernt, die Arbeitszeit bewusst zu begrenzen?","a","Sandra apaga el portátil a las 17 h."),
   ("Wer fordert eine Entschädigung für Beschäftigte, die nicht zu Hause arbeiten können?","d","Mehmet pide al menos horarios flexibles como compensación."),
   ("Wer arbeitet freiwillig mehr vor Ort, als vorgeschrieben ist?","b","Va casi todos los días «obwohl ich es nicht müsste»."),
   ("Wer findet, dass bei der Arbeit zu Hause weniger neue Ideen entstehen?","c","Renate: menos ideas espontáneas sin la cocina común."),
   ("Wer berichtet von einem Konflikt zwischen Gruppen von Beschäftigten?","d","Tensiones entre administración y montadores."),
   ("Wer hat jetzt mehr Zeit für die Familie?","a","Ahorra dos horas de trayecto y las pasa con sus hijos."),
   ("Wer beschreibt eine Regelung, die erst nicht gut ankam?","c","Dos días presenciales: al principio nadie estaba contento."),
   ("Wer hat zu Hause keine geeigneten Arbeitsbedingungen?","b","La cocina del piso compartido no sirve para concentrarse.")]),
 ("Kleidung mit Vergangenheit",
  """Second-Hand-Mode hat ihr verstaubtes Image längst abgelegt. Was früher als Notlösung für Menschen mit wenig Geld galt, ist heute vor allem bei jungen Erwachsenen angesagt. (10) ___ Laut einer aktuellen Umfrage hat mehr als die Hälfte der 18- bis 29-Jährigen im letzten Jahr mindestens ein gebrauchtes Kleidungsstück gekauft.

Die Gründe sind vielfältig. Viele wollen der Umwelt zuliebe weniger Neuware kaufen, denn die Herstellung eines einzigen T-Shirts verbraucht rund 2.700 Liter Wasser. (11) ___ Wer auf Flohmärkten oder in Vintage-Läden stöbert, findet oft Einzelstücke, die niemand sonst trägt.

Auch der Handel hat den Trend erkannt. Große Modeketten haben inzwischen eigene Second-Hand-Abteilungen eingerichtet oder nehmen getragene Kleidung gegen Gutscheine zurück. (12) ___ Kritiker sprechen deshalb von „Greenwashing“: Solange die Ketten gleichzeitig jede Woche neue Kollektionen auf den Markt bringen, ändere sich am Grundproblem wenig.

Ein besonderes Phänomen sind Online-Plattformen, auf denen Privatleute ihre Kleidung direkt verkaufen. (13) ___ Manche Nutzerinnen berichten allerdings, dass sie seitdem eher mehr kaufen als früher – schließlich lässt sich alles, was nicht gefällt, ja wieder verkaufen.

Experten raten daher, den eigenen Konsum ehrlich zu überprüfen. (14) ___ Am nachhaltigsten sei immer noch das Kleidungsstück, das schon im eigenen Schrank hängt.

Ob der Boom anhält, ist offen. (15) ___ Doch selbst wenn die Begeisterung nachlässt, dürfte gebrauchte Kleidung ihren festen Platz im Markt behalten.""",
  ["Andere schätzen vor allem die Möglichkeit, sich von der Masse abzuheben.",
   "Sie sind bequem, schnell und haben den Kauf gebrauchter Ware massentauglich gemacht.",
   "Wer gebrauchte Kleidung kauft, aber genauso viel wie vorher, hat wenig gewonnen.",
   "In vielen Städten haben in den letzten Jahren neue Läden eröffnet.",
   "Ob es ihnen dabei wirklich um die Umwelt geht, wird jedoch bezweifelt.",
   "Trends in der Mode wechseln bekanntlich schnell.",
   "Die Qualität gebrauchter Kleidung ist meistens schlechter.",
   "Kleidung aus Polyester ist besonders schwer zu recyceln."],
  [("d","Tras «angesagt» se da un dato del auge: nuevas tiendas. Luego otra cifra lo confirma."),
   ("a","«Andere» contrasta con «viele» de la frase anterior; prepara «Einzelstücke»."),
   ("e","«ihnen» = las cadenas; enlaza con la crítica de «Greenwashing»."),
   ("b","«Sie» = las plataformas online; «massentauglich» explica su éxito."),
   ("c","Conecta con «Konsum ehrlich überprüfen»: comprar igual que antes no ayuda."),
   ("f","Explica por qué es incierto que dure; «Doch» introduce el contraste.")]),
 ("Wenn Maschinen Bewerbungen lesen",
  """Wer sich heute bei einem großen Unternehmen bewirbt, muss damit rechnen, dass zunächst kein Mensch seine Unterlagen liest. Immer mehr Firmen setzen Software ein, die Lebensläufe automatisch auswertet, Bewerber nach bestimmten Kriterien sortiert und eine Vorauswahl trifft. Nach Schätzungen des Bundesverbands der Personalmanager nutzt bereits jedes dritte Unternehmen mit mehr als 500 Beschäftigten solche Programme.

Die Vorteile liegen aus Sicht der Arbeitgeber auf der Hand. Auf eine ausgeschriebene Stelle melden sich oft mehrere Hundert Menschen; die Personalabteilungen kämen ohne technische Unterstützung kaum hinterher. Außerdem, so argumentieren die Hersteller, sei die Software objektiver als ein Mensch: Sie lasse sich nicht von einem Foto, einem Namen oder einer sympathischen Handschrift beeinflussen.

Genau dieses Versprechen sehen Fachleute jedoch skeptisch. „Ein Algorithmus ist nur so neutral wie die Daten, mit denen er trainiert wurde“, sagt die Informatikerin Dr. Lena Hartwig von der Universität Darmstadt. Wenn ein Unternehmen in der Vergangenheit überwiegend Männer eingestellt habe, lerne die Software daraus, dass männliche Bewerber erfolgreicher seien. Ein bekannter Technologiekonzern musste ein solches System vor einigen Jahren wieder abschalten, nachdem sich herausgestellt hatte, dass es Bewerbungen von Frauen systematisch schlechter bewertete.

Hinzu kommt ein praktisches Problem: Viele Programme suchen in den Unterlagen nach bestimmten Schlüsselwörtern. Wer seine Erfahrungen mit anderen Begriffen beschreibt als in der Stellenanzeige, fällt unter Umständen durchs Raster – selbst wenn er hervorragend qualifiziert ist. Karriereberater empfehlen deshalb, Formulierungen aus der Anzeige gezielt aufzugreifen. Ungewöhnliche Lebensläufe, etwa mit Lücken oder Quereinstiegen, haben es besonders schwer.

Rechtlich bewegen sich die Unternehmen in einem Graubereich. Die europäische Datenschutzgrundverordnung verbietet zwar Entscheidungen, die ausschließlich von Maschinen getroffen werden und Menschen erheblich betreffen. In der Praxis genügt es aber oft, dass am Ende ein Mitarbeiter die Vorschläge der Software bestätigt. Ob er die aussortierten Bewerbungen tatsächlich noch einmal ansieht, kontrolliert niemand.

Verbraucherschützer fordern daher mehr Transparenz. Bewerberinnen und Bewerber sollten zumindest erfahren, ob eine Software beteiligt war und nach welchen Kriterien sie entschieden hat. Einige Unternehmen gehen inzwischen freiwillig diesen Weg – nicht zuletzt, weil sie im Wettbewerb um Fachkräfte nicht den Ruf riskieren wollen, Menschen von Computern aussortieren zu lassen.""",
  [("Software zur Auswahl von Bewerbern wird …",["bereits von vielen großen Firmen genutzt.","vor allem von kleinen Betrieben eingesetzt.","nur für technische Berufe verwendet."],"Una de cada tres empresas con más de 500 empleados."),
   ("Die Hersteller behaupten, dass die Programme …",["weniger von Äußerlichkeiten beeinflusst werden als Menschen.","die Personalabteilungen überflüssig machen.","Fehler in Lebensläufen automatisch korrigieren."],"No les influyen foto, nombre ni letra."),
   ("Dr. Hartwig kritisiert, dass …",["die Software frühere Benachteiligungen übernehmen kann.","Frauen sich seltener bewerben als Männer.","die Programme zu teuer sind."],"Aprende de datos sesgados del pasado."),
   ("Bewerbern wird geraten, …",["Begriffe aus der Stellenanzeige zu verwenden.","Lücken im Lebenslauf zu verschweigen.","ihre Unterlagen besonders kurz zu halten."],"Retomar las formulaciones del anuncio."),
   ("Nach geltendem Recht …",["reicht es oft aus, wenn ein Mensch die Entscheidung formal bestätigt.","dürfen Firmen keine Software bei Bewerbungen einsetzen.","müssen alle aussortierten Bewerbungen überprüft werden."],"Basta con que un empleado confirme; nadie controla si las revisa."),
   ("Manche Unternehmen informieren Bewerber freiwillig, weil …",["sie um ihr Image bei Fachkräften besorgt sind.","das Gesetz es bald verlangen wird.","Verbraucherschützer sie verklagt haben."],"No quieren arriesgar su reputación en la competencia por personal cualificado.")]),
 ("Tempolimit auf Autobahnen",
  ["Ein Tempolimit würde die Zahl der schweren Unfälle senken.",
   "Die Einsparung von CO₂ wäre zu gering, um etwas zu bewirken.",
   "Ohne Kontrollen hält sich ohnehin niemand an die Regeln.",
   "Die Freiheit der Autofahrer sollte nicht eingeschränkt werden.",
   "Deutschland ist mit seiner Haltung international eine Ausnahme.",
   "Langsameres Fahren ist entspannter.",
   "Wichtiger wären Investitionen in die Bahn.",
   "Ein Tempolimit würde Arbeitsplätze in der Autoindustrie gefährden."],
  ("Ingrid, Bremen","Fast jedes Land der Welt hat eine Höchstgeschwindigkeit auf Autobahnen. Nur wir halten an der Idee fest, dass freie Fahrt zu unserer Identität gehört. Im Ausland schüttelt man darüber nur den Kopf.","e"),
  [("Klaus, Ingolstadt","Ich arbeite seit 25 Jahren bei einem Autohersteller. Unsere Premiumwagen werden weltweit gerade deshalb gekauft, weil sie auf deutschen Autobahnen schnell fahren können. Wenn dieses Argument wegfällt, sehe ich schwarz für viele Jobs in der Region.","h","Teme por los empleos en la industria."),
   ("Sophie, Leipzig","Seit ich selbst konsequent 120 fahre, komme ich viel ruhiger an. Kein ständiges Überholen, kein Drängeln – und ehrlich gesagt bin ich kaum später am Ziel als früher.","f","Conducir más despacio relaja."),
   ("Bernd, Hannover","Die Diskussion lenkt nur vom eigentlichen Problem ab. Solange Zugfahren teurer und unzuverlässiger ist als Autofahren, werden die Menschen nicht umsteigen. Da muss das Geld hin.","g","Prefiere invertir en el tren."),
   ("Aylin, Köln","Mein Bruder liegt seit einem Unfall bei Tempo 200 im Rollstuhl. Bei geringeren Geschwindigkeiten wären die Folgen nicht so schlimm gewesen. Jeder Verletzte weniger ist ein Argument.","a","Menos accidentes graves."),
   ("Matthias, Stuttgart","Erwachsene Menschen können selbst einschätzen, wie schnell sie fahren. Ich brauche keinen Staat, der mir vorschreibt, was gut für mich ist.","d","Contra limitar la libertad del conductor."),
   ("Ute, Kassel","Rechnet man nach, bringt ein Tempolimit kaum zwei Prozent der Emissionen im Verkehr. Das ist reine Symbolpolitik – für das Klima ändert sich dadurch praktisch nichts.","b","El ahorro de CO₂ sería mínimo. La c (controles) es la afirmación que sobra.")]),
 ("die Nutzungsbedingungen eines Coworking-Space",
  ["Mitgliedschaft und Tarife","Kündigung","Nutzung der Besprechungsräume","Haftung für persönliche Gegenstände","Telefonieren und Lautstärke","Gäste","Internet und Datenschutz","Reinigung"],
  "Nutzungsbedingungen · Coworking „Werkbank“",
  ("Die Mitgliedschaft kann als Tagespass, Zehnerkarte oder Monatsvertrag abgeschlossen werden. Monatsmitglieder erhalten einen eigenen Schlüssel und können die Räume rund um die Uhr nutzen.","a"),
  [("Die Konferenzräume im ersten Stock können von Mitgliedern bis zu vier Stunden pro Woche kostenlos gebucht werden. Darüber hinaus wird eine Gebühr von 15 € pro Stunde berechnet. Bitte stornieren Sie nicht benötigte Buchungen rechtzeitig.","c","Reserva de salas de reuniones."),
   ("Für Wertgegenstände, die in den Räumen zurückgelassen werden, übernimmt die Werkbank keine Verantwortung. Mitglieder können gegen eine geringe Gebühr ein abschließbares Fach mieten.","d","Responsabilidad por objetos personales. La a es trampa por la «Gebühr», pero trata de otra cosa."),
   ("Im offenen Arbeitsbereich bitten wir um Rücksicht. Längere Gespräche – auch per Video – sind ausschließlich in den Telefonkabinen zu führen. Kopfhörer werden empfohlen.","e","Llamadas y volumen.")])),
]
B2_LESEN+=[
B2(3,
 ("Ehrenamt – lohnt sich das?",
  [("Petra, 63","Nach meiner Pensionierung als Lehrerin bin ich in ein Loch gefallen. Jahrzehntelang war mein Tag durchgeplant, plötzlich hatte ich nichts mehr zu tun. Eine Freundin hat mich dann zur Tafel mitgenommen, wo wir Lebensmittel an Bedürftige verteilen. Inzwischen bin ich dreimal pro Woche dort. Manchmal ist es bedrückend zu sehen, wie viele Familien mit Kindern kommen. Aber ich habe das Gefühl, gebraucht zu werden – und das hatte mir gefehlt."),
   ("Felix, 24","Ich trainiere seit vier Jahren eine Fußballmannschaft mit Zehnjährigen. Ehrlich gesagt habe ich damit angefangen, weil ich das in meinem Lebenslauf gut gebrauchen konnte. Mittlerweile mache ich es aber aus Überzeugung. Was mich ärgert, ist, dass man als Trainer kaum Anerkennung bekommt. Wenn wir verlieren, beschweren sich die Eltern lautstark; wenn wir gewinnen, sagt keiner Danke. Ein bisschen mehr Wertschätzung würde schon helfen."),
   ("Hanna, 37","Mit zwei kleinen Kindern und einem Vollzeitjob schaffe ich kein regelmäßiges Engagement. Ich finde es aber schade, dass viele Vereine nur Leute suchen, die sich jede Woche fest verpflichten. Deshalb helfe ich bei einzelnen Projekten mit, zum Beispiel beim jährlichen Stadtlauf oder bei einer Pflanzaktion im Park. Solche flexiblen Angebote müsste es viel häufiger geben – dann würden sich bestimmt auch mehr Menschen beteiligen."),
   ("Rüdiger, 52","Ich bin seit dreißig Jahren bei der freiwilligen Feuerwehr in unserem Dorf. Ohne Leute wie uns gäbe es hier keinen Brandschutz, denn eine Berufsfeuerwehr kann sich die Gemeinde nicht leisten. Leider finden wir kaum noch Nachwuchs. Die jungen Leute ziehen zum Studium weg, und wer bleibt, pendelt oft in die Stadt und ist tagsüber nicht erreichbar. Ich fürchte, in zehn Jahren müssen wir die Wache schließen.")],
  ("Wer hat einen Beruf im Bildungsbereich ausgeübt?","a"),
  [("Wer hatte am Anfang eher eigennützige Motive?","b","Felix empezó por el currículum."),
   ("Wer wünscht sich, dass Vereine ihre Angebote anders gestalten?","c","Hanna pide ofertas flexibles."),
   ("Wer macht sich Sorgen um die Zukunft seiner Organisation?","d","Teme cerrar el cuartel en diez años."),
   ("Wer hat durch das Ehrenamt eine Lebenskrise überwunden?","a","Tras jubilarse cayó en un agujero."),
   ("Wer fühlt sich für seine Arbeit zu wenig geschätzt?","b","Nadie da las gracias."),
   ("Wer engagiert sich nur gelegentlich?","c","Proyectos sueltos al año."),
   ("Wer erlebt beim Ehrenamt auch belastende Situationen?","a","Ver a tantas familias con niños es deprimente."),
   ("Wer erklärt, warum das Ehrenamt für seinen Ort unverzichtbar ist?","d","El pueblo no puede pagar bomberos profesionales."),
   ("Wer kritisiert das Verhalten von Eltern?","b","Se quejan a gritos si pierden.")]),
 ("Lesen auf Rezept",
  """In Großbritannien können Ärztinnen und Ärzte ihren Patienten seit einigen Jahren nicht nur Medikamente, sondern auch Bücher verschreiben. (10) ___ Wer beispielsweise unter leichten Depressionen oder Angststörungen leidet, erhält eine Liste mit Ratgebern und Romanen, die er kostenlos in der Bibliothek ausleihen kann.

Inzwischen interessieren sich auch deutsche Krankenkassen für die sogenannte Bibliotherapie. (11) ___ Doch was genau bewirkt das Lesen? Psychologen gehen davon aus, dass sich Leserinnen und Leser mit den Figuren eines Romans identifizieren und so ihre eigenen Probleme aus einer gewissen Distanz betrachten können.

Hinzu kommt ein ganz einfacher Effekt: Lesen beruhigt. (12) ___ Bereits sechs Minuten mit einem Buch senken laut einer britischen Studie den Stresspegel deutlicher als ein Spaziergang oder Musikhören.

Allerdings warnen Fachleute davor, die Wirkung zu überschätzen. (13) ___ Bei schweren psychischen Erkrankungen sei professionelle Behandlung unverzichtbar; Bücher könnten diese höchstens ergänzen.

Auch die Auswahl der Bücher will gut überlegt sein. (14) ___ Ein Roman über Verlust kann für den einen tröstlich sein, für den anderen aber alte Wunden aufreißen. Deshalb arbeiten in einigen Projekten Bibliothekare und Therapeuten eng zusammen.

Für die Bibliotheken ist die Entwicklung eine Chance. (15) ___ Mit Angeboten wie der Bibliotherapie können sie zeigen, dass sie mehr sind als ein Ort, an dem man Bücher ausleiht.""",
  ["Wer sich in eine Geschichte vertieft, vergisst für eine Weile die eigenen Sorgen.",
   "Was einem Menschen hilft, kann einem anderen schaden.",
   "Die Liste der empfohlenen Bücher wird von Fachleuten zusammengestellt.",
   "Lesen ersetzt keine Therapie, betonen sie.",
   "Viele von ihnen kämpfen seit Jahren mit sinkenden Besucherzahlen.",
   "Erste Pilotprojekte laufen bereits in Hamburg und München.",
   "Bücher sind in Deutschland preisgebunden.",
   "Besonders Kinder lesen heute weniger als früher."],
  [("c","Explica el sistema antes de dar el ejemplo de la lista."),
   ("f","Tras el interés de las aseguradoras: ya hay proyectos piloto."),
   ("a","Desarrolla «Lesen beruhigt» antes del dato de la investigación."),
   ("d","«sie» = Fachleute; luego se concreta en enfermedades graves."),
   ("b","Introduce el ejemplo del duelo: a uno consuela, a otro hiere."),
   ("e","«ihnen» = las bibliotecas; la Bibliotherapie es su oportunidad.")]),
 ("Die Rückkehr der Wölfe",
  """Mehr als 150 Jahre lang galt der Wolf in Deutschland als ausgerottet. Im Jahr 2000 wurde in der Lausitz erstmals wieder ein Rudel nachgewiesen, das aus Polen eingewandert war. Heute leben nach Angaben des Bundesamts für Naturschutz wieder rund 1.600 Tiere in Deutschland, vor allem im Norden und Osten. Für Naturschützer ist das eine Erfolgsgeschichte, für viele Schäfer und Landwirte dagegen ein Albtraum.

Denn Wölfe unterscheiden nicht zwischen Reh und Schaf. Im vergangenen Jahr wurden bundesweit mehr als 4.000 Nutztiere bei Wolfsangriffen getötet oder verletzt. Zwar ersetzen die Bundesländer den Schaden, doch nur, wenn die Tiere vorschriftsmäßig geschützt waren – etwa durch Elektrozäune von mindestens 90 Zentimetern Höhe. „Die Zäune werden zwar bezuschusst, aber das Aufstellen und die tägliche Kontrolle kosten enorm viel Zeit“, klagt der Schäfer Hinrich Ahlers aus Niedersachsen. Er hält rund 600 Tiere und hat in den letzten zwei Jahren drei Angriffe erlebt.

Eine Alternative sind Herdenschutzhunde, die mit den Schafen aufwachsen und Eindringlinge vertreiben. Sie gelten als sehr wirksam, sind aber teuer in der Ausbildung und nicht unproblematisch: Wanderer, die einer Herde zu nahe kommen, werden manchmal ebenfalls als Bedrohung betrachtet. In einigen Regionen hat es deshalb bereits Beschwerden von Touristen gegeben.

Politisch ist das Thema hoch umstritten. Bauernverbände fordern, den Wolf zum Abschuss freizugeben, wenn ein Rudel wiederholt Herden angreift. Naturschutzverbände halten dagegen, dass gezielte Abschüsse das Problem verschärfen könnten: Werden erfahrene Elterntiere getötet, lernen die Jungtiere nicht, Wildtiere zu jagen, und greifen umso häufiger auf leichte Beute zurück. Seit Kurzem ist es in Ausnahmefällen erlaubt, einzelne Wölfe zu töten, die nachweislich mehrfach Schutzzäune überwunden haben.

Die Angst vieler Menschen, selbst angegriffen zu werden, halten Biologen dagegen für unbegründet. Seit der Rückkehr des Wolfes ist in Deutschland kein einziger Angriff auf einen Menschen dokumentiert. Wölfe seien von Natur aus scheu und mieden den Kontakt, erklärt die Wildbiologin Katrin Seidel. Problematisch werde es nur, wenn Tiere gefüttert würden und dadurch ihre Scheu verlören.

Wie das Zusammenleben langfristig gelingen kann, ist offen. Einig sind sich die meisten Fachleute nur in einem Punkt: Ganz verschwinden wird der Wolf nicht mehr.""",
  [("Die ersten Wölfe in Deutschland seit über hundert Jahren …",["kamen aus einem Nachbarland.","wurden von Naturschützern ausgesetzt.","lebten in Süddeutschland."],"Llegaron de Polonia."),
   ("Schäfer bekommen Geld für getötete Tiere nur, wenn …",["sie ihre Herden ausreichend gesichert haben.","sie mehr als 500 Tiere besitzen.","der Wolf eindeutig identifiziert wurde."],"Solo si estaban protegidas según la norma."),
   ("Hinrich Ahlers beklagt vor allem …",["den Arbeitsaufwand für den Schutz seiner Herde.","die hohen Kosten der Elektrozäune.","dass er keine Entschädigung bekommen hat."],"Las vallas están subvencionadas; el problema es el tiempo."),
   ("Herdenschutzhunde …",["können auch für Spaziergänger ein Problem sein.","sind billig und leicht auszubilden.","werden in Deutschland nicht eingesetzt."],"Ven a excursionistas como amenaza."),
   ("Naturschützer befürchten, dass Abschüsse …",["zu noch mehr Angriffen auf Nutztiere führen könnten.","die Wölfe aggressiver gegen Menschen machen.","verboten bleiben werden."],"Los jóvenes sin padres atacan más a presas fáciles."),
   ("Laut Katrin Seidel werden Wölfe für Menschen gefährlich, wenn …",["Menschen ihnen Futter geben.","sie in großen Rudeln leben.","sie keine Schafe mehr finden."],"Si se les alimenta pierden el miedo.")]),
 ("Handyverbot an Schulen",
  ["Ein Verbot ist nicht mehr zeitgemäß.",
   "Die Kinder können sich ohne Handy besser konzentrieren.",
   "Eltern müssen ihre Kinder im Notfall erreichen können.",
   "Die Schule sollte den richtigen Umgang mit dem Handy lehren.",
   "In den Pausen reden die Kinder wieder miteinander.",
   "Verbote machen das Handy nur noch interessanter.",
   "Mobbing über das Internet würde dadurch abnehmen.",
   "Lehrer sind nicht dafür da, Handys zu kontrollieren."],
  ("Andrea, Lehrerin, Kiel","Seit wir die Handys morgens einsammeln, hat sich auf dem Schulhof viel verändert. Statt auf Bildschirme zu starren, spielen die Kinder wieder Fußball oder unterhalten sich.","e"),
  [("Tobias, Vater, Essen","Meine Tochter fährt mit dem Bus 40 Minuten zur Schule. Wenn der ausfällt oder etwas passiert, will ich, dass sie mich anrufen kann. Alles andere ist mir egal.","c","Que los padres puedan localizar a sus hijos."),
   ("Lina, Schülerin, 16, Halle","Wir leben nun mal in einer digitalen Welt. Statt das Handy wegzusperren, sollte man uns lieber beibringen, wie man Fake News erkennt und seine Daten schützt.","d","Enseñar el uso correcto."),
   ("Jürgen, Schulleiter, Ulm","Meine Kolleginnen und Kollegen haben ohnehin genug zu tun. Sollen sie jetzt auch noch kontrollieren, ob ein Gerät in der Tasche ausgeschaltet ist? Das kann nicht unsere Aufgabe sein.","h","El profesorado no debe controlar móviles."),
   ("Mira, Psychologin, Berlin","Studien zeigen, dass allein die Anwesenheit eines Smartphones auf dem Tisch die Aufmerksamkeit verringert – selbst wenn es stumm ist. Schüler lernen effektiver, wenn das Gerät gar nicht im Raum ist.","b","Mejor concentración sin móvil."),
   ("Kevin, Schüler, 14, Bonn","Bei uns ist das Handy verboten, aber gerade deshalb holt es jeder heimlich unter dem Tisch raus. Das ist doch der Reiz an der Sache.","f","La prohibición lo hace más atractivo."),
   ("Sabine, Mutter, Freiburg","Mein Sohn wurde in einer Klassenchatgruppe monatelang beleidigt – oft während der Schulzeit. Wenn die Geräte im Schließfach liegen, haben solche Angriffe wenigstens am Vormittag Pause.","g","Menos ciberacoso. La a es la que sobra.")]),
 ("die Benutzungsordnung einer Universitätsbibliothek",
  ["Zugang und Bibliotheksausweis","Ausleihfristen","Arbeitsplätze und Gruppenräume","Essen und Trinken","Mahngebühren","Fernleihe","Kopieren und Scannen","Verlust von Medien"],
  "Benutzungsordnung · Universitätsbibliothek",
  ("Die Bibliothek steht allen Studierenden und Beschäftigten der Universität offen. Externe Nutzer können gegen eine Jahresgebühr von 20 € einen Ausweis erhalten.","a"),
  [("Bücher, die in unserem Bestand nicht vorhanden sind, können aus anderen Bibliotheken bestellt werden. Pro Bestellung wird eine Gebühr von 1,50 € erhoben. Die Lieferzeit beträgt in der Regel zwei Wochen.","f","Préstamo interbibliotecario. La e es trampa por la tasa."),
   ("In den Lesesälen sind nur verschlossene Getränkeflaschen erlaubt. Speisen dürfen ausschließlich in der Cafeteria im Erdgeschoss verzehrt werden.","d","Comer y beber."),
   ("Wird ein ausgeliehenes Buch nicht zurückgegeben oder beschädigt, muss der Nutzer die Kosten für die Wiederbeschaffung übernehmen. Zusätzlich fällt eine Bearbeitungsgebühr von 10 € an.","h","Pérdida de medios. La e (recargos por retraso) es trampa.")])),
]
B2_LESEN+=[
B2(4,
 ("Studieren im Ausland",
  [("Clara, 23","Ich habe ein Erasmus-Semester in Bologna verbracht und würde es sofort wieder tun. Natürlich war nicht alles toll: Die Uni war schlecht organisiert, und ich musste ewig auf meine Noten warten. Aber ich habe gelernt, mit Unsicherheit umzugehen und auf Leute zuzugehen. Mein Italienisch ist inzwischen so gut, dass ich nach dem Master gern in Italien arbeiten möchte."),
   ("Daniel, 26","Viele erzählen nur von Partys und Abenteuern. Bei mir war das Auslandsjahr in Kanada vor allem teuer. Das Stipendium reichte gerade für die Miete, den Rest musste ich über einen Kredit finanzieren, den ich jetzt noch abbezahle. Fachlich hat es mir viel gebracht, keine Frage. Trotzdem würde ich jedem raten, sich vorher sehr genau über die Kosten zu informieren."),
   ("Mei, 29","Ich komme aus China und studiere seit vier Jahren in Deutschland. Die ersten Monate waren hart: Ich verstand in den Vorlesungen kaum etwas und fühlte mich sehr allein. Geholfen hat mir ein Tandemprogramm, bei dem ich eine deutsche Studentin kennengelernt habe. Heute ist sie meine beste Freundin. Was mich immer noch irritiert, ist, wie wenig die Professoren hier ihre Studierenden kontrollieren – man muss sich alles selbst organisieren."),
   ("Oliver, 31","Ich war nie im Ausland, und das bereue ich manchmal. Als ich studiert habe, musste ich nebenbei arbeiten, um meine Familie zu unterstützen, und konnte mir ein Semester ohne Einkommen nicht leisten. In meinem jetzigen Job in einem internationalen Konzern merke ich, dass Kollegen mit Auslandserfahrung oft schneller befördert werden. Ich versuche jetzt, das durch Sprachkurse am Abend auszugleichen.")],
  ("Wer hat in einem nordamerikanischen Land studiert?","b"),
  [("Wer hat durch einen Austausch eine enge Freundschaft geschlossen?","c","Mei y su compañera de tándem."),
   ("Wer hat Schulden wegen des Studiums im Ausland?","b","Aún paga el préstamo."),
   ("Wer möchte später im Gastland leben?","a","Quiere trabajar en Italia."),
   ("Wer konnte aus finanziellen Gründen nicht ins Ausland gehen?","d","Tenía que trabajar para ayudar a su familia."),
   ("Wer ist von der Selbstständigkeit überrascht, die von Studierenden erwartet wird?","c","Los profesores apenas controlan."),
   ("Wer sieht im Beruf Nachteile, weil ihm Erfahrungen fehlen?","d","Los compañeros con experiencia ascienden antes."),
   ("Wer kritisiert die Verwaltung der Gasthochschule?","a","Universidad mal organizada."),
   ("Wer warnt andere davor, die Ausgaben zu unterschätzen?","b","Informarse bien de los costes."),
   ("Wer versucht, eine Lücke durch Weiterbildung zu schließen?","d","Cursos de idiomas por la noche.")]),
 ("Die Stadt als Schwamm",
  """Starkregen, überflutete Keller, vollgelaufene Unterführungen: Was früher als Jahrhundertereignis galt, erleben deutsche Städte inzwischen fast jeden Sommer. (10) ___ Gleichzeitig leiden dieselben Städte in Hitzeperioden unter Trockenheit, und Bäume vertrocknen.

Eine Lösung für beide Probleme verspricht das Konzept der „Schwammstadt“. (11) ___ Statt Regenwasser so schnell wie möglich in die Kanalisation abzuleiten, soll es dort gespeichert werden, wo es fällt.

Dafür gibt es eine ganze Reihe von Maßnahmen. Begrünte Dächer nehmen Wasser auf und geben es langsam wieder ab. (12) ___ Unter Straßen und Plätzen werden unterirdische Speicher angelegt, aus denen Bäume in trockenen Wochen versorgt werden.

Kopenhagen gilt als Vorreiter. (13) ___ Seitdem hat die dänische Hauptstadt Hunderte Projekte umgesetzt, darunter Parks, die bei Starkregen gezielt geflutet werden können.

In Deutschland geht es dagegen nur langsam voran. (14) ___ Außerdem sind die Zuständigkeiten oft auf viele verschiedene Ämter verteilt, die sich erst abstimmen müssen.

Experten betonen jedoch, dass sich die Investitionen lohnen. (15) ___ Hinzu kommt, dass grünere Städte im Sommer spürbar kühler und für die Bewohner angenehmer sind.""",
  ["Nach einem verheerenden Unwetter im Jahr 2011 entschied man sich dort für einen radikalen Umbau.",
   "Der Grund: Asphalt und Beton lassen kaum Wasser durch, die Kanäle sind überlastet.",
   "Die Idee dahinter ist im Grunde einfach.",
   "Viele Kommunen scheuen die hohen Kosten für den Umbau.",
   "Die Schäden durch Überschwemmungen sind auf Dauer deutlich teurer.",
   "Statt versiegelter Parkplätze entstehen Flächen mit Rasengittersteinen.",
   "Die meisten Bürger lehnen solche Projekte ab.",
   "Im Winter fällt in Deutschland weniger Regen als im Sommer."],
  [("b","Explica la causa de las inundaciones."),
   ("c","Anuncia la idea que se explica a continuación."),
   ("f","Otra medida concreta, como los tejados verdes."),
   ("a","«dort» = Copenhague; «Seitdem» retoma 2011."),
   ("d","«Außerdem» añade un segundo obstáculo a los costes."),
   ("e","Justifica que la inversión compensa.")]),
 ("Ein Leben ohne Bargeld?",
  """In Schweden bezahlt kaum noch jemand mit Münzen und Scheinen. Nur etwa acht Prozent aller Einkäufe werden dort noch bar abgewickelt; viele Geschäfte, Cafés und sogar Kirchen akzeptieren ausschließlich Karten oder Zahlungen per Smartphone. In Deutschland dagegen hängen die Menschen nach wie vor an ihrem Bargeld. Zwar ist der Anteil der Barzahlungen in den letzten Jahren deutlich gesunken, doch noch immer wird mehr als die Hälfte aller Einkäufe im Laden bar bezahlt.

Warum ist das so? Eine Erklärung liefern Historiker: Die Deutschen haben im 20. Jahrhundert zwei Währungsreformen und eine Hyperinflation erlebt, bei denen viele Menschen ihr Erspartes verloren. Bargeld, das man anfassen und zu Hause aufbewahren kann, vermittle deshalb ein Gefühl von Sicherheit, sagt der Wirtschaftshistoriker Prof. Martin Feld. Hinzu komme ein ausgeprägtes Bedürfnis nach Datenschutz: Wer bar bezahlt, hinterlässt keine digitalen Spuren.

Die Befürworter des bargeldlosen Zahlens halten dem entgegen, dass Kartenzahlung schneller, hygienischer und für Händler günstiger sei. Bargeld müsse gezählt, transportiert und versichert werden; diese Kosten würden letztlich auf die Preise umgelegt. Außerdem erschwere der Verzicht auf Bargeld Schwarzarbeit und Geldwäsche.

Kritiker sehen allerdings auch Risiken. Fällt das Netz aus, etwa bei einem Stromausfall oder einem Hackerangriff, kann niemand mehr bezahlen. In Schweden hat die Regierung die Bevölkerung deshalb kürzlich aufgefordert, für Notfälle wieder etwas Bargeld zu Hause zu haben. Besonders betroffen von der Entwicklung sind zudem ältere Menschen, die mit digitalen Zahlungsmitteln wenig vertraut sind, sowie Menschen ohne eigenes Bankkonto.

In Deutschland verschwinden unterdessen immer mehr Geldautomaten, vor allem auf dem Land. Banken schließen Filialen, weil sich der Betrieb nicht mehr rechnet. Für manche Dorfbewohner bedeutet das, dass sie für ein paar Scheine kilometerweit fahren müssen. Einige Supermärkte bieten deshalb an, an der Kasse Geld abzuheben.

Die Europäische Zentralbank hat angekündigt, Bargeld auch in Zukunft zu erhalten. Parallel arbeitet sie jedoch an einem digitalen Euro, der das Bezahlen im Internet und im Laden vereinfachen soll. Ob die Deutschen ihn annehmen werden, ist eine andere Frage.""",
  [("In Deutschland …",["wird im Geschäft noch häufiger bar bezahlt als mit Karte.","bezahlen fast alle Menschen mit dem Smartphone.","wird Bargeld nicht mehr überall akzeptiert."],"Más de la mitad de las compras en tienda."),
   ("Prof. Feld erklärt die Vorliebe für Bargeld unter anderem mit …",["schlechten Erfahrungen in der Vergangenheit.","den hohen Gebühren für Kartenzahlungen.","dem Misstrauen gegenüber Händlern."],"Reformas monetarias e hiperinflación."),
   ("Befürworter der Kartenzahlung argumentieren, dass …",["Bargeld für den Handel zusätzliche Kosten verursacht.","Kartenzahlung die Privatsphäre besser schützt.","Bargeld bald abgeschafft wird."],"Contarlo, transportarlo y asegurarlo cuesta."),
   ("Die schwedische Regierung …",["empfiehlt den Bürgern, Bargeld für den Notfall bereitzuhalten.","will Bargeld vollständig verbieten.","hat Kartenzahlungen in Kirchen untersagt."],"Por si cae la red."),
   ("Auf dem Land …",["wird es schwieriger, an Bargeld zu kommen.","eröffnen Banken neue Filialen.","bezahlen die Menschen nur noch digital."],"Desaparecen cajeros; hay que conducir kilómetros."),
   ("Die Europäische Zentralbank …",["will Bargeld behalten und zugleich eine digitale Währung entwickeln.","plant, Bargeld abzuschaffen.","hat den digitalen Euro bereits eingeführt."],"Mantener el efectivo y trabajar en el euro digital.")]),
 ("Vier-Tage-Woche",
  ["Kürzere Arbeitszeiten machen Mitarbeiter gesünder.",
   "Für viele Branchen ist das Modell nicht umsetzbar.",
   "Wer weniger arbeitet, muss auch weniger verdienen.",
   "Die Arbeit wird nur auf weniger Tage verdichtet.",
   "Arbeitgeber werden attraktiver für Bewerber.",
   "Das Modell sollte zuerst getestet werden.",
   "Die Wirtschaft kann sich das angesichts des Fachkräftemangels nicht leisten.",
   "Familien profitieren von mehr gemeinsamer Zeit."],
  ("Stefan, Unternehmer, Bielefeld","Seit wir die Vier-Tage-Woche anbieten, bekommen wir auf jede Stelle dreimal so viele Bewerbungen wie früher. In unserer Branche ist das ein riesiger Vorteil.","e"),
  [("Monika, Pflegekraft, Dresden","Im Krankenhaus kann man die Patienten nicht einfach am Freitag allein lassen. Für Büros mag das funktionieren, aber bei uns geht das schlicht nicht.","b","No aplicable en muchos sectores."),
   ("Ralf, Ökonom, Frankfurt","Uns fehlen schon heute Hunderttausende Arbeitskräfte. Wenn jetzt alle einen Tag weniger arbeiten, verschärft sich das Problem dramatisch.","g","La economía no puede permitírselo."),
   ("Jasmin, Mutter, Würzburg","Seit mein Mann freitags frei hat, holt er die Kinder von der Kita ab, und wir machen lange Wochenenden. So viel Zeit hatten wir als Familie noch nie.","h","Más tiempo en familia."),
   ("Tim, Programmierer, Hamburg","Bei uns heißt Vier-Tage-Woche: dieselbe Arbeit in vier statt fünf Tagen. Ich gehe abends total erschöpft nach Hause – ein echter Gewinn ist das nicht.","d","El trabajo solo se comprime."),
   ("Gisela, Betriebsärztin, Mainz","In Firmen, die das Modell eingeführt haben, sind die Krankmeldungen deutlich zurückgegangen. Die Leute schlafen besser und sind weniger gestresst.","a","Más salud."),
   ("Heiko, Gewerkschafter, Dortmund","Ich bin grundsätzlich dafür. Aber bevor man das flächendeckend einführt, sollten Pilotprojekte zeigen, in welchen Bereichen es funktioniert.","f","Probar primero. La c es la que sobra.")]),
 ("die Hausordnung einer Wohnanlage",
  ["Ruhezeiten","Müllentsorgung","Treppenhaus und Flure","Haustiere","Grillen auf Balkonen","Waschküche","Fahrräder und Kinderwagen","Schäden und Reparaturen"],
  "Hausordnung · Wohnanlage Lindenhof",
  ("Von 13 bis 15 Uhr und von 22 bis 6 Uhr ist Rücksicht auf die Nachtruhe zu nehmen. Musikinstrumente dürfen in dieser Zeit nicht gespielt werden.","a"),
  [("Die Benutzung der Waschmaschinen im Keller ist nach dem ausgehängten Plan geregelt. Nach dem Waschen sind die Geräte zu reinigen und die Wäsche spätestens am nächsten Tag abzunehmen.","f","Lavandería."),
   ("Wer einen Schaden in seiner Wohnung oder im Haus bemerkt, muss diesen unverzüglich der Hausverwaltung melden. Für Reparaturen, die durch Mieter verursacht wurden, haften diese selbst.","h","Daños y reparaciones."),
   ("Das Treppenhaus dient als Fluchtweg und ist stets freizuhalten. Schuhe, Pflanzen oder sonstige Gegenstände dürfen dort nicht abgestellt werden. Für Fahrräder steht ein eigener Raum zur Verfügung.","c","Escalera y pasillos. La g es trampa: las bicis solo se mencionan al final.")])),
]
B2_LESEN+=[
B2(5,
 ("Wohnen im Alter",
  [("Gerda, 78","Nach dem Tod meines Mannes war mir unser Haus viel zu groß. Meine Kinder wollten, dass ich in ein Seniorenheim ziehe, aber das kam für mich nicht infrage. Jetzt lebe ich in einer Senioren-WG mit drei anderen Frauen. Wir kochen zusammen, und wenn eine krank ist, kümmern sich die anderen. Natürlich gibt es auch mal Streit, etwa ums Putzen. Aber allein sein möchte ich nie wieder."),
   ("Werner, 81","Ich bleibe in meiner Wohnung, solange es irgendwie geht. Ein Pflegedienst kommt morgens und abends, und meine Tochter besucht mich zweimal pro Woche. Den Umbau des Badezimmers – eine bodengleiche Dusche statt der Badewanne – hat zum Teil die Pflegekasse bezahlt. Ohne diese Hilfe hätte ich längst ausziehen müssen."),
   ("Dagmar, 55","Meine Mutter lebt seit einem Jahr bei uns. Am Anfang dachte ich, das schaffen wir problemlos. Inzwischen merke ich, wie anstrengend es ist, Beruf, Familie und Pflege unter einen Hut zu bringen. Mein Mann und ich haben kaum noch Zeit für uns. Ich habe jetzt Kontakt zu einer Beratungsstelle aufgenommen, um herauszufinden, welche Entlastung es gibt."),
   ("Kurt, 70","Meine Frau und ich haben uns bewusst für ein Mehrgenerationenhaus entschieden. Hier wohnen Familien, Studenten und Rentner unter einem Dach. Ich helfe den Kindern aus dem zweiten Stock bei den Mathe-Hausaufgaben, dafür tragen die Eltern uns schwere Einkäufe hoch. Das ist ein Geben und Nehmen. Allerdings waren die Wohnungen nicht billig, und die Wartelisten sind lang.")],
  ("Wer lebt mit gleichaltrigen Mitbewohnerinnen zusammen?","a"),
  [("Wer hat sich gegen den Wunsch der eigenen Kinder entschieden?","a","Sus hijos querían una residencia."),
   ("Wer hat finanzielle Unterstützung für einen Umbau bekommen?","b","La caja de cuidados pagó parte del baño."),
   ("Wer fühlt sich durch die Pflege eines Angehörigen überfordert?","c","Dagmar: muy agotador."),
   ("Wer unterstützt jüngere Hausbewohner?","d","Ayuda con los deberes de matemáticas."),
   ("Wer erwähnt Konflikte im Zusammenleben?","a","Peleas por la limpieza."),
   ("Wer sucht professionellen Rat?","c","Contactó con un centro de asesoramiento."),
   ("Wer möchte möglichst lange selbstständig wohnen?","b","Se queda en su casa mientras pueda."),
   ("Wer weist darauf hin, dass die Wohnform nicht für jeden leicht zugänglich ist?","d","Pisos caros y largas listas de espera."),
   ("Wer hat weniger Zeit für die eigene Partnerschaft?","c","Casi no tienen tiempo para ellos.")]),
 ("Insekten auf dem Teller",
  """Seit 2023 dürfen in der Europäischen Union bestimmte Insekten als Lebensmittel verkauft werden, darunter Mehlwürmer, Heuschrecken und Grillen. (10) ___ In vielen Ländern Asiens, Afrikas und Lateinamerikas gehören Insekten dagegen seit Jahrhunderten selbstverständlich zur Ernährung.

Befürworter sehen in Insekten eine Antwort auf die Frage, wie sich eine wachsende Weltbevölkerung ernähren lässt. (11) ___ Für ein Kilogramm Insektenprotein werden nur ein Bruchteil des Futters, des Wassers und der Fläche benötigt, die für die gleiche Menge Rindfleisch nötig wären.

Auch ernährungsphysiologisch schneiden Insekten gut ab. (12) ___ Zudem enthalten sie wertvolle Fettsäuren, Eisen und Vitamine.

Trotzdem ist die Skepsis groß. (13) ___ Viele Verbraucherinnen und Verbraucher empfinden schlicht Ekel bei dem Gedanken, ein Tier mit Beinen und Fühlern zu essen.

Hersteller setzen deshalb vor allem auf verarbeitete Produkte. (14) ___ Wer einen Burger oder Nudeln aus Insektenmehl isst, sieht im Idealfall gar nicht, was er zu sich nimmt.

Ob sich Insekten in Europa durchsetzen werden, ist offen. (15) ___ Doch auch Sushi galt hierzulande vor dreißig Jahren noch als exotisch – heute findet man es in jedem Supermarkt.""",
  ["Ihr Eiweißgehalt ist mit dem von Fleisch oder Fisch vergleichbar.",
   "Der Grund ist weniger der Geschmack als die Vorstellung.",
   "Sie werden zu Mehl gemahlen und Brot, Pasta oder Riegeln beigemischt.",
   "Für die meisten Europäer ist die Vorstellung allerdings noch gewöhnungsbedürftig.",
   "Bisher sind die Umsätze noch sehr gering.",
   "Ihre Zucht ist nämlich wesentlich ressourcenschonender als die von Rindern oder Schweinen.",
   "Insekten werden in Europa vor allem als Tierfutter verwendet.",
   "Manche Insekten können Allergien auslösen."],
  [("d","Contraste con «In vielen Ländern … dagegen»."),
   ("f","«nämlich» explica por qué son una respuesta; luego vienen las cifras."),
   ("a","Primer argumento nutricional; «Zudem» añade más."),
   ("b","Explica el escepticismo; luego se concreta el asco."),
   ("c","Productos procesados: harina en pan, pasta…"),
   ("e","Ventas aún bajas; «Doch» introduce el ejemplo del sushi.")]),
 ("Die Kunst, nein zu sagen",
  """Eine Kollegin bittet darum, kurzfristig ihre Präsentation zu übernehmen. Der Nachbar fragt, ob man am Wochenende beim Umzug helfen könnte. Die Schule sucht noch Eltern für den Kuchenverkauf. Wer es allen recht machen will, sagt in solchen Situationen meistens Ja – und ärgert sich später, weil die eigene Zeit wieder einmal nicht gereicht hat.

Die Psychologin Dr. Anna Kessler beschäftigt sich seit Jahren mit dem Phänomen, das in der Fachsprache „People Pleasing“ genannt wird. Betroffene, so Kessler, hätten oft schon in der Kindheit gelernt, dass sie Zuneigung vor allem dann bekommen, wenn sie die Erwartungen anderer erfüllen. „Das Nein-Sagen fühlt sich für sie an wie ein Risiko, abgelehnt zu werden“, erklärt sie. Frauen seien davon häufiger betroffen als Männer, was Kessler vor allem auf gesellschaftliche Rollenbilder zurückführt.

Die Folgen können erheblich sein. Wer ständig die eigenen Bedürfnisse zurückstellt, gerät auf Dauer in eine Spirale aus Überlastung und Frust. Studien zeigen, dass Menschen, denen es schwerfällt, Grenzen zu setzen, ein höheres Risiko für Burn-out haben. Paradoxerweise leiden oft auch die Beziehungen: Wer nie Nein sagt, wirkt auf andere mitunter wenig authentisch, und angestauter Ärger entlädt sich irgendwann in einem unpassenden Moment.

Wie lässt sich das ändern? Kessler empfiehlt, mit kleinen Schritten zu beginnen. Statt sofort zuzusagen, könne man sich Bedenkzeit erbitten: „Ich schaue in meinen Kalender und melde mich morgen.“ So gewinne man Abstand und könne in Ruhe abwägen, ob man die Bitte wirklich erfüllen möchte. Hilfreich sei außerdem, ein Nein zu begründen, ohne sich ausführlich zu rechtfertigen. Lange Erklärungen vermittelten dem Gegenüber nur, dass man selbst unsicher sei.

Auch der Arbeitsplatz spielt eine Rolle. In Unternehmen, in denen Überstunden als Zeichen von Engagement gelten, fällt es Mitarbeitenden besonders schwer, zusätzliche Aufgaben abzulehnen. Führungskräfte, so Kessler, sollten deshalb ausdrücklich klarmachen, dass ein begründetes Nein kein Zeichen von mangelnder Leistungsbereitschaft ist.

Ganz ablegen müsse man die Hilfsbereitschaft übrigens nicht, betont die Psychologin. Es gehe nicht darum, egoistisch zu werden, sondern darum, bewusst zu entscheiden, wann man Ja sagt – und das dann auch gern tut.""",
  [("Viele Menschen ärgern sich, nachdem sie zugesagt haben, weil …",["ihnen dann die Zeit für sich selbst fehlt.","sie die Aufgabe nicht gut erledigt haben.","die anderen sich nicht bedankt haben."],"Su propio tiempo no alcanza."),
   ("Laut Dr. Kessler entsteht das Verhalten häufig, weil Betroffene …",["früh gelernt haben, dass Anpassung belohnt wird.","von Natur aus besonders hilfsbereit sind.","Angst vor beruflichen Nachteilen haben."],"Aprendieron de niños que el afecto llega al cumplir expectativas."),
   ("Wer nie Nein sagt, …",["kann auf andere unehrlich wirken.","hat meistens besonders gute Beziehungen.","wird seltener krank."],"«wenig authentisch»."),
   ("Kessler rät, …",["sich vor einer Entscheidung Zeit zu nehmen.","ein Nein immer ausführlich zu erklären.","grundsätzlich alle Bitten abzulehnen."],"Pedir tiempo para pensarlo; las explicaciones largas transmiten inseguridad."),
   ("Führungskräfte sollten …",["deutlich machen, dass ein Nein akzeptiert wird.","Überstunden besser bezahlen.","weniger Aufgaben verteilen."],"Un no razonado no es falta de compromiso."),
   ("Nach Ansicht der Psychologin sollte man …",["bewusster entscheiden, wem man hilft.","aufhören, anderen zu helfen.","vor allem an sich selbst denken."],"No se trata de ser egoísta, sino de decidir conscientemente.")]),
 ("Haustiere in Mietwohnungen",
  ["Tiere verursachen Schäden, für die der Vermieter zahlen muss.",
   "Für ältere Menschen sind Haustiere besonders wichtig.",
   "Die Nachbarn sollten mitentscheiden dürfen.",
   "Hunde und Katzen sollten gleich behandelt werden.",
   "Ein generelles Verbot ist nicht gerecht.",
   "Kinder lernen durch Tiere Verantwortung.",
   "Allergiker müssen geschützt werden.",
   "Tiere gehören nicht in kleine Stadtwohnungen."],
  ("Edith, Rentnerin, Bonn","Seit mein Mann gestorben ist, ist mein Kater mein wichtigster Gefährte. Ohne ihn wäre ich völlig einsam. Wer alten Menschen ihr Tier verbietet, nimmt ihnen ein Stück Lebensqualität.","b"),
  [("Holger, Vermieter, Hannover","Nach dem Auszug meiner letzten Mieter musste ich das gesamte Parkett erneuern lassen – zerkratzt vom Hund. Die Kaution hat nicht annähernd gereicht.","a","Daños que paga el casero."),
   ("Nadine, Mieterin, Leipzig","In meinem Vertrag steht, dass alle Haustiere verboten sind. Dabei habe ich nur zwei Meerschweinchen. Man sollte jeden Fall einzeln prüfen, statt pauschal alles zu verbieten.","e","Una prohibición general no es justa."),
   ("Lukas, Tierschützer, Köln","Ein Schäferhund in einer Zweizimmerwohnung im vierten Stock ohne Garten – das ist Tierquälerei. Wer so wohnt, sollte sich kein großes Tier anschaffen.","h","Los animales no caben en pisos pequeños."),
   ("Ayşe, Mutter, Nürnberg","Seit unsere Tochter einen Hasen hat, kümmert sie sich jeden Tag selbst ums Füttern und Saubermachen. Sie ist viel selbstständiger geworden.","f","Los niños aprenden responsabilidad."),
   ("Dr. Fischer, Arzt, Mainz","Ich behandle viele Patienten mit Tierhaarallergie. In Mehrfamilienhäusern können Haare über Treppenhaus und Lüftung in andere Wohnungen gelangen. Darauf muss Rücksicht genommen werden.","g","Proteger a los alérgicos."),
   ("Bärbel, Hausverwalterin, Kiel","Oft entsteht Streit, weil ein Hund ständig bellt. Ich fände es sinnvoll, wenn die anderen Mieter vor einer Genehmigung gefragt würden.","c","Que los vecinos opinen. La d es la que sobra.")]),
 ("die Teilnahmebedingungen eines Volkshochschulkurses",
  ["Anmeldung","Kursgebühren und Ermäßigungen","Rücktritt","Kursausfall","Teilnahmebescheinigung","Haftung","Datenschutz","Lehrmaterial"],
  "Allgemeine Geschäftsbedingungen · Volkshochschule",
  ("Anmeldungen sind online, telefonisch oder persönlich möglich und verbindlich. Sie erhalten eine schriftliche Bestätigung.","a"),
  [("Schüler, Studierende und Empfänger von Sozialleistungen erhalten auf Nachweis 30 % Nachlass. Die Gebühr ist vor Kursbeginn vollständig zu überweisen.","b","Tasas y descuentos."),
   ("Kommt ein Kurs wegen zu geringer Teilnehmerzahl nicht zustande, werden Sie spätestens drei Tage vorher informiert. Bereits gezahlte Gebühren werden vollständig erstattet.","d","Cancelación del curso. La c es trampa: aquí no se retira el alumno."),
   ("Wer mindestens 75 % der Termine besucht hat, kann am Ende des Kurses eine Bestätigung über seine Teilnahme erhalten.","e","Certificado de asistencia.")])),
]
B2_LESEN+=[
B2(6,
 ("Lohnt sich ein eigenes Auto noch?",
  [("Laura, 32","Ich wohne in München und habe mein Auto vor zwei Jahren verkauft. Mit U-Bahn, Fahrrad und gelegentlich einem Carsharing-Wagen komme ich überall hin. Ich spare dadurch jeden Monat mehrere Hundert Euro, vor allem für den Parkplatz, der hier ein Vermögen kostet. Nur wenn ich meine Eltern im Allgäu besuche, wird es umständlich: Der Bus fährt am Wochenende kaum."),
   ("Bernd, 49","Als Handwerker ohne eigenes Fahrzeug? Undenkbar. Ich transportiere jeden Tag Werkzeug und Material zu verschiedenen Baustellen. Was mich stört, ist, dass Autofahrer in der Politik inzwischen fast als Umweltsünder dargestellt werden. Dabei habe ich mir extra einen Elektro-Transporter gekauft, obwohl der deutlich teurer war."),
   ("Svenja, 21","Ich mache gerade meinen Führerschein, obwohl ich in Berlin eigentlich keinen brauche. Meine Eltern meinen, das gehöre einfach dazu, und ehrlich gesagt sehe ich es auch als eine Art Versicherung: Wer weiß, wo ich später mal wohne. Ein eigenes Auto kaufen werde ich mir aber sicher nicht so bald – dafür fehlt mir schlicht das Geld."),
   ("Horst, 67","Wir wohnen in einem Dorf in der Eifel, der nächste Supermarkt ist acht Kilometer entfernt. Ohne Auto wären meine Frau und ich hier aufgeschmissen. Langsam mache ich mir allerdings Gedanken, wie lange ich noch sicher fahren kann. Meine Augen werden schlechter. Unser Sohn hat vorgeschlagen, dass wir in die Stadt ziehen, aber das kann ich mir nicht vorstellen.")],
  ("Wer braucht das Fahrzeug für seinen Beruf?","b"),
  [("Wer hat Probleme, wenn er aufs Land fahren möchte?","a","Visitar a sus padres en el Allgäu es complicado."),
   ("Wer fühlt sich als Autofahrer ungerecht behandelt?","b","Presentados como pecadores ambientales."),
   ("Wer lernt Autofahren, ohne es im Moment zu brauchen?","c","En Berlín no le hace falta."),
   ("Wer zweifelt, ob er weiterhin Auto fahren kann?","d","Sus ojos empeoran."),
   ("Wer hat mehr Geld für ein umweltfreundlicheres Fahrzeug ausgegeben?","b","Furgoneta eléctrica, más cara."),
   ("Wer spart durch den Verzicht auf ein Auto Geld?","a","Varios cientos al mes."),
   ("Wer folgt teilweise dem Rat seiner Eltern?","c","Sus padres creen que hay que tenerlo."),
   ("Wer lehnt einen Vorschlag seines Kindes ab?","d","No se imagina mudarse a la ciudad."),
   ("Wer kann sich ein Auto derzeit nicht leisten?","c","Le falta el dinero.")]),
 ("Wenn Roboter pflegen",
  """Der demografische Wandel stellt die Pflege in Deutschland vor enorme Herausforderungen. (10) ___ Bis 2035 könnten nach Berechnungen des Instituts der deutschen Wirtschaft rund 500.000 Pflegekräfte fehlen.

Große Hoffnungen ruhen deshalb auf der Technik. (11) ___ Manche können Bewohner beim Aufstehen unterstützen, andere erinnern an die Einnahme von Medikamenten oder spielen mit Demenzkranken Gedächtnisspiele.

In Japan, wo die Gesellschaft noch schneller altert als in Deutschland, sind solche Geräte bereits weiter verbreitet. (12) ___ Dort ist zum Beispiel eine robbenähnliche Kuschelfigur namens Paro im Einsatz, die auf Berührung und Stimmen reagiert.

Pflegewissenschaftler sehen die Entwicklung differenziert. (13) ___ Was Pflege aber im Kern ausmache – Zuwendung, Empathie, ein echtes Gespräch –, könne keine Maschine ersetzen.

Auch ethische Fragen sind noch ungeklärt. (14) ___ Und wer haftet, wenn ein Roboter einen Fehler macht und ein Mensch zu Schaden kommt?

Die Pflegekräfte selbst stehen der Technik übrigens offener gegenüber als vermutet. (15) ___ Voraussetzung sei allerdings, dass die Geräte zuverlässig funktionieren und keine zusätzliche Arbeit verursachen.""",
  ["Die Zahl der Pflegebedürftigen steigt, während immer weniger junge Menschen den Beruf ergreifen.",
   "In mehreren Pilotprojekten werden derzeit Roboter in Pflegeheimen getestet.",
   "Roboter könnten durchaus Routineaufgaben übernehmen und das Personal entlasten, räumen sie ein.",
   "Viele sehen darin eine Chance, mehr Zeit für die eigentliche Betreuung zu haben.",
   "Darf ein Roboter zum Beispiel Daten über den Gesundheitszustand eines Menschen speichern?",
   "Die Regierung fördert die Entwicklung mit erheblichen Summen.",
   "Pflegeroboter sind inzwischen günstiger als ein Kleinwagen.",
   "Viele ältere Menschen haben Angst vor Computern."],
  [("a","Explica el reto demográfico antes de la cifra."),
   ("b","Introduce los robots; «Manche … andere» los describe."),
   ("f","«Dort» = Japón: el gobierno subvenciona y luego un ejemplo."),
   ("c","«räumen sie ein» = los investigadores; «aber» introduce el límite."),
   ("e","Primera pregunta ética; «Und wer haftet» la continúa."),
   ("d","Explica la apertura del personal; luego la condición.")]),
 ("Das Geschäft mit dem Schlaf",
  """Fitnessarmband, Schlaf-App, Spezialkissen für 200 Euro: Rund um den Schlaf ist in den vergangenen Jahren ein milliardenschwerer Markt entstanden. Immer mehr Menschen lassen nachts ihre Schlafphasen messen und bekommen am Morgen eine Bewertung, wie erholsam die Nacht war. Was als Hilfe gedacht ist, kann jedoch auch das Gegenteil bewirken, warnen Schlafmediziner.

Der Neurologe Prof. Thomas Brandt vom Schlaflabor der Charité in Berlin beobachtet zunehmend Patientinnen und Patienten, die er als „Schlafoptimierer“ bezeichnet. „Sie kommen mit ausgedruckten Statistiken in die Sprechstunde und sind beunruhigt, weil ihr Gerät ihnen zu wenig Tiefschlaf bescheinigt“, berichtet er. Dabei seien die Messungen vieler Geräte schlicht ungenau. Sie erfassen in der Regel nur Bewegung und Puls; um die Schlafphasen zuverlässig zu bestimmen, müsste man jedoch die Hirnströme messen, wie es im Schlaflabor geschieht.

Gefährlich werde es, wenn Menschen sich so sehr auf ihre Werte fixieren, dass sie deswegen nicht mehr einschlafen können. Fachleute haben für das Phänomen sogar einen eigenen Begriff geprägt: „Orthosomnie“, das zwanghafte Streben nach perfektem Schlaf. Der Druck, gut schlafen zu müssen, sei einer der zuverlässigsten Wege zur Schlaflosigkeit, so Brandt.

Dabei ist unbestritten, dass viele Menschen tatsächlich zu wenig schlafen. Laut einer Studie einer großen Krankenkasse fühlt sich ein Drittel der Erwerbstätigen in Deutschland regelmäßig unausgeschlafen. Die Ursachen sind vielfältig: Schichtarbeit, Stress, Bildschirmnutzung am Abend, aber auch Lärm und zu warme Schlafzimmer.

Statt auf Technik setzt Brandt deshalb auf einfache Regeln, die seit Langem bekannt sind: möglichst immer zur gleichen Zeit ins Bett gehen und aufstehen, abends auf schweres Essen und Alkohol verzichten, das Schlafzimmer kühl und dunkel halten. Wer nach zwanzig Minuten nicht einschlafen könne, solle wieder aufstehen und etwas Ruhiges tun, statt sich im Bett hin und her zu wälzen.

Ganz verteufeln will der Mediziner die Geräte allerdings nicht. Für manche Menschen könnten sie ein Anlass sein, sich überhaupt mit ihrem Schlaf zu beschäftigen. Wer jedoch über Wochen schlecht schläft und tagsüber erschöpft ist, solle nicht der App vertrauen, sondern ärztlichen Rat suchen.""",
  [("Schlafmediziner warnen, dass Schlaf-Apps …",["Menschen beunruhigen und dadurch den Schlaf verschlechtern können.","grundsätzlich verboten werden sollten.","nur für Patienten im Schlaflabor geeignet sind."],"Pueden producir el efecto contrario."),
   ("Viele Geräte messen die Schlafphasen nicht zuverlässig, weil …",["sie die Aktivität des Gehirns nicht erfassen.","sie zu wenig Strom haben.","die Nutzer sie falsch tragen."],"Solo miden movimiento y pulso, no ondas cerebrales."),
   ("Mit „Orthosomnie“ ist gemeint, dass Menschen …",["krampfhaft versuchen, perfekt zu schlafen.","zu viel schlafen.","nachts Albträume haben."],"Afán obsesivo por dormir perfecto."),
   ("Laut einer Studie …",["schläft ein großer Teil der Berufstätigen zu wenig.","schlafen Schichtarbeiter besser als andere.","haben die meisten Deutschen kein Problem mit dem Schlaf."],"Un tercio se siente sin descansar."),
   ("Wer nicht einschlafen kann, sollte laut Brandt …",["das Bett verlassen und sich ruhig beschäftigen.","eine Schlaftablette nehmen.","im Bett liegen bleiben, bis er müde wird."],"Levantarse tras veinte minutos."),
   ("Insgesamt meint Brandt, dass die Geräte …",["einen gewissen Nutzen haben können, aber keinen Arzt ersetzen.","völlig nutzlos sind.","besser sind als ein Besuch beim Arzt."],"No los demoniza, pero con problemas largos hay que ir al médico.")]),
 ("Kostenloser Nahverkehr",
  ["Busse und Bahnen sind schon jetzt überfüllt.",
   "Ein kostenloses Angebot würde mehr Menschen zum Umsteigen bewegen.",
   "Die Steuerzahler müssten die Kosten tragen.",
   "Pünktlichkeit ist wichtiger als der Preis.",
   "Auf dem Land würde das kaum etwas ändern.",
   "Menschen mit wenig Geld würden davon profitieren.",
   "Was nichts kostet, wird nicht wertgeschätzt.",
   "Andere Städte haben gute Erfahrungen damit gemacht."],
  ("Pierre, Luxemburg","Bei uns sind Busse und Bahnen seit 2020 im ganzen Land gratis. Die Fahrgastzahlen sind gestiegen, und kaum jemand möchte zurück zum alten System.","h"),
  [("Jana, Pendlerin, Köln","Mir ist egal, ob das Ticket 50 oder 0 Euro kostet. Was mich zur Verzweiflung bringt, sind die ständigen Verspätungen und Zugausfälle.","d","La puntualidad importa más."),
   ("Rainer, Landwirt, Uckermark","Bei uns fährt der Bus zweimal am Tag, am Wochenende gar nicht. Ob der kostenlos ist oder nicht, spielt für uns keine Rolle – wir brauchen trotzdem ein Auto.","e","En el campo no cambiaría nada."),
   ("Ines, Sozialarbeiterin, Gelsenkirchen","Viele meiner Klienten können sich kein Monatsticket leisten und fahren deshalb schwarz oder gar nicht. Für sie wäre ein Gratisangebot ein Stück Teilhabe.","f","Beneficio para quien tiene poco dinero."),
   ("Markus, Finanzexperte, Frankfurt","Umsonst ist nichts. Wenn die Fahrgäste nicht zahlen, muss das Geld aus öffentlichen Haushalten kommen – also von uns allen.","c","Lo pagarían los contribuyentes."),
   ("Leonie, Studentin, Freiburg","Morgens um acht passt in die Straßenbahn zur Uni schon jetzt niemand mehr hinein. Wenn das Fahren gratis wird, fahren noch mehr Leute, aber nicht mehr Bahnen.","a","Ya van llenos."),
   ("Günther, Rentner, Kassel","Ich glaube, viele würden ihr Auto stehen lassen, wenn sie nicht jedes Mal ein Ticket ziehen müssten. Der Preis ist eine Hürde im Kopf.","b","Más gente se cambiaría. La g es la que sobra.")]),
 ("die Benutzungsordnung eines Schwimmbads",
  ["Öffnungszeiten","Eintrittspreise","Kinder und Jugendliche","Verhalten im Becken","Sprunganlage","Fundsachen","Kleidung","Hausrecht"],
  "Badeordnung · Hallenbad Nord",
  ("Das Bad ist montags bis freitags von 6.30 bis 21 Uhr, am Wochenende von 8 bis 18 Uhr geöffnet. Einlass ist bis eine Stunde vor Schließung.","a"),
  [("Kinder unter acht Jahren dürfen das Bad nur in Begleitung einer erwachsenen Person besuchen. Nichtschwimmer müssen sich im Lehrschwimmbecken aufhalten.","c","Niños y jóvenes."),
   ("Gegenstände, die im Bad gefunden werden, sind an der Kasse abzugeben. Sie werden vier Wochen aufbewahrt und danach dem städtischen Fundbüro übergeben.","f","Objetos perdidos."),
   ("Das Personal ist berechtigt, Personen, die gegen diese Ordnung verstoßen, des Bades zu verweisen. In schweren Fällen kann ein Hausverbot ausgesprochen werden.","h","Derecho de admisión. La d es trampa: no habla de conducta concreta en el agua.")])),
]
B2_LESEN+=[
B2(7,
 ("Kinder und Medien",
  [("Katrin, 39","Unsere Kinder sind acht und elf und haben noch kein eigenes Smartphone. In ihrer Klasse sind sie damit inzwischen fast die Einzigen, und der Druck wächst. Mein Sohn fühlt sich ausgeschlossen, weil sich seine Freunde in einer Chatgruppe verabreden. Wir überlegen jetzt, ihm ein einfaches Handy ohne Internet zu geben. Ganz wohl ist mir dabei aber nicht."),
   ("Mustafa, 44","Ich arbeite als IT-Berater und halte nichts davon, Kinder von der digitalen Welt fernzuhalten. Meine Töchter programmieren kleine Spiele und schneiden eigene Videos. Wichtig finde ich, dass wir gemeinsam Regeln vereinbart haben – und dass ich mich selbst daran halte. Beim Abendessen liegt bei uns kein Handy auf dem Tisch, auch meins nicht."),
   ("Ulrike, 52","Als Grundschullehrerin erlebe ich jeden Tag, welche Folgen zu viel Bildschirmzeit hat. Viele Kinder können sich kaum noch zehn Minuten konzentrieren, und ihr Wortschatz ist erschreckend klein. Ich gebe den Eltern nicht allein die Schuld, sie sind oft selbst überfordert. Aber ich wünsche mir, dass die Schulen sie besser beraten – und dafür bräuchten wir mehr Zeit und Personal."),
   ("Tom, 17","Ehrlich gesagt nerven mich die ganzen Diskussionen. Erwachsene tun so, als ob wir nur sinnlos auf den Bildschirm starren. Ich lerne viel über YouTube, zum Beispiel für Mathe, und halte über Instagram Kontakt zu Freunden aus dem Austauschjahr in den USA. Natürlich gibt es Tage, an denen ich zu lange am Handy hänge. Aber das merke ich selbst und lege es dann weg.")],
  ("Wer unterrichtet Kinder?","c"),
  [("Wer macht sich Gedanken über eine Kompromisslösung?","a","Un móvil sin internet."),
   ("Wer achtet darauf, selbst ein Vorbild zu sein?","b","Él también cumple las reglas."),
   ("Wer fordert mehr Unterstützung für Eltern?","c","Que las escuelas asesoren mejor."),
   ("Wer nutzt soziale Medien, um Freundschaften im Ausland zu pflegen?","d","Amigos del intercambio en EE. UU."),
   ("Wer beobachtet sprachliche Defizite bei Kindern?","c","Vocabulario muy pequeño."),
   ("Wer fühlt sich von Erwachsenen falsch beurteilt?","d","Creen que solo miran la pantalla sin sentido."),
   ("Wer berichtet, dass ein Kind sozial ausgegrenzt wird?","a","Su hijo se siente excluido del chat."),
   ("Wer fördert kreative Tätigkeiten am Computer?","b","Programan juegos y editan vídeos."),
   ("Wer kann sein eigenes Verhalten einschätzen und korrigieren?","d","Lo nota y deja el móvil.")]),
 ("Die Renaissance der Nachtzüge",
  """Noch vor wenigen Jahren schienen Nachtzüge in Europa ein Auslaufmodell zu sein. (10) ___ Die Deutsche Bahn stellte ihre Schlafwagen 2016 ganz ein.

Inzwischen hat sich das Bild gewandelt. (11) ___ Allen voran die Österreichischen Bundesbahnen, die die Wagen der Deutschen Bahn übernommen und ein großes Netz aufgebaut haben.

Ein Grund für den Erfolg ist das wachsende Umweltbewusstsein. (12) ___ Hinzu kommt der Komfort: Man steigt abends im Stadtzentrum ein und wacht morgens am Ziel auf.

Doch der Boom hat seine Schattenseiten. (13) ___ Die Wagen sind oft alt, Klimaanlagen fallen aus, und Verspätungen von mehreren Stunden sind keine Seltenheit.

Hinzu kommt der Preis. (14) ___ Ein Grund dafür sind die hohen Gebühren, die die Bahnunternehmen für die Nutzung der Gleise in jedem Land zahlen müssen, durch das der Zug fährt.

Die EU will den Nachtzugverkehr nun gezielt fördern. (15) ___ Ob das reicht, um mit Billigfliegern mithalten zu können, bleibt abzuwarten.""",
  ["Viele Strecken wurden eingestellt, weil sie sich wirtschaftlich nicht mehr lohnten.",
   "Mehrere Bahngesellschaften haben neue Verbindungen eingeführt.",
   "Wer nicht fliegt, verursacht deutlich weniger CO₂.",
   "Reisende berichten immer wieder von technischen Problemen.",
   "Ein Platz im Schlafwagen ist häufig teurer als ein Flugticket.",
   "Geplant sind unter anderem niedrigere Gebühren und neue Wagen.",
   "Nachtzüge sind besonders bei Geschäftsreisenden beliebt.",
   "Die meisten Reisenden schlafen im Zug schlecht."],
  [("a","Explica por qué parecían en extinción."),
   ("b","«Allen voran» destaca a uno de los operadores."),
   ("c","Concreta el argumento ecológico."),
   ("d","«Schattenseiten»: problemas técnicos, luego ejemplos."),
   ("e","El precio; «Ein Grund dafür» explica por qué es caro."),
   ("f","Concreta cómo los fomentará la UE.")]),
 ("Sprachenlernen im Erwachsenenalter",
  """„Mit dreißig lernt man keine Sprache mehr richtig“ – dieser Satz hält sich hartnäckig. Tatsächlich zeigen Studien, dass Kinder, die früh mit einer Sprache in Kontakt kommen, diese meist akzentfrei sprechen. Daraus zu schließen, dass Erwachsene schlechtere Sprachlerner seien, wäre jedoch voreilig, sagt die Linguistin Prof. Dr. Sabine Wendt von der Universität Mannheim.

„Erwachsene haben gegenüber Kindern sogar einige Vorteile“, erklärt Wendt. Sie könnten Grammatikregeln bewusst verstehen und anwenden, verfügten über Lernstrategien und wüssten, wie sie sich Wissen systematisch aneignen. In den ersten Monaten machten Erwachsene deshalb oft schnellere Fortschritte als Kinder. Nur bei der Aussprache seien Kinder langfristig im Vorteil, weil ihr Gehör noch besonders gut zwischen fremden Lauten unterscheiden könne.

Was Erwachsenen häufig im Weg steht, ist laut Wendt weniger das Gehirn als die Lebenssituation. Kinder lernen eine Sprache meist nebenbei, in vielen Stunden täglichen Kontakts, und haben keine Angst, Fehler zu machen. Erwachsene dagegen müssen das Lernen neben Beruf und Familie unterbringen und schämen sich oft, wenn sie sich unbeholfen ausdrücken. „Viele trauen sich nicht zu sprechen, bevor sie perfekt sind – und genau das bremst sie aus“, sagt Wendt.

Eine wichtige Rolle spielt auch die Motivation. Wer eine Sprache lernt, weil er sie für den Beruf braucht oder weil er in ein anderes Land gezogen ist, bleibt meist länger dabei als jemand, der nur aus Neugier einen Kurs belegt. Besonders erfolgreich sind laut Studien Lernende, die einen persönlichen Bezug zur Sprache haben, etwa durch einen Partner oder Freunde.

Wendt rät Erwachsenen, regelmäßig zu üben, statt einmal pro Woche mehrere Stunden zu büffeln. Zwanzig Minuten täglich seien wirksamer als drei Stunden am Samstag. Zudem solle man möglichst früh anfangen zu sprechen, etwa in einem Tandem oder einem Sprachcafé. Apps könnten hilfreich sein, um Vokabeln zu wiederholen, ersetzten aber nicht das echte Gespräch.

Und wie steht es mit dem Akzent? „Ein leichter Akzent ist kein Zeichen von Versagen“, betont Wendt. Entscheidend sei, dass man verstanden werde. Viele Menschen, die als Erwachsene eine Sprache gelernt haben, beherrschen sie auf einem sehr hohen Niveau – und hören sich trotzdem nicht wie Muttersprachler an.""",
  [("Laut Prof. Wendt ist die Annahme, Erwachsene könnten keine Sprache mehr lernen, …",["nicht richtig.","durch Studien bestätigt.","nur für die Grammatik richtig."],"Sería precipitado concluirlo."),
   ("Erwachsene lernen am Anfang oft schneller, weil sie …",["Regeln bewusst verstehen und gezielt lernen können.","ein besseres Gehör haben als Kinder.","mehr Zeit zum Lernen haben."],"Entienden la gramática y tienen estrategias."),
   ("Ein Hindernis für Erwachsene ist, dass sie …",["Angst haben, sich zu blamieren.","sich Wörter schlechter merken können.","zu oft sprechen, ohne nachzudenken."],"Se avergüenzan y no se atreven a hablar."),
   ("Besonders erfolgreich lernen Menschen, die …",["eine persönliche Beziehung zur Sprache haben.","einen Kurs aus Neugier besuchen.","schon mehrere Sprachen sprechen."],"Pareja o amigos que la hablan."),
   ("Wendt empfiehlt, …",["jeden Tag kurz zu lernen.","vor allem mit Apps zu üben.","erst zu sprechen, wenn man die Grammatik beherrscht."],"Veinte minutos diarios y hablar pronto."),
   ("Über den Akzent sagt Wendt, dass …",["er kein Hindernis für eine gute Sprachbeherrschung ist.","man ihn mit genug Übung immer verliert.","er das Verstehen stark erschwert."],"Lo importante es que te entiendan.")]),
 ("Ladenöffnung am Sonntag",
  ["Der Sonntag muss ein Tag der Ruhe bleiben.",
   "Online-Händler haben ohnehin rund um die Uhr geöffnet.",
   "Die Beschäftigten im Handel würden darunter leiden.",
   "Kleine Geschäfte könnten nicht mithalten.",
   "Für Berufstätige wäre es eine Erleichterung.",
   "Touristen erwarten, dass Geschäfte geöffnet sind.",
   "Die Innenstädte würden davon profitieren.",
   "Ausnahmen gibt es schon genug."],
  ("Pfarrer Michael, Paderborn","Der Sonntag ist nicht irgendein Tag. Er gehört der Familie, dem Gottesdienst, der Erholung. Wenn wir ihn zum Einkaufstag machen, verlieren wir etwas Wertvolles.","a"),
  [("Melanie, Verkäuferin, Bremen","Ich arbeite schon jeden Samstag bis 20 Uhr. Wenn auch noch der Sonntag dazukommt, sehe ich meine Kinder gar nicht mehr.","c","Los empleados sufrirían."),
   ("Erik, Buchhändler, Göttingen","Die großen Ketten können problemlos Personal für den Sonntag einstellen. Ich habe zwei Angestellte – soll ich etwa sieben Tage selbst hinter der Theke stehen?","d","Las tiendas pequeñas no podrían competir."),
   ("Sarah, Ärztin, Berlin","Unter der Woche habe ich Dienste bis spät in den Abend. Am Sonntag einkaufen zu können, würde mir enorm viel Stress ersparen.","e","Alivio para quien trabaja."),
   ("Frank, Stadtmarketing, Lübeck","Jedes Wochenende kommen Tausende Besucher aus Skandinavien zu uns. Viele sind enttäuscht, wenn sie am Sonntag vor verschlossenen Türen stehen.","f","Los turistas lo esperan."),
   ("Petra, Einzelhandelsverband, Essen","Die Leute bestellen am Sonntag im Internet, was sie am Montag im Laden kaufen könnten. Wir verlieren Kunden an Händler, die nie schließen.","b","El comercio online abre siempre."),
   ("Jens, Café-Besitzer, Münster","Wenn die Geschäfte offen haben, ist auch die Altstadt voll. Davon hätten nicht nur die Läden etwas, sondern auch Restaurants und Cafés.","g","Ganarían los centros urbanos. La h es la que sobra.")]),
 ("die Geschäftsbedingungen eines Fitnessstudios",
  ["Vertragslaufzeit","Kündigung","Ruhen der Mitgliedschaft","Öffnungszeiten","Haftung","Gesundheitliche Voraussetzungen","Hausordnung","Preisänderungen"],
  "Allgemeine Geschäftsbedingungen · FitPoint",
  ("Der Vertrag wird für eine Mindestlaufzeit von zwölf Monaten geschlossen und verlängert sich danach jeweils um einen Monat.","a"),
  [("Bei Krankheit, Schwangerschaft oder einem längeren Auslandsaufenthalt kann die Mitgliedschaft auf Antrag für bis zu sechs Monate ausgesetzt werden. In dieser Zeit fallen keine Beiträge an.","c","Suspensión temporal. La b es trampa: no se rescinde."),
   ("Vor Beginn des Trainings empfehlen wir eine ärztliche Untersuchung. Mitglieder mit Herz-Kreislauf-Erkrankungen müssen eine Bescheinigung vorlegen, dass gegen das Training keine Bedenken bestehen.","f","Requisitos de salud."),
   ("Erhöht FitPoint die Beiträge, wird dies mindestens sechs Wochen vorher mitgeteilt. Das Mitglied hat in diesem Fall ein Sonderkündigungsrecht.","h","Cambios de precio. La b es trampa: la rescisión es solo consecuencia.")])),
]
B2_LESEN+=[
B2(8,
 ("Selbstständig machen – ja oder nein?",
  [("Nina, 34","Vor drei Jahren habe ich meinen sicheren Job in einer Werbeagentur gekündigt und ein kleines Café mit Buchladen eröffnet. Die ersten Monate waren ein Albtraum: Ich habe sieben Tage die Woche gearbeitet und trotzdem kaum etwas verdient. Inzwischen läuft es besser, aber Urlaub habe ich seit der Eröffnung nicht gemacht. Bereut habe ich den Schritt trotzdem nie – zum ersten Mal kann ich selbst bestimmen, was ich tue."),
   ("Achim, 51","Ich war 15 Jahre lang selbstständiger Fotograf und bin letztes Jahr wieder in eine Festanstellung gewechselt. Die Auftragslage war immer unsicher, und mit dem Smartphone fotografiert inzwischen jeder selbst. Vor allem aber hat mich die Bürokratie zermürbt: Steuern, Versicherungen, Rechnungen – das hat am Ende mehr Zeit gekostet als das Fotografieren."),
   ("Leyla, 28","Ich programmiere Apps und arbeite für Kunden aus ganz Europa, meistens von meiner Wohnung aus. Der Markt ist riesig, ich könnte doppelt so viele Aufträge annehmen. Was mir manchmal fehlt, ist der Austausch mit Kollegen. Deshalb habe ich mir jetzt einen Platz in einem Coworking-Space gemietet. Dort habe ich übrigens schon zwei neue Kunden kennengelernt."),
   ("Peter, 45","Mein Vater hat einen Handwerksbetrieb mit zwölf Angestellten aufgebaut, den ich vor fünf Jahren übernommen habe. Ich habe also nicht bei null angefangen, was vieles leichter gemacht hat. Gleichzeitig spüre ich die Verantwortung: Wenn ich einen Fehler mache, verlieren Menschen ihren Arbeitsplatz. Und gute Fachkräfte zu finden, wird jedes Jahr schwieriger.")],
  ("Wer hat einen Familienbetrieb weitergeführt?","d"),
  [("Wer hat die Selbstständigkeit wieder aufgegeben?","b","Volvió a un empleo fijo."),
   ("Wer hat beruflich mehr Anfragen, als er bearbeiten kann?","c","Podría aceptar el doble."),
   ("Wer hat sich lange keine Erholung gegönnt?","a","Sin vacaciones desde la apertura."),
   ("Wer fühlt sich für das Schicksal anderer verantwortlich?","d","Si se equivoca, otros pierden su empleo."),
   ("Wer leidet unter technischen Veränderungen in seiner Branche?","b","Todo el mundo hace fotos con el móvil."),
   ("Wer hat durch einen neuen Arbeitsort auch geschäftlich profitiert?","c","Conoció dos clientes en el coworking."),
   ("Wer schätzt vor allem die gewonnene Freiheit?","a","Puede decidir lo que hace."),
   ("Wer fand die Verwaltungsarbeit besonders belastend?","b","La burocracia lo desgastó."),
   ("Wer hat Probleme, qualifiziertes Personal zu finden?","d","Cada año más difícil.")]),
 ("Schule im Grünen",
  """In Skandinavien sind sie seit Jahrzehnten verbreitet, in Deutschland noch eine Ausnahme: Schulen, in denen ein Teil des Unterrichts regelmäßig im Freien stattfindet. (10) ___ Mathematik wird mit Stöcken und Steinen geübt, Biologie direkt am Bach, und im Deutschunterricht schreiben die Kinder Gedichte über das, was sie im Wald beobachten.

Die Idee stößt bei Eltern auf großes Interesse. (11) ___ Viele Familien nehmen sogar weite Wege in Kauf, damit ihr Kind einen Platz bekommt.

Wissenschaftliche Untersuchungen bestätigen die positiven Effekte. (12) ___ Außerdem bewegen sie sich mehr und sind seltener krank, wie eine dänische Langzeitstudie zeigt.

Kritiker geben allerdings zu bedenken, dass nicht jeder Lernstoff draußen vermittelt werden kann. (13) ___ Auch für Prüfungen müssten die Kinder schließlich lernen, still an einem Tisch zu sitzen.

Eine große Herausforderung ist zudem die Ausbildung der Lehrkräfte. (14) ___ Einige Hochschulen bieten inzwischen Weiterbildungen in „Draußenpädagogik“ an.

Nicht zuletzt hängt vieles vom Standort ab. (15) ___ Doch selbst in Großstädten finden engagierte Schulen Wege, etwa in Parks oder auf Brachflächen.""",
  ["Fremdsprachen oder komplexe Texte lassen sich am Schreibtisch oft besser erarbeiten, sagen sie.",
   "An mindestens einem Tag pro Woche wird dort im Wald oder auf Wiesen gelernt.",
   "Die Anmeldezahlen an solchen Schulen übersteigen die verfügbaren Plätze bei Weitem.",
   "Kinder, die draußen lernen, können sich laut Studien besser konzentrieren.",
   "Eine Schule am Stadtrand mit Wald in der Nähe hat es natürlich leichter.",
   "Im Studium spielt Unterricht im Freien bisher praktisch keine Rolle.",
   "Im Winter fällt der Unterricht im Freien meistens aus.",
   "Viele Lehrkräfte arbeiten bereits seit Jahren draußen."],
  [("b","Describe el modelo antes de los ejemplos."),
   ("c","Demanda superior a plazas; luego familias que recorren distancias."),
   ("d","Primer efecto; «Außerdem» añade otros."),
   ("a","«sagen sie» = los críticos; «Auch» añade el argumento de los exámenes."),
   ("f","Explica el reto de la formación; luego cursos de formación continua."),
   ("e","El lugar importa; «Doch selbst in Großstädten» contrasta.")]),
 ("Das Comeback der Schallplatte",
  """Es ist eine der erstaunlichsten Entwicklungen der Musikindustrie: Während CDs kaum noch gekauft werden und die meisten Menschen Musik über Streamingdienste hören, erlebt ausgerechnet die Schallplatte ein Comeback. In Deutschland wurden im vergangenen Jahr mehr als vier Millionen Vinylplatten verkauft, so viele wie seit Anfang der Neunzigerjahre nicht mehr. Auch der Umsatz mit Plattenspielern steigt seit Jahren.

Überraschend ist vor allem, wer die Platten kauft. Es sind keineswegs nur ältere Musikliebhaber, die sich an ihre Jugend erinnern. Laut einer Umfrage des Bundesverbands Musikindustrie ist fast ein Drittel der Käufer jünger als 30 Jahre – eine Generation also, die mit MP3 und Streaming aufgewachsen ist. Viele von ihnen besitzen nicht einmal einen Plattenspieler, sondern kaufen die Platten als Sammelobjekt oder um ihre Lieblingskünstler zu unterstützen.

Der Musiksoziologe Dr. Jan Kühne erklärt das Phänomen mit dem Bedürfnis nach etwas Greifbarem. „In einer Welt, in der fast alles digital und jederzeit verfügbar ist, gewinnt das Physische an Wert“, sagt er. Eine Schallplatte müsse man aus der Hülle nehmen, auflegen und nach zwanzig Minuten umdrehen. Dieses Ritual zwinge dazu, bewusster zuzuhören, statt Musik nur nebenbei laufen zu lassen. Hinzu komme das große Format des Covers, das für viele Fans selbst ein kleines Kunstwerk sei.

Für die Musiker ist der Trend allerdings ein zweischneidiges Schwert. Zwar verdienen sie an einer verkauften Platte deutlich mehr als an Tausenden Streams. Doch die wenigen Presswerke in Europa sind über Monate ausgelastet, sodass gerade kleinere Bands oft lange auf ihre Platten warten müssen. Große Plattenfirmen, die riesige Mengen bestellen, werden bevorzugt behandelt.

Auch aus ökologischer Sicht ist die Schallplatte nicht unproblematisch. Sie besteht aus PVC, einem Kunststoff, dessen Herstellung und Entsorgung umweltschädlich sind. Einige Presswerke experimentieren deshalb mit recyceltem Material oder biologisch abbaubaren Alternativen; der Klang lässt dabei aber teilweise noch zu wünschen übrig.

Dass Vinyl das Streaming verdrängen wird, glaubt niemand ernsthaft. Am Gesamtumsatz der Branche machen Platten nur rund ein Zehntel aus. Doch für viele Fans ist das Hören einer Platte zu einem bewussten Gegenentwurf zum schnellen digitalen Konsum geworden.""",
  [("Im letzten Jahr …",["wurden in Deutschland so viele Schallplatten verkauft wie seit Jahrzehnten nicht.","wurden mehr Schallplatten als CDs verkauft.","haben weniger Menschen Musik gestreamt."],"La cifra más alta desde principios de los noventa."),
   ("Viele junge Käufer …",["hören die Platten gar nicht ab.","sind mit Schallplatten aufgewachsen.","kaufen ausschließlich gebrauchte Platten."],"Muchos ni siquiera tienen tocadiscos."),
   ("Laut Dr. Kühne schätzen Menschen an der Schallplatte, dass sie …",["zu konzentrierterem Hören anregt.","besser klingt als digitale Musik.","billiger ist als ein Streaming-Abo."],"El ritual obliga a escuchar con más atención."),
   ("Kleinere Bands …",["müssen oft lange warten, bis ihre Platten produziert sind.","verdienen an Streams mehr als an Platten.","bekommen von den Presswerken Vorrang."],"Las fábricas están saturadas y priorizan a las grandes."),
   ("Umweltfreundlichere Schallplatten …",["haben noch Schwächen in der Klangqualität.","werden bereits überall hergestellt.","sind teurer als herkömmliche."],"El sonido aún deja que desear."),
   ("Insgesamt …",["machen Schallplatten nur einen kleinen Teil des Musikmarkts aus.","wird das Streaming bald verschwinden.","verdienen die Plattenfirmen vor allem mit Vinyl."],"Una décima parte de los ingresos.")]),
 ("Gendergerechte Sprache",
  ["Die Sprache verändert sich ohnehin ständig.",
   "Sprache beeinflusst, wie wir die Welt wahrnehmen.",
   "Gendern macht Texte schwerer verständlich.",
   "Es gibt wichtigere Probleme bei der Gleichberechtigung.",
   "Niemand sollte zum Gendern gezwungen werden.",
   "Jüngere Menschen gendern häufiger als ältere.",
   "Für Menschen mit Leseschwäche ist es eine Hürde.",
   "Behörden sollten mit gutem Beispiel vorangehen."],
  ("Maria, Sprachwissenschaftlerin, Jena","Wer immer nur von „Ärzten“ und „Ingenieuren“ hört, denkt automatisch an Männer. Studien haben das mehrfach nachgewiesen. Wie wir sprechen, prägt, was wir uns vorstellen.","b"),
  [("Jörg, Journalist, Hamburg","Sternchen, Doppelpunkte, Unterstriche – unsere Leser verlieren beim Lesen den Faden. Ein Text muss in erster Linie klar sein.","c","Textos más difíciles de entender."),
   ("Elif, Studentin, Göttingen","Vor hundert Jahren hat man auch noch ganz anders gesprochen. Neue Formen kommen, alte verschwinden – das ist ein ganz natürlicher Prozess.","a","La lengua cambia siempre."),
   ("Brigitte, Gleichstellungsbeauftragte, Bonn","Mir ist das Thema wichtig, aber noch wichtiger ist, dass Frauen endlich genauso viel verdienen wie Männer. Darüber sollten wir mehr diskutieren.","d","Hay problemas más importantes."),
   ("Thomas, Lehrer, Augsburg","Jeder soll so schreiben, wie er möchte. Ich lehne es ab, wenn Universitäten oder Arbeitgeber Vorschriften machen und Studierende sogar Punktabzug bekommen.","e","Nadie debe estar obligado."),
   ("Sandra, Verein für Inklusion, Kassel","Für Menschen, die nur mühsam lesen können, und für Sehbehinderte mit Vorleseprogrammen sind Sonderzeichen mitten im Wort ein echtes Problem.","g","Barrera para personas con dificultades lectoras."),
   ("Harald, Bürgermeister, Erfurt","Wenn sich der Staat an alle Bürger wendet, muss er auch alle ansprechen. Deshalb verwenden wir in unseren Schreiben neutrale Formulierungen wie „Mitarbeitende“.","h","Las administraciones como ejemplo. La f es la que sobra.")]),
 ("die Mietbedingungen eines Ferienhauses",
  ["Buchung und Anzahlung","Anreise und Abreise","Endreinigung","Haustiere","Rauchen","Stornierung","Schäden","Höchstbelegung"],
  "Mietbedingungen · Ferienhaus Seeblick",
  ("Mit der Buchungsbestätigung wird eine Anzahlung von 30 % des Mietpreises fällig. Der Restbetrag ist bis spätestens vier Wochen vor Anreise zu überweisen.","a"),
  [("Das Haus steht am Anreisetag ab 16 Uhr zur Verfügung und muss am Abreisetag bis 10 Uhr geräumt werden. Die Schlüssel erhalten Sie im Schlüsselkasten neben der Eingangstür.","b","Llegada y salida."),
   ("Das Haus ist für maximal sechs Personen ausgelegt. Eine Überbelegung ist nicht gestattet, auch nicht mit Kleinkindern oder zusätzlichen Matratzen.","h","Ocupación máxima."),
   ("Bei Rücktritt bis 60 Tage vor Anreise wird die Anzahlung erstattet. Bei einem späteren Rücktritt ist der volle Mietpreis zu zahlen, sofern das Haus nicht anderweitig vermietet werden kann.","f","Cancelación. La a es trampa por la «Anzahlung».")])),
]
