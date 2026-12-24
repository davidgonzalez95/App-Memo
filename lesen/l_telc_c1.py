# telc Deutsch C1 Hochschule · Leseverstehen, Modellsätze 2–20 (mismo formato que telc-c1-lesen-1, 60 min)
# T1 Textrekonstruktion: 6 huecos, frases a–h (2 sobran) · T2 Selektives Verstehen: 5 secciones a–e, 6 preguntas
# T3 Detailverstehen: 11 afirmaciones Richtig/Falsch/Nicht im Text + 1 título
import random as _r
from base import it, modelo, teil, baraja

A8=list("abcdefgh"); A5=list("abcde"); RFN=["Richtig","Falsch","Nicht im Text"]

def TC1(n,t1,t2,t3):
    (tit1,txt1,ok,falsos)=t1; (tit2,secs,q2)=t2; (tit3,txt3,af,(tits,ci,ce))=t3
    assert len(ok)==6 and len(falsos)==2 and len(secs)==5 and len(q2)==6 and len(af)==11 and len(tits)==3
    for k in range(1,7): assert txt1.count("(%d) ___"%k)==1,("T1",k)
    s=n*1000+700
    fr=[f for f,e in ok]+list(falsos); idx=list(range(8)); _r.Random(s).shuffle(idx)
    frases=[fr[i] for i in idx]
    T1=teil("Teil 1 · Textrekonstruktion","Lesen Sie den Text. Welcher Satz a–h passt in welche Lücke 1–6? Zwei Sätze passen nicht.",
        [it("Lücke %d"%(k+1),A8,idx.index(k),e) for k,(f,e) in enumerate(ok)],
        texto=tit1+"\n\n"+txt1+"\n\n\n"+"\n".join("%s  %s"%(l,f) for l,f in zip(A8,frases)))
    letras=[l for q,l,e in q2]; assert len(set(letras))>=4, letras
    T2=teil("Teil 2 · Selektives Verstehen","Lesen Sie den Text. In welchem Abschnitt (a–e) finden Sie die Informationen 7–12? Die Abschnitte können mehrmals gewählt werden.",
        [it(q,A5,A5.index(l),e) for q,l,e in q2],
        texto=tit2+"\n\n"+"\n\n".join("%s\n%s"%(l,t) for l,t in zip(A5,secs)))
    cs=[c for p,c,e in af]; assert cs.count("N")>=2 and cs.count("R")>=3 and cs.count("F")>=3, cs
    T3=teil("Teil 3 · Detailverstehen","Lesen Sie den Text. Entscheiden Sie bei den Aussagen 13–23: Richtig, Falsch oder Nicht im Text. Wählen Sie bei Aufgabe 24 die passende Überschrift.",
        [it(p,RFN,"RFN".index(c),e) for p,c,e in af]+[baraja("Welche Überschrift passt am besten zum Text?",tits,ci,ce,s+50)],
        texto=txt3)
    return modelo("telc","C1",n,60,[T1,T2,T3])

