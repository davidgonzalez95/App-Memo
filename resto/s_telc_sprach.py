# telc Deutsch B1/B2 · Sprachbausteine (2 Teile) y C1 (22 huecos), Modellsätze 2–20, mismo formato que telc-*-sprach-1.
# Las opciones se barajan con semilla fija (contenido2 no baraja listas con palabras de ≤2 letras).
from base import it, modelo, teil, baraja

C1T="Lesen Sie den folgenden Text und entscheiden Sie, welches Wort (a, b oder c) in die Lücken 1–10 passt."
C2T="Lesen Sie den folgenden Text und entscheiden Sie, welches Wort aus dem Kasten (a–o) in die Lücken 11–20 passt. Sie können jedes Wort im Kasten nur einmal verwenden. Nicht alle Wörter passen in den Text."
A15=list("abcdefghijklmno")

def _t1(n,s,txt,i1):
    assert len(i1)==10
    for k in range(1,11): assert txt.count("(%d) ___"%k)==1,("T1",n,k)
    return teil("Teil 1",C1T,[baraja("(%d)"%(k+1),o,0,e,s+k) for k,(o,e) in enumerate(i1)],texto=txt)

def _t2(n,tit,txt,palabras,i2):
    assert len(palabras)==15 and len(set(palabras))==15 and len(i2)==10
    for k in range(11,21): assert txt.count("(%d) ___"%k)==1,("T2",n,k)
    ps=sorted(p.upper() for p in palabras)
    usadas=[w.upper() for w,e in i2]; assert len(set(usadas))==10 and all(u in ps for u in usadas),(n,usadas)
    caja="   ".join("%s %s"%(l,p) for l,p in zip(A15,ps))
    return teil("Teil 2",C2T,[it("(%d)"%(11+k),A15,ps.index(w.upper()),e) for k,(w,e) in enumerate(i2)],texto=caja+"\n\n"+tit+"\n\n"+txt)

def SB(nivel,n,t1,t2):
    (txt1,i1)=t1; (tit2,txt2,pal,i2)=t2
    s=n*1000+(500 if nivel=="B1" else 600)
    return modelo("telc",nivel,n,30,[_t1(n,s,txt1,i1),_t2(n,tit2,txt2,pal,i2)]) | {"id":"telc-%s-sprach-%d"%(nivel.lower(),n),"modulo":"sprach"}

def SC1(n,tit,txt,items):
    assert len(items)==22
    for k in range(1,23): assert txt.count("(%d) ___"%k)==1,("C1",n,k)
    s=n*1000+900
    T=teil("Sprachbausteine","Lesen Sie den Text und entscheiden Sie, welche Lösung (a, b, c oder d) in die Lücken 1–22 passt.",
           [baraja("(%d)"%(k+1),o,0,e,s+k) for k,(o,e) in enumerate(items)],texto=tit+"\n\n"+txt)
    return modelo("telc","C1",n,30,[T]) | {"id":"telc-c1-sprach-%d"%n,"modulo":"sprach"}

SPRACH_B1=[]; SPRACH_B2=[]; SPRACH_C1=[]
SPRACH_B1+=[
SB("B1",2,
 ("""Lieber Tobias,

danke für deine Einladung zur Geburtstagsfeier! Natürlich komme ich gern. Ich freue mich schon (1) ___, dich und deine Freunde wiederzusehen.

Kannst du mir sagen, (2) ___ ich etwas mitbringen soll? Ich könnte zum Beispiel einen Kuchen backen, (3) ___ du möchtest. Meine Schwester hat mir ein tolles Rezept gegeben, (4) ___ ich unbedingt ausprobieren will.

Leider weiß ich noch nicht genau, wann ich ankomme. Mein Zug fährt um 17 Uhr in Köln ab, aber am Freitag sind die Züge (5) ___ voll und oft verspätet. Ich schreibe dir, (6) ___ ich im Zug sitze.

Übernachten kann ich bei meiner Tante, sie wohnt nicht weit (7) ___ dir entfernt. Du musst dir also keine Sorgen um ein Bett für mich machen.

Hast du dir eigentlich schon etwas zum Geburtstag gewünscht? Ich habe nämlich keine Ahnung, (8) ___ ich dir schenken soll. Vielleicht kannst du mir einen kleinen Tipp geben.

Bis (9) ___ Freitag! Ich freue mich riesig.

Viele Grüße an (10) ___ Eltern
Hannah""",
  [(["darauf","daran","davon"],"«sich auf etwas freuen» (algo futuro) → «darauf»."),
   (["ob","dass","wenn"],"Pregunta indirecta de sí/no: «ob ich etwas mitbringen soll»."),
   (["wenn","als","ob"],"Condición: «wenn du möchtest». «als» es pasado único."),
   (["das","dem","den"],"Relativo de «das Rezept», acusativo (ausprobieren + Akk.)."),
   (["meistens","selten","nie"],"«…sind meistens voll und oft verspätet»: la idea es que suelen estar llenos."),
   (["sobald","bevor","seit"],"«sobald ich im Zug sitze» = en cuanto esté en el tren."),
   (["von","bei","zu"],"«nicht weit von dir entfernt»."),
   (["was","welche","wie"],"«was ich dir schenken soll» (qué)."),
   (["zum","am","im"],"«Bis zum Freitag» / «Bis Freitag». Con artículo: «bis zum»."),
   (["deine","deinen","deiner"],"«an + Akkusativ plural»: an deine Eltern.")]),
 ("Ein Café, in dem man reparieren kann",
  """In vielen deutschen Städten gibt es (11) ___ sogenannte Repair-Cafés. Dort treffen sich Menschen, um kaputte Dinge gemeinsam zu reparieren, (12) ___ sie wegzuwerfen. Toaster, Lampen, Fahrräder oder Kleidung – fast alles wird mitgebracht.

Die Idee kommt aus den Niederlanden. (13) ___ hat eine Journalistin im Jahr 2009 das erste Repair-Café in Amsterdam gegründet. Heute gibt es weltweit über 2.000 solcher Treffpunkte. Die (14) ___ davon liegen in Europa.

Die Helferinnen und Helfer arbeiten ehrenamtlich. Viele von ihnen sind Rentner, die früher als Elektriker oder Schneider gearbeitet haben. Sie erklären den Besuchern genau, was sie tun, (15) ___ diese beim nächsten Mal selbst reparieren können.

Natürlich klappt nicht jede Reparatur. Manchmal fehlen Ersatzteile, oder ein Gerät ist so gebaut, dass man es nicht öffnen kann. (16) ___ gehen fast alle Besucher zufrieden nach Hause.

Für die Reparatur selbst muss man nichts bezahlen. Die Besucher (17) ___ aber gern eine kleine Spende für Kaffee und Kuchen da. (18) ___ geht es vielen nicht nur ums Geld: Sie möchten weniger Müll produzieren und finden es schade, Dinge wegzuwerfen, (19) ___ man noch benutzen könnte.

Wer Lust hat, mitzumachen, braucht keine besonderen Kenntnisse. „Bei uns kann jeder helfen, (20) ___ es auch nur beim Kaffeekochen ist“, sagt eine Organisatorin.""",
  ["inzwischen","statt","dort","meisten","damit","trotzdem","lassen","außerdem","die","und","wenn","deshalb","als","seit","obwohl"],
  [("inzwischen","«gibt es inzwischen» = entretanto, a estas alturas."),
   ("statt","«statt sie wegzuwerfen» = en lugar de tirarlas."),
   ("dort","«Dort» = en los Países Bajos (Ámsterdam)."),
   ("meisten","«Die meisten davon» = la mayoría."),
   ("damit","Finalidad con sujeto distinto: «damit diese … reparieren können»."),
   ("trotzdem","Aunque no todo se arregla, aun así casi todos se van contentos."),
   ("lassen","«eine Spende dalassen» = dejar un donativo."),
   ("außerdem","Añade otro motivo: «Außerdem geht es vielen nicht nur ums Geld»."),
   ("die","Relativo de «Dinge» (plural, acusativo)."),
   ("wenn","«wenn es auch nur … ist» = aunque solo sea.")])),
SB("B1",3,
 ("""Sehr geehrte Frau Becker,

vielen Dank für Ihre schnelle Antwort (1) ___ meine Anfrage. Ich interessiere mich sehr für die Wohnung in der Lindenstraße und würde sie gern besichtigen.

Am besten passt es mir am Dienstag oder Mittwoch (2) ___ 18 Uhr, weil ich bis 17 Uhr arbeite. Falls das nicht möglich ist, könnte ich mir auch am Samstag Zeit (3) ___.

Ich habe noch einige Fragen zur Wohnung. Können Sie mir sagen, (4) ___ hoch die Nebenkosten ungefähr sind? In der Anzeige steht nur die Kaltmiete. Außerdem möchte ich wissen, ob es im Haus einen Keller oder einen Raum gibt, in (5) ___ man Fahrräder abstellen kann.

Ich bin 29 Jahre alt und arbeite (6) ___ Krankenpflegerin im Städtischen Klinikum. Ich rauche nicht und habe keine Haustiere. Eine Bescheinigung über mein Einkommen kann ich Ihnen gern (7) ___.

Die Wohnung gefällt mir vor allem deshalb, (8) ___ sie in der Nähe meiner Arbeit liegt. Im Moment brauche ich mit dem Bus fast eine Stunde.

Ich (9) ___ mich freuen, bald von Ihnen (10) ___ hören.

Mit freundlichen Grüßen
Milena Petrović""",
  [(["auf","für","über"],"«Antwort auf + Akk.»: respuesta a algo."),
   (["nach","seit","zwischen"],"«nach 18 Uhr» = después de las 18 h (trabaja hasta las 17)."),
   (["nehmen","geben","machen"],"«sich Zeit nehmen»."),
   (["wie","was","wo"],"«wie hoch» = cuánto (de alto)."),
   (["dem","den","der"],"«der Raum» + «in» con lugar (dativo) → «in dem»."),
   (["als","wie","für"],"Profesión: «als Krankenpflegerin arbeiten»."),
   (["schicken","schickt","geschickt"],"Infinitivo tras «kann»."),
   (["weil","denn","dass"],"«deshalb, weil …» con verbo al final."),
   (["würde","werde","wurde"],"Fórmula cortés: «Ich würde mich freuen»."),
   (["zu","um","für"],"«sich freuen, … zu hören»: infinitivo con «zu».")]),
 ("Lernen im Alter",
  """Wer glaubt, dass man im Alter nichts Neues mehr lernen kann, der irrt. (11) ___ zeigen Hirnforscher, dass unser Gehirn bis ins hohe Alter fähig ist, sich zu verändern. Es lernt (12) ___ etwas langsamer als in jungen Jahren, aber es lernt.

Immer mehr Seniorinnen und Senioren nutzen diese Möglichkeit. An den Volkshochschulen sind Sprachkurse für ältere Menschen sehr beliebt. (13) ___ lernen Rentner Spanisch, Italienisch oder Englisch, um sich auf Reisen besser verständigen zu können.

Auch Computerkurse sind gefragt. Viele ältere Menschen möchten mit ihren Enkeln per Video telefonieren oder Fotos verschicken. „Am Anfang hatte ich Angst, etwas kaputt zu machen“, erzählt die 74-jährige Ingrid Wolf. „(14) ___ ich den Kurs gemacht habe, schreibe ich jeden Tag Nachrichten an meine Familie.“

Fachleute empfehlen, sich regelmäßig geistig zu beschäftigen. Das muss (15) ___ unbedingt ein Kurs sein. Auch Kreuzworträtsel, Schach oder ein neues Musikinstrument halten das Gehirn fit. Wichtig ist, (16) ___ die Tätigkeit Spaß macht und neu ist.

Besonders wirksam ist eine Kombination (17) ___ Bewegung und geistiger Herausforderung, zum Beispiel beim Tanzen. (18) ___ muss man sich Schritte merken und gleichzeitig auf die Musik und den Partner achten.

Und noch etwas hilft: der Kontakt zu anderen Menschen. Wer viel allein ist, baut geistig (19) ___ ab. Kurse und Vereine bieten deshalb doppelt Vorteile: Man lernt etwas und lernt (20) ___ neue Leute kennen.""",
  ["heute","zwar","meistens","seit","nicht","dass","aus","dabei","schneller","darüber","bevor","ob","trotzdem","damit","gleichzeitig"],
  [("heute","«Heute zeigen Hirnforscher» frente a la creencia antigua."),
   ("zwar","«zwar … aber» = es cierto que …, pero."),
   ("meistens","«Meistens lernen Rentner …» = la mayoría de las veces."),
   ("seit","«Seit ich den Kurs gemacht habe, schreibe ich …»: desde entonces hasta hoy."),
   ("nicht","«Das muss nicht ein Kurs sein» = no tiene por qué ser un curso."),
   ("dass","«Wichtig ist, dass …»."),
   ("aus","«eine Kombination aus Bewegung und …»."),
   ("dabei","«Dabei» = al bailar."),
   ("schneller","Comparativo: quien está solo decae más rápido."),
   ("gleichzeitig","«lernt gleichzeitig neue Leute kennen» = a la vez.")])),
SB("B1",4,
 ("""Hallo Jonas,

wie geht's dir? Ich wollte mich schon lange bei dir melden, aber in den letzten Wochen war ich total im Stress. Wir sind nämlich (1) ___ umgezogen!

Die neue Wohnung liegt am Stadtrand und ist viel größer (2) ___ die alte. Endlich haben die Kinder jeweils ein eigenes Zimmer. Das Beste ist aber der Garten, (3) ___ wir im Sommer grillen können.

Der Umzug selbst war ziemlich anstrengend. Wir haben alles allein gemacht, (4) ___ Freunde haben uns am Wochenende geholfen. Ohne sie (5) ___ wir das nie geschafft!

Jetzt müssen wir uns noch an die neue Umgebung gewöhnen. Der Weg zur Arbeit ist etwas länger, (6) ___ gibt es eine gute Busverbindung. Und die Nachbarn sind sehr nett: Gleich am ersten Tag haben sie uns (7) ___ Kaffee eingeladen.

Hast du Lust, uns bald (8) ___ besuchen? Du kannst gern bei uns übernachten, wir haben jetzt (9) ___ ein Gästezimmer.

Melde dich, (10) ___ du Zeit hast!

Liebe Grüße
Clara""",
  [(["endlich","bald","morgen"],"«Wir sind endlich umgezogen»: por fin. «bald/morgen» son futuro y no encajan con el perfecto."),
   (["als","wie","dann"],"Comparativo: «größer als»."),
   (["in dem","den","der"],"«der Garten»: «in dem wir grillen können» (lugar)."),
   (["nur","nicht","noch"],"«Wir haben alles allein gemacht, nur Freunde haben … geholfen»: salvedad."),
   (["hätten","haben","hatten"],"Irreal pasado: «Ohne sie hätten wir das nie geschafft»."),
   (["dafür","deshalb","darum"],"«dafür» = en cambio, compensa. «deshalb» indicaría consecuencia."),
   (["zum","zu","beim"],"«jemanden zum Kaffee einladen»."),
   (["zu","um","für"],"«Lust haben, … zu besuchen»: infinitivo con «zu»."),
   (["sogar","schon","noch"],"«sogar ein Gästezimmer» = incluso."),
   (["wenn","ob","als"],"Condición: «wenn du Zeit hast».")]),
 ("Ohne Auto in die Stadt",
  """Immer mehr Städte in Europa versuchen, den Autoverkehr in den Innenstädten zu reduzieren. (11) ___ Gründe sind vor allem die schlechte Luft, der Lärm und der Platzmangel.

Ein bekanntes Beispiel ist die spanische Stadt Pontevedra. (12) ___ über zwanzig Jahren dürfen dort im Zentrum fast keine privaten Autos mehr fahren. Anfangs waren viele Geschäftsleute dagegen, (13) ___ sie Angst hatten, ihre Kunden zu verlieren. Heute ist die Innenstadt (14) ___ lebendiger als früher, und es sind sogar neue Geschäfte dazugekommen.

Auch in Deutschland gibt es ähnliche Projekte. In manchen Städten wurden Straßen für Autos gesperrt und in Fußgängerzonen umgewandelt. (15) ___ fällt es vielen Menschen schwer, auf ihr Auto zu verzichten, besonders (16) ___ sie auf dem Land wohnen und in der Stadt arbeiten.

Fachleute sagen deshalb, dass Verbote allein nicht genügen. Es braucht (17) ___ gute Alternativen: häufig fahrende Busse und Bahnen, sichere Radwege und Parkplätze am Stadtrand, (18) ___ man vom Auto in den Bus umsteigen kann.

Wichtig ist auch, die Bürger früh zu beteiligen. (19) ___ die Menschen verstehen, warum sich etwas ändert, sind sie eher bereit, mitzumachen. In vielen Städten werden deshalb Ideen gesammelt, (20) ___ man mit den Bauarbeiten beginnt.""",
  ["die","seit","weil","deutlich","allerdings","wenn","auch","von denen","bevor","sobald","obwohl","vor","sehr","darum","welche"],
  [("die","Artículo determinado plural: «Die Gründe sind …»."),
   ("seit","«Seit über zwanzig Jahren» = desde hace."),
   ("weil","Causa con verbo al final: «weil sie Angst hatten»."),
   ("deutlich","«deutlich lebendiger» = claramente más animada (con comparativo; «sehr» no va con comparativo)."),
   ("allerdings","Matiza lo anterior: sin embargo, a muchos les cuesta."),
   ("wenn","«besonders wenn sie auf dem Land wohnen»."),
   ("auch","«Es braucht auch gute Alternativen» = también."),
   ("von denen","«Parkplätze …, von denen man … umsteigen kann» (desde los cuales)."),
   ("sobald","«Sobald die Menschen verstehen …» = en cuanto."),
   ("bevor","«bevor man mit den Bauarbeiten beginnt» = antes de que.")])),
]
SPRACH_B1+=[
SB("B1",5,
 ("""Sehr geehrte Damen und Herren,

am 3. März habe ich in Ihrem Online-Shop eine Kaffeemaschine bestellt. Leider bin ich mit (1) ___ Lieferung nicht zufrieden.

Das Paket ist erst nach zwei Wochen angekommen, (2) ___ auf Ihrer Internetseite eine Lieferzeit von drei Tagen angegeben ist. Außerdem war die Verpackung beschädigt, und als ich die Maschine ausgepackt habe, habe ich gesehen, (3) ___ der Wassertank einen Riss hat.

Ich habe sofort versucht, Ihren Kundenservice telefonisch zu erreichen. Leider war die Leitung (4) ___ besetzt. Auch auf meine E-Mail vom 18. März habe ich bis heute keine Antwort (5) ___.

Ich bitte Sie deshalb, mir so schnell wie möglich eine neue Maschine zu schicken. Die beschädigte Maschine schicke ich Ihnen gern zurück, (6) ___ Sie mir einen Rücksendeschein schicken.

Falls Sie keine neue Maschine mehr (7) ___ Lager haben, möchte ich mein Geld zurück. Den Betrag von 89 Euro überweisen Sie bitte (8) ___ das Konto, (9) ___ ich für die Bezahlung benutzt habe.

Ich hoffe, (10) ___ Sie sich bald bei mir melden.

Mit freundlichen Grüßen
Peter van Hoven""",
  [(["der","die","dem"],"«mit + Dativ»: die Lieferung → «mit der Lieferung»."),
   (["obwohl","weil","damit"],"Contraste: tardó dos semanas aunque dicen tres días."),
   (["dass","ob","was"],"«gesehen, dass …» (constatación)."),
   (["ständig","selten","manchmal"],"«ständig besetzt» = siempre ocupado; por eso no lo logró."),
   (["bekommen","bekam","bekommt"],"Perfecto: «habe … keine Antwort bekommen»."),
   (["wenn","ob","als"],"Condición: «wenn Sie mir … schicken»."),
   (["auf","im","am"],"«auf Lager haben» = tener en existencias."),
   (["auf","an","in"],"«Geld auf ein Konto überweisen»."),
   (["das","dem","den"],"Relativo de «das Konto», acusativo (benutzen + Akk.)."),
   (["dass","ob","weil"],"«Ich hoffe, dass …».")]),
 ("Freiwillig im Ausland",
  """Nach dem Schulabschluss wissen viele junge Menschen noch nicht genau, was sie studieren oder (11) ___ Beruf sie lernen wollen. Eine beliebte Möglichkeit ist ein Freiwilligendienst im Ausland.

Die Programme dauern (12) ___ zwischen sechs und zwölf Monaten. Die Freiwilligen arbeiten zum Beispiel in Kindergärten, in Umweltprojekten oder in Einrichtungen für alte Menschen. Ein Gehalt bekommen sie nicht, (13) ___ werden Unterkunft, Essen und die Reise meistens bezahlt.

Viele Teilnehmer berichten, dass sie in dieser Zeit sehr viel gelernt haben. Sie sprechen danach eine neue Sprache, sind selbstständiger und haben andere Kulturen kennengelernt. „Am Anfang war alles fremd für mich“, erzählt die 19-jährige Mia. Sie war (14) ___ einem Jahr für zwölf Monate in Peru. „Aber (15) ___ ein paar Wochen habe ich mich wie zu Hause gefühlt.“

Es gibt aber auch Kritik. Manche Experten finden, dass junge Leute ohne Ausbildung in manchen Projekten zu (16) ___ helfen können. (17) ___ sei es wichtig, ein seriöses Programm zu wählen, bei dem die Freiwilligen gut vorbereitet und betreut werden.

Wer sich für einen Freiwilligendienst interessiert, sollte sich früh informieren. (18) ___ beliebte Programme sind oft schon ein Jahr vorher ausgebucht. Hilfe bekommt man bei Beratungsstellen, (19) ___ es in vielen Städten gibt. Dort kann man auch fragen, (20) ___ man eine finanzielle Unterstützung bekommen kann.""",
  ["welchen","meistens","dafür","die","nach","wenig","deshalb","denn","ob","vor","als","viel","sondern","der","dass"],
  [("welchen","«welchen Beruf» (acusativo masculino)."),
   ("meistens","«dauern meistens zwischen …»."),
   ("dafür","«dafür» = a cambio."),
   ("vor","«vor einem Jahr» = hace un año."),
   ("nach","«nach ein paar Wochen» = al cabo de."),
   ("wenig","«zu wenig helfen können»."),
   ("deshalb","Consecuencia de la crítica: por eso es importante elegir bien."),
   ("denn","Explica la causa con verbo en segunda posición."),
   ("die","Relativo plural nominativo… aquí acusativo: «Beratungsstellen, die es … gibt»."),
   ("ob","Pregunta indirecta sí/no.")])),
]
SPRACH_B1+=[
SB("B1",6,
 ("""Liebe Frau Kraus,

ich möchte mich ganz herzlich (1) ___ Ihnen bedanken. Ohne Ihre Hilfe hätte ich die Prüfung bestimmt nicht bestanden!

Als ich im Herbst in Ihren Kurs kam, konnte ich nur wenig Deutsch. Ich hatte Angst, (2) ___ zu sprechen, weil ich viele Fehler gemacht habe. Sie haben mir aber immer Mut gemacht und mir erklärt, dass Fehler zum Lernen (3) ___.

Besonders gut haben mir die Gespräche über aktuelle Themen gefallen. (4) ___ habe ich nicht nur Deutsch gelernt, sondern auch viel über das Leben in Deutschland erfahren.

Jetzt habe ich (5) ___ das B1-Zertifikat und kann mich endlich für eine Ausbildung als Erzieherin bewerben. Ich habe schon zwei Bewerbungen geschrieben und warte jetzt auf eine Antwort. Ich hoffe sehr, (6) ___ es klappt.

Im nächsten Jahr möchte ich (7) ___ einen B2-Kurs besuchen, aber vielleicht abends, weil ich tagsüber arbeiten werde. Wissen Sie, (8) ___ es an unserer Schule Abendkurse gibt?

Noch einmal vielen Dank für alles. Ich werde Sie und die Gruppe (9) ___ vermissen!

Herzliche Grüße
Ihre (10) ___ Amira""",
  [(["bei","für","mit"],"«sich bei jemandem bedanken»."),
   (["frei","freie","freiem"],"Adverbio invariable: «frei sprechen»."),
   (["gehören","passen","stehen"],"«Fehler gehören zum Lernen»."),
   (["Dabei","Damit","Davon"],"«Dabei» = al hacerlo (en esas conversaciones)."),
   (["endlich","noch","erst"],"«endlich das Zertifikat»: por fin."),
   (["dass","ob","wenn"],"«Ich hoffe, dass es klappt»."),
   (["gern","gut","viel"],"«möchte gern … besuchen»; «gut» y «viel» no expresan deseo."),
   (["ob","wann","dass"],"Pregunta indirecta sí/no: «ob es … gibt»."),
   (["sehr","viel","mehr"],"«sehr vermissen»."),
   (["dankbare","dankbarer","dankbar"],"«Ihre dankbare Amira»: adjetivo tras posesivo femenino nominativo → «-e».")]),
 ("Der Wald als Klassenzimmer",
  """In einem Waldkindergarten verbringen die Kinder den ganzen Tag draußen, (11) ___ es regnet oder schneit. Ein festes Gebäude gibt es meistens nicht, nur einen Bauwagen, in (12) ___ man sich bei sehr schlechtem Wetter aufwärmen kann.

Die ersten Waldkindergärten in Deutschland entstanden in den Neunzigerjahren. (13) ___ gibt es über 2.000, und jedes Jahr kommen neue dazu. Viele Eltern wünschen sich, dass ihre Kinder mehr Zeit in der Natur verbringen, (14) ___ sie zu Hause oft vor dem Bildschirm sitzen.

Spielzeug wie in einem normalen Kindergarten gibt es im Wald kaum. Die Kinder spielen mit Stöcken, Steinen und Blättern. Pädagogen finden das gut, (15) ___ die Kinder werden so kreativer. Außerdem bewegen sie sich den ganzen Tag, was gut für ihre Gesundheit ist. Studien zeigen, dass Waldkinder (16) ___ krank sind als andere Kinder.

Manche Eltern machen sich (17) ___ Sorgen. Sie fragen sich, ob ihre Kinder in der Schule genauso gut mitkommen. Untersuchungen haben gezeigt, (18) ___ diese Sorge unbegründet ist: Kinder aus Waldkindergärten haben in der Schule keine Nachteile.

Natürlich braucht man für den Wald die richtige Kleidung. Gute Regenjacken und warme Schuhe sind ein Muss. „Es gibt kein schlechtes Wetter, (19) ___ nur schlechte Kleidung“, sagen die Erzieherinnen. Und die Kinder? (20) ___ meisten wollen gar nicht mehr nach drinnen.""",
  ["auch wenn","dem","heute","weil","seltener","allerdings","dass","sondern","die","den","ob","damals","öfter","aber","denn"],
  [("auch wenn","«auch wenn es regnet» = aunque llueva."),
   ("dem","«der Bauwagen» + «in» (lugar, dativo) → «in dem»."),
   ("heute","Contraste con los años noventa: «Heute gibt es über 2.000»."),
   ("weil","«weil sie zu Hause oft vor dem Bildschirm sitzen»."),
   ("denn","Causa con el verbo en segunda posición: «denn die Kinder werden …»."),
   ("seltener","Se ponen menos enfermos (consecuencia positiva del movimiento)."),
   ("allerdings","Contraste: sin embargo, algunos padres se preocupan."),
   ("dass","«gezeigt, dass …»."),
   ("sondern","«kein …, sondern …»."),
   ("die","«Die meisten …».")])),
]
SPRACH_B1+=[
SB("B1",7,
 ("""Hallo Sven,

vielen Dank für deine Nachricht! Es tut mir leid, dass ich so spät antworte, (1) ___ ich war zwei Wochen im Urlaub und hatte kein Internet.

Wir waren in Norwegen, und es war einfach wunderbar. Wir haben in einer kleinen Hütte gewohnt, (2) ___ direkt an einem See lag. Jeden Morgen sind wir im kalten Wasser geschwommen – das war am Anfang nicht leicht, aber nach ein paar Tagen haben wir uns daran (3) ___.

Das Wetter war besser, (4) ___ wir gedacht hatten. Es hat nur zweimal geregnet. An den anderen Tagen sind wir viel gewandert und (5) ___ einmal einen Elch gesehen!

Du hast geschrieben, dass du nächstes Jahr auch nach Skandinavien fahren möchtest. Ich kann dir Norwegen nur empfehlen. Du solltest aber (6) ___ Juni oder Juli fahren, weil es dann am längsten hell ist. Und nimm genug Geld mit – das Essen in den Restaurants ist ziemlich (7) ___.

Wenn du willst, kann ich dir die Adresse der Hütte schicken. Der Besitzer ist sehr nett und spricht (8) ___ Deutsch.

Wann sehen wir uns endlich wieder? Ich habe so viele Fotos, (9) ___ ich dir zeigen möchte!

Bis bald
(10) ___ Nele""",
  [(["denn","weil","deshalb"],"«denn» + orden de oración principal: «denn ich war … im Urlaub»."),
   (["die","der","das"],"Relativo de «die Hütte», nominativo."),
   (["gewöhnt","gewohnt","gewöhnen"],"Perfecto de «sich an etwas gewöhnen» → «gewöhnt». «gewohnt» es «vivido» o «acostumbrado» como adjetivo."),
   (["als","wie","dass"],"Comparativo: «besser als»."),
   (["sogar","nur","noch"],"«sogar einen Elch gesehen» = incluso."),
   (["im","am","um"],"Meses: «im Juni»."),
   (["teuer","billig","schnell"],"Por eso hay que llevar dinero."),
   (["gut","guten","gutes"],"Adverbio: «spricht gut Deutsch»."),
   (["die","denen","der"],"Relativo de «Fotos» (plural, acusativo)."),
   (["Deine","Dein","Deinen"],"Despedida de una mujer: «Deine Nele».")]),
 ("Wenn der Strom aus dem eigenen Dach kommt",
  """Immer mehr Hausbesitzer in Deutschland installieren Solaranlagen auf ihren Dächern. (11) ___ des Jahres 2023 waren es so viele wie nie zuvor. Doch nicht nur Hausbesitzer können Sonnenstrom produzieren. (12) ___ für Mieter gibt es inzwischen eine Lösung: das sogenannte Balkonkraftwerk.

Dabei handelt es sich um ein oder zwei kleine Solarmodule, die man am Balkongeländer befestigt. Der Strom fließt über ein Kabel direkt in die Steckdose und wird in der Wohnung verbraucht, (13) ___ der Kühlschrank oder der Computer gerade läuft.

Ein Balkonkraftwerk kostet heute zwischen 300 und 800 Euro. (14) ___ man damit Strom spart, haben sich die Kosten oft schon nach wenigen Jahren bezahlt gemacht. (15) ___ viel man genau spart, hängt allerdings von der Lage des Balkons ab. Am besten ist ein Balkon, der nach Süden zeigt.

Lange Zeit war es (16) ___ kompliziert, ein Balkonkraftwerk anzumelden. Inzwischen hat die Regierung die Regeln vereinfacht. Wer eine Anlage installieren will, muss aber vorher den Vermieter fragen. Dieser darf (17) ___ nur aus wichtigen Gründen ablehnen.

Kritiker sagen, dass Balkonkraftwerke nur einen kleinen Beitrag zur Energiewende leisten. Das stimmt, (18) ___ eine einzelne Anlage produziert nur wenig Strom. Aber wenn Millionen Menschen mitmachen, (19) ___ ein spürbarer Effekt. Und viele Besitzer sagen, (20) ___ sie seitdem viel bewusster mit Energie umgehen.""",
  ["im Laufe","auch","wenn","da","wie","ziemlich","die Installation","denn","entsteht","dass","seit","obwohl","entstehen","sehr viel","wofür"],
  [("im Laufe","«im Laufe des Jahres» = a lo largo del año."),
   ("auch","«Auch für Mieter gibt es …» = también."),
   ("wenn","«wenn der Kühlschrank … läuft» = cuando/siempre que."),
   ("da","Causa al principio: «Da man damit Strom spart, …»."),
   ("wie","«Wie viel man spart, hängt … ab»."),
   ("ziemlich","«ziemlich kompliziert» = bastante complicado."),
   ("die Installation","«Dieser darf die Installation nur aus wichtigen Gründen ablehnen»."),
   ("denn","Explica: «denn eine einzelne Anlage produziert …»."),
   ("entsteht","«entsteht ein spürbarer Effekt» (singular)."),
   ("dass","«sagen, dass …».")])),
SB("B1",8,
 ("""Sehr geehrter Herr Lang,

ich schreibe Ihnen (1) ___ Elternvertreterin der Klasse 6b. Mehrere Eltern haben mich gebeten, Sie wegen der geplanten Klassenfahrt anzusprechen.

Wie Sie wissen, soll die Fahrt im Mai für fünf Tage an die Ostsee gehen. Viele Eltern finden die Idee sehr gut. Allerdings machen sich einige Sorgen (2) ___ die Kosten. 320 Euro pro Kind sind für manche Familien sehr viel Geld, (3) ___ besonders, wenn sie mehrere Kinder haben.

Wir möchten deshalb fragen, (4) ___ es Möglichkeiten gibt, die Kosten zu senken. Wäre es zum Beispiel möglich, mit dem Zug statt mit dem Bus zu fahren? Oder könnte die Klasse eine günstigere Unterkunft (5) ___?

Einige Eltern haben außerdem vorgeschlagen, ein Kuchenfest zu organisieren. Mit dem Geld, (6) ___ wir dabei verdienen, könnten wir einen Teil der Kosten bezahlen. Ich würde mich gern um die Organisation (7) ___.

Es wäre schön, (8) ___ wir bald einen Termin für ein Gespräch finden könnten. Am besten passt es den meisten Eltern abends (9) ___ 19 Uhr.

Vielen Dank für Ihre Mühe und (10) ___ freundlichen Grüßen
Sandra Möller""",
  [(["als","wie","für"],"«als Elternvertreterin schreiben» = en calidad de."),
   (["um","über","für"],"«sich Sorgen um etwas machen»."),
   (["und","oder","aber"],"Añade: «und besonders, wenn …»."),
   (["ob","dass","wie"],"Pregunta indirecta sí/no."),
   (["wählen","wählt","gewählt"],"Infinitivo tras «könnte»."),
   (["das","dem","den"],"Relativo de «das Geld», acusativo (verdienen + Akk.)."),
   (["kümmern","sorgen","machen"],"«sich um etwas kümmern»."),
   (["wenn","ob","dass"],"«Es wäre schön, wenn …»."),
   (["ab","seit","von"],"«ab 19 Uhr» = a partir de."),
   (["mit","in","zu"],"Fórmula fija: «mit freundlichen Grüßen».")]),
 ("Ein Jahr ohne Einkaufen",
  """Kleidung, Bücher, Elektronik – die meisten von uns kaufen ständig neue Dinge. Die 34-jährige Lehrerin Julia Brandt aus Leipzig hat (11) ___ entschieden, ein Jahr lang nichts Neues zu kaufen, außer Lebensmitteln und Hygieneartikeln.

„Ich hatte das Gefühl, dass mir die vielen Sachen keine Freude mehr machen“, erzählt sie. „Mein Kleiderschrank war voll, (12) ___ hatte ich ständig das Gefühl, nichts zum Anziehen zu haben.“

Die ersten Wochen waren schwer. (13) ___ sie an einem Schaufenster vorbeiging, wollte sie hineingehen. Um nicht in Versuchung zu kommen, hat sie (14) ___ Newsletter von Online-Shops abbestellt.

Was sie wirklich brauchte, hat Julia gebraucht gekauft, geliehen oder repariert. Als ihr Fahrrad kaputt war, hat sie es in einer Selbsthilfewerkstatt (15) ___ reparieren gelernt. „Darauf bin ich heute noch stolz“, sagt sie.

Nach einem Jahr zieht sie eine positive Bilanz. Sie hat über 2.000 Euro gespart. (16) ___ wichtiger ist für sie aber etwas anderes: „Ich weiß jetzt viel besser, (17) ___ ich wirklich brauche.“

Ganz aufhören zu kaufen will sie (18) ___ nicht. Aber sie überlegt jetzt genau, bevor sie etwas kauft. Und sie hat Freunde gefunden, (19) ___ es ähnlich geht. Gemeinsam organisieren sie regelmäßig Tauschpartys, (20) ___ man Kleidung und Bücher kostenlos tauschen kann.""",
  ["sich","trotzdem","jedes Mal wenn","alle","zu","noch","was","aber","denen","auf denen","deshalb","dass","mehr","wer","ob"],
  [("sich","«hat sich entschieden» (reflexivo)."),
   ("trotzdem","Lleno, y aun así sentía que no tenía nada."),
   ("jedes Mal wenn","«Jedes Mal, wenn …» = cada vez que."),
   ("alle","«alle Newsletter» = todos."),
   ("zu","«es … zu reparieren gelernt» (infinitivo con zu)."),
   ("noch","«Noch wichtiger» = todavía más importante."),
   ("was","«was ich wirklich brauche»."),
   ("aber","«will sie aber nicht» = sin embargo."),
   ("denen","«Freunde, denen es ähnlich geht» (dativo)."),
   ("auf denen","«Tauschpartys, auf denen …» (en las que).")])),
]
SPRACH_B1+=[
SB("B1",9,
 ("""Liebe Oma,

ganz herzliche Grüße aus Freiburg! Seit drei Wochen wohne ich jetzt (1) ___ Studentenwohnheim, und ich fühle mich schon richtig wohl.

Mein Zimmer ist klein, aber gemütlich. Die Küche teile ich (2) ___ fünf anderen Studenten. Am Anfang war das ein bisschen chaotisch, weil niemand wusste, (3) ___ wann aufräumen muss. Jetzt haben wir einen Putzplan, und es funktioniert gut.

Das Studium ist anstrengender, als ich gedacht habe. Jeden Tag habe ich Vorlesungen, und abends muss ich noch viel lesen. (4) ___ macht es mir großen Spaß, weil ich endlich das studiere, was mich interessiert.

Am Wochenende war ich mit meinen Mitbewohnern im Schwarzwald. Wir sind auf einen Berg gestiegen, von (5) ___ man bis nach Frankreich sehen konnte. Das musst du dir unbedingt einmal anschauen!

Ich habe eine Bitte (6) ___ dich: Könntest du mir dein Rezept für Apfelkuchen schicken? Meine Mitbewohner möchten unbedingt einen „echten“ Kuchen aus meiner Heimat (7) ___.

Weihnachten komme ich natürlich nach Hause. Ich freue mich schon sehr (8) ___ unsere Familienfeier. Bis (9) ___ musst du gut auf dich aufpassen!

Viele liebe Grüße
(10) ___ Enkelin Lea""",
  [(["im","in","ins"],"Lugar (wo?): «im Studentenwohnheim»."),
   (["mit","zu","bei"],"«etwas mit jemandem teilen»."),
   (["wer","was","wen"],"«wer wann aufräumen muss» (sujeto)."),
   (["Trotzdem","Deshalb","Damit"],"Contraste: es duro y, aun así, le gusta."),
   (["dem","den","der"],"«von dem» (der Berg, dativo)."),
   (["an","für","zu"],"«eine Bitte an jemanden haben»."),
   (["probieren","probiert","zu probieren"],"Infinitivo tras «möchten» sin «zu»."),
   (["auf","über","für"],"«sich auf etwas (futuro) freuen»."),
   (["dahin","dort","hier"],"«Bis dahin» = hasta entonces."),
   (["Deine","Dein","Deiner"],"«Deine Enkelin» (femenino).")]),
 ("Mehr Grün auf dem Dach",
  """In vielen Großstädten wird es im Sommer immer heißer. Beton und Asphalt speichern die Wärme, und (11) ___ kühlt es nachts kaum ab. Eine Lösung, über die Stadtplaner immer häufiger sprechen, sind begrünte Dächer.

Auf einem Gründach wachsen Gräser, Kräuter oder sogar kleine Bäume. Die Pflanzen kühlen die Luft, (12) ___ sie Wasser verdunsten. Außerdem speichern sie Regenwasser, so (13) ___ die Kanalisation bei starkem Regen weniger belastet wird.

Auch für die Bewohner der Häuser hat ein Gründach Vorteile. Im Sommer bleibt es unter dem Dach kühler, im Winter geht weniger Wärme (14) ___. Manche Gründächer kann man sogar als Garten nutzen. In Hamburg gibt es zum Beispiel ein Hochhaus, (15) ___ Dach die Bewohner Gemüse anbauen.

Ein Gründach ist in der Anschaffung (16) ___ als ein normales Dach. Viele Städte unterstützen die Hausbesitzer deshalb mit Geld. In einigen Städten ist ein Gründach bei neuen Gebäuden mit flachem Dach (17) ___ Pflicht.

Experten weisen darauf hin, dass nicht jedes Dach geeignet ist. Weil ein Gründach schwer ist, muss vorher (18) ___ werden, ob das Gebäude das zusätzliche Gewicht tragen kann. (19) ___ braucht ein Gründach regelmäßige Pflege, vor allem in den ersten Jahren.

Trotz dieser Schwierigkeiten sind sich die meisten Fachleute einig: Städte, (20) ___ mehr Grün haben, sind im Sommer angenehmer und gesünder.""",
  ["deshalb","indem","dass","verloren","auf dessen","teurer","sogar","geprüft","Außerdem","die","in denen","obwohl","schneller","ob","nur"],
  [("deshalb","Consecuencia: por eso apenas refresca."),
   ("indem","Modo: «indem sie Wasser verdunsten»."),
   ("dass","«so dass» = de modo que."),
   ("verloren","«Wärme geht verloren» = se pierde calor."),
   ("auf dessen","«ein Hochhaus, auf dessen Dach …» (genitivo)."),
   ("teurer","«in der Anschaffung teurer» = más caro de instalar; por eso las ciudades dan dinero."),
   ("sogar","«sogar Pflicht» = incluso obligatorio."),
   ("geprüft","Pasiva con modal: «muss geprüft werden»."),
   ("Außerdem","Añade otra dificultad."),
   ("die","Relativo plural nominativo: «Städte, die mehr Grün haben».")])),
SB("B1",10,
 ("""Sehr geehrte Damen und Herren,

ich habe Ihre Anzeige in der „Rheinischen Post“ gelesen und interessiere mich (1) ___ die Stelle als Verkäuferin in Ihrer Buchhandlung.

Ich bin 24 Jahre alt und komme aus Portugal. Seit zwei Jahren lebe ich in Düsseldorf, (2) ___ mein Mann hier eine Stelle gefunden hat. In Lissabon habe ich vier Jahre in einer großen Buchhandlung gearbeitet. Dort war ich (3) ___ verantwortlich, Kunden zu beraten und neue Bücher zu bestellen.

Bücher sind meine große Leidenschaft. Ich lese sehr gern, vor allem Romane und Reiseliteratur. (4) ___ kann ich Kunden gut beraten und Empfehlungen geben.

Zurzeit besuche ich einen Deutschkurs auf dem Niveau B1, (5) ___ ich im nächsten Monat abschließe. Außer Portugiesisch und Deutsch spreche ich auch Englisch und Spanisch. Das könnte (6) ___ Kunden aus dem Ausland nützlich sein.

Ich kann sofort anfangen und bin auch bereit, (7) ___ Wochenende zu arbeiten.

Über eine Einladung zu (8) ___ Vorstellungsgespräch würde ich mich sehr freuen. Meinen Lebenslauf und meine Zeugnisse finden Sie (9) ___ Anhang.

Mit (10) ___ Grüßen
Ana Ferreira""",
  [(["für","auf","an"],"«sich für etwas interessieren»."),
   (["weil","obwohl","damit"],"Causa: vive allí porque su marido encontró trabajo."),
   (["dafür","darauf","davon"],"«für etwas verantwortlich sein» → «dafür verantwortlich»."),
   (["Deshalb","Trotzdem","Aber"],"Consecuencia: lee mucho, por eso puede aconsejar."),
   (["den","der","das"],"Relativo de «der Kurs», acusativo."),
   (["bei","mit","von"],"«bei Kunden aus dem Ausland nützlich» = en el trato con."),
   (["am","im","zum"],"«am Wochenende»."),
   (["einem","einen","ein"],"«zu + Dativ»: das Gespräch → «zu einem»."),
   (["im","in","am"],"«im Anhang»."),
   (["freundlichen","freundliche","freundlicher"],"«Mit freundlichen Grüßen» (dativo plural).")]),
 ("Wenn Roboter pflegen",
  """In Japan gehören Roboter in manchen Pflegeheimen schon zum Alltag. Sie helfen dabei, Bewohner aus dem Bett zu heben, erinnern sie an ihre Medikamente oder unterhalten sie mit Spielen. Auch in Deutschland wird über den Einsatz von Robotern in der Pflege diskutiert, (11) ___ hier Pflegekräfte fehlen.

Befürworter sagen, dass Roboter die Pflegekräfte (12) ___ schwerer körperlicher Arbeit entlasten können. Die Pflegerinnen und Pfleger hätten dann mehr Zeit (13) ___ Gespräche und persönliche Zuwendung.

Ein Beispiel ist die Robbe „Paro“. Sie sieht aus wie ein Kuscheltier, reagiert aber auf Berührungen und Stimmen. Bei Menschen mit Demenz hat Paro eine beruhigende (14) ___. In einigen deutschen Heimen wird Paro (15) ___ seit Jahren eingesetzt.

Kritiker befürchten (16) ___, dass Roboter vor allem eingesetzt werden, um Geld zu sparen. „Ein Roboter kann einen Menschen nicht ersetzen“, sagt eine Pflegewissenschaftlerin. „Alte Menschen brauchen Wärme und Kontakt, (17) ___ nur Technik.“

Auch die Bewohner selbst haben unterschiedliche Meinungen. (18) ___ finden die Roboter lustig und interessant, andere haben Angst vor ihnen. Wichtig ist, (19) ___ niemand gezwungen wird, sich von einem Roboter helfen zu lassen.

Experten sind sich einig, dass Roboter in Zukunft eine größere Rolle spielen werden. Wie groß diese Rolle sein wird, hängt aber (20) ___ ab, wie die Gesellschaft darüber entscheidet.""",
  ["weil","von","für","Wirkung","bereits","jedoch","nicht","Manche","dass","davon","trotz","mit","ob","jeder","darüber"],
  [("weil","Causa: «weil hier Pflegekräfte fehlen»."),
   ("von","«jemanden von etwas entlasten»."),
   ("für","«Zeit für etwas haben»."),
   ("Wirkung","«eine beruhigende Wirkung haben» = tener un efecto calmante."),
   ("bereits","«bereits seit Jahren» = ya desde hace años."),
   ("jedoch","Contraste: los críticos, sin embargo, temen…"),
   ("nicht","«Wärme …, nicht nur Technik»."),
   ("Manche","«Manche … , andere …»."),
   ("dass","«Wichtig ist, dass …»."),
   ("davon","«abhängen von» → «hängt davon ab, wie …».")])),
]

