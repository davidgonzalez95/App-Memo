# Memo: plan de trabajo (Flutter y lanzamiento)

Plan de David para reescribir Memo en Flutter (Android, iPhone y web) y venderla. Cada sesión hace UNA fase: mira en `docs/ESTADO.md` de la rama `flutter` cuál toca (si la rama no existe, toca la fase 0). Haz solo esa fase, con sus instrucciones y su criterio de hecho.

**Alcance: A1, A2 y B1.** David quiere que la gramática, los exámenes y los ejercicios de estos tres niveles estén bien antes que nada. B2 y C1 quedan fuera por ahora: sus datos se quedan en el repo, pero no se revisan, no se regraban y la app Flutter no los muestra.

Orden de las fases: 0, 1, 2, 2b, 3, 4, 5, 6, 7, 8.

## Reglas para todas las fases (también en CLAUDE.md)

- Textos, comentarios y documentos en español. Cambios completos, nada a medias. Si algo no se puede, dilo claro. No inventes datos.
- Diseño: nada que parezca hecho por IA (píldoras, números gigantes, todo en recuadros redondeados, rellenos).
- Mejor sin foto que una foto sin relación con la palabra o sin licencia clara.
- El repo es privado y lleva la llave de firma (`memo.keystore` + `firma.env`). Nunca lo hagas público ni subas APK, AAB o builds al repo.
- No hay emulador: di siempre qué has comprobado y qué no.
- Lee los archivos grandes por trozos (grep primero); `MainActivity.java` es enorme. No vuelvas a explorar todo el repo: `docs/ESPEC.md` y `docs/ESTADO.md` ya lo resumen.
- Trabaja solo en la rama `flutter`. Al terminar: actualiza `docs/ESTADO.md` (qué hiciste, qué falta, qué no se pudo comprobar), commit y push a `flutter`.
- Las fases 9 a 12 (mes 2) solo se hacen si David lo pide expresamente en su mensaje.
- Termina siempre diciendo a David, en pocas líneas: qué hiciste, qué tiene que comprobar él y cuál es la siguiente fase y con qué modelo (Opus en 0, 2b, 3, 4 y 8; Sonnet en el resto).

## Fase 0. Inventario y especificación

Memo es una app Android de tarjetas tipo Anki con exámenes Goethe y telc (A1-C1), escrita en Java 8 sin Gradle. Esta fase NO escribe código de la app: prepara el terreno.

1. Crea la rama `flutter` desde `origin/reorganizar-tarjetas` (versión 4.1, la más nueva) y trabaja solo en ella. Copia este plan a `docs/PLAN.md` de esa rama.
2. Lee CLAUDE.md y recorre `src/com/memo/tarjetas/` por encima.
3. Escribe `docs/ESPEC.md`: cada pantalla y lo que hace (Mazos, Examen, Tarjetas, Progreso, Ajustes, estudio, editor, importar y exportar, logo animado con sonido); el esquema SQLite de Col y dónde guarda la base en el móvil; el planificador (fórmulas y casos con números sacados del código); los formatos de `res/raw` (examenes.json, espanol.txt, traducciones.txt, imagenes.txt, hoeren_*.ogg); las claves de ajustes; qué usa red (Wikipedia, Commons, Openverse, Wiktionary) y ML Kit. Cita archivo y línea en cada punto.
4. Escribe en `docs/ESPEC.md` un apartado "Migración": cómo la app Flutter, con el mismo applicationId `com.memo.tarjetas` y la misma llave, encontrará y abrirá la colección que ya tiene David en el móvil sin perder nada.
5. Crea `docs/ESTADO.md` con una tabla de fases (0, 1, 2, 2b, 3 a 8 y, aparte, 9 a 12) y su estado.

Hecho cuando: ESPEC.md cubre todas las clases Java (lista final de clases y dónde se describe cada una), ESTADO.md existe, commit y push en `flutter`. Termina con un resumen de 5 líneas de lo más arriesgado para la reescritura.

## Fase 1. Voces de los Hören con Azure (muchas voces)

David quiere MUCHAS voces distintas, como en los exámenes reales. Con voces libres de Piper solo quedan 2 válidas para vender (thorsten y kerstin son CC0; pavoque es no comercial; eva_k y karlsson, dudosas), así que Piper queda descartado. Se regraban todos los Hören de A1, A2 y B1 con Azure Speech (voces neuronales), en el nivel de pago Standard S0, que es el que permite uso comercial del audio.