TELC_C1_LESEN=[]
TELC_C1_LESEN+=[
TC1(2,
 ("Die Vermessung der Forschung",
  """Wie gut ist eine Wissenschaftlerin? Um diese Frage zu beantworten, greifen Berufungskommissionen und Förderorganisationen seit Jahren auf Kennzahlen zurück. (1) ___ Je öfter eine Arbeit von anderen zitiert wird, so die Logik, desto einflussreicher ist sie.

Der bekannteste dieser Indikatoren ist der sogenannte h-Index. (2) ___ Wer also einen h-Index von 20 hat, hat mindestens 20 Arbeiten veröffentlicht, die jeweils mindestens 20-mal zitiert wurden.

Kritiker bemängeln, dass solche Zahlen mehr verschleiern, als sie offenlegen. (3) ___ In der Medizin etwa wird ungleich häufiger zitiert als in der Mathematik oder den Geisteswissenschaften.

Zudem setzen Kennzahlen Anreize, die der Wissenschaft schaden können. (4) ___ Manche Forschende zerlegen ihre Ergebnisse in möglichst viele kleine Veröffentlichungen oder zitieren sich bevorzugt gegenseitig.

Inzwischen regt sich Widerstand. (5) ___ Darin verpflichten sich die Unterzeichner, Forschung nach ihrem Inhalt und nicht nach dem Ansehen der Zeitschrift zu beurteilen, in der sie erschienen ist.

Ganz verzichten will auf Zahlen dennoch kaum jemand. (6) ___ Entscheidend sei, sie als Hinweis zu verstehen und nicht als Urteil.""",
  [("Die meisten dieser Kennzahlen beruhen auf der Zahl der Zitate.","Base de las métricas; luego la lógica de las citas."),
   ("Er gibt die größte Zahl h an, für die gilt: h Veröffentlichungen wurden jeweils mindestens h-mal zitiert.","Definición; «also» la ilustra con 20."),
   ("Sie lassen etwa außer Acht, dass sich die Zitiergewohnheiten zwischen den Fächern stark unterscheiden.","Concreta lo que ocultan; luego el ejemplo de medicina."),
   ("Wer nach Zahlen bewertet wird, richtet sein Verhalten danach aus.","Incentivos; luego las tácticas."),
   ("Tausende Forschende und Institutionen haben eine Erklärung unterzeichnet, die einen Kurswechsel fordert.","«Darin» remite a la declaración."),
   ("Bei der Sichtung vieler Bewerbungen bieten sie eine schnelle erste Orientierung.","Por qué no renuncian; luego «sie» = cifras.")],
  ["Der h-Index wurde ursprünglich für die Bewertung von Zeitschriften entwickelt.",
   "Geisteswissenschaftler veröffentlichen grundsätzlich keine Fachartikel."]),
 ("Nebenjobs im Studium",
  ["Mehr als zwei Drittel der Studierenden in Deutschland gehen neben dem Studium einer bezahlten Tätigkeit nach. Für viele ist der Verdienst unverzichtbar, weil das Geld der Eltern oder das BAföG nicht ausreicht, um Miete und Lebenshaltungskosten zu decken. Besonders in Großstädten mit hohen Mieten ist der Anteil der Erwerbstätigen hoch. Der durchschnittliche Zeitaufwand liegt bei rund fünfzehn Stunden pro Woche, wobei die Spannbreite erheblich ist. Während die einen nur am Samstag ein paar Stunden kellnern, um sich eine Reise zu leisten, stehen andere an vier Abenden pro Woche hinter der Kasse. Auch innerhalb eines Jahres schwankt das Pensum, denn vor Weihnachten oder in den Sommermonaten lässt sich oft leichter etwas dazuverdienen als mitten in der Prüfungsphase.",
   "Die Art der Tätigkeit hat sich in den letzten Jahren verändert. Neben klassischen Aushilfsjobs in Gastronomie und Einzelhandel arbeiten zunehmend mehr Studierende als studentische Hilfskräfte an Hochschulen oder als Werkstudierende in Unternehmen. Letztere bieten den Vorteil, dass sie oft einen Bezug zum Studienfach haben. Wer etwa Informatik studiert und nebenher in einer Softwarefirma programmiert, sammelt Berufserfahrung, die beim späteren Berufseinstieg zählt. Auch der digitale Handel hat neue Möglichkeiten geschaffen. Manche fahren mit dem Rad Essen aus, andere betreuen für kleine Firmen deren Auftritte in den sozialen Netzwerken oder geben online Nachhilfe. Beliebt sind solche Tätigkeiten vor allem, weil man sie sich zeitlich einteilen kann, weniger wegen der Bezahlung.",
   "Für Werkstudierende gelten besondere Regeln. Solange sie während der Vorlesungszeit nicht mehr als zwanzig Stunden pro Woche arbeiten, sind sie in der Kranken- und Arbeitslosenversicherung versicherungsfrei. In den Semesterferien darf die Arbeitszeit höher sein. Wird die Grenze dauerhaft überschritten, gelten sie nicht mehr als Studierende im Sinne der Sozialversicherung, was zu Nachzahlungen führen kann. Viele Betroffene kennen diese Regelungen allerdings nur vage. Eine Germanistikstudentin erzählt, sie habe im Frühjahr für eine erkrankte Kollegin zusätzliche Schichten übernommen und sich über das höhere Gehalt gefreut. Erst als ein halbes Jahr später Post von der Krankenkasse kam, habe sie begriffen, dass die Hilfsbereitschaft Folgen hatte. Personalabteilungen raten daher, sich die geleisteten Stunden genau zu notieren und im Zweifel rechtzeitig nachzufragen.",
   "Ob Nebenjobs dem Studienerfolg schaden, ist nicht eindeutig zu beantworten. Untersuchungen zeigen, dass ein moderater Umfang die Studiendauer kaum verlängert. Erst ab etwa fünfzehn bis zwanzig Wochenstunden nehmen die Belastungen spürbar zu, und die Wahrscheinlichkeit eines Studienabbruchs steigt. Entscheidend ist offenbar auch, ob die Tätigkeit freiwillig gewählt wurde oder aus finanzieller Not erfolgt. Wer in einer Buchhandlung arbeitet, weil er gern mit Büchern und Menschen zu tun hat, empfindet das häufig sogar als willkommene Abwechslung zum Schreibtisch. Wer dagegen nach einer Nachtschicht im Lager um acht Uhr im Seminar sitzen muss, zehrt früher oder später von seinen Reserven. In der Statistik erscheinen beide mit derselben Zahl.",
   "Hochschulen reagieren unterschiedlich auf die Lebensrealität ihrer Studierenden. Einige bieten Teilzeitstudiengänge an, in denen die Regelstudienzeit entsprechend verlängert ist. Andere zeichnen Vorlesungen auf, damit Studierende Inhalte zu einem späteren Zeitpunkt nachholen können. Studierendenvertretungen fordern darüber hinaus eine Reform der Studienfinanzierung, damit niemand aus Geldnot mehr arbeiten muss, als dem Studium guttut. Unter den Lehrenden gehen die Ansichten auseinander. Einige verweisen darauf, dass ein Studium vom Gespräch lebe und nicht nebenbei absolviert werden könne. Andere haben selbst jahrelang gejobbt und zeigen Verständnis, wenn jemand einmal früher gehen muss. Eine einheitliche Linie sucht man selbst innerhalb eines Instituts häufig vergeblich."],
  [("Wo erfährt man, was passieren kann, wenn Werkstudierende zu viel arbeiten?","c","Nachzahlungen si superan el límite de forma permanente."),
   ("Wo wird ein Zusammenhang zwischen Arbeitsumfang und Studienabbruch beschrieben?","d","A partir de 15–20 horas sube el abandono."),
   ("Wo steht, dass Hochschulen Lehrveranstaltungen zeitversetzt zugänglich machen?","e","Grabación de clases."),
   ("Wo wird erklärt, warum Werkstudierendenstellen für die Karriere nützlich sein können?","b","Experiencia relacionada con la carrera."),
   ("Wo erfährt man, wo besonders viele Studierende arbeiten?","a","En ciudades con alquileres altos."),
   ("Wo steht, dass viele Studierende über ihre rechtliche Situation schlecht informiert sind?","c","«nur vage»."),]),
 ("",
  """Wer an einer deutschen Hochschule promoviert, muss sich in aller Regel selbst um die Finanzierung kümmern. Die meisten Doktorandinnen und Doktoranden sind als wissenschaftliche Mitarbeiter an einem Lehrstuhl angestellt, andere erhalten ein Stipendium oder arbeiten in einem Forschungsprojekt, das aus Drittmitteln finanziert wird. Eine nicht unerhebliche Zahl promoviert zudem nebenberuflich, also ohne jede Anbindung an die Hochschule.

Besonders verbreitet sind Teilzeitstellen. Offiziell sind viele Promovierende mit der Hälfte oder zwei Dritteln der regulären Arbeitszeit angestellt. Tatsächlich arbeiten sie nach eigenen Angaben jedoch häufig deutlich mehr, denn neben der Dissertation fallen Lehrverpflichtungen, Verwaltungsaufgaben und Arbeiten für das Projekt an. Die Grenze zwischen Arbeitszeit und Forschung für die eigene Qualifikation ist dabei oft schwer zu ziehen.

Ein weiteres Problem sind die Laufzeiten der Verträge. Viele Arbeitsverträge sind auf ein oder zwei Jahre befristet, obwohl eine Promotion in den meisten Fächern deutlich länger dauert. Das Wissenschaftszeitvertragsgesetz erlaubt solche Befristungen ausdrücklich, um, wie es heißt, die Qualifizierung junger Forschender zu ermöglichen. Kritiker sehen darin dagegen einen Freibrief für unsichere Beschäftigung. Unter dem Schlagwort „Ich bin Hanna“ haben in den sozialen Netzwerken Tausende Nachwuchswissenschaftler von ihren Erfahrungen mit Kettenverträgen berichtet.

Eine zentrale Rolle spielt die Betreuung. In Deutschland ist die Promotion traditionell stark an eine einzelne Professorin oder einen einzelnen Professor gebunden, die zugleich Betreuer, Vorgesetzte und Gutachter sind. Diese Abhängigkeit kann problematisch sein, etwa wenn es zu Konflikten kommt. Viele Hochschulen haben daher strukturierte Promotionsprogramme eingeführt, in denen mehrere Betreuende beteiligt sind und Betreuungsvereinbarungen schriftlich festgehalten werden.

Trotz dieser Schwierigkeiten ist die Zahl der Promotionen in Deutschland im internationalen Vergleich hoch. Das liegt auch daran, dass der Doktortitel in manchen Berufsfeldern außerhalb der Wissenschaft, etwa in der Chemie oder in Führungspositionen der Wirtschaft, nach wie vor als wichtige Qualifikation gilt. Nur ein kleiner Teil der Promovierten bleibt dauerhaft in der Forschung, denn unbefristete Stellen unterhalb der Professur sind selten.

Fachleute fordern deshalb, die Promotion stärker als eigenständige Berufsphase zu begreifen. Dazu gehöre eine angemessene Bezahlung ebenso wie Vertragslaufzeiten, die der tatsächlichen Dauer der Promotion entsprechen, und eine frühzeitige Beratung über berufliche Perspektiven außerhalb der Hochschule.""",
  [("Alle Promovierenden sind an einer Hochschule angestellt.","F","Hay becarios y quien la hace sin vínculo con la universidad."),
   ("Viele Promovierende arbeiten mehr, als ihr Vertrag vorsieht.","R","Según ellos, bastante más."),
   ("Promovierende in Teilzeit verdienen im Durchschnitt weniger als 1.500 Euro.","N","No se dan cifras de sueldo."),
   ("Die Verträge sind häufig kürzer als die Dauer der Promotion.","R","Uno o dos años frente a una duración mayor."),
   ("Das Wissenschaftszeitvertragsgesetz verbietet Kettenverträge.","F","Permite expresamente las limitaciones temporales."),
   ("Unter „Ich bin Hanna“ berichten Nachwuchsforschende von ihren Erfahrungen.","R","Miles lo cuentan en redes."),
   ("Die Initiative „Ich bin Hanna“ wurde von einer Gewerkschaft gegründet.","N","No se dice quién la creó."),
   ("Traditionell hängt eine Promotion in Deutschland stark von einer einzigen Person ab.","R","Director, jefe y evaluador a la vez."),
   ("In strukturierten Programmen gibt es nur eine Betreuungsperson.","F","Varios directores."),
   ("Die meisten Promovierten bleiben langfristig in der Forschung.","F","Solo una pequeña parte."),
   ("In der Chemie ist ein Doktortitel für den Berufseinstieg gesetzlich vorgeschrieben.","N","Se dice que es importante, no obligatorio por ley.")],
  (["Promovieren in Deutschland: Viel Arbeit, wenig Sicherheit","Immer weniger Menschen wollen promovieren","Neue Gesetze sichern Doktoranden dauerhaft ab"],0,"Resume carga de trabajo e inseguridad. Las otras contradicen el texto (el número es alto; la ley permite contratos temporales)."))),
]
TELC_C1_LESEN+=[
TC1(3,
 ("Wenn Maschinen übersetzen",
  """Noch vor zwanzig Jahren waren maschinelle Übersetzungen vor allem eine Quelle der Erheiterung. (1) ___ Heute liefern Programme in vielen Sprachkombinationen Ergebnisse, die auf den ersten Blick kaum von menschlichen Übersetzungen zu unterscheiden sind.

Möglich wurde dieser Sprung durch neuronale Netze. (2) ___ Auf diese Weise berücksichtigen sie den Zusammenhang deutlich besser als frühere Verfahren, die Satz für Satz vorgingen.

Für Übersetzerinnen und Übersetzer hat sich das Berufsbild dadurch grundlegend gewandelt. (3) ___ Diese Tätigkeit wird als „Post-Editing“ bezeichnet und ist oft schlechter bezahlt.

Fachleute warnen jedoch davor, die Qualität der Programme zu überschätzen. (4) ___ Gerade bei juristischen oder medizinischen Texten kann ein solcher Fehler gravierende Folgen haben.

Hinzu kommt ein Problem, das weniger offensichtlich ist. (5) ___ Für Sprachen mit wenigen Sprechern sind die Ergebnisse deshalb deutlich schlechter.

Ob Übersetzer langfristig überflüssig werden, ist umstritten. (6) ___ Gerade bei literarischen Texten, Werbung oder heiklen Verhandlungen sei menschliches Sprachgefühl unersetzlich.""",
  [("Die Ergebnisse waren oft holprig und mitunter unfreiwillig komisch.","Desarrolla la «Erheiterung»; luego el contraste «Heute»."),
   ("Diese werden mit Millionen von Texten trainiert und verarbeiten ganze Absätze auf einmal.","«Diese» = redes; «Auf diese Weise»."),
   ("Statt selbst zu übersetzen, überarbeiten sie immer häufiger maschinell erzeugte Texte.","«Diese Tätigkeit» = revisar textos de máquina."),
   ("Die Programme formulieren flüssig, geben aber gelegentlich den Sinn falsch wieder.","«ein solcher Fehler» remite al error de sentido."),
   ("Die Systeme lernen nur so gut, wie die Daten sind, mit denen sie trainiert werden.","Datos; «deshalb» peor en lenguas pequeñas."),
   ("Viele Fachleute erwarten eher eine Verschiebung der Aufgaben als ein Verschwinden des Berufs.","Postura; luego «Gerade bei…»."),],
  ["Die ersten Übersetzungsprogramme wurden in Deutschland entwickelt.",
   "Literarische Übersetzer verdienen heute mehr als je zuvor."]),
 ("Das Semesterticket",
  ["An den meisten deutschen Hochschulen zahlen Studierende mit ihrem Semesterbeitrag automatisch auch ein Ticket für den öffentlichen Nahverkehr. Das Modell beruht auf dem Solidarprinzip: Weil alle zahlen, auch diejenigen, die das Ticket kaum nutzen, kann der Preis deutlich unter dem eines regulären Abonnements liegen. Eingeführt wurde das erste Semesterticket Anfang der Neunzigerjahre in Darmstadt. Wie weit man damit kommt, ist von Ort zu Ort verschieden. Mancherorts gilt das Ticket lediglich im Stadtgebiet, andernorts lässt sich damit ein ganzes Bundesland bereisen, samt Ausflug ans Meer oder in die Berge. In einigen Städten darf abends sogar kostenlos eine weitere Person mitgenommen werden, was unter Studierenden naturgemäß als wichtiges Argument gilt.",
   "Mit der Einführung des bundesweit gültigen Deutschlandtickets geriet das Modell unter Druck. Viele Studierende fragten sich, warum sie für ein regional begrenztes Ticket zahlen sollten, wenn es für etwas mehr Geld ein Ticket für ganz Deutschland gab. Einige Studierendenvertretungen drohten, die Verträge mit den Verkehrsverbünden zu kündigen. In den Wohnheimen und auf den Fluren wurde darüber wochenlang gestritten. Wer am Wochenende regelmäßig zu den Eltern in ein anderes Bundesland fuhr, wünschte sich möglichst rasch eine bundesweite Regelung. Andere, die ohnehin alles mit dem Rad erledigten, wollten am liebsten überhaupt nichts zahlen und sahen in der Debatte eine willkommene Gelegenheit, das ganze System infrage zu stellen.",
   "Inzwischen gibt es eine Lösung: Studierende können ihr Semesterticket zu einem vergünstigten Preis zum Deutschlandticket aufwerten. Der Preis ist an den des regulären Deutschlandtickets gekoppelt und steigt entsprechend mit. Kritiker bemängeln, dass dadurch die Planbarkeit für die Hochschulen sinkt, weil sie nicht wissen, wie sich der Preis in den kommenden Jahren entwickeln wird. Auch technisch verlief der Übergang nicht überall reibungslos. In den ersten Wochen klagten viele darüber, dass sich die App nicht mit dem Studierendenkonto verbinden ließ oder der Nachweis bei der Kontrolle nicht rechtzeitig lud. Verständnisvolle Schaffner drückten ein Auge zu, weniger verständnisvolle stellten ein Formular aus. Inzwischen funktioniert das Verfahren weitgehend geräuschlos.",
   "Juristisch ist das Solidarmodell bereits mehrfach überprüft worden. Gerichte haben entschieden, dass es zulässig ist, auch Studierende zur Zahlung zu verpflichten, die das Ticket nicht nutzen, solange der Preis angemessen bleibt und es Ausnahmen für besondere Fälle gibt. Solche Ausnahmen gelten etwa für Studierende mit einer Schwerbehinderung, die ohnehin kostenlos fahren dürfen, oder für Personen, die sich im Auslandssemester befinden. Geklagt hatte unter anderem ein Student, der direkt neben dem Campus wohnte und nach eigenen Angaben im gesamten Semester kein einziges Mal in einen Bus gestiegen war. Die Richter konnten seinen Ärger nachvollziehen, verwiesen jedoch auf den Nutzen für die Gemeinschaft, zu dem auch weniger Autos und Parkplätze rund um die Hochschule zählten.",
   "Für die Verkehrsbetriebe sind Studierende eine wichtige Kundengruppe. In Universitätsstädten machen sie zum Teil einen erheblichen Anteil der Fahrgäste aus. Die Einnahmen aus den Semestertickets sind gut planbar, weil sie für ein ganzes Semester im Voraus gezahlt werden. Ein Wegfall der Solidartickets würde viele Verbünde deshalb vor finanzielle Probleme stellen. Außerdem fahren sie häufig zu Zeiten, in denen die Fahrzeuge sonst halb leer wären, etwa am späten Vormittag oder nach Mitternacht. Nachtbuslinien, von denen auch Kellnerinnen und Krankenpfleger auf dem Heimweg profitieren, gäbe es mancherorts ohne diese jungen Fahrgäste vermutlich gar nicht. Entsprechend aufmerksam verfolgt man in den Zentralen, was in den studentischen Gremien besprochen wird."],
  [("Wo erfährt man, wer vom Pflichtbeitrag befreit werden kann?","d","Discapacidad y semestre en el extranjero."),
   ("Wo steht, wann und wo das Semesterticket entstanden ist?","a","Darmstadt, principios de los noventa."),
   ("Wo wird beschrieben, warum Verkehrsbetriebe auf Semestertickets angewiesen sind?","e","Ingresos previsibles."),
   ("Wo erfährt man, dass Studierendenvertretungen mit Kündigung drohten?","b","Tras el Deutschlandticket."),
   ("Wo wird ein Nachteil der neuen Preisregelung genannt?","c","Menos previsibilidad."),
   ("Wo steht, warum alle Studierenden zahlen müssen, auch wenn sie nicht fahren?","a","Principio solidario."),]),
 ("",
  """Die Mensa gehört für viele Studierende zum Hochschulalltag wie Vorlesungen und Bibliothek. Täglich werden in den rund 400 Mensen und Cafeterien der Studierendenwerke Hunderttausende Mahlzeiten ausgegeben. Dass das Essen vergleichsweise günstig ist, liegt daran, dass die Studierendenwerke einen Teil der Kosten aus öffentlichen Zuschüssen und den Semesterbeiträgen decken.

Doch die Ansprüche haben sich gewandelt. Während früher vor allem satt machen sollte, was auf den Teller kam, erwarten viele Studierende heute eine ausgewogene, abwechslungsreiche und möglichst nachhaltige Ernährung. Vegetarische und vegane Gerichte sind deshalb längst kein Randangebot mehr. In manchen Mensen machen sie inzwischen mehr als die Hälfte der Gerichte aus. Einige Studierendenwerke haben Fleisch an bestimmten Tagen ganz vom Speiseplan genommen – nicht immer zur Freude aller Gäste.

Die Umstellung ist mit Herausforderungen verbunden. Pflanzliche Gerichte, die schmecken und satt machen, erfordern mehr Erfahrung in der Zubereitung, und nicht alle Küchenteams sind darauf vorbereitet. Hinzu kommt der Fachkräftemangel: Viele Studierendenwerke finden nur schwer Köchinnen und Köche, da die Arbeitszeiten und Löhne in Großküchen wenig attraktiv sind.

Auch die Preise sind ein Dauerthema. Gestiegene Kosten für Energie und Lebensmittel haben dazu geführt, dass viele Studierendenwerke die Preise anheben mussten. Studierendenvertretungen kritisieren das, weil gerade für Studierende mit geringem Einkommen die Mensa die einzige Möglichkeit sei, regelmäßig eine warme Mahlzeit zu bekommen. Die Studierendenwerke verweisen ihrerseits darauf, dass die staatlichen Zuschüsse in vielen Bundesländern seit Jahren nicht an die Kostenentwicklung angepasst worden seien.

Ein weiteres Ziel ist die Verringerung von Lebensmittelabfällen. Manche Mensen setzen auf kleinere Portionen mit der Möglichkeit, kostenlos nachzunehmen. Andere verkaufen übrig gebliebene Speisen am Ende der Öffnungszeit zu reduzierten Preisen oder geben sie an soziale Einrichtungen weiter. Erste Erfahrungen zeigen, dass sich die Abfallmengen auf diese Weise deutlich senken lassen.

Nicht zuletzt ist die Mensa ein sozialer Ort. Hier treffen Studierende verschiedener Fächer aufeinander, hier verabreden sich Lerngruppen und hier essen Professorinnen neben Erstsemestern. Dass viele Hochschulen in der Pandemie ihre Mensen schließen mussten, haben viele Studierende deshalb nicht nur als kulinarischen Verlust erlebt.""",
  [("Das Mensaessen wird teilweise aus öffentlichen Mitteln finanziert.","R","Subvenciones públicas y cuotas."),
   ("Früher stand bei der Mensa vor allem das Sattwerden im Vordergrund.","R","«vor allem satt machen»."),
   ("In allen Mensen ist mehr als die Hälfte der Gerichte vegetarisch oder vegan.","F","Solo «in manchen Mensen»."),
   ("Fleischfreie Tage stoßen bei allen Gästen auf Zustimmung.","F","«nicht immer zur Freude aller Gäste»."),
   ("Pflanzliche Gerichte sind in der Herstellung teurer als Fleischgerichte.","N","No se compara el coste."),
   ("Viele Studierendenwerke haben Schwierigkeiten, Küchenpersonal zu finden.","R","Escasez de cocineros."),
   ("Die Preise in den Mensen sind in den letzten Jahren gesunken.","F","Tuvieron que subirlos."),
   ("Nach Ansicht der Studierendenwerke sind die Zuschüsse nicht mit den Kosten gestiegen.","R","No se han adaptado."),
   ("In einigen Mensen kann man kostenlos eine zweite Portion bekommen.","R","Raciones pequeñas con repetición gratis."),
   ("Übrig gebliebene Speisen dürfen aus hygienischen Gründen nicht weitergegeben werden.","F","Se dan a instituciones sociales."),
   ("Die meisten Mensen waren während der Pandemie mehr als ein Jahr geschlossen.","N","No se dice cuánto tiempo.")],
  (["Mehr als ein Mittagessen: Die Mensa im Wandel","Mensen schließen wegen Personalmangels","Studierende verlangen mehr Fleisch"],0,"Recoge oferta, precios, desperdicio y función social. Las otras son detalles o contradicen el texto."))),
TC1(4,
 ("Lernen mit Karteikarten",
  """Karteikarten gehören zu den ältesten Lernhilfen überhaupt. (1) ___ Gerade im Sprachenlernen und in Fächern mit viel Faktenwissen sind sie bis heute verbreitet.

Ihre Wirksamkeit beruht vor allem auf zwei Prinzipien. (2) ___ Wer eine Antwort aktiv aus dem Gedächtnis abrufen muss, behält sie besser, als wenn er sie nur wiederholt liest.

Das zweite Prinzip ist die verteilte Wiederholung. (3) ___ Je sicherer eine Karte sitzt, desto größer werden die Abstände.

In den Siebzigerjahren entwickelte der Journalist Sebastian Leitner daraus ein einfaches System mit mehreren Fächern. (4) ___ Wird sie falsch beantwortet, wandert sie zurück an den Anfang.

Heute übernehmen Lernprogramme diese Aufgabe. (5) ___ Manche passen die Abstände sogar individuell an das Vergessen der Lernenden an.

Allerdings warnen Lernforscher davor, Karteikarten für alles einzusetzen. (6) ___ Wer komplexe Zusammenhänge verstehen will, braucht andere Methoden.""",
  [("Schon im 19. Jahrhundert nutzten Schüler kleine Kärtchen, um Vokabeln zu lernen.","Antigüedad; luego su uso actual."),
   ("Das erste ist der sogenannte Abrufeffekt.","Primer principio; luego su explicación."),
   ("Dabei wird der Lernstoff nicht auf einmal, sondern in wachsenden Zeitabständen wiederholt.","Define; luego distancias crecientes."),
   ("Eine richtig beantwortete Karte rückt dabei jeweils ein Fach weiter.","Contraste con «falsch … zurück»."),
   ("Sie berechnen automatisch, wann welche Karte wieder an der Reihe ist.","«Diese Aufgabe»; luego «Manche…»."),
   ("Sie eignen sich vor allem für isolierte Fakten wie Vokabeln, Daten oder Fachbegriffe.","Límite; luego «komplexe Zusammenhänge»."),],
  ["Leitner war von Beruf Lehrer an einem Gymnasium.",
   "Lernprogramme sind grundsätzlich wirksamer als Papierkarten."]),
 ("Auslandssemester",
  ["Ein Semester an einer ausländischen Hochschule gilt für viele Studierende als Höhepunkt ihres Studiums. Etwa ein Drittel der Studierenden in Deutschland verbringt im Laufe des Studiums eine studienbezogene Zeit im Ausland, sei es für ein Semester, ein Praktikum oder einen Sprachkurs. Besonders beliebt sind Spanien, Frankreich und die skandinavischen Länder; außerhalb Europas stehen die USA und Australien hoch im Kurs. Was die Zeit in der Fremde ausmacht, lässt sich in den Prospekten der Hochschulen allerdings nur unzureichend beschreiben. Da ist das erste Telefonat in der Landessprache, vor dem man sich tagelang gefürchtet hat, die Entdeckung, dass man um zehn Uhr abends zu Mittag gegessen hat, und schließlich die Erkenntnis, dass einem ausgerechnet das Brot von zu Hause fehlt.",
   "Den Großteil der Aufenthalte in Europa ermöglicht das Erasmus-Programm der EU. Teilnehmende zahlen an der Gasthochschule keine Studiengebühren und erhalten einen monatlichen Zuschuss, dessen Höhe von den Lebenshaltungskosten im Zielland abhängt. Der Zuschuss deckt die tatsächlichen Kosten allerdings selten vollständig, weshalb viele zusätzlich auf Ersparnisse oder die Unterstützung ihrer Eltern angewiesen sind. Beworben wird sich in der Regel bereits ein Jahr im Voraus, und zwar an der eigenen Hochschule, die mit ausgewählten Partnern Verträge geschlossen hat. Neben den Noten zählt dabei ein Schreiben, in dem man seine Beweggründe darlegt. Wer flexibel ist und auch weniger bekannte Orte in Betracht zieht, hat meist gute Karten, während sich um manche Hauptstädte sehr viele Bewerber drängen.",
   "Ein häufiges Ärgernis ist die Anerkennung der im Ausland erbrachten Leistungen. Zwar soll ein vor der Abreise geschlossenes Learning Agreement sicherstellen, dass belegte Kurse später angerechnet werden. In der Praxis kommt es aber immer wieder vor, dass Prüfungsämter Leistungen nicht anerkennen, weil sich Inhalte oder Umfang unterscheiden. Manche Studierende verlieren dadurch ein ganzes Semester. Ein Betroffener berichtet, sein Kurs in Statistik habe am Gastort denselben Titel getragen und dasselbe Lehrbuch verwendet wie zu Hause. Gescheitert sei die Sache an zwei Wochenstunden, die auf dem Papier fehlten. Erfahrene Koordinatorinnen empfehlen, jede Änderung des Stundenplans sofort schriftlich bestätigen zu lassen und sämtliche Unterlagen aufzubewahren, vom Kursplan bis zur Klausur.",
   "Wer ins Ausland geht, profitiert nach Einschätzung von Personalverantwortlichen in vielerlei Hinsicht. Neben Sprachkenntnissen werden vor allem Selbstständigkeit, Anpassungsfähigkeit und interkulturelle Kompetenz genannt. Studien zufolge finden ehemalige Erasmus-Studierende schneller eine Stelle, wobei unklar ist, ob dies am Auslandsaufenthalt selbst liegt oder daran, dass ohnehin besonders engagierte Studierende häufiger ins Ausland gehen. In Vorstellungsgesprächen wird gern danach gefragt, wie jemand reagiert hat, als unterwegs etwas schiefging. Wer davon erzählen kann, wie er in einer fremden Stadt innerhalb eines Tages ein neues Zimmer finden musste, hinterlässt oft mehr Eindruck als mit einer Liste besuchter Lehrveranstaltungen. Allerdings gilt auch hier, dass sich entsprechende Eigenschaften ebenso auf einer Baustelle oder im Rettungsdienst beweisen lassen.",
   "Auffällig ist, dass Studierende aus Akademikerfamilien deutlich häufiger ins Ausland gehen als Studierende, deren Eltern nicht studiert haben. Als Gründe gelten neben finanziellen Hürden auch fehlende Informationen und die Sorge, im Studium Zeit zu verlieren. Hochschulen versuchen gegenzusteuern, etwa durch gezielte Beratung und zusätzliche Stipendien für Studierende aus nichtakademischen Familien. Hinzu kommt etwas, worüber selten offen gesprochen wird: In manchen Familien war noch nie jemand länger als zwei Wochen fort, und der Gedanke, die Tochter könne ein halbes Jahr in Finnland leben, löst eher Besorgnis als Begeisterung aus. Berichte von Kommilitonen, die aus ähnlichen Verhältnissen stammen und den Schritt gewagt haben, wirken dann überzeugender als jede Broschüre."],
  [("Wo erfährt man, wovon die Höhe der Förderung abhängt?","b","Del coste de vida del país."),
   ("Wo steht, welche Fähigkeiten Arbeitgeber an Rückkehrern schätzen?","d","Autonomía, adaptación, competencia intercultural."),
   ("Wo wird beschrieben, dass sich ein Auslandsaufenthalt negativ auf die Studiendauer auswirken kann?","c","Perder un semestre."),
   ("Wo geht es um soziale Unterschiede bei der Teilnahme?","e","Hijos de universitarios van más."),
   ("Wo erfährt man, welche Länder besonders gefragt sind?","a","España, Francia, Escandinavia…"),
   ("Wo wird darauf hingewiesen, dass ein Zusammenhang nicht unbedingt eine Ursache sein muss?","d","Quizá van los más comprometidos."),]),
 ("",
  """In nahezu jedem Hörsaal sieht man sie: Laptops, Tablets und Smartphones, auf denen Studierende während der Vorlesung mitschreiben, nachschlagen – oder eben ganz anderen Dingen nachgehen. Ob digitale Geräte das Lernen fördern oder behindern, ist eine Frage, die Lehrende seit Jahren beschäftigt.

Eine viel beachtete Studie amerikanischer Psychologen kam vor einigen Jahren zu dem Ergebnis, dass Studierende, die mit der Hand mitschreiben, Inhalte besser verstehen als diejenigen, die tippen. Die Forschenden erklärten dies damit, dass Tippende dazu neigen, Vorträge wortwörtlich festzuhalten, während Handschreibende gezwungen sind, auszuwählen und zusammenzufassen. Spätere Versuche, die Studie zu wiederholen, kamen allerdings zu weniger eindeutigen Ergebnissen. Die Unterschiede fielen teilweise deutlich kleiner aus oder ließen sich gar nicht nachweisen.

Weniger umstritten ist ein anderer Befund: Wer während einer Vorlesung im Internet surft, soziale Netzwerke nutzt oder Nachrichten beantwortet, schneidet in anschließenden Tests schlechter ab. Bemerkenswert ist, dass dies auch für die Sitznachbarn gilt. In einem Experiment erzielten Studierende, die freie Sicht auf den Bildschirm eines abgelenkten Kommilitonen hatten, schlechtere Ergebnisse als andere – obwohl sie selbst gar kein Gerät benutzten.

Manche Lehrende haben daraus die Konsequenz gezogen, Laptops in ihren Veranstaltungen zu verbieten. Andere halten das für den falschen Weg. Ein Verbot benachteilige Studierende, die aus gesundheitlichen Gründen auf ein Gerät angewiesen seien, und werde der Realität einer digitalisierten Arbeitswelt nicht gerecht. Zudem lasse sich Aufmerksamkeit nicht erzwingen.

Ein Mittelweg besteht darin, Geräte gezielt in die Lehre einzubinden. Lehrende stellen während der Vorlesung Fragen, die die Studierenden über ihre Geräte anonym beantworten können. Die Ergebnisse werden sofort sichtbar und können als Ausgangspunkt für Diskussionen dienen. Erfahrungen zeigen, dass solche Elemente die Aufmerksamkeit erhöhen können – vorausgesetzt, sie werden nicht zum bloßen Selbstzweck.

Manche Hochschulen haben zudem sogenannte laptopfreie Zonen in Hörsälen eingerichtet, meist in den vorderen Reihen. Wer sich ablenkungsfrei konzentrieren möchte, kann dort Platz nehmen. Ob sich das Modell bewährt, wird derzeit an mehreren Standorten ausgewertet.""",
  [("Laut einer amerikanischen Studie verstehen Handschreibende Inhalte besser.","R","Resultado del estudio original."),
   ("Tippende fassen Vorträge nach der Studie stärker zusammen als Handschreibende.","F","Tienden a copiar literalmente."),
   ("Die Ergebnisse der amerikanischen Studie wurden später eindeutig bestätigt.","F","Repeticiones con resultados menos claros."),
   ("Die amerikanische Studie wurde an einer Elite-Universität durchgeführt.","N","No se dice dónde."),
   ("Auch Studierende ohne eigenes Gerät können durch abgelenkte Nachbarn schlechter abschneiden.","R","El experimento de la vista a la pantalla."),
   ("Manche Lehrende verbieten Laptops in ihren Veranstaltungen.","R","Consecuencia de algunos."),
   ("Kritiker meinen, ein Laptopverbot benachteilige bestimmte Studierende.","R","Por motivos de salud."),
   ("Ein Laptopverbot ist an deutschen Hochschulen rechtlich unzulässig.","N","No se habla de legalidad."),
   ("Bei Fragen über die Geräte müssen die Studierenden ihren Namen angeben.","F","Responden de forma anónima."),
   ("Digitale Abfragen erhöhen die Aufmerksamkeit in jedem Fall.","F","«können», con condición."),
   ("Laptopfreie Zonen befinden sich meist in den hinteren Reihen.","F","En las primeras filas.")],
  (["Laptops im Hörsaal: Hilfe oder Hindernis?","Handschrift macht klüger – das ist bewiesen","Hochschulen verbieten digitale Geräte"],0,"Pregunta abierta que recoge ambos lados; las otras afirman algo que el texto niega o matiza."))),
]
TELC_C1_LESEN+=[
TC1(5,
 ("Offene Wissenschaft",
  """Wissenschaftliche Erkenntnisse entstehen zu einem großen Teil mit öffentlichen Geldern. (1) ___ Wer einen Fachartikel lesen möchte, muss häufig zahlen oder hat über seine Hochschule Zugang.

Die Bewegung für „Open Access“ will das ändern. (2) ___ Inzwischen verlangen viele Förderorganisationen, dass die von ihnen finanzierten Studien offen zugänglich sind.

Das hat jedoch Folgen für das Geschäftsmodell der Fachverlage. (3) ___ Diese Gebühren können mehrere Tausend Euro pro Artikel betragen.

Kritiker sehen darin eine neue Ungerechtigkeit. (4) ___ Forschende an weniger wohlhabenden Einrichtungen oder in ärmeren Ländern können sich die Veröffentlichung dann oft nicht leisten.

Hinzu kommt das Problem sogenannter Raubverlage. (5) ___ Für Laien ist kaum zu erkennen, ob ein Artikel ernsthaft begutachtet wurde.

Als Alternative gewinnen Zeitschriften an Bedeutung, die von Hochschulen oder Fachgesellschaften selbst betrieben werden. (6) ___ Ihre Finanzierung ist allerdings oft nicht dauerhaft gesichert.""",
  [("Die Ergebnisse sind dennoch nicht immer für alle frei verfügbar.","Contraste con el dinero público; luego el ejemplo del pago."),
   ("Ihr Ziel ist es, wissenschaftliche Veröffentlichungen kostenlos im Internet bereitzustellen.","Objetivo; luego las exigencias de financiadores."),
   ("Statt die Leser zahlen zu lassen, verlangen sie nun von den Autoren Gebühren für die Veröffentlichung.","«Diese Gebühren»."),
   ("Die Kosten werden so von den Lesenden auf die Schreibenden verlagert.","Injusticia; luego quién no puede pagar."),
   ("Diese veröffentlichen gegen Bezahlung nahezu jeden Text, ohne die Qualität zu prüfen.","«Diese» = editoriales depredadoras; luego la revisión."),
   ("Bei ihnen zahlen weder Lesende noch Autoren.","Ventaja; «allerdings» la financiación."),],
  ["Die meisten Forschenden lehnen Open Access ab.",
   "Gedruckte Fachzeitschriften werden kaum noch gelesen."]),
 ("Wohnen im Studium",
  ["Die Wohnungssuche gehört für viele Studienanfänger zu den größten Herausforderungen. In begehrten Universitätsstädten wie München, Frankfurt oder Köln übersteigt die Nachfrage das Angebot bei Weitem. Zu Semesterbeginn kommen deshalb immer wieder Studierende vorübergehend in Notunterkünften, Turnhallen oder bei Bekannten unter. Für die Betroffenen beginnt das Studium damit unter denkbar ungünstigen Vorzeichen. Statt sich in Ruhe mit dem Stundenplan zu befassen, hetzen sie von einer Besichtigung zur nächsten, verschicken Dutzende Nachrichten, auf die nie eine Antwort kommt, und fallen im schlimmsten Fall auf Betrüger herein, die eine Kaution für ein Zimmer verlangen, das es gar nicht gibt.",
   "Die günstigste Wohnform sind Wohnheime der Studierendenwerke. Dort liegt die durchschnittliche Miete deutlich unter dem Marktniveau. Allerdings gibt es nur für etwa jeden zehnten Studierenden einen Platz, und die Wartelisten sind lang. Bund und Länder haben deshalb Programme aufgelegt, um neue Wohnheimplätze zu schaffen und bestehende zu sanieren. Der Komfort hält sich in älteren Häusern freilich in Grenzen. Zwölf Quadratmeter, ein Schreibtisch, ein Bett und eine Küche, die man sich mit der halben Etage teilt: Für den einen ist das eine Zumutung, für die andere der Ort, an dem sie Freunde fürs Leben gefunden hat. An kaum einer anderen Adresse wird vermutlich in so vielen Sprachen darüber verhandelt, wer den Müll hinunterbringt.",
   "Am weitesten verbreitet ist die Wohngemeinschaft. Sie ist nicht nur günstiger als eine eigene Wohnung, sondern bietet auch Anschluss, was gerade für Studierende, die neu in einer Stadt sind, wichtig sein kann. Wer sich auf ein WG-Zimmer bewirbt, muss sich allerdings oft einem sogenannten WG-Casting stellen, bei dem die Mitbewohner unter zahlreichen Interessenten auswählen. Nicht selten sitzen dabei zwanzig Leute an einem Abend nacheinander am selben Küchentisch, erzählen von ihren Hobbys und versuchen, möglichst entspannt zu wirken. Ob man am Ende eingeladen wird, einzuziehen, hängt mitunter von Kleinigkeiten ab, einem gemeinsamen Lieblingsfilm etwa oder der Bereitschaft, sich mit der Katze zu arrangieren. Wer häufiger abgelehnt wird, sollte das nicht persönlich nehmen.",
   "In den letzten Jahren sind in vielen Städten private Anbieter auf den Markt gekommen, die möblierte Apartments speziell für Studierende vermieten. Diese bieten oft Extras wie Fitnessräume oder Gemeinschaftsküchen, sind aber deutlich teurer als Wohnheime. Mieterschutzorganisationen kritisieren, dass die Verträge mitunter kurze Laufzeiten und hohe Nebenkosten vorsehen. Mit bunten Möbeln, Dachterrasse und schnellem Internet richten sich die Häuser erkennbar an ein zahlungskräftiges Publikum. Häufig sind es die Eltern, die überweisen, oder Gäste aus dem Ausland, die sich von zu Hause aus kein Bild von der Lage auf dem Markt machen können und froh sind, dass die Buchung mit wenigen Klicks erledigt ist. Wer länger bleiben will, rechnet meist noch einmal nach.",
   "Eine eher ungewöhnliche Lösung ist das Modell „Wohnen für Hilfe“. Dabei überlassen ältere Menschen oder Familien Studierenden ein Zimmer, wofür diese statt Miete Unterstützung im Alltag leisten, etwa beim Einkaufen, im Garten oder bei der Kinderbetreuung. Als Faustregel gilt eine Stunde Hilfe pro Monat und Quadratmeter Wohnfläche. Die Vermittlung übernehmen meist Studierendenwerke oder Seniorenbüros. Ob ein solches Arrangement gelingt, steht und fällt mit der gegenseitigen Rücksichtnahme. Eine pensionierte Richterin aus Freiburg, bei der seit drei Jahren ein Maschinenbaustudent lebt, sagt, sie habe sich anfangs vor lauter Musik gefürchtet. Inzwischen sei es eher so, dass er sich über ihr Radio beklage. Pflegeleistungen sind ausdrücklich ausgeschlossen, und vor dem Einzug wird meist eine Probezeit vereinbart."],
  [("Wo erfährt man, wie das Verhältnis von Leistung und Wohnraum berechnet wird?","e","Una hora por metro cuadrado."),
   ("Wo steht, dass Studierende zu Semesterbeginn manchmal provisorisch untergebracht werden?","a","Albergues, gimnasios."),
   ("Wo wird Kritik an Vertragsbedingungen geäußert?","d","Plazos cortos y gastos altos."),
   ("Wo erfährt man, wie hoch der Anteil der Studierenden mit Wohnheimplatz ist?","b","Uno de cada diez."),
   ("Wo wird ein Auswahlverfahren unter Bewerbern beschrieben?","c","WG-Casting."),
   ("Wo steht, dass der Staat in Wohnheime investiert?","b","Programas de Bund y Länder."),]),
 ("",
  """Mehr als jeder vierte Studierende in Deutschland bricht sein Bachelorstudium ab. In manchen Fächern, etwa in Mathematik oder den Ingenieurwissenschaften, ist es sogar fast jeder zweite. Diese Zahlen werden in der Öffentlichkeit häufig als Zeichen eines Versagens gedeutet – des Bildungssystems, der Hochschulen oder der Studierenden selbst. Doch eine genauere Betrachtung zeigt, dass das Bild vielschichtiger ist.

Zunächst einmal ist nicht jeder Abbruch ein Scheitern. Viele, die ihr Studium beenden, beginnen anschließend eine Berufsausbildung und sind damit oft sehr zufrieden. Andere wechseln an eine andere Hochschule oder in ein anderes Fach, was in vielen Statistiken ebenfalls nicht als Abbruch, sondern als Wechsel erfasst wird. Wer dagegen das Hochschulsystem ganz verlässt, tut dies meist aus mehreren Gründen zugleich.

Als häufigster Grund werden Leistungsprobleme genannt, also das Gefühl, den Anforderungen nicht gewachsen zu sein. Dahinter verbergen sich allerdings oft falsche Vorstellungen über das Studium. Wer etwa Informatik wählt, weil er gern am Computer spielt, ist von der Mathematik in den ersten Semestern nicht selten überrascht. Ein zweiter wichtiger Faktor ist die mangelnde Motivation, die häufig daraus resultiert, dass das Fach nicht den eigenen Interessen entspricht. Finanzielle Schwierigkeiten spielen ebenfalls eine Rolle, vor allem dann, wenn Studierende viel neben dem Studium arbeiten müssen.

Die meisten Abbrüche erfolgen in den ersten beiden Studienjahren. Hochschulen setzen deshalb verstärkt auf Maßnahmen in der Studieneingangsphase. Dazu gehören Vorkurse, in denen Schulwissen aufgefrischt wird, Tutorien in kleinen Gruppen und Mentoringprogramme, bei denen ältere Studierende Neulinge begleiten. Einige Hochschulen nutzen zudem Daten über Prüfungsergebnisse, um gefährdete Studierende frühzeitig zu erkennen und ihnen Beratung anzubieten. Datenschützer sehen solche Frühwarnsysteme allerdings kritisch.

Wirksamer noch als Unterstützung nach Studienbeginn könnte eine bessere Orientierung davor sein. Online-Selbsttests, Schnupperstudien und Beratungsgespräche sollen Studieninteressierten helfen, ein Fach zu wählen, das zu ihren Fähigkeiten und Interessen passt. Untersuchungen zeigen, dass Studierende, die sich vor der Einschreibung gründlich informiert haben, seltener abbrechen.

Fachleute plädieren dafür, Studienabbrüche zu entstigmatisieren. Wer früh erkennt, dass ein Studium nicht das Richtige ist, und einen anderen Weg einschlägt, habe nicht versagt, sondern eine vernünftige Entscheidung getroffen. Problematisch sei vor allem ein später Abbruch nach vielen Semestern, weil dann wertvolle Zeit verloren gegangen sei.""",
  [("In Mathematik bricht fast die Hälfte der Studierenden das Bachelorstudium ab.","R","«fast jeder zweite»."),
   ("Viele Studienabbrecher machen danach eine Berufsausbildung.","R","Y suelen estar satisfechos."),
   ("Ein Fachwechsel wird in vielen Statistiken als Abbruch gezählt.","F","Se registra como cambio."),
   ("Leistungsprobleme hängen oft mit falschen Erwartungen an das Studium zusammen.","R","Ejemplo de informática."),
   ("Frauen brechen ihr Studium häufiger ab als Männer.","N","No se compara por sexo."),
   ("Die meisten Abbrüche geschehen in den letzten Semestern.","F","En los dos primeros años."),
   ("In Mentoringprogrammen begleiten Professoren die neuen Studierenden.","F","Estudiantes mayores."),
   ("Datenschützer begrüßen Frühwarnsysteme ausdrücklich.","F","Los ven con crítica."),
   ("Gründliche Information vor dem Studium verringert das Abbruchrisiko.","R","Abandonan menos."),
   ("Online-Selbsttests sind an allen Hochschulen verpflichtend.","N","No se dice que sean obligatorios."),
   ("Fachleute halten einen frühen Abbruch für weniger problematisch als einen späten.","R","Lo problemático es el tardío.")],
  (["Studienabbruch: Nicht immer ein Scheitern","Hochschulen verlieren die Hälfte ihrer Studierenden","Abbrecher finden keine Arbeit"],0,"Idea central matizada; las otras generalizan o contradicen."))),
TC1(6,
 ("Der Wert der Stille",
  """In Bibliotheken herrscht traditionell Ruhe. (1) ___ Viele Hochschulbibliotheken haben in den letzten Jahren deshalb ihre Räume neu gestaltet.

Neben klassischen Lesesälen gibt es nun Gruppenarbeitsräume, Lounges und Cafés. (2) ___ Die Bibliothek wird damit zu einem Ort, an dem nicht nur gelesen, sondern auch diskutiert und gearbeitet wird.

Doch die Veränderung hat eine Kehrseite. (3) ___ Wer konzentriert schreiben oder lernen will, findet in manchen Häusern kaum noch einen ruhigen Platz.

Einige Bibliotheken haben darauf mit einem Zonenkonzept reagiert. (4) ___ In den Ruhezonen sind selbst Flüstern und Tastaturgeräusche unerwünscht.

Die Nachfrage nach solchen Bereichen ist erstaunlich hoch. (5) ___ Offenbar suchen gerade Studierende, die zu Hause wenig Platz haben oder in einer lauten WG wohnen, gezielt nach Ruhe.

Bibliotheken stehen damit vor einer Doppelaufgabe. (6) ___ Gelingt beides, wird die Bibliothek zu einem der wichtigsten Lernorte der Hochschule.""",
  [("Doch das Lernverhalten der Studierenden hat sich verändert.","Introduce el cambio; luego «deshalb»."),
   ("Hier darf gesprochen, gegessen und gemeinsam gelernt werden.","Describe los nuevos espacios."),
   ("Mit den neuen Angeboten ist auch der Geräuschpegel gestiegen.","Lado negativo; luego quien quiere concentrarse."),
   ("Dabei werden Bereiche für Gruppenarbeit klar von stillen Zonen getrennt.","Concepto; luego las zonas de silencio."),
   ("In der Prüfungszeit sind die stillen Plätze oft schon morgens vollständig belegt.","Prueba de la demanda; luego la explicación."),
   ("Sie müssen Raum für Austausch bieten und zugleich Orte der Konzentration bleiben.","Doble tarea; «beides»."),],
  ["Gedruckte Bücher werden in Bibliotheken kaum noch ausgeliehen.",
   "In Gruppenarbeitsräumen ist Essen grundsätzlich verboten."]),
 ("Ehrenamt an der Hochschule",
  ["An deutschen Hochschulen engagieren sich zahlreiche Studierende ehrenamtlich, sei es in der Studierendenvertretung, in Fachschaften, Hochschulgruppen oder sozialen Projekten. Genaue Zahlen gibt es nicht, Umfragen deuten aber darauf hin, dass etwa ein Viertel der Studierenden neben dem Studium in irgendeiner Form aktiv ist. Dabei fällt das, was unter diesen Begriff gefasst wird, höchst unterschiedlich aus. Die eine übersetzt einmal im Monat für Geflüchtete, der andere verbringt jeden freien Abend im Keller des Campusradios. Manche probieren über die Jahre hinweg verschiedene Gruppen aus, andere bleiben einer einzigen Theatertruppe treu, bis sie die Hochschule verlassen, und kehren sogar danach noch zu den Premieren zurück.",
   "Die Fachschaften sind für viele die erste Anlaufstelle. Sie organisieren die Einführungswochen für Erstsemester, sammeln alte Klausuren, die zur Prüfungsvorbereitung genutzt werden können, und vertreten die Interessen der Studierenden ihres Fachs gegenüber den Lehrenden. Viele Studierende kommen über die Erstsemesterwoche zum ersten Mal mit der Fachschaft in Kontakt und bleiben dann dabei. Der Raum, in dem sie untergebracht sind, ist an vielen Instituten leicht zu erkennen: an einem durchgesessenen Sofa, einer Kaffeemaschine unbestimmten Alters und einer Tür, die fast immer offen steht. Hier erfährt man, bei wem sich ein Seminar lohnt, welches Formular wohin gehört und dass andere vor dem ersten Referat genauso nervös waren. In keinem Vorlesungsverzeichnis ließe sich das nachlesen.",
   "Das Engagement in den Gremien der akademischen Selbstverwaltung ist dagegen weniger bekannt. In Senaten und Fakultätsräten haben Studierende Sitz und Stimme, auch wenn sie in der Regel in der Minderheit sind. Die Wahlbeteiligung bei den Hochschulwahlen ist allerdings oft gering und liegt vielerorts bei unter zwanzig Prozent, was die Legitimität der Vertretung schwächt. Vielen Kommilitonen ist schlicht nicht bekannt, worüber dort entschieden wird, nämlich über neue Professuren ebenso wie über den Aufbau von Studiengängen oder die Verteilung von Geldern. Die Sitzungen dauern lange, die Unterlagen sind umfangreich, und die Sprache erinnert eher an ein Amt als an einen Hörsaal. Wer durchhält, lernt allerdings eine Hochschule von einer Seite kennen, die anderen verborgen bleibt.",
   "Viele Engagierte berichten, dass sie durch ihre Tätigkeit wertvolle Fähigkeiten erworben haben: Sitzungen leiten, Kompromisse aushandeln, Projekte planen. Arbeitgeber schätzen solche Erfahrungen, zumal sie im Lebenslauf zeigen, dass jemand Verantwortung übernommen hat. Einige Hochschulen stellen inzwischen Zertifikate über ehrenamtliches Engagement aus. Eine ehemalige Sprecherin des Studierendenparlaments, die heute eine kleine Firma leitet, erinnert sich vor allem an eine Nacht, in der drei verfeindete Gruppen bis halb vier über einen Haushalt stritten. Damals habe sie gelernt, wann man reden und wann man besser Pizza bestellen sollte. Kein Seminar habe sie so gut auf schwierige Gespräche vorbereitet.",
   "Gleichzeitig klagen viele Gruppen über Nachwuchsmangel. Die Studiengänge seien seit der Bologna-Reform so verschult und eng getaktet, dass kaum noch Zeit für Engagement bleibe, heißt es. Hinzu kommt, dass viele Studierende neben dem Studium arbeiten müssen. Manche Hochschulen erlauben deshalb, dass ehrenamtliches Engagement in begrenztem Umfang mit Leistungspunkten angerechnet wird. Erfolgreich sind am ehesten noch Gruppen, die überschaubare Aufgaben anbieten. Statt zu fragen, wer den Vorsitz übernehmen möchte, suchen sie jemanden, der für ein einziges Konzert die Plakate gestaltet. Wer auf diese Weise hineinschnuppert, übernimmt später mitunter doch noch mehr. Mit Bitten, Appellen und Vorwürfen, das zeigt die Erfahrung, lässt sich dagegen niemand locken."],
  [("Wo erfährt man, wie hoch die Beteiligung an Hochschulwahlen ist?","c","Menos del 20 %."),
   ("Wo steht, wie viele Studierende sich ungefähr engagieren?","a","Un cuarto."),
   ("Wo wird erklärt, warum es schwierig ist, neue Mitglieder zu gewinnen?","e","Planes de estudio apretados y trabajo."),
   ("Wo wird eine praktische Hilfe zur Vorbereitung auf Prüfungen erwähnt?","b","Exámenes antiguos."),
   ("Wo erfährt man, dass Engagement für die spätere Bewerbung nützlich sein kann?","d","Los empleadores lo valoran."),
   ("Wo steht, dass Engagement teilweise im Studium angerechnet werden kann?","e","Créditos."),]),
 ("",
  """Die Digitalisierung hat die Wissenschaft in vielerlei Hinsicht verändert. Eine der weitreichendsten Entwicklungen betrifft den Umgang mit Forschungsdaten. Messwerte, Umfrageergebnisse, Bilder und Textsammlungen werden heute in großen Mengen digital erzeugt und gespeichert. Damit stellt sich die Frage, was mit diesen Daten nach Abschluss eines Projekts geschieht.

Lange Zeit lagen solche Daten auf den Rechnern einzelner Forschender oder in Schubladen von Instituten. Verließ eine Doktorandin die Universität, gingen ihre Daten nicht selten verloren. Für die Wissenschaft ist das in doppelter Hinsicht problematisch. Zum einen lassen sich Ergebnisse nicht überprüfen, wenn die zugrunde liegenden Daten nicht mehr verfügbar sind. Zum anderen bleibt ein großes Potenzial ungenutzt, denn viele Datensätze könnten auch für andere Fragestellungen wertvoll sein.

Unter dem Stichwort „FAIR-Prinzipien“ haben sich deshalb internationale Standards etabliert. Daten sollen auffindbar, zugänglich, kompatibel und wiederverwendbar sein. Viele Förderorganisationen verlangen inzwischen, dass Forschende schon im Antrag einen sogenannten Datenmanagementplan vorlegen, in dem sie beschreiben, wie Daten gespeichert, dokumentiert und gegebenenfalls geteilt werden sollen. In Deutschland baut eine nationale Initiative seit einigen Jahren eine fachübergreifende Infrastruktur für Forschungsdaten auf.

In der Praxis stößt die Umsetzung allerdings auf Hindernisse. Die sorgfältige Dokumentation von Daten kostet Zeit, die in Projekten selten eingeplant ist. Zudem wird sie in der wissenschaftlichen Karriere kaum belohnt: Wer einen Datensatz aufbereitet und veröffentlicht, bekommt dafür in der Regel deutlich weniger Anerkennung als für einen Fachartikel. Manche Forschende befürchten außerdem, dass andere mit ihren Daten Ergebnisse veröffentlichen, bevor sie selbst dazu gekommen sind.

Besondere Herausforderungen ergeben sich bei personenbezogenen Daten, etwa aus medizinischen Studien oder Interviews. Hier muss der Schutz der Teilnehmenden gewährleistet sein. Daten können zwar anonymisiert werden, doch gerade bei umfangreichen Datensätzen lässt sich oft nicht völlig ausschließen, dass Personen durch die Verknüpfung verschiedener Merkmale identifiziert werden. Für solche Fälle werden Modelle entwickelt, bei denen Forschende nur unter bestimmten Bedingungen und in geschützten Umgebungen Zugang erhalten.

Fachleute sind sich einig, dass ein Kulturwandel nötig ist. Daten müssten als eigenständige wissenschaftliche Leistung anerkannt werden, etwa indem sie zitierfähig gemacht und bei Berufungen berücksichtigt werden. Erste Schritte in diese Richtung sind gemacht; bis sich die Praxis flächendeckend ändert, wird es aber wohl noch dauern.""",
  [("Früher gingen Forschungsdaten manchmal verloren, wenn Forschende die Hochschule verließen.","R","Ejemplo de la doctoranda."),
   ("Nicht mehr verfügbare Daten erschweren die Überprüfung von Ergebnissen.","R","Primer problema."),
   ("Die FAIR-Prinzipien wurden von der Europäischen Union verabschiedet.","N","No se dice quién los aprobó."),
   ("Viele Förderer verlangen bereits bei der Antragstellung Angaben zum Umgang mit Daten.","R","Plan de gestión de datos."),
   ("Die Dokumentation von Daten ist in Projekten meist großzügig eingeplant.","F","Rara vez se planifica el tiempo."),
   ("Für veröffentlichte Datensätze erhalten Forschende ebenso viel Anerkennung wie für Artikel.","F","Mucho menos."),
   ("Manche Forschende fürchten, dass andere ihnen mit ihren eigenen Daten zuvorkommen.","R","Publicar antes que ellos."),
   ("Anonymisierte Daten schließen eine Identifizierung von Personen immer aus.","F","No siempre se puede excluir."),
   ("Bei sensiblen Daten wird an Modellen mit kontrolliertem Zugang gearbeitet.","R","Entornos protegidos."),
   ("Die nationale Forschungsdateninfrastruktur ist bereits vollständig aufgebaut.","F","Se construye «seit einigen Jahren»; el cambio tardará."),
   ("Die nationale Initiative wird vom Bundesforschungsministerium finanziert.","N","No se dice quién la financia.")],
  (["Forschungsdaten: Ein Schatz, der gehoben werden will","Wissenschaftler verweigern das Teilen von Daten","Datenschutz verhindert jede Forschung"],0,"Valor y retos de los datos; las otras exageran."))),
]
TELC_C1_LESEN+=[
TC1(7,
 ("Prüfungsangst",
  """Kurz vor einer wichtigen Prüfung nervös zu sein, ist völlig normal. (1) ___ Ein gewisses Maß an Anspannung steigert sogar die Leistungsfähigkeit.

Problematisch wird es, wenn die Angst überhandnimmt. (2) ___ Manche Betroffene können nachts nicht schlafen, andere erleben in der Prüfung regelrechte Blackouts.

Psychologische Beratungsstellen an Hochschulen berichten von einer wachsenden Nachfrage. (3) ___ Als mögliche Gründe nennen sie den gestiegenen Leistungsdruck und die Sorge um die berufliche Zukunft.

Die Ursachen der Angst liegen häufig in bestimmten Denkmustern. (4) ___ Wer etwa glaubt, bei einer schlechten Note sei sein ganzes Studium gescheitert, setzt sich selbst unter enormen Druck.

In Workshops lernen Studierende deshalb, solche Gedanken zu erkennen und zu hinterfragen. (5) ___ Hinzu kommen Entspannungstechniken und Tipps zur Zeitplanung.

Wichtig sei auch, die Prüfungssituation vorher zu üben. (6) ___ Wer weiß, was ihn erwartet, geht entspannter in die eigentliche Prüfung.""",
  [("Schließlich steht viel auf dem Spiel.","Justifica lo normal; luego «sogar»."),
   ("Dann kann sie körperliche und geistige Reaktionen hervorrufen, die das Lernen behindern.","Concreta «überhandnehmen»; luego los ejemplos."),
   ("Immer mehr Studierende suchen dort Hilfe wegen Prüfungsangst.","Concreta la demanda; luego los motivos."),
   ("Oft werden die Folgen eines Misserfolgs stark überschätzt.","Patrón de pensamiento; luego el ejemplo."),
   ("Dabei geht es darum, übertriebene Befürchtungen durch realistische Einschätzungen zu ersetzen.","«Dabei» = en ese trabajo; luego «Hinzu kommen»."),
   ("Probeklausuren unter realistischen Bedingungen können dabei helfen.","Ejemplo de práctica; luego quien sabe qué le espera."),],
  ["Prüfungsangst tritt nur bei schlechten Studierenden auf.",
   "Viele Hochschulen haben mündliche Prüfungen abgeschafft."]),
 ("Bibliotheken nach Mitternacht",
  ["Immer mehr Hochschulbibliotheken in Deutschland haben ihre Öffnungszeiten ausgeweitet. Einige sind inzwischen rund um die Uhr geöffnet, andere zumindest bis Mitternacht und auch am Wochenende. Die Nachfrage ist groß: Besonders in den Prüfungsphasen sind die Arbeitsplätze auch abends und nachts gut besetzt. Wer um halb elf durch die Glasfront blickt, sieht konzentrierte Gesichter im Schein der Leselampen, Thermoskannen unter den Tischen und hier und da jemanden, der den Kopf für ein paar Minuten auf ein dickes Lehrbuch gelegt hat. Einige Stammgäste sitzen seit Semestern am selben Platz und grüßen einander mit einem Nicken, ohne je ein Wort gewechselt zu haben.",
   "Möglich wurden die langen Öffnungszeiten vor allem durch technische Neuerungen. Bücher werden mit Funkchips ausgestattet, sodass Nutzerinnen und Nutzer sie an Automaten selbst ausleihen und zurückgeben können. In den Abend- und Nachtstunden ist deshalb kein bibliothekarisches Fachpersonal mehr erforderlich; anwesend ist meist nur ein Wachdienst. Auch der Zutritt wird elektronisch geregelt. Nach einer bestimmten Uhrzeit öffnet sich die Tür nur noch, wenn man seinen Studierendenausweis an ein Lesegerät hält. Was früher Karteikarten und Stempel erforderte, lässt sich so in wenigen Sekunden erledigen. In der Anfangszeit kam es freilich vor, dass die Alarmanlage anschlug, weil jemand sein eigenes Buch in der Tasche hatte.",
   "Nicht alle sehen die Entwicklung positiv. Personalvertretungen befürchten, dass Automatisierung langfristig Stellen kostet. Zudem sei die Beratung durch Fachleute, etwa bei der Literaturrecherche, nachts nicht verfügbar. Gerade Studienanfänger, die mit wissenschaftlichem Arbeiten noch wenig vertraut sind, seien aber auf diese Unterstützung angewiesen. Eine Bibliothekarin mit dreißig Jahren Berufserfahrung gibt zu bedenken, dass viele Fragen erst im Gespräch entstünden. Jemand suche ein bestimmtes Buch, und nach fünf Minuten stelle sich heraus, dass er eigentlich ein ganz anderes brauche. Eine Maschine gebe heraus, was man verlange, nicht das, was einem weiterhelfe. Sie selbst wünsche sich deshalb, dass am Tag mehr Zeit für solche Gespräche bleibe.",
   "Für die Studierenden bieten die langen Öffnungszeiten vor allem Flexibilität. Wer tagsüber arbeitet oder Kinder betreut, kann abends ungestört lernen. Allerdings warnen Gesundheitsexperten davor, das Lernen regelmäßig in die Nacht zu verlegen. Schlafmangel beeinträchtige das Gedächtnis und könne den Lernerfolg zunichtemachen. Manche schätzen darüber hinaus die besondere Stimmung. Während zu Hause die Mitbewohner feiern oder der Fernseher läuft, gibt es hier nichts, was einen ablenken könnte. Eine Jurastudentin meint, es helfe ihr, andere arbeiten zu sehen, selbst wenn sie niemanden kenne. Allein am Küchentisch hätte sie längst aufgegeben und eine Serie eingeschaltet.",
   "Die Kosten für die erweiterten Öffnungszeiten sind nicht unerheblich. Neben dem Wachdienst fallen Ausgaben für Strom, Heizung und Reinigung an. Einige Bundesländer haben daher Sonderprogramme aufgelegt, um die Bibliotheken zu unterstützen. Andernorts finanzieren die Hochschulen die Verlängerung aus Mitteln, die eigentlich für die Verbesserung der Lehre gedacht sind. Ob sich der Aufwand lohnt, wird deshalb regelmäßig überprüft. Gezählt wird dabei nicht nur, wie viele Personen das Gebäude betreten, sondern auch, wie lange sie bleiben. An einem Standort stellte sich heraus, dass sich zwischen drei und sechs Uhr morgens im Durchschnitt vier Personen auf fünf Stockwerke verteilten. Seither wird dort nur noch ein einziger Lesesaal beheizt."],
  [("Wo erfährt man, wer nachts in der Bibliothek anwesend ist?","b","Solo un servicio de vigilancia."),
   ("Wo wird vor gesundheitlichen Folgen gewarnt?","d","Falta de sueño."),
   ("Wo steht, wie die verlängerten Öffnungszeiten finanziert werden?","e","Programas especiales o fondos para docencia."),
   ("Wo wird die Sorge um Arbeitsplätze geäußert?","c","La automatización cuesta puestos."),
   ("Wo erfährt man, für welche Gruppe die Abendöffnung besonders praktisch ist?","d","Quien trabaja o cuida niños."),
   ("Wo steht, wann die Nachfrage besonders groß ist?","a","En épocas de exámenes."),]),
 ("",
  """Seit der Bologna-Reform, die vor gut zwei Jahrzehnten die europäischen Studiensysteme vereinheitlichen sollte, sind Bachelor und Master in Deutschland die Regel. Die alten Diplom- und Magisterstudiengänge sind weitgehend verschwunden. Ziel der Reform war es unter anderem, Studienabschlüsse europaweit vergleichbar zu machen, die Mobilität der Studierenden zu fördern und die Studienzeiten zu verkürzen.

Die Bilanz fällt gemischt aus. Unbestritten ist, dass die Studiengänge stärker strukturiert sind. Module mit festgelegten Inhalten und Leistungspunkten geben einen klaren Rahmen vor. Was die einen als Orientierungshilfe schätzen, kritisieren andere als „Verschulung“. Statt sich nach eigenen Interessen in ein Fach zu vertiefen, hätten Studierende heute kaum noch Freiräume, beklagen insbesondere Vertreter der Geisteswissenschaften.

Auch das Ziel der Mobilität wurde nur teilweise erreicht. Zwar ist der Anteil der Studierenden, die einen Teil ihres Studiums im Ausland verbringen, gestiegen. Doch gerade die straffe Struktur des Bachelorstudiums erschwert es, ein Auslandssemester einzuplanen, ohne das Studium zu verlängern. Probleme bei der Anerkennung von Leistungen kommen hinzu.

Ein besonderes Problem stellt der Bachelor als Berufsabschluss dar. Ursprünglich sollte er für die Mehrheit der Studierenden der Regelabschluss sein, mit dem sie in den Beruf einsteigen. Tatsächlich nimmt jedoch an Universitäten ein großer Teil der Bachelorabsolventen direkt im Anschluss ein Masterstudium auf. Viele empfinden den Bachelor allein als nicht ausreichend, und in manchen Berufsfeldern, etwa im Lehramt, ist der Master ohnehin Voraussetzung.

Was die Studiendauer betrifft, so ist das Bild uneinheitlich. Die Regelstudienzeit von Bachelor und Master zusammen entspricht in etwa der der früheren Diplomstudiengänge. Viele Studierende überschreiten sie allerdings, sei es wegen eines Nebenjobs, eines Auslandsaufenthalts oder eines Fachwechsels.

Inzwischen wird an vielen Hochschulen versucht, die Schwächen der Reform zu korrigieren. Prüfungslasten werden reduziert, Wahlbereiche ausgebaut und Mobilitätsfenster geschaffen, also Semester, in denen ein Auslandsaufenthalt ohne Zeitverlust möglich sein soll. Eine Rückkehr zu den alten Abschlüssen fordert dagegen kaum noch jemand.""",
  [("Zu den Zielen der Bologna-Reform gehörte, Studienzeiten zu verkürzen.","R","Entre los objetivos."),
   ("Diplomstudiengänge gibt es in Deutschland überhaupt nicht mehr.","F","«weitgehend verschwunden», no del todo."),
   ("Alle Beteiligten bewerten die stärkere Struktur der Studiengänge negativ.","F","Unos la valoran como orientación."),
   ("Vor allem in den Geisteswissenschaften wird die Verschulung kritisiert.","R","«insbesondere»."),
   ("Der Anteil der Studierenden mit Auslandsaufenthalt ist gesunken.","F","Ha aumentado."),
   ("Die meisten Auslandssemester werden in Großbritannien verbracht.","N","No se mencionan destinos."),
   ("Viele Universitätsabsolventen mit Bachelor schließen direkt einen Master an.","R","Gran parte."),
   ("Im Lehramt reicht ein Bachelorabschluss für den Berufseinstieg.","F","Se exige el máster."),
   ("Die Regelstudienzeit von Bachelor und Master ist deutlich kürzer als die des Diploms.","F","Aproximadamente igual."),
   ("Mobilitätsfenster sollen Auslandsaufenthalte ohne Zeitverlust ermöglichen.","R","Definición en el texto."),
   ("Bachelorabsolventen verdienen beim Berufseinstieg weniger als Masterabsolventen.","N","No se habla de sueldos.")],
  (["Zwei Jahrzehnte Bologna: Eine gemischte Bilanz","Bologna-Reform endgültig gescheitert","Das Diplom kehrt zurück"],0,"Balance con luces y sombras."))),
]
TELC_C1_LESEN+=[
TC1(8,
 ("Wissenschaft auf der Bühne",
  """Ein Abend im Club, auf der Bühne steht eine Biologin und erklärt in zehn Minuten, warum Ameisen nie im Stau stehen. (1) ___ Science Slams, bei denen Forschende ihre Arbeit möglichst unterhaltsam präsentieren, sind seit Jahren ausverkauft.

Das Prinzip ist einfach. (2) ___ Am Ende entscheidet das Publikum, wer am besten erklärt hat.

Für die Forschenden sind die Auftritte eine Herausforderung. (3) ___ Fachbegriffe, Fußnoten und Einschränkungen, die in wissenschaftlichen Vorträgen selbstverständlich sind, müssen weitgehend wegfallen.

Kritiker bemängeln genau diesen Punkt. (4) ___ Wissenschaft lebe aber gerade von der Vorsicht, mit der Ergebnisse formuliert werden.

Befürworter halten dagegen, dass ein Slam keine Vorlesung ersetzen soll. (5) ___ Wer einmal neugierig geworden sei, werde sich vielleicht auch eingehender mit einem Thema beschäftigen.

Manche Hochschulen bieten inzwischen Kurse an, in denen Nachwuchsforschende das Präsentieren üben. (6) ___ Schließlich gehört es zunehmend zu den Erwartungen an Wissenschaftler, ihre Arbeit auch Laien zu vermitteln.""",
  [("Das Publikum lacht, staunt und applaudiert.","Reacción; luego la generalización."),
   ("Mehrere Vortragende haben jeweils eine feste Zeit, um ihr Forschungsthema vorzustellen.","Concreta el principio; luego vota el público."),
   ("Sie müssen komplexe Inhalte so vereinfachen, dass sie ohne Vorwissen verständlich sind.","Reto; luego lo que sobra."),
   ("Um zu unterhalten, würden Ergebnisse oft zugespitzt oder vereinfacht dargestellt.","Crítica; luego «aber» la cautela."),
   ("Ziel sei es vielmehr, Interesse an Forschung zu wecken.","Objetivo; luego la curiosidad."),
   ("Der Science Slam dient dabei oft als Übungsfeld.","Contexto de los cursos; luego «Schließlich»."),],
  ["Die meisten Science Slams finden in Universitätshörsälen statt.",
   "Für einen Sieg beim Science Slam gibt es hohe Preisgelder."]),
 ("Gendergerechte Sprache an Hochschulen",
  ["Kaum ein sprachliches Thema wird in Deutschland so leidenschaftlich diskutiert wie das sogenannte Gendern. Gemeint ist der Versuch, durch sprachliche Formen wie das Gendersternchen, den Doppelpunkt oder Doppelnennungen wie „Studentinnen und Studenten“ alle Geschlechter sichtbar zu machen. Befürworter argumentieren, dass das generische Maskulinum Frauen und nichtbinäre Menschen sprachlich ausblende. Gegner halten dem entgegen, dass mit der grammatischen Form nichts über das Geschlecht der gemeinten Personen ausgesagt werde und Texte durch die neuen Schreibweisen unnötig schwerfällig würden. Dass die Debatte oft hitzig verläuft, hat damit zu tun, dass es um weit mehr geht als um Endungen, nämlich um Fragen von Anerkennung, Gewohnheit und Bevormundung.",
   "An vielen Hochschulen gibt es Leitfäden zur geschlechtergerechten Sprache. Diese haben in der Regel empfehlenden Charakter und richten sich vor allem an die Verwaltung, etwa bei Formularen und offiziellen Schreiben. Verpflichtend für Studierende sind sie meist nicht. Dennoch berichten einige Studierende, sie hätten den Eindruck, Lehrende würden die Verwendung gendergerechter Sprache in Hausarbeiten erwarten. In der Praxis geht es dabei oft unspektakulär zu. Statt „Teilnehmer“ heißt es dann „Teilnehmende“, statt „Rednerpult“ einfach „Pult“, und in E-Mails wird der vollständige Name verwendet, wenn unklar ist, wie jemand angesprochen werden möchte. Viele dieser Vorschläge fallen beim Lesen kaum auf. Diskutiert wird meist nur über die wenigen Fälle, die ins Auge springen.",
   "Ob Punktabzüge für nicht gegenderte Arbeiten zulässig sind, ist rechtlich umstritten. Juristen weisen darauf hin, dass bewertet werden müsse, was in der Prüfungsordnung festgelegt sei. Sprachliche Vorlieben einzelner Lehrender dürften dagegen keine Rolle spielen. Einige Hochschulen haben deshalb ausdrücklich klargestellt, dass die Wahl der Sprachform keinen Einfluss auf die Note haben darf. Für beide Seiten ist es ratsam, solche Fragen zu klären, bevor die ersten Seiten geschrieben sind. Eine Dozentin für Geschichte hat dafür einen einfachen Satz in ihren Seminarplan aufgenommen: Man möge sich für eine Schreibweise entscheiden und sie durchhalten. Seitdem sei das Thema bei ihr erledigt, und man könne wieder über das Mittelalter reden.",
   "Der Rat für deutsche Rechtschreibung, der über die amtliche Rechtschreibung wacht, hat Sonderzeichen wie das Gendersternchen bislang nicht in das amtliche Regelwerk aufgenommen. Er betont zugleich, dass allen Menschen mit geschlechtergerechter Sprache begegnet werden solle, sieht aber die Verständlichkeit und Vorlesbarkeit von Texten durch Sonderzeichen beeinträchtigt. Zur Begründung wird unter anderem auf Menschen verwiesen, die Deutsch erst lernen oder denen das Lesen schwerfällt. In dem Gremium sitzen Fachleute aus mehreren deutschsprachigen Ländern, die ihre Empfehlungen in regelmäßigen Abständen überprüfen. Entschieden wird dabei nicht über richtiges Denken, wie es in einem Kommentar einmal hieß, sondern lediglich über die Schreibung an Schulen und Behörden.",
   "Umfragen zeigen, dass eine Mehrheit der Bevölkerung Sonderzeichen ablehnt, während jüngere Menschen und Studierende ihnen aufgeschlossener gegenüberstehen. Sprachwissenschaftler erwarten, dass sich die Frage nicht durch Vorschriften, sondern durch den tatsächlichen Sprachgebrauch entscheiden wird – wie es in der Geschichte der Sprache meistens der Fall war. Beispiele für einen solchen Wandel gibt es genug. Die Anrede „Fräulein“ etwa, noch vor wenigen Jahrzehnten vollkommen üblich, ist aus dem Alltag verschwunden, ohne dass jemand sie hätte verbieten müssen. Andere Neuerungen, die einst mit großem Eifer empfohlen wurden, sind dagegen sang- und klanglos in Vergessenheit geraten, weil niemand sie in den Mund nehmen wollte."],
  [("Wo erfährt man, an wen sich Leitfäden hauptsächlich richten?","b","A la administración."),
   ("Wo steht, wie eine offizielle Instanz Sonderzeichen beurteilt?","d","Consejo de Ortografía."),
   ("Wo wird erklärt, was unter „Gendern“ verstanden wird?","a","Definición."),
   ("Wo geht es um die Frage, ob die Sprachform die Bewertung beeinflussen darf?","c","Descuento de puntos."),
   ("Wo erfährt man etwas über Unterschiede zwischen Altersgruppen?","e","Jóvenes más abiertos."),
   ("Wo wird eine Prognose über die weitere Entwicklung gewagt?","e","Lo decidirá el uso real."),]),
 ("",
  """Wer an einer deutschen Universität eine Professur erhält, hat in der Regel einen langen Weg hinter sich. Nach dem Studium folgen die Promotion, mehrere Jahre als Postdoc, häufig an wechselnden Orten, und in vielen Fächern noch immer die Habilitation, eine zweite umfangreiche wissenschaftliche Arbeit. Das Durchschnittsalter bei der Erstberufung liegt bei Anfang vierzig.

Um diesen Weg zu verkürzen und planbarer zu machen, wurde vor rund zwei Jahrzehnten die Juniorprofessur eingeführt. Junge Wissenschaftlerinnen und Wissenschaftler sollen damit bereits kurz nach der Promotion selbstständig forschen und lehren können, ohne einem Lehrstuhlinhaber unterstellt zu sein. Die Stellen sind auf sechs Jahre befristet und werden nach drei Jahren evaluiert.

In ihrer ursprünglichen Form hatte die Juniorprofessur allerdings einen entscheidenden Nachteil: Eine dauerhafte Stelle war nach Ablauf der sechs Jahre nicht garantiert. Viele Juniorprofessoren mussten sich danach erneut auf Professuren an anderen Hochschulen bewerben, was die angestrebte Planbarkeit wieder zunichtemachte. Erst mit einem Bund-Länder-Programm wurde die sogenannte Tenure-Track-Professur in größerem Umfang eingeführt. Hier wird von vornherein zugesagt, dass die Stelle bei positiver Bewertung in eine unbefristete Professur umgewandelt wird.

Die Bewertung durch die Betroffenen fällt überwiegend positiv aus. Die frühe Selbstständigkeit wird geschätzt, ebenso die Aussicht auf eine dauerhafte Stelle. Kritisiert wird allerdings, dass die Ausstattung von Juniorprofessuren mit Mitarbeitern und Sachmitteln oft deutlich geringer ist als die regulärer Professuren. Zudem stehen die Stelleninhaber unter erheblichem Druck, in kurzer Zeit genügend Veröffentlichungen und eingeworbene Drittmittel vorzuweisen.

Ein weiteres Ziel der Reform war es, den Frauenanteil unter den Professoren zu erhöhen. Tatsächlich ist der Frauenanteil bei Juniorprofessuren höher als bei regulären Professuren. Ob dies allerdings auf die Juniorprofessur selbst zurückzuführen ist oder auf einen allgemeinen Wandel, lässt sich nicht eindeutig sagen.

Trotz der Reformen bleibt die Habilitation in manchen Fächern, etwa in Medizin und Rechtswissenschaft, weiterhin üblich. Kritiker sprechen deshalb von einem Nebeneinander zweier Systeme, das für Nachwuchsforschende wenig transparent sei.""",
  [("Bei der ersten Berufung auf eine Professur sind die meisten Forschenden über vierzig.","R","Media a principios de los cuarenta."),
   ("Juniorprofessoren sind einem Lehrstuhlinhaber unterstellt.","F","Trabajan de forma independiente."),
   ("Juniorprofessuren werden nach drei Jahren überprüft.","R","Evaluación a los tres años."),
   ("Ursprünglich war nach einer Juniorprofessur eine Dauerstelle garantiert.","F","No estaba garantizada."),
   ("Bei Tenure-Track-Professuren wird eine unbefristete Stelle in Aussicht gestellt.","R","Si la evaluación es positiva."),
   ("Das Bund-Länder-Programm finanziert 1.000 Tenure-Track-Professuren.","N","No se da la cifra."),
   ("Juniorprofessuren sind meist genauso gut ausgestattet wie reguläre Professuren.","F","Bastante peor."),
   ("Juniorprofessoren müssen in kurzer Zeit viel leisten.","R","Presión por publicar y conseguir fondos."),
   ("Die meisten Juniorprofessuren gibt es in den Naturwissenschaften.","N","No se dice en qué áreas hay más."),
   ("Es ist erwiesen, dass die Juniorprofessur den Frauenanteil erhöht hat.","F","No se puede decir con certeza."),
   ("In der Medizin wurde die Habilitation abgeschafft.","F","Sigue siendo habitual.")],
  (["Schneller zur Professur? Die Juniorprofessur auf dem Prüfstand","Habilitation endgültig abgeschafft","Immer weniger Frauen in der Wissenschaft"],0,"Balance de la reforma; las otras contradicen el texto."))),
]
TELC_C1_LESEN+=[
TC1(9,
 ("Die Rückkehr der Vorlesung",
  """Während der Pandemie fand die Lehre an Hochschulen monatelang ausschließlich digital statt. (1) ___ Viele Lehrende mussten in kürzester Zeit lernen, mit Videokonferenzen und Lernplattformen umzugehen.

Nach der Rückkehr in die Hörsäle stellte sich die Frage, was von den Erfahrungen bleiben sollte. (2) ___ Studierende schätzten es etwa, Vorlesungen in eigenem Tempo und zu flexiblen Zeiten ansehen zu können.

Gleichzeitig zeigten Befragungen, dass viele unter der Isolation gelitten hatten. (3) ___ Besonders Erstsemester, die ihre Kommilitonen nie persönlich kennengelernt hatten, fühlten sich allein gelassen.

Heute setzen viele Hochschulen auf eine Mischung. (4) ___ Die Präsenzzeit wird dagegen für Diskussionen, Übungen und Fragen genutzt.

Dieses Konzept wird oft als „umgedrehter Unterricht“ bezeichnet. (5) ___ Studierende, die sich nicht vorbereiten, können den Präsenzveranstaltungen kaum folgen.

Ob sich das Modell durchsetzt, hängt auch von den Lehrenden ab. (6) ___ Nicht alle sind bereit oder in der Lage, diesen Mehraufwand zu leisten.""",
  [("Was zunächst als Notlösung gedacht war, wurde für viele zum Alltag.","Desarrolla lo digital; luego el aprendizaje forzoso."),
   ("Manche Vorteile der digitalen Lehre wollte man nicht wieder aufgeben.","Introduce lo positivo; luego el ejemplo."),
   ("Der Austausch mit anderen hatte ihnen gefehlt.","Concreta el aislamiento; luego los de primer semestre."),
   ("Inhalte werden vorab als Videos bereitgestellt.","Primera parte; «dagegen» la presencial."),
   ("Sein Erfolg setzt allerdings voraus, dass die Vorbereitung tatsächlich erfolgt.","Condición; luego quien no se prepara."),
   ("Die Produktion guter Lehrvideos ist zeitaufwendig.","«diesen Mehraufwand»."),],
  ["Videokonferenzen wurden an Hochschulen schon vor der Pandemie überall genutzt.",
   "Die meisten Studierenden wünschen sich eine Rückkehr zur reinen Online-Lehre."]),
 ("Stipendien",
  ["Viele Studierende glauben, Stipendien seien nur etwas für Hochbegabte mit Bestnoten. Das ist ein Irrtum. Zwar spielen Leistungen bei den meisten Förderwerken eine Rolle, doch ebenso wichtig sind gesellschaftliches Engagement, besondere Lebensumstände oder die Persönlichkeit. Experten schätzen, dass Tausende Euro an Fördermitteln jedes Jahr ungenutzt bleiben, weil sich zu wenige bewerben. Ein Student, dessen Abiturzeugnis eher durchschnittlich ausgefallen war, bewarb sich nur, weil seine Schwester ihn dazu drängte. Überzeugt habe am Ende, dass er seit Jahren die Jugendmannschaft seines Dorfes trainierte und dafür jeden Freitag zwei Stunden mit der Bahn fuhr. Er selbst wäre nie auf den Gedanken gekommen, dass sich außerhalb des Sportplatzes jemand dafür interessieren könnte.",
   "Die größten Geldgeber sind die dreizehn Begabtenförderungswerke, die vom Bundesministerium für Bildung und Forschung finanziert werden. Sie stehen politischen Parteien, Kirchen, Gewerkschaften oder der Wirtschaft nahe, sind aber in ihrer Auswahl unabhängig. Die Stipendiaten erhalten eine monatliche Förderung, die sich am BAföG orientiert, sowie ein Büchergeld. Hinzu kommt ein ideelles Programm mit Seminaren und Sommerakademien. Viele Ehemalige sagen, das Geld sei wichtig gewesen, in Erinnerung geblieben seien ihnen jedoch vor allem die Begegnungen: der Abend, an dem eine Physikerin einem Theologen das Universum erklärte, oder die Wanderung, bei der sich zwei Fremde über Agrarpolitik zerstritten und als Freunde zurückkehrten. Manche dieser Kontakte halten ein Berufsleben lang.",
   "Daneben gibt es das Deutschlandstipendium, das je zur Hälfte vom Bund und von privaten Förderern wie Unternehmen oder Stiftungen getragen wird. Es beträgt 300 Euro im Monat und wird unabhängig vom Einkommen der Eltern vergeben. Die Auswahl treffen die Hochschulen selbst. Kritiker bemängeln, dass vor allem Studierende in wirtschaftsnahen Fächern profitieren, weil Unternehmen gezielt in ihren künftigen Nachwuchs investieren. Für die Geförderten ist die Summe spürbar, auch wenn sich davon in vielen Städten allenfalls ein halbes Zimmer bezahlen lässt. Eine Studentin berichtet, sie habe ihre Schichten in der Bäckerei von drei auf eine reduzieren können. Verpflichtungen gegenüber dem Geldgeber gebe es nicht. Beim gemeinsamen Abendessen einmal im Jahr werde allerdings erwartet, dass man sich blicken lasse und etwas von seinem Studium erzähle.",
   "Neben den großen Programmen existieren unzählige kleinere Stiftungen, die oft sehr spezielle Zielgruppen fördern, etwa Studierende einer bestimmten Region, eines bestimmten Fachs oder Studierende mit Kind. Diese Angebote sind häufig wenig bekannt. Datenbanken im Internet helfen dabei, passende Stipendien zu finden. Mitunter gehen sie auf ein Testament aus dem vorletzten Jahrhundert zurück, dessen Bestimmungen heute kurios anmuten. Da sollen etwa Töchter von Seeleuten bedacht werden oder junge Leute, die denselben Nachnamen tragen wie der Stifter. Die Beträge sind selten hoch, die Zahl der Mitbewerber allerdings auch nicht, sodass sich eine sorgfältig formulierte Anfrage durchaus lohnen kann.",
   "Eine Bewerbung erfordert in der Regel ein Motivationsschreiben, einen Lebenslauf, Zeugnisse und Gutachten von Lehrenden. Bei den Begabtenförderungswerken folgen meist Auswahlgespräche. Studienberater empfehlen, sich nicht von der Sorge abschrecken zu lassen, nicht gut genug zu sein. Gerade Studierende aus nichtakademischen Familien bewerben sich nach wie vor deutlich seltener. Wer eingeladen wird, sollte sich weniger auf Wissensfragen als auf ein offenes Gespräch einstellen. Eine Jurorin sagt, sie frage gern nach einem Buch, das jemanden geärgert habe, oder nach einer Entscheidung, die er heute anders treffen würde. Auswendig gelernte Antworten erkenne man nach zwei Sätzen. Wer einmal nicht weiterwisse und das zugebe, verliere bei ihr keineswegs an Ansehen."],
  [("Wo erfährt man, welche Unterlagen für eine Bewerbung nötig sind?","e","Carta, CV, certificados, informes."),
   ("Wo steht, wer über die Vergabe des Deutschlandstipendiums entscheidet?","c","Las propias universidades."),
   ("Wo wird erwähnt, dass Fördergelder nicht abgerufen werden?","a","Fondos sin usar."),
   ("Wo erfährt man, dass Stipendien auch ein Bildungsprogramm umfassen?","b","Programa ideal: seminarios."),
   ("Wo geht es um Hilfen bei der Suche nach geeigneten Stipendien?","d","Bases de datos."),
   ("Wo wird kritisiert, dass bestimmte Fächer bevorzugt werden?","c","Carreras cercanas a la empresa."),]),
 ("",
  """Die Zahl der internationalen Studierenden in Deutschland hat in den letzten Jahren einen Höchststand erreicht. Rund 380.000 junge Menschen aus dem Ausland sind an deutschen Hochschulen eingeschrieben. Damit gehört Deutschland zu den beliebtesten Studienländern weltweit, nach den englischsprachigen Ländern wie den USA und Großbritannien.

Ein wichtiger Grund für die Attraktivität sind die geringen Kosten. An staatlichen Hochschulen werden in den meisten Bundesländern keine Studiengebühren erhoben, auch nicht für Studierende aus Ländern außerhalb der EU. Eine Ausnahme bildet Baden-Württemberg, wo Nicht-EU-Studierende seit einigen Jahren Gebühren zahlen. Hinzu kommt, dass deutsche Abschlüsse international einen guten Ruf genießen, insbesondere in den Ingenieurwissenschaften.

Die meisten internationalen Studierenden kommen aus China und Indien, gefolgt von Syrien, Österreich und der Türkei. Besonders stark gestiegen ist zuletzt die Zahl der Studierenden aus Indien. Viele von ihnen wählen englischsprachige Masterstudiengänge, deren Zahl in Deutschland deutlich zugenommen hat.

Trotz dieser Erfolge gibt es Probleme. Die Abbruchquote unter internationalen Studierenden ist deutlich höher als unter deutschen. Als Gründe werden neben sprachlichen Schwierigkeiten vor allem finanzielle Sorgen und Probleme bei der Wohnungssuche genannt. Viele internationale Studierende müssen nachweisen, dass sie über ausreichend Geld für ihren Lebensunterhalt verfügen, und dürfen nur in begrenztem Umfang arbeiten. Auch die Orientierung im deutschen Hochschulsystem, in dem selbstständiges Arbeiten erwartet wird, fällt manchen schwer.

Für Deutschland sind internationale Studierende nicht nur aus kulturellen Gründen ein Gewinn. Angesichts des Fachkräftemangels wird zunehmend darauf gesetzt, dass Absolventen nach dem Studium im Land bleiben. Nach dem Abschluss können sie eine Aufenthaltserlaubnis zur Arbeitsuche erhalten. Untersuchungen zeigen, dass etwa die Hälfte der internationalen Absolventen zumindest einige Jahre nach dem Studium in Deutschland bleibt.

Hochschulen und Politik versuchen deshalb, die Bedingungen zu verbessern. Dazu gehören Sprachkurse, Mentoringprogramme und Beratungsangebote für den Berufseinstieg. Kritiker fordern zudem, die Visaverfahren zu beschleunigen, die sich teilweise über Monate hinziehen und dazu führen, dass Studierende den Studienbeginn verpassen.""",
  [("Deutschland ist das beliebteste Studienland der Welt.","F","Tras los países anglófonos."),
   ("In den meisten Bundesländern zahlen auch Nicht-EU-Studierende keine Studiengebühren.","R","Excepto Baden-Württemberg."),
   ("In Baden-Württemberg zahlen alle Studierenden Studiengebühren.","F","Solo los de fuera de la UE."),
   ("Deutsche Ingenieurabschlüsse sind international angesehen.","R","«insbesondere»."),
   ("Die meisten internationalen Studierenden kommen aus Syrien.","F","De China e India."),
   ("Indische Studierende studieren vor allem Informatik.","N","No se dice qué estudian."),
   ("Internationale Studierende brechen ihr Studium häufiger ab als deutsche.","R","Tasa mucho mayor."),
   ("Internationale Studierende dürfen unbegrenzt arbeiten.","F","Solo de forma limitada."),
   ("Etwa die Hälfte der internationalen Absolventen bleibt nach dem Studium vorerst in Deutschland.","R","«etwa die Hälfte … einige Jahre»."),
   ("Die Zahl der Visumsanträge hat sich in den letzten Jahren verdoppelt.","N","No se dan cifras de visados."),
   ("Lange Visaverfahren können dazu führen, dass Studierende zu spät kommen.","R","Pierden el inicio.")],
  (["Studieren in Deutschland: Gefragt, aber nicht ohne Hürden","Deutschland führt hohe Studiengebühren ein","Immer weniger Ausländer kommen nach Deutschland"],0,"Atractivo y obstáculos; las otras contradicen el texto."))),
TC1(10,
 ("Der lange Weg zur Hausarbeit",
  """Für viele Studierende ist die erste Hausarbeit eine Herausforderung. (1) ___ Statt Wissen wiederzugeben, sollen sie nun eine eigene Fragestellung entwickeln und begründet beantworten.

Am Anfang steht die Themenfindung. (2) ___ Ein Thema wie „Die Industrialisierung“ ist für eine Arbeit von fünfzehn Seiten viel zu umfangreich.

Es folgt die Recherche. (3) ___ Wer hier systematisch vorgeht und Quellen sofort mit vollständigen Angaben notiert, spart sich später viel Arbeit.

Beim Schreiben selbst tun sich viele schwer, einen Anfang zu finden. (4) ___ Es kann daher sinnvoll sein, mit dem Hauptteil zu beginnen.

Häufig unterschätzt wird die Überarbeitung. (5) ___ Hilfreich ist es, den Text einige Tage liegen zu lassen und ihn dann mit frischem Blick zu lesen.

Viele Hochschulen bieten inzwischen Schreibzentren an. (6) ___ Die Beratung ist kostenlos und vertraulich.""",
  [("Aus der Schule kennen sie meist nur Aufsätze, bei denen das Thema vorgegeben war.","Contraste con lo nuevo: pregunta propia."),
   ("Dabei ist es wichtig, das Thema ausreichend einzugrenzen.","Concreta; luego el ejemplo demasiado amplio."),
   ("Sie nimmt oft mehr Zeit in Anspruch als erwartet.","Dificultad; luego el consejo."),
   ("Die Einleitung lässt sich ohnehin erst gut schreiben, wenn man weiß, was im Hauptteil steht.","Razón; «daher» empezar por el cuerpo."),
   ("Kaum ein erster Entwurf ist schon eine gute Arbeit.","Por qué revisar; luego dejar reposar."),
   ("Dort helfen geschulte Studierende bei allen Fragen rund ums Schreiben.","«Dort»; luego la gratuidad."),],
  ["Hausarbeiten werden in den meisten Fächern inzwischen durch Klausuren ersetzt.",
   "Professoren lesen Hausarbeiten in der Regel nur oberflächlich."]),
 ("Nachhaltige Hochschulen",
  ["Hochschulen verstehen sich zunehmend als Vorreiter beim Klimaschutz. Viele haben sich das Ziel gesetzt, in den kommenden Jahren klimaneutral zu werden. Das ist ehrgeizig, denn Hochschulen verbrauchen große Mengen Energie, vor allem für Labore, Rechenzentren und die Beheizung oft alter Gebäude. Ein einziger Abzug, wie er in chemischen Laboren giftige Dämpfe absaugt, benötigt unter Umständen so viel Strom wie mehrere Haushalte, und viele laufen auch dann, wenn niemand daran arbeitet. Mit dem Umstieg auf sparsame Lampen allein ist es also nicht getan. Bevor gespart werden kann, muss überhaupt erst einmal gemessen werden, wo die größten Posten liegen, und schon daran fehlt es häufig.",
   "Ein großer Teil der Emissionen entfällt auf den Gebäudebestand. Viele Universitätsgebäude stammen aus den Sechziger- und Siebzigerjahren und sind energetisch in schlechtem Zustand. Ihre Sanierung ist teuer und langwierig; in vielen Bundesländern besteht ein Sanierungsstau in Milliardenhöhe. Hochschulen sind dabei auf die Länder angewiesen, denen die Gebäude meist gehören. Wer im Winter in einem der betroffenen Seminarräume sitzt, kennt das Problem aus eigener Anschauung. Durch die undichten Fenster zieht es, während sich die Heizkörper nicht regulieren lassen, sodass die eine Hälfte im Mantel sitzt und die andere Hälfte schwitzt. Kurzfristig helfen sich manche Institute mit neuen Dichtungen und Thermostaten, was zwar nicht viel, aber immerhin sofort etwas bringt.",
   "Auch Dienstreisen tragen erheblich zur Klimabilanz bei, insbesondere Flüge zu internationalen Konferenzen. Einige Hochschulen haben Regeln eingeführt, nach denen innerdeutsche Dienstreisen und Reisen in nahe Nachbarländer grundsätzlich mit der Bahn erfolgen sollen. Zudem werden digitale Konferenzformate gefördert, die seit der Pandemie stärker akzeptiert sind. Ganz ohne Widerspruch lief das nicht ab. Gerade Nachwuchskräfte weisen darauf hin, dass sich Kontakte, die für eine Laufbahn entscheidend sein können, eher beim Abendessen als vor der Kamera ergeben. Wer bereits überall bekannt ist, könne leicht auf Begegnungen verzichten. Einige Fakultäten räumen jüngeren Forschenden daher einen größeren Spielraum ein als den etablierten Kolleginnen und Kollegen.",
   "Nachhaltigkeit soll aber nicht nur den Betrieb, sondern auch Forschung und Lehre prägen. Zahlreiche Hochschulen haben Studiengänge zu Klima, Energie und Umwelt eingerichtet. Andere integrieren Nachhaltigkeitsthemen in bestehende Fächer, sodass etwa angehende Ingenieure und Betriebswirte sich ebenfalls damit auseinandersetzen. An einer Hochschule in Norddeutschland etwa planen Teams aus verschiedenen Fakultäten ein Semester lang gemeinsam die Umgestaltung eines realen Ortes, eines Parkplatzes beispielsweise oder eines leer stehenden Kaufhauses. Eine Note gibt es dafür zwar auch, wichtiger sei jedoch, so die Projektleiterin, dass angehende Juristinnen und Biologen lernten, einander überhaupt zu verstehen.",
   "Eine wichtige Rolle spielen Studierende. Initiativen fordern Fahrradstellplätze, vegetarisches Essen in der Mensa oder den Ausstieg der Hochschule aus Geldanlagen in fossile Energien. Mancherorts haben studentische Gruppen die Erstellung einer Klimabilanz angestoßen. Kritiker aus den eigenen Reihen bemängeln jedoch, dass die Ankündigungen der Hochschulen häufig ehrgeiziger seien als die tatsächlichen Maßnahmen. Ein Rektor räumt freimütig ein, dass ihn die Hartnäckigkeit der jungen Leute anfangs genervt habe. Bei jeder Senatssitzung hätten sie dieselben drei Fragen gestellt, höflich, aber unnachgiebig. Irgendwann sei es einfacher gewesen, die Zahlen zusammenzutragen, als erneut um Geduld zu bitten. Heute sei er ihnen dafür dankbar, auch wenn er das ungern öffentlich zugebe."],
  [("Wo erfährt man, wem viele Hochschulgebäude gehören?","b","A los Länder."),
   ("Wo wird das Reisen mit dem Zug erwähnt?","c","Viajes en tren."),
   ("Wo steht, dass Studierende Veränderungen angestoßen haben?","e","Balance climático."),
   ("Wo erfährt man, welche Bereiche einer Hochschule besonders viel Energie verbrauchen?","a","Laboratorios, centros de datos, calefacción."),
   ("Wo wird bemängelt, dass zwischen Worten und Taten eine Lücke besteht?","e","Anuncios más ambiciosos que las medidas."),
   ("Wo geht es um Inhalte von Studiengängen?","d","Estudios de clima y temas transversales."),]),
 ("",
  """Studierende mit psychischen Belastungen sind keine Randerscheinung. Umfragen unter Studierenden zeigen seit Jahren, dass ein erheblicher Teil unter Stress, Erschöpfung, Ängsten oder depressiven Verstimmungen leidet. Seit der Pandemie haben sich die Werte nach Angaben vieler Beratungsstellen noch einmal verschlechtert.

Die Ursachen sind vielschichtig. Neben dem Leistungsdruck im Studium nennen Studierende vor allem finanzielle Sorgen, Unsicherheit über die berufliche Zukunft und Einsamkeit. Viele leben zum ersten Mal allein, in einer fremden Stadt, und müssen sich in einem neuen Umfeld zurechtfinden. Für Studierende, die als Erste in ihrer Familie studieren, kommt mitunter das Gefühl hinzu, nicht dazuzugehören.

Die psychologischen Beratungsstellen der Studierendenwerke sind die erste Anlaufstelle für viele Betroffene. Sie bieten kostenlose Gespräche an, in denen gemeinsam nach Lösungen gesucht wird. Eine Psychotherapie ersetzen können sie allerdings nicht. Die Wartezeiten sind in vielen Städten lang, an manchen Standorten müssen Studierende mehrere Wochen auf ein Erstgespräch warten. Für einen Therapieplatz außerhalb der Hochschule sind die Wartezeiten oft noch länger.

Einige Hochschulen haben ihre Angebote ausgebaut. Neben Einzelberatungen gibt es Gruppenangebote, etwa zu Prüfungsangst oder Prokrastination, sowie offene Sprechstunden ohne Anmeldung. Manche setzen auf Online-Programme, die Studierende anonym nutzen können. Studien deuten darauf hin, dass solche Programme bei leichteren Beschwerden helfen können, eine persönliche Behandlung bei schweren Erkrankungen aber nicht ersetzen.

Fachleute betonen, dass es nicht nur um Hilfe im Einzelfall gehen dürfe. Auch die Strukturen des Studiums müssten auf den Prüfstand. Dazu gehören etwa eine bessere Verteilung von Prüfungen, realistische Arbeitsbelastungen und Lehrende, die Anzeichen von Überlastung erkennen und angemessen reagieren können. Einige Hochschulen bieten entsprechende Fortbildungen für ihr Personal an.

Nach wie vor ist psychische Gesundheit für viele ein Tabuthema. Gerade männliche Studierende suchen seltener Hilfe, obwohl sie nicht seltener betroffen sind. Kampagnen, in denen Studierende offen über ihre Erfahrungen sprechen, sollen dazu beitragen, Hemmschwellen abzubauen.""",
  [("Viele Beratungsstellen berichten, dass sich die Lage seit der Pandemie verschlechtert hat.","R","Así lo dicen."),
   ("Als Ursache für Belastungen wird unter anderem Einsamkeit genannt.","R","Junto a dinero y futuro."),
   ("Die Beratungsstellen der Studierendenwerke bieten Psychotherapie an.","F","No pueden sustituirla."),
   ("Die Gespräche bei den Beratungsstellen kosten eine geringe Gebühr.","F","Son gratuitas."),
   ("Auf einen externen Therapieplatz wartet man oft länger als auf ein Erstgespräch an der Hochschule.","R","«oft noch länger»."),
   ("In offenen Sprechstunden ist keine Anmeldung nötig.","R","«ohne Anmeldung»."),
   ("Online-Programme können bei schweren Erkrankungen eine Therapie ersetzen.","F","Solo ayudan en casos leves."),
   ("Online-Programme werden von den Krankenkassen bezahlt.","N","No se dice."),
   ("Fachleute fordern auch Veränderungen in der Organisation des Studiums.","R","Revisar estructuras."),
   ("Männliche Studierende sind seltener psychisch belastet als weibliche.","F","No menos afectados, pero piden menos ayuda."),
   ("Die Kampagnen wurden vom Bundesgesundheitsministerium entwickelt.","N","No se dice quién."),],
  (["Unter Druck: Psychische Gesundheit im Studium","Studierende sind gesünder als je zuvor","Hochschulen schließen ihre Beratungsstellen"],0,"Tema central; las otras contradicen."))),
]
TELC_C1_LESEN+=[
TC1(11,
 ("Englisch als Wissenschaftssprache",
  """Wer heute international wahrgenommen werden will, publiziert auf Englisch. (1) ___ In den Naturwissenschaften erscheinen inzwischen weit über neunzig Prozent aller Fachartikel in dieser Sprache.

Das war nicht immer so. (2) ___ Wer in Chemie oder Physik auf dem neuesten Stand sein wollte, musste damals Deutsch lesen können.

Die Vorherrschaft einer einzigen Sprache hat unbestreitbare Vorteile. (3) ___ Ergebnisse können weltweit wahrgenommen und überprüft werden.

Sie hat aber auch Nachteile. (4) ___ Studien zeigen, dass Nichtmuttersprachler deutlich mehr Zeit für das Schreiben und Lesen von Fachtexten benötigen.

Hinzu kommt eine Sorge, die vor allem in den Geisteswissenschaften geäußert wird. (5) ___ Wenn Fachbegriffe nur noch auf Englisch geprägt werden, verkümmere die Fachsprache in anderen Sprachen.

Einige Wissenschaftsorganisationen setzen sich deshalb für Mehrsprachigkeit ein. (6) ___ So sollen Forschungsergebnisse auch der Öffentlichkeit in den jeweiligen Ländern zugänglich bleiben.""",
  [("Auch in Deutschland ist das längst die Regel.","Desarrolla; luego el dato de ciencias naturales."),
   ("Bis zum Anfang des 20. Jahrhunderts war Deutsch eine der führenden Wissenschaftssprachen.","«damals» remite a esa época."),
   ("Forschende aus verschiedenen Ländern können sich problemlos austauschen.","Primera ventaja; luego la difusión."),
   ("Wer nicht mit Englisch aufgewachsen ist, hat es schwerer.","Desventaja; luego los datos de tiempo."),
   ("Bestimmte Denkweisen ließen sich nur in der eigenen Sprache angemessen ausdrücken.","La preocupación; luego la terminología."),
   ("Sie empfehlen etwa, wichtige Ergebnisse zusätzlich in der Landessprache zu veröffentlichen.","Medida; «So» con la finalidad."),],
  ["Englischsprachige Artikel werden grundsätzlich häufiger zitiert als deutsche.",
   "Die meisten deutschen Professoren sprechen kein Englisch."]),
 ("Praktika im Studium",
  ["In vielen Studiengängen sind Praktika fester Bestandteil des Studiums. Sie sollen Studierenden ermöglichen, theoretisches Wissen in der Praxis anzuwenden und berufliche Perspektiven kennenzulernen. Je nach Fach und Hochschule dauern Pflichtpraktika zwischen wenigen Wochen und einem ganzen Semester. Für manche ist es der erste Kontakt mit einem geregelten Arbeitsalltag überhaupt, mit frühem Aufstehen, unausgesprochenen Regeln in der Kaffeeküche und der Erfahrung, dass eine E-Mail an den falschen Verteiler für erhebliches Aufsehen sorgen kann. Nicht wenige stellen dabei fest, dass ihnen ein Tätigkeitsfeld, von dem sie jahrelang geträumt haben, bei näherem Hinsehen überhaupt nicht liegt. Auch das ist eine wertvolle Erkenntnis.",
   "Für Pflichtpraktika, die in der Studienordnung vorgeschrieben sind, gilt der gesetzliche Mindestlohn nicht. Unternehmen können also Praktikantinnen und Praktikanten beschäftigen, ohne sie zu bezahlen. Viele zahlen dennoch eine Vergütung, deren Höhe aber stark schwankt. Bei freiwilligen Praktika, die länger als drei Monate dauern, muss dagegen der Mindestlohn gezahlt werden. Für Studierende, deren Eltern sie nicht unterstützen können, wird die Auswahl dadurch schnell kleiner. Ein halbes Jahr in einer teuren Großstadt zu verbringen, ohne etwas zu verdienen, können sich nur wenige leisten. In besonders begehrten Bereichen wie den Medien oder der Kultur wird dennoch oft vorausgesetzt, dass man sich das irgendwie einrichtet, was die Zusammensetzung ganzer Berufsgruppen beeinflusst.",
   "Ein häufiger Kritikpunkt ist, dass Praktikanten als billige Arbeitskräfte eingesetzt werden, anstatt etwas zu lernen. Gewerkschaften berichten von Fällen, in denen Praktikanten reguläre Stellen ersetzen. Um dem vorzubeugen, empfehlen Beratungsstellen, vor Beginn einen schriftlichen Vertrag abzuschließen, in dem Lernziele und Betreuung festgehalten werden. Eine Studentin der Kommunikationswissenschaft erzählt, sie habe sechs Wochen lang Adressen in eine Tabelle übertragen und Pakete zur Post gebracht. Als sie nach einer anspruchsvolleren Aufgabe fragte, habe man ihr freundlich erklärt, dafür sei leider gerade niemand zuständig. Gelernt habe sie trotzdem etwas, nämlich, beim nächsten Mal schon im Vorgespräch genauer nachzuhaken.",
   "Für den Berufseinstieg sind Praktika oft von großer Bedeutung. Viele Unternehmen rekrutieren ihre späteren Mitarbeiter gezielt aus dem Kreis ehemaliger Praktikanten. Wer während des Praktikums überzeugt, erhält nicht selten ein Angebot für eine Werkstudentenstelle oder einen Berufseinstieg nach dem Abschluss. Für beide Seiten hat das Vorteile. Der Betrieb weiß, wen er sich ins Haus holt, und die Neuen kennen bereits die Abläufe sowie die Namen der Kolleginnen. Der Leiter eines Ingenieurbüros sagt, nach drei gemeinsamen Monaten wisse er mehr über einen Menschen als nach drei Bewerbungsrunden. Zeugnisse lese er inzwischen nur noch der Vollständigkeit halber.",
   "Auch Praktika im Ausland sind beliebt. Sie werden unter anderem durch das Erasmus-Programm gefördert, auch für Absolventen bis zu einem Jahr nach dem Abschluss. Wer ein Auslandspraktikum plant, sollte sich jedoch frühzeitig um Visum, Versicherung und Unterkunft kümmern, da die Organisation aufwendiger ist als im Inland. Belohnt wird die Mühe mit Einblicken, die sich im Heimatland so nicht ergeben hätten. Wie viel Zeit man sich für das Mittagessen nimmt, ob man der Chefin widersprechen darf und wann eine Besprechung wirklich beginnt, wird anderswo eben anders gehandhabt. Zurückgekehrte berichten, sie hätten dadurch auch die Gepflogenheiten im eigenen Land mit neuen Augen betrachtet."],
  [("Wo erfährt man, bis wann Absolventen noch gefördert werden können?","e","Hasta un año tras terminar."),
   ("Wo steht, wann Praktikanten Anspruch auf den Mindestlohn haben?","b","Prácticas voluntarias de más de tres meses."),
   ("Wo wird empfohlen, Vereinbarungen schriftlich festzuhalten?","c","Contrato escrito."),
   ("Wo geht es darum, dass Praktika zu einer Anstellung führen können?","d","Ofertas tras las prácticas."),
   ("Wo erfährt man, wie lange Pflichtpraktika dauern können?","a","De semanas a un semestre."),
   ("Wo wird Missbrauch von Praktikanten beschrieben?","c","Sustituyen puestos regulares."),]),
 ("",
  """Die Frage, wie viel Lehre und wie viel Forschung Professorinnen und Professoren leisten sollen, wird an deutschen Hochschulen seit Langem diskutiert. Nach dem Humboldtschen Ideal sollen Forschung und Lehre eine Einheit bilden: Wer forscht, soll seine Erkenntnisse in die Lehre einbringen, und Studierende sollen früh an der Forschung teilhaben. In der Praxis klaffen Anspruch und Wirklichkeit jedoch häufig auseinander.

Für die wissenschaftliche Karriere zählt vor allem die Forschung. Berufungskommissionen achten in erster Linie auf Veröffentlichungen und eingeworbene Drittmittel, während Lehrerfahrung und didaktische Fähigkeiten eine geringere Rolle spielen. Wer viel Zeit in die Lehre investiert, hat entsprechend weniger Zeit für die Forschung – und damit schlechtere Karrierechancen. Viele Nachwuchswissenschaftler empfinden diese Gewichtung als ungerecht.

Die Lehrverpflichtung von Professoren an Universitäten beträgt in der Regel acht bis neun Semesterwochenstunden. An Fachhochschulen, die heute meist Hochschulen für angewandte Wissenschaften heißen, ist sie mit etwa achtzehn Stunden deutlich höher. Dafür ist dort der Forschungsanteil traditionell geringer, auch wenn die angewandte Forschung an Bedeutung gewinnt.

Um die Lehre aufzuwerten, wurden in den vergangenen Jahren verschiedene Initiativen gestartet. Es gibt Lehrpreise, die besonders engagierte Lehrende auszeichnen, und Förderprogramme für innovative Lehrprojekte. Einige Universitäten haben zudem sogenannte Lehrprofessuren eingerichtet, deren Schwerpunkt auf der Lehre liegt. Diese sind allerdings umstritten: Kritiker befürchten, dass sie zu einer Zweiklassengesellschaft unter den Professoren führen und dem Prinzip der Einheit von Forschung und Lehre widersprechen.

Auch die Ausbildung der Lehrenden steht in der Diskussion. Anders als Lehrkräfte an Schulen haben Hochschullehrende in der Regel keine pädagogische Ausbildung. Viele Hochschulen bieten zwar hochschuldidaktische Weiterbildungen an, deren Teilnahme ist jedoch meist freiwillig. In einigen Ländern, etwa in Großbritannien und den Niederlanden, ist eine didaktische Qualifikation für Hochschullehrende dagegen weitgehend verpflichtend.

Studierende wünschen sich nach Umfragen vor allem Lehrende, die ihr Fach verständlich vermitteln und für Fragen ansprechbar sind. Ob jemand ein herausragender Forscher ist, spielt für sie eine geringere Rolle. Gerade darin sehen manche Fachleute einen Hinweis darauf, dass gute Lehre stärker belohnt werden sollte.""",
  [("Nach dem Humboldtschen Ideal sollen Forschung und Lehre verbunden sein.","R","Unidad de ambas."),
   ("Bei Berufungen spielt die Lehrerfahrung die wichtigste Rolle.","F","Primero investigación."),
   ("Viele Nachwuchsforschende halten die Gewichtung von Forschung und Lehre für unfair.","R","«als ungerecht»."),
   ("An Fachhochschulen ist die Lehrverpflichtung höher als an Universitäten.","R","18 frente a 8–9."),
   ("An Fachhochschulen wird überhaupt nicht geforscht.","F","Menor, pero creciente."),
   ("Lehrpreise sind mit einem Preisgeld von mehreren Tausend Euro verbunden.","N","No se dice."),
   ("Lehrprofessuren werden von allen Seiten begrüßt.","F","Son controvertidas."),
   ("Hochschullehrende in Deutschland haben in der Regel eine pädagogische Ausbildung.","F","Normalmente no."),
   ("In den Niederlanden ist eine didaktische Qualifikation weitgehend vorgeschrieben.","R","Como en el Reino Unido."),
   ("Die Teilnahme an didaktischen Weiterbildungen hat sich in Deutschland verdoppelt.","N","No se dan cifras."),
   ("Für Studierende ist die Forschungsleistung der Lehrenden besonders wichtig.","F","Les importa menos.")],
  (["Forschen oder lehren? Ein ungleiches Verhältnis","Professoren müssen künftig mehr unterrichten","Studierende wollen nur noch online lernen"],0,"Desequilibrio entre investigación y docencia."))),
TC1(12,
 ("Das Gedächtnis der Stadt",
  """Archive gelten vielen als verstaubte Orte. (1) ___ Doch für Historikerinnen, Journalisten und Familienforscher sind sie unverzichtbar.

In Stadtarchiven lagern Urkunden, Ratsprotokolle, Baupläne und Fotos, die oft Jahrhunderte zurückreichen. (2) ___ Wer wissen will, wie sich eine Stadt entwickelt hat, findet hier die Quellen.

Wie verletzlich dieses Gedächtnis ist, zeigte das Jahr 2009. (3) ___ Ein Großteil der Bestände wurde verschüttet, zwei Menschen kamen ums Leben.

Die Bergung und Restaurierung der Dokumente dauert bis heute an. (4) ___ Manche Schriftstücke sind so stark beschädigt, dass sie nie mehr vollständig lesbar sein werden.

Das Unglück hat eine Debatte über den Schutz von Archiven ausgelöst. (5) ___ Zugleich wird die Digitalisierung vorangetrieben, damit Inhalte auch bei einem Verlust der Originale erhalten bleiben.

Digitale Kopien bringen allerdings neue Herausforderungen mit sich. (6) ___ Archivare sprechen deshalb vom Problem der digitalen Langzeitarchivierung.""",
  [("Man stellt sich endlose Regale und Menschen mit weißen Handschuhen vor.","Imagen tópica; luego «Doch»."),
   ("Sie dokumentieren nicht nur politische Entscheidungen, sondern auch das Alltagsleben.","Desarrolla los fondos; luego quien quiere saber."),
   ("Damals stürzte das Historische Archiv der Stadt Köln infolge von U-Bahn-Bauarbeiten ein.","«Damals»; luego los fondos sepultados."),
   ("Tausende Fragmente müssen mühsam zugeordnet und wieder zusammengesetzt werden.","Concreta la restauración; luego los daños irreparables."),
   ("Viele Archive überprüfen seither ihre Sicherheitskonzepte.","Debate; «Zugleich» la digitalización."),
   ("Dateiformate veralten, und Speichermedien halten oft nur wenige Jahrzehnte.","Retos; luego el nombre del problema."),],
  ["Die meisten Archive sind für die Öffentlichkeit nicht zugänglich.",
   "Familienforscher nutzen vor allem kostenpflichtige Internetseiten."]),
 ("Die Hochschule als Arbeitgeber",
  ["Hochschulen gehören in vielen Städten zu den größten Arbeitgebern. Neben Professorinnen und Professoren beschäftigen sie wissenschaftliche Mitarbeiter, Verwaltungspersonal, Technikerinnen, Bibliothekare und studentische Hilfskräfte. An großen Universitäten arbeiten mehrere Tausend Menschen, oft verteilt auf zahlreiche Standorte. In mancher Kleinstadt würde ohne sie vermutlich auch der Bäcker schließen. Von außen betrachtet nimmt man diese Vielfalt kaum wahr, denn wer an eine Universität denkt, sieht Hörsäle vor sich und nicht die Glasbläserin, die für die Chemiker Kolben anfertigt, den Gärtner im botanischen Garten oder den Tierpfleger, der auch am ersten Weihnachtstag seine Runde dreht.",
   "Ein Großteil des wissenschaftlichen Personals ist befristet beschäftigt. Nach Erhebungen liegt der Anteil befristeter Verträge unter den wissenschaftlichen Mitarbeitern unterhalb der Professur bei rund achtzig Prozent. Viele hangeln sich jahrelang von Vertrag zu Vertrag, ohne Gewissheit, ob es danach weitergeht. Familiengründung und Lebensplanung werden dadurch erschwert. Ein Historiker, der seit elf Jahren an derselben Fakultät unterrichtet, hat sich zum Spaß eine Liste angelegt: siebzehn Verträge, der kürzeste über sechs Wochen. Jedes Mal habe er seinen Schreibtisch ausgeräumt und wenige Tage später wieder eingeräumt. Über einen Hauskauf, sagt er, müsse er sich in dieser Lage immerhin keine Gedanken machen, das übernehme die Bank für ihn.",
   "Im technischen und administrativen Bereich ist die Lage stabiler, hier überwiegen unbefristete Stellen. Allerdings klagen viele Hochschulen über Schwierigkeiten, IT-Fachkräfte zu gewinnen, da die Gehälter im öffentlichen Dienst mit denen in der Privatwirtschaft nicht mithalten können. Manche Stellen bleiben monatelang unbesetzt. Dabei hängt an diesen Arbeitsplätzen inzwischen fast alles, vom Zugang zu den Hörsälen bis zur Anmeldung für die Klausuren. Fällt am Montagmorgen das Netz aus, steht der gesamte Betrieb still. Wer sich trotzdem für die Hochschule entscheidet, nennt als Grund häufig die abwechslungsreichen Aufgaben, das junge Umfeld und die Aussicht, nicht am Sonntagabend von einem Kunden angerufen zu werden.",
   "Studentische Hilfskräfte unterstützen in Forschung, Lehre und Verwaltung. Sie betreuen Tutorien, recherchieren Literatur oder helfen in Bibliotheken. Anders als die meisten anderen Beschäftigten im öffentlichen Dienst fallen sie in vielen Bundesländern nicht unter einen Tarifvertrag. Eine Ausnahme ist Berlin, wo seit Jahrzehnten ein eigener Tarifvertrag für studentische Beschäftigte gilt. Für viele ist es die erste Gelegenheit, hinter die Kulissen zu blicken. Wer für eine Professorin Quellen überprüft, bekommt eine Vorstellung davon, wie mühsam ein Aufsatz entsteht, und nicht selten reift dabei der Entschluss, selbst in der Wissenschaft zu bleiben. Andere merken nach zwei Semestern im Archiv, dass sie lieber mit Menschen als mit Akten arbeiten möchten.",
   "Um attraktiver zu werden, setzen Hochschulen zunehmend auf Angebote zur Vereinbarkeit von Familie und Beruf, etwa flexible Arbeitszeiten, Kinderbetreuung und die Möglichkeit, teilweise von zu Hause zu arbeiten. Einige haben zudem Programme eingeführt, um mehr Dauerstellen für wissenschaftliche Mitarbeiter zu schaffen, etwa für Daueraufgaben in Lehre und Forschungsinfrastruktur. Darüber hinaus wird versucht, das Klima zwischen den verschiedenen Gruppen zu verbessern, etwa durch gemeinsame Fortbildungen oder ein Mentorenprogramm für Neue. Wie notwendig das ist, zeigt die Bemerkung einer Sekretärin, die seit zwanzig Jahren im Dienst ist: Man habe sie in dieser Zeit sehr oft gefragt, wo der Chef sei, aber nur selten, wie es ihr gehe."],
  [("Wo erfährt man, in welchem Bundesland es einen Tarifvertrag für Hilfskräfte gibt?","d","Berlín."),
   ("Wo wird erklärt, warum IT-Stellen schwer zu besetzen sind?","c","Sueldos menores que en el sector privado."),
   ("Wo steht, wie hoch der Anteil befristeter Verträge ist?","b","Ochenta por ciento."),
   ("Wo werden die verschiedenen Beschäftigtengruppen aufgezählt?","a","Profesores, administración, técnicos…"),
   ("Wo erfährt man, wie Hochschulen ihre Attraktivität steigern wollen?","e","Conciliación y teletrabajo."),
   ("Wo geht es um die Folgen befristeter Beschäftigung für das Privatleben?","b","Formar familia."),]),
 ("",
  """Dass Menschen in Deutschland ein Studium beginnen, ohne Abitur zu haben, war lange die Ausnahme. Seit einigen Jahren öffnen sich die Hochschulen jedoch zunehmend auch für beruflich Qualifizierte. Wer eine Berufsausbildung abgeschlossen und mehrere Jahre Berufserfahrung gesammelt hat, kann in allen Bundesländern unter bestimmten Bedingungen studieren. Meisterinnen und Meister sowie Personen mit vergleichbaren Fortbildungsabschlüssen erhalten sogar eine allgemeine Hochschulzugangsberechtigung.

Trotz dieser Möglichkeiten ist die Zahl der Studierenden ohne Abitur nach wie vor gering. Sie liegt bei rund drei Prozent der Studienanfänger. Am häufigsten entscheiden sich beruflich Qualifizierte für ein Studium an einer Hochschule für angewandte Wissenschaften, insbesondere in Fächern, die an ihre berufliche Erfahrung anknüpfen, etwa Pflege, soziale Arbeit oder Betriebswirtschaft.

Viele beruflich Qualifizierte studieren nebenberuflich oder in Teilzeit, da sie auf ihr Einkommen angewiesen sind oder familiäre Verpflichtungen haben. Fernhochschulen und private Hochschulen haben sich auf diese Zielgruppe eingestellt und bieten flexible Studienmodelle an, die allerdings häufig mit erheblichen Gebühren verbunden sind.

Untersuchungen zeigen, dass Studierende ohne Abitur ähnlich erfolgreich studieren wie ihre Kommilitonen mit Abitur. Zwar haben manche anfangs Schwierigkeiten, etwa in Mathematik oder beim wissenschaftlichen Schreiben. Dafür bringen sie Praxiserfahrung, Selbstorganisation und Motivation mit, die ihnen zugutekommen. Einige Hochschulen bieten spezielle Brückenkurse an, um Wissenslücken zu schließen.

Ein Hindernis bleibt die Finanzierung. Wer für das Studium seinen Beruf aufgibt oder reduziert, verzichtet auf einen Teil seines Einkommens. Das BAföG steht älteren Studierenden nur eingeschränkt offen, da es grundsätzlich eine Altersgrenze gibt. Stipendien speziell für beruflich Qualifizierte existieren zwar, etwa das Aufstiegsstipendium, sind aber vielen nicht bekannt.

Bildungsforscher sehen in der Öffnung der Hochschulen eine Chance, das Potenzial beruflich Qualifizierter besser zu nutzen und die Durchlässigkeit zwischen beruflicher und akademischer Bildung zu erhöhen. Dazu gehöre auch, dass im Beruf erworbene Kompetenzen stärker auf das Studium angerechnet werden, was bislang nur in begrenztem Umfang geschieht.""",
  [("Beruflich Qualifizierte können in allen Bundesländern unter bestimmten Bedingungen studieren.","R","Así lo dice."),
   ("Meister erhalten nur eine fachgebundene Hochschulzugangsberechtigung.","F","Obtienen una general."),
   ("Etwa ein Drittel der Studienanfänger hat kein Abitur.","F","Alrededor del tres por ciento."),
   ("Beruflich Qualifizierte wählen häufig Fächer, die mit ihrem Beruf zusammenhängen.","R","Enfermería, trabajo social…"),
   ("Fernstudiengänge sind meist kostenlos.","F","Con tasas considerables."),
   ("Studierende ohne Abitur sind deutlich weniger erfolgreich als andere.","F","Similar éxito."),
   ("Manche Studierende ohne Abitur haben anfangs Probleme beim wissenschaftlichen Schreiben.","R","Como con matemáticas."),
   ("Brückenkurse sind für Studierende ohne Abitur verpflichtend.","N","No se dice si son obligatorios."),
   ("Das Aufstiegsstipendium ist vielen Betroffenen unbekannt.","R","«vielen nicht bekannt»."),
   ("Die meisten Studierenden ohne Abitur sind älter als 35 Jahre.","N","No se dice su edad."),
   ("Berufliche Kompetenzen werden bereits umfassend auf das Studium angerechnet.","F","Solo de forma limitada.")],
  (["Studieren ohne Abitur: Möglich, aber noch selten","Hochschulen schließen Studierende ohne Abitur aus","Abitur bald nicht mehr nötig"],0,"Posible pero poco frecuente; las otras contradicen o exageran."))),
]
TELC_C1_LESEN+=[
TC1(13,
 ("Peer Review unter Druck",
  """Bevor ein wissenschaftlicher Artikel in einer Fachzeitschrift erscheint, wird er in der Regel von anderen Fachleuten begutachtet. (1) ___ Dieses Verfahren, das sogenannte Peer Review, gilt als zentrale Qualitätssicherung der Wissenschaft.

Doch das System gerät zunehmend an seine Grenzen. (2) ___ Gleichzeitig wird es immer schwieriger, qualifizierte Gutachterinnen und Gutachter zu finden.

Der Grund liegt auch in der Organisation. (3) ___ Für ihre Arbeit, die oft viele Stunden in Anspruch nimmt, erhalten sie weder Geld noch nennenswerte Anerkennung.

Hinzu kommt, dass das Verfahren Fehler nicht zuverlässig verhindert. (4) ___ In manchen Fällen wurden sogar gefälschte Daten übersehen.

Reformvorschläge gibt es viele. (5) ___ Andere Zeitschriften veröffentlichen die Gutachten zusammen mit dem Artikel, um das Verfahren transparenter zu machen.

Ob diese Ansätze das Grundproblem lösen, ist offen. (6) ___ Solange sich daran nichts ändert, dürfte der Mangel an Gutachtern bestehen bleiben.""",
  [("Diese prüfen, ob die Methoden angemessen und die Schlussfolgerungen nachvollziehbar sind.","«Diese» = expertos; luego el nombre del procedimiento."),
   ("Die Zahl der eingereichten Manuskripte steigt seit Jahren stark an.","Primer límite; «Gleichzeitig»."),
   ("Gutachter arbeiten in der Regel ehrenamtlich und neben ihren eigentlichen Aufgaben.","Organización; luego «ihre Arbeit»."),
   ("Immer wieder erscheinen Studien, die sich später als fehlerhaft erweisen.","Concreta; luego los datos falsos."),
   ("Einige Verlage zahlen Gutachtern inzwischen eine Aufwandsentschädigung.","Primera propuesta; «Andere»."),
   ("Entscheidend wäre, dass Begutachtung in der Karriere stärker zählt.","«daran» = el reconocimiento."),],
  ["Die meisten Fachzeitschriften verzichten inzwischen auf jede Begutachtung.",
   "Peer Review wurde erst vor wenigen Jahren eingeführt."]),
 ("Sport an der Hochschule",
  ["Der Hochschulsport gehört zu den beliebtesten Angeboten an deutschen Hochschulen. An großen Universitäten umfasst das Programm mehrere Hundert Kurse, von Fußball und Volleyball über Klettern und Segeln bis hin zu Yoga und Tanz. Teilnehmen können Studierende, Beschäftigte und häufig auch Alumni. Wer das Verzeichnis zu Semesterbeginn aufschlägt, stößt auf Sportarten, von deren Existenz er bislang nichts geahnt hat. Beim Unterwasserrugby etwa versuchen zwei Mannschaften, einen mit Salzwasser gefüllten Ball in einem Korb am Beckengrund zu versenken. Vorkenntnisse sind meist nicht erforderlich, und die Gefahr, sich zu blamieren, verteilt sich gleichmäßig auf alle.",
   "Die Kurse sind im Vergleich zu kommerziellen Anbietern günstig. Viele Grundangebote sind kostenlos oder kosten nur einen geringen Semesterbeitrag. Für aufwendigere Kurse, etwa Segeln oder Skifahren, fallen höhere Gebühren an, die aber in der Regel deutlich unter den Marktpreisen liegen. Finanziert wird der Hochschulsport überwiegend aus Haushaltsmitteln der Hochschulen. Geleitet werden viele Gruppen von Studierenden, die selbst eine Übungsleiterlizenz erworben haben und sich auf diese Weise etwas dazuverdienen. Die Hallen sind freilich nicht immer im besten Zustand. In einer davon, so erzählt man sich, müsse bei starkem Regen ein Eimer auf die Mittellinie gestellt werden, der dann eben als zusätzlicher Gegenspieler gelte.",
   "Die Nachfrage übersteigt häufig das Angebot. Bei beliebten Kursen sind die Plätze oft innerhalb weniger Minuten nach Beginn der Online-Anmeldung vergeben. Manche Hochschulen haben deshalb Losverfahren eingeführt, um allen Interessierten eine faire Chance zu geben. Um Punkt zehn Uhr sitzen dann Hunderte vor ihren Rechnern und drücken gleichzeitig auf dieselbe Schaltfläche. Kaum eine Klausur erzeuge so viel Herzklopfen, meint eine Studentin, die im dritten Anlauf endlich in den Bachata-Kurs gerutscht ist. Ärgerlich ist, dass etliche Angemeldete nach zwei Wochen nicht mehr erscheinen, ohne sich abzumelden, während andere vergeblich auf einen Anruf warten.",
   "Neben dem Breitensport fördern einige Hochschulen auch Spitzensportlerinnen und -sportler. Sie können als sogenannte Partnerhochschulen des Spitzensports flexible Studienbedingungen anbieten, etwa die Verschiebung von Prüfungen bei Wettkämpfen oder individuelle Studienpläne. Ziel ist es, eine Karriere im Leistungssport mit einem Studium zu verbinden. Eine Ruderin, die für ihr Land bei Weltmeisterschaften antritt, beschreibt ihren Alltag nüchtern: Um halb sechs sitzt sie zum ersten Mal im Boot, um zehn im Labor, um vier wieder auf dem Wasser. Von einem Privatleben könne man kaum sprechen. Dass sie es trotzdem tue, liege an der Gewissheit, dass mit dreißig niemand mehr nach ihren Zeiten frage, wohl aber nach ihrem Beruf.",
   "Fachleute betonen den gesundheitlichen Nutzen des Hochschulsports. Bewegung baut Stress ab, verbessert die Konzentration und kann Rückenproblemen vorbeugen, die durch langes Sitzen entstehen. Zudem fördert gemeinsames Training soziale Kontakte, was gerade für Studienanfänger wichtig ist. Einige Hochschulen bieten deshalb kurze Bewegungspausen während Vorlesungen an. Als besonders wirksam erweist sich dabei, was in keinem Trainingsplan steht. Nach dem Schwimmen geht man zusammen etwas essen, jemand fragt, weshalb man letzte Woche gefehlt habe, und plötzlich hat man einen Grund, auch bei Regen aus dem Haus zu gehen. Für Höchstleistungen reicht das nicht, für ein erträgliches Semester sehr wohl."],
  [("Wo erfährt man, wie Plätze bei großer Nachfrage verteilt werden?","c","Sorteo."),
   ("Wo steht, wer am Hochschulsport teilnehmen darf?","a","Estudiantes, personal, antiguos alumnos."),
   ("Wo wird erklärt, woher das Geld für den Hochschulsport kommt?","b","Presupuesto de las universidades."),
   ("Wo geht es um die Vereinbarkeit von Leistungssport und Studium?","d","Universidades socias del deporte de élite."),
   ("Wo werden positive Auswirkungen auf die Gesundheit beschrieben?","e","Estrés, concentración, espalda."),
   ("Wo erfährt man, dass manche Kurse mehr kosten als andere?","b","Vela o esquí."),]),
 ("",
  """Plagiate in Doktorarbeiten haben in Deutschland in den vergangenen Jahren immer wieder für Schlagzeilen gesorgt. Prominente Politikerinnen und Politiker verloren ihren Doktortitel, nachdem Plagiatsjäger im Internet nachgewiesen hatten, dass sie in größerem Umfang fremde Texte ohne Kennzeichnung übernommen hatten. Einige traten daraufhin von ihren Ämtern zurück.

Die Fälle haben eine Debatte über die Qualität von Promotionen ausgelöst. Kritiker bemängelten, dass die Betreuung vieler Doktorarbeiten unzureichend gewesen sei und die Gutachter offensichtliche Mängel übersehen hätten. Zudem wurde die Frage gestellt, ob externe Promotionen, die neben dem Beruf ohne enge Anbindung an eine Hochschule entstehen, ausreichend kontrolliert werden.

Die Hochschulen haben darauf reagiert. Viele setzen inzwischen Plagiatserkennungssoftware ein, mit der eingereichte Arbeiten automatisch mit großen Textdatenbanken abgeglichen werden. Die Programme finden wörtliche Übereinstimmungen recht zuverlässig, stoßen aber an Grenzen, wenn Texte umformuliert oder aus anderen Sprachen übersetzt wurden. Eine Prüfung durch Fachleute bleibt daher unverzichtbar.

Darüber hinaus wurden die Regeln für gute wissenschaftliche Praxis verschärft. Promovierende müssen heute häufig an Kursen zum wissenschaftlichen Arbeiten teilnehmen und eidesstattlich versichern, ihre Arbeit selbstständig verfasst zu haben. An vielen Hochschulen gibt es Ombudspersonen, an die sich Wissenschaftlerinnen und Wissenschaftler bei Verdacht auf Fehlverhalten vertraulich wenden können.

Umstritten ist, wie lange ein Doktortitel nachträglich aberkannt werden kann. In den meisten Bundesländern gibt es dafür keine Verjährungsfrist. Befürworter argumentieren, dass ein auf Betrug beruhender Titel nie rechtmäßig erworben worden sei. Kritiker halten es dagegen für unverhältnismäßig, Jahrzehnte nach der Promotion noch Konsequenzen zu ziehen, zumal sich die Standards der Zitierpraxis im Laufe der Zeit gewandelt hätten.

Unabhängig davon hat der Doktortitel in Deutschland nach wie vor einen hohen gesellschaftlichen Stellenwert. Anders als in vielen anderen Ländern wird er häufig im Alltag geführt, etwa auf Klingelschildern oder in Personalausweisen. Manche Fachleute sehen gerade darin einen Grund, warum Plagiatsfälle so viel Aufmerksamkeit erregen.""",
  [("Einige Politiker traten nach dem Verlust ihres Doktortitels zurück.","R","«Einige traten … zurück»."),
   ("Die Plagiate wurden von den Hochschulen selbst entdeckt.","F","Por cazadores de plagios en internet."),
   ("Kritiker stellten auch die Kontrolle externer Promotionen infrage.","R","Así se planteó."),
   ("Plagiatssoftware erkennt übersetzte Textpassagen zuverlässig.","F","Tiene límites con traducciones."),
   ("Die Software wird von einem amerikanischen Unternehmen hergestellt.","N","No se dice."),
   ("Promovierende müssen heute oft versichern, ihre Arbeit selbst geschrieben zu haben.","R","Declaración jurada."),
   ("An Ombudspersonen kann man sich vertraulich wenden.","R","«vertraulich»."),
   ("In den meisten Bundesländern verjährt die Aberkennung eines Doktortitels nach zehn Jahren.","F","No hay plazo de prescripción."),
   ("Kritiker meinen, die Zitierregeln hätten sich im Laufe der Zeit verändert.","R","Argumento contra la retroactividad."),
   ("In Deutschland wird der Doktortitel seltener im Alltag verwendet als in anderen Ländern.","F","Más a menudo."),
   ("Die Zahl der Promotionen ist nach den Plagiatsfällen gesunken.","N","No se dice.")],
  (["Abgeschrieben: Plagiate und ihre Folgen","Doktortitel werden in Deutschland abgeschafft","Software ersetzt die Gutachter"],0,"Tema general; las otras contradicen el texto."))),
TC1(14,
 ("Zuhören lernen",
  """In Vorlesungen, Seminaren und Gesprächen verbringen Studierende einen großen Teil ihrer Zeit mit Zuhören. (1) ___ Dabei ist Zuhören eine anspruchsvolle Fähigkeit, die man trainieren kann.

Kommunikationsforscher unterscheiden zwischen passivem und aktivem Zuhören. (2) ___ Aktive Zuhörer dagegen versuchen, das Gesagte wirklich zu verstehen, und zeigen dies auch.

Dazu gehört etwa, Nachfragen zu stellen oder das Gehörte mit eigenen Worten zusammenzufassen. (3) ___ Zugleich signalisieren sie dem Gegenüber, dass man sich für das Gesagte interessiert.

Eine der größten Hürden ist die eigene Ungeduld. (4) ___ Wer gedanklich schon an seiner Antwort feilt, nimmt nur noch einen Teil des Gesagten wahr.

Auch digitale Geräte erschweren das Zuhören. (5) ___ Studien zeigen, dass schon ein auf dem Tisch liegendes Smartphone die Qualität eines Gesprächs mindern kann.

In manchen Studiengängen, etwa in Medizin oder Psychologie, wird Zuhören inzwischen gezielt geübt. (6) ___ Ihre Erfahrung: Patienten fühlen sich besser verstanden und geben mehr Informationen preis.""",
  [("Trotzdem wird kaum gelehrt, wie man richtig zuhört.","Contraste; luego «Dabei» es entrenable."),
   ("Passive Zuhörer nehmen Informationen auf, ohne sich aktiv mit ihnen auseinanderzusetzen.","Primera forma; «dagegen» la activa."),
   ("Solche Techniken helfen, Missverständnisse zu vermeiden.","«Solche Techniken»; «Zugleich»."),
   ("Viele Menschen überlegen sich bereits, was sie sagen wollen, während der andere noch spricht.","Concreta la impaciencia."),
   ("Wer nebenbei Nachrichten liest, ist nur halb bei der Sache.","Concreta; luego el estudio del móvil."),
   ("Angehende Ärztinnen trainieren dort Gespräche mit Schauspielern, die Patienten darstellen.","«Ihre Erfahrung» se refiere a ellas."),],
  ["Gute Zuhörer reden grundsätzlich weniger als andere.",
   "Vorlesungen werden an den meisten Hochschulen abgeschafft."]),
 ("Gründen aus der Hochschule",
  ["Aus Hochschulen gehen immer mehr Unternehmen hervor. Studierende, Absolventen und Forschende gründen Start-ups, um Ideen aus Studium und Forschung in Produkte und Dienstleistungen umzusetzen. Besonders häufig entstehen solche Ausgründungen in den Bereichen Software, Medizintechnik und erneuerbare Energien. Bekannt werden naturgemäß vor allem die Erfolgsgeschichten, die gern mit einer Garage oder einer schlaflosen Nacht beginnen. Weniger glanzvoll, aber weitaus typischer ist der Weg eines Teams, das vier Jahre lang an einem Verfahren zur Reinigung von Abwasser tüftelte, zweimal beinahe aufgab und inzwischen elf Personen beschäftigt, ohne dass je eine Zeitung darüber berichtet hätte.",
   "Viele Hochschulen unterstützen Gründungswillige mit eigenen Zentren. Dort erhalten sie Beratung zu Geschäftsmodellen, Finanzierung und Recht, können an Workshops teilnehmen und finden Räume, in denen sie arbeiten können. Manche Hochschulen haben zudem eigene Wettbewerbe, bei denen die besten Ideen mit Preisgeldern ausgezeichnet werden. Hilfreich ist nach Aussage vieler Beteiligter vor allem der Austausch untereinander. Wer am Nachbartisch jemanden sitzen hat, der gerade denselben Ärger mit dem Finanzamt durchmacht, fühlt sich weniger allein. Gelegentlich finden sich auf diesem Weg auch Partner, die einander ergänzen: hier der Chemiker mit einer brillanten Idee, dort die Betriebswirtin, die ihm schonend beibringt, dass sie so niemand kaufen wird.",
   "Eine wichtige Finanzierungsquelle ist das Programm EXIST des Bundeswirtschaftsministeriums. Es unterstützt Gründerteams aus Hochschulen für bis zu ein Jahr mit einem Stipendium und Sachmitteln, damit sie ihre Idee zu einem Geschäftsplan weiterentwickeln können. Für forschungsintensive Projekte gibt es eine weitere Förderlinie mit längerer Laufzeit. Der Antrag gilt als anspruchsvoll, wird von vielen im Nachhinein aber als heilsam bezeichnet, weil er dazu zwingt, die eigene Begeisterung in nüchterne Zahlen zu übersetzen. Wer genau soll das Produkt kaufen, zu welchem Preis und weshalb nicht bei der Konkurrenz? Eine Gründerin sagt, sie habe beim Ausfüllen drei Mal geweint und dabei mehr gelernt als in ihrem gesamten Masterstudium.",
   "Ein häufiges Konfliktfeld betrifft die Rechte an Erfindungen. Wer an einer Hochschule angestellt ist, muss Erfindungen, die im Rahmen seiner Tätigkeit entstehen, in der Regel der Hochschule melden. Die Hochschule kann diese dann für sich beanspruchen und dem Start-up eine Lizenz erteilen. Verhandlungen darüber ziehen sich mitunter lange hin und können Gründungen verzögern. Für Außenstehende ist kaum nachvollziehbar, warum das so schwierig sein muss. In einem viel zitierten Fall stritten sich die Beteiligten anderthalb Jahre lang über einen Prozentsatz, während ein Unternehmen im Ausland ein ganz ähnliches Gerät auf den Markt brachte. Einige Universitäten arbeiten daher inzwischen mit Musterverträgen, die von vornherein festlegen, wer was bekommt.",
   "Im internationalen Vergleich gilt Deutschland trotz aller Fortschritte nicht als Vorreiter. Kritiker bemängeln, dass Gründungen an vielen Hochschulen noch immer wenig Ansehen genießen und eine wissenschaftliche Karriere als der eigentliche Weg gilt. Zudem fehle es an Wagniskapital für die Wachstumsphase, sodass erfolgreiche Start-ups häufig von ausländischen Investoren übernommen würden. Auch das Scheitern wird anders bewertet als in manchen anderen Ländern. Wer nach drei Jahren mit leeren Händen dasteht, muss sich hierzulande rechtfertigen, während er andernorts als jemand gilt, der nun weiß, wie es geht. Gründerinnen, die selbst einmal gescheitert sind und trotzdem weitergemacht haben, werden deshalb gern als Gäste in Seminare eingeladen."],
  [("Wo erfährt man, wie lange ein bestimmtes Förderprogramm unterstützt?","c","Hasta un año."),
   ("Wo wird beschrieben, wem Erfindungen von Hochschulbeschäftigten gehören können?","d","La universidad puede reclamarlas."),
   ("Wo steht, in welchen Branchen besonders viele Ausgründungen entstehen?","a","Software, medicina, energías."),
   ("Wo geht es um das Image von Gründungen im Hochschulbetrieb?","e","Poco prestigio."),
   ("Wo erfährt man, welche Unterstützung Gründungszentren bieten?","b","Asesoramiento, talleres, espacios."),
   ("Wo wird ein Mangel an Investitionskapital beklagt?","e","Falta capital riesgo."),]),
 ("",
  """Wer an einer deutschen Universität Medizin studieren möchte, braucht in der Regel hervorragende Abiturnoten. Seit Jahren übersteigt die Zahl der Bewerberinnen und Bewerber die Zahl der Studienplätze um ein Vielfaches. Auf einen Platz kommen je nach Jahr vier bis fünf Interessierte.

Lange Zeit war die Abiturnote das fast alleinige Kriterium. Wer keine Eins vor dem Komma hatte, musste oft jahrelang warten. Das Bundesverfassungsgericht entschied jedoch im Jahr 2017, dass das Vergabeverfahren teilweise verfassungswidrig sei. Unter anderem dürfe die Wartezeit nicht unbegrenzt lang sein, und die Hochschulen müssten neben der Note weitere Kriterien berücksichtigen.

Seitdem hat sich das Verfahren deutlich verändert. Ein Teil der Plätze wird weiterhin nach der Abiturnote vergeben. Für einen weiteren Teil berücksichtigen die Hochschulen zusätzliche Kriterien, etwa die Ergebnisse eines fachspezifischen Studierfähigkeitstests, eine abgeschlossene Ausbildung in einem Gesundheitsberuf oder Auswahlgespräche. Die klassische Wartezeitquote wurde abgeschafft und durch eine Quote ersetzt, die Bewerbern ohne Spitzennoten eine Chance geben soll, wenn sie in anderen Bereichen überzeugen.

Ein besonderes Instrument ist die sogenannte Landarztquote, die mehrere Bundesländer eingeführt haben. Bewerber können dabei einen Studienplatz erhalten, auch wenn ihre Note nicht ausreicht, wenn sie sich verpflichten, nach dem Studium für eine bestimmte Zeit in einer unterversorgten ländlichen Region zu arbeiten. Wer diese Verpflichtung nicht erfüllt, muss eine hohe Vertragsstrafe zahlen.

Die Landarztquote ist umstritten. Befürworter sehen darin eine Möglichkeit, dem Ärztemangel auf dem Land zu begegnen. Kritiker wenden ein, dass sich junge Menschen bereits mit achtzehn oder neunzehn Jahren für viele Jahre festlegen müssten, ohne zu wissen, wie sich ihr Leben entwickeln wird. Zudem sei fraglich, ob die Quote das eigentliche Problem löse, da viele Regionen vor allem wegen fehlender Infrastruktur unattraktiv seien.

Fachleute sind sich einig, dass mehr Studienplätze ein wichtiger Teil der Lösung wären. Ein Medizinstudienplatz ist allerdings sehr teuer, und die Kosten tragen die Länder. Einige haben die Zahl der Plätze in den letzten Jahren erhöht, andere haben neue medizinische Fakultäten gegründet. Ob dies ausreicht, um den künftigen Bedarf zu decken, ist ungewiss.""",
  [("Auf jeden Medizinstudienplatz kommen mehrere Bewerber.","R","Cuatro o cinco."),
   ("Das Bundesverfassungsgericht erklärte das gesamte Vergabeverfahren für verfassungswidrig.","F","«teilweise»."),
   ("Nach dem Urteil sollten Hochschulen weitere Kriterien neben der Note berücksichtigen.","R","Así lo exigió."),
   ("Heute wird kein Studienplatz mehr nach der Abiturnote vergeben.","F","Una parte sigue por nota."),
   ("Eine Ausbildung in einem Gesundheitsberuf kann bei der Auswahl helfen.","R","Criterio adicional."),
   ("Die Wartezeitquote gibt es weiterhin.","F","Abolida."),
   ("Die Landarztquote gibt es in allen Bundesländern.","F","En varios."),
   ("Die Vertragsstrafe bei der Landarztquote beträgt 250.000 Euro.","N","No se da la cifra."),
   ("Kritiker halten die frühe Festlegung junger Menschen für problematisch.","R","A los 18 o 19 años."),
   ("Medizinstudienplätze werden vom Bund finanziert.","F","Los pagan los Länder."),
   ("Die meisten Medizinstudierenden möchten später in einer Großstadt arbeiten.","N","No se dice.")],
  (["Der lange Weg zum Medizinstudium","Medizinstudium künftig ohne Zulassungsbeschränkung","Landärzte verdienen mehr als Klinikärzte"],0,"Tema global; las otras contradicen o no aparecen."))),
]
TELC_C1_LESEN+=[
TC1(15,
 ("Die Kunst des Zitierens",
  """Wer wissenschaftlich arbeitet, baut auf den Erkenntnissen anderer auf. (1) ___ Zitate und Quellenangaben machen sichtbar, welche Gedanken von wem stammen.

Für Studienanfänger sind die Regeln des Zitierens oft verwirrend. (2) ___ In den Geisteswissenschaften sind Fußnoten üblich, in den Naturwissenschaften Kurzbelege im Text.

Grundsätzlich unterscheidet man zwischen direkten und indirekten Zitaten. (3) ___ Bei einem indirekten Zitat wird der Gedanke mit eigenen Worten wiedergegeben, die Quelle aber trotzdem angegeben.

Ein häufiger Fehler besteht darin, zu viel wörtlich zu zitieren. (4) ___ Lehrende erwarten, dass Studierende fremde Gedanken einordnen und mit eigenen Überlegungen verbinden.

Hilfreich sind Literaturverwaltungsprogramme. (5) ___ Viele Hochschulen stellen solche Programme ihren Studierenden kostenlos zur Verfügung.

Am Ende gilt eine einfache Regel. (6) ___ Im Zweifel lieber einmal zu viel als einmal zu wenig zitieren.""",
  [("Damit diese Leistung gewürdigt wird, müssen sie kenntlich gemacht werden.","«sie» = los conocimientos ajenos; luego citas."),
   ("Je nach Fach gelten unterschiedliche Konventionen.","Concreta; luego humanidades vs. ciencias."),
   ("Bei einem direkten Zitat wird eine Stelle wörtlich übernommen und in Anführungszeichen gesetzt.","Primera clase; luego la indirecta."),
   ("Eine Arbeit, die überwiegend aus Zitaten besteht, zeigt wenig eigene Leistung.","Por qué es error; luego lo que esperan."),
   ("Mit ihnen lassen sich Quellen sammeln, ordnen und automatisch im gewünschten Format angeben.","«ihnen»; luego la gratuidad."),
   ("Jeder Gedanke, der nicht von einem selbst stammt, muss belegt werden.","Regla; luego «Im Zweifel»."),],
  ["Fußnoten wurden in den Naturwissenschaften erfunden.",
   "Indirekte Zitate müssen nicht belegt werden."]),
 ("Teilzeitstudium",
  ["Nicht alle Studierenden können sich voll auf ihr Studium konzentrieren. Wer nebenher arbeitet, Kinder betreut oder Angehörige pflegt, hat oft nicht die Zeit, das vorgesehene Pensum zu bewältigen. Für sie bieten immer mehr Hochschulen ein offizielles Teilzeitstudium an, in dem die Regelstudienzeit entsprechend verlängert wird. Eine Krankenschwester etwa, die mit achtunddreißig ein Studium der Pflegewissenschaft aufgenommen hat, arbeitet weiterhin an drei Tagen auf ihrer Station. Donnerstags und freitags sitzt sie im Seminar, mit müden Augen, wie sie sagt, aber mit dem angenehmen Gefühl, dass am Ende des Tages niemand nach ihr klingelt.",
   "Der Anteil der Studierenden, die offiziell in Teilzeit eingeschrieben sind, ist dennoch gering. Viele studieren de facto in Teilzeit, sind aber formal als Vollzeitstudierende eingeschrieben. Ein Grund dafür ist, dass das BAföG grundsätzlich nur für ein Vollzeitstudium gezahlt wird. Wer offiziell in Teilzeit studiert, verliert in der Regel den Anspruch. In den Statistiken entsteht dadurch ein verzerrtes Bild. Dort erscheinen Menschen als Langzeitstudierende, die in Wirklichkeit zügig vorankommen, gemessen an der Zeit, die ihnen zur Verfügung steht. Manche von ihnen berichten, sie müssten sich bei jeder Familienfeier aufs Neue dafür rechtfertigen, dass sie noch immer nicht fertig seien.",
   "Auch das Angebot ist begrenzt. Nicht alle Studiengänge können in Teilzeit studiert werden, vor allem in Fächern mit hohem Praxisanteil oder festen Laborzeiten ist dies schwierig. Zudem sind Lehrveranstaltungen meist nicht auf die Bedürfnisse Teilzeitstudierender zugeschnitten; Abend- oder Wochenendkurse sind die Ausnahme. Hinzu kommt, dass viele Module aufeinander aufbauen und nur einmal im Jahr angeboten werden. Wer einen Termin nicht wahrnehmen kann, wartet zwölf Monate auf den nächsten. Ein Dekan vergleicht den Studienplan mit einem Uhrwerk: Man könne es nicht einfach langsamer laufen lassen, sondern müsse es dafür auseinandernehmen und neu zusammensetzen. Dazu fehle den meisten Instituten schlicht das Personal.",
   "Studierende, die ein Teilzeitstudium gewählt haben, äußern sich in Befragungen überwiegend zufrieden. Sie schätzen es, ohne ständigen Zeitdruck studieren zu können. Gleichzeitig berichten manche von dem Gefühl, im Studium nicht richtig dazuzugehören, weil sie seltener an der Hochschule sind und weniger Kontakt zu Kommilitonen haben. Wer nur dienstags da ist, bekommt eben nicht mit, dass am Mittwoch spontan gegrillt wurde, und versteht am darauffolgenden Dienstag die Anspielungen nicht. Eine Studentin hat daraus den Schluss gezogen, die Initiative selbst zu ergreifen. Einmal im Monat lädt sie zum Frühstück ein, und zwar bewusst alle, unabhängig davon, wie viele Stunden sie auf dem Campus verbringen.",
   "Bildungsforscher fordern, das Teilzeitstudium stärker zu fördern und die Studienfinanzierung entsprechend anzupassen. Angesichts des Fachkräftemangels und des Ziels, mehr Menschen ein Studium zu ermöglichen, sei es nicht mehr zeitgemäß, das Vollzeitstudium als einzigen Normalfall zu betrachten. Als Vorbild wird häufig auf Länder verwiesen, in denen es selbstverständlich ist, auch mit vierzig noch einmal für einige Jahre an die Hochschule zurückzukehren, Kurs für Kurs und neben dem Beruf. Dort fragt niemand nach dem Alter oder nach Lücken im Lebenslauf. Bis sich eine solche Haltung hierzulande durchsetzt, dürfte freilich noch einige Zeit vergehen."],
  [("Wo erfährt man, warum sich viele nicht offiziell als Teilzeitstudierende einschreiben?","b","Perderían el BAföG."),
   ("Wo wird beschrieben, für wen ein Teilzeitstudium gedacht ist?","a","Trabajo, hijos, cuidados."),
   ("Wo steht, dass sich manche Teilzeitstudierende von der Hochschulgemeinschaft ausgeschlossen fühlen?","d","No se sienten parte."),
   ("Wo geht es darum, welche Fächer sich schlecht für ein Teilzeitstudium eignen?","c","Mucha práctica o laboratorio."),
   ("Wo wird eine politische Forderung formuliert?","e","Adaptar la financiación."),
   ("Wo erfährt man, dass Kurse selten zu ungewöhnlichen Zeiten stattfinden?","c","Tarde o fin de semana son excepción."),]),
 ("",
  """Rund ein Drittel aller Lebensmittel, die weltweit produziert werden, landet nach Schätzungen der Vereinten Nationen nicht auf dem Teller, sondern im Müll. In Deutschland werfen private Haushalte im Durchschnitt pro Kopf und Jahr etwa achtzig Kilogramm Lebensmittel weg. Damit verursachen sie mehr als die Hälfte der gesamten Lebensmittelabfälle; der Rest entfällt auf Landwirtschaft, Verarbeitung, Handel und Gastronomie.

Forschende haben untersucht, warum Lebensmittel in Haushalten verschwendet werden. Häufig wird zu viel eingekauft, weil Großpackungen günstiger erscheinen oder weil der Einkauf nicht geplant wurde. Hinzu kommt eine falsche Lagerung, durch die Lebensmittel schneller verderben. Einen erheblichen Anteil haben zudem Missverständnisse beim Mindesthaltbarkeitsdatum. Viele Verbraucher halten es für ein Verfallsdatum und werfen Produkte weg, sobald es überschritten ist, obwohl diese oft noch einwandfrei sind.

Die Bundesregierung hat sich zum Ziel gesetzt, die Lebensmittelverschwendung bis 2030 auf Ebene des Handels und der Verbraucher zu halbieren. Dazu setzt sie vor allem auf freiwillige Vereinbarungen mit Branchen und auf Aufklärungskampagnen. Kritiker halten diese Instrumente für unzureichend und verweisen auf andere Länder. In Frankreich etwa sind große Supermärkte gesetzlich verpflichtet, unverkaufte, noch genießbare Lebensmittel an gemeinnützige Organisationen abzugeben.

In Deutschland gibt es ein solches Gesetz bislang nicht. Viele Supermärkte arbeiten freiwillig mit den Tafeln zusammen, die Lebensmittel an Bedürftige verteilen. Daneben sind Initiativen wie das Foodsharing entstanden, bei dem Freiwillige Lebensmittel bei Betrieben abholen und weiterverteilen. Auch Apps, über die Restaurants und Bäckereien übrig gebliebene Speisen zu reduzierten Preisen anbieten, erfreuen sich wachsender Beliebtheit.

Rechtlich umstritten ist das sogenannte Containern, also das Mitnehmen weggeworfener Lebensmittel aus Abfallbehältern von Supermärkten. Es kann in Deutschland als Diebstahl bestraft werden, da der Müll rechtlich weiterhin dem Supermarkt gehört. Das Bundesverfassungsgericht hat dies im Jahr 2020 bestätigt. Mehrere Politiker haben sich seitdem für eine Entkriminalisierung ausgesprochen.

Fachleute betonen, dass Lebensmittelverschwendung nicht nur ein ethisches, sondern auch ein ökologisches Problem ist. Für die Herstellung von Lebensmitteln werden Wasser, Energie und Flächen benötigt, und bei der Entsorgung entstehen Treibhausgase. Wer weniger wegwirft, leistet also auch einen Beitrag zum Klimaschutz.""",
  [("Private Haushalte verursachen in Deutschland mehr als die Hälfte der Lebensmittelabfälle.","R","«mehr als die Hälfte»."),
   ("Großpackungen führen dazu, dass manche Menschen zu viel kaufen.","R","Parecen más baratas."),
   ("Viele Verbraucher verwechseln das Mindesthaltbarkeitsdatum mit einem Verfallsdatum.","R","Malentendido frecuente."),
   ("Die Bundesregierung will die Verschwendung bis 2030 vollständig beenden.","F","Reducirla a la mitad."),
   ("In Deutschland sind Supermärkte gesetzlich zur Abgabe unverkaufter Lebensmittel verpflichtet.","F","No hay tal ley (sí en Francia)."),
   ("Die Tafeln werden vom Staat finanziert.","N","No se dice."),
   ("Beim Foodsharing holen Freiwillige Lebensmittel bei Betrieben ab.","R","Definición."),
   ("Containern ist in Deutschland ausdrücklich erlaubt.","F","Puede castigarse como robo."),
   ("Das Bundesverfassungsgericht hat die Strafbarkeit des Containerns aufgehoben.","F","La confirmó."),
   ("Die meisten Deutschen unterstützen eine Entkriminalisierung des Containerns.","N","Solo se habla de algunos políticos."),
   ("Bei der Entsorgung von Lebensmitteln entstehen Treibhausgase.","R","Así lo dice el texto.")],
  (["Zu gut für die Tonne: Warum so viel Essen im Müll landet","Supermärkte verschenken alle Reste","Mindesthaltbarkeitsdatum wird abgeschafft"],0,"Tema global; las otras son falsas según el texto."))),
TC1(16,
 ("Musik beim Lernen",
  """Viele Studierende lernen mit Kopfhörern. (1) ___ Doch ob Musik beim Lernen hilft oder schadet, ist unter Forschenden umstritten.

Einige Studien deuten darauf hin, dass Musik die Stimmung hebt. (2) ___ Wer gut gelaunt ist, lernt nach dieser Annahme motivierter und ausdauernder.

Andere Untersuchungen zeigen jedoch, dass Musik die Konzentration beeinträchtigen kann. (3) ___ Das Gehirn muss dann Sprache aus zwei Quellen gleichzeitig verarbeiten.

Entscheidend scheint auch die Art der Aufgabe zu sein. (4) ___ Beim Auswendiglernen oder Verstehen komplexer Texte schneiden Versuchspersonen in Stille dagegen meist besser ab.

Zudem spielen persönliche Unterschiede eine Rolle. (5) ___ Introvertierte Menschen lassen sich nach einigen Studien leichter ablenken als extrovertierte.

Fachleute empfehlen deshalb, selbst auszuprobieren, was funktioniert. (6) ___ Wer merkt, dass er dieselbe Seite dreimal lesen muss, sollte die Musik vielleicht ausschalten.""",
  [("Manche schwören auf klassische Musik, andere auf elektronische Klänge ohne Text.","Desarrolla; luego «Doch»."),
   ("Eine bessere Stimmung kann wiederum die Leistung positiv beeinflussen.","Encadena; luego la suposición."),
   ("Das gilt besonders für Lieder mit Text, wenn man gleichzeitig liest oder schreibt.","Concreta; luego dos fuentes de lenguaje."),
   ("Bei einfachen, eintönigen Tätigkeiten kann Musik durchaus förderlich sein.","Contraste con «dagegen» en tareas complejas."),
   ("Nicht jeder reagiert gleich auf Hintergrundgeräusche.","Diferencias; luego introvertidos/extrovertidos."),
   ("Ein guter Hinweis ist dabei das eigene Leseverständnis.","«dabei»; luego el ejemplo de la página."),],
  ["Klassische Musik macht nachweislich intelligenter.",
   "Kopfhörer schaden auf Dauer dem Gehör aller Studierenden."]),
 ("Das Studium im Alter",
  ["An deutschen Hochschulen sitzen nicht nur junge Menschen. Zahlreiche Seniorinnen und Senioren nutzen die Möglichkeit, als Gasthörer an Lehrveranstaltungen teilzunehmen. Manche Universitäten bieten zudem eigene Programme an, die sich ausdrücklich an Menschen im Ruhestand richten, etwa ein „Studium im Alter“ oder eine „Universität des dritten Lebensalters“. Zu erkennen sind sie häufig daran, dass sie zehn Minuten vor Beginn mit gespitztem Bleistift in der ersten Reihe sitzen, während sich die übrigen Plätze erst nach und nach füllen. Einige waren selbst einmal an derselben Fakultät eingeschrieben und stellen verwundert fest, dass zwar die Tafeln verschwunden sind, die Stühle jedoch noch genauso unbequem sind wie vor fünfzig Jahren.",
   "Die Gründe für ein Studium im Alter sind vielfältig. Viele möchten sich mit Themen beschäftigen, für die im Berufsleben keine Zeit war, etwa Geschichte, Philosophie oder Kunstgeschichte. Andere suchen geistige Anregung und Kontakt zu anderen Menschen. Ein Abschluss steht dabei meist nicht im Vordergrund. Ein ehemaliger Lokführer erfüllte sich mit siebenundsechzig einen Jugendtraum und besucht seither jedes Semester zwei Vorlesungen. Er habe vierzig Jahre lang aus dem Fenster auf Burgen und Klöster geschaut, sagt er, und nie gewusst, wer sie eigentlich gebaut habe. Jetzt wisse er es und langweile damit gelegentlich seine Enkel.",
   "Gasthörer zahlen in der Regel eine Gebühr pro Semester, die je nach Hochschule zwischen etwa fünfzig und mehreren Hundert Euro liegt. Dafür können sie Vorlesungen besuchen, an Seminaren teilnehmen, sofern Plätze frei sind, und die Bibliothek nutzen. Prüfungen dürfen sie in der Regel nicht ablegen. Die Anmeldung erfolgt meist zu Beginn des Semesters im Sekretariat und ist rasch erledigt; ein Abiturzeugnis muss niemand vorlegen. Mancherorts wird ein eigenes Verzeichnis veröffentlicht, in dem alle geöffneten Veranstaltungen aufgeführt sind. Wer etwas anderes hören möchte, bittet am besten direkt die Dozentin um Erlaubnis, was in kleineren Fächern erfahrungsgemäß selten abgelehnt wird.",
   "Nicht überall stoßen ältere Studierende auf Begeisterung. In überfüllten Hörsälen beklagen jüngere Studierende mitunter, dass Senioren ihnen Sitzplätze wegnehmen oder Seminare durch lange Wortbeiträge dominieren. Manche Hochschulen haben deshalb Regeln eingeführt, etwa dass Gasthörer nur an Veranstaltungen mit freien Kapazitäten teilnehmen dürfen. Mitunter genügt freilich ein klärendes Wort. In einem Seminar über die Nachkriegszeit fühlten sich einige Zwanzigjährige von einem älteren Herrn gestört, der jede Sitzung mit einer persönlichen Erinnerung eröffnete. Die Dozentin bat ihn, seine Erlebnisse für einen gemeinsamen Nachmittag aufzuheben. Zu diesem Termin kamen dann mehr Zuhörer als zu manchem Referat.",
   "Viele Lehrende schätzen die älteren Teilnehmenden dagegen ausdrücklich. Sie bringen Lebenserfahrung und oft großes Interesse mit, was Diskussionen bereichern kann. Studien zeigen zudem, dass geistige Aktivität im Alter das Risiko für einen kognitiven Abbau verringern kann. Eine Professorin für Literatur erzählt, sie bereite sich auf Kurse mit gemischtem Publikum gründlicher vor als auf andere. Die Älteren läsen nämlich tatsächlich alles, was auf der Liste stehe, und fragten nach, wenn etwas nicht einleuchte. Punkte bräuchten sie nicht, sie wollten es einfach wissen. Für eine Lehrende gebe es kaum ein schöneres Kompliment."],
  [("Wo erfährt man, was Gasthörer nicht dürfen?","c","No pueden hacer exámenes."),
   ("Wo wird von Spannungen zwischen Generationen berichtet?","d","Quejas de los jóvenes."),
   ("Wo steht, welche Fächer bei älteren Studierenden beliebt sind?","b","Historia, filosofía…"),
   ("Wo geht es um gesundheitliche Vorteile eines Studiums im Alter?","e","Menor deterioro cognitivo."),
   ("Wo erfährt man, wie viel ein Studium als Gasthörer kostet?","c","De 50 a varios cientos de euros."),
   ("Wo werden spezielle Programme für Senioren erwähnt?","a","«Studium im Alter»."),]),
 ("",
  """Wer an einer deutschen Hochschule studiert, merkt schnell, dass Englisch längst nicht mehr nur ein Fach unter vielen ist. Die Zahl englischsprachiger Studiengänge ist in den letzten Jahren stark gestiegen, vor allem im Masterbereich. Inzwischen werden an deutschen Hochschulen weit über tausend Masterprogramme vollständig auf Englisch angeboten.

Die Hochschulen verfolgen damit mehrere Ziele. Zum einen wollen sie internationale Studierende gewinnen, die kein Deutsch sprechen. Zum anderen sollen deutsche Studierende auf einen Arbeitsmarkt vorbereitet werden, auf dem Englischkenntnisse zunehmend vorausgesetzt werden. Schließlich spielt die internationale Sichtbarkeit eine Rolle, etwa in Hochschulrankings.

Die Entwicklung stößt jedoch auch auf Kritik. Sprachwissenschaftler und Verbände zur Pflege der deutschen Sprache befürchten, dass Deutsch als Wissenschaftssprache an Bedeutung verliert. Wenn Fachbegriffe nur noch auf Englisch gelehrt würden, könnten Absolventen ihre Fachkenntnisse später kaum auf Deutsch vermitteln – etwa gegenüber Patienten, Kunden oder Schülern.

Auch die Qualität der Lehre wird diskutiert. Nicht alle Lehrenden beherrschen das Englische so gut, dass sie komplexe Inhalte ebenso differenziert vermitteln können wie in ihrer Muttersprache. Untersuchungen zeigen, dass Vorlesungen auf Englisch teilweise weniger interaktiv sind und Studierende seltener Fragen stellen. Einige Hochschulen bieten ihren Lehrenden deshalb Sprachkurse an.

Ein weiterer Kritikpunkt betrifft die Integration internationaler Studierender. Wer ausschließlich auf Englisch studiert, lernt häufig kaum Deutsch. Das erschwert nicht nur den Alltag, sondern auch die Arbeitssuche nach dem Studium, denn in vielen Unternehmen ist Deutsch nach wie vor die Arbeitssprache. Viele internationale Absolventen verlassen Deutschland deshalb wieder, obwohl sie eigentlich bleiben möchten.

Einige Hochschulen haben daraus Konsequenzen gezogen. Sie verpflichten internationale Studierende in englischsprachigen Programmen zu begleitenden Deutschkursen oder bieten Studiengänge an, die schrittweise von Englisch auf Deutsch wechseln. Fachleute sprechen sich generell für eine Mehrsprachigkeit aus, bei der Englisch das Deutsche ergänzt, aber nicht ersetzt.""",
  [("Die Zahl englischsprachiger Studiengänge ist vor allem im Bachelor gestiegen.","F","Sobre todo en el máster."),
   ("Englischsprachige Studiengänge sollen auch die Position in Rankings verbessern.","R","Visibilidad internacional."),
   ("Kritiker befürchten, dass Absolventen ihr Fachwissen nicht mehr auf Deutsch weitergeben können.","R","Pacientes, clientes, alumnos."),
   ("Alle Lehrenden sprechen hervorragend Englisch.","F","No todos."),
   ("In englischsprachigen Vorlesungen stellen Studierende teilweise seltener Fragen.","R","Menos interactivas."),
   ("Die Sprachkurse für Lehrende werden vom DAAD finanziert.","N","No se dice."),
   ("Internationale Studierende in englischen Programmen lernen meist gut Deutsch.","F","A menudo apenas."),
   ("In vielen Unternehmen wird überwiegend Deutsch gesprochen.","R","Lengua de trabajo."),
   ("Viele internationale Absolventen verlassen Deutschland, obwohl sie bleiben möchten.","R","Así lo dice."),
   ("Die meisten internationalen Studierenden kommen aus englischsprachigen Ländern.","N","No se dice."),
   ("Fachleute fordern, Englisch solle Deutsch an Hochschulen ganz ersetzen.","F","Complementar, no sustituir.")],
  (["Studieren auf Englisch: Chancen und Risiken","Deutsch wird an Hochschulen verboten","Internationale Studierende meiden Deutschland"],0,"Recoge ventajas y críticas."))),
]
TELC_C1_LESEN+=[
TC1(17,
 ("Reallabore",
  """Wissenschaft findet nicht nur im Labor statt. (1) ___ Immer häufiger erproben Forschende neue Lösungen direkt im Alltag – in sogenannten Reallaboren.

Ein Reallabor kann ein Stadtviertel, ein Dorf oder ein Unternehmen sein. (2) ___ So wird etwa getestet, ob sich durch neue Mobilitätsangebote der Autoverkehr in einem Quartier verringern lässt.

Das Besondere ist die Zusammenarbeit. (3) ___ Bewohnerinnen und Bewohner bringen ihr Wissen über den Ort ein und gestalten die Experimente mit.

Die Vorteile liegen auf der Hand. (4) ___ Zudem steigt die Akzeptanz neuer Maßnahmen, wenn die Betroffenen von Anfang an beteiligt sind.

Allerdings bringt das Format auch Schwierigkeiten mit sich. (5) ___ Wissenschaftliche Gütekriterien wie Vergleichbarkeit und Wiederholbarkeit lassen sich daher nur eingeschränkt erfüllen.

Kritiker fragen zudem, was nach dem Ende eines Projekts geschieht. (6) ___ Damit sich der Aufwand lohnt, müssten erfolgreiche Ansätze dauerhaft übernommen werden.""",
  [("Viele gesellschaftliche Probleme lassen sich unter kontrollierten Bedingungen nur begrenzt untersuchen.","Razón; luego «Immer häufiger» en la vida real."),
   ("Dort werden Veränderungen unter realen Bedingungen ausprobiert und wissenschaftlich begleitet.","«Dort»; luego el ejemplo."),
   ("Forschende arbeiten eng mit Verwaltung, Unternehmen und Zivilgesellschaft zusammen.","Colaboración; luego los vecinos."),
   ("Ergebnisse sind unmittelbar praxisnah und lassen sich leichter umsetzen.","Ventaja; «Zudem»."),
   ("In der Wirklichkeit lassen sich nicht alle Einflussfaktoren kontrollieren.","Dificultad; «daher» criterios limitados."),
   ("Häufig laufen die Experimente nach wenigen Jahren aus, ohne dass Ergebnisse verstetigt werden.","Lo que pasa al final; luego la exigencia."),],
  ["Reallabore gibt es ausschließlich in Großstädten.",
   "Die meisten Reallabore werden von Unternehmen finanziert."]),
 ("Lernen in Gruppen",
  ["Lerngruppen sind für viele Studierende ein fester Bestandteil der Prüfungsvorbereitung. Sie bieten die Möglichkeit, Stoff gemeinsam zu wiederholen, Fragen zu klären und sich gegenseitig zu motivieren. Besonders in Fächern mit viel Rechenarbeit, etwa Mathematik oder Ingenieurwissenschaften, sind sie weit verbreitet. Manche entstehen zufällig, weil zwei Kommilitoninnen nach der Vorlesung vor derselben unlösbaren Aufgabe sitzen, andere werden regelrecht per Aushang gesucht. Und mitunter überdauern sie ihren eigentlichen Zweck: Eine Runde angehender Maschinenbauer, die sich vor der ersten Mechanikklausur zusammengefunden hatte, trifft sich noch zwanzig Jahre später einmal im Jahr, mittlerweile allerdings ohne Taschenrechner.",
   "Lernforscher betonen, dass das Erklären eine der wirksamsten Lernmethoden ist. Wer einem anderen einen Sachverhalt erläutern muss, merkt schnell, wo er selbst noch Lücken hat. In Lerngruppen profitieren deshalb nicht nur diejenigen, die Hilfe erhalten, sondern auch diejenigen, die erklären. Das liegt daran, dass man sich beim stillen Lesen leicht etwas vormacht. Der Text klingt vertraut, also glaubt man, ihn verstanden zu haben. Erst die arglose Nachfrage eines anderen, weshalb das eigentlich so sei, bringt das vermeintliche Wissen ins Wanken. Wer gerade allein ist, kann sich im Übrigen behelfen, indem er den Stoff laut seiner Katze vorträgt, auch wenn diese selten nachfragt.",
   "Damit eine Lerngruppe funktioniert, sind allerdings einige Voraussetzungen nötig. Fachleute empfehlen eine Größe von drei bis fünf Personen, feste Termine und eine gemeinsame Vorbereitung. Jedes Mitglied sollte die Inhalte vorab allein bearbeitet haben, damit die gemeinsame Zeit für Fragen und Diskussionen genutzt werden kann. Bewährt hat es sich außerdem, zu Beginn festzulegen, was an diesem Tag geschafft werden soll, und jemanden zu bestimmen, der die Uhr im Auge behält. Pausen gehören ausdrücklich dazu. Auch der Ort will gut gewählt sein: Im Café ist die Stimmung besser, in einem Gruppenraum der Bibliothek erfahrungsgemäß die Ausbeute.",
   "Probleme entstehen häufig, wenn die Mitglieder sehr unterschiedliche Ziele oder Arbeitsweisen haben. Wenn einige gut vorbereitet erscheinen und andere nicht, entsteht schnell Frust. Auch die Gefahr, sich zu verplaudern und vom eigentlichen Thema abzukommen, ist nicht zu unterschätzen. Ein Student der Betriebswirtschaft beschreibt, wie sich in seiner Runde einer zum heimlichen Vorlesungsersatz entwickelt habe. Drei hätten mitgeschrieben, er habe geredet, und nach jeder Sitzung sei er müde und schlecht gelaunt nach Hause gegangen. Ausgesprochen habe er das erst nach Wochen. Seither werde reihum gewechselt, und einer, dem das zu anstrengend geworden sei, komme nicht mehr.",
   "Seit der Pandemie haben sich digitale Lerngruppen etabliert. Über Videokonferenzen und gemeinsame Online-Dokumente können Studierende auch dann zusammenarbeiten, wenn sie an verschiedenen Orten wohnen. Viele Studierende kombinieren inzwischen beide Formen: Treffen vor Ort vor wichtigen Prüfungen und Online-Sitzungen im Semester. Was am Bildschirm verloren geht, ist das Beiläufige. Man sieht nicht, dass die Nachbarin schon seit zehn Minuten auf dieselbe Zeile starrt, und das Stück Kuchen, das über einen schwierigen Beweis hinweghilft, lässt sich nicht hochladen. Dafür entfällt die Fahrt durch die halbe Stadt, und wer etwas verpasst hat, kann im gemeinsamen Protokoll nachlesen, worüber gesprochen wurde."],
  [("Wo erfährt man, wie groß eine Lerngruppe idealerweise sein sollte?","c","Tres a cinco."),
   ("Wo wird erklärt, warum auch die Erklärenden profitieren?","b","Descubren sus lagunas."),
   ("Wo geht es um Konflikte innerhalb von Lerngruppen?","d","Frustración por distinta preparación."),
   ("Wo steht, in welchen Fächern Lerngruppen besonders üblich sind?","a","Matemáticas, ingenierías."),
   ("Wo wird beschrieben, wie Studierende Präsenz- und Online-Treffen verbinden?","e","Combinan ambas."),
   ("Wo erfährt man, was jedes Mitglied vor dem Treffen tun sollte?","c","Trabajar el contenido antes."),]),
 ("",
  """Die Klimakrise beschäftigt nicht nur Politik und Wissenschaft, sondern zunehmend auch die Psyche vieler Menschen. Unter dem Begriff „Klimaangst“ beschreiben Psychologinnen und Psychologen Sorgen, Ängste und Gefühle der Hilflosigkeit angesichts der Erderwärmung. Besonders junge Menschen sind betroffen. In einer internationalen Befragung von zehntausend jungen Erwachsenen gaben mehr als die Hälfte an, sich sehr oder extrem besorgt über den Klimawandel zu fühlen.

Fachleute betonen, dass Klimaangst keine psychische Erkrankung ist. Sie sei vielmehr eine angemessene Reaktion auf eine reale Bedrohung. Problematisch werde sie erst, wenn sie den Alltag dauerhaft beeinträchtige, etwa durch Schlafstörungen, Konzentrationsprobleme oder sozialen Rückzug. In solchen Fällen könne eine professionelle Unterstützung sinnvoll sein.

Interessant ist, wie unterschiedlich Menschen mit ihren Sorgen umgehen. Manche verdrängen das Thema, andere werden aktiv. Untersuchungen deuten darauf hin, dass Engagement, etwa in Umweltgruppen, die Belastung verringern kann. Das Gefühl, etwas tun zu können, wirke der Hilflosigkeit entgegen. Allerdings kann auch Engagement belasten, wenn Erfolge ausbleiben und sich Frustration einstellt.

Auch an Hochschulen wird das Thema zunehmend wahrgenommen. Einige psychologische Beratungsstellen bieten Gesprächsgruppen an, in denen Studierende sich über ihre Gefühle austauschen können. Lehrende berichten, dass Studierende in umweltbezogenen Fächern besonders häufig mit belastenden Inhalten konfrontiert seien, da sie sich täglich mit Daten über Artensterben, Dürren und steigende Meeresspiegel beschäftigen.

Wie sollte über den Klimawandel kommuniziert werden? Kommunikationsforscher warnen vor einer reinen Katastrophenrhetorik. Wer ausschließlich bedrohliche Szenarien vermittelt, riskiere, dass sich Menschen abwenden oder in Resignation verfallen. Wirkungsvoller sei es, neben den Risiken auch Handlungsmöglichkeiten und Lösungen aufzuzeigen, ohne die Lage zu beschönigen.

Manche Psychologen weisen darauf hin, dass Klimaangst auch Ausdruck von Verantwortungsgefühl und Mitgefühl sei. Es gehe nicht darum, diese Gefühle zu beseitigen, sondern einen Umgang mit ihnen zu finden, der handlungsfähig macht.""",
  [("Mehr als die Hälfte der Befragten gab an, sehr oder extrem besorgt zu sein.","R","Así lo dice."),
   ("Die Befragung wurde ausschließlich in Deutschland durchgeführt.","F","Internacional."),
   ("Fachleute stufen Klimaangst grundsätzlich als psychische Krankheit ein.","F","No es una enfermedad."),
   ("Klimaangst kann problematisch werden, wenn sie den Alltag dauerhaft beeinträchtigt.","R","Ejemplos: sueño, concentración."),
   ("Engagement kann die Belastung durch Klimaangst verringern.","R","El sentimiento de poder hacer algo."),
   ("Engagement ist in jedem Fall entlastend.","F","Puede frustrar."),
   ("Frauen sind häufiger von Klimaangst betroffen als Männer.","N","No se compara por sexo."),
   ("Einige Beratungsstellen bieten Gesprächsgruppen zum Thema an.","R","Así es."),
   ("Studierende in umweltbezogenen Fächern sind laut Lehrenden besonders betroffen.","R","Datos diarios sobre catástrofes."),
   ("Kommunikationsforscher empfehlen, vor allem Katastrophenszenarien zu zeigen.","F","Advierten contra ello."),
   ("Die Gesprächsgruppen sind nur für Studierende der Psychologie geöffnet.","N","No se dice.")],
  (["Wenn die Sorge ums Klima belastet","Klimawandel weniger dramatisch als gedacht","Studierende verlieren das Interesse an Umweltthemen"],0,"Tema central; las otras contradicen."))),
TC1(18,
 ("Die Debatte um Tierversuche",
  """In der biomedizinischen Forschung werden in Deutschland jedes Jahr mehrere Millionen Tiere eingesetzt. (1) ___ Die meisten von ihnen sind Mäuse, Ratten und Fische.

Tierversuche sind in Deutschland streng reguliert. (2) ___ Die Behörden prüfen dabei unter anderem, ob das Ziel nicht auch ohne Tiere erreicht werden kann.

Als Leitlinie gilt das sogenannte 3R-Prinzip. (3) ___ Versuche sollen also ersetzt, die Zahl der Tiere verringert und ihr Leiden gemindert werden.

In den letzten Jahren wurden zahlreiche Alternativmethoden entwickelt. (4) ___ Damit lassen sich bestimmte Fragestellungen bereits ohne Tierversuche beantworten.

Ganz verzichten können Forschende nach eigener Aussage dennoch nicht. (5) ___ Die Wirkung eines Medikaments auf den gesamten Körper lasse sich mit Zellkulturen nicht vollständig erfassen.

Tierschutzorganisationen halten dagegen, dass Ergebnisse aus Tierversuchen sich oft nicht auf den Menschen übertragen lassen. (6) ___ Sie fordern deshalb, deutlich mehr Geld in tierfreie Methoden zu investieren.""",
  [("Hinzu kommen Tiere, die für Versuchszwecke gezüchtet, aber nicht verwendet werden.","Completa la cifra; luego qué animales."),
   ("Jeder Versuch muss beantragt und genehmigt werden.","Concreta la regulación; «dabei»."),
   ("Die drei R stehen für Replace, Reduce und Refine.","Define; «also»."),
   ("Dazu gehören etwa Organmodelle aus menschlichen Zellen und Computersimulationen.","«Damit»."),
   ("Viele Prozesse im lebenden Organismus seien zu komplex, um sie nachzubilden.","Razón; luego el ejemplo del medicamento."),
   ("Viele Wirkstoffe, die im Tierversuch erfolgreich waren, scheitern später in Studien mit Menschen.","Argumento; luego la exigencia."),],
  ["Viele Menschen verzichten aus ethischen Gründen auf Fleisch.",
   "Die meisten Versuchstiere sind Hunde und Katzen."]),
 ("Lehramt studieren",
  ["Deutschland fehlen Lehrkräfte. Nach Prognosen der Kultusministerkonferenz werden in den kommenden Jahren Zehntausende Stellen an Schulen nicht mit ausgebildeten Lehrerinnen und Lehrern besetzt werden können. Besonders groß ist der Mangel an Grundschulen, Berufsschulen und in Fächern wie Mathematik, Physik und Informatik. In einem Dorf in Brandenburg blieb eine ausgeschriebene Stelle für Physik drei Jahre lang unbesetzt, obwohl die Gemeinde eine günstige Wohnung und sogar einen Umzugswagen anbot. Der Unterricht fand in dieser Zeit entweder gar nicht statt oder wurde von einem pensionierten Kollegen übernommen, der eigentlich nur ein paar Wochen hatte aushelfen wollen.",
   "Das Lehramtsstudium ist in Deutschland zweistufig aufgebaut. Auf das Studium an einer Universität mit Bachelor und Master oder Staatsexamen folgt der Vorbereitungsdienst, das Referendariat, das je nach Bundesland zwölf bis vierundzwanzig Monate dauert. Erst danach können Absolventen als vollwertige Lehrkräfte arbeiten. Diese zweite Phase haben viele in durchwachsener Erinnerung. Man unterrichtet bereits eigene Klassen, wird dabei jedoch regelmäßig besucht und beurteilt. Eine Berufsanfängerin erzählt, sie habe vor solchen Terminen bis tief in die Nacht Arbeitsblätter laminiert, die am nächsten Morgen in elf Minuten abgearbeitet gewesen seien. Wer diese Zeit übersteht, den bringt so schnell nichts mehr aus der Fassung.",
   "Um den Mangel zu lindern, setzen viele Bundesländer auf Quer- und Seiteneinsteiger. Das sind Menschen mit einem anderen Hochschulabschluss, die ohne Lehramtsstudium an Schulen unterrichten, oft nach einer kurzen Qualifizierung und berufsbegleitenden Fortbildung. Kritiker befürchten, dass dadurch die Qualität des Unterrichts leidet. In den Kollegien ist die Stimmung gemischt. Mancher fragt sich, weshalb er selbst sieben Jahre lang gelernt hat, was andere in wenigen Wochen erfassen sollen. Eine frühere Apothekerin, die nun Chemie unterrichtet, kann das verstehen. Fachlich habe sie nie Bedenken gehabt, sagt sie. Dass man dreißig Vierzehnjährige nach der großen Pause erst einmal zum Sitzen bringen müsse, habe ihr allerdings niemand erklärt.",
   "Ein Problem ist auch die hohe Abbruchquote im Lehramtsstudium, insbesondere in den mathematisch-naturwissenschaftlichen Fächern. Viele Studierende unterschätzen die fachlichen Anforderungen. Einige Universitäten haben deshalb Eignungsberatungen und praxisorientierte Elemente bereits zu Beginn des Studiums eingeführt, damit Interessierte früh prüfen können, ob der Beruf zu ihnen passt. Eine Studentin schildert, sie habe Mathematik gewählt, weil sie darin in der Schule immer die Beste gewesen sei. Im ersten Semester habe sie dann plötzlich vor Zeichen gesessen, deren Bedeutung sie nicht einmal habe erraten können. Durchgehalten habe sie dank eines Praktikums an einer Gesamtschule, bei dem ihr klar geworden sei, wofür sie sich eigentlich quäle.",
   "Lehrkräfte werden in den meisten Bundesländern verbeamtet, was ein sicheres Einkommen und eine gute Altersversorgung bedeutet. Dennoch gilt der Beruf als anspruchsvoll. Neben dem Unterricht gehören Korrekturen, Elterngespräche, Konferenzen und zunehmend auch Aufgaben der Inklusion und Digitalisierung zum Alltag. Umfragen zeigen, dass sich viele Lehrkräfte überlastet fühlen. Gefragt, warum sie trotzdem bleiben, erzählen viele keine großen Geschichten. Es ist der Junge, der ein halbes Jahr geschwiegen hat und sich auf einmal meldet, oder die Postkarte einer ehemaligen Schülerin, die inzwischen selbst unterrichtet. Mit solchen Augenblicken lässt sich keine Statistik füllen, wohl aber ein ganzer Schultag überstehen, an dem ansonsten wenig gelungen ist."],
  [("Wo erfährt man, wie lange das Referendariat dauert?","b","12 a 24 meses."),
   ("Wo wird beschrieben, wer ohne Lehramtsstudium unterrichten kann?","c","Personas con otro título."),
   ("Wo geht es um Maßnahmen gegen Studienabbrüche?","d","Asesoramiento de aptitud."),
   ("Wo steht, in welchen Schulformen besonders viele Lehrkräfte fehlen?","a","Primaria y FP."),
   ("Wo werden Vorteile des Lehrerberufs genannt?","e","Funcionariado, pensión."),
   ("Wo erfährt man etwas über die Arbeitsbelastung von Lehrkräften?","e","Se sienten sobrecargados."),]),
 ("",
  """Fahrräder prägen das Bild vieler Universitätsstädte. In Münster, Freiburg oder Göttingen ist das Rad für Studierende das wichtigste Verkehrsmittel. Doch auch in Städten, in denen Radfahren lange als gefährlich und unbequem galt, steigen immer mehr Menschen aufs Fahrrad. Die Pandemie hat diesen Trend noch verstärkt, und der Absatz von Elektrofahrrädern hat Rekordwerte erreicht.

Damit wächst der Druck auf die Städte, ihre Infrastruktur anzupassen. Vielerorts sind Radwege zu schmal, enden abrupt oder verlaufen auf Gehwegen, was zu Konflikten mit Fußgängern führt. Verkehrsplaner fordern deshalb breite, durchgehende und baulich vom Autoverkehr getrennte Radwege. In einigen Städten wurden während der Pandemie sogenannte Pop-up-Radwege eingerichtet, also provisorische Fahrspuren, die mit Markierungen und Baken vom Autoverkehr abgegrenzt wurden. Manche davon sind inzwischen dauerhaft geworden.

Als Vorbild gelten häufig die Niederlande und Dänemark. In Kopenhagen werden nach Angaben der Stadt mehr als vierzig Prozent aller Wege zur Arbeit oder Ausbildung mit dem Fahrrad zurückgelegt. Möglich wurde dies durch jahrzehntelange Investitionen in ein dichtes Netz sicherer Radwege, Fahrradbrücken und großzügige Abstellanlagen.

In Deutschland ist der Umbau oft mühsam. Platz in den Städten ist knapp, und jeder Meter, der dem Radverkehr zugeschlagen wird, fehlt an anderer Stelle – meist bei Parkplätzen oder Fahrspuren für Autos. Entsprechend heftig fallen die Diskussionen aus. Einzelhändler befürchten, dass ihnen Kundschaft verloren geht, wenn Parkplätze wegfallen. Studien aus mehreren Städten deuten jedoch darauf hin, dass Händler den Anteil der Autofahrer unter ihren Kunden häufig überschätzen.

Auch die Sicherheit ist ein wichtiges Thema. Zwar ist die Zahl der Verkehrstoten insgesamt gesunken, bei Radfahrenden jedoch nicht im gleichen Maß. Besonders gefährlich sind Kreuzungen und abbiegende Lastwagen, deren Fahrer Radfahrer im toten Winkel übersehen. Abbiegeassistenten, die vor solchen Situationen warnen, sind für neue Lastwagen in der EU inzwischen vorgeschrieben.

Für Hochschulen ist das Thema ebenfalls relevant. Viele haben überdachte Fahrradstellplätze, Reparaturstationen und Duschen für Radfahrende eingerichtet. Einige beteiligen sich an Leihradsystemen, die Studierende und Beschäftigte kostenlos oder vergünstigt nutzen können.""",
  [("In Münster ist das Fahrrad für Studierende das wichtigste Verkehrsmittel.","R","Así lo dice."),
   ("Der Verkauf von Elektrofahrrädern ist während der Pandemie zurückgegangen.","F","Ventas récord."),
   ("Radwege auf Gehwegen führen zu Konflikten mit Fußgängern.","R","Así lo dice."),
   ("Alle Pop-up-Radwege wurden nach der Pandemie wieder entfernt.","F","Algunos son permanentes."),
   ("In Kopenhagen wird mehr als jeder dritte Arbeits- oder Ausbildungsweg mit dem Rad zurückgelegt.","R","Más del 40 %."),
   ("Kopenhagen hat seine Radwege innerhalb weniger Jahre gebaut.","F","Décadas de inversión."),
   ("In Freiburg gibt es mehr Fahrräder als Einwohner.","N","No se dice."),
   ("Händler überschätzen laut Studien oft den Anteil der Kunden, die mit dem Auto kommen.","R","Así lo indican."),
   ("Die Zahl der getöteten Radfahrer ist stärker gesunken als die aller Verkehrstoten.","F","No en la misma medida."),
   ("Abbiegeassistenten sind für alle Lastwagen in der EU vorgeschrieben.","F","Solo para nuevos."),
   ("Die Leihradsysteme der Hochschulen werden von den Studierendenwerken betrieben.","N","No se dice quién los gestiona.")],
  (["Mehr Platz fürs Rad – aber auf wessen Kosten?","Autos werden aus allen Städten verbannt","Radfahren in Deutschland so sicher wie nie"],0,"Recoge el conflicto de espacio; las otras exageran o contradicen."))),
]
TELC_C1_LESEN+=[
TC1(19,
 ("Wissenschaft in leichter Sprache",
  """Wissenschaftliche Texte gelten als schwer verständlich. (1) ___ Für Fachleute ist das kein Problem, für die breite Öffentlichkeit aber schon.

Dabei haben viele Menschen ein Interesse an Forschungsergebnissen. (2) ___ Wer etwa wissen will, ob ein neues Medikament hilft, stößt schnell auf Fachartikel, die er kaum verstehen kann.

Einige Fachzeitschriften verlangen deshalb von ihren Autoren eine allgemeinverständliche Zusammenfassung. (3) ___ Sie soll in wenigen Sätzen erklären, was untersucht wurde und warum es wichtig ist.

Das Schreiben solcher Texte fällt vielen Forschenden schwer. (4) ___ Zudem befürchten manche, dass sie durch Vereinfachungen ungenau werden.

Kommunikationsexperten halten diese Sorge für teilweise berechtigt. (5) ___ Es komme darauf an, das Wesentliche korrekt darzustellen, ohne jedes Detail erklären zu wollen.

Inzwischen gibt es an vielen Hochschulen Kurse, in denen verständliches Schreiben geübt wird. (6) ___ Auch für die eigene Forschung sei es hilfreich, die Kernaussage einer Arbeit klar formulieren zu können.""",
  [("Sie enthalten viele Fachbegriffe und setzen umfangreiches Vorwissen voraus.","Concreta la dificultad; luego expertos vs. público."),
   ("Besonders gilt das für Themen, die das eigene Leben betreffen, wie Gesundheit oder Ernährung.","Concreta el interés; luego el ejemplo del medicamento."),
   ("Diese erscheint neben der fachlichen Zusammenfassung.","«Sie» la resume; ubicación."),
   ("Sie sind es gewohnt, für ein Fachpublikum zu schreiben.","Por qué cuesta; «Zudem»."),
   ("Vereinfachung bedeute aber nicht automatisch Verfälschung.","Matiz; luego lo esencial."),
   ("Die Teilnehmenden berichten, dass sie dabei auch selbst etwas lernen.","Experiencia; luego «Auch für die eigene Forschung»."),],
  ["Fachzeitschriften werden heute fast nur noch von Laien gelesen.",
   "Allgemeinverständliche Texte sind grundsätzlich fehlerhaft."]),
 ("Studieren mit Behinderung",
  ["Rund elf Prozent der Studierenden in Deutschland haben nach eigenen Angaben eine gesundheitliche Beeinträchtigung, die sich auf das Studium auswirkt. Dazu gehören neben Seh-, Hör- oder Mobilitätsbeeinträchtigungen vor allem psychische Erkrankungen und chronische Krankheiten. Viele dieser Beeinträchtigungen sind für andere nicht sichtbar. Entsprechend häufig stoßen Betroffene auf ungläubige Reaktionen. Eine Studentin mit einer rheumatischen Erkrankung erzählt, man habe sie im Aufzug schon öfter vorwurfsvoll gemustert, weil sie nur in den zweiten Stock fahre. An guten Tagen nehme sie die Treppe, an schlechten könne sie kaum den Stift halten. Erklären wolle sie das nicht jedem Fremden, und eigentlich müsse sie es auch nicht.",
   "Hochschulen sind gesetzlich verpflichtet, die Belange von Studierenden mit Behinderung zu berücksichtigen. Ein zentrales Instrument ist der sogenannte Nachteilsausgleich. Er ermöglicht etwa eine Verlängerung der Bearbeitungszeit bei Klausuren, eine andere Prüfungsform oder die Nutzung technischer Hilfsmittel. Der Ausgleich muss beantragt und durch ärztliche Atteste oder andere Nachweise begründet werden. Um eine Bevorzugung handelt es sich dabei ausdrücklich nicht. Wer aufgrund einer Sehbehinderung doppelt so lange braucht, um eine Aufgabe überhaupt zu entziffern, hat mit zusätzlicher Zeit keinen Vorsprung, sondern lediglich dieselben Voraussetzungen wie alle anderen. An den fachlichen Anforderungen ändert sich nichts, und im Zeugnis wird die Regelung nicht erwähnt.",
   "Viele Studierende, die Anspruch auf einen Nachteilsausgleich hätten, stellen keinen Antrag. Gründe dafür sind fehlende Informationen, die Sorge vor Stigmatisierung und der Aufwand des Verfahrens. Gerade bei psychischen Erkrankungen scheuen sich manche, ihre Situation offenzulegen. Ein Student mit einer Angststörung hat zwei Semester lang geschwiegen und Prüfungen einfach nicht angetreten. Er habe sich eingeredet, andere hätten es viel schwerer, und außerdem gefürchtet, die Dozenten würden ihn fortan mit anderen Augen sehen. Als er schließlich doch zum Prüfungsamt ging, sei die Angelegenheit in zwanzig Minuten besprochen gewesen. Geärgert habe er sich nur über das verlorene Jahr.",
   "Jede Hochschule hat eine Beauftragte oder einen Beauftragten für Studierende mit Behinderung. Diese beraten Betroffene, vermitteln zwischen Studierenden und Lehrenden und setzen sich für den Abbau von Barrieren ein. Neben baulichen Hindernissen, etwa fehlenden Aufzügen, spielen dabei zunehmend auch digitale Barrieren eine Rolle, zum Beispiel nicht barrierefreie Lernplattformen. Oft geht es um Dinge, die sich mit gutem Willen rasch ändern ließen: ein Mikrofon, das auch bei Wortmeldungen aus dem Publikum benutzt wird, Folien mit ausreichend großer Schrift oder ein Seminar, das ins Erdgeschoss verlegt wird. Eine von ihnen berichtet, sie werde am häufigsten von Lehrenden angerufen, die etwas richtig machen wollten und schlicht nicht wüssten, wie.",
   "Für die Finanzierung des Studiums gibt es verschiedene Unterstützungsmöglichkeiten. Beim BAföG kann die Förderungshöchstdauer verlängert werden, wenn sich das Studium behinderungsbedingt verzögert. Für besondere Hilfsmittel oder Studienassistenz können Leistungen der Eingliederungshilfe beantragt werden. Die Verfahren gelten allerdings als kompliziert und langwierig. Wer beispielsweise eine Mitschreibkraft für Vorlesungen benötigt, muss dies oft Monate vor Semesterbeginn anmelden, zu einem Zeitpunkt also, an dem der Stundenplan noch gar nicht feststeht. Selbsthilfegruppen haben deshalb Leitfäden erstellt, in denen Schritt für Schritt erklärt wird, welche Stelle wofür zuständig ist und an welcher Reihenfolge man sich orientieren sollte."],
  [("Wo erfährt man, welche Arten von Beeinträchtigungen besonders häufig sind?","a","Psíquicas y crónicas."),
   ("Wo steht, warum viele keinen Nachteilsausgleich beantragen?","c","Información, estigma, esfuerzo."),
   ("Wo wird erklärt, welche Form ein Nachteilsausgleich haben kann?","b","Más tiempo, otra forma de examen."),
   ("Wo geht es um Hindernisse im digitalen Bereich?","d","Plataformas no accesibles."),
   ("Wo erfährt man, dass sich die BAföG-Förderung verlängern lässt?","e","Duración máxima ampliable."),
   ("Wo werden die Aufgaben einer bestimmten Ansprechperson beschrieben?","d","Asesorar y mediar."),]),
 ("",
  """Wer an einer Hochschule forscht, ist häufig auf Drittmittel angewiesen, also auf Gelder, die zusätzlich zum regulären Haushalt eingeworben werden. Sie stammen etwa von der Deutschen Forschungsgemeinschaft, von Bundes- und Landesministerien, von der Europäischen Union, von Stiftungen oder von Unternehmen. In den letzten Jahrzehnten ist ihr Anteil an der Finanzierung der Hochschulen stark gestiegen.

Befürworter sehen darin ein Mittel, um Qualität zu fördern. Da Anträge von Fachleuten begutachtet werden, setzten sich im Wettbewerb die besten Projekte durch. Zudem ermöglichten Drittmittel Forschung, die mit den Grundmitteln allein nicht finanzierbar wäre, etwa große Verbundprojekte oder teure Geräte.

Kritiker verweisen hingegen auf die Schattenseiten. Das Schreiben von Anträgen kostet viel Zeit, und die Erfolgsquoten sind bei vielen Programmen niedrig. Bei der Deutschen Forschungsgemeinschaft wird je nach Förderlinie nur ein Teil der Anträge bewilligt. Die Zeit, die in erfolglose Anträge fließt, fehle für die eigentliche Forschung und für die Lehre.

Ein weiteres Problem ist die Befristung. Da Drittmittelprojekte meist auf wenige Jahre angelegt sind, werden auch die Stellen der Mitarbeitenden entsprechend befristet. Für Nachwuchswissenschaftler bedeutet das häufig eine Kette kurzer Verträge. Gewerkschaften fordern deshalb, die Grundfinanzierung der Hochschulen zu erhöhen, damit mehr Dauerstellen geschaffen werden können.

Besonders kontrovers wird die Finanzierung durch Unternehmen diskutiert. Kooperationen mit der Wirtschaft können den Austausch zwischen Forschung und Praxis fördern und Studierenden Einblicke in Berufsfelder eröffnen. Kritiker befürchten jedoch, dass Unternehmen Einfluss auf Forschungsfragen oder die Veröffentlichung von Ergebnissen nehmen. Mehrere Fälle, in denen Verträge zwischen Hochschulen und Konzernen bekannt wurden, haben die Forderung nach Transparenz verstärkt.

Einige Hochschulen veröffentlichen inzwischen Listen ihrer Kooperationsverträge mit Unternehmen. Eine gesetzliche Pflicht dazu besteht bislang nur in wenigen Bundesländern. Wissenschaftsorganisationen haben Leitlinien formuliert, nach denen die Freiheit der Forschung auch bei Kooperationen gewahrt bleiben muss. Dazu gehört insbesondere, dass Forschende ihre Ergebnisse unabhängig vom Ausgang veröffentlichen dürfen.""",
  [("Drittmittel sind Gelder, die über den regulären Haushalt hinaus eingeworben werden.","R","Definición."),
   ("Drittmittel stammen ausschließlich von staatlichen Stellen.","F","También fundaciones y empresas."),
   ("Der Anteil der Drittmittel an der Hochschulfinanzierung ist gesunken.","F","Ha aumentado mucho."),
   ("Befürworter meinen, durch die Begutachtung setzten sich gute Projekte durch.","R","Competencia."),
   ("Bei der Deutschen Forschungsgemeinschaft werden alle Anträge bewilligt.","F","Solo una parte."),
   ("Die durchschnittliche Bearbeitungszeit eines Antrags beträgt sechs Monate.","N","No se dice."),
   ("Drittmittelstellen sind häufig befristet.","R","Proyectos de pocos años."),
   ("Gewerkschaften fordern mehr Grundfinanzierung für Hochschulen.","R","Para crear puestos fijos."),
   ("Kooperationen mit Unternehmen werden von allen Seiten kritisiert.","F","También se ven ventajas."),
   ("In allen Bundesländern müssen Hochschulen ihre Kooperationsverträge veröffentlichen.","F","Solo en unos pocos."),
   ("Die meisten Kooperationsverträge betreffen die Pharmaindustrie.","N","No se dice.")],
  (["Forschung mit fremdem Geld: Chancen und Risiken","Unternehmen übernehmen die Hochschulen","Drittmittel werden abgeschafft"],0,"Recoge ventajas y críticas."))),
TC1(20,
 ("Schlaf und Studium",
  """Studierende schlafen im Durchschnitt weniger, als Schlafforscher empfehlen. (1) ___ Gerade in Prüfungsphasen wird die Nacht oft zum Tag gemacht.

Dabei ist Schlaf für das Lernen unverzichtbar. (2) ___ Wer nach dem Lernen ausreichend schläft, kann sich am nächsten Tag deutlich besser an die Inhalte erinnern.

Schlafmangel wirkt sich zudem auf die Konzentration aus. (3) ___ Studien zeigen, dass schon eine Nacht mit wenig Schlaf die Leistung in Tests messbar verschlechtert.

Ein Grund für den Schlafmangel ist der unregelmäßige Tagesablauf vieler Studierender. (4) ___ Hinzu kommen Nebenjobs, Freizeitaktivitäten und das abendliche Starren auf Bildschirme.

Hinzu kommt der biologische Rhythmus junger Erwachsener. (5) ___ Veranstaltungen um acht Uhr morgens passen daher schlecht zu ihrer inneren Uhr.

Einige Hochschulen haben darauf reagiert. (6) ___ Erste Auswertungen deuten darauf hin, dass die Studierenden dadurch ausgeschlafener und aufmerksamer sind.""",
  [("Viele kommen nur auf fünf bis sechs Stunden pro Nacht.","Concreta el déficit; luego los exámenes."),
   ("Im Schlaf werden neue Informationen gefestigt und ins Langzeitgedächtnis übertragen.","Por qué; luego la consecuencia práctica."),
   ("Wer müde ist, macht mehr Fehler und reagiert langsamer.","Concentración; luego estudios."),
   ("Vorlesungen beginnen an manchen Tagen früh, an anderen erst am Nachmittag.","Irregularidad; «Hinzu kommen»."),
   ("Sie werden abends später müde und wachen morgens später auf.","Ritmo; «daher» las clases a las 8."),
   ("Sie verlegen Pflichtveranstaltungen nach Möglichkeit nicht mehr in die frühen Morgenstunden.","Reacción; «dadurch»."),],
  ["Studierende trinken grundsätzlich zu viel Kaffee.",
   "Mittagsschlaf ist an Hochschulen verboten."]),
 ("Bibliotheksausweis für alle",
  ["Hochschulbibliotheken sind nicht nur für Studierende und Beschäftigte da. In vielen Fällen können auch Bürgerinnen und Bürger ohne Hochschulzugehörigkeit einen Bibliotheksausweis erhalten. Die Bedingungen sind unterschiedlich: Manche Bibliotheken verlangen eine Jahresgebühr, andere stellen den Ausweis kostenlos aus. Vielen Menschen ist diese Möglichkeit gar nicht bekannt. Eine Rentnerin aus Münster gesteht, sie sei dreißig Jahre lang an dem großen Backsteingebäude vorbeigeradelt, in der Annahme, man müsse dort am Eingang ein Diplom vorzeigen. Verlangt habe man schließlich lediglich ihren Personalausweis und eine Unterschrift. Seitdem gehe sie jeden Mittwoch hin.",
   "Die Bestände wissenschaftlicher Bibliotheken unterscheiden sich deutlich von denen öffentlicher Stadtbibliotheken. Statt Romanen und Ratgebern stehen hier Fachbücher, wissenschaftliche Zeitschriften und Sammlungen historischer Werke im Vordergrund. Für Menschen, die sich intensiv mit einem Thema beschäftigen wollen, etwa für Heimatforscher oder Autoren, sind sie deshalb eine wertvolle Ressource. Manche Schätze lagern in Magazinen, die kein Besucher betreten darf, und müssen eigens bestellt werden: handgezeichnete Landkarten, Briefe längst vergessener Gelehrter oder Kochbücher aus dem Barock. Ein Krimiautor hat dort für seinen letzten Roman wochenlang in alten Polizeiberichten geblättert. Die besten Einfälle, sagt er, habe er nicht erfunden, sondern gefunden.",
   "Eingeschränkt ist für externe Nutzer allerdings häufig der Zugang zu digitalen Angeboten. Lizenzen für elektronische Zeitschriften und Datenbanken gelten meist nur für Angehörige der Hochschule. Externe können diese Inhalte deshalb oft nur an Rechnern in der Bibliothek selbst nutzen, nicht aber von zu Hause aus. Verantwortlich dafür sind nicht die Bibliotheken, sondern die Verlage, die ihre Preise nach der Zahl der Nutzer berechnen. Für manche Einrichtung verschlingen solche Verträge inzwischen einen größeren Teil des Etats als alle gedruckten Bücher zusammen. Immerhin erscheint ein wachsender Teil der Forschung frei im Netz, sodass man in etlichen Fächern auch ohne Sonderrechte recht weit kommt.",
   "Viele Bibliotheken bieten zudem Führungen und Schulungen an, die sich auch an die allgemeine Öffentlichkeit richten. Schülerinnen und Schüler der Oberstufe lernen dort etwa, wie man für eine Facharbeit recherchiert. Für Schulen sind solche Angebote eine willkommene Vorbereitung auf das wissenschaftliche Arbeiten. Beim ersten Besuch herrscht oft ehrfürchtiges Schweigen, das spätestens dann endet, wenn die Klasse entdeckt, dass sich die Regale im Untergeschoss auf Knopfdruck bewegen. Die Mitarbeiterin, die solche Gruppen betreut, setzt auf kleine Rätsel statt auf Vorträge. Wer herausfinden soll, welches Buch eine bestimmte Professorin im Jahr 1921 ausgeliehen hat, merkt sich den Weg durch den Katalog fast nebenbei.",
   "Die Öffnung der Bibliotheken wird überwiegend positiv bewertet. In Prüfungsphasen kommt es allerdings mitunter zu Engpässen bei den Arbeitsplätzen. Einige Bibliotheken reservieren deshalb in diesen Zeiten bestimmte Bereiche ausschließlich für Studierende. Beschwerden gibt es nach Auskunft der meisten Häuser nur wenige. Vielmehr entstehen mitunter unerwartete Begegnungen, etwa wenn ein pensionierter Ingenieur einer Studentin, die am Nebentisch leise vor sich hin schimpft, eine Formel erklärt. Im Gegenzug zeigte sie ihm, wie man einen Artikel auf das eigene Telefon lädt. Seither grüßen sich die beiden."],
  [("Wo erfährt man, warum externe Nutzer manche Inhalte nicht von zu Hause aus abrufen können?","c","Licencias."),
   ("Wo steht, dass Schüler in Bibliotheken das Recherchieren lernen?","d","Trabajo de investigación."),
   ("Wo wird erklärt, wie sich die Bestände von denen der Stadtbibliotheken unterscheiden?","b","Libros especializados."),
   ("Wo geht es um Kosten für einen Ausweis?","a","Cuota anual o gratis."),
   ("Wo erfährt man, wie Bibliotheken auf Platzmangel reagieren?","e","Zonas reservadas."),
   ("Wo werden Gruppen genannt, für die wissenschaftliche Bibliotheken besonders nützlich sind?","b","Investigadores locales, autores."),]),
 ("",
  """Künstliche Intelligenz verändert das Studium schneller, als viele erwartet hatten. Programme, die auf Anfrage Texte schreiben, Code erzeugen oder komplexe Sachverhalte zusammenfassen, sind für Studierende frei verfügbar. Umfragen zeigen, dass ein Großteil der Studierenden solche Werkzeuge bereits nutzt, etwa zum Verstehen schwieriger Texte, zur Ideenfindung oder zur Überarbeitung eigener Formulierungen.

Die Hochschulen haben unterschiedlich reagiert. Einige haben anfangs den Einsatz in Prüfungsleistungen generell untersagt, andere haben schnell Leitlinien veröffentlicht, die einen transparenten Umgang verlangen. Inzwischen setzt sich vielerorts die Auffassung durch, dass ein pauschales Verbot weder durchsetzbar noch sinnvoll ist. Stattdessen sollen Lehrende für ihre Veranstaltungen festlegen, ob und in welchem Umfang KI genutzt werden darf, und Studierende müssen die Nutzung offenlegen.

Rechtlich ist die Lage nicht in allen Punkten geklärt. Grundsätzlich gilt, dass eine Prüfungsleistung eine eigenständige Leistung sein muss. Wer einen Text vollständig von einem Programm erzeugen lässt und als eigenen ausgibt, täuscht. Schwieriger ist die Bewertung, wenn KI nur für einzelne Arbeitsschritte eingesetzt wurde, etwa zur Gliederung oder sprachlichen Glättung. Hier kommt es auf die jeweiligen Vorgaben an.

Viele Lehrende überdenken auch ihre Prüfungsformate. Hausarbeiten, die sich mithilfe von KI in kurzer Zeit erstellen lassen, verlieren an Aussagekraft. Als Alternativen werden mündliche Prüfungen, Präsentationen, Klausuren unter Aufsicht oder Aufgaben genannt, in denen Studierende ihren Arbeitsprozess dokumentieren und reflektieren müssen. Manche Lehrende lassen Studierende bewusst mit KI-Texten arbeiten und diese kritisch prüfen.

Fachleute weisen darauf hin, dass der Umgang mit KI selbst eine wichtige Kompetenz sei. Wer die Werkzeuge nutzt, muss ihre Grenzen kennen. Die Programme erzeugen mitunter Inhalte, die plausibel klingen, aber falsch sind, und erfinden gelegentlich Quellen, die es gar nicht gibt. Zudem stellen sich Fragen des Datenschutzes, wenn persönliche oder unveröffentlichte Daten in die Programme eingegeben werden.

Wie sich die Hochschulbildung langfristig verändern wird, ist offen. Einig sind sich viele Beobachter darin, dass Fähigkeiten wie kritisches Denken, Urteilsvermögen und die Fähigkeit, Informationen einzuordnen, eher wichtiger werden. Gerade diese Fähigkeiten zu fördern, sehen sie als zentrale Aufgabe der Hochschulen.""",
  [("Ein Großteil der Studierenden nutzt bereits KI-Werkzeuge.","R","Según encuestas."),
   ("Alle Hochschulen haben den Einsatz von KI von Anfang an verboten.","F","Reacciones diferentes."),
   ("Vielerorts gilt ein generelles Verbot inzwischen als nicht sinnvoll.","R","Ni aplicable ni útil."),
   ("Studierende müssen die Nutzung von KI offenlegen.","R","Según las directrices."),
   ("Die rechtliche Lage ist vollständig geklärt.","F","No en todos los puntos."),
   ("Wer einen vollständig von KI erzeugten Text als eigenen abgibt, täuscht.","R","Así lo dice."),
   ("Die meisten Hochschulen haben Hausarbeiten bereits abgeschafft.","N","Se habla de alternativas, no de su abolición; no hay cifras."),
   ("KI-Programme geben gelegentlich Quellen an, die nicht existieren.","R","Inventan fuentes."),
   ("KI-Programme liefern stets korrekte Informationen.","F","A veces plausibles pero falsos."),
   ("Die Nutzung von KI an Hochschulen wird von der EU finanziell gefördert.","N","No se dice."),
   ("Kritisches Denken wird nach Ansicht vieler Beobachter an Bedeutung verlieren.","F","Será más importante.")],
  (["Studieren mit KI: Zwischen Verbot und Verantwortung","Hochschulen verbieten KI endgültig","KI ersetzt Professorinnen und Professoren"],0,"Recoge el debate; las otras contradicen el texto."))),
]