SPRACH_B1 += [
SB("B1",11,
 ("""Lieber Markus,

vielen Dank (1) ___ deine Nachricht! Entschuldige, dass ich erst jetzt antworte, aber die letzten Wochen waren sehr stressig.

Wie du weißt, habe ich im Oktober eine neue Stelle angefangen. Die Arbeit gefällt mir gut, (2) ___ ich muss mich noch an vieles gewöhnen. Meine Kollegen sind sehr nett und helfen mir, (3) ___ ich etwas nicht weiß.

Außerdem sind wir endlich umgezogen. Die neue Wohnung ist viel größer (4) ___ die alte und hat sogar einen kleinen Garten. Die Kinder spielen draußen, (5) ___ sie aus der Schule kommen.

Deshalb möchten wir am 15. November eine kleine Einweihungsparty feiern. Hast du Lust, (6) ___ kommen? Es wäre toll, wenn du auch deine Freundin mitbringen (7) ___.

Wir fangen um 18 Uhr an. Für Essen und Getränke ist gesorgt, du brauchst also nichts mitzubringen. Wenn du mit dem Zug kommst, kann ich dich gern (8) ___ Bahnhof abholen.

Bitte sag mir bis Ende Oktober, (9) ___ du kommen kannst.

Ich freue mich (10) ___ dich!
Viele Grüße
Sabine""",
  [(["für","über","von"],"«Danke für etwas»."),
   (["aber","denn","sondern"],"Contraste: le gusta, pero aún debe acostumbrarse. «sondern» exige una negación antes."),
   (["wenn","ob","dass"],"Condición/momento: «cuando no sé algo»."),
   (["als","wie","dann"],"Comparativo + «als»: «größer als»."),
   (["sobald","seit","bis"],"«sobald» = en cuanto vuelven del colegio."),
   (["zu","um","für"],"«Lust haben, zu + infinitivo»."),
   (["könntest","konntest","gekonnt"],"Tras «Es wäre toll, wenn …» va Konjunktiv II: «könntest»."),
   (["vom","von","zum"],"«jemanden vom Bahnhof abholen» (von + dem)."),
   (["ob","als","denn"],"Pregunta indirecta sí/no: «ob du kommen kannst»."),
   (["auf","über","an"],"«sich auf jemanden freuen» (algo que viene)."),
  ]),
 ("Gemüse aus dem Gemeinschaftsgarten",
  """Immer mehr Menschen in deutschen Städten möchten ihr eigenes Gemüse anbauen. Doch wer in einer Wohnung lebt, hat meistens keinen Garten. Eine Lösung sind Gemeinschaftsgärten, (11) ___ es inzwischen in vielen größeren Städten gibt.

In einem Gemeinschaftsgarten bewirtschaften Nachbarn zusammen eine Fläche, auf (12) ___ vorher nichts wuchs, zum Beispiel einen alten Parkplatz. Jeder kann mitmachen, auch (13) ___ man keine Erfahrung mit Gartenarbeit hat. Die erfahrenen Gärtner zeigen den Anfängern, (14) ___ man Tomaten pflanzt oder Kräuter pflegt.

Für viele Teilnehmer geht es dabei (15) ___ um das Gemüse. Sie schätzen vor allem den Kontakt zu anderen Menschen. In der Stadt fühlen sich viele Menschen einsam. Im Garten lernt man seine Nachbarn kennen und kommt leicht (16) ___ Gespräch. Auch Kinder profitieren: Sie erfahren, wie lange es dauert, (17) ___ eine Karotte wächst.

Natürlich gibt es auch Probleme. Manchmal streiten sich die Gärtner darüber, wer (18) ___ Gießen zuständig ist. (19) ___ kommt es vor, dass Fremde nachts Gemüse ernten. Die meisten Projekte lösen solche Konflikte jedoch in regelmäßigen Treffen, (20) ___ alle Mitglieder gemeinsam entscheiden.""",
  ["die","der","wenn","wie","weniger","ins","bis","fürs","Außerdem","bei denen","obwohl","im","deren","damit","mehr"],
  [("die","Relativo plural en acusativo: «Gärten, die es … gibt»."),
   ("der","«auf der» (die Fläche, dativo: dónde)."),
   ("wenn","«auch wenn» = aunque."),
   ("wie","«zeigen, wie man …» = cómo."),
   ("weniger","«geht es weniger um das Gemüse»: lo importante es el contacto."),
   ("ins","«ins Gespräch kommen» = empezar a hablar."),
   ("bis","«dauern, bis …» = tardar hasta que."),
   ("fürs","«für etwas zuständig sein» → «fürs Gießen»."),
   ("Außerdem","Añade otro problema."),
   ("bei denen","«Treffen, bei denen …» (en las que).")])),
SB("B1",12,
 ("""Sehr geehrte Damen und Herren,

hiermit kündige ich meinen Vertrag mit Ihrem Fitnessstudio (1) ___ 31. März. Meine Mitgliedsnummer ist 40217.

Ich bin vor drei Monaten in eine andere Stadt gezogen und kann das Studio deshalb nicht mehr (2) ___. Leider habe ich (3) ___ Ihrer Mitarbeiterin am Telefon erfahren, dass ich trotzdem noch bis Dezember bezahlen muss.

Das kann ich nicht verstehen. Bei meiner Anmeldung hat man mir gesagt, (4) ___ ich bei einem Umzug jederzeit kündigen kann. Mein Mann, (5) ___ bei dem Gespräch dabei war, kann das bestätigen. Außerdem steht in Ihren Vertragsbedingungen, dass eine Kündigung bei Umzug möglich ist, (6) ___ die Entfernung zum Studio mehr als 30 Kilometer beträgt. Mein neuer Wohnort liegt 120 Kilometer (7) ___ Ihrem Studio entfernt.

Eine Kopie meiner Meldebescheinigung lege ich (8) ___ Brief bei.

Ich bitte Sie, mir die Kündigung schriftlich zu (9) ___ und keine weiteren Beiträge von meinem Konto abzubuchen. Sollte ich bis Ende des Monats keine Antwort (10) ___, werde ich mich an die Verbraucherzentrale wenden.

Mit freundlichen Grüßen
Katarzyna Nowak""",
  [(["zum","beim","ums"],"«kündigen zum + fecha» = con efecto en esa fecha."),
   (["besuchen","besucht","zu besuchen"],"Infinitivo sin «zu» tras «kann»."),
   (["von","bei","aus"],"«etwas von jemandem erfahren»."),
   (["dass","ob","was"],"«sagen, dass …»."),
   (["der","den","dessen"],"Relativo sujeto masculino: «Mein Mann, der …»."),
   (["wenn","ob","dass"],"Condición: «es posible si la distancia …»."),
   (["von","aus","ab"],"«von etwas entfernt sein»."),
   (["diesem","dieser","diesen"],"«dem Brief beilegen»: dativo masculino."),
   (["bestätigen","bestätigt","bestätige"],"«zu + infinitivo»."),
   (["erhalten","bekommt","erhielt"],"«Sollte ich … erhalten»: infinitivo al final."),
  ]),
 ("Arbeiten von zu Hause",
  """Seit der Corona-Pandemie arbeiten in Deutschland viel mehr Menschen im Homeoffice als früher. (11) ___ Umfragen arbeitet heute etwa jeder vierte Beschäftigte zumindest teilweise von zu Hause.

Viele Arbeitnehmer schätzen die Vorteile. Sie sparen den Weg zur Arbeit und können sich ihre Zeit freier (12) ___. Eltern können Beruf und Familie besser miteinander verbinden, (13) ___ sie flexibler sind.

Doch das Homeoffice hat auch Nachteile. Manche Menschen fühlen sich einsam und vermissen den Kontakt (14) ___ den Kollegen. Andere haben Schwierigkeiten, Arbeit und Freizeit zu trennen. Sie lesen (15) ___ spät abends noch E-Mails oder arbeiten am Wochenende. Experten raten deshalb, (16) ___ an feste Arbeitszeiten zu halten. Wichtig ist auch ein eigener Arbeitsplatz. Wer am Küchentisch arbeitet, bekommt auf Dauer leicht (17) ___.

Auch die Unternehmen sind geteilter Meinung. Einige sparen Geld, weil sie weniger Büros brauchen. Andere befürchten, (18) ___ die Zusammenarbeit im Team leidet. (19) ___ holen viele Firmen ihre Mitarbeiter inzwischen wieder häufiger ins Büro. Die Zukunft liegt nach Meinung vieler Fachleute in einer Mischung (20) ___ Büro und Homeoffice.""",
  ["Laut","einteilen","weil","zu","sogar","sich","Rückenschmerzen","dass","Deshalb","aus","obwohl","bei","Damals","über","ihnen"],
  [("Laut","«Laut Umfragen» = según encuestas."),
   ("einteilen","«sich die Zeit einteilen» = organizarse el tiempo."),
   ("weil","Causa: porque son más flexibles."),
   ("zu","«Kontakt zu jemandem»."),
   ("sogar","«sogar spät abends» = incluso por la noche."),
   ("sich","«sich an etwas halten» = atenerse a algo."),
   ("Rückenschmerzen","Lo que se «bekommt» en una mala silla: dolor de espalda."),
   ("dass","«befürchten, dass …»."),
   ("Deshalb","Consecuencia: por eso las empresas los vuelven a llamar."),
   ("aus","«eine Mischung aus A und B».")])),
SB("B1",13,
 ("""Liebe Paula,

stell dir vor: Ich habe die B1-Prüfung bestanden! Ich war vor der Prüfung so nervös, (1) ___ ich die Nacht davor kaum geschlafen habe. Aber es hat sich gelohnt. Am (2) ___ hat mir die mündliche Prüfung gefallen.

Jetzt habe ich eine große Bitte (3) ___ dich. Nächsten Monat ziehe ich in eine größere Wohnung um, (4) ___ näher an meiner Arbeit liegt. Könntest du mir am Samstag, dem 12., beim Umzug (5) ___? Du hast doch ein großes Auto, und ich habe leider (6) ___. Natürlich lade ich dich danach (7) ___ Essen ein.

Wenn du keine Zeit hast, ist das (8) ___ kein Problem. Dann frage ich meinen Bruder. Schreib mir einfach, ob es (9) ___ passt.

Und wie geht es dir eigentlich mit deiner neuen Arbeit? Erzähl mal, (10) ___ du schon nette Kollegen kennengelernt hast!

Liebe Grüße
Irina""",
  [(["dass","als","ob"],"«so …, dass …» = tan … que."),
   (["besten","beste","gut"],"Superlativo adverbial: «am besten»."),
   (["an","für","auf"],"«eine Bitte an jemanden»."),
   (["die","der","das"],"Relativo de «die Wohnung» (nominativo)."),
   (["helfen","hilfst","geholfen"],"Infinitivo al final tras «Könntest du»."),
   (["keins","keinen","kein"],"Pronombre de «ein Auto» (neutro): «keins»."),
   (["zum","beim","im"],"«jemanden zum Essen einladen»."),
   (["natürlich","natürliche","natürlicher"],"Adverbio, sin terminación."),
   (["dir","dich","du"],"«Passt es dir?»: dativo."),
   (["ob","wenn","dass"],"Pregunta indirecta sí/no: «ob …»."),
  ]),
 ("Essen retten statt wegwerfen",
  """In Deutschland landen jedes Jahr rund elf Millionen Tonnen Lebensmittel im Müll. Mehr als die Hälfte davon (11) ___ aus privaten Haushalten. Viele Menschen werfen Lebensmittel weg, (12) ___ das Mindesthaltbarkeitsdatum abgelaufen ist. Dabei sind die meisten Produkte auch danach noch gut. Das Datum zeigt nur, (13) ___ wann der Hersteller eine bestimmte Qualität garantiert.

Um Lebensmittel zu retten, (14) ___ es verschiedene Initiativen. Bei Foodsharing holen Freiwillige Lebensmittel (15) ___ Supermärkten und Bäckereien ab, die diese nicht mehr verkaufen können. Die Lebensmittel werden dann kostenlos an andere Menschen (16) ___. Außerdem gibt es in vielen Städten öffentliche Kühlschränke, (17) ___ jeder Lebensmittel abgeben oder mitnehmen kann.

Auch Apps helfen gegen die Verschwendung. Restaurants und Bäckereien bieten (18) ___ abends übrig gebliebenes Essen günstig an.

Jeder kann aber auch selbst etwas tun. Experten empfehlen, nur so viel einzukaufen, (19) ___ man wirklich braucht. Reste kann man einfrieren oder am nächsten Tag (20) ___ etwas Neues kochen.""",
  ["stammt","sobald","bis","gibt","von","weitergegeben","wo","dort","wie","daraus","obwohl","worauf","geblieben","als","denen"],
  [("stammt","«aus etwas stammen» = proceder de."),
   ("sobald","«sobald» = en cuanto caduca la fecha."),
   ("bis","«bis wann» = hasta cuándo."),
   ("gibt","«es gibt» + acusativo."),
   ("von","«etwas von jemandem abholen»."),
   ("weitergegeben","Pasiva: «werden … weitergegeben» = se reparten."),
   ("wo","«Kühlschränke, wo …» = donde."),
   ("dort","«dort» = en esas apps."),
   ("wie","«so viel, wie …» = tanto como."),
   ("daraus","«daraus etwas Neues kochen» = cocinar con ello algo nuevo.")])),
SB("B1",14,
 ("""Sehr geehrte Frau Hoffmann,

ich habe in Ihrem Programm gesehen, dass Sie im Frühjahr einen Kurs „Fotografie für Anfänger“ anbieten, und hätte dazu einige Fragen.

Zunächst möchte ich wissen, (1) ___ man für den Kurs eine eigene Kamera braucht. Ich besitze nur ein Smartphone, (2) ___ allerdings sehr gute Fotos macht.

Außerdem steht im Programm, dass der Kurs dienstags (3) ___ 18 bis 20 Uhr stattfindet. Leider arbeite ich an diesem Tag oft (4) ___ 19 Uhr. Gibt es (5) ___ einen Kurs am Wochenende? Ich würde mich auch für (6) ___ Kurs am Samstagvormittag anmelden, wenn das möglich ist.

Können Sie mir bitte auch mitteilen, wie viel der Kurs (7) ___? Ich bin zurzeit arbeitslos und habe gelesen, dass es (8) ___ Arbeitslose eine Ermäßigung gibt. Welche Unterlagen muss ich (9) ___ einreichen?

Über eine baldige Antwort würde ich mich sehr freuen.

(10) ___ freundlichen Grüßen
Jorge Medina""",
  [(["ob","dass","wenn"],"Pregunta indirecta sí/no: «ob …»."),
   (["das","der","dem"],"Relativo de «das Smartphone» (nominativo)."),
   (["von","ab","um"],"«von … bis …»."),
   (["bis","seit","um"],"«bis 19 Uhr arbeiten» = hasta las 7."),
   (["vielleicht","nie","fast"],"Pregunta educada: «Gibt es vielleicht …?»."),
   (["einen","ein","einem"],"«sich für + acusativo»: der Kurs → «einen»."),
   (["kostet","kosten","gekostet"],"Sujeto «der Kurs» (singular), verbo al final."),
   (["für","an","bei"],"«eine Ermäßigung für + acusativo»."),
   (["dafür","davon","damit"],"«für etwas einreichen» → «dafür»."),
   (["Mit","Bei","Von"],"Despedida fija: «Mit freundlichen Grüßen»."),
  ]),
 ("Warum wir schlecht schlafen",
  """Viele Erwachsene in Deutschland klagen (11) ___ Schlafprobleme. Manche können abends nicht einschlafen, andere wachen nachts mehrmals (12) ___. Die Folgen spürt man am nächsten Tag: Man ist müde, kann sich schlecht konzentrieren und ist schneller (13) ___.

Ein häufiger Grund für schlechten Schlaf ist Stress. Wer (14) ___ Sorgen ins Bett geht, findet oft keine Ruhe. Auch das Smartphone spielt eine Rolle. Das helle Licht des Bildschirms sorgt dafür, (15) ___ der Körper weniger Schlafhormon produziert. Schlafexperten raten deshalb, eine Stunde (16) ___ dem Schlafengehen keine Bildschirme mehr zu benutzen. Auch Kaffee am Nachmittag kann den Schlaf stören, (17) ___ Koffein mehrere Stunden im Körper bleibt.

Hilfreich ist dagegen ein fester Rhythmus: Man sollte möglichst jeden Tag zur (18) ___ Zeit aufstehen, auch am Wochenende. Das Schlafzimmer sollte ruhig, dunkel und eher kühl sein. Ein Fernseher gehört nach Meinung von Experten nicht (19) ___.

Wer trotz allem länger (20) ___ ein paar Wochen schlecht schläft, sollte zum Arzt gehen.""",
  ["über","auf","gereizt","mit","dass","vor","da","gleichen","hinein","als","ob","bei","ein","Ruhe","wovon"],
  [("über","«über etwas klagen» = quejarse de."),
   ("auf","«aufwachen» = despertarse."),
   ("gereizt","«gereizt» = irritable, consecuencia de dormir mal."),
   ("mit","«mit Sorgen ins Bett gehen»."),
   ("dass","«dafür sorgen, dass …»."),
   ("vor","«eine Stunde vor dem Schlafengehen» = antes."),
   ("da","Causa: «da Koffein … bleibt»."),
   ("gleichen","«zur gleichen Zeit» = a la misma hora."),
   ("hinein","«nicht hinein» = no debe estar dentro (del dormitorio)."),
   ("als","«länger als» = más de.")])),
SB("B1",15,
 ("""Liebe Familie Wagner,

mein Name ist Lucía, ich bin 17 Jahre alt und komme aus Valencia. Im September werde ich (1) ___ drei Monate bei Ihnen wohnen und in Ihrer Stadt zur Schule gehen. Ich freue mich schon sehr darauf, Sie kennenzulernen. Die Austauschorganisation hat mir (2) ___ Adresse gegeben.

Ich möchte Ihnen kurz etwas über mich erzählen. Ich lebe mit meinen Eltern und meinem kleinen Bruder in einer Wohnung (3) ___ Stadtzentrum. In meiner Freizeit spiele ich Volleyball und treffe mich gern (4) ___ Freunden. Deutsch lerne ich seit vier Jahren in der Schule, (5) ___ ich habe noch nicht oft mit Muttersprachlern gesprochen. Deshalb hoffe ich, dass ich bei Ihnen viel (6) ___ werde.

Ich habe noch ein paar Fragen: Wie weit ist es von Ihrem Haus (7) ___ Schule? Und gibt es etwas, (8) ___ ich mitbringen soll, zum Beispiel Bettwäsche?

Ich esse übrigens kein Fleisch. Ich hoffe, (9) ___ ist kein Problem für Sie.

Ich freue mich (10) ___ Ihre Antwort!

Herzliche Grüße
Lucía""",
  [(["für","seit","vor"],"Duración futura: «für drei Monate»."),
   (["Ihre","Ihren","Ihrer"],"«die Adresse» en acusativo: «Ihre»."),
   (["im","in","am"],"«im Stadtzentrum» (in + dem)."),
   (["mit","bei","zu"],"«sich mit jemandem treffen»."),
   (["aber","denn","oder"],"Contraste: estudia hace años, pero habla poco."),
   (["lernen","gelernt","lerne"],"Futuro: «werde … lernen»."),
   (["zur","zum","nach"],"«zur Schule» (zu + der)."),
   (["was","wo","wie"],"Tras «etwas» el relativo es «was»."),
   (["das","dass","dem"],"Pronombre demostrativo sujeto: «das ist kein Problem»."),
   (["auf","an","von"],"«sich auf etwas freuen» (algo futuro)."),
  ]),
 ("Kleine Häuser, großer Traum",
  """Immer mehr Menschen in Deutschland interessieren sich für sogenannte Tiny Houses. Das sind sehr kleine Häuser, (11) ___ meistens nur 15 bis 40 Quadratmeter groß sind. Oft stehen sie auf Rädern, so dass man sie (12) ___ einem Ort zum anderen transportieren kann.

Viele Bewohner haben sich bewusst (13) ___ ein Leben mit weniger Besitz entschieden. Sie möchten Geld sparen, weniger Energie verbrauchen und unabhängiger sein. Ein Tiny House kostet zwar weniger als ein normales Haus, (14) ___ billig ist es nicht. Je nach Ausstattung muss man mit mehreren zehntausend Euro (15) ___.

Das größte Problem ist jedoch oft nicht das Haus, (16) ___ das Grundstück. In Deutschland darf man ein Tiny House nicht einfach irgendwo (17) ___. Man braucht eine Genehmigung, und die Bauvorschriften gelten auch für kleine Häuser. (18) ___ suchen viele Interessenten lange nach einem passenden Platz.

Inzwischen gibt es in einigen Regionen Siedlungen, in (19) ___ mehrere Tiny Houses nebeneinander stehen. Die Bewohner teilen sich dort zum Beispiel Waschmaschinen oder einen Gemeinschaftsraum. So entsteht ein Leben auf kleinem Raum, (20) ___ man trotzdem nicht allein ist.""",
  ["die","von","für","aber","rechnen","sondern","aufstellen","Deshalb","denen","bei dem","obwohl","zu","gewohnt","dessen","Damit"],
  [("die","Relativo plural nominativo."),
   ("von","«von einem Ort zum anderen»."),
   ("für","«sich für etwas entscheiden»."),
   ("aber","«zwar …, aber …»."),
   ("rechnen","«mit etwas rechnen» = contar con."),
   ("sondern","«nicht A, sondern B»."),
   ("aufstellen","«ein Haus aufstellen» = colocar."),
   ("Deshalb","Consecuencia: por eso buscan mucho tiempo."),
   ("denen","«in denen» (Siedlungen, dativo plural)."),
   ("bei dem","«ein Leben, bei dem …» = en la que.")])),
]

