# Memo: mapa para Claude

App Android de tarjetas tipo Anki (`com.memo.tarjetas`). Java 8 puro, sin Gradle ni librerías: `build.sh` compila con aapt/javac/d8 (dalvik-exchange)/apksigner. El dueño es David y la usa a diario en un Samsung (Android 17). Textos de la app y comentarios en español.

## Reglas de trabajo
- Cambios completos, nada a medias. Si algo no se puede, decirlo claro.
- Cada versión: subir `versionCode` y `versionName` en `AndroidManifest.xml` y el texto `"versión X.Y"` en `MainActivity.java` (busca `versión `).
- Compilar: `./build.sh` → `out/Memo.apk`. La llave `memo.keystore` y su contraseña `firma.env` están en el repo (privado, por decisión de David). El repo NUNCA debe hacerse público. No subir APKs. Herramientas: `apt-get install aapt zipalign apksigner dalvik-exchange android-sdk-platform-23`.
- No hay emulador: nada se prueba en el móvil desde la nube. Decir qué se ha comprobado y qué no.
- Diseño: odia lo que "parece hecho por IA" (píldoras, números gigantes, todo en recuadros redondeados, rellenos). Progreso imita las gráficas de AnkiDroid.
- Mejor sin foto que una foto sin relación con la palabra. No inventar datos.

