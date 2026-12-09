# Goethe-Zertifikat A1 (Start Deutsch 1) · Lesen · Modellsätze 2–20 propios.
# Formato oficial: Teil 1 dos textos cortos (5 × Richtig/Falsch), Teil 2 anuncios a/b (5),
# Teil 3 carteles y avisos (5 × Richtig/Falsch). 25 minutos.
from base import *

C1="Lesen Sie die zwei Texte und die Aufgaben 1 bis 5. Sind die Aussagen Richtig oder Falsch?"
C2="Lesen Sie die Texte und die Aufgaben 6 bis 10. Wo finden Sie Informationen? Wählen Sie a oder b."
C3="Lesen Sie die Texte und die Aufgaben 11 bis 15. Sind die Aussagen Richtig oder Falsch?"

def A1(n,texto,bsp,t1,t2,t3):
    return modelo("goethe","A1",n,25,[
        teil("Teil 1",C1,[rf(*x) for x in t1],texto=texto,beispiel=rf(*bsp)),
        teil("Teil 2",C2,[ab(p,a,b,c,e,n*7+i) for i,(p,a,b,c,e) in enumerate(t2)]),
        teil("Teil 3",C3,[rf(l+"\n"+a+"\n\n"+p,v,e) for l,a,p,v,e in t3])])