SPRACH_B1 += [
SB("B1",16,
 ("""Lieber Jan,

danke für die Einladung zu deinem 30. Geburtstag! Ich hätte wirklich gern mit dir gefeiert, (1) ___ leider kann ich an dem Wochenende nicht kommen. Meine Schwester heiratet genau (2) ___ diesem Samstag in Hamburg. Die Hochzeit ist schon seit einem Jahr geplant, und ich bin ihre Trauzeugin. Du verstehst sicher, (3) ___ ich da nicht fehlen darf.

Ich habe aber eine Idee: Was hältst du (4) ___, wenn wir in der Woche danach zusammen essen gehen? Ich lade dich ein! Wir könnten in das neue italienische Restaurant gehen, (5) ___ du mir schon so oft erzählt hast. Ich habe gehört, (6) ___ man dort die beste Pizza der Stadt bekommt.

Dein Geschenk habe ich übrigens schon gekauft. Ich verrate dir aber noch nicht, (7) ___ es ist. Sag mir einfach, (8) ___ Tag dir am besten passt.

Ich wünsche dir eine tolle Party (9) ___ vielen Gästen! Feier schön, und lass dich (10) ___!

Liebe Grüße
Nadia""",
  [(["aber","denn","sondern"],"Contraste: le gustaría, pero no puede. «sondern» exige negación antes."),
   (["an","in","um"],"Días: «an diesem Samstag»."),
   (["dass","ob","weil"],"«verstehen, dass …»."),
   (["davon","darüber","dafür"],"«Was hältst du davon?» = ¿qué te parece?"),
   (["von dem","das","dessen"],"«von etwas erzählen» → «von dem du mir erzählt hast»."),
   (["dass","ob","wenn"],"«gehört, dass …»."),
   (["was","wie","wer"],"Una cosa (el regalo): «was es ist»."),
   (["welcher","welchen","welchem"],"«der Tag» es sujeto de «passt»: nominativo."),
   (["mit","von","bei"],"«eine Party mit vielen Gästen»."),
   (["feiern","gefeiert","feierst"],"«sich feiern lassen»: infinitivo."),
  ]),
 ("Mit zwei Sprachen aufwachsen",
  """In Deutschland wachsen viele Kinder mit mehr als einer Sprache auf. Oft spricht die Mutter eine andere Sprache (11) ___ der Vater, oder die Familie spricht zu Hause eine andere Sprache als im Kindergarten.

Früher hatten manche Eltern Angst, (12) ___ ihre Kinder durch zwei Sprachen überfordert sein könnten. Heute weiß man: Kinder können problemlos zwei oder sogar drei Sprachen gleichzeitig (13) ___. Am Anfang mischen sie zwar manchmal Wörter aus beiden Sprachen, (14) ___ das ist ganz normal und geht von selbst vorbei.

Wichtig ist vor allem, dass die Kinder (15) ___ Sprache oft genug hören. Experten empfehlen, dass jeder Elternteil (16) ___ eigene Muttersprache mit dem Kind spricht. Denn in der Muttersprache kann man Gefühle am besten (17) ___.

Mehrsprachigkeit hat viele Vorteile. Mehrsprachige Kinder lernen später oft leichter weitere Sprachen. Manche Studien deuten außerdem (18) ___ hin, dass sie sich besser konzentrieren können.

Probleme gibt es manchmal, (19) ___ eine Sprache in der Familie keinen Wert hat und die Kinder sich dafür schämen. (20) ___ sollten Eltern stolz auf ihre Sprache sein und sie mit Freude weitergeben.""",
  ["als","dass","lernen","aber","jede","seine","ausdrücken","darauf","wenn","Deshalb","dann","ob","eurer","davon","obwohl"],
  [("als","«eine andere Sprache als …»."),
   ("dass","«Angst haben, dass …»."),
   ("lernen","«Sprachen lernen» tras «können»."),
   ("aber","«zwar …, aber …»."),
   ("jede","«jede Sprache» (die Sprache)."),
   ("seine","«der Elternteil» es masculino: «seine Muttersprache»."),
   ("ausdrücken","«Gefühle ausdrücken» = expresar."),
   ("darauf","«auf etwas hindeuten» → «deuten darauf hin»."),
   ("wenn","Condición: «cuando una lengua no se valora»."),
   ("Deshalb","Conclusión: por eso deberían estar orgullosos.")])),
SB("B1",17,
 ("""Sehr geehrte Damen und Herren,

vor drei Wochen habe ich in Ihrer Bibliothek das Buch „Die Geschichte Berlins“ (1) ___. Leider muss ich Ihnen mitteilen, dass ich es (2) ___ habe. Ich habe es (3) ___ im Bus liegen lassen. Natürlich habe ich sofort beim Fundbüro der Verkehrsbetriebe nachgefragt, (4) ___ dort hat man es bisher nicht gefunden.

Es tut mir sehr leid, und ich bin selbstverständlich bereit, (5) ___ Schaden zu bezahlen. Könnten Sie mir bitte mitteilen, (6) ___ ich jetzt tun muss? Muss ich das gleiche Buch neu kaufen, (7) ___ bezahle ich einen bestimmten Betrag? Ich habe im Internet gesehen, dass das Buch nur noch gebraucht erhältlich ist, (8) ___ es nicht mehr gedruckt wird.

Falls das Buch doch noch gefunden wird, (9) ___ ich es Ihnen sofort zurück.

Ich danke Ihnen für Ihr Verständnis und warte (10) ___ Ihre Antwort.

Mit freundlichen Grüßen
Yusuf Demir""",
  [(["ausgeliehen","ausgeleiht","ausleihen"],"Participio de «ausleihen» (irregular): «ausgeliehen»."),
   (["verloren","verlieren","verlor"],"Perfecto: «habe … verloren»."),
   (["wahrscheinlich","wahrscheinliche","wahrscheinlichen"],"Adverbio, sin terminación."),
   (["aber","denn","oder"],"Contraste: preguntó, pero no lo han encontrado."),
   (["den","dem","der"],"«der Schaden» en acusativo: «den Schaden bezahlen»."),
   (["was","ob","wie"],"«was ich tun muss» = qué tengo que hacer."),
   (["oder","aber","sondern"],"Alternativa entre dos opciones: «oder»."),
   (["weil","obwohl","damit"],"Causa: porque ya no se imprime."),
   (["bringe","bringen","gebracht"],"Verbo conjugado (ich) en segunda posición de la principal."),
   (["auf","für","über"],"«auf etwas warten»."),
  ]),
 ("Kleidung aus zweiter Hand",
  """Gebrauchte Kleidung zu kaufen, war lange Zeit nicht besonders beliebt. Viele dachten, Second-Hand sei nur etwas (11) ___ Menschen mit wenig Geld. Das hat sich in den letzten Jahren stark (12) ___. Heute kaufen besonders junge Leute gern gebrauchte Kleidung, (13) ___ online oder in speziellen Läden.

Ein wichtiger Grund ist die Umwelt. Die Herstellung von Kleidung verbraucht sehr viel Wasser und Energie. Wer gebrauchte Kleidung kauft, (14) ___ dazu bei, dass weniger neue Kleidung produziert wird. Außerdem sind Second-Hand-Stücke oft einzigartig. (15) ___ man in einer großen Modekette kauft, tragen viele andere auch.

Auch der Preis spielt natürlich eine Rolle: Eine Markenjeans, (16) ___ neu 120 Euro kostet, bekommt man gebraucht oft für 30 Euro. Inzwischen gibt es viele Apps, (17) ___ man eigene Kleidung verkaufen kann. So verdient man etwas Geld und hat wieder Platz (18) ___ Kleiderschrank.

Kritiker weisen allerdings darauf hin, dass manche Menschen (19) ___ mehr kaufen, weil gebrauchte Kleidung so billig ist. Wirklich nachhaltig ist es nur, (20) ___ man insgesamt weniger kauft.""",
  ["für","verändert","ob","trägt","Was","die","über die","im","dadurch","wenn","von","gibt","Das","mit","obwohl"],
  [("für","«etwas für jemanden»."),
   ("verändert","«sich verändern»: perfecto «hat sich verändert»."),
   ("ob","«ob online oder im Laden» = ya sea … o …."),
   ("trägt","«zu etwas beitragen» → «trägt dazu bei»."),
   ("Was","«Was man kauft, …» = lo que."),
   ("die","Relativo de «die Jeans» (nominativo)."),
   ("über die","«Apps, über die …» = a través de las cuales."),
   ("im","«Platz im Schrank»."),
   ("dadurch","«dadurch …, weil …» = por eso (por lo barato)."),
   ("wenn","Condición: solo si se compra menos.")])),
SB("B1",18,
 ("""Hallo Miguel,

schön, dass du mich im Dezember besuchen willst! Ich freue mich riesig. Du hast gefragt, (1) ___ du warme Kleidung mitbringen sollst. Die Antwort ist: unbedingt! Im Dezember ist es hier oft viel (2) ___ als in Spanien.

Wenn du ankommst, gehen wir als Erstes (3) ___ Weihnachtsmarkt. Dort gibt es Glühwein, gebrannte Mandeln und viele kleine Stände, (4) ___ man Geschenke kaufen kann. Außerdem möchte ich dir unbedingt Dresden zeigen. Die Fahrt dauert nur zwei Stunden, (5) ___ wir können einen Tagesausflug machen.

Bei mir zu Hause ist genug Platz. Du kannst (6) ___ Wohnzimmer auf dem Sofa schlafen. Das Sofa ist sehr bequem, das haben schon viele Gäste (7) ___.

Schreib mir bitte noch, an (8) ___ Tag dein Flugzeug landet, dann hole ich dich ab.

Ich freue mich (9) ___ deinen Besuch! Bis (10) ___!

Dein Cousin Daniel""",
  [(["ob","dass","als"],"Pregunta indirecta sí/no: «ob …»."),
   (["kälter","kalt","kälteste"],"Comparativo con «als»: «kälter als»."),
   (["auf den","an den","in das"],"«auf den Weihnachtsmarkt gehen»."),
   (["an denen","die","deren"],"«an einem Stand kaufen» → «an denen»."),
   (["und","weil","obwohl"],"Une dos principales (verbo en 2.ª posición)."),
   (["im","in","ins"],"Lugar (wo?): «im Wohnzimmer»."),
   (["gesagt","sagen","sagten"],"Perfecto: «haben … gesagt»."),
   (["welchem","welchen","welcher"],"«an + dativo»: der Tag → «an welchem Tag»."),
   (["auf","an","zu"],"«sich auf etwas freuen»."),
   (["bald","baldig","früh"],"Despedida fija: «Bis bald!»."),
  ]),
 ("Helfen, wenn es brennt",
  """In Deutschland gibt es rund eine Million Mitglieder in den Freiwilligen Feuerwehren. Besonders auf dem Land sind sie unverzichtbar, (11) ___ es dort meistens keine Berufsfeuerwehr gibt.

Die Mitglieder arbeiten ehrenamtlich, das heißt, sie (12) ___ kein Geld für ihre Einsätze. Sie haben ganz normale Berufe und verlassen ihren Arbeitsplatz sofort, (13) ___ der Alarm kommt. Die Feuerwehr löscht aber nicht nur Brände. Sie hilft auch (14) ___ Unfällen, Überschwemmungen oder Stürmen.

Viele Freiwillige Feuerwehren haben jedoch Probleme, (15) ___ Mitglieder zu finden. Viele Menschen arbeiten in einer anderen Stadt (16) ___ können tagsüber nicht helfen. Um Nachwuchs zu gewinnen, gibt es in vielen Orten Jugendfeuerwehren. Dort lernen Kinder und Jugendliche (17) ___ zehn Jahren, wie man Feuer löscht und Erste Hilfe leistet. Viele von ihnen bleiben (18) ___ als Erwachsene dabei.

Auch Frauen sind heute bei der Feuerwehr willkommen. Ihr Anteil ist in den letzten Jahren deutlich (19) ___. Wer Interesse hat, kann einfach (20) ___ nächsten Übungsabend kommen.""",
  ["weil","bekommen","sobald","bei","neue","und","ab","auch","gestiegen","zum","obwohl","von","gestellt","im","neuen"],
  [("weil","Causa: porque no hay bomberos profesionales."),
   ("bekommen","«kein Geld bekommen» = no cobrar."),
   ("sobald","«sobald» = en cuanto llega la alarma."),
   ("bei","«bei Unfällen helfen» = en caso de."),
   ("neue","Adjetivo sin artículo, acusativo plural: «neue Mitglieder»."),
   ("und","Une dos verbos con el mismo sujeto."),
   ("ab","«ab zehn Jahren» = a partir de diez años."),
   ("auch","«auch als Erwachsene» = también de adultos."),
   ("gestiegen","«der Anteil ist gestiegen» = ha subido."),
   ("zum","«zum Übungsabend kommen» (zu + dem).")])),
SB("B1",19,
 ("""Sehr geehrter Herr Lang,

mein Sohn Emil konnte von Montag (1) ___ Mittwoch leider nicht zur Schule kommen. Er hatte eine starke Erkältung und Fieber, (2) ___ er im Bett bleiben musste. Ein ärztliches Attest (3) ___ ich diesem Brief bei.

Emil geht es inzwischen wieder besser, und er möchte den verpassten Stoff so schnell wie möglich (4) ___. Könnten Sie mir bitte sagen, (5) ___ Aufgaben er in diesen Tagen verpasst hat? Außerdem habe ich gehört, dass am Dienstag ein Mathetest geschrieben (6) ___. Gibt es die Möglichkeit, (7) ___ Emil den Test nachschreibt?

Am nächsten Mittwoch hat Emil außerdem einen Termin (8) ___ Zahnarzt. Der Termin ist um 10 Uhr. Emil kommt (9) ___ erst zur dritten Stunde.

Vielen Dank für Ihr Verständnis. Für Rückfragen bin ich jederzeit telefonisch (10) ___.

Mit freundlichen Grüßen
Marta Kowalski""",
  [(["bis","zu","nach"],"«von … bis …»."),
   (["sodass","damit","obwohl"],"Consecuencia: «sodass er im Bett bleiben musste»."),
   (["lege","legen","gelegt"],"«beilegen», 1.ª persona: «lege … bei»."),
   (["nachholen","nachgeholt","nachholt"],"Infinitivo tras «möchte»."),
   (["welche","welcher","welches"],"«die Aufgaben» (plural, acusativo)."),
   (["wurde","würde","worden"],"Pasiva en pasado: «geschrieben wurde»."),
   (["dass","ob","wenn"],"«die Möglichkeit, dass …»."),
   (["beim","am","im"],"«einen Termin beim Arzt»."),
   (["deshalb","trotzdem","sondern"],"Consecuencia de la cita: por eso llega tarde."),
   (["erreichbar","erreichen","erreicht"],"«erreichbar sein» = estar localizable."),
  ]),
 ("Handys in der Schule",
  """Soll man Smartphones an Schulen verbieten? Über diese Frage wird in Deutschland seit Jahren (11) ___ diskutiert. Einige Länder (12) ___ bereits strenge Regeln eingeführt. In Frankreich zum Beispiel dürfen Schülerinnen und Schüler an Grund- und Mittelschulen ihr Handy in der Schule grundsätzlich nicht benutzen. In Deutschland entscheiden die Bundesländer oder die Schulen (13) ___.

Befürworter eines Verbots sagen, (14) ___ Schüler ohne Handy besser aufpassen. Außerdem würden sie in den Pausen wieder mehr miteinander reden und spielen, (15) ___ nur auf den Bildschirm zu schauen. Auch Cybermobbing ließe sich (16) ___ vielleicht reduzieren.

Gegner eines Verbots halten das (17) ___ für den falschen Weg. Sie meinen, die Schüler müssten lernen, verantwortungsvoll (18) ___ digitalen Medien umzugehen. Das gehe nur, (19) ___ man die Geräte auch im Unterricht nutzt, zum Beispiel für Recherchen.

Viele Schulen haben (20) ___ einen Kompromiss gefunden: Im Unterricht bleibt das Handy in der Tasche, außer die Lehrkraft erlaubt es.""",
  ["heftig","haben","selbst","dass","statt","dadurch","dagegen","mit","wenn","inzwischen","sind","ob","über","deren","darüber"],
  [("heftig","«heftig diskutieren» = discutir con intensidad."),
   ("haben","Perfecto: «haben … eingeführt»."),
   ("selbst","«entscheiden selbst» = deciden por sí mismos."),
   ("dass","«sagen, dass …»."),
   ("statt","«statt … zu …» = en lugar de."),
   ("dadurch","«dadurch» = con ello (con la prohibición)."),
   ("dagegen","«dagegen» = en cambio (los contrarios)."),
   ("mit","«mit etwas umgehen» = manejar algo."),
   ("wenn","Condición: solo si se usan en clase."),
   ("inzwischen","«inzwischen» = entretanto, ya.")])),
SB("B1",20,
 ("""Hallo Selin,

lange nichts (1) ___ dir gehört! Wie geht es dir?

Bei mir gibt es große Neuigkeiten: Ich habe einen Ausbildungsplatz als Krankenpfleger bekommen! Im August fange ich an. Ich habe mich (2) ___ zehn Krankenhäusern beworben, und am Ende hat es in Köln geklappt. Das Vorstellungsgespräch war ziemlich schwierig, (3) ___ ich war gut vorbereitet.

Jetzt muss ich nur noch eine Wohnung finden. Das ist in Köln nicht so einfach, (4) ___ die Mieten sind sehr hoch. Vielleicht ziehe ich in eine WG, (5) ___ ich nicht so viel bezahlen muss. Du hast doch auch in Köln studiert. Kennst du vielleicht jemanden, (6) ___ ein Zimmer frei hat?

Ich bin ein bisschen nervös, weil ich noch nie so weit (7) ___ meiner Familie entfernt gewohnt habe. Aber ich freue mich auch (8) ___ das neue Leben. Wenn du mal in Köln bist, musst du mich unbedingt (9) ___!

Schreib mir bald (10) ___!

Liebe Grüße
Tarik""",
  [(["von","aus","bei"],"«von jemandem hören»."),
   (["bei","an","für"],"«sich bei einer Firma bewerben»."),
   (["aber","denn","weil"],"Contraste: difícil, pero estaba preparado."),
   (["denn","weil","deshalb"],"Causa con verbo en 2.ª posición: «denn die Mieten sind …»."),
   (["damit","um","obwohl"],"Finalidad con sujeto: «damit ich … muss»."),
   (["der","den","dem"],"Relativo sujeto masculino: «jemanden, der …»."),
   (["von","aus","zu"],"«von etwas entfernt»."),
   (["auf","an","zu"],"«sich auf etwas freuen»."),
   (["besuchen","besuchst","besucht"],"Infinitivo tras «musst»."),
   (["zurück","hinein","vorbei"],"«zurückschreiben» = contestar."),
  ]),
 ("Jung und Alt unter einem Dach",
  """In einem Mehrgenerationenhaus leben oder treffen sich Menschen jeden Alters. Die Idee: Junge und alte Menschen sollen sich (11) ___ helfen. So passen zum Beispiel Rentner auf die Kinder von berufstätigen Eltern auf, (12) ___ die Jüngeren für die Älteren einkaufen oder ihnen bei Computerproblemen helfen.

Früher lebten oft mehrere Generationen in einem Haus zusammen. Heute wohnen die Großeltern dagegen oft weit (13) ___ von ihren Enkeln. Viele ältere Menschen leben allein und haben wenig Kontakt (14) ___ anderen.

In Deutschland gibt es mehrere hundert Mehrgenerationenhäuser, die vom Staat (15) ___ werden. Nicht in allen wohnen die Menschen auch. Oft sind es eher Treffpunkte, (16) ___ es Cafés, Kurse oder Spielgruppen gibt. Dort kann jeder mitmachen, (17) ___ wie alt er ist.

Wer in einem Mehrgenerationenhaus wohnt, muss aber auch bereit sein, (18) ___ zu engagieren. Es gibt regelmäßige Treffen, und manche Aufgaben, wie das Putzen der Gemeinschaftsräume, werden (19) ___ verteilt. Die meisten Bewohner sind trotzdem sehr zufrieden. Sie sagen, (20) ___ sie sich nicht mehr einsam fühlen.""",
  ["gegenseitig","während","weg","zu","gefördert","wo","egal","sich","gerecht","dass","obwohl","von","ob","geholfen","wann"],
  [("gegenseitig","«sich gegenseitig helfen» = ayudarse mutuamente."),
   ("während","«während» = mientras (contraste entre dos acciones)."),
   ("weg","«weit weg» = lejos."),
   ("zu","«Kontakt zu anderen»."),
   ("gefördert","Pasiva: «vom Staat gefördert werden» = subvencionadas."),
   ("wo","«Treffpunkte, wo …» = donde."),
   ("egal","«egal, wie alt» = da igual la edad."),
   ("sich","«sich engagieren» (reflexivo)."),
   ("gerecht","«gerecht verteilt» = repartidas de forma justa."),
   ("dass","«sagen, dass …».")])),
]

