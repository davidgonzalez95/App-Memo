# Teoría sencilla de A1 y A2: sin jerga gramatical, con preguntas que cualquiera entiende.
# Sustituye a la "teoria" de temas_a1.py / temas_a2.py (los ejercicios siguen saliendo de allí).
# Bloques: ("p", texto) párrafo · ("k", texto) la idea clave, resaltada · ("t", filas) tabla corta
# (la primera fila es la cabecera) · ("e", alemán, español) ejemplo.

CATEGORIAS = [
    "Artículos y sustantivos", "Los casos", "Verbos", "Tiempos del pasado", "Adjetivos y comparar",
    "Preposiciones", "Construir frases", "Pronombres y negación", "Estilo formal",
]

SENCILLO = {
"a1_articulos": dict(cat="Artículos y sustantivos", titulo="Der, die, das: el artículo", teoria=[
    ("k", "Cada sustantivo alemán es masculino (der), femenino (die) o neutro (das). Aprende siempre la palabra con su artículo: der Tisch, no solo Tisch."),
    ("p", "El género no siempre coincide con el español: la mesa es der Tisch y la chica es das Mädchen. Algunas terminaciones ayudan:"),
    ("t", [["Termina en…", "Artículo", "Ejemplo"], ["-ung, -heit, -keit, -ion", "die", "die Wohnung"], ["-chen, -lein", "das", "das Mädchen"], ["-er (personas)", "der", "der Lehrer"]]),
    ("p", "En plural todos llevan die: die Tische, die Wohnungen, die Mädchen."),
    ("p", "Un / una: ein con der y das, eine con die. En plural no hay: Ich habe Bücher."),
    ("e", "Das ist ein Tisch. Der Tisch ist neu.", "Esto es una mesa. La mesa es nueva."),
]),
"a1_presente": dict(cat="Verbos", titulo="Presente: ich mache, du machst…", teoria=[
    ("k", "Quita -en al verbo y añade la terminación de la persona: mach-en → ich mache, du machst, er macht."),
    ("t", [["Persona", "Terminación", "machen"], ["ich", "-e", "mache"], ["du", "-st", "machst"], ["er / sie / es", "-t", "macht"], ["wir", "-en", "machen"], ["ihr", "-t", "macht"], ["sie / Sie", "-en", "machen"]]),
    ("p", "Sein (ser/estar) y haben (tener) son irregulares y se usan muchísimo:"),
    ("t", [["Persona", "sein", "haben"], ["ich", "bin", "habe"], ["du", "bist", "hast"], ["er / sie / es", "ist", "hat"], ["wir", "sind", "haben"], ["ihr", "seid", "habt"], ["sie / Sie", "sind", "haben"]]),
    ("e", "Ich bin müde und habe Hunger.", "Estoy cansado y tengo hambre."),
]),
"a1_irregulares": dict(cat="Verbos", titulo="Verbos que cambian la vocal (fahren → du fährst)", teoria=[
    ("k", "Algunos verbos cambian la vocal solo con du y con er/sie/es. Con las demás personas son normales."),
    ("t", [["Cambio", "Infinitivo", "du / er"], ["a → ä", "fahren", "fährst / fährt"], ["e → i", "sprechen", "sprichst / spricht"], ["e → ie", "sehen", "siehst / sieht"]]),
    ("p", "Otros muy usados: essen (isst), lesen (liest), nehmen (nimmt), schlafen (schläft), geben (gibt)."),
    ("e", "Ich fahre mit dem Bus, aber er fährt mit dem Auto.", "Yo voy en autobús, pero él va en coche."),
]),
"a1_acusativo": dict(cat="Los casos", titulo="Acusativo: lo que tengo, veo o compro", teoria=[
    ("k", "Cuando algo recibe la acción (¿qué tengo? ¿qué compro? ¿a quién veo?), solo cambia el masculino: der → den, ein → einen."),
    ("t", [["", "Normal", "Lo que recibe la acción"], ["masculino", "der / ein", "den / einen"], ["femenino", "die / eine", "die / eine (igual)"], ["neutro", "das / ein", "das / ein (igual)"], ["plural", "die", "die (igual)"]]),
    ("p", "Pregúntate: ¿quién hace algo? → artículo normal. ¿Qué cosa o a quién? → acusativo."),
    ("e", "Der Mann kauft einen Apfel.", "El hombre compra una manzana. (der Mann hace; einen Apfel es lo comprado)"),
    ("p", "Verbos que casi siempre lo llevan: haben, brauchen, kaufen, sehen, suchen, möchten, es gibt."),
]),
"a1_negacion": dict(cat="Pronombres y negación", titulo="Decir que no: nicht y kein", teoria=[
    ("k", "Kein niega un sustantivo que iría con ein o sin artículo. Nicht niega todo lo demás."),
    ("t", [["Frase", "Negativa"], ["Ich habe ein Auto.", "Ich habe kein Auto."], ["Ich habe Zeit.", "Ich habe keine Zeit."], ["Ich komme.", "Ich komme nicht."], ["Das ist mein Auto.", "Das ist nicht mein Auto."]]),
    ("p", "Kein se declina como ein: kein Hund, keine Katze, kein Kind; con lo que recibe la acción, keinen Hund."),
    ("e", "Ich habe keinen Hunger, ich esse nicht.", "No tengo hambre, no como."),
]),
"a1_orden": dict(cat="Construir frases", titulo="Orden de la frase: el verbo en segundo lugar", teoria=[
    ("k", "En una frase normal el verbo va siempre en la posición 2. Si empiezas por otra cosa (Heute, Am Montag…), el sujeto pasa detrás del verbo."),
    ("e", "Ich lerne heute Deutsch. / Heute lerne ich Deutsch.", "Hoy aprendo alemán (dos órdenes posibles)."),
    ("p", "Preguntas con palabra interrogativa (was, wo, wann, wie, warum…): esa palabra primero y el verbo después."),
    ("e", "Wo wohnst du?", "¿Dónde vives?"),
    ("p", "Preguntas de sí o no: el verbo va primero."),
    ("e", "Wohnst du in Berlin?", "¿Vives en Berlín?"),
]),
"a1_modales": dict(cat="Verbos", titulo="Poder, querer, deber: können, wollen, müssen…", teoria=[
    ("k", "El verbo modal va en la posición 2 y el otro verbo, sin cambiar, al final de la frase."),
    ("e", "Ich kann heute nicht kommen.", "Hoy no puedo venir."),
    ("t", [["Verbo", "Significa", "ich / er"], ["können", "poder, saber hacer", "kann"], ["müssen", "tener que", "muss"], ["wollen", "querer", "will"], ["dürfen", "tener permiso", "darf"], ["sollen", "deber (otro lo dice)", "soll"], ["möchten", "querer (educado)", "möchte"]]),
    ("p", "Con ich y er/sie/es la forma es la misma y sin terminación: ich kann, er kann."),
]),
"a1_separables": dict(cat="Verbos", titulo="Verbos que se separan (anrufen → ich rufe … an)", teoria=[
    ("k", "Muchos verbos llevan delante un trozo (an-, auf-, ein-, mit-, zurück-…). En la frase, ese trozo se va al final."),
    ("e", "anrufen → Ich rufe dich morgen an.", "llamar → Te llamo mañana."),
    ("e", "aufstehen → Er steht um sieben Uhr auf.", "levantarse → Se levanta a las siete."),
    ("p", "Con un modal, el verbo va entero al final: Ich muss morgen früh aufstehen."),
]),
"a1_posesivos": dict(cat="Pronombres y negación", titulo="Mi, tu, su: mein, dein, sein…", teoria=[
    ("k", "Los posesivos llevan las mismas terminaciones que ein / kein."),
    ("t", [["Persona", "Posesivo"], ["ich", "mein"], ["du", "dein"], ["er / es", "sein"], ["sie (ella)", "ihr"], ["wir", "unser"], ["ihr", "euer"], ["sie / Sie", "ihr / Ihr"]]),
    ("p", "Con un sustantivo femenino o en plural se añade -e: meine Mutter, meine Eltern. Con lo que recibe la acción, el masculino lleva -en: Ich suche meinen Schlüssel."),
    ("e", "Das ist mein Bruder und das ist seine Frau.", "Este es mi hermano y esta es su mujer."),
]),
"a2_perfekt": dict(cat="Tiempos del pasado", titulo="Contar el pasado hablando: Perfekt", teoria=[
    ("k", "Para hablar del pasado se usa haben o sein en la posición 2 y el participio (ge…t / ge…en) al final."),
    ("e", "Ich habe gestern Pizza gegessen.", "Ayer comí pizza."),
    ("p", "Casi siempre con haben. Con sein van los verbos de movimiento de un sitio a otro (gehen, fahren, kommen, fliegen) y de cambio (aufwachen, werden), además de sein y bleiben."),
    ("t", [["Tipo", "Participio", "Ejemplo"], ["regular", "ge- … -t", "machen → gemacht"], ["irregular", "ge- … -en", "sehen → gesehen"], ["separable", "trozo + ge + …", "einkaufen → eingekauft"], ["-ieren / be-, ver-, er-", "sin ge-", "studiert, besucht"]]),
    ("e", "Wir sind nach Spanien geflogen.", "Volamos a España."),
]),
"a2_dativo": dict(cat="Los casos", titulo="Dativo: a quién o para quién", teoria=[
    ("k", "El dativo es la persona que recibe algo o a la que le pasa algo: ¿a quién se lo doy? ¿a quién ayudo? Los artículos cambian así:"),
    ("t", [["", "Normal", "A quién"], ["masculino", "der / ein", "dem / einem"], ["femenino", "die / eine", "der / einer"], ["neutro", "das / ein", "dem / einem"], ["plural", "die", "den (+ -n)"]]),
    ("e", "Ich gebe dem Kind einen Apfel.", "Le doy una manzana al niño. (al niño = dem Kind)"),
    ("p", "Verbos que siempre piden dativo: helfen, danken, gefallen, gehören, schmecken, antworten. También tras mit, bei, nach, von, zu, aus, seit."),
    ("e", "Das Buch gehört meiner Schwester.", "El libro es de mi hermana."),
]),
"a2_preposiciones": dict(cat="Preposiciones", titulo="Preposiciones: cuáles cambian el artículo y cómo", teoria=[
    ("k", "Cada preposición obliga a cambiar el artículo de una manera fija. Apréndelas en dos grupos."),
    ("t", [["Grupo", "Preposiciones", "der se vuelve"], ["con dativo", "aus, bei, mit, nach, seit, von, zu", "dem"], ["con acusativo", "durch, für, gegen, ohne, um", "den"]]),
    ("e", "Ich fahre mit dem Bus zur Arbeit.", "Voy al trabajo en autobús."),
    ("e", "Das Geschenk ist für den Vater.", "El regalo es para el padre."),
    ("p", "Contracciones habituales: zu dem = zum, zu der = zur, bei dem = beim, von dem = vom."),
]),
"a2_wechsel": dict(cat="Preposiciones", titulo="¿Dónde está? ¿Adónde va? (in, auf, an…)", teoria=[
    ("k", "in, an, auf, über, unter, vor, hinter, neben y zwischen cambian según la pregunta: ¿dónde? (quieto) → dem; ¿adónde? (movimiento) → den / das / die."),
    ("e", "Das Buch liegt auf dem Tisch.", "El libro está sobre la mesa. (¿dónde?)"),
    ("e", "Ich lege das Buch auf den Tisch.", "Pongo el libro sobre la mesa. (¿adónde?)"),
    ("t", [["Quieto (¿wo?)", "Movimiento (¿wohin?)"], ["liegen, stehen, sitzen, hängen", "legen, stellen, setzen, hängen"], ["im Kino", "ins Kino"]]),
]),
"a2_comparacion": dict(cat="Adjetivos y comparar", titulo="Comparar: más grande, el más grande", teoria=[
    ("k", "Más… que: adjetivo + -er + als. El más…: am + adjetivo + -sten."),
    ("e", "Berlin ist größer als München. Hamburg ist am schönsten.", "Berlín es más grande que Múnich. Hamburgo es el más bonito."),
    ("p", "Muchos adjetivos cortos ponen diéresis: alt → älter, groß → größer, jung → jünger."),
    ("t", [["Adjetivo", "Más…", "El más…"], ["gut", "besser", "am besten"], ["viel", "mehr", "am meisten"], ["gern", "lieber", "am liebsten"]]),
    ("p", "Tan… como: so + adjetivo + wie. Er ist so alt wie ich."),
]),
"a2_subordinadas": dict(cat="Construir frases", titulo="Porque, que, si: el verbo se va al final", teoria=[
    ("k", "Tras weil (porque), dass (que), wenn (si/cuando) y ob (si… o no), el verbo conjugado va al final de su parte de frase."),
    ("e", "Ich bleibe zu Hause, weil ich krank bin.", "Me quedo en casa porque estoy enfermo."),
    ("e", "Ich weiß nicht, ob er kommt.", "No sé si viene."),
    ("p", "Si la frase empieza con esa parte, después va el verbo principal: Weil ich krank bin, bleibe ich zu Hause."),
]),
"a2_reflexivos": dict(cat="Verbos", titulo="Verbos con «se» (sich freuen, sich waschen)", teoria=[
    ("k", "Como en español «me lavo, te lavas», en alemán el verbo lleva mich, dich, sich…"),
    ("t", [["Persona", "Forma"], ["ich", "mich"], ["du", "dich"], ["er / sie / es", "sich"], ["wir", "uns"], ["ihr", "euch"], ["sie / Sie", "sich"]]),
    ("e", "Ich freue mich auf das Wochenende.", "Tengo ganas de que llegue el fin de semana."),
    ("p", "Si ya hay otra cosa que recibe la acción, se usa mir / dir: Ich wasche mir die Hände."),
]),
"a2_praeteritum_basico": dict(cat="Tiempos del pasado", titulo="Pasado de sein, haben y los modales (war, hatte, konnte)", teoria=[
    ("k", "Para estos verbos, al hablar del pasado se usa casi siempre esta forma corta en vez del Perfekt."),
    ("t", [["Verbo", "ich / er", "wir / sie"], ["sein", "war", "waren"], ["haben", "hatte", "hatten"], ["können", "konnte", "konnten"], ["müssen", "musste", "mussten"], ["wollen", "wollte", "wollten"]]),
    ("e", "Gestern war ich müde, ich musste früh schlafen.", "Ayer estaba cansado, tuve que dormir pronto."),
]),
"a2_imperativo": dict(cat="Verbos", titulo="Dar órdenes y pedir cosas", teoria=[
    ("k", "Con du: el verbo sin -st y sin du (Komm!). Con ihr: como en presente, sin ihr (Kommt!). Con Sie: verbo + Sie (Kommen Sie!)."),
    ("t", [["", "du", "ihr", "Sie"], ["kommen", "Komm!", "Kommt!", "Kommen Sie!"], ["sprechen", "Sprich!", "Sprecht!", "Sprechen Sie!"], ["sein", "Sei!", "Seid!", "Seien Sie!"]]),
    ("p", "Para pedir con amabilidad se añade bitte y a menudo mal: Gib mir bitte mal das Salz."),
]),
}
