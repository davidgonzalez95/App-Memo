# Memo: mapa para Claude

App Android de tarjetas tipo Anki (`com.memo.tarjetas`). Java 8 puro, sin Gradle ni librerías: `build.sh` compila con aapt/javac/d8 (dalvik-exchange)/apksigner. El dueño es David y la usa a diario en un Samsung (Android 17). Textos de la app y comentarios en español.

## Reglas de trabajo
- Cambios completos, nada a medias. Si algo no se puede, decirlo claro.
- Cada versión: subir `versionCode` y `versionName` en `AndroidManifest.xml` y el texto `"versión X.Y"` en `MainActivity.java` (busca `versión `).
- Compilar: copiar `memo.keystore` y `firma.env` (están en la carpeta del proyecto `movil/codigo-memo/`) a la raíz del repo y ejecutar `./build.sh` → `out/Memo.apk`. Nunca subir la clave, `firma.env` ni APKs (`.gitignore` ya los excluye). Herramientas: `apt-get install aapt zipalign apksigner dalvik-exchange android-sdk-platform-23`.
- No hay emulador: nada se prueba en el móvil desde la nube. Decir qué se ha comprobado y qué no.
- Diseño: odia lo que "parece hecho por IA" (píldoras, números gigantes, todo en recuadros redondeados, rellenos). Progreso imita las gráficas de AnkiDroid.
- Mejor sin foto que una foto sin relación con la palabra. No inventar datos.

## Código (`src/com/memo/tarjetas/`)
- `MainActivity` (grande): inicio con pestañas Mazos · Examen · Tarjetas · Progreso, ajustes, importar/exportar, logo animado.
- `StudyActivity`: estudio de un mazo, botones con intervalos reales (planificador tipo Anki), voz.
- `Col`: la colección (SQLite estilo Anki): mazos, notas, tarjetas, revlog, planificación.
- `Importa`: importa `.apkg`/`.colpkg` de AnkiDroid con progreso y multimedia. `Proto`: lector mínimo de protobuf para configs de Anki.
- `Plantilla`: rellena plantillas de Anki y las parte en bloques. `Ficha`: resumen de una nota en la lista. `Editor`: editar/crear notas.
- `Texto`: quitar HTML, plurales alemanes, texto para la voz. `Espanol` (+ `res/raw/espanol.txt`): formato canónico del español. `Ingles` (+ `res/raw/traducciones.txt`): unifica los tres formatos de mazos de inglés. `Gramatica`: artículo y plural desde Wiktionary. `Correcciones`: erratas de sus mazos por nid (solo pisa si el campo sigue igual).
- `Imagenes` (+ `res/raw/imagenes.txt`, nid → artículo Wikipedia o `c:búsqueda Commons`): fotos de tarjetas. `Red`: hilos de red con pausa ante 429/503.
- `Examen` + `ExamenActivity`: pestaña Examen (Goethe y telc A1–C1), datos en `res/raw/examenes.json`, audios Hören en `res/raw/hoeren_<id>.ogg`.
- `Estadisticas` + `Graficos`: pestaña Progreso (gráficas dibujadas a mano).
- `UI`: colores y medidas compartidos (`UI.APP = "Memo"`). `Ajustes`, `Hoja` (hoja inferior), `Deslizador` (cambio de pantalla con el dedo).

## Recursos
- `res/raw/`: `examenes.json`, `espanol.txt`, `traducciones.txt`, `imagenes.txt`, 100+ `hoeren_*.ogg`.
- `res/drawable/`: iconos de ajustes en XML, dibujos `dib_*.png`. `res/values-v31/` + `sdk/recursos-android12.jar`: arranque de Android 12+ sin icono (aapt compila contra ese jar; javac contra android-23).

## Scripts (se ejecutan en la nube, no en la app)
- `contenido2.py` regenera `res/raw/examenes.json` a partir de `goethe_a1/a2/b1/b2/c1.py`, `telc_b1.py`, `telc_resto.py`. `contenido.py` es la versión antigua, pero no se borra: `contenido2.py` saca de él los ejercicios del telc B1 antiguo.
- `hoeren.py`: graba los Hören con voces Piper (thorsten-high, kerstin-medium, pavoque-low, eva_k-x-low; karlsson-low desde B1). Necesita red a HuggingFace.
- `mazos_limpios.py`: convierte su `.colpkg` en mazos limpios. `fotos_mazo.py`, `fotos_de.py`: bajan fotos de Wikipedia/Commons.
- `dibujos/` (JS), `dibujos_vocab/` (Python): dibujos. `herramientas/sonidos/`: generadores del sonido de entrada.