Datos (9-dic-2026): A1-B1 son 1.660 audios y unos 290.000 caracteres. Azure tiene unas 22 voces alemanas: de-DE (Katja, Conrad, Amala, Bernd, Klaus, Tanja, Seraphina, Florian y más), de-AT (Ingrid, Jonas) y de-CH (Leni, Jan). Compruébalo todo en la lista oficial de Microsoft Learn el día que lo hagas.

Antes de empezar, David habrá puesto en el entorno de la sesión las variables AZURE_SPEECH_KEY y AZURE_SPEECH_REGION. Si no están, para y dile cómo crearlas (portal.azure.com > Speech service > nivel Standard S0 > Keys and Endpoint) y que añada a la red del entorno el dominio <región>.tts.speech.microsoft.com. La clave nunca va al repo ni al log.

1. Lista con la API de Azure (voices/list) todas las voces de de-DE, de-AT y de-CH, con sexo y si son neuronales o HD. Apunta en `docs/voces.md` cuáles usas, el precio por millón de caracteres que diga hoy la web de Azure y el coste total estimado. Si pasa de 20 $, para y pregunta.
2. Cambia hoeren.py para que sintetice con Azure (SSML, una petición por frase o por turno) y conserve lo que ya funciona: pausas de 0,5 s entre frases, 1,0 s entre turnos y 0,7 s en monólogos, y fundido de 15 ms al final de cada frase.
3. Reparto de voces: cada hablante de un audio (F1, M2...) recibe una voz distinta de su sexo; dentro de un mismo audio nunca se repite voz; en cada nivel se usan todas las voces de forma pareja (reparto con semilla fija, reproducible). Las voces de Austria y Suiza salen también, sobre todo en B1, como en los exámenes reales. Guarda el reparto en `docs/voces.csv` (audio, nivel, hablante, voz).
4. Regraba los 1.660 audios de A1-B1 a OGG como los actuales. Guarda caché para no pagar dos veces la misma frase si hay que repetir.
5. Calidad: WER medio por nivel con faster-whisper; que no pase del 8 %. Apunta los 10 peores y repítelos con otra voz si fallan.
6. Ningún audio de A1-B1 debe quedar con pavoque, eva_k ni karlsson.

Hecho cuando: los 1.660 audios regrabados, voces.csv demuestra el reparto, coste real apuntado en voces.md, WER por nivel anotado, ESTADO.md al día, commit y push. Dile a David qué 5 audios escuchar primero (con voces distintas, incluida una de Austria y una de Suiza).

## Fase 2. Textos, marcas y política de fotos

Los modelos de examen están en `res/raw/examenes.json`, generado por contenido2.py desde goethe_*.py, telc_*.py, lesen/ y resto/.

1. Marcas: "Modellsatz" es el nombre de los exámenes oficiales de muestra. Cámbialo en todo lo que ve el usuario por "Übungssatz" (o "Modelo de práctica" en español) y regenera examenes.json. En `docs/marcas.md` deja el aviso para la app y la tienda: "Memo no está afiliada al Goethe-Institut ni a telc gGmbH. Goethe-Zertifikat y telc son marcas de sus dueños." Goethe y telc pueden aparecer en la descripción para decir para qué sirve, nunca como si fuera oficial ni en el logo.
2. Textos de Goethe A2 (Lesen y Schreiben, en goethe_a2.py y lesen/l_goethe_a2.py): salen de un plan de estudio de David y pueden venir de un Modellsatz oficial. Compara cada texto con los Modellsätze A2 públicos de goethe.de (Fit in Deutsch 2 y Goethe-Zertifikat A2). Si uno se parece mucho (mismas frases o misma situación con mismos datos), escribe otro original del mismo nivel y formato. Haz lo mismo con una muestra de 5 textos de A1 y de B1. Apunta en `docs/textos.md` cada texto revisado, con qué lo comparaste y qué hiciste.
3. Fotos: hoy se buscan en Commons, Wikipedia y Openverse con un crédito genérico (Imagenes.java). Escribe en `docs/ESPEC.md` la regla para la versión Flutter: solo licencias CC0, dominio público, CC BY y CC BY-SA (nada NC ni ND), y cada foto muestra autor, licencia y enlace, sacados de la API (extmetadata de Commons, campos de Openverse).
4. Contenido personal: lista en `docs/textos.md` lo que es de los mazos de David (imagenes.txt, Correcciones, traducciones.txt y cualquier vocabulario sacado de libros). La versión pública no debe traer contenido copiado de un libro de texto.

Hecho cuando: ningún texto visible dice Modellsatz, examenes.json regenerado, marcas.md y textos.md escritos, ESTADO.md al día, commit y push. Lista para David los textos cambiados y las dudas que solo él pueda resolver.