A1_LESEN=[
A1(2,"""Text 1

Hallo Tom,

wie geht es dir? Ich bin jetzt seit zwei Wochen in Wien. Meine Arbeit im Krankenhaus ist interessant, aber ich muss oft am Abend arbeiten. Meine Wohnung ist klein, aber sie liegt sehr zentral. Am Wochenende fahre ich oft mit dem Fahrrad an die Donau. Nächsten Monat kommt meine Schwester. Kommst du auch einmal?

Liebe Grüße
Sabine


Text 2

Liebe Frau Klein,

ich kann am Dienstag leider nicht zum Kurs kommen. Mein Sohn ist krank und ich muss zu Hause bleiben. Am Donnerstag komme ich wieder. Können Sie mir bitte die Hausaufgaben schicken?

Viele Grüße
Ahmed Karimi""",
 ("Sabine wohnt jetzt in Wien.",True),
 [("Sabine arbeitet nur am Vormittag.",False,"«ich muss oft am Abend arbeiten»."),
  ("Sabines Wohnung ist groß.",False,"«Meine Wohnung ist klein»."),
  ("Am Wochenende fährt Sabine Fahrrad.",True,"«Am Wochenende fahre ich oft mit dem Fahrrad an die Donau»."),
  ("Herr Karimi ist krank.",False,"El enfermo es su hijo, no él. Trampa típica: misma palabra, otra persona."),
  ("Herr Karimi möchte die Hausaufgaben bekommen.",True,"«Können Sie mir bitte die Hausaufgaben schicken?»")],
 [("Sie möchten am Samstagabend ins Theater gehen.","www.stadttheater-ulm.de\nSpielplan: Di–So, Beginn 19.30 Uhr. Karten online.","www.kinderbuehne-ulm.de\nTheater für Kinder: Sa und So um 15 Uhr","a","El teatro de la ciudad tiene función martes a domingo a las 19:30. La b es por la tarde y para niños."),
  ("Sie brauchen am Sonntag Medikamente.","www.apotheke-am-markt.de\nMo–Fr 8–18.30 Uhr, Sa 8–13 Uhr","www.notdienst-apotheken.de\nWelche Apotheke hat heute Notdienst? Auch am Wochenende.","b","El domingo solo abren las farmacias de guardia (Notdienst). La a cierra el sábado a las 13 h."),
  ("Sie möchten ein Zimmer für eine Nacht in Köln.","www.koeln-wohnung.de\nWohnungen ab 6 Monaten, möbliert","www.hotel-dom.de\nEinzelzimmer ab 79 € pro Nacht, Frühstück inklusive","b","Una noche = hotel. La a solo alquila pisos a partir de seis meses."),
  ("Sie möchten Ihren Kindern das Schwimmen beibringen lassen.","www.schwimmschule-delfin.de\nKurse für Kinder ab 5 Jahren, samstags","www.aqua-fitness.de\nWassergymnastik für Erwachsene, Mo und Mi","a","Cursos para niños. La b es gimnasia acuática para adultos."),
  ("Sie suchen eine Arbeit als Koch.","www.restaurant-adler.de\nWir suchen: Koch/Köchin, Vollzeit. Bewerbung per E-Mail.","www.kochschule-hamburg.de\nKochkurse für Anfänger, 4 Abende, 120 €","a","El restaurante busca cocinero. La b es una escuela de cocina: allí pagas tú."),
 ],
 [("Am Kino:","„Heute keine Vorstellung um 20 Uhr. Der Film beginnt erst um 21.30 Uhr.“","Der Film beginnt heute später.",True,"A las 21:30 en vez de a las 20:00."),
  ("An der Tür der Post:","„Ab 1. März neue Öffnungszeiten: Mo–Fr 9–17 Uhr. Samstag geschlossen.“","Sie können am Samstag Pakete in der Post abgeben.",False,"Los sábados cierra."),
  ("Im Hotel:","„Frühstück im Restaurant im ersten Stock von 6.30 bis 10 Uhr.“","Das Frühstück gibt es im Erdgeschoss.",False,"En el primer piso, no en la planta baja (Erdgeschoss)."),
  ("Auf dem Parkplatz:","„Parken nur für Kunden. Maximal 2 Stunden.“","Kunden dürfen hier zwei Stunden parken.",True,"«Maximal 2 Stunden» para clientes."),
  ("In der Schule:","„Liebe Eltern, am Freitag ist kein Unterricht. Die Lehrer haben eine Konferenz.“","Die Kinder haben am Freitag frei.",True,"«kein Unterricht» = no hay clase.")]),

A1(3,"""Text 1

Liebe Mama,

ich bin jetzt im Urlaub in Spanien. Das Wetter ist sehr schön, es ist jeden Tag warm. Unser Hotel ist direkt am Meer. Am Morgen gehen wir schwimmen und am Nachmittag machen wir Ausflüge. Gestern waren wir in Barcelona. Die Stadt ist toll, aber sehr voll. Am Freitag fliegen wir zurück. Wir kommen um 22 Uhr in Frankfurt an.

Bis bald
Julia


Text 2

Hallo Herr Braun,

die Heizung in meiner Wohnung funktioniert nicht. Es ist sehr kalt. Können Sie heute noch kommen? Ich bin bis 14 Uhr zu Hause. Danach bin ich bei der Arbeit. Meine Telefonnummer: 0176 3344521.

Danke!
Maria Lopez""",
 ("Julia ist in Spanien.",True),
 [("Das Hotel liegt in Barcelona.",False,"El hotel está junto al mar; a Barcelona fueron de excursión."),
  ("Julia geht am Nachmittag schwimmen.",False,"Se bañan por la mañana; por la tarde hacen excursiones."),
  ("Julia kommt am Freitag nach Hause.",True,"«Am Freitag fliegen wir zurück»."),
  ("In Marias Wohnung ist es warm.",False,"La calefacción no funciona: «Es ist sehr kalt»."),
  ("Maria ist am Nachmittag nicht zu Hause.",True,"Está en casa hasta las 14 h y después trabaja.")],
 [("Sie möchten Deutsch lernen. Sie haben nur am Wochenende Zeit.","www.sprachschule-berlin.de\nDeutschkurse: Montag bis Freitag, 18–21 Uhr","www.deutsch-am-samstag.de\nIntensivkurse jeden Samstag, 9–15 Uhr","b","Solo el fin de semana: cursos los sábados. La a es entre semana."),
  ("Sie suchen eine billige Waschmaschine.","www.elektro-meier.de\nNeue Waschmaschinen ab 499 €","www.flohmarkt-online.de\nGebrauchte Waschmaschine, 2 Jahre alt, 80 €","b","«billig»: la usada cuesta 80 €."),
  ("Sie möchten heute Abend Pizza nach Hause bestellen.","www.pizza-roma.de\nLieferservice täglich 17–23 Uhr","www.cafe-roma.de\nKaffee und Kuchen, täglich 8–18 Uhr","a","Reparto a domicilio por la noche."),
  ("Sie möchten wissen, wie das Wetter morgen in München wird.","www.muenchen.de\nMuseen, Restaurants, Hotels in München","www.wetter-heute.de\nDas Wetter für morgen in Ihrer Stadt","b","Previsión del tiempo para mañana."),
  ("Ihr Auto ist kaputt. Sie brauchen Hilfe.","www.autowerkstatt-kurz.de\nReparaturen für alle Autos. Mo–Sa 7–19 Uhr","www.autohaus-kurz.de\nNeue und gebrauchte Autos kaufen","a","Taller (Werkstatt) = reparación. El Autohaus vende coches."),
 ],
 [("An der Tür der Arztpraxis:","„Die Praxis ist vom 1. bis 15. August geschlossen. Vertretung: Dr. Weiß, Gartenstraße 3.“","Im August können Sie zu Dr. Weiß gehen.",True,"Dr. Weiß es el sustituto (Vertretung)."),
  ("Im Supermarkt:","„Heute alle Getränke 20 % billiger!“","Wasser kostet heute weniger.",True,"Todas las bebidas tienen un 20 % de descuento."),
  ("Am Bahnhof:","„Toiletten im Moment geschlossen. Bitte benutzen Sie die Toiletten im Restaurant gegenüber.“","Die Toiletten im Bahnhof sind offen.",False,"Están cerradas; hay que ir al restaurante de enfrente."),
  ("Im Schwimmbad:","„Kinder unter 8 Jahren nur mit Erwachsenen!“","Ein Kind mit 6 Jahren darf allein schwimmen.",False,"Menores de 8 solo con un adulto."),
  ("An der Bushaltestelle:","„Linie 12 fährt wegen Bauarbeiten bis Freitag nicht. Bitte nehmen Sie die Linie 14.“","Diese Woche können Sie die Linie 14 nehmen.",True,"La 14 sustituye a la 12 hasta el viernes.")]),

A1(4,"""Text 1

Hallo Peter,

danke für deine Einladung! Ich komme gern am Samstag zu deiner Party. Aber ich kann erst um 21 Uhr da sein, denn ich arbeite bis 20 Uhr. Soll ich etwas mitbringen? Ich kann einen Kuchen backen. Meine Freundin Lisa möchte auch gern kommen. Ist das okay?

Bis Samstag!
Marco


Text 2

Liebe Nachbarn,

am Sonntag feiern wir den Geburtstag von unserer Tochter. Es kommen zwanzig Kinder. Es wird vielleicht ein bisschen laut. Die Party ist von 14 bis 18 Uhr im Garten. Bitte entschuldigen Sie!

Familie Schulz, 2. Stock""",
 ("Marco geht zu Peters Party.",True),
 [("Marco arbeitet am Samstag.",True,"«ich arbeite bis 20 Uhr»."),
  ("Marco kommt um 20 Uhr.",False,"Llega a las 21 h; a las 20 h termina de trabajar."),
  ("Marco möchte einen Kuchen mitbringen.",True,"«Ich kann einen Kuchen backen»."),
  ("Die Party von Familie Schulz ist am Samstag.",False,"Es el domingo."),
  ("Die Kinder feiern im Garten.",True,"«im Garten»."),
 ],
 [("Sie möchten am Montag Ihre Haare schneiden lassen.","Friseur Schön\nDi–Sa 9–18 Uhr, ohne Termin","Salon Haarmonie\nMo–Fr 8–20 Uhr, bitte Termin vereinbaren","b","El lunes solo abre Haarmonie; Friseur Schön abre de martes a sábado."),
  ("Sie möchten ein Fahrrad für einen Tag mieten.","www.radverleih-bonn.de\nFahrräder pro Tag 12 €, pro Woche 50 €","www.fahrrad-shop.de\nFahrräder kaufen – große Auswahl","a","Alquilar (mieten) = Verleih."),
  ("Sie möchten eine Wohnung in der Stadt kaufen.","www.immo-stadt.de\nWohnungen kaufen in der Innenstadt","www.studenten-wg.de\nZimmer in WGs mieten","a","Comprar piso en el centro."),
  ("Sie suchen einen Arzt für Ihre Zähne.","Dr. Lang, Augenarzt\nTermine: Tel. 31 22 40","Dr. Bauer, Zahnarzt\nTermine: Tel. 31 55 10","b","Zahnarzt = dentista. Augenarzt = oculista."),
  ("Sie möchten mit dem Schiff nach Helgoland fahren.","www.helgoland-faehre.de\nTäglich ab Cuxhaven, Abfahrt 10.30 Uhr","www.helgoland-hotels.de\nÜbernachten auf Helgoland","a","El ferry (Fähre) sale todos los días a las 10:30."),
 ],
 [("Am Eingang vom Museum:","„Fotografieren verboten!“","Im Museum dürfen Sie Fotos machen.",False,"«verboten» = prohibido."),
  ("In der Bibliothek:","„Bücher bitte bis 18 Uhr zurückgeben. Danach in den Kasten an der Tür.“","Sie können Bücher auch nach 18 Uhr zurückgeben.",True,"Después de las 18 h, en el buzón de la puerta."),
  ("An der Tür vom Restaurant:","„Wir suchen eine Kellnerin / einen Kellner. Bitte fragen Sie an der Bar.“","Das Restaurant sucht einen Koch.",False,"Busca camarero/a (Kellner), no cocinero."),
  ("Im Zug:","„Nächster Halt: Mannheim Hauptbahnhof. Ausstieg in Fahrtrichtung rechts.“","Der Zug hält gleich in Mannheim.",True,"«Nächster Halt: Mannheim»."),
  ("Am Kaufhaus:","„Sonntag, 12. Mai: verkaufsoffen von 13 bis 18 Uhr.“","Das Kaufhaus ist am 12. Mai den ganzen Tag geöffnet.",False,"Solo de 13 a 18 h, no todo el día.")]),

A1(5,"""Text 1

Lieber Herr Wagner,

vielen Dank für Ihre E-Mail. Sie möchten einen Termin für ein Gespräch. Ich habe am Mittwoch um 10 Uhr oder am Donnerstag um 15 Uhr Zeit. Mein Büro ist im dritten Stock, Zimmer 312. Bitte bringen Sie Ihren Pass mit.

Mit freundlichen Grüßen
Anna Becker


Text 2

Hi Lena,

ich bin heute nicht in der Uni. Ich habe Kopfschmerzen und bleibe im Bett. Kannst du mir dein Heft geben? Ich möchte morgen alles lesen. Ich wohne jetzt nicht mehr in der Bergstraße, meine neue Adresse ist Lindenweg 7.

Danke!
Kai""",
 ("Herr Wagner möchte einen Termin.",True),
 [("Frau Becker hat am Mittwoch am Nachmittag Zeit.",False,"El miércoles a las 10 (mañana); por la tarde es el jueves."),
  ("Das Büro von Frau Becker ist im dritten Stock.",True,"«im dritten Stock, Zimmer 312»."),
  ("Herr Wagner soll ein Foto mitbringen.",False,"Tiene que llevar el pasaporte."),
  ("Kai ist heute krank.",True,"Le duele la cabeza y se queda en la cama."),
  ("Kai wohnt in der Bergstraße.",False,"Ya no: su nueva dirección es Lindenweg 7."),
 ],
 [("Sie möchten am Abend tanzen gehen.","Club Nachtwerk\nDo–Sa ab 22 Uhr, Musik aus den 80ern","Tanzschule Walzer\nKurse für Kinder, Mo–Fr 15–17 Uhr","a","Salir a bailar por la noche. La b son clases para niños por la tarde."),
  ("Sie möchten Ihren Hund für eine Woche abgeben, weil Sie in Urlaub fahren.","www.tierhotel-pfote.de\nWir passen auf Ihren Hund auf – auch für mehrere Tage.","www.tierarzt-mayer.de\nTierarzt: Sprechstunde Mo–Fr 9–12 Uhr","a","Residencia canina (Tierhotel)."),
  ("Sie suchen ein Geschenk für ein Baby.","www.spielzeug-welt.de\nSpielzeug für Kinder ab 6 Jahren","www.babyland.de\nKleidung und Spielzeug für Babys","b","Para bebés. La a es desde los 6 años."),
  ("Sie möchten am Sonntag frühstücken gehen.","Café Sonne\nSonntags Frühstück 9–14 Uhr","Bäckerei Krone\nMo–Sa 6–18 Uhr, Brot und Brötchen","a","El café sirve desayunos los domingos; la panadería cierra el domingo."),
  ("Sie möchten Englisch lernen, aber Sie wohnen auf dem Land und haben kein Auto.","Sprachschule City\nEnglischkurse im Zentrum, Hauptstraße 5","www.englisch-online.de\nLernen Sie Englisch zu Hause am Computer","b","Sin coche y en el campo: curso online."),
 ],
 [("Am Hotel:","„Rezeption von 22 bis 6 Uhr nicht besetzt. Bitte klingeln.“","In der Nacht ist niemand an der Rezeption.",True,"«nicht besetzt» = no hay nadie."),
  ("Im Kaufhaus:","„Kasse 3 geschlossen. Bitte zahlen Sie an Kasse 4 oder 5.“","Sie können an Kasse 3 bezahlen.",False,"La caja 3 está cerrada."),
  ("An der Tür:","„Bin gleich zurück! – 10 Minuten. Frau Ott“","Frau Ott kommt in zehn Minuten wieder.",True,"«gleich zurück – 10 Minuten»."),
  ("Im Park:","„Hunde bitte an die Leine!“","Hunde dürfen hier frei laufen.",False,"Tienen que ir atados (an die Leine)."),
  ("Am Kiosk:","„Wir verkaufen auch Briefmarken.“","Am Kiosk können Sie Briefmarken kaufen.",True,"Venden también sellos.")]),

A1(6,"""Text 1

Liebe Paula,

ich habe eine neue Arbeit! Ich arbeite jetzt in einem Büro in der Stadt. Ich fahre jeden Tag mit der U-Bahn, das dauert zwanzig Minuten. Meine Kollegen sind sehr nett. Mittags essen wir zusammen in der Kantine. Am Freitag habe ich schon um 13 Uhr frei. Möchtest du am Freitagnachmittag mit mir einkaufen gehen?

Viele Grüße
Svenja


Text 2

Hallo Jan,

Oma hat angerufen. Sie kommt morgen nicht mit dem Zug, sondern mit dem Bus. Der Bus kommt um 16.15 Uhr am Busbahnhof an. Kannst du sie bitte abholen? Ich habe keine Zeit, ich muss bis 17 Uhr arbeiten.

Papa""",
 ("Svenja hat eine neue Arbeit.",True),
 [("Svenja fährt mit dem Auto zur Arbeit.",False,"Va en metro (U-Bahn)."),
  ("Svenja isst mittags mit den Kollegen.",True,"«Mittags essen wir zusammen in der Kantine»."),
  ("Svenja arbeitet am Freitag bis zum Abend.",False,"El viernes sale a las 13 h."),
  ("Oma kommt mit dem Zug.",False,"«nicht mit dem Zug, sondern mit dem Bus»."),
  ("Jan soll Oma vom Busbahnhof abholen.",True,"«Kannst du sie bitte abholen?»"),
 ],
 [("Sie möchten Ihre Wohnung streichen und suchen Farbe.","Baumarkt Hammer\nFarben, Werkzeug, Holz – Mo–Sa 8–20 Uhr","Möbelhaus Wohnwelt\nSofas, Tische, Betten","a","Pintura en la tienda de bricolaje (Baumarkt)."),
  ("Sie möchten in Ihrer Freizeit Fußball spielen.","FC Blau-Weiß\nWir suchen Spieler für unsere Freizeitmannschaft. Training Di 19 Uhr.","Sportbar Anstoß\nAlle Fußballspiele live im Fernsehen","a","Jugar, no verlo en la tele."),
  ("Sie suchen einen Babysitter für Freitagabend.","Kita Sonnenschein\nBetreuung für Kinder von 1 bis 6 Jahren, Mo–Fr 7–16 Uhr","Studentin Lea, 22\nIch passe abends und am Wochenende auf Ihre Kinder auf.","b","Viernes por la noche. La guardería cierra a las 16 h."),
  ("Sie wollen am Wochenende nach Paris fliegen.","www.billigflug.de\nFlüge in ganz Europa ab 29 €","www.paris-bus.de\nMit dem Bus nach Paris, ab 39 €","a","Volar = vuelo. La b es en autobús."),
  ("Sie möchten Brot kaufen. Es ist Sonntag, 9 Uhr.","Bäckerei Fuchs\nMo–Sa 6–18 Uhr","Bäckerei am Bahnhof\nTäglich 6–20 Uhr","b","Abre todos los días (täglich), también el domingo."),
 ],
 [("Im Treppenhaus:","„Am Montag kommt der Techniker. Bitte lassen Sie die Kellertür offen.“","Die Kellertür soll am Montag zu sein.",False,"Tiene que estar abierta (offen)."),
  ("Im Café:","„Heute: Kuchen des Tages – nur 2,50 €“","Der Kuchen kostet heute 2,50 €.",True,"Tarta del día a 2,50 €."),
  ("An der Tankstelle:","„Waschanlage defekt“","Sie können Ihr Auto hier heute waschen.",False,"El túnel de lavado está averiado (defekt)."),
  ("In der Sprachschule:","„Anmeldung für die neuen Kurse im Büro, Zimmer 2, Mo–Do 9–12 Uhr.“","Sie können sich am Freitag für einen Kurs anmelden.",False,"Solo de lunes a jueves."),
  ("Am Bahnhof:","„Der ICE nach Berlin hat heute circa 15 Minuten Verspätung.“","Der Zug nach Berlin kommt später.",True,"Verspätung = retraso.")]),

A1(7,"""Text 1

Hallo zusammen,

ich verkaufe meinen Tisch und vier Stühle. Der Tisch ist aus Holz und zwei Jahre alt. Er ist 1,60 Meter lang. Preis: 150 Euro. Ich ziehe am Ende vom Monat nach München und meine neue Küche ist sehr klein. Sie können die Möbel am Samstag ansehen. Bitte rufen Sie am Abend an: 0151 2299 334.

Karin


Text 2

Lieber Ben,

ich bin heute bis 19 Uhr im Büro. Das Essen ist im Kühlschrank. Du musst es nur warm machen. Bitte mach auch deine Hausaufgaben! Um 18 Uhr hast du Fußballtraining. Deine Sporttasche steht im Flur.

Mama""",
 ("Karin verkauft Möbel.",True),
 [("Der Tisch ist neu.",False,"Tiene dos años."),
  ("Karin zieht in eine andere Stadt.",True,"Se muda a Múnich."),
  ("Sie können Karin am Vormittag anrufen.",False,"«Bitte rufen Sie am Abend an»."),
  ("Ben muss das Essen kochen.",False,"Solo calentarlo: «nur warm machen»."),
  ("Ben hat am Abend Training.",True,"Entreno a las 18 h."),
 ],
 [("Sie suchen eine Arbeit für den Sommer.","Eisdiele Venezia\nAushilfe für Juni bis August gesucht","Firma Kraft GmbH\nBuchhalter/in, unbefristet, ab sofort","a","Trabajo de verano: junio a agosto. La b es indefinido."),
  ("Sie möchten am Samstag auf einen Markt gehen und Obst kaufen.","Wochenmarkt am Rathaus\nObst, Gemüse, Käse – Mi und Sa 7–13 Uhr","Supermarkt Frisch\nMo–Fr 8–20 Uhr","a","Mercado también el sábado; el súper cierra el fin de semana."),
  ("Ihr Computer ist kaputt.","PC-Doktor\nWir reparieren Computer und Laptops","Computerschule Klick\nKurse für Anfänger","a","Reparación. La b son cursos."),
  ("Sie möchten am Abend mit Freunden essen. Sie essen kein Fleisch.","Restaurant Grün\nVegetarische Küche, täglich 12–22 Uhr","Steakhaus Texas\nSteaks und Burger, ab 17 Uhr","a","Vegetariano."),
  ("Sie möchten eine Stadtführung in Dresden machen.","www.dresden-touren.de\nStadtführungen täglich 11 Uhr, Treffpunkt: Frauenkirche","www.dresden-hotels.de\nHotels in Dresden günstig buchen","a","Visita guiada (Stadtführung)."),
 ],
 [("An der Tür der Wohnung:","„Bitte keine Werbung einwerfen!“","Hier soll man keine Werbung in den Briefkasten werfen.",True,"«keine Werbung» = sin publicidad."),
  ("Im Krankenhaus:","„Besuchszeiten: täglich 14–19 Uhr.“","Sie können am Vormittag Patienten besuchen.",False,"Solo de 14 a 19 h."),
  ("Im Fitnessstudio:","„Neu: Yoga am Dienstag um 19 Uhr, Raum 2.“","Es gibt jetzt einen Yoga-Kurs.",True,"«Neu: Yoga»."),
  ("An der Bushaltestelle:","„Fahrkartenautomat kaputt. Tickets beim Fahrer.“","Sie können keine Fahrkarte kaufen.",False,"Sí puede: al conductor."),
  ("Im Kaufhaus:","„Damenmode 1. Stock · Herrenmode 2. Stock · Kinder 3. Stock“","Hosen für Männer finden Sie im ersten Stock.",False,"Moda de hombre en el 2.º piso.")]),
]