SPRACH_B2 += [
SB("B2",2,
 ("""Sehr geehrte Damen und Herren,

vom 3. bis 17. August war ich mit meiner Familie auf einer Pauschalreise nach Kreta, die ich bei Ihnen gebucht hatte. Leider entsprach die Reise in vielen Punkten nicht (1) ___, was in Ihrem Katalog beschrieben ist.

Bereits bei unserer Ankunft mussten wir feststellen, (2) ___ das gebuchte Zimmer mit Meerblick nicht verfügbar war. Stattdessen wurden wir in einem Zimmer (3) ___, das direkt über der Hotelküche lag. (4) ___ mehrfacher Beschwerden an der Rezeption wurde uns kein anderes Zimmer angeboten. Zudem war der Pool während der ersten Woche (5) ___ Reparaturarbeiten geschlossen. Hätten wir das vorher gewusst, (6) ___ wir die Reise nicht gebucht.

Auch die Reiseleiterin, (7) ___ Aufgabe es gewesen wäre, uns zu unterstützen, war telefonisch kaum erreichbar.

(8) ___ Ihren Reisebedingungen steht mir in einem solchen Fall eine Minderung des Reisepreises zu. Ich fordere Sie daher auf, mir 30 Prozent des Reisepreises (9) ___ erstatten. Sollte ich (10) ___ von 14 Tagen keine Antwort erhalten, werde ich rechtliche Schritte einleiten.

Mit freundlichen Grüßen
Stefan Brandt""",
  [(["dem","das","den"],"«entsprechen» rige dativo: «nicht dem, was …»."),
   (["dass","ob","als"],"«feststellen, dass …»."),
   (["untergebracht","unterbringen","unterbrachten"],"Pasiva: «wurden … untergebracht»."),
   (["Trotz","Wegen","Statt"],"Concesión: a pesar de las quejas no les dieron otra habitación."),
   (["wegen","trotz","statt"],"Causa: cerrada por obras."),
   (["hätten","würden","wären"],"Irreal en pasado: «hätten … gebucht»."),
   (["deren","dessen","die"],"Genitivo relativo femenino: «die Reiseleiterin, deren Aufgabe …»."),
   (["Laut","Statt","Außer"],"«Laut» = según."),
   (["zu","um","für"],"«auffordern, … zu + infinitivo»."),
   (["innerhalb","während","seit"],"«innerhalb von 14 Tagen» = dentro de un plazo."),
  ]),
 ("Plastik im Ozean",
  """Jedes Jahr gelangen Millionen Tonnen Plastik in die Weltmeere. Der größte (11) ___ davon kommt vom Land und wird über Flüsse ins Meer transportiert. Besonders problematisch ist Mikroplastik, also Teilchen, die kleiner als fünf Millimeter sind. Sie entstehen, wenn größere Plastikstücke durch Sonne und Wellen (12) ___ werden.

Mikroplastik ist inzwischen fast überall (13) ___: im Wasser, im Sand, in Fischen und sogar im arktischen Eis. Welche (14) ___ die Teilchen auf die Gesundheit von Menschen haben, ist noch nicht ausreichend erforscht. Forscher (15) ___ jedoch, dass Schadstoffe, die sich an das Plastik binden, über die Nahrungskette in unseren Körper gelangen können.

Um das Problem zu lösen, setzt die EU auf strengere (16) ___. So sind seit 2021 Einwegprodukte wie Plastikbesteck und Strohhalme verboten. Umweltverbände halten diese Maßnahmen zwar für (17) ___, aber nicht für ausreichend. Sie fordern, dass weniger Verpackungen produziert werden und das (18) ___ von Kunststoffen verbessert wird.

Auch jeder Einzelne kann einen (19) ___ leisten, etwa indem er Mehrwegbehälter benutzt. Allerdings warnen Experten davor, die Verantwortung (20) ___ auf die Verbraucher abzuschieben.""",
  ["Teil","zerkleinert","nachweisbar","Auswirkungen","befürchten","Vorschriften","sinnvoll","Recycling","Beitrag","allein","Erfolg","überzeugt","Gefahr","verboten","während"],
  [("Teil","«der größte Teil davon» = la mayor parte."),
   ("zerkleinert","Pasiva: «zerkleinert werden» = triturarse."),
   ("nachweisbar","«nachweisbar sein» = detectable."),
   ("Auswirkungen","«Auswirkungen auf etwas haben» = efectos (plural, «welche … haben»)."),
   ("befürchten","«befürchten, dass …» = temer."),
   ("Vorschriften","«strengere Vorschriften» = normas más estrictas."),
   ("sinnvoll","«etwas für sinnvoll halten» = considerar sensato."),
   ("Recycling","«das Recycling» (neutro, singular)."),
   ("Beitrag","«einen Beitrag leisten» = contribuir."),
   ("allein","«allein auf …» = solo a los consumidores.")])),
SB("B2",3,
 ("""Sehr geehrte Damen und Herren,

(1) ___ unseres Umzugs nach Münster im kommenden Frühjahr suchen wir einen Kita-Platz für unsere zweijährige Tochter. Da wir beide berufstätig sind, (2) ___ wir auf eine Ganztagsbetreuung angewiesen.

Ich habe gelesen, dass die Anmeldung über ein Online-Portal erfolgt, (3) ___ ich jedoch noch keinen Zugang habe. Könnten Sie mir mitteilen, (4) ___ ich mich bereits jetzt anmelden kann, obwohl wir noch nicht in Münster gemeldet sind? Außerdem würde ich gern wissen, (5) ___ Unterlagen für die Anmeldung erforderlich sind.

Bisher hat sich eine Tagesmutter um unsere Tochter (6) ___. Wir würden uns freuen, (7) ___ sie in einer Einrichtung in der Nähe unserer neuen Wohnung einen Platz bekäme. Die Wohnung liegt (8) ___ der Nähe des Südparks.

Für Ihre Bemühungen bedanke ich mich (9) ___ Voraus. (10) ___ Rückfragen erreichen Sie mich unter der Telefonnummer 0151 9876543.

Mit freundlichen Grüßen
Elena Petrova""",
  [(["Aufgrund","Trotz","Anstatt"],"Causa + genitivo: «aufgrund unseres Umzugs»."),
   (["sind","haben","werden"],"«auf etwas angewiesen sein» = depender de."),
   (["zu dem","an das","für das"],"«Zugang zu etwas» → «zu dem ich … keinen Zugang habe»."),
   (["ob","dass","wann"],"Pregunta indirecta sí/no: «ob …»."),
   (["welche","was","wessen"],"«welche Unterlagen» (plural)."),
   (["gekümmert","kümmern","gekümmerte"],"Perfecto: «hat sich … gekümmert»."),
   (["wenn","ob","als"],"«sich freuen, wenn …» + Konjunktiv II."),
   (["in","an","bei"],"Expresión fija: «in der Nähe»."),
   (["im","in","zum"],"Expresión fija: «im Voraus»."),
   (["Bei","Mit","Von"],"«Bei Rückfragen» = en caso de dudas."),
  ]),
 ("Die Vier-Tage-Woche",
  """In Deutschland wird zunehmend über die Vier-Tage-Woche (11) ___. Die Idee: Beschäftigte arbeiten nur noch an vier Tagen, (12) ___ dafür weniger Gehalt zu bekommen. An einem Pilotprojekt nahmen 2024 mehrere Dutzend Unternehmen teil. Die Ergebnisse fielen überwiegend (13) ___ aus: Die meisten Firmen wollten das Modell beibehalten. Die Beschäftigten fühlten sich weniger gestresst und waren seltener (14) ___.

Befürworter argumentieren, dass die (15) ___ nicht sinke, wenn Arbeitsabläufe effizienter gestaltet würden. Unnötige Meetings würden gestrichen, und die Mitarbeiter konzentrierten sich (16) ___ auf das Wesentliche.

Kritiker halten dagegen, dass das Modell nicht für alle (17) ___ geeignet sei. In der Pflege oder im Handel, wo ohnehin (18) ___ herrsche, sei eine Arbeitszeitverkürzung kaum umsetzbar. Außerdem würden die Kosten für Unternehmen (19) ___, wenn zusätzliche Mitarbeiter eingestellt werden müssten. Ob sich die Vier-Tage-Woche (20) ___ durchsetzen wird, bleibt daher abzuwarten.""",
  ["diskutiert","ohne","positiv","krank","Produktivität","stärker","Branchen","Personalmangel","steigen","flächendeckend","negativ","mit","gestiegen","verboten","weil"],
  [("diskutiert","Pasiva impersonal: «es wird über … diskutiert»."),
   ("ohne","«ohne … zu» = sin."),
   ("positiv","«positiv ausfallen»; luego dice que querían mantenerlo."),
   ("krank","«seltener krank» = menos bajas."),
   ("Produktivität","«die Produktivität sinkt» = productividad."),
   ("stärker","«sich stärker auf etwas konzentrieren» = más."),
   ("Branchen","«für alle Branchen» = sectores."),
   ("Personalmangel","«es herrscht Personalmangel» = falta de personal."),
   ("steigen","Infinitivo tras «würden»."),
   ("flächendeckend","«flächendeckend» = de forma generalizada.")])),
SB("B2",4,
 ("""Sehr geehrter Herr Krämer,

ich wende mich (1) ___ Ihnen mit einer Bitte. Wie Sie wissen, wohne ich seit vier Jahren in der Wohnung im dritten Stock, (2) ___ ich mich nach wie vor sehr wohlfühle.

(3) ___ eines Forschungsprojekts werde ich ab März für ein Jahr in Kanada arbeiten. Da ich die Wohnung nicht aufgeben möchte, würde ich sie in dieser Zeit gern (4) ___. Eine geeignete Person habe ich bereits gefunden: eine Kollegin, (5) ___ ich seit Jahren kenne und für zuverlässig halte. Sie würde die Miete pünktlich überweisen und sich um die Wohnung kümmern; (6) ___ wäre sie bereit, Sie vorher persönlich kennenzulernen. (7) ___ es Ihrerseits Bedenken geben, können wir gern einen Termin vereinbaren.

Nach meiner Rückkehr (8) ___ ich die Wohnung selbstverständlich wieder selbst nutzen. Ich wäre Ihnen sehr dankbar, wenn Sie mir Ihre Zustimmung (9) ___ geben könnten. Für ein persönliches Gespräch stehe ich Ihnen jederzeit (10) ___ Verfügung.

Mit freundlichen Grüßen
Jana Novak""",
  [(["an","zu","bei"],"«sich an jemanden wenden»."),
   (["in der","die","in die"],"«sich in der Wohnung wohlfühlen» (dativo, lugar)."),
   (["Im Rahmen","Anstelle","Außerhalb"],"«im Rahmen + genitivo» = en el marco de."),
   (["untervermieten","untervermietet","unterzuvermieten"],"Infinitivo sin «zu» tras «würde»."),
   (["die","der","deren"],"Relativo acusativo femenino: «die ich kenne»."),
   (["außerdem","trotzdem","dennoch"],"Añade una ventaja más."),
   (["Sollte","Würde","Hätte"],"Condicional sin «wenn»: «Sollte es … geben»."),
   (["werde","wurde","worden"],"Futuro: «werde … nutzen»."),
   (["schriftlich","schriftliche","schriftlichen"],"Adverbio, sin terminación."),
   (["zur","in","zu"],"Expresión fija: «zur Verfügung stehen»."),
  ]),
 ("Allein oder einsam?",
  """Einsamkeit galt lange als Problem älterer Menschen. Neuere Studien (11) ___ jedoch, dass sich auch viele junge Erwachsene einsam fühlen. Wichtig ist dabei die (12) ___ zwischen Alleinsein und Einsamkeit. Wer allein ist, kann das durchaus genießen. Einsam ist man dagegen, wenn die sozialen Beziehungen nicht den eigenen (13) ___ entsprechen.

Einsamkeit kann ernste (14) ___ für die Gesundheit haben. Sie erhöht Forschern (15) ___ das Risiko für Herz-Kreislauf-Erkrankungen und Depressionen. Einige Länder haben das Thema deshalb zur politischen (16) ___ gemacht. Großbritannien ernannte 2018 als erstes Land eine Ministerin, die für Einsamkeit (17) ___ war. Auch in Deutschland hat die Bundesregierung eine Strategie gegen Einsamkeit (18) ___.

Fachleute betonen, dass es keine einfachen Lösungen gibt. Hilfreich seien aber Orte, an denen Menschen (19) ___ miteinander ins Gespräch kommen. Dazu zählen Vereine, Nachbarschaftstreffs oder Bibliotheken, die (20) ___ als Treffpunkte genutzt werden.""",
  ["zeigen","Unterscheidung","Bedürfnissen","Folgen","zufolge","Aufgabe","zuständig","verabschiedet","ungezwungen","zunehmend","Unterschied","zufrieden","nachdem","gehört","einsam"],
  [("zeigen","«Studien zeigen, dass …»."),
   ("Unterscheidung","«die Unterscheidung zwischen …» (femenino, encaja con «die»)."),
   ("Bedürfnissen","«den Bedürfnissen entsprechen» (dativo plural)."),
   ("Folgen","«Folgen für etwas haben» = consecuencias."),
   ("zufolge","«Forschern zufolge» = según los investigadores (va detrás)."),
   ("Aufgabe","«zur politischen Aufgabe machen»."),
   ("zuständig","«für etwas zuständig sein» = encargada de."),
   ("verabschiedet","«eine Strategie verabschieden» = aprobar."),
   ("ungezwungen","«ungezwungen» = de manera informal, sin presión."),
   ("zunehmend","«zunehmend» = cada vez más.")])),
SB("B2",5,
 ("""Sehr geehrte Frau Albrecht,

hiermit beantrage ich (1) ___ 1. September eine Reduzierung meiner Arbeitszeit von 40 auf 30 Wochenstunden. Der Grund dafür ist, (2) ___ meine Mutter pflegebedürftig geworden ist. Ich möchte sie in der nächsten Zeit stärker (3) ___, als es bisher möglich war.

Meine Aufgaben in der Buchhaltung könnte ich auch in Teilzeit (4) ___ erledigen. (5) ___ wäre ich bereit, an zwei Tagen pro Woche von zu Hause aus zu arbeiten. Eine Kollegin aus meinem Team, (6) ___ ich bereits gesprochen habe, hat angeboten, einige meiner Termine zu übernehmen. Ich bin überzeugt, dass sich die neue Regelung (7) ___ Probleme umsetzen lässt.

Die Teilzeit möchte ich zunächst auf ein Jahr (8) ___. Gern bespreche ich die Einzelheiten mit Ihnen in einem persönlichen Gespräch. Bitte teilen Sie mir mit, (9) ___ Termin Ihnen passt.

Ich danke Ihnen im Voraus für Ihr (10) ___.

Mit freundlichen Grüßen
Mehmet Arslan""",
  [(["zum","seit","vor"],"«zum 1. September» = con efecto desde esa fecha."),
   (["dass","ob","wenn"],"«Der Grund ist, dass …»."),
   (["unterstützen","unterstützt","zu unterstützen"],"Infinitivo sin «zu» tras «möchte»."),
   (["problemlos","problemlose","problemlosen"],"Adverbio, sin terminación."),
   (["Zudem","Trotzdem","Dennoch"],"Añade otra oferta; no hay contraste."),
   (["mit der","mit dem","der"],"«mit jemandem sprechen» → «mit der» (die Kollegin)."),
   (["ohne","außer","statt"],"«ohne Probleme» = sin problemas."),
   (["befristen","befristet","befristete"],"Infinitivo tras «möchte»."),
   (["welcher","welchen","welchem"],"«der Termin» es sujeto de «passt»: nominativo."),
   (["Verständnis","Verständnisse","verständlich"],"«das Verständnis» = comprensión."),
  ]),
 ("Die Rückkehr des Wolfes",
  """Im 19. Jahrhundert wurde der Wolf in Deutschland (11) ___. Um das Jahr 2000 kehrten die ersten Tiere aus Polen (12) ___, und seitdem breiten sie sich immer weiter (13) ___. Heute leben vor allem in Brandenburg, Sachsen und Niedersachsen zahlreiche Rudel.

Für Naturschützer ist die Rückkehr des Wolfes ein großer (14) ___. Der Wolf steht in der EU unter (15) ___ und darf nur in Ausnahmefällen gejagt werden. Viele Landwirte sehen die Entwicklung dagegen (16) ___. Denn Wölfe reißen immer wieder Schafe und Ziegen, (17) ___ die Weiden nicht ausreichend gesichert sind.

Der Staat zahlt zwar (18) ___ für gerissene Tiere und fördert den Bau von Schutzzäunen. Doch viele Tierhalter halten diese Hilfen für (19) ___. Die Frage, wie Mensch und Wolf künftig (20) ___ leben können, wird deshalb weiterhin kontrovers diskutiert.""",
  ["ausgerottet","zurück","aus","Erfolg","Schutz","kritisch","sofern","Entschädigungen","unzureichend","nebeneinander","zurückgekehrt","Gefahr","obwohl","zufrieden","verloren"],
  [("ausgerottet","Pasiva: «wurde ausgerottet» = fue exterminado."),
   ("zurück","«zurückkehren» (verbo separable)."),
   ("aus","«sich ausbreiten» = extenderse."),
   ("Erfolg","«ein großer Erfolg» (masculino)."),
   ("Schutz","«unter Schutz stehen» = estar protegido."),
   ("kritisch","«etwas kritisch sehen»; «dagegen» marca el contraste."),
   ("sofern","«sofern» = siempre que, si."),
   ("Entschädigungen","«Entschädigungen zahlen» = indemnizaciones."),
   ("unzureichend","«für unzureichend halten»; «doch» marca la crítica."),
   ("nebeneinander","«nebeneinander leben» = convivir.")])),
SB("B2",6,
 ("""Sehr geehrte Damen und Herren,

ich habe in Kolumbien ein Studium der Architektur abgeschlossen und möchte nun in Deutschland einen Masterstudiengang (1) ___. Bevor ich mich bewerbe, würde ich gern wissen, (2) ___ mein Abschluss hier anerkannt wird.

Mein Studium (3) ___ insgesamt zehn Semester und schloss mit einer Abschlussarbeit ab. Auf der Website Ihrer Hochschule habe ich gelesen, dass ausländische Bewerber ihre Zeugnisse zunächst (4) ___ lassen müssen. Ist es notwendig, die Dokumente (5) ___ übersetzen zu lassen?

Außerdem interessiert mich, (6) ___ Sprachniveau für den Studiengang verlangt wird. Ich habe kürzlich die Prüfung telc Deutsch B2 bestanden und bereite mich zurzeit (7) ___ die C1-Prüfung vor. (8) ___ ich das Zertifikat erst im Juni erhalte, möchte ich fragen, ob ich es nachreichen kann.

Ich wäre Ihnen dankbar, (9) ___ Sie mir diese Fragen beantworten könnten. Vielen Dank im Voraus (10) ___ Ihre Mühe.

Mit freundlichen Grüßen
Andrés Gómez""",
  [(["aufnehmen","aufgenommen","aufzunehmen"],"Infinitivo sin «zu» tras «möchte»."),
   (["ob","dass","denn"],"Pregunta indirecta sí/no: «ob …»."),
   (["dauerte","dauert","gedauert"],"Pretérito, como «schloss … ab»."),
   (["prüfen","geprüft","zu prüfen"],"«etwas prüfen lassen»: infinitivo."),
   (["beglaubigt","beglaubigen","beglaubigte"],"«beglaubigt übersetzen lassen» = traducción jurada."),
   (["welches","welcher","welchem"],"«das Sprachniveau» (neutro, nominativo)."),
   (["auf","für","zu"],"«sich auf etwas vorbereiten»."),
   (["Da","Denn","Obwohl"],"Causa con verbo al final: «Da ich … erhalte»."),
   (["wenn","ob","dass"],"«dankbar sein, wenn …» + Konjunktiv II."),
   (["für","über","an"],"«Danke für …»."),
  ]),
 ("Lernen ein Leben lang",
  """Wer heute eine Ausbildung oder ein Studium abschließt, hat damit noch lange nicht für das ganze (11) ___ ausgelernt. Die Arbeitswelt verändert sich durch die Digitalisierung so schnell, dass Wissen immer schneller (12) ___. Experten (13) ___ deshalb, sich regelmäßig weiterzubilden.

Viele Unternehmen bieten ihren Mitarbeitern eigene Kurse an; (14) ___ werden Online-Angebote immer beliebter. Der (15) ___ liegt auf der Hand: Man kann lernen, wann und wo man will. Allerdings erfordert das Lernen am Bildschirm viel (16) ___.

In Deutschland haben Arbeitnehmer in den meisten Bundesländern einen (17) ___ auf Bildungsurlaub. Das bedeutet, dass sie sich für Weiterbildungen einige Tage im Jahr von der Arbeit (18) ___ lassen können. Trotzdem wird diese Möglichkeit nur (19) ___ genutzt. Viele Beschäftigte wissen gar nicht, dass sie (20) ___ berechtigt sind.""",
  ["Berufsleben","veraltet","empfehlen","zudem","Vorteil","Disziplin","Anspruch","freistellen","selten","dazu","Recht","Nachteil","häufig","dafür","gelernt"],
  [("Berufsleben","«das ganze Berufsleben» = toda la vida laboral."),
   ("veraltet","«Wissen veraltet» = se queda anticuado."),
   ("empfehlen","«Experten empfehlen, … zu …»."),
   ("zudem","«zudem» = además."),
   ("Vorteil","«der Vorteil»: lo que sigue es positivo."),
   ("Disziplin","«viel Disziplin erfordern»."),
   ("Anspruch","«einen Anspruch auf etwas haben» = derecho (masculino)."),
   ("freistellen","«sich freistellen lassen» = obtener permiso retribuido."),
   ("selten","«nur selten genutzt» = poco usada."),
   ("dazu","«zu etwas berechtigt sein» → «dazu berechtigt».")])),
]

SPRACH_B2 += [
SB("B2",7,
 ("""Sehr geehrte Damen und Herren,

unser Unternehmen feiert im kommenden Juni sein 25-jähriges Bestehen. (1) ___ diesem Anlass planen wir eine Feier für etwa 120 Gäste und sind auf der Suche nach geeigneten Räumlichkeiten. Ihr Hotel wurde uns von Geschäftspartnern empfohlen, (2) ___ dort im letzten Jahr eine Tagung veranstaltet haben.

Wir würden gern wissen, ob Ihr Festsaal am Samstag, dem 14. Juni, noch (3) ___ ist. Geplant sind ein Empfang am frühen Abend, ein Abendessen in Buffetform (4) ___ anschließend Musik und Tanz. Einige unserer Gäste reisen von weit her an und würden gern im Hotel (5) ___. Könnten Sie uns daher auch ein Angebot für etwa 30 Doppelzimmer machen, (6) ___ möglich zu einem Sonderpreis?

Darüber hinaus wäre es hilfreich zu erfahren, (7) ___ Ihr Haus barrierefrei ist, da zwei unserer Mitarbeiter auf einen Rollstuhl angewiesen sind.

Wir bitten Sie, uns ein unverbindliches Angebot (8) ___ 31. Januar zuzusenden. Gern würden wir die Räume vorher (9) ___.

Wir freuen uns auf Ihre Rückmeldung und verbleiben
(10) ___ freundlichen Grüßen
Claudia Neumann
Personalabteilung, Hartmann Logistik GmbH""",
  [(["Aus","Mit","Unter"],"Expresión fija: «aus diesem Anlass» = con este motivo."),
   (["die","denen","deren"],"Relativo sujeto plural: «Geschäftspartnern, die …»."),
   (["frei","freie","freien"],"Predicativo tras «sein»: sin terminación."),
   (["sowie","sondern","sowohl"],"«sowie» = así como, y además."),
   (["übernachten","übernachtet","zu übernachten"],"Infinitivo sin «zu» tras «würden»."),
   (["wenn","ob","als"],"«wenn möglich» = si es posible."),
   (["inwieweit","wodurch","wozu"],"«inwieweit» = hasta qué punto."),
   (["bis zum","seit dem","ab dem"],"Plazo: «bis zum 31. Januar»."),
   (["besichtigen","besichtigt","besichtigten"],"Infinitivo tras «würden»."),
   (["mit","in","bei"],"Despedida fija: «mit freundlichen Grüßen»."),
  ]),
 ("Lastenräder erobern die Städte",
  """In vielen deutschen Städten sieht man sie (11) ___ häufiger: Lastenräder, mit denen Eltern ihre Kinder transportieren oder Handwerker ihr Werkzeug zur Baustelle bringen. Die Fahrräder mit der großen (12) ___ sind teuer: Ein Modell mit Elektromotor kostet schnell mehrere tausend Euro. Viele Städte (13) ___ den Kauf deshalb mit Zuschüssen. Das Ziel ist, den Autoverkehr in den Innenstädten zu (14) ___.

Tatsächlich zeigen Untersuchungen, dass viele Autofahrten problemlos durch das Lastenrad (15) ___ werden könnten. Besonders für Lieferdienste ist das Rad eine (16) ___ zum Transporter. Es braucht keinen Parkplatz, kommt im (17) ___ oft schneller voran und verursacht keine Abgase.

Doch nicht alle sind begeistert. Fußgänger (18) ___ sich über Lastenräder, die auf Gehwegen abgestellt werden. Und Radfahrer kritisieren, dass die Radwege für die breiten Fahrzeuge oft zu (19) ___ seien. Fachleute fordern deshalb, die Infrastruktur an die neuen (20) ___ anzupassen.""",
  ["immer","Ladefläche","fördern","verringern","ersetzt","Alternative","Stadtverkehr","beschweren","schmal","Anforderungen","breit","ersetzen","Möglichkeit","sparen","selten"],
  [("immer","«immer häufiger» = cada vez más."),
   ("Ladefläche","«die Ladefläche» = zona de carga (femenino)."),
   ("fördern","«den Kauf fördern» = subvencionar."),
   ("verringern","«den Verkehr verringern» = reducir."),
   ("ersetzt","Pasiva: «ersetzt werden könnten»."),
   ("Alternative","«eine Alternative zu …»."),
   ("Stadtverkehr","«im Stadtverkehr vorankommen»."),
   ("beschweren","«sich über etwas beschweren»."),
   ("schmal","Los carriles son demasiado estrechos para vehículos anchos."),
   ("Anforderungen","«an die neuen Anforderungen anpassen» = exigencias.")])),
SB("B2",8,
 ("""Sehr geehrte Damen und Herren,

vor kurzem habe ich die Nebenkostenabrechnung für das Jahr 2025 erhalten. Beim Durchsehen sind mir einige Punkte aufgefallen, (1) ___ ich um eine Erklärung bitte.

Zum einen sind die Heizkosten (2) ___ Vorjahr um fast 40 Prozent gestiegen. Das ist für mich nicht nachvollziehbar, (3) ___ ich im letzten Winter deutlich weniger geheizt habe als zuvor. Zum anderen wird mir eine Gebühr für die Gartenpflege berechnet, (4) ___ der Garten nur von den Mietern im Erdgeschoss genutzt werden darf.

Ich bitte Sie daher, mir Einsicht in die (5) ___ Belege zu gewähren. (6) ___ sich herausstellen, dass die Abrechnung fehlerhaft ist, erwarte ich eine Korrektur. Bis zur Klärung werde ich die Nachzahlung (7) ___ Höhe von 412 Euro nur unter Vorbehalt leisten. Ich weise außerdem darauf (8) ___, dass ich nach dem Gesetz zwölf Monate Zeit für Einwände habe.

Einen Termin zur Einsichtnahme können wir gern telefonisch (9) ___. Ich bedanke mich im Voraus und sehe Ihrer Antwort (10) ___.

Mit freundlichen Grüßen
Robert Schulze""",
  [(["für die","denen","deren"],"«um eine Erklärung für etwas bitten» → «für die …»."),
   (["gegenüber dem","anstatt dem","während dem"],"«gegenüber dem Vorjahr» = respecto al año anterior."),
   (["zumal","sodass","damit"],"«zumal» = sobre todo porque."),
   (["obwohl","weil","nachdem"],"Concesión: cobran aunque no puede usar el jardín."),
   (["entsprechenden","entsprechende","entsprechender"],"Tras «die» en plural acusativo: «-en»."),
   (["Sollte","Würde","Wäre"],"Condicional sin «wenn»: «Sollte sich herausstellen …»."),
   (["in","mit","zur"],"Expresión fija: «in Höhe von»."),
   (["hin","an","zu"],"«auf etwas hinweisen» → «weise darauf hin»."),
   (["vereinbaren","vereinbart","vereinbarten"],"Infinitivo tras «können»."),
   (["entgegen","an","zu"],"«einer Sache entgegensehen» = esperar."),
  ]),
 ("Leere Läden, neue Ideen",
  """Seit Jahren verliert der Einzelhandel in den Innenstädten Kunden an den (11) ___. Die Corona-Pandemie hat diese Entwicklung noch (12) ___. Die Folge: In vielen Fußgängerzonen stehen Ladenlokale (13) ___. Besonders betroffen sind große Kaufhäuser, von denen in den letzten Jahren zahlreiche (14) ___ wurden.

Stadtplaner sind sich einig, dass die Innenstädte nicht mehr allein vom (15) ___ leben können. Sie müssen zu Orten werden, an denen man sich gern (16) ___. Dazu gehören mehr Grünflächen, Spielplätze und Sitzgelegenheiten, aber auch kulturelle (17) ___ wie Museen oder Bibliotheken.

In einigen Städten werden ehemalige Kaufhäuser bereits (18) ___ genutzt, zum Beispiel als Wohnungen, Büros oder Schulen. Auch das Wohnen in der Innenstadt soll wieder (19) ___ werden. Denn wo Menschen leben, entstehen fast (20) ___ Cafés, Restaurants und kleine Läden.""",
  ["Onlinehandel","beschleunigt","leer","geschlossen","Einkaufen","aufhält","Angebote","anderweitig","attraktiver","automatisch","verlangsamt","voll","geschlossene","teurer","langweilig"],
  [("Onlinehandel","«Kunden an den Onlinehandel verlieren»."),
   ("beschleunigt","«eine Entwicklung beschleunigen» = acelerar."),
   ("leer","«leer stehen» = estar vacío."),
   ("geschlossen","Pasiva: «geschlossen wurden»."),
   ("Einkaufen","«vom Einkaufen leben» (infinitivo sustantivado)."),
   ("aufhält","«sich gern aufhalten» = estar a gusto."),
   ("Angebote","«kulturelle Angebote» = oferta cultural."),
   ("anderweitig","«anderweitig genutzt» = con otro uso."),
   ("attraktiver","«attraktiver werden» = más atractivo."),
   ("automatisch","«fast automatisch» = casi solos.")])),
SB("B2",9,
 ("""Sehr geehrte Frau Dr. Weber,

mit (1) ___ Interesse habe ich auf Ihrer Website gelesen, dass das Stadtmuseum für den Sommer Praktikanten sucht.

Ich studiere im sechsten Semester Geschichte an der Universität Leipzig und interessiere mich besonders (2) ___ die Vermittlung historischer Themen an junge Menschen. Im vergangenen Jahr habe ich (3) ___ eines Seminars eine Ausstellung über die Industriegeschichte unserer Stadt mitgestaltet. Dabei habe ich gelernt, komplexe Inhalte so aufzubereiten, (4) ___ sie auch für Laien verständlich sind. Außerdem leite ich seit zwei Jahren ehrenamtlich Führungen für Schulklassen, (5) ___ mir große Freude bereitet.

Ein Praktikum in Ihrem Haus würde mir die Möglichkeit geben, meine Kenntnisse (6) ___ zu vertiefen. Ich könnte (7) ___ Anfang Juli bis Ende September bei Ihnen tätig sein. Da ich ein Stipendium erhalte, (8) ___ ich auf eine Vergütung nicht angewiesen.

Meine Bewerbungsunterlagen finden Sie im (9) ___. Über die Gelegenheit, mich Ihnen persönlich (10) ___, würde ich mich sehr freuen.

Mit freundlichen Grüßen
Lukas Hoffmann""",
  [(["großem","großen","großer"],"«das Interesse», dativo sin artículo: «mit großem»."),
   (["für","an","auf"],"«sich für etwas interessieren»."),
   (["während","wegen","statt"],"«während eines Seminars» = durante."),
   (["dass","ob","wenn"],"«so …, dass …» = de manera que."),
   (["was","das","die"],"«was» se refiere a toda la frase anterior."),
   (["praktisch","praktische","praktischen"],"Adverbio, sin terminación."),
   (["von","ab","seit"],"«von … bis …»."),
   (["bin","habe","werde"],"«auf etwas angewiesen sein»."),
   (["Anhang","Anhänge","Anhängen"],"«im Anhang» (singular)."),
   (["vorzustellen","vorstellen","vorgestellt"],"«die Gelegenheit, … zu + infinitivo»."),
  ]),
 ("Ohne Bienen geht es nicht",
  """Bienen sind für die Landwirtschaft (11) ___. Ein großer Teil unserer Nutzpflanzen ist darauf angewiesen, von Insekten (12) ___ zu werden. Doch seit Jahren nimmt die Zahl der Insekten in Deutschland (13) ___ ab. Besonders Wildbienen sind (14) ___: Etwa die Hälfte der über 500 Arten gilt als gefährdet.

Die Ursachen sind vielfältig. Experten nennen vor allem den (15) ___ von Pestiziden in der Landwirtschaft. Hinzu kommt, dass es immer weniger Blumenwiesen gibt, auf denen die Tiere (16) ___ finden. Auch der Klimawandel (17) ___ den Insekten zu schaffen.

In Bayern unterschrieben 2019 so viele Menschen wie nie zuvor ein Volksbegehren zum (18) ___. Aber auch jeder Einzelne kann etwas tun, (19) ___ er zum Beispiel auf dem Balkon heimische Blumen pflanzt. Ein kurz (20) ___ englischer Rasen bietet Insekten dagegen kaum Lebensraum.""",
  ["unverzichtbar","bestäubt","deutlich","bedroht","Einsatz","Nahrung","macht","Artenschutz","indem","gemähter","bedrohlich","Gefahr","damit","gemähten","schwer"],
  [("unverzichtbar","«unverzichtbar» = imprescindible."),
   ("bestäubt","Pasiva: «bestäubt zu werden» = ser polinizadas."),
   ("deutlich","«deutlich abnehmen» = disminuir claramente."),
   ("bedroht","«bedroht sein» = estar amenazado."),
   ("Einsatz","«der Einsatz von Pestiziden» = uso."),
   ("Nahrung","«Nahrung finden» = encontrar alimento."),
   ("macht","«jemandem zu schaffen machen» = afectar, dar problemas."),
   ("Artenschutz","«Volksbegehren zum Artenschutz» = protección de especies."),
   ("indem","«indem» = haciendo algo (modo)."),
   ("gemähter","«ein … Rasen» sin artículo determinado: «gemähter».")])),
SB("B2",10,
 ("""Sehr geehrte Damen und Herren,

seit dem 1. Oktober wohne ich in der Lindenstraße, (1) ___ vor kurzem eine Anwohnerparkzone eingerichtet worden ist. Ich möchte daher einen Bewohnerparkausweis (2) ___.

Auf Ihrer Internetseite habe ich gelesen, (3) ___ der Antrag auch online gestellt werden kann. Leider (4) ___ ich bei der Online-Antragstellung immer wieder eine Fehlermeldung. Deshalb sende ich Ihnen die erforderlichen Unterlagen auf diesem Weg. (5) ___ finden Sie eine Kopie meines Fahrzeugscheins sowie meine Meldebescheinigung.

Das Fahrzeug ist zwar auf meinen Vater (6) ___, wird aber ausschließlich von mir genutzt. Eine Erklärung meines Vaters, (7) ___ er mir das Auto dauerhaft überlässt, habe ich ebenfalls beigefügt. Bitte teilen Sie mir mit, ob diese Unterlagen (8) ___ sind.

Die Gebühr überweise ich, (9) ___ ich Ihren Bescheid erhalten habe.

Ich bedanke mich für Ihre Unterstützung und verbleibe
(10) ___ freundlichen Grüßen
Theresa Lang""",
  [(["in der","in die","der"],"Lugar (wo?): «in der … eingerichtet worden ist»."),
   (["beantragen","beantragt","zu beantragen"],"Infinitivo sin «zu» tras «möchte»."),
   (["dass","ob","wie"],"«gelesen, dass …»."),
   (["erhalte","erhalten","erhaltet"],"1.ª persona del presente: «ich erhalte»."),
   (["Anbei","Dabei","Daher"],"«Anbei» = adjunto."),
   (["zugelassen","zulassen","zugelassene"],"«auf jemanden zugelassen sein» = matriculado a nombre de."),
   (["dass","die","ob"],"«eine Erklärung, dass …» (contenido de la declaración)."),
   (["ausreichend","ausreichen","ausreichende"],"Predicativo tras «sein»: sin terminación."),
   (["sobald","bevor","seitdem"],"«sobald» = en cuanto reciba la notificación."),
   (["mit","in","bei"],"Despedida fija: «mit freundlichen Grüßen»."),
  ]),
 ("Freiwillig engagiert",
  """Fast 40 Prozent der Menschen in Deutschland engagieren sich (11) ___. Sie trainieren Kinder im Sportverein, helfen in der Flüchtlingshilfe oder (12) ___ sich um ältere Nachbarn. Ohne diese Freiwilligen würden viele Angebote gar nicht (13) ___.

Für viele Engagierte steht der Spaß im (14) ___. Sie wollen etwas (15) ___ tun und mit anderen Menschen zusammenkommen. Allerdings (16) ___ sich das Engagement in den letzten Jahren verändert. Immer weniger Menschen sind bereit, sich langfristig an einen Verein zu (17) ___. Stattdessen bevorzugen sie (18) ___ Projekte, bei denen sie flexibel mitmachen können.

Vereine haben deshalb oft (19) ___, Nachwuchs für Vorstandsposten zu finden. Experten raten ihnen, neue Formen der Beteiligung (20) ___, zum Beispiel über Online-Plattformen.""",
  ["ehrenamtlich","kümmern","existieren","Vordergrund","Sinnvolles","hat","binden","kurzfristige","Schwierigkeiten","anzubieten","langfristige","kümmert","anbieten","ist","verbinden"],
  [("ehrenamtlich","«sich ehrenamtlich engagieren» = como voluntario."),
   ("kümmern","«sich um jemanden kümmern» (ellos: «kümmern»)."),
   ("existieren","Infinitivo tras «würden»."),
   ("Vordergrund","«im Vordergrund stehen» = ser lo principal."),
   ("Sinnvolles","«etwas Sinnvolles tun» = algo con sentido."),
   ("hat","Perfecto de «sich verändern»: «hat sich verändert»."),
   ("binden","«sich an etwas binden» = comprometerse."),
   ("kurzfristige","«Stattdessen»: lo contrario de «langfristig»."),
   ("Schwierigkeiten","«Schwierigkeiten haben, … zu …»."),
   ("anzubieten","«raten, … zu + infinitivo».")])),
SB("B2",11,
 ("""Sehr geehrte Damen und Herren,

im März war ich (1) ___ einer Knieverletzung sechs Wochen lang in physiotherapeutischer Behandlung. Die Behandlung wurde mir von meinem Hausarzt (2) ___. Da die Praxis, (3) ___ mein Arzt mich überwiesen hatte, keine freien Termine mehr hatte, bin ich zu einer privaten Praxis gegangen. Die Kosten in Höhe von 480 Euro habe ich zunächst selbst (4) ___.

Ich bitte Sie nun, mir diese Kosten (5) ___ oder zumindest teilweise zu erstatten. Die Rechnung sowie die ärztliche Verordnung habe ich diesem Schreiben (6) ___. Mir ist bewusst, (7) ___ eine Erstattung bei privaten Praxen nicht selbstverständlich ist. Ich möchte jedoch darauf hinweisen, dass ich ohne die Behandlung (8) ___ länger arbeitsunfähig gewesen wäre.

(9) ___ eine Erstattung nicht möglich sein, bitte ich um eine kurze schriftliche Begründung. Vielen Dank im Voraus für die (10) ___ meines Antrags.

Mit freundlichen Grüßen
Sofia Rossi""",
  [(["aufgrund","anstatt","außerhalb"],"Causa + genitivo: «aufgrund einer Verletzung»."),
   (["verordnet","verordnen","verordnete"],"Pasiva: «wurde … verordnet» = recetado."),
   (["an die","bei der","über die"],"«jemanden an eine Praxis überweisen» = derivar."),
   (["übernommen","übernehmen","übernahm"],"Perfecto: «habe … übernommen»."),
   (["ganz","ganze","ganzen"],"Adverbio: «ganz oder teilweise»."),
   (["beigefügt","beifügen","beigefügte"],"Perfecto: «habe … beigefügt»."),
   (["dass","ob","wie"],"«Mir ist bewusst, dass …»."),
   (["deutlich","deutliche","deutlichen"],"Adverbio ante comparativo: «deutlich länger»."),
   (["Sollte","Würde","Hätte"],"Condicional sin «wenn»: «Sollte … nicht möglich sein»."),
   (["Prüfung","Prüfen","geprüft"],"«die Prüfung» (femenino) = revisión."),
  ]),
 ("Wohnen wird zum Luxus",
  """In deutschen Großstädten ist es für viele Menschen (11) ___ schwierig, eine bezahlbare Wohnung zu finden. Die Mieten sind in den letzten zehn Jahren stark (12) ___. Vor allem Familien mit geringem (13) ___, Studierende und Rentner sind betroffen.

Ein Grund für die (14) ___ ist, dass zu wenige neue Wohnungen gebaut werden. Die Bundesregierung hatte sich 2021 das (15) ___ gesetzt, jedes Jahr 400 000 neue Wohnungen zu bauen. Dieses wurde jedoch Jahr für Jahr deutlich (16) ___. Als Ursachen gelten hohe Baukosten, gestiegene Zinsen und lange (17) ___.

Um Mieter zu schützen, gibt es in vielen Städten die sogenannte Mietpreisbremse. Sie (18) ___, dass die Miete bei einer Neuvermietung höchstens zehn Prozent über der ortsüblichen Vergleichsmiete liegen darf. Kritiker bemängeln allerdings, dass es zahlreiche (19) ___ gibt, etwa für Neubauten. Zudem wird die Regel in der Praxis oft nicht (20) ___.""",
  ["äußerst","gestiegen","Einkommen","Knappheit","Ziel","verfehlt","Genehmigungsverfahren","besagt","Ausnahmen","eingehalten","gesunken","Überfluss","erreicht","Vorteile","gebaut"],
  [("äußerst","«äußerst schwierig» = sumamente."),
   ("gestiegen","«die Mieten sind gestiegen» = han subido."),
   ("Einkommen","«mit geringem Einkommen» = con ingresos bajos."),
   ("Knappheit","«die Knappheit» = escasez (femenino)."),
   ("Ziel","«sich das Ziel setzen» = fijarse el objetivo."),
   ("verfehlt","«ein Ziel verfehlen» = no alcanzarlo; «jedoch» marca el fracaso."),
   ("Genehmigungsverfahren","«lange Genehmigungsverfahren» = trámites de permisos."),
   ("besagt","«besagen, dass …» = establecer."),
   ("Ausnahmen","«Ausnahmen für Neubauten» = excepciones."),
   ("eingehalten","«eine Regel einhalten» = cumplir; pasiva.")])),
]