## Fase 2b. Revisión de calidad A1-B1: gramática, exámenes y ejercicios

David estudia con la app y lo primero es que A1, A2 y B1 estén bien. Trabaja por trozos (un examen y un módulo cada vez) y apunta lo revisado en `docs/calidad.md` para no releer nada si la sesión se corta.

1. Formato: para Goethe A1 (Start Deutsch 1), A2 y B1, y telc A1, A2 y B1, compara cada módulo con la información oficial pública (goethe.de y telc.net: descripción del examen y modelo de muestra): número de Teile, número de ítems, tipo de ejercicio, tiempo, escuchas permitidas y puntos. Cita la página de cada dato. Apunta las diferencias en calidad.md y corrígelas en los generadores (goethe_*.py, telc_*.py, lesen/, resto/); regenera examenes.json con contenido2.py.
2. Contenido de los 20 modelos por módulo de A1-B1: alemán correcto, vocabulario y estructuras del nivel (listas de vocabulario de Goethe del nivel), una sola respuesta correcta, que la trampa explicada sea verdad, que las respuestas no sigan un patrón (siempre b, siempre la más larga) y sin temas repetidos entre modelos. Por cada fallo: modelo, Teil y arreglo.
3. Si cambias el texto de un Hören, regraba solo ese audio con Azure y el reparto de voces de la fase 1, y comprueba su WER.
4. Gramática: revisa herramientas/gramatica/ (temas_a1.py, temas_a2.py, temas_b1.py, sencillo_a.py, sencillo_b.py): que estén todos los temas de A1-B1, sin errores y con ejemplos correctos. Lista lo que falte y añádelo.
5. Ejercicios de tarjetas de A1-B1: revisa los que haya en el repo con los mismos criterios.
6. Sprechen (oral) queda fuera por decisión de David: no lo propongas.

Hecho cuando: calidad.md tiene la tabla oficial de cada módulo con fuentes y la lista de fallos corregidos, examenes.json regenerado, un test valida que cada modelo de A1-B1 tiene los Teile e ítems de la tabla oficial, ESTADO.md al día, commit y push. Lista para David lo que hayas cambiado y lo que no hayas podido resolver.

## Fase 3. Flutter: base, datos, importar y migrar

Lee `docs/ESPEC.md` (sobre todo el esquema de Col y el apartado Migración). Esta fase hace la base y la capa de datos, sin pantallas bonitas.

- Pocas dependencias, solo paquetes de pub.dev mantenidos y con licencia libre; apunta cada uno con su licencia en `docs/dependencias.md`. Añade build/ a .gitignore.

1. Instala Flutter estable en el contenedor y crea el proyecto en `app/` con applicationId `com.memo.tarjetas` (Android) y el mismo id en iOS. La app Java queda donde está.
2. Porta Col a Dart: mismo esquema SQLite (mazos, notas, tarjetas, revlog), para que la base que ya tiene David se abra tal cual. Debe funcionar en Android, iOS y web (en web, la base en el navegador; elige el paquete y explica por qué en dependencias.md).
3. Porta Importa y Proto: importar .apkg y .colpkg de AnkiDroid con multimedia y progreso; y exportar.
4. Migración: al abrir por primera vez en Android, busca la colección de la app Java (ruta en ESPEC.md) y úsala sin copiarla a mano. Si no está, empieza vacía.
5. Tests con flutter test: crea con un script un .apkg pequeño de prueba (3 mazos, 20 notas, revlog, 2 imágenes, 1 audio) y comprueba que importar y exportar no pierde nada; y otro test que abre una base con el esquema exacto de la Java.

Hecho cuando: flutter analyze sin avisos, flutter test en verde, flutter build web compila, ESTADO.md al día, commit y push. Di qué no has podido probar (la migración real solo se ve en el móvil de David, en la fase 7).

## Fase 4. Estudio, planificador y fotos con crédito

- Diseño igual que la app Java. Colores de artículo: der #003366, die #FF1493, das #E0B43A.

