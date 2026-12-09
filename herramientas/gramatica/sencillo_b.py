# Teoría sencilla de B1, B2 y C1 (mismo formato que sencillo_a.py).

SENCILLO = {
"b1_praeteritum": dict(cat="Tiempos del pasado", titulo="Contar el pasado por escrito: Präteritum", teoria=[
    ("k", "En cuentos, noticias y textos escritos el pasado se cuenta con una sola palabra: ich machte, ich ging."),
    ("t", [["Tipo", "ich / er", "wir / sie"], ["regular: -te", "machte", "machten"], ["irregular: cambia la vocal", "ging, kam, sah", "gingen, kamen, sahen"]]),
    ("p", "Con ich y er/sie/es la forma es la misma. Los irregulares hay que aprenderlos: gehen → ging, kommen → kam, sehen → sah, finden → fand, schreiben → schrieb."),
    ("e", "Er öffnete die Tür und sah einen Hund.", "Abrió la puerta y vio un perro."),
]),
"b1_relativas": dict(cat="Construir frases", titulo="El que, la que: oraciones de relativo", teoria=[
    ("k", "Para decir «el hombre que…» se usa der, die, das (como el artículo) y el verbo va al final."),
    ("e", "Der Mann, der dort steht, ist mein Lehrer.", "El hombre que está allí es mi profesor."),
    ("p", "El género lo da la palabra de antes; la forma, su papel dentro de la frase nueva:"),
    ("t", [["Papel", "masc.", "fem.", "neutro", "plural"], ["quien hace", "der", "die", "das", "die"], ["lo que recibe", "den", "die", "das", "die"], ["a quien", "dem", "der", "dem", "denen"]]),
    ("e", "Das ist die Frau, der ich geholfen habe.", "Esa es la mujer a la que ayudé."),
]),
"b1_konjunktiv2": dict(cat="Verbos", titulo="Si yo fuera…, me gustaría…: würde, wäre, hätte", teoria=[
    ("k", "Para deseos, consejos, peticiones educadas y cosas imaginadas se usa würde + verbo al final. Con sein, haben y los modales se usa una forma propia."),
    ("t", [["Verbo", "ich / er"], ["sein", "wäre"], ["haben", "hätte"], ["können", "könnte"], ["müssen", "müsste"], ["otros", "würde + infinitivo"]]),
    ("e", "Wenn ich mehr Zeit hätte, würde ich mehr reisen.", "Si tuviera más tiempo, viajaría más."),
    ("e", "Könnten Sie mir bitte helfen?", "¿Podría ayudarme, por favor?"),
]),
"b1_pasiva": dict(cat="Verbos", titulo="Se hace / fue hecho: la pasiva", teoria=[
    ("k", "Cuando importa lo que se hace y no quién lo hace: werden en la posición 2 + participio al final."),
    ("e", "Das Haus wird renoviert.", "La casa se está reformando."),
    ("t", [["Tiempo", "Ejemplo"], ["presente", "Das Auto wird repariert."], ["pasado escrito", "Das Auto wurde repariert."], ["pasado hablado", "Das Auto ist repariert worden."]]),
    ("p", "Si quieres decir quién lo hizo: von + dativo. Das Bild wurde von Picasso gemalt."),
]),
"b1_adjetivos": dict(cat="Adjetivos y comparar", titulo="Terminaciones del adjetivo (der neue Tisch, ein neuer Tisch)", teoria=[
    ("k", "Si el adjetivo va detrás del verbo no cambia: Der Tisch ist neu. Si va delante del sustantivo, lleva terminación."),
    ("p", "Truco: si el artículo ya deja claro el género (der, das, dem…), el adjetivo termina en -e o -en. Si no lo deja claro (ein, sin artículo), el adjetivo hace ese trabajo: ein neuer Tisch, ein neues Auto."),
    ("t", [["Con der / die / das", "Con ein / eine", "Sin artículo"], ["der neue Tisch", "ein neuer Tisch", "neuer Tisch"], ["die neue Lampe", "eine neue Lampe", "neue Lampe"], ["das neue Auto", "ein neues Auto", "neues Auto"], ["die neuen Bücher", "keine neuen Bücher", "neue Bücher"]]),
    ("p", "Tras dem, den, der (a quién), des y en plural con artículo, casi siempre -en: mit dem neuen Auto."),
]),
"b1_zu": dict(cat="Construir frases", titulo="Para, intentar, tener ganas de: zu y um … zu", teoria=[
    ("k", "Muchos verbos y expresiones van con zu + infinitivo al final: Ich habe keine Lust, heute zu kochen."),
    ("p", "Para expresar finalidad («para»): um … zu si la persona es la misma; damit si es otra."),
    ("e", "Ich lerne Deutsch, um in Berlin zu arbeiten.", "Aprendo alemán para trabajar en Berlín."),
    ("e", "Ich erkläre es langsam, damit du es verstehst.", "Lo explico despacio para que lo entiendas."),
    ("p", "Con verbos que se separan, zu va en medio: anzurufen, aufzustehen."),
]),
"b1_conectores": dict(cat="Construir frases", titulo="Aunque, por eso, cuando, mientras", teoria=[
    ("k", "Hay dos tipos: los que mandan el verbo al final (obwohl, als, während, nachdem) y los que van en la posición 1 con el verbo justo después (trotzdem, deshalb)."),
    ("e", "Obwohl es regnet, gehen wir spazieren.", "Aunque llueve, vamos a pasear."),
    ("e", "Es regnet, trotzdem gehen wir spazieren.", "Llueve; aun así vamos a pasear."),
    ("t", [["Conector", "Significa", "Verbo"], ["obwohl", "aunque", "al final"], ["trotzdem", "aun así", "justo después"], ["deshalb", "por eso", "justo después"], ["als", "cuando (una vez, pasado)", "al final"], ["wenn", "cuando (siempre / futuro)", "al final"], ["während", "mientras", "al final"]]),
]),
"b1_verbos_prep": dict(cat="Preposiciones", titulo="Verbos con su preposición (warten auf, denken an)", teoria=[
    ("k", "Muchos verbos van siempre con una preposición fija, que hay que aprender con el verbo."),
    ("t", [["Verbo", "Significa"], ["warten auf + den", "esperar a"], ["denken an + den", "pensar en"], ["sich freuen auf + den", "tener ganas de"], ["sich interessieren für + den", "interesarse por"], ["Angst haben vor + dem", "tener miedo de"]]),
    ("p", "Para cosas se dice da- + preposición (darauf, daran) y para preguntar wo- + preposición (worauf?, woran?). Para personas: auf ihn, an sie; auf wen?"),
    ("e", "Worauf wartest du? – Auf den Bus. Ich warte schon lange darauf.", "¿Qué esperas? – El autobús. Lo espero desde hace rato."),
]),
"b2_pasiva_avanzada": dict(cat="Verbos", titulo="Pasiva con modales y «está cerrado»", teoria=[
    ("k", "Con un modal: modal + participio + werden al final. Das muss repariert werden (hay que repararlo)."),
    ("p", "Para el resultado (cómo está algo, no lo que se hace) se usa sein: Die Tür ist geschlossen (está cerrada) frente a Die Tür wird geschlossen (alguien la cierra)."),
    ("p", "Otras formas de decir «se puede / se debe»:"),
    ("t", [["Forma", "Ejemplo", "Significa"], ["sich lassen", "Das lässt sich reparieren.", "se puede reparar"], ["sein + zu", "Das ist bis Montag zu erledigen.", "hay que hacerlo"], ["-bar", "Das ist machbar.", "se puede hacer"]]),
]),
"b2_konjunktiv2_pasado": dict(cat="Verbos", titulo="Lo que habría pasado: hätte / wäre + participio", teoria=[
    ("k", "Para cosas que no pasaron: hätte o wäre (como en el Perfekt, haben o sein) + participio."),
    ("e", "Wenn ich das gewusst hätte, wäre ich früher gekommen.", "Si lo hubiera sabido, habría venido antes."),
    ("p", "Con un modal se ponen dos infinitivos al final: Du hättest mich anrufen sollen (deberías haberme llamado)."),
    ("p", "También con als ob (como si): Er tut so, als ob er nichts gehört hätte."),
]),
"b2_konjunktiv1": dict(cat="Verbos", titulo="Lo que dice otro (noticias): er sei, sie habe", teoria=[
    ("k", "En las noticias, para contar lo que otra persona ha dicho sin afirmarlo tú, se usa esta forma. Casi siempre aparece con er/sie/es."),
    ("t", [["Verbo", "er / sie / es"], ["sein", "sei"], ["haben", "habe"], ["können", "könne"], ["kommen", "komme"], ["werden", "werde"]]),
    ("e", "Der Minister sagte, die Lage sei unter Kontrolle.", "El ministro dijo que la situación estaba bajo control."),
    ("p", "Si la forma coincide con la normal (sie haben), se usa la de «si yo fuera»: sie hätten."),
]),
"b2_partizipien": dict(cat="Adjetivos y comparar", titulo="Verbos usados como adjetivo (das schlafende Kind)", teoria=[
    ("k", "Infinitivo + d = algo que está pasando (das schlafende Kind, el niño que duerme). Participio = algo ya hecho (das gekochte Ei, el huevo cocido)."),
    ("p", "Llevan las mismas terminaciones que cualquier adjetivo, y pueden tener palabras delante: die seit Jahren steigenden Preise (los precios que suben desde hace años)."),
    ("e", "Die im letzten Jahr eröffnete Bibliothek ist sehr beliebt.", "La biblioteca que se abrió el año pasado es muy popular."),
]),
"b2_conectores_dobles": dict(cat="Construir frases", titulo="Tanto… como, ni… ni, cuanto más… más", teoria=[
    ("t", [["Pareja", "Significa"], ["sowohl … als auch", "tanto … como"], ["weder … noch", "ni … ni"], ["entweder … oder", "o … o"], ["nicht nur … sondern auch", "no solo … sino también"], ["zwar … aber", "es verdad que … pero"], ["je … desto", "cuanto más … más"]]),
    ("e", "Je mehr ich übe, desto besser spreche ich.", "Cuanto más practico, mejor hablo."),
    ("p", "Con je el verbo va al final; con desto, justo detrás del adjetivo."),
]),
"b2_n_deklination": dict(cat="Artículos y sustantivos", titulo="Palabras que añaden -n (den Kollegen, dem Studenten)", teoria=[
    ("k", "Algunos sustantivos masculinos añaden -n o -en en todos los casos menos cuando son ellos quienes hacen la acción."),
    ("p", "Son sobre todo personas y animales que terminan en -e (der Kollege, der Junge, der Löwe) o en -ent, -ant, -ist (der Student, der Präsident, der Polizist), y también der Herr, der Mensch, der Nachbar."),
    ("e", "Ich frage den Kollegen. Ich helfe dem Studenten.", "Pregunto al compañero. Ayudo al estudiante."),
]),
"b2_genitivo": dict(cat="Los casos", titulo="El genitivo: de quién es (das Auto des Vaters)", teoria=[
    ("k", "Para decir de quién es algo en lenguaje cuidado: des + -s en masculino y neutro, der en femenino y plural."),
    ("e", "das Auto des Vaters, die Tasche der Mutter", "el coche del padre, el bolso de la madre"),
    ("p", "Hablando se usa más von + dativo: das Auto von meinem Vater."),
    ("p", "Algunas preposiciones piden genitivo: wegen (por), trotz (a pesar de), während (durante), statt (en vez de), innerhalb (dentro de)."),
    ("e", "Wegen des Regens bleiben wir zu Hause.", "Por la lluvia nos quedamos en casa."),
]),
"b2_futur": dict(cat="Verbos", titulo="Futuro y suposiciones (wird kommen, wird … haben)", teoria=[
    ("k", "Para el futuro casi siempre basta el presente con una palabra de tiempo: Morgen fahre ich nach Berlin."),
    ("p", "werden + infinitivo sirve para promesas, planes firmes y suposiciones del presente: Er wird krank sein (estará enfermo)."),
    ("p", "werden + participio + haben/sein, para suponer sobre el pasado: Er wird den Zug verpasst haben (habrá perdido el tren)."),
]),
"c1_nominalstil": dict(cat="Estilo formal", titulo="Escribir formal: cambiar verbos por sustantivos", teoria=[
    ("k", "En textos formales, en vez de «porque llovía» se escribe «por la lluvia». El verbo pasa a sustantivo con una preposición."),
    ("t", [["Hablado", "Formal"], ["weil es regnete", "wegen des Regens"], ["obwohl er krank war", "trotz seiner Krankheit"], ["nachdem sie angekommen war", "nach ihrer Ankunft"], ["wenn man das Gerät benutzt", "bei der Benutzung des Geräts"]]),
    ("e", "Nach Abschluss der Bauarbeiten wird die Straße wieder freigegeben.", "Tras terminar las obras, la calle se volverá a abrir."),
]),
"c1_funktionsverbgefuege": dict(cat="Estilo formal", titulo="Expresiones fijas de verbo + sustantivo (eine Entscheidung treffen)", teoria=[
    ("k", "En lenguaje formal se dicen muchas cosas con un sustantivo y un verbo fijo. El significado lo da el sustantivo."),
    ("t", [["Expresión", "Significa"], ["eine Entscheidung treffen", "decidir"], ["zur Verfügung stellen", "poner a disposición"], ["in Frage kommen", "ser una opción"], ["zum Ausdruck bringen", "expresar"], ["Kritik üben an", "criticar"], ["in Kraft treten", "entrar en vigor"], ["in Betracht ziehen", "tener en cuenta"]]),
    ("e", "Das neue Gesetz tritt am 1. Januar in Kraft.", "La nueva ley entra en vigor el 1 de enero."),
]),
"c1_partizipialattribute": dict(cat="Estilo formal", titulo="Leer frases largas delante del sustantivo", teoria=[
    ("k", "En textos escritos, «las medidas que aprobó el gobierno» se escribe todo delante: die von der Regierung beschlossenen Maßnahmen."),
    ("p", "Para entenderlo: lee el artículo y el sustantivo (die … Maßnahmen), luego el verbo justo delante (beschlossenen = aprobadas) y por último lo demás (von der Regierung)."),
    ("e", "Die im Bericht genannten Zahlen müssen noch überprüft werden.", "Las cifras mencionadas en el informe todavía hay que comprobarlas."),
    ("p", "zu + infinitivo + d = que hay que hacer: ein schwer zu lösendes Problem (un problema difícil de resolver)."),
]),
"c1_modales_subjetivos": dict(cat="Verbos", titulo="Debe de, dicen que, él afirma: muss, soll, will", teoria=[
    ("k", "Los modales también dicen cómo de seguro estás o de dónde sale la información."),
    ("t", [["Modal", "Significa", "Ejemplo"], ["muss", "seguro que", "Er muss krank sein."], ["dürfte", "probablemente", "Das dürfte teuer sein."], ["könnte", "puede que", "Sie könnte im Büro sein."], ["soll", "dicen que", "Er soll reich sein."], ["will", "él dice (yo lo dudo)", "Sie will nichts gewusst haben."]]),
    ("p", "Para el pasado: modal + participio + haben o sein. Er muss den Termin vergessen haben."),
]),
"c1_konnektoren": dict(cat="Construir frases", titulo="Conectores avanzados: indem, sofern, zumal…", teoria=[
    ("t", [["Conector", "Significa", "Ejemplo"], ["indem", "haciendo (cómo)", "Man lernt, indem man übt."], ["sofern", "siempre que", "Sofern es nicht regnet, gehen wir."], ["zumal", "sobre todo porque", "…, zumal ich müde bin."], ["wohingegen", "mientras que", "Er spart, wohingegen sie alles ausgibt."], ["ohne dass", "sin que", "Er ging, ohne dass ihn jemand sah."]]),
    ("k", "Todos mandan el verbo al final, como weil."),
]),
"c1_modalpartikeln": dict(cat="Estilo formal", titulo="Palabritas que dan tono: doch, ja, mal, halt", teoria=[
    ("k", "No se traducen palabra por palabra: cambian el tono, como «pues», «ya» o «anda» en español."),
    ("t", [["Palabra", "Para qué", "Ejemplo"], ["ja", "algo que ya sabemos", "Das ist ja bekannt."], ["doch", "insistir o animar", "Komm doch mit!"], ["mal", "pedir con suavidad", "Kannst du mal kommen?"], ["halt / eben", "es lo que hay", "Das ist halt so."], ["wohl", "supongo", "Er ist wohl krank."], ["denn", "pregunta con interés", "Was machst du denn hier?"], ["schon", "tranquilizar", "Das klappt schon."]]),
]),
"c1_passiversatz": dict(cat="Estilo formal", titulo="Otras formas de decir «se puede / hay que»", teoria=[
    ("t", [["Forma", "Ejemplo", "Significa"], ["sein + zu", "Der Antrag ist bis Montag abzugeben.", "hay que entregarla"], ["sich lassen", "Das Problem lässt sich lösen.", "se puede resolver"], ["-bar / -lich", "Das ist nicht machbar.", "no se puede hacer"], ["bekommen + participio", "Er bekam ein Buch geschenkt.", "le regalaron un libro"]]),
    ("k", "Sirven para no repetir siempre werden + participio en textos formales."),
]),
}
