# Goethe B2 · Lesen · prácticas por Teil (20 por Teil), contenido propio distinto de los Modellsätze.
# T1 foro con 4 personas a–d (9 ítems + ejemplo) · T2 texto con huecos 10–15 y frases a–h · T3 texto largo, 6 a/b/c
# T4 comentarios 22–27 y afirmaciones a–h · T5 títulos a–h para §28–30.
from pbase import *
A4=list("abcd"); A8=list("abcdefgh")
def T1(k,tema,pers,bsp,its):
    assert len(pers)==4 and len(its)==9
    tx="\n\n".join("%s · %s\n%s"%(l,nm,t) for l,(nm,t) in zip(A4,pers))
    return P("goethe","B2","lesen",1,k,18,L.teil("Teil 1","Sie lesen in einem Forum Beiträge zum Thema „"+tema+"“. Auf welche der vier Personen (a–d) treffen die Aussagen 1 bis 9 zu? Die Personen können mehrmals gewählt werden.",
        [L.it(p,A4,A4.index(c),e) for p,c,e in its],texto=tx,beispiel=L.it(bsp[0],A4,A4.index(bsp[1]),"")))
def T2(k,tit,txt,frases,its):
    assert len(frases)==8 and len(its)==6 and len({c for c,_ in its})==6
    for n in range(10,16): assert txt.count("(%d) ___"%n)==1,(k,n)
    return P("goethe","B2","lesen",2,k,12,L.teil("Teil 2","Lesen Sie den Text. Welche Sätze a bis h passen in die Lücken 10 bis 15? Zwei Sätze passen nicht.",
        [L.it("Lücke %d"%(10+n),A8,A8.index(c),e) for n,(c,e) in enumerate(its)],
        texto=tit+"\n\n"+txt.strip()+"\n\n\n"+"\n".join("%s  %s"%(l,f) for l,f in zip(A8,frases))))
def T3(k,tit,txt,its):
    assert len(its)==6
    return P("goethe","B2","lesen",3,k,15,L.teil("Teil 3","Lesen Sie den Text und die Aufgaben 16 bis 21. Welche Antwort ist richtig?",
        [L.baraja(p,o,0,e,k*1000+300+n) for n,(p,o,e) in enumerate(its)],texto=tit+"\n\n"+txt.strip()))
def T4(k,tema,aus,bsp,its):
    bn,btx,bl=bsp; assert len(aus)==8 and len(its)==6
    L4=[l for l in A8 if l!=bl]; cs=[c for _,_,c,_ in its]; assert len(set(cs))==6 and bl not in cs
    tx="Aussagen\n"+"\n".join("%s  %s"%(l,a) for l,a in zip(A8,aus))+"\n\nBeispiel · "+bn+"\n"+btx+"".join("\n\n%d · %s\n%s"%(22+n,nm,t) for n,(nm,t,c,e) in enumerate(its))
    return P("goethe","B2","lesen",4,k,12,L.teil("Teil 4","Sie lesen in einer Zeitung Kommentare zum Thema „"+tema+"“. Welche Aussage a bis h passt zu welchem Kommentar 22 bis 27? Eine Aussage passt nicht. Die Aussage aus dem Beispiel können Sie nicht mehr wählen.",
        [L.it(nm.split(",")[0],L4,L4.index(c),e) for nm,t,c,e in its],texto=tx,beispiel=L.it(bn.split(",")[0],[bl],0,"")))
def T5(k,ctx,ues,tit,bsp,its):
    btx,bl=bsp; assert len(ues)==8 and len(its)==3
    L5=[l for l in A8 if l!=bl]; cs=[c for _,c,_ in its]; assert len(set(cs))==3 and bl not in cs
    tx="Überschriften\n"+"\n".join("%s  %s"%(l,u) for l,u in zip(A8,ues))+"\n\n"+tit+"\n\n§ 0 (Beispiel)\n"+btx+"".join("\n\n§ %d\n%s"%(28+n,t) for n,(t,c,e) in enumerate(its))
    return P("goethe","B2","lesen",5,k,8,L.teil("Teil 5","Sie lesen "+ctx+". Welche Überschrift a bis h passt zu welchem Paragrafen 28 bis 30? Vier Überschriften passen nicht. Die Überschrift aus dem Beispiel können Sie nicht mehr wählen.",
        [L.it("§ %d"%(28+n),L5,L5.index(c),e) for n,(t,c,e) in enumerate(its)],texto=tx,beispiel=L.it("§ 0",[bl],0,"")))
