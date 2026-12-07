# telc Deutsch A1 (Start Deutsch 1) · Lesen · Modellsätze 2–20 propios.
# Mismo formato que Goethe A1 (el examen Start Deutsch 1 es común): dos textos R/F, anuncios a/b, carteles R/F.
from base import *

C1="Lesen Sie die zwei Texte. Kreuzen Sie an: Richtig oder Falsch?"
C2="Lesen Sie die Aufgaben und die Texte. Wo finden Sie Informationen? Kreuzen Sie an: a oder b."
C3="Lesen Sie die Texte. Kreuzen Sie an: Richtig oder Falsch?"

def T(n,texto,t1,t2,t3):
    return modelo("telc","A1",n,25,[
        teil("Teil 1",C1,[rf(*x) for x in t1],texto=texto),
        teil("Teil 2",C2,[ab(p,a,b,c,e,n*11+i+500) for i,(p,a,b,c,e) in enumerate(t2)]),
        teil("Teil 3",C3,[rf(l+"\n"+a+"\n\n"+p,v,e) for l,a,p,v,e in t3])])

TELC_A1_LESEN=[]
TELC_A1_LESEN+=[
T(2,"""Hallo Steffi,
ich bin wieder zu Hause! Der Urlaub in Österreich war sehr schön. Wir waren zehn Tage in den Bergen und sind viel gewandert. Das Hotel war klein, aber das Essen war super. Leider hat es am Ende drei Tage geregnet. Ich habe viele Fotos gemacht. Komm doch am Freitag zum Abendessen, dann zeige ich sie dir!
Viele Grüße
Anke

Liebe Kursteilnehmer,
der Computerkurs am Montag ist nicht in Raum 5, sondern in Raum 12. Bitte bringen Sie einen USB-Stick mit. Der Kurs beginnt wie immer um 17.30 Uhr. Kaffee und Wasser gibt es in der Pause im Erdgeschoss.
Ihre VHS""",
 [("Anke war zwei Wochen in Österreich.",False,"Diez días."),
  ("Am Ende vom Urlaub war das Wetter schlecht.",True,"Llovió los tres últimos días."),
  ("Steffi soll am Freitag zu Anke kommen.",True,"Invitación a cenar el viernes."),
  ("Der Computerkurs ist am Montag in Raum 5.",False,"En la 12."),
  ("Der Kurs beginnt am Montag später als sonst.",False,"«wie immer um 17.30 Uhr».")],
 [("Sie möchten am Samstag einen Ausflug mit dem Schiff machen.","Rheinschifffahrt · Fahrten Sa und So 10 und 14 Uhr · rhein-schiff.de","Segelschule Wind · Segelkurse für Anfänger, Mo–Fr · segeln-lernen.de","a","Excursión en barco el sábado."),
  ("Sie suchen Arbeit in einem Hotel.","Hotel Post · Wir suchen Zimmermädchen und Rezeptionisten · hotel-post.de","Hotel Post · Zimmer ab 65 €, Frühstück inklusive · hotel-post.de/buchen","a","Ofertas de empleo."),
  ("Sie möchten Ihren Hund am Wochenende in eine Hundeschule bringen.","Hundeschule Bello · Kurse Sa und So 10 Uhr","Tierheim · Hunde und Katzen suchen ein Zuhause","a","Escuela canina."),
  ("Sie möchten für Ihre Mutter einen Blumenstrauß nach München schicken.","blumen-versand.de · Wir liefern Blumen in ganz Deutschland","gartencenter-mueller.de · Pflanzen für Ihren Garten","a","Envío de flores."),
  ("Sie möchten in der Nacht mit dem Bus von Berlin nach Prag fahren.","Nachtbus Europa · Berlin – Prag, Abfahrt 23 Uhr","Stadtbus Berlin · Linien in der Stadt","a","Autobús nocturno a Praga.")],
 [("An der Tür vom Supermarkt:","«Ab Montag neue Öffnungszeiten: 7–22 Uhr.»","Der Supermarkt ist ab Montag bis 22 Uhr offen.",True,"Nuevo horario."),
  ("Im Hotel:","«Sauna: nur am Abend, 18–22 Uhr.»","Sie können am Morgen in die Sauna gehen.",False,"Solo por la tarde-noche."),
  ("Auf dem Bahnsteig:","«Zug nach Kiel heute von Gleis 3.»","Der Zug nach Kiel fährt heute von Gleis 3.",True,"Vía 3."),
  ("In der Wohnung:","«Bitte Fenster beim Lüften ganz öffnen, nicht kippen.»","Sie sollen das Fenster nur kippen.",False,"Abrirla del todo, no abatirla."),
  ("Am Schwimmbad:","«Heute wegen Reparatur geschlossen.»","Das Schwimmbad ist heute geöffnet.",False,"Cerrado por reparación.")]),

T(3,"""Liebe Frau Schröder,
leider bin ich krank und kann diese Woche nicht arbeiten. Ich war heute beim Arzt. Ich habe Fieber und muss bis Freitag im Bett bleiben. Die Krankmeldung schicke ich heute mit der Post. Am Montag bin ich wieder im Büro.
Viele Grüße
Tomasz Nowak

Hallo Leute,
unser Grillfest im Garten ist am Samstag ab 17 Uhr. Bitte bringt etwas zum Grillen mit. Getränke und Salat haben wir. Wer möchte, kann auch seine Kinder mitbringen. Bei schlechtem Wetter machen wir das Fest am Sonntag.
Bis dann!
Carola und Uwe""",
 [("Herr Nowak war beim Arzt.",True,"«Ich war heute beim Arzt»."),
  ("Herr Nowak kommt am Freitag wieder ins Büro.",False,"El lunes."),
  ("Herr Nowak schickt die Krankmeldung per E-Mail.",False,"Por correo postal."),
  ("Die Gäste sollen Getränke mitbringen.",False,"Bebidas ya tienen; traer algo para la parrilla."),
  ("Kinder dürfen auch kommen.",True,"«kann auch seine Kinder mitbringen».")],
 [("Sie möchten ein gebrauchtes Auto kaufen.","Autohaus Süd · Gebrauchtwagen ab 3000 €","Autovermietung Süd · Autos mieten pro Tag","a","Comprar usado."),
  ("Sie suchen einen Deutschkurs für Ihre Tochter (15).","Sprachschule Jung · Deutsch für Jugendliche 14–17 Jahre","Sprachschule Plus · Deutsch für Erwachsene ab 18","a","Para jóvenes."),
  ("Sie möchten am Abend Schach spielen.","Schachclub · Spielabend jeden Dienstag ab 19 Uhr","Spielwarenladen · Schachspiele ab 15 €","a","Jugar."),
  ("Sie möchten eine Wohnung mit Garage.","Wohnung, 3 Zimmer, Garage, 780 €","Wohnung, 3 Zimmer, Balkon, 720 €","a","Con garaje."),
  ("Sie möchten Ihr Englisch für die Arbeit verbessern.","Business English · Abendkurs für Berufstätige","English for Kids · Spielerisch lernen ab 5","a","Inglés profesional.")],
 [("Im Krankenhaus:","«Handys bitte ausschalten.»","Sie dürfen im Krankenhaus telefonieren.",False,"Apagar el móvil."),
  ("Am Kiosk:","«Zeitungen aus aller Welt.»","Am Kiosk gibt es ausländische Zeitungen.",True,"De todo el mundo."),
  ("Im Café:","«Frühstück bis 11 Uhr.»","Um 12 Uhr können Sie noch frühstücken.",False,"Hasta las 11."),
  ("In der Schule:","«Elternabend am Dienstag, 19 Uhr, Klasse 3a.»","Am Dienstag gibt es ein Treffen für Eltern.",True,"Reunión de padres."),
  ("Am Parkplatz:","«Parken nur mit Parkschein.»","Sie können hier ohne Parkschein parken.",False,"Hace falta ticket.")]),

T(4,"""Hallo Nils,
ich bin ab heute in einem neuen Fitnessstudio. Es ist nur fünf Minuten von meiner Wohnung. Ich gehe dreimal pro Woche, immer am Morgen vor der Arbeit. Der Monat kostet 30 Euro. Möchtest du auch kommen? Der erste Monat ist für neue Kunden kostenlos.
Gruß
Rafael

Liebe Nachbarn,
ich suche meine Katze! Sie heißt Mimi, sie ist grau und hat weiße Pfoten. Sie ist seit Sonntag weg. Bitte sehen Sie auch in Ihrem Keller und in der Garage nach. Rufen Sie mich bitte an: 0160 777 2345.
Danke!
Ulla Behrens, 1. Stock""",
 [("Das Fitnessstudio ist weit weg von Rafaels Wohnung.",False,"A cinco minutos."),
  ("Rafael trainiert am Abend.",False,"Por la mañana antes del trabajo."),
  ("Neue Kunden zahlen im ersten Monat nichts.",True,"El primer mes es gratis."),
  ("Mimi ist schwarz.",False,"Gris con patas blancas."),
  ("Frau Behrens sucht ihre Katze seit Sonntag.",True,"«seit Sonntag weg».")],
 [("Sie möchten Ihre alten Bücher verkaufen.","Antiquariat Blatt · Wir kaufen alte Bücher","Bücherei · Bücher leihen kostenlos","a","Comprar libros usados."),
  ("Sie suchen einen Arzt für Kinder.","Dr. Heller · Kinderarzt · Mo–Fr 8–13 Uhr","Dr. Heller · Hautarzt · Mo–Fr 14–18 Uhr","a","Pediatra."),
  ("Sie möchten heute Abend ein Konzert hören.","Jazzkeller · heute 21 Uhr: Trio Blue","Musikschule · Anmeldung für Kurse","a","Concierto esta noche."),
  ("Sie wollen eine Reise nach Spanien buchen.","reiseprofi.de · Urlaub in Spanien, Italien, Griechenland","sprachkurs-spanisch.de · Spanisch lernen","a","Reserva de viajes."),
  ("Sie suchen eine Putzhilfe für Ihre Wohnung.","Reinigungsservice Blank · Wohnungen, Büros, Fenster","Waschsalon · Waschmaschinen ab 3 €","a","Limpieza de pisos.")],
 [("Im Bus:","«Bitte während der Fahrt nicht mit dem Fahrer sprechen.»","Sie dürfen während der Fahrt mit dem Fahrer reden.",False,"No hablar al conductor."),
  ("Am Theater:","«Kasse ab 18 Uhr geöffnet.»","Um 18.30 Uhr können Sie Karten kaufen.",True,"Desde las 18 h."),
  ("Im Büro:","«Heute Betriebsausflug – Büro geschlossen.»","Das Büro ist heute offen.",False,"Excursión de empresa."),
  ("An der Tür:","«Bitte Schuhe ausziehen.»","Sie sollen die Schuhe ausziehen.",True,"Quitarse los zapatos."),
  ("Im Zoo:","«Tiere bitte nicht füttern.»","Sie dürfen den Tieren Brot geben.",False,"No dar de comer.")]),

T(5,"""Lieber Daniel,
ich habe eine gute Nachricht: Ich habe den Führerschein! Die Prüfung war gestern. Ich war sehr nervös, aber alles war gut. Jetzt möchte ich ein kleines Auto kaufen, aber es darf nicht viel kosten. Hast du eine Idee? Dein Bruder arbeitet doch in einem Autohaus.
Liebe Grüße
Jana

Hallo Frau Gruber,
ich bin die Mutter von Sami. Sami kann morgen nicht zum Fußballtraining kommen. Er hat am Nachmittag einen Termin beim Zahnarzt. Am Samstag spielt er aber beim Spiel mit.
Viele Grüße
Leila Haddad""",
 [("Jana hat die Prüfung heute gemacht.",False,"Ayer."),
  ("Jana war bei der Prüfung ruhig.",False,"Estaba muy nerviosa."),
  ("Jana möchte ein billiges Auto.",True,"«darf nicht viel kosten»."),
  ("Sami geht morgen zum Zahnarzt.",True,"Cita por la tarde."),
  ("Sami spielt am Samstag nicht mit.",False,"Sí juega el sábado.")],
 [("Sie möchten Ihre Wohnung neu einrichten. Sie brauchen ein Sofa.","Möbel Komfort · Sofas, Betten, Schränke","Baumarkt · Holz und Farben","a","Muebles."),
  ("Sie möchten am Sonntag essen gehen. Sie haben Kinder.","Restaurant Familie · Spielecke für Kinder, So geöffnet","Restaurant Luxus · Sonntag Ruhetag","a","Abre el domingo y tiene zona infantil."),
  ("Sie suchen einen Kurs: Malen für Erwachsene.","Kunstschule Pinsel · Malkurs für Erwachsene, Do 19 Uhr","Farbenhaus · Pinsel und Farben kaufen","a","Curso."),
  ("Sie möchten Ihre Hose kürzer machen lassen.","Schneiderei Nadel · Änderungen schnell und günstig","Modehaus · neue Hosen ab 29 €","a","Arreglos."),
  ("Sie möchten im Winter Ski fahren.","Skireisen Weiß · Reisen in die Alpen, Dezember–März","Strandreisen Blau · Urlaub am Meer","a","Esquí.")],
 [("An der Tür vom Arzt:","«Praxis im Urlaub bis 20. August.»","Die Praxis ist im August eine Zeit lang geschlossen.",True,"Vacaciones."),
  ("Im Kaufhaus:","«Rolltreppe außer Betrieb – bitte Aufzug benutzen.»","Sie können die Rolltreppe benutzen.",False,"No funciona."),
  ("Im Restaurant:","«Mittagsmenü 9,90 € – Mo bis Fr.»","Das Mittagsmenü gibt es auch am Samstag.",False,"Lunes a viernes."),
  ("Am Bahnhof:","«Tickets für Kinder bis 14 Jahre kostenlos mit Eltern.»","Ein Kind mit 10 Jahren fährt mit den Eltern gratis.",True,"Hasta 14."),
  ("Im Hausflur:","«Müll bitte nur in die Tonnen im Hof.»","Der Müll soll in den Hof.",True,"Contenedores del patio.")]),

T(6,"""Liebe Frau Peters,
vielen Dank für das Paket. Die Bücher sind sehr schön und meine Kinder lesen sie jeden Abend. Leider ist ein Buch kaputt: Es fehlen die Seiten 20 bis 30. Können Sie mir ein neues Buch schicken? Das kaputte Buch schicke ich gern zurück.
Mit freundlichen Grüßen
Irina Popov

Hallo Ole,
ich gehe heute einkaufen. Brauchst du etwas? Ich fahre mit dem Fahrrad, ich kann also nicht so viel tragen. Wasser kaufe ich morgen mit dem Auto. Schreib mir bis 16 Uhr!
Sandra""",
 [("Frau Popov hat ein Paket bekommen.",True,"Agradece el paquete."),
  ("Die Kinder finden die Bücher nicht gut.",False,"Las leen cada noche."),
  ("In einem Buch fehlen Seiten.",True,"De la 20 a la 30."),
  ("Sandra fährt heute mit dem Auto einkaufen.",False,"En bici; el coche, mañana."),
  ("Ole soll bis 16 Uhr antworten.",True,"«Schreib mir bis 16 Uhr»."),],
 [("Sie möchten Ihrem Kind Schwimmen beibringen lassen.","Schwimmverein Delphin · Kurse für Kinder 5–10","Sauna-Paradies · ab 16 Jahren","a","Natación infantil."),
  ("Sie suchen einen Job am Abend.","Kino Lux · Mitarbeiter für Abendkasse gesucht","Bäckerei · Verkäuferin 5–12 Uhr","a","Por la noche."),
  ("Sie möchten einen Computer reparieren lassen.","PC-Service · Reparatur und Beratung","PC-Kurs · Word und Excel lernen","a","Reparación."),
  ("Sie wollen ein Zimmer für eine Nacht. Es soll billig sein.","Hostel Mitte · Betten ab 19 €","Grandhotel · Zimmer ab 180 €","a","Barato."),
  ("Sie möchten frisches Gemüse direkt vom Bauernhof.","Hofladen Grün · Gemüse vom eigenen Feld","Supermarkt · Obst und Gemüse aus aller Welt","a","De la granja.")],
 [("An der Haltestelle:","«Bus 7 kommt alle 20 Minuten.»","Der Bus 7 kommt dreimal pro Stunde.",True,"Cada 20 minutos = tres por hora."),
  ("Am Eingang:","«Rauchen nur draußen.»","Sie dürfen drinnen rauchen.",False,"Solo fuera."),
  ("Im Supermarkt:","«Heute frischer Fisch.»","Heute gibt es Fisch.",True,"Pescado fresco."),
  ("An der Post:","«Pakete am Schalter 3.»","Pakete gibt man am Schalter 1 ab.",False,"Ventanilla 3."),
  ("Im Hotel:","«Frühstück auch aufs Zimmer – 5 € extra.»","Das Frühstück im Zimmer kostet mehr.",True,"5 € extra.")]),
]
TELC_A1_LESEN+=[
T(7,"""Hallo Birgit,
ich bin jetzt Studentin in Leipzig! Ich wohne in einer WG mit zwei Studenten. Mein Zimmer ist nicht groß, aber hell. Die Uni ist nur zehn Minuten mit der Straßenbahn. Am Wochenende arbeite ich in einem Café. Besuchst du mich im Oktober?
Liebe Grüße
Marta

Liebe Gäste,
das Hotel-Restaurant ist heute Abend geschlossen. Wir haben eine Hochzeitsfeier. Sie können im Restaurant „Zur Post“ gegenüber essen. Mit Ihrer Zimmerkarte bekommen Sie dort 10 % Rabatt.
Ihr Hotel Linde""",
 [("Marta wohnt allein.",False,"En un piso compartido con dos estudiantes."),
  ("Marta fährt mit der Straßenbahn zur Uni.",True,"Diez minutos en tranvía."),
  ("Marta arbeitet am Wochenende.",True,"En un café."),
  ("Das Hotel-Restaurant ist heute Abend offen.",False,"Cerrado por una boda."),
  ("Hotelgäste zahlen im Restaurant „Zur Post“ weniger.",True,"10 % de descuento.")],
 [("Sie möchten ein Fahrrad für Ihren Sohn (8).","Radhaus · Kinderräder ab 4 Jahren","Radhaus · E-Bikes für Erwachsene","a","Bicis infantiles."),
  ("Sie suchen am Sonntag eine Bäckerei.","Bäckerei Mohn · So 7–11 Uhr","Bäckerei Zopf · Mo–Sa 6–18 Uhr","a","Domingo."),
  ("Sie möchten mit Freunden Karaoke singen.","Karaoke-Bar Mikro · Mi–Sa ab 20 Uhr","Gesangsschule · Einzelunterricht","a","Karaoke."),
  ("Sie suchen eine Wohnung für Studenten.","Studentenwohnheim · Zimmer ab 290 €","Villa · 6 Zimmer, Pool","a","Residencia de estudiantes."),
  ("Sie möchten einen Termin beim Bürgeramt.","stadt.de/termine · Termine online buchen","stadt.de/events · Feste und Konzerte","a","Citas online.")],
 [("Am Kino:","«Filme im Original mit Untertiteln: Dienstag.»","Am Dienstag gibt es Filme in der Originalsprache.",True,"Versión original."),
  ("In der Bank:","«Bitte Abstand halten.»","Sie sollen nah beim Kunden vor Ihnen stehen.",False,"Guardar distancia."),
  ("Am Markt:","«Markt heute bis 14 Uhr.»","Am Nachmittag ist der Markt noch offen.",False,"Hasta las 14 h."),
  ("Im Zug:","«Reservierte Plätze sind markiert.»","Man sieht, welche Plätze reserviert sind.",True,"Están marcados."),
  ("In der Bibliothek:","«Getränke nur in Flaschen mit Deckel.»","Sie dürfen eine Flasche Wasser mitnehmen.",True,"Con tapa, sí.")]),

T(8,"""Liebe Tante Gisela,
vielen Dank für deine Karte zu meinem Geburtstag! Ich habe mit Freunden in einem Restaurant gefeiert. Wir waren zwölf Personen. Von meinen Eltern habe ich eine Uhr bekommen. Nächste Woche fahre ich mit meiner Freundin für drei Tage nach Paris.
Dein Simon

Hallo Herr Ali,
Ihr Auto ist fertig. Wir haben die Bremsen repariert. Sie können das Auto morgen ab 8 Uhr abholen. Bitte bezahlen Sie an der Kasse. Wir haben auch am Samstag bis 13 Uhr geöffnet.
Autowerkstatt Krug""",
 [("Simon hat zu Hause gefeiert.",False,"En un restaurante."),
  ("Simon hat von seinen Eltern eine Uhr bekommen.",True,"Un reloj."),
  ("Simon fährt nächste Woche nach Paris.",True,"Tres días con su novia."),
  ("Herr Ali kann das Auto heute abholen.",False,"Mañana desde las 8."),
  ("Die Werkstatt ist am Samstag geschlossen.",False,"Abre hasta las 13 h.")],
 [("Sie möchten Tickets für ein Fußballspiel kaufen.","tickets-sport.de · Karten für Fußball, Handball","fussball-news.de · Nachrichten und Ergebnisse","a","Entradas."),
  ("Sie suchen ein Geschenk für Ihre Freundin. Sie trägt gern Schmuck.","Juwelier Gold · Ringe und Ketten","Parfümerie Duft · Parfüm und Kosmetik","a","Joyas."),
  ("Sie möchten Ihre Eltern im Altenheim besuchen.","Seniorenheim Sonnenhof · Besuch täglich 10–19 Uhr","Kindergarten Sonnenhof · Mo–Fr 7–17 Uhr","a","Residencia de mayores."),
  ("Sie möchten in Ihrer Freizeit Theater spielen.","Theatergruppe Bühne frei · Neue Spieler willkommen!","Stadttheater · Karten für alle Vorstellungen","a","Actuar."),
  ("Sie brauchen einen Schlüssel. Ihre Tür ist zu.","Schlüsseldienst 24h · Tel. 0800 123 123","Möbelhaus · Türen und Fenster","a","Cerrajero.")],
 [("Am Eingang vom Park:","«Fahrradfahren verboten.»","Im Park darf man Fahrrad fahren.",False,"Prohibido."),
  ("Im Hotel:","«Abendessen von 18 bis 21 Uhr.»","Um 20 Uhr gibt es Abendessen.",True,"De 18 a 21."),
  ("An der Tür:","«Bitte Hund draußen lassen.»","Sie dürfen den Hund mit hineinnehmen.",False,"Fuera."),
  ("In der Schule:","«Morgen keine Schule – Feiertag.»","Morgen haben die Kinder frei.",True,"Festivo."),
  ("Im Laden:","«Umtausch nur mit Kassenbon.»","Ohne Kassenbon können Sie nichts umtauschen.",True,"Hace falta el ticket.")]),

T(9,"""Hallo Lea,
ich bin heute mit meinem Sohn beim Arzt. Er hat Bauchschmerzen. Ich kann deshalb um 15 Uhr nicht zum Tennis kommen. Können wir am Donnerstag spielen? Ich habe den ganzen Tag Zeit.
Liebe Grüße
Vera

Sehr geehrte Mieter,
am Mittwoch, 12. Mai, kommt der Hausmeister und kontrolliert die Heizung in allen Wohnungen. Er kommt zwischen 9 und 12 Uhr. Wenn Sie nicht zu Hause sind, geben Sie bitte Ihren Schlüssel bei Frau Klein im Erdgeschoss ab.
Ihre Hausverwaltung""",
 [("Vera ist krank.",False,"El enfermo es su hijo."),
  ("Vera kann heute nicht Tennis spielen.",True,"No puede ir a las 15 h."),
  ("Vera hat am Donnerstag keine Zeit.",False,"Tiene todo el día."),
  ("Der Hausmeister kommt am Vormittag.",True,"Entre 9 y 12."),
  ("Mieter, die nicht da sind, sollen ihren Schlüssel beim Hausmeister abgeben.",False,"A la señora Klein, en la planta baja.")],
 [("Sie möchten Ihre Hochzeit in einem Schloss feiern.","Schloss Rosenau · Feiern und Hochzeiten","Schloss Rosenau · Museum, Di–So 10–17 Uhr","a","Celebraciones."),
  ("Sie möchten Ihre Wäsche waschen lassen.","Wäscherei Weiß · Wir waschen und bügeln","Elektro · Waschmaschinen kaufen","a","Que la laven."),
  ("Sie suchen eine Arbeit als Krankenpfleger.","Klinikum Nord · Pflegekräfte gesucht","Klinikum Nord · Besuchszeiten","a","Empleo."),
  ("Sie möchten Ihre Kinder am Nachmittag betreuen lassen.","Hort Kunterbunt · Schulkinder 12–17 Uhr","Kita Spatz · Kinder 1–3 Jahre, bis 13 Uhr","a","Tarde, niños de escuela."),
  ("Sie möchten günstig nach London fliegen.","flug-billig.de · London ab 39 €","luxusreisen.de · London, 5-Sterne-Hotel","a","Barato.")],
 [("Im Bus:","«Hier keine Fahrkarten.»","Sie können im Bus eine Fahrkarte kaufen.",False,"No se venden."),
  ("Am Café:","«Neu: Kuchen auch zum Mitnehmen.»","Sie können Kuchen mit nach Hause nehmen.",True,"Para llevar."),
  ("Am Bahnhof:","«Gepäckaufbewahrung: Gleis 1.»","Ihren Koffer können Sie bei Gleis 1 lassen.",True,"Consigna."),
  ("In der Apotheke:","«Mittagspause 13–14 Uhr.»","Die Apotheke ist um 13.30 Uhr offen.",False,"Pausa de mediodía."),
  ("Im Schwimmbad:","«Springen vom Beckenrand verboten.»","Sie dürfen vom Rand springen.",False,"Prohibido.")]),

T(10,"""Hallo Kevin,
morgen Abend kommt im Fernsehen das Spiel Deutschland gegen Frankreich. Möchtest du es bei mir sehen? Meine Freunde Ali und Ben kommen auch. Das Spiel beginnt um 20.45 Uhr. Komm doch schon um 20 Uhr, dann essen wir vorher noch etwas.
Robert

Liebe Eltern,
die Kinder der Klasse 1b haben am Freitag ein Sommerfest. Es beginnt um 16 Uhr auf dem Schulhof. Die Kinder singen und tanzen. Bitte bringen Sie einen Kuchen oder Salat mit. Bei Regen feiern wir in der Turnhalle.
Ihr Team der Grundschule""",
 [("Robert und seine Freunde sehen ein Spiel im Stadion.",False,"En la tele, en su casa."),
  ("Kevin soll um 20 Uhr kommen.",True,"Para comer algo antes."),
  ("Das Spiel beginnt um 20 Uhr.",False,"A las 20:45."),
  ("Das Sommerfest ist am Nachmittag.",True,"A las 16 h."),
  ("Die Eltern sollen Getränke mitbringen.",False,"Tarta o ensalada.")],
 [("Sie möchten eine Brille kaufen.","Optik Klar · Brillen und Kontaktlinsen","Augenarzt Dr. Seh · Termine Mo–Do","a","Óptica."),
  ("Sie wollen am Abend schwimmen.","Hallenbad West · Mo–Fr 6–22 Uhr","Freibad Ost · 10–18 Uhr","a","Hasta las 22."),
  ("Sie suchen eine Firma, die Ihre Möbel transportiert.","Umzüge Schnell · Möbeltransport","Möbel Schnell · Küchen in 24 Stunden","a","Transporte."),
  ("Sie möchten am Wochenende einen Flohmarkt besuchen.","Flohmarkt Messeplatz · jeden 1. Sonntag im Monat","Antikmarkt · Do 15–18 Uhr","a","Domingo."),
  ("Sie suchen einen Babysitter für Samstagabend.","Babysitter-Börse · auch am Wochenende","Kinderkrippe · Mo–Fr","a","Fin de semana.")],
 [("An der Tür:","«Lieferanten bitte am Hintereingang klingeln.»","Lieferanten sollen hinten klingeln.",True,"Entrada trasera."),
  ("Im Restaurant:","«Heute: Fisch des Tages mit Kartoffeln.»","Heute gibt es Fisch.",True,"Pescado del día."),
  ("Im Krankenhaus:","«Kinder unter 12 Jahren dürfen nicht auf die Station.»","Ein Kind mit 8 Jahren darf auf die Station.",False,"Menores de 12, no."),
  ("Am Parkhaus:","«Erste Stunde kostenlos.»","Die erste Stunde kostet Geld.",False,"Gratis."),
  ("Am Kino:","«Kinder unter 6 Jahren nur mit Eltern.»","Ein Kind mit 5 Jahren darf allein ins Kino.",False,"Solo con los padres.")]),
]
TELC_A1_LESEN+=[
T(11,"""Liebe Frau Engel,
ich bin Ihre neue Kollegin, Anna Kowalski. Ich arbeite ab Montag in der Buchhaltung, im zweiten Stock. Am ersten Tag bin ich um 8 Uhr im Büro. Wo kann ich mein Auto parken? Gibt es einen Parkplatz für Mitarbeiter?
Viele Grüße
Anna Kowalski

Hallo Papa,
ich bleibe heute bei Jule. Wir lernen zusammen für den Mathetest am Freitag. Jules Mutter kocht für uns. Ich bin um 21 Uhr zu Hause. Jules Bruder bringt mich mit dem Auto.
Deine Nora""",
 [("Frau Kowalski arbeitet schon lange in der Firma.",False,"Empieza el lunes."),
  ("Frau Kowalski kommt mit dem Auto zur Arbeit.",True,"Pregunta dónde aparcar."),
  ("Die Buchhaltung ist im Erdgeschoss.",False,"En el 2.º piso."),
  ("Nora isst heute bei Jule.",True,"La madre de Jule les cocina."),
  ("Nora fährt mit dem Bus nach Hause.",False,"La lleva el hermano de Jule.")],
 [("Sie möchten Deutsch online lernen. Sie haben nur am Abend Zeit.","deutsch-live.de · Online-Kurse 19–21 Uhr","deutsch-vormittag.de · Kurse 9–12 Uhr im Zentrum","a","Online y de noche."),
  ("Sie möchten einen Hund kaufen.","Hundezüchter Wolf · Welpen abzugeben","Hundefriseur · Waschen und Schneiden","a","Cachorros."),
  ("Sie suchen einen Ort für eine Party mit 50 Gästen.","Gasthaus Krone · Saal bis 100 Personen","Café Klein · 12 Plätze","a","Sala grande."),
  ("Sie möchten Kleidung für Ihr Baby. Sie soll billig sein.","Second-Hand Baby · gebrauchte Kleidung 0–2 Jahre","Kindermode Prinz · Designermode","a","Segunda mano."),
  ("Sie möchten einen Kurs: Erste Hilfe.","Rotes Kreuz · Erste-Hilfe-Kurs Sa 9–16 Uhr","Apotheke · Pflaster und Medikamente","a","Curso.")],
 [("Auf der Autobahn:","«Tankstelle in 5 km.»","In fünf Kilometern können Sie tanken.",True,"Gasolinera."),
  ("Im Hotel:","«Handtücher bitte auf den Boden legen, wenn Sie neue möchten.»","Wenn Sie neue Handtücher wollen, legen Sie die alten auf den Boden.",True,"Así se piden toallas nuevas."),
  ("Im Supermarkt:","«Selbstbedienungskasse: nur Kartenzahlung.»","An dieser Kasse können Sie bar bezahlen.",False,"Solo tarjeta."),
  ("Im Treppenhaus:","«Frisch geputzt – Vorsicht, nass!»","Der Boden ist trocken.",False,"Mojado."),
  ("Am Museum:","«Mittwoch Eintritt frei.»","Am Mittwoch kostet das Museum nichts.",True,"Entrada libre.")]),

T(12,"""Hallo Sven,
wie geht es dir in Kanada? Bei uns ist alles gut. Opa hatte letzte Woche Geburtstag, er ist 80 geworden. Wir haben im Garten gefeiert, die ganze Familie war da – nur du nicht! Opa hat oft von dir gesprochen. Wann kommst du nach Hause? Weihnachten?
Deine Schwester Ines

Liebe Kursteilnehmer,
am Freitag machen wir keinen Unterricht im Kursraum. Wir gehen zusammen ins Museum. Wir treffen uns um 10 Uhr vor dem Museum. Der Eintritt ist für Kursteilnehmer kostenlos. Bitte bringen Sie Ihren Kursausweis mit.
Ihre Lehrerin Petra Haas""",
 [("Sven wohnt in Kanada.",True,"«wie geht es dir in Kanada?»"),
  ("Opa ist 80 Jahre alt.",True,"Ha cumplido 80."),
  ("Sven war beim Fest.",False,"«nur du nicht»."),
  ("Am Freitag ist der Unterricht im Kursraum.",False,"Van al museo."),
  ("Die Kursteilnehmer müssen keinen Eintritt bezahlen.",True,"Gratis con el carné.")],
 [("Sie suchen eine Wohnung in der Nähe vom Bahnhof.","Wohnung Bahnhofsviertel · 2 Zimmer, 3 Min. zum Bahnhof","Wohnung am Stadtrand · 3 Zimmer, ruhig","a","Junto a la estación."),
  ("Sie möchten Fahrrad fahren lernen.","Radfahrschule für Erwachsene · Kurse am Samstag","Radtouren · für geübte Fahrer","a","Aprender."),
  ("Sie möchten am Freitag Abend tanzen gehen.","Disco Neon · Fr und Sa ab 22 Uhr","Tanzcafé · So 15–18 Uhr","a","Viernes noche."),
  ("Sie wollen Ihre Steuererklärung machen lassen.","Steuerbüro Zahl · Beratung und Steuererklärung","Bank Zahl · Kredite und Konten","a","Asesoría fiscal."),
  ("Sie möchten eine Torte für eine Hochzeit bestellen.","Konditorei Süß · Torten auf Bestellung","Eiscafé Süß · 30 Eissorten","a","Pastelería.")],
 [("Am Flughafen:","«Flüssigkeiten nur bis 100 ml im Handgepäck.»","Sie dürfen eine große Flasche Wasser ins Handgepäck nehmen.",False,"Máx. 100 ml."),
  ("Im Schwimmbad:","«Badekappe Pflicht.»","Sie brauchen eine Badekappe.",True,"Obligatorio."),
  ("An der Tür:","«Geschlossene Gesellschaft.»","Heute kann jeder in das Restaurant gehen.",False,"Evento privado."),
  ("Am Bahnhof:","«Rauchen nur in den gelben Bereichen.»","Sie dürfen überall rauchen.",False,"Solo zonas amarillas."),
  ("Im Laden:","«Alles muss raus! Bis 50 % billiger.»","Viele Sachen kosten jetzt weniger.",True,"Liquidación.")]),

T(13,"""Hallo Frau Lorenz,
ich bin der Vater von Tim aus der Klasse 3c. Tim hat sein Sportzeug in der Schule vergessen: eine blaue Tasche mit Schuhen und T-Shirt. Ist die Tasche noch in der Turnhalle? Tim braucht die Sachen am Mittwoch.
Mit freundlichen Grüßen
Stefan Brandt

Liebe Mia,
danke für die Einladung zu deiner Hochzeit! Ich komme sehr gern. Leider kann mein Mann nicht mitkommen, er muss an dem Tag arbeiten. Ich komme mit dem Zug und bleibe zwei Nächte im Hotel. Kannst du mir ein Hotel empfehlen?
Liebe Grüße
Claudia""",
 [("Tim hat seine Sporttasche vergessen.",True,"En el colegio."),
  ("Die Tasche ist rot.",False,"Azul."),
  ("Tim braucht die Sachen am Montag.",False,"El miércoles."),
  ("Claudia kommt mit ihrem Mann zur Hochzeit.",False,"Él tiene que trabajar."),
  ("Claudia sucht ein Hotel.",True,"Pide recomendación.")],
 [("Sie möchten Brot selbst backen lernen.","Backkurs bei Bäckermeister Korn · jeden Samstag","Bäckerei Korn · frische Brötchen ab 6 Uhr","a","Aprender."),
  ("Ihr Kühlschrank ist kaputt.","Kundendienst Kälte · Reparatur aller Marken","Eisdiele Kälte · Eis und Kaffee","a","Reparación."),
  ("Sie möchten eine Zeitung für Ihre Stadt abonnieren.","Stadtanzeiger · Abo ab 15 € im Monat","Zeitschriften-Laden · Magazine aus aller Welt","a","Suscripción."),
  ("Sie suchen einen Platz für Ihr Zelt.","Campingplatz am See · Zelte und Wohnmobile","Outdoorladen · Zelte kaufen","a","Camping."),
  ("Sie möchten einen Pass beantragen.","Bürgerbüro · Pässe und Ausweise","Reisebüro · Reisen buchen","a","Pasaporte.")],
 [("Im Zug:","«Toilette defekt.»","Sie können die Toilette benutzen.",False,"Averiado."),
  ("Am Briefkasten:","«Leerung: Mo–Fr 17 Uhr, Sa 12 Uhr.»","Am Samstag wird der Briefkasten um 12 Uhr geleert.",True,"Recogida."),
  ("An der Tür vom Laden:","«Wir sind im Urlaub vom 1. bis 14. Juli.»","Der Laden ist Anfang Juli geschlossen.",True,"Vacaciones."),
  ("Im Restaurant:","«Hunde willkommen.»","Hunde dürfen ins Restaurant.",True,"Bienvenidos."),
  ("Im Büro:","«Bitte Licht ausmachen.»","Sie sollen das Licht anlassen.",False,"Apagarla.")]),

T(14,"""Hallo Jonas,
ich habe einen neuen Job in einer Bank. Ich arbeite von Montag bis Freitag, von 8 bis 16.30 Uhr. Die Arbeit ist gut, aber ich muss jeden Tag einen Anzug tragen. Das mag ich nicht so. Am Wochenende habe ich jetzt immer frei. Gehen wir am Samstag zusammen laufen?
Erik

Liebe Hausbewohner,
im Keller gibt es seit gestern einen Raum für Fahrräder. Der Schlüssel für den Raum ist bei Herrn Ahmadi, Wohnung 6. Bitte stellen Sie Ihre Fahrräder nicht mehr in den Hof.
Ihre Hausverwaltung""",
 [("Erik arbeitet jetzt in einer Bank.",True,"Nuevo trabajo."),
  ("Erik arbeitet auch am Samstag.",False,"Fines de semana libres."),
  ("Erik trägt gern einen Anzug.",False,"«Das mag ich nicht so»."),
  ("Der Fahrradraum ist im Hof.",False,"En el sótano."),
  ("Herr Ahmadi hat den Schlüssel.",True,"Piso 6.")],
 [("Sie möchten Möbel aus Holz selbst bauen.","Holzwerkstatt · Kurse: Möbel selber bauen","Möbelhaus · fertige Möbel","a","Construir uno mismo."),
  ("Sie möchten im Restaurant asiatisch essen.","Restaurant Bangkok · thailändische Küche","Restaurant Napoli · italienische Küche","a","Asiático."),
  ("Sie möchten Ihre Großmutter in Italien anrufen.","Telefonkarte Welt · günstig ins Ausland","Telefonbuch · Nummern in Deutschland","a","Llamadas internacionales."),
  ("Sie möchten ein Instrument mieten.","Musikhaus · Instrumente kaufen und mieten","Konzerthaus · Konzertkarten","a","Alquilar."),
  ("Sie suchen einen Kurs für Ihre Gesundheit: Rückenschmerzen.","Rückenschule · Kurse mit Physiotherapeut","Fitness-Shop · Hanteln und Matten","a","Curso de espalda.")],
 [("Im Fahrstuhl:","«Im Notfall Knopf drücken.»","Bei Problemen sollen Sie den Knopf drücken.",True,"Emergencia."),
  ("An der Kasse:","«Bitte Kleingeld!»","Sie sollen mit großen Scheinen bezahlen.",False,"Monedas."),
  ("Im Hotel:","«Rezeption 24 Stunden.»","Die Rezeption ist auch nachts besetzt.",True,"24 h."),
  ("Am Spielplatz:","«Für Hunde verboten.»","Hunde dürfen auf den Spielplatz.",False,"Prohibido."),
  ("An der Arztpraxis:","«Termine nur telefonisch.»","Sie können online einen Termin machen.",False,"Solo por teléfono.")]),

T(15,"""Liebe Frau Yıldız,
ich möchte meinen Sohn Max für den Schwimmkurs anmelden. Max ist sieben Jahre alt und kann noch nicht schwimmen. Ist im Kurs am Samstag noch ein Platz frei? Wie viel kostet der Kurs?
Mit freundlichen Grüßen
Sabine Roth

Hallo Ella,
ich habe ein Problem: Mein Handy ist kaputt. Du kannst mich im Moment nur zu Hause anrufen: 030 445566. Morgen kaufe ich ein neues Handy. Treffen wir uns trotzdem am Sonntag um 11 Uhr im Café?
Liebe Grüße
Lina""",
 [("Max kann schon schwimmen.",False,"Todavía no."),
  ("Frau Roth möchte wissen, was der Kurs kostet.",True,"Pregunta el precio."),
  ("Der Kurs ist am Sonntag.",False,"Sábado."),
  ("Lina hat ein neues Handy.",False,"Lo compra mañana."),
  ("Lina möchte Ella am Sonntag treffen.",True,"A las 11 en el café.")],
 [("Sie möchten Ihren Führerschein machen.","Fahrschule Spur · Anmeldung jederzeit","Autohaus Spur · Neuwagen","a","Autoescuela."),
  ("Sie suchen eine Arbeit im Garten.","Gärtnerei Blüte · Gärtner/in gesucht","Gärtnerei Blüte · Pflanzen kaufen","a","Empleo."),
  ("Sie möchten ein Zimmer in einer WG.","WG sucht Mitbewohnerin · 18 m², 400 €","Haus zu verkaufen · 250 000 €","a","WG."),
  ("Sie möchten am Sonntag in eine Ausstellung gehen.","Galerie Bild · Di–So 11–18 Uhr","Fotoladen · Mo–Fr","a","Domingo."),
  ("Sie möchten Medikamente im Internet bestellen.","apotheke-online.de · Versand in 24 Stunden","gesund-leben.de · Tipps für die Gesundheit","a","Farmacia online.")],
 [("Am Kiosk:","«Heute keine Zeitungen – Lieferung kommt morgen.»","Sie können heute eine Zeitung kaufen.",False,"Llegan mañana."),
  ("Im Garten:","«Bitte Rasen nicht betreten.»","Sie dürfen auf dem Rasen gehen.",False,"No pisar."),
  ("Im Kaufhaus:","«Kundentoiletten im Untergeschoss.»","Die Toiletten sind unten.",True,"Sótano."),
  ("Im Café:","«Kostenloses WLAN für Gäste.»","Gäste können gratis ins Internet.",True,"Gratis."),
  ("An der Tankstelle:","«Nur Kartenzahlung nach 22 Uhr.»","Nach 22 Uhr können Sie nicht bar bezahlen.",True,"Solo tarjeta.")]),
]
TELC_A1_LESEN+=[
T(16,"""Hallo Max,
ich bin jetzt in Zürich. Ich mache hier ein Praktikum in einem Hotel. Ich arbeite in der Küche, nicht an der Rezeption. Das ist anstrengend, aber ich lerne viel. Zürich ist schön, aber alles ist sehr teuer! Ein Kaffee kostet sechs Franken. Im September komme ich zurück.
Liebe Grüße
Luisa

Liebe Teilnehmer,
die Wanderung am Sonntag beginnt um 9 Uhr am Bahnhof. Wir fahren mit dem Zug nach Bad Tölz und wandern dann 12 Kilometer. Bitte bringen Sie Essen und Trinken mit. Die Fahrkarte kaufen wir für alle zusammen.
Wanderverein Isartal""",
 [("Luisa arbeitet an der Rezeption.",False,"En la cocina."),
  ("Luisa findet Zürich teuer.",True,"«alles ist sehr teuer»."),
  ("Luisa kommt im September zurück.",True,"En septiembre."),
  ("Die Wanderer treffen sich am Bahnhof.",True,"A las 9 h."),
  ("Jeder muss seine Fahrkarte selbst kaufen.",False,"Las compran juntas para todos.")],
 [("Sie möchten am Abend Volleyball spielen.","Sportverein · Volleyball Mi 20 Uhr","Sportgeschäft · Bälle und Netze","a","Jugar."),
  ("Sie suchen einen Elektriker.","Elektro Funke · Installationen und Reparaturen","Elektromarkt · Lampen und Kabel","a","Electricista."),
  ("Sie möchten eine Stadtrundfahrt mit dem Bus machen.","Stadtrundfahrt · Abfahrt stündlich am Rathaus","Fernbus · nach Berlin und Hamburg","a","Recorrido turístico."),
  ("Sie möchten ein Kleid für eine Hochzeit leihen.","Kleiderverleih Festlich · Abendkleider mieten","Kleidersammlung · alte Kleidung abgeben","a","Alquiler."),
  ("Sie möchten einen Platz im Altenheim für Ihren Vater.","Seniorenresidenz · Beratung und Anmeldung","Seniorentreff · Kaffee und Kuchen","a","Plaza.")],
 [("Im Zug:","«Bitte Gepäck nicht in den Gang stellen.»","Koffer dürfen im Gang stehen.",False,"No en el pasillo."),
  ("An der Tür vom Büro:","«Bitte eintreten ohne Klopfen.»","Sie können einfach hineingehen.",True,"Sin llamar."),
  ("Im Supermarkt:","«Pro Kunde nur 2 Packungen.»","Sie können fünf Packungen kaufen.",False,"Máximo 2."),
  ("Am Hotel:","«Parkplätze nur für Hotelgäste.»","Hotelgäste können hier parken.",True,"Huéspedes."),
  ("In der Bibliothek:","«Ausweis bitte zeigen.»","Sie müssen Ihren Ausweis zeigen.",True,"Enseñar carné.")]),

T(17,"""Lieber Herr Klein,
vielen Dank für das Gespräch gestern. Ich möchte die Stelle als Verkäuferin gern annehmen. Ich kann am 1. Juni anfangen. Am Anfang möchte ich lieber nur 20 Stunden pro Woche arbeiten, denn mein Kind ist noch klein.
Mit freundlichen Grüßen
Fatma Demir

Hallo Paul,
wir gehen am Freitag ins Kino, in den neuen Film mit Brad Pitt. Möchtest du mitkommen? Der Film beginnt um 19.45 Uhr. Ich habe schon zwei Karten, die dritte musst du selbst kaufen.
Gruß
Lars""",
 [("Frau Demir möchte als Verkäuferin arbeiten.",True,"Acepta el puesto."),
  ("Frau Demir möchte am Anfang Vollzeit arbeiten.",False,"Solo 20 horas."),
  ("Frau Demir hat ein Kind.",True,"«mein Kind ist noch klein»."),
  ("Lars geht am Samstag ins Kino.",False,"El viernes."),
  ("Lars hat schon eine Karte für Paul.",False,"Paul tiene que comprarse la suya.")],
 [("Sie suchen ein Hotel mit Schwimmbad.","Hotel Wellness · Pool und Sauna","Hotel Stadtmitte · zentral und günstig","a","Piscina."),
  ("Sie möchten Ihr altes Handy verkaufen.","handy-ankauf.de · Wir kaufen gebrauchte Handys","handy-vertrag.de · neue Verträge","a","Venta."),
  ("Sie möchten am Sonntagvormittag brunchen.","Café Lilie · Sonntagsbrunch 10–14 Uhr","Bar Nacht · ab 20 Uhr","a","Brunch."),
  ("Sie möchten Ihr Kind für die Schule anmelden.","Grundschule Am Hang · Anmeldung im Sekretariat","Musikschule · Anmeldung online","a","Colegio."),
  ("Sie möchten eine Waschmaschine kaufen, aber nicht in einem Laden.","haushalt-online.de · Elektrogeräte online kaufen","Elektro Huber · Hauptstraße 4","a","Online.")],
 [("Am Bahnhof:","«Zug fällt heute aus.»","Der Zug fährt heute nicht.",True,"Cancelado."),
  ("Im Hotel:","«Late Check-out bis 14 Uhr: 20 €.»","Sie können gegen Geld später gehen.",True,"Salida tardía pagando."),
  ("Im Park:","«Ballspielen erlaubt.»","Im Park darf man nicht Fußball spielen.",False,"Está permitido."),
  ("An der Arztpraxis:","«Rezepte bitte am Vormittag abholen.»","Sie holen das Rezept am Abend ab.",False,"Por la mañana."),
  ("Im Café:","«Bitte an der Theke bestellen.»","Sie bestellen an der Theke.",True,"En la barra.")]),

T(18,"""Hallo zusammen,
ich verkaufe mein Fahrrad. Es ist drei Jahre alt und in sehr gutem Zustand. Ich habe jetzt ein E-Bike und brauche das alte Fahrrad nicht mehr. Preis: 120 Euro. Sie können es am Wochenende bei mir ansehen. Bitte schreiben Sie eine SMS: 0170 123 9876.
Holger

Liebe Schülerinnen und Schüler,
am Montag beginnt die Schule eine Stunde später, um 9 Uhr. Die Lehrer haben eine Konferenz. Der Bus fährt wie immer. Wer früher kommt, kann in der Bibliothek warten.
Ihr Schulleiter""",
 [("Das Fahrrad ist neu.",False,"Tiene tres años."),
  ("Holger hat jetzt ein E-Bike.",True,"Por eso lo vende."),
  ("Man soll Holger anrufen.",False,"Mandar un SMS."),
  ("Am Montag beginnt die Schule um 9 Uhr.",True,"Una hora más tarde."),
  ("Der Bus fährt am Montag später.",False,"«wie immer».")],
 [("Sie möchten Deutsch mit einem Tandempartner üben.","Tandem-Börse · Sprachpartner finden","Übersetzungsbüro · Texte übersetzen lassen","a","Tándem."),
  ("Sie möchten eine Party mit Musik machen und brauchen einen DJ.","DJ Max · Musik für Ihre Party","Musikladen · CDs und Platten","a","DJ."),
  ("Sie möchten ein Wochenende in einem Bauernhof verbringen.","Ferien auf dem Bauernhof · Zimmer mit Frühstück","Bauernmarkt · Käse und Eier","a","Alojamiento."),
  ("Sie suchen eine Arbeit als Taxifahrer.","Taxi Blitz · Fahrer gesucht","Taxi Blitz · Tel. 22 33 44","a","Empleo."),
  ("Sie möchten Ihre Augen testen lassen.","Augenarzt Dr. Blick · Termine Mo–Fr","Brillen-Outlet · Sonnenbrillen","a","Oculista.")],
 [("Am Eingang:","«Bitte Maske tragen.»","Sie sollen eine Maske tragen.",True,"Mascarilla."),
  ("Im Hausflur:","«Ab 22 Uhr Ruhe bitte!»","Nach 22 Uhr darf man laut Musik hören.",False,"Silencio."),
  ("Im Kino:","«Essen und Trinken aus dem Kino-Shop erlaubt.»","Im Kino darf man Popcorn aus dem Kino-Shop essen.",True,"Permitido."),
  ("Am Schalter:","«Heute geschlossen – bitte Automaten benutzen.»","Sie können heute am Schalter Fahrkarten kaufen.",False,"Cerrado."),
  ("Im Restaurant:","«Tisch reserviert.»","Sie können sich an diesen Tisch setzen.",False,"Reservada.")]),

T(19,"""Liebe Oma, lieber Opa,
vielen Dank für das schöne Wochenende bei euch! Die Kinder haben noch lange von den Pferden erzählt. Ich habe meine Sonnenbrille bei euch vergessen. Sie liegt im Bad. Könnt ihr sie mir schicken?
Liebe Grüße
eure Katja

Sehr geehrte Damen und Herren,
ich möchte mein Abo für die Zeitung kündigen. Ich ziehe am 30. April nach Spanien. Bitte schicken Sie mir ab Mai keine Zeitung mehr. Meine Kundennummer ist 44521.
Mit freundlichen Grüßen
Bernd Hofer""",
 [("Katja war am Wochenende bei Oma und Opa.",True,"Les da las gracias."),
  ("Die Kinder haben Pferde gesehen.",True,"Hablaron de los caballos."),
  ("Katja hat ihre Sonnenbrille im Auto vergessen.",False,"En el baño de los abuelos."),
  ("Herr Hofer möchte keine Zeitung mehr.",True,"Cancela la suscripción."),
  ("Herr Hofer zieht im Mai nach Spanien.",False,"El 30 de abril.")],
 [("Sie möchten Ihren Geburtstag im Bowling feiern.","Bowling-Center · Kindergeburtstage und Feiern","Sportladen · Bowlingschuhe","a","Celebración."),
  ("Sie möchten Ihre Wohnung vermieten.","immo-mieten.de · Wohnungen inserieren","baumarkt.de · Werkzeug","a","Anunciar."),
  ("Sie möchten einen Yoga-Kurs am Morgen.","Yoga Studio Om · Mo–Fr 7 Uhr","Yoga Studio Om · Mo–Fr 19 Uhr","a","Por la mañana."),
  ("Sie suchen Pflanzen für Ihren Balkon.","Gartencenter Grün · Balkonblumen","Obstladen Grün · Äpfel und Birnen","a","Plantas."),
  ("Sie möchten einen Termin beim Friseur online buchen.","friseur-termin.de · Termine online","friseur-job.de · Stellenangebote","a","Cita.")],
 [("Im Krankenhaus:","«Notaufnahme rechts.»","Die Notaufnahme ist links.",False,"A la derecha."),
  ("Im Bus:","«Hunde brauchen eine Fahrkarte.»","Für Ihren Hund müssen Sie bezahlen.",True,"Billete para el perro."),
  ("Im Laden:","«Wir sind gleich zurück – 15 Minuten.»","Der Laden ist heute geschlossen.",False,"Solo 15 minutos."),
  ("Am Bahnsteig:","«Bitte hinter der weißen Linie warten.»","Sie sollen hinter der Linie warten.",True,"Detrás de la línea."),
  ("Im Hotel:","«Frühstück: Mo–Sa 7–10 Uhr, Sonntag 8–11 Uhr.»","Am Sonntag gibt es länger Frühstück.",True,"El domingo hasta las 11; los demás días, hasta las 10.")]),

T(20,"""Hallo Sarah,
ich habe gestern meine Prüfung gemacht. Der schriftliche Teil war leicht, aber der mündliche Teil war schwer. Das Ergebnis bekomme ich in drei Wochen. Jetzt habe ich zwei Wochen Ferien. Ich fahre zu meinen Eltern nach Köln.
Viele Grüße
Tim

Liebe Gäste,
heute Abend gibt es um 20 Uhr ein Konzert im Hotelgarten. Der Eintritt ist für Hotelgäste frei. Getränke können Sie an der Bar kaufen. Bei Regen ist das Konzert im Saal im Erdgeschoss.
Ihr Hotel am Park""",
 [("Tims Prüfung war gestern.",True,"«gestern»."),
  ("Der mündliche Teil war leicht.",False,"El oral fue difícil."),
  ("Tim bekommt das Ergebnis in zwei Wochen.",False,"En tres semanas."),
  ("Das Konzert ist im Hotelgarten.",True,"Si no llueve."),
  ("Hotelgäste müssen für das Konzert bezahlen.",False,"Gratis.")],
 [("Sie möchten Ihre Katze für zwei Wochen abgeben.","Katzenpension · Urlaub für Ihre Katze","Zoohandlung · Katzenfutter","a","Residencia."),
  ("Sie möchten in der Mittagspause schnell etwas essen.","Imbiss Schnell · Suppen und Sandwiches 11–15 Uhr","Restaurant Gourmet · Menü ab 19 Uhr","a","Rápido al mediodía."),
  ("Sie möchten Ihre Fotos drucken lassen.","Fotoservice · Fotos in 1 Stunde","Fotokurs · Fotografieren lernen","a","Imprimir."),
  ("Sie möchten für Ihre Mutter einen Pflegedienst.","Pflegedienst Hand · Hilfe zu Hause","Pflegeschule · Ausbildung","a","Servicio de cuidados."),
  ("Sie möchten Schlittschuh laufen.","Eisstadion · Publikumslauf Sa und So","Eiscafé · Eis und Kuchen","a","Patinar.")],
 [("Im Supermarkt:","«Leergut-Automat rechts hinten.»","Die Flaschen können Sie hinten rechts abgeben.",True,"Máquina de envases."),
  ("Am Eingang vom Club:","«Eintritt ab 18 Jahren.»","Ein Junge mit 16 Jahren darf hinein.",False,"Desde 18."),
  ("In der Kantine:","«Heute vegetarisch: Gemüsesuppe.»","Heute gibt es ein Essen ohne Fleisch.",True,"Vegetariano."),
  ("An der Bushaltestelle:","«Nachtbus N4: Abfahrt 0.30 Uhr.»","In der Nacht fährt ein Bus.",True,"Autobús nocturno."),
  ("Im Hotel:","«Zimmerreinigung nur auf Wunsch.»","Das Zimmer wird jeden Tag automatisch geputzt.",False,"Solo si se pide.")]),
]