## Código (`src/com/memo/tarjetas/`)
- `MainActivity` (grande): inicio con pestañas Mazos · Gramática · Examen · Progreso (iconos `nav_*`), ajustes, importar/exportar, logo animado. Tarjetas es una pantalla aparte (`TARJETAS`), con el icono junto al + de Mazos: filtro por tipo (`Ficha.GRUPOS`), selección múltiple (mantener pulsado) y eliminar varias. El + ofrece Mazo (crear/importar) y Tarjeta (PDF o imagen, hacer foto, manual) con `Hoja.baldosas` (opciones grandes como en Finanzas).
- `StudyActivity`: estudio de un mazo, botones con intervalos reales (planificador tipo Anki), voz.
- `Col`: la colección (SQLite estilo Anki): mazos, notas, tarjetas, revlog, planificación.
- `Importa`: importa `.apkg`/`.colpkg` de AnkiDroid con progreso y multimedia. `Proto`: lector mínimo de protobuf para configs de Anki.
- `Plantilla`: rellena plantillas de Anki y las parte en bloques. `Ficha`: resumen de una nota en la lista. `Editor`: editar/crear notas.
- `Texto`: quitar HTML, plurales alemanes, texto para la voz. `Espanol` (+ `res/raw/espanol.txt`): formato canónico del español. `Ingles` (+ `res/raw/traducciones.txt`): unifica los tres formatos de mazos de inglés. `Gramatica`: artículo y plural desde Wiktionary. `Correcciones`: erratas de sus mazos por nid (solo pisa si el campo sigue igual).
- `Imagenes` (+ `res/raw/imagenes.txt`, nid → artículo Wikipedia o `c:búsqueda Commons`): fotos de tarjetas. `Red`: hilos de red con pausa ante 429/503.
- `Examen` + `ExamenActivity`: pestaña Examen (Goethe y telc A1–C1), datos en `res/raw/examenes.json`, audios Hören en `res/raw/hoeren_<id>.ogg`. Sets con `"practica": true` y `"teil": N` son prácticas de un solo Teil (al tocar un módulo: «Examen completo» o «Por Teil» → Teil 1–N → sus 20 ejercicios); `Examen.de()` los excluye. Modo prueba con interruptor (cabecera y hoja del módulo); las frases se traducen pero no se guardan como tarjeta.
- `Prueba`: modo prueba de los exámenes (botón «Prueba» de la cabecera). Nombres propios (con mayúscula, sin nivel y la traducción igual, o Toponym/Vorname en Wiktionary) salen como «Nombre propio», sin nivel ni añadir. Tocar palabra o elegir frase → traducción (Google gtx, si falla MyMemory), forma base (lista B1 o Wiktionary), si ya está en sus mazos, nivel (`res/raw/niveles_de.txt`) y añadir tarjeta con foto (`Imagenes.auto`).
- `Captura` + `CapturaActivity`: tarjetas desde un texto (foto, imagen, PDF, compartido o pegado): palabras que no están en sus mazos por nivel (sin artículos ni palabras vacías `VACIAS`; las mal leídas se corrigen contra las listas y sus mazos con `Diccionario.cercana`, y la basura se descarta por trigramas imposibles), marcar varias y añadirlas con traducción y foto opcional. `PdfTexto`: extractor de texto de PDF propio; si el PDF está escaneado se dibujan las páginas (PdfRenderer) y pasan por el OCR. `Ocr`: lector de texto en el móvil con ML Kit (el de Finanzas, modelo incluido, sin internet); se arranca a mano con `MlKitContext.initializeIfNeeded` (sin MlKitInitProvider, para que un fallo no impida abrir la app). `Fotos`: ContentProvider para que la cámara guarde la foto entera.
- `Lecciones` + `GramaticaActivity`: pestaña Gramática (buscador, filtro por tema y nivel). Cada tema: teoría sencilla (sin jerga: «a quién» en vez de «complemento indirecto») y aparte «Practicar» (ejercicios de uno en uno como tarjetas, repetir fallos). Datos en `res/raw/gramatica.json` generado por `herramientas/gramatica/gramatica.py`: ejercicios de `temas_a1.py … temas_c1.py`, título/categoría/teoría de `sencillo_a.py` y `sencillo_b.py` (bloque `k` = idea clave). Títulos homogéneos (nombre corto + `para`, qué es en sencillo) en `herramientas/gramatica/titulos.py`. Mejor nota en `gramNota_<id>`, historial en `gramHist` (Progreso › Gramática). La pestaña tiene dos secciones (`gramVista`): Temas (teoría) y Ejercicios (`ejerciciosGramatica`): repaso en tarjetas con repetición espaciada (`GramaticaActivity` extra `repaso`; cajas en `gramSRS` «tema#ej|caja|día», días 1/3/7/16/35/80, 15 nuevas por sesión), mezcla de 20 de todo el nivel o de un grupo (extra `mezcla` + `nivel`/`cat`) y practicar un tema suelto sin la teoría.
- `Estadisticas` + `Graficos`: pestaña Progreso (gráficas dibujadas a mano).
- `UI`: colores y medidas compartidos (`UI.APP = "Memo"`). `Ajustes`, `Hoja` (hoja inferior), `Deslizador` (cambio de pantalla con el dedo).

## Recursos
- `libs/mlkit/` (jars, .so ARM y `res/` de las librerías que usan su R) y `assets/mlkit-google-ocr-models/`: ML Kit text-recognition 16.0.1. Desde la nube dl.google.com está bloqueado: los baja el workflow de la rama `ocr-dependencias` (GitHub Actions, `.github/scripts/bajar.py`) y se copian a mano. `build.sh` los mete en el APK (multidex, modelos sin comprimir) y el manifiesto lleva a mano lo que Gradle fusionaría.
- `res/raw/`: `examenes.json`, `gramatica.json`, `espanol.txt`, `traducciones.txt`, `imagenes.txt`, 100+ `hoeren_*.ogg`.
- `res/drawable/`: iconos de ajustes en XML, dibujos `dib_*.png`. `res/values-v31/` + `sdk/recursos-android12.jar`: arranque de Android 12+ sin icono (aapt compila contra ese jar; javac contra android-23).

## Scripts (se ejecutan en la nube, no en la app)
- `contenido2.py` regenera `res/raw/examenes.json` a partir de `goethe_a1/a2/b1/b2/c1.py`, `telc_b1.py`, `telc_resto.py`. `contenido.py` es la versión antigua, pero no se borra: `contenido2.py` saca de él los ejercicios del telc B1 antiguo.
- `hoeren.py`: graba los Hören con voces Piper (thorsten-high, kerstin-medium, pavoque-low, eva_k-x-low; karlsson-low desde B1). Necesita red a HuggingFace.
- `mazos_limpios.py`: convierte su `.colpkg` en mazos limpios. `fotos_mazo.py`, `fotos_de.py`: bajan fotos de Wikipedia/Commons.
- `herramientas/niveles/niveles_de.py`: genera `res/raw/niveles_de.txt` (listas oficiales Goethe A1–B1; por encima, nivel aproximado por frecuencia de ph98/german-cefr-wordlist).
- `dibujos/` (JS), `dibujos_vocab/` (Python): dibujos. `herramientas/sonidos/`: generadores del sonido de entrada.