SPRACH_B2 += [
SB("B2",12,
 ("""Sehr geehrter Herr Bauer,

wie Sie wissen, habe ich mein Arbeitsverhältnis bei der Firma Seidel & Partner (1) ___ 30. Juni beendet. Bisher habe ich jedoch noch kein Arbeitszeugnis erhalten, (2) ___ ich Sie bereits Anfang Juli telefonisch darum gebeten hatte.

Da ich mich zurzeit um eine neue Stelle bewerbe, bin ich (3) ___ dringend angewiesen. Mehrere Unternehmen haben mich bereits aufgefordert, das Zeugnis (4) ___. Ich möchte Sie daher bitten, mir das Zeugnis (5) ___ bis zum 15. August zuzusenden.

(6) ___ der sechs Jahre, die ich in Ihrem Unternehmen tätig war, habe ich vielfältige Aufgaben übernommen. Ich bitte Sie, dabei auch die Projekte zu berücksichtigen, (7) ___ ich selbstständig geleitet habe. Außerdem wäre ich Ihnen dankbar, (8) ___ im Zeugnis auch meine Tätigkeit als Ausbilderin erwähnt würde.

Falls es Ihrerseits Fragen gibt, können Sie mich jederzeit (9) ___. Ich danke Ihnen für Ihre Bemühungen und hoffe (10) ___ eine baldige Erledigung.

Mit freundlichen Grüßen
Karin Vogel""",
  [(["zum","seit","vom"],"«zum 30. Juni beenden» = con efecto en esa fecha."),
   (["obwohl","weil","damit"],"Concesión: no lo ha recibido aunque lo pidió."),
   (["darauf","davon","dafür"],"«auf etwas angewiesen sein» = depender de."),
   (["nachzureichen","nachreichen","nachgereicht"],"«auffordern, … zu + infinitivo»."),
   (["spätestens","späteste","spätesten"],"Adverbio: «spätestens bis …» = a más tardar."),
   (["Im Laufe","Anstelle","Zwecks"],"«im Laufe + genitivo» = a lo largo de."),
   (["die","denen","deren"],"Relativo acusativo plural: «die Projekte, die ich geleitet habe»."),
   (["wenn","ob","als"],"«dankbar sein, wenn …» + Konjunktiv."),
   (["kontaktieren","kontaktiert","zu kontaktieren"],"Infinitivo sin «zu» tras «können»."),
   (["auf","an","für"],"«auf etwas hoffen»."),
  ]),
 ("Das Lieblingsgetränk der Deutschen",
  """Kaffee ist das (11) ___ Getränk in Deutschland: Im Durchschnitt trinken die Deutschen mehr Kaffee als Wasser oder Bier. Doch die (12) ___ des Kaffees ist für die Umwelt nicht unproblematisch. Für den Anbau werden in einigen Ländern Wälder (13) ___. Außerdem erhalten viele Kaffeebauern nur einen geringen (14) ___ des Preises, den wir im Supermarkt bezahlen.

Fair gehandelter Kaffee soll das (15) ___. Die Bauern bekommen dabei einen (16) ___ Mindestpreis, der auch bei sinkenden Weltmarktpreisen gilt. Der Marktanteil von fairem Kaffee ist in Deutschland zwar (17) ___, liegt aber immer noch bei nur wenigen Prozent.

Ein weiteres Problem ist der (18) ___: Kaffeekapseln aus Aluminium oder Plastik verursachen große Mengen an Abfall. Umweltschützer raten deshalb, Kaffee lieber (19) ___ zu kaufen und mit der Filtermaschine zuzubereiten. Auch der Klimawandel (20) ___ den Kaffeeanbau: Steigende Temperaturen machen es in vielen Regionen schwieriger, hochwertige Bohnen anzubauen.""",
  ["beliebteste","Produktion","gerodet","Anteil","ändern","garantierten","gestiegen","Müll","lose","bedroht","beliebt","verpackt","gesunken","Verlust","gefördert"],
  [("beliebteste","Superlativo tras «das»: «das beliebteste»."),
   ("Produktion","«die Produktion» (femenino) = producción."),
   ("gerodet","Pasiva: «Wälder werden gerodet» = se talan."),
   ("Anteil","«einen geringen Anteil des Preises» = parte (masculino)."),
   ("ändern","«soll das ändern» = cambiarlo."),
   ("garantierten","«einen garantierten Mindestpreis» (acusativo masculino)."),
   ("gestiegen","«zwar gestiegen, aber …» = ha subido, pero sigue siendo bajo."),
   ("Müll","«der Müll» = basura; luego habla de residuos."),
   ("lose","«lose kaufen» = a granel, sin cápsulas."),
   ("bedroht","«bedrohen» = amenazar.")])),
SB("B2",13,
 ("""Sehr geehrte Damen und Herren,

ich habe erfahren, dass Ihre Volkshochschule für das kommende Semester Kursleiter (1) ___ Bereich Sprachen sucht. Ich bin italienische Muttersprachlerin und unterrichte seit acht Jahren Italienisch, (2) ___ an einer privaten Sprachschule als auch in Firmenkursen.

Meine Kurse richten sich (3) ___ Erwachsene aller Niveaustufen. Dabei lege ich großen Wert (4) ___, dass die Teilnehmenden von Anfang an viel sprechen. (5) ___ meiner Erfahrung lernen Erwachsene am besten, wenn der Unterricht abwechslungsreich ist.

Ich könnte mir vorstellen, einen Abendkurs für Anfänger (6) ___ einen Konversationskurs für Fortgeschrittene anzubieten. Zeitlich bin ich (7) ___ flexibel, da ich freiberuflich arbeite. Lediglich am Mittwochabend bin ich (8) ___ eines anderen Kurses nicht verfügbar.

Ich würde mich freuen, (9) ___ Sie mir mitteilen könnten, welche Unterlagen Sie benötigen. Gern stelle ich mich Ihnen auch persönlich vor und bringe Beispiele für Unterrichtsmaterialien (10) ___, die ich selbst entwickelt habe.

Mit freundlichen Grüßen
Giulia Moretti""",
  [(["im","am","zum"],"Expresión fija: «im Bereich»."),
   (["sowohl","weder","entweder"],"«sowohl … als auch …» = tanto … como."),
   (["an","auf","nach"],"«sich an jemanden richten» = dirigirse a."),
   (["darauf","daran","dafür"],"«Wert auf etwas legen» = dar importancia."),
   (["Nach","Bei","Zu"],"«nach meiner Erfahrung» = según mi experiencia."),
   (["oder","sondern","weder"],"Alternativa: uno u otro curso."),
   (["weitgehend","weitgehende","weitgehenden"],"Adverbio, sin terminación."),
   (["wegen","trotz","statt"],"Causa: no puede por otro curso."),
   (["wenn","dass","ob"],"«sich freuen, wenn …» + Konjunktiv II."),
   (["mit","an","vor"],"«etwas mitbringen» (separable)."),
  ]),
 ("Die Macht der Gewohnheit",
  """Ein großer Teil unseres Verhaltens läuft (11) ___ ab. Ob wir morgens Zähne putzen, Kaffee kochen oder den Weg zur Arbeit nehmen – wir denken kaum darüber (12) ___. Gewohnheiten (13) ___ uns, weil das Gehirn so Energie sparen kann.

Doch nicht alle Gewohnheiten sind (14) ___. Wer jeden Abend vor dem Fernseher Chips isst oder ständig aufs Handy schaut, möchte das oft (15) ___. Psychologen erklären, dass Gewohnheiten aus drei (16) ___ bestehen: einem Auslöser, einer Handlung und einer Belohnung. Um eine schlechte Gewohnheit loszuwerden, sollte man zuerst den Auslöser (17) ___ und dann die Handlung durch eine andere ersetzen. Wer zum Beispiel aus Langeweile isst, könnte stattdessen einen kurzen Spaziergang (18) ___.

Wichtig ist (19) ___ Geduld: Neue Gewohnheiten brauchen Wochen, manchmal sogar Monate, bis sie sich festigen. Wer einen Rückfall erlebt, sollte deshalb nicht gleich (20) ___.""",
  ["automatisch","nach","entlasten","nützlich","ändern","Elementen","erkennen","machen","dabei","aufgeben","nachdenken","belasten","Schritte","anfangen","entlastet"],
  [("automatisch","«automatisch ablaufen» = funcionar en automático."),
   ("nach","«über etwas nachdenken» → «denken darüber nach»."),
   ("entlasten","«entlasten» = aliviar (ahorra energía)."),
   ("nützlich","«nicht alle … sind nützlich»: luego vienen ejemplos de malos hábitos."),
   ("ändern","«etwas ändern wollen»."),
   ("Elementen","«aus drei Elementen bestehen» (dativo plural)."),
   ("erkennen","«den Auslöser erkennen» = identificar."),
   ("machen","«einen Spaziergang machen»."),
   ("dabei","«dabei» = en ello, en el proceso."),
   ("aufgeben","«nicht gleich aufgeben» = no rendirse.")])),
SB("B2",14,
 ("""Sehr geehrte Damen und Herren,

am 2. Mai bin ich mit Ihrer Fluggesellschaft von Frankfurt nach Lissabon geflogen. Leider ist mein Koffer (1) ___ meiner Ankunft nicht auf dem Gepäckband erschienen. Ich habe den Verlust sofort am Schalter (2) ___. Man versicherte mir, (3) ___ der Koffer innerhalb von 24 Stunden in mein Hotel gebracht würde.

Tatsächlich erhielt ich ihn jedoch erst vier Tage später, (4) ___ ich mehrfach bei Ihrer Hotline angerufen hatte. Da sich in dem Koffer meine gesamte Kleidung befand, war ich gezwungen, mir das (5) ___ zu kaufen. Die Kosten (6) ___ sich auf insgesamt 340 Euro. Die Quittungen lege ich (7) ___ Kopie bei.

Außerdem war der Koffer bei der Rückgabe (8) ___ beschädigt: Ein Rad war abgebrochen. Ich bitte Sie, mir die entstandenen Kosten zu erstatten und mich für den Schaden am Koffer (9) ___ zu entschädigen.

Meine Bankverbindung (10) ___ Sie bitte dem beigefügten Formular.

Mit freundlichen Grüßen
Paulo Teixeira""",
  [(["bei","nach","zu"],"«bei meiner Ankunft» = a mi llegada."),
   (["gemeldet","melden","meldete"],"Perfecto: «habe … gemeldet»."),
   (["dass","ob","wie"],"«versichern, dass …»."),
   (["nachdem","bevor","seitdem"],"Anterioridad: lo recibió después de llamar varias veces."),
   (["Nötigste","Nötigsten","nötig"],"«das Nötigste» = lo imprescindible (neutro singular)."),
   (["belaufen","betragen","kosten"],"«sich auf … belaufen» = ascender a."),
   (["in","zur","auf"],"Expresión fija: «in Kopie»."),
   (["erheblich","erhebliche","erheblichen"],"Adverbio ante participio: sin terminación."),
   (["angemessen","angemessene","angemessenen"],"Adverbio: «angemessen entschädigen»."),
   (["entnehmen","nehmen","übernehmen"],"«etwas einer Sache entnehmen» = tomar de, ver en."),
  ]),
 ("Bewegung im Alltag",
  """Die Weltgesundheitsorganisation empfiehlt Erwachsenen, sich pro Woche mindestens 150 Minuten (11) ___ zu bewegen. Doch viele Menschen in Deutschland (12) ___ dieses Ziel nicht. Sie sitzen im Büro, im Auto und abends auf dem Sofa. Bewegungsmangel gilt als einer der wichtigsten (13) ___ für Krankheiten wie Diabetes oder Herzinfarkt.

Dabei muss man nicht gleich einen Marathon laufen, um etwas für seine Gesundheit zu tun. Schon (14) ___ Veränderungen im Alltag können viel bewirken. Wer die Treppe (15) ___ des Aufzugs nimmt oder mit dem Fahrrad zur Arbeit fährt, tut seinem Körper etwas Gutes. Auch ein (16) ___ Spaziergang in der Mittagspause hilft.

Studien zeigen außerdem, dass Bewegung nicht nur den Körper, (17) ___ auch die Psyche stärkt. Wer sich regelmäßig bewegt, schläft besser und fühlt sich weniger (18) ___. Viele Krankenkassen (19) ___ ihre Versicherten deshalb mit Bonusprogrammen, wenn sie regelmäßig Sport treiben. Entscheidend ist aber, eine Sportart zu finden, die einem (20) ___ macht – sonst gibt man schnell wieder auf.""",
  ["moderat","erreichen","Risikofaktoren","kleine","statt","kurzer","sondern","gestresst","belohnen","Spaß","große","kurzen","aber","bestrafen","Sport"],
  [("moderat","«moderat bewegen» = con intensidad moderada."),
   ("erreichen","«ein Ziel erreichen»."),
   ("Risikofaktoren","«einer der wichtigsten Risikofaktoren» (genitivo plural)."),
   ("kleine","«schon kleine Veränderungen» = incluso pequeños cambios."),
   ("statt","«statt des Aufzugs» = en lugar de."),
   ("kurzer","«ein kurzer Spaziergang» (nominativo masculino)."),
   ("sondern","«nicht nur …, sondern auch …»."),
   ("gestresst","«sich gestresst fühlen»."),
   ("belohnen","«belohnen» = premiar (con bonificaciones)."),
   ("Spaß","«Spaß machen» = divertir.")])),
SB("B2",15,
 ("""Sehr geehrte Frau Schmitt,

am 31. August bin ich aus der Wohnung in der Goethestraße 8 (1) ___. Bei der Wohnungsübergabe haben wir gemeinsam festgestellt, dass sich die Wohnung in einem (2) ___ Zustand befindet. Dies wurde auch im Übergabeprotokoll (3) ___.

Seitdem sind nun mehr als drei Monate vergangen, (4) ___ ich meine Kaution in Höhe von 1 500 Euro zurückerhalten habe. Ich möchte Sie daher bitten, mir den Betrag (5) ___ Zinsen auf mein Konto zu überweisen.

Mir ist bekannt, dass Vermieter einen Teil der Kaution zurückbehalten dürfen, (6) ___ die Nebenkostenabrechnung noch aussteht. In diesem Fall bitte ich Sie, mir (7) ___ den restlichen Betrag zu überweisen. Meine neue Adresse sowie meine Bankverbindung finden Sie (8) ___.

Ich gehe davon (9) ___, dass sich die Angelegenheit schnell klären lässt, und danke Ihnen für die angenehme Zeit, (10) ___ ich in Ihrer Wohnung verbringen durfte.

Mit freundlichen Grüßen
Daniel Weiß

Neue Anschrift: Bergstraße 21, 69120 Heidelberg
IBAN: DE12 3456 7890 1234 5678 90""",
  [(["ausgezogen","ausziehen","auszog"],"Perfecto con «sein»: «bin … ausgezogen»."),
   (["einwandfreien","einwandfreie","einwandfreiem"],"«in einem …en Zustand» (dativo masculino con artículo)."),
   (["festgehalten","festhalten","festhielt"],"Pasiva: «wurde … festgehalten» = se hizo constar."),
   (["ohne dass","damit","sodass"],"«ohne dass» = sin que."),
   (["einschließlich","außerhalb","anstatt"],"«einschließlich» = incluidos."),
   (["solange","sobald","bevor"],"«solange … aussteht» = mientras esté pendiente."),
   (["zumindest","höchstens","kaum"],"«zumindest» = al menos."),
   (["unten","oben","hinten"],"Los datos están abajo, tras la firma."),
   (["aus","an","hin"],"«von etwas ausgehen» = dar por hecho."),
   (["die","der","in der"],"Relativo acusativo: «die Zeit, die ich verbracht habe»."),
  ]),
 ("Bar oder mit Karte?",
  """Lange Zeit galt Deutschland als Land der (11) ___. Noch vor zehn Jahren wurde die große (12) ___ der Einkäufe im Supermarkt mit Scheinen und Münzen bezahlt. Seit der Corona-Pandemie hat sich das (13) ___ jedoch deutlich verändert. Heute zahlen viele Menschen auch kleine (14) ___ mit Karte oder Smartphone. Laut der Bundesbank wird inzwischen nur noch etwa die Hälfte der Einkäufe (15) ___ bezahlt.

Befürworter des Bargelds (16) ___ vor allem den Datenschutz: Wer bar bezahlt, hinterlässt keine (17) ___. Außerdem behalten viele Menschen beim Bargeld einen besseren (18) ___ über ihre Ausgaben.

In Ländern wie Schweden ist das Bargeld dagegen im Alltag schon fast (19) ___. Ob es auch in Deutschland eines Tages ganz abgeschafft wird, ist allerdings (20) ___.""",
  ["Barzahler","Mehrheit","Zahlungsverhalten","Beträge","bar","betonen","Spuren","Überblick","verschwunden","fraglich","Minderheit","Betrag","Übersicht","erschienen","geschätzt"],
  [("Barzahler","«Land der Barzahler» = de quienes pagan en efectivo."),
   ("Mehrheit","«die große Mehrheit» = la gran mayoría."),
   ("Zahlungsverhalten","«das Zahlungsverhalten» = hábitos de pago."),
   ("Beträge","«kleine Beträge» (plural) = importes."),
   ("bar","«bar bezahlen» = en efectivo."),
   ("betonen","«betonen» = subrayar."),
   ("Spuren","«keine Spuren hinterlassen» = no dejar rastro."),
   ("Überblick","«einen Überblick über etwas behalten» (masculino)."),
   ("verschwunden","«fast verschwunden» = casi desaparecido."),
   ("fraglich","«fraglich» = dudoso.")])),
SB("B2",16,
 ("""Sehr geehrte Frau Hahn,

hiermit beantrage ich, meine Tochter Mia, (1) ___ die Klasse 7b besucht, vom 18. bis 22. März vom Unterricht zu befreien. Der Anlass ist die Hochzeit meines Bruders, (2) ___ in Istanbul stattfindet. Da die ganze Familie (3) ___ sein wird, ist es uns sehr wichtig, dass auch Mia dabei sein kann.

Mir ist bewusst, (4) ___ eine Befreiung vom Unterricht nur in Ausnahmefällen möglich ist. Leider war es nicht möglich, die Feier in die Ferien zu (5) ___. Mia ist eine gute Schülerin und wird den verpassten Stoff selbstständig (6) ___. Ich habe bereits mit ihrer Klassenlehrerin, Frau Keller, gesprochen, (7) ___ keine Einwände hat. In der betreffenden Woche finden (8) ___ Frau Keller keine Klassenarbeiten statt.

Ich wäre Ihnen sehr dankbar, wenn Sie meinem Antrag (9) ___ würden. Für Rückfragen erreichen Sie mich (10) ___ unter 0176 5544332.

Mit freundlichen Grüßen
Ayşe Yılmaz""",
  [(["die","der","welcher"],"Relativo sujeto femenino (Mia): «die …»."),
   (["die","der","das"],"Relativo de «die Hochzeit»."),
   (["anwesend","anwesende","anwesenden"],"Predicativo tras «sein»: sin terminación."),
   (["dass","ob","als"],"«Mir ist bewusst, dass …»."),
   (["verlegen","verlegt","verlegte"],"«zu + infinitivo»: «zu verlegen» = trasladar."),
   (["nachholen","nachgeholt","nachholt"],"Futuro: «wird … nachholen»."),
   (["die","der","deren"],"Relativo sujeto femenino: «Frau Keller, die …»."),
   (["laut","statt","trotz"],"«laut + persona» = según."),
   (["zustimmen","zustimmten","zugestimmt"],"Infinitivo tras «würden»: «zustimmen würden»."),
   (["tagsüber","damals","bisher"],"«tagsüber» = durante el día."),
  ]),
 ("Künstliche Intelligenz im Alltag",
  """Künstliche Intelligenz ist längst Teil unseres (11) ___ geworden. Sie (12) ___ uns Filme vor, übersetzt Texte und beantwortet Fragen. Besonders Sprachmodelle, die auf Anfrage ganze Texte (13) ___, haben in den letzten Jahren großes Aufsehen erregt. Viele Menschen nutzen sie bereits im Beruf, zum Beispiel um E-Mails zu formulieren oder Informationen (14) ___.

Die Technologie bietet große (15) ___, birgt aber auch Risiken. So können die Programme Fehler machen und falsche Informationen (16) ___ überzeugend darstellen. Experten raten deshalb, die Ergebnisse immer (17) ___ zu prüfen. Auch der Datenschutz ist ein wichtiges (18) ___.

Die EU hat 2024 ein Gesetz verabschiedet, das den Einsatz von KI (19) ___ soll. Ob es gelingt, die Vorteile zu nutzen und die Gefahren zu begrenzen, wird sich in den nächsten Jahren (20) ___.""",
  ["Alltags","schlägt","verfassen","zusammenzufassen","Chancen","äußerst","kritisch","Thema","regeln","zeigen","schlagen","zusammenfassen","Frage","erfinden","zeigt"],
  [("Alltags","«Teil unseres Alltags» (genitivo)."),
   ("schlägt","«vorschlagen» (separable), 3.ª persona: «schlägt … vor»."),
   ("verfassen","«Texte verfassen» = redactar."),
   ("zusammenzufassen","«um … zu + infinitivo»."),
   ("Chancen","«große Chancen bieten» = oportunidades."),
   ("äußerst","«äußerst überzeugend» = muy convincente."),
   ("kritisch","«kritisch prüfen» = revisar con espíritu crítico."),
   ("Thema","«ein wichtiges Thema» (neutro)."),
   ("regeln","«den Einsatz regeln» = regular."),
   ("zeigen","«sich zeigen» = verse; infinitivo tras «wird».")])),
]

SPRACH_B2 += [
SB("B2",17,
 ("""Sehr geehrte Damen und Herren,

ich wende mich an Sie (1) ___ der Baustelle in der Kastanienallee, die sich direkt gegenüber meiner Wohnung befindet. Seit etwa drei Wochen wird dort auch nachts gearbeitet, (2) ___ an Schlaf kaum zu denken ist. Die Bauarbeiten beginnen oft schon um fünf Uhr morgens und dauern (3) ___ spät in den Abend.

Ich habe mich bereits zweimal (4) ___ Bauleiter beschwert, jedoch ohne Erfolg. Er erklärte mir, die Arbeiten müssten aus Zeitgründen auch nachts (5) ___ werden. Meines Wissens ist nächtlicher Baulärm jedoch nur in Ausnahmefällen (6) ___.

Ich bitte Sie daher zu prüfen, (7) ___ für die Nachtarbeiten eine Genehmigung vorliegt. Sollte (8) ___ nicht der Fall sein, bitte ich Sie, die nötigen Schritte einzuleiten. Ich arbeite als Krankenpfleger im Schichtdienst und bin deshalb besonders (9) ___ ausreichenden Schlaf angewiesen.

Für ein Gespräch stehe ich Ihnen gern (10) ___ Verfügung.

Mit freundlichen Grüßen
Felix Hartmann""",
  [(["bezüglich","infolge","zwecks"],"«bezüglich + genitivo» = en relación con."),
   (["sodass","damit","obwohl"],"Consecuencia: «sodass an Schlaf kaum zu denken ist»."),
   (["bis","seit","ab"],"«bis spät in den Abend» = hasta tarde."),
   (["beim","zum","am"],"«sich bei jemandem beschweren»."),
   (["durchgeführt","durchführen","durchführte"],"Pasiva con modal: «müssten … durchgeführt werden»."),
   (["zulässig","zulässige","zulässigen"],"Predicativo tras «sein»: sin terminación."),
   (["ob","dass","wie"],"«prüfen, ob …» = comprobar si."),
   (["dies","diese","dieser"],"«dies» = esto (lo anterior)."),
   (["auf","an","von"],"«auf etwas angewiesen sein»."),
   (["zur","in","zu"],"Expresión fija: «zur Verfügung stehen»."),
  ]),
 ("Die Rückkehr der Nachtzüge",
  """Lange Zeit galten Nachtzüge in Europa als (11) ___. Viele Verbindungen wurden (12) ___, weil sie sich nicht lohnten. Doch in den letzten Jahren erleben sie ein (13) ___. Vor allem die österreichische Bahn hat ihr Angebot deutlich (14) ___ und verbindet heute zahlreiche europäische Städte.

Für viele Reisende ist der Nachtzug eine (15) ___ Alternative zum Flugzeug. Man spart sich eine Hotelübernachtung und kommt (16) ___ im Stadtzentrum an. Allerdings sind die Tickets oft (17) ___ als ein Billigflug. Außerdem kommt es (18) ___ zu Verspätungen, und die Züge sind schnell ausgebucht.

Ein Problem ist auch, dass die Bahnunternehmen für die Nutzung der Schienen (19) ___ zahlen müssen, die je nach Land sehr unterschiedlich sind. Umweltverbände fordern deshalb, Nachtzüge stärker staatlich zu (20) ___.""",
  ["Auslaufmodell","eingestellt","Comeback","ausgebaut","klimafreundliche","ausgeruht","teurer","häufig","Gebühren","unterstützen","teuer","eröffnet","unterstützt","klimaschädliche","gestern"],
  [("Auslaufmodell","«als Auslaufmodell gelten» = algo condenado a desaparecer."),
   ("eingestellt","«eine Verbindung einstellen» = suprimir."),
   ("Comeback","«ein Comeback erleben» = resurgir."),
   ("ausgebaut","«das Angebot ausbauen» = ampliar."),
   ("klimafreundliche","«eine klimafreundliche Alternative»."),
   ("ausgeruht","«ausgeruht ankommen» = llegar descansado."),
   ("teurer","Comparativo con «als»."),
   ("häufig","«häufig zu Verspätungen kommen»; «Außerdem» añade otro inconveniente."),
   ("Gebühren","«Gebühren zahlen» (plural, «die … sind»)."),
   ("unterstützen","«zu + infinitivo»: «zu unterstützen».")])),
SB("B2",18,
 ("""Sehr geehrte Damen und Herren,

hiermit kündige ich mein Abonnement der Zeitschrift „Natur & Reisen“ (1) ___ nächstmöglichen Termin. Meine Kundennummer lautet 558201.

Ich habe die Zeitschrift (2) ___ fünf Jahren abonniert und war lange Zeit sehr zufrieden. In den letzten Monaten hat sich die Qualität der Artikel jedoch (3) ___ verschlechtert. Viele Beiträge wirken (4) ___, als wären sie nur geschrieben worden, um Werbung für Reiseanbieter zu machen.

Außerdem wurden mir im Oktober zwei Ausgaben in Rechnung gestellt, (5) ___ ich nie erhalten habe. Ich bitte Sie, mir den dafür abgebuchten Betrag (6) ___. Bitte bestätigen Sie mir die Kündigung sowie das Datum, (7) ___ das Abonnement endet, schriftlich. Ich weise darauf hin, dass ich einer Verlängerung des Vertrags (8) ___ widerspreche. Ich bitte außerdem darum, meine Daten nicht für Werbezwecke (9) ___.

Vielen Dank für Ihre (10) ___ Bearbeitung.

Mit freundlichen Grüßen
Helga Brenner""",
  [(["zum","am","im"],"«zum nächstmöglichen Termin» = en la primera fecha posible."),
   (["vor","nach","um"],"«vor fünf Jahren» = hace cinco años."),
   (["merklich","merkliche","merklichen"],"Adverbio, sin terminación."),
   (["so","wie","da"],"«so wirken, als …» = dar la impresión de que."),
   (["die","denen","deren"],"Relativo acusativo plural: «Ausgaben, die ich … erhalten habe»."),
   (["zurückzuerstatten","zurückerstatten","zurückerstattet"],"«bitten, … zu + infinitivo»."),
   (["an dem","mit dem","für das"],"Fecha: «das Datum, an dem …»."),
   (["ausdrücklich","ausdrückliche","ausdrücklichen"],"Adverbio, sin terminación."),
   (["zu verwenden","verwenden","verwendet"],"«darum bitten, … zu + infinitivo»."),
   (["zügige","zügigen","zügig"],"«Ihre zügige Bearbeitung» (acusativo femenino)."),
  ]),
 ("Mal abschalten",
  """Für viele Menschen ist das Smartphone zum ständigen (11) ___ geworden. Sie haben das Gefühl, jederzeit (12) ___ sein zu müssen. Nicht wenige empfinden das als (13) ___.

Unter dem Begriff „Digital Detox“ versuchen deshalb immer mehr Menschen, bewusst (14) ___ von digitalen Geräten einzulegen. Manche verzichten am Wochenende (15) ___ auf ihr Handy, andere schalten abends alle Geräte aus. Es gibt sogar Hotels, die damit (16) ___, dass es dort kein WLAN gibt.

Ob solche Auszeiten tatsächlich (17) ___, ist unter Wissenschaftlern umstritten. Einige Studien zeigen, dass sich die Teilnehmenden danach (18) ___ und zufriedener fühlen. Andere Forscher (19) ___ jedoch, dass der Effekt meist nur kurz anhält. Sinnvoller sei es, dauerhaft einen (20) ___ Umgang mit dem Smartphone zu lernen.""",
  ["Begleiter","erreichbar","Belastung","Pausen","vollständig","werben","wirken","entspannter","argumentieren","bewussten","erreicht","belastet","pausieren","bewusst","Wirkung"],
  [("Begleiter","«zum ständigen Begleiter werden» = compañero."),
   ("erreichbar","«erreichbar sein» = localizable."),
   ("Belastung","«etwas als Belastung empfinden» = una carga."),
   ("Pausen","«Pausen einlegen» = hacer pausas."),
   ("vollständig","«vollständig verzichten» = por completo."),
   ("werben","«mit etwas werben» = anunciarse con."),
   ("wirken","«wirken» = surtir efecto."),
   ("entspannter","«sich entspannter fühlen» = más relajado."),
   ("argumentieren","«argumentieren, dass …»."),
   ("bewussten","«einen bewussten Umgang» (acusativo masculino).")])),
SB("B2",19,
 ("""Sehr geehrter Herr Fuchs,

am 12. und 13. Mai hat Ihre Firma in meinem Badezimmer neue Fliesen (1) ___. Leider muss ich Ihnen mitteilen, dass ich mit dem Ergebnis nicht zufrieden bin. Bereits wenige Tage (2) ___ Abschluss der Arbeiten haben sich mehrere Fliesen gelöst. Außerdem sind die Fugen an einigen Stellen (3) ___, sodass Wasser eindringen kann. Ich habe die Mängel fotografiert und (4) ___ die Bilder diesem Schreiben bei.

(5) ___ unseres Vertrags gewähren Sie eine Garantie von zwei Jahren auf alle Arbeiten. Ich fordere Sie daher auf, die Mängel (6) ___ zum 15. Juni zu beseitigen. Bitte setzen Sie sich mit mir in Verbindung, um einen Termin (7) ___. Ich bin werktags ab 16 Uhr zu Hause, sodass die Arbeiten auch (8) ___ durchgeführt werden könnten.

Sollten die Mängel bis zu diesem Datum nicht behoben sein, (9) ___ ich einen anderen Handwerker beauftragen und Ihnen die Kosten in Rechnung stellen. Ich gehe jedoch davon aus, dass wir die Angelegenheit (10) ___ klären können.

Mit freundlichen Grüßen
Monika Ziegler""",
  [(["verlegt","verlegen","verlegte"],"Perfecto: «hat … verlegt» = colocar (azulejos)."),
   (["nach","vor","seit"],"«wenige Tage nach Abschluss» = pocos días después."),
   (["undicht","undichte","undichten"],"Predicativo tras «sein»: sin terminación."),
   (["füge","fügen","gefügt"],"«beifügen», 1.ª persona: «füge … bei»."),
   (["Laut","Trotz","Statt"],"«laut + genitivo/dativo» = según."),
   (["bis","seit","ab"],"Plazo: «bis zum 15. Juni»."),
   (["zu vereinbaren","vereinbaren","vereinbart"],"«um … zu + infinitivo»."),
   (["nachmittags","vormittags","morgens"],"Está en casa desde las 16 h: por la tarde."),
   (["werde","wurde","worden"],"Futuro como consecuencia: «werde … beauftragen»."),
   (["einvernehmlich","einvernehmliche","einvernehmlichen"],"Adverbio: «de mutuo acuerdo»."),
  ]),
 ("Jeden Tag unterwegs",
  """Rund 20 Millionen Beschäftigte in Deutschland arbeiten nicht in der Gemeinde, in der sie wohnen. Sie (11) ___ täglich zwischen Wohnort und Arbeitsplatz. Die durchschnittliche (12) ___ des Arbeitswegs ist in den letzten Jahren gestiegen. Ein Grund dafür sind die hohen Mieten in den Städten, (13) ___ viele Menschen aufs Land ziehen.

Das Pendeln kostet nicht nur Zeit und Geld, es (14) ___ auch die Gesundheit. Studien zeigen, dass Menschen mit langem Arbeitsweg häufiger unter Stress und Rückenschmerzen (15) ___. Wer mit dem Auto fährt, steht oft im Stau; (16) ___ mit der Bahn fährt, muss mit Verspätungen rechnen.

Das Homeoffice hat die Situation für viele Pendler (17) ___ verbessert. Wer nur noch zwei- oder dreimal pro Woche ins Büro fährt, nimmt (18) ___ auch einen längeren Weg in Kauf. Steuerlich können Pendler ihre Fahrtkosten mit der sogenannten Pendlerpauschale (19) ___. Die Höhe richtet sich (20) ___ der Entfernung zwischen Wohnung und Arbeitsstätte.""",
  ["pendeln","Länge","weshalb","belastet","leiden","wer","spürbar","eher","absetzen","nach","pendelt","Breite","warum","entlasten","leidet"],
  [("pendeln","«pendeln» = desplazarse a diario (ellos: «pendeln»)."),
   ("Länge","«die Länge des Arbeitswegs» = longitud."),
   ("weshalb","«weshalb» = por lo cual."),
   ("belastet","«belasten» = perjudicar (3.ª persona)."),
   ("leiden","«unter etwas leiden» (plural)."),
   ("wer","«Wer …, muss …» = quien."),
   ("spürbar","«spürbar verbessern» = notablemente."),
   ("eher","«eher in Kauf nehmen» = más fácilmente."),
   ("absetzen","«von der Steuer absetzen» = desgravar."),
   ("nach","«sich nach etwas richten» = depender de.")])),
SB("B2",20,
 ("""Sehr geehrter Herr Professor Lindner,

ich wende mich mit (1) ___ Bitte an Sie. Wie Sie wissen, schreibe ich (2) ___ Ihrer Betreuung meine Bachelorarbeit zum Thema „Mehrsprachigkeit in Kindertagesstätten“. Der Abgabetermin ist der 30. April.

Leider war ich im März drei Wochen lang schwer (3) ___. Ein ärztliches Attest, (4) ___ die Dauer der Erkrankung hervorgeht, füge ich bei. (5) ___ dieser Erkrankung konnte ich die geplanten Interviews in den Kitas nicht durchführen. Zwei Einrichtungen haben mir nun neue Termine angeboten, (6) ___ liegen diese erst Mitte April.

Ich bitte Sie daher, die Abgabefrist um vier Wochen zu (7) ___. Den bisherigen Stand der Arbeit, (8) ___ etwa zwei Drittel fertig sind, sende ich Ihnen gern zu. Falls ein Antrag beim Prüfungsamt notwendig ist, wäre ich Ihnen dankbar, (9) ___ Sie mir das kurz mitteilen könnten.

Ich bedanke mich (10) ___ für Ihre Unterstützung.

Mit freundlichen Grüßen
Lina Hofmann""",
  [(["einer","eine","einen"],"«mit + dativo»: die Bitte → «mit einer Bitte»."),
   (["unter","mit","bei"],"«unter jemandes Betreuung» = bajo la tutela de."),
   (["erkrankt","erkranken","erkrankte"],"«erkrankt sein» = estar enfermo."),
   (["aus dem","dem","das"],"«aus etwas hervorgehen» = desprenderse de."),
   (["Infolge","Trotz","Anstatt"],"«infolge + genitivo» = a consecuencia de."),
   (["allerdings","trotzdem","deshalb"],"Matiz restrictivo: pero son a mediados de abril."),
   (["verlängern","verlängert","verlängerte"],"«zu + infinitivo»."),
   (["von dem","den","dem"],"«zwei Drittel von etwas» → «von dem»."),
   (["wenn","ob","dass"],"«dankbar sein, wenn …» + Konjunktiv II."),
   (["herzlich","herzliche","herzlichen"],"Adverbio: «sich herzlich bedanken»."),
  ]),
 ("Fleisch aus dem Labor",
  """Fleisch, für das kein Tier (11) ___ werden muss – was wie Science-Fiction klingt, ist in einigen Ländern bereits Realität. Sogenanntes Laborfleisch wird aus tierischen Zellen (12) ___, die in großen Behältern wachsen. In Singapur ist es seit 2020 (13) ___. In der EU steht eine Zulassung dagegen noch (14) ___.

Befürworter sehen in der neuen Technologie eine (15) ___, die Umweltprobleme der Tierhaltung zu verringern. Für die Produktion wären deutlich weniger (16) ___ und Wasser nötig. Außerdem müssten keine Tiere mehr unter schlechten (17) ___ gehalten werden.

Kritiker (18) ___ jedoch, dass der Energieverbrauch bei der Herstellung bisher sehr hoch ist. Auch der Preis ist noch ein (19) ___: Laborfleisch ist derzeit wesentlich teurer als herkömmliches Fleisch. Ob die Verbraucher bereit sind, solches Fleisch zu essen, ist ebenfalls (20) ___.""",
  ["getötet","hergestellt","zugelassen","aus","Chance","Flächen","Bedingungen","bemängeln","Hindernis","unklar","Gefahr","herstellen","Vorteil","loben","Bedingung"],
  [("getötet","Pasiva: «getötet werden» = ser sacrificado."),
   ("hergestellt","Pasiva: «wird … hergestellt» = se produce."),
   ("zugelassen","«zugelassen sein» = estar autorizado."),
   ("aus","«noch ausstehen» = estar pendiente."),
   ("Chance","«eine Chance sehen, … zu …»."),
   ("Flächen","«weniger Flächen» = menos superficie."),
   ("Bedingungen","«unter schlechten Bedingungen» (plural)."),
   ("bemängeln","«bemängeln» = criticar; «jedoch» marca el contraste."),
   ("Hindernis","«ein Hindernis» = obstáculo (neutro)."),
   ("unklar","«ebenfalls unklar» = tampoco está claro.")])),
]