A1_LESEN+=[
A1(8,"""Text 1

Liebe Frau Hoffmann,

mein Name ist Elif Yilmaz. Ich komme aus der Türkei und wohne seit einem Monat in Stuttgart. Ich möchte im Chor von der Volkshochschule singen. Ich singe gern, aber ich kann keine Noten lesen. Ist das ein Problem? Ich habe am Montag und am Mittwoch Zeit.

Mit freundlichen Grüßen
Elif Yilmaz


Text 2

Hallo Thomas,

ich habe zwei Karten für das Konzert am Freitag. Meine Frau ist krank und kann nicht mitkommen. Möchtest du mitkommen? Das Konzert beginnt um 20 Uhr. Wir können uns um 19.30 Uhr vor der Stadthalle treffen. Die Karte ist ein Geschenk!

Gruß
Michael""",
 ("Elif wohnt in Stuttgart.",True),
 [("Elif wohnt schon lange in Deutschland.",False,"Solo hace un mes."),
  ("Elif kann Noten lesen.",False,"«ich kann keine Noten lesen»."),
  ("Elif hat am Montag Zeit.",True,"Lunes y miércoles."),
  ("Michael geht mit seiner Frau ins Konzert.",False,"Su mujer está enferma; invita a Thomas."),
  ("Thomas muss für die Karte nichts bezahlen.",True,"«Die Karte ist ein Geschenk»."),
 ],
 [("Sie möchten Ihre Kleidung reinigen lassen.","Textilreinigung Blitz\nHemden, Anzüge, Mäntel – fertig in 24 Stunden","Modehaus Klein\nNeue Herbstmode eingetroffen","a","Tintorería (Reinigung)."),
  ("Sie suchen einen Parkplatz in der Innenstadt.","Parkhaus Zentrum\n24 Stunden geöffnet, 2 € pro Stunde","Autovermietung Mobil\nAutos mieten ab 35 € pro Tag","a","Aparcamiento (Parkhaus)."),
  ("Sie möchten Zeitungen aus Ihrem Heimatland lesen.","Stadtbibliothek\nZeitungen in 20 Sprachen, Lesesaal 1. Stock","Buchhandlung Seite 1\nKinderbücher und Romane","a","Prensa en 20 idiomas."),
  ("Sie möchten nach dem Kurs einen Kaffee trinken. Es ist 21 Uhr.","Café Morgen\nTäglich 7–17 Uhr","Bistro Mond\nTäglich 16–1 Uhr","b","A las 21 h solo está abierto el bistró."),
  ("Sie haben eine Katze. Sie ist krank.","Tierpension Miau\nWir nehmen Ihre Katze im Urlaub","Tierarztpraxis Dr. Roth\nHunde, Katzen, Vögel – Mo–Fr 8–18 Uhr","b","Gato enfermo = veterinario."),
 ],
 [("Im Fahrstuhl:","„Maximal 6 Personen.“","Im Fahrstuhl dürfen acht Personen fahren.",False,"Máximo seis."),
  ("Am Gleis:","„Bitte nicht rauchen.“","Am Gleis darf man nicht rauchen.",True,"Prohibido fumar."),
  ("An der Tür vom Büro:","„Heute Sprechstunde nur bis 12 Uhr.“","Sie können heute um 14 Uhr ins Büro kommen.",False,"Solo hasta las 12 h."),
  ("Am Schwarzen Brett in der Uni:","„Suche Zimmer in WG, ab 1. Oktober. Tel. 0172 4433221.“","Jemand vermietet ein Zimmer.",False,"Alguien busca habitación, no la alquila."),
  ("Im Supermarkt:","„Pfandflaschen hier zurückgeben →“","Hier können Sie Flaschen zurückbringen.",True,"Devolución de botellas con depósito.")]),

A1(9,"""Text 1

Hallo Sara,

ich habe am Sonntag Geburtstag und mache ein Picknick im Stadtpark. Ich lade dich und deinen Bruder ein. Wir treffen uns um 12 Uhr am See. Bitte bring etwas zu trinken mit. Ich mache Salat und Brot. Wenn es regnet, feiern wir in meiner Wohnung.

Bis Sonntag!
Nina


Text 2

Sehr geehrte Damen und Herren,

ich habe im Internet eine Jacke bestellt. Die Jacke ist zu klein. Ich brauche Größe 40, nicht 38. Kann ich die Jacke zurückschicken? Bitte schicken Sie mir dann eine neue Jacke in Größe 40.

Mit freundlichen Grüßen
Petra Schmid""",
 ("Nina hat am Sonntag Geburtstag.",True),
 [("Das Picknick ist am Abend.",False,"A las 12 h."),
  ("Sara soll Getränke mitbringen.",True,"«bring etwas zu trinken mit»."),
  ("Bei Regen gibt es kein Fest.",False,"Lo celebran en su piso."),
  ("Petra hat eine Jacke im Geschäft gekauft.",False,"La pidió por internet."),
  ("Petra möchte eine größere Jacke.",True,"Necesita la 40, no la 38."),
 ],
 [("Sie möchten im Sommer in einem See schwimmen.","Freibad Sonnenwiese\nSchwimmbecken, Rutsche, Mai–September","Badesee Weiher\nBaden im See, Kiosk, Liegewiese","b","Bañarse en un lago (See)."),
  ("Sie möchten Ihre Eltern in Polen anrufen. Es soll billig sein.","Telefonladen Global\nGünstig ins Ausland telefonieren – Polen 1 Cent/Minute","Handyshop Smart\nNeue Smartphones ab 199 €","a","Llamadas baratas al extranjero."),
  ("Sie brauchen ein Passfoto.","Fotostudio Linse\nPassbilder sofort, 12 €","Kamera-Shop\nKameras und Zubehör","a","Fotos de pasaporte."),
  ("Sie wollen mit Ihrer Familie am Wochenende Tiere ansehen.","Zoo Leipzig\nTäglich 9–18 Uhr, Kinder bis 6 Jahre frei","Zoohandlung Bello\nFutter für Hund und Katze","a","Ver animales: zoo. La b es una tienda de piensos."),
  ("Sie möchten Möbel in Ihre neue Wohnung bringen lassen.","Umzugsfirma Stark\nWir transportieren Ihre Möbel – auch am Samstag","Möbel Outlet\nGünstige Sofas und Schränke","a","Transporte (Umzug)."),
 ],
 [("An der Tür der Apotheke:","„Heute Notdienst: Rosen-Apotheke, Marktplatz 4.“","Die Rosen-Apotheke ist heute geöffnet.",True,"Tiene la guardia hoy."),
  ("Im Restaurant:","„Bitte warten. Wir bringen Sie zu Ihrem Tisch.“","Sie können sich gleich an einen Tisch setzen.",False,"Hay que esperar a que te lleven."),
  ("Im Hausflur:","„Wasser am Dienstag von 8 bis 12 Uhr abgestellt.“","Am Dienstagvormittag gibt es kein Wasser.",True,"Cortado de 8 a 12."),
  ("Am Eingang:","„Eingang um die Ecke →“","Der Eingang ist hier.",False,"Está a la vuelta de la esquina."),
  ("An der Kasse im Kino:","„Studenten 6 € – bitte Ausweis zeigen.“","Studenten zahlen weniger.",True,"Precio reducido con carné.")]),

A1(10,"""Text 1

Liebe Frau Neumann,

ich bin die Mutter von Leon aus der Klasse 2b. Leon hat morgen einen Termin beim Arzt. Er kommt deshalb erst um 10 Uhr in die Schule. Sein Vater bringt ihn. Am Nachmittag holt ihn seine Oma ab.

Viele Grüße
Katrin Becker


Text 2

Hallo Moritz,

wir fahren am Wochenende in die Berge. Wir wollen wandern. Willst du mitkommen? Wir fahren am Samstag um 7 Uhr mit dem Auto und kommen am Sonntagabend zurück. Wir schlafen in einer Hütte. Das kostet 25 Euro pro Nacht. Du brauchst gute Schuhe!

Lukas""",
 ("Leon geht in die Klasse 2b.",True),
 [("Leon kommt morgen später in die Schule.",True,"Llega a las 10 por el médico."),
  ("Die Mutter bringt Leon zur Schule.",False,"Lo lleva su padre."),
  ("Leons Oma holt ihn ab.",True,"«Am Nachmittag holt ihn seine Oma ab»."),
  ("Lukas fährt mit dem Zug in die Berge.",False,"Van en coche."),
  ("Moritz muss für die Hütte bezahlen.",True,"25 € por noche."),
 ],
 [("Sie möchten ein Buch auf Deutsch für Anfänger.","Buchhandlung Lesezeichen\nLeichte Lektüren für Deutschlerner A1–B1","Antiquariat Alt\nAlte Bücher und Landkarten","a","Lecturas fáciles para A1."),
  ("Sie möchten am Freitagabend Bowling spielen.","Bowlingcenter Strike\nMo–Do 16–23 Uhr, Fr–Sa 14–2 Uhr","Sportgeschäft Ball\nBowlingkugeln und Schuhe kaufen","a","Jugar a los bolos el viernes."),
  ("Sie suchen eine Wohnung mit drei Zimmern.","Mietwohnung, 2 Zimmer, 55 m², 620 €","Mietwohnung, 3 Zimmer, Balkon, 80 m², 890 €","b","Tres habitaciones."),
  ("Sie möchten Ihr Fahrrad reparieren lassen.","Fahrradwerkstatt Kette\nReparatur in einem Tag","Fahrradtouren Rhein\nGeführte Touren am Wochenende","a","Taller de bicis."),
  ("Sie brauchen am Abend ein Taxi zum Flughafen.","Taxi-Zentrale\nTag und Nacht: Tel. 22 22 22","Flughafenbus\nAbfahrt alle 30 Minuten, 6–20 Uhr","a","Taxi día y noche. El bus deja de circular a las 20 h y no es taxi."),
 ],
 [("Im Zug:","„Wagen 9: Ruhebereich. Bitte nicht telefonieren.“","In Wagen 9 dürfen Sie telefonieren.",False,"Zona de silencio."),
  ("An der Tür vom Kindergarten:","„Bitte Hausschuhe für die Kinder mitbringen!“","Die Kinder brauchen Hausschuhe.",True,"Zapatillas de casa."),
  ("Im Kaufhaus:","„Toiletten im 2. Stock.“","Die Toiletten sind im Erdgeschoss.",False,"En el 2.º piso."),
  ("Am Theater:","„Die Vorstellung heute ist ausverkauft.“","Es gibt heute keine Karten mehr.",True,"«ausverkauft» = agotado."),
  ("An der Rezeption:","„Check-out bis 11 Uhr.“","Sie müssen das Zimmer bis 11 Uhr verlassen.",True,"Salida hasta las 11.")]),

A1(11,"""Text 1

Hallo Anja,

ich bin endlich in meiner neuen Wohnung! Sie hat zwei Zimmer, eine Küche und ein kleines Bad. Leider gibt es keinen Balkon. Die Wohnung ist im fünften Stock und das Haus hat keinen Aufzug. Das ist nicht so schön. Aber die Miete ist billig und der Supermarkt ist direkt gegenüber.

Liebe Grüße
Clara


Text 2

Liebe Kolleginnen und Kollegen,

am Freitag hat Herr Krüger seinen letzten Arbeitstag. Wir möchten ihm ein Geschenk kaufen. Bitte geben Sie bis Mittwoch 5 Euro bei Frau Lang in Zimmer 108. Am Freitag um 15 Uhr gibt es Kaffee und Kuchen im Konferenzraum.

Gabi Roth""",
 ("Clara hat eine neue Wohnung.",True),
 [("Die Wohnung hat einen Balkon.",False,"«Leider gibt es keinen Balkon»."),
  ("Clara muss die Treppe nehmen.",True,"No hay ascensor (Aufzug)."),
  ("Der Supermarkt ist weit weg.",False,"Está justo enfrente."),
  ("Die Kollegen sollen das Geld bis Freitag geben.",False,"Hasta el miércoles."),
  ("Am Freitag gibt es Kaffee und Kuchen.",True,"A las 15 h en la sala de reuniones."),
 ],
 [("Sie möchten Ihrem Kind ein Musikinstrument kaufen.","Musikhaus Ton\nGitarren, Klaviere, Flöten","Musikschule Ton\nUnterricht für Kinder ab 6","a","Comprar instrumento: tienda."),
  ("Sie möchten Ihr Deutsch mit anderen Leuten sprechen üben.","Sprachcafé International\nJeden Donnerstag 18 Uhr: Deutsch sprechen, Leute kennenlernen","Online-Wörterbuch\nÜber 200 000 Wörter","a","Practicar hablando: el Sprachcafé."),
  ("Sie suchen am Wochenende eine Arbeit.","Bäckerei Korn\nVerkäufer/in für Samstag und Sonntag","Büro Plus\nSekretärin Mo–Fr, 8–16 Uhr","a","Fin de semana."),
  ("Sie möchten ein Zimmer für eine Familie mit zwei Kindern.","Jugendherberge\nFamilienzimmer für 4 Personen, 89 €","Hotel Single\nNur Einzelzimmer","a","Habitación familiar para cuatro."),
  ("Sie wollen Ihren Müll loswerden: alte Elektrogeräte.","Wertstoffhof Nord\nAnnahme von Elektrogeräten, Holz, Metall","Second-Hand-Laden\nKleidung und Bücher","a","Punto limpio para aparatos eléctricos."),
 ],
 [("Im Bus:","„Kinder bis 6 Jahre fahren kostenlos.“","Ein Kind mit 4 Jahren braucht keine Fahrkarte.",True,"Hasta 6 años gratis."),
  ("An der Tür des Arztes:","„Bitte nur mit Termin!“","Sie können ohne Termin zum Arzt gehen.",False,"Solo con cita."),
  ("Im Hotel:","„WLAN kostenlos, Passwort an der Rezeption.“","Im Hotel kostet das Internet Geld.",False,"Gratis."),
  ("Im Supermarkt:","„Wir suchen Aushilfen! Fragen Sie an der Information.“","Der Supermarkt sucht Mitarbeiter.",True,"Busca ayudantes."),
  ("Auf der Straße:","„Baustelle – Gehweg gesperrt. Bitte andere Straßenseite benutzen.“","Sie sollen auf der anderen Seite gehen.",True,"La acera está cortada.")]),

A1(12,"""Text 1

Liebe Grüße aus Berlin!

Ich mache hier einen Deutschkurs. Der Kurs ist jeden Tag von 9 bis 13 Uhr. In meiner Klasse sind zwölf Leute aus acht Ländern. Unser Lehrer heißt Herr Fischer, er ist sehr lustig. Am Nachmittag besuche ich Museen oder gehe spazieren. Am Wochenende fahre ich nach Potsdam.

Bis bald
Dein Hiroshi


Text 2

Hallo Frau Weber,

hier ist Ihre Nachbarin, Frau Kim. Ich bin ab Montag eine Woche im Urlaub. Können Sie meine Blumen gießen? Der Schlüssel liegt in Ihrem Briefkasten. Vielen Dank!

Su-Min Kim""",
 ("Hiroshi macht einen Deutschkurs.",True),
 [("Der Kurs ist am Nachmittag.",False,"De 9 a 13 h."),
  ("Im Kurs sind Leute aus zwölf Ländern.",False,"Doce personas de ocho países."),
  ("Hiroshi fährt am Wochenende nach Potsdam.",True,"«Am Wochenende fahre ich nach Potsdam»."),
  ("Frau Kim ist eine Woche nicht zu Hause.",True,"Una semana de vacaciones."),
  ("Frau Weber soll den Schlüssel bei Frau Kim holen.",False,"La llave ya está en el buzón de Frau Weber."),
 ],
 [("Sie möchten Ihre Wohnung putzen lassen.","Putzfee\nWir reinigen Wohnungen und Büros","Haushaltswaren Meier\nBesen, Eimer und Putzmittel","a","Que la limpien: servicio de limpieza."),
  ("Sie möchten einen Erste-Hilfe-Kurs für den Führerschein machen.","Rotes Kreuz\nErste-Hilfe-Kurs, jeden Samstag 9–17 Uhr","Fahrschule Gas\nFahrstunden ab 55 €","a","Curso de primeros auxilios."),
  ("Sie wollen günstig neue Kleidung für Kinder.","Kindermode Luxus\nMarken für Kinder","Kinderflohmarkt\nSonntag in der Schulturnhalle","b","Barato = mercadillo."),
  ("Sie möchten am Dienstag ein Fußballspiel im Stadion sehen.","www.fc-karten.de\nTickets für alle Heimspiele","www.fussball-tv.de\nFußball live im Internet","a","En el estadio = entradas."),
  ("Sie möchten Brötchen nach Hause bekommen.","Bäckerei Frühauf\nWir bringen Ihnen jeden Morgen frische Brötchen.","Bäckerei Schmidt\nGroße Auswahl, Hauptstraße 8","a","Reparto a domicilio."),
 ],
 [("In der Bibliothek:","„Bitte leise sein!“","In der Bibliothek darf man laut sprechen.",False,"Hay que estar en silencio."),
  ("An der Tankstelle:","„Wir haben 24 Stunden geöffnet.“","Die Tankstelle ist auch in der Nacht offen.",True,"24 horas."),
  ("Im Park:","„Grillen nur auf der Wiese am See erlaubt.“","Sie dürfen überall im Park grillen.",False,"Solo en el prado del lago."),
  ("In der Praxis:","„Neue Patienten bitte Formular ausfüllen.“","Neue Patienten müssen ein Formular ausfüllen.",True,"Rellenar formulario."),
  ("Im Zug:","„Fahrräder nur in Wagen 1.“","Sie können Ihr Fahrrad in jeden Wagen mitnehmen.",False,"Solo en el vagón 1.")]),
]

