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
  [("Sandra, 41","Seit der Pandemie arbeite ich als Projektleiterin vier Tage pro Woche zu Hause, und zurück ins Großraumbüro möchte ich auf keinen Fall. Ich spare täglich fast zwei Stunden Pendelzeit, die ich jetzt mit meinen Kindern verbringe. Allerdings habe ich gemerkt, dass ich die Grenze zwischen Arbeit und Freizeit selbst ziehen muss: Anfangs habe ich abends um zehn noch E-Mails beantwortet. Inzwischen schalte ich den Laptop um 17 Uhr konsequent aus – auch wenn mein Chef das nicht immer gern sieht. Mein Arbeitsplatz ist ein kleiner Raum unter dem Dach, den wir früher nur als Abstellkammer benutzt haben. Mit einem ordentlichen Stuhl und einem zweiten Bildschirm ist daraus ein richtiges Büro geworden. Mittags esse ich mit meinem Mann, der im Schichtdienst arbeitet, und an warmen Tagen telefoniere ich auf dem Balkon. An dem einen Tag in der Firma erledige ich alles, was man besser persönlich bespricht. Mehr brauche ich davon wirklich nicht."),
   ("Jonas, 27","Ich habe meine erste Stelle mitten im Lockdown angetreten und meine Kollegen monatelang nur auf dem Bildschirm gesehen. Fachlich lief alles, aber ich hatte das Gefühl, gar nicht richtig zum Team zu gehören. Gerade als Berufsanfänger lernt man unglaublich viel, wenn man einfach zuhört, wie erfahrene Kollegen telefonieren oder Probleme lösen. Inzwischen bin ich fast jeden Tag im Büro, obwohl ich es nicht müsste. Meine WG-Küche ist außerdem kein Ort, an dem man konzentriert arbeiten kann. Dort steht ständig jemand am Herd oder sucht seinen Schlüssel, und das Internet ist langsam, sobald zwei Leute gleichzeitig Filme schauen. In der Firma sitze ich heute neben einer Kollegin, die seit zwanzig Jahren dabei ist und jeden schwierigen Kunden kennt. Von ihr habe ich in zwei Wochen mehr mitbekommen als vorher in einem halben Jahr. Und wenn wir nach Feierabend noch zusammen etwas trinken gehen, werde ich inzwischen selbstverständlich gefragt."),
   ("Renate, 58","Als Personalchefin eines mittelständischen Unternehmens sehe ich beide Seiten. Viele Mitarbeitende sind zu Hause produktiver, das zeigen unsere Zahlen. Gleichzeitig beobachte ich, dass spontane Ideen seltener entstehen, weil man sich nicht mehr zufällig in der Kaffeeküche trifft. Wir haben uns deshalb auf zwei feste Präsenztage pro Woche geeinigt. Ehrlich gesagt war das ein Kompromiss, mit dem am Anfang niemand ganz zufrieden war – mittlerweile hat er sich aber bewährt. Der Dienstag und der Donnerstag sind bei uns jetzt für Besprechungen und gemeinsame Mittagessen reserviert, an den übrigen Tagen entscheidet jeder selbst. In Bewerbungsgesprächen kommt die Frage nach diesem Thema heute oft schon in den ersten fünf Minuten, noch vor dem Gehalt. Wer da nur auf Anwesenheit besteht, findet kaum noch gute Leute. Umgekehrt habe ich aber auch schon jemanden eingestellt, der ausdrücklich jeden Tag kommen wollte."),
   ("Mehmet, 35","Ich bin Elektriker, für mich stellt sich die Frage gar nicht. Was mich allerdings stört, ist die Selbstverständlichkeit, mit der manche über das Thema reden, als ob alle am Schreibtisch säßen. In meiner Firma gibt es inzwischen richtig Spannungen, weil die Leute aus der Verwaltung zu Hause bleiben dürfen und wir Monteure jeden Morgen um sechs auf der Baustelle stehen. Ich fände es fair, wenn es für uns wenigstens einen Ausgleich gäbe, zum Beispiel flexiblere Arbeitszeiten. Neulich hing in der Kantine ein Plakat, auf dem stand, wie wichtig der Firma die Gesundheit der Mitarbeiter sei, mit einem Foto von einer Frau mit Laptop auf dem Sofa. Da haben einige von uns nur noch gelacht. Ich liebe meinen Beruf und möchte gar nicht den ganzen Tag sitzen. Aber wenn meine Tochter um neun einen Arzttermin hat, muss ich einen halben Urlaubstag nehmen, und das versteht im ersten Stock niemand.")],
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
  """Second-Hand-Mode hat ihr verstaubtes Image längst abgelegt. Was früher als Notlösung für Menschen mit wenig Geld galt, ist heute vor allem bei jungen Erwachsenen angesagt. (10) ___ Laut einer aktuellen Umfrage hat mehr als die Hälfte der 18- bis 29-Jährigen im letzten Jahr mindestens ein gebrauchtes Kleidungsstück gekauft. Wo man früher verschwieg, dass der Mantel schon einmal jemandem gehört hatte, erzählt man heute stolz, wie wenig er gekostet hat und wo man ihn entdeckt hat.

Die Gründe sind vielfältig. Viele wollen der Umwelt zuliebe weniger Neuware kaufen, denn die Herstellung eines einzigen T-Shirts verbraucht rund 2.700 Liter Wasser. (11) ___ Wer auf Flohmärkten oder in Vintage-Läden stöbert, findet oft Einzelstücke, die niemand sonst trägt. Die Studentin Marta Lind trägt zum Beispiel am liebsten eine Lederjacke aus den Achtzigerjahren, in deren Innentasche noch eine alte Kinokarte steckte.

Auch der Handel hat den Trend erkannt. Große Modeketten haben inzwischen eigene Second-Hand-Abteilungen eingerichtet oder nehmen getragene Kleidung gegen Gutscheine zurück. (12) ___ Kritiker sprechen deshalb von „Greenwashing“: Solange die Ketten gleichzeitig jede Woche neue Kollektionen auf den Markt bringen, ändere sich am Grundproblem wenig. Sprecher der Unternehmen weisen das zurück und erklären, man stehe erst am Anfang und lerne ständig dazu.

Ein besonderes Phänomen sind Online-Plattformen, auf denen Privatleute ihre Kleidung direkt verkaufen. (13) ___ Manche Nutzerinnen berichten allerdings, dass sie seitdem eher mehr kaufen als früher – schließlich lässt sich alles, was nicht gefällt, ja wieder verkaufen. So wandern manche Pullover innerhalb eines Jahres durch vier Haushalte und legen dabei in Paketen mehr Kilometer zurück als ihre Besitzer.

Experten raten daher, den eigenen Konsum ehrlich zu überprüfen. (14) ___ Am nachhaltigsten sei immer noch das Kleidungsstück, das schon im eigenen Schrank hängt. Hilfreich sei eine einfache Frage vor jedem Kauf: Würde ich es auch nehmen, wenn es den vollen Preis kosten würde?

Ob der Boom anhält, ist offen. (15) ___ Doch selbst wenn die Begeisterung nachlässt, dürfte gebrauchte Kleidung ihren festen Platz im Markt behalten. Dafür spricht, dass inzwischen auch Eltern, die für ihre Kinder ständig neue Größen brauchen, und ältere Menschen zu den Stammkunden der Läden gehören.""",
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
  """Wer sich heute bei einem großen Unternehmen bewirbt, muss damit rechnen, dass zunächst kein Mensch seine Unterlagen liest. Immer mehr Firmen setzen Software ein, die Lebensläufe automatisch auswertet, Bewerber nach bestimmten Kriterien sortiert und eine Vorauswahl trifft. Nach Schätzungen des Bundesverbands der Personalmanager nutzt bereits jedes dritte Unternehmen mit mehr als 500 Beschäftigten solche Programme. Der Betroffene erfährt davon in der Regel nichts. Er bekommt nur nach ein paar Tagen eine freundliche Nachricht, dass man sich leider für jemand anderen entschieden habe.

Die Vorteile liegen aus Sicht der Arbeitgeber auf der Hand. Auf eine ausgeschriebene Stelle melden sich oft mehrere Hundert Menschen; die Personalabteilungen kämen ohne technische Unterstützung kaum hinterher. Außerdem, so argumentieren die Hersteller, sei die Software objektiver als ein Mensch: Sie lasse sich nicht von einem Foto, einem Namen oder einer sympathischen Handschrift beeinflussen. Eine Maschine habe außerdem keinen schlechten Tag und werde am späten Nachmittag nicht müde. Sie behandle die letzte Mappe im Stapel genauso wie die erste.

Genau dieses Versprechen sehen Fachleute jedoch skeptisch. „Ein Algorithmus ist nur so neutral wie die Daten, mit denen er trainiert wurde“, sagt die Informatikerin Dr. Lena Hartwig von der Universität Darmstadt. Wenn ein Unternehmen in der Vergangenheit überwiegend Männer eingestellt habe, lerne die Software daraus, dass männliche Bewerber erfolgreicher seien. Ein bekannter Technologiekonzern musste ein solches System vor einigen Jahren wieder abschalten, nachdem sich herausgestellt hatte, dass es Bewerbungen von Frauen systematisch schlechter bewertete.

Hinzu kommt ein praktisches Problem: Viele Programme suchen in den Unterlagen nach bestimmten Schlüsselwörtern. Wer seine Erfahrungen mit anderen Begriffen beschreibt als in der Stellenanzeige, fällt unter Umständen durchs Raster – selbst wenn er hervorragend qualifiziert ist. Karriereberater empfehlen deshalb, Formulierungen aus der Anzeige gezielt aufzugreifen. Ungewöhnliche Lebensläufe, etwa mit Lücken oder Quereinstiegen, haben es besonders schwer. Der Fall eines Kochs aus Kassel zeigt, wie absurd das werden kann: Er hatte zwanzig Jahre lang große Küchen geleitet, in der Anzeige war jedoch von „Gastronomiemanagement“ die Rede. Auf fünfzehn Bewerbungen erhielt er fünfzehn Absagen, die meisten davon innerhalb weniger Minuten.

Rechtlich bewegen sich die Unternehmen in einem Graubereich. Die europäische Datenschutzgrundverordnung verbietet zwar Entscheidungen, die ausschließlich von Maschinen getroffen werden und Menschen erheblich betreffen. In der Praxis genügt es aber oft, dass am Ende ein Mitarbeiter die Vorschläge der Software bestätigt. Ob er die aussortierten Bewerbungen tatsächlich noch einmal ansieht, kontrolliert niemand.

Verbraucherschützer fordern daher mehr Transparenz. Bewerberinnen und Bewerber sollten zumindest erfahren, ob eine Software beteiligt war und nach welchen Kriterien sie entschieden hat. Einige Unternehmen gehen inzwischen freiwillig diesen Weg – nicht zuletzt, weil sie im Wettbewerb um Fachkräfte nicht den Ruf riskieren wollen, Menschen von Computern aussortieren zu lassen. Ein mittelgroßer Maschinenbauer hat das Programm sogar wieder abgeschafft. Dort lesen jetzt an zwei Nachmittagen im Monat Beschäftigte aus der jeweiligen Abteilung die Unterlagen gemeinsam. Das dauere länger, räumt die Personalleiterin ein. Dafür kämen heute Menschen zum Gespräch, die man früher nie kennengelernt hätte.""",
  [("Software zur Auswahl von Bewerbern wird …",["bereits von vielen großen Firmen genutzt.","vor allem von kleinen Betrieben eingesetzt.","nur für technische Berufe verwendet."],"Una de cada tres empresas con más de 500 empleados."),
   ("Die Hersteller behaupten, dass die Programme …",["weniger von Äußerlichkeiten beeinflusst werden als Menschen.","die Personalabteilungen überflüssig machen.","Fehler in Lebensläufen automatisch korrigieren."],"No les influyen foto, nombre ni letra."),
   ("Dr. Hartwig kritisiert, dass …",["die Software frühere Benachteiligungen übernehmen kann.","sich Frauen auf solche Stellen seltener bewerben als Männer.","die Programme zu teuer sind."],"Aprende de datos sesgados del pasado."),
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
  ("Ingrid, Bremen","Fast jedes Land der Welt hat eine Höchstgeschwindigkeit auf Autobahnen. Nur wir halten an der Idee fest, dass freie Fahrt zu unserer Identität gehört. Im Ausland schüttelt man darüber nur den Kopf. Als ich meiner Gastfamilie in Portugal davon erzählt habe, dachten sie zuerst, ich mache einen Witz. Dann wollten sie wissen, ob wir auch keine Ampeln haben.","e"),
  [("Klaus, Ingolstadt","Ich arbeite seit 25 Jahren bei einem Autohersteller. Unsere Premiumwagen werden weltweit gerade deshalb gekauft, weil sie auf deutschen Autobahnen schnell fahren können. Wenn dieses Argument wegfällt, sehe ich schwarz für viele Jobs in der Region. In meiner Halle arbeiten allein sechshundert Leute, dazu kommen die Zulieferer in den Dörfern ringsum. Meine zwei Söhne haben dort gelernt, und beide haben gerade gebaut.","h","Teme por los empleos en la industria."),
   ("Sophie, Leipzig","Seit ich selbst konsequent 120 fahre, komme ich viel ruhiger an. Kein ständiges Überholen, kein Drängeln – und ehrlich gesagt bin ich kaum später am Ziel als früher. Früher bin ich mit feuchten Händen ausgestiegen und brauchte erst einmal eine halbe Stunde für mich. Heute höre ich unterwegs ein Hörbuch und freue mich fast auf die Fahrt.","f","Conducir más despacio relaja."),
   ("Bernd, Hannover","Die Diskussion lenkt nur vom eigentlichen Problem ab. Solange Zugfahren teurer und unzuverlässiger ist als Autofahren, werden die Menschen nicht umsteigen. Da muss das Geld hin. Letzte Woche wollte ich zu meiner Schwester nach Erfurt: zweimal umsteigen, einmal davon verpasst, und bezahlt habe ich fast hundert Euro. Beim nächsten Mal nehme ich wieder den Wagen.","g","Prefiere invertir en el tren."),
   ("Aylin, Köln","Mein Bruder liegt seit einem Unfall bei Tempo 200 im Rollstuhl. Bei geringeren Geschwindigkeiten wären die Folgen nicht so schlimm gewesen. Jeder Verletzte weniger ist ein Argument. Er war übrigens nicht einmal selbst schuld, jemand vor ihm hat plötzlich die Spur gewechselt. Die Ärzte haben uns damals sehr offen gesagt, dass jeder Kilometer pro Stunde zählt.","a","Menos accidentes graves."),
   ("Matthias, Stuttgart","Erwachsene Menschen können selbst einschätzen, wie schnell sie fahren. Ich brauche keinen Staat, der mir vorschreibt, was gut für mich ist. Wenn es regnet oder voll ist, nehme ich selbstverständlich den Fuß vom Gas. Aber nachts um zwei auf leerer Strecke möchte ich das bitte noch selbst entscheiden dürfen.","d","Contra limitar la libertad del conductor."),
   ("Ute, Kassel","Rechnet man nach, bringt ein Tempolimit kaum zwei Prozent der Emissionen im Verkehr. Das ist reine Symbolpolitik – für das Klima ändert sich dadurch praktisch nichts. Wer es mit dem Thema ernst meint, müsste an ganz andere Stellen heran, an alte Heizungen zum Beispiel. Aber darüber lässt sich eben nicht so schön streiten.","b","El ahorro de CO₂ sería mínimo. La c (controles) es la afirmación que sobra.")]),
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
  [("Petra, 63","Nach meiner Pensionierung als Lehrerin bin ich in ein Loch gefallen. Jahrzehntelang war mein Tag durchgeplant, plötzlich hatte ich nichts mehr zu tun. Eine Freundin hat mich dann zur Tafel mitgenommen, wo wir Lebensmittel an Bedürftige verteilen. Inzwischen bin ich dreimal pro Woche dort. Manchmal ist es bedrückend zu sehen, wie viele Familien mit Kindern kommen. Aber ich habe das Gefühl, gebraucht zu werden – und das hatte mir gefehlt. In der ersten Stunde sortieren wir Obst und Gemüse, danach öffnen wir die Tür, und dann geht es bis zum Mittag ohne Pause. Einmal stand ein früherer Schüler vor mir, der sich furchtbar geschämt hat. Wir haben dann einfach über seine alte Klasse geredet, und am Ende hat er gelacht. Zu Hause erzähle ich meinem Mann oft davon. Er sagt, seitdem ich dort sei, stehe ich morgens wieder gern auf."),
   ("Felix, 24","Ich trainiere seit vier Jahren eine Fußballmannschaft mit Zehnjährigen. Ehrlich gesagt habe ich damit angefangen, weil ich das in meinem Lebenslauf gut gebrauchen konnte. Mittlerweile mache ich es aber aus Überzeugung. Was mich ärgert, ist, dass man als Trainer kaum Anerkennung bekommt. Wenn wir verlieren, beschweren sich die Eltern lautstark; wenn wir gewinnen, sagt keiner Danke. Ein bisschen mehr Wertschätzung würde schon helfen. Zweimal in der Woche stehe ich auf dem Platz, auch wenn es regnet, und am Samstag fahren wir oft schon um acht Uhr los. Als ich anfing, konnte keiner von den Jungs einen Ball stoppen. Letzten Sommer haben sie ein kleines Turnier gewonnen, und einer, der sonst nie ein Wort sagt, hat mir seine Medaille um den Hals gehängt. In solchen Momenten weiß ich, warum ich meine Wochenenden dafür hergebe."),
   ("Hanna, 37","Mit zwei kleinen Kindern und einem Vollzeitjob schaffe ich kein regelmäßiges Engagement. Ich finde es aber schade, dass viele Vereine nur Leute suchen, die sich jede Woche fest verpflichten. Deshalb helfe ich bei einzelnen Projekten mit, zum Beispiel beim jährlichen Stadtlauf oder bei einer Pflanzaktion im Park. Solche flexiblen Angebote müsste es viel häufiger geben – dann würden sich bestimmt auch mehr Menschen beteiligen. Beim letzten Stadtlauf habe ich drei Stunden lang Wasserbecher verteilt, und meine Große durfte den Kindern die Urkunden geben. Sie redet heute noch davon. Vorher hatte ich bei einem Chor und bei einer Umweltgruppe angefragt, ob ich ab und zu mitmachen könne. Beide haben freundlich, aber deutlich geantwortet: entweder jeden Dienstag oder gar nicht. Dabei gibt es doch in jedem Verein Aufgaben, die man an einem einzigen Nachmittag erledigen kann."),
   ("Rüdiger, 52","Ich bin seit dreißig Jahren bei der freiwilligen Feuerwehr in unserem Dorf. Ohne Leute wie uns gäbe es hier keinen Brandschutz, denn eine Berufsfeuerwehr kann sich die Gemeinde nicht leisten. Leider finden wir kaum noch Nachwuchs. Die jungen Leute ziehen zum Studium weg, und wer bleibt, pendelt oft in die Stadt und ist tagsüber nicht erreichbar. Ich fürchte, in zehn Jahren müssen wir die Wache schließen. Mein Vater war schon dabei, mein Großvater auch, und als kleiner Junge durfte ich im Einsatzwagen sitzen. Wenn der Alarm losgeht, lasse ich alles stehen, egal ob es zwei Uhr nachts ist oder Heiligabend. Vor zwei Jahren hat bei uns eine Scheune gebrannt, da waren wir nach sieben Minuten vor Ort. Die Kollegen aus der Kreisstadt brauchten fast eine halbe Stunde. Ich mag mir nicht vorstellen, was dann mit den Nachbarhäusern passiert wäre.")],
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
  """In Großbritannien können Ärztinnen und Ärzte ihren Patienten seit einigen Jahren nicht nur Medikamente, sondern auch Bücher verschreiben. (10) ___ Wer beispielsweise unter leichten Depressionen oder Angststörungen leidet, erhält eine Liste mit Ratgebern und Romanen, die er kostenlos in der Bibliothek ausleihen kann. Auf dem Rezept steht dann kein Wirkstoff, sondern ein Titel. Eine Zuzahlung wie in der Apotheke gibt es nicht.

Inzwischen interessieren sich auch deutsche Krankenkassen für die sogenannte Bibliotherapie. (11) ___ Doch was genau bewirkt das Lesen? Psychologen gehen davon aus, dass sich Leserinnen und Leser mit den Figuren eines Romans identifizieren und so ihre eigenen Probleme aus einer gewissen Distanz betrachten können. Wer liest, wie eine erfundene Person mit Angst oder Trauer umgeht, fühlt sich weniger allein und findet manchmal Worte für etwas, das er bisher nicht ausdrücken konnte.

Hinzu kommt ein ganz einfacher Effekt: Lesen beruhigt. (12) ___ Bereits sechs Minuten mit einem Buch senken laut einer britischen Studie den Stresspegel deutlicher als ein Spaziergang oder Musikhören. Der Puls wird ruhiger, die Muskeln entspannen sich. Wichtig ist allerdings, dass man dabei nicht ständig vom Telefon unterbrochen wird.

Allerdings warnen Fachleute davor, die Wirkung zu überschätzen. (13) ___ Bei schweren psychischen Erkrankungen sei professionelle Behandlung unverzichtbar; Bücher könnten diese höchstens ergänzen. Eine Therapeutin aus Hamburg berichtet, sie gebe Patienten gern ein Buch mit, um die Wochen zwischen zwei Terminen zu überbrücken. Darüber zu sprechen, sei dann oft leichter als über sich selbst.

Auch die Auswahl der Bücher will gut überlegt sein. (14) ___ Ein Roman über Verlust kann für den einen tröstlich sein, für den anderen aber alte Wunden aufreißen. Deshalb arbeiten in einigen Projekten Bibliothekare und Therapeuten eng zusammen. Sie sprechen mit den Teilnehmenden zunächst darüber, was sie früher gern gelesen haben und was sie im Moment lieber meiden möchten.

Für die Bibliotheken ist die Entwicklung eine Chance. (15) ___ Mit Angeboten wie der Bibliotherapie können sie zeigen, dass sie mehr sind als ein Ort, an dem man Bücher ausleiht. In einer Münchner Stadtteilbibliothek ist daraus ein fester Lesekreis entstanden, der sich jeden zweiten Montag trifft. Über Krankheiten wird dort kaum geredet, über Bücher dafür umso mehr.""",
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
  """Mehr als 150 Jahre lang galt der Wolf in Deutschland als ausgerottet. Im Jahr 2000 wurde in der Lausitz erstmals wieder ein Rudel nachgewiesen, das aus Polen eingewandert war. Heute leben nach Angaben des Bundesamts für Naturschutz wieder rund 1.600 Tiere in Deutschland, vor allem im Norden und Osten. Für Naturschützer ist das eine Erfolgsgeschichte, für viele Schäfer und Landwirte dagegen ein Albtraum. In den Dörfern dazwischen leben Menschen, die beides verstehen können: die Freude darüber, dass ein verschwundenes Tier zurück ist, und den Ärger darüber, dass es ausgerechnet vor der eigenen Haustür auftaucht.

Denn Wölfe unterscheiden nicht zwischen Reh und Schaf. Im vergangenen Jahr wurden bundesweit mehr als 4.000 Nutztiere bei Wolfsangriffen getötet oder verletzt. Zwar ersetzen die Bundesländer den Schaden, doch nur, wenn die Tiere vorschriftsmäßig geschützt waren – etwa durch Elektrozäune von mindestens 90 Zentimetern Höhe. „Die Zäune werden zwar bezuschusst, aber das Aufstellen und die tägliche Kontrolle kosten enorm viel Zeit“, klagt der Schäfer Hinrich Ahlers aus Niedersachsen. Er hält rund 600 Tiere und hat in den letzten zwei Jahren drei Angriffe erlebt. Nach dem letzten habe er drei Nächte im Auto neben der Weide geschlafen. Einige der überlebenden Tiere seien danach so verängstigt gewesen, dass sie wochenlang bei jedem Geräusch losgerannt seien. Darüber stehe in keinem Formular etwas.

Eine Alternative sind Herdenschutzhunde, die mit den Schafen aufwachsen und Eindringlinge vertreiben. Sie gelten als sehr wirksam, sind aber teuer in der Ausbildung und nicht unproblematisch: Wanderer, die einer Herde zu nahe kommen, werden manchmal ebenfalls als Bedrohung betrachtet. In einigen Regionen hat es deshalb bereits Beschwerden von Touristen gegeben. Mancherorts weisen inzwischen Schilder darauf hin, wie man sich verhalten soll: Abstand halten, das Fahrrad schieben, den eigenen Hund anleinen und auf keinen Fall versuchen, die vermeintlich niedlichen Aufpasser zu streicheln.

Politisch ist das Thema hoch umstritten. Bauernverbände fordern, den Wolf zum Abschuss freizugeben, wenn ein Rudel wiederholt Herden angreift. Naturschutzverbände halten dagegen, dass gezielte Abschüsse das Problem verschärfen könnten: Werden erfahrene Elterntiere getötet, lernen die Jungtiere nicht, Wildtiere zu jagen, und greifen umso häufiger auf leichte Beute zurück. Seit Kurzem ist es in Ausnahmefällen erlaubt, einzelne Wölfe zu töten, die nachweislich mehrfach Schutzzäune überwunden haben. Bis ein solcher Fall geklärt ist, vergehen allerdings oft Monate. Zunächst muss mithilfe von Speichelproben festgestellt werden, um welches Tier es sich überhaupt handelt, und dann muss man genau dieses auch noch finden.

Die Angst vieler Menschen, selbst angegriffen zu werden, halten Biologen dagegen für unbegründet. Seit der Rückkehr des Wolfes ist in Deutschland kein einziger Angriff auf einen Menschen dokumentiert. Wölfe seien von Natur aus scheu und mieden den Kontakt, erklärt die Wildbiologin Katrin Seidel. Problematisch werde es nur, wenn Tiere gefüttert würden und dadurch ihre Scheu verlören.

Wie das Zusammenleben langfristig gelingen kann, ist offen. Einig sind sich die meisten Fachleute nur in einem Punkt: Ganz verschwinden wird der Wolf nicht mehr. Seidel wünscht sich deshalb weniger Lautstärke auf beiden Seiten. An den Diskussionsabenden, zu denen sie eingeladen werde, säßen Schäfer und Tierfreunde meist in getrennten Reihen. Nach zwei Stunden stelle sich dann häufig heraus, dass beide dieselbe Landschaft erhalten wollten.""",
  [("Die ersten Wölfe in Deutschland seit über hundert Jahren …",["kamen aus einem Nachbarland.","wurden von Naturschützern ausgesetzt.","lebten in Süddeutschland."],"Llegaron de Polonia."),
   ("Schäfer bekommen Geld für getötete Tiere nur, wenn …",["sie ihre Herden ausreichend gesichert haben.","sie mehr als 500 Tiere besitzen.","ein Fachmann den Wolf nach dem Angriff eindeutig identifiziert hat."],"Solo si estaban protegidas según la norma."),
   ("Hinrich Ahlers beklagt vor allem …",["den Arbeitsaufwand für den Schutz seiner Herde.","die hohen Kosten der Elektrozäune.","dass er keine Entschädigung bekommen hat."],"Las vallas están subvencionadas; el problema es el tiempo."),
   ("Herdenschutzhunde …",["können auch für Spaziergänger ein Problem sein.","sind für Schäfer billig und außerdem leicht auszubilden.","werden in Deutschland nicht eingesetzt."],"Ven a excursionistas como amenaza."),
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
  ("Andrea, Lehrerin, Kiel","Seit wir die Handys morgens einsammeln, hat sich auf dem Schulhof viel verändert. Statt auf Bildschirme zu starren, spielen die Kinder wieder Fußball oder unterhalten sich. Letzte Woche haben ein paar aus der Siebten sogar ein altes Springseil aus der Turnhalle geholt. Laut ist es jetzt, aber es ist ein schöner Lärm.","e"),
  [("Tobias, Vater, Essen","Meine Tochter fährt mit dem Bus 40 Minuten zur Schule. Wenn der ausfällt oder etwas passiert, will ich, dass sie mich anrufen kann. Alles andere ist mir egal. Im Winter stand sie einmal fast eine Stunde im Dunkeln an der Landstraße, und ich wusste nicht, wo sie ist. Das möchte ich nicht noch einmal erleben.","c","Que los padres puedan localizar a sus hijos."),
   ("Lina, Schülerin, 16, Halle","Wir leben nun mal in einer digitalen Welt. Statt das Handy wegzusperren, sollte man uns lieber beibringen, wie man Fake News erkennt und seine Daten schützt. Neulich hat jemand aus meiner Klasse einen gefälschten Zeitungsartikel weitergeschickt, und alle haben ihn geglaubt, sogar eine Referendarin. Dafür gäbe es doch wirklich genug Stoff für ein eigenes Fach.","d","Enseñar el uso correcto."),
   ("Jürgen, Schulleiter, Ulm","Meine Kolleginnen und Kollegen haben ohnehin genug zu tun. Sollen sie jetzt auch noch kontrollieren, ob ein Gerät in der Tasche ausgeschaltet ist? Das kann nicht unsere Aufgabe sein. Sie sind Pädagogen und keine Zollbeamten. Und wenn am Ende ein teures Gerät aus der Kiste verschwindet, wer haftet dann? Ich habe darauf bis heute keine Antwort bekommen.","h","El profesorado no debe controlar móviles."),
   ("Mira, Psychologin, Berlin","Studien zeigen, dass allein die Anwesenheit eines Smartphones auf dem Tisch die Aufmerksamkeit verringert – selbst wenn es stumm ist. Schüler lernen effektiver, wenn das Gerät gar nicht im Raum ist. Man kennt das ja von sich selbst: Es liegt da, es blinkt nicht einmal, und trotzdem denkt ein kleiner Teil im Kopf ständig daran.","b","Mejor concentración sin móvil."),
   ("Kevin, Schüler, 14, Bonn","Bei uns ist das Handy verboten, aber gerade deshalb holt es jeder heimlich unter dem Tisch raus. Das ist doch der Reiz an der Sache. Einer steht immer Wache, das ist fast wie in einem Agentenfilm. An der Schule von meinem Cousin darf man es benutzen, und da interessiert es auf dem Hof kaum jemanden.","f","La prohibición lo hace más atractivo."),
   ("Sabine, Mutter, Freiburg","Mein Sohn wurde in einer Klassenchatgruppe monatelang beleidigt – oft während der Schulzeit. Wenn die Geräte im Schließfach liegen, haben solche Angriffe wenigstens am Vormittag Pause. Gemerkt habe ich es erst, als er morgens immer häufiger Bauchschmerzen hatte. Die Nachrichten kamen manchmal aus der Reihe direkt hinter ihm, während vorne die Lehrerin sprach.","g","Menos ciberacoso. La a es la que sobra.")]),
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
  [("Clara, 23","Ich habe ein Erasmus-Semester in Bologna verbracht und würde es sofort wieder tun. Natürlich war nicht alles toll: Die Uni war schlecht organisiert, und ich musste ewig auf meine Noten warten. Aber ich habe gelernt, mit Unsicherheit umzugehen und auf Leute zuzugehen. Mein Italienisch ist inzwischen so gut, dass ich nach dem Master gern in Italien arbeiten möchte. Gewohnt habe ich mit zwei Spanierinnen und einem Griechen in einer Altbauwohnung, in der im Winter ständig die Heizung ausfiel. Wir haben dann alle zusammen in der Küche gesessen und Suppe gekocht. Einmal bin ich zu einer Prüfung gegangen, die schon zwei Tage vorher stattgefunden hatte, weil niemand den neuen Termin ins Netz gestellt hatte. Zu Hause hätte ich geweint. Dort habe ich einen Kaffee getrunken und mit der Professorin geredet."),
   ("Daniel, 26","Viele erzählen nur von Partys und Abenteuern. Bei mir war das Auslandsjahr in Kanada vor allem teuer. Das Stipendium reichte gerade für die Miete, den Rest musste ich über einen Kredit finanzieren, den ich jetzt noch abbezahle. Fachlich hat es mir viel gebracht, keine Frage. Trotzdem würde ich jedem raten, sich vorher sehr genau über die Kosten zu informieren. Allein die Krankenversicherung hat mehr gekostet als mein Flug, und eine einfache Pizza mit Freunden war schnell zwanzig Dollar wert. Während die anderen am Wochenende in die Berge gefahren sind, habe ich in der Bibliothek gesessen, weil es dort warm und kostenlos war. Meine Betreuerin im Labor war allerdings großartig, von ihr habe ich gelernt, wie man wirklich forscht. Auf der Internetseite des Programms stand von den ganzen Extras leider kein Wort."),
   ("Mei, 29","Ich komme aus China und studiere seit vier Jahren in Deutschland. Die ersten Monate waren hart: Ich verstand in den Vorlesungen kaum etwas und fühlte mich sehr allein. Geholfen hat mir ein Tandemprogramm, bei dem ich eine deutsche Studentin kennengelernt habe. Heute ist sie meine beste Freundin. Was mich immer noch irritiert, ist, wie wenig die Professoren hier ihre Studierenden kontrollieren – man muss sich alles selbst organisieren. In meiner Heimat wurde jede Woche geprüft, ob wir gelernt hatten, und wer dreimal fehlte, bekam Ärger. Hier hat mir am Anfang niemand gesagt, dass ich mich für eine Klausur extra anmelden muss, und so habe ich gleich die erste verpasst. Mit Lena habe ich mich zuerst nur mittwochs im Café getroffen, eine Stunde Deutsch, eine Stunde Chinesisch. Inzwischen war sie schon zweimal bei meinen Eltern in Chengdu und isst schärfer als ich."),
   ("Oliver, 31","Ich war nie im Ausland, und das bereue ich manchmal. Als ich studiert habe, musste ich nebenbei arbeiten, um meine Familie zu unterstützen, und konnte mir ein Semester ohne Einkommen nicht leisten. In meinem jetzigen Job in einem internationalen Konzern merke ich, dass Kollegen mit Auslandserfahrung oft schneller befördert werden. Ich versuche jetzt, das durch Sprachkurse am Abend auszugleichen. Dreimal in der Woche habe ich damals nachts Regale eingeräumt und bin danach direkt in die Vorlesung gegangen. Wenn in der Kantine heute alle von ihrer Zeit in Barcelona oder Boston erzählen, höre ich zu und sage lieber nichts. Mein Englisch ist inzwischen besser als das mancher Kollegen, und gerade habe ich mit Spanisch angefangen. Wer weiß, vielleicht schickt mich die Firma ja doch noch einmal für ein paar Monate weg.")],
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
  """Starkregen, überflutete Keller, vollgelaufene Unterführungen: Was früher als Jahrhundertereignis galt, erleben deutsche Städte inzwischen fast jeden Sommer. (10) ___ Gleichzeitig leiden dieselben Städte in Hitzeperioden unter Trockenheit, und Bäume vertrocknen. Innerhalb weniger Minuten verwandeln sich Straßen in Bäche, Autos bleiben stecken, und die Feuerwehr ist die ganze Nacht im Einsatz.

Eine Lösung für beide Probleme verspricht das Konzept der „Schwammstadt“. (11) ___ Statt Regenwasser so schnell wie möglich in die Kanalisation abzuleiten, soll es dort gespeichert werden, wo es fällt. Wie das funktioniert, lässt sich im Wald beobachten: Dort versickert selbst nach einem heftigen Gewitter der größte Teil im Boden, statt an der Oberfläche abzufließen.

Dafür gibt es eine ganze Reihe von Maßnahmen. Begrünte Dächer nehmen Wasser auf und geben es langsam wieder ab. (12) ___ Unter Straßen und Plätzen werden unterirdische Speicher angelegt, aus denen Bäume in trockenen Wochen versorgt werden. An der Oberfläche ist davon nichts zu sehen. Auch private Haushalte können etwas beitragen, etwa mit einer Regentonne oder einem Vorgarten ohne Kies.

Kopenhagen gilt als Vorreiter. (13) ___ Seitdem hat die dänische Hauptstadt Hunderte Projekte umgesetzt, darunter Parks, die bei Starkregen gezielt geflutet werden können. An trockenen Tagen spielen dort Kinder Basketball oder fahren Skateboard. Nur eine Markierung an der Mauer verrät, wie hoch das Wasser im Ernstfall steigen darf.

In Deutschland geht es dagegen nur langsam voran. (14) ___ Außerdem sind die Zuständigkeiten oft auf viele verschiedene Ämter verteilt, die sich erst abstimmen müssen. Bis ein einziger Platz umgebaut ist, vergehen deshalb nicht selten sieben oder acht Jahre. In manchen Rathäusern gibt es inzwischen eine eigene Stelle, die nur dafür sorgt, dass alle miteinander reden.

Experten betonen jedoch, dass sich die Investitionen lohnen. (15) ___ Hinzu kommt, dass grünere Städte im Sommer spürbar kühler und für die Bewohner angenehmer sind. Und nicht zuletzt gewinnt das Stadtbild: Wo früher grauer Asphalt war, sitzen heute Menschen im Schatten.""",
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
  """In Schweden bezahlt kaum noch jemand mit Münzen und Scheinen. Nur etwa acht Prozent aller Einkäufe werden dort noch bar abgewickelt; viele Geschäfte, Cafés und sogar Kirchen akzeptieren ausschließlich Karten oder Zahlungen per Smartphone. In Deutschland dagegen hängen die Menschen nach wie vor an ihrem Bargeld. Zwar ist der Anteil der Barzahlungen in den letzten Jahren deutlich gesunken, doch noch immer wird mehr als die Hälfte aller Einkäufe im Laden bar bezahlt. Wer in Stockholm auf dem Flohmarkt einen Pullover für zwei Euro kauft, hält dafür sein Telefon an ein Schild mit einem Code. In einer Berliner Bäckerei kann es dagegen passieren, dass man ohne Kleingeld ohne Brötchen wieder geht.

Warum ist das so? Eine Erklärung liefern Historiker: Die Deutschen haben im 20. Jahrhundert zwei Währungsreformen und eine Hyperinflation erlebt, bei denen viele Menschen ihr Erspartes verloren. Bargeld, das man anfassen und zu Hause aufbewahren kann, vermittle deshalb ein Gefühl von Sicherheit, sagt der Wirtschaftshistoriker Prof. Martin Feld. Hinzu komme ein ausgeprägtes Bedürfnis nach Datenschutz: Wer bar bezahlt, hinterlässt keine digitalen Spuren. Viele geben zudem an, dass sie den Überblick über ihre Ausgaben besser behalten, wenn das Portemonnaie sichtbar leerer wird. Mit der Karte in der Hand sei ein Abend im Restaurant schnell teurer als geplant.

Die Befürworter des bargeldlosen Zahlens halten dem entgegen, dass Kartenzahlung schneller, hygienischer und für Händler günstiger sei. Bargeld müsse gezählt, transportiert und versichert werden; diese Kosten würden letztlich auf die Preise umgelegt. Außerdem erschwere der Verzicht auf Bargeld Schwarzarbeit und Geldwäsche. Ein Wirt aus Hamburg nimmt seit zwei Jahren keine Münzen mehr an und möchte nie wieder zurück. Früher habe er nach Mitternacht noch eine Stunde lang Geld gezählt, heute gehe er in dieser Zeit nach Hause. Beschwert hätten sich nur wenige Gäste, einer davon allerdings jede Woche.

Kritiker sehen allerdings auch Risiken. Fällt das Netz aus, etwa bei einem Stromausfall oder einem Hackerangriff, kann niemand mehr bezahlen. In Schweden hat die Regierung die Bevölkerung deshalb kürzlich aufgefordert, für Notfälle wieder etwas Bargeld zu Hause zu haben. Besonders betroffen von der Entwicklung sind zudem ältere Menschen, die mit digitalen Zahlungsmitteln wenig vertraut sind, sowie Menschen ohne eigenes Bankkonto. Auch Kinder müssen erst lernen, was etwas kostet, und das gelingt mit einem Taschengeld aus Münzen leichter als mit Zahlen auf einem Bildschirm, wie Pädagogen zu bedenken geben.

In Deutschland verschwinden unterdessen immer mehr Geldautomaten, vor allem auf dem Land. Banken schließen Filialen, weil sich der Betrieb nicht mehr rechnet. Für manche Dorfbewohner bedeutet das, dass sie für ein paar Scheine kilometerweit fahren müssen. Einige Supermärkte bieten deshalb an, an der Kasse Geld abzuheben.

Die Europäische Zentralbank hat angekündigt, Bargeld auch in Zukunft zu erhalten. Parallel arbeitet sie jedoch an einem digitalen Euro, der das Bezahlen im Internet und im Laden vereinfachen soll. Ob die Deutschen ihn annehmen werden, ist eine andere Frage. Am Ende dürfte weniger die Technik entscheiden als das Vertrauen. Und das lässt sich bekanntlich weder drucken noch programmieren.""",
  [("In Deutschland …",["wird im Geschäft noch häufiger bar bezahlt als mit Karte.","bezahlen fast alle Menschen unter 60 nur noch mit dem Smartphone.","wird Bargeld nicht mehr überall akzeptiert."],"Más de la mitad de las compras en tienda."),
   ("Prof. Feld erklärt die Vorliebe für Bargeld unter anderem mit …",["schlechten Erfahrungen in der Vergangenheit.","den hohen Gebühren, die Banken für Karten verlangen.","dem Misstrauen gegenüber Händlern."],"Reformas monetarias e hiperinflación."),
   ("Befürworter der Kartenzahlung argumentieren, dass …",["Bargeld für den Handel zusätzliche Kosten verursacht.","Kartenzahlung die Privatsphäre besser schützt.","Bargeld bald abgeschafft wird."],"Contarlo, transportarlo y asegurarlo cuesta."),
   ("Die schwedische Regierung …",["empfiehlt den Bürgern, Bargeld für den Notfall bereitzuhalten.","will das Bargeld in den nächsten Jahren im ganzen Land vollständig verbieten.","hat Kartenzahlungen in Kirchen untersagt."],"Por si cae la red."),
   ("Auf dem Land …",["wird es schwieriger, an Bargeld zu kommen.","eröffnen Banken neue Filialen.","bezahlen die Menschen nur noch digital."],"Desaparecen cajeros; hay que conducir kilómetros."),
   ("Die Europäische Zentralbank …",["will Bargeld behalten und zugleich eine digitale Währung entwickeln.","plant, das Bargeld in den nächsten Jahren Schritt für Schritt abzuschaffen.","hat den digitalen Euro bereits eingeführt."],"Mantener el efectivo y trabajar en el euro digital.")]),
 ("Vier-Tage-Woche",
  ["Kürzere Arbeitszeiten machen Mitarbeiter gesünder.",
   "Für viele Branchen ist das Modell nicht umsetzbar.",
   "Wer weniger arbeitet, muss auch weniger verdienen.",
   "Die Arbeit wird nur auf weniger Tage verdichtet.",
   "Arbeitgeber werden attraktiver für Bewerber.",
   "Das Modell sollte zuerst getestet werden.",
   "Die Wirtschaft kann sich das angesichts des Fachkräftemangels nicht leisten.",
   "Familien profitieren von mehr gemeinsamer Zeit."],
  ("Stefan, Unternehmer, Bielefeld","Seit wir die Vier-Tage-Woche anbieten, bekommen wir auf jede Stelle dreimal so viele Bewerbungen wie früher. In unserer Branche ist das ein riesiger Vorteil. Letzten Monat haben sich sogar zwei Leute von der Konkurrenz gemeldet. Mein Vater, der die Firma gegründet hat, hielt mich am Anfang für verrückt. Inzwischen fragt er nicht mehr.","e"),
  [("Monika, Pflegekraft, Dresden","Im Krankenhaus kann man die Patienten nicht einfach am Freitag allein lassen. Für Büros mag das funktionieren, aber bei uns geht das schlicht nicht. Wir sind auf der Station zu dritt für achtundzwanzig Betten zuständig, rund um die Uhr. Wer sich so etwas ausdenkt, sollte einmal an einem Wochenende mit mir mitkommen.","b","No aplicable en muchos sectores."),
   ("Ralf, Ökonom, Frankfurt","Uns fehlen schon heute Hunderttausende Arbeitskräfte. Wenn jetzt alle einen Tag weniger arbeiten, verschärft sich das Problem dramatisch. In den nächsten Jahren gehen außerdem die großen Jahrgänge in Rente. Man kann in dieser Lage nicht so tun, als sei die Zahl der Stunden ganz ohne Bedeutung.","g","La economía no puede permitírselo."),
   ("Jasmin, Mutter, Würzburg","Seit mein Mann freitags frei hat, holt er die Kinder von der Kita ab, und wir machen lange Wochenenden. So viel Zeit hatten wir als Familie noch nie. Letzten Freitag haben die drei zusammen Pfannkuchen gebacken, und die Küche sah entsprechend aus. Früher hat er die Kleinen unter der Woche oft nur schlafend gesehen.","h","Más tiempo en familia."),
   ("Tim, Programmierer, Hamburg","Bei uns heißt Vier-Tage-Woche: dieselbe Arbeit in vier statt fünf Tagen. Ich gehe abends total erschöpft nach Hause – ein echter Gewinn ist das nicht. Die Mittagspause ist inzwischen ein Brötchen vor dem Bildschirm. Am freien Tag liege ich dann bis elf im Bett und bin zu nichts zu gebrauchen, das hatte ich mir anders vorgestellt.","d","El trabajo solo se comprime."),
   ("Gisela, Betriebsärztin, Mainz","In Firmen, die das Modell eingeführt haben, sind die Krankmeldungen deutlich zurückgegangen. Die Leute schlafen besser und sind weniger gestresst. Auch der Blutdruck ist bei vielen gesunken, das sehe ich bei den jährlichen Untersuchungen. Ein Schlosser hat mir erzählt, er habe wieder mit dem Schwimmen angefangen.","a","Más salud."),
   ("Heiko, Gewerkschafter, Dortmund","Ich bin grundsätzlich dafür. Aber bevor man das flächendeckend einführt, sollten Pilotprojekte zeigen, in welchen Bereichen es funktioniert. In der einen Halle klappt es vielleicht wunderbar und in der nächsten überhaupt nicht. Ein Jahr lang ausprobieren, ehrlich auswerten und dann entscheiden, so würde ich das machen.","f","Probar primero. La c es la que sobra.")]),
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
  [("Gerda, 78","Nach dem Tod meines Mannes war mir unser Haus viel zu groß. Meine Kinder wollten, dass ich in ein Seniorenheim ziehe, aber das kam für mich nicht infrage. Jetzt lebe ich in einer Senioren-WG mit drei anderen Frauen. Wir kochen zusammen, und wenn eine krank ist, kümmern sich die anderen. Natürlich gibt es auch mal Streit, etwa ums Putzen. Aber allein sein möchte ich nie wieder. Jede von uns hat ihr eigenes Zimmer mit eigenen Möbeln, nur Küche, Bad und Garten teilen wir. Dienstags kommt die Enkelin von Lieselotte und zeigt uns, wie man mit dem Handy Fotos verschickt. Vor dem Einzug haben wir uns ein halbes Jahr lang jeden Monat zum Kaffee getroffen, um zu sehen, ob wir überhaupt zusammenpassen. Das kann ich nur empfehlen, denn mit einer Fünften hat es damals nicht geklappt."),
   ("Werner, 81","Ich bleibe in meiner Wohnung, solange es irgendwie geht. Ein Pflegedienst kommt morgens und abends, und meine Tochter besucht mich zweimal pro Woche. Den Umbau des Badezimmers – eine bodengleiche Dusche statt der Badewanne – hat zum Teil die Pflegekasse bezahlt. Ohne diese Hilfe hätte ich längst ausziehen müssen. Ich kenne hier jede Stufe und jedes Geräusch, und vom Küchenfenster aus sehe ich den Baum, den ich zur Geburt meiner Tochter gepflanzt habe. Den Haushalt mache ich zum großen Teil noch allein, es dauert eben alles länger. Mittags koche ich mir etwas Einfaches, nachmittags löse ich Kreuzworträtsel oder höre Radio. Am Handgelenk trage ich einen Knopf, mit dem ich im Notfall Hilfe rufen kann. Gebraucht habe ich ihn bisher zum Glück nur einmal."),
   ("Dagmar, 55","Meine Mutter lebt seit einem Jahr bei uns. Am Anfang dachte ich, das schaffen wir problemlos. Inzwischen merke ich, wie anstrengend es ist, Beruf, Familie und Pflege unter einen Hut zu bringen. Mein Mann und ich haben kaum noch Zeit für uns. Ich habe jetzt Kontakt zu einer Beratungsstelle aufgenommen, um herauszufinden, welche Entlastung es gibt. Sie ist oft verwirrt und steht nachts auf, weil sie glaubt, sie müsse zur Arbeit. Dann sitze ich mit ihr in der Küche und koche ihr einen Tee, und um sechs klingelt mein Wecker. Ich habe sie sehr lieb, und es gibt auch schöne Stunden, wenn sie zum Beispiel alte Lieder singt und jede Strophe kennt. Aber neulich habe ich im Büro einfach angefangen zu weinen, und da wusste ich, dass sich etwas ändern muss."),
   ("Kurt, 70","Meine Frau und ich haben uns bewusst für ein Mehrgenerationenhaus entschieden. Hier wohnen Familien, Studenten und Rentner unter einem Dach. Ich helfe den Kindern aus dem zweiten Stock bei den Mathe-Hausaufgaben, dafür tragen die Eltern uns schwere Einkäufe hoch. Das ist ein Geben und Nehmen. Allerdings waren die Wohnungen nicht billig, und die Wartelisten sind lang. Fast vier Jahre hat es gedauert, bis endlich etwas für uns frei wurde. Im Erdgeschoss gibt es einen großen Raum, in dem gemeinsam gefeiert, gebastelt und einmal im Monat Kino gemacht wird. Meine Frau hat dort einen Nähkurs angefangen, zu dem inzwischen auch zwei Studenten kommen. Wer seine Ruhe haben will, macht einfach die Wohnungstür zu, das nimmt einem keiner übel. Mir gefällt, dass im Treppenhaus immer etwas los ist.")],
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
  """Seit 2023 dürfen in der Europäischen Union bestimmte Insekten als Lebensmittel verkauft werden, darunter Mehlwürmer, Heuschrecken und Grillen. (10) ___ In vielen Ländern Asiens, Afrikas und Lateinamerikas gehören Insekten dagegen seit Jahrhunderten selbstverständlich zur Ernährung. In Thailand etwa kauft man sie abends am Straßenstand, geröstet und gesalzen, und knabbert sie wie hier Erdnüsse oder Chips.

Befürworter sehen in Insekten eine Antwort auf die Frage, wie sich eine wachsende Weltbevölkerung ernähren lässt. (11) ___ Für ein Kilogramm Insektenprotein werden nur ein Bruchteil des Futters, des Wassers und der Fläche benötigt, die für die gleiche Menge Rindfleisch nötig wären. Außerdem lassen sie sich auch auf kleinem Raum züchten, zum Beispiel in Kisten, die in einer leeren Halle übereinandergestapelt werden.

Auch ernährungsphysiologisch schneiden Insekten gut ab. (12) ___ Zudem enthalten sie wertvolle Fettsäuren, Eisen und Vitamine. Sportler interessieren sich deshalb schon länger dafür. In einigen Fitnessstudios liegen entsprechende Riegel bereits neben der Kasse.

Trotzdem ist die Skepsis groß. (13) ___ Viele Verbraucherinnen und Verbraucher empfinden schlicht Ekel bei dem Gedanken, ein Tier mit Beinen und Fühlern zu essen. Bei Garnelen, die bei genauer Betrachtung nicht viel anders aussehen, stört das dagegen kaum jemanden. Was als appetitlich gilt, ist offenbar vor allem eine Frage der Gewohnheit.

Hersteller setzen deshalb vor allem auf verarbeitete Produkte. (14) ___ Wer einen Burger oder Nudeln aus Insektenmehl isst, sieht im Idealfall gar nicht, was er zu sich nimmt. Auf der Packung muss es allerdings deutlich stehen. Bei Verkostungen auf Messen zeigten sich viele überrascht, wie unauffällig und leicht nussig das Ganze schmeckt.

Ob sich Insekten in Europa durchsetzen werden, ist offen. (15) ___ Doch auch Sushi galt hierzulande vor dreißig Jahren noch als exotisch – heute findet man es in jedem Supermarkt. Vielleicht braucht es also nur etwas Zeit und ein paar gute Rezepte. Kinder, so berichten Köche, greifen ohnehin meist ohne Zögern zu, während die Eltern noch überlegen.""",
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
  """Eine Kollegin bittet darum, kurzfristig ihre Präsentation zu übernehmen. Der Nachbar fragt, ob man am Wochenende beim Umzug helfen könnte. Die Schule sucht noch Eltern für den Kuchenverkauf. Wer es allen recht machen will, sagt in solchen Situationen meistens Ja – und ärgert sich später, weil die eigene Zeit wieder einmal nicht gereicht hat. Dabei hatte man sich doch fest vorgenommen, am Samstag endlich einmal nichts zu tun.

Die Psychologin Dr. Anna Kessler beschäftigt sich seit Jahren mit dem Phänomen, das in der Fachsprache „People Pleasing“ genannt wird. Betroffene, so Kessler, hätten oft schon in der Kindheit gelernt, dass sie Zuneigung vor allem dann bekommen, wenn sie die Erwartungen anderer erfüllen. „Das Nein-Sagen fühlt sich für sie an wie ein Risiko, abgelehnt zu werden“, erklärt sie. Frauen seien davon häufiger betroffen als Männer, was Kessler vor allem auf gesellschaftliche Rollenbilder zurückführt. Einer ihrer Patienten, ein Ingenieur Mitte vierzig, habe innerhalb eines Jahres vier Kollegen beim Umzug geholfen, zwei Vereinskassen geführt und die Katze seiner Vermieterin gepflegt, obwohl er gegen Katzenhaare allergisch sei. Auf die Frage, was er selbst gern unternehmen würde, habe er lange geschwiegen.

Die Folgen können erheblich sein. Wer ständig die eigenen Bedürfnisse zurückstellt, gerät auf Dauer in eine Spirale aus Überlastung und Frust. Studien zeigen, dass Menschen, denen es schwerfällt, Grenzen zu setzen, ein höheres Risiko für Burn-out haben. Paradoxerweise leiden oft auch die Beziehungen: Wer nie Nein sagt, wirkt auf andere mitunter wenig authentisch, und angestauter Ärger entlädt sich irgendwann in einem unpassenden Moment. Dann genügt eine falsch eingeräumte Spülmaschine für einen Streit, bei dem es in Wahrheit um etwas ganz anderes geht.

Wie lässt sich das ändern? Kessler empfiehlt, mit kleinen Schritten zu beginnen. Statt sofort zuzusagen, könne man sich Bedenkzeit erbitten: „Ich schaue in meinen Kalender und melde mich morgen.“ So gewinne man Abstand und könne in Ruhe abwägen, ob man die Bitte wirklich erfüllen möchte. Hilfreich sei außerdem, ein Nein zu begründen, ohne sich ausführlich zu rechtfertigen. Lange Erklärungen vermittelten dem Gegenüber nur, dass man selbst unsicher sei. Üben lasse sich das zunächst dort, wo wenig auf dem Spiel stehe: beim Verkäufer, der noch eine Zusatzversicherung anbietet, oder bei der Frage nach einem weiteren Stück Torte. Die meisten seien überrascht, wie undramatisch die Reaktion ausfalle.

Auch der Arbeitsplatz spielt eine Rolle. In Unternehmen, in denen Überstunden als Zeichen von Engagement gelten, fällt es Mitarbeitenden besonders schwer, zusätzliche Aufgaben abzulehnen. Führungskräfte, so Kessler, sollten deshalb ausdrücklich klarmachen, dass ein begründetes Nein kein Zeichen von mangelnder Leistungsbereitschaft ist.

Ganz ablegen müsse man die Hilfsbereitschaft übrigens nicht, betont die Psychologin. Es gehe nicht darum, egoistisch zu werden, sondern darum, bewusst zu entscheiden, wann man Ja sagt – und das dann auch gern tut. Der Ingenieur führt übrigens nur noch eine Vereinskasse. Die Katze besucht er weiterhin, aber ohne schlechtes Gewissen nur einmal pro Woche und mit einer Tablette in der Tasche. Er habe gemerkt, sagt er, dass seine Freunde ihn auch mögen, wenn er einmal keine Zeit habe.""",
  [("Viele Menschen ärgern sich, nachdem sie zugesagt haben, weil …",["ihnen dann die Zeit für sich selbst fehlt.","sie die Aufgabe nicht gut erledigt haben.","die anderen sich nicht bedankt haben."],"Su propio tiempo no alcanza."),
   ("Laut Dr. Kessler entsteht das Verhalten häufig, weil Betroffene …",["früh gelernt haben, dass Anpassung belohnt wird.","von Natur aus besonders hilfsbereit sind.","Angst haben, sonst ihre Stelle oder eine Beförderung zu verlieren."],"Aprendieron de niños que el afecto llega al cumplir expectativas."),
   ("Wer nie Nein sagt, …",["kann auf andere unehrlich wirken.","hat meistens besonders gute Beziehungen.","wird seltener krank."],"«wenig authentisch»."),
   ("Kessler rät, …",["sich vor einer Entscheidung Zeit zu nehmen.","ein Nein immer ausführlich zu erklären.","grundsätzlich alle Bitten abzulehnen."],"Pedir tiempo para pensarlo; las explicaciones largas transmiten inseguridad."),
   ("Führungskräfte sollten …",["deutlich machen, dass ein Nein akzeptiert wird.","in Zukunft jede Überstunde deutlich besser bezahlen.","weniger Aufgaben verteilen."],"Un no razonado no es falta de compromiso."),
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
  ("Edith, Rentnerin, Bonn","Seit mein Mann gestorben ist, ist mein Kater mein wichtigster Gefährte. Ohne ihn wäre ich völlig einsam. Wer alten Menschen ihr Tier verbietet, nimmt ihnen ein Stück Lebensqualität. Morgens um sechs steht er neben meinem Bett und beschwert sich, dann muss ich aufstehen, ob ich will oder nicht. Meine Tochter sagt, seitdem klinge ich am Telefon wieder fröhlicher.","b"),
  [("Holger, Vermieter, Hannover","Nach dem Auszug meiner letzten Mieter musste ich das gesamte Parkett erneuern lassen – zerkratzt vom Hund. Die Kaution hat nicht annähernd gereicht. Dazu kamen zwei Türen und ein Geruch, der erst nach Wochen verschwunden war. Am Ende bin ich auf fast viertausend Euro sitzen geblieben, und die Leute waren längst in Spanien.","a","Daños que paga el casero."),
   ("Nadine, Mieterin, Leipzig","In meinem Vertrag steht, dass alle Haustiere verboten sind. Dabei habe ich nur zwei Meerschweinchen. Man sollte jeden Fall einzeln prüfen, statt pauschal alles zu verbieten. Die beiden wohnen im Kinderzimmer und machen weniger Lärm als mein Kühlschrank. Mein Nachbar über mir spielt dagegen jeden Abend Schlagzeug, und das steht in keinem Vertrag.","e","Una prohibición general no es justa."),
   ("Lukas, Tierschützer, Köln","Ein Schäferhund in einer Zweizimmerwohnung im vierten Stock ohne Garten – das ist Tierquälerei. Wer so wohnt, sollte sich kein großes Tier anschaffen. Bei uns im Heim landen jedes Jahr solche Fälle: jung, kräftig, völlig nervös, weil sie den halben Tag auf dreißig Quadratmetern eingesperrt waren. Schuld daran ist nie der Hund.","h","Los animales no caben en pisos pequeños."),
   ("Ayşe, Mutter, Nürnberg","Seit unsere Tochter einen Hasen hat, kümmert sie sich jeden Tag selbst ums Füttern und Saubermachen. Sie ist viel selbstständiger geworden. Als er im Frühjahr krank war, hat sie ihr ganzes Taschengeld für die Tierärztin angeboten. Und das von einem Kind, das vorher nicht einmal seine Socken weggeräumt hat.","f","Los niños aprenden responsabilidad."),
   ("Dr. Fischer, Arzt, Mainz","Ich behandle viele Patienten mit Tierhaarallergie. In Mehrfamilienhäusern können Haare über Treppenhaus und Lüftung in andere Wohnungen gelangen. Darauf muss Rücksicht genommen werden. Eine Patientin von mir musste in diesem Jahr zweimal nachts mit Atemnot in die Klinik, obwohl sie selbst nie ein Tier hatte. Die Katzen wohnten eine Etage tiefer.","g","Proteger a los alérgicos."),
   ("Bärbel, Hausverwalterin, Kiel","Oft entsteht Streit, weil ein Hund ständig bellt. Ich fände es sinnvoll, wenn die anderen Mieter vor einer Genehmigung gefragt würden. Meistens erfahre ich erst davon, wenn schon böse Briefe im Aufzug hängen. Dabei ließe sich vieles vorher klären, wenn alle einmal an einem Tisch sitzen würden.","c","Que los vecinos opinen. La d es la que sobra.")]),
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
  [("Laura, 32","Ich wohne in München und habe mein Auto vor zwei Jahren verkauft. Mit U-Bahn, Fahrrad und gelegentlich einem Carsharing-Wagen komme ich überall hin. Ich spare dadurch jeden Monat mehrere Hundert Euro, vor allem für den Parkplatz, der hier ein Vermögen kostet. Nur wenn ich meine Eltern im Allgäu besuche, wird es umständlich: Der Bus fährt am Wochenende kaum. Beim letzten Mal habe ich an einem Sonntag fast zwei Stunden an einer Haltestelle gesessen, mit einem Kuchen auf dem Schoß. In der Stadt dagegen vermisse ich meinen alten Wagen überhaupt nicht. Früher bin ich abends oft zwanzig Minuten um den Block gefahren, um eine freie Lücke zu finden. Heute stelle ich mein Rad in den Hof und bin da. Größere Einkäufe lasse ich mir liefern, und zum Baumarkt nimmt mich eine Kollegin mit."),
   ("Bernd, 49","Als Handwerker ohne eigenes Fahrzeug? Undenkbar. Ich transportiere jeden Tag Werkzeug und Material zu verschiedenen Baustellen. Was mich stört, ist, dass Autofahrer in der Politik inzwischen fast als Umweltsünder dargestellt werden. Dabei habe ich mir extra einen Elektro-Transporter gekauft, obwohl der deutlich teurer war. Morgens um sechs lade ich Bohrmaschinen, Kabel und manchmal eine ganze Badewanne ein. Das soll mir mal jemand in der Straßenbahn vormachen. Der neue Wagen fährt ruhig und zieht gut, und auf dem Betriebshof haben wir inzwischen zwei Ladestationen. Trotzdem hat mir letztens ein junger Mann an der Ampel zugerufen, ich solle doch bitte zu Fuß gehen. Ich habe ihm angeboten, meinen Werkzeugkasten zu tragen. Da war er dann still."),
   ("Svenja, 21","Ich mache gerade meinen Führerschein, obwohl ich in Berlin eigentlich keinen brauche. Meine Eltern meinen, das gehöre einfach dazu, und ehrlich gesagt sehe ich es auch als eine Art Versicherung: Wer weiß, wo ich später mal wohne. Ein eigenes Auto kaufen werde ich mir aber sicher nicht so bald – dafür fehlt mir schlicht das Geld. Die Theorieprüfung habe ich beim ersten Mal bestanden, beim Einparken schwitze ich allerdings immer noch. Mein Fahrlehrer bleibt zum Glück ganz ruhig, auch wenn hinter uns alle hupen. Die Hälfte der Kosten übernehmen meine Großeltern, für den Rest arbeite ich in den Semesterferien in einer Bäckerei. Zur Uni fahre ich weiter mit der U-Bahn, da kann ich lesen und muss mich um nichts kümmern. In meinem Freundeskreis hat übrigens kaum jemand einen Führerschein."),
   ("Horst, 67","Wir wohnen in einem Dorf in der Eifel, der nächste Supermarkt ist acht Kilometer entfernt. Ohne Auto wären meine Frau und ich hier aufgeschmissen. Langsam mache ich mir allerdings Gedanken, wie lange ich noch sicher fahren kann. Meine Augen werden schlechter. Unser Sohn hat vorgeschlagen, dass wir in die Stadt ziehen, aber das kann ich mir nicht vorstellen. Nachts und bei Regen lasse ich den Wagen inzwischen lieber stehen. Zur Ärztin, zur Apotheke, zum Friseur, alles liegt in verschiedenen Orten, und der Schulbus nimmt uns zwar mit, aber eben nur, wenn Schule ist. Im Dorf überlegen einige, einen kleinen Bus anzuschaffen, den Freiwillige fahren. Da würde ich sofort mitmachen, zumindest als Fahrgast. Hier haben wir unseren Garten und unsere Bienen, und in einer Stadtwohnung wüsste ich gar nicht, was ich den ganzen Tag tun soll.")],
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
  """Der demografische Wandel stellt die Pflege in Deutschland vor enorme Herausforderungen. (10) ___ Bis 2035 könnten nach Berechnungen des Instituts der deutschen Wirtschaft rund 500.000 Pflegekräfte fehlen. Schon heute bleiben in manchen Heimen Zimmer leer, nicht weil es an Interessenten mangelt, sondern weil niemand da ist, der sich um sie kümmern könnte.

Große Hoffnungen ruhen deshalb auf der Technik. (11) ___ Manche können Bewohner beim Aufstehen unterstützen, andere erinnern an die Einnahme von Medikamenten oder spielen mit Demenzkranken Gedächtnisspiele. In einem Haus in Bayern heißt das Gerät Emma, trägt eine Fliege und wird von den Bewohnern beim Frühstück mit Namen begrüßt.

In Japan, wo die Gesellschaft noch schneller altert als in Deutschland, sind solche Geräte bereits weiter verbreitet. (12) ___ Dort ist zum Beispiel eine robbenähnliche Kuschelfigur namens Paro im Einsatz, die auf Berührung und Stimmen reagiert. Eine Bewohnerin in Osaka soll das Tier sogar jeden Abend zugedeckt haben. Ob man Menschen damit täuscht oder ihnen einfach eine Freude macht, darüber wird auch dort diskutiert.

Pflegewissenschaftler sehen die Entwicklung differenziert. (13) ___ Was Pflege aber im Kern ausmache – Zuwendung, Empathie, ein echtes Gespräch –, könne keine Maschine ersetzen. Wer nachts Angst habe, brauche keine freundliche Computerstimme, sondern jemanden, der sich ans Bett setzt und die Hand hält.

Auch ethische Fragen sind noch ungeklärt. (14) ___ Und wer haftet, wenn ein Roboter einen Fehler macht und ein Mensch zu Schaden kommt? Bisher gibt es darauf je nach Land ganz unterschiedliche Antworten. Fachleute fordern deshalb klare Regeln, bevor die Geräte in großer Zahl eingesetzt werden.

Die Pflegekräfte selbst stehen der Technik übrigens offener gegenüber als vermutet. (15) ___ Voraussetzung sei allerdings, dass die Geräte zuverlässig funktionieren und keine zusätzliche Arbeit verursachen. „Wenn mir jemand das schwere Heben abnimmt, ist mir egal, ob er aus Metall ist“, sagt ein Pfleger aus Bremen. Geärgert habe er sich nur, als er einmal eine halbe Stunde nach der Gebrauchsanweisung suchen musste.""",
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
  """Fitnessarmband, Schlaf-App, Spezialkissen für 200 Euro: Rund um den Schlaf ist in den vergangenen Jahren ein milliardenschwerer Markt entstanden. Immer mehr Menschen lassen nachts ihre Schlafphasen messen und bekommen am Morgen eine Bewertung, wie erholsam die Nacht war. Was als Hilfe gedacht ist, kann jedoch auch das Gegenteil bewirken, warnen Schlafmediziner. Der Versicherungsangestellte Dirk Maas etwa wachte lange Zeit gut gelaunt auf, bis er nach dem Handy griff. Dort stand dann „62 von 100 Punkten“, und plötzlich fühlte er sich müde.

Der Neurologe Prof. Thomas Brandt vom Schlaflabor der Charité in Berlin beobachtet zunehmend Patientinnen und Patienten, die er als „Schlafoptimierer“ bezeichnet. „Sie kommen mit ausgedruckten Statistiken in die Sprechstunde und sind beunruhigt, weil ihr Gerät ihnen zu wenig Tiefschlaf bescheinigt“, berichtet er. Dabei seien die Messungen vieler Geräte schlicht ungenau. Sie erfassen in der Regel nur Bewegung und Puls; um die Schlafphasen zuverlässig zu bestimmen, müsste man jedoch die Hirnströme messen, wie es im Schlaflabor geschieht. Zwei Geräte am selben Arm lieferten manchmal völlig verschiedene Ergebnisse. Ein Patient habe sogar eine ausgezeichnete Nacht bescheinigt bekommen, während das Armband in Wirklichkeit auf dem Nachttisch gelegen habe.

Gefährlich werde es, wenn Menschen sich so sehr auf ihre Werte fixieren, dass sie deswegen nicht mehr einschlafen können. Fachleute haben für das Phänomen sogar einen eigenen Begriff geprägt: „Orthosomnie“, das zwanghafte Streben nach perfektem Schlaf. Der Druck, gut schlafen zu müssen, sei einer der zuverlässigsten Wege zur Schlaflosigkeit, so Brandt. Schlaf lasse sich nun einmal nicht erzwingen wie ein Trainingserfolg. Er stelle sich ein, wenn man aufhöre, auf ihn zu warten, ähnlich wie eine Katze, die auch nur dann komme, wenn man sie nicht rufe.

Dabei ist unbestritten, dass viele Menschen tatsächlich zu wenig schlafen. Laut einer Studie einer großen Krankenkasse fühlt sich ein Drittel der Erwerbstätigen in Deutschland regelmäßig unausgeschlafen. Die Ursachen sind vielfältig: Schichtarbeit, Stress, Bildschirmnutzung am Abend, aber auch Lärm und zu warme Schlafzimmer.

Statt auf Technik setzt Brandt deshalb auf einfache Regeln, die seit Langem bekannt sind: möglichst immer zur gleichen Zeit ins Bett gehen und aufstehen, abends auf schweres Essen und Alkohol verzichten, das Schlafzimmer kühl und dunkel halten. Wer nach zwanzig Minuten nicht einschlafen könne, solle wieder aufstehen und etwas Ruhiges tun, statt sich im Bett hin und her zu wälzen. Auch der Wecker gehöre so hingestellt, dass man die Ziffern nicht sehen könne. Nichts mache wacher, als um halb vier auszurechnen, wie viele Stunden einem noch blieben.

Ganz verteufeln will der Mediziner die Geräte allerdings nicht. Für manche Menschen könnten sie ein Anlass sein, sich überhaupt mit ihrem Schlaf zu beschäftigen. Wer jedoch über Wochen schlecht schläft und tagsüber erschöpft ist, solle nicht der App vertrauen, sondern ärztlichen Rat suchen. Dirk Maas hat sein Armband inzwischen seinem Neffen geschenkt, der damit seine Fahrradtouren aufzeichnet. Wie er heute schläft, weiß er nicht genau. Er vermutet allerdings: ganz normal.""",
  [("Schlafmediziner warnen, dass Schlaf-Apps …",["Menschen beunruhigen und dadurch den Schlaf verschlechtern können.","grundsätzlich verboten werden sollten.","nur für Patienten geeignet sind, die vorher in einem Schlaflabor untersucht wurden."],"Pueden producir el efecto contrario."),
   ("Viele Geräte messen die Schlafphasen nicht zuverlässig, weil …",["sie die Aktivität des Gehirns nicht erfassen.","sie zu wenig Strom haben.","die meisten Nutzer sie in der Nacht falsch tragen."],"Solo miden movimiento y pulso, no ondas cerebrales."),
   ("Mit „Orthosomnie“ ist gemeint, dass Menschen …",["krampfhaft versuchen, perfekt zu schlafen.","zu viel schlafen.","nachts sehr oft schwere Albträume haben."],"Afán obsesivo por dormir perfecto."),
   ("Laut einer Studie …",["schläft ein großer Teil der Berufstätigen zu wenig.","schlafen Schichtarbeiter besser als andere.","haben die meisten Deutschen kein Problem mit dem Schlaf."],"Un tercio se siente sin descansar."),
   ("Wer nicht einschlafen kann, sollte laut Brandt …",["das Bett verlassen und sich ruhig beschäftigen.","eine Schlaftablette nehmen.","im Bett liegen bleiben, bis er müde wird."],"Levantarse tras veinte minutos."),
   ("Insgesamt meint Brandt, dass die Geräte …",["einen gewissen Nutzen haben können, aber keinen Arzt ersetzen.","völlig nutzlos sind.","in vielen Fällen schneller und besser sind als ein Besuch beim Arzt."],"No los demoniza, pero con problemas largos hay que ir al médico.")]),
 ("Kostenloser Nahverkehr",
  ["Busse und Bahnen sind schon jetzt überfüllt.",
   "Ein kostenloses Angebot würde mehr Menschen zum Umsteigen bewegen.",
   "Die Steuerzahler müssten die Kosten tragen.",
   "Pünktlichkeit ist wichtiger als der Preis.",
   "Auf dem Land würde das kaum etwas ändern.",
   "Menschen mit wenig Geld würden davon profitieren.",
   "Was nichts kostet, wird nicht wertgeschätzt.",
   "Andere Städte haben gute Erfahrungen damit gemacht."],
  ("Pierre, Luxemburg","Bei uns sind Busse und Bahnen seit 2020 im ganzen Land gratis. Die Fahrgastzahlen sind gestiegen, und kaum jemand möchte zurück zum alten System. Ich habe früher auch in Trier gearbeitet und musste dort jeden Morgen erst den Automaten verstehen. Zu Hause steige ich einfach ein und denke gar nicht mehr darüber nach.","h"),
  [("Jana, Pendlerin, Köln","Mir ist egal, ob das Ticket 50 oder 0 Euro kostet. Was mich zur Verzweiflung bringt, sind die ständigen Verspätungen und Zugausfälle. Letzten Monat kam ich elfmal zu spät ins Büro, ich habe es mitgeschrieben. Meine Chefin glaubt mir inzwischen nur noch, wenn ich ihr ein Foto von der Anzeigetafel schicke.","d","La puntualidad importa más."),
   ("Rainer, Landwirt, Uckermark","Bei uns fährt der Bus zweimal am Tag, am Wochenende gar nicht. Ob der kostenlos ist oder nicht, spielt für uns keine Rolle – wir brauchen trotzdem ein Auto. Meine Frau hat im Krankenhaus Frühdienst, der beginnt um sechs. Um diese Zeit steht an unserer Haltestelle höchstens ein Reh. Darüber sollten sich die Herrschaften in Berlin Gedanken machen.","e","En el campo no cambiaría nada."),
   ("Ines, Sozialarbeiterin, Gelsenkirchen","Viele meiner Klienten können sich kein Monatsticket leisten und fahren deshalb schwarz oder gar nicht. Für sie wäre ein Gratisangebot ein Stück Teilhabe. Eine junge Frau hat mir erzählt, dass sie seit einem Jahr nicht mehr im Zentrum war, nicht im Museum und nicht am Fluss, obwohl beides keine halbe Stunde entfernt ist.","f","Beneficio para quien tiene poco dinero."),
   ("Markus, Finanzexperte, Frankfurt","Umsonst ist nichts. Wenn die Fahrgäste nicht zahlen, muss das Geld aus öffentlichen Haushalten kommen – also von uns allen. Dann fehlt es an anderer Stelle, beim Schwimmbad, bei der Schule oder beim Straßenbau. Das kann man so beschließen, aber man sollte es den Leuten vorher auch ehrlich sagen.","c","Lo pagarían los contribuyentes."),
   ("Leonie, Studentin, Freiburg","Morgens um acht passt in die Straßenbahn zur Uni schon jetzt niemand mehr hinein. Wenn das Fahren gratis wird, fahren noch mehr Leute, aber nicht mehr Bahnen. Gestern habe ich zwei Bahnen vorbeifahren lassen und mich in die dritte hineingequetscht, mit dem Rucksack eines Fremden im Gesicht. Umfallen konnte ich dabei wenigstens nicht.","a","Ya van llenos."),
   ("Günther, Rentner, Kassel","Ich glaube, viele würden ihr Auto stehen lassen, wenn sie nicht jedes Mal ein Ticket ziehen müssten. Der Preis ist eine Hürde im Kopf. Mein Nachbar zum Beispiel fährt die zwei Kilometer zum Markt immer mit dem Wagen, weil er nie weiß, welche Zone er braucht. Neulich gab es einen Gratistag, da saß er neben mir.","b","Más gente se cambiaría. La g es la que sobra.")]),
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
  [("Katrin, 39","Unsere Kinder sind acht und elf und haben noch kein eigenes Smartphone. In ihrer Klasse sind sie damit inzwischen fast die Einzigen, und der Druck wächst. Mein Sohn fühlt sich ausgeschlossen, weil sich seine Freunde in einer Chatgruppe verabreden. Wir überlegen jetzt, ihm ein einfaches Handy ohne Internet zu geben. Ganz wohl ist mir dabei aber nicht. Meine Schwester hält uns für altmodisch, sie hat ihrem Sohn schon in der zweiten Klasse ein Gerät gekauft. Jetzt streitet sie jeden Abend mit ihm darüber, wann er es weglegt. Diese Kämpfe möchte ich mir ersparen, solange es geht. Andererseits ist es bitter, wenn ein Elfjähriger allein zu Hause sitzt und erst am nächsten Tag erfährt, dass alle anderen im Schwimmbad waren. Mein Mann und ich diskutieren darüber fast jede Woche."),
   ("Mustafa, 44","Ich arbeite als IT-Berater und halte nichts davon, Kinder von der digitalen Welt fernzuhalten. Meine Töchter programmieren kleine Spiele und schneiden eigene Videos. Wichtig finde ich, dass wir gemeinsam Regeln vereinbart haben – und dass ich mich selbst daran halte. Beim Abendessen liegt bei uns kein Handy auf dem Tisch, auch meins nicht. Unsere Vereinbarung hängt am Kühlschrank, und alle vier haben unterschrieben. Darin steht zum Beispiel, dass die Geräte um acht Uhr abends in eine Schublade im Flur kommen. Letzten Winter haben die Mädchen ein Spiel entwickelt, in dem eine Katze Fische fangen muss. Es hatte viele Fehler, aber sie haben wochenlang gemeinsam daran gearbeitet und dabei nebenbei mehr Mathe gelernt als aus manchem Schulbuch. Das Zeichnen auf Papier haben sie deswegen übrigens nicht aufgegeben."),
   ("Ulrike, 52","Als Grundschullehrerin erlebe ich jeden Tag, welche Folgen zu viel Bildschirmzeit hat. Viele Kinder können sich kaum noch zehn Minuten konzentrieren, und ihr Wortschatz ist erschreckend klein. Ich gebe den Eltern nicht allein die Schuld, sie sind oft selbst überfordert. Aber ich wünsche mir, dass die Schulen sie besser beraten – und dafür bräuchten wir mehr Zeit und Personal. Wenn ich eine Geschichte vorlese, fragen heute manche nach Wörtern, die vor zwanzig Jahren jeder in dem Alter kannte. Am Montagmorgen sind einige so müde, dass sie den Kopf auf den Tisch legen, weil sie das ganze Wochenende gespielt haben. An Elternabenden sitzen dann oft gerade diejenigen, die ohnehin gut informiert sind. Die anderen erreiche ich nur, wenn ich sie einzeln anrufe, und das mache ich inzwischen am Abend in meiner Freizeit."),
   ("Tom, 17","Ehrlich gesagt nerven mich die ganzen Diskussionen. Erwachsene tun so, als ob wir nur sinnlos auf den Bildschirm starren. Ich lerne viel über YouTube, zum Beispiel für Mathe, und halte über Instagram Kontakt zu Freunden aus dem Austauschjahr in den USA. Natürlich gibt es Tage, an denen ich zu lange am Handy hänge. Aber das merke ich selbst und lege es dann weg. Letzte Woche habe ich zum Beispiel endlich verstanden, wie man Wahrscheinlichkeiten berechnet, weil ein Student aus Köln das in acht Minuten besser erklärt hat als unser Buch in einem ganzen Kapitel. Meine Oma glaubt trotzdem, dass ich faul bin, wenn ich mit dem Telefon auf dem Bett liege. Mein Vater dagegen liest dort stundenlang Nachrichten, und zu ihm sagt keiner etwas. Ich finde, man sollte erst einmal fragen, was jemand da eigentlich macht.")],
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
  """Noch vor wenigen Jahren schienen Nachtzüge in Europa ein Auslaufmodell zu sein. (10) ___ Die Deutsche Bahn stellte ihre Schlafwagen 2016 ganz ein. Die Fahrgäste stiegen auf günstige Flüge um, und an vielen Bahnhöfen erinnerte nur noch ein altes Schild an die Verbindungen nach Rom oder Paris.

Inzwischen hat sich das Bild gewandelt. (11) ___ Allen voran die Österreichischen Bundesbahnen, die die Wagen der Deutschen Bahn übernommen und ein großes Netz aufgebaut haben. An langen Wochenenden und in den Ferien sind die Betten auf beliebten Strecken heute oft schon Monate im Voraus vergeben.

Ein Grund für den Erfolg ist das wachsende Umweltbewusstsein. (12) ___ Hinzu kommt der Komfort: Man steigt abends im Stadtzentrum ein und wacht morgens am Ziel auf. Dazwischen liegen ein Abendessen im Abteil, das leise Rattern der Räder und manchmal ein Gespräch mit Fremden, die man sonst nie getroffen hätte.

Doch der Boom hat seine Schattenseiten. (13) ___ Die Wagen sind oft alt, Klimaanlagen fallen aus, und Verspätungen von mehreren Stunden sind keine Seltenheit. Eine Familie aus Köln erzählt, sie habe den Anschluss in Wien so knapp verpasst, dass sie den Zug noch habe abfahren sehen. Lustig finde sie das erst heute.

Hinzu kommt der Preis. (14) ___ Ein Grund dafür sind die hohen Gebühren, die die Bahnunternehmen für die Nutzung der Gleise in jedem Land zahlen müssen, durch das der Zug fährt. Dazu kommt, dass ein Wagen mit Betten viel weniger Personen befördert als ein gewöhnlicher Sitzwagen und tagsüber meist ungenutzt auf einem Abstellgleis steht.

Die EU will den Nachtzugverkehr nun gezielt fördern. (15) ___ Ob das reicht, um mit Billigfliegern mithalten zu können, bleibt abzuwarten. Geduld ist in jedem Fall nötig: Zwischen der Bestellung eines Zuges und seiner ersten Fahrt vergehen mehrere Jahre. Die Freunde des nächtlichen Reisens stört das wenig. Mit Warten kennen sie sich schließlich aus.""",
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
  """„Mit dreißig lernt man keine Sprache mehr richtig“ – dieser Satz hält sich hartnäckig. Tatsächlich zeigen Studien, dass Kinder, die früh mit einer Sprache in Kontakt kommen, diese meist akzentfrei sprechen. Daraus zu schließen, dass Erwachsene schlechtere Sprachlerner seien, wäre jedoch voreilig, sagt die Linguistin Prof. Dr. Sabine Wendt von der Universität Mannheim. Ihr ältester Schüler, erzählt sie, sei 81 Jahre alt gewesen und habe Italienisch lernen wollen, um endlich die Opern zu verstehen, die er seit seiner Jugend mitsinge. Nach zwei Jahren habe er sich in Verona mit einem Kellner über Verdi gestritten.

„Erwachsene haben gegenüber Kindern sogar einige Vorteile“, erklärt Wendt. Sie könnten Grammatikregeln bewusst verstehen und anwenden, verfügten über Lernstrategien und wüssten, wie sie sich Wissen systematisch aneignen. In den ersten Monaten machten Erwachsene deshalb oft schnellere Fortschritte als Kinder. Nur bei der Aussprache seien Kinder langfristig im Vorteil, weil ihr Gehör noch besonders gut zwischen fremden Lauten unterscheiden könne.

Was Erwachsenen häufig im Weg steht, ist laut Wendt weniger das Gehirn als die Lebenssituation. Kinder lernen eine Sprache meist nebenbei, in vielen Stunden täglichen Kontakts, und haben keine Angst, Fehler zu machen. Erwachsene dagegen müssen das Lernen neben Beruf und Familie unterbringen und schämen sich oft, wenn sie sich unbeholfen ausdrücken. „Viele trauen sich nicht zu sprechen, bevor sie perfekt sind – und genau das bremst sie aus“, sagt Wendt. Ein Kind sagt fröhlich „Ich habe gegeht“ und spielt weiter. Ein Abteilungsleiter, der im Kurs denselben Fehler macht, wird rot und meldet sich den Rest der Stunde nicht mehr. Dabei nimmt ihm das außer ihm selbst niemand übel.

Eine wichtige Rolle spielt auch die Motivation. Wer eine Sprache lernt, weil er sie für den Beruf braucht oder weil er in ein anderes Land gezogen ist, bleibt meist länger dabei als jemand, der nur aus Neugier einen Kurs belegt. Besonders erfolgreich sind laut Studien Lernende, die einen persönlichen Bezug zur Sprache haben, etwa durch einen Partner oder Freunde. Auch eine Lieblingsserie oder ein Verein, in dem kaum jemand Englisch spricht, kann diese Wirkung haben. Entscheidend ist, dass man etwas verstehen will und nicht nur verstehen soll.

Wendt rät Erwachsenen, regelmäßig zu üben, statt einmal pro Woche mehrere Stunden zu büffeln. Zwanzig Minuten täglich seien wirksamer als drei Stunden am Samstag. Zudem solle man möglichst früh anfangen zu sprechen, etwa in einem Tandem oder einem Sprachcafé. Apps könnten hilfreich sein, um Vokabeln zu wiederholen, ersetzten aber nicht das echte Gespräch.

Und wie steht es mit dem Akzent? „Ein leichter Akzent ist kein Zeichen von Versagen“, betont Wendt. Entscheidend sei, dass man verstanden werde. Viele Menschen, die als Erwachsene eine Sprache gelernt haben, beherrschen sie auf einem sehr hohen Niveau – und hören sich trotzdem nicht wie Muttersprachler an. Sie selbst spricht seit dreißig Jahren Französisch, hat in Lyon gearbeitet und dort viele Freunde. Trotzdem werde sie beim Bäcker nach dem ersten Satz gefragt, ob sie aus Deutschland komme. Früher habe sie das geärgert, sagt sie. Heute antworte sie „Hört man das?“ und habe damit schon manches nette Gespräch begonnen.""",
  [("Laut Prof. Wendt ist die Annahme, Erwachsene könnten keine Sprache mehr lernen, …",["nicht richtig.","durch Studien bestätigt.","nur für die Grammatik richtig."],"Sería precipitado concluirlo."),
   ("Erwachsene lernen am Anfang oft schneller, weil sie …",["Regeln bewusst verstehen und gezielt lernen können.","ein besseres Gehör haben als Kinder.","mehr Zeit zum Lernen haben."],"Entienden la gramática y tienen estrategias."),
   ("Ein Hindernis für Erwachsene ist, dass sie …",["Angst haben, sich zu blamieren.","sich Wörter schlechter merken können.","zu oft sprechen, ohne nachzudenken."],"Se avergüenzan y no se atreven a hablar."),
   ("Besonders erfolgreich lernen Menschen, die …",["eine persönliche Beziehung zur Sprache haben.","einen Kurs aus Neugier besuchen.","schon in der Kindheit mehrere Sprachen gesprochen haben."],"Pareja o amigos que la hablan."),
   ("Wendt empfiehlt, …",["jeden Tag kurz zu lernen.","vor allem mit Apps zu üben.","erst zu sprechen, wenn man die Grammatik beherrscht."],"Veinte minutos diarios y hablar pronto."),
   ("Über den Akzent sagt Wendt, dass …",["er kein Hindernis für eine gute Sprachbeherrschung ist.","man ihn mit genug Übung und einem guten Lehrer am Ende immer verliert.","er das Verstehen stark erschwert."],"Lo importante es que te entiendan.")]),
 ("Ladenöffnung am Sonntag",
  ["Der Sonntag muss ein Tag der Ruhe bleiben.",
   "Online-Händler haben ohnehin rund um die Uhr geöffnet.",
   "Die Beschäftigten im Handel würden darunter leiden.",
   "Kleine Geschäfte könnten nicht mithalten.",
   "Für Berufstätige wäre es eine Erleichterung.",
   "Touristen erwarten, dass Geschäfte geöffnet sind.",
   "Die Innenstädte würden davon profitieren.",
   "Ausnahmen gibt es schon genug."],
  ("Pfarrer Michael, Paderborn","Der Sonntag ist nicht irgendein Tag. Er gehört der Familie, dem Gottesdienst, der Erholung. Wenn wir ihn zum Einkaufstag machen, verlieren wir etwas Wertvolles. In meiner Kindheit läuteten morgens die Glocken, und danach war es im ganzen Ort still. Diese gemeinsame Pause gibt es nur, wenn sie für alle gilt.","a"),
  [("Melanie, Verkäuferin, Bremen","Ich arbeite schon jeden Samstag bis 20 Uhr. Wenn auch noch der Sonntag dazukommt, sehe ich meine Kinder gar nicht mehr. Mein Jüngster hat mich letztens gefragt, ob ich im Laden wohne. Und glauben Sie bloß nicht, dass einem jemand dafür an einem anderen Tag richtig freigibt.","c","Los empleados sufrirían."),
   ("Erik, Buchhändler, Göttingen","Die großen Ketten können problemlos Personal für den Sonntag einstellen. Ich habe zwei Angestellte – soll ich etwa sieben Tage selbst hinter der Theke stehen? Mein Umsatz würde sich dadurch nur auf mehr Stunden verteilen. Meine Frau und ich haben den Laden vor zwanzig Jahren eröffnet, und ich würde ihn gern noch ein paar Jahre behalten.","d","Las tiendas pequeñas no podrían competir."),
   ("Sarah, Ärztin, Berlin","Unter der Woche habe ich Dienste bis spät in den Abend. Am Sonntag einkaufen zu können, würde mir enorm viel Stress ersparen. Samstags stehe ich dann mit allen anderen, die auch keine Zeit haben, in einer endlosen Schlange. Letzte Woche gab es bei mir drei Abende hintereinander nur noch Knäckebrot.","e","Alivio para quien trabaja."),
   ("Frank, Stadtmarketing, Lübeck","Jedes Wochenende kommen Tausende Besucher aus Skandinavien zu uns. Viele sind enttäuscht, wenn sie am Sonntag vor verschlossenen Türen stehen. Im Rathaus melden sie sich dann und fragen, ob etwas passiert sei. Bei ihnen zu Hause kennt man das nicht, und in keinem Reiseführer wird so richtig davor gewarnt.","f","Los turistas lo esperan."),
   ("Petra, Einzelhandelsverband, Essen","Die Leute bestellen am Sonntag im Internet, was sie am Montag im Laden kaufen könnten. Wir verlieren Kunden an Händler, die nie schließen. Am Abend auf dem Sofa ist das mit zwei Klicks erledigt, und am Dienstag liegt das Paket vor der Tür. Gegen solche Konkurrenz helfen uns freundliche Bedienung und Blumen vor dem Laden wenig.","b","El comercio online abre siempre."),
   ("Jens, Café-Besitzer, Münster","Wenn die Geschäfte offen haben, ist auch die Altstadt voll. Davon hätten nicht nur die Läden etwas, sondern auch Restaurants und Cafés. Beim letzten Mal im Oktober waren bei mir bis zum Abend alle Tische besetzt, und der Käsekuchen war schon um drei ausverkauft. An normalen Sonntagen zähle ich dagegen die Tauben.","g","Ganarían los centros urbanos. La h es la que sobra.")]),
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
  [("Nina, 34","Vor drei Jahren habe ich meinen sicheren Job in einer Werbeagentur gekündigt und ein kleines Café mit Buchladen eröffnet. Die ersten Monate waren ein Albtraum: Ich habe sieben Tage die Woche gearbeitet und trotzdem kaum etwas verdient. Inzwischen läuft es besser, aber Urlaub habe ich seit der Eröffnung nicht gemacht. Bereut habe ich den Schritt trotzdem nie – zum ersten Mal kann ich selbst bestimmen, was ich tue. Die Idee hatte ich schon als Studentin, aber lange fehlte mir der Mut. Zwei Wochen vor der Eröffnung ging dann auch noch die Kaffeemaschine kaputt, und ich saß nachts zwischen den Kartons und habe geheult. Heute kommen viele Stammgäste, manche lesen bei mir ein ganzes Buch und bestellen dazu einen einzigen Tee. Reich wird man damit nicht. Aber wenn ich mittwochs eine Lesung machen will, dann mache ich eine Lesung und muss niemanden fragen."),
   ("Achim, 51","Ich war 15 Jahre lang selbstständiger Fotograf und bin letztes Jahr wieder in eine Festanstellung gewechselt. Die Auftragslage war immer unsicher, und mit dem Smartphone fotografiert inzwischen jeder selbst. Vor allem aber hat mich die Bürokratie zermürbt: Steuern, Versicherungen, Rechnungen – das hat am Ende mehr Zeit gekostet als das Fotografieren. Am Anfang habe ich große Hochzeiten fotografiert und für mehrere Zeitungen gearbeitet. Dann wurden die Honorare immer kleiner, und einer der Redakteure sagte mir ganz offen, die Leser schickten ihre Bilder doch jetzt kostenlos. Heute arbeite ich in der Presseabteilung einer Universität. Der Verdienst kommt pünktlich, und abends schließe ich die Tür hinter mir. Am Sonntag gehe ich manchmal mit der alten Kamera in den Wald, einfach so, zum ersten Mal seit Jahren wieder zum Vergnügen."),
   ("Leyla, 28","Ich programmiere Apps und arbeite für Kunden aus ganz Europa, meistens von meiner Wohnung aus. Der Markt ist riesig, ich könnte doppelt so viele Aufträge annehmen. Was mir manchmal fehlt, ist der Austausch mit Kollegen. Deshalb habe ich mir jetzt einen Platz in einem Coworking-Space gemietet. Dort habe ich übrigens schon zwei neue Kunden kennengelernt. Angefangen habe ich während des Studiums mit einer kleinen Anwendung für einen Sportverein. Der Vorsitzende hat mich weiterempfohlen, und seitdem musste ich nie wieder Werbung machen. Mittlerweile sage ich auch einmal Nein, wenn mir ein Projekt nicht gefällt, das musste ich erst lernen. Mein Tag beginnt um zehn, weil ich morgens zu nichts zu gebrauchen bin, dafür arbeite ich oft bis in den Abend. In einer normalen Firma würde das wohl kaum jemand akzeptieren."),
   ("Peter, 45","Mein Vater hat einen Handwerksbetrieb mit zwölf Angestellten aufgebaut, den ich vor fünf Jahren übernommen habe. Ich habe also nicht bei null angefangen, was vieles leichter gemacht hat. Gleichzeitig spüre ich die Verantwortung: Wenn ich einen Fehler mache, verlieren Menschen ihren Arbeitsplatz. Und gute Fachkräfte zu finden, wird jedes Jahr schwieriger. Einige der älteren Mitarbeiter kennen mich noch als kleinen Jungen, der in der Werkstatt mit Holzresten gespielt hat. Ihnen zu sagen, was sie tun sollen, war im ersten Jahr merkwürdig. Mein Vater kommt noch jeden Freitag vorbei, trinkt einen Kaffee und behauptet, er mische sich nicht ein. Seit Monaten suche ich nun schon jemanden für den Dachbau. Gemeldet haben sich zwei Personen, und eine davon ist zum Gespräch nicht erschienen.")],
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
  """In Skandinavien sind sie seit Jahrzehnten verbreitet, in Deutschland noch eine Ausnahme: Schulen, in denen ein Teil des Unterrichts regelmäßig im Freien stattfindet. (10) ___ Mathematik wird mit Stöcken und Steinen geübt, Biologie direkt am Bach, und im Deutschunterricht schreiben die Kinder Gedichte über das, was sie im Wald beobachten. Bei Regen wird nicht abgesagt, sondern eine Plane zwischen die Bäume gespannt. Im Klassenzimmer stehen dafür an solchen Tagen zwanzig Paar nasse Stiefel.

Die Idee stößt bei Eltern auf großes Interesse. (11) ___ Viele Familien nehmen sogar weite Wege in Kauf, damit ihr Kind einen Platz bekommt. „Mein Sohn kommt schmutzig, müde und glücklich nach Hause“, sagt eine Mutter, die jeden Morgen vierzig Minuten fährt. „Früher hat er sonntagabends Bauchschmerzen bekommen.“

Wissenschaftliche Untersuchungen bestätigen die positiven Effekte. (12) ___ Außerdem bewegen sie sich mehr und sind seltener krank, wie eine dänische Langzeitstudie zeigt. Auch das Miteinander scheint sich zu verändern: Beim gemeinsamen Bauen einer Hütte zählt plötzlich, wer gute Ideen hat, und nicht, wer am schnellsten rechnet.

Kritiker geben allerdings zu bedenken, dass nicht jeder Lernstoff draußen vermittelt werden kann. (13) ___ Auch für Prüfungen müssten die Kinder schließlich lernen, still an einem Tisch zu sitzen. Die meisten Schulen setzen deshalb auf eine Mischung und verbringen den größeren Teil der Woche weiterhin im Gebäude.

Eine große Herausforderung ist zudem die Ausbildung der Lehrkräfte. (14) ___ Einige Hochschulen bieten inzwischen Weiterbildungen in „Draußenpädagogik“ an. Dort üben die Teilnehmenden zum Beispiel, wie man eine Gruppe im Gelände im Blick behält und was zu tun ist, wenn jemand von einer Wespe gestochen wird.

Nicht zuletzt hängt vieles vom Standort ab. (15) ___ Doch selbst in Großstädten finden engagierte Schulen Wege, etwa in Parks oder auf Brachflächen. In Berlin etwa hat eine Klasse einen vergessenen Winkel hinter dem Güterbahnhof zu ihrem Revier erklärt. Zwischen alten Gleisen haben die Kinder dort bereits dreißig verschiedene Pflanzen bestimmt.""",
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
  """Es ist eine der erstaunlichsten Entwicklungen der Musikindustrie: Während CDs kaum noch gekauft werden und die meisten Menschen Musik über Streamingdienste hören, erlebt ausgerechnet die Schallplatte ein Comeback. In Deutschland wurden im vergangenen Jahr mehr als vier Millionen Vinylplatten verkauft, so viele wie seit Anfang der Neunzigerjahre nicht mehr. Auch der Umsatz mit Plattenspielern steigt seit Jahren. Selbst Drogeriemärkte und Möbelhäuser haben inzwischen eine kleine Ecke mit Platten eingerichtet, zwischen Kerzen und Bilderrahmen.

Überraschend ist vor allem, wer die Platten kauft. Es sind keineswegs nur ältere Musikliebhaber, die sich an ihre Jugend erinnern. Laut einer Umfrage des Bundesverbands Musikindustrie ist fast ein Drittel der Käufer jünger als 30 Jahre – eine Generation also, die mit MP3 und Streaming aufgewachsen ist. Viele von ihnen besitzen nicht einmal einen Plattenspieler, sondern kaufen die Platten als Sammelobjekt oder um ihre Lieblingskünstler zu unterstützen. Die Studentin Nele Arndt etwa hat elf Alben an die Wand ihres Zimmers gehängt wie andere Leute Poster. Hören könne sie die Lieder ja jederzeit auf dem Handy, sagt sie. Aber dort könne man nichts anfassen und niemandem etwas zeigen.

Der Musiksoziologe Dr. Jan Kühne erklärt das Phänomen mit dem Bedürfnis nach etwas Greifbarem. „In einer Welt, in der fast alles digital und jederzeit verfügbar ist, gewinnt das Physische an Wert“, sagt er. Eine Schallplatte müsse man aus der Hülle nehmen, auflegen und nach zwanzig Minuten umdrehen. Dieses Ritual zwinge dazu, bewusster zuzuhören, statt Musik nur nebenbei laufen zu lassen. Hinzu komme das große Format des Covers, das für viele Fans selbst ein kleines Kunstwerk sei. Auch die Fehler gehörten dazu. Das leise Knistern am Anfang, ein Kratzer beim dritten Lied: So werde aus einem Massenprodukt mit der Zeit etwas, das es nur ein einziges Mal gebe und an dem eine ganze Geschichte hänge.

Für die Musiker ist der Trend allerdings ein zweischneidiges Schwert. Zwar verdienen sie an einer verkauften Platte deutlich mehr als an Tausenden Streams. Doch die wenigen Presswerke in Europa sind über Monate ausgelastet, sodass gerade kleinere Bands oft lange auf ihre Platten warten müssen. Große Plattenfirmen, die riesige Mengen bestellen, werden bevorzugt behandelt. Eine Band aus Leipzig verkaufte bei ihrer Tournee deshalb Gutscheine statt Alben. Als die Pakete endlich verschickt werden konnten, war fast ein Jahr vergangen, und mancher Fan war inzwischen umgezogen.

Auch aus ökologischer Sicht ist die Schallplatte nicht unproblematisch. Sie besteht aus PVC, einem Kunststoff, dessen Herstellung und Entsorgung umweltschädlich sind. Einige Presswerke experimentieren deshalb mit recyceltem Material oder biologisch abbaubaren Alternativen; der Klang lässt dabei aber teilweise noch zu wünschen übrig.

Dass Vinyl das Streaming verdrängen wird, glaubt niemand ernsthaft. Am Gesamtumsatz der Branche machen Platten nur rund ein Zehntel aus. Doch für viele Fans ist das Hören einer Platte zu einem bewussten Gegenentwurf zum schnellen digitalen Konsum geworden. In einem Plattenladen in Hannover sitzen samstags manchmal drei Generationen nebeneinander und blättern in den Kisten. Gesprochen wird dabei wenig. Aber wenn jemand etwas Besonderes auflegt, sagt der Inhaber, werde es im ganzen Raum still.""",
  [("Im letzten Jahr …",["wurden in Deutschland so viele Schallplatten verkauft wie seit Jahrzehnten nicht.","wurden in Deutschland zum ersten Mal seit Langem deutlich mehr Schallplatten als CDs verkauft.","haben weniger Menschen Musik gestreamt."],"La cifra más alta desde principios de los noventa."),
   ("Viele junge Käufer …",["hören die Platten gar nicht ab.","sind mit Schallplatten aufgewachsen.","kaufen ausschließlich gebrauchte Platten."],"Muchos ni siquiera tienen tocadiscos."),
   ("Laut Dr. Kühne schätzen Menschen an der Schallplatte, dass sie …",["zu konzentrierterem Hören anregt.","besser klingt als digitale Musik.","billiger ist als ein Streaming-Abo."],"El ritual obliga a escuchar con más atención."),
   ("Kleinere Bands …",["müssen oft lange warten, bis ihre Platten produziert sind.","verdienen heute mit Streams im Internet viel mehr als mit ihren Platten.","bekommen von den Presswerken Vorrang."],"Las fábricas están saturadas y priorizan a las grandes."),
   ("Umweltfreundlichere Schallplatten …",["haben noch Schwächen in der Klangqualität.","werden bereits überall hergestellt.","sind für die Käufer noch deutlich teurer als normale."],"El sonido aún deja que desear."),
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
  ("Maria, Sprachwissenschaftlerin, Jena","Wer immer nur von „Ärzten“ und „Ingenieuren“ hört, denkt automatisch an Männer. Studien haben das mehrfach nachgewiesen. Wie wir sprechen, prägt, was wir uns vorstellen. Probieren Sie es einmal mit Kindern aus: Bitten Sie sie, „einen Forscher“ zu malen, und schauen Sie dann, wie viele Bilder eine Frau zeigen. Das Ergebnis überrascht jedes Mal.","b"),
  [("Jörg, Journalist, Hamburg","Sternchen, Doppelpunkte, Unterstriche – unsere Leser verlieren beim Lesen den Faden. Ein Text muss in erster Linie klar sein. Neulich hatten wir einen Satz mit vier solcher Formen hintereinander, den musste ich selbst dreimal lesen. Geschrieben hatte ich ihn übrigens auch selbst. Wir haben ihn dann einfach umgebaut.","c","Textos más difíciles de entender."),
   ("Elif, Studentin, Göttingen","Vor hundert Jahren hat man auch noch ganz anders gesprochen. Neue Formen kommen, alte verschwinden – das ist ein ganz natürlicher Prozess. Meine Oma sagt noch „Fernsprecher“, mein Neffe sagt Wörter, die ich auch nicht verstehe. In dreißig Jahren wundert sich vielleicht niemand mehr darüber, worüber wir uns heute aufregen.","a","La lengua cambia siempre."),
   ("Brigitte, Gleichstellungsbeauftragte, Bonn","Mir ist das Thema wichtig, aber noch wichtiger ist, dass Frauen endlich genauso viel verdienen wie Männer. Darüber sollten wir mehr diskutieren. In meiner Sprechstunde hat mich in diesem Jahr noch niemand auf ein Sternchen angesprochen. Gefragt werde ich nach Teilzeit, nach Beförderungen und danach, warum der Kollege mehr bekommt.","d","Hay problemas más importantes."),
   ("Thomas, Lehrer, Augsburg","Jeder soll so schreiben, wie er möchte. Ich lehne es ab, wenn Universitäten oder Arbeitgeber Vorschriften machen und Studierende sogar Punktabzug bekommen. Meine eigene Tochter macht es, ich mache es nicht, und wir können trotzdem wunderbar miteinander reden. Schwierig wird es erst, wenn jemand mit dem Rotstift danebensteht.","e","Nadie debe estar obligado."),
   ("Sandra, Verein für Inklusion, Kassel","Für Menschen, die nur mühsam lesen können, und für Sehbehinderte mit Vorleseprogrammen sind Sonderzeichen mitten im Wort ein echtes Problem. In unserer Gruppe hat ein Mann neulich nach zwei Zeilen aufgegeben und das Blatt weggelegt. Es war ausgerechnet ein Schreiben, das ihm Unterstützung anbieten sollte.","g","Barrera para personas con dificultades lectoras."),
   ("Harald, Bürgermeister, Erfurt","Wenn sich der Staat an alle Bürger wendet, muss er auch alle ansprechen. Deshalb verwenden wir in unseren Schreiben neutrale Formulierungen wie „Mitarbeitende“. Am Anfang gab es ein paar Anrufe, das gebe ich zu. Inzwischen fällt es kaum noch jemandem auf, und eine Dame hat sich sogar mit einer Karte bedankt.","h","Las administraciones como ejemplo. La f es la que sobra.")]),
 ("die Mietbedingungen eines Ferienhauses",
  ["Buchung und Anzahlung","Anreise und Abreise","Endreinigung","Haustiere","Rauchen","Stornierung","Schäden","Höchstbelegung"],
  "Mietbedingungen · Ferienhaus Seeblick",
  ("Mit der Buchungsbestätigung wird eine Anzahlung von 30 % des Mietpreises fällig. Der Restbetrag ist bis spätestens vier Wochen vor Anreise zu überweisen.","a"),
  [("Das Haus steht am Anreisetag ab 16 Uhr zur Verfügung und muss am Abreisetag bis 10 Uhr geräumt werden. Die Schlüssel erhalten Sie im Schlüsselkasten neben der Eingangstür.","b","Llegada y salida."),
   ("Das Haus ist für maximal sechs Personen ausgelegt. Eine Überbelegung ist nicht gestattet, auch nicht mit Kleinkindern oder zusätzlichen Matratzen.","h","Ocupación máxima."),
   ("Bei Rücktritt bis 60 Tage vor Anreise wird die Anzahlung erstattet. Bei einem späteren Rücktritt ist der volle Mietpreis zu zahlen, sofern das Haus nicht anderweitig vermietet werden kann.","f","Cancelación. La a es trampa por la «Anzahlung».")])),
]
B2_LESEN+=[
B2(9,
 ("Fleisch essen – ja oder nein?",
  [("Hannes, 46","Ich bin auf einem Bauernhof aufgewachsen, bei uns gab es jeden Tag Fleisch. Heute esse ich nur noch am Wochenende welches – und dann vom Metzger aus der Region, der die Höfe persönlich kennt. Das ist teurer, aber ich weiß, woher es kommt. Was mich aufregt, ist das Billigfleisch im Supermarkt: Ein Kilo Hähnchen für drei Euro kann nicht unter vernünftigen Bedingungen produziert worden sein. Bei uns wurde früher zweimal im Jahr geschlachtet, das ganze Dorf hat geholfen, und es wurde alles verwendet, vom Kopf bis zu den Füßen. Meine Kinder finden diese Geschichten schrecklich, ich denke eher mit Respekt daran zurück. Unter der Woche koche ich jetzt viel mit Linsen und Bohnen, das hat mir meine Frau beigebracht. Am Samstag stehe ich dafür gern in der Schlange, denn der Metzger erklärt mir jedes Stück, das er verkauft."),
   ("Mia, 22","Ich lebe seit fünf Jahren vegan. Angefangen hat es mit einer Dokumentation über Massentierhaltung, die mich nicht mehr losgelassen hat. Meine Familie hat das anfangs als Phase abgetan, inzwischen kocht meine Mutter sogar manchmal vegan mit. Schwierig ist es nur auf Reisen oder in Restaurants auf dem Land, wo es oft nichts außer Pommes gibt. Am Abend nach dem Film stand ich vor dem Kühlschrank und konnte die Wurst nicht mehr ansehen. Mein Vater hat damals Wetten angenommen, wie lange ich durchhalte. Heute isst er meine Linsenbolognese, ohne zu fragen, was drin ist. In der Mensa gibt es zum Glück jeden Tag etwas für mich. Aber letzten Sommer in den Bergen habe ich eine ganze Woche lang vor allem Brot mit Tomaten gegessen, weil die Wirtin nur Käse und Speck hatte."),
   ("Rolf, 61","Ich bin Koch und habe dreißig Jahre lang klassische deutsche Küche gemacht: Schweinebraten, Rouladen, Schnitzel. Vor zwei Jahren habe ich mein Restaurant umgestellt und biete jetzt zur Hälfte vegetarische Gerichte an. Das hatte vor allem wirtschaftliche Gründe, weil immer mehr junge Gäste danach gefragt haben. Inzwischen macht es mir aber richtig Spaß, mit Gemüse zu experimentieren. Am Anfang haben ein paar Stammgäste geschimpft, einer hat sogar seine Reservierung abgesagt, weil er dachte, bei mir gebe es jetzt nur noch Salat. Der Schweinebraten steht natürlich weiterhin auf der Karte, den nimmt mir keiner weg. Aber mein Kürbis aus dem Ofen mit Nüssen wird inzwischen öfter bestellt als das Schnitzel. Mein junger Kollege in der Küche probiert ständig Gewürze aus, von denen ich mein Leben lang nichts gehört hatte."),
   ("Sabine, 38","Ich verstehe die ganze Aufregung nicht. Jeder soll essen, was er möchte. Ich habe drei Kinder und einen Job, da muss das Abendessen schnell und günstig sein. Wenn ich mir anhören muss, ich sei schuld am Klimawandel, weil ich Hackfleisch kaufe, werde ich wütend. Die Politik sollte lieber dafür sorgen, dass gesunde Lebensmittel billiger werden. Ich komme um fünf von der Arbeit, um sechs haben alle Hunger, und jedes meiner Kinder mag etwas anderes. Mit Hackfleisch und Nudeln sind sie alle zufrieden, und das ist an manchen Tagen schon viel wert. Eine Bekannte hat mir neulich beim Einkaufen in den Wagen geschaut und die Augenbrauen hochgezogen. Sie hat keine Kinder und verdient das Doppelte. Wer so viel Zeit und Geld hat, kann natürlich leicht über andere reden.")],
  ("Wer arbeitet in der Gastronomie?","c"),
  [("Wer achtet besonders auf die Herkunft des Fleisches?","a","Carnicero local que conoce las granjas."),
   ("Wer wurde durch einen Film zum Umdenken gebracht?","b","Un documental sobre ganadería industrial."),
   ("Wer hat sein Angebot aus finanziellen Überlegungen verändert?","c","Por razones económicas."),
   ("Wer fühlt sich von anderen moralisch unter Druck gesetzt?","d","Le culpan del cambio climático."),
   ("Wer hat Schwierigkeiten, unterwegs passendes Essen zu finden?","b","En viajes y restaurantes rurales."),
   ("Wer wünscht sich politische Maßnahmen?","d","Que la comida sana sea más barata."),
   ("Wer hat seine Familie beeinflusst?","b","Su madre ya cocina vegano a veces."),
   ("Wer hat mit der Zeit Freude an etwas Neuem entdeckt?","c","Experimentar con verduras le divierte."),
   ("Wer hat seinen Fleischkonsum reduziert?","a","Solo los fines de semana.")]),
 ("Wer rettet die Innenstädte?",
  """Leere Schaufenster, geschlossene Kaufhäuser, Ein-Euro-Läden: In vielen deutschen Innenstädten ist der Niedergang unübersehbar. (10) ___ Allein in den letzten fünf Jahren haben Zehntausende Geschäfte geschlossen. Wo früher am Samstag kaum ein Durchkommen war, hört man heute die eigenen Schritte. In einem verlassenen Schuhgeschäft hängt noch das Plakat vom letzten Räumungsverkauf.

Die Hauptursache ist bekannt: der Onlinehandel. (11) ___ Hinzu kommen hohe Mieten, die sich vor allem kleine Läden kaum noch leisten können. Mancher Inhaber gibt auch einfach auf, weil er keinen Nachfolger findet, der das Risiko übernehmen möchte.

Viele Städte suchen deshalb nach neuen Konzepten. (12) ___ In Hanau etwa ist in ein ehemaliges Kaufhaus eine Stadtbibliothek gezogen, in Lübeck eine Markthalle mit regionalen Produkten. Wo einst Mäntel und Koffer verkauft wurden, sitzen jetzt Schulklassen beim Vorlesen, und im Erdgeschoss gibt es Kaffee. Die umliegenden Geschäfte berichten, dass seither auch zu ihnen wieder mehr Menschen kommen.

Stadtplaner betonen, dass die Innenstadt der Zukunft nicht mehr allein vom Einkaufen leben kann. (13) ___ Wer in der Innenstadt wohnt, sorgt dafür, dass sie auch abends belebt ist. Vor hundert Jahren war das übrigens selbstverständlich: Unten befand sich der Laden, darüber lebte die Familie des Besitzers, und im Hof wurde gearbeitet.

Ein Problem sind allerdings die Eigentümer der Immobilien. (14) ___ Statt die Miete zu senken, lassen manche Besitzer Läden lieber jahrelang leer stehen. Für die Nachbarn ist das ärgerlich, denn ein dunkles Schaufenster schadet der ganzen Straße. Einen Ansprechpartner zu finden, ist für die Stadtverwaltung mitunter reine Detektivarbeit.

Einige Kommunen greifen deshalb zu ungewöhnlichen Mitteln. (15) ___ Junge Unternehmer können dort für einige Monate zu günstigen Bedingungen ausprobieren, ob ihre Geschäftsidee funktioniert. In einer Stadt in Hessen ist auf diese Weise eine Werkstatt für Taschen entstanden, die inzwischen vier Personen beschäftigt. Eine Eisdiele mit Gemüsesorten musste dagegen nach drei Monaten wieder schließen.""",
  ["Die Pandemie hat diese Entwicklung noch beschleunigt.",
   "Immer mehr Menschen bestellen Kleidung, Bücher und Elektronik bequem im Internet.",
   "Statt Geschäften sollen Kultur, Bildung und Gastronomie die Menschen anlocken.",
   "Sie mieten leer stehende Läden selbst an und vermieten sie günstig weiter.",
   "Notwendig sei eine Mischung aus Einkaufen, Arbeiten, Freizeit und Wohnen.",
   "Häufig sind es Fonds, die mit hohen Renditen kalkulieren und keinen Bezug zur Stadt haben.",
   "Die meisten Kunden bevorzugen inzwischen Einkaufszentren am Stadtrand.",
   "Parkplätze in der Innenstadt sind kostenlos."],
  [("a","Agrava la decadencia; luego la cifra."),
   ("b","Desarrolla la causa: compras online."),
   ("c","Nuevos conceptos; luego ejemplos de cultura y mercado."),
   ("e","Mezcla de usos; la frase siguiente habla de vivir allí."),
   ("f","Quiénes son los propietarios; luego su conducta."),
   ("d","Medida inusual: alquilar locales y realquilarlos; «dort» los locales.")]),
 ("Die Wiederentdeckung des Mittagsschlafs",
  """In Spanien hat er eine lange Tradition, in China gehört er in vielen Firmen zum Alltag, und in Japan gilt er sogar als Zeichen besonderen Fleißes: der kurze Schlaf nach dem Mittagessen. In Deutschland dagegen hat der Mittagsschlaf lange Zeit einen schlechten Ruf gehabt. Wer am Arbeitsplatz die Augen schloss, galt als faul oder unmotiviert. Doch das ändert sich langsam. Prominente Vorbilder gibt es genug: Von Politikern und Künstlern ist überliefert, dass sie sich am Nachmittag für eine Weile zurückzogen und auf keinen Fall gestört werden wollten.

Schlafforscher sind sich weitgehend einig, dass ein kurzes Nickerchen am frühen Nachmittag positive Effekte haben kann. Der Grund liegt in unserer inneren Uhr: Etwa sieben bis acht Stunden nach dem Aufstehen sinkt die Leistungsfähigkeit vieler Menschen spürbar ab – unabhängig davon, ob sie zu Mittag gegessen haben oder nicht. Ein Schlaf von zehn bis zwanzig Minuten kann dieses Tief ausgleichen. Studien zeigen, dass sich danach Konzentration, Reaktionsfähigkeit und Stimmung messbar verbessern. Besonders deutlich zeigte sich das bei Menschen, die nachts arbeiten oder lange Strecken fahren. Schon eine kurze Pause auf dem Parkplatz verringert bei ihnen die Zahl der gefährlichen Momente am Steuer.

Entscheidend ist allerdings die Dauer. Wer länger als etwa dreißig Minuten schläft, gerät in die Tiefschlafphase. Wird man daraus geweckt, fühlt man sich oft benommen und braucht eine Weile, um wieder richtig wach zu werden. Schlafmediziner sprechen von „Schlafträgheit“. Zudem kann ein zu langer Mittagsschlaf dazu führen, dass man abends schlechter einschläft. Wer unsicher ist, stellt sich am besten einen Wecker. Manche Menschen nehmen auch einen Schlüsselbund in die Hand: Schlafen sie zu tief ein, fällt er zu Boden, und das Geräusch weckt sie wieder auf.

Einige deutsche Unternehmen haben inzwischen Ruheräume eingerichtet, in denen Mitarbeitende sich für kurze Zeit hinlegen können. Ein Versicherungskonzern in Köln etwa bietet abgedunkelte Kabinen mit bequemen Liegen an, die über eine App gebucht werden. Die Erfahrungen seien positiv, heißt es aus dem Unternehmen: Die Räume würden gut genutzt, und die Mitarbeitenden fühlten sich wertgeschätzt. Am Anfang, erinnert sich eine Sachbearbeiterin, sei außer ihr niemand hingegangen, und sie habe sich auf dem Flur umgesehen, ob jemand zuschaue. Seit auch der Abteilungsleiter regelmäßig mit zerdrückter Frisur aus der Kabine komme, müsse man rechtzeitig buchen.

Noch sind solche Angebote jedoch die Ausnahme. Viele Arbeitnehmer haben Hemmungen, sich während der Arbeitszeit hinzulegen, weil sie fürchten, von Kollegen oder Vorgesetzten schief angesehen zu werden. Arbeitsrechtlich ist die Lage eindeutig: Ein Nickerchen ist nur in der Pause erlaubt, nicht während der Arbeitszeit – es sei denn, der Arbeitgeber gestattet es ausdrücklich.

Wer keinen Ruheraum zur Verfügung hat, kann sich laut Experten auch anders behelfen. Schon wenige Minuten mit geschlossenen Augen auf dem Schreibtischstuhl oder ein Spaziergang an der frischen Luft können helfen, das Nachmittagstief zu überwinden. Ein Tipp für Fortgeschrittene: direkt vor dem Nickerchen einen Kaffee trinken. Das Koffein wirkt erst nach etwa zwanzig Minuten – genau dann, wenn man wieder aufwacht. Ob das bei jedem funktioniert, ist umstritten, denn auf Kaffee reagieren Menschen sehr verschieden. Ausprobieren kostet jedoch nichts. Und wer feststellt, dass er mittags überhaupt nicht müde ist, darf selbstverständlich auch einfach wach bleiben.""",
  [("In Deutschland galt der Mittagsschlaf lange als …",["Zeichen mangelnden Arbeitseifers.","gesunde Tradition.","typisch für ältere Menschen."],"Se veía como pereza."),
   ("Das Leistungstief am Nachmittag entsteht vor allem …",["durch den natürlichen Rhythmus des Körpers.","durch ein zu schweres Mittagessen.","durch Schlafmangel in der Nacht."],"Reloj interno, independientemente de la comida."),
   ("Ein zu langer Mittagsschlaf …",["kann dazu führen, dass man sich danach müde fühlt.","verbessert die Konzentration besonders stark.","ist für Erwachsene ungefährlich."],"Inercia del sueño."),
   ("Der Versicherungskonzern in Köln …",["stellt seinen Mitarbeitern spezielle Räume zum Ausruhen zur Verfügung.","verpflichtet alle Mitarbeiter in der Zentrale zu einem Mittagsschlaf von 30 Minuten.","hat die Mittagspause verlängert."],"Cabinas oscurecidas reservables por app."),
   ("Rechtlich gilt, dass ein Nickerchen …",["während der Arbeitszeit nur mit Erlaubnis des Arbeitgebers zulässig ist.","grundsätzlich verboten ist.","immer erlaubt ist, wenn man müde ist."],"Solo en la pausa, salvo permiso expreso."),
   ("Kaffee vor dem Nickerchen soll helfen, weil …",["das Koffein erst nach dem Aufwachen wirkt.","man damit schneller einschläft.","er die Tiefschlafphase verhindert."],"Hace efecto a los veinte minutos.")]),
 ("Pflichtjahr für junge Menschen",
  ["Junge Menschen würden wertvolle Erfahrungen sammeln.",
   "Ein Pflichtdienst verstößt gegen die persönliche Freiheit.",
   "Soziale Einrichtungen brauchen dringend Unterstützung.",
   "Das freiwillige Engagement sollte besser gefördert werden.",
   "Ein Pflichtjahr würde die Gesellschaft stärker zusammenbringen.",
   "Die jungen Leute verlieren wertvolle Zeit für die Ausbildung.",
   "Die Kosten wären zu hoch.",
   "Auch ältere Menschen sollten einen Dienst leisten."],
  ("Klara, Pflegeheimleiterin, Rostock","Uns fehlen an allen Ecken Hände. Jeder junge Mensch, der ein Jahr bei uns mithilft, wäre ein Gewinn für die Bewohner und für das Team. Es geht ja nicht um schwierige Dinge: vorlesen, spazieren gehen, beim Essen helfen. Im Moment schaffen wir an manchen Tagen gerade einmal das Allernötigste, und das tut allen weh.","c"),
  [("Moritz, Schüler, 18, Hamburg","Ich habe einen Studienplatz in Medizin bekommen. Wenn ich jetzt ein Jahr Dienst leisten muss, bin ich am Ende ein Jahr später fertig – wozu? Meine Mutter rechnet mir schon vor, wie alt ich dann als Facharzt wäre. Mein Freund in Wien fängt im Oktober einfach an, der ist mir dann immer voraus.","f","Pierden tiempo para su formación."),
   ("Dr. Engel, Verfassungsrechtler, Karlsruhe","Der Staat darf Menschen nicht ohne zwingenden Grund ein Jahr ihres Lebens vorschreiben. Das wäre ein schwerer Eingriff in Grundrechte. In einem Notfall mag das anders aussehen. Aber Personalmangel oder der Wunsch nach mehr Gemeinsinn reichen dafür nach meiner Überzeugung nicht aus, so verständlich beides auch sein mag.","b","Atenta contra la libertad personal."),
   ("Sabine, Mutter, Kassel","Mein Sohn hat freiwillig ein Jahr im Kindergarten gearbeitet. Er ist danach viel selbstbewusster gewesen und wusste plötzlich, was er beruflich will. Vorher saß er wochenlang in seinem Zimmer und zuckte mit den Schultern, wenn man ihn nach seinen Plänen fragte. Heute studiert er Sonderpädagogik und erzählt noch immer von „seinen“ Kindern.","a","Experiencias valiosas."),
   ("Hakan, Sozialarbeiter, Duisburg","Wenn Abiturienten und Hauptschüler, Stadt- und Landkinder ein Jahr gemeinsam arbeiten, lernen sie Menschen kennen, denen sie sonst nie begegnen würden. In meinem Jugendzentrum sehe ich, wie gut das tut. Zwei, die sich am Anfang nicht einmal gegrüßt haben, fahren jetzt zusammen in den Urlaub. In der Schule wären sie sich nie über den Weg gelaufen.","e","Uniría más a la sociedad."),
   ("Renate, Rentnerin, Ulm","Warum immer nur die Jungen? Viele Rentner sind fit und hätten Zeit. Ein Gesellschaftsdienst sollte für alle Generationen gelten. Ich bin 67 und trage jeden Morgen Zeitungen aus, weil mir sonst die Decke auf den Kopf fällt. Fragen Sie mich doch einfach, ich könnte nächste Woche anfangen.","h","También los mayores."),
   ("Lisa, Freiwilligendienst-Verband, Berlin","Statt Zwang brauchen wir bessere Bedingungen: mehr Taschengeld, kostenlose Bahntickets, Anerkennung bei der Studienplatzvergabe. Dann melden sich auch mehr Freiwillige. Bei uns hören jedes Jahr Leute auf, bevor sie angefangen haben, weil sie sich die Miete in der neuen Stadt nicht leisten können. Dabei hatten sie sich wirklich darauf gefreut.","d","Fomentar el voluntariado. La g es la que sobra.")]),
 ("die Bedingungen eines Carsharing-Anbieters",
  ["Registrierung","Buchung","Tanken und Laden","Rückgabe des Fahrzeugs","Schäden und Unfälle","Rauchen und Haustiere","Fahrten ins Ausland","Abrechnung"],
  "Nutzungsbedingungen · StadtAuto",
  ("Für die Nutzung ist eine einmalige Anmeldung mit gültigem Führerschein und Personalausweis erforderlich. Der Führerschein muss seit mindestens einem Jahr bestehen.","a"),
  [("Fällt der Tankfüllstand während der Fahrt unter ein Viertel, ist das Fahrzeug mit der im Handschuhfach liegenden Karte aufzutanken. Die Kosten trägt StadtAuto.","c","Repostar."),
   ("Das Fahrzeug ist am Ende der Buchung an seinem festen Stellplatz abzustellen und zu verschließen. Wird es zu spät zurückgebracht, berechnen wir eine Gebühr von 15 € pro angefangene halbe Stunde.","d","Devolución. La h es trampa por la tasa."),
   ("Fahrten in die Nachbarländer Österreich, Schweiz und Frankreich sind gestattet. Für alle anderen Länder ist vorab eine Genehmigung einzuholen.","g","Viajes al extranjero.")])),
]
B2_LESEN+=[
B2(10,
 ("Leben in einer Wohngemeinschaft",
  [("Paula, 25","Ich wohne mit drei anderen in einer WG in Leipzig. Für mich ist das die perfekte Wohnform: Man ist nie allein, aber jeder hat sein eigenes Zimmer. Wir haben einen Putzplan, der meistens funktioniert, und kochen zweimal die Woche zusammen. Ärger gibt es nur, wenn jemand ständig Besuch hat, der dann tagelang bleibt, ohne sich an den Kosten zu beteiligen. Letzten Herbst hat zum Beispiel der Freund einer Mitbewohnerin drei Wochen lang jeden Morgen eine halbe Stunde geduscht. Als die Stromrechnung kam, wollte er davon nichts wissen. Wir haben das beim Abendessen geklärt, und seitdem gilt: Nach vier Nächten zahlt man mit. Ansonsten geht es bei uns friedlich zu. Wenn ich krank bin, steht plötzlich eine Suppe vor meiner Tür, und wenn ich niemanden sehen will, bleibt die Tür eben zu."),
   ("Ralf, 54","Nach meiner Scheidung bin ich in eine WG gezogen – mit 52! Meine Freunde fanden das seltsam, aber für mich war es die richtige Entscheidung. Allein in einer Wohnung hätte ich mich nach der Trennung sehr einsam gefühlt. Meine Mitbewohner sind zwischen 30 und 60 und alle berufstätig. Wir haben uns bewusst gegen Studierende entschieden, weil die Lebensrhythmen zu unterschiedlich sind. Mein bester Freund hat gefragt, ob ich jetzt auch noch mit dem Rucksack durch Asien fahren wolle, und meine Schwester machte sich ernsthafte Sorgen. Ich musste das Ganze wochenlang erklären. Dabei ist es bei uns sehr erwachsen: Jeder hat sein eigenes Regal, die Küche ist sauber, und sonntags frühstücken wir zusammen. In den ersten Monaten hat mir oft schon geholfen, dass abends im Wohnzimmer Licht brannte, wenn ich nach Hause kam."),
   ("Ece, 21","Ich habe es nur ein Semester in meiner ersten WG ausgehalten. Meine Mitbewohner haben bis drei Uhr nachts Partys gefeiert, während ich am nächsten Morgen Prüfungen hatte. Gesprochen wurde darüber nie, jeder hat sich nur still geärgert. Jetzt wohne ich allein in einem winzigen Apartment, das fast doppelt so teuer ist. Aber ich kann endlich schlafen. Einmal habe ich um vier Uhr morgens einen fremden Mann schlafend in der Badewanne gefunden. Beim Frühstück haben alle so getan, als sei das ganz normal, und nur demonstrativ laut die Türen zugemacht. Einen Zettel hat jemand an den Kühlschrank gehängt, unterschrieben hat ihn niemand. Meine neue Wohnung hat zwar nur ein Fenster und eine Küche, in der man sich kaum umdrehen kann. Aber wenn dort etwas herumliegt, dann ist es meins."),
   ("Jakob, 30","Unsere WG gibt es schon seit zehn Jahren, die Bewohner haben in dieser Zeit mehrmals gewechselt. Wenn jemand auszieht, laden wir Bewerber zum „WG-Casting“ ein. Das klingt hart, ist aber wichtig: Am Ende muss die Chemie stimmen. Manchmal haben wir lange gesucht und lieber ein Zimmer zwei Monate leer gelassen, als die falsche Person zu nehmen. Ich selbst bin seit sechs Jahren dabei und damit inzwischen der Älteste. Bei den Treffen kochen wir etwas, stellen ein paar Fragen und schauen vor allem, ob man miteinander lachen kann. Einmal war jemand dabei, der sofort den Kühlschrank kontrolliert hat, da wussten alle Bescheid. An der Wand im Flur hängen Fotos von allen, die jemals hier gelebt haben. Beim Sommerfest kommen viele von ihnen zurück, manche schon mit Kindern.")],
  ("Wer wohnt in einer WG mit Menschen mittleren Alters?","b"),
  [("Wer hat die WG nach kurzer Zeit wieder verlassen?","c","Solo un semestre."),
   ("Wer ärgert sich über Gäste, die nichts bezahlen?","a","Visitas que se quedan días sin pagar."),
   ("Wer erzählt, wie neue Mitbewohner ausgewählt werden?","d","El «casting» de piso."),
   ("Wer hat durch die WG eine schwierige Lebensphase besser überstanden?","b","Tras el divorcio no se sintió solo."),
   ("Wer zahlt jetzt mehr Miete als vorher?","c","Casi el doble."),
   ("Wer kritisiert, dass Probleme nicht offen angesprochen wurden?","c","Nadie hablaba, todos se enfadaban en silencio."),
   ("Wer musste sich für seine Wohnform rechtfertigen?","b","A sus amigos les pareció raro."),
   ("Wer nimmt lieber finanzielle Nachteile in Kauf, als einen unpassenden Mitbewohner aufzunehmen?","d","Dejan el cuarto vacío dos meses."),
   ("Wer schätzt die Mischung aus Gemeinschaft und Privatsphäre?","a","Nunca sola, pero con cuarto propio.")]),
 ("Zurück in die Natur",
  """Der Begriff „Rewilding“ stammt aus dem Englischen und bedeutet so viel wie „Wiederverwilderung“. (10) ___ Statt Landschaften aufwendig zu pflegen, überlässt man sie wieder sich selbst und siedelt gegebenenfalls Tiere an, die früher dort heimisch waren. Umgestürzte Bäume bleiben liegen, Bäche dürfen sich ihren Weg selbst suchen, und wo gestern noch gemäht wurde, wächst morgen vielleicht ein kleiner Wald.

Ein bekanntes Beispiel ist das Oder-Delta an der deutsch-polnischen Grenze. (11) ___ Dort grasen inzwischen wieder Wisente und Wildpferde, und Biber haben ganze Uferabschnitte umgestaltet. Für die Region ist das auch wirtschaftlich interessant: Besucher kommen mit Fernglas und Gummistiefeln und übernachten in Pensionen, die vor zehn Jahren noch leer standen.

Befürworter sehen darin eine Möglichkeit, das Artensterben zu bremsen. (12) ___ Wo der Mensch sich zurückzieht, entstehen oft in kurzer Zeit artenreiche Lebensräume. Totes Holz etwa wird von Käfern besiedelt, die Käfer locken Vögel an, und in verlassenen Baumhöhlen ziehen Fledermäuse ein.

Doch das Konzept ist nicht unumstritten. (13) ___ Sie befürchten, dass ihnen Flächen verloren gehen und große Tiere Schäden an Feldern anrichten. Ein Bauer aus der Gegend erzählt, ein Wisent habe eines Morgens in seinem Mais gestanden und sich durch nichts vertreiben lassen. Schön sei das Tier ja gewesen, sagt er. Den Schaden habe er trotzdem gehabt.

Auch Naturschützer sind sich nicht immer einig. (14) ___ Gerade Wiesen und Heiden, die seit Jahrhunderten von Menschen gepflegt werden, beherbergen nämlich viele seltene Arten, die ohne Pflege verschwinden würden. Schmetterlinge zum Beispiel brauchen offene, sonnige Flächen und kommen in dichtem Gebüsch kaum vor.

Fachleute plädieren daher für einen Mittelweg. (15) ___ An anderen Orten könne die traditionelle Landschaftspflege weitergeführt werden. Wichtig sei außerdem, die Menschen vor Ort früh zu fragen und nicht erst dann, wenn die Entscheidung schon gefallen ist. Sonst fühle sich am Ende nur die Natur wohl.""",
  ["Manche halten das Konzept nicht überall für sinnvoll.",
   "Gemeint ist ein Ansatz im Naturschutz, bei dem die Natur möglichst wenig gesteuert wird.",
   "Auf ehemaligen Weideflächen hat sich dort eine erstaunliche Vielfalt entwickelt.",
   "Besonders Landwirte stehen der Idee skeptisch gegenüber.",
   "In geeigneten Gebieten solle man der Natur freien Lauf lassen.",
   "Studien zeigen, dass sich Pflanzen und Tiere schneller erholen als erwartet.",
   "Wölfe wurden dort bisher nicht beobachtet.",
   "Die Kosten für das Projekt trägt die Europäische Union allein."],
  [("b","Define el término antes de explicar cómo funciona."),
   ("c","«dort» = el delta; luego bisontes y castores."),
   ("f","Datos que apoyan; la frase siguiente lo generaliza."),
   ("d","«Sie» = los agricultores y sus temores."),
   ("a","Desacuerdo entre conservacionistas; «nämlich» lo justifica."),
   ("e","Término medio: en unas zonas libre, «an anderen Orten» cuidado tradicional.")]),
 ("Generation Z im Job",
  """Sie wollen sinnvolle Arbeit, flexible Arbeitszeiten und eine gute Work-Life-Balance – und sie sagen das bereits im Vorstellungsgespräch. Die sogenannte Generation Z, also die zwischen 1995 und 2010 Geborenen, verändert die Arbeitswelt. Viele Personalverantwortliche klagen über hohe Ansprüche, mangelnde Belastbarkeit und eine geringe Bereitschaft, Überstunden zu machen. Doch ist dieses Bild gerechtfertigt?

Der Jugendforscher Dr. Simon Rauch ist skeptisch. „Jede Generation wurde von den Älteren als faul und verwöhnt beschrieben“, sagt er. „Das war bei den Babyboomern nicht anders.“ Seine Studien zeigen, dass junge Beschäftigte durchaus leistungsbereit sind – allerdings unter anderen Bedingungen. Sie wollen verstehen, warum sie eine Aufgabe erledigen, und erwarten regelmäßiges Feedback. Eine Arbeit, die nur dem Gehalt dient, motiviere sie dagegen wenig. Als Beispiel nennt er eine junge Laborantin, die ihren Chef dreimal gefragt habe, wozu eine bestimmte Liste eigentlich diene. Der sei zunächst verärgert gewesen und habe dann herausgefunden, dass sie seit Jahren von niemandem mehr gelesen werde. Abgeschafft worden sei sie noch am selben Tag.

Dass die junge Generation selbstbewusst auftreten kann, hat auch mit dem Arbeitsmarkt zu tun. Weil die geburtenstarken Jahrgänge in Rente gehen, fehlen in vielen Branchen Fachkräfte. Junge, gut ausgebildete Bewerber können sich ihre Stelle deshalb oft aussuchen. „Früher mussten sich Bewerber bei Unternehmen bewerben, heute bewerben sich Unternehmen bei den Bewerbern“, bringt es eine Personalberaterin auf den Punkt. Entsprechend verlaufen manche Gespräche. Es komme vor, erzählt sie, dass ein Zweiundzwanzigjähriger am Ende sage, er melde sich in zwei Wochen, er habe noch drei andere Termine.

Unternehmen reagieren unterschiedlich. Manche bieten Vier-Tage-Wochen, Sabbaticals oder die Möglichkeit, einige Wochen im Jahr aus dem Ausland zu arbeiten. Andere setzen auf flache Hierarchien und Mentoring-Programme, bei denen erfahrene Mitarbeitende Berufsanfänger begleiten. Interessanterweise funktioniert das Mentoring zunehmend auch in umgekehrter Richtung: Junge Beschäftigte zeigen älteren Kollegen, wie sie digitale Werkzeuge effizient nutzen. In einer Kölner Agentur treffen sich solche Paare alle vierzehn Tage zum Mittagessen. Er habe dort gelernt, wie man ein Video schneidet, sagt ein Mitarbeiter von 59 Jahren, und im Gegenzug erklärt, wie man einen wütenden Kunden beruhigt.

Doch nicht alle Konflikte lassen sich so leicht lösen. In Branchen wie Pflege, Gastronomie oder Handwerk sind feste Schichten und körperliche Arbeit nicht wegzudiskutieren. Hier fällt es Arbeitgebern schwer, die Wünsche nach Flexibilität zu erfüllen. Einige Betriebe haben dennoch Wege gefunden, etwa durch Schichtpläne, die die Beschäftigten selbst gestalten. In einer Bäckerei bei Ulm tragen sich die Mitarbeiter in eine Liste ein, wer wann in die Backstube kommt. Zuerst habe es Streit gegeben, dann eine Regel und inzwischen vor allem Tauschgeschäfte.

Rauch rät beiden Seiten zu mehr Gelassenheit. Ältere Führungskräfte sollten nicht jede Forderung als Anmaßung verstehen, Jüngere wiederum akzeptieren, dass nicht jeder Wunsch sofort erfüllbar ist. Am Ende, so der Forscher, wollten alle Generationen dasselbe: eine Arbeit, die sie nicht krank macht und auf die sie stolz sein können. Er selbst sei übrigens Jahrgang 1971, und auch über ihn habe ein Vorgesetzter einmal gesagt, mit solchen Leuten könne man keinen Staat machen. Der Satz hänge heute gerahmt in seinem Büro.""",
  [("Personalverantwortliche kritisieren an der Generation Z, dass sie …",["nicht gern über die normale Arbeitszeit hinaus arbeitet.","zu wenig ausgebildet ist.","zu oft und meistens ohne einen wichtigen Grund den Arbeitgeber wechselt."],"Poca disposición a hacer horas extra."),
   ("Dr. Rauch meint, dass junge Beschäftigte …",["motiviert sind, wenn sie den Sinn ihrer Arbeit erkennen.","weniger leisten als frühere Generationen.","vor allem wegen des Geldes arbeiten."],"Quieren entender el porqué."),
   ("Junge Bewerber können selbstbewusst auftreten, weil …",["viele Unternehmen dringend Personal suchen.","sie besser ausgebildet sind als ältere.","die Gehälter gestiegen sind."],"Falta de personal cualificado."),
   ("Beim umgekehrten Mentoring …",["lernen ältere Mitarbeitende von jüngeren.","begleiten Führungskräfte neue Kollegen.","arbeiten Junge im Ausland."],"Los jóvenes enseñan herramientas digitales."),
   ("In der Pflege und im Handwerk …",["ist Flexibilität schwerer umzusetzen.","gibt es keine Konflikte zwischen den Generationen.","arbeiten kaum junge Menschen."],"Turnos fijos y trabajo físico."),
   ("Rauch empfiehlt, dass …",["beide Generationen mehr Verständnis füreinander zeigen.","Unternehmen alle Wünsche erfüllen.","junge Menschen am Anfang ihre Forderungen an den Beruf aufgeben."],"Más calma por ambas partes.")]),
 ("Werbung für Kinder",
  ["Kinder können Werbung noch nicht durchschauen.",
   "Eltern tragen die Verantwortung, nicht der Staat.",
   "Werbung für ungesunde Lebensmittel fördert Übergewicht.",
   "Ein Verbot würde Arbeitsplätze in der Medienbranche kosten.",
   "Influencer sind gefährlicher als klassische Werbung.",
   "Kinder müssen lernen, kritisch mit Werbung umzugehen.",
   "Freiwillige Regeln der Industrie reichen nicht aus.",
   "Andere Länder haben gute Erfahrungen mit Verboten gemacht."],
  ("Dr. Wolf, Kinderärztin, München","Jedes sechste Kind in Deutschland ist übergewichtig. Wenn im Kinderprogramm ständig Süßigkeiten und Limonade beworben werden, darf man sich nicht wundern. In meiner Praxis sehe ich schon Achtjährige mit zu hohem Blutdruck. Frage ich sie nach ihrem Lieblingsgetränk, singen mir manche gleich das Lied aus dem Spot vor.","c"),
  [("Professor Lang, Medienpsychologe, Köln","Bis zum Alter von etwa acht Jahren können Kinder kaum unterscheiden, ob ein Video unterhalten oder ihnen etwas verkaufen will. In einem unserer Versuche haben wir einen Film mit einem sprechenden Joghurt gezeigt. Die Jüngeren hielten ihn für eine normale Geschichte und wollten wissen, wie es dem Joghurt weiter ergeht.","a","No distinguen la publicidad."),
   ("Kathrin, Mutter von drei Kindern, Dresden","Ich entscheide, was bei uns auf den Tisch kommt. Wenn meine Kinder quengeln, sage ich eben Nein. Dafür brauche ich keine Vorschriften. Ja, das gibt manchmal Tränen an der Kasse, und die Leute gucken. Das gehört nun einmal dazu. Meine Mutter hat es bei uns vieren auch nicht anders gemacht.","b","Responsabilidad de los padres."),
   ("Tobias, Lehrer, Mainz","Verbote helfen nur kurzfristig. Viel wichtiger ist, dass wir im Unterricht zeigen, wie Werbung funktioniert und mit welchen Tricks sie arbeitet. Meine Sechste hat neulich selbst einen Spot für alte Turnschuhe gedreht, mit Musik und Zeitlupe. Danach hat ein Junge gesagt, jetzt sehe er das Fernsehen mit anderen Augen.","f","Aprender a ser críticos."),
   ("Silke, Verbraucherzentrale, Stuttgart","Die Lebensmittelindustrie hat sich vor Jahren selbst Regeln gegeben. Unsere Untersuchungen zeigen aber, dass sie kaum eingehalten werden. Vier von fünf untersuchten Produkten waren deutlich süßer als vereinbart, und auf den Packungen lachten trotzdem lustige Tiere. Auf unsere Briefe haben gerade einmal zwei Hersteller geantwortet.","g","Las reglas voluntarias no bastan."),
   ("Lena, Schülerin, 15, Bremen","Meine kleine Schwester folgt einer YouTuberin, die ständig Spielzeug auspackt. Sie merkt gar nicht, dass das bezahlt ist. Im Fernsehen ist Werbung wenigstens gekennzeichnet. Für sie ist das eine Freundin, die ihr jeden Nachmittag Hallo sagt. Als ich ihr erklärt habe, wie das funktioniert, war sie richtig enttäuscht und wollte mir nicht glauben.","e","Influencers más peligrosos."),
   ("Erik, Ernährungsberater, Oslo","In Norwegen ist Werbung für Kinder unter zwölf seit Langem verboten. Das hat sich bewährt, und niemand hier will das ändern. Meine Kinder sind damit aufgewachsen und haben überhaupt nichts vermisst. Als wir in Hamburg im Urlaub waren, standen sie vor dem Fernseher und fragten, warum der Film ständig aufhört.","h","Experiencia positiva en otros países. La d es la que sobra.")]),
 ("die Regeln eines Gemeinschaftsgartens",
  ["Mitgliedschaft","Beete und Parzellen","Gießen und Wasser","Werkzeug","Kompost","Pflanzenschutz","Ernte","Veranstaltungen"],
  "Gartenordnung · Gemeinschaftsgarten Grüne Mitte",
  ("Mitglied kann jede Person werden, die im Stadtteil wohnt. Der Jahresbeitrag beträgt 25 € und wird zur Deckung der laufenden Kosten verwendet.","a"),
  [("Gemeinschaftliches Werkzeug befindet sich im Gerätehaus. Es ist nach Gebrauch zu reinigen und an seinen Platz zurückzustellen. Defekte Geräte melden Sie bitte im Gartenbüro.","d","Herramientas."),
   ("Chemische Mittel gegen Schädlinge und Unkraut sind im gesamten Garten verboten. Ratschläge zu natürlichen Alternativen gibt es bei unseren monatlichen Gartentreffen.","f","Protección de plantas. La h es trampa: las reuniones se citan al final."),
   ("Obst und Gemüse aus den Gemeinschaftsbeeten dürfen alle Mitglieder pflücken. Bitte nehmen Sie nur so viel, wie Sie selbst verbrauchen. Die privaten Parzellen sind tabu.","g","Cosecha.")])),
]
B2_LESEN+=[
B2(11,
 ("Reisen in Zeiten des Klimawandels",
  [("Isabel, 33","Ich bin seit drei Jahren nicht mehr geflogen. Stattdessen fahre ich mit dem Zug, auch wenn die Reise nach Südfrankreich dann zwei Tage dauert. Inzwischen gehört die Anreise für mich zum Urlaub dazu: Ich lese, schaue aus dem Fenster und übernachte unterwegs in Städten, die ich sonst nie gesehen hätte. Allerdings kann ich mir das nur leisten, weil ich als Lehrerin lange Sommerferien habe. Einmal bin ich wegen eines Streiks in Lyon hängen geblieben. Erst war ich wütend, dann habe ich dort auf einem Markt den besten Käse meines Lebens gegessen und zwei Schweden getroffen, mit denen ich heute noch Karten schreibe. Meine Kollegin fliegt in derselben Zeit nach Thailand und ist abends am Strand. Das gönne ich ihr, sie hat auch kein Recht darauf, sich vor mir zu verteidigen. Für mich fühlt sich Reisen langsam einfach richtiger an."),
   ("Günter, 59","Ich habe mein ganzes Arbeitsleben lang gespart, um im Ruhestand die Welt zu sehen. Jetzt soll ich darauf verzichten, weil die junge Generation das Fliegen plötzlich unmoralisch findet? Ich kompensiere meine Flüge über eine Organisation, die Bäume pflanzt. Mehr kann man von mir nicht verlangen. Vierzig Jahre lang bin ich mit dem Bus zur Fabrik gefahren und habe Urlaub im Schwarzwald gemacht, weil für mehr das Geld nicht reichte. Letztes Jahr stand ich zum ersten Mal in meinem Leben an den Wasserfällen in Brasilien und hatte Tränen in den Augen. Meine Enkelin hat dazu nur gefragt, ob ich wisse, wie viel Kerosin das gekostet habe. Sie meint es ja gut, aber in dem Moment hat sie mir den Tag verdorben."),
   ("Anouk, 27","Als Reisebloggerin lebe ich davon, dass Menschen über ferne Länder lesen. Das schlechte Gewissen fliegt natürlich mit. Ich habe meine Reisen deshalb reduziert: lieber einmal im Jahr für zwei Monate nach Asien als zehnmal für ein Wochenende. Außerdem schreibe ich inzwischen viel über Ziele in Europa, die man gut mit dem Zug erreicht. Wenn man acht Wochen in einem Land bleibt, lernt man die Verkäuferin auf dem Markt kennen und weiß irgendwann, welcher Bus wirklich kommt. Das ergibt ohnehin die besseren Geschichten. Am meisten geklickt wurde in diesem Jahr übrigens mein Bericht über eine Nachtfahrt von Wien nach Rom. Ein paar Hotels wollten danach nicht mehr mit mir zusammenarbeiten, dafür haben sich zwei Bahngesellschaften gemeldet. Es geht also, wenn man ein bisschen umdenkt."),
   ("Dieter, 44","Ich arbeite als Ingenieur und muss beruflich ständig zu Kunden nach Asien und Amerika. Privat versuche ich deshalb, so wenig wie möglich zu reisen. Unseren Familienurlaub verbringen wir meistens an der Ostsee. Ehrlich gesagt finde ich die Debatte etwas einseitig: Es geht immer nur um Urlauber, über Geschäftsreisen redet kaum jemand. Im letzten Jahr habe ich 90 Nächte in Hotels verbracht, und glauben Sie mir, sie sehen irgendwann alle gleich aus. Manchmal fliege ich zwölf Stunden, sitze in einem fensterlosen Raum und fliege wieder zurück. Einiges davon ließe sich gewiss auch am Bildschirm besprechen, aber manche Kunden erwarten nun einmal, dass man ihnen die Hand gibt. Wenn meine Kinder dann im Sommer im Sand graben und ich nirgendwohin muss, bin ich vollkommen glücklich.")],
  ("Wer schreibt beruflich über Reisen?","c"),
  [("Wer verzichtet komplett aufs Fliegen?","a","Hace tres años que no vuela."),
   ("Wer versucht, den Schaden seiner Flüge auszugleichen?","b","Compensación plantando árboles."),
   ("Wer reist seltener, aber dafür länger?","c","Una vez al año dos meses."),
   ("Wer muss aus beruflichen Gründen viel fliegen?","d","Clientes en Asia y América."),
   ("Wer sieht in der langen Anreise einen Gewinn?","a","El viaje forma parte de las vacaciones."),
   ("Wer fühlt sich von Jüngeren moralisch kritisiert?","b","La generación joven lo ve inmoral."),
   ("Wer kann sich eine bestimmte Art des Reisens nur wegen seines Berufs erlauben?","a","Las largas vacaciones de profesora."),
   ("Wer vermisst in der Diskussion einen wichtigen Aspekt?","d","Nadie habla de viajes de negocios."),
   ("Wer hat die Themen seiner Arbeit angepasst?","c","Ahora escribe sobre destinos en tren.")]),
 ("Bäume als Klimaretter?",
  """Bäume pflanzen gegen den Klimawandel – kaum eine Maßnahme ist so populär. (10) ___ Unternehmen werben damit, für jedes verkaufte Produkt einen Baum zu pflanzen, und Prominente rufen zu großen Pflanzaktionen auf. Wer mit dem Spaten in der Hand auf einem Feld steht, hat abends das gute Gefühl, wirklich etwas getan zu haben. Schulklassen machen mit, Vereine und ganze Belegschaften.

Tatsächlich binden Bäume Kohlendioxid aus der Atmosphäre. (11) ___ Eine ausgewachsene Buche nimmt pro Jahr etwa zwölf Kilogramm CO₂ auf. Dazu kommen weitere Vorteile: Wälder kühlen ihre Umgebung, halten den Boden fest und bieten zahllosen Tieren ein Zuhause.

Doch Forscher warnen vor übertriebenen Erwartungen. (12) ___ Bis ein junger Baum nennenswerte Mengen speichert, vergehen Jahrzehnte – Zeit, die wir angesichts der Klimakrise kaum haben. Umgekehrt ist es wichtig, alte Wälder zu erhalten, denn was dort in zweihundert Jahren gewachsen ist, lässt sich nicht einfach ersetzen.

Hinzu kommt, dass viele Pflanzaktionen schlecht geplant sind. (13) ___ In manchen Regionen sterben mehr als die Hälfte der gepflanzten Setzlinge in den ersten Jahren ab. Ein Förster aus Thüringen spricht von „Fotobäumen“: Am ersten Tag seien viele Kameras da, im nächsten trockenen Sommer aber niemand mehr mit einer Gießkanne.

Auch der Ort spielt eine große Rolle. (14) ___ Werden etwa Moore oder artenreiche Wiesen aufgeforstet, kann das der Natur sogar schaden. Fachleute untersuchen deshalb vorher den Boden und befragen Menschen, die die Gegend seit Langem kennen. Das kostet Zeit und ergibt keine schönen Bilder, zahlt sich aber aus.

Experten betonen daher, dass Bäume pflanzen kein Ersatz für die Reduzierung von Emissionen sein kann. (15) ___ Wer jedoch gleichzeitig weiter viel fliegt und Auto fährt, dürfe sich nicht einreden, mit ein paar Bäumen alles wieder gutzumachen. Der Förster drückt es einfacher aus: Man solle beides machen, weniger verbrauchen und mehr pflanzen. Und danach bitte wiederkommen und nachsehen, wie es dem Bäumchen geht.""",
  ["Sie wandeln es bei der Fotosynthese um und speichern den Kohlenstoff im Holz.",
   "Es werden Baumarten gesetzt, die nicht zum Standort passen, oder niemand kümmert sich um die jungen Pflanzen.",
   "Als sinnvolle Ergänzung sei es aber durchaus zu begrüßen.",
   "Nicht jede Fläche eignet sich für einen Wald.",
   "Das Problem ist vor allem die Zeit.",
   "Sie ist einfach, sichtbar und verspricht schnelle Erfolge.",
   "In Deutschland ist die Waldfläche in den letzten Jahren geschrumpft.",
   "Laubbäume wachsen schneller als Nadelbäume."],
  [("f","Explica la popularidad; luego empresas y famosos."),
   ("a","Cómo fijan el CO₂; luego la cifra de la haya."),
   ("e","El tiempo; la frase siguiente lo desarrolla."),
   ("b","Ejemplos de mala planificación; luego la mortalidad."),
   ("d","El lugar; luego turberas y prados."),
   ("c","Complemento positivo; «jedoch» introduce el límite.")]),
 ("Der Wert der Langeweile",
  """Wann haben Sie sich zuletzt richtig gelangweilt? Für viele Menschen dürfte die Antwort schwerfallen. Jede Wartezeit an der Bushaltestelle, jede Werbepause und sogar der Gang zur Toilette wird inzwischen mit einem Blick aufs Smartphone gefüllt. Langeweile scheint aus unserem Alltag nahezu verschwunden zu sein – und das könnte ein Problem sein, meinen Psychologen. Wer sich in einem Wartezimmer umschaut, sieht gesenkte Köpfe. Die Zeitschriften auf dem Tisch werden kaum noch angerührt, und niemand zählt mehr die Löcher in der Deckenplatte.

Lange Zeit galt Langeweile als rein negativer Zustand, als etwas, das man möglichst vermeiden sollte. In den letzten Jahren haben Forscher jedoch begonnen, sie differenzierter zu betrachten. In einem viel zitierten Experiment der britischen Psychologin Sandi Mann mussten Versuchspersonen zunächst eine stumpfsinnige Aufgabe erledigen: Telefonnummern aus einem Telefonbuch abschreiben. Anschließend sollten sie sich möglichst viele Verwendungsmöglichkeiten für zwei Plastikbecher ausdenken. Das Ergebnis: Die gelangweilten Teilnehmer waren deutlich kreativer als eine Vergleichsgruppe, die die erste Aufgabe nicht erledigt hatte. Einer schlug vor, daraus Ohrringe zu machen, ein anderer wollte sie als Lampenschirme für ein Puppenhaus verwenden. Auf solche Einfälle kommt man offenbar nicht, wenn man gerade erst begonnen hat.

Die Erklärung der Forscher: Wenn das Gehirn von außen keine Anreize bekommt, beginnt es, sich selbst zu beschäftigen. Gedanken schweifen ab, Erinnerungen und Ideen verknüpfen sich auf neue Weise. Neurowissenschaftler sprechen vom „Ruhezustandsnetzwerk“, das besonders aktiv ist, wenn wir scheinbar nichts tun. Viele Künstler und Wissenschaftler berichten, dass ihnen die besten Einfälle beim Spazierengehen oder unter der Dusche gekommen sind. Aufschreiben sollte man sie allerdings sofort, denn so schnell, wie sie auftauchen, sind sie oft auch wieder verschwunden.

Doch Langeweile ist nicht automatisch produktiv. Wer sich chronisch langweilt, etwa in einem unterfordernden Job, hat ein erhöhtes Risiko für Depressionen und ungesunde Verhaltensweisen wie übermäßiges Essen oder Trinken. Entscheidend sei, so die Forscher, ob man die Langeweile als Anstoß nutzt, etwas Neues zu beginnen, oder ob man in ihr gefangen bleibt.

Besonders bei Kindern sehen Pädagogen die Entwicklung mit Sorge. Viele Kinder haben einen durchgeplanten Alltag mit Schule, Sportverein, Musikunterricht und Nachhilfe. Freie Zeit wird oft sofort mit Bildschirmmedien gefüllt. Dabei sei gerade die Erfahrung, sich selbst beschäftigen zu müssen, wichtig für die Entwicklung, betont die Erziehungswissenschaftlerin Prof. Ulrike Bach. „Kinder, die sich langweilen dürfen, lernen, eigene Ideen zu entwickeln und ihre Interessen zu entdecken.“ Sie erinnere sich an einen verregneten Sommer bei ihrer Großmutter, in dem es weder Fernseher noch Spielkameraden gegeben habe. Nach drei Tagen Jammern habe sie angefangen, eine Stadt aus Streichholzschachteln zu bauen. Am Ende der Ferien habe sie nicht nach Hause gewollt.

Was also tun? Bach empfiehlt, bewusst Lücken im Alltag zu lassen – für Kinder wie für Erwachsene. Das Smartphone einmal zu Hause zu lassen, auf dem Weg zur Arbeit aus dem Fenster zu schauen oder einfach nur auf dem Sofa zu sitzen, ohne etwas zu tun: Was zunächst unangenehm erscheint, könne sich als erstaunlich wohltuend erweisen. In ihren Vorträgen macht sie dazu gern einen kleinen Versuch: Zwei Minuten lang sollen alle still sitzen und nichts tun. Schon nach dreißig Sekunden werde gehustet und in Taschen gekramt. Gegen Ende aber, sagt sie, breite sich im Saal eine Ruhe aus, die viele gern länger behalten würden.""",
  [("Langeweile ist heute selten, weil …",["viele Menschen jede freie Minute mit dem Handy füllen.","die Menschen mehr arbeiten als früher.","es mehr Freizeitangebote gibt."],"Cada espera se llena con el móvil."),
   ("Im Experiment von Sandi Mann …",["hatten gelangweilte Personen danach mehr Ideen.","sollten die Teilnehmer Telefonnummern auswendig lernen.","waren alle Teilnehmer gleich kreativ."],"Los aburridos fueron más creativos."),
   ("Das „Ruhezustandsnetzwerk“ im Gehirn …",["ist aktiv, wenn wir keine äußeren Reize verarbeiten.","sorgt dafür, dass wir schneller einschlafen.","wird durch Bewegung und durch Geräusche von außen blockiert."],"Muy activo cuando aparentemente no hacemos nada."),
   ("Problematisch ist Langeweile, wenn sie …",["dauerhaft besteht und nicht zu Veränderungen führt.","bei der Arbeit auftritt.","kreative Gedanken auslöst."],"Crónica y sin salida."),
   ("Prof. Bach kritisiert, dass Kinder …",["kaum noch unverplante Zeit haben.","zu wenig Sport treiben.","in der Schule überfordert werden."],"Agenda llena y pantallas."),
   ("Bach rät, …",["sich bewusst Zeiten ohne Beschäftigung zu gönnen.","das Smartphone abzuschaffen.","Kinder in ihrer Freizeit viel mehr als bisher zu fördern."],"Dejar huecos en el día.")]),
 ("Fahrverbote für Diesel",
  ["Die Luftqualität in den Städten muss verbessert werden.",
   "Handwerker und Lieferdienste sind auf ihre Fahrzeuge angewiesen.",
   "Die Autoindustrie sollte für Nachrüstungen bezahlen.",
   "Fahrverbote verlagern den Verkehr nur in andere Straßen.",
   "Die Grenzwerte sind willkürlich festgelegt.",
   "Wer wenig verdient, kann sich kein neues Auto leisten.",
   "Elektroautos sind keine echte Alternative.",
   "Fahrverbote lassen sich kaum kontrollieren."],
  ("Gabi, Anwohnerin, Stuttgart","Ich wohne direkt an einer Hauptstraße. Mein Sohn hat Asthma, und an manchen Tagen kann ich ihn nicht draußen spielen lassen. Saubere Luft ist kein Luxus. Auf dem Balkon habe ich eine kleine Messstation, die er selbst abliest. An den schlechten Tagen malt er einen roten Punkt in den Kalender. Im Januar war fast alles rot.","a"),
  [("Uwe, Elektriker, Essen","Mein Transporter ist acht Jahre alt und läuft einwandfrei. Ohne ihn kann ich meine Kunden in der Innenstadt nicht mehr erreichen. Soll ich deshalb meinen Betrieb schließen? Mit Leiter, Werkzeugkoffer und hundert Metern Kabel kann ich schlecht in die U-Bahn steigen. Und meine Kundin im dritten Stock wartet nicht, bis ich dreimal gelaufen bin.","b","Los artesanos dependen de sus vehículos."),
   ("Hilde, Rentnerin, Hamburg","Mein Diesel ist zwölf Jahre alt. Von meiner kleinen Rente kann ich mir unmöglich ein neues Auto kaufen. Am Ende trifft es wieder die, die ohnehin wenig haben. Dabei fahre ich höchstens einmal in der Woche zum Friedhof und zu meiner Schwester. Der Verkäufer hat mir freundlich eine monatliche Rate ausgerechnet. Ich habe mich bedankt und bin gegangen.","f","Quien gana poco no puede comprar."),
   ("Martin, Verkehrsplaner, Berlin","In Hamburg wurde eine Straße für ältere Diesel gesperrt. Die Folge: Die Autos fahren jetzt durch Wohngebiete, und dort ist die Belastung gestiegen. Vor einer Grundschule haben wir danach doppelt so viele Lkw gezählt wie vorher. Auf der Karte im Rathaus sah das alles sehr überzeugend aus, in der Wirklichkeit eben nicht.","d","El tráfico se desplaza."),
   ("Claudia, Verbraucherschützerin, Köln","Die Hersteller haben bei den Abgaswerten getrickst. Es kann nicht sein, dass die Autofahrer jetzt die Rechnung zahlen. Die Konzerne müssen die Umrüstung übernehmen. Wenn mein Toaster nicht hält, was auf der Packung steht, bringe ich ihn schließlich auch zurück. Bei uns sitzen täglich Menschen, die sich beim Kauf auf den Prospekt verlassen haben.","c","Que pague la industria."),
   ("Thomas, Polizist, München","Wie sollen wir das überprüfen? Man sieht einem Auto von außen nicht an, welche Abgasnorm es hat. Ohne Plakette oder Kameras ist ein Verbot zahnlos. Neulich haben wir einen halben Vormittag lang Papiere angesehen: vierzig Wagen, drei Treffer, zwei Kilometer Stau. In derselben Zeit hatte ich eigentlich etwas Wichtigeres zu tun.","h","Difícil de controlar."),
   ("Prof. Haas, Ingenieur, Aachen","Die Grenzwerte für Stickstoffdioxid sind auf der Straße strenger als in Büros. Das zeigt, dass sie eher politisch als wissenschaftlich begründet sind. Man hätte sich ebenso gut für eine höhere oder niedrigere Zahl entscheiden können, dafür gab es damals in den Kommissionen jeweils Anhänger. Darüber wird in der Debatte leider nie gesprochen.","e","Valores límite arbitrarios. La g es la que sobra.")]),
 ("die Nutzungsbedingungen einer Stadtbibliothek-App",
  ["Registrierung","Ausleihe von E-Books","Leihfrist und Rückgabe","Vormerkungen","Geräte und Formate","Datenschutz","Gebühren","Störungen"],
  "Nutzungsbedingungen · Onleihe Stadtbibliothek",
  ("Für die Nutzung benötigen Sie einen gültigen Bibliotheksausweis. Melden Sie sich mit Ihrer Ausweisnummer und Ihrem Passwort an.","a"),
  [("Ist ein Titel bereits ausgeliehen, können Sie ihn reservieren. Sobald er verfügbar ist, erhalten Sie eine E-Mail und haben 48 Stunden Zeit, ihn auszuleihen.","d","Reservas."),
   ("E-Books können auf Smartphones, Tablets und den meisten E-Readern gelesen werden. Geräte eines bestimmten Herstellers werden wegen eines geschlossenen Systems nicht unterstützt.","e","Dispositivos y formatos."),
   ("Ihre Ausleihdaten werden nach der Rückgabe automatisch gelöscht. Eine Weitergabe an Dritte erfolgt nicht.","f","Protección de datos. La c es trampa por «Rückgabe».")])),
]
B2_LESEN+=[
B2(12,
 ("Mehrsprachig aufwachsen",
  [("Elena, 36","Ich bin Italienerin, mein Mann ist Deutscher, und wir leben in Hamburg. Von Anfang an haben wir beschlossen: Ich spreche mit den Kindern nur Italienisch, er nur Deutsch. Das hat gut funktioniert, bis unser Ältester in die Schule kam. Seitdem antwortet er mir fast nur noch auf Deutsch. Ich bleibe trotzdem hartnäckig – und in den Ferien bei den Großeltern in Neapel fängt er plötzlich wieder an, Italienisch zu reden. Abends lese ich allen dreien noch immer aus demselben Buch vor, aus dem mir mein Vater vorgelesen hat. Manchmal tut mein Sohn so, als habe er mich nicht verstanden, obwohl er dann an der richtigen Stelle lacht. Unsere Kleinste mischt alles fröhlich durcheinander und hat für „Schmetterling“ ein eigenes Wort erfunden. Am Telefon mit den Cousins geht es jedes Mal ein bisschen besser. Mir ist wichtig, dass sie später mit der ganzen Familie reden können."),
   ("Burak, 41","Ich bin in Deutschland geboren, meine Eltern kommen aus der Türkei. Als Kind habe ich mich für meine Herkunftssprache geschämt und wollte nur Deutsch sprechen. Heute bereue ich das, denn mein Türkisch ist ziemlich holprig. Bei meinen eigenen Kindern achte ich deshalb darauf, dass sie beide Sprachen sprechen. Sie besuchen auch samstags eine türkische Sprachschule. Auf dem Schulhof wollte ich so sein wie alle anderen, und wenn meine Mutter mich laut gerufen hat, habe ich so getan, als gehörte sie nicht zu mir. Das tut mir heute noch leid. Als wir vor ein paar Jahren die Verwandten in Izmir besucht haben, saß ich am Tisch und verstand die Hälfte der Witze nicht. Mein Neffe musste mir helfen, und er ist zwölf. Meinen Kindern soll das nicht passieren."),
   ("Christine, 48","Als Logopädin werde ich oft von Eltern gefragt, ob Mehrsprachigkeit ihre Kinder überfordert. Die Antwort ist eindeutig: Nein. Dass mehrsprachige Kinder manchmal etwas später sprechen oder Sprachen mischen, ist völlig normal und kein Grund zur Sorge. Problematisch wird es nur, wenn Eltern eine Sprache sprechen, die sie selbst nicht gut beherrschen – etwa weil sie glauben, Deutsch sei besser für das Kind. In meine Praxis kam neulich ein Vater, der extra aufgehört hatte, mit seinem Sohn Polnisch zu reden, weil ihm jemand im Park dazu geraten hatte. Der Junge war darüber sehr traurig. Ich habe dem Mann gesagt, er solle seinem Kind wieder die Lieder singen, die er selbst kennt. Kinder brauchen vor allem jemanden, der gern und viel mit ihnen spricht. In welcher Sprache das geschieht, ist längst nicht so entscheidend, wie viele glauben."),
   ("Lars, 39","Wir sind eine rein deutsche Familie, schicken unsere Tochter aber in eine deutsch-französische Kita. Manche Freunde finden das übertrieben. Für uns ist es eine Investition in die Zukunft: Sprachen lernt man nie wieder so leicht wie als kleines Kind. Ob sie später wirklich zweisprachig wird, wissen wir nicht. Zu Hause können wir sie dabei ja nicht unterstützen. Mein Schulfranzösisch reicht gerade aus, um ein Baguette zu bestellen, meine Frau hatte nur Latein. Neulich kam Emma nach Hause und sang ein Lied über einen Fuchs, zumindest glauben wir, dass es ein Fuchs war. Die Erzieherin spricht mit den Kindern den ganzen Vormittag nur Französisch, und die Kleinen folgen ihr, als wäre das selbstverständlich. Vielleicht vergisst sie später alles wieder. Dann hatte sie immerhin drei fröhliche Jahre in einer schönen Gruppe.")],
  ("Wer berät beruflich Familien zum Thema Sprache?","c"),
  [("Wer hat in seiner Kindheit eine Sprache abgelehnt?","b","Se avergonzaba del turco."),
   ("Wer erlebt, dass ein Kind eine Sprache seltener benutzt, seit es zur Schule geht?","a","Su hijo le contesta en alemán."),
   ("Wer erklärt, dass das Vermischen von Sprachen kein Problem ist?","c","Es completamente normal."),
   ("Wer wird für seine Entscheidung von Bekannten kritisiert?","d","Amigos lo ven exagerado."),
   ("Wer beobachtet, dass ein Aufenthalt im Herkunftsland hilft?","a","En Nápoles vuelve a hablar italiano."),
   ("Wer warnt davor, mit Kindern in einer schlecht beherrschten Sprache zu sprechen?","c","Hablar una lengua que no dominan."),
   ("Wer ist unsicher, ob die Bemühungen Erfolg haben werden?","d","No saben si será bilingüe."),
   ("Wer sorgt für zusätzlichen Unterricht außerhalb der regulären Schule?","b","Escuela turca los sábados."),
   ("Wer kann bei einer Sprache zu Hause nicht helfen?","d","No hablan francés en casa.")]),
 ("Die Stille der Kirchen",
  """Jedes Jahr treten in Deutschland Hunderttausende Menschen aus der Kirche aus. (10) ___ Inzwischen gehört weniger als die Hälfte der Bevölkerung einer der beiden großen christlichen Kirchen an. Die Gründe dafür reichen von Enttäuschung über Skandale bis zu dem Gefühl, dass das Ganze mit dem eigenen Leben nichts mehr zu tun hat.

Die Folgen sind vielerorts sichtbar. (11) ___ Gleichzeitig wird das Geld knapp, weil mit den Mitgliedern auch die Kirchensteuer wegfällt. Ein Pfarrer in Brandenburg betreut inzwischen elf Dörfer und fährt am Wochenende mit dem Talar auf dem Rücksitz von einem zum nächsten.

Was soll mit den leeren Gebäuden geschehen? (12) ___ In Mönchengladbach klettern Sportler in einer ehemaligen Kirche, in Bielefeld wird in einer anderen gegessen und getrunken. Woanders sind Wohnungen, eine Bibliothek oder eine Kindertagesstätte entstanden. Die bunten Fenster sind meist geblieben und werfen nun ihr Licht auf Matten, Regale oder Speisekarten.

Nicht alle sind mit solchen Lösungen einverstanden. (13) ___ Für sie ist eine Kirche mehr als ein Gebäude, nämlich ein Ort, an dem sie getauft wurden, geheiratet haben oder Abschied von Angehörigen genommen haben. Eine Frau aus der Nachbarschaft erzählt, sie sei nach dem Umbau nur ein einziges Mal hineingegangen. Der Kaffee sei gut gewesen. Trotzdem habe sie die ganze Zeit zu der Stelle geschaut, an der früher der Altar stand.

Deshalb setzen viele Gemeinden auf eine gemeinsame Nutzung. (14) ___ So bleibt der Raum ein Ort der Begegnung, auch wenn nur noch selten Gottesdienste stattfinden. Davon profitieren auch Menschen, die mit Religion wenig anfangen können. Manche von ihnen helfen sogar beim Kochen oder kümmern sich um den Garten.

Der Denkmalschutz stellt dabei eine zusätzliche Herausforderung dar. (15) ___ Ein Umbau ist deshalb oft aufwendig und teuer. Selbst eine neue Heizung muss mitunter von drei Ämtern genehmigt werden. Einfach abreißen lässt sich ein solches Gebäude aber ebenso wenig, und so stehen manche seit Jahren leer und warten auf eine Idee.""",
  ["Manche Gemeinden verkaufen ihre Kirchen und lassen sie umbauen.",
   "Gerade ältere Gemeindemitglieder empfinden es als schmerzhaft, wenn ihre Kirche zur Kneipe wird.",
   "Viele Kirchen stehen unter Schutz und dürfen kaum verändert werden.",
   "Sonntags bleiben viele Bänke leer, und Gemeinden werden zusammengelegt.",
   "Die Zahl der Austritte hat in den letzten Jahren Rekordwerte erreicht.",
   "Neben dem Gottesdienst finden dort Konzerte, Ausstellungen oder Mittagstische statt.",
   "Neue Kirchen werden in Deutschland kaum noch gebaut.",
   "Die Kirchensteuer wurde vor Kurzem erhöht."],
  [("e","Récords de bajas; luego el dato de menos de la mitad."),
   ("d","Consecuencias visibles; «Gleichzeitig» añade el dinero."),
   ("a","Respuesta a la pregunta; luego ejemplos de reconversión."),
   ("b","«Für sie» = los fieles mayores."),
   ("f","Uso compartido; «So bleibt der Raum…»."),
   ("c","Protección del patrimonio; «deshalb» la reforma es cara.")]),
 ("Leben mit Tinnitus",
  """Es pfeift, rauscht oder summt – und zwar ununterbrochen. Etwa zehn Millionen Menschen in Deutschland kennen solche Ohrgeräusche, für rund drei Millionen ist der Tinnitus dauerhaft. Viele von ihnen leiden erheblich: Sie schlafen schlecht, können sich nicht konzentrieren und ziehen sich aus dem sozialen Leben zurück. Andere haben sich mit dem Geräusch arrangiert und nehmen es kaum noch wahr. Woran liegt dieser Unterschied? Die Lehrerin Birgit Sommer etwa hört seit elf Jahren einen hohen Ton im linken Ohr. In den ersten Monaten habe sie nur noch mit laufendem Radio einschlafen können, erzählt sie. Heute bemerke sie ihn meist erst, wenn jemand danach frage.

Lange Zeit ging man davon aus, dass Tinnitus vor allem ein Problem des Ohrs sei. Heute weiß man, dass das Gehirn eine entscheidende Rolle spielt. Häufig steht am Anfang zwar eine Schädigung des Innenohrs, etwa durch Lärm, einen Hörsturz oder altersbedingten Hörverlust. Das Gehirn reagiert darauf, indem es die fehlenden Signale gewissermaßen „ergänzt“ – es entsteht ein Geräusch, das nur im Kopf existiert. Ob dieses Geräusch als störend empfunden wird, hängt stark davon ab, wie das Gehirn es bewertet. Vergleichen lässt sich das mit dem Ticken einer Uhr: Der eine hört es nach fünf Minuten nicht mehr, der andere trägt sie nachts entnervt in die Küche.

„Wenn jemand den Tinnitus als Bedrohung erlebt, schenkt das Gehirn ihm besonders viel Aufmerksamkeit“, erklärt der HNO-Arzt Dr. Peter Konrad. Das Geräusch wird dadurch lauter wahrgenommen, die Angst wächst, und ein Teufelskreis beginnt. Stress und Schlafmangel verstärken die Beschwerden zusätzlich. Umgekehrt gelingt es Menschen, die das Geräusch als harmlos einordnen, häufig, es nach und nach auszublenden. Viele Betroffene suchten außerdem ständig nach der Stille und prüften mehrmals am Tag, ob das Geräusch noch da sei. Genau dadurch bleibe es im Vordergrund.

Eine Heilung im eigentlichen Sinne gibt es bei chronischem Tinnitus bislang nicht. Weder Medikamente noch Infusionen haben in Studien eine überzeugende Wirkung gezeigt. Erfolgversprechend sind dagegen Therapien, die bei der Bewertung ansetzen. In der kognitiven Verhaltenstherapie lernen Betroffene, ihre Gedanken über den Tinnitus zu verändern und gelassener damit umzugehen. Ergänzend kommen Entspannungsverfahren und sogenannte Geräuschgeneratoren zum Einsatz, die ein leises Rauschen erzeugen und den Tinnitus weniger auffällig machen. Birgit Sommer hat vor allem ein Kurs geholfen, in dem sie andere Betroffene kennenlernte. Bis dahin habe ihr niemand wirklich geglaubt, wie sehr ein Ton stören könne, den außer ihr keiner höre. Seitdem sorge sie dafür, dass es um sie herum nie ganz still sei, im Sommer mit einem offenen Fenster, im Winter mit einem kleinen Zimmerbrunnen.

Auch Hörgeräte können helfen, wenn gleichzeitig eine Schwerhörigkeit besteht. Werden die äußeren Geräusche wieder besser wahrgenommen, tritt der Tinnitus oft in den Hintergrund. Konrad rät daher allen Betroffenen, zunächst einen Hörtest machen zu lassen.

Wichtig ist vor allem, bei einem plötzlich auftretenden Tinnitus nicht zu lange zu warten. In den ersten Tagen sind die Chancen, dass die Geräusche von selbst oder mit Behandlung wieder verschwinden, am größten. Wer dagegen monatelang abwartet, riskiert, dass sich das Geräusch im Gehirn festsetzt. Vorbeugen kann man ebenfalls: Bei Konzerten gehören Ohrstöpsel in die Tasche, und nach einem lauten Abend braucht das Gehör eine Pause. Auch wenn es unmodern aussehe, sagt Konrad, sei das deutlich angenehmer als die Alternative.""",
  [("Menschen mit Tinnitus …",["gehen sehr unterschiedlich mit dem Geräusch um.","leiden alle unter Schlafstörungen.","hören das Geräusch nur nachts."],"Unos sufren mucho, otros apenas lo notan."),
   ("Nach heutigem Wissen entsteht das Ohrgeräusch …",["im Gehirn als Reaktion auf eine Schädigung des Ohrs.","ausschließlich durch zu laute Musik oder Lärm am Arbeitsplatz.","durch eine Entzündung im Gehirn."],"El cerebro «completa» señales que faltan."),
   ("Laut Dr. Konrad wird der Tinnitus lauter wahrgenommen, wenn …",["man ihn als gefährlich empfindet.","man viel Musik hört.","man ihn ignoriert."],"Se percibe como amenaza."),
   ("Medikamente …",["haben sich in Studien kaum als wirksam erwiesen.","können chronischen Tinnitus nach einigen Monaten vollständig heilen.","sind die wichtigste Behandlung."],"No han mostrado efecto convincente."),
   ("Hörgeräte sind sinnvoll, wenn …",["der Betroffene auch schlecht hört.","der Tinnitus sehr laut ist.","andere Therapien vorher nicht geholfen haben."],"Si hay pérdida auditiva."),
   ("Bei plötzlichem Tinnitus sollte man …",["möglichst schnell handeln.","einige Monate abwarten.","sofort ein Hörgerät kaufen."],"Los primeros días son clave.")]),
 ("Rauchverbot im Freien",
  ["Passivrauchen schadet auch draußen.",
   "Raucher werden immer mehr ausgegrenzt.",
   "Kinder sollten Rauchen nicht als normal erleben.",
   "Zigarettenkippen sind ein großes Umweltproblem.",
   "Die Gastronomie würde darunter leiden.",
   "Ein Verbot lässt sich im Freien kaum durchsetzen.",
   "Aufklärung ist wirksamer als Verbote.",
   "E-Zigaretten sollten genauso behandelt werden."],
  ("Petra, Mutter, Dortmund","Auf dem Spielplatz sitzen Eltern und rauchen, während die Kleinen im Sand spielen. Kinder machen nach, was sie sehen. Wo Kinder sind, hat Rauchen nichts verloren. Mein Dreijähriger hat sich neulich einen Stock zwischen die Finger gesteckt und gepustet. Alle fanden das sehr komisch. Mir ist dabei ein bisschen anders geworden.","c"),
  [("Klaus, Raucher, Köln","Erst durften wir nicht mehr im Büro rauchen, dann nicht mehr in der Kneipe, jetzt soll es auch draußen verboten werden. Man fühlt sich wie ein Mensch zweiter Klasse. Letztens habe ich an der Haltestelle extra zehn Meter Abstand gehalten, und trotzdem hat eine Frau demonstrativ den Kopf geschüttelt. Ich zahle Steuern wie alle anderen auch.","b","Los fumadores, cada vez más excluidos."),
   ("Jana, Umweltaktivistin, Kiel","Jedes Jahr sammeln wir bei unseren Aktionen am Strand Tausende Kippen. Sie enthalten Giftstoffe, die ins Wasser gelangen und Fische schädigen. Im letzten September waren es in drei Stunden über fünftausend Stück, wir haben sie in große Gläser gefüllt und vor das Rathaus gestellt. Viele blieben stehen und waren richtig erschrocken.","d","Las colillas contaminan."),
   ("Mario, Wirt, Frankfurt","Seit drinnen nicht mehr geraucht werden darf, sitzen unsere Raucher auf der Terrasse. Wenn sie auch dort nicht mehr rauchen dürfen, bleiben sie ganz weg. Nach dem Essen noch ein Bier und eine Zigarette, davon lebt so ein Abend bei mir. Mein Kollege gegenüber hat keine Terrasse, der hat im Winter zugemacht.","e","La hostelería sufriría."),
   ("Dr. Neumann, Lungenarzt, Leipzig","Auch im Freien kann die Konzentration von Schadstoffen in der Nähe eines Rauchers so hoch sein wie in einem verrauchten Raum – etwa an einer Bushaltestelle. Viele meiner Patienten haben selbst nie geraucht. Sie sagen mir dann, sie hätten doch immer gelüftet oder seien mit nach draußen gegangen. Das allein genügt leider nicht.","a","El humo pasivo también afecta fuera."),
   ("Holger, Ordnungsamt, Hannover","Wir haben schon jetzt zu wenig Personal. Wer soll an jeder Haltestelle und in jedem Park kontrollieren, ob jemand raucht? Bis wir da sind, ist die Zigarette längst aus, und natürlich war es dann niemand. Schon bei den Falschparkern kommen wir kaum hinterher, und die laufen wenigstens nicht weg.","f","Difícil de imponer."),
   ("Anna, Lehrerin, Bremen","Mit Verboten erreicht man Jugendliche kaum. Wenn sie verstehen, was Rauchen mit ihrem Körper macht, fangen sie eher gar nicht erst damit an. In meiner achten Klasse hat eine Krankenschwester zwei Schläuche mitgebracht und gezeigt, was darin hängen bleibt. So still war es bei mir das ganze Jahr nicht.","g","Informar funciona mejor. La h es la que sobra.")]),
 ("die Bedingungen eines Online-Sprachkurses",
  ["Vertragsabschluss","Kursformat","Technische Voraussetzungen","Zahlungsbedingungen","Widerrufsrecht","Zertifikat","Verschieben von Stunden","Datenschutz"],
  "Teilnahmebedingungen · Sprachschule digital",
  ("Der Vertrag kommt zustande, sobald Sie die Buchung abgeschlossen und eine Bestätigungs-E-Mail erhalten haben.","a"),
  [("Für die Teilnahme benötigen Sie einen Computer oder ein Tablet mit Kamera, Mikrofon und stabiler Internetverbindung. Smartphones sind nur eingeschränkt geeignet.","c","Requisitos técnicos."),
   ("Sie können Ihre Buchung innerhalb von 14 Tagen ohne Angabe von Gründen widerrufen. Haben Sie in dieser Zeit bereits Unterricht genommen, wird dieser anteilig berechnet.","e","Derecho de desistimiento. La d es trampa por el pago."),
   ("Einzelstunden können bis 24 Stunden vor Beginn kostenlos auf einen anderen Termin gelegt werden. Bei kurzfristigeren Absagen verfällt die Stunde.","g","Aplazar clases.")])),
]
B2_LESEN+=[
B2(13,
 ("Hauskauf oder Miete?",
  [("Tanja, 37","Wir haben vor vier Jahren ein Reihenhaus am Stadtrand gekauft, kurz bevor die Zinsen gestiegen sind. Rückblickend hatten wir Glück. Trotzdem ist die monatliche Belastung hoch, und große Reisen sind erst einmal nicht drin. Was ich unterschätzt habe: Bei einem eigenen Haus ist man für jede Reparatur selbst zuständig. Als im Winter die Heizung kaputtging, war das ein teurer Schock. Den Handwerker haben wir an einem Samstag im Januar erreicht, die Kinder saßen mit Mützen beim Frühstück. Früher hätte ich einfach den Vermieter angerufen und gewartet. Dafür habe ich im Frühling zum ersten Mal in meinem Leben Kartoffeln gepflanzt, und niemand beschwert sich, wenn die Kleinen im Flur Fußball spielen. Mein Mann hat im Keller eine kleine Werkstatt eingerichtet und verbringt dort halbe Sonntage. Unterm Strich sind wir also sehr zufrieden."),
   ("Markus, 42","Ich wohne zur Miete und habe auch nicht vor, das zu ändern. Statt mich für dreißig Jahre zu verschulden, lege ich jeden Monat Geld in Fonds an. Außerdem bin ich beruflich flexibel: Wenn ich ein gutes Jobangebot in einer anderen Stadt bekomme, kann ich einfach umziehen. Mit einem Haus wäre das deutlich komplizierter. In den letzten zwölf Jahren habe ich in vier Städten gelebt, und jedes Mal passte alles, was ich besitze, in einen einzigen Transporter. Meine Kollegen reden in der Mittagspause über Fliesen und Dachrinnen, da kann ich nicht mitreden, und ehrlich gesagt fehlt mir das nicht. Natürlich fragt man sich, was im Alter wird. Ich habe mir das aber genau ausgerechnet, und mein Plan geht auf, solange ich diszipliniert bleibe und nicht bei jeder Krise nervös werde."),
   ("Heike, 61","Unser Haus ist abbezahlt, und im Alter keine Miete mehr zahlen zu müssen, ist eine große Erleichterung. Allerdings ist das Haus für uns beide inzwischen zu groß, seit die Kinder ausgezogen sind. Die Treppen werden auch nicht leichter. Wir überlegen, es zu verkaufen und in eine kleinere Wohnung in der Stadt zu ziehen, aber der Gedanke fällt mir schwer – hier stecken so viele Erinnerungen drin. Am Türrahmen in der Küche sieht man heute noch die Striche, mit denen wir jedes Jahr gemessen haben, wie groß die Jungs geworden sind. Den Garten hat früher mein Mann gemacht, inzwischen schafft er das mit seinem Rücken nicht mehr. Eine junge Familie aus der Straße hat schon vorsichtig gefragt, ob wir ihr Bescheid geben. Die Vorstellung, dass hier wieder Kinder durch den Flur rennen, macht es mir ein bisschen leichter."),
   ("Sven, 29","Ich würde gern eine Wohnung kaufen, aber in Frankfurt ist das mit meinem Gehalt völlig unrealistisch. Selbst eine kleine Zweizimmerwohnung kostet hier eine halbe Million. Meine Eltern haben mit Ende zwanzig ein Haus gebaut – für meine Generation ist das ein unerreichbarer Traum. Wahrscheinlich werde ich erst etwas kaufen können, wenn ich erbe. Letztes Jahr war ich trotzdem bei einer Besichtigung, aus reiner Neugier. Im Treppenhaus standen vierzig Leute, und der Makler sagte lächelnd, es gebe bereits ein Angebot über dem geforderten Preis. Ich verdiene als Physiotherapeut nicht schlecht und gebe wenig aus, aber beim Sparen laufen mir die Preise einfach davon. Mein Vater versteht das nicht und meint, man müsse eben fleißig sein. Dabei hat er damals für das Grundstück so viel bezahlt wie ich heute für ein Auto.")],
  ("Wer hat den Kauf zu einem günstigen Zeitpunkt abgeschlossen?","a"),
  [("Wer möchte für berufliche Veränderungen beweglich bleiben?","b","Puede mudarse por trabajo."),
   ("Wer hat keine Schulden mehr?","c","La casa está pagada."),
   ("Wer kann sich wegen der hohen Preise keine Immobilie leisten?","d","Medio millón por un piso pequeño."),
   ("Wer war von unerwarteten Kosten überrascht?","a","La calefacción averiada."),
   ("Wer investiert sein Geld lieber auf andere Weise?","b","Fondos de inversión."),
   ("Wer verbindet mit dem Haus emotionale Erinnerungen?","c","Le cuesta venderlo."),
   ("Wer vergleicht seine Situation mit der seiner Eltern?","d","Sus padres construyeron a los veintitantos."),
   ("Wer muss im Moment auf manche Freizeitaktivitäten verzichten?","a","Nada de grandes viajes."),
   ("Wer denkt über einen Umzug nach, weil sich die Lebensumstände verändert haben?","c","La casa es grande desde que se fueron los hijos.")]),
 ("Die neue Lust am Handwerk",
  """Jahrzehntelang galt ein Studium als der Königsweg in eine sichere berufliche Zukunft. (10) ___ Wer Abitur hatte, ging an die Universität, eine Ausbildung im Handwerk war für viele keine ernsthafte Option. In manchen Familien wurde es fast als Niederlage empfunden, wenn die Tochter lieber Dächer decken als Vorlesungen besuchen wollte.

Doch das Bild beginnt sich zu wandeln. (11) ___ Darunter sind zunehmend auch junge Menschen mit Abitur oder sogar abgebrochenem Studium. In einer Berufsschulklasse in Augsburg sitzt eine frühere Philosophiestudentin neben einem Sechzehnjährigen, der ihr die Mathematikaufgaben erklärt. Sie hilft ihm dafür bei den Texten.

Die Gründe sind vielfältig. (12) ___ Zudem sind die Aufstiegschancen gut: Wer einen Meisterbrief erwirbt, kann einen eigenen Betrieb gründen oder übernehmen. Gesucht werden Nachfolger fast überall, denn viele Inhaber stehen kurz vor dem Ruhestand und haben keine Kinder, die weitermachen möchten.

Auch finanziell muss sich das Handwerk nicht verstecken. (13) ___ Ein erfahrener Elektromeister verdient in vielen Regionen mehr als ein Akademiker in den ersten Berufsjahren. Wer sich außerdem auf Wärmepumpen oder alte Gebäude spezialisiert hat, kann sich seine Aufträge zurzeit praktisch aussuchen.

Trotzdem fehlen dem Handwerk nach wie vor Hunderttausende Fachkräfte. (14) ___ Viele Eltern raten ihren Kindern noch immer zu einem Studium, weil sie es für angesehener halten. Hinzu kommen alte Vorurteile über schmutzige Kleidung und einen rauen Ton, die mit dem Alltag in modernen Werkstätten oft nicht mehr viel gemeinsam haben.

Die Handwerkskammern versuchen deshalb, mit Kampagnen das Image zu verbessern. (15) ___ Ob das reicht, um den Fachkräftemangel zu beheben, bleibt allerdings fraglich. Wirksamer als jedes Plakat seien allerdings Praktika, sagt eine Tischlermeisterin. Wer einmal selbst einen Hocker gebaut und mit nach Hause genommen habe, vergesse das nicht. Bei ihr hätten auf diese Weise schon drei Lehrlinge angefangen.""",
  ["Viele schätzen es, am Ende des Tages ein sichtbares Ergebnis ihrer Arbeit zu haben.",
   "Die Zahl der neuen Ausbildungsverträge im Handwerk ist im letzten Jahr gestiegen.",
   "Das Ansehen des Handwerks hängt dem tatsächlichen Wandel hinterher.",
   "Entsprechend stieg die Zahl der Studierenden kontinuierlich an.",
   "Sie zeigen junge Handwerkerinnen und Handwerker, die von ihrem Beruf begeistert erzählen.",
   "Die Löhne sind in den letzten Jahren spürbar gestiegen.",
   "Viele Betriebe bilden inzwischen nicht mehr aus.",
   "Handwerker arbeiten meistens am Wochenende."],
  [("d","Consecuencia de ver la universidad como camino real."),
   ("b","Cambio: más contratos de aprendizaje; «Darunter» los describe."),
   ("a","Primer motivo; «Zudem» añade otro."),
   ("f","Sueldos al alza; luego el ejemplo del maestro electricista."),
   ("c","La imagen va por detrás; luego los padres."),
   ("e","«Sie» = las campañas; muestran jóvenes artesanos.")]),
 ("Der Streit um die Zeitumstellung",
  """Zweimal im Jahr dasselbe Ritual: Im März werden die Uhren eine Stunde vor-, im Oktober wieder zurückgestellt. Eingeführt wurde die Sommerzeit in Deutschland 1980, offiziell um Energie zu sparen. Die Idee: Wenn es abends länger hell ist, muss weniger Licht eingeschaltet werden. Über vierzig Jahre später ist jedoch klar, dass dieser Effekt minimal ist. Was im Sommer an Strom für Licht gespart wird, verbrauchen die Menschen im Frühjahr und Herbst morgens zusätzlich für die Heizung. Ganz neu war der Einfall schon damals nicht. Bereits während der beiden Weltkriege hatte man an den Uhren gedreht und die Regelung danach jeweils wieder aufgegeben.

Entsprechend unbeliebt ist die Zeitumstellung. In einer Umfrage der Europäischen Kommission sprachen sich 2018 über 80 Prozent der 4,6 Millionen Teilnehmenden für ihre Abschaffung aus. Besonders viele Antworten kamen aus Deutschland. Kurz darauf beschloss das Europäische Parlament, die Umstellung zu beenden. Passiert ist seitdem jedoch nichts. Vor allem Eltern kleiner Kinder und Landwirte beklagen sich regelmäßig. Eine Kuh, so formulierte es ein Bauer aus dem Allgäu, lese nun einmal keine Zeitung und wolle zur gewohnten Stunde gemolken werden.

Der Grund: Die Mitgliedstaaten können sich nicht einigen, welche Zeit künftig dauerhaft gelten soll. Während manche Länder die Sommerzeit bevorzugen, wollen andere bei der Normalzeit bleiben. Eine Einigung ist kompliziert, weil ein Flickenteppich aus unterschiedlichen Zeitzonen innerhalb der EU den Handel und den Verkehr erheblich erschweren würde. Zudem hat das Thema in den letzten Jahren angesichts anderer Krisen an politischer Bedeutung verloren. Wer von Aachen aus morgens nach Belgien und von dort in die Niederlande fährt, müsste seine Uhr im ungünstigsten Fall mehrmals verstellen. Fahrpläne, Lieferzeiten und Fernsehprogramme wären neu zu berechnen.

Schlafforscher haben eine klare Meinung. Sie plädieren für eine dauerhafte Normalzeit, also die sogenannte Winterzeit. Bei einer ewigen Sommerzeit wäre es im Winter morgens bis fast neun Uhr dunkel. Das würde die innere Uhr vieler Menschen dauerhaft durcheinanderbringen, warnt der Chronobiologe Prof. Till Roenneberg. Gerade Schulkinder und Jugendliche, die ohnehin eher spät müde werden, müssten dann noch häufiger im Dunkeln aufstehen. Langfristig erhöhe das das Risiko für Schlafmangel, Übergewicht und Konzentrationsprobleme.

Viele Bürger sehen das allerdings anders. In Umfragen bevorzugt eine Mehrheit die dauerhafte Sommerzeit, weil sie sich lange helle Abende wünscht. Auch Gastronomie und Tourismus würden davon profitieren. Wissenschaftler halten dagegen, dass viele Menschen die Folgen nicht richtig einschätzen: Helle Sommerabende gäbe es zwar, aber auch sehr dunkle Wintermorgen. In einem Biergarten am Bodensee hat man dazu eine klare Haltung. Eine Stunde mehr Licht bedeute an einem Juliabend einen vollen Tisch mehr, sagt die Wirtin. An den Januar denke in diesem Moment allerdings niemand, auch sie selbst nicht.

Solange keine Entscheidung fällt, bleibt alles beim Alten. Für die meisten Menschen bedeutet das zweimal im Jahr ein paar Tage Müdigkeit – und die Frage, ob man die Uhr nun vor- oder zurückstellen muss. Dafür haben sich zahlreiche Eselsbrücken eingebürgert. Eine der beliebtesten handelt von Gartenmöbeln: Im Frühjahr stellt man sie vor die Tür, im Herbst zurück in den Keller. Dass die meisten Geräte die neue Zeit längst selbst einstellen, hat der Diskussion erstaunlicherweise kaum geschadet. Nur die Uhr am Backofen geht in vielen Küchen ein halbes Jahr lang falsch.""",
  [("Die Sommerzeit wurde ursprünglich eingeführt, um …",["Energie zu sparen.","die Gesundheit zu verbessern.","den Tourismus zu fördern."],"Ahorrar luz por la tarde."),
   ("Heute weiß man, dass …",["die Energieeinsparung kaum ins Gewicht fällt.","die Menschen im Sommer mehr heizen.","die Sommerzeit viel Strom spart."],"El ahorro se compensa con calefacción por la mañana."),
   ("Die Zeitumstellung wurde bisher nicht abgeschafft, weil …",["die Länder sich nicht auf eine gemeinsame Zeit einigen können.","die Bürger in einer Umfrage mehrheitlich dagegen gestimmt haben.","das Europäische Parlament es abgelehnt hat."],"No hay acuerdo sobre qué hora mantener."),
   ("Prof. Roenneberg spricht sich aus für …",["die dauerhafte Winterzeit.","die dauerhafte Sommerzeit.","die Beibehaltung der Zeitumstellung."],"Hora normal permanente."),
   ("Eine dauerhafte Sommerzeit wäre laut Roenneberg besonders für Jugendliche problematisch, weil …",["sie noch öfter aufstehen müssten, wenn es dunkel ist.","sie dann im Sommer abends nicht mehr mit ihren Freunden draußen spielen könnten.","sie dann früher müde würden."],"Levantarse a oscuras aún más a menudo."),
   ("Viele Bürger bevorzugen die Sommerzeit, weil …",["sie gern helle Abende haben.","sie die Folgen für die Gesundheit kennen.","sie morgens lieber im Hellen aufstehen."],"Tardes largas con luz.")]),
 ("Verbot von Feuerwerk an Silvester",
  ["Feuerwerk gehört zur Tradition.",
   "Tiere leiden unter dem Lärm.",
   "Die Feinstaubbelastung ist enorm.",
   "In Krankenhäusern gibt es jedes Jahr viele Verletzte.",
   "Zentrale Feuerwerke wären eine gute Alternative.",
   "Ein Verbot würde den Handel schädigen.",
   "Polizei und Rettungskräfte werden angegriffen.",
   "Das Geld sollte lieber gespendet werden."],
  ("Willi, Rentner, Bochum","Schon mein Vater hat mit mir Raketen in den Himmel geschossen, und ich mache das mit meinen Enkeln. Das ist für uns ein Stück Familiengeschichte. Wir stehen dann um Mitternacht am Kanal, es gibt Berliner und für die Großen ein Glas Sekt. Mein ältester Enkel ist inzwischen zwanzig und kommt extra dafür nach Hause.","a"),
  [("Sandra, Tierärztin, Hannover","Jedes Jahr kommen nach Silvester Hunde und Katzen zu uns, die vor Panik ausgebrochen sind oder sich verletzt haben. Für viele Tiere ist diese Nacht die Hölle. Letztes Mal war ein Schäferhund dabei, der zwölf Kilometer weit bis auf die Autobahn gelaufen war. Seine Besitzer hatten nur kurz die Tür geöffnet, um den Müll hinauszubringen.","b","Los animales sufren."),
   ("Dr. Klein, Unfallchirurg, Berlin","In der Silvesternacht behandeln wir Hand- und Augenverletzungen, die oft lebenslange Folgen haben. Viele Opfer sind Unbeteiligte. Einmal lag eine junge Frau bei uns, die nur auf ihrem Balkon stand und zusehen wollte. In dieser Schicht habe ich seit elf Jahren nicht ein einziges Mal angestoßen.","d","Muchos heridos."),
   ("Mehmet, Feuerwehrmann, Duisburg","Letztes Jahr wurden wir bei einem Einsatz mit Böllern beschossen. Wir wollen helfen und werden angegriffen – das ist nicht hinnehmbar. Ein Kollege hört seitdem auf dem linken Ohr schlecht. Seine Frau hat ihn gebeten, sich an diesem Abend nicht mehr einteilen zu lassen, und ehrlich gesagt verstehe ich sie.","g","Ataques a servicios de emergencia."),
   ("Julia, Stadträtin, Köln","Warum nicht ein großes, professionelles Feuerwerk über dem Rhein, das alle gemeinsam ansehen können? Das ist schöner und sicherer als tausend kleine. Um halb eins wäre alles vorbei, danach könnte man noch zusammen etwas essen und zu Fuß nach Hause gehen. In anderen Städten kommen die Menschen dafür sogar von weit her.","e","Fuegos centrales como alternativa."),
   ("Bernd, Umweltamt, München","In der ersten Stunde des neuen Jahres werden in vielen Städten Feinstaubwerte gemessen, die höher sind als an jedem anderen Tag des Jahres. An unserer Station am Stachus steigt die Kurve kurz nach Mitternacht fast senkrecht an. Bei windstillem Wetter hängt das Ganze noch am nächsten Nachmittag zwischen den Häusern.","c","Partículas finas."),
   ("Erika, Kirchengemeinde, Leipzig","Jedes Jahr werden Millionen Euro buchstäblich in die Luft gejagt. Mit dem Geld könnte man so viel Gutes tun, zum Beispiel für Menschen in Not. Wir stellen deshalb am letzten Sonntag im Jahr eine Kiste auf, in die jeder hineintun kann, was er sonst für Raketen ausgegeben hätte. Letztes Mal kamen über zweitausend Euro zusammen.","h","Donar el dinero. La f es la que sobra.")]),
 ("die Vertragsbedingungen eines Stromanbieters",
  ["Vertragsbeginn","Abschlagszahlungen","Preisanpassungen","Kündigung","Umzug","Zählerstand","Ökostrom","Kundenservice"],
  "Allgemeine Geschäftsbedingungen · Stadtwerke",
  ("Die Belieferung beginnt zum vereinbarten Termin, frühestens jedoch nach Abschluss des Wechsels beim bisherigen Anbieter.","a"),
  [("Ziehen Sie innerhalb unseres Versorgungsgebiets um, können Sie den Vertrag an Ihrer neuen Adresse fortsetzen. Teilen Sie uns die neue Anschrift bitte mindestens zwei Wochen im Voraus mit.","e","Mudanza. La d es trampa: no se rescinde."),
   ("Einmal im Jahr bitten wir Sie, den Stand Ihres Stromzählers abzulesen und uns mitzuteilen. Alternativ kommt ein Mitarbeiter zu Ihnen.","f","Lectura del contador."),
   ("Der von uns gelieferte Strom stammt zu 100 % aus erneuerbaren Energien, überwiegend aus Wasserkraft. Herkunftsnachweise legen wir jährlich vor.","g","Electricidad verde.")])),
]
B2_LESEN+=[
B2(14,
 ("Sport im Verein",
  [("Bettina, 44","Ich spiele seit meiner Kindheit Handball im selben Verein. Inzwischen trainiere ich die Mädchenmannschaft und sitze im Vorstand. Ohne Ehrenamtliche wie mich würde der Verein nicht überleben. Leider wird es immer schwieriger, Eltern zu finden, die zu Auswärtsspielen fahren oder beim Kuchenverkauf helfen. Viele behandeln den Verein wie einen Dienstleister, der für wenig Geld ihre Kinder beschäftigt. Letztens hat mich ein Vater angerufen, weil seine Tochter nach dem Training zehn Minuten in der Kälte warten musste, und wollte sein Geld zurück. Ich habe ihm vorgeschlagen, doch einmal selbst die Aufsicht zu übernehmen, da hatte er plötzlich einen Termin. Am Sonntagabend sitze ich oft noch über Spielplänen und Anträgen für die neue Halle. Aber wenn die Mädchen nach einem Sieg singend im Bus sitzen, ist der ganze Ärger vergessen."),
   ("Kevin, 29","Für mich ist ein Verein nichts. Ich arbeite im Schichtdienst und kann nicht jeden Dienstag um 19 Uhr beim Training sein. Deshalb gehe ich ins Fitnessstudio, das rund um die Uhr geöffnet hat. Manchmal fehlt mir allerdings die Gemeinschaft. Am Wochenende jogge ich deshalb mit einer lockeren Gruppe, die sich über eine App verabredet. Ich bin Krankenpfleger, mal fange ich um sechs an, mal um zwei, mal arbeite ich die ganze Nacht. Meine besten Trainingszeiten sind darum oft morgens um halb vier, da habe ich die Geräte für mich allein. In der Laufgruppe weiß ich von manchen nicht einmal den Nachnamen. Wir treffen uns am Brunnen, laufen eine Stunde um den See, und wer keine Lust hat, bleibt eben im Bett. Genau so passt es zu meinem Leben."),
   ("Ilse, 72","Mit 65 habe ich im Turnverein mit Seniorengymnastik angefangen, weil mein Arzt mir zu mehr Bewegung geraten hatte. Heute ist der Donnerstag mein Lieblingstag. Nach dem Sport sitzen wir noch zusammen und trinken Kaffee. Einige der Frauen sind richtige Freundinnen geworden. Als ich letztes Jahr operiert wurde, haben sie mich jeden Tag im Krankenhaus besucht. Beim ersten Mal wollte ich nach zehn Minuten wieder gehen, weil ich dachte, alle anderen seien viel beweglicher als ich. Dann hat mir eine Dame zugeflüstert, sie tue nur so. Unser Trainer ist Mitte zwanzig und hat eine Engelsgeduld mit uns. Im Dezember führen wir auf der Weihnachtsfeier immer etwas vor, letztes Jahr einen Tanz mit Stöcken und Hüten. Meine Enkel haben das gefilmt und behaupten, es sei der Höhepunkt des Abends gewesen."),
   ("Jan, 16","Ich spiele Basketball und war lange total begeistert. Seit wir in einer höheren Liga spielen, ist das Training aber viel härter geworden, und der Trainer setzt nur noch auf die Besten. Ich sitze meistens auf der Bank. Meine Eltern meinen, ich solle durchhalten, aber ich überlege ernsthaft, aufzuhören oder den Verein zu wechseln. Früher sind wir nach dem Spiel alle zusammen Pizza essen gegangen, egal wie es ausgegangen war. Jetzt redet der Trainer in der Kabine nur noch über Fehler und Tabellenplätze. Beim letzten Auswärtsspiel bin ich drei Stunden Bus gefahren und durfte ganze zwei Minuten aufs Feld. Mein Vater sagt, daran wachse man. Ein Freund aus meiner Klasse spielt in einem kleineren Klub, eine Liga tiefer, und kommt jedes Mal gut gelaunt vom Training. Das gibt mir zu denken.")],
  ("Wer hat auf ärztlichen Rat mit dem Sport begonnen?","c"),
  [("Wer übernimmt im Verein auch organisatorische Aufgaben?","a","Está en la junta directiva."),
   ("Wer kann wegen seiner Arbeitszeiten nicht regelmäßig trainieren?","b","Trabaja por turnos."),
   ("Wer ist unzufrieden mit seiner Rolle in der Mannschaft?","d","Siempre en el banquillo."),
   ("Wer hat im Verein Unterstützung in einer schwierigen Situation bekommen?","c","La visitaron tras la operación."),
   ("Wer kritisiert die Haltung mancher Eltern?","a","Tratan el club como un servicio."),
   ("Wer hat eine Alternative zum klassischen Verein gefunden?","b","Grupo de running por app."),
   ("Wer denkt darüber nach, den Sport aufzugeben?","d","Piensa en dejarlo."),
   ("Wer schätzt besonders das Zusammensein nach dem Training?","c","El café después."),
   ("Wer folgt nicht dem Rat seiner Eltern?","d","Le dicen que aguante, pero piensa dejarlo.")]),
 ("Die Macht der Gewohnheit",
  """Jeden Morgen derselbe Weg zur Arbeit, derselbe Kaffee, dieselbe Reihenfolge beim Zähneputzen: Ein großer Teil unseres Alltags läuft automatisch ab. (10) ___ Forscher schätzen, dass rund 40 Prozent unserer täglichen Handlungen auf Gewohnheiten beruhen. Mancher ist schon auf dem Parkplatz seiner Firma angekommen und hat dort erst bemerkt, dass eigentlich Samstag war.

Das hat durchaus Vorteile. (11) ___ Müsste man jeden Morgen neu überlegen, wie man sich die Schuhe bindet, wäre man schon vor dem Frühstück erschöpft. Auch Musiker und Sportler nutzen das: Sie wiederholen eine Bewegung so oft, bis sie ihnen ohne Anstrengung gelingt und sie an anderes denken können.

Problematisch wird es, wenn sich ungesunde Gewohnheiten einschleichen. (12) ___ Und wer einmal angefangen hat, abends vor dem Fernseher Chips zu essen, tut das bald, ohne darüber nachzudenken. Ist der Weg im Kopf erst einmal angelegt, genügt schon ein kleines Signal, etwa das Geräusch der Titelmusik, und die Hand greift zur Tüte.

Wie aber lassen sich schlechte Gewohnheiten ändern? (13) ___ Vielmehr empfehlen Psychologen, die Auslöser zu erkennen, die eine Gewohnheit in Gang setzen. Das kann eine bestimmte Uhrzeit sein, ein Ort, eine Stimmung oder eine Person. Am besten notiert man ein paar Tage lang, was unmittelbar vorher passiert ist.

Wer etwa immer zur Zigarette greift, wenn er Kaffee trinkt, sollte eine Zeit lang auf Tee umsteigen. (14) ___ So entsteht mit der Zeit eine neue Routine. Eine Kollegin von mir geht seitdem in jeder Pause einmal um das Gebäude. Am Anfang kam sie sich dabei albern vor, inzwischen begleiten sie drei andere.

Geduld ist dabei unverzichtbar. (15) ___ Wer zwischendurch einen Rückfall erlebt, sollte sich davon nicht entmutigen lassen. Leichter wird es übrigens, wenn man sich nur eine einzige Sache vornimmt. Wer am ersten Januar gleichzeitig joggen, sparen und Spanisch lernen will, sitzt im Februar meist wieder auf dem Sofa.""",
  ["Laut einer britischen Studie dauert es im Durchschnitt zwei Monate, bis ein neues Verhalten automatisch abläuft.",
   "Sie entlasten unser Gehirn und sparen Energie für wichtigere Entscheidungen.",
   "Hilfreich ist außerdem, das alte Verhalten durch ein neues zu ersetzen.",
   "Wir denken darüber kaum nach – und genau das ist der Sinn.",
   "Mit reiner Willenskraft kommt man meist nicht weit.",
   "Das Gehirn unterscheidet nämlich nicht zwischen guten und schlechten Routinen.",
   "Gewohnheiten sind angeboren und lassen sich nicht verändern.",
   "Besonders Kinder haben viele schlechte Gewohnheiten."],
  [("d","No pensamos en ello; luego el dato del 40 %."),
   ("b","Ventaja: descargan el cerebro; luego el ejemplo de los zapatos."),
   ("f","«nämlich» explica por qué entran malos hábitos."),
   ("e","No basta la voluntad; «Vielmehr» propone otra vía."),
   ("c","«außerdem» añade sustituir; luego «So entsteht…»."),
   ("a","Dato de los dos meses que justifica la paciencia.")]),
 ("Lebensmittel retten",
  """Ein Joghurt, der gestern abgelaufen ist, eine etwas weiche Tomate, ein Brot vom Vortag – vieles davon landet in Deutschland im Müll. Nach Angaben des Statistischen Bundesamts werden jedes Jahr rund elf Millionen Tonnen Lebensmittel weggeworfen. Mehr als die Hälfte davon entfällt auf private Haushalte, der Rest auf Landwirtschaft, Handel, Gastronomie und Industrie. Auch vieles, was gar nicht erst in den Laden kommt, zählt dazu: Möhren mit zwei Beinen, zu kleine Kartoffeln oder Äpfel mit einem Fleck.

Ein Hauptgrund für die Verschwendung im Haushalt ist ein Missverständnis. Viele Verbraucherinnen und Verbraucher halten das Mindesthaltbarkeitsdatum für ein Verfallsdatum. Dabei gibt es lediglich an, bis wann der Hersteller garantiert, dass ein Produkt seine typischen Eigenschaften wie Geschmack und Konsistenz behält. Joghurt, Käse oder Nudeln sind oft noch Tage, Wochen oder sogar Monate danach genießbar. Anders ist es beim Verbrauchsdatum, das auf leicht verderblichen Produkten wie Hackfleisch steht: Ist es überschritten, sollte man das Produkt nicht mehr essen. Eine Bloggerin hat das ausprobiert und jede Woche einen Löffel aus demselben Becher Naturjoghurt gegessen, der ungeöffnet im Kühlschrank gestanden hatte. Aufgehört habe sie nach vier Monaten, und zwar nicht wegen des Geschmacks, sondern weil der Becher leer gewesen sei.

Verschiedene Initiativen versuchen, der Verschwendung etwas entgegenzusetzen. Am bekanntesten ist die Plattform Foodsharing, über die Freiwillige überschüssige Lebensmittel bei Bäckereien und Supermärkten abholen und kostenlos weiterverteilen. Inzwischen engagieren sich bundesweit über 100.000 Menschen. Daneben gibt es Apps, über die Restaurants und Läden kurz vor Ladenschluss übrig gebliebene Speisen zu reduzierten Preisen anbieten. In vielen Stadtteilen stehen außerdem öffentliche Kühlschränke, aus denen sich jeder bedienen darf. Wer aus dem Urlaub kommt, findet dort sein Abendessen, wer verreist, bringt vorher vorbei, was sonst verderben würde.

Auch die Politik ist aktiv geworden. Die Bundesregierung hat sich vorgenommen, die Lebensmittelverschwendung bis 2030 zu halbieren. Kritiker bemängeln jedoch, dass es dafür kaum verbindliche Vorgaben gibt. In Frankreich sind große Supermärkte seit 2016 gesetzlich verpflichtet, unverkaufte, noch genießbare Lebensmittel an gemeinnützige Organisationen abzugeben. In Deutschland setzt man dagegen weitgehend auf freiwillige Vereinbarungen mit dem Handel.

Ein heikles Thema ist das sogenannte Containern: das Herausholen weggeworfener Lebensmittel aus Abfallcontainern von Supermärkten. Es ist in Deutschland bis heute grundsätzlich strafbar, weil die Lebensmittel rechtlich gesehen noch Eigentum des Händlers sind. Immer wieder werden junge Aktivisten deswegen angezeigt, was in der Öffentlichkeit auf viel Unverständnis stößt. Mehrere Bundesländer haben angeregt, die Rechtslage zu ändern; bislang ohne Ergebnis. Eine Studentin aus Bayern, die mit einem Rucksack voller Obst erwischt wurde, sollte acht Stunden bei einer Tafel arbeiten. Dort habe sie dann, berichtet sie, genau dieselben Äpfel sortiert.

Fachleute sind sich einig, dass die wirksamsten Maßnahmen im eigenen Haushalt beginnen: bewusster einkaufen, Reste verwerten, Lebensmittel richtig lagern – und vor dem Wegwerfen erst einmal schauen, riechen und probieren. Eine alte Regel lautet zudem, niemals hungrig in den Supermarkt zu gehen. Und wer einmal in der Woche einen Tag einplant, an dem nur gekocht wird, was noch da ist, entdeckt nicht selten ein neues Lieblingsgericht. Bei den Großeltern hieß das schlicht Resteessen und fand jeden Samstag statt.""",
  [("Den größten Teil der weggeworfenen Lebensmittel …",["werfen Privathaushalte weg.","verursachen Supermärkte.","entsorgt die Landwirtschaft."],"Más de la mitad, hogares."),
   ("Das Mindesthaltbarkeitsdatum zeigt an, …",["bis wann ein Produkt sicher seine Qualität behält.","ab wann ein Produkt gesundheitsschädlich ist.","wann ein Produkt hergestellt wurde."],"Garantía de sabor y textura, no caducidad."),
   ("Bei Foodsharing …",["verteilen Freiwillige übrig gebliebene Lebensmittel gratis.","verkaufen Supermärkte Lebensmittel am Abend zu einem viel billigeren Preis.","kochen Freiwillige für Bedürftige."],"Recogen y reparten gratis."),
   ("In Frankreich …",["müssen große Supermärkte überschüssige Lebensmittel spenden.","ist Containern erlaubt.","wird pro Person viel weniger weggeworfen als in Deutschland."],"Obligación legal desde 2016."),
   ("Containern ist in Deutschland strafbar, weil …",["die Lebensmittel noch dem Händler gehören.","die Lebensmittel gesundheitsschädlich sind.","die Container auf Privatgelände stehen."],"Siguen siendo propiedad del comercio."),
   ("Am meisten erreicht man laut Fachleuten, wenn …",["jeder Einzelne zu Hause sorgfältiger mit Lebensmitteln umgeht.","die Politik für Supermärkte und Restaurants deutlich strengere Gesetze erlässt.","man nur noch in Bioläden einkauft."],"Empieza en el propio hogar.")]),
 ("Tierversuche",
  ["Ohne Tierversuche gäbe es viele Medikamente nicht.",
   "Es gibt inzwischen gute Alternativen.",
   "Für Kosmetik sind Tierversuche nicht zu rechtfertigen.",
   "Die Ergebnisse lassen sich nicht auf Menschen übertragen.",
   "Die Bedingungen für die Tiere müssen verbessert werden.",
   "Die Forschung würde ins Ausland abwandern.",
   "Die Öffentlichkeit weiß zu wenig darüber.",
   "Auch in der Landwirtschaft leiden Tiere."],
  ("Prof. Möller, Pharmakologe, Heidelberg","Fast jedes Medikament, das Sie heute in der Apotheke kaufen, wurde irgendwann an Tieren getestet. Ohne diese Forschung wären viele Krankheiten nicht behandelbar. Denken Sie nur an das Insulin, dessen Wirkung man zuerst bei Hunden erkannt hat. Mein eigener Sohn ist Diabetiker, ich weiß also, wovon ich rede, und zwar nicht nur aus Büchern.","a"),
  [("Dr. Schuster, Biologin, Tübingen","Mit Zellkulturen und Computermodellen können wir heute viele Fragen beantworten, für die man früher Mäuse gebraucht hätte. Diese Methoden müssen stärker gefördert werden. In meiner Gruppe wächst zurzeit ein winziges Stück Leber auf einem Chip, kleiner als ein Fingernagel. Damit prüfen wir in einer Woche mehr Stoffe als früher in einem Jahr.","b","Hay buenas alternativas."),
   ("Lena, Tierschützerin, Bremen","Viele Substanzen, die bei Mäusen gut wirkten, haben bei Menschen versagt oder sogar geschadet. Tiere sind eben keine kleinen Menschen. Schokolade zum Beispiel ist für Hunde gefährlich, und wir essen sie trotzdem gern. Wer sich auf solche Vergleiche verlässt, erlebt später böse Überraschungen, manchmal erst in der Klinik.","d","No se pueden trasladar a humanos."),
   ("Holger, Laborleiter, Göttingen","Wenn Deutschland die Regeln weiter verschärft, verlegen die Firmen ihre Forschung nach Asien – wo die Standards viel niedriger sind. Damit ist den Tieren nicht geholfen. Zwei Kollegen von mir sind im letzten Jahr nach Singapur gegangen, samt ihrer ganzen Abteilung. Niemand hat sie dort nach einem zwanzigseitigen Antrag gefragt, wie wir ihn hier schreiben.","f","La investigación se iría fuera."),
   ("Karin, Tierärztin, Hannover","Wenn Versuche nötig sind, dann wenigstens unter würdigen Bedingungen: größere Käfige, Beschäftigung, Schmerzmittel. Da gibt es noch viel zu tun. Ich besuche regelmäßig solche Einrichtungen und sehe große Unterschiede. In einer gibt es Kletterseile und Tageslicht, in der nächsten nur Metall. Dabei würde eine Verbesserung gar nicht die Welt kosten.","e","Mejorar las condiciones."),
   ("Erik, Landwirt, Oldenburg","Über ein paar Tausend Laborratten wird heftig diskutiert, aber über Millionen Schweine in engen Ställen spricht kaum jemand. Das ist doch scheinheilig. Wer abends sein Schnitzel für drei Euro auf den Grill legt, sollte beim Thema Labor nicht so laut werden. Ich habe meinen Stall umgebaut, aber gefragt hat mich danach keiner.","h","También sufren en la ganadería."),
   ("Sophie, Journalistin, Berlin","Die meisten Menschen haben keine Ahnung, wie viele Tiere jedes Jahr in Laboren verwendet werden. Die Institute sollten transparenter informieren. Als ich für einen Artikel angefragt habe, bekam ich von acht Einrichtungen genau zwei Antworten. Eine lud mich zum Gespräch ein, die andere schickte mir einen Prospekt mit Sonnenblumen.","g","El público sabe poco. La c es la que sobra.")]),
 ("die Ordnung einer Jugendherberge",
  ["Anreise und Zimmerbezug","Nachtruhe","Mahlzeiten","Alkohol und Rauchen","Aufsichtspflicht","Bettwäsche","Abreise","Schäden"],
  "Hausordnung · Jugendherberge am See",
  ("Die Zimmer stehen ab 15 Uhr zur Verfügung. Bei früherer Anreise kann Gepäck an der Rezeption abgegeben werden.","a"),
  [("Frühstück wird von 7 bis 9 Uhr, Abendessen von 18 bis 19.30 Uhr serviert. Lunchpakete für Ausflüge müssen bis 18 Uhr am Vortag bestellt werden.","c","Comidas."),
   ("Bei Gruppen mit Minderjährigen sind die Begleitpersonen während des gesamten Aufenthalts für ihre Gruppe verantwortlich. Sie müssen nachts erreichbar sein.","e","Deber de vigilancia. La b es trampa por «nachts»."),
   ("Am Abreisetag sind die Zimmer bis 10 Uhr zu räumen. Bettwäsche ist abzuziehen und an der Rezeption abzugeben.","g","Salida. La f es trampa: la ropa de cama es solo un detalle.")])),
]
B2_LESEN+=[
B2(15,
 ("Digitalisierung in der Schule",
  [("Frau Berger, 55","Ich unterrichte seit dreißig Jahren Deutsch und Geschichte. Als unsere Schule vor zwei Jahren Tablets für alle bekam, war ich skeptisch. Inzwischen nutze ich sie gern, etwa für kurze Recherchen oder um Texte gemeinsam zu bearbeiten. Was fehlt, ist technische Unterstützung: Wenn das WLAN ausfällt, und das passiert oft, steht man mit dreißig Schülern da und muss improvisieren. Dann hole ich eben doch wieder die Kreide heraus und erzähle, und manchmal werden gerade das die besten Stunden. Neulich haben wir mit den Geräten Briefe aus dem Ersten Weltkrieg entziffert, die man im Internet vergrößern kann. So still war es in der Neunten selten. Aufsätze lasse ich trotzdem weiter mit der Hand schreiben, da bin ich altmodisch. Ein jüngerer Kollege hat mir am Anfang viel gezeigt, in der großen Pause, bei Kaffee und Keksen."),
   ("Lukas, 15","Bei uns haben alle ein Tablet, aber die meisten Lehrer benutzen es nur als teures Heft. Wir lesen PDFs, statt Bücher aufzuschlagen – wirklich digital ist das nicht. Eine Lehrerin lässt uns Erklärvideos drehen, das ist das Einzige, was richtig Spaß macht. Was mich nervt, ist, dass manche Mitschüler im Unterricht heimlich spielen und die Lehrer das nicht merken. Für Bio haben wir zum Beispiel ein Video über den Regenwurm gemacht, mit Musik und selbst gemalten Bildern. Wir haben dafür zwei Nachmittage freiwillig in der Schule verbracht, und ich weiß heute noch, wie viele Herzen so ein Tier hat. In den meisten anderen Fächern schreibe ich mit dem Stift auf dem Bildschirm ab, was an der Tafel steht. Das könnte ich genauso gut auf Papier, und da wäre wenigstens der Akku nicht leer."),
   ("Herr Okafor, 38","Ich bin IT-Beauftragter an einem Gymnasium – zusätzlich zu meinem normalen Unterricht. Dafür bekomme ich zwei Stunden pro Woche Entlastung, in Wirklichkeit arbeite ich mindestens zehn. In anderen Ländern gibt es an jeder Schule einen Systemadministrator. Bei uns erwartet man, dass Lehrer das nebenbei machen. Morgens vor der ersten Stunde stehen meistens schon drei Kolleginnen vor meiner Tür, weil jemand sein Passwort vergessen hat oder der Drucker streikt. Manches lässt sich in einer Minute klären, anderes beschäftigt mich das halbe Wochenende. In den Sommerferien habe ich zweihundert Geräte eingerichtet, eins nach dem anderen. Eigentlich bin ich Physiklehrer geworden, weil ich gern Experimente zeige. Dazu komme ich im Moment leider viel zu selten, und das merken auch meine Klassen."),
   ("Nicole, 42","Als Mutter sehe ich die Digitalisierung zwiespältig. Mein Sohn sitzt ohnehin schon viel zu lange vor Bildschirmen, und jetzt auch noch in der Schule. Andererseits weiß ich, dass er die Kompetenzen später braucht. Mich ärgert vor allem, dass die Eltern kaum informiert werden: Welche Apps werden genutzt, was passiert mit den Daten? Als ich beim letzten Elternabend danach gefragt habe, hieß es nur, das sei alles geprüft. Von wem und wann, konnte mir niemand sagen. Zu Hause gibt es bei uns seitdem jeden Tag Diskussionen: Er behauptet, er müsse noch etwas für Erdkunde nachsehen, und zehn Minuten später höre ich Geräusche von einem Autorennen. Neulich hat er mir allerdings gezeigt, wie er für ein Referat eine Tabelle gebaut hat. Das hätte ich in seinem Alter nicht gekonnt.")],
  ("Wer unterrichtet seit sehr langer Zeit?","a"),
  [("Wer findet, dass die Geräte nicht sinnvoll eingesetzt werden?","b","Los usan como un cuaderno caro."),
   ("Wer arbeitet deutlich mehr, als vorgesehen ist?","c","Dos horas de descarga, diez de trabajo."),
   ("Wer hat ihre Meinung zu den Tablets geändert?","a","Escéptica al principio, ahora los usa."),
   ("Wer wünscht sich mehr Transparenz?","d","Los padres apenas reciben información."),
   ("Wer vergleicht die Situation mit dem Ausland?","c","Otros países tienen administrador."),
   ("Wer beklagt sich über technische Störungen?","a","El wifi falla a menudo."),
   ("Wer erwähnt, dass manche Schüler die Geräte missbrauchen?","b","Juegan a escondidas."),
   ("Wer erkennt trotz Bedenken auch Vorteile?","d","Necesitará esas competencias."),
   ("Wer berichtet von einer Unterrichtsmethode, die ihm gefällt?","b","Rodar vídeos explicativos.")]),
 ("Wenn Algorithmen Musik machen",
  """Ein Popsong, komponiert von einer Software, gesungen von einer künstlichen Stimme: Was vor wenigen Jahren noch nach Science-Fiction klang, ist heute Realität. (10) ___ Manche dieser Lieder werden auf Streamingplattformen millionenfach abgespielt, ohne dass die Hörer wissen, dass kein Mensch dahintersteckt. Man gibt ein paar Stichworte ein, etwa „traurig, Klavier, Regen“, und bekommt noch vor dem nächsten Schluck Kaffee ein fertiges Stück.

Für die Musikindustrie eröffnen sich damit neue Möglichkeiten. (11) ___ Werbeagenturen, Videospielfirmen und Filmproduzenten greifen bereits gern darauf zurück. Gerade dort, wo niemand genau hinhört, im Fahrstuhl, im Wartezimmer oder unter einem Erklärfilm, spielt es für die Auftraggeber kaum eine Rolle, wer dahintersteht.

Viele Musikerinnen und Musiker sehen die Entwicklung jedoch mit Sorge. (12) ___ Hinzu kommt ein rechtliches Problem: Die Programme werden mit Millionen bestehender Songs trainiert, oft ohne dass die Urheber gefragt oder bezahlt werden. Eine Sängerin aus Köln entdeckte im Netz sogar ein Lied, das genau nach ihr klang. Aufgenommen hatte sie es nie.

Mehrere Künstlerverbände haben deshalb Klagen eingereicht. (13) ___ Wie die Gerichte entscheiden werden, ist noch völlig offen. Die Betreiber der Programme argumentieren dagegen, auch Menschen lernten schließlich, indem sie die Lieder anderer hörten.

Doch es gibt auch Musiker, die die Technik nutzen. (14) ___ Die Software liefert ihnen Ideen für Melodien oder Rhythmen, die sie dann selbst weiterentwickeln. Der Produzent Tarek Simon lässt sich zum Beispiel zwanzig Vorschläge machen, wirft neunzehn weg und arbeitet mit dem letzten zwei Wochen lang weiter. Am Ende sei davon oft nur noch ein einziger Takt übrig.

Und was sagen die Hörer? (15) ___ Ob ein Lied von einem Menschen stammt, ist für sie offenbar weniger wichtig, als ob es ihnen gefällt. Nur bei Konzerten sieht es anders aus. Wer eine Karte kauft, möchte jemanden sehen, der schwitzt, sich verspielt und zwischen zwei Liedern eine Geschichte erzählt. Das kann bislang keine Software bieten.""",
  ["Sie sehen in ihr ein Werkzeug, ähnlich wie früher den Synthesizer.",
   "Künstliche Intelligenz kann inzwischen in wenigen Sekunden ganze Lieder erzeugen.",
   "Sie fürchten, dass ihre Arbeit an Wert verliert und Aufträge wegfallen.",
   "Hintergrundmusik lässt sich schnell und kostengünstig produzieren.",
   "Sie fordern, dass ihre Werke nur mit Erlaubnis verwendet werden dürfen.",
   "Umfragen zeigen, dass viele von ihnen KI-Musik nicht von menschlicher unterscheiden können.",
   "Musik wird heute fast nur noch über Streaming gehört.",
   "Die meisten Komponisten sind inzwischen arbeitslos."],
  [("b","Presenta la IA musical; luego canciones con millones de escuchas."),
   ("d","Música de fondo barata; luego quién la usa."),
   ("c","Temores de los músicos; «Hinzu kommt» añade lo legal."),
   ("e","Qué piden las demandas; luego lo abierto en los tribunales."),
   ("a","«Sie» = músicos que la usan como herramienta."),
   ("f","Respuesta a qué dicen los oyentes.")]),
 ("Die Rückkehr der Genossenschaften",
  """Wer in einer deutschen Großstadt eine bezahlbare Wohnung sucht, braucht Geduld, Glück und oft auch Beziehungen. Die Mieten sind in den vergangenen zehn Jahren in vielen Städten um mehr als fünfzig Prozent gestiegen. Eine Wohnform, die lange als altmodisch galt, erlebt deshalb ein erstaunliches Comeback: die Wohnungsgenossenschaft. Zu einer Besichtigung erscheinen mitunter über hundert Interessenten, und wer nicht binnen Minuten auf eine Anzeige antwortet, braucht es gar nicht erst zu versuchen.

Das Prinzip ist über hundert Jahre alt. Die Mitglieder kaufen Anteile an der Genossenschaft und werden dadurch Miteigentümer. Im Gegenzug erhalten sie ein lebenslanges Wohnrecht und zahlen eine sogenannte Nutzungsgebühr, die meist deutlich unter der ortsüblichen Miete liegt. Da Genossenschaften keinen Gewinn für Investoren erwirtschaften müssen, können sie die Mieten niedrig halten. Überschüsse werden in die Instandhaltung oder in neue Wohnungen gesteckt. Wichtige Fragen werden in der jährlichen Versammlung entschieden, in der jedes Mitglied genau eine Stimme hat, egal wie viele Anteile es besitzt. Mitunter wird dann bis Mitternacht über die Farbe der Fassade gestritten.

Allein in Berlin gibt es mehr als 80 Genossenschaften mit insgesamt rund 190.000 Wohnungen. Die Nachfrage übersteigt das Angebot allerdings bei Weitem. Viele ältere Genossenschaften haben ihre Wartelisten geschlossen; wer heute einen Platz möchte, muss oft Jahre warten oder hat gar keine Chance. Einige Genossenschaften vergeben frei werdende Wohnungen bevorzugt an Kinder von Mitgliedern, was Außenstehende als ungerecht kritisieren. Die Krankenschwester Olga Reimann hat neun Jahre gewartet. Als der Brief kam, habe sie zuerst an einen Scherz geglaubt, erzählt sie. Heute wohnt sie in zwei hellen Zimmern im vierten Stock und kennt fast alle, die unter ihr leben.

Parallel dazu werden immer mehr neue Genossenschaften gegründet, häufig von jungen Familien oder Gruppen von Freunden, die gemeinsam ein Haus bauen wollen. Der Weg dorthin ist jedoch steinig. Grundstücke in Städten sind knapp und teuer, und die Banken verlangen hohe Eigenanteile. Für einen Genossenschaftsanteil in einem Neubau müssen Mitglieder nicht selten 50.000 Euro oder mehr aufbringen – Geld, das gerade Menschen mit geringem Einkommen nicht haben. Eine Gruppe aus Freiburg hat fünf Jahre lang jeden zweiten Sonntag getagt, bevor der erste Bagger kam. Von den zwölf Familien, die angefangen hatten, waren zu diesem Zeitpunkt noch sieben dabei. Rückblickend, sagt eine von ihnen, sei das Bauen leichter gewesen als das Einigwerden.

Stadtplaner sehen in Genossenschaften dennoch einen wichtigen Baustein für eine soziale Wohnungspolitik. Einige Städte wie München oder Hamburg vergeben städtische Grundstücke inzwischen bevorzugt an Genossenschaften, und zwar nicht an den Höchstbietenden, sondern an das Projekt mit dem besten Konzept. Dazu gehören etwa Gemeinschaftsräume, Wohnungen für Ältere oder eine soziale Durchmischung der Bewohner.

Ob Genossenschaften die Wohnungsnot lösen können, ist allerdings fraglich. Ihr Anteil am Wohnungsmarkt liegt bundesweit bei rund fünf Prozent. Ohne staatlichen Wohnungsbau, so die einhellige Meinung der Experten, wird es nicht gehen. Trotzdem lohne sich jeder einzelne Bau, sagt eine Stadtplanerin aus Hamburg. Er zeige nämlich, dass Wohnen auch anders organisiert werden könne als zwischen einem Eigentümer, der möglichst viel, und einem Mieter, der möglichst wenig bezahlen wolle.""",
  [("Genossenschaften werden wieder beliebter, weil …",["die Mieten stark gestiegen sind.","sie modern und innovativ sind.","der Staat sie finanziell fördert."],"Alquileres +50 %."),
   ("Mitglieder einer Genossenschaft …",["zahlen meist weniger als auf dem freien Markt.","müssen ihre Wohnung nach einigen Jahren verlassen.","erhalten jährlich einen Gewinn ausgezahlt."],"Tarifa por debajo del alquiler local; derecho vitalicio."),
   ("Kritisiert wird, dass manche Genossenschaften …",["Angehörige ihrer Mitglieder bevorzugen.","keine Wartelisten führen.","zu hohe Mieten verlangen."],"Prioridad para hijos de miembros."),
   ("Für Menschen mit wenig Geld ist es schwierig, einer neuen Genossenschaft beizutreten, weil …",["die Anteile sehr teuer sein können.","sie keinen Kredit bekommen.","sie nicht genug Zeit zum Bauen haben."],"50.000 € o más."),
   ("Einige Städte vergeben Grundstücke an Genossenschaften …",["nach der Qualität ihres Konzepts.","an den, der am meisten bezahlt.","nur an junge Familien."],"El mejor proyecto, no el mejor postor."),
   ("Experten meinen, dass …",["Genossenschaften allein die Wohnungsnot nicht beheben können.","Genossenschaften die beste Lösung sind.","der Staat keine Wohnungen mehr bauen sollte."],"Sin vivienda pública no basta.")]),
 ("Organspende",
  ["Jeder sollte automatisch Spender sein, wenn er nicht widerspricht.",
   "Die Entscheidung muss freiwillig bleiben.",
   "Die Menschen müssen besser informiert werden.",
   "Viele Angehörige sind mit der Entscheidung überfordert.",
   "Andere Länder haben mit der Widerspruchslösung Erfolg.",
   "Das Vertrauen in das System wurde durch Skandale erschüttert.",
   "Krankenhäuser müssen besser organisiert werden.",
   "Lebende Spender sollten stärker unterstützt werden."],
  ("Thomas, Patient, Essen","Ich warte seit sieben Jahren auf eine neue Niere. Jede Woche muss ich dreimal zur Dialyse. Wenn jeder automatisch Spender wäre, hätte ich vielleicht längst ein Organ. Meine Tochter war fünf, als es anfing, jetzt ist sie zwölf. Wir sind in dieser Zeit nie länger als zwei Tage verreist. So viele Menschen hätten sicher gar nichts dagegen, man fragt sie nur nicht.","a"),
  [("Pfarrerin Heller, Freiburg","Über den eigenen Körper darf niemand anderes bestimmen, auch nicht der Staat. Eine Spende ist ein Geschenk – und ein Geschenk kann man nicht erzwingen. Ich habe selbst einen Ausweis in der Tasche und rede in der Gemeinde offen darüber. Aber niemand sollte erst ein Formular ausfüllen müssen, damit sein Körper ihm selbst gehört.","b","Debe seguir siendo voluntaria."),
   ("Dr. Ruiz, Transplantationsmediziner, Madrid","In Spanien gilt seit Jahrzehnten die Widerspruchslösung, und wir haben die höchste Spenderrate der Welt. Als ich vor zwei Jahren in München gearbeitet habe, war ich erstaunt, wie lange dort diskutiert wird. Bei uns ist das Verfahren für die meisten Familien inzwischen selbstverständlich.","e","Éxito en otros países."),
   ("Monika, Witwe, Kassel","Als mein Mann auf der Intensivstation lag, wurde ich gefragt, ob er spenden würde. Wir hatten nie darüber gesprochen. In diesem Moment eine solche Entscheidung zu treffen, war unerträglich. Meine Söhne waren verschiedener Meinung, und der Arzt brauchte bis zum Abend eine Antwort. Ich frage mich bis heute, ob es die richtige war. Reden Sie rechtzeitig darüber, bitte.","d","Los familiares, desbordados."),
   ("Jörg, Krankenpfleger, Leipzig","Vor einigen Jahren wurden Wartelisten manipuliert. Seitdem haben viele Menschen Angst, dass bei der Vergabe nicht alles mit rechten Dingen zugeht. Auf der Station höre ich das ständig, sogar von Leuten, die früher einen Ausweis hatten. So etwas ist in einer Woche zerstört, und danach braucht man zwanzig Jahre, um es zu reparieren.","f","Confianza dañada por escándalos."),
   ("Prof. Lindner, Intensivmediziner, Kiel","Oft scheitert eine Spende nicht am fehlenden Willen, sondern daran, dass in den Kliniken mögliche Spender gar nicht erkannt werden. Hier liegt das eigentliche Problem. Nachts ist ein einziger Arzt für alles zuständig, da denkt niemand an ein solches Gespräch. In Häusern mit einer eigenen Fachkraft für dieses Thema sieht es sofort anders aus.","g","Los hospitales deben organizarse mejor."),
   ("Sarah, Lehrerin, Augsburg","Viele meiner Schüler wissen nicht einmal, was ein Organspendeausweis ist. Das Thema gehört in den Unterricht. Einer dachte sogar, man müsse dafür einen Kurs machen wie beim Führerschein. Als eine Betroffene bei uns zu Besuch war, hörten die Fragen gar nicht mehr auf.","c","Más información. La h es la que sobra.")]),
 ("die Regeln einer Kleiderbörse",
  ["Annahme von Waren","Preise","Provision","Abholung nicht verkaufter Ware","Haftung","Spenden","Öffnungszeiten","Verkäufernummer"],
  "Teilnahmebedingungen · Kinderkleiderbörse St. Martin",
  ("Angenommen werden saubere, gut erhaltene Kinderkleidung der Saison, Spielzeug und Bücher. Pro Verkäufer sind höchstens 50 Teile erlaubt.","a"),
  [("Vom Verkaufserlös behalten wir 15 % ein. Damit decken wir die Kosten für Saalmiete und Werbung; der Rest geht an den Kindergarten.","c","Comisión."),
   ("Nicht verkaufte Artikel können am Sonntag zwischen 16 und 17 Uhr abgeholt werden. Was bis dahin nicht abgeholt wird, geben wir an eine Kleiderkammer weiter.","d","Recogida de lo no vendido. La f es trampa: la donación es consecuencia."),
   ("Für verloren gegangene oder beschädigte Artikel übernehmen die Veranstalter keine Verantwortung.","e","Responsabilidad.")])),
]
B2_LESEN+=[
B2(16,
 ("Kinderlos glücklich?",
  [("Miriam, 42","Mein Mann und ich haben uns bewusst gegen Kinder entschieden. Wir reisen viel, arbeiten beide gern und genießen unsere Freiheit. Was mich stört, sind die ständigen Fragen: Bei Familienfeiern werde ich immer noch gefragt, wann es denn endlich so weit sei. Manche halten mich für egoistisch. Dabei engagiere ich mich ehrenamtlich in einem Leseprojekt für Grundschulkinder. Jeden Donnerstag sitze ich mit zwei Mädchen aus der dritten Klasse in der Schulbücherei, und wir lesen uns durch eine Reihe über ein Gespensterinternat. Das macht mir riesigen Spaß, und danach gehe ich gern wieder nach Hause in unsere ruhige Wohnung. Meinem Mann stellt übrigens nie jemand solche Fragen, das finde ich bezeichnend. Letztes Jahr haben wir drei Monate in Südamerika gearbeitet und gewohnt. Mit einem Schulkind wäre das kaum möglich gewesen."),
   ("Holger, 51","Wir haben lange versucht, Kinder zu bekommen, mehrere Behandlungen hinter uns – ohne Erfolg. Das war eine sehr schwere Zeit, die unsere Ehe fast zerstört hätte. Heute haben wir unseren Frieden damit gefunden. Ich bin Patenonkel von zwei Kindern und genieße es, Zeit mit ihnen zu verbringen. Über eine Adoption haben wir nachgedacht, uns aber dagegen entschieden. Eine Zeit lang konnten wir an keinem Spielplatz vorbeigehen, ohne dass einer von uns still wurde. Geholfen haben uns lange Spaziergänge und irgendwann auch Gespräche mit einer Therapeutin. Mit meinem Patensohn gehe ich jeden Herbst zelten, inzwischen baut er das Zelt schneller auf als ich. Seine Schwester ruft mich an, wenn sie sich über ihre Eltern geärgert hat. Ich höre dann zu und sage meistens, dass die Eltern recht haben, aber sie erzählt mir trotzdem alles."),
   ("Sophie, 29","Ich weiß ehrlich gesagt noch nicht, ob ich Kinder will. Meine Freundinnen bekommen gerade alle ihr erstes Baby, und ich spüre einen gewissen Druck. Gleichzeitig mache ich mir Sorgen, ob ich mir ein Kind überhaupt leisten kann. Die Mieten sind hoch, und Kitaplätze gibt es bei uns kaum. Ich möchte nicht meinen Job aufgeben müssen. Wenn wir uns treffen, geht es inzwischen fast nur noch um Schlafzeiten und Brei, und irgendwann fragt immer eine, wann ich denn dran sei. Mein Freund sagt, wir hätten noch Zeit, aber der muss sich das ja auch nicht jedes Wochenende anhören. Vor Kurzem habe ich eine Kollegin vertreten, die nach der Geburt nicht zurückkommen konnte, obwohl sie wollte. Sie stand in fünf Einrichtungen auf der Warteliste. So etwas geht mir nicht aus dem Kopf."),
   ("Rainer, 67","Ich habe drei Kinder und sieben Enkel und kann mir ein Leben ohne sie nicht vorstellen. Trotzdem verstehe ich junge Leute, die sich gegen Kinder entscheiden. Zu meiner Zeit war das keine echte Wahl, man hat einfach geheiratet und Kinder bekommen. Dass Menschen heute frei entscheiden können, halte ich für einen Fortschritt. Meine jüngste Tochter ist achtunddreißig, leitet eine Apotheke und möchte keine eigene Familie. Meine Frau hat sich damit anfangs schwergetan, das gebe ich zu. Ich habe ihr gesagt, dass unsere Tochter glücklich aussieht und dass es darauf doch ankommt. Meine Tante ist damals auch allein geblieben, und im Dorf hat man hinter ihrem Rücken geredet, bis sie weggezogen ist. Sonntags ist es bei uns jedenfalls laut genug, wenn alle da sind und der Kuchen nicht reicht.")],
  ("Wer hat viele Enkelkinder?","d"),
  [("Wer muss sich oft für ihre Entscheidung rechtfertigen?","a","Preguntas constantes en familia."),
   ("Wer konnte keine Kinder bekommen, obwohl er es wollte?","b","Tratamientos sin éxito."),
   ("Wer ist sich über ihren Kinderwunsch noch nicht sicher?","c","Aún no sabe si quiere."),
   ("Wer sieht eine positive gesellschaftliche Veränderung?","d","Poder elegir es un progreso."),
   ("Wer hat Bedenken wegen der Betreuungssituation?","c","Apenas hay plazas de guardería."),
   ("Wer berichtet von einer Krise in der Beziehung?","b","Casi destruye su matrimonio."),
   ("Wer hat eine besondere Beziehung zu Kindern aus seinem Umfeld?","b","Padrino de dos niños."),
   ("Wer erlebt Druck durch den Freundeskreis?","c","Todas sus amigas tienen bebés."),
   ("Wer arbeitet freiwillig mit Kindern?","a","Proyecto de lectura voluntario.")]),
 ("Die Wiederentdeckung der Mehrwegflasche",
  """Ob Wasser, Saft oder Bier – in Deutschland werden Getränke in einer Vielzahl von Flaschen verkauft. (10) ___ Lange Zeit lag die Mehrwegquote bei über 70 Prozent, heute ist es weniger als die Hälfte. Auf den ersten Blick sind die beiden Arten kaum auseinanderzuhalten, denn Pfand bezahlt man in vielen Fällen für die eine wie für die andere.

Der Unterschied ist erheblich. (11) ___ Eine Einwegflasche aus Plastik dagegen wird nach einmaligem Gebrauch zerkleinert und im besten Fall recycelt. Am besten schneidet das Glas allerdings ab, wenn es nicht durch das halbe Land gefahren wird, sondern aus einer Abfüllanlage in der Nähe kommt.

Warum also greifen so viele Verbraucher zur Einwegflasche? (12) ___ Außerdem sind Mehrwegflaschen schwerer, was vor allem ältere Menschen beim Tragen merken. Wer im vierten Stock ohne Aufzug wohnt, denkt an der Kasse eben nicht nur an die Umwelt, sondern auch an die Treppe.

Für die Discounter ist Einweg zudem wirtschaftlich attraktiv. (13) ___ Mehrwegflaschen müssen dagegen sortiert, zurücktransportiert und gereinigt werden. Dafür braucht man Personal, Lastwagen und Hallen, in denen Tausende leere Kästen auf ihre Abholung warten.

Seit 2023 sind Supermärkte verpflichtet, Getränke auch in Mehrwegverpackungen anzubieten. (14) ___ Umweltverbände halten die Regelung deshalb für zu schwach. Tatsächlich stehen die entsprechenden Produkte häufig ganz unten im Regal oder in einer Ecke, in der man sie erst suchen muss.

Einige Hersteller gehen inzwischen eigene Wege. (15) ___ Ein Teil der Kunden scheint diese Initiativen zu schätzen und kauft gezielt bei ihnen ein. Eine kleine Molkerei im Allgäu etwa füllt ihren Joghurt wieder in Gläser und freut sich über die vielen Zuschriften. Eine ältere Dame schrieb, so habe die Küche ihrer Mutter ausgesehen, und bestellte gleich zwanzig Stück.""",
  ["Eine Glasflasche kann bis zu fünfzigmal wieder befüllt werden.",
   "Sie sind leichter zu transportieren und benötigen weniger Platz im Lager.",
   "Viele achten beim Kauf vor allem auf den Preis, und Einweggetränke sind oft billiger.",
   "Dabei ist der Anteil der umweltfreundlicheren Mehrwegflaschen in den letzten Jahrzehnten stark gesunken.",
   "Sie haben sich zusammengeschlossen und ein gemeinsames Pfandsystem für Glas entwickelt.",
   "Allerdings gilt die Pflicht nur für größere Geschäfte und nicht für alle Produkte.",
   "Die meisten Verbraucher kennen den Unterschied nicht.",
   "Einwegflaschen sind in Deutschland seit Jahren verboten."],
  [("d","El descenso de las retornables; luego cifras."),
   ("a","La retornable de vidrio frente a la de un solo uso."),
   ("c","Respuesta: precio; «Außerdem» el peso."),
   ("b","«Sie» = las de un solo uso; ventajas logísticas."),
   ("f","Limitación de la norma; por eso es débil."),
   ("e","«eigene Wege»: sistema común de depósito.")]),
 ("Die Psychologie des Schenkens",
  """Weihnachten, Geburtstage, Hochzeiten: Jedes Jahr geben die Deutschen viele Milliarden Euro für Geschenke aus. Doch längst nicht jedes Präsent kommt gut an. Laut einer Umfrage hat jeder Zweite im letzten Jahr mindestens ein Geschenk bekommen, über das er sich nicht gefreut hat. Viele davon werden umgetauscht, weiterverschenkt oder landen ungenutzt im Schrank. Warum fällt es uns so schwer, das Richtige zu schenken? Fast jeder kennt den Moment, in dem man das Papier entfernt, eine Porzellanfigur erblickt und mit fester Stimme sagt: „Das wäre doch nicht nötig gewesen.“

Psychologen haben eine Erklärung: Schenkende und Beschenkte bewerten Geschenke unterschiedlich. Wer schenkt, denkt vor allem an den Moment der Übergabe. Er möchte überraschen und eine große Reaktion auslösen. Deshalb wählt er gern etwas Originelles oder Ausgefallenes. Der Beschenkte dagegen denkt eher an die Zeit danach: Kann ich das gebrauchen? Passt es zu mir? Eine Studie der Universität Stanford zeigte, dass Menschen sich über praktische, auf ihre Wünsche abgestimmte Geschenke mehr freuen als über überraschende. So bekommt ein Vater, der sich seit Monaten eine neue Gartenschere wünscht, zum Geburtstag eine Fahrt mit dem Heißluftballon. Er bedankt sich höflich, denkt an seine Höhenangst und schneidet die Hecke weiter mit dem alten Gerät.

Interessant ist auch das Verhältnis von Preis und Freude. Viele glauben, dass ein teures Geschenk mehr Wertschätzung ausdrückt. Untersuchungen zeigen jedoch, dass die Beschenkten den Preis kaum mit ihrer Dankbarkeit in Verbindung bringen. Entscheidend ist vielmehr, ob sie das Gefühl haben, dass sich der Schenkende Gedanken gemacht hat. Ein altes Foto, das jemand auf dem Dachboden gefunden und gerahmt hat, kann daher mehr bedeuten als eine Uhr aus dem Schaufenster.

Besonders gut kommen Erlebnisse an: ein Konzertbesuch, ein Kochkurs oder ein gemeinsamer Ausflug. Sie schaffen Erinnerungen und stärken die Beziehung, vor allem wenn Schenkender und Beschenkter sie gemeinsam erleben. Materielle Dinge dagegen verlieren nach einiger Zeit an Reiz, weil man sich an sie gewöhnt. Noch nach Jahren erzählt man sich, wie beim Kochkurs die Soße angebrannt ist oder wie man auf dem Ausflug im Regen den falschen Bus genommen hat.

Auch Geldgeschenke und Gutscheine sind besser als ihr Ruf. Zwar empfinden viele Schenkende sie als unpersönlich, die Beschenkten schätzen jedoch die Freiheit, sich selbst etwas aussuchen zu können. Allerdings gibt es kulturelle Unterschiede: In manchen Ländern gelten Geldgeschenke als unhöflich, in anderen sind sie bei bestimmten Anlässen wie Hochzeiten geradezu Pflicht. Und manche Familien haben eine eigene Lösung gefunden: Sie falten die Scheine zu Schiffchen oder verstecken sie in einem Glas voller Nudeln. So gibt es wenigstens etwas auszupacken.

Und was ist mit Wunschlisten? Viele empfinden sie als langweilig, weil die Überraschung fehlt. Die Forschung zeigt aber: Beschenkte freuen sich mehr, wenn sie bekommen, was sie sich gewünscht haben. Wer auf Nummer sicher gehen will, sollte also einfach fragen. Am besten geschieht das nicht erst am 22. Dezember. Aufmerksame Menschen notieren sich das ganze Jahr über, was andere nebenbei erwähnen. Wer im Oktober genau das bekommt, wovon er im März einmal gesprochen hat, wird sich doppelt freuen, über die Sache selbst und darüber, dass ihm jemand zugehört hat.""",
  [("Laut der Umfrage …",["hat die Hälfte der Befragten mindestens ein unerwünschtes Geschenk bekommen.","geben die Deutschen weniger für Geschenke aus als früher.","werden die meisten Geschenke umgetauscht."],"Uno de cada dos."),
   ("Schenkende wählen oft ausgefallene Geschenke, weil sie …",["beim Überreichen eine starke Reaktion erleben möchten.","nicht wissen, was der andere braucht.","für ein Geschenk grundsätzlich nicht besonders viel Geld ausgeben wollen."],"Piensan en el momento de la entrega."),
   ("Für die Freude des Beschenkten ist besonders wichtig, …",["dass der Schenkende sich Mühe gegeben hat.","wie viel Geld der Schenkende dafür ausgegeben hat.","wie groß die Überraschung ist."],"Que se haya pensado en él."),
   ("Erlebnisse als Geschenk …",["machen besonders glücklich, wenn man sie zusammen erlebt.","verlieren schnell ihren Reiz.","sind für die Schenkenden meistens viel teurer als Sachgeschenke."],"Crean recuerdos y refuerzan la relación."),
   ("Geldgeschenke …",["werden in verschiedenen Kulturen unterschiedlich bewertet.","sind überall unbeliebt.","werden von Schenkenden als besonders persönlich empfunden."],"Descortés en unos países, obligatorio en otros."),
   ("Der Text empfiehlt, …",["den Beschenkten nach seinen Wünschen zu fragen.","immer etwas zu schenken, womit niemand rechnet.","auf Wunschlisten zu verzichten."],"Preguntar sin miedo.")]),
 ("Wahlpflicht",
  ["Eine Wahlpflicht würde die Demokratie stärken.",
   "Wer nicht wählen will, sollte nicht gezwungen werden.",
   "Die Parteien müssen die Menschen wieder überzeugen.",
   "Uninformierte Wähler schaden mehr, als sie nützen.",
   "Sozial benachteiligte Gruppen wählen besonders selten.",
   "Wählen sollte einfacher werden.",
   "Eine Pflicht ließe sich kaum kontrollieren.",
   "Andere Länder zeigen, dass es funktioniert."],
  ("Kim, Politikwissenschaftlerin, Sydney","In Australien gibt es seit fast hundert Jahren eine Wahlpflicht. Die Beteiligung liegt bei über 90 Prozent, und kaum jemand stellt das System infrage. Am Wahltag riecht es vor jeder Schule nach gegrillten Würstchen, das ist fast ein Volksfest. Als ich meinen deutschen Kollegen davon erzählt habe, wollten sie vor allem wissen, wie die Würstchen schmecken.","h"),
  [("Paul, Rentner, Rostock","In einem freien Land gehört auch die Freiheit dazu, nicht zu wählen. Wer mich zwingen will, mein Kreuz zu machen, hat Demokratie nicht verstanden. Ich habe lange genug in einem Staat gelebt, in dem man besser hinging, weil sonst jemand an der Tür klingelte. Seitdem reagiere ich bei diesem Thema empfindlich.","b","No obligar."),
   ("Dr. Yilmaz, Soziologe, Duisburg","In wohlhabenden Stadtteilen gehen fast 80 Prozent zur Wahl, in ärmeren oft weniger als die Hälfte. Deren Interessen werden so kaum vertreten. Eine Mutter mit zwei Jobs hat mir gesagt, für Leute wie sie ändere sich doch sowieso nichts. In ihrer Straße hing vor der letzten Wahl kein einziges Plakat.","e","Los desfavorecidos votan menos."),
   ("Gerda, Wahlhelferin, Leipzig","Warum kann man nicht online oder im Supermarkt wählen? Viele Menschen würden mitmachen, wenn es nicht so umständlich wäre. Beim letzten Mal stand eine junge Frau um fünf nach sechs vor der Tür, sie kam direkt von der Schicht. Ich musste sie wegschicken, und das tat mir richtig leid.","f","Votar debería ser más fácil."),
   ("Max, Student, Tübingen","Wenn Leute, die sich nie mit Politik beschäftigen, zur Wahl gezwungen werden, kreuzen sie irgendetwas an. Das verbessert die Qualität der Entscheidungen nicht. Ein Mitbewohner von mir hat einmal die Partei mit dem schönsten Namen gewählt, das war ihm nicht einmal peinlich. Ich lese vorher wenigstens die Programme, auch wenn es mühsam ist.","d","Votantes desinformados perjudican."),
   ("Anke, Abgeordnete, Kiel","Statt die Bürger zu zwingen, sollten wir Politiker uns fragen, warum so viele das Vertrauen verloren haben. Wir müssen bessere Angebote machen. Bei meinen Hausbesuchen höre ich oft: „Ihr kommt ja nur alle vier Jahre.“ Das sitzt. Seitdem halte ich jeden Monat eine Sprechstunde auf dem Markt, auch bei Regen.","c","Los partidos deben convencer."),
   ("Johannes, Lehrer, Weimar","Wenn alle wählen, ist das Ergebnis repräsentativer. Die Regierung hätte dann eine viel breitere Legitimation. In meiner Klasse stimmen bei wichtigen Fragen immer alle ab, auch die Stillen. Danach beschwert sich keiner mehr, die Lauten hätten für ihn mitentschieden. Im Großen wäre das genauso.","a","Fortalecería la democracia. La g es la que sobra.")]),
 ("die Bedingungen eines Fahrradverleihs",
  ["Ausleihe","Preise","Kaution","Rückgabe","Pannen unterwegs","Diebstahl","Helm und Zubehör","Kinder"],
  "Mietbedingungen · Radstation am Bahnhof",
  ("Für die Ausleihe benötigen Sie einen gültigen Personalausweis oder Reisepass. Die Räder werden nach Prüfung des Zustands übergeben.","a"),
  [("Bei der Ausleihe ist eine Sicherheit von 50 € in bar oder per Karte zu hinterlegen. Sie wird bei ordnungsgemäßer Rückgabe vollständig erstattet.","c","Fianza. La d es trampa por la devolución."),
   ("Bei einem Defekt während der Fahrt rufen Sie bitte unsere Service-Nummer an. Kleinere Reparaturen dürfen Sie selbst durchführen; die Kosten für Ersatzteile erstatten wir gegen Quittung.","e","Averías en ruta."),
   ("Wird das Fahrrad gestohlen, ist dies sofort bei der Polizei anzuzeigen. Für Räder, die nicht abgeschlossen waren, haftet der Mieter in voller Höhe.","f","Robo.")])),
]
B2_LESEN+=[
B2(17,
 ("Ein Jahr Auszeit nach dem Abitur",
  [("Leonie, 19","Nach dem Abitur war ich völlig ausgebrannt und wusste nicht, was ich studieren soll. Deshalb habe ich ein Jahr als Au-pair in Kanada verbracht. Die Familie war toll, aber das Heimweh in den ersten Wochen war schlimmer als erwartet. Heute weiß ich, dass ich Lehrerin werden will – das habe ich durch die Arbeit mit den Kindern gemerkt. In der Nähe von Calgary hatte ich drei Jungs zu betreuen, der Jüngste war vier und hat mir jeden Morgen neue Wörter beigebracht. Nachts habe ich am Anfang heimlich mit meiner Mutter telefoniert, trotz der acht Stunden Zeitunterschied. Nach einem Monat hat mich die Gastmutter in einen Eishockeyverein mitgenommen, von da an ging es aufwärts. Als der Älteste durch meine Hilfe endlich flüssig lesen konnte, war ich stolzer als auf mein eigenes Zeugnis."),
   ("Finn, 20","Ich habe direkt nach dem Abitur angefangen zu studieren, weil meine Eltern meinten, ein Jahr Pause sei Zeitverschwendung. Nach zwei Semestern Jura habe ich abgebrochen, weil mich das Fach überhaupt nicht interessiert. Rückblickend wäre ein Jahr zur Orientierung sinnvoller gewesen. Jetzt mache ich eine Ausbildung als Tischler und bin viel zufriedener. In den Vorlesungen habe ich Männchen in mein Heft gemalt und mich gefragt, warum alle anderen so eifrig mitschrieben. Es zu Hause zu sagen, hat mich drei schlaflose Nächte gekostet. Jetzt stehe ich um halb sieben in der Werkstatt, rieche Holz und Leim und weiß am Abend, was ich getan habe. Vor Weihnachten habe ich meiner Mutter einen kleinen Tisch gebaut. Sie hat lange mit der Hand darübergestrichen, und seitdem ist das Thema Studium erledigt."),
   ("Amelie, 22","Ich habe nach der Schule ein freiwilliges ökologisches Jahr auf einem Biohof gemacht. Morgens um fünf Kühe melken, im Regen Kartoffeln ernten – das war körperlich hart, aber ich habe so viel gelernt wie nie zuvor. Heute studiere ich Agrarwissenschaften. Ohne das Jahr hätte ich dieses Fach nie in Betracht gezogen. Eigentlich hatte ich mich nur angemeldet, weil ich nach zwölf Jahren Schule nicht schon wieder auf einem Stuhl sitzen wollte. In der ersten Woche hatte ich Blasen an beiden Händen, und eine Ziege hat meine Jacke gefressen. Der Bauer hat wenig geredet, aber wenn man ihn etwas gefragt hat, bekam man eine lange, kluge Antwort. Durch ihn habe ich verstanden, dass ein Boden lebt und dass man ihn in wenigen Jahren kaputt machen kann."),
   ("Jonathan, 21","Mein Plan war, mit dem Rucksack durch Südostasien zu reisen. Dafür habe ich nach dem Abitur ein halbes Jahr in einem Lager gearbeitet und gespart. Die Reise selbst war toll, aber manchmal hatte ich das Gefühl, nur von einem Hostel zum nächsten zu ziehen, ohne wirklich etwas über die Länder zu erfahren. Wer so etwas plant, sollte lieber länger an einem Ort bleiben. In dem Lager habe ich nachts Pakete sortiert, und immer wenn ich nicht mehr konnte, habe ich mir auf dem Handy ein Foto von einem Strand in Vietnam angesehen. Die schönsten Tage waren dann am Ende gar nicht am Strand. In einem Bergdorf in Laos war die Brücke kaputt, und ich saß eine Woche fest. Da habe ich mit den Leuten Reis gekocht und Karten gespielt, ganz ohne gemeinsame Sprache. Davon erzähle ich bis heute am liebsten.")],
  ("Wer hat in Nordamerika gelebt?","a"),
  [("Wer hat sein erstes Studium nicht beendet?","b","Dejó Derecho."),
   ("Wer hat durch die Auszeit einen Studienwunsch entdeckt, an den sie vorher nicht gedacht hatte?","c","Agronomía."),
   ("Wer hat das Geld für seine Pläne selbst verdient?","d","Trabajó en un almacén."),
   ("Wer litt anfangs unter Sehnsucht nach zu Hause?","a","Morriña las primeras semanas."),
   ("Wer folgte dem Rat seiner Eltern und bereut es?","b","Sus padres decían que era perder el tiempo."),
   ("Wer beschreibt anstrengende körperliche Arbeit?","c","Ordeñar a las cinco, cosechar bajo la lluvia."),
   ("Wer gibt anderen einen Tipp für die Gestaltung einer Reise?","d","Quedarse más tiempo en un lugar."),
   ("Wer hat durch die Erfahrung mit Kindern ihren Berufswunsch gefunden?","a","Quiere ser profesora."),
   ("Wer ist mit einem handwerklichen Beruf glücklicher?","b","Formación de carpintero.")]),
 ("Leben im Takt der Gezeiten",
  """Die Halligen im nordfriesischen Wattenmeer gehören zu den ungewöhnlichsten Orten Deutschlands. (10) ___ Bei Sturmflut stehen sie fast vollständig unter Wasser; nur die Häuser auf den künstlich aufgeschütteten Hügeln, den Warften, ragen dann noch heraus. „Landunter“ nennen die Bewohner diesen Zustand, der im Winter mehrmals vorkommt. Dann holen sie die Tiere in den Stall, schließen die Fenster und warten ab.

Auf den zehn Halligen leben insgesamt nur rund 250 Menschen. (11) ___ Die meisten arbeiten in der Landwirtschaft, im Tourismus oder im Küstenschutz. In der kleinsten Schule wird manchmal ein einziges Kind unterrichtet. Fällt es wegen einer Erkältung aus, hat auch die Lehrerin frei.

Das Leben auf der Hallig verlangt Anpassungsfähigkeit. (12) ___ Wer zum Arzt muss oder größere Einkäufe erledigen will, ist oft einen ganzen Tag unterwegs. Deshalb steht in jedem Haus eine große Gefriertruhe, und wer etwas vergessen hat, fragt eben nebenan, ob noch Mehl da ist.

Trotzdem wollen viele Halligbewohner nirgendwo anders leben. (13) ___ Im Winter, wenn keine Touristen kommen, rückt die Gemeinschaft eng zusammen. Man trifft sich zum Kartenspielen, repariert Zäune und Netze oder bereitet das Fest im Februar vor, bei dem große Feuer angezündet werden.

Der Klimawandel bedroht diese Lebensweise jedoch zunehmend. (14) ___ Deshalb werden die Warften seit einigen Jahren erhöht und verstärkt. Einige der alten Häuser wurden dafür abgerissen und auf höherem Boden neu gebaut, mit einem besonders festen Raum unter dem Dach, in den sich im Notfall alle retten können.

Ob die Halligen langfristig bewohnbar bleiben, weiß niemand genau. (15) ___ Doch die Bewohner sind entschlossen, ihre Heimat so lange wie möglich zu verteidigen. „Mein Großvater hat auch schon gehört, dass hier bald Schluss ist“, sagt ein Landwirt, dessen Familie seit neun Generationen hier lebt. Er habe trotzdem gerade einen neuen Stall gebaut.""",
  ["Mit steigendem Meeresspiegel werden Sturmfluten häufiger und heftiger.",
   "Es sind winzige Inseln ohne Deich, die nur wenig über dem Meeresspiegel liegen.",
   "Fähren fahren nur zu bestimmten Zeiten und bei schlechtem Wetter manchmal gar nicht.",
   "Auf manchen von ihnen wohnen nur eine oder zwei Familien.",
   "Sie schätzen die Ruhe, die Weite und den Zusammenhalt untereinander.",
   "Manche Forscher halten es für möglich, dass sie in hundert Jahren aufgegeben werden müssen.",
   "Im Sommer ist das Wasser in der Nordsee besonders warm.",
   "Die Halligen sind bei Touristen kaum bekannt."],
  [("b","Define qué son las Halligen antes de hablar de las mareas."),
   ("d","Pocos habitantes; algunas con una o dos familias."),
   ("c","Concreta la adaptación: los ferris."),
   ("e","Por qué se quedan; luego el invierno."),
   ("a","Cómo amenaza el clima; por eso se elevan las Warften."),
   ("f","Futuro incierto; «Doch» contrasta con la voluntad de quedarse.")]),
 ("Führen in Teilzeit",
  """Wer in Deutschland Karriere machen will, arbeitet Vollzeit – und meistens mehr. Führungspositionen in Teilzeit sind nach wie vor selten. Nur etwa jede zehnte Führungskraft arbeitet weniger als 35 Stunden pro Woche, bei Männern ist es sogar nur jeder zwanzigste. Dabei wünschen sich laut Umfragen viele Beschäftigte, ihre Arbeitszeit zu reduzieren, ohne auf Verantwortung verzichten zu müssen. Wer beim Vorstellungsgespräch danach fragt, bekommt oft ein verlegenes Lächeln zur Antwort und den Hinweis, das sei in dieser Position leider schwierig.

Ein Modell, das immer häufiger diskutiert wird, ist das sogenannte Jobsharing. Dabei teilen sich zwei Personen eine Führungsposition: Sie sind gemeinsam für ein Team verantwortlich, stimmen sich eng ab und vertreten sich gegenseitig. Bei einem großen Versicherungskonzern in München arbeiten inzwischen über 80 Führungskräfte in solchen Tandems. „Zwei Köpfe sehen mehr als einer“, sagt die Personalchefin des Unternehmens. Die Erfahrungen seien durchweg positiv: Entscheidungen würden sorgfältiger getroffen, und bei Urlaub oder Krankheit sei immer jemand ansprechbar. Zwei der Beteiligten, Carla Heim und Anton Riedl, teilen sich seit drei Jahren die Leitung einer Abteilung mit vierzehn Leuten. Sie kommt von Montag bis Mittwoch, er von Mittwoch bis Freitag. Am gemeinsamen Tag wird besprochen, was ansteht, für alles andere genügt ein Notizbuch, das auf dem Schreibtisch liegen bleibt.

Doch Jobsharing funktioniert nicht automatisch. Die Partner müssen gut zusammenpassen, ähnliche Vorstellungen von Führung haben und bereit sein, Erfolge und Misserfolge zu teilen. „Wer gern allein im Rampenlicht steht, ist für ein Tandem ungeeignet“, sagt die Karriereberaterin Dr. Ines Wolff. Zudem verursacht das Modell zusätzliche Kosten, etwa weil zwei Arbeitsplätze ausgestattet werden müssen und die Abstimmung Zeit kostet. Viele kleine und mittelständische Unternehmen schrecken davor zurück. Auch die Mitarbeiter müssen sich umstellen. Mancher versuche es anfangs wie ein Kind bei seinen Eltern, sagt Riedl: Lehne der eine einen Wunsch ab, frage man eben zwei Tage später den anderen. Das funktioniere genau ein Mal.

Hinzu kommt ein kulturelles Problem. In vielen Firmen gilt Anwesenheit noch immer als Zeichen von Engagement. Wer früher geht oder nicht jeden Tag im Büro ist, wird schnell als weniger leistungsbereit wahrgenommen. Studien zeigen, dass Teilzeitkräfte seltener befördert werden – selbst wenn ihre Leistungen gleich gut sind. Besonders betroffen sind Frauen, die nach der Geburt eines Kindes häufig in Teilzeit zurückkehren und dann auf der Karriereleiter hängen bleiben. Der Satz „Schönen Feierabend“, um vierzehn Uhr mit einem gewissen Lächeln ausgesprochen, gehört für viele von ihnen zum Alltag. Dass sie zu diesem Zeitpunkt seit sieben Uhr morgens am Platz sitzen, wird gern übersehen.

Einige Unternehmen versuchen, gegenzusteuern. Sie schreiben Führungspositionen grundsätzlich auch in Teilzeit aus oder bieten Mentoring-Programme für Teilzeitkräfte an. Auch die Politik hat das Thema entdeckt: Im öffentlichen Dienst sollen Führungsaufgaben künftig verstärkt geteilt werden können.

Ob sich die Arbeitskultur grundlegend ändert, bleibt abzuwarten. Fachleute sind sich jedoch einig, dass Unternehmen angesichts des Fachkräftemangels kaum darum herumkommen, flexiblere Modelle anzubieten. Carla Heim ist überzeugt, dass man in zwanzig Jahren über die heutige Diskussion schmunzeln werde. Als sie ihrer Tochter erklärt habe, dass früher ein einzelner Mensch alles allein entscheiden musste, habe diese nur gefragt, ob das nicht furchtbar einsam gewesen sei.""",
  [("Führungskräfte in Teilzeit …",["sind besonders unter Männern selten.","sind in Deutschland weit verbreitet.","verdienen mehr als Vollzeitkräfte."],"Uno de cada veinte hombres."),
   ("Beim Jobsharing …",["teilen sich zwei Personen die Verantwortung für ein Team.","arbeitet eine Person für zwei Teams.","wechseln sich die Führungskräfte einer Abteilung jedes Jahr nach einem Plan ab."],"Tándem con responsabilidad compartida."),
   ("Die Personalchefin des Versicherungskonzerns betont, dass …",["im Tandem bessere Entscheidungen getroffen werden.","Jobsharing Kosten spart.","das Modell nur für Frauen geeignet ist."],"Decisiones más cuidadosas."),
   ("Laut Dr. Wolff ist Jobsharing nicht geeignet für Menschen, die …",["gern allein im Mittelpunkt stehen.","wenig Erfahrung haben.","Kinder haben."],"Quien quiere el foco para sí."),
   ("Teilzeitkräfte werden seltener befördert, weil …",["Anwesenheit oft mit Einsatz gleichgesetzt wird.","sie nach Meinung der Chefs schlechtere Leistungen erbringen.","sie keine Führungsaufgaben wollen."],"Cultura de presencia."),
   ("Fachleute erwarten, dass Unternehmen flexiblere Modelle anbieten müssen, weil …",["ihnen sonst Arbeitskräfte fehlen.","die Politik es vorschreibt.","Jobsharing für sie viel billiger ist."],"Escasez de personal.")]),
 ("Influencer als Beruf",
  ["Influencer haben eine große Verantwortung gegenüber ihren Followern.",
   "Viele Influencer verdienen kaum Geld.",
   "Werbung muss klar gekennzeichnet sein.",
   "Kinder sollten nicht als Influencer arbeiten dürfen.",
   "Der Beruf ist anstrengender, als viele denken.",
   "Influencer vermitteln ein unrealistisches Bild vom Leben.",
   "Auch traditionelle Medien leben von Werbung.",
   "Influencer können positive Botschaften verbreiten."],
  ("Laura, Influencerin, Berlin","Viele denken, ich mache den ganzen Tag schöne Fotos. In Wahrheit arbeite ich sieben Tage die Woche: Videos schneiden, Kooperationen verhandeln, Kommentare beantworten. Urlaub gibt es praktisch nicht. Letzte Nacht habe ich bis halb drei an einem Film von vierzig Sekunden gesessen, weil der Ton nicht stimmte. Meine Mutter fragt trotzdem noch, wann ich etwas Richtiges mache.","e"),
  [("Martina, Mutter, Bielefeld","Meine Tochter folgt Mädchen, die immer perfekt aussehen und in Luxushotels leben. Sie glaubt, das sei normal, und ist unzufrieden mit sich selbst. Neulich wollte sie nicht mit ins Schwimmbad, weil ihre Beine angeblich falsch aussehen. Sie ist zwölf. Dass solche Bilder stundenlang bearbeitet werden, will sie mir einfach nicht glauben.","f","Imagen irreal de la vida."),
   ("Prof. Behrens, Medienrechtler, Köln","Wer Produkte zeigt, die er geschenkt bekommen hat, muss das deutlich als Werbung markieren. Sonst werden die Nutzer getäuscht. Ein kleiner grauer Hinweis, den man erst nach dem Aufklappen findet, reicht dafür nicht. Ich habe Studierende gebeten, in dreißig Beiträgen danach zu suchen. Die Hälfte haben sie übersehen.","c","Etiquetar la publicidad."),
   ("Tim, Student, Mainz","Von den Tausenden, die es versuchen, können nur sehr wenige davon leben. Die meisten bekommen höchstens mal ein kostenloses Produkt. Ich habe es selbst zwei Jahre lang mit Kochvideos versucht. Mein größter Erfolg war eine Bratpfanne, für die ich dann auch noch das Porto übernehmen musste. Gekocht wird bei mir weiterhin, aber ohne Kamera.","b","Pocos ganan dinero."),
   ("Sophie, Umweltaktivistin, Hamburg","Über meinen Kanal habe ich Zehntausende junge Menschen dazu gebracht, sich mit Klimaschutz zu beschäftigen. Das hätte keine Zeitung geschafft. Nach einem Video über unser Moor standen am Samstag vierzig Jugendliche mit Gummistiefeln da und wollten helfen. Einige von ihnen sind bis heute dabei und bringen ihre Freunde mit.","h","Mensajes positivos."),
   ("Ralf, Kinderschützer, Frankfurt","Es gibt Familien, die mit Videos ihrer Kleinkinder Geld verdienen. Diese Kinder können nicht selbst entscheiden, ob sie das wollen. In einem Film weint ein Dreijähriger, weil er müde ist, und im Hintergrund hört man: „Noch einmal, bitte lächeln.“ In zwanzig Jahren findet er das alles immer noch im Netz.","d","Niños influencers no."),
   ("Jens, Journalist, Stuttgart","Man wirft Influencern vor, käuflich zu sein. Aber auch Zeitungen und Fernsehsender finanzieren sich zum großen Teil über Anzeigen. Das ist nichts Neues. In meiner ersten Redaktion wurde ein kritischer Bericht über ein Möbelhaus plötzlich sehr klein gedruckt. Auf der nächsten Seite stand, groß und bunt, was das Haus gerade im Angebot hatte.","g","Los medios tradicionales también. La a es la que sobra.")]),
 ("die Benutzungsordnung eines Grillplatzes",
  ["Reservierung","Gebühren","Feuerstellen","Lautstärke","Müll","Hunde","Parken","Haftung"],
  "Benutzungsordnung · Grillplatz am Waldsee",
  ("Der Grillplatz kann für private Feiern beim Ordnungsamt reserviert werden. Ohne Reservierung steht er allen Bürgern frei zur Verfügung.","a"),
  [("Feuer darf ausschließlich in den dafür vorgesehenen gemauerten Grillstellen entzündet werden. Bei erhöhter Waldbrandgefahr ist das Grillen ganz untersagt.","c","Fogones."),
   ("Abfälle sind vollständig mitzunehmen. Für Asche stehen Metallbehälter bereit. Die Reinigungskosten bei Verstößen werden dem Verursacher in Rechnung gestellt.","e","Basura. La b es trampa por los costes."),
   ("Fahrzeuge sind auf dem ausgewiesenen Wanderparkplatz abzustellen. Die Zufahrt zum Grillplatz ist nur zum Be- und Entladen gestattet.","g","Aparcamiento.")])),
]
B2_LESEN+=[
B2(18,
 ("Nachbarschaft heute",
  [("Brigitte, 69","Ich wohne seit vierzig Jahren im selben Haus. Früher kannte jeder jeden, man hat sich gegenseitig Zucker geliehen und auf die Kinder aufgepasst. Heute ziehen die Leute ständig ein und aus, und viele grüßen nicht einmal im Treppenhaus. Ich habe deshalb ein Hoffest organisiert. Gekommen ist nur die Hälfte, aber immerhin weiß ich jetzt, wie meine Nachbarn heißen. Herr Schuster aus dem dritten Stock hat Akkordeon gespielt, und die Studentin von gegenüber hat einen Salat mitgebracht, von dem ich mir gleich das Rezept geben ließ. Dabei wohnt sie schon seit zwei Jahren hier, und ich hatte sie immer nur von hinten gesehen. An den Briefkästen stehen inzwischen bei jeder zweiten Wohnung zwei oder drei Nachnamen, da kommt man gar nicht mehr mit. Nächsten Sommer probiere ich es noch einmal, dann mit mehr Stühlen und früherer Einladung."),
   ("Deniz, 34","Über eine Nachbarschafts-App habe ich schon so manches Werkzeug geliehen und meine alte Kommode verschenkt. Praktisch ist das auf jeden Fall. Persönlich kenne ich aber kaum jemanden, mit dem ich über die App Kontakt hatte. Es bleibt eher ein Tauschgeschäft als echte Nachbarschaft. Die Kommode hat ein junger Mann abgeholt, der vielleicht dreihundert Meter weiter wohnt. Er hat Danke gesagt, ich habe Bitte gesagt, und wahrscheinlich sehen wir uns nie wieder. Einmal habe ich in der Bäckerei jemanden erkannt, von dem ich eine Bohrmaschine hatte, aber wir haben beide nur kurz genickt. Vielleicht liegt es auch an mir, ich bin beruflich viel unterwegs. Als ich neulich einen Ersatzschlüssel hinterlegen wollte, wusste ich jedenfalls nicht, bei wem."),
   ("Frank, 47","Mit meinem Nachbarn liege ich seit drei Jahren im Streit. Es ging um eine Hecke, die angeblich zu hoch war. Inzwischen reden wir nur noch über unsere Anwälte miteinander. Rückblickend war das alles ziemlich lächerlich, und es hat viel Geld gekostet. Ich würde jedem raten, so etwas lieber bei einem Bier zu klären, bevor es eskaliert. Angefangen hat es mit einem Zettel im Briefkasten, in dem von einer Frist die Rede war. Statt hinüberzugehen, habe ich ebenfalls einen Brief geschrieben, und zwar einen ziemlich unfreundlichen. Früher haben unsere Söhne zusammen im Garten gezeltet, heute wechseln wir die Straßenseite. Die Pflanze selbst ist übrigens letzten Winter erfroren, es gibt also gar nichts mehr, worüber man streiten könnte. Der nächste Termin ist trotzdem im März. Das muss man sich einmal vorstellen."),
   ("Yuki, 28","Ich bin vor einem Jahr aus Japan nach Hamburg gezogen und kannte niemanden. Meine Nachbarin, eine ältere Dame, hat mich gleich in der ersten Woche zum Kaffee eingeladen und mir erklärt, wie die Mülltrennung funktioniert. Inzwischen kaufe ich für sie ein, wenn sie krank ist. Für mich ist sie fast wie eine Großmutter geworden. Ihre Wohnung riecht nach Apfelkuchen, und an der Wand hängen Fotos aus den fünfziger Jahren. Wenn ich ein Wort nicht verstehe, malt sie es mir auf die Rückseite der Fernsehzeitung. Ich habe ihr dafür beigebracht, wie man Sushi rollt. Sie fand es sehr lustig, den Fisch hat sie allerdings lieber gebraten. Meine Mutter in Osaka war am Anfang besorgt, weil ich so weit weg bin. Seit die beiden einmal über Video miteinander gelacht haben, schläft sie besser.")],
  ("Wer ist aus dem Ausland zugezogen?","d"),
  [("Wer hat eine Veranstaltung für die Hausbewohner organisiert?","a","Una fiesta en el patio."),
   ("Wer hat einen Konflikt mit dem Nachbarn vor Gericht gebracht?","c","Solo hablan por sus abogados."),
   ("Wer nutzt ein digitales Angebot, um Dinge auszutauschen?","b","App de vecinos."),
   ("Wer hilft einer älteren Person im Alltag?","d","Le hace la compra."),
   ("Wer bedauert, dass die Nachbarschaft anonymer geworden ist?","a","Ya nadie saluda."),
   ("Wer bereut sein früheres Verhalten?","c","Fue ridículo y caro."),
   ("Wer hat beim Einleben Unterstützung bekommen?","d","La vecina le explicó el reciclaje."),
   ("Wer findet, dass bestimmte Kontakte oberflächlich bleiben?","b","Más trueque que vecindad."),
   ("Wer war mit der Resonanz nur teilweise zufrieden?","a","Solo vino la mitad.")]),
 ("Wandern als Trend",
  """Lange Zeit galt Wandern als Hobby für Rentner mit Kniebundhosen. (10) ___ Nach Angaben des Deutschen Wanderverbands wandern heute mehr als 40 Millionen Deutsche zumindest gelegentlich. Wer heute an einem Sonntag im Oktober unterwegs ist, begegnet Familien mit Tragetuch, Studentengruppen und Paaren, die unterwegs per Kopfhörer Podcasts hören.

Besonders auffällig ist, dass immer mehr junge Menschen die Wanderschuhe schnüren. (11) ___ Für viele ist eine Tour am Wochenende ein bewusster Ausgleich zum Alltag vor dem Bildschirm. Ausrüster haben sich darauf eingestellt und verkaufen Jacken in leuchtenden Farben, die man genauso gut im Café tragen kann.

Davon profitieren vor allem die Mittelgebirge. (12) ___ Hotels und Gasthöfe in diesen Regionen verzeichnen steigende Übernachtungszahlen. Mancher Wirt, der schon ans Aufhören gedacht hatte, stellt wieder Personal ein und schreibt vegane Knödel auf die Karte.

Doch der Boom bringt auch Probleme mit sich. (13) ___ An schönen Wochenenden sind die Parkplätze in der Sächsischen Schweiz oder im Harz oft schon morgens um neun belegt. Anwohner beschweren sich über zugeparkte Einfahrten, und auf schmalen Pfaden muss man warten, bis alle vor einem ihr Bild gemacht haben.

Naturschützer warnen außerdem vor Schäden. (14) ___ Seltene Pflanzen werden zertrampelt, und Tiere werden in ihren Ruhezonen gestört. Oft geschieht das aus reiner Unkenntnis. Eine Rangerin im Harz erzählt, die meisten seien sofort einsichtig, wenn man ihnen freundlich erkläre, wer da gerade im Gras brütet.

Einige Regionen versuchen deshalb, die Besucherströme zu lenken. (15) ___ Andere setzen auf Busse, die Wanderer von den Bahnhöfen direkt zu den Startpunkten bringen. Auch der Zeitpunkt macht einen Unterschied: Wer an einem Mittwoch im November losgeht, hat den Wald oft für sich allein. Man braucht nur eine Thermoskanne und etwas Freude an schlechtem Wetter.""",
  ["Wer die ausgeschilderten Wege verlässt, richtet oft unbemerkt großen Schaden an.",
   "Doch dieses Bild hat sich gründlich gewandelt.",
   "Beliebte Ziele sind zeitweise völlig überlaufen.",
   "Sie informieren in Apps über weniger bekannte Routen.",
   "In sozialen Netzwerken teilen sie Fotos von Gipfeln und Waldwegen.",
   "Gebiete wie der Schwarzwald, die Eifel oder das Erzgebirge erleben einen regelrechten Ansturm.",
   "Wandern ist eine der teuersten Sportarten.",
   "Die meisten Wanderer sind über 70 Jahre alt."],
  [("b","Contraste con la imagen de jubilados."),
   ("e","Jóvenes en redes; luego la tarea como compensación."),
   ("f","Concreta qué montañas medias se benefician."),
   ("c","Saturación; luego los aparcamientos llenos."),
   ("a","Daños fuera de los caminos señalizados."),
   ("d","«Sie» = las regiones; rutas alternativas en apps.")]),
 ("Das Geschäft mit der Nachhilfe",
  """Mathe, Englisch, Deutsch: Fast jeder zweite Schüler in Deutschland hat im Laufe seiner Schulzeit Nachhilfe erhalten. Der Markt ist in den vergangenen Jahren stark gewachsen; Schätzungen zufolge geben Eltern jedes Jahr mehr als eine Milliarde Euro dafür aus. Neben klassischen Nachhilfeinstituten und Studierenden, die privat Unterricht geben, drängen zunehmend Online-Plattformen auf den Markt. An den Laternen rund um die Schulhöfe hängen Zettel zum Abreißen, und im Januar, kurz vor den Zeugnissen, klingelt in den Instituten ununterbrochen das Telefon.

Bildungsforscher sehen die Entwicklung kritisch. „Nachhilfe ist ein Symptom dafür, dass Schule ihre Aufgabe nicht vollständig erfüllt“, sagt Prof. Klaus Hartmann vom Institut für Bildungsforschung in Dortmund. Wenn so viele Kinder zusätzliche Unterstützung brauchten, liege das nicht nur an ihnen, sondern auch an zu großen Klassen, Unterrichtsausfall und zu wenig individueller Förderung. Ein Lehrer, der dreißig Jugendliche vor sich habe, könne nun einmal nicht bei jedem herausfinden, an welcher Stelle er den Faden verloren habe. In einem Gespräch zu zweit dauere das manchmal nur fünf Minuten.

Besonders problematisch sei die soziale Schieflage. Familien mit höherem Einkommen können sich regelmäßige Nachhilfe leisten, ärmere Familien oft nicht. Eine Stunde bei einem Institut kostet zwischen 20 und 40 Euro. Studien zeigen, dass Kinder aus wohlhabenden Familien deutlich häufiger Nachhilfe bekommen – und zwar nicht nur, wenn sie Schwierigkeiten haben, sondern auch, um von einer Zwei auf eine Eins zu kommen. Auf diese Weise würden bestehende Unterschiede noch verstärkt.

Der Staat versucht gegenzusteuern. Familien, die Sozialleistungen beziehen, können über das sogenannte Bildungspaket einen Zuschuss für Nachhilfe beantragen. Allerdings wird das Angebot kaum genutzt. Viele Eltern wissen nichts davon, andere scheitern an der komplizierten Antragstellung. Zudem muss die Schule bestätigen, dass die Versetzung gefährdet ist – wer nur besser werden will, geht leer aus. Eine Mutter aus Bochum berichtet, sie habe drei Formulare ausgefüllt, zwei Termine wahrgenommen und auf eine Unterschrift gewartet. Als die Zusage kam, war das Schuljahr fast vorbei.

Einige Schulen haben eigene Lösungen gefunden. An einem Gymnasium in Essen geben Oberstufenschüler jüngeren Mitschülern kostenlos Nachhilfe und bekommen dafür eine Bescheinigung, die bei Bewerbungen hilfreich ist. Andere Schulen bieten nachmittags betreute Lernzeiten an, in denen Lehrkräfte Fragen beantworten. Die sechzehnjährige Defne erklärt dort zweimal pro Woche einem Fünftklässler die Bruchrechnung, am liebsten mit Pizza. Sie habe das Thema damals selbst nicht verstanden, sagt sie, und wisse deshalb genau, wo es hake. Seit sie es anderen beibringe, seien auch ihre eigenen Noten besser geworden.

Ist Nachhilfe also überflüssig? Nicht unbedingt, meint Hartmann. Bei vorübergehenden Lücken, etwa nach einer längeren Krankheit, könne sie sehr sinnvoll sein. Problematisch werde es, wenn Kinder über Jahre hinweg nur mit Nachhilfe in der Schule mithalten können. Dann sollte man gemeinsam mit den Lehrkräften überlegen, ob die Schulform die richtige ist. Manchmal helfe übrigens schon etwas viel Einfacheres. Er habe Eltern erlebt, die jeden Abend zwei Stunden lang mit ihrem Kind Vokabeln übten, bis beide weinten. Er habe ihnen geraten, stattdessen einen Monat lang gemeinsam zu kochen und früh schlafen zu gehen. Geschadet habe es den Noten jedenfalls nicht.""",
  [("Der Nachhilfemarkt …",["ist in den letzten Jahren deutlich größer geworden.","wird inzwischen vor allem von großen Online-Anbietern bestimmt.","ist für Eltern günstiger geworden."],"Fuerte crecimiento."),
   ("Prof. Hartmann sieht eine Ursache für den Nachhilfebedarf in …",["Mängeln des Schulsystems.","der Faulheit vieler Schüler.","dem Druck der Eltern."],"Clases grandes, horas perdidas."),
   ("Kinder aus wohlhabenden Familien …",["bekommen Nachhilfe auch, um noch bessere Noten zu erreichen.","brauchen seltener Nachhilfe.","bekommen nur bei großen Problemen Nachhilfe."],"De un notable a un sobresaliente."),
   ("Der Zuschuss aus dem Bildungspaket …",["wird nur gezahlt, wenn ein Kind sitzenzubleiben droht.","wird von den meisten Familien mit kleinem Einkommen auch genutzt.","ist für alle Familien erhältlich."],"Solo si peligra la promoción."),
   ("An dem Gymnasium in Essen …",["unterrichten ältere Schüler jüngere ohne Bezahlung.","bezahlt die Schule Studierende, die Nachhilfe geben.","gibt es keine Nachhilfe."],"A cambio de un certificado."),
   ("Hartmann hält Nachhilfe für sinnvoll, wenn …",["ein Kind vorübergehend Lernstoff verpasst hat.","ein Kind seit Jahren schlechte Noten hat.","die Eltern es sich leisten können."],"Lagunas temporales.")]),
 ("Bedingungsloses Grundeinkommen",
  ["Niemand würde mehr arbeiten wollen.",
   "Menschen hätten mehr Zeit für Familie und Ehrenamt.",
   "Das Grundeinkommen ist nicht finanzierbar.",
   "Es würde die Bürokratie stark vereinfachen.",
   "Unangenehme Arbeiten würden besser bezahlt werden.",
   "Die Angst vor Armut würde verschwinden.",
   "Es fördert Kreativität und Unternehmergeist.",
   "Erst sollten weitere Studien abgewartet werden."],
  ("Frank, Unternehmer, Hannover","Wenn jeder 1.200 Euro im Monat bekommt, ohne etwas dafür zu tun, wer arbeitet dann noch im Schichtdienst oder auf dem Bau? Ich glaube nicht an das Gute im Menschen, wenn es ums Geld geht. Mein Neffe hat im Lotto keine zehntausend Euro gewonnen und ist am nächsten Montag gleich zu Hause geblieben. Ich suche seit einem halben Jahr Leute für die Frühschicht, und das ohne Grundeinkommen.","a"),
  [("Ingrid, Pflegerin, Kassel","Ich würde weiterarbeiten, aber vielleicht weniger. Dann hätte ich endlich Zeit für meine kranke Mutter und für die Freiwillige Feuerwehr. Zurzeit besuche ich sie abends nach dem Dienst, da schläft sie meistens schon. Und bei der Übung am Donnerstag fehle ich so oft, dass sie mir einen Kalender geschenkt haben.","b","Más tiempo para familia y voluntariado."),
   ("Prof. Weber, Ökonom, Köln","Ein Grundeinkommen für alle würde jährlich rund eine Billion Euro kosten. Das ist mehr als der gesamte Bundeshaushalt. Ich sehe nicht, woher das Geld kommen soll. Selbst wenn man andere Leistungen dafür streicht, bleibt eine gewaltige Lücke. Meine Studierenden rechnen das jedes Jahr mit viel gutem Willen nach und kommen jedes Mal zum selben Ergebnis.","c","No es financiable."),
   ("Mira, Sachbearbeiterin, Jobcenter Leipzig","Ein Großteil meiner Arbeit besteht darin, Anträge zu prüfen und Nachweise zu verlangen. Mit einem Grundeinkommen könnte man sich diesen Aufwand sparen. Neulich habe ich einen Brief über einen Betrag von 2,40 Euro verschickt, mit vier Seiten Anlage. Allein das Porto und meine Arbeitszeit haben ein Vielfaches davon gekostet.","d","Simplificaría la burocracia."),
   ("Hans, Müllwerker, Dortmund","Wenn niemand mehr gezwungen ist, jeden Job anzunehmen, müssen die Arbeitgeber für harte Arbeit endlich anständig zahlen. Um vier Uhr aufstehen, bei jedem Wetter hinten auf dem Wagen stehen, das macht keiner aus Spaß. Alle loben uns, wenn wir streiken und der Müll liegen bleibt. Danach ist es schnell vergessen.","e","Trabajos duros mejor pagados."),
   ("Lisa, Designerin, Berlin","Mit einer finanziellen Grundsicherung hätte ich mich viel früher getraut, mein eigenes Studio zu gründen. Viele gute Ideen scheitern an der Existenzangst. So habe ich sechs Jahre lang in einer Agentur Joghurtbecher gestaltet und nachts heimlich an eigenen Möbeln gezeichnet. Mein bekanntester Stuhl ist übrigens in genau dieser Zeit entstanden, auf einer Serviette.","g","Fomenta la creatividad y el emprendimiento."),
   ("Dr. Novak, Sozialforscher, Mannheim","Die bisherigen Pilotprojekte waren zu klein und zu kurz. Bevor man eine so weitreichende Entscheidung trifft, braucht man belastbare Ergebnisse. Hundert Teilnehmer, die wissen, dass nach zwei Jahren alles vorbei ist, verhalten sich anders als eine ganze Bevölkerung. Ich bin weder dafür noch dagegen, ich weiß es schlicht noch nicht.","h","Esperar más estudios. La f es la que sobra.")]),
 ("die Teilnahmebedingungen eines Stadtlaufs",
  ["Anmeldung","Startgebühr","Startnummer","Strecke","Verpflegung","Zeitmessung","Haftungsausschluss","Absage der Veranstaltung"],
  "Ausschreibung · 10. Stadtlauf Rheinufer",
  ("Die Anmeldung erfolgt ausschließlich online bis zum 15. Mai. Nachmeldungen am Veranstaltungstag sind nicht möglich.","a"),
  [("Die Startunterlagen können am Vortag von 14 bis 18 Uhr im Rathaus abgeholt werden. Die Nummer ist gut sichtbar auf der Vorderseite des Oberkörpers zu tragen.","c","Dorsal."),
   ("Nach fünf Kilometern und im Ziel stehen Wasser, Tee und Bananen bereit. Bitte werfen Sie Becher nur in die dafür vorgesehenen Behälter.","e","Avituallamiento."),
   ("Muss der Lauf aufgrund von Unwetter oder behördlicher Anordnung abgesagt werden, wird die Startgebühr nicht erstattet. Ein Ersatztermin wird nach Möglichkeit angeboten.","h","Cancelación. La b es trampa por la cuota.")])),
]
B2_LESEN+=[
B2(19,
 ("Ernährung und Gesundheit",
  [("Andrea, 45","Vor zwei Jahren hat mein Arzt festgestellt, dass mein Blutzucker zu hoch ist. Seitdem habe ich meine Ernährung komplett umgestellt: kein Weißbrot mehr, kaum Zucker, viel Gemüse. Am Anfang war das hart, vor allem weil meine Familie weiter Nudeln und Kuchen gegessen hat. Inzwischen sind meine Werte wieder normal, und ich habe zwölf Kilo abgenommen. In den ersten Wochen habe ich abends mit meinem Teller Brokkoli am Tisch gesessen, während neben mir jemand Schokoladenpudding löffelte. Einmal bin ich aufgestanden und um den Block gelaufen, sonst hätte ich ihm den Becher aus der Hand genommen. Heute gehe ich jeden Tag eine halbe Stunde spazieren, mein Hund freut sich darüber am meisten. Beim letzten Termin hat der Arzt zweimal auf das Blatt geschaut und mir dann die Hand geschüttelt."),
   ("Philipp, 31","Ich habe sämtliche Diäten ausprobiert: Low Carb, Intervallfasten, nur Shakes. Kurzfristig habe ich immer abgenommen, aber spätestens nach einem halben Jahr war alles wieder drauf. Mittlerweile halte ich nichts mehr von strengen Regeln. Ich versuche einfach, bewusster zu essen und mich mehr zu bewegen – das ist weniger spektakulär, aber nachhaltiger. Am schlimmsten waren die Shakes, die nach nasser Pappe schmeckten und nach denen ich nachts vom Essen geträumt habe. Danach kam jedes Mal eine Phase, in der ich mir alles gegönnt habe, was ich mir vorher verboten hatte. Heute nehme ich im Büro die Treppe, fahre mit dem Rad zur Arbeit und koche am Sonntag für zwei Tage vor. Wenn es bei meiner Oma Torte gibt, esse ich ein Stück und genieße es, statt danach ein schlechtes Gewissen zu haben."),
   ("Dr. Hoffmann, 58","Als Ernährungsmedizinerin erlebe ich täglich, wie verunsichert die Menschen sind. Jede Woche liest man von einem neuen Superfood oder einer neuen Gefahr. Dabei sind die Grundregeln seit Jahrzehnten bekannt und erstaunlich einfach. Was mich ärgert: Die Lebensmittelindustrie macht es den Verbrauchern mit irreführenden Etiketten unnötig schwer. Letzte Woche saß ein junger Mann bei mir, der sich seit Monaten nur von Beeren und Körnern aus Übersee ernährte, weil er im Netz davon gelesen hatte. Er war ständig müde, und ein Bild von einem normalen Mittagessen machte ihm Angst. Ich habe ihn gefragt, was seine Großmutter gekocht hat. Viel Gemüse, sagte er, Kartoffeln, ab und zu Fisch. Damit waren wir im Grunde schon fertig. Leider lässt sich mit solchen Ratschlägen nichts verkaufen."),
   ("Kai, 24","Ich bin Leistungssportler und achte sehr genau auf meine Ernährung. Ich wiege mein Essen ab und zähle Kalorien. Meine Freundin findet das übertrieben, und manchmal gebe ich ihr recht: Wenn wir essen gehen, kann ich das kaum genießen. Nach meiner Karriere möchte ich wieder entspannter mit dem Thema umgehen. Ich rudere im Leichtgewicht, da entscheidet manchmal ein halbes Kilo darüber, ob ich starten darf. In der Woche vor einem Rennen träume ich von Pommes. Zu Familienfeiern bringe ich mein Essen in einer Dose mit, meine Tante ist deswegen schon beleidigt gewesen. Andererseits stehe ich morgens um fünf auf dem Wasser, wenn die Sonne aufgeht, und weiß, dass ich etwas mache, was nur wenige können. Drei Jahre möchte ich noch, dann ist Schluss.")],
  ("Wer berät beruflich Menschen zum Thema Ernährung?","c"),
  [("Wer hat aus gesundheitlichen Gründen die Ernährung geändert?","a","Azúcar alto en sangre."),
   ("Wer hat mit kurzfristigen Diäten schlechte Erfahrungen gemacht?","b","Efecto rebote."),
   ("Wer kritisiert die Kennzeichnung von Lebensmitteln?","c","Etiquetas engañosas."),
   ("Wer hat Schwierigkeiten, das Essen im Restaurant zu genießen?","d","Cuenta calorías."),
   ("Wer musste sich zu Beginn gegen Versuchungen in der eigenen Familie behaupten?","a","Su familia seguía comiendo pasta y pasteles."),
   ("Wer findet, dass die Menschen durch widersprüchliche Informationen verwirrt werden?","c","Cada semana un nuevo superalimento."),
   ("Wer gibt zu, dass Kritik an seinem Verhalten teilweise berechtigt ist?","d","A veces le da la razón a su novia."),
   ("Wer setzt heute auf kleine, dauerhafte Veränderungen?","b","Comer más consciente y moverse."),
   ("Wer hat messbare Erfolge erzielt?","a","Valores normales y doce kilos menos.")]),
 ("Ein Museum für alle",
  """Museen gelten vielen als Orte für Bildungsbürger. (10) ___ Laut einer Studie besucht fast die Hälfte der Deutschen nie ein Museum. Viele erinnern sich nur an einen Schulausflug, bei dem man nichts anfassen und nicht laut sprechen durfte.

Das will das Stadtmuseum in Dresden ändern. (11) ___ Seitdem ist die Zahl der Besucher um ein Drittel gestiegen. An manchen Wochenenden stehen jetzt Kinderwagen vor dem Eingang, und in der Halle hört man es lachen. Das Aufsichtspersonal musste sich daran erst gewöhnen.

Ein wichtiger Baustein ist die Sprache. (12) ___ Zusätzlich gibt es Audioguides in zwölf Sprachen und in Gebärdensprache. Davon haben nicht nur Menschen etwas, die gerade erst Deutsch lernen. Auch viele andere lesen lieber fünf klare Sätze als eine ganze Tafel voller Fremdwörter.

Auch inhaltlich hat sich das Museum geöffnet. (13) ___ So erzählen in einer Ausstellung über die Stadtgeschichte auch Zugewanderte von ihrem Leben in Dresden. Neben alten Stadtplänen und Uniformen steht nun auch der Kochtopf, mit dem eine Familie in den Achtzigerjahren aus Vietnam angekommen ist.

Nicht alle sind von dem neuen Kurs begeistert. (14) ___ Sie befürchten, dass die wissenschaftliche Qualität unter der Vereinfachung leidet. Einer von ihnen schrieb in einer Lokalzeitung, man dürfe Besuchern durchaus etwas zumuten. Wer alles vorgekaut bekomme, habe am Ende nichts gelernt.

Die Museumsleitung hält dagegen. (15) ___ Ein Museum, das niemand besuche, erfülle seinen Zweck nicht. Im Übrigen habe niemand die ausführlichen Kataloge abgeschafft. Wer mehr wissen wolle, könne sie nach wie vor im Lesesaal nachschlagen. Der ist seit der Öffnung ebenfalls voller geworden.""",
  ["Seit zwei Jahren ist der Eintritt dort frei, und sonntags gibt es Führungen für Familien.",
   "Alle Ausstellungstexte werden inzwischen auch in einfacher Sprache angeboten.",
   "Manche Historiker sehen die Entwicklung kritisch.",
   "Menschen mit geringem Einkommen oder ohne Abitur fühlen sich dort oft fehl am Platz.",
   "Bei der Planung neuer Ausstellungen werden Bürgerinnen und Bürger beteiligt.",
   "Man müsse die Menschen dort abholen, wo sie stehen, betont die Direktorin.",
   "Der Eintritt in die meisten Museen ist sehr teuer.",
   "Das Museum wurde im 19. Jahrhundert gegründet."],
  [("d","Quién se siente fuera; luego la cifra."),
   ("a","Medidas concretas del museo; «Seitdem» las retoma."),
   ("b","Lenguaje sencillo; «Zusätzlich» añade audioguías."),
   ("e","Participación ciudadana; «So» da el ejemplo."),
   ("c","«Sie» = los historiadores críticos."),
   ("f","Argumento de la dirección; luego la conclusión.")]),
 ("Sharing Economy auf dem Prüfstand",
  """Teilen statt besitzen – so lautete vor einigen Jahren das Versprechen der sogenannten Sharing Economy. Über Internetplattformen sollten Privatleute ihre Wohnungen, Autos oder Werkzeuge anderen zur Verfügung stellen können. Das klang nach einer nachhaltigeren, gemeinschaftlicheren Form des Wirtschaftens. Doch die Bilanz fällt heute gemischt aus. Warum sollte in jedem Haushalt eine Bohrmaschine liegen, so lautete ein beliebtes Beispiel, wenn sie in ihrem ganzen Leben nur wenige Minuten lang benutzt wird?

Am deutlichsten zeigt sich das bei der Vermietung von Ferienwohnungen. Was als Möglichkeit begann, das eigene Gästezimmer gelegentlich an Reisende zu vermieten, hat sich in vielen Städten zu einem professionellen Geschäft entwickelt. Investoren kaufen ganze Häuser und vermieten die Wohnungen ausschließlich an Touristen, weil sich damit deutlich mehr verdienen lässt als mit regulären Mietverträgen. In beliebten Vierteln von Berlin, München oder Barcelona fehlen dadurch Wohnungen für Einheimische. Viele Städte haben die Kurzzeitvermietung inzwischen stark eingeschränkt. In einem Haus in Barcelona blieb am Ende eine einzige alte Dame übrig. Ihre Nachbarn wechselten alle drei Tage, zogen nachts Rollkoffer über die Fliesen und fragten sie nach dem Passwort für das WLAN.

Auch beim Carsharing ist das Bild nicht eindeutig. Stationsgebundene Angebote, bei denen die Autos an festen Plätzen stehen, ersetzen nachweislich private Fahrzeuge: Ein geteiltes Auto ersetzt laut Studien bis zu zwanzig private Pkw. Bei sogenannten Free-Floating-Angeboten, bei denen man die Wagen überall im Stadtgebiet abstellen kann, ist der Effekt dagegen geringer. Sie werden häufig für kurze Strecken genutzt, die man sonst mit Bus, Bahn oder Fahrrad zurückgelegt hätte. Wer hingegen sein eigenes Auto verkauft hat und nun jeden Mittwoch einen Wagen vom Parkplatz um die Ecke holt, überlegt sich genau, welche Wege er damit zurücklegt. Meist erledigt er dann drei auf einmal.

Kritiker bemängeln zudem die Arbeitsbedingungen. Viele Plattformen sehen sich nicht als Arbeitgeber, sondern nur als Vermittler. Die Menschen, die über sie Fahrten, Lieferungen oder Reinigungsdienste anbieten, sind meist als Selbstständige tätig – ohne Kündigungsschutz, Urlaubsanspruch oder Absicherung im Krankheitsfall. Gewerkschaften fordern deshalb, dass die Plattformen stärker in die Pflicht genommen werden. Die Europäische Union hat inzwischen eine Richtlinie verabschiedet, die in bestimmten Fällen eine Anstellung vorschreibt. Der Fahrer Milan Petrov etwa liefert abends Essen aus. Als er sich im Winter bei einem Sturz den Arm brach, habe die App ihm lediglich gute Besserung gewünscht und den Auftrag an jemand anderen vergeben.

Dennoch gibt es auch Erfolgsgeschichten. Nachbarschaftsplattformen, auf denen Menschen Bohrmaschinen, Leitern oder Kinderwagen verleihen, funktionieren oft ohne kommerzielle Interessen. Bibliotheken der Dinge, in denen man Alltagsgegenstände ausleihen kann, entstehen in immer mehr Städten. Hier zeigt sich, was die Sharing Economy ursprünglich sein wollte. In einer solchen Einrichtung in Hannover stehen Zelte neben Waffeleisen und einer Diskokugel, die an jedem Wochenende unterwegs ist. Betreut wird das Ganze von Rentnern, die auch gleich erklären, wie etwas funktioniert, und bei einer verspäteten Rückgabe streng über ihre Brille schauen.

Fachleute plädieren daher dafür, genauer hinzuschauen. Nicht alles, was unter dem Etikett „Teilen“ angeboten wird, sei auch tatsächlich nachhaltig oder sozial. Entscheidend sei, wer davon profitiert – die Gemeinschaft oder einige wenige Investoren. Die Diskokugel jedenfalls hat noch niemandem geschadet. Sie hat nach Auskunft der Ausleihe bisher 214 Partys erlebt, gehört keinem und damit gewissermaßen allen.""",
  [("Die Sharing Economy versprach ursprünglich, …",["Ressourcen gemeinsam zu nutzen und so nachhaltiger zu wirtschaften.","Investoren hohe Gewinne zu ermöglichen.","Wohnungen für Einheimische zu schaffen."],"Más sostenible y comunitaria."),
   ("In vielen Großstädten …",["werden Wohnungen dem regulären Mietmarkt entzogen.","gibt es zu wenige Touristen.","ist die Kurzzeitvermietung verboten."],"Faltan pisos para residentes; está restringida, no prohibida."),
   ("Stationsgebundenes Carsharing …",["kann viele private Autos ersetzen.","wird vor allem für kurze Strecken genutzt.","ist weniger umweltfreundlich als Free-Floating."],"Hasta veinte coches privados."),
   ("Free-Floating-Angebote …",["ersetzen oft Fahrten mit umweltfreundlicheren Verkehrsmitteln.","werden aus Kostengründen fast nur noch am Stadtrand angeboten.","sind besonders günstig."],"Sustituyen trayectos en bus, tren o bici."),
   ("Gewerkschaften kritisieren, dass …",["Beschäftigte der Plattformen kaum sozial abgesichert sind.","die Plattformen zu viele Menschen anstellen.","die EU keine Regeln erlassen hat."],"Autónomos sin protección."),
   ("Nachbarschaftsplattformen werden als Beispiel genannt für …",["die ursprüngliche Idee des Teilens.","besonders profitable Geschäftsmodelle.","das Scheitern der Sharing Economy."],"Lo que quería ser al principio.")]),
 ("Smartphones für Grundschulkinder",
  ["Kinder brauchen ein Handy für ihre Sicherheit.",
   "Kinder ohne Smartphone werden ausgegrenzt.",
   "Ein einfaches Handy ohne Internet reicht völlig aus.",
   "Die Gefahren im Internet werden unterschätzt.",
   "Eltern sollten gemeinsame Absprachen treffen.",
   "Smartphones beeinträchtigen die Entwicklung.",
   "Kinder lernen den Umgang mit Technik am besten früh.",
   "Die Schule sollte über Risiken aufklären."],
  ("Jens, Vater, Bremen","Unser Sohn fährt allein mit dem Bus zum Fußballtraining. Ich bin einfach ruhiger, wenn er mich im Notfall anrufen kann. Einmal ist er in die falsche Linie gestiegen und am anderen Ende der Stadt gelandet. Eine nette Frau hat ihm damals ihr Telefon geliehen, aber darauf möchte ich mich nicht verlassen.","a"),
  [("Tanja, Mutter, Dresden","In der dritten Klasse meiner Tochter haben schon fast alle ein Smartphone. Wer keins hat, ist bei Verabredungen außen vor. Letztes Wochenende haben sich sechs Mädchen am See getroffen, und meine saß allein im Garten. Böse gemeint war das nicht, es hatte einfach keine daran gedacht, bei uns anzurufen.","b","Exclusión sin smartphone."),
   ("Dr. Martens, Kinderpsychiater, Ulm","Studien zeigen, dass intensive Bildschirmnutzung bei kleinen Kindern mit Sprachverzögerungen und Schlafproblemen zusammenhängt. Ein Vierjähriger lernt Wörter, indem jemand mit ihm redet, ihm antwortet und auch einmal lacht. Ein Film antwortet nicht. In meiner Praxis sehe ich inzwischen fast jede Woche solche Kinder.","f","Perjudica el desarrollo."),
   ("Silvia, Mutter, Augsburg","Mein Sohn hat ein altes Tastenhandy. Er kann telefonieren und SMS schreiben – mehr braucht ein Neunjähriger nicht. Gekostet hat es fünfzehn Euro auf dem Flohmarkt, und der Akku hält eine Woche. Einmal ist es in die Badewanne gefallen, das hat ihm auch nichts ausgemacht.","c","Basta un móvil sencillo."),
   ("Kommissar Bauer, Polizei, Köln","Viele Eltern ahnen nicht, wie schnell Kinder in Chats von Fremden kontaktiert werden. Die meisten Fälle, die wir bearbeiten, beginnen ganz harmlos. Da fragt jemand nach dem Lieblingsspiel, gibt sich als Elfjähriger aus und weiß nach drei Tagen, wo das Kind zur Schule geht. Die Eltern sitzen währenddessen im Nebenzimmer.","d","Peligros subestimados."),
   ("Nadine, Elternvertreterin, Mainz","Wir haben uns mit allen Eltern der Klasse darauf geeinigt, den Kindern erst ab der fünften Klasse ein Smartphone zu geben. So muss sich keiner ausgeschlossen fühlen. Der erste Abend war laut, das gebe ich zu, manche wollten früher, andere viel später. Aber jetzt kann zu Hause niemand mehr sagen: „Alle anderen dürfen das doch schon längst!“","e","Acuerdos entre padres."),
   ("Bernd, Informatiklehrer, Kiel","Wer früh lernt, Geräte sinnvoll zu nutzen, hat später einen Vorteil. Verbote verschieben das Problem nur. Schwimmen lernt man schließlich auch nicht, indem man sich vom Wasser fernhält. Bei mir bauen schon die Zehnjährigen kleine Programme, und einige erklären inzwischen ihren Großeltern den Computer.","g","Aprender pronto. La h es la que sobra.")]),
 ("die Regeln einer Gemeinschaftswerkstatt",
  ["Mitgliedschaft","Einweisung","Öffnungszeiten","Sicherheit","Materialkosten","Aufräumen","Kinder","Ausleihe von Werkzeug"],
  "Werkstattordnung · Offene Werkstatt Holzwurm",
  ("Die Werkstatt steht allen Mitgliedern offen. Der Monatsbeitrag beträgt 15 €, für Schüler und Studierende 8 €.","a"),
  [("Maschinen wie Kreissäge oder Fräse dürfen erst benutzt werden, nachdem man an einer Einführung durch unsere Fachleute teilgenommen hat. Die Termine finden Sie am Schwarzen Brett.","b","Formación previa."),
   ("Beim Arbeiten an Maschinen sind Schutzbrille und Gehörschutz zu tragen. Lange Haare müssen zusammengebunden werden; Schmuck ist abzulegen.","d","Seguridad."),
   ("Holz und Schrauben aus dem Lager werden nach Verbrauch abgerechnet. Eine Preisliste hängt neben der Kasse.","e","Coste del material.")])),
]
B2_LESEN+=[
B2(20,
 ("Musik im Leben",
  [("Carla, 26","Ich habe als Kind zehn Jahre lang Klavier gespielt, weil meine Mutter es wollte. Ich habe es gehasst und sofort aufgehört, als ich durfte. Ironischerweise habe ich mit 24 wieder angefangen – diesmal freiwillig, mit Jazz statt Klassik. Plötzlich macht es mir richtig Spaß. Ich glaube, es war nicht das Instrument, das mich gestört hat, sondern der Druck. Damals musste ich jeden Nachmittag eine Stunde üben, während draußen die Nachbarskinder Rollschuh gefahren sind. Vor jedem Vorspiel war mir schlecht. Das Klavier stand danach jahrelang bei meinen Eltern im Wohnzimmer, und auf dem Deckel sammelten sich Blumentöpfe. Dann habe ich in einer Kneipe einen alten Mann spielen hören, der ständig danebengriff und dabei strahlte. So wollte ich das auch. Jetzt treffe ich mich freitags mit einem Bassisten, und wir spielen für niemanden außer uns."),
   ("Wolfgang, 63","Ich singe seit dreißig Jahren in einem Kirchenchor. Für mich ist die wöchentliche Probe ein fester Anker im Leben. Leider werden wir immer weniger, der Altersdurchschnitt liegt bei über sechzig. Junge Leute finden Chöre offenbar altmodisch. Dabei haben wir inzwischen auch Popsongs im Programm. Montags um halb acht stehe ich in der ersten Reihe der Bässe, egal, was am Tag passiert ist. Als meine Frau krank war, haben mich diese anderthalb Stunden durch die Woche getragen. Letztes Jahr haben wir beim Straßenfest ein Lied von den Beatles gesungen, da sind tatsächlich ein paar Jugendliche stehen geblieben. Eine hat gefragt, wann wir proben, gekommen ist sie dann aber doch nicht. Unsere Leiterin sagt, wir sollten nicht aufgeben, und recht hat sie."),
   ("Samir, 19","Ich produziere elektronische Musik am Laptop, ganz ohne Noten. Alles, was ich weiß, habe ich mir über Videos im Internet beigebracht. Meine Tracks lade ich auf Plattformen hoch, und einige wurden schon über hunderttausendmal gehört. Geld verdiene ich damit kaum, aber ein Label hat mich kürzlich kontaktiert. Meistens sitze ich nachts mit Kopfhörern am Schreibtisch, weil es dann im Haus still ist. Manchmal nehme ich unterwegs Geräusche auf, eine quietschende Straßenbahn zum Beispiel oder den Wasserkocher meiner Mutter, und baue sie ein. Mein Vater versteht nicht, dass das Musik sein soll, aber neulich hat er beim Abwaschen eines meiner Stücke gepfiffen. Tagsüber mache ich eine Ausbildung zum Mechatroniker, und die beende ich auch, egal, was aus der anderen Sache wird."),
   ("Renate, 48","Als Musiklehrerin an einer Gesamtschule kämpfe ich gegen Windmühlen. Musik wird als Nebenfach behandelt, Stunden fallen als Erstes aus, wenn Lehrkräfte fehlen. Dabei weiß man, wie wichtig Musik für die Entwicklung von Kindern ist. Viele meiner Schüler haben zu Hause nie ein Instrument in der Hand gehabt. In diesem Schuljahr habe ich mit einer sechsten Klasse aus Eimern, Rohren und alten Töpfen ein ganzes Schlagzeug gebaut. Ein Junge, der sonst keine fünf Minuten sitzen kann, hat dabei einen Rhythmus zwanzig Minuten lang gehalten. Zwei Wochen später musste ich in Mathematik vertreten, und das Projekt lag bis Ostern still. Der Schulleiter findet solche Dinge wunderbar, wenn Besuch kommt. Für einen Satz neuer Trommeln war dagegen auch in diesem Jahr wieder kein Geld da.")],
  ("Wer hat sich das Musizieren selbst beigebracht?","c"),
  [("Wer hat als Erwachsene ein früheres Hobby wieder aufgenommen?","a","Volvió al piano a los 24."),
   ("Wer macht sich Sorgen um den Nachwuchs seiner Gruppe?","b","El coro envejece."),
   ("Wer bemängelt, dass ein Schulfach zu wenig wertgeschätzt wird?","d","La música como asignatura secundaria."),
   ("Wer hat online viele Hörer erreicht?","c","Más de cien mil reproducciones."),
   ("Wer musste als Kind gegen ihren Willen ein Instrument lernen?","a","Su madre lo quería."),
   ("Wer hat versucht, das Angebot für Jüngere attraktiver zu machen?","b","Canciones pop en el repertorio."),
   ("Wer hat eine Anfrage aus der Musikbranche bekommen?","c","Un sello lo contactó."),
   ("Wer erklärt die frühere Abneigung mit äußeren Erwartungen?","a","El problema era la presión."),
   ("Wer beobachtet, dass viele Kinder kaum Zugang zu Musik haben?","d","Nunca han tocado un instrumento en casa.")]),
 ("Die Zukunft des Bargeldautomaten",
  """In vielen kleinen Gemeinden ist der Geldautomat inzwischen verschwunden. (10) ___ Allein in den letzten fünf Jahren wurden in Deutschland mehrere Tausend Geräte abgebaut. Zurück bleibt oft nur ein heller Fleck an der Wand und ein Zettel, auf dem steht, wo sich der nächste befindet, manchmal zwölf Kilometer weiter.

Für die Banken ist die Rechnung einfach. (11) ___ Hinzu kommt, dass Automaten immer häufiger gesprengt werden, was hohe Schäden verursacht. Einige Häuser haben ihre Geräte deshalb nachts abgeschaltet oder mit Farbpatronen ausgestattet, die die Scheine unbrauchbar machen.

Besonders ältere Menschen sind von der Entwicklung betroffen. (12) ___ Wer kein Auto hat, muss für ein paar Scheine oft eine lange Busfahrt in Kauf nehmen. Eine Rentnerin aus der Eifel erzählt, sie lasse sich inzwischen von ihrem Enkel Geld mitbringen. Angenehm sei ihr das nicht, denn damit wisse er auch immer, wie viel sie ausgebe.

Einige Gemeinden haben reagiert. (13) ___ In anderen Orten kommt einmal pro Woche ein „rollender Bankschalter“, ein Bus mit Geldautomat und Beratung. Mittwochs um zehn bildet sich auf dem Marktplatz dann eine kleine Schlange. Viele kommen auch, um ein wenig zu reden.

Auch der Einzelhandel springt ein. (14) ___ Das ist für die Kunden bequem und für die Geschäfte ein Weg, Bargeld aus der Kasse loszuwerden. Meist muss man allerdings zuerst für einen bestimmten Betrag Waren kaufen, und wenn abends die Kasse leer ist, hat man Pech gehabt.

Verbraucherschützer fordern dennoch, dass der Zugang zu Bargeld gesetzlich garantiert wird. (15) ___ Solange viele Menschen auf Münzen und Scheine angewiesen sind, dürfe es nicht vom Wohnort abhängen, ob man an sein Geld kommt. Dabei geht es nicht nur um Bequemlichkeit. Auch bei einem längeren Stromausfall oder einer technischen Störung, so argumentieren sie, sei es beruhigend, wenn noch etwas im Portemonnaie stecke.""",
  ["Sie zahlen selbst für einen Automaten im Rathaus oder in der Apotheke.",
   "Sie zahlen häufiger bar und sind weniger mit Onlinebanking vertraut.",
   "Ein Automat kostet in Wartung und Betrieb mehrere Tausend Euro im Jahr, wird aber kaum noch genutzt.",
   "In vielen Supermärkten kann man beim Einkauf an der Kasse Geld abheben.",
   "Die Banken schließen Filialen, und mit ihnen verschwinden die Automaten.",
   "In einigen europäischen Ländern gibt es dafür bereits Regelungen.",
   "Kartenzahlung ist in Deutschland nicht erlaubt.",
   "Die meisten Menschen bezahlen nur noch mit dem Smartphone."],
  [("e","Cierran sucursales; luego la cifra."),
   ("c","La cuenta para el banco; «Hinzu kommt» las explosiones."),
   ("b","Por qué afecta a los mayores."),
   ("a","«Sie» = los municipios; «In anderen Orten» otra solución."),
   ("d","Supermercados; luego la ventaja para ambos."),
   ("f","Otros países ya lo regulan; luego el argumento.")]),
 ("Ein Leben auf dem Segelboot",
  """Als Svenja und Mark Petersen vor fünf Jahren ihre Wohnung in Hamburg kündigten, ihre Möbel verkauften und auf ein zwölf Meter langes Segelboot zogen, hielten viele Freunde das für eine vorübergehende Laune. Doch die beiden leben bis heute auf dem Wasser – inzwischen zusammen mit ihrer dreijährigen Tochter Ella. Sie haben den Atlantik überquert, die Karibik bereist und liegen derzeit in einer Bucht an der Küste Portugals. Zum Frühstück gibt es dort Brot, das Mark in einem winzigen Ofen selbst backt, und wenn Ella aus dem Fenster schaut, sieht sie manchmal Delfine.

Den Entschluss fassten die beiden nach einem Burn-out von Mark, der als Unternehmensberater regelmäßig 70 Stunden pro Woche gearbeitet hatte. „Ich hatte alles, was man sich wünscht, und war trotzdem unglücklich“, erzählt er. Svenja, die als Grafikdesignerin arbeitete, war sofort einverstanden. Sie hatte schon als Jugendliche segeln gelernt; Mark musste erst mehrere Kurse besuchen. Auf der ersten längeren Fahrt sei ihm so schlecht gewesen, dass er heimlich nach Flügen gesucht habe. Zwei Tage später habe er zum ersten Mal seit Jahren acht Stunden am Stück geschlafen und das Telefon wieder weggelegt.

Finanziert wird das Leben an Bord zum Teil durch Ersparnisse, zum Teil durch Svenjas Arbeit. Sie gestaltet weiterhin Logos und Webseiten für Kunden – über eine Satelliten-Internetverbindung, die inzwischen auch auf dem offenen Meer funktioniert. Außerdem betreiben die beiden einen Videokanal über ihr Leben auf See, der mehrere Zehntausend Abonnenten hat. Reich wird man damit nicht, aber die laufenden Kosten können sie decken. Viel brauchen sie allerdings auch nicht. Kleidung wird getragen, bis sie auseinanderfällt, geangelt wird fast täglich, und was nicht in einen der wenigen Schränke passt, kommt gar nicht erst an Bord. Teuer wird es nur, wenn der Motor streikt.

Romantisch ist das Leben an Bord allerdings nicht immer. Bei Stürmen wird tagelang kaum geschlafen, und Reparaturen müssen oft unter schwierigen Bedingungen selbst erledigt werden. Der Platz ist begrenzt, Privatsphäre gibt es kaum. „Wenn man sich streitet, kann man nicht einfach die Tür zuknallen und rausgehen“, sagt Svenja lachend. „Man lernt, Konflikte schnell zu lösen.“ Vor zwei Jahren ging mitten in der Nacht das Steuer kaputt, dreihundert Kilometer vom nächsten Hafen entfernt. Mit einem Stück von einem alten Bettgestell und viel Klebeband brachten sie das Boot schließlich an Land. Das Teil haben sie bis heute aufgehoben.

Seit Ellas Geburt hat sich vieles verändert. Lange Überfahrten über den Ozean meiden die Petersens inzwischen; sie bleiben lieber in Küstennähe und verbringen mehr Zeit in Häfen, wo Ella mit anderen Kindern spielen kann. Die größte Frage für die Zukunft ist die Schule. In Deutschland besteht Schulpflicht, Unterricht zu Hause ist nicht erlaubt. Die Familie überlegt deshalb, sich in drei Jahren für einige Zeit an Land niederzulassen – oder eine internationale Fernschule zu nutzen, wie sie andere Seglerfamilien besuchen.

Bereut haben die beiden ihren Schritt nie. Auf die Frage, ob sie anderen dazu raten würden, antwortet Mark vorsichtig: „Nur wenn man weiß, worauf man sich einlässt. Das Meer verzeiht keine Naivität.“ Svenja formuliert es etwas anders. Man müsse ja nicht gleich ein Boot kaufen, sagt sie, während Ella ihr eine Muschel in die Hand drückt. Es reiche schon, sich ab und zu zu fragen, ob man das Leben, das man führe, eigentlich selbst ausgesucht habe.""",
  [("Die Freunde der Petersens …",["glaubten nicht, dass sie lange auf dem Boot bleiben würden.","haben sie auf der ersten Reise begleitet.","wollten auch auf ein Boot ziehen."],"Pensaban que era un capricho pasajero."),
   ("Der Anlass für die Entscheidung war, dass …",["Mark gesundheitlich unter seiner Arbeit gelitten hatte.","Svenja ihre Stelle verloren hatte.","sie von einem Verwandten überraschend ein altes Boot geerbt hatten."],"Burn-out de Mark."),
   ("Mark …",["musste das Segeln erst lernen.","segelt schon seit seiner Jugend.","arbeitet weiterhin als Berater."],"Hizo varios cursos."),
   ("Mit dem Videokanal …",["decken sie einen Teil ihrer Kosten.","verdienen sie inzwischen sehr viel Geld.","finanzieren sie neue Reisen."],"Cubren los gastos corrientes."),
   ("Seit der Geburt ihrer Tochter …",["segeln sie vor allem in der Nähe der Küste.","überqueren sie häufiger den Ozean.","leben sie im Winter an Land."],"Evitan travesías largas."),
   ("Mark rät anderen, …",["sich gut auf ein solches Leben vorzubereiten.","sofort ihren Job zu kündigen.","nicht mit Kindern zu segeln."],"Saber dónde se mete uno.")]),
 ("Kostenlose Kitas",
  ["Gute Bildung darf nicht vom Einkommen abhängen.",
   "Die Qualität der Betreuung ist wichtiger als der Preis.",
   "Gutverdiener sollten weiterhin zahlen.",
   "Es fehlen vor allem Plätze.",
   "Kostenlose Kitas helfen Frauen, berufstätig zu bleiben.",
   "Die Kommunen können sich das nicht leisten.",
   "Erzieherinnen müssen besser bezahlt werden.",
   "Die Eltern schätzen das Angebot weniger, wenn es nichts kostet."],
  ("Fatma, Mutter, Berlin","Als alleinerziehende Mutter hätte ich mir die Kita früher kaum leisten können. Dass sie heute kostenlos ist, hat mir ermöglicht, Vollzeit zu arbeiten. Vorher habe ich an drei Vormittagen im Supermarkt gearbeitet, und meine Mutter hat aufgepasst. Heute leite ich dort eine Abteilung, und mein Sohn will nachmittags gar nicht mit nach Hause.","e"),
  [("Prof. Schmitt, Bildungsforscher, Frankfurt","Ob ein Kind gefördert wird, darf nicht davon abhängen, was seine Eltern verdienen. Frühe Bildung ist der Schlüssel für Chancengleichheit. Mit sechs Jahren sind die Unterschiede zwischen Kindern bereits erheblich, und die Schule holt sie nur selten auf. Bücher, Lieder und Gespräche müssen deshalb für jedes von ihnen da sein.","a","No debe depender de los ingresos."),
   ("Sabine, Kitaleiterin, München","Was nützt eine kostenlose Kita, wenn eine Erzieherin für fünfzehn Kinder zuständig ist? Lieber kleinere Gruppen als Gebührenfreiheit. Neulich waren zwei Kolleginnen krank, da konnten wir nur noch darauf achten, dass sich niemand verletzt. Gesungen, gebastelt oder vorgelesen wurde an diesem Tag überhaupt nicht.","b","La calidad importa más."),
   ("Markus, Vater, Hamburg","Ich verdiene gut und würde gern einen Beitrag zahlen. Warum soll die Allgemeinheit meine Kinderbetreuung finanzieren? Mein Nachbar arbeitet nachts im Lager und bezahlt mit seinen Steuern den Platz für meine Zwillinge. Das kommt mir ehrlich gesagt merkwürdig vor, und ihm wahrscheinlich auch.","c","Que paguen quienes ganan bien."),
   ("Jana, Mutter, Leipzig","Kostenlos ist schön und gut – aber wir haben monatelang überhaupt keinen Platz gefunden. Das ist das eigentliche Problem. Ich stand auf elf Listen und habe jeden Montag überall angerufen, bis mich die Leiterinnen an der Stimme erkannten. Mein Arbeitgeber war geduldig, aber irgendwann ist auch der freundlichste Chef es leid.","d","Faltan plazas."),
   ("Bürgermeister Klein, Gemeinde Hofheim","Die Landesregierung beschließt die Gebührenfreiheit, aber die Kosten bleiben bei uns hängen. Unser Haushalt ist schon jetzt im Minus. Das Dach der Turnhalle ist seit zwei Wintern undicht, und die Bücherei öffnet nur noch an zwei Tagen. Ich gönne den Eltern jede Entlastung, nur bestellen und bezahlen sollte derselbe.","f","Los municipios no pueden pagarlo."),
   ("Lea, Erzieherin, Köln","Wir haben einen anstrengenden, verantwortungsvollen Beruf und verdienen trotzdem weniger als viele andere Fachkräfte. Kein Wunder, dass niemand mehr diesen Job machen will. Von meinem Ausbildungsjahrgang sind nach acht Jahren noch vier dabei. Die anderen arbeiten im Büro oder im Handel, und beim letzten Treffen haben sie mich gefragt, wie ich das aushalte.","g","Mejor sueldo para educadoras. La h es la que sobra.")]),
 ("die Bedingungen eines Konzertveranstalters",
  ["Ticketkauf","Einlass","Taschen und Gegenstände","Foto- und Videoaufnahmen","Jugendschutz","Absage und Verschiebung","Barrierefreiheit","Garderobe"],
  "Veranstaltungsbedingungen · Konzerthalle Nord",
  ("Tickets sind ausschließlich über unsere Webseite und an der Abendkasse erhältlich. Für Tickets von anderen Anbietern übernehmen wir keine Gewähr.","a"),
  [("Taschen größer als DIN A4 sind nicht erlaubt. Glasflaschen, Dosen und Schirme müssen am Eingang abgegeben werden.","c","Bolsos y objetos."),
   ("Personen unter 16 Jahren haben nur in Begleitung eines Erwachsenen Zutritt. Ab 22 Uhr gilt dies auch für Jugendliche unter 18 Jahren.","e","Protección de menores. La b es trampa: no trata de la entrada en sí."),
   ("Rollstuhlplätze stehen in begrenzter Zahl zur Verfügung. Eine Begleitperson erhält freien Eintritt. Bitte melden Sie Ihren Bedarf beim Ticketkauf an.","g","Accesibilidad.")])),
]