SPRACH_C1 += [
SC1(2,"Arbeit im Wandel",
"""Kaum ein Thema wird derzeit so (1) ___ diskutiert wie die Frage, welche Folgen die Automatisierung für den Arbeitsmarkt haben wird. Während die einen vor massenhaften Arbeitsplatzverlusten warnen, (2) ___ andere darauf, dass technologische Umbrüche in der Vergangenheit stets auch neue Berufe hervorgebracht haben. Einigkeit besteht (3) ___ darüber, dass sich die Anforderungen an Beschäftigte grundlegend verändern werden.

Besonders betroffen sind Tätigkeiten, die sich nach festen Regeln (4) ___ lassen. Dazu zählen nicht (5) ___ einfache Fertigungsarbeiten, sondern zunehmend auch Aufgaben in der Verwaltung oder im Rechnungswesen. (6) ___ galten gerade diese Bereiche lange als krisensicher. Mit dem Aufkommen leistungsfähiger Sprachmodelle (7) ___ sich die Diskussion zusätzlich verschärft.

Ökonomen geben (8) ___ zu bedenken, dass in der Regel nicht ganze Berufe, sondern einzelne Tätigkeiten automatisiert werden. In den meisten Fällen (9) ___ sich das Berufsbild, ohne dass der Arbeitsplatz verschwindet. Wer bereit ist, sich auf neue Aufgaben (10) ___, hat daher gute Aussichten.

Umso wichtiger wird die berufliche Weiterbildung. (11) ___ Untersuchungen zufolge nehmen jedoch gerade diejenigen am seltensten an Weiterbildungen teil, die sie am dringendsten benötigen. Geringqualifizierte und ältere Beschäftigte sind in Kursen deutlich (12) ___. Die Gründe (13) ___ sind vielfältig: Zeitmangel, fehlende Unterstützung durch den Arbeitgeber, aber auch die Sorge, den Anforderungen nicht gewachsen zu sein.

Die Politik hat (14) ___ reagiert und neue Förderinstrumente geschaffen. So können Betriebe Zuschüsse beantragen, wenn sie ihre Beschäftigten für Tätigkeiten qualifizieren, (15) ___ Zukunft gesichert erscheint. Kritiker bemängeln allerdings, die Programme seien zu bürokratisch, sodass gerade kleine Unternehmen kaum davon (16) ___.

Ob es gelingt, den Wandel sozial verträglich zu (17) ___, hängt nicht zuletzt von den Sozialpartnern ab. Gewerkschaften fordern, Beschäftigte frühzeitig in Veränderungsprozesse (18) ___. Arbeitgeberverbände (19) ___ hingegen vor zu starren Regelungen, die Innovationen bremsen könnten.

Fest steht nur, dass sich die Arbeitswelt in den kommenden Jahren (20) ___ verändern wird als in den vergangenen Jahrzehnten. Wer sich rechtzeitig (21) ___ einstellt, wird von diesem Wandel eher profitieren als (22) ___, der an Gewohntem festhält.""",
 [(["kontrovers","kontroverse","kontroversen","kontroverser"],"Adverbio: «so kontrovers diskutiert»."),
  (["verweisen","beziehen","berufen","achten"],"«auf etwas verweisen» = remitir a; «beziehen/berufen» exigirían «sich»."),
  (["zumindest","weder","sowohl","entweder"],"«zumindest» = al menos; las otras piden pareja (weder … noch, etc.)."),
  (["beschreiben","beschrieben","beschreibend","zu beschreiben"],"«sich … lassen» + infinitivo sin «zu»."),
  (["nur","mehr","erst","länger"],"«nicht nur …, sondern auch …»."),
  (["Dabei","Damit","Dazu","Danach"],"«Dabei» = y eso que (contraste)."),
  (["hat","ist","wird","wurde"],"Perfecto de «sich verschärfen» con «haben»."),
  (["jedoch","sodass","indem","obgleich"],"Adverbio en el medio de la principal: «geben jedoch zu bedenken»."),
  (["wandelt","wechselt","tauscht","ersetzt"],"«sich wandeln» = transformarse."),
  (["einzulassen","einlassen","eingelassen","einzulassend"],"«bereit sein, sich auf etwas einzulassen»."),
  (["Jüngsten","Jüngste","Jüngster","Jüngstes"],"Dativo plural sin artículo ante «zufolge»: «Jüngsten Untersuchungen»."),
  (["unterrepräsentiert","unterrepräsentierte","unterrepräsentierten","unterrepräsentieren"],"Predicativo tras «sein»: sin terminación."),
  (["dafür","dazu","davon","damit"],"«Gründe für etwas» → «dafür»."),
  (["darauf","darüber","daran","dagegen"],"«auf etwas reagieren» → «darauf»."),
  (["deren","dessen","denen","die"],"Genitivo relativo plural (Tätigkeiten): «deren Zukunft»."),
  (["profitierten","profitiert","profitierend","profitiere"],"Subjuntivo II sustituye al I (plural, igual al indicativo): «profitierten»."),
  (["gestalten","verhalten","behalten","erhalten"],"«den Wandel gestalten» = configurar el cambio."),
  (["einzubinden","einzusetzen","einzustellen","einzuräumen"],"«jemanden in etwas einbinden» = implicar."),
  (["warnen","mahnen","drohen","raten"],"«vor etwas warnen»."),
  (["schneller","schnell","am schnellsten","schnellere"],"Comparativo adverbial con «als»."),
  (["darauf","dafür","davon","daran"],"«sich auf etwas einstellen» = prepararse para."),
  (["jemand","man","wer","niemand"],"«als jemand, der …»: pronombre con relativo."),
 ]),
SC1(3,"Das Buch lebt",
"""Totgesagte leben länger – dieses Sprichwort scheint (1) ___ auf das gedruckte Buch zuzutreffen. Noch vor wenigen Jahren (2) ___ zahlreiche Experten vorausgesagt, dass E-Books das Papier vollständig verdrängen würden. Doch (3) ___ allen Prognosen hat sich der Anteil digitaler Bücher am deutschen Buchmarkt im einstelligen Prozentbereich (4) ___.

Besonders (5) ___ ist, dass ausgerechnet junge Leute das gedruckte Buch wiederentdecken. In sozialen Netzwerken (6) ___ sie Lektüreempfehlungen, präsentieren ihre Bücherregale und diskutieren über Romane. Unter dem Schlagwort „BookTok“ hat sich eine Gemeinschaft (7) ___, die Verlagen beachtliche Verkaufserfolge beschert.

Gleichwohl wäre es verfrüht, (8) ___ einer Trendwende zu sprechen. Denn die Zahl der Menschen, die überhaupt Bücher kaufen, ist in den letzten zehn Jahren deutlich (9) ___. Der Buchhandel steht (10) ___ vor der Herausforderung, neue Leserschichten zu gewinnen, ohne die treue Stammkundschaft zu verlieren.

Hinzu kommt, dass das Lesen (11) ___ Konkurrenz mit Streamingdiensten, Videospielen und sozialen Medien steht. Die Zeit, (12) ___ Menschen täglich für Freizeitaktivitäten zur Verfügung steht, ist begrenzt. Jede Stunde, die mit dem Smartphone (13) ___ wird, fehlt für die Lektüre.

Leseforscher betonen indes, dass es weniger auf das Medium (14) ___ als auf die Art des Lesens. Wer längere Texte konzentriert liest, trainiert Fähigkeiten, (15) ___ für das Verständnis komplexer Zusammenhänge unerlässlich sind. Beim flüchtigen Lesen am Bildschirm (16) ___ diese Fähigkeiten hingegen weniger gefordert. Studien deuten (17) ___ hin, dass Leser gedruckter Texte Inhalte im Durchschnitt besser behalten.

Für Schulen ergibt sich daraus eine besondere (18) ___. Sie müssen Kinder nicht nur zum Lesen (19) ___, sondern ihnen auch vermitteln, digitale und gedruckte Texte kritisch zu nutzen. Ob das gedruckte Buch langfristig (20) ___ wird, hängt also nicht allein vom Markt ab. (21) ___ wird es davon abhängen, ob es gelingt, kommende Generationen für das Lesen zu (22) ___.""",
 [(["auch","sowie","obwohl","zumal"],"Adverbio «auch»: también se aplica al libro."),
  (["hatten","waren","wurden","sind"],"Pluscuamperfecto de «voraussagen» con «haben»."),
  (["entgegen","gemäß","zufolge","angesichts"],"«entgegen allen Prognosen» = contra todo pronóstico; «doch» marca el contraste."),
  (["eingependelt","eingestellt","eingerichtet","eingeordnet"],"«sich einpendeln» = estabilizarse."),
  (["bemerkenswert","bemerkenswerte","bemerkenswerter","bemerkenswertes"],"Predicativo tras «sein»: sin terminación."),
  (["teilen","verteilen","mitteilen","erteilen"],"«Empfehlungen teilen» (en redes)."),
  (["gebildet","gebaut","gestellt","gesetzt"],"«sich bilden» = formarse."),
  (["von","über","für","um"],"«von einer Trendwende sprechen»."),
  (["zurückgegangen","zurückgenommen","zurückgelegt","zurückgestellt"],"«zurückgehen» = disminuir (con «sein»)."),
  (["somit","sodass","sofern","soweit"],"Adverbio conclusivo en la principal: «steht somit»."),
  (["in","unter","mit","im"],"«in Konkurrenz mit etwas stehen»."),
  (["die","der","denen","deren"],"Relativo sujeto de «zur Verfügung steht» (die Zeit)."),
  (["verbracht","verbringt","verbrachte","verbringen"],"Pasiva: «verbracht wird»."),
  (["ankomme","abhänge","beruhe","bestehe"],"«es kommt auf etwas an»; subjuntivo I en estilo indirecto."),
  (["die","denen","deren","was"],"Relativo sujeto plural (Fähigkeiten)."),
  (["werden","haben","hätten","lassen"],"Pasiva de proceso: «werden … gefordert»."),
  (["darauf","darin","daran","dafür"],"«auf etwas hindeuten» → «deuten darauf hin»."),
  (["Verantwortung","Beantwortung","Antwort","Überantwortung"],"«eine besondere Verantwortung» = responsabilidad."),
  (["motivieren","interessieren","befassen","beschäftigen"],"«jemanden zu etwas motivieren»."),
  (["überleben","überlebt","überlebte","überlebend"],"Futuro: «wird … überleben»."),
  (["Vielmehr","Mehrmals","Umso","Desto"],"«Vielmehr» = más bien (corrige lo anterior)."),
  (["gewinnen","gewöhnen","gewähren","gewahren"],"«jemanden für etwas gewinnen» = ganarse a alguien para algo."),
 ]),
SC1(4,"Der vermessene Mensch",
"""Schrittzähler, Pulsuhren und Schlaf-Apps: Immer mehr Menschen (1) ___ ihren Körper mit digitalen Hilfsmitteln. Was einst Leistungssportlern (2) ___ war, ist längst zum Massenphänomen geworden. Die Bewegung, die sich selbst „Quantified Self“ nennt, verspricht, dass man sich durch die (3) ___ Erfassung von Daten besser kennenlernen und gesünder leben könne.

Befürworter sehen darin einen Gewinn (4) ___ Selbstbestimmung. Wer wisse, wie viel er sich bewege und wie gut er schlafe, könne gezielter etwas für seine Gesundheit (5) ___. Tatsächlich berichten viele Nutzer, dass sie sich (6) ___ der Zahlen motivierter fühlen.

Kritiker hingegen warnen vor einem (7) ___ Optimierungszwang. Wer jeden Schritt zähle, laufe Gefahr, das eigene Körpergefühl (8) ___ verlieren. Statt auf (9) ___ Bedürfnisse zu hören, orientiere man sich an Zielwerten, die oft willkürlich festgelegt seien. So (10) ___ etwa die bekannte Empfehlung von 10 000 Schritten pro Tag nicht auf wissenschaftlichen Studien, sondern auf einer Werbekampagne aus den 1960er-Jahren.

Ein weiteres Problem betrifft den Datenschutz. Die erhobenen Daten sind (11) ___ sensibel, denn sie lassen Rückschlüsse auf den Gesundheitszustand zu. Nicht immer ist für die Nutzer (12) ___, an wen die Hersteller die Informationen weitergeben. Einige Versicherungen bieten (13) ___ Tarife an, bei denen Kunden für nachweislich gesundes Verhalten belohnt werden. Datenschützer befürchten, dass sich daraus langfristig ein Druck (14) ___ könnte, persönliche Gesundheitsdaten preiszugeben.

Wer gesund lebe, würde (15) ___ profitieren; wer hingegen krank sei oder sich der Überwachung verweigere, müsste mit Nachteilen rechnen. Ein solches Modell stünde im Widerspruch (16) ___ Solidaritätsprinzip der gesetzlichen Krankenversicherung.

Dennoch wäre es (17) ___, die Selbstvermessung pauschal zu verurteilen. Richtig eingesetzt, (18) ___ sie helfen, ungesunde Gewohnheiten zu erkennen. Entscheidend ist, dass die Nutzer die Kontrolle über ihre Daten (19) ___ und die Zahlen als Orientierung, nicht als Maßstab (20) ___. Die Daten sollten dem Menschen dienen – (21) ___ umgekehrt. Sonst wird aus dem Wunsch nach Gesundheit schnell eine Last, (22) ___ man sich kaum noch befreien kann.""",
 [(["vermessen","ermessen","bemessen","anmessen"],"«vermessen» = medir con exactitud."),
  (["vorbehalten","vorgehalten","vorgenommen","vorgestellt"],"«jemandem vorbehalten sein» = reservado a."),
  (["systematische","systematischen","systematischer","systematisch"],"Acusativo femenino tras «die»: «-e»."),
  (["an","für","von","zu"],"«ein Gewinn an etwas» = ganancia de."),
  (["tun","treiben","führen","halten"],"«etwas für seine Gesundheit tun»."),
  (["dank","trotz","statt","außer"],"«dank + genitivo» = gracias a."),
  (["zunehmenden","zunehmende","zunehmender","zugenommenen"],"Dativo masculino tras «einem»: «-en»."),
  (["zu","um","für","als"],"«Gefahr laufen, … zu + infinitivo»."),
  (["die eigenen","den eigenen","der eigenen","dem eigenen"],"«auf + acusativo plural»: «auf die eigenen Bedürfnisse»."),
  (["beruht","besteht","bezieht","begründet"],"«auf etwas beruhen» = basarse en."),
  (["äußerst","äußerste","äußersten","äußerer"],"Adverbio: «äußerst sensibel»."),
  (["ersichtlich","ersichtliche","absichtlich","versichert"],"«ersichtlich sein» = ser evidente."),
  (["bereits","bereit","berechtigt","beredt"],"«bereits» = ya."),
  (["entwickeln","verwickeln","abwickeln","einwickeln"],"«sich entwickeln» = surgir."),
  (["davon","dafür","darauf","damit"],"«von etwas profitieren»."),
  (["zum","gegen das","für das","am"],"«im Widerspruch zu etwas stehen»."),
  (["verfehlt","verfehlen","verfehlte","verfehlend"],"«verfehlt sein» = ser un error."),
  (["kann","können","kannst","könnt"],"Sujeto singular «sie» (la autoevaluación): «kann»."),
  (["behalten","erhalten","enthalten","verhalten"],"«die Kontrolle behalten» = conservar el control."),
  (["betrachten","beachten","achten","trachten"],"«etwas als … betrachten» = considerar."),
  (["nicht","kein","weder","nie"],"«– nicht umgekehrt» = y no al revés."),
  (["von der","aus der","der","die"],"«sich von etwas befreien» → «von der»."),
 ]),
SC1(5,"Wenn Gäste zur Last werden",
"""Venedig, Barcelona, Dubrovnik: In immer mehr Städten (1) ___ sich die Einwohner gegen den Massentourismus. Sie klagen über steigende Mieten, überfüllte Gassen und den Verlust (2) ___ Lebensqualität. Der Begriff „Overtourism“ (3) ___ eine Situation, in der die Zahl der Besucher die Belastbarkeit eines Ortes übersteigt.

Die Ursachen sind vielschichtig. Billigflüge haben das Reisen für breite Bevölkerungsschichten (4) ___ gemacht. Kreuzfahrtschiffe bringen an einem einzigen Tag Tausende Menschen in Städte, (5) ___ Altstädte dafür nie ausgelegt waren. Hinzu kommen Plattformen für Ferienwohnungen, (6) ___ Wohnraum dem regulären Mietmarkt entzogen wird.

Viele Städte haben inzwischen (7) ___ ergriffen. Venedig erhebt seit 2024 an bestimmten Tagen eine Eintrittsgebühr (8) ___ Tagesbesucher. Amsterdam hat eine Obergrenze für Übernachtungen (9) ___, und Barcelona will (10) ___ 2028 keine Lizenzen für Ferienwohnungen mehr verlängern.

Doch solche Maßnahmen stoßen nicht überall (11) ___ Zustimmung. Vertreter der Tourismusbranche (12) ___ zu bedenken, dass zahlreiche Arbeitsplätze vom Fremdenverkehr abhängen. Zudem (13) ___ Kritiker ein, dass Gebühren allein das Problem nicht lösten, sondern lediglich verlagerten.

Fachleute plädieren daher (14) ___, den Tourismus besser zu lenken, statt ihn pauschal zu begrenzen. Besucher sollten (15) ___ auf weniger bekannte Orte und Reisezeiten außerhalb der Hauptsaison verteilt werden. Digitale Systeme, (16) ___ man in Echtzeit erfährt, wie voll eine Sehenswürdigkeit ist, könnten dabei helfen.

Letztlich geht es um die Frage, (17) ___ wen eine Stadt eigentlich da ist. Wenn Einheimische ihre Viertel verlassen, weil sie sich das Leben dort nicht mehr (18) ___ können, verliert eine Stadt genau das, was Besucher an ihr schätzen. Ein Ort ohne Bewohner wird (19) ___ zur Kulisse. Nachhaltiger Tourismus muss deshalb die Interessen der Gäste (20) ___ der Gastgeber in Einklang bringen. Dass dies gelingen kann, (21) ___ Beispiele aus kleineren Orten, die den Tourismus bewusst gestalten, statt sich ihm (22) ___.""",
 [(["wehren","beschweren","beklagen","widersetzen"],"«sich gegen etwas wehren»; las demás no van con «gegen»."),
  (["an","für","auf","über"],"«der Verlust an Lebensqualität»."),
  (["bezeichnet","zeichnet","verzeichnet","unterzeichnet"],"«bezeichnen» = designar."),
  (["erschwinglich","erschwinglichen","erschwingliches","erschwinglichem"],"«etwas … machen»: predicativo sin terminación."),
  (["deren","dessen","denen","die"],"Genitivo relativo plural (Städte): «deren Altstädte»."),
  (["durch die","für die","an die","über deren"],"«durch die» = a través de las cuales."),
  (["Maßnahmen","Maßstäbe","Maßgaben","Ausmaße"],"«Maßnahmen ergreifen» = tomar medidas."),
  (["für","von","an","bei"],"«eine Gebühr für …»."),
  (["eingeführt","eingeleitet","eingefügt","eingesetzt"],"«eine Obergrenze einführen» = establecer."),
  (["ab","seit","von","um"],"«ab 2028» = a partir de."),
  (["auf","an","zu","mit"],"«auf Zustimmung stoßen» = encontrar apoyo."),
  (["geben","nehmen","stellen","legen"],"«zu bedenken geben» = advertir."),
  (["wenden","werfen","bringen","setzen"],"«einwenden» = objetar."),
  (["dafür","darauf","daran","davor"],"«für etwas plädieren» = abogar por."),
  (["gezielt","gezielte","gezielten","zielend"],"Adverbio: «gezielt verteilen»."),
  (["über die","an die","auf die","um die"],"«über die man erfährt» = mediante los cuales."),
  (["für","an","zu","um"],"«für wen da sein» = existir para quién."),
  (["leisten","geben","holen","nehmen"],"«sich etwas leisten können» = poder permitírselo."),
  (["zwangsläufig","zwangsläufige","zwanglos","zwanghaft"],"«zwangsläufig» = inevitablemente."),
  (["mit denen","gegen die","bei denen","ohne die"],"«A mit B in Einklang bringen» → «mit denen der Gastgeber»."),
  (["zeigen","weisen","deuten","führen"],"«Beispiele zeigen, dass …»."),
  (["auszuliefern","auszuleihen","auszulassen","auszuloten"],"«sich einer Sache ausliefern» = quedar a merced de."),
 ]),
]

