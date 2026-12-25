# Memo

App Android de tarjetas tipo Anki (`com.memo.tarjetas`). Importa mazos `.apkg`/`.colpkg` con su progreso, y tiene pestaña de examen (Goethe y telc) con audios de Hören.

Java puro, sin Gradle: se compila con `build.sh`.

## Compilar

Herramientas (Debian/Ubuntu):

    apt-get install aapt zipalign apksigner dalvik-exchange android-sdk-platform-23 default-jdk

Firma: desde la 4.35 la llave (`memo2.keystore`) y su contraseña (`firma2.env`) están fuera del repo; `build.sh` las busca en la carpeta `MEMO_FIRMA`. Sin esa llave el APK no se instala encima de la app que ya está en el móvil.

    ./build.sh      # deja el APK en out/Memo.apk

## Estructura

- `src/com/memo/tarjetas/` código de la app
- `res/raw/` datos (exámenes, traducciones, imágenes) y audios de Hören
- `sdk/recursos-android12.jar` recursos del sistema de Android 12, solo para compilar `res/values-v31`
- `*.py`, `dibujos/`, `dibujos_vocab/`, `herramientas/` scripts que generaron contenido, audios y dibujos

Los mazos personales (`.colpkg`) no van al repo.