1. Porta el planificador tipo Anki (en Col y StudyActivity). Saca de la Java una tabla de al menos 30 casos (estado, facilidad, intervalo, botón y resultado esperado) y pásala a tests de Dart. Los botones deben mostrar los mismos intervalos que la Java.
2. Porta Plantilla, Ficha, Texto, Espanol, Ingles, Gramatica y Correcciones con sus tests.
3. Pantalla de estudio y pantalla "Hecho por hoy" como StudyActivity, con voz (flutter_tts o la del sistema).
4. Fotos: porta Imagenes y Red (pausa ante 429/503) con la regla de ESPEC.md: solo CC0, dominio público, CC BY y CC BY-SA, cada foto con autor, licencia y enlace visibles. En web, si una API no deja leer por CORS, dilo y deja la foto fuera.
5. Pantalla de inicio con la pestaña Mazos (fila "Para hoy", barra fina por submazo, pie "Hoy: X tarjetas en Y min").
6. Con flutter build web y Playwright (Chromium ya instalado), saca capturas a 412x915 de inicio, estudio (anverso, reverso con foto y crédito) y "Hecho por hoy", en claro y en oscuro, y enséñaselas a David en el chat.

Hecho cuando: tests del planificador en verde con los mismos intervalos que la Java, capturas enseñadas, flutter analyze limpio, ESTADO.md al día, commit y push.

## Fase 5. Examen

Porta la pestaña Examen (Examen.java y ExamenActivity.java). Solo se muestran A1, A2 y B1; B2 y C1 no aparecen.

1. Lee `res/raw/examenes.json` desde los assets de Flutter (sin copiarlo a mano: que el build lo tome del mismo sitio), los audios hoeren_*.ogg y los dibujos dib_*.png.
2. Cada modelo es un módulo entero, como en la Java: Teile, Beispiel, tiempo oficial, escuchas limitadas, la pantalla sigue encendida mientras suena el audio, y corrección al final con la trampa explicada.
3. Haz una lista de todos los tipos de ejercicio de examenes.json y comprueba que cada uno se ve y se corrige (test por tipo).
4. Deja preparado el sitio del cobro sin cobrar aún: una función que dice si un modelo está libre. De momento todo libre; la fase 8 lo cambia.
5. Capturas a 412x915 desde el build web de un ejercicio de cada tipo y de una corrección, y enséñaselas a David.

Hecho cuando: todos los tipos se ven y se corrigen, tests en verde, capturas enseñadas, ESTADO.md al día, commit y push.

## Fase 6. Tarjetas, Progreso, Ajustes y logo

- Progreso imita las gráficas de AnkiDroid (calendario en verdes, tarta rellena sin bordes, filtros siempre visibles como desplegables).

1. Pestaña Tarjetas (lista con Ficha, buscador) y Editor.
2. Pestaña Progreso (Estadisticas y Graficos dibujados a mano con CustomPainter): Calendario, Conteo, Pronóstico, Repasos, Intervalos; las avanzadas tras el interruptor de Ajustes. Un test compara los números con una base de prueba.
3. Ajustes (engranaje arriba a la derecha): modo oscuro, tamaño de letra, importar, exportar y el aviso de `docs/marcas.md`.
4. Hoja (hoja inferior) y Deslizador (cambio de pestaña con el dedo).
5. Logo animado de entrada (tres cartas que caen y se abren en abanico, un toque lo salta) con su sonido sincronizado.
6. OCR de ML Kit solo en Android e iOS; en web, el botón no aparece.
7. Capturas a 412x915 de cada pantalla en claro y oscuro, y enséñaselas a David.

Hecho cuando: todas las clases Java de ESPEC.md tienen su equivalente (márcalo en la lista), tests en verde, capturas enseñadas, ESTADO.md al día, commit y push.

## Fase 7. Compilar: web, Android API 36 y AAB

1. Android: targetSdkVersion 36 y compileSdk 36 (Google Play lo exige desde el 31-ago-2026), pantalla de borde a borde bien resuelta, versionCode mayor que 122 y versionName 5.0. Firma con memo.keystore y firma.env del repo (mismo alias que usa build.sh), para que se instale encima de la 4.1 sin desinstalar.
2. Un workflow de GitHub Actions (`.github/workflows/`) que, al pulsar Run workflow, compila APK, AAB y web y los deja como artefactos del run (privados, caducan solos). Nada se sube al repo. El workflow no debe imprimir nunca la llave ni la contraseña en el log.
3. Explica a David, en 5 pasos cortos, cómo bajar el APK desde GitHub en el móvil.
4. Antes de instalar, que David haga "Exportar copia de todo" desde la 4.1 y guarde el archivo. Luego instala la 5.0 encima y comprueba que siguen sus mazos, su progreso y sus fotos.

Hecho cuando: el workflow ha pasado en verde, ESTADO.md al día, commit y push. Escribe a David la lista de cosas que mirar en su Samsung A57 (migración, audio con pantalla apagada, fotos, OCR).

## Fase 8. Pago y ficha de tienda