SPRACH_C1 += [
SC1(6,"Wissenschaft unter Beobachtung",
"""Spätestens seit der Corona-Pandemie ist deutlich (1) ___, wie sehr politische Entscheidungen auf wissenschaftliche Erkenntnisse angewiesen sind. Zugleich hat die Krise gezeigt, (2) ___ schwierig es ist, komplexe Forschungsergebnisse einer breiten Öffentlichkeit zu vermitteln. Vorläufige Befunde wurden (3) ___ als endgültige Wahrheiten missverstanden, Korrekturen als Beleg für Inkompetenz gedeutet.

Dabei gehört es (4) ___ Wesen der Wissenschaft, dass Erkenntnisse vorläufig sind und durch neue Daten revidiert werden können. Was für Forschende selbstverständlich ist, (5) ___ für Laien oft wie Unsicherheit oder gar Widersprüchlichkeit. Umfragen zufolge vertraut zwar eine Mehrheit der Deutschen der Wissenschaft, (6) ___ ist dieses Vertrauen in bestimmten Bevölkerungsgruppen deutlich geringer.

Viele Hochschulen und Forschungseinrichtungen haben daraus (7) ___ gezogen. Sie bauen ihre Pressearbeit aus, schulen Forschende im Umgang (8) ___ Medien und erproben neue Formate. Podcasts, Videos und Wissenschaftsfestivals sollen dazu (9) ___, die Distanz zwischen Forschung und Gesellschaft zu verringern.

Allerdings hat dieses Engagement seine (10) ___. Wissenschaftskommunikation kostet Zeit und wird in der akademischen Karriere kaum (11) ___. Wer sich öffentlich äußert, (12) ___ sich zudem Anfeindungen aus. In Befragungen gibt ein erheblicher Teil der Forschenden an, wegen öffentlicher Auftritte bereits beleidigt oder bedroht (13) ___ zu sein.

Fachleute (14) ___ deshalb, die Verantwortung nicht allein den einzelnen Forschenden zu überlassen. Institutionen müssten (15) ___ Unterstützung bieten, etwa durch juristische Beratung im Fall von Drohungen. Zugleich komme es darauf an, nicht nur Ergebnisse zu präsentieren, (16) ___ auch zu erklären, wie Wissenschaft funktioniert. Wer (17) ___, dass Forschung ein Prozess des Irrtums und der Korrektur ist, lässt sich weniger leicht verunsichern.

Auch die Medien tragen (18) ___ Verantwortung. Schlagzeilen, die einzelne Studien zu Sensationen aufbauschen, (19) ___ dem Vertrauen in die Wissenschaft eher. Qualitätsjournalismus, (20) ___ Einordnung statt Zuspitzung setzt, ist daher wichtiger denn je. Letztlich (21) ___ Wissenschaft auf das Vertrauen der Gesellschaft angewiesen – nicht zuletzt, (22) ___ sie größtenteils aus öffentlichen Mitteln finanziert wird.""",
 [(["geworden","worden","gewesen","geblieben"],"«deutlich werden» → perfecto «ist deutlich geworden»."),
  (["wie","so","als","dass"],"«zeigen, wie schwierig …»."),
  (["mitunter","untereinander","inmitten","mitsamt"],"«mitunter» = a veces."),
  (["zum","im","beim","am"],"«zum Wesen von etwas gehören»."),
  (["wirkt","scheint","sieht","gilt"],"«wie etwas wirken» = parecer."),
  (["doch","aber","sondern","denn"],"«zwar …, doch …» con verbo detrás («doch ist …»)."),
  (["Konsequenzen","Ergebnisse","Ursachen","Bedingungen"],"«Konsequenzen ziehen» = sacar consecuencias."),
  (["mit","zu","an","für"],"«der Umgang mit etwas»."),
  (["beitragen","beibringen","beitreten","beilegen"],"«dazu beitragen, … zu …» = contribuir."),
  (["Grenzen","Ränder","Kanten","Enden"],"«seine Grenzen haben» = tener límites."),
  (["honoriert","honorieren","honorierte","honorierend"],"Pasiva: «wird … honoriert» = se valora."),
  (["setzt","stellt","legt","gibt"],"«sich einer Sache aussetzen» = exponerse."),
  (["worden","geworden","gewesen","wurden"],"Infinitivo pasado de pasiva: «bedroht worden zu sein»."),
  (["fordern","plädieren","bestehen","drängen"],"«fordern, … zu …»; las demás piden «dafür/darauf»."),
  (["ihnen","ihr","sie","ihrer"],"Dativo plural (los investigadores): «ihnen Unterstützung bieten»."),
  (["sondern","aber","doch","sowie"],"«nicht nur …, sondern auch …»."),
  (["verstanden hat","verstanden ist","verstehen hat","verstanden wird"],"Perfecto activo: «Wer verstanden hat, dass …»."),
  (["eine","einen","einer","ein"],"«die Verantwortung» (femenino), acusativo: «eine»."),
  (["schaden","schädigen","beschädigen","verletzen"],"«einer Sache schaden» rige dativo."),
  (["der auf","den auf","der an","dem für"],"«auf etwas setzen» = apostar por; relativo sujeto masculino."),
  (["ist","hat","wird","lässt"],"«auf etwas angewiesen sein»."),
  (["weil","denn","deshalb","wobei"],"«nicht zuletzt, weil …» con verbo al final."),
 ]),
SC1(7,"Wer soll die Arbeit machen?",
"""In zahlreichen Branchen fehlen in Deutschland qualifizierte Arbeitskräfte. Ob in der Pflege, im Handwerk oder in der IT – offene Stellen können oft (1) ___ Monate nicht besetzt werden. Ein wesentlicher Grund (2) ___ der demografische Wandel. In den kommenden Jahren (3) ___ die geburtenstarken Jahrgänge der sogenannten Babyboomer in den Ruhestand. Allein dadurch wird das Arbeitskräfteangebot (4) ___ sinken.

Um die Lücke zu schließen, setzt die Politik auf mehrere (5) ___. Zum einen sollen mehr Frauen und ältere Menschen für den Arbeitsmarkt (6) ___ werden. Zum (7) ___ will man die Zuwanderung ausländischer Fachkräfte erleichtern. Mit dem Fachkräfteeinwanderungsgesetz wurden die Hürden für Bewerber aus Ländern (8) ___ der EU gesenkt.

In der Praxis zeigt sich jedoch, dass Gesetze allein nicht (9) ___. Langwierige Verfahren bei der Anerkennung ausländischer Abschlüsse (10) ___ viele Interessierte ab. Hinzu kommen Sprachbarrieren sowie die Schwierigkeit, in Ballungsräumen eine (11) ___ Wohnung zu finden. Nicht zuletzt (12) ___ auch das gesellschaftliche Klima eine Rolle.

Wer sich nicht willkommen fühlt, wird (13) ___ wieder gehen. Studien zeigen, dass ein erheblicher Teil der Zugewanderten Deutschland nach einigen Jahren wieder (14) ___. Fachleute fordern deshalb, Integration nicht als einmalige Aufgabe, (15) ___ als dauerhaften Prozess zu verstehen. Dazu gehören Sprachkurse am Arbeitsplatz, Unterstützung bei Behördengängen und Angebote, (16) ___ Neuankömmlinge Kontakte knüpfen können.

Gleichzeitig (17) ___ Ökonomen davor, sich ausschließlich auf Zuwanderung zu verlassen. Auch das inländische Potenzial sei längst nicht (18) ___. So arbeiten viele Frauen in Teilzeit, (19) ___ sie gern mehr Stunden arbeiten würden. Oft scheitert dies (20) ___ fehlenden Betreuungsplätzen für Kinder. Eine nachhaltige Lösung erfordert daher ein Bündel von Maßnahmen, (21) ___ Wirksamkeit sich erst langfristig (22) ___ wird.""",
 [(["über","seit","um","ab"],"«über Monate» = durante meses."),
  (["ist","liegt","besteht","gilt"],"«Ein Grund ist …»."),
  (["treten","kommen","fallen","stellen"],"«in den Ruhestand treten» = jubilarse."),
  (["erheblich","erhebliche","erheblichen","erheblicher"],"Adverbio, sin terminación."),
  (["Strategien","Strategie","Strategen","strategisch"],"Tras «mehrere» va plural."),
  (["gewonnen","gewinnen","gewannen","gewönnen"],"Pasiva: «gewonnen werden»."),
  (["anderen","anderem","anderer","andere"],"«zum einen … zum anderen …»."),
  (["außerhalb","außer","ohne","entlang"],"«außerhalb + genitivo» = fuera de."),
  (["ausreichen","auslaufen","aussehen","ausgehen"],"«ausreichen» = bastar."),
  (["schrecken","schreckten","erschrecken","abschrecken"],"«abschrecken» separable: «schrecken … ab»."),
  (["bezahlbare","bezahlbaren","bezahlte","bezahlend"],"«eine bezahlbare Wohnung» = asequible (acusativo femenino)."),
  (["spielt","spielen","gibt","macht"],"«eine Rolle spielen»; sujeto singular."),
  (["eher","ehe","ehest","eben"],"«eher» = más bien, antes."),
  (["verlässt","lässt","entlässt","überlässt"],"«ein Land verlassen» = irse de."),
  (["sondern","aber","oder","sowie"],"«nicht als A, sondern als B»."),
  (["über die","für die","an die","ohne die"],"«über die» = a través de las cuales."),
  (["warnen","raten","hüten","schützen"],"«davor warnen, … zu …»."),
  (["ausgeschöpft","geschöpft","geschaffen","verschoben"],"«ein Potenzial ausschöpfen» = agotar, aprovechar del todo."),
  (["obwohl","weil","damit","falls"],"Concesión: aunque querrían trabajar más."),
  (["an","auf","mit","zu"],"«an etwas scheitern» = fracasar por."),
  (["deren","dessen","denen","die"],"Genitivo relativo plural (Maßnahmen): «deren Wirksamkeit»."),
  (["zeigen","zeigt","gezeigt","zeigend"],"Futuro: «sich zeigen wird»."),
 ]),
SC1(8,"Die wahren Kosten der Mode",
"""Noch nie wurde so viel Kleidung produziert wie heute. Schätzungen (1) ___ hat sich die weltweite Produktion seit der Jahrtausendwende etwa verdoppelt. Zugleich werden die einzelnen Kleidungsstücke immer (2) ___ getragen. Das Geschäftsmodell der sogenannten Fast Fashion (3) ___ darauf, ständig neue Kollektionen zu niedrigen Preisen anzubieten.

Die ökologischen Folgen sind (4) ___. Für die Herstellung eines einzigen Baumwoll-T-Shirts werden mehrere tausend Liter Wasser (5) ___. Hinzu kommen Chemikalien, die beim Färben eingesetzt werden und (6) ___ ungeklärt in Flüsse gelangen. Auch die sozialen Bedingungen in den Produktionsländern geraten immer wieder in die (7) ___. Spätestens seit dem Einsturz der Textilfabrik Rana Plaza in Bangladesch im Jahr 2013, (8) ___ mehr als 1 100 Menschen ums Leben kamen, ist das Thema in der Öffentlichkeit präsent.

Als Reaktion (9) ___ wurden verschiedene Initiativen ins Leben gerufen. Inzwischen gibt es Gesetze, die größere Unternehmen verpflichten, Menschenrechtsverletzungen bei ihren Zulieferern (10) ___. Zahlreiche Modeketten werben inzwischen (11) ___ nachhaltigen Kollektionen. Kritiker werfen ihnen jedoch häufig „Greenwashing“ (12) ___, da diese Linien nur einen Bruchteil des Sortiments (13) ___.

Wirklich nachhaltig wäre es (14) ___ Ansicht vieler Experten, weniger zu kaufen und Kleidung länger zu tragen. Second-Hand-Plattformen und Reparaturangebote erleben daher (15) ___ Zulauf. Doch auch hier ist Vorsicht (16) ___: Wer gebrauchte Kleidung billig erwirbt, kauft unter Umständen mehr, als er braucht. Entscheidend ist letztlich das Konsumverhalten, und das lässt sich nur schwer (17) ___.

Ein Ansatz, (18) ___ in Frankreich verfolgt wird, sind finanzielle Anreize. So erhalten Verbraucher dort einen Zuschuss, wenn sie Kleidung oder Schuhe reparieren (19) ___. Ob solche Maßnahmen ausreichen, um das Problem (20) ___ zu lösen, ist allerdings fraglich. Solange Kleidung billiger ist als ihre Reparatur, (21) ___ sich am Wegwerfverhalten nur (22) ___ ändern.""",
 [(["zufolge","wegen","trotz","statt"],"«Schätzungen zufolge» = según estimaciones (pospuesto)."),
  (["kürzer","kurz","kürzeste","kürzere"],"«immer kürzer» = cada vez menos tiempo."),
  (["beruht","besteht","bezieht","begründet"],"«auf etwas beruhen» = basarse en."),
  (["gravierend","gravierende","gravierenden","gravierender"],"Predicativo tras «sein»: sin terminación."),
  (["benötigt","benötigen","benötigte","benötigend"],"Pasiva: «werden … benötigt»."),
  (["häufig","häufige","häufigen","Häufigkeit"],"Adverbio, sin terminación."),
  (["Kritik","Kritiker","kritisch","Kritiken"],"«in die Kritik geraten» = recibir críticas."),
  (["bei dem","bei der","an dem","mit dem"],"«der Einsturz, bei dem …» = en el que murieron."),
  (["darauf","darüber","dafür","daran"],"«als Reaktion auf etwas» → «darauf»."),
  (["vorzubeugen","vorzustellen","vorzuziehen","vorzuwerfen"],"«einer Sache vorbeugen» = prevenir (dativo)."),
  (["mit","für","um","von"],"«mit etwas werben» = hacer publicidad con."),
  (["vor","an","aus","zu"],"«jemandem etwas vorwerfen» = reprochar."),
  (["ausmachen","machen","ausrichten","ausgeben"],"«einen Bruchteil ausmachen» = suponer una fracción."),
  (["nach","laut","zufolge","gemäß"],"«nach Ansicht + genitivo» = en opinión de."),
  (["regen","rege","reger","regem"],"«regen Zulauf erleben» (acusativo masculino sin artículo)."),
  (["geboten","gebeten","geboren","gebogen"],"«Vorsicht ist geboten» = hay que tener cuidado."),
  (["ändern","wandern","fördern","mindern"],"«sich ändern lassen» = poder cambiarse."),
  (["der","den","dem","dessen"],"Relativo sujeto masculino (Ansatz) en pasiva."),
  (["lassen","gelassen","lässt","ließen"],"«etwas reparieren lassen» (ellos: «lassen»)."),
  (["grundlegend","grundlegende","Grundlage","grundlos"],"Adverbio: «grundlegend lösen» = de raíz."),
  (["wird","ist","hat","sei"],"Futuro: «wird sich … ändern»."),
  (["wenig","weniger","wenige","wenigsten"],"«nur wenig ändern» = cambiar poco."),
 ]),
SC1(9,"Warum wir vergessen",
"""Vergessen hat einen schlechten (1) ___. Wer sich an Namen oder Termine nicht erinnert, gilt schnell als zerstreut (2) ___ gar als krank. Die Gedächtnisforschung zeichnet jedoch ein (3) ___ Bild. Demnach ist Vergessen kein Fehler des Gehirns, (4) ___ eine notwendige Funktion. Würden wir uns an jede Einzelheit erinnern, (5) ___ wir von Informationen regelrecht überflutet. Das Gehirn muss also ständig entscheiden, welche Inhalte es (6) ___ und welche es verwirft.

Bereits im 19. Jahrhundert untersuchte der Psychologe Hermann Ebbinghaus, wie schnell gelernte Inhalte (7) ___ Gedächtnis verschwinden. Er lernte sinnlose Silben auswendig und prüfte in regelmäßigen (8) ___, wie viele er noch wusste. Das Ergebnis, die sogenannte Vergessenskurve, zeigt, dass ein Großteil des Gelernten (9) ___ kurzer Zeit verloren geht.

Ob wir uns an etwas erinnern, hängt (10) ___ von mehreren Faktoren ab. Inhalte, die mit Gefühlen (11) ___ sind, bleiben besser haften. Auch Wiederholung spielt eine wichtige Rolle, (12) ___ in zeitlichen Abständen. Wer Vokabeln über mehrere Tage verteilt lernt, behält sie deutlich länger, (13) ___ wer sie am Abend vor der Prüfung in sich hineinpaukt.

Eine besondere Rolle kommt dem Schlaf (14) ___. Während wir schlafen, werden die Erlebnisse des Tages (15) ___ und ins Langzeitgedächtnis überführt. Studien belegen, dass Probanden, (16) ___ nach dem Lernen geschlafen hatten, sich am nächsten Tag an mehr erinnerten als jene, die wach geblieben waren.

Für die Praxis lässt sich daraus (17) ___, dass Lernen kein einmaliger Akt ist. Wer sich Wissen dauerhaft (18) ___ will, sollte es regelmäßig wiederholen, mit bereits Bekanntem verknüpfen und auf ausreichend Schlaf achten. Und wer einmal etwas vergisst, braucht sich deshalb keine (19) ___ zu machen. Vergessen ist in aller (20) ___ ein Zeichen eines gesunden Gehirns, das Wichtiges von Unwichtigem zu (21) ___ weiß. Problematisch wird es erst, (22) ___ das Vergessen den Alltag spürbar beeinträchtigt.""",
 [(["Ruf","Ruhm","Rat","Rang"],"«einen schlechten Ruf haben» = tener mala fama."),
  (["oder","und","aber","sowie"],"«… oder gar …» = o incluso."),
  (["differenzierteres","differenzierterer","differenzierteren","differenziertere"],"Acusativo neutro tras «ein»: «-es»."),
  (["sondern","aber","doch","oder"],"«kein A, sondern B»."),
  (["wären","würden","hätten","sind"],"Irreal: «wären … überflutet» (estado)."),
  (["speichert","spart","speist","sperrt"],"«Inhalte speichern» = almacenar."),
  (["aus dem","im","vom","in das"],"«aus dem Gedächtnis verschwinden»."),
  (["Abständen","Abstände","Abstand","Anständen"],"«in regelmäßigen Abständen» (dativo plural)."),
  (["innerhalb","außerhalb","oberhalb","anhand"],"«innerhalb kurzer Zeit» = en poco tiempo."),
  (["allerdings","allenfalls","allemal","allseits"],"«allerdings» = sin embargo, eso sí."),
  (["verbunden","gebunden","verbündet","entbunden"],"«mit etwas verbunden sein» = asociado a."),
  (["insbesondere","beziehungsweise","infolgedessen","inzwischen"],"«insbesondere» = sobre todo."),
  (["als","wie","denn","dann"],"Comparativo: «länger … als …»."),
  (["zu","bei","an","vor"],"«jemandem kommt eine Rolle zu» = corresponder."),
  (["verarbeitet","erarbeitet","verarbeiten","ausgearbeitet"],"Pasiva: «werden … verarbeitet» = procesar."),
  (["die","denen","deren","welchen"],"Relativo sujeto plural (Probanden)."),
  (["ableiten","abgeben","ablegen","ablösen"],"«etwas aus etwas ableiten» = deducir."),
  (["aneignen","eignen","zueignen","übereignen"],"«sich Wissen aneignen» = adquirir."),
  (["Sorgen","Ängste","Leiden","Schmerzen"],"«sich Sorgen machen» = preocuparse."),
  (["Regel","Regeln","Rege","Richtung"],"«in aller Regel» = por lo general."),
  (["unterscheiden","entscheiden","scheiden","verscheiden"],"«A von B unterscheiden» = distinguir."),
  (["wenn","als","ob","damit"],"Condición: «erst, wenn …» = solo cuando."),
 ]),
]

SPRACH_C1 += [
SC1(10,"Das unterschätzte Risiko Lärm",
"""Lärm wird als Umweltproblem häufig (1) ___. Anders als verschmutzte Luft oder verunreinigtes Wasser (2) ___ man ihn nicht, sondern nimmt ihn allenfalls als lästig wahr. Dabei sind die gesundheitlichen Folgen (3) ___ belegt.

Wer dauerhaft Verkehrslärm ausgesetzt ist, (4) ___ ein erhöhtes Risiko für Bluthochdruck, Herzinfarkt und Schlafstörungen. Selbst im Schlaf (5) ___ der Körper auf Geräusche mit der Ausschüttung von Stresshormonen. Nach (6) ___ der Weltgesundheitsorganisation gehen in Westeuropa jedes Jahr über eine Million gesunde Lebensjahre durch Verkehrslärm verloren.

Hauptquelle des Lärms ist der Straßenverkehr. Besonders (7) ___ sind Menschen, die an Hauptverkehrsstraßen wohnen. Oft handelt es sich (8) ___ Haushalte mit geringem Einkommen, die sich eine ruhigere Wohnlage nicht leisten können. Lärm ist damit (9) ___ eine Frage der sozialen Gerechtigkeit.

Die Möglichkeiten, Lärm zu (10) ___, sind vielfältig. Flüsterasphalt, Tempo-30-Zonen und Lärmschutzwände können die Belastung spürbar (11) ___. Auch Elektroautos tragen (12) ___ bei, allerdings vor allem bei niedrigen Geschwindigkeiten, da bei höherem Tempo die Rollgeräusche der Reifen überwiegen.

Viele Kommunen (13) ___ jedoch vor hohen Kosten zurück. Zudem stoßen Tempolimits (14) ___ Teilen der Bevölkerung auf Widerstand. Lärmaktionspläne, zu (15) ___ Erstellung die Städte durch EU-Recht verpflichtet sind, bleiben deshalb häufig folgenlos.

Fachleute fordern, Lärmschutz bereits bei der Stadtplanung (16) ___ berücksichtigen. Gebäude könnten so (17) ___ werden, dass Schlafzimmer zur ruhigen Hofseite liegen. Grünflächen (18) ___ zwar den Schall nur wenig, verbessern aber nachweislich das subjektive Wohlbefinden.

Ruhe, so das Fazit vieler Experten, (19) ___ kein Luxus, sondern ein Grundbedürfnis. Wer (20) ___ dauerhaft beraubt wird, kann auf lange (21) ___ krank werden. Die Kosten für Lärmschutz sollten daher im Verhältnis (22) ___ den Folgekosten für das Gesundheitssystem betrachtet werden.""",
 [(["unterschätzt","unterschätzen","unterschätzte","unterschätzend"],"Pasiva: «wird … unterschätzt»."),
  (["sieht","schaut","blickt","guckt"],"«etwas sehen» con acusativo; las demás no rigen objeto directo así."),
  (["wissenschaftlich","wissenschaftliche","Wissenschaft","wissenschaftlichen"],"Adverbio: «wissenschaftlich belegt»."),
  (["trägt","führt","leitet","zieht"],"«ein Risiko tragen» = correr un riesgo."),
  (["reagiert","regiert","agiert","reagieren"],"«auf etwas reagieren»; sujeto singular."),
  (["Schätzungen","Schatzungen","Schätzen","Geschätzte"],"«nach Schätzungen» = según estimaciones."),
  (["betroffen","getroffen","befallen","troffen"],"«betroffen sein» = afectado."),
  (["um","bei","an","mit"],"«es handelt sich um» = se trata de."),
  (["auch","sondern","außer","statt"],"«auch» = también."),
  (["mindern","erinnern","wundern","plündern"],"«Lärm mindern» = reducir."),
  (["verringern","verbessern","vergrößern","verlängern"],"«die Belastung verringern»."),
  (["dazu","damit","dafür","davon"],"«zu etwas beitragen» → «dazu»."),
  (["schrecken","schreien","scheiden","schreiten"],"«vor etwas zurückschrecken» = echarse atrás."),
  (["bei","an","unter","mit"],"«bei jemandem auf Widerstand stoßen»."),
  (["deren","dessen","denen","die"],"Genitivo relativo plural (Pläne): «zu deren Erstellung»."),
  (["zu","mit","um","für"],"«fordern, … zu + infinitivo»."),
  (["angeordnet","angeordnete","anordnen","verordnet"],"Pasiva: «so angeordnet werden» = distribuidos."),
  (["dämpfen","dampfen","kämpfen","stampfen"],"«den Schall dämpfen» = amortiguar."),
  (["sei","seien","seist","seid"],"Estilo indirecto, 3.ª persona singular: «sei»."),
  (["ihrer","ihr","sie","ihnen"],"«jemanden einer Sache berauben» (genitivo): «ihrer» (der Ruhe)."),
  (["Sicht","Seite","Sitte","Sucht"],"«auf lange Sicht» = a largo plazo."),
  (["zu","mit","gegen","von"],"«im Verhältnis zu»."),
 ]),
SC1(11,"Das Gesicht in der Menge",
"""Kameras, die Gesichter in Echtzeit erkennen, sind in einigen Ländern längst (1) ___. In China (2) ___ die Technik in großem Umfang eingesetzt, um Bürger zu überwachen. Auch in Europa wächst das Interesse von Polizei und Sicherheitsbehörden (3) ___ solchen Systemen.

Befürworter argumentieren, Gesichtserkennung könne helfen, Straftäter schneller zu (4) ___ und Anschläge zu verhindern. An Bahnhöfen oder bei Großveranstaltungen ließen sich gesuchte Personen (5) ___ Sekunden aufspüren.

Kritiker halten (6) ___, dass die Technik fehleranfällig sei. Studien haben gezeigt, dass manche Systeme Menschen mit dunkler Hautfarbe (7) ___ falsch zuordnen als Menschen mit heller Haut. Eine Verwechslung kann für die Betroffenen (8) ___ Folgen haben. Grundsätzlicher noch ist der Einwand, dass eine (9) ___ Überwachung des öffentlichen Raums die Freiheit aller einschränke. Wer damit rechnen müsse, auf Schritt und (10) ___ beobachtet zu werden, verhalte sich anders. Menschen würden sich womöglich (11) ___ hüten, an Demonstrationen teilzunehmen.

Die Europäische Union hat dem Einsatz mit ihrer KI-Verordnung (12) ___ gesetzt. Die Echtzeit-Gesichtserkennung durch die Polizei im öffentlichen Raum ist demnach grundsätzlich (13) ___. Ausnahmen gelten jedoch etwa bei der Suche nach Opfern von Entführungen oder (14) ___ Abwehr einer unmittelbaren Terrorgefahr. Bürgerrechtler kritisieren, diese Ausnahmen seien so weit (15) ___, dass sie das Verbot aushöhlen könnten.

Unbestritten ist, dass die Technik (16) ___ fortschreitet. Gesetze, die heute beschlossen werden, müssen deshalb (17) ___ genug sein, um auf künftige Entwicklungen zu reagieren. Entscheidend wird sein, ob es gelingt, ein Gleichgewicht zwischen Sicherheitsinteressen (18) ___ dem Schutz der Grundrechte herzustellen.

Denn eine Gesellschaft, die sich (19) ___ überwacht fühlt, verliert das, (20) ___ sich nur schwer zurückgewinnen lässt: das Vertrauen ihrer Bürger. Über den Einsatz solcher Technologien sollte daher in einer breiten öffentlichen (21) ___ entschieden werden. Nur so lässt sich (22) ___, dass Sicherheit nicht auf Kosten der Freiheit geht.""",
 [(["Alltag","Alltags","Alltage","Allgemein"],"«längst Alltag sein» = algo cotidiano."),
  (["wird","hat","würde","werden"],"Pasiva de presente, sujeto singular: «wird … eingesetzt»."),
  (["an","für","nach","zu"],"«Interesse an etwas»."),
  (["identifizieren","identifiziert","identifiziere","Identität"],"«zu + infinitivo»."),
  (["binnen","seit","ab","um"],"«binnen Sekunden» = en cuestión de segundos."),
  (["dagegen","dafür","darauf","damit"],"«dagegenhalten» = objetar."),
  (["häufiger","häufig","häufigste","häufigere"],"Comparativo con «als»."),
  (["schwerwiegende","schwerwiegend","schwerwiegenden","schwerwiegender"],"Acusativo plural sin artículo: «-e»."),
  (["flächendeckende","flächendeckend","flächendeckenden","flächendeckender"],"Nominativo femenino tras «eine»: «-e»."),
  (["Tritt","Trott","Tritte","Schritt"],"Expresión fija: «auf Schritt und Tritt» = a cada paso."),
  (["davor","dagegen","daran","darauf"],"«sich davor hüten, … zu …» = guardarse de."),
  (["Grenzen","Kanten","Spitzen","Wände"],"«einer Sache Grenzen setzen» = poner límites."),
  (["verboten","verbieten","verbot","Verbot"],"Predicativo: «ist … verboten»."),
  (["zur","zum","in der","um die"],"«zur Abwehr» = para defenderse de (die Abwehr)."),
  (["gefasst","gefasste","fassen","verfasst"],"«weit gefasst» = formulado de manera amplia."),
  (["rasant","rasante","rasanten","Rasanz"],"Adverbio: «rasant fortschreiten»."),
  (["flexibel","flexible","flexiblen","Flexibilität"],"Predicativo con «genug»: sin terminación."),
  (["und","mit","zu","gegen"],"«zwischen A und B»."),
  (["ständig","ständige","Stand","stehend"],"Adverbio: «ständig überwacht»."),
  (["was","das","welches","dass"],"Tras el demostrativo «das» el relativo es «was»."),
  (["Debatte","Debatten","debattieren","Debattierer"],"«in einer … Debatte» (dativo femenino singular)."),
  (["sicherstellen","sichern","versichern","sicher"],"«sicherstellen, dass …» = garantizar."),
 ]),
SC1(12,"Wenn das Wasser knapp wird",
"""Lange galt Deutschland als wasserreiches Land, (1) ___ Trockenheit allenfalls ein Thema für Urlaubsregionen im Süden war. Die Dürresommer der Jahre 2018 bis 2020 haben dieses Bild (2) ___ erschüttert. Wälder litten unter Wassermangel, die Pegel vieler Flüsse (3) ___ auf historische Tiefstände, und in einigen Gemeinden musste die Wasserentnahme eingeschränkt werden.

Fachleute (4) ___ davon aus, dass solche Extremereignisse infolge des Klimawandels häufiger auftreten werden. Zwar ändert sich die jährliche Niederschlagsmenge (5) ___ Prognosen zufolge kaum, doch sie verteilt sich anders über das Jahr. Im Winter regnet es mehr, im Sommer weniger – und wenn es regnet, dann (6) ___ in Form von Starkregen. Solche Niederschläge können vom ausgetrockneten Boden kaum (7) ___ werden.

(8) ___ verschärft sich die Konkurrenz um die knappe Ressource. Landwirtschaft, Industrie und private Haushalte erheben gleichermaßen Anspruch (9) ___. Besonders umstritten sind Fälle, in denen Unternehmen große Mengen Grundwasser (10) ___ dürfen, während Anwohner zum Sparen aufgerufen werden.

Die Bundesregierung hat 2023 eine Nationale Wasserstrategie (11) ___. Sie sieht unter anderem vor, Regeln für die Verteilung von Wasser in (12) ___ festzulegen. Zudem sollen Städte (13) ___ umgebaut werden, dass Regenwasser versickern kann, statt in die Kanalisation zu fließen. Das Konzept der „Schwammstadt“ (14) ___ darauf ab, Wasser wie ein Schwamm zu speichern und bei Hitze wieder abzugeben.

Auch jeder Einzelne kann einen (15) ___ leisten. Der direkte Wasserverbrauch pro Kopf liegt in Deutschland bei rund 125 Litern am Tag. Weit größer ist jedoch der Verbrauch an sogenanntem virtuellem Wasser, (16) ___ in der Herstellung von Lebensmitteln und Konsumgütern steckt. Wer etwa weniger Fleisch isst, (17) ___ seinen Wasserfußabdruck erheblich.

Experten warnen jedoch davor, die Verantwortung allein auf die Verbraucher (18) ___. Entscheidend (19) ___ politische Weichenstellungen, etwa bei der Bewässerung in der Landwirtschaft oder bei den Preisen für industrielle Nutzer. Wasser, das lange als selbstverständlich galt, wird (20) ___ zu einem kostbaren Gut. Ein sorgsamer Umgang (21) ___ ist keine Frage der Zukunft mehr, (22) ___ eine Aufgabe der Gegenwart.""",
 [(["in dem","auf dem","an dem","mit dem"],"«ein Land, in dem …» = en el que."),
  (["nachhaltig","nachhaltige","nachhaltigen","Nachhaltigkeit"],"Adverbio: «nachhaltig erschüttert» = de forma duradera."),
  (["sanken","senkten","sinken","gesunken"],"Pretérito intransitivo como «litten»: «sanken»."),
  (["gehen","nehmen","kommen","sehen"],"«von etwas ausgehen» = partir de la base."),
  (["den","die","der","dem"],"Dativo plural ante «zufolge»: «den Prognosen»."),
  (["häufig","häufige","häufigen","Häufung"],"Adverbio, sin terminación."),
  (["aufgenommen","angenommen","abgenommen","vorgenommen"],"«Wasser aufnehmen» = absorber."),
  (["Dadurch","Dafür","Dagegen","Darunter"],"Consecuencia: «Dadurch» = por ello."),
  (["darauf","daran","dafür","davon"],"«Anspruch auf etwas erheben» = reclamar."),
  (["entnehmen","nehmen","abnehmen","unternehmen"],"«Grundwasser entnehmen» = extraer."),
  (["beschlossen","geschlossen","entschlossen","abgeschlossen"],"«eine Strategie beschließen» = aprobar."),
  (["Mangelsituationen","Mangelsituation","mangelhaft","Mängeln"],"Plural sin artículo tras «in»."),
  (["so","also","sodass","solange"],"«so …, dass …» = de tal manera que."),
  (["zielt","schaut","sieht","kommt"],"«auf etwas abzielen» = tener como objetivo."),
  (["Beitrag","Betrag","Vertrag","Auftrag"],"«einen Beitrag leisten» = contribuir."),
  (["das","der","dem","was"],"Relativo neutro (das Wasser), sujeto."),
  (["verringert","verringern","verringernd","Verringerung"],"Verbo conjugado, 3.ª persona singular."),
  (["abzuwälzen","abzuwählen","abzuwiegen","abzuweichen"],"«Verantwortung auf jemanden abwälzen» = cargarla a otro."),
  (["sind","ist","wird","hat"],"Sujeto plural «Weichenstellungen»: «sind»."),
  (["zunehmend","zunehmende","zunehmenden","zugenommen"],"Adverbio: «zunehmend» = cada vez más."),
  (["damit","darin","dabei","davon"],"«der Umgang mit etwas» → «damit»."),
  (["sondern","aber","doch","also"],"«keine A …, sondern B»."),
 ]),
SC1(13,"Die Kunst des Scheiterns",
"""In Deutschland (1) ___ Scheitern noch immer als Makel. Wer mit einem Unternehmen in die Insolvenz geht, (2) ___ es oft schwer, eine zweite Chance zu bekommen. Im Silicon Valley hingegen wird ein gescheitertes Start-up mitunter (3) ___ wertvolle Erfahrung verbucht.

Psychologen (4) ___ darauf hin, dass der Umgang mit Fehlern bereits in der Kindheit geprägt wird. Kinder, die für jeden Fehler (5) ___ werden, lernen, Risiken zu meiden. Wer hingegen erfährt, dass Irrtümer zum Lernen (6) ___, entwickelt eher die Bereitschaft, Neues auszuprobieren.

Auch in Unternehmen wird zunehmend über eine (7) ___ Fehlerkultur diskutiert. Gemeint ist ein Klima, in (8) ___ Mitarbeiter Fehler offen ansprechen können, ohne Sanktionen befürchten zu müssen. Gerade in Branchen wie der Luftfahrt oder der Medizin, (9) ___ Fehler gravierende Folgen haben können, hat sich dieser Ansatz bewährt. Piloten sind (10) ___ angehalten, auch kleinere Zwischenfälle zu melden, damit andere daraus lernen können.

Allerdings darf Fehlerkultur nicht (11) ___ Gleichgültigkeit verwechselt werden. Es geht nicht darum, Fehler (12) ___ hinzunehmen, sondern sie zu analysieren und künftig zu vermeiden. Statt nach einem Schuldigen zu suchen, sollte man (13) ___ Ursachen fragen.

Ein besonderes Phänomen sind sogenannte Fuckup Nights, bei (14) ___ Gründerinnen und Gründer öffentlich von ihren Misserfolgen erzählen. Was ursprünglich in Mexiko ins Leben (15) ___ wurde, findet inzwischen in zahlreichen Städten weltweit statt. Die Veranstaltungen sollen zeigen, dass Scheitern (16) ___ Teil eines jeden Weges ist. Kritiker merken (17) ___ an, dass hier oft nur diejenigen sprechen, die nach dem Scheitern doch noch Erfolg hatten.

Wirtschaftspolitisch (18) ___ die Frage, wie man Gründern nach einer Pleite den Neustart erleichtern kann. Die EU hat die Mitgliedstaaten verpflichtet, eine Entschuldung von Unternehmern (19) ___ von drei Jahren zu ermöglichen. Ob sich dadurch auch die gesellschaftliche Einstellung (20) ___, bleibt abzuwarten. Denn Gesetze können zwar (21) ___ schaffen, eine Kultur des Vertrauens aber nicht verordnen. Sie entsteht nur dort, (22) ___ Menschen erleben, dass ein Fehler nicht das Ende bedeutet.""",
 [(["gilt","gelten","hält","steht"],"«als etwas gelten» = considerarse."),
  (["hat","macht","ist","wird"],"«es schwer haben» = tenerlo difícil."),
  (["als","wie","zu","für"],"«etwas als … verbuchen» = contabilizar como."),
  (["weisen","zeigen","legen","stellen"],"«auf etwas hinweisen» → «weisen darauf hin»."),
  (["getadelt","tadeln","getadelte","Tadel"],"Pasiva: «getadelt werden» = ser reprendido."),
  (["dazugehören","angehören","zugehören","aufhören"],"«dazugehören» = formar parte."),
  (["konstruktive","konstruktiven","konstruktiver","konstruktiv"],"Acusativo femenino tras «eine»: «-e»."),
  (["dem","der","den","das"],"«das Klima», dativo tras «in»: «in dem»."),
  (["wo","wobei","worin","womit"],"«Branchen, wo …» = donde."),
  (["beispielsweise","beispielhaft","Beispiel","beispiellos"],"«beispielsweise» = por ejemplo."),
  (["mit","für","als","zu"],"«A mit B verwechseln» = confundir."),
  (["achselzuckend","achselzuckende","Achselzucken","achselzuckenden"],"Adverbio: «encogiéndose de hombros»."),
  (["nach den","um die","für die","über die"],"«nach etwas fragen» = preguntar por."),
  (["denen","der","die","deren"],"«bei denen» (die Nights, dativo plural)."),
  (["gerufen","geholt","gebracht","gesetzt"],"«ins Leben rufen» = fundar, crear."),
  (["ein","einen","eines","einem"],"Predicativo en nominativo: «ein Teil ist»."),
  (["allerdings","aller","alle","allem"],"«allerdings» = no obstante."),
  (["stellt sich","setzt sich","legt sich","gibt sich"],"«sich stellt die Frage» = se plantea."),
  (["innerhalb","außerhalb","anstelle","angesichts"],"«innerhalb von drei Jahren»."),
  (["ändert","ändern","geändert","Änderung"],"«sich ändern», 3.ª persona singular al final."),
  (["Rahmenbedingungen","Rahmenbedingung","rahmen","eingerahmt"],"«Rahmenbedingungen schaffen» = crear el marco."),
  (["wo","wohin","woher","wobei"],"«dort, wo …» = allí donde."),
 ]),
]