PRACTICAS=[]
PRACTICAS+=[
T1(1,"Ein Jahr Auszeit vom Beruf",[
 ("Kerstin","Nach zwölf Jahren als Projektleiterin war ich völlig ausgebrannt. Mein Arbeitgeber hat mir ein Sabbatjahr ermöglicht, allerdings ohne Gehalt. Ich hatte jahrelang gespart und bin mit meinem Mann durch Südamerika gereist. Rückblickend war es die beste Entscheidung meines Lebens. Seit ich zurück bin, arbeite ich nur noch dreißig Stunden pro Woche, weil ich gemerkt habe, dass mir Zeit wichtiger ist als Geld."),
 ("Holger","Eine Auszeit klingt romantisch, aber man sollte die Folgen nicht unterschätzen. Ich habe mir vor drei Jahren ein halbes Jahr freigenommen, um ein Haus zu renovieren. Als ich zurückkam, war meine Stelle mit jemand anderem besetzt, und ich musste in eine andere Abteilung wechseln. Finanziell hat es uns auch lange belastet. Ich würde es nicht wieder tun."),
 ("Mareike","Ich habe meine Auszeit genutzt, um mich beruflich neu zu orientieren. Zehn Jahre lang war ich Bankkauffrau, obwohl mich Zahlen nie wirklich interessiert haben. Während des Jahres habe ich Praktika in einer Gärtnerei und in einem Kindergarten gemacht. Heute mache ich eine Ausbildung zur Erzieherin. Meine Eltern finden das unvernünftig, aber ich bin endlich zufrieden."),
 ("Jürgen","Als Selbstständiger ist ein Sabbatjahr praktisch unmöglich. Wenn ich ein Jahr weg bin, sind meine Kunden weg. Ich mache deshalb jedes Jahr vier Wochen am Stück Urlaub, ohne Handy und ohne E-Mails. Meine Kunden wissen das und planen entsprechend. Für mich ist das eine gute Lösung, auch wenn ich manchmal neidisch auf Freunde bin, die länger reisen können.")],
 ("Wer hat während der Auszeit einen anderen Beruf kennengelernt?","c"),
 [("Wer hatte nach der Rückkehr eine andere Position im Betrieb?","b","Holger tuvo que cambiar de departamento."),
  ("Wer hat das Geld für die Auszeit vorher zurückgelegt?","a","Kerstin ahorró durante años."),
  ("Wer erzählt, dass die Familie die Entscheidung kritisch sieht?","c","Los padres de Mareike."),
  ("Wer hat in seiner Auszeit handwerklich gearbeitet?","b","Renovó una casa."),
  ("Wer meint, dass eine lange Pause in seiner Situation nicht möglich ist?","d","Jürgen es autónomo."),
  ("Wer arbeitet seit der Auszeit weniger Stunden?","a","Treinta horas."),
  ("Wer ist während der Auszeit nicht allein gereist?","a","Con su marido."),
  ("Wer bereut die Auszeit?","b","No lo repetiría."),
  ("Wer ist im Urlaub für niemanden erreichbar?","d","Sin móvil ni correo.")]),
T1(2,"Kinder und Taschengeld",[
 ("Yvonne","Unsere Kinder bekommen kein festes Taschengeld. Wenn sie etwas brauchen, sprechen wir darüber und entscheiden gemeinsam. So vermeiden wir, dass sie ihr Geld für Unsinn ausgeben. Meine Schwester findet das zu streng, aber bisher funktioniert es gut, und die Kinder beschweren sich selten."),
 ("Malte","Ich halte Taschengeld für unverzichtbar. Kinder lernen nur durch eigene Fehler, mit Geld umzugehen. Mein Sohn hat mit acht sein ganzes Monatsgeld am ersten Tag für Süßigkeiten ausgegeben und danach drei Wochen lang nichts mehr gehabt. Seitdem plant er viel besser. Inzwischen spart er sogar für eine Spielkonsole."),
 ("Derya","Bei uns gibt es Taschengeld, aber die Kinder müssen dafür im Haushalt helfen: Müll rausbringen, Spülmaschine ausräumen, den Hund ausführen. Ich finde, so lernen sie, dass Geld nicht vom Himmel fällt. Eine Freundin, die Pädagogin ist, hält das allerdings für falsch. Sie meint, Hilfe in der Familie sollte selbstverständlich sein."),
 ("Rainer","Als Großvater beobachte ich das Thema mit einem gewissen Abstand. Meine Enkel bekommen von ihren Eltern Taschengeld, und ich lege jeden Monat einen kleinen Betrag auf ein Sparbuch für sie. Früher bekamen wir so etwas gar nicht. Wir haben in den Ferien auf Bauernhöfen gearbeitet, um uns etwas zu kaufen.")],
 ("Wer verbindet Taschengeld mit Aufgaben zu Hause?","c"),
 [("Wer entscheidet zusammen mit den Kindern über Ausgaben?","a","Yvonne lo habla con ellos."),
  ("Wer erzählt von einem Fehler, aus dem ein Kind gelernt hat?","b","Las golosinas."),
  ("Wer spart Geld für die Kinder?","d","Rainer, libreta de ahorro."),
  ("Wer musste als Kind selbst Geld verdienen?","d","Trabajaba en granjas."),
  ("Wessen Vorgehen wird von einer Verwandten kritisiert?","a","Su hermana lo ve muy estricto."),
  ("Wessen Kind legt Geld für einen größeren Wunsch zurück?","b","La consola."),
  ("Wer berichtet von einer Expertenmeinung, die der eigenen widerspricht?","c","La amiga pedagoga."),
  ("Wer sieht das Thema aus der Sicht einer anderen Generation?","d","Como abuelo."),
  ("Wer möchte verhindern, dass Kinder Geld verschwenden?","a","Evitar tonterías.")]),
T1(3,"Leben ohne eigenes Auto",[
 ("Bastian","Vor zwei Jahren haben wir unser Auto abgeschafft, weil es die meiste Zeit nur auf der Straße stand. Seitdem nutzen wir Carsharing und für Urlaube einen Mietwagen. Wir sparen dadurch mehrere hundert Euro im Monat. Am Anfang war es ungewohnt, jede Fahrt zu planen, aber inzwischen vermissen wir nichts."),
 ("Gudrun","Auf dem Land, wo ich wohne, wäre ein Leben ohne Auto eine Katastrophe. Der Bus fährt dreimal am Tag, der nächste Supermarkt ist acht Kilometer entfernt. Die Leute in der Stadt, die uns erklären, wir sollten aufs Auto verzichten, haben keine Ahnung von unserem Alltag."),
 ("Selin","Ich habe nie einen Führerschein gemacht und vermisse auch nichts. In der Stadt komme ich mit Fahrrad und Straßenbahn überall hin. Nur wenn ich meine Eltern im Schwarzwald besuche, wird es kompliziert. Dann holt mich mein Vater am Bahnhof ab. Das ist mir manchmal unangenehm, weil er schon über siebzig ist."),
 ("Frank","Ich habe mein Auto verkauft und mir ein Lastenrad gekauft. Damit bringe ich die Kinder in den Kindergarten und erledige den Wocheneinkauf. Die Nachbarn haben anfangs gelacht, jetzt haben schon drei Familien in unserer Straße eins. Im Winter ist es allerdings manchmal hart, wenn es regnet und kalt ist.")],
 ("Wer hat noch nie selbst ein Auto gefahren?","c"),
 [("Wer leiht sich für längere Reisen ein Auto?","a","Coche de alquiler en vacaciones."),
  ("Wer fühlt sich von Menschen aus der Stadt missverstanden?","b","No conocen su vida."),
  ("Wer braucht für bestimmte Besuche Hilfe von der Familie?","c","Su padre la recoge."),
  ("Wer hat andere Menschen zum Nachmachen gebracht?","d","Tres familias."),
  ("Wer nennt finanzielle Vorteile?","a","Ahorran cientos de euros."),
  ("Wer hat kaum Alternativen zum Auto?","b","Bus tres veces al día."),
  ("Wer musste sich erst an die neue Situation gewöhnen?","a","Planificar cada viaje."),
  ("Wer transportiert Kinder ohne Auto?","d","Bicicleta de carga."),
  ("Wer findet das Wetter manchmal problematisch?","d","Invierno.")]),
T1(4,"Digitale Medien im Unterricht",[
 ("Annette","Als Lehrerin an einem Gymnasium arbeite ich seit drei Jahren mit Tablets. Die Schüler können Texte gemeinsam bearbeiten und Videos zu ihren Projekten drehen. Was mir Sorgen macht: Viele können kaum noch mit der Hand schreiben. Deshalb lasse ich Aufsätze weiterhin auf Papier schreiben."),
 ("Moritz","Ich bin siebzehn und finde, dass meine Schule digital völlig hinterherhängt. Wir haben zwar ein Whiteboard, aber das funktioniert meistens nicht. Und die Lehrer wissen oft selbst nicht, wie man es bedient. Zu Hause lerne ich viel mit Erklärvideos im Internet, die sind oft besser als der Unterricht."),
 ("Christine","Mein Sohn ist in der dritten Klasse und hat seit diesem Jahr ein eigenes Tablet von der Schule. Ich bin skeptisch. Er sitzt ohnehin schon zu viel vor Bildschirmen. Im Elternrat haben wir durchgesetzt, dass die Geräte in der Schule bleiben und nicht mit nach Hause genommen werden."),
 ("Helmut","Ich habe vierzig Jahre unterrichtet, bevor ich in Rente ging. Jede Generation hatte ihre neue Technik, die angeblich alles verändern sollte: erst das Fernsehen, dann der Computer. Am Ende kommt es immer auf den Lehrer an. Ein guter Lehrer begeistert mit Kreide genauso wie mit einem Tablet.")],
 ("Wer arbeitet nicht mehr an einer Schule?","d"),
 [("Wer besteht darauf, dass auch mit der Hand geschrieben wird?","a","Redacciones en papel."),
  ("Wer bemängelt die fehlenden Kenntnisse der Lehrkräfte?","b","No saben manejarlo."),
  ("Wer hat eine Regel an der Schule mitbestimmt?","c","Consejo de padres."),
  ("Wer meint, dass die Person des Lehrers entscheidend ist?","d","Tiza o tablet."),
  ("Wer lernt außerhalb der Schule mit Videos?","b","Vídeos explicativos."),
  ("Wer befürchtet, dass Kinder zu viel Zeit am Bildschirm verbringen?","c","Ya pasa demasiado."),
  ("Wer erinnert daran, dass es früher ähnliche Erwartungen gab?","d","Televisión, ordenador."),
  ("Wer nutzt digitale Geräte für gemeinsame Arbeit?","a","Editar textos juntos."),
  ("Wer berichtet von technischen Problemen?","b","La pizarra no funciona.")]),
T1(5,"Zusammenleben mit den Nachbarn",[
 ("Lena","In unserem Haus wohnen zwölf Parteien, und wir haben eine Chatgruppe gegründet. Dort leihen wir uns Werkzeug, informieren über Pakete oder organisieren das jährliche Hoffest. Seitdem kenne ich fast alle Nachbarn mit Namen. Nur ein älterer Herr macht nicht mit, weil er kein Smartphone hat. Ihm stecken wir die Infos in den Briefkasten."),
 ("Ralf","Ich hatte jahrelang Streit mit meinem Nachbarn wegen seiner Hecke, die mir das Licht nahm. Wir haben sogar einen Anwalt eingeschaltet. Am Ende hat ein Schlichter vermittelt, und wir haben einen Kompromiss gefunden. Freunde werden wir nicht mehr, aber wir grüßen uns wieder."),
 ("Pınar","Als ich vor zwei Jahren eingezogen bin, habe ich mich bei allen Nachbarn mit selbst gebackenem Kuchen vorgestellt. Viele waren überrascht, weil das in Deutschland nicht so üblich ist. Inzwischen passen wir gegenseitig auf unsere Kinder auf, und ich habe zwei richtige Freundinnen im Haus gefunden."),
 ("Werner","Ich lebe seit vierzig Jahren in derselben Wohnung. Früher kannte man jeden im Haus, heute ziehen ständig Leute ein und aus. Viele junge Leute grüßen nicht einmal. Ich bedaure das sehr, denn gerade als alter Mensch braucht man manchmal Hilfe, zum Beispiel beim Tragen der Einkäufe.")],
 ("Wer hat Nachbarn mit einem Geschenk kennengelernt?","c"),
 [("Wer nutzt eine digitale Möglichkeit, um mit Nachbarn zu kommunizieren?","a","Grupo de chat."),
  ("Wer hatte einen ernsten Konflikt mit einem Nachbarn?","b","La seta."),
  ("Wer bemerkt, dass sich die Hausgemeinschaft verändert hat?","d","Mucha gente nueva."),
  ("Wer hat dank der Nachbarn neue Freundschaften geschlossen?","c","Dos amigas."),
  ("Wer erwähnt eine Lösung durch eine dritte Person?","b","Mediador."),
  ("Wer achtet darauf, dass niemand ausgeschlossen wird?","a","Buzón para el señor mayor."),
  ("Wer wünscht sich mehr Unterstützung im Alltag?","d","Ayuda con la compra."),
  ("Wer hat mit den Nachbarn Kinderbetreuung organisiert?","c","Cuidan de los niños."),
  ("Wer hat für einen Streit professionelle Hilfe gesucht?","b","Un abogado.")]),
]
PRACTICAS+=[
T1(6,"Lebenslanges Lernen",[
 ("Ilse","Mit 68 habe ich angefangen, an der Universität Kunstgeschichte als Gasthörerin zu studieren. Die jungen Studenten waren anfangs etwas irritiert, aber inzwischen fragen sie mich oft nach meiner Meinung. Prüfungen muss ich keine schreiben, das genieße ich sehr."),
 ("Tarek","Mein Arbeitgeber bezahlt jedes Jahr eine Weiterbildung. Letztes Jahr habe ich einen Kurs in Projektmanagement gemacht und wurde danach befördert. Ohne diese Kurse wäre ich in meinem Beruf längst nicht mehr auf dem neuesten Stand, denn die Technik ändert sich ständig."),
 ("Sabrina","Ich würde gern eine Fremdsprache lernen, aber mit zwei kleinen Kindern und einem Vollzeitjob fehlt mir einfach die Zeit. Ich habe es mit einer App versucht, aber nach zwei Wochen aufgegeben. Vielleicht klappt es, wenn die Kinder größer sind."),
 ("Volker","Ich halte nicht viel von all diesen Kursen. Das meiste habe ich im Beruf gelernt, durch Erfahrung und durch ältere Kollegen. Jetzt gebe ich mein Wissen an unsere Auszubildenden weiter. Das ist für mich die beste Form des Lernens.")],
 ("Wer lernt, ohne Prüfungen ablegen zu müssen?","a"),
 [("Wer hat durch eine Weiterbildung beruflich Karriere gemacht?","b","Ascenso."),
  ("Wer hat einen Versuch abgebrochen?","c","La app."),
  ("Wer bringt jüngeren Menschen etwas bei?","d","A los aprendices."),
  ("Wer wird von jüngeren Menschen um Rat gefragt?","a","Los estudiantes."),
  ("Wessen Weiterbildung wird von der Firma finanziert?","b","El empleador paga."),
  ("Wer verschiebt sein Vorhaben auf später?","c","Cuando crezcan los niños."),
  ("Wer schätzt das Lernen durch Praxis am meisten?","d","Experiencia."),
  ("Wer betont, dass sich sein Arbeitsfeld schnell verändert?","b","La técnica cambia."),
  ("Wer hat erst im Ruhestand mit einem Studium begonnen?","a","A los 68.")]),
T1(7,"Vegetarisch leben",[
 ("Nico","Seit fünf Jahren esse ich kein Fleisch mehr. Der Auslöser war ein Dokumentarfilm über Massentierhaltung. Am Anfang hatte ich Angst, dass mir etwas fehlt, aber meine Blutwerte sind besser als vorher. Meine Familie hat sich inzwischen daran gewöhnt, und an Weihnachten gibt es jetzt immer ein vegetarisches Hauptgericht."),
 ("Brigitte","Ich koche seit dreißig Jahren in einer Kantine. Früher wollten alle Schnitzel, heute fragen die Gäste nach Gemüsecurry und Linsen. Wir haben unsere Speisekarte umgestellt: Jeden Tag gibt es nur noch ein Fleischgericht. Die Beschwerden kamen vor allem von älteren Kollegen."),
 ("Arne","Ich esse wenig Fleisch, aber ganz verzichten möchte ich nicht. Ich kaufe es nur beim Metzger im Dorf, der die Tiere von Höfen aus der Umgebung bezieht. Das ist teurer, aber ich weiß, woher es kommt. Fleisch aus dem Supermarkt kaufe ich gar nicht mehr."),
 ("Ji-woo","Als ich aus Korea nach Deutschland kam, war ich überrascht, wie viele vegetarische Produkte es hier gibt. In meiner Heimat ist das noch selten. Ich koche jetzt oft koreanische Gerichte ohne Fleisch und habe sogar einen kleinen Blog darüber gestartet, der erstaunlich viele Leser hat.")],
 ("Wer verändert beruflich das Essensangebot?","b"),
 [("Wer wurde durch einen Film zum Umdenken gebracht?","a","Documental."),
  ("Wer achtet besonders auf die Herkunft der Lebensmittel?","c","Carnicero del pueblo."),
  ("Wer vergleicht die Situation mit einem anderen Land?","d","Corea."),
  ("Wer erzählt, dass sich die Wünsche der Kunden verändert haben?","b","Antes schnitzel, ahora curry."),
  ("Wer berichtet von gesundheitlichen Verbesserungen?","a","Análisis de sangre."),
  ("Wer teilt seine Rezepte im Internet?","d","Blog."),
  ("Wer bezahlt bewusst mehr für bestimmte Produkte?","c","Más caro."),
  ("Wer erwähnt Widerstand gegen eine Änderung?","b","Quejas de compañeros mayores."),
  ("Wessen Familie hat ihre Gewohnheiten angepasst?","a","Navidad vegetariana.")]),
T1(8,"Ehrenamtliche Arbeit",[
 ("Kathrin","Jeden Samstag arbeite ich in einer Kleiderkammer, wo gespendete Kleidung an Bedürftige verteilt wird. Was mich manchmal ärgert: Manche Leute spenden kaputte oder schmutzige Sachen. Das bedeutet für uns zusätzliche Arbeit, denn wir müssen alles sortieren und viel wegwerfen."),
 ("Dennis","Ich bin seit meinem sechzehnten Lebensjahr bei der freiwilligen Feuerwehr. Viele meiner Freunde verstehen nicht, warum ich nachts aufstehe, um zu Einsätzen zu fahren, ohne Geld dafür zu bekommen. Aber das Gefühl, wirklich helfen zu können, ist unbezahlbar. Mein Arbeitgeber stellt mich für Einsätze frei."),
 ("Ursula","Nach dem Tod meines Mannes war ich sehr einsam. Eine Freundin hat mich überredet, als Lesepatin in einer Grundschule mitzumachen. Zweimal pro Woche lese ich mit Kindern, die Schwierigkeiten haben. Die Kinder haben mir mindestens so viel gegeben wie ich ihnen."),
 ("Marcel","Ehrenamt ist schön und gut, aber ich finde, der Staat macht es sich zu leicht. In vielen Bereichen, etwa in der Pflege oder bei den Tafeln, ersetzen Freiwillige Arbeit, die eigentlich bezahlt werden müsste. Ich engagiere mich deshalb lieber politisch, damit sich etwas grundsätzlich ändert.")],
 ("Wer hat nach einem Verlust eine neue Aufgabe gefunden?","c"),
 [("Wer kritisiert die Qualität mancher Spenden?","a","Ropa rota o sucia."),
  ("Wer hat schon als Jugendlicher angefangen, sich zu engagieren?","b","Desde los dieciséis."),
  ("Wer bekommt Unterstützung von seinem Chef?","b","Le libera para emergencias."),
  ("Wer glaubt, dass Freiwillige staatliche Aufgaben übernehmen?","d","El Estado lo tiene fácil."),
  ("Wer arbeitet mit Kindern?","c","Madrina de lectura."),
  ("Wer wurde von jemand anderem zum Ehrenamt gebracht?","c","Una amiga la convenció."),
  ("Wer trifft auf Unverständnis im Freundeskreis?","b","Sus amigos no lo entienden."),
  ("Wer sucht eine Veränderung auf einem anderen Weg?","d","Compromiso político."),
  ("Wer muss viel aussortieren?","a","Clasificar y tirar.")]),
T1(9,"Wohnen im Alter",[
 ("Gerd","Meine Frau und ich haben unser großes Haus verkauft und sind in eine kleine Wohnung in der Stadt gezogen. Die Treppen und der Garten wurden uns zu viel. Jetzt haben wir Ärzte, Geschäfte und das Theater zu Fuß erreichbar. Die Kinder waren traurig wegen des Hauses, haben die Entscheidung aber akzeptiert."),
 ("Marianne","Ich wohne mit fünf anderen Frauen über siebzig in einer Wohngemeinschaft. Jede hat ihr eigenes Zimmer mit Bad, die Küche und das Wohnzimmer teilen wir. Für schwere Arbeiten haben wir gemeinsam eine Haushaltshilfe engagiert. So kann keine von uns vereinsamen."),
 ("Torsten","Ich bin Altenpfleger und erlebe täglich, wie schwer der Umzug ins Heim für viele ist. Die meisten möchten so lange wie möglich zu Hause bleiben. Mit ambulanter Pflege, einem Hausnotruf und etwas Umbau in der Wohnung ist das heute oft möglich. Leider wissen viele Familien nicht, welche Unterstützung es gibt."),
 ("Elfriede","Ich bin neunzig und wohne noch immer in meinem Haus, in dem ich meine Kinder großgezogen habe. Meine Enkelin wohnt im ersten Stock und schaut jeden Tag nach mir. Ins Heim gehe ich nur, wenn es gar nicht mehr anders geht. Hier hängen zu viele Erinnerungen.")],
 ("Wer teilt sich den Haushalt mit Gleichaltrigen?","b"),
 [("Wer hat sich für eine kleinere Wohnung entschieden?","a","Vendieron la casa."),
  ("Wer spricht aus beruflicher Erfahrung?","c","Cuidador de mayores."),
  ("Wer lebt mit einem Familienmitglied unter einem Dach?","d","La nieta arriba."),
  ("Wer bezahlt gemeinsam mit anderen Hilfe für den Haushalt?","b","Asistenta compartida."),
  ("Wer schätzt die kurzen Wege in der Stadt?","a","Todo a pie."),
  ("Wer meint, dass viele über Hilfsangebote schlecht informiert sind?","c","No saben qué ayuda hay."),
  ("Wer möchte wegen emotionaler Bindung nicht umziehen?","d","Recuerdos."),
  ("Wessen Entscheidung hat bei der Familie Traurigkeit ausgelöst?","a","Los hijos."),
  ("Wer möchte Einsamkeit verhindern?","b","Ninguna se queda sola.")]),
T1(10,"Haustiere in der Mietwohnung",[
 ("Patrick","Als ich einen Hund anschaffen wollte, hat mein Vermieter sofort nein gesagt. Ich habe mich dann rechtlich beraten lassen und erfahren, dass ein generelles Verbot im Mietvertrag nicht zulässig ist. Nach einem Gespräch hat er schließlich zugestimmt, unter der Bedingung, dass der Hund nicht größer als kniehoch wird."),
 ("Anja","Ich vermiete selbst zwei Wohnungen und erlaube grundsätzlich Katzen, aber keine Hunde. Ein Mieter hatte einmal einen Hund, der tagelang allein war und gebellt hat. Die Nachbarn haben sich ständig beschwert, und am Ende musste ich den Boden erneuern lassen."),
 ("Ole","Meine Katze lebt nur in der Wohnung, sie geht nie raus. Viele finden das grausam, aber ich wohne an einer stark befahrenen Straße. Ich habe ihr einen großen Kratzbaum gekauft und den Balkon mit einem Netz gesichert. Sie scheint sehr zufrieden zu sein."),
 ("Heike","Ich bin allergisch gegen Katzen, und mein Nachbar hat drei. Im Treppenhaus bekomme ich manchmal Atemnot. Ich habe mit ihm gesprochen, und er lüftet jetzt regelmäßig und hält die Wohnungstür geschlossen. Das hat schon sehr geholfen.")],
 ("Wer hat einen Nachbarn um mehr Rücksicht gebeten?","d"),
 [("Wer hat sich über seine Rechte informiert?","a","Asesoramiento legal."),
  ("Wer hat als Vermieterin schlechte Erfahrungen gemacht?","b","Perro que ladraba."),
  ("Wer schützt sein Tier vor dem Straßenverkehr?","c","Calle con mucho tráfico."),
  ("Wer leidet gesundheitlich unter den Tieren anderer?","d","Alergia."),
  ("Wer musste eine Bedingung akzeptieren?","a","Perro no más alto que la rodilla."),
  ("Wer erwähnt Kritik an seiner Haltung des Tieres?","c","Muchos lo ven cruel."),
  ("Wer erlaubt nur bestimmte Tiere?","b","Gatos sí, perros no."),
  ("Wer hat Reparaturen bezahlen müssen?","b","Renovar el suelo."),
  ("Wer hat Umbauten für sein Tier gemacht?","c","Red en el balcón.")]),
]
PRACTICAS+=[
T1(11,"Reisen mit dem Zug statt mit dem Flugzeug",[
 ("Svenja","Letzten Sommer bin ich mit dem Nachtzug nach Rom gefahren statt zu fliegen. Die Fahrt war ein Erlebnis für sich: Ich habe im Schlafwagen nette Leute kennengelernt und morgens die Alpen gesehen. Allerdings war das Ticket fast doppelt so teuer wie ein Flug."),
 ("Lutz","Ich reise beruflich viel innerhalb Europas. Wenn möglich nehme ich den Zug, weil ich dort arbeiten kann. Im Flugzeug verliere ich durch Sicherheitskontrollen und Wartezeiten zu viel Zeit. Nur für Strecken über acht Stunden steige ich noch ins Flugzeug."),
 ("Esra","Mit zwei kleinen Kindern ist der Zug für uns die einzige Möglichkeit. Die Kinder können herumlaufen, spielen und müssen nicht stundenlang angeschnallt sitzen. Ärgerlich ist nur, dass Züge oft verspätet sind und wir einmal deshalb eine Fähre verpasst haben."),
 ("Ludger","Ich verstehe den Trend, aber für mich kommt das nicht in Frage. Ich habe nur zwei Wochen Urlaub im Jahr und möchte nicht zwei Tage davon im Zug verbringen. Dafür versuche ich, im Alltag umweltfreundlich zu leben: Ich fahre mit dem Rad zur Arbeit und esse wenig Fleisch.")],
 ("Wer ist mit einem Schlafwagen gereist?","a"),
 [("Wer nutzt die Reisezeit zum Arbeiten?","b","Trabaja en el tren."),
  ("Wer hat wegen einer Verspätung eine Verbindung nicht bekommen?","c","Un ferry."),
  ("Wer möchte seine Urlaubstage nicht mit langen Reisen verlieren?","d","Solo dos semanas."),
  ("Wer fand den Zug deutlich teurer?","a","Casi el doble."),
  ("Wer findet den Zug für Kinder angenehmer?","c","Pueden moverse."),
  ("Wer gleicht seine Flugreisen auf andere Weise aus?","d","Bici, poca carne."),
  ("Wer fliegt nur noch bei sehr langen Entfernungen?","b","Más de ocho horas."),
  ("Wer hat auf der Reise neue Bekanntschaften gemacht?","a","Gente simpática."),
  ("Wer kritisiert die Abläufe am Flughafen?","b","Controles y esperas.")]),
T1(12,"Freundschaften im Erwachsenenalter",[
 ("Julian","Seit ich Vater bin, sehe ich meine alten Freunde kaum noch. Wir schreiben uns zwar Nachrichten, aber treffen ist schwierig. Neue Freunde habe ich vor allem über den Kindergarten gefunden. Mit anderen Vätern gehe ich jetzt einmal im Monat in eine Kneipe."),
 ("Doris","Meine beste Freundin kenne ich seit der ersten Klasse. Wir wohnen inzwischen sechshundert Kilometer voneinander entfernt, aber wir telefonieren jeden Sonntag eine Stunde. Einmal im Jahr fahren wir zusammen in den Urlaub, nur wir beide. Das ist uns heilig."),
 ("Kemal","Nach meinem Umzug nach Stuttgart kannte ich niemanden. Ich habe mich dann in einem Laufverein angemeldet, obwohl ich eigentlich gar nicht gern laufe. Aber nach dem Training gehen wir immer zusammen essen, und so habe ich schnell Anschluss gefunden."),
 ("Gabi","Ich habe gelernt, dass nicht jede Freundschaft für immer halten muss. Eine Freundin hat sich über Jahre nur gemeldet, wenn sie Hilfe brauchte. Irgendwann habe ich den Kontakt beendet. Das war schmerzhaft, aber heute fühle ich mich besser.")],
 ("Wer hat neue Freunde durch einen Sport kennengelernt?","c"),
 [("Wer hat wegen der Familie weniger Zeit für alte Freunde?","a","Es padre."),
  ("Wer pflegt eine Freundschaft trotz großer Entfernung?","b","600 km."),
  ("Wer hat eine Freundschaft bewusst beendet?","d","Solo llamaba para pedir ayuda."),
  ("Wer hat Kontakte über die Kinder geknüpft?","a","Guardería."),
  ("Wer macht etwas, das ihm eigentlich keinen Spaß macht?","c","No le gusta correr."),
  ("Wer hat feste Rituale mit einer Freundin?","b","Domingos y viaje anual."),
  ("Wer war in einer neuen Stadt zunächst allein?","c","No conocía a nadie."),
  ("Wer fühlte sich ausgenutzt?","d","Solo cuando necesitaba algo."),
  ("Wer kennt eine Freundin seit der Kindheit?","b","Primer curso.")]),
T1(13,"Arbeiten im Ausland",[
 ("Ramona","Ich habe drei Jahre als Krankenschwester in Norwegen gearbeitet. Das Gehalt war deutlich höher als in Deutschland, und die Arbeitsbedingungen waren besser. Zurückgekommen bin ich nur, weil meine Mutter krank wurde. Manchmal denke ich darüber nach, wieder zu gehen."),
 ("Fabian","Meine Firma hat mich für zwei Jahre nach Shanghai geschickt. Die ersten Monate waren hart: Ich konnte die Sprache nicht, und die Arbeitskultur war ganz anders. Die Firma hat mir zum Glück einen Sprachkurs bezahlt. Am Ende wollte ich gar nicht mehr zurück."),
 ("Olga","Ich bin vor zehn Jahren aus der Ukraine nach Deutschland gekommen. Mein Diplom als Ingenieurin wurde zuerst nicht anerkannt, deshalb habe ich zwei Jahre in einem Lager gearbeitet. Heute arbeite ich wieder in meinem Beruf. Ich rate allen, sich früh um die Anerkennung der Abschlüsse zu kümmern."),
 ("Tim","Nach dem Studium wollte ich unbedingt ins Ausland, aber es hat nie geklappt. Erst fehlte das Geld, dann kam die Familie. Heute arbeite ich in einem internationalen Team in Frankfurt. Ich spreche jeden Tag Englisch und habe Kollegen aus zwölf Ländern. Das ist fast wie im Ausland.")],
 ("Wer hat zeitweise unter seiner Qualifikation gearbeitet?","c"),
 [("Wer ist aus familiären Gründen zurückgekehrt?","a","Madre enferma."),
  ("Wer wurde vom Arbeitgeber ins Ausland geschickt?","b","Shanghái."),
  ("Wer hatte am Anfang mit der fremden Arbeitsweise zu kämpfen?","b","Cultura distinta."),
  ("Wer gibt anderen Zuwanderern einen Tipp?","c","Reconocimiento de títulos."),
  ("Wer hat seinen Wunsch, im Ausland zu arbeiten, nicht verwirklicht?","d","Nunca salió."),
  ("Wer könnte sich vorstellen, noch einmal ins Ausland zu gehen?","a","Piensa volver."),
  ("Wer wurde beim Sprachenlernen unterstützt?","b","Curso pagado."),
  ("Wer erlebt internationale Zusammenarbeit im eigenen Land?","d","Equipo internacional."),
  ("Wer verdiente im Ausland mehr?","a","Sueldo más alto.")]),
T1(14,"Ordnung und Aufräumen",[
 ("Claudia","Vor einem Jahr habe ich radikal aussortiert: Kleidung, Bücher, Küchengeräte. Über die Hälfte meiner Sachen habe ich verschenkt oder verkauft. Seitdem fühle ich mich freier und brauche viel weniger Zeit zum Putzen. Nur meine Plattensammlung konnte ich nicht weggeben."),
 ("Markus","Ich bin eher chaotisch, und meine Partnerin ist das Gegenteil. Das führte am Anfang zu vielen Streitereien. Jetzt haben wir eine Regel: Mein Arbeitszimmer darf so unordentlich sein, wie ich will, der Rest der Wohnung bleibt ordentlich. Seitdem ist Ruhe."),
 ("Hannelore","Wir haben die Wohnung meiner verstorbenen Eltern ausräumen müssen. Fünfzig Jahre Leben in Kisten zu packen, war emotional sehr schwer. Ich habe mir danach vorgenommen, meinen Kindern so etwas nicht zu hinterlassen, und sortiere jetzt regelmäßig aus."),
 ("Ben","Ich arbeite als professioneller Aufräumberater. Meine Kunden sind oft Menschen, die nach einer Trennung oder einem Umzug überfordert sind. Mein wichtigster Rat: Nicht alles an einem Tag schaffen wollen, sondern jeden Tag eine Schublade.")],
 ("Wer hilft anderen beruflich beim Aufräumen?","d"),
 [("Wer hat sich von vielen Dingen getrennt?","a","Más de la mitad."),
  ("Wer hat mit seiner Partnerin einen Kompromiss gefunden?","b","Su despacho."),
  ("Wer möchte die eigenen Kinder entlasten?","c","No dejarles eso."),
  ("Wer empfiehlt, in kleinen Schritten vorzugehen?","d","Un cajón al día."),
  ("Wer hat eine Sammlung behalten?","a","Discos."),
  ("Wer hatte wegen Unordnung Konflikte?","b","Discusiones."),
  ("Wer musste den Besitz anderer Menschen ausräumen?","c","Padres fallecidos."),
  ("Wer spart seitdem Zeit im Haushalt?","a","Menos limpieza."),
  ("Wer erwähnt, dass große Lebensveränderungen Chaos verursachen?","d","Separación, mudanza.")]),
T1(15,"Musik machen in der Freizeit",[
 ("Peter","Ich spiele seit vierzig Jahren Trompete in einer Blaskapelle. Wir treten bei Dorffesten und Hochzeiten auf. Leider finden wir kaum noch junge Musiker. Die meisten Mitglieder sind über fünfzig, und ich mache mir Sorgen um die Zukunft der Kapelle."),
 ("Sophie","Mit 35 habe ich angefangen, Klavier zu lernen. Als Kind durfte ich nicht, weil meine Eltern kein Geld dafür hatten. Jetzt nehme ich jede Woche Unterricht und übe jeden Abend eine halbe Stunde. Mein Ziel ist es, einmal ein Stück von Chopin zu spielen."),
 ("Leon","Ich mache elektronische Musik am Computer. Dafür braucht man kein Instrument zu lernen, nur ein gutes Gehör und viel Geduld. Einige meiner Stücke habe ich im Internet veröffentlicht, und ein Lied wurde sogar in einem Werbefilm verwendet."),
 ("Ute","In unserem Chor singen Menschen aus fünfzehn Ländern. Wir singen Lieder in vielen Sprachen, und jeder bringt Lieder aus seiner Heimat mit. Der Chor ist für mich mehr als Musik: Hier sind echte Freundschaften entstanden, und viele Neuankömmlinge haben hier ihre ersten Kontakte in Deutschland gefunden.")],
 ("Wer hat als Erwachsener angefangen, ein Instrument zu lernen?","b"),
 [("Wer befürchtet, dass seine Gruppe keinen Nachwuchs findet?","a","Pocos jóvenes."),
  ("Wer braucht kein klassisches Instrument?","c","Ordenador."),
  ("Wer erzählt von einem kommerziellen Erfolg?","c","Anuncio."),
  ("Wer hat ein konkretes musikalisches Ziel?","b","Chopin."),
  ("Wer musiziert mit Menschen verschiedener Herkunft?","d","Quince países."),
  ("Wer tritt bei Feiern öffentlich auf?","a","Fiestas y bodas."),
  ("Wer konnte als Kind aus finanziellen Gründen nicht lernen?","b","Sus padres no tenían dinero."),
  ("Wer betont die soziale Bedeutung der Musik?","d","Amistades."),
  ("Wer übt täglich?","b","Cada noche.")]),
]
PRACTICAS+=[
T1(16,"Second-Hand statt neu kaufen",[
 ("Miriam","Ich kaufe seit Jahren fast alles gebraucht: Kleidung, Möbel, sogar meinen Laptop. Das schont nicht nur die Umwelt, sondern auch meinen Geldbeutel. Nur bei Unterwäsche und Schuhen mache ich eine Ausnahme."),
 ("Stefan","Ich habe einmal ein gebrauchtes Handy über eine Internetplattform gekauft, und nach zwei Wochen war der Akku kaputt. Der Verkäufer hat nicht mehr geantwortet. Seitdem kaufe ich Elektronik nur noch neu oder bei Händlern, die eine Garantie geben."),
 ("Fatma","Ich betreibe einen kleinen Laden für Kinderkleidung aus zweiter Hand. Eltern bringen Sachen, aus denen ihre Kinder herausgewachsen sind, und bekommen dafür einen Teil des Verkaufspreises. Das Geschäft läuft besser, als ich erwartet hatte, vor allem seit die Preise für neue Kleidung gestiegen sind."),
 ("Rolf","Für mich ist Second-Hand ein Hobby. Ich gehe jedes Wochenende auf Flohmärkte und suche alte Möbel, die ich restauriere. Einige behalte ich, andere verkaufe ich weiter. Meine Frau sagt, unsere Garage sei inzwischen ein Museum.")],
 ("Wer verdient Geld mit gebrauchter Kleidung?","c"),
 [("Wer kauft bestimmte Produkte trotzdem neu?","a","Ropa interior y zapatos."),
  ("Wer hatte eine schlechte Erfahrung mit einem privaten Verkäufer?","b","El móvil."),
  ("Wer repariert alte Gegenstände selbst?","d","Restaura muebles."),
  ("Wer nennt Umwelt- und Spargründe?","a","Medio ambiente y bolsillo."),
  ("Wer achtet heute auf eine Garantie?","b","Solo con garantía."),
  ("Wer profitiert von steigenden Preisen?","c","Su negocio va mejor."),
  ("Wessen Partnerin kommentiert die Sammlung?","d","«Museo»."),
  ("Wer beteiligt Kunden am Verkaufserlös?","c","Parte del precio."),
  ("Wer hat sogar ein technisches Gerät gebraucht gekauft und ist zufrieden?","a","Su portátil.")]),
T1(17,"Die Vier-Tage-Woche",[
 ("Andreas","Unsere Firma hat letztes Jahr die Vier-Tage-Woche eingeführt, bei gleichem Gehalt. Ich war skeptisch, aber wir schaffen tatsächlich genauso viel wie vorher. Wir haben unnötige Meetings abgeschafft und arbeiten konzentrierter. Am freien Freitag kümmere ich mich um meinen Vater."),
 ("Nadine","Als Ärztin im Krankenhaus kann ich davon nur träumen. Wir haben schon jetzt zu wenig Personal. Wenn alle nur noch vier Tage arbeiten, bricht das System zusammen. Ich finde, solche Modelle funktionieren nur in Büros."),
 ("Carsten","Ich habe meine Arbeitszeit selbst auf vier Tage reduziert, allerdings mit weniger Gehalt. Für mich ist das in Ordnung, weil unsere Kinder schon aus dem Haus sind und wir weniger brauchen. Den zusätzlichen Tag nutze ich für mein Ehrenamt im Sportverein."),
 ("Melanie","Ich habe es ausprobiert, aber für mich war es nichts. Die vier Tage waren so voll, dass ich abends total erschöpft war. Jetzt arbeite ich wieder fünf Tage, dafür kürzer. Das passt besser zu meinem Rhythmus.")],
 ("Wer arbeitet in einem Beruf, für den das Modell schwer umsetzbar ist?","b"),
 [("Wer bekommt trotz weniger Arbeitstagen das gleiche Gehalt?","a","Mismo sueldo."),
  ("Wer verdient wegen der kürzeren Woche weniger?","c","Menos sueldo."),
  ("Wer ist zum alten Modell zurückgekehrt?","d","Cinco días más cortos."),
  ("Wer erzählt, dass die Arbeit effizienter organisiert wird?","a","Menos reuniones."),
  ("Wer kümmert sich am freien Tag um ein Familienmitglied?","a","Su padre."),
  ("Wer befürchtet Probleme wegen Personalmangels?","b","El sistema colapsa."),
  ("Wer engagiert sich am zusätzlichen freien Tag?","c","Club deportivo."),
  ("Wer fühlte sich durch lange Arbeitstage zu müde?","d","Agotada."),
  ("Wer braucht finanziell weniger, weil die Kinder ausgezogen sind?","c","Hijos fuera de casa.")]),
T1(18,"Urlaub zu Hause",[
 ("Jens","Dieses Jahr sind wir nicht verreist, sondern haben unsere eigene Region erkundet. Wir haben Burgen besucht, sind Kanu gefahren und haben auf einem Bauernhof übernachtet. Die Kinder fanden es genauso spannend wie Spanien letztes Jahr."),
 ("Ingrid","Für mich ist Urlaub zu Hause keine Erholung. Ich sehe ständig, was im Haushalt noch zu tun ist, und am Ende putze ich doch die Fenster. Ich muss weg, um wirklich abzuschalten, auch wenn es nur ein paar Tage an der Ostsee sind."),
 ("Ahmet","Ich arbeite in einem Hotel und habe in der Hauptsaison nie frei. Meinen Urlaub nehme ich im November, wenn kaum jemand reist. Dann bleibe ich meistens zu Hause, schlafe lange und treffe Freunde, die ich im Sommer nie sehe."),
 ("Lara","Ich habe in meinem Urlaub zu Hause etwas Neues gelernt: Ich habe einen Töpferkurs in meiner Stadt besucht. Jeden Tag drei Stunden, eine Woche lang. Es war entspannender als jeder Strandurlaub, und jetzt habe ich selbst gemachte Tassen im Schrank.")],
 ("Wer hat einen Kurs besucht?","d"),
 [("Wer hat mit der Familie Ausflüge in der Umgebung gemacht?","a","Castillos, canoa."),
  ("Wer kann sich zu Hause nicht entspannen?","b","Ve lo que falta por hacer."),
  ("Wer hat zu einer ungewöhnlichen Jahreszeit Urlaub?","c","Noviembre."),
  ("Wer nutzt den Urlaub, um soziale Kontakte zu pflegen?","c","Amigos."),
  ("Wer vergleicht den Urlaub mit einer früheren Reise?","a","España."),
  ("Wer hat etwas Praktisches hergestellt?","d","Tazas."),
  ("Wer erledigt im Urlaub doch Hausarbeit?","b","Las ventanas."),
  ("Wer arbeitet in der Tourismusbranche?","c","Hotel."),
  ("Wer fand den Urlaub erholsamer als einen Strandurlaub?","d","Más relajante.")]),
T1(19,"Leben in einer kleinen Wohnung",[
 ("Tobias","Ich lebe in einem Mikroapartment mit 22 Quadratmetern mitten in München. Mehr kann ich mir nicht leisten. Das Bett klappe ich tagsüber an die Wand, damit ich Platz zum Arbeiten habe. Besuch kann ich kaum einladen, deshalb treffe ich Freunde meistens draußen."),
 ("Paula","Wir sind zu viert in einer Dreizimmerwohnung. Die Kinder teilen sich ein Zimmer, und sie streiten ständig. Wir suchen seit zwei Jahren etwas Größeres, aber die Mieten sind unbezahlbar. Jetzt überlegen wir, aus der Stadt wegzuziehen."),
 ("Edgar","Ich habe mir bewusst ein Tiny House gebaut, auf einem Grundstück am Waldrand. Weniger Platz bedeutet weniger Besitz und weniger Sorgen. Ich wollte schon lange einfacher leben. Die Baugenehmigung zu bekommen, war allerdings ein langer Kampf mit den Behörden."),
 ("Silvia","Als Innenarchitektin berate ich oft Menschen mit kleinen Wohnungen. Mit hellen Farben, Spiegeln und Möbeln, die man mehrfach nutzen kann, wirkt ein Raum viel größer. Viele Leute machen den Fehler, zu viele große Möbel zu kaufen.")],
 ("Wer hat sich freiwillig für wenig Wohnraum entschieden?","c"),
 [("Wer trifft Bekannte selten in der eigenen Wohnung?","a","Fuera."),
  ("Wer hat Konflikte wegen Platzmangel in der Familie?","b","Los niños discuten."),
  ("Wer hatte Schwierigkeiten mit der Verwaltung?","c","Permiso de obra."),
  ("Wer gibt Tipps, wie man Räume optisch vergrößert?","d","Espejos, colores claros."),
  ("Wer denkt über einen Umzug aufs Land nach?","b","Salir de la ciudad."),
  ("Wer nutzt Möbel, die man verstellen kann?","a","Cama abatible."),
  ("Wer kritisiert einen häufigen Fehler?","d","Muebles grandes."),
  ("Wer wohnt wegen hoher Kosten so klein?","a","No puede pagar más."),
  ("Wer hängt weniger an materiellen Dingen?","c","Menos posesiones.")]),
T1(20,"Ernährung von Kindern",[
 ("Sandra","Meine Kinder essen am liebsten Nudeln mit Tomatensoße, jeden Tag, wenn es nach ihnen ginge. Ich habe aufgehört, dagegen zu kämpfen. Stattdessen verstecke ich Gemüse in der Soße. Sie merken es nicht, und ich habe ein gutes Gewissen."),
 ("Michael","Bei uns gilt eine Regel: Man muss alles mindestens einmal probieren. Wenn es dann nicht schmeckt, ist das in Ordnung. So haben unsere Kinder schon viele Gerichte entdeckt, die sie eigentlich nicht essen wollten, zum Beispiel Fisch und Spinat."),
 ("Katja","Als Kinderärztin sehe ich immer mehr übergewichtige Kinder. Das Problem sind weniger die Mahlzeiten als die süßen Getränke und Snacks zwischendurch. Ich rate Eltern, zu Hause nur Wasser und ungesüßten Tee anzubieten."),
 ("Robert","Wir kochen am Wochenende immer gemeinsam mit den Kindern. Sie schneiden Gemüse, rühren den Teig und dürfen auch selbst Rezepte aussuchen. Was sie selbst gekocht haben, essen sie viel lieber. Außerdem lernen sie dabei viel über Lebensmittel.")],
 ("Wer bezieht die Kinder in die Zubereitung ein?","d"),
 [("Wer bringt Gemüse heimlich ins Essen?","a","Lo esconde en la salsa."),
  ("Wer verlangt, dass jedes Gericht probiert wird?","b","Probar una vez."),
  ("Wer spricht aus medizinischer Sicht?","c","Pediatra."),
  ("Wer sieht das Hauptproblem in Getränken?","c","Bebidas dulces."),
  ("Wer hat einen Konflikt um das Essen aufgegeben?","a","Dejó de luchar."),
  ("Wessen Kinder haben neue Lieblingsgerichte entdeckt?","b","Pescado y espinacas."),
  ("Wer lässt die Kinder selbst Gerichte auswählen?","d","Recetas."),
  ("Wer sieht im Kochen auch einen Lerneffekt?","d","Aprenden sobre alimentos."),
  ("Wer empfiehlt bestimmte Getränke?","c","Agua y té sin azúcar.")]),
]
PRACTICAS+=[
T2(1,"Wenn Bäume miteinander sprechen","""
Lange galt der Wald als eine Ansammlung einzelner Bäume, die um Licht und Wasser konkurrieren. (10) ___ Inzwischen wissen Forscher, dass Bäume über ihre Wurzeln und ein feines Netz aus Pilzen miteinander verbunden sind.
Über dieses unterirdische Netz tauschen sie Nährstoffe aus. (11) ___ Besonders junge Bäume, die im Schatten der großen stehen, profitieren davon.
Auch Warnsignale werden weitergegeben. Wird ein Baum von Insekten angegriffen, produziert er bestimmte Stoffe. (12) ___ So können sie sich rechtzeitig schützen, indem sie Bitterstoffe in ihren Blättern bilden.
Nicht alle Wissenschaftler sind von diesen Ergebnissen gleichermaßen überzeugt. (13) ___ Sie betonen, dass Bäume keine Gefühle haben und nicht bewusst handeln.
Für die Forstwirtschaft haben die Erkenntnisse dennoch praktische Folgen. (14) ___ Statt alle Bäume eines Gebiets auf einmal zu fällen, lässt man heute häufiger alte Bäume stehen.
Spaziergänger können das Netzwerk übrigens nicht sehen. (15) ___ Wer genau hinschaut, entdeckt aber im Herbst die Pilze, die aus dem Boden wachsen – die sichtbaren Teile des Netzes.
""",["Manche halten den Vergleich mit einem Gespräch für übertrieben.","Diese Vorstellung hat sich in den letzten Jahren grundlegend geändert.","Die Nachbarbäume erkennen diese Signale.","Es liegt meist nur wenige Zentimeter unter der Erde verborgen.","Kranke oder schwache Bäume erhalten so Zucker von gesunden Nachbarn.","Viele Förster haben deshalb ihre Methoden angepasst.","Im Winter verlieren die meisten Laubbäume ihre Blätter.","Pilze sind weder Pflanzen noch Tiere."],
 [("b","Contraste: antes se pensaba… → «Diese Vorstellung hat sich geändert»."),("e","Intercambio de nutrientes: azúcar a los débiles."),("c","Señales → los vecinos las reconocen."),("a","Escépticos: comparación exagerada."),("f","Consecuencias prácticas → silvicultores."),("d","No se ve: está bajo tierra.")]),
T2(2,"Die Rückkehr des Handwerks","""
Lange Zeit galt eine Ausbildung im Handwerk bei vielen Eltern als zweite Wahl. (10) ___ Doch das ändert sich gerade. Immer mehr junge Menschen entscheiden sich bewusst für einen Beruf, in dem sie mit den Händen arbeiten.
Ein Grund ist die Unzufriedenheit mit Büroarbeit. (11) ___ Im Handwerk sehen sie am Ende des Tages, was sie geschafft haben.
Auch finanziell lohnt sich der Weg. (12) ___ Dazu kommt, dass Handwerker wegen des Fachkräftemangels kaum Probleme haben, eine Stelle zu finden.
Allerdings ist die Arbeit körperlich anstrengend. (13) ___ Manche Betriebe setzen deshalb inzwischen auf technische Hilfsmittel, die schwere Lasten heben.
Einige Betriebe gehen neue Wege, um Nachwuchs zu gewinnen. (14) ___ Andere werben in sozialen Netzwerken mit kurzen Videos aus dem Arbeitsalltag.
Die Kammern hoffen, dass sich der Trend fortsetzt. (15) ___ Bis dahin werden Kunden weiterhin lange auf einen Handwerker warten müssen.
""",["Sie bieten zum Beispiel Schnuppertage für Schülerinnen und Schüler an.","Nach Jahren am Computer fehlt vielen das Gefühl, etwas Sichtbares herzustellen.","Viele haben im Alter Rückenprobleme.","Wer gute Noten hatte, sollte studieren – so die allgemeine Meinung.","Ein Meister verdient oft mehr als ein Akademiker.","Die Zahl der Studierenden ist trotzdem gestiegen.","Bis die Lücke geschlossen ist, wird es aber noch Jahre dauern.","Viele Handwerker arbeiten am Wochenende."],
 [("d","Segunda opción → quien tenía buenas notas estudiaba."),("b","Insatisfacción con la oficina."),("e","Económicamente: el maestro gana más."),("c","Físicamente duro: espalda."),("a","Nuevos caminos: días de prueba."),("g","Esperan… hasta entonces habrá que esperar.")]),
T2(3,"Warum wir so gern Listen schreiben","""
Einkaufslisten, To-do-Listen, Bestenlisten: Kaum ein anderes Format ist so beliebt. (10) ___ Psychologen haben dafür mehrere Erklärungen.
Zunächst entlasten Listen unser Gedächtnis. (11) ___ Wer seine Aufgaben aufschreibt, kann sich besser auf eine Sache konzentrieren.
Außerdem geben Listen ein Gefühl von Kontrolle. (12) ___ Besonders in unruhigen Zeiten kann das beruhigend wirken.
Viele Menschen genießen auch den Moment, in dem sie einen Punkt durchstreichen. (13) ___ Manche schreiben deshalb sogar Dinge auf, die sie bereits erledigt haben, nur um sie abhaken zu können.
Doch Listen haben auch Nachteile. (14) ___ Wer jeden Tag zwanzig Punkte notiert und nur fünf schafft, fühlt sich am Abend als Versager.
Experten raten deshalb, sich auf wenige wichtige Aufgaben zu beschränken. (15) ___ Und manchmal hilft es, eine Liste der Dinge zu schreiben, die man heute bewusst nicht tun wird.
""",["Dieses kleine Erfolgserlebnis setzt im Gehirn Glückshormone frei.","Drei Punkte pro Tag seien realistisch.","Selbst Zeitungen und Internetseiten arbeiten gern mit Aufzählungen.","Ein großes, unübersichtliches Projekt wird in kleine Schritte zerlegt.","Zu lange Listen können Stress verursachen.","Unser Kopf muss sich nicht ständig daran erinnern, was noch zu tun ist.","Früher schrieb man Listen auf Papier.","Kinder lernen das Schreiben oft mit Listen."],
 [("c","Formato popular: periódicos y webs."),("f","Alivian la memoria."),("d","Control: dividir un proyecto."),("a","Tachar: hormonas de la felicidad."),("e","Desventajas: estrés."),("b","Pocas tareas: tres al día.")]),
T2(4,"Stadtgärten erobern die Dächer","""
In vielen Großstädten wird Platz immer knapper. (10) ___ Auf den flachen Dächern von Supermärkten, Schulen und Bürogebäuden wachsen inzwischen Tomaten, Salat und Kräuter.
Die Idee ist nicht neu, hat aber in den letzten Jahren an Bedeutung gewonnen. (11) ___ Gleichzeitig wollen viele Städter wissen, woher ihr Essen kommt.
Ein Dachgarten bringt auch Vorteile für das Gebäude selbst. (12) ___ Im Sommer bleibt es darunter kühler, im Winter geht weniger Wärme verloren.
Bevor man loslegen kann, muss allerdings geprüft werden, ob das Dach das zusätzliche Gewicht tragen kann. (13) ___ Deshalb ist die Planung oft aufwendiger als gedacht.
In Berlin betreibt eine Gruppe von Nachbarn einen Garten auf dem Dach eines Parkhauses. (14) ___ Das Gemüse teilen sie untereinander, den Rest verkaufen sie auf einem kleinen Markt.
Ob Dachgärten die Ernährung einer Stadt sichern können, bezweifeln Experten. (15) ___ Ihr Wert liege eher darin, dass sie Menschen zusammenbringen und das Bewusstsein für Lebensmittel stärken.
""",["Nasse Erde ist schwerer, als viele denken.","Die Pflanzen wirken wie eine natürliche Isolierung.","Dafür sei die Fläche einfach zu klein.","Deshalb suchen Gärtner neue Flächen – und finden sie über den Köpfen der Menschen.","Jeden Samstag treffen sie sich zum gemeinsamen Arbeiten.","Viele Dächer sind aus Glas.","Der Klimawandel macht kurze Transportwege wichtiger.","Tomaten brauchen viel Sonne."],
 [("d","Falta espacio → buscan en los tejados."),("g","Importancia: transporte corto."),("b","Ventajas para el edificio: aislante."),("a","Peso: tierra mojada."),("e","Grupo de vecinos: sábados."),("c","Dudan: la superficie es pequeña.")]),
T2(5,"Langeweile ist gut für Kinder","""
Viele Eltern haben ein schlechtes Gewissen, wenn ihre Kinder sich langweilen. (10) ___ Dabei kann Langeweile durchaus nützlich sein, sagen Entwicklungspsychologen.
Wenn nichts von außen kommt, müssen Kinder selbst aktiv werden. (11) ___ Aus einem Karton wird dann ein Raumschiff, aus Decken eine Höhle.
Diese Fähigkeit ist auch später im Leben wichtig. (12) ___ Wer gelernt hat, mit freier Zeit umzugehen, ist weniger abhängig von ständiger Unterhaltung.
Heute ist der Alltag vieler Kinder jedoch durchgeplant. (13) ___ Zwischen Schule, Musikunterricht und Sportverein bleibt kaum Zeit für eigene Ideen.
Hinzu kommen Bildschirme, die jede Pause sofort füllen. (14) ___ Das Gehirn bekommt so keine Gelegenheit, eigene Gedanken zu entwickeln.
Experten empfehlen deshalb, bewusst Zeiten ohne Programm einzuplanen. (15) ___ Nach einer Weile finden Kinder fast immer selbst eine Beschäftigung.
""",["Sie erfinden Spiele und entwickeln ihre Fantasie.","Kaum langweilt sich ein Kind, greift es zum Tablet.","Sie organisieren deshalb ein Programm nach dem anderen.","Am Anfang werden die Kinder vielleicht protestieren.","Kreative Menschen haben oft als Kinder viel allein gespielt.","Viele Termine sind sogar schon am Wochenende.","Langeweile tritt bei Erwachsenen seltener auf.","Spielzeug wird immer teurer."],
 [("c","Mala conciencia → organizan un programa tras otro."),("a","Activos: inventan juegos."),("e","Importante después: personas creativas."),("f","Agenda llena: incluso fines de semana."),("b","Pantallas: el tablet."),("d","Al principio protestarán.")]),
]
PRACTICAS+=[
T2(6,"Das Comeback der Nachtzüge","""
Vor einigen Jahren schien das Ende der Nachtzüge besiegelt. (10) ___ Die Bahngesellschaften strichen eine Verbindung nach der anderen.
Heute erleben die Züge eine überraschende Rückkehr. (11) ___ Wer abends einsteigt und morgens ausgeruht in Wien, Rom oder Amsterdam ankommt, spart sich außerdem eine Hotelnacht.
Die neuen Züge sind deutlich komfortabler als die alten. (12) ___ In manchen Wagen gibt es sogar kleine Kabinen für eine Person mit eigenem Waschbecken.
Trotz der großen Nachfrage ist das Angebot noch begrenzt. (13) ___ Neue Wagen zu bauen, dauert Jahre, und auf vielen Strecken fehlen freie Zeiten im Fahrplan.
Auch der Preis schreckt manche ab. (14) ___ Fluggesellschaften müssen dagegen auf internationalen Strecken keine Steuer auf Kerosin bezahlen.
Umweltverbände fordern deshalb mehr Unterstützung durch die Politik. (15) ___ Nur so könne der Nachtzug eine echte Alternative zum Flugzeug werden.
""",["Für ein Bett im Schlafwagen zahlt man oft mehr als für einen Flug.","Gefragt seien faire Wettbewerbsbedingungen zwischen Bahn und Flugzeug.","Billigflüge waren schneller und günstiger.","Viele Reisende suchen nach einer klimafreundlichen Alternative zum Fliegen.","Es gibt bequemere Betten, WLAN und ein Frühstück am Platz.","Viele Züge sind Monate im Voraus ausgebucht.","Nachts ist es im Zug oft laut.","Der erste Nachtzug fuhr im 19. Jahrhundert."],
 [("c","El fin: vuelos baratos."),("d","Vuelven: alternativa climática."),("e","Más cómodos: camas, wifi."),("f","Oferta limitada: agotados."),("a","Precio: más que un vuelo."),("b","Exigen competencia justa.")]),
T2(7,"Warum wir uns an Gesichter besser erinnern als an Namen","""
Fast jeder kennt die Situation: Man trifft jemanden auf der Straße und weiß sofort, dass man ihn kennt. (10) ___ Dieses Phänomen hat eine einfache Erklärung.
Gesichter verarbeitet unser Gehirn in einem eigenen Bereich. (11) ___ Schon Neugeborene schauen lieber auf Gesichter als auf andere Muster.
Namen dagegen sind für das Gehirn zunächst nur zufällige Lautfolgen. (12) ___ Wer „Müller“ heißt, muss nichts mit einer Mühle zu tun haben.
Hinzu kommt, dass wir uns bei der Vorstellung oft auf anderes konzentrieren. (13) ___ Der Name geht dabei einfach unter.
Gedächtnistrainer empfehlen deshalb einige Tricks. (14) ___ Außerdem hilft es, den Namen mit einem Bild zu verbinden, je lustiger, desto besser.
Wer trotzdem einen Namen vergisst, sollte das offen zugeben. (15) ___ Die meisten Menschen reagieren darauf verständnisvoll, denn es geht ihnen selbst oft genauso.
""",["Man sollte den Namen im Gespräch gleich mehrmals wiederholen.","Ein peinliches Ausweichen wirkt oft unhöflicher als eine ehrliche Frage.","Nur der Name will einem partout nicht einfallen.","Wir achten darauf, wie die Person aussieht und was wir sagen wollen.","Diese Fähigkeit ist so alt wie die Menschheit.","Sie haben meist keine Verbindung zu dem, was eine Person ausmacht.","Manche Menschen können sich gar keine Gesichter merken.","Viele Namen stammen aus dem Mittelalter."],
 [("c","Reconoces la cara… pero no el nombre."),("e","Zona propia, desde siempre."),("f","Nombres arbitrarios: Müller."),("d","Nos fijamos en otras cosas."),("a","Trucos: repetir el nombre."),("b","Admitirlo es mejor.")]),
T2(8,"Die Bibliothek der Zukunft","""
Wer an eine Bibliothek denkt, stellt sich oft lange Regale und absolute Stille vor. (10) ___ Viele Stadtbibliotheken haben sich in den letzten Jahren grundlegend verändert.
Neben Büchern kann man heute Spiele, Musikinstrumente und sogar Werkzeug ausleihen. (11) ___ In manchen Häusern stehen 3-D-Drucker und Nähmaschinen, die alle kostenlos benutzen dürfen.
Die Bibliothek wird so zu einem Treffpunkt. (12) ___ Hier machen Schüler Hausaufgaben, Senioren lernen den Umgang mit dem Smartphone, und Geflüchtete üben Deutsch.
Einige Bibliotheken haben ihre Öffnungszeiten stark erweitert. (13) ___ Mit dem Bibliotheksausweis kommt man dann auch ohne Personal hinein.
Nicht alle sind mit der Entwicklung glücklich. (14) ___ Sie befürchten, dass das Buch neben all den anderen Angeboten in den Hintergrund gerät.
Die Zahlen sprechen allerdings eine andere Sprache. (15) ___ Offenbar locken die neuen Angebote Menschen an, die dann auch zum Lesen kommen.
""",["Seitdem die Bibliotheken sich geöffnet haben, werden sogar mehr Bücher ausgeliehen.","Dieses Bild ist längst nicht mehr aktuell.","Vor allem ältere Stammleser vermissen die Ruhe.","Sie sind teilweise bis Mitternacht oder sogar sonntags geöffnet.","Für viele Menschen ist sie ein Ort, an dem man ohne Geld Zeit verbringen kann.","Auch Workshops gehören zum Angebot.","Bücher werden immer teurer.","Die meisten Bibliotheken gehören der Stadt."],
 [("b","Esa imagen ya no es actual."),("f","Además: talleres."),("e","Punto de encuentro sin dinero."),("d","Horarios: hasta medianoche."),("c","No todos contentos: lectores mayores."),("a","Las cifras: más préstamos.")]),
T2(9,"Mehrsprachig aufwachsen","""
In vielen Familien in Deutschland werden zwei oder mehr Sprachen gesprochen. (10) ___ Früher rieten Ärzte und Lehrer den Eltern oft, mit den Kindern nur Deutsch zu sprechen.
Heute weiß man, dass diese Empfehlung falsch war. (11) ___ Wichtig ist nur, dass die Kinder beide Sprachen regelmäßig und in verschiedenen Situationen hören.
Viele Familien wenden die Regel „Eine Person, eine Sprache“ an. (12) ___ So können die Kinder die Sprachen leichter auseinanderhalten.
Es ist normal, dass mehrsprachige Kinder die Sprachen manchmal mischen. (13) ___ Im Gegenteil: Es zeigt, dass sie beide Systeme kreativ nutzen.
Schwieriger wird es oft in der Pubertät. (14) ___ Manche Jugendliche weigern sich dann, die Sprache der Eltern zu sprechen.
Eltern sollten in dieser Phase geduldig bleiben. (15) ___ Viele, die als Jugendliche die Familiensprache abgelehnt haben, entdecken sie als Erwachsene wieder.
""",["Kinder können problemlos mit mehreren Sprachen gleichzeitig aufwachsen.","Die Mutter spricht zum Beispiel Italienisch, der Vater Deutsch.","Druck führt meistens zu noch mehr Ablehnung.","Man befürchtete, die Kinder würden sonst keine Sprache richtig lernen.","Das ist kein Zeichen für ein Problem.","Dann wollen sie vor allem so sein wie ihre Freunde.","Englisch ist die meistgelernte Fremdsprache.","Viele Erwachsene lernen nie eine zweite Sprache."],
 [("d","Antes: miedo a que no aprendieran ninguna."),("a","Hoy: pueden crecer con varias."),("b","Una persona, una lengua: madre italiano."),("e","Mezclar no es problema."),("f","Pubertad: ser como los amigos."),("c","Paciencia: la presión provoca rechazo.")]),
T2(10,"Wenn das Handy im Restaurant verboten ist","""
Ein kleines Restaurant in Freiburg hat eine ungewöhnliche Regel eingeführt. (10) ___ Wer sein Telefon am Eingang in eine Holzkiste legt, bekommt zehn Prozent Rabatt auf die Rechnung.
Die Idee hatte der Besitzer nach einem Abend, an dem er seine Gäste beobachtete. (11) ___ An vielen Tischen sprach niemand miteinander, alle schauten auf ihre Bildschirme.
Seitdem die Regel gilt, hat sich die Atmosphäre verändert. (12) ___ Manche Gäste erzählen, dass sie zum ersten Mal seit Langem richtig zugehört hätten.
Natürlich gibt es auch Kritik. (13) ___ Eltern möchten erreichbar sein, wenn ein Babysitter auf die Kinder aufpasst, und Ärzte haben manchmal Bereitschaftsdienst.
Für diese Fälle hat der Wirt eine Lösung gefunden. (14) ___ Klingelt eines der Telefone, holt die Kellnerin den Besitzer an den Tisch.
Inzwischen haben mehrere Restaurants in der Region die Idee übernommen. (15) ___ Ein Hotel bietet sogar Wochenenden ohne Handy an, mit Spaziergängen und Gesellschaftsspielen.
""",["Die Handys werden an der Kasse aufbewahrt und bleiben eingeschaltet.","Nicht jeder kann sein Telefon einfach weglegen.","Gäste, die auf ihr Handy verzichten, zahlen weniger.","Es wird mehr gelacht, und die Gäste bleiben länger.","Er war erschrocken, wie wenig gesprochen wurde.","Auch andere Branchen interessieren sich für das Konzept.","Das Essen im Restaurant ist sehr günstig.","Die meisten Gäste kommen aus der Stadt."],
 [("c","Regla: quien renuncia paga menos."),("e","Asustado: poca conversación."),("d","Ambiente: más risas."),("b","Críticas: no todos pueden."),("a","Solución: en caja, encendidos."),("f","Otros sectores: hotel.")]),
]
PRACTICAS+=[
T2(11,"Die Kunst des Nein-Sagens","""
Viele Menschen fällt es schwer, Nein zu sagen. (10) ___ Am Ende sitzen sie abends noch im Büro oder helfen am Wochenende beim Umzug, obwohl sie eigentlich keine Zeit haben.
Die Gründe dafür liegen oft in der Kindheit. (11) ___ Wer diese Erfahrung gemacht hat, sagt auch als Erwachsener lieber Ja, um gemocht zu werden.
Doch ständiges Ja-Sagen hat einen Preis. (12) ___ Manche merken erst, wenn sie krank werden, dass sie ihre eigenen Bedürfnisse zu lange ignoriert haben.
Psychologen raten, das Nein-Sagen bewusst zu üben. (13) ___ Wer im Kleinen anfängt, gewinnt Sicherheit für größere Entscheidungen.
Hilfreich ist es auch, sich Zeit zu verschaffen. (14) ___ So kann man in Ruhe überlegen, ob man die Bitte wirklich erfüllen möchte.
Wichtig ist außerdem der Ton. (15) ___ Ein freundliches, aber klares Nein wird meistens besser akzeptiert, als viele denken.
""",["Statt sofort zu antworten, kann man sagen: „Ich melde mich morgen.“","Man muss sich nicht lange rechtfertigen oder entschuldigen.","Sie übernehmen Aufgaben, die eigentlich nicht ihre sind.","Stress und Erschöpfung sind häufige Folgen.","Kinder, die gelobt wurden, wenn sie brav waren, lernen, die Wünsche anderer über die eigenen zu stellen.","Man kann zum Beispiel im Restaurant ein falsches Gericht zurückgeben.","Manche Menschen sagen zu oft Nein.","Ein Ja ist immer höflicher."],
 [("c","Tareas que no son suyas."),("e","Infancia: elogios por ser obediente."),("d","Precio: estrés."),("f","Practicar en pequeño: restaurante."),("a","Ganar tiempo: «mañana te digo»."),("b","Tono: sin justificarse.")]),
T2(12,"Kaffee – das Lieblingsgetränk der Deutschen","""
Mehr als 160 Liter Kaffee trinkt jeder Deutsche im Durchschnitt pro Jahr. (10) ___ Damit liegt Kaffee noch vor Wasser und Bier.
Lange Zeit galt Kaffee als ungesund. (11) ___ Neuere Studien kommen jedoch zu einem anderen Ergebnis: Drei bis vier Tassen am Tag scheinen für gesunde Erwachsene unbedenklich zu sein.
Allerdings reagiert nicht jeder gleich auf Koffein. (12) ___ Andere können noch spät abends einen Espresso trinken und trotzdem gut schlafen.
Auch die Art, wie Kaffee getrunken wird, hat sich verändert. (13) ___ Heute sind Cappuccino, Latte macchiato und kalter Kaffee aus der Dose genauso beliebt.
Problematisch sind die Bedingungen, unter denen Kaffee angebaut wird. (14) ___ Fair gehandelter Kaffee soll das ändern, macht aber nur einen kleinen Teil des Marktes aus.
Auch der Klimawandel bedroht den Kaffee. (15) ___ Forscher suchen deshalb nach Sorten, die mit höheren Temperaturen zurechtkommen.
""",["Bei manchen Menschen führt schon eine Tasse am Nachmittag zu Schlafproblemen.","Viele Bauern in den Anbauländern verdienen so wenig, dass sie davon kaum leben können.","Früher trank man vor allem Filterkaffee aus der großen Kanne.","Man glaubte, er schade dem Herzen und entziehe dem Körper Wasser.","Das sind ungefähr vier Tassen am Tag.","In vielen Regionen wird es für die empfindlichen Pflanzen zu heiß.","Tee ist in England beliebter.","Kaffee wurde in Äthiopien entdeckt."],
 [("e","160 litros ≈ cuatro tazas."),("d","Se creía malo para el corazón."),("a","No todos igual: problemas de sueño."),("c","Antes: café de filtro."),("b","Condiciones: campesinos pobres."),("f","Clima: demasiado calor.")]),
T2(13,"Ein Dorf rettet seinen Laden","""
Als vor drei Jahren der letzte Laden in Oberhausen am Rhein schloss, war die Enttäuschung groß. (10) ___ Besonders für ältere Bewohner ohne Auto wurde das Einkaufen zum Problem.
Doch die Dorfgemeinschaft wollte sich damit nicht abfinden. (11) ___ Über 200 Familien kauften Anteile zu je hundert Euro und wurden so Miteigentümer.
Seit einem Jahr gibt es nun wieder einen Laden. (12) ___ Brot kommt vom Bäcker aus dem Nachbarort, Eier und Gemüse von Bauern aus der Umgebung.
Die Arbeit teilen sich zwei angestellte Verkäuferinnen und viele Freiwillige. (13) ___ Ohne diese Hilfe wäre der Laden nicht zu finanzieren.
Der Laden ist mehr als ein Geschäft geworden. (14) ___ Viele Kunden bleiben nach dem Einkauf noch auf eine Tasse Kaffee und ein Gespräch.
Ob sich das Modell langfristig trägt, wird sich zeigen. (15) ___ Doch die Bewohner sind optimistisch und planen schon die nächste Idee: einen Bürgerbus.
""",["In einer Ecke gibt es ein kleines Café.","Der nächste Supermarkt lag nun zwölf Kilometer entfernt.","Sie gründete eine Genossenschaft.","Im Sortiment sind vor allem regionale Produkte.","Rentner, Schüler und Berufstätige stehen abwechselnd hinter der Theke.","Bisher schreibt der Laden gerade so schwarze Zahlen.","In der Stadt gibt es viele Supermärkte.","Der Bäcker hat sein Geschäft geschlossen."],
 [("b","Supermercado a 12 km."),("c","Cooperativa."),("d","Productos regionales."),("e","Voluntarios en el mostrador."),("a","Más que una tienda: café."),("f","Por ahora cubre gastos.")]),
T2(14,"Wie Pausen die Leistung steigern","""
In vielen Büros gilt: Wer keine Pause macht, ist besonders fleißig. (10) ___ Arbeitsforscher sehen das ganz anders.
Das Gehirn kann sich nur eine begrenzte Zeit voll konzentrieren. (11) ___ Danach sinkt die Leistung, und die Fehler nehmen zu.
Kurze Pausen helfen, die Konzentration wiederherzustellen. (12) ___ Schon fünf Minuten am offenen Fenster oder ein kurzer Gang durch das Treppenhaus können einen großen Unterschied machen.
Weniger erholsam sind Pausen am Bildschirm. (13) ___ Das Gehirn bekommt dabei neue Informationen und kann nicht abschalten.
Besonders wirksam ist die Mittagspause, wenn man sie nicht am Schreibtisch verbringt. (14) ___ In manchen Firmen gibt es inzwischen sogar Ruheräume für einen kurzen Mittagsschlaf.
Führungskräfte spielen dabei eine wichtige Rolle. (15) ___ Wenn der Chef selbst nie Pause macht, trauen sich die Mitarbeiter oft nicht, eine zu machen.
""",["Wer in der Pause Nachrichten auf dem Handy liest, erholt sich kaum.","Je nach Aufgabe sind es etwa 60 bis 90 Minuten.","Viele essen deshalb ihr Brot vor dem Computer.","Ein Spaziergang an der frischen Luft steigert die Leistung am Nachmittag deutlich.","Sie sind Vorbilder für ihr Team.","Am wichtigsten ist dabei Bewegung.","Pausen sind gesetzlich geregelt.","Viele Menschen trinken in der Pause Kaffee."],
 [("c","Fama de trabajador: comen ante el ordenador."),("b","60–90 minutos."),("f","Movimiento: ventana, escalera."),("a","Pantallas: noticias en el móvil."),("d","Paseo al aire libre."),("e","Jefes: modelos.")]),
T2(15,"Die neue Lust am Wandern","""
Wandern hatte lange ein verstaubtes Image. (10) ___ Inzwischen ist es bei allen Altersgruppen beliebt, auch bei jungen Leuten.
Ein Grund ist der Wunsch nach Ruhe. (11) ___ In der Natur, ohne Bildschirm und Termine, kommen viele endlich zur Ruhe.
Auch die Ausrüstung hat sich verändert. (12) ___ Funktionskleidung und leichte Schuhe machen das Wandern bequemer als früher.
Soziale Netzwerke tragen ebenfalls zum Boom bei. (13) ___ Manche Orte sind dadurch so bekannt geworden, dass sie am Wochenende überfüllt sind.
Das bringt Probleme mit sich. (14) ___ Gemeinden reagieren mit Parkgebühren oder Wegen, die nur in eine Richtung begangen werden dürfen.
Naturschützer bitten Wanderer, auf den Wegen zu bleiben. (15) ___ Wer zudem unter der Woche oder früh am Morgen loszieht, erlebt die Natur oft ganz für sich allein.
""",["Fotos von spektakulären Aussichten werden tausendfach geteilt.","Der Alltag vieler Menschen ist hektisch und voll digitaler Reize.","Man dachte an Kniebundhosen, rote Socken und Rentnergruppen.","Parkplätze sind überfüllt, und Müll bleibt liegen.","So werden seltene Pflanzen und Tiere nicht gestört.","Statt schwerer Lederstiefel trägt man heute leichtes Material.","Die Alpen sind das beliebteste Ziel.","Viele Wanderwege sind schlecht markiert."],
 [("c","Imagen anticuada: pantalones de rodilla."),("b","Ruido digital."),("f","Equipo ligero."),("a","Redes: fotos compartidas."),("d","Aparcamientos llenos, basura."),("e","Proteger plantas y animales.")]),
]
PRACTICAS+=[
T2(16,"Reparieren statt wegwerfen","""
Ein Toaster, der nicht mehr heiß wird, eine Hose mit Loch, ein Radio ohne Ton: Früher wanderten solche Dinge oft direkt in den Müll. (10) ___ In immer mehr Städten treffen sich Menschen in sogenannten Repair-Cafés, um gemeinsam Sachen zu reparieren.
Das Prinzip ist einfach. (11) ___ Ehrenamtliche Helfer mit technischem Wissen zeigen ihnen, wie sie das Gerät selbst reparieren können.
Häufig ist der Fehler kleiner als gedacht. (12) ___ Oft muss nur ein Kabel gewechselt oder eine Schraube festgezogen werden.
Doch nicht alles lässt sich reparieren. (13) ___ Manche Geräte sind so gebaut, dass man sie nicht öffnen kann, ohne sie zu zerstören.
Die Europäische Union will das ändern. (14) ___ Außerdem sollen Ersatzteile länger verfügbar sein.
Für viele Besucher geht es aber nicht nur ums Reparieren. (15) ___ Sie trinken Kaffee, unterhalten sich und gehen mit dem guten Gefühl nach Hause, etwas gegen die Wegwerfgesellschaft getan zu haben.
""",["Hersteller sollen verpflichtet werden, Produkte reparierbar zu gestalten.","Besucher bringen ihre defekten Geräte mit.","Bei etwa zwei Dritteln der Geräte gelingt die Reparatur.","Heute erlebt das Reparieren ein Comeback.","Sie schätzen die Gemeinschaft.","Teilweise fehlen auch Ersatzteile.","Neue Geräte sind oft billiger als eine Reparatur.","Viele Geräte stammen aus Asien."],
 [("d","Hoy vuelve la reparación."),("b","Los visitantes traen aparatos."),("c","Dos tercios se arreglan."),("f","Faltan piezas."),("a","La UE: obligar a fabricantes."),("e","Comunidad.")]),
T2(17,"Was Schlaf mit dem Gedächtnis zu tun hat","""
Wer vor einer Prüfung die ganze Nacht lernt, tut sich selbst keinen Gefallen. (10) ___ Während wir schlafen, sortiert das Gehirn die Erlebnisse des Tages.
Wichtige Informationen werden dabei gefestigt. (11) ___ So bleibt Platz für Neues.
Besonders wichtig sind die Tiefschlafphasen. (12) ___ Wer zu wenig schläft, verpasst genau diese Phasen.
Forscher haben dies in Experimenten gezeigt. (13) ___ Am nächsten Tag konnte sich die Gruppe, die geschlafen hatte, an deutlich mehr Wörter erinnern.
Auch ein kurzer Mittagsschlaf kann helfen. (14) ___ Wichtig ist allerdings, nicht länger als zwanzig Minuten zu schlafen.
Schüler und Studierende sollten deshalb ihre Lernzeiten gut planen. (15) ___ Am Abend vor der Prüfung genügt eine kurze Wiederholung, dann sollte man ins Bett gehen.
""",["Sonst wacht man müde und benommen auf.","In diesen Phasen werden Inhalte vom Kurzzeit- ins Langzeitgedächtnis übertragen.","Unwichtiges wird dagegen gelöscht.","Denn Schlaf spielt eine zentrale Rolle beim Lernen.","Zwei Gruppen lernten Vokabeln, eine schlief danach, die andere blieb wach.","Es ist besser, über mehrere Tage verteilt zu lernen.","Kinder brauchen mehr Schlaf als Erwachsene.","Viele Menschen träumen jede Nacht."],
 [("d","El sueño es central."),("c","Lo no importante se borra."),("b","Sueño profundo: memoria a largo plazo."),("e","Experimento con dos grupos."),("a","Más de 20 minutos: cansado."),("f","Repartir en varios días.")]),
T2(18,"Bienen in der Stadt","""
Bienen gelten als bedroht. (10) ___ In der Stadt dagegen fühlen sich viele Arten überraschend wohl.
Das liegt vor allem an der Vielfalt der Pflanzen. (11) ___ In Parks, Gärten und auf Balkonen blüht dagegen fast das ganze Jahr etwas.
Immer mehr Städter halten deshalb selbst Bienen. (12) ___ Die Imker stellen ihre Kästen auf Dächer, in Hinterhöfe oder sogar auf Balkone.
Doch Experten warnen vor zu viel Begeisterung. (13) ___ Wenn es zu viele Honigbienen gibt, finden die Wildbienen nicht mehr genug Nahrung.
Wer Bienen helfen will, muss nicht unbedingt imkern. (14) ___ Auch ein kleiner Balkonkasten mit Lavendel oder Thymian ist eine wertvolle Nahrungsquelle.
Einige Städte gehen mit gutem Beispiel voran. (15) ___ Statt kurz gemähtem Rasen wachsen dort jetzt bunte Blumenwiesen.
""",["Auf dem Land finden sie oft nur Felder mit einer einzigen Pflanzenart.","Honigbienen machen nur einen kleinen Teil der Bienenarten aus.","Es reicht, Pflanzen anzubauen, die Bienen mögen.","Vor allem in ländlichen Gebieten ist ihre Zahl stark zurückgegangen.","Sie haben öffentliche Grünflächen in Wildwiesen verwandelt.","Imkerkurse sind oft schon Monate im Voraus ausgebucht.","Bienen stechen nur, wenn sie sich bedroht fühlen.","Honig aus der Stadt schmeckt anders."],
 [("d","En el campo han disminuido."),("a","Campos de una sola planta."),("f","Cursos llenos."),("b","Abejas melíferas vs. silvestres."),("c","Basta con plantas."),("e","Prados silvestres.")]),
T2(19,"Der Trend zum Kleinstbetrieb","""
Immer mehr Menschen machen sich mit einem kleinen Geschäft selbstständig. (10) ___ Sie verkaufen handgemachten Schmuck, bieten Yogastunden an oder reparieren Fahrräder.
Möglich macht das vor allem das Internet. (11) ___ Ein eigenes Ladenlokal ist dafür nicht nötig.
Viele Gründer wünschen sich mehr Freiheit. (12) ___ Sie wollen selbst entscheiden, wann und wie viel sie arbeiten.
Die Realität sieht allerdings oft anders aus. (13) ___ Hinzu kommen Buchhaltung, Steuern und Kundenanfragen, die viel Zeit kosten.
Auch finanziell ist die Selbstständigkeit ein Risiko. (14) ___ Deshalb behalten viele zunächst einen Teilzeitjob, bis das eigene Geschäft genug abwirft.
Beratungsstellen empfehlen, vor der Gründung einen genauen Plan zu machen. (15) ___ So lassen sich viele Fehler vermeiden.
""",["Wer krank wird oder keine Aufträge hat, verdient nichts.","Über Plattformen und soziale Netzwerke erreichen sie Kunden in ganz Deutschland.","Viele Kleinunternehmer arbeiten mehr als früher als Angestellte.","Oft sind es Menschen, die ihr Hobby zum Beruf machen.","Dazu gehört auch, realistisch zu berechnen, wie viel man verdienen muss.","Der feste Arbeitsalltag im Büro war ihnen zu eng.","Große Firmen stellen weniger Mitarbeiter ein.","Die meisten Gründer sind über fünfzig."],
 [("d","Hobby convertido en profesión."),("b","Internet: plataformas."),("f","Libertad: la oficina les agobiaba."),("c","Realidad: trabajan más."),("a","Riesgo: sin pedidos no hay ingresos."),("e","Plan: calcular cuánto hay que ganar.")]),
T2(20,"Warum Kinder draußen spielen sollten","""
Kinder verbringen heute deutlich weniger Zeit im Freien als ihre Eltern und Großeltern. (10) ___ Das hat Folgen für ihre Gesundheit und Entwicklung.
Beim Spielen draußen bewegen sich Kinder automatisch mehr. (11) ___ Sie klettern auf Bäume, balancieren auf Mauern und rennen um die Wette.
Auch für die Augen ist Tageslicht wichtig. (12) ___ Augenärzte empfehlen daher, dass Kinder mindestens zwei Stunden am Tag draußen verbringen.
Außerdem lernen Kinder im Freien, Risiken einzuschätzen. (13) ___ Wer schon einmal von einem niedrigen Ast gefallen ist, klettert beim nächsten Mal vorsichtiger.
Viele Eltern haben allerdings Angst vor Verletzungen oder vor dem Verkehr. (14) ___ Fachleute raten, den Kindern schrittweise mehr Freiheit zu geben.
Auch Städte können etwas tun. (15) ___ Einige haben Straßen in Wohngebieten an Nachmittagen für Autos gesperrt, damit Kinder dort spielen können.
""",["Sie lassen ihre Kinder deshalb lieber zu Hause.","Untersuchungen zeigen, dass Kinder, die viel drinnen sind, häufiger kurzsichtig werden.","Kleine Unfälle gehören dazu und machen Kinder vorsichtiger.","Dabei trainieren sie Muskeln, Gleichgewicht und Ausdauer.","Spielplätze allein reichen nicht aus, Kinder brauchen auch freie Flächen.","Studien zufolge spielen viele nicht einmal eine Stunde pro Tag im Freien.","Spielzeug aus Holz ist besonders gesund.","Im Winter wird es früh dunkel."],
 [("f","Menos de una hora al día."),("d","Músculos, equilibrio."),("b","Miopía."),("c","Pequeños accidentes enseñan."),("a","Miedo: los dejan en casa."),("e","Ciudades: espacios libres.")]),
]
PRACTICAS+=[
T3(1,"Die Frau, die Bäume zählt","""
Wenn Dr. Johanna Weiler morgens in den Wald geht, hat sie ein Maßband, ein Tablet und eine Thermoskanne dabei. Seit fünfzehn Jahren untersucht die Forstwissenschaftlerin, wie sich die Wälder im Harz verändern. „Als ich anfing, war das ein Nischenthema“, erzählt sie. „Heute ruft mich fast jede Woche eine Zeitung an.“
Der Grund ist offensichtlich: Große Teile der Fichtenwälder sind in den letzten Jahren abgestorben. Trockene Sommer haben die Bäume geschwächt, der Borkenkäfer hat den Rest erledigt. Wo früher dichter Wald stand, ragen heute graue Stämme in den Himmel. Viele Besucher sind schockiert. Weiler sieht das differenzierter. „Natürlich ist es traurig. Aber die Fichte war hier nie zu Hause. Man hat sie vor zweihundert Jahren gepflanzt, weil sie schnell wächst und gutes Bauholz liefert.“
Ihre Forschung zeigt, dass sich der Wald an vielen Stellen von selbst erholt. Zwischen den toten Stämmen wachsen junge Buchen, Birken und Ebereschen. „Wenn man die Natur lässt, entsteht ein Mischwald, der viel widerstandsfähiger ist“, sagt Weiler. Allerdings dauere das Jahrzehnte, und nicht überall funktioniere es.
Mit dieser Meinung macht sie sich nicht nur Freunde. Waldbesitzer, die vom Holzverkauf leben, wollen schnell wieder pflanzen, und zwar Bäume, die Geld bringen. Weiler versteht das. „Ich habe kein Problem damit, dass man pflanzt. Ich wünsche mir nur, dass man genauer hinschaut, was der Boden und das Klima in Zukunft hergeben.“
Für ihre Arbeit hat sie im letzten Jahr einen Preis bekommen. Das Preisgeld hat sie in ein Projekt mit Schulen gesteckt: Schüler pflanzen auf einer Versuchsfläche verschiedene Baumarten und beobachten über Jahre, welche am besten wachsen. „Die Kinder von heute sind die Förster von morgen“, sagt Weiler.
""",[("Was hat sich für Frau Weiler in den letzten Jahren verändert?",["Ihr Thema findet viel mehr öffentliches Interesse.","Sie arbeitet in einem anderen Wald.","Sie hat eine neue Forschungsmethode entwickelt."],"Ahora la llama la prensa."),
 ("Warum sind viele Fichten abgestorben?",["Wegen Trockenheit und Schädlingen.","Weil sie zu alt waren.","Weil sie gefällt wurden."],"Sequía y escarabajo."),
 ("Was sagt Frau Weiler über die Fichte im Harz?",["Sie ist dort ursprünglich nicht heimisch.","Sie ist der wichtigste Baum der Region.","Sie wächst dort besonders langsam."],"Plantada hace 200 años."),
 ("Was zeigt Frau Weilers Forschung?",["Der Wald kann sich teilweise selbst erneuern.","Ohne neue Pflanzungen wächst dort kein Wald mehr.","Buchen wachsen schneller als Fichten."],"Se recupera solo en muchos sitios."),
 ("Wie steht Frau Weiler zu den Waldbesitzern?",["Sie hat Verständnis, wünscht sich aber mehr Überlegung.","Sie lehnt jede neue Pflanzung ab.","Sie arbeitet seit vielen Jahren eng mit ihnen zusammen."],"Entiende, pide mirar más."),
 ("Was hat Frau Weiler mit dem Preisgeld gemacht?",["Sie finanziert ein Projekt mit Schülern.","Sie hat für ihre Forschung neue Messgeräte gekauft.","Sie hat ein Stück Wald gekauft."],"Proyecto escolar.")]),
T3(2,"Eine Bäckerei gegen den Trend","""
Um drei Uhr morgens brennt in der Backstube von Thomas Engel schon Licht. Der 41-Jährige knetet Teig, formt Brote und schiebt die ersten Bleche in den Ofen. Seine Bäckerei in einem Stadtteil von Kassel ist eine der letzten unabhängigen Bäckereien der Stadt. „Vor zwanzig Jahren gab es hier im Viertel noch fünf Bäcker“, erzählt er. „Heute gibt es nur noch mich und zwei Filialen großer Ketten.“
Engel hat den Betrieb vor acht Jahren von seinem Vater übernommen. Eigentlich wollte er nie Bäcker werden. Nach dem Abitur studierte er Betriebswirtschaft und arbeitete einige Jahre in einer Unternehmensberatung. „Ich habe gut verdient, aber ich war unglücklich. Ich habe Zahlen hin und her geschoben, ohne etwas Echtes herzustellen.“ Als sein Vater krank wurde, kehrte er zurück und machte mit 33 die Ausbildung.
Statt mit den Ketten über den Preis zu konkurrieren, setzt Engel auf Qualität. Sein Sauerteig reift bis zu 48 Stunden, er verwendet Mehl von einer Mühle aus der Region und verzichtet auf Fertigmischungen. Das hat seinen Preis: Ein Brot kostet bei ihm fast doppelt so viel wie im Supermarkt. „Natürlich verliere ich dadurch Kunden. Aber die, die kommen, kommen wegen des Geschmacks.“
Sein Wissen aus der Beratung hilft ihm trotzdem. Er hat einen Onlineshop aufgebaut, über den Stammkunden vorbestellen können. So backt er weniger auf Vorrat und wirft kaum noch Brot weg. Was am Abend übrig bleibt, holt eine Tafel ab.
Das größte Problem ist der Nachwuchs. Seit drei Jahren sucht Engel einen Auszubildenden. „Wer will schon mitten in der Nacht aufstehen?“, fragt er. Trotzdem gibt er nicht auf. Mit Schulen in der Umgebung organisiert er Backkurse, damit junge Leute das Handwerk kennenlernen.
""",[("Wie hat sich die Situation der Bäckereien im Viertel verändert?",["Es gibt viel weniger kleine Bäckereien.","Es sind viele neue Bäckereien entstanden.","Die Ketten haben das Viertel verlassen."],"De cinco a uno."),
 ("Warum hat Thomas Engel seinen früheren Beruf aufgegeben?",["Er fand seine Arbeit nicht sinnvoll.","Er hat zu wenig verdient.","Er hat seine Stelle verloren."],"No hacía nada real."),
 ("Wie unterscheidet sich Engels Bäckerei von den Ketten?",["Er arbeitet aufwendiger und teurer.","Er bietet günstigere Preise an.","Er verkauft mehr verschiedene Brotsorten."],"Calidad, el doble de precio."),
 ("Wie nutzt Engel seine Erfahrung aus der Beratung?",["Er hat ein System zum Vorbestellen eingeführt.","Er berät andere Bäckereien.","Er hat eine zweite Filiale eröffnet."],"Tienda online."),
 ("Was passiert mit dem Brot, das abends übrig ist?",["Es wird an Bedürftige weitergegeben.","Es wird am nächsten Tag billiger verkauft.","Es wird weggeworfen."],"La recoge una Tafel."),
 ("Was tut Engel gegen den Nachwuchsmangel?",["Er bietet Backkurse für Schüler an.","Er zahlt höhere Löhne.","Er hat die Arbeitszeiten geändert."],"Cursos con escuelas.")]),
T3(3,"Leben ohne Plastik – ein Selbstversuch","""
Als die Journalistin Mira Hansen beschloss, einen Monat lang ohne Plastik zu leben, dachte sie, es würde nicht besonders schwer. Schon am ersten Morgen merkte sie, wie sehr sie sich getäuscht hatte. Zahnbürste, Shampooflasche, Frischhaltefolie – überall war Plastik. „Ich habe zum ersten Mal wirklich wahrgenommen, wie selbstverständlich es in meinem Alltag ist“, sagt sie.
Der Einkauf wurde zur größten Herausforderung. Im Supermarkt sind Gemüse, Käse und Nudeln fast immer verpackt. Hansen wich auf den Wochenmarkt und einen Unverpackt-Laden aus, wo sie Reis, Mehl und Nüsse in mitgebrachte Gläser füllte. Das kostete Zeit: Statt einmal pro Woche in den Supermarkt zu gehen, war sie jetzt an drei Orten unterwegs.
Überraschend war für sie, wie viele Menschen ihr halfen. Der Käsehändler auf dem Markt packte ihren Käse in ihre eigene Dose, die Bäckerin legte die Brötchen in ihren Stoffbeutel. Nur an der Fleischtheke im Supermarkt wurde sie abgewiesen: Aus hygienischen Gründen dürfe man keine Behälter von Kunden annehmen.
Am schwierigsten war es bei Medikamenten und Kosmetik. „Als ich Kopfschmerzen hatte, musste ich eine Ausnahme machen.“ Statt Duschgel benutzte sie feste Seife, statt Wattestäbchen gar nichts.
Nach dem Monat zieht sie eine gemischte Bilanz. Ganz ohne Plastik zu leben, hält sie für unrealistisch. Aber viele Gewohnheiten hat sie beibehalten: den Einkauf auf dem Markt, die eigenen Dosen, die feste Seife. „Es geht nicht darum, perfekt zu sein“, sagt Hansen. „Jede Verpackung, die man spart, ist ein kleiner Schritt.“ Ihre Kritik richtet sich vor allem an die Industrie: Solange fast alle Produkte verpackt seien, sei es für Einzelne kaum möglich, auf Plastik zu verzichten.
""",[("Was stellte Mira Hansen am ersten Tag fest?",["Plastik ist in ihrem Alltag überall.","Der Versuch ist ganz einfach.","Sie hat schon vorher wenig Plastik benutzt."],"Estaba en todas partes."),
 ("Welche Folge hatte der Versuch für den Einkauf?",["Er dauerte länger.","Er war günstiger.","Er war nur im Supermarkt möglich."],"Tres lugares."),
 ("Wie reagierten die meisten Verkäufer?",["Sie unterstützten sie.","Sie lehnten ihre Behälter ab.","Sie verlangten mehr Geld."],"La ayudaron."),
 ("Warum wurde sie an der Fleischtheke abgewiesen?",["Wegen der Hygienevorschriften.","Weil ihr Behälter zu klein war.","Weil das Fleisch schon verpackt war."],"Higiene."),
 ("Wann musste Hansen eine Ausnahme machen?",["Als sie Medikamente brauchte.","Beim Kauf von Brot.","Beim Kauf von Seife und Shampoo."],"Dolor de cabeza."),
 ("Was meint Hansen nach dem Monat?",["Die Industrie trägt die Hauptverantwortung.","Jeder kann leicht ganz ohne Plastik leben.","Der Versuch war sinnlos."],"Crítica a la industria.")]),
]
PRACTICAS+=[
T3(4,"Ein Lehrer auf Rädern","""
Jeden Montagmorgen startet Markus Brenner seinen umgebauten Kleinbus und fährt in eines von sieben Dörfern im Bayerischen Wald. Im Bus: Regale voller Bücher, zwei Laptops, ein Beamer und ein kleiner Tisch. Brenner ist Lehrer, aber seine Schule hat Räder. Das Projekt „Lernbus“ bietet in Orten, in denen es keine Bibliothek und kein Jugendzentrum mehr gibt, Nachhilfe, Leseförderung und Computerkurse an.
Die Idee entstand vor vier Jahren, als die letzte Dorfschule in der Gegend geschlossen wurde. Seitdem fahren die Kinder jeden Tag mit dem Bus in die Kreisstadt, oft eine Stunde pro Strecke. „Nachmittags waren sie dann zu müde, um noch etwas zu unternehmen, und für Nachhilfe hätten sie wieder in die Stadt fahren müssen“, erklärt Brenner. Also kommt die Nachhilfe jetzt zu ihnen.
Finanziert wird das Projekt von einer Stiftung und den Gemeinden. Für die Familien ist es kostenlos. Das war Brenner besonders wichtig, denn viele Familien in der Region haben wenig Geld.
Nicht nur Kinder nutzen den Bus. Am Abend kommen oft ältere Dorfbewohner, die lernen wollen, wie man Videoanrufe macht oder Bankgeschäfte online erledigt. „Manchmal sitzen ein Zehnjähriger und eine Achtzigjährige nebeneinander, und der Junge erklärt der Frau das Tablet“, erzählt Brenner lachend.
Ganz ohne Schwierigkeiten läuft es nicht. Im Winter sind manche Straßen wegen Schnee kaum befahrbar, und mehr als acht Personen passen nicht in den Bus. Brenner wünscht sich deshalb einen zweiten Bus und eine Kollegin. Die Stiftung hat bereits signalisiert, dass sie das Projekt verlängern möchte. Andere Landkreise haben sich das Modell schon angesehen und überlegen, es zu übernehmen.
""",[("Was ist der „Lernbus“?",["Ein mobiles Bildungsangebot für Dörfer.","Ein Schulbus in die Kreisstadt.","Eine Bibliothek in einer Dorfschule."],"Escuela con ruedas."),
 ("Warum wurde das Projekt gegründet?",["Weil die Dorfschule geschlossen wurde.","Weil es zu wenige Lehrer gab.","Weil die Kinder schlechte Noten hatten."],"Cierre de la escuela."),
 ("Was war Brenner besonders wichtig?",["Dass das Angebot nichts kostet.","Dass die Kinder in die Stadt fahren.","Dass die Gemeinden alles bezahlen."],"Gratis para familias."),
 ("Wer nutzt den Bus am Abend?",["Ältere Menschen aus dem Dorf.","Lehrer aus der Kreisstadt.","Eltern, die Deutsch lernen."],"Mayores."),
 ("Was erzählt Brenner über Jung und Alt?",["Kinder helfen manchmal den Älteren.","Die Generationen lernen getrennt.","Ältere bringen den Kindern Lesen bei."],"El niño explica la tablet."),
 ("Was wünscht sich Brenner für die Zukunft?",["Mehr Platz und mehr Personal.","Einen festen Raum im Dorf.","Weniger Fahrten im Winter."],"Segundo bus y compañera.")]),
T3(5,"Wenn Roboter pflegen","""
In einem Pflegeheim in Nürnberg rollt seit einem Jahr ein ungewöhnlicher Mitarbeiter über die Flure. Der Roboter ist etwa einen Meter groß, hat ein Display als Gesicht und kann sprechen. Er erinnert die Bewohner an ihre Medikamente, spielt mit ihnen Gedächtnisspiele und bringt Getränke. Die Heimleitung testet ihn im Rahmen eines Forschungsprojekts.
Am Anfang waren die Bewohner skeptisch. „Viele hatten Angst, dass die Maschine die Pflegekräfte ersetzen soll“, sagt die Pflegedienstleiterin Sabine Koch. Diese Sorge habe sich schnell gelegt. Der Roboter übernimmt nur Aufgaben, die die Pflegekräfte sonst neben ihrer eigentlichen Arbeit erledigen müssen. „So haben wir mehr Zeit für das, was wirklich wichtig ist: Gespräche, Körperpflege, Trost.“
Einige Bewohner haben sich sogar mit dem Roboter angefreundet. Eine 89-jährige Frau begrüßt ihn jeden Morgen mit seinem Namen und erzählt ihm von ihren Träumen. Kritiker sehen genau darin ein Problem. Es sei bedenklich, wenn alte Menschen emotionale Beziehungen zu Maschinen aufbauen, weil echte Menschen fehlen.
Koch kennt diese Kritik. „Der Roboter ist kein Ersatz für menschliche Zuwendung, und das soll er auch nicht sein. Aber wenn er jemandem ein Lächeln entlockt, ist das doch etwas Gutes.“
Technisch gibt es noch Grenzen. Der Roboter versteht nicht alle Dialekte, und Treppen kann er nicht steigen. Außerdem ist er teuer: Ein Gerät kostet so viel wie das Jahresgehalt einer Pflegekraft. Ob er nach dem Ende des Projekts bleibt, ist daher noch offen. Die Forscher wollen zunächst auswerten, ob sich die Lebensqualität der Bewohner tatsächlich verbessert hat.
""",[("Welche Aufgaben übernimmt der Roboter?",["Kleinere Hilfsaufgaben im Alltag.","Die Körperpflege der Bewohner.","Die Verwaltung des Heims."],"Medicinas, juegos, bebidas."),
 ("Wovor hatten viele Bewohner am Anfang Angst?",["Dass Menschen durch Maschinen ersetzt werden.","Dass der Roboter gefährlich ist.","Dass sie die neue Technik nicht verstehen würden."],"Sustituir al personal."),
 ("Welchen Vorteil sieht Frau Koch?",["Die Pflegekräfte gewinnen Zeit für wichtige Dinge.","Das Heim spart Personal.","Die Bewohner nehmen seitdem viel weniger Medikamente."],"Más tiempo para hablar."),
 ("Was kritisieren manche Menschen?",["Alte Menschen könnten Bindungen zu Maschinen aufbauen.","Der Roboter ist zu langsam.","Die Bewohner wurden vor dem Kauf nicht nach ihrer Meinung gefragt."],"Relaciones con máquinas."),
 ("Welches technische Problem wird genannt?",["Der Roboter versteht nicht jede Aussprache.","Der Roboter fällt oft aus.","Der Roboter kann nicht sprechen."],"Dialectos."),
 ("Was steht noch nicht fest?",["Ob der Roboter im Heim bleibt.","Wer das Projekt leitet.","Wie viel der Roboter kostet."],"Depende de la evaluación.")]),
T3(6,"Die zweite Karriere","""
Mit 52 Jahren stand Bernd Kowalski vor einer schwierigen Entscheidung. Das Unternehmen, für das er fast dreißig Jahre als Elektroingenieur gearbeitet hatte, schloss sein Werk. Er hätte nach Süddeutschland umziehen können, wo die Firma einen neuen Standort hatte. Doch seine Frau hatte eine feste Stelle, und die Tochter ging noch zur Schule. „Ich wollte meine Familie nicht für einen Job auseinanderreißen“, sagt er.
Kowalski schickte Dutzende Bewerbungen ab, bekam aber fast nur Absagen. „Man hat mir nie offen gesagt, dass ich zu alt bin, aber ich habe es gespürt.“ Nach einem halben Jahr fiel ihm eine Anzeige auf: Eine Berufsschule suchte Lehrer für Elektrotechnik, auch Quereinsteiger ohne pädagogische Ausbildung.
Heute, drei Jahre später, unterrichtet Kowalski Auszubildende zum Elektroniker. Den Wechsel bereut er nicht, auch wenn der Anfang hart war. „Ich wusste alles über Schaltpläne, aber nichts darüber, wie man 25 Jugendliche dazu bringt, zuzuhören.“ Neben dem Unterricht musste er zwei Jahre lang an Seminaren teilnehmen, um die pädagogische Qualifikation nachzuholen.
Was ihm hilft, ist seine Erfahrung aus der Praxis. „Die Jugendlichen merken, dass ich weiß, wovon ich rede. Ich erzähle ihnen von echten Projekten und Fehlern, die ich selbst gemacht habe.“ Finanziell hat er sich etwas verschlechtert, aber er hat geregelte Arbeitszeiten und Ferien.
Berufsschulen sind auf Quereinsteiger wie ihn angewiesen. In technischen Fächern fehlen bundesweit Tausende Lehrkräfte. Kowalski rät anderen in seiner Situation, den Schritt zu wagen. „Man darf nur nicht erwarten, dass man am ersten Tag ein guter Lehrer ist. Das muss man lernen wie jedes Handwerk.“
""",[("Warum ist Kowalski nicht mit seiner Firma umgezogen?",["Wegen seiner Familie.","Weil er keinen Platz bekommen hat.","Weil er in Rente gehen wollte."],"No quería separar a la familia."),
 ("Wie verlief seine Stellensuche zunächst?",["Er hatte wenig Erfolg.","Er bekam viele Angebote.","Er suchte nur im Ausland."],"Muchos rechazos."),
 ("Was war für Kowalski am Anfang schwierig?",["Mit den Schülern umzugehen.","Den Fachstoff zu verstehen.","Den Schulweg zu bewältigen."],"Hacer que escuchen."),
 ("Was musste Kowalski zusätzlich tun?",["Eine pädagogische Weiterbildung machen.","Ein Studium beginnen.","Eine Prüfung als Elektriker ablegen."],"Seminarios dos años."),
 ("Was schätzen die Schüler an ihm?",["Seine praktischen Erfahrungen.","Seine Strenge.","Seine moderne Technik."],"Sabe de qué habla."),
 ("Was rät Kowalski anderen?",["Den Wechsel zu wagen und geduldig zu sein.","In der alten Branche zu bleiben.","Zuerst Pädagogik zu studieren."],"Hay que aprenderlo.")]),
T3(7,"Musik gegen das Vergessen","""
In einem Seniorenheim in Hannover sitzt eine Gruppe alter Menschen im Kreis. Die meisten von ihnen leiden an Demenz. Viele erkennen ihre eigenen Kinder nicht mehr. Doch als die Musiktherapeutin Lea Brandt auf der Gitarre ein altes Volkslied anstimmt, beginnen fast alle mitzusingen – oft jede Strophe auswendig.
„Musik wird in einem anderen Teil des Gehirns gespeichert als Namen oder Gesichter“, erklärt Brandt. „Deshalb bleibt sie oft erhalten, wenn vieles andere schon verloren ist.“ Besonders gut erinnern sich die Menschen an Lieder, die sie zwischen ihrem zehnten und fünfundzwanzigsten Lebensjahr gehört haben.
Die Wirkung geht über das Erinnern hinaus. Unruhige Bewohner werden ruhiger, traurige lächeln wieder. Eine Pflegerin erzählt von einem Mann, der seit Monaten kein Wort gesprochen hatte. Beim Lied „Am Brunnen vor dem Tore“ sang er plötzlich die zweite Stimme. „Seine Tochter hat geweint, als ich es ihr erzählt habe.“
Brandt arbeitet inzwischen auch mit Angehörigen. Sie bittet sie, Playlists mit der Lieblingsmusik ihrer Eltern zusammenzustellen. So können die Familien die Musik auch bei Besuchen einsetzen. „Wenn das Gespräch nicht mehr funktioniert, kann man immer noch gemeinsam singen.“
Leider ist Musiktherapie in Deutschland keine Leistung der Krankenkassen. Das Heim in Hannover finanziert Brandts Stelle über Spenden. Fachleute fordern, dass sich das ändert, denn Studien zeigen, dass Musik den Bedarf an Beruhigungsmitteln verringern kann.
""",[("Was passiert, wenn Lea Brandt ein altes Lied spielt?",["Viele Bewohner singen mit.","Die Bewohner schlafen ein.","Die Bewohner erkennen ihre Kinder wieder."],"Cantan de memoria."),
 ("Warum erinnern sich Menschen mit Demenz an Musik?",["Musik wird im Gehirn anders gespeichert.","Sie hören jeden Tag Musik.","Sie haben früher selbst Musik gemacht."],"Otra zona del cerebro."),
 ("An welche Musik erinnern sie sich am besten?",["An Lieder aus ihrer Jugend.","An Lieder aus der Kindheit vor dem zehnten Jahr.","An neue Lieder."],"Entre los 10 y 25."),
 ("Was erzählt die Pflegerin?",["Ein stummer Mann hat beim Singen mitgemacht.","Ein Mann hat nach langer Zeit seine Tochter erkannt.","Ein Mann hat ein Instrument gespielt."],"Cantó la segunda voz."),
 ("Wie bezieht Brandt die Familien ein?",["Sie sollen Musiklisten erstellen.","Sie nehmen an der Therapie teil.","Sie bezahlen die Therapie."],"Playlists."),
 ("Wie wird Brandts Arbeit finanziert?",["Durch Spenden.","Durch die Krankenkasse.","Durch die Angehörigen."],"Donaciones.")]),
]
PRACTICAS+=[
T3(8,"Der Kampf um die Innenstadt","""
In der Fußgängerzone von Gießen stehen immer mehr Läden leer. Wo früher ein Schuhgeschäft war, hängt heute ein Schild „Zu vermieten“. Das Kaufhaus am Markt hat vor zwei Jahren geschlossen. Die Gründe sind bekannt: Online-Handel, hohe Mieten und Einkaufszentren am Stadtrand.
Doch die Stadt will sich nicht damit abfinden. Sie hat einen Teil der leeren Läden angemietet und gibt sie für ein Jahr günstig an junge Unternehmer weiter. Die Idee: Wer eine Geschäftsidee hat, aber das Risiko einer hohen Miete scheut, kann sie hier ausprobieren. Inzwischen gibt es einen Laden für Upcycling-Möbel, eine Werkstatt für Fahrräder und ein Café, das von Studierenden betrieben wird.
Lisa Nowak hat in einem der Läden ihre Keramikwerkstatt eröffnet. Kunden können ihr bei der Arbeit zusehen und an Kursen teilnehmen. „Ohne das Programm hätte ich mich das nie getraut“, sagt sie. Nach einem Jahr läuft ihr Geschäft so gut, dass sie den Laden zu normalen Bedingungen weiter mieten will.
Nicht alle Projekte sind so erfolgreich. Etwa die Hälfte der Gründer hat nach dem Jahr wieder aufgegeben. Die Stadt sieht das gelassen. „Auch das ist ein Ergebnis“, sagt die Wirtschaftsförderin. „Lieber scheitert jemand mit wenig Risiko, als dass er sich verschuldet.“
Experten halten solche Programme für sinnvoll, aber nicht für ausreichend. Innenstädte müssten sich grundsätzlich verändern: mehr Wohnungen, mehr Grün, mehr Orte zum Verweilen ohne Konsumzwang. „Die Zeiten, in denen man nur zum Einkaufen in die Stadt kam, sind vorbei“, sagt ein Stadtplaner.
""",[("Warum stehen in Gießen viele Läden leer?",["Wegen Online-Handel und hoher Mieten.","Weil die Stadt die Läden verkauft hat.","Weil es zu wenig Parkplätze gibt."],"Causas conocidas."),
 ("Was macht die Stadt mit leeren Läden?",["Sie vermietet sie günstig an Gründer.","Sie baut sie für junge Familien in Wohnungen um.","Sie verkauft sie an große Ketten."],"Alquiler barato un año."),
 ("Was ist das Besondere an Lisa Nowaks Laden?",["Man kann zusehen und selbst lernen.","Sie verkauft nur online.","Sie bietet nur sehr teure Fahrräder an."],"Ver y hacer cursos."),
 ("Was plant Lisa Nowak?",["Den Laden auch ohne Förderung weiter zu mieten.","Den Laden zu schließen.","Im nächsten Jahr in einen größeren Laden umzuziehen."],"Condiciones normales."),
 ("Wie bewertet die Stadt die Gründer, die aufgegeben haben?",["Sie sieht es als akzeptables Ergebnis.","Sie ist enttäuscht.","Sie verlangt einen Teil des Geldes zurück."],"También es un resultado."),
 ("Was fordern Experten?",["Einen grundlegenden Wandel der Innenstädte.","Mehr Einkaufszentren.","Weniger Förderprogramme."],"Viviendas, verde.")]),
T3(9,"Zwei Generationen unter einem Dach","""
Als die Studentin Amira in Freiburg eine Wohnung suchte, fand sie nichts, was sie bezahlen konnte. Dann stieß sie auf das Projekt „Wohnen für Hilfe“. Das Prinzip: Ältere Menschen, die allein in großen Wohnungen leben, vermieten ein Zimmer an Studierende. Statt Miete zu zahlen, helfen die jungen Leute im Alltag – pro Quadratmeter Wohnraum etwa eine Stunde im Monat.
Amira wohnt seit einem Jahr bei Gertrud Maier, einer 84-jährigen Witwe. Sie kauft für sie ein, trägt die Wasserkästen, hilft beim Rasenmähen und erklärt ihr das Smartphone. Nur die Nebenkosten zahlt sie selbst. „Am Anfang war es etwas ungewohnt, mit jemandem zu leben, der meine Oma sein könnte“, sagt Amira. „Aber inzwischen kochen wir oft zusammen, und sie erzählt mir Geschichten aus ihrer Jugend.“
Für Gertrud Maier war die Entscheidung nicht leicht. Ihre Kinder waren zunächst dagegen. Sie hatten Angst, dass eine Fremde ihre Mutter ausnutzen könnte. Die Organisation, die das Projekt betreut, führt deshalb vorher ausführliche Gespräche mit beiden Seiten und schließt einen schriftlichen Vertrag ab. Pflege gehört ausdrücklich nicht zu den Aufgaben der Studierenden.
Nicht jede Partnerschaft funktioniert. Manchmal passen die Gewohnheiten nicht zusammen, etwa wenn der Student spät nach Hause kommt und die Seniorin einen leichten Schlaf hat. In solchen Fällen vermittelt die Organisation und sucht notfalls eine neue Lösung.
Das Modell gibt es inzwischen in über dreißig deutschen Städten. Es hilft gleich zwei Gruppen: Studierende finden bezahlbaren Wohnraum, und ältere Menschen können länger in ihrer Wohnung bleiben und sind weniger einsam.
""",[("Wie funktioniert das Projekt „Wohnen für Hilfe“?",["Junge Leute helfen statt Miete zu zahlen.","Studierende pflegen ältere Menschen.","Ältere Menschen ziehen in Studentenwohnheime."],"Ayuda por alquiler."),
 ("Was muss Amira selbst bezahlen?",["Die Nebenkosten.","Die halbe Miete.","Nichts."],"Gastos adicionales."),
 ("Wie hat sich das Zusammenleben entwickelt?",["Die beiden verbringen gern Zeit miteinander.","Sie sehen sich trotz der gemeinsamen Wohnung kaum.","Es gibt oft Streit."],"Cocinan juntas."),
 ("Warum waren Gertrud Maiers Kinder zunächst dagegen?",["Sie fürchteten, ihre Mutter könnte ausgenutzt werden.","Sie wollten selbst einziehen.","Sie fanden die Wohnung für zwei Personen viel zu klein."],"Miedo al abuso."),
 ("Was gehört nicht zu den Aufgaben der Studierenden?",["Die Pflege.","Der Einkauf.","Die Gartenarbeit."],"Explícitamente excluida."),
 ("Was macht die Organisation bei Problemen?",["Sie vermittelt zwischen beiden Seiten.","Sie beendet sofort den Vertrag.","Sie verlangt eine Strafe."],"Media.")]),
T3(10,"Das Geheimnis der langen Ehe","""
Hilde und Werner Krause sind seit 65 Jahren verheiratet. Kennengelernt haben sie sich 1958 beim Tanzen in einem Dorfgasthaus. „Er hat mir auf die Füße getreten, und ich habe trotzdem weitergetanzt“, erzählt Hilde und lacht. Ein Jahr später haben sie geheiratet.
Leicht war ihr gemeinsames Leben nicht immer. In den ersten Jahren wohnten sie mit Werners Eltern in einem kleinen Haus, was oft zu Spannungen führte. Später verlor Werner seine Arbeit in einer Fabrik, und Hilde musste mit Putzen das Geld für die Familie verdienen. „Da hat es auch mal richtig gekracht“, gibt Werner zu.
Was hat sie zusammengehalten? Darauf haben beide eine ähnliche Antwort: Sie hätten nie aufgehört, miteinander zu reden. „Wir gehen nie schlafen, ohne einen Streit beendet zu haben“, sagt Hilde. Außerdem habe jeder seinen eigenen Bereich behalten. Werner hat jahrzehntelang im Gesangverein gesungen, Hilde ging jeden Donnerstag zum Kartenspielen mit ihren Freundinnen.
Ihre Enkelin, die selbst gerade geheiratet hat, staunt über die beiden. „Heute gibt man viel schneller auf“, meint sie. Werner sieht das etwas anders. „Früher hatten die Frauen oft keine andere Wahl. Viele sind in unglücklichen Ehen geblieben, weil sie kein eigenes Geld hatten. Dass das heute anders ist, ist gut.“
Zum Hochzeitstag hat die Familie ein Fest im selben Gasthaus organisiert, in dem sich die beiden kennengelernt haben. Und natürlich wurde getanzt – diesmal ohne Unfall.
""",[("Wie haben sich Hilde und Werner kennengelernt?",["Beim Tanzen.","Bei der Arbeit.","In der Schule."],"En una posada."),
 ("Was war in den ersten Ehejahren schwierig?",["Das Zusammenleben mit den Schwiegereltern.","Die große Entfernung zwischen ihren Arbeitsorten.","Die Krankheit eines Kindes."],"Con los padres de él."),
 ("Was passierte, als Werner arbeitslos wurde?",["Hilde verdiente das Geld.","Die Familie zog in die Stadt.","Werner machte eine Ausbildung."],"Ella limpiaba."),
 ("Was ist laut dem Paar das Geheimnis ihrer Ehe?",["Sie haben immer miteinander gesprochen.","Sie haben nie gestritten.","Sie haben ihr Leben lang alles gemeinsam gemacht."],"Hablar siempre."),
 ("Was meint Werner zu den Ehen früher?",["Viele Frauen blieben aus finanzieller Abhängigkeit.","Früher waren fast alle Ehen glücklicher als heute.","Früher hat man schneller geheiratet."],"Sin dinero propio."),
 ("Wo wurde der Hochzeitstag gefeiert?",["Am Ort ihres Kennenlernens.","Im Haus der Enkelin.","Im Haus des Gesangvereins."],"La misma posada.")]),
]
PRACTICAS+=[
T3(11,"Die Insel ohne Autos","""
Auf der Nordseeinsel Juist gibt es keine Autos. Wer hier ankommt, lässt seinen Wagen auf dem Festland stehen. Gepäck und Waren werden mit Pferdekutschen transportiert, die Einwohner fahren Fahrrad. Für viele Urlauber ist genau das der Reiz: Ruhe, frische Luft und keine Abgase.
Doch das Leben ohne Autos hat auch seine Herausforderungen. Jeder Einkauf, jede Lieferung muss mit der Fähre auf die Insel gebracht werden. Bei Sturm fällt die Fähre manchmal aus, und dann bleiben die Regale im Supermarkt leer. „Man lernt, vorauszuplanen“, sagt eine Einwohnerin, die seit dreißig Jahren auf der Insel lebt.
Auch im Notfall wird es kompliziert. Einen Krankenwagen gibt es zwar, aber für schwere Fälle muss ein Hubschrauber kommen. Ältere Menschen ziehen deshalb oft aufs Festland, wenn sie nicht mehr gut zu Fuß sind.
Ein weiteres Problem sind die Wohnungen. Weil viele Häuser an Feriengäste vermietet werden, finden Einheimische kaum noch bezahlbaren Wohnraum. Selbst Lehrer und Pflegekräfte müssen jeden Tag vom Festland pendeln, was wegen der Gezeiten nicht immer zur gleichen Zeit möglich ist.
Die Gemeinde versucht gegenzusteuern. Sie hat Wohnungen gebaut, die nur an Menschen vermietet werden, die auf der Insel arbeiten. Außerdem dürfen keine neuen Ferienwohnungen mehr entstehen. Trotzdem befürchten manche, dass Juist irgendwann nur noch eine Kulisse für Touristen sein könnte. „Eine Insel braucht Menschen, die hier leben, nicht nur Menschen, die hier Urlaub machen“, sagt der Bürgermeister.
""",[("Wie werden Waren auf der Insel transportiert?",["Mit Pferden.","Mit kleinen Elektroautos.","Mit Fahrradanhängern."],"Carruajes de caballos."),
 ("Was passiert manchmal bei schlechtem Wetter?",["Es fehlen Waren im Supermarkt.","Die Insel wird sofort evakuiert.","Die Kutschen fahren nicht."],"Estanterías vacías."),
 ("Warum ziehen ältere Menschen manchmal weg?",["Weil die medizinische Versorgung schwierig ist.","Weil es zu viele Touristen gibt.","Weil sie kein Fahrrad fahren wollen."],"Helicóptero en emergencias."),
 ("Welches Problem gibt es mit Wohnungen?",["Einheimische finden kaum bezahlbaren Wohnraum.","Es gibt auf der Insel zu viele leere Wohnungen.","Die Häuser sind sehr alt."],"Alquiler a turistas."),
 ("Was erschwert das Pendeln?",["Die Gezeiten.","Die hohen Preise der Fähre.","Die fehlenden Parkplätze."],"Mareas."),
 ("Was befürchten manche Menschen?",["Dass auf der Insel bald niemand mehr dauerhaft lebt.","Dass Autos erlaubt werden.","Dass wegen der hohen Preise keine Touristen mehr kommen."],"Solo decorado turístico.")]),
T3(12,"Spielen lernen mit 70","""
Jeden Mittwochnachmittag ist der Gemeindesaal in Würzburg voll. An zwanzig Tischen sitzen Menschen zwischen 65 und 90 Jahren und spielen Schach. Organisiert wird der Treff von Karl Bauer, einem pensionierten Mathematiklehrer. „Als ich vor fünf Jahren angefangen habe, kamen drei Leute“, erzählt er. „Heute sind es über sechzig.“
Viele der Teilnehmer hatten vorher noch nie Schach gespielt. Für sie bietet Bauer einen Anfängerkurs an, in dem er die Regeln langsam und mit viel Geduld erklärt. „Niemand muss sich schämen, wenn er etwas nicht weiß. Das ist mir wichtig.“
Dass Schach gut für das Gehirn ist, hat sich herumgesprochen. Studien deuten darauf hin, dass regelmäßiges Denken und Planen das Risiko für Demenz verringern kann. Bauer ist allerdings vorsichtig mit solchen Versprechen. „Ich bin kein Arzt. Ich kann nur sagen, dass die Leute hier wacher und fröhlicher nach Hause gehen.“
Für viele ist der soziale Aspekt mindestens genauso wichtig wie das Spiel. Nach den Partien wird Kaffee getrunken und über alles Mögliche gesprochen. Eine Teilnehmerin, die nach dem Tod ihres Mannes kaum noch das Haus verlassen hatte, sagt: „Der Mittwoch ist der wichtigste Tag meiner Woche.“
Inzwischen kommen auch Schüler aus einem benachbarten Gymnasium. Sie spielen gegen die Senioren und verlieren nicht selten. Bauer freut sich darüber besonders. „Die Jungen lernen, dass alte Menschen nicht langsam im Kopf sind, und die Alten merken, dass die Jugend nicht nur auf das Handy schaut.“
""",[("Wie hat sich der Schachtreff entwickelt?",["Er ist stark gewachsen.","Er ist kleiner geworden.","Er findet jetzt jeden Tag statt."],"De 3 a más de 60."),
 ("Was ist Karl Bauer bei Anfängern wichtig?",["Dass sich niemand für Unwissen schämt.","Dass sie schnell gewinnen.","Dass sie Bücher über Schach lesen."],"Nadie debe avergonzarse."),
 ("Was sagt Bauer über die Wirkung auf die Gesundheit?",["Er macht keine medizinischen Versprechen.","Schach verhindert Demenz bei den meisten Menschen.","Schach ist schlecht für das Herz."],"No es médico."),
 ("Was ist für viele Teilnehmer besonders wichtig?",["Der Kontakt zu anderen.","Der Wettbewerb.","Die Preise bei Turnieren."],"Aspecto social."),
 ("Was erzählt eine Teilnehmerin?",["Der Treff hat ihr nach einem Verlust geholfen.","Sie spielt seit ihrer Kindheit.","Sie hat schon mehrere Turniere im Park gewonnen."],"Tras la muerte de su marido."),
 ("Was gefällt Bauer an den Besuchen der Schüler?",["Beide Generationen bauen Vorurteile ab.","Die Schüler verlieren immer.","Die Schüler helfen beim Aufräumen."],"Aprenden unos de otros.")]),
T3(13,"Unterwegs als Reiseleiterin","""
Seit zwanzig Jahren begleitet Katrin Seidel Reisegruppen durch Europa, Asien und Südamerika. Was nach einem Traumjob klingt, ist harte Arbeit. „Ich bin nie wirklich im Urlaub“, sagt sie. „Ich bin die Erste, die aufsteht, und die Letzte, die ins Bett geht.“
Zu ihren Aufgaben gehört weit mehr als das Erklären von Sehenswürdigkeiten. Sie organisiert Transfers, verhandelt mit Hotels, tröstet Heimwehkranke und sucht nachts eine Apotheke, wenn jemand krank wird. Einmal musste sie einen Reisenden im Krankenhaus in Peru betreuen, während der Rest der Gruppe weiterreiste. „Da merkt man, wie viel Verantwortung man hat.“
Am meisten verändert hat sich in den letzten Jahren das Verhalten der Gäste. Früher hörten die Leute stundenlang zu, heute haben viele schon alles im Internet gelesen. „Manche korrigieren mich sogar mit ihrem Handy“, erzählt Seidel lachend. Sie hat darauf reagiert: Statt Jahreszahlen erzählt sie lieber persönliche Geschichten und bringt die Gruppe an Orte, die in keinem Reiseführer stehen.
Privat leidet ihr Leben unter dem Beruf. Sie ist oft monatelang unterwegs, Freundschaften zu pflegen ist schwierig. Eine Beziehung ist daran schon zerbrochen. Trotzdem möchte sie nichts anderes machen. „Wenn ich sehe, wie jemand zum ersten Mal vor den Pyramiden steht und Tränen in den Augen hat, weiß ich, warum ich das mache.“
Für die Zukunft plant sie, weniger zu reisen und stattdessen junge Reiseleiter auszubilden. Ihre Erfahrung möchte sie weitergeben, bevor sie, wie sie sagt, „selbst zu alt für zwölf Stunden Busfahrt“ ist.
""",[("Wie beschreibt Katrin Seidel ihre Arbeit?",["Als sehr anstrengend.","Als eine Art Urlaub.","Als langweilig."],"Nunca de vacaciones."),
 ("Was gehört auch zu ihren Aufgaben?",["Sich um kranke Reisende zu kümmern.","Flugtickets zu verkaufen.","Busse zu fahren."],"Farmacia, hospital."),
 ("Was ist in Peru passiert?",["Sie blieb bei einem kranken Gast.","Die Gruppe hat sich verlaufen.","Das Hotel war überbucht."],"Hospital."),
 ("Wie haben sich die Reisenden verändert?",["Sie sind oft schon gut informiert.","Sie sind ungeduldiger beim Warten.","Sie reisen lieber allein."],"Lo han leído en internet."),
 ("Wie hat Seidel darauf reagiert?",["Sie erzählt mehr persönliche Geschichten.","Sie benutzt selbst mehr das Handy.","Sie macht für junge Leute kürzere Führungen."],"Historias, lugares ocultos."),
 ("Was plant sie für die Zukunft?",["Andere auszubilden.","In Rente zu gehen.","Ein eigenes Reisebüro zu eröffnen."],"Formar a jóvenes guías.")]),
]
PRACTICAS+=[
T3(14,"Ein Jahr ohne Einkaufen","""
Als Nora Lindemann im Januar beschloss, ein Jahr lang nichts Neues zu kaufen außer Lebensmitteln und Hygieneartikeln, hielten ihre Freunde das für einen Scherz. Die 34-jährige Grafikdesignerin aus Hamburg hatte zuvor fast jedes Wochenende eingekauft, meist Kleidung, die sie dann kaum trug. „Mein Schrank war voll, aber ich hatte trotzdem das Gefühl, nichts anzuziehen zu haben.“
Die ersten Wochen waren schwer. Vor allem abends, wenn sie müde war, ertappte sie sich dabei, wie sie in Online-Shops stöberte. Sie löschte daraufhin alle Shopping-Apps von ihrem Handy und meldete sich von Newslettern ab. „Ich habe gemerkt, dass Einkaufen für mich eine Art Belohnung war, wenn ich gestresst war.“
Statt zu kaufen, begann sie, Dinge zu reparieren oder zu tauschen. Sie lernte nähen, besuchte Kleidertauschpartys und lieh sich Werkzeug in einer Leihbücherei für Gegenstände. Als ihr Laptop kaputtging, ließ sie ihn reparieren, statt einen neuen zu kaufen – eine Ausnahme, die sie vorher festgelegt hatte.
Am Ende des Jahres hatte sie über 3000 Euro gespart. Wichtiger als das Geld war ihr aber die Erkenntnis, wie wenig sie eigentlich brauchte. „Ich habe mehr Zeit, weil ich nicht ständig durch Geschäfte laufe, und ich schätze die Dinge, die ich habe, viel mehr.“
Nicht alle Gewohnheiten hat sie beibehalten. Inzwischen kauft sie wieder Kleidung, allerdings selten und gezielt, oft aus zweiter Hand. Ihre Erfahrungen hat sie in einem Blog beschrieben, der so erfolgreich war, dass ein Verlag ihr angeboten hat, ein Buch daraus zu machen.
""",[("Wie reagierten Noras Freunde auf ihren Plan?",["Sie nahmen ihn nicht ernst.","Sie wollten sofort dabei mitmachen.","Sie waren dagegen."],"Lo creían una broma."),
 ("Was war Noras Problem vor dem Experiment?",["Sie kaufte viel, was sie nicht benutzte.","Sie hatte zu wenig Geld.","Sie hatte im Alltag keine Zeit zum Einkaufen."],"Ropa que no usaba."),
 ("Was tat Nora gegen die Versuchung?",["Sie entfernte Einkaufs-Apps.","Sie gab ihr Handy weg.","Sie ging nicht mehr aus dem Haus."],"Borró las apps."),
 ("Was machte Nora, als ihr Laptop kaputtging?",["Sie ließ ihn reparieren.","Sie kaufte einen gebrauchten.","Sie lieh sich einen von Freunden."],"Excepción prevista."),
 ("Was war für Nora die wichtigste Erkenntnis?",["Dass sie mit wenig auskommt.","Dass sie viel Geld gespart hat.","Dass Nähen leicht ist."],"Lo poco que necesita."),
 ("Wie kauft Nora heute ein?",["Bewusst und oft gebraucht.","Genau so viel wie früher.","Gar nicht mehr."],"Poco y de segunda mano.")]),
T3(15,"Wenn die Feuerwehr Frauen sucht","""
Bei der Freiwilligen Feuerwehr in vielen deutschen Gemeinden fehlt Nachwuchs. Gleichzeitig ist der Anteil der Frauen noch immer gering: Nur etwa jedes zehnte Mitglied ist weiblich. Die Feuerwehr in Bad Hersfeld will das ändern und hat eine Kampagne gestartet.
Carina Vogt ist eine der Frauen, die dort mitmachen. Die 28-jährige Krankenschwester kam vor vier Jahren eher zufällig dazu, als eine Freundin sie zu einem Tag der offenen Tür mitnahm. „Ich dachte immer, man muss besonders stark sein. Aber es kommt viel mehr auf Technik und Teamarbeit an.“ Heute ist sie Gruppenführerin und leitet selbst Einsätze.
Ganz ohne Hindernisse war ihr Weg nicht. Die Schutzkleidung war anfangs nur in Männergrößen vorhanden, und im Feuerwehrhaus gab es keine Umkleide für Frauen. Einige ältere Kameraden machten Witze, die sie nicht lustig fand. „Aber die meisten haben mich von Anfang an unterstützt.“
Die Kampagne setzt auf persönliche Geschichten. In kurzen Videos erzählen Feuerwehrfrauen, warum sie dabei sind. Außerdem bietet die Feuerwehr einen Schnupperabend nur für Frauen an. Die Idee: Viele trauen sich in einer gemischten Gruppe nicht, Fragen zu stellen.
Der erste Abend war ein Erfolg. Zwölf Frauen kamen, fünf haben sich inzwischen angemeldet. Der Kommandant ist zufrieden, betont aber, dass es um mehr geht als um Zahlen. „Teams, in denen Männer und Frauen zusammenarbeiten, sind oft besser. Sie gehen Probleme unterschiedlich an.“
""",[("Was ist das Ziel der Kampagne?",["Mehr Frauen für die Feuerwehr zu gewinnen.","Mehr Geld für die Feuerwehr zu sammeln.","Mehr Einsätze zu verhindern."],"Atraer mujeres."),
 ("Wie kam Carina Vogt zur Feuerwehr?",["Durch eine Freundin.","Durch ihren Beruf im Krankenhaus.","Durch ihren Vater."],"Una amiga la llevó."),
 ("Was hat Carina an der Arbeit überrascht?",["Körperkraft ist weniger wichtig als gedacht.","Die Einsätze sind sehr selten.","Die Ausbildung dauert viel länger als gedacht."],"Técnica y equipo."),
 ("Welche Schwierigkeit hatte Carina am Anfang?",["Es fehlte passende Ausrüstung.","Sie hatte keine Zeit für die Übungen.","Sie bekam keine Einsätze."],"Ropa de talla de hombre."),
 ("Warum gibt es einen Abend nur für Frauen?",["Damit Frauen sich trauen, Fragen zu stellen.","Weil die Männer an diesem Tag keine Zeit haben.","Weil der Raum zu klein ist."],"Más confianza."),
 ("Was sagt der Kommandant über gemischte Teams?",["Sie arbeiten oft besser.","Sie sind schwieriger zu führen.","Sie brauchen mehr Training."],"Distintos enfoques.")]),
T3(16,"Die Rückkehr des Wolfs","""
Vor gut zwanzig Jahren wurde in Sachsen zum ersten Mal seit über hundert Jahren wieder ein Wolfsrudel in Deutschland nachgewiesen. Heute leben Schätzungen zufolge mehrere hundert Wölfe im Land, vor allem im Nordosten. Für Naturschützer ist das ein großer Erfolg. Für viele Schäfer dagegen ein Albtraum.
Jörg Hansen hält in Brandenburg rund 600 Schafe. Im letzten Jahr hat er bei Angriffen 40 Tiere verloren. „Man kommt morgens auf die Weide und findet tote Lämmer. Das geht einem nahe“, sagt er. Der Staat erstattet zwar den Schaden, aber nur, wenn die Herde vorher ausreichend geschützt war, etwa durch hohe Elektrozäune oder Herdenschutzhunde.
Diese Maßnahmen kosten viel Geld und Arbeit. Ein ausgebildeter Herdenschutzhund kostet mehrere tausend Euro, und Hansen braucht für seine Herde mindestens vier. Die Zäune müssen ständig kontrolliert werden. „Ich bin Schäfer geworden, weil ich draußen mit den Tieren arbeiten wollte, nicht um Zäune zu reparieren.“
Biologen weisen darauf hin, dass Wölfe Menschen in der Regel meiden. Seit ihrer Rückkehr ist in Deutschland kein Mensch von einem Wolf verletzt worden. Gleichzeitig spielen sie eine wichtige Rolle im Ökosystem, weil sie kranke und schwache Rehe und Wildschweine jagen.
Die Politik sucht nach einem Kompromiss. Einzelne Wölfe, die immer wieder geschützte Herden angreifen, dürfen inzwischen unter bestimmten Bedingungen geschossen werden. Naturschützer kritisieren das, Schäfer halten es für unzureichend. Eine Lösung, mit der alle zufrieden sind, ist nicht in Sicht.
""",[("Wie sehen Naturschützer die Rückkehr des Wolfs?",["Als Erfolg.","Als Gefahr.","Als Problem für den Tourismus."],"Gran éxito."),
 ("Wann bekommen Schäfer eine Entschädigung?",["Wenn sie ihre Tiere vorher geschützt haben.","Immer bei jedem Angriff.","Nur dann, wenn mehr als 40 Tiere getötet wurden."],"Protección previa."),
 ("Was kritisiert Jörg Hansen?",["Der Schutz der Herde kostet viel Zeit und Geld.","Die Wölfe greifen Menschen an.","Die Hunde sind zu gefährlich."],"Vallas y perros."),
 ("Was sagen Biologen über Wölfe und Menschen?",["Wölfe gehen Menschen normalerweise aus dem Weg.","Wölfe greifen oft Menschen an.","Wölfe leben gern in Städten."],"Evitan a las personas."),
 ("Welche Rolle spielen Wölfe in der Natur?",["Sie jagen kranke und schwache Tiere.","Sie schützen Schafe vor anderen Tieren.","Sie verbreiten Krankheiten."],"Ecosistema."),
 ("Wie wird die neue Regelung zum Abschuss bewertet?",["Keine Seite ist ganz zufrieden.","Alle sind damit einverstanden.","Sie wurde wieder abgeschafft."],"Críticas de ambos lados.")]),
T3(17,"Kochen für Fremde","""
Jeden Freitagabend verwandelt sich die Küche von Elena Costa in Leipzig in ein kleines Restaurant. Bis zu zehn Gäste, die sie vorher nie gesehen hat, sitzen dann an ihrem großen Holztisch und essen, was sie gekocht hat: Gerichte aus ihrer Heimat Portugal. Gebucht wird über eine Internetplattform, die private Gastgeber und Gäste zusammenbringt.
Costa kam vor sechs Jahren zum Studium nach Deutschland. „Ich habe das Essen meiner Mutter so vermisst, dass ich angefangen habe, ihre Rezepte nachzukochen“, erzählt sie. Freunde waren begeistert und schlugen ihr vor, daraus mehr zu machen.
Das Konzept ist einfach: Die Gäste zahlen einen festen Betrag, der die Kosten für Zutaten deckt und Costa einen kleinen Gewinn bringt. Reich wird sie damit nicht, aber darum geht es ihr auch nicht. „Ich liebe es, Menschen zusammenzubringen. Oft sitzen hier Studenten neben Rentnern und Geschäftsleuten, und nach dem Essen tauschen sie Telefonnummern aus.“
Rechtlich bewegt sich das private Kochen allerdings in einer Grauzone. Wer regelmäßig gegen Bezahlung kocht, braucht eigentlich eine Gewerbeanmeldung und muss Hygienevorschriften einhalten. Costa hat sich deshalb beraten lassen und ihr Angebot offiziell angemeldet. Ein Inspektor des Gesundheitsamts hat ihre Küche bereits kontrolliert.
Inzwischen denkt sie über ein eigenes Restaurant nach. Doch sie zögert. „Dann wäre es ein Geschäft wie jedes andere. Die persönliche Atmosphäre an meinem Küchentisch kann man nicht einfach kopieren.“
""",[("Wie finden die Gäste zu Elena Costa?",["Über eine Internetseite.","Über Freunde von Freunden.","Über eine Zeitungsanzeige."],"Plataforma."),
 ("Warum hat Costa angefangen, portugiesisch zu kochen?",["Sie vermisste das Essen ihrer Familie.","Sie wollte Geld verdienen.","Sie studierte Kochkunst."],"Echaba de menos a su madre."),
 ("Was ist Costa an den Abenden am wichtigsten?",["Dass sich Menschen kennenlernen.","Dass sie viel verdient.","Dass sie neue Rezepte testet."],"Reunir a la gente."),
 ("Was gilt rechtlich für privates Kochen gegen Geld?",["Es ist nicht eindeutig geregelt.","Es ist streng verboten.","Es ist in jeder Wohnung ohne Regeln erlaubt."],"Zona gris."),
 ("Was hat Costa unternommen?",["Sie hat ihr Angebot angemeldet.","Sie hat aufgehört zu kochen.","Sie hat eine größere Wohnung gemietet."],"Registro oficial."),
 ("Warum zögert Costa, ein Restaurant zu eröffnen?",["Sie fürchtet, die besondere Atmosphäre zu verlieren.","Sie hat nicht genug Geld.","Sie möchte nach Portugal zurück."],"No se puede copiar.")]),
]
PRACTICAS+=[
T3(18,"Die Wiederentdeckung des Briefes","""
In Zeiten von Messengern und E-Mails schreibt kaum noch jemand Briefe. Umso überraschender ist der Erfolg eines kleinen Vereins aus Göttingen. Er bringt Menschen zusammen, die sich gegenseitig Briefe schreiben möchten – ganz altmodisch, mit Papier, Umschlag und Briefmarke. Über 3000 Mitglieder hat der Verein inzwischen, die jüngste ist zwölf, der älteste 96.
Gegründet hat ihn die Lehrerin Petra Simon. Sie hatte bemerkt, dass ihre Schüler kaum noch in der Lage waren, einen längeren zusammenhängenden Text zu schreiben. „Sie konnten in Sekunden zehn Nachrichten tippen, aber ein Brief an die Großmutter war für sie eine Qual.“ Also begann sie, ihre Klasse mit einer Klasse in Österreich Briefe austauschen zu lassen. Die Begeisterung war so groß, dass auch Eltern und Großeltern mitmachen wollten.
Was macht den Reiz aus? Viele Mitglieder sprechen von Langsamkeit. Ein Brief braucht Tage, bis er ankommt, und die Antwort noch einmal so lange. „Man denkt mehr nach, bevor man schreibt“, sagt eine Teilnehmerin. „Und man freut sich so sehr, wenn ein Umschlag im Briefkasten liegt.“
Manche Brieffreundschaften dauern schon Jahre. Einige Mitglieder haben sich inzwischen persönlich kennengelernt. Ein Paar hat sich sogar über den Verein gefunden und im letzten Jahr geheiratet.
Ganz ohne Technik kommt der Verein allerdings nicht aus. Die Vermittlung der Brieffreunde läuft über eine Internetseite, auf der man seine Interessen angibt. Simon sieht darin keinen Widerspruch. „Das Internet ist gut, um Menschen zu finden. Um sie wirklich kennenzulernen, ist der Brief besser.“
""",[("Was ist das Besondere an dem Verein?",["Die Mitglieder schreiben sich Briefe auf Papier.","Er verkauft alte Briefmarken.","Er unterrichtet Kinder im Schreiben am Computer."],"Cartas a la antigua."),
 ("Warum hat Petra Simon den Verein gegründet?",["Ihre Schüler hatten Probleme mit längeren Texten.","Sie wollte selbst Brieffreunde finden.","Sie suchte Kontakt nach Österreich."],"No sabían escribir textos largos."),
 ("Wie entwickelte sich das Schulprojekt?",["Auch Familienmitglieder wollten teilnehmen.","Die Schüler verloren schnell das Interesse.","Es wurde von der Schule verboten."],"Padres y abuelos."),
 ("Was schätzen die Mitglieder am Briefeschreiben?",["Dass es langsam ist.","Dass es billig ist.","Dass man schnell eine Antwort bekommt."],"La lentitud."),
 ("Was erfährt man über einige Mitglieder?",["Zwei von ihnen haben geheiratet.","Sie haben einen eigenen Verein gegründet.","Sie schreiben nur noch E-Mails."],"Una pareja se casó."),
 ("Welche Rolle spielt das Internet für den Verein?",["Es hilft, passende Brieffreunde zu finden.","Es wird vollständig abgelehnt.","Die Briefe werden online verschickt."],"Para encontrar gente.")]),
T3(19,"Arbeiten, wo andere Urlaub machen","""
Morgens eine Videokonferenz, mittags ein Bad im Meer, nachmittags E-Mails auf der Terrasse: So stellen sich viele das Leben als sogenannter digitaler Nomade vor. Immer mehr Menschen, deren Beruf nur einen Laptop und eine Internetverbindung erfordert, arbeiten für einige Monate von Orten wie Lissabon, Bali oder den Kanarischen Inseln aus.
Philipp Wendt, ein 31-jähriger Programmierer aus Köln, lebt seit zwei Jahren so. „Am Anfang fühlte es sich an wie ein endloser Urlaub“, erzählt er. „Aber nach ein paar Monaten merkt man, dass Arbeit eben Arbeit bleibt, egal wo man sitzt.“ Die Zeitverschiebung macht ihm manchmal zu schaffen: Wenn seine Kollegen in Deutschland eine Besprechung haben, ist es auf Bali schon Abend.
Auch soziale Kontakte sind schwierig. Freundschaften mit anderen Nomaden sind oft oberflächlich, weil alle nach ein paar Wochen weiterziehen. „Ich vermisse es, einen Stammtisch zu haben oder Freunde, die einfach spontan vorbeikommen.“
Für die Gastländer ist das Phänomen zwiespältig. Einerseits bringen die Nomaden Geld in die lokale Wirtschaft. Andererseits steigen in beliebten Vierteln die Mieten, weil Vermieter lieber an gut verdienende Ausländer vermieten. In Lissabon protestieren Anwohner bereits dagegen.
Rechtlich ist vieles ungeklärt. Wer länger in einem Land arbeitet, muss unter Umständen dort Steuern zahlen. Einige Länder bieten inzwischen spezielle Visa für digitale Nomaden an. Wendt plant, im nächsten Jahr nach Deutschland zurückzukehren. „Ich möchte wieder irgendwo ankommen“, sagt er.
""",[("Was brauchen digitale Nomaden für ihre Arbeit?",["Vor allem einen Computer und Internet.","Ein eigenes Büro im Ausland.","Eine Arbeitserlaubnis für jedes Land."],"Portátil e internet."),
 ("Was hat Philipp Wendt mit der Zeit festgestellt?",["Die Arbeit fühlt sich überall gleich an.","Er arbeitet im Ausland weniger.","Er verdient mehr Geld."],"El trabajo sigue siendo trabajo."),
 ("Welches praktische Problem nennt Wendt?",["Die unterschiedlichen Uhrzeiten.","Das schlechte Internet.","Die hohen Flugpreise."],"Diferencia horaria."),
 ("Warum sind Freundschaften schwierig?",["Die anderen Nomaden bleiben nur kurz.","Die Einheimischen sind unfreundlich.","Er hat keine Zeit für Freunde."],"Se marchan a las pocas semanas."),
 ("Welchen Nachteil haben die Gastländer?",["Die Mieten werden teurer.","Es kommen weniger Touristen.","Die Nomaden zahlen keine Miete."],"Suben los alquileres."),
 ("Was plant Wendt?",["Wieder in Deutschland zu leben.","Ein Visum für Bali zu beantragen.","Eine eigene Firma im Ausland zu gründen."],"Volver.")]),
T3(20,"Das Museum, das zu den Menschen kommt","""
Viele Menschen gehen nie ins Museum. Sie finden es langweilig, zu teuer oder glauben, dass Kunst nichts mit ihrem Leben zu tun hat. Das Landesmuseum in Oldenburg hat deshalb ein ungewöhnliches Projekt gestartet: Statt darauf zu warten, dass die Besucher kommen, geht das Museum zu ihnen.
Ein umgebauter Lastwagen fährt seit einem Jahr durch kleine Orte in Niedersachsen. Im Inneren gibt es eine kleine Ausstellung mit Gemälden, alten Werkzeugen und Fotografien aus der Region. Die Originale bleiben aus Sicherheitsgründen im Museum, gezeigt werden hochwertige Nachbildungen. Dazu gibt es Bildschirme, auf denen man Details vergrößern kann.
„Wir halten an Marktplätzen, vor Schulen und Supermärkten“, erklärt die Projektleiterin Hanna Behrens. „Viele Leute kommen eher zufällig herein und bleiben dann eine halbe Stunde.“ Besonders beliebt sei eine Station, an der Besucher eigene alte Fotos mitbringen und scannen lassen können. Die schönsten Bilder werden später im Museum ausgestellt.
Nicht alle im Museum waren von der Idee begeistert. Einige Kollegen fürchteten, dass Kunst auf diese Weise zu stark vereinfacht werde. Behrens sieht das anders. „Wir wollen die Menschen neugierig machen. Wenn jemand danach ins Museum kommt, haben wir unser Ziel erreicht.“
Die ersten Zahlen geben ihr recht. Der Lastwagen hatte im ersten Jahr über 20.000 Besucher, und die Zahl der Museumsbesucher aus ländlichen Regionen ist deutlich gestiegen. Das Projekt soll nun um zwei Jahre verlängert werden.
""",[("Warum wurde das Projekt gestartet?",["Weil viele Menschen nicht ins Museum gehen.","Weil das Museum renoviert wird.","Weil das Museum zu viele Kunstwerke hat."],"Llegar a quien no va."),
 ("Was zeigt die Ausstellung im Lastwagen?",["Nachbildungen von Kunstwerken.","Die wertvollsten Originale.","Nur moderne Kunst."],"Réplicas."),
 ("Wo hält der Lastwagen?",["An Orten, wo viele Menschen sind.","Nur vor Museen.","Auf Raststätten an der Autobahn."],"Plazas, escuelas, supermercados."),
 ("Was können Besucher an einer Station machen?",["Eigene alte Fotos digitalisieren lassen.","Bilder kaufen.","Selbst malen."],"Escanear fotos."),
 ("Was kritisierten einige Kollegen?",["Die Kunst werde zu sehr vereinfacht.","Das Projekt sei zu teuer.","Der Lastwagen sei zu klein."],"Simplificación."),
 ("Was zeigen die ersten Ergebnisse?",["Mehr Menschen vom Land besuchen das Museum.","Das Projekt hatte bisher kaum Besucher auf dem Land.","Der Lastwagen wird verkauft."],"Aumento de visitantes rurales.")]),
]