Precio que decidió David (modelo "punto medio"):
- Gratis: todas las tarjetas y 2 modelos de examen por nivel y por examen (Goethe y telc).
- Un nivel: CHF 19.90 (19,99 €). Los tres (A1-B1): CHF 34.90 (34,99 €). Pago único, sin suscripción.

1. Compras con Google Play Billing (paquete in_app_purchase): productos no consumibles nivel_a1, nivel_a2, nivel_b1 y todo (A1 a B1). Restaurar compras. La función de la fase 5 pasa a mirar las compras.
2. Pantalla de compra sobria: qué incluye cada opción y su precio de la tienda, sin cuentas atrás ni presión.
3. En web y iOS de momento no hay cobro: lo de pago se ve bloqueado con una línea que lo explica.
4. Política de privacidad (ningún dato en servidor; red para fotos; ML Kit en el móvil) en `docs/privacidad.md`, y el texto para el formulario de seguridad de datos de Play.
5. Ficha de tienda en español, alemán e inglés: título provisional "Bestanden: examen de alemán A1-B1" (nombre sin decidir), descripción corta y larga con el aviso de marcas, y lista de capturas que hay que hacer.
6. Recuérdale a David lo que falta en Play Console: cuenta de desarrollador (25 $), verificación de identidad y prueba cerrada con 12 personas durante 14 días antes de publicar.

Hecho cuando: la compra se puede probar con una cuenta de prueba de licencias (explica a David cómo), tests en verde, ESTADO.md al día, commit y push.

## Mes 2 (solo si David lo pide: ILS o sus compañeros la han validado)

### Fase 9. Corrección del Schreiben con IA (solo para quien paga)

- No inventes precios: compruébalos en la web el día que lo hagas. La clave de la API nunca va dentro de la app ni en el repo.

1. Un Cloudflare Worker en `worker/` que recibe el texto, comprueba la compra con la Google Play Developer API y llama a la API de Claude con el modelo más barato que corrija bien (hoy Claude Haiku 5.5, id `claude-haiku-5-5`; mira el precio actual). La clave va en los secretos del Worker.
2. Límite: 30 correcciones por nivel comprado. Que no cueste más de 0,70 $ por alumno; mide el coste real con los tokens de 5 correcciones de prueba.
3. La corrección sigue los criterios oficiales (Erfüllung, Kohärenz, Wortschatz, Strukturen) con puntos y frases concretas a mejorar. Nada de nota inventada si el texto está vacío o no es alemán.
4. Pasos para David: cuenta de Cloudflare, clave de la API y despliegue con wrangler.

Hecho cuando: el Worker pasa sus tests, el coste por corrección está medido y apuntado en ESTADO.md, commit y push.

### Fase 10. Interfaz, tarjetas y gramática en inglés, francés e italiano

Se sigue aprendiendo alemán; cambia el idioma del usuario (hoy solo español).

1. Todos los textos de la app a archivos ARB (intl de Flutter) en es, en, fr e it. El idioma sale del móvil y se puede cambiar en Ajustes.
2. Traducciones de las tarjetas y explicaciones de gramática de A1-B1 a en, fr e it, con el formato canónico de Espanol (sin artículo en sustantivos, principal en negrita, alternativas con "·").
3. Marca en `docs/idiomas.md` qué ha traducido la IA: una persona nativa revisará una muestra de 50 por idioma antes de publicar.
4. Capturas de 3 pantallas en cada idioma.

Hecho cuando: ningún texto visible queda en español con el móvil en otro idioma (un test lo comprueba), commit y push.

### Fase 11. fide

David vive en Suiza; la prueba fide vale para la residencia y ninguna app la prepara.

1. Resume en `docs/fide.md` el formato oficial (partes, tiempos, niveles A1-B1, situaciones de la vida diaria en Suiza) sacado de fide-info.ch, citando cada página. No inventes el formato.
2. Propón cuántos modelos hacen falta y qué partes se pueden practicar en la app.
3. Para y pregunta a David antes de generar contenido.

Hecho cuando: docs/fide.md escrito con fuentes, commit y push.

### Fase 12. iPhone en la App Store

Publicar para iPhone sin tener Mac. Los certificados de Apple van en secretos de GitHub, nunca en el repo.

1. Workflow de GitHub Actions con runner macOS que compila y firma el .ipa y lo sube a TestFlight. Calcula los minutos de macOS que gasta.
2. Compras con StoreKit (los mismos productos que en Android) a través de in_app_purchase.
3. Pasos para David: cuenta de Apple Developer (99 $ al año), certificados y ficha en App Store Connect.

Hecho cuando: el workflow sube una build a TestFlight, commit y push.