A1_LESEN+=[
A1(13,"""Text 1

Lieber Opa,

danke für das Geld zu meinem Geburtstag! Ich kaufe mir davon neue Fußballschuhe. Meine alten Schuhe sind zu klein. Am Samstag spielt meine Mannschaft gegen Bremen. Kommst du mit Oma zum Spiel? Es beginnt um 15 Uhr. Mama holt euch um 14 Uhr ab.

Dein Felix


Text 2

Hallo Frau Albers,

ich bin Ihr neuer Nachbar aus der Wohnung 4. Ich heiße Daniel Ruiz. Ich habe heute ein Paket für Sie angenommen. Ich bin heute Abend ab 18 Uhr zu Hause. Sie können es dann gern abholen.

Viele Grüße
Daniel Ruiz""",
 ("Felix hat Geld bekommen.",True),
 [("Felix kauft sich ein neues Fahrrad.",False,"Botas de fútbol."),
  ("Felix' alte Schuhe sind zu groß.",False,"Son pequeñas."),
  ("Das Spiel beginnt um 14 Uhr.",False,"A las 15 h; a las 14 h los recoge mamá."),
  ("Daniel hat ein Paket für Frau Albers.",True,"Lo recogió por ella."),
  ("Frau Albers kann das Paket am Abend holen.",True,"A partir de las 18 h."),
 ],
 [("Sie möchten im Urlaub ein Auto mieten.","Autovermietung Rapid\nAutos ab 29 € pro Tag, auch am Flughafen","Autoschule Rapid\nFührerschein in 6 Wochen","a","Alquiler de coches."),
  ("Sie haben Zahnschmerzen. Es ist Samstag.","Zahnarzt Dr. Hell\nMo–Fr 8–17 Uhr","Zahnärztlicher Notdienst\nWochenende: Tel. 01805 98 67 00","b","Fin de semana: urgencias."),
  ("Sie möchten Ihren Geburtstag in einem Restaurant feiern. Sie sind 30 Personen.","Restaurant Linde\nGroßer Saal für Feiern bis 80 Personen","Imbiss Ecke\nDöner und Pizza zum Mitnehmen","a","Salón para 80."),
  ("Sie wollen in der Stadt einen Kochkurs machen.","Kochstudio Löffel\nKochkurse jeden Mittwoch 18 Uhr","Kochbuch-Shop\nKochbücher aus aller Welt","a","Curso de cocina."),
  ("Sie möchten Ihr altes Sofa verschenken.","www.verschenken-hier.de\nSie geben Dinge kostenlos weiter","www.sofa-neu.de\nSofas günstig kaufen","a","Regalarlo gratis."),
 ],
 [("Am Bahnhof:","„Schließfächer im Untergeschoss.“","Die Schließfächer sind unten.",True,"Taquillas en el sótano."),
  ("An der Tür vom Laden:","„Wir sind umgezogen! Sie finden uns jetzt in der Marktstraße 10.“","Der Laden ist noch hier.",False,"Se ha mudado."),
  ("Im Schwimmbad:","„Bitte vor dem Schwimmen duschen.“","Vor dem Schwimmen soll man duschen.",True,"Ducharse antes."),
  ("Im Büro:","„Kopierer kaputt. Bitte den Kopierer im 2. Stock benutzen.“","Sie können hier kopieren.",False,"La fotocopiadora está rota."),
  ("Am Konzertsaal:","„Einlass ab 19 Uhr. Beginn 20 Uhr.“","Sie können um 19 Uhr in den Saal gehen.",True,"Entrada desde las 19 h.")]),

A1(14,"""Text 1

Hallo Carla,

wie geht's? Ich habe eine Frage: Ich möchte im Juli nach Italien fahren, nach Rom. Du warst doch letztes Jahr dort. Kennst du ein gutes und nicht so teures Hotel? Ich möchte vier Tage bleiben. Ich fliege, das ist schneller als mit dem Zug.

Viele Grüße
Monika


Text 2

Hallo Luca,

ich warte seit 20 Minuten im Café am Marktplatz. Wo bist du? Mein Handy hat nur noch wenig Akku. Ich gehe jetzt schon in die Buchhandlung nebenan. Komm bitte dorthin!

Ella""",
 ("Monika möchte nach Rom fahren.",True),
 [("Carla war schon in Rom.",True,"«Du warst doch letztes Jahr dort»."),
  ("Monika sucht ein teures Hotel.",False,"«nicht so teures»."),
  ("Monika fährt mit dem Zug.",False,"Va en avión."),
  ("Ella wartet im Café.",True,"Lleva 20 minutos esperando en el café."),
  ("Luca soll ins Café kommen.",False,"Debe ir a la librería de al lado."),
 ],
 [("Sie möchten am Sonntag in die Kirche gehen.","Kirchengemeinde St. Paul\nGottesdienst sonntags 10 Uhr","Konzertkirche\nOrgelkonzert Samstag 19 Uhr","a","Misa el domingo."),
  ("Sie suchen einen Platz im Kindergarten für Ihre Tochter (3).","Kita Regenbogen\nKinder 1–6 Jahre, noch Plätze frei","Grundschule Am Park\nAnmeldung für Klasse 1","a","Guardería para 3 años."),
  ("Sie möchten Ihre Haare färben lassen.","Friseur Farbe\nSchneiden, Färben, Föhnen","Drogerie Bunt\nHaarfarben zum Selbermachen","a","Que se lo hagan: peluquería."),
  ("Sie suchen eine Arbeit am Computer zu Hause.","Firma DataNet\nDateneingabe im Homeoffice, 20 Std./Woche","Kurierdienst Flink\nFahrer gesucht","a","Desde casa con ordenador."),
  ("Sie möchten wissen, wann der Zug nach Hamburg fährt.","www.db-fahrplan.de\nVerbindungen und Abfahrtszeiten","www.hamburg-hotels.de\nÜbernachten in Hamburg","a","Horarios."),
 ],
 [("An der Haustür:","„Bitte Tür immer schließen!“","Die Tür soll offen bleiben.",False,"Siempre cerrarla."),
  ("Im Restaurant:","„Nur Barzahlung.“","Sie können mit Karte bezahlen.",False,"Solo efectivo."),
  ("Am Flughafen:","„Flug nach Wien: Ausgang C 14.“","Der Flug nach Wien geht von Ausgang C 14.",True,"Puerta C14."),
  ("An der Tür vom Kiosk:","„Montag Ruhetag.“","Der Kiosk ist am Montag zu.",True,"Ruhetag = día de descanso."),
  ("In der Sprachschule:","„Cafeteria nur bis 14 Uhr geöffnet.“","Sie können um 16 Uhr in der Cafeteria essen.",False,"Cierra a las 14 h.")]),

A1(15,"""Text 1

Sehr geehrte Frau Dr. Bauer,

ich habe am Donnerstag um 9 Uhr einen Termin bei Ihnen. Leider kann ich nicht kommen, denn ich muss arbeiten. Haben Sie am Freitag einen Termin für mich? Am besten am Nachmittag. Sie können mich unter 0157 8822 100 erreichen.

Mit freundlichen Grüßen
Jonas Wolf


Text 2

Liebe Eltern,

am Mittwoch, 3. Juni, macht die Klasse 4a einen Ausflug in den Zoo. Wir fahren um 8.30 Uhr mit dem Bus. Wir sind um 15 Uhr zurück. Bitte geben Sie Ihrem Kind Essen und Trinken mit. Der Eintritt kostet 5 Euro.

Ihre Klassenlehrerin Frau Mertens""",
 ("Herr Wolf hat einen Termin.",True),
 [("Herr Wolf kann am Donnerstag nicht kommen.",True,"Tiene que trabajar."),
  ("Herr Wolf möchte am Freitagvormittag kommen.",False,"Mejor por la tarde."),
  ("Die Klasse fährt mit dem Zug.",False,"En autobús."),
  ("Die Kinder sind am Nachmittag zurück.",True,"A las 15 h."),
  ("Der Eintritt ist kostenlos.",False,"Cuesta 5 €."),
 ],
 [("Sie möchten eine Waschmaschine reparieren lassen.","Hausgeräte-Service Klar\nReparatur von Waschmaschinen und Kühlschränken","Waschsalon Klar\nWaschen und Trocknen, täglich 6–22 Uhr","a","Reparación de lavadoras. La b es una lavandería."),
  ("Sie möchten am Wochenende ein Museum für Kinder besuchen.","Kindermuseum Entdecker\nSa–So 10–18 Uhr, Mitmachen erlaubt!","Kunstmuseum\nMo–Fr 10–17 Uhr","a","Fin de semana y para niños."),
  ("Sie möchten am Abend joggen, aber nicht allein.","Lauftreff Grün\nWir laufen zusammen: Di und Do 18.30 Uhr","Sportschuh-Laden\nLaufschuhe ab 59 €","a","Correr en grupo."),
  ("Sie suchen eine Unterkunft für Ihre Eltern. Sie kommen für zwei Wochen.","Ferienwohnung Seeblick\n2 Personen, ab 7 Nächte, 60 € pro Nacht","WG-Zimmer\nab sofort, unbefristet","a","Dos semanas: apartamento vacacional."),
  ("Ihr Handy ist kaputt. Sie brauchen schnell ein neues.","Handy-Reparatur Fix\nReparatur in 1 Stunde","Elektro-Markt\nSmartphones zum Mitnehmen","b","Quiere uno nuevo, no repararlo."),
 ],
 [("Am Schalter:","„Bitte ziehen Sie eine Nummer.“","Sie müssen eine Nummer nehmen.",True,"Coger número."),
  ("Im Hotel:","„Haustiere nicht erlaubt.“","Sie dürfen Ihren Hund mitbringen.",False,"No se admiten animales."),
  ("Im Kaufhaus:","„Heute Kinderschuhe 30 % billiger.“","Schuhe für Kinder kosten heute weniger.",True,"30 % más baratos."),
  ("An der Straße:","„Anwohner frei.“","Nur Leute, die hier wohnen, dürfen hier fahren.",True,"Solo residentes."),
  ("Im Café:","„Toilette nur für Gäste.“","Jeder darf die Toilette benutzen.",False,"Solo clientes.")]),

A1(16,"""Text 1

Hallo Mehmet,

ich ziehe am Samstag um. Kannst du mir helfen? Ich habe viele Kisten und ein großes Bett. Mein Bruder bringt ein Auto mit. Wir fangen um 9 Uhr an. Am Mittag gibt es Pizza für alle. Meine neue Adresse ist Rosenstraße 22.

Danke!
Jens


Text 2

Hallo Mama,

ich bin heute Abend nicht zum Essen da. Ich gehe nach der Schule mit Tim ins Kino. Der Film ist um 20 Uhr zu Ende. Tims Vater bringt mich dann mit dem Auto nach Hause.

Kuss
Emma""",
 ("Jens zieht am Samstag um.",True),
 [("Jens hat nur wenige Sachen.",False,"Muchas cajas y una cama grande."),
  ("Der Bruder von Jens hat ein Auto.",True,"«Mein Bruder bringt ein Auto mit»."),
  ("Mittags essen alle Pizza.",True,"«Am Mittag gibt es Pizza für alle»."),
  ("Emma isst heute zu Hause.",False,"No va a cenar en casa."),
  ("Emma fährt mit dem Bus nach Hause.",False,"La lleva el padre de Tim en coche."),
 ],
 [("Sie möchten Gitarre spielen lernen.","Musikschule Saite\nGitarrenunterricht für alle","Musikladen Saite\nCDs und Schallplatten","a","Clases."),
  ("Sie suchen am Abend eine Apotheke.","Löwen-Apotheke\nMo–Fr 8–18 Uhr","Apotheke im Hauptbahnhof\nTäglich bis 22 Uhr","b","Abierta hasta las 22 h."),
  ("Sie möchten eine Reise ans Meer buchen.","Reisebüro Sonne\nUrlaub an Nord- und Ostsee","Reisebüro Schnee\nSkiurlaub in den Alpen","a","Mar."),
  ("Sie möchten Ihr Auto waschen.","Autowaschanlage Glanz\nMo–Sa 7–20 Uhr","Autohaus Glanz\nNeuwagen und Service","a","Lavado."),
  ("Sie suchen einen Deutschkurs für Ihre Arbeit im Krankenhaus.","Kurs: Deutsch für Pflegekräfte\nB1–B2, Mo–Do abends","Kurs: Deutsch für Kinder\nNachmittags","a","Alemán para personal sanitario."),
 ],
 [("Im Bus:","„Bitte vorne einsteigen.“","Sie sollen vorne in den Bus einsteigen.",True,"Subir por delante."),
  ("An der Bank:","„Geldautomat außer Betrieb.“","Sie können hier Geld bekommen.",False,"El cajero no funciona."),
  ("Im Hausflur:","„Am Samstag ist Hausfest im Hof! Alle Nachbarn sind eingeladen.“","Das Fest ist nur für Kinder.",False,"Para todos los vecinos."),
  ("In der Schule:","„Sekretariat: Mo–Fr 7.30–13 Uhr.“","Das Sekretariat ist am Vormittag geöffnet.",True,"Mañanas."),
  ("Am Bahnsteig:","„Achtung! Zug fährt ohne Halt durch.“","Der Zug hält hier.",False,"Pasa sin parar.")]),
]