SPRACH_C1 += [
SC1(14,"Dialekte im Wandel",
"""Ob Bairisch, Schwäbisch oder Plattdeutsch – Dialekte prägen die sprachliche Landschaft Deutschlands seit Jahrhunderten. Doch ihr Gebrauch ist in den letzten Jahrzehnten deutlich (1) ___. Vor allem in Städten wachsen Kinder heute (2) ___ mit Standarddeutsch auf. Die Gründe (3) ___ sind vielfältig.

Zum einen hat die Mobilität (4) ___: Wer für Studium oder Beruf umzieht, passt seine Sprache oft der neuen Umgebung an. Zum anderen galt Dialekt lange als Zeichen (5) ___ Bildung. Eltern sprachen deshalb mit ihren Kindern bewusst Hochdeutsch, (6) ___ ihnen in der Schule keine Nachteile entstünden.

Inzwischen zeichnet sich jedoch ein (7) ___ ab. Sprachwissenschaftler betonen, dass Dialekte keine (8) ___ Form des Deutschen sind, sondern eigenständige Varietäten mit eigener Grammatik. Kinder, die (9) ___ Dialekt als auch Standardsprache beherrschen, profitieren Studien zufolge sogar davon. Sie lernen früh, zwischen verschiedenen Sprachformen zu (10) ___.

Auch in der Popkultur erleben Dialekte eine (11) ___. Bands, die auf Kölsch oder Bairisch singen, (12) ___ ganze Hallen. Regionale Fernsehserien erreichen hohe Einschaltquoten, und manche Unternehmen setzen in der Werbung gezielt (13) ___ Dialekt, um Nähe und Authentizität zu vermitteln.

Dennoch sind viele Dialekte vom Aussterben (14) ___. Die UNESCO (15) ___ mehrere Regionalsprachen in Deutschland als gefährdet ein. Initiativen versuchen, dem Rückgang (16) ___, etwa mit Dialektkursen an Volkshochschulen oder Wörterbüchern im Internet. In einigen Regionen wird Plattdeutsch (17) ___ an Schulen unterrichtet.

Ob solche Maßnahmen den (18) ___ aufhalten können, ist allerdings fraglich. Sprache lebt (19) ___ Gebrauch im Alltag. Wird ein Dialekt nur noch im Kurs gelernt, (20) ___ er zwar bestehen, verliert aber seine Funktion als Alltagssprache. Vielleicht liegt die Zukunft der Dialekte gerade (21) ___, dass sie nicht als Gegensatz zur Standardsprache, sondern als (22) ___ verstanden werden.""",
 [(["zurückgegangen","zurückgekommen","zurückgezogen","zurückgehalten"],"«zurückgehen» = disminuir."),
  (["überwiegend","überwiegende","überwiegenden","überwogen"],"Adverbio: «überwiegend» = mayoritariamente."),
  (["hierfür","hierbei","hiermit","hiervon"],"«Gründe für etwas» → «hierfür»."),
  (["zugenommen","angenommen","abgenommen","aufgenommen"],"«zunehmen» = aumentar; lo que sigue lo confirma."),
  (["mangelnder","mangelnde","mangelndem","mangelnden"],"Genitivo femenino sin artículo: «mangelnder Bildung»."),
  (["damit","weil","obwohl","nachdem"],"Finalidad: «damit ihnen keine Nachteile entstünden»."),
  (["Umdenken","Umdenkens","umdenken","Umgedachtes"],"«ein Umdenken» = un cambio de mentalidad."),
  (["fehlerhafte","fehlerhaft","fehlerhaften","Fehler"],"Acusativo femenino tras «keine»: «-e»."),
  (["sowohl","weder","entweder","nicht nur"],"«sowohl … als auch …»."),
  (["wechseln","wandeln","tauschen","ändern"],"«zwischen A und B wechseln» = alternar."),
  (["Renaissance","Rezession","Resonanz","Reaktion"],"«eine Renaissance erleben» = resurgir."),
  (["füllen","fühlen","fällen","falten"],"«Hallen füllen» = llenar recintos."),
  (["auf","an","in","mit"],"«auf etwas setzen» = apostar por."),
  (["bedroht","bedrängt","bedient","betrieben"],"«vom Aussterben bedroht» = en peligro de extinción."),
  (["stuft","teilt","gibt","setzt"],"«als etwas einstufen» = clasificar como."),
  (["entgegenzuwirken","entgegenzukommen","entgegenzusehen","entgegenzunehmen"],"«einer Sache entgegenwirken» = contrarrestar."),
  (["sogar","sogleich","sofort","soeben"],"«sogar» = incluso."),
  (["Trend","Trends","Trende","trendig"],"«den Trend aufhalten» (acusativo singular)."),
  (["vom","am","im","zum"],"«von etwas leben» = vivir de."),
  (["bleibt","hat","lässt","macht"],"«bestehen bleiben» = seguir existiendo."),
  (["darin","daran","darauf","darum"],"«etwas liegt darin, dass …» = consiste en."),
  (["Ergänzung","Erzeugung","Erhaltung","Ersetzung"],"«nicht als Gegensatz, sondern als Ergänzung» = complemento."),
 ]),
SC1(15,"Teilen statt besitzen",
"""Carsharing, Werkzeugverleih, Kleidertauschbörsen: Die Idee, Dinge zu teilen, statt sie zu (1) ___, hat in den letzten Jahren an Popularität gewonnen. Unter dem Begriff Sharing Economy (2) ___ man Geschäftsmodelle, die den gemeinsamen Gebrauch von Gütern ermöglichen. Befürworter sehen darin einen Weg, Ressourcen zu schonen und (3) ___ Konsum zu reduzieren.

Ein privates Auto steht im Durchschnitt (4) ___ 23 Stunden am Tag still. Würde man es mit anderen teilen, (5) ___ deutlich weniger Fahrzeuge gebraucht. (6) ___ entstünde in den Städten Platz, der heute von parkenden Autos belegt ist.

Die Realität (7) ___ jedoch häufig hinter den Erwartungen zurück. Studien zeigen, dass Carsharing-Angebote in manchen Fällen nicht Autofahrten (8) ___, sondern Fahrten mit Bus und Bahn. Auch Plattformen für Ferienwohnungen, die ursprünglich als Teil der Sharing Economy (9) ___, stehen in der Kritik. Sie haben sich (10) ___ einem lukrativen Geschäft entwickelt, das Wohnraum knapper macht.

Kritiker werfen der Branche vor, unter dem Deckmantel des Teilens (11) ___ kommerzielle Interessen zu verfolgen. Zudem (12) ___ viele Dienste auf Beschäftigte, die als Selbstständige arbeiten und kaum sozial abgesichert sind. Die Frage, ob und (13) ___ solche Arbeitsverhältnisse reguliert werden sollen, beschäftigt inzwischen Gerichte und Gesetzgeber in ganz Europa.

Dennoch wäre es falsch, das Konzept (14) ___ abzulehnen. Vor allem nichtkommerzielle Initiativen, (15) ___ Nachbarn Werkzeuge verleihen oder Lebensmittel weitergeben, stärken den sozialen Zusammenhalt. Ob die Sharing Economy (16) ___ ökologischen Versprechen gerecht wird, hängt stark von der konkreten Ausgestaltung ab.

Entscheidend ist, ob geteilte Güter tatsächlich (17) ___ Anschaffungen ersetzen oder lediglich zusätzlichen Konsum anregen. Wer sein Auto abschafft und (18) ___ auf Carsharing umsteigt, spart Ressourcen. Wer hingegen zusätzlich zum eigenen Wagen gelegentlich (19) ___ Leihwagen nutzt, trägt eher zu mehr Verkehr bei. Die Politik kann (20) ___ Rahmenbedingungen schaffen, die das Teilen attraktiver machen, etwa (21) ___ Stellplätze für Carsharing-Fahrzeuge. Letztlich (22) ___ es aber an den Verbrauchern, ihr Verhalten zu ändern.""",
 [(["besitzen","besetzen","besitzt","Besitz"],"«statt … zu + infinitivo»: «zu besitzen»."),
  (["versteht","steht","besteht","entsteht"],"«unter etwas etwas verstehen» = entender por."),
  (["überflüssigen","überflüssige","überflüssiger","überflüssig"],"Acusativo masculino sin artículo: «überflüssigen Konsum»."),
  (["über","mehr","um","seit"],"«über 23 Stunden» = más de."),
  (["würden","wären","hätten","werden"],"Pasiva en Konjunktiv II: «würden … gebraucht»."),
  (["Zugleich","Zuerst","Zumal","Zuvor"],"«Zugleich» = al mismo tiempo."),
  (["bleibt","steht","liegt","hält"],"«hinter den Erwartungen zurückbleiben» = no cumplirlas."),
  (["ersetzen","versetzen","besetzen","entsetzen"],"«ersetzen» = sustituir."),
  (["galten","hielten","stellten","wiesen"],"«als etwas gelten» = considerarse."),
  (["zu","in","als","an"],"«sich zu etwas entwickeln» = convertirse en."),
  (["vorrangig","vorrangige","vorrangigen","Vorrang"],"Adverbio: «vorrangig» = principalmente."),
  (["setzen","stellen","legen","weisen"],"«auf jemanden setzen» = apoyarse en."),
  (["wie","was","wer","wem"],"«ob und wie …» = si y cómo."),
  (["grundsätzlich","grundsätzliche","Grundsatz","grundsätzlichen"],"Adverbio: «grundsätzlich ablehnen» = rechazar de plano."),
  (["bei denen","die","deren","denen"],"«Initiativen, bei denen …» = en las que."),
  (["ihren","ihrem","ihre","ihrer"],"«einer Sache gerecht werden» (dativo plural): «ihren Versprechen»."),
  (["eigene","eigenen","eigener","eigenes"],"Acusativo plural sin artículo: «eigene Anschaffungen»."),
  (["stattdessen","statt","anstatt","stattgefunden"],"Adverbio: «stattdessen» = en su lugar."),
  (["einen","ein","einem","einer"],"«der Leihwagen» en acusativo: «einen»."),
  (["durchaus","durch","Durchsicht","durchschnittlich"],"«durchaus» = sin duda."),
  (["durch","mit","per","für"],"Medio: «etwa durch Stellplätze»."),
  (["liegt","legt","stellt","setzt"],"«es liegt an jemandem» = depende de alguien."),
 ]),
SC1(16,"Das Museum der Zukunft",
"""Museen verstehen sich traditionell als Orte, an (1) ___ das kulturelle Erbe bewahrt, erforscht und ausgestellt wird. Doch die Digitalisierung (2) ___ sie vor neue Herausforderungen. Immer mehr Häuser machen ihre Sammlungen online (3) ___.

Wer heute ein Gemälde betrachten will, muss dafür nicht mehr (4) ___ nach Amsterdam oder Madrid reisen. Hochauflösende Aufnahmen erlauben es, Details zu erkennen, (5) ___ im Museum selbst kaum sichtbar wären. Kritiker befürchten jedoch, dass virtuelle Angebote den (6) ___ im Museum ersetzen könnten.

Die bisherigen Erfahrungen (7) ___ diese Sorge allerdings nicht. Im Gegenteil: Digitale Angebote wecken (8) ___ Fällen erst das Interesse an einem Besuch. Besonders jüngere Menschen, die mit Museen bislang wenig (9) ___ konnten, lassen sich so erreichen.

Zugleich verändert sich die Rolle der Besucher. Statt Exponate nur passiv zu betrachten, wollen viele (10) ___ werden. Museen reagieren darauf (11) ___ interaktiven Stationen, Mitmachangeboten und Veranstaltungen, die über klassische Führungen hinausgehen. Manche Häuser laden ihr Publikum sogar ein, eigene Geschichten zu Objekten (12) ___.

Eine besondere Debatte (13) ___ sich um Objekte, die in der Kolonialzeit nach Europa gelangten. Viele davon wurden unter fragwürdigen Umständen erworben (14) ___ sogar geraubt. Inzwischen haben mehrere deutsche Museen Kunstwerke an die Herkunftsländer (15) ___. So wurden 2022 zahlreiche Benin-Bronzen in das (16) ___ von Nigeria überführt. Die digitale Dokumentation der Bestände erleichtert dabei die Forschung (17) ___ Herkunft der Objekte.

Trotz aller digitalen Möglichkeiten bleibt die Begegnung mit dem Original für viele (18) ___. Die Aura eines Kunstwerks, (19) ___ der Philosoph Walter Benjamin schrieb, lässt sich auf dem Bildschirm kaum erfahren. Die Zukunft der Museen liegt deshalb wohl nicht im Entweder-oder, (20) ___ in der Verbindung von analogen und digitalen Angeboten. Diese können den Museumsbesuch vorbereiten, (21) ___ und vertiefen. Ersetzen werden sie ihn aber (22) ___ absehbarer Zeit nicht.""",
 [(["denen","die","der","dem"],"«Orte, an denen …» (dativo plural)."),
  (["stellt","setzt","legt","bringt"],"«jemanden vor eine Herausforderung stellen»."),
  (["zugänglich","zugängliche","Zugang","zugänglichen"],"«etwas zugänglich machen»: predicativo sin terminación."),
  (["unbedingt","bedingt","unbedingte","bedingungslos"],"«nicht mehr unbedingt» = ya no necesariamente."),
  (["die","denen","deren","was"],"Relativo sujeto plural (Details)."),
  (["Besuch","Besucher","Besuche","besuchen"],"«den Besuch» (acusativo masculino singular)."),
  (["bestätigen","bestätigt","bestätigend","Bestätigung"],"Sujeto plural «Erfahrungen»: «bestätigen»."),
  (["in vielen","bei vielen","in viele","in vieler"],"«in vielen Fällen» = en muchos casos."),
  (["anfangen","angefangen","anzufangen","Anfang"],"«mit etwas wenig anfangen können» = no sacarle mucho."),
  (["einbezogen","einbezogene","einbeziehen","bezogen"],"Pasiva: «einbezogen werden» = ser implicado."),
  (["mit","an","für","um"],"«mit etwas reagieren»."),
  (["beizutragen","beitragen","beigetragen","Beitrag"],"«einladen, … zu + infinitivo»."),
  (["dreht","wendet","kehrt","richtet"],"«sich um etwas drehen» = girar en torno a."),
  (["oder","aber","sondern","denn"],"«… oder sogar …» = o incluso."),
  (["zurückgegeben","zurückgenommen","zurückgezogen","zurückgehalten"],"«an jemanden zurückgeben» = devolver."),
  (["Eigentum","Eigenschaft","Eigenart","Eigenheit"],"«in das Eigentum überführen» = transferir la propiedad."),
  (["zur","an","mit","bei"],"«Forschung zu etwas» (zu + der Herkunft)."),
  (["unersetzlich","unverzeihlich","unverständlich","unvereinbar"],"«unersetzlich» = insustituible."),
  (["von der","an die","mit der","bei der"],"«von etwas schreiben» → «von der»."),
  (["sondern","aber","doch","oder"],"«nicht A, sondern B»."),
  (["begleiten","begleitet","begleitend","Begleitung"],"Infinitivo en serie tras «können»."),
  (["in","auf","für","zu"],"«in absehbarer Zeit» = a corto plazo."),
 ]),
SC1(17,"Die süße Versuchung",
"""Zucker steckt in weit mehr Lebensmitteln, als viele Verbraucher (1) ___. Neben Süßigkeiten und Limonaden enthalten auch Fertiggerichte, Brot oder Ketchup oft (2) ___ Mengen davon. Die Weltgesundheitsorganisation empfiehlt, (3) ___ als zehn Prozent der täglichen Energie in Form von freiem Zucker aufzunehmen.

In Deutschland liegt der Verbrauch (4) ___ deutlich darüber. Ein hoher Zuckerkonsum (5) ___ als Risikofaktor für Übergewicht, Diabetes und Karies. Besonders problematisch sind gesüßte Getränke, da flüssiger Zucker kaum (6) ___ macht.

Mehrere Länder haben deshalb eine Steuer auf zuckerhaltige Getränke (7) ___. In Großbritannien gilt seit 2018 eine Abgabe, deren Höhe sich (8) ___ Zuckergehalt richtet. Viele Hersteller haben daraufhin die Rezepturen ihrer Getränke (9) ___ und den Zuckergehalt gesenkt.

In Deutschland setzt die Politik bislang (10) ___ auf freiwillige Vereinbarungen mit der Industrie. Kritiker halten diesen Weg für (11) ___. Die bisherigen Reduktionen seien zu gering und beschränkten sich (12) ___ auf Produkte für Kinder. Verbraucherschützer fordern deshalb verbindliche Vorgaben sowie eine verständliche (13) ___ auf der Verpackung.

Der Nutri-Score soll Verbrauchern helfen, Produkte auf einen Blick zu (14) ___. Allerdings (15) ___ ihn nicht alle Hersteller, da seine Nutzung freiwillig ist. Zudem wird kritisiert, dass Süßstoffe, mit (16) ___ manche Hersteller Zucker ersetzen, ebenfalls nicht unbedenklich seien.

Ernährungswissenschaftler betonen, dass es nicht darum gehe, Zucker (17) ___ zu verbannen. Entscheidend sei vielmehr, sich (18) ___ bewusst zu machen, wo er überall enthalten ist. Wer häufiger selbst kocht und auf stark verarbeitete Produkte (19) ___, nimmt automatisch weniger Zucker auf. Auch der Geschmackssinn lässt sich (20) ___: Wer seinen Zuckerkonsum schrittweise reduziert, empfindet viele Lebensmittel nach einigen Wochen bereits als (21) ___ süß. Ganz ohne Genuss muss also niemand (22) ___.""",
 [(["vermuten","vermutet","Vermutung","vermutlich"],"«als viele vermuten» = de lo que muchos suponen."),
  (["beträchtliche","beträchtlich","beträchtlichen","beträchtlicher"],"Acusativo plural sin artículo: «-e»."),
  (["weniger","wenig","wenige","wenigsten"],"Comparativo con «als»."),
  (["allerdings","allenfalls","allesamt","allerorts"],"«allerdings» = sin embargo."),
  (["gilt","hält","steht","liegt"],"«als etwas gelten»."),
  (["satt","satte","sättigen","Sättigung"],"«satt machen» = saciar."),
  (["eingeführt","eingerichtet","eingetragen","eingenommen"],"«eine Steuer einführen» = introducir."),
  (["nach dem","am","zum","vom"],"«sich nach etwas richten» = depender de."),
  (["angepasst","angefasst","angesetzt","angezogen"],"«eine Rezeptur anpassen» = ajustar."),
  (["vor allem","vor allen","von allem","vor alle"],"«vor allem» = sobre todo."),
  (["unzureichend","unzureichende","unzureichender","Unzulänglichkeit"],"«für etwas halten»: predicativo sin terminación."),
  (["weitgehend","weitgehende","Weite","weitläufig"],"Adverbio: «weitgehend» = en gran medida."),
  (["Kennzeichnung","Zeichnung","Kennzeichen","Zeichen"],"«eine Kennzeichnung» (femenino) = etiquetado."),
  (["vergleichen","gleichen","begleichen","ausgleichen"],"«Produkte vergleichen» = comparar."),
  (["verwenden","wenden","verwendet","verschwenden"],"Sujeto plural «Hersteller»: «verwenden»."),
  (["denen","die","deren","welche"],"«mit + dativo plural»: «mit denen»."),
  (["vollständig","vollständige","Vollständigkeit","vollen"],"Adverbio: «vollständig verbannen» = desterrar del todo."),
  (["überhaupt","über","überall","übrig"],"«überhaupt erst» = siquiera."),
  (["verzichtet","verzichten","verzichte","Verzicht"],"«auf etwas verzichten», 3.ª persona singular."),
  (["umgewöhnen","umgehen","umgeben","umgießen"],"«sich umgewöhnen lassen» = reacostumbrarse."),
  (["ausreichend","ausgereicht","ausreichen","ausreichende"],"Adverbio ante «süß»: «ausreichend süß»."),
  (["auskommen","ankommen","umkommen","abkommen"],"«ohne etwas auskommen» = arreglárselas sin."),
 ]),
SC1(18,"Müll im Orbit",
"""Seit dem Start des ersten Satelliten Sputnik im Jahr 1957 hat die Menschheit Tausende Objekte in die Erdumlaufbahn (1) ___. Viele davon sind längst außer (2) ___, kreisen aber weiterhin um den Planeten. Hinzu kommen unzählige Trümmerteile, die (3) ___ Explosionen und Zusammenstößen entstanden sind.

Nach (4) ___ der Europäischen Weltraumorganisation ESA befinden sich mehr als eine Million Teile mit einer Größe von über einem Zentimeter im Orbit. Was harmlos klingt, (5) ___ eine ernste Gefahr dar. Wegen der hohen Geschwindigkeit können selbst kleine Partikel Satelliten (6) ___ beschädigen. Die Internationale Raumstation musste bereits mehrfach Ausweichmanöver (7) ___.

Fachleute warnen vor einer Kettenreaktion, (8) ___ als Kessler-Syndrom bekannt ist. Dabei (9) ___ jeder Zusammenstoß weitere Trümmer, die ihrerseits neue Kollisionen verursachen. Im schlimmsten Fall könnten bestimmte Umlaufbahnen für Jahrzehnte (10) ___ werden.

Mit dem Aufbau großer Satellitennetzwerke für das Internet (11) ___ sich das Problem zusätzlich. Allein ein einziges Unternehmen betreibt (12) ___ mehrere tausend Satelliten. Astronomen klagen zudem (13) ___, dass die Lichtspuren der Satelliten ihre Beobachtungen stören.

Bislang gibt es kaum verbindliche internationale Regeln (14) ___ Vermeidung von Weltraumschrott. Die bestehenden Richtlinien empfehlen lediglich, ausgediente Satelliten innerhalb (15) ___ Frist aus ihrer Umlaufbahn zu entfernen. Ob sich die Betreiber daran halten, (16) ___ kaum überprüft. Mehrere Raumfahrtagenturen arbeiten deshalb an Technologien, mit (17) ___ sich Trümmer gezielt einfangen und entsorgen lassen.

Solche Missionen sind allerdings technisch (18) ___ und teuer. Zudem stellt sich die Frage, wer für (19) ___ Kosten aufkommen soll. Experten sind sich einig, dass Vermeidung günstiger ist (20) ___ Beseitigung. Der Weltraum ist eine gemeinsame (21) ___ der Menschheit – und sollte auch so behandelt werden. Andernfalls droht (22) ___ künftigen Generationen ein Orbit, der kaum noch nutzbar ist.""",
 [(["befördert","gefördert","gefordert","verfordert"],"«in die Umlaufbahn befördern» = transportar."),
  (["Betrieb","Betriebe","Betriebs","Antrieb"],"«außer Betrieb» = fuera de servicio."),
  (["bei","mit","an","zu"],"«bei Explosionen entstehen» = en, durante."),
  (["Angaben","Angabe","Ansagen","Abgaben"],"«nach Angaben + genitivo» = según datos de."),
  (["stellt","setzt","legt","gibt"],"«eine Gefahr darstellen» = suponer un peligro."),
  (["schwer","schwere","schwerer","Schwere"],"Adverbio: «schwer beschädigen»."),
  (["fliegen","führen","leisten","treiben"],"«Manöver fliegen» = realizar maniobras de vuelo."),
  (["die","der","welches","deren"],"Relativo sujeto femenino (die Kettenreaktion)."),
  (["erzeugt","zeugt","bezeugt","überzeugt"],"«erzeugen» = generar."),
  (["unbrauchbar","unbrauchbare","brauchbar","Unbrauchbarkeit"],"Predicativo: «unbrauchbar werden» = quedar inservible."),
  (["verschärft","verschärfen","schärft","Verschärfung"],"«sich verschärfen», sujeto singular."),
  (["inzwischen","zwischen","dazwischen","zwischendurch"],"«inzwischen» = ya, a estas alturas."),
  (["darüber","darauf","daran","davon"],"«über etwas klagen» = quejarse de."),
  (["zur","zum","in die","an die"],"«Regeln zur Vermeidung» (zu + der)."),
  (["einer bestimmten","einem bestimmten","eine bestimmte","einer bestimmte"],"«innerhalb + genitivo femenino»: «einer bestimmten Frist»."),
  (["wird","ist","hat","würde"],"Pasiva de presente: «wird … überprüft»."),
  (["denen","die","deren","dem"],"«mit + dativo plural»: «mit denen»."),
  (["anspruchsvoll","anspruchsvolle","anspruchsvoller","Anspruch"],"Predicativo tras «sein»: sin terminación."),
  (["die","den","der","dem"],"«für die Kosten» (acusativo plural)."),
  (["als","wie","dann","gegen"],"Comparativo: «günstiger als»."),
  (["Ressource","Ressourcen","Ressort","Rezession"],"«eine gemeinsame Ressource» (singular)."),
  (["den","die","der","dem"],"Dativo plural: «den künftigen Generationen droht …»."),
 ]),
SC1(19,"Bus und Bahn auf dem Land",
"""Seit Mai 2023 können Fahrgäste mit dem Deutschlandticket bundesweit den Nahverkehr (1) ___. Das Angebot (2) ___ sich großer Beliebtheit: Millionen Menschen haben es abonniert. Der Preis lag anfangs bei 49 Euro im Monat und ist seitdem (3) ___ gestiegen.

Vor allem Pendler in Ballungsräumen profitieren (4) ___. Für viele Menschen auf dem Land hingegen bleibt das Ticket (5) ___ wertlos. Denn was nützt eine günstige Fahrkarte, (6) ___ der Bus nur zweimal am Tag fährt?

Der ländliche Raum (7) ___ seit Jahrzehnten unter einem ausgedünnten Angebot. Viele Bahnstrecken wurden (8) ___ der Jahrzehnte stillgelegt, Buslinien eingestellt. Wer kein Auto besitzt, ist in vielen Dörfern (9) ___ Hilfe von Nachbarn oder Verwandten angewiesen.

Verschiedene Modellprojekte (10) ___, die Lücke zu schließen. Rufbusse etwa fahren nicht nach festem Fahrplan, sondern (11) ___ Bedarf. Fahrgäste melden ihre Fahrt per App oder Telefon an, und ein Algorithmus (12) ___ die Route. Erste Erfahrungen (13) ___ darauf hin, dass solche Angebote gut angenommen werden.

Das Problem ist die (14) ___. Bund und Länder streiten seit Langem darüber, wer die Kosten für das Deutschlandticket (15) ___. Gleichzeitig fehlt vielerorts das Geld, um das Angebot (16) ___ auszubauen. Kritiker bemängeln, dass ein günstiger Fahrpreis wenig bringe, (17) ___ nicht zugleich in Strecken, Fahrzeuge und Personal investiert werde.

Verkehrsforscher betonen, dass die Verkehrswende auf dem Land andere (18) ___ erfordere als in der Stadt. Statt jedes Dorf an die Bahn (19) ___, gehe es darum, Bus, Bahn, Rad und Carsharing intelligent zu verknüpfen. Mobilitätsstationen, an (20) ___ man vom Rufbus aufs Leihrad umsteigen kann, sind ein Beispiel dafür. Ob solche Konzepte die Abhängigkeit vom Auto (21) ___ verringern können, wird sich erst zeigen, (22) ___ sie flächendeckend umgesetzt werden.""",
 [(["nutzen","Nutzen","genutzt","nutzend"],"Infinitivo tras «können»."),
  (["erfreut","freut","befreit","erfreuen"],"«sich großer Beliebtheit erfreuen» = gozar de popularidad."),
  (["mehrfach","mehrfache","mehrfacher","Mehrheit"],"Adverbio: «mehrfach» = varias veces."),
  (["davon","dafür","damit","darüber"],"«von etwas profitieren»."),
  (["weitgehend","weitgehende","weitgehenden","Weite"],"Adverbio: «weitgehend» = en gran medida."),
  (["wenn","als","ob","damit"],"Condición: «wenn der Bus nur zweimal fährt»."),
  (["leidet","leitet","lädt","leistet"],"«unter etwas leiden» = sufrir."),
  (["im Laufe","mit Laufe","zum Laufe","am Laufe"],"«im Laufe + genitivo» = a lo largo de."),
  (["auf die","an die","für die","mit der"],"«auf etwas angewiesen sein»."),
  (["versuchen","besuchen","untersuchen","aufsuchen"],"«versuchen, … zu …» = intentar."),
  (["nach","um","für","aus"],"«nach Bedarf» = según demanda."),
  (["berechnet","rechnet","verrechnet","abgerechnet"],"«eine Route berechnen» = calcular."),
  (["deuten","zeigen","schauen","sehen"],"«auf etwas hindeuten» = apuntar a."),
  (["Finanzierung","Finanzen","finanziell","Finanzamt"],"«die Finanzierung» (femenino singular)."),
  (["trägt","tragen","getragen","Träger"],"«die Kosten tragen», sujeto «wer»: «trägt»."),
  (["nennenswert","nennenswerte","nennenswerten","Nennwert"],"Adverbio: «nennenswert ausbauen» = de forma significativa."),
  (["solange","sobald","sodass","sowie"],"«solange … nicht» = mientras no."),
  (["Lösungen","Losungen","Löschungen","Lösung"],"«andere Lösungen» (plural sin artículo)."),
  (["anzubinden","anbinden","angebunden","Anbindung"],"«statt … zu + infinitivo»."),
  (["denen","die","der","deren"],"«an denen» (Stationen, dativo plural)."),
  (["spürbar","spürbare","Spur","spürbaren"],"Adverbio: «spürbar verringern»."),
  (["wenn","als","ob","bis"],"«erst, wenn …» = solo cuando."),
 ]),
SC1(20,"Lachen als Medizin?",
"""Lachen gilt als die beste (1) ___. Doch was ist (2) ___ dran an dieser Volksweisheit? Forscher haben sich in den vergangenen Jahrzehnten intensiv (3) ___ beschäftigt, was beim Lachen im Körper geschieht.

Beim Lachen werden zahlreiche Muskeln (4) ___, die Atmung vertieft sich und der Puls steigt kurzzeitig an. Anschließend stellt sich ein Gefühl der Entspannung (5) ___. Zudem (6) ___ Studien darauf hin, dass Lachen die Ausschüttung von Stresshormonen verringert.

(7) ___ man die Ergebnisse jedoch genauer, zeigt sich ein differenziertes Bild. Viele Untersuchungen beruhen auf kleinen Stichproben, und ein ursächlicher Zusammenhang (8) ___ Lachen und Gesundheit ist schwer nachzuweisen. Es ist durchaus denkbar, dass gesunde Menschen einfach mehr lachen – und nicht (9) ___.

Unbestritten ist dagegen die soziale (10) ___ des Lachens. Studien zufolge lachen Menschen in Gesellschaft (11) ___ häufiger als allein. Lachen (12) ___ Zugehörigkeit, entschärft Konflikte und stärkt Bindungen. Es ist (13) ___ ein uraltes Kommunikationsmittel, das schon lange vor der Sprache entstanden sein dürfte. Auch Menschenaffen geben beim Spielen (14) ___ von sich, die dem menschlichen Lachen ähneln.

Diese Erkenntnisse (15) ___ man sich inzwischen auch in der Therapie zunutze. Klinikclowns besuchen Kinder im Krankenhaus, um ihnen den Aufenthalt zu (16) ___. Beim sogenannten Lachyoga wird das Lachen zunächst künstlich (17) ___, bis es in echtes Lachen übergeht. Der Körper, so die Annahme, (18) ___ dabei nicht zwischen echtem und gespieltem Lachen.

Ob Lachen tatsächlich (19) ___ verlängert, ist wissenschaftlich nicht belegt. Sicher ist aber, dass es die Lebensqualität (20) ___ kann. Und (21) ___ es nichts kostet und keine Nebenwirkungen hat, spricht wenig dagegen, öfter einmal (22) ___ Herzen zu lachen.""",
 [(["Medizin","Mediziner","medizinisch","Medikamenten"],"«die beste Medizin» (femenino singular)."),
  (["eigentlich","eigen","eigentümlich","Eigentum"],"«Was ist eigentlich dran?» = ¿qué hay de cierto?"),
  (["damit","darüber","dafür","davon"],"«sich mit etwas beschäftigen» → «damit»."),
  (["aktiviert","aktivieren","aktiv","Aktivität"],"Pasiva: «werden … aktiviert»."),
  (["ein","an","auf","aus"],"«sich einstellen» = aparecer (una sensación)."),
  (["deuten","zeigen","sehen","stellen"],"«auf etwas hindeuten» → «deuten darauf hin»."),
  (["Betrachtet","Betrachte","Betrachten","Betrachtung"],"Condicional sin «wenn»: «Betrachtet man …»."),
  (["zwischen","unter","mit","von"],"«ein Zusammenhang zwischen A und B»."),
  (["umgekehrt","umgekehrte","Umkehr","umgekehrten"],"«und nicht umgekehrt» = y no al revés."),
  (["Funktion","Fiktion","Fraktion","Funktionen"],"«die soziale Funktion» (singular)."),
  (["deutlich","deutliche","deutlichen","Deutlichkeit"],"Adverbio ante comparativo: «deutlich häufiger»."),
  (["signalisiert","signalisieren","Signal","signalisierend"],"Verbo conjugado, sujeto «Lachen»."),
  (["gewissermaßen","gewissenhaft","Gewissen","gewissenlos"],"«gewissermaßen» = en cierto modo."),
  (["Laute","Leute","Läute","laut"],"«Laute von sich geben» = emitir sonidos."),
  (["macht","nimmt","gibt","setzt"],"«sich etwas zunutze machen» = aprovechar."),
  (["erleichtern","leichtern","erleichtert","Erleichterung"],"«um … zu + infinitivo»."),
  (["herbeigeführt","herbeigeführte","herbeiführen","geführt"],"Pasiva: «wird … herbeigeführt» = se provoca."),
  (["unterscheide","entscheide","scheide","verscheide"],"«zwischen A und B unterscheiden»; Konjunktiv I en estilo indirecto."),
  (["das Leben","die Leben","dem Leben","des Lebens"],"Acusativo: «das Leben verlängern»."),
  (["verbessern","verbessert","verbesserte","Verbesserung"],"Infinitivo tras «kann»."),
  (["da","denn","deshalb","damit"],"Causa antepuesta con verbo al final: «da es nichts kostet»."),
  (["von","aus","mit","zu"],"«von Herzen lachen» = reír de corazón."),
 ]),
]