A1_LESEN+=[
A1(17,"""Text 1

Liebe Sophie,

ich bin jetzt Au-pair in einer Familie in Freiburg. Die Familie hat zwei Kinder, Max (4) und Mia (7). Am Morgen bringe ich Mia zur Schule. Am Nachmittag spiele ich mit den Kindern. Am Abend habe ich frei und gehe zweimal pro Woche in einen Deutschkurs. Die Eltern sind sehr freundlich. Nur das Wetter ist nicht so gut, es regnet viel.

Deine Ana


Text 2

Hallo Herr Schulte,

ich bin heute mit dem Zug unterwegs. Der Zug hat eine Stunde Verspätung. Ich bin erst um 11 Uhr im Büro. Können Sie bitte das Meeting auf 11.30 Uhr verschieben?

Viele Grüße
Laura Meier""",
 ("Ana arbeitet als Au-pair.",True),
 [("Die Familie hat drei Kinder.",False,"Dos: Max y Mia."),
  ("Ana bringt Mia am Morgen zur Schule.",True,"«Am Morgen bringe ich Mia zur Schule»."),
  ("Ana geht jeden Abend in einen Deutschkurs.",False,"Dos veces por semana."),
  ("Frau Meier kommt heute später ins Büro.",True,"El tren va con una hora de retraso."),
  ("Das Meeting soll um 11 Uhr sein.",False,"Pide pasarlo a las 11:30."),
 ],
 [("Sie möchten am Abend in einem Chor singen.","Chor Harmonie\nProbe jeden Montag 19.30 Uhr","Oper Stadt\nKarten für La Traviata","a","Cantar en coro."),
  ("Sie suchen Arbeit als Fahrer.","Spedition Weit\nLkw-Fahrer gesucht","Fahrschule Weit\nLkw-Führerschein machen","a","Busca conductor."),
  ("Sie möchten für Ihr Kind Nachhilfe in Mathe.","Lernstudio Plus\nNachhilfe in allen Fächern","Mathe-Olympiade\nWettbewerb für gute Schüler","a","Clases de refuerzo."),
  ("Sie möchten einen Tisch in einem Restaurant reservieren. Sie möchten draußen sitzen.","Restaurant Terrasse\nWir haben 40 Plätze im Garten.","Restaurant Keller\nGemütlich unter der Erde","a","Fuera: jardín."),
  ("Sie wollen ein Konto bei einer Bank eröffnen.","Sparkasse Mitte\nKonto online eröffnen – kostenlos","Geldwechsel Exchange\nEuro, Dollar, Lira","a","Abrir cuenta."),
 ],
 [("Im Supermarkt:","„Brot von gestern – halber Preis.“","Altes Brot ist heute billiger.",True,"Pan de ayer a mitad de precio."),
  ("An der Tür:","„Klingel kaputt. Bitte klopfen.“","Sie sollen klingeln.",False,"Hay que llamar con los nudillos."),
  ("Am Bahnhof:","„Fahrkarten auch am Automaten.“","Sie können Fahrkarten am Automaten kaufen.",True,"También en la máquina."),
  ("Im Park:","„Spielplatz nur für Kinder bis 12 Jahre.“","Ein Kind mit 14 Jahren darf hier spielen.",False,"Hasta 12 años."),
  ("Im Museum:","„Garderobe kostenlos. Taschen bitte abgeben.“","Sie müssen Ihre Tasche abgeben.",True,"Dejar los bolsos.")]),

A1(18,"""Text 1

Hallo Martin,

hast du am Donnerstag Zeit? Ich möchte mit dir Tennis spielen. Ich habe einen Platz von 18 bis 19 Uhr. Ich habe zwei Schläger, du brauchst also keinen. Nach dem Spiel können wir noch etwas trinken gehen. Schreib mir bitte heute noch!

Tobias


Text 2

Liebe Mieterinnen und Mieter,

vom 10. bis 14. März wird das Treppenhaus gestrichen. Bitte stellen Sie in dieser Zeit keine Schuhe und keine Fahrräder in den Flur. Die Arbeiter kommen jeden Tag um 7 Uhr.

Ihre Hausverwaltung""",
 ("Tobias möchte Tennis spielen.",True),
 [("Martin braucht einen Tennisschläger.",False,"Tobias tiene dos."),
  ("Das Spiel ist am Donnerstagabend.",True,"De 18 a 19 h."),
  ("Martin soll morgen antworten.",False,"«Schreib mir bitte heute noch»."),
  ("Im März wird das Treppenhaus gestrichen.",True,"Del 10 al 14 de marzo."),
  ("Die Mieter dürfen ihre Fahrräder in den Flur stellen.",False,"No durante las obras."),
 ],
 [("Sie möchten Spanisch lernen, aber nur online.","Sprachschule Olé\nSpanischkurse im Zentrum","www.spanisch-online.de\nVideo-Unterricht, jederzeit","b","Online."),
  ("Sie möchten im Herbst Äpfel pflücken.","Obsthof Brand\nÄpfel selbst pflücken: September–Oktober","Obstladen Brand\nObst aus aller Welt","a","Coger manzanas uno mismo."),
  ("Ihr Sohn (16) möchte im Sommer arbeiten.","Ferienjob im Freibad\nab 16 Jahren","Praktikum Bank\nab 18 Jahren","a","Desde 16 años."),
  ("Sie möchten am Sonntag frische Blumen kaufen.","Blumen Rosa\nMo–Sa 9–19 Uhr","Blumenkiosk am Friedhof\nTäglich 8–16 Uhr","b","Abre todos los días."),
  ("Sie suchen eine kleine Wohnung für sich allein.","1-Zimmer-Wohnung, 35 m², 480 €","Haus für Familie, 5 Zimmer, Garten","a","Pequeño piso para una persona."),
 ],
 [("Am Eingang vom Kaufhaus:","„Eis essen verboten.“","Sie dürfen mit einem Eis ins Kaufhaus gehen.",False,"Prohibido comer helado."),
  ("Im Zug:","„Bistro in Wagen 5.“","In Wagen 5 kann man etwas essen.",True,"Cafetería en el vagón 5."),
  ("An der Arztpraxis:","„Mittwochnachmittag geschlossen.“","Die Praxis ist am Mittwochnachmittag offen.",False,"Cerrada."),
  ("Am Hotel:","„Zimmer frei.“","Das Hotel hat noch Zimmer.",True,"Hay habitaciones libres."),
  ("Im Supermarkt:","„Bitte Tasche hier abgeben.“","Sie sollen Ihre Tasche mitnehmen.",False,"Dejarla aquí.")]),

A1(19,"""Text 1

Lieber Herr Petersen,

ich bin Studentin und suche ein Zimmer. Ich habe Ihre Anzeige im Internet gelesen. Ist das Zimmer noch frei? Ich rauche nicht und habe keine Tiere. Ich kann ab 1. September einziehen. Kann ich das Zimmer am Wochenende ansehen?

Mit freundlichen Grüßen
Olga Ivanova


Text 2

Hallo Kim,

ich habe deine Jacke! Du hast sie gestern bei mir vergessen. Ich bringe sie morgen mit in den Kurs. Oder brauchst du sie heute? Dann komm doch heute Abend vorbei, ich bin ab 19 Uhr zu Hause.

Liebe Grüße
Pia""",
 ("Olga sucht ein Zimmer.",True),
 [("Olga hat die Anzeige in der Zeitung gelesen.",False,"En internet."),
  ("Olga hat eine Katze.",False,"«keine Tiere»."),
  ("Olga möchte das Zimmer am Wochenende sehen.",True,"Pregunta si puede verlo el fin de semana."),
  ("Kim hat die Jacke bei Pia vergessen.",True,"«Du hast sie gestern bei mir vergessen»."),
  ("Pia ist heute Abend nicht zu Hause.",False,"Está en casa desde las 19 h."),
 ],
 [("Sie möchten Ihren Fernseher verkaufen.","www.kleinanzeigen-stadt.de\nKaufen und verkaufen in Ihrer Stadt","www.tv-programm.de\nWas läuft heute im Fernsehen?","a","Anuncios para vender."),
  ("Sie möchten mit Kindern Ski fahren lernen.","Skischule Alpen\nKinderkurse ab 4 Jahren","Skiverleih Alpen\nSki mieten ab 15 € pro Tag","a","Aprender = escuela."),
  ("Sie suchen am Abend einen Friseur.","Friseur Abendrot\nMo–Fr 12–21 Uhr","Friseur Morgenrot\nMo–Fr 7–14 Uhr","a","Abierto hasta las 21 h."),
  ("Sie möchten ein Geschenk für einen Freund, der gern liest.","Buchladen Wort\nRomane, Krimis, Gutscheine","Spielwaren Wort\nPuzzle und Brettspiele","a","Libros."),
  ("Sie wollen Ihre neue Adresse bei der Stadt melden.","Bürgeramt\nAnmeldung, Pass, Ausweis – Termin online","Post\nBriefe und Pakete","a","Empadronamiento: Bürgeramt."),
 ],
 [("Am Kino:","„Kinotag: Montag alle Filme 5 €.“","Am Montag ist das Kino billiger.",True,"Día del espectador."),
  ("Im Hausflur:","„Kinderwagen bitte nicht hier abstellen.“","Sie dürfen den Kinderwagen in den Flur stellen.",False,"No dejarlo aquí."),
  ("An der Tür der Sprachschule:","„Heute kein Kurs – die Lehrerin ist krank.“","Der Kurs ist heute ausgefallen.",True,"No hay clase."),
  ("Am Bahnhof:","„Information im Reisezentrum, Halle 1.“","Die Information ist in Halle 2.",False,"En la nave 1."),
  ("Auf dem Markt:","„Erdbeeren: 500 g – 3 €.“","Ein Kilo Erdbeeren kostet drei Euro.",False,"3 € el medio kilo; el kilo serían 6 €.")]),

A1(20,"""Text 1

Hallo Lisa,

ich bin heute Morgen mit dem Fahrrad gefallen. Mein Arm tut weh und ich war im Krankenhaus. Er ist nicht gebrochen, aber ich darf zwei Wochen keinen Sport machen. Deshalb kann ich am Sonntag nicht mit dir schwimmen gehen. Wir können aber zusammen ins Kino gehen!

Liebe Grüße
Hannah


Text 2

Liebe Gäste,

das Frühstück gibt es am Wochenende von 7 bis 11 Uhr im Garten. Bei Regen frühstücken wir im Restaurant. Möchten Sie ein Lunchpaket für Ihren Ausflug? Bitte sagen Sie es am Abend vorher an der Rezeption.

Ihr Team vom Hotel Seeblick""",
 ("Hannah hatte einen Unfall.",True),
 [("Hannahs Arm ist gebrochen.",False,"«nicht gebrochen»."),
  ("Hannah darf zwei Wochen keinen Sport machen.",True,"Dos semanas sin deporte."),
  ("Hannah möchte am Sonntag schwimmen gehen.",False,"No puede; propone el cine."),
  ("Am Wochenende gibt es Frühstück im Garten.",True,"Si no llueve."),
  ("Für ein Lunchpaket fragt man am Morgen an der Rezeption.",False,"La noche anterior."),
 ],
 [("Sie möchten Fotos von Ihrer Hochzeit machen lassen.","Fotograf Blick\nHochzeiten, Familien, Firmenfeiern","Fotobuch-Online\nFotobücher selbst gestalten","a","Fotógrafo para bodas."),
  ("Sie möchten an einem Abend Tango tanzen lernen.","Tanzschule Paso\nTango-Kurs für Anfänger, Freitag 20 Uhr","Tango-Bar\nMusik und Wein, ab 21 Uhr","a","Curso."),
  ("Sie suchen einen Platz für Ihren Wohnwagen.","Campingplatz Waldsee\nPlätze für Zelte und Wohnwagen","Hotel Waldsee\nZimmer mit Seeblick","a","Camping."),
  ("Sie haben ein Problem mit Ihrem Internet zu Hause.","Hotline Netz-Hilfe\nTechnische Hilfe 24 Stunden","Internetcafé Netz\nComputer pro Stunde 2 €","a","Asistencia técnica."),
  ("Sie suchen einen Sprachkurs für Ihr Kind (10) am Nachmittag.","Englisch für Kids\n8–12 Jahre, Mo und Mi 15 Uhr","Englisch für Erwachsene\nDi und Do 19 Uhr","a","Para niños por la tarde."),
 ],
 [("In der Toilette:","„Bitte kein Papier ins Waschbecken!“","Papier darf ins Waschbecken.",False,"No."),
  ("Im Bus:","„Bitte Plätze für ältere Personen frei machen.“","Ältere Personen sollen sitzen können.",True,"Ceder el asiento."),
  ("An der Tür vom Laden:","„Neu eröffnet! Heute alles 10 % billiger.“","Der Laden ist neu.",True,"Recién abierto."),
  ("Am Parkhaus:","„Besetzt.“","Im Parkhaus gibt es noch freie Plätze.",False,"Completo."),
  ("In der Kantine:","„Mittagessen von 11.30 bis 14 Uhr.“","Um 15 Uhr gibt es noch Mittagessen.",False,"Hasta las 14 h.")]),
]
