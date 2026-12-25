#!/bin/bash
# Versión en .jar, sin instalar (la que usa David): la misma carpeta que deja construye.sh, sin Memo.exe ni el Java incluido.
# Se abre con Memo.jar o Memo.bat y el Java del equipo (21 o posterior). Después de construye.sh.
set -e
cd "$(dirname "$0")/.."
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
VERSION=$(sed -n 's/^VERSION=//p' ordenador/construye.sh); O=$PWD/out/ordenador; T=$O/portable; D=$T/Memo
Z=$O/MEMO_MemoPortable_v${VERSION}_$(date +%Y%m%d).zip
rm -rf "$T" "$Z"; mkdir -p "$D" "$T/clases"
cp -r "$O"/Memo/{app,voces,ocr,licencias} "$D/"
rm -f "$D/licencias/java.txt" "$D/app/arranque.jsa"
cp "$O/memo.ico" "$D/Memo.ico"
cp ordenador/portable/{Memo.bat,LEEME.txt} "$D/"
# Las librerías que hacen falta al abrir van delante; las pesadas (PDF, lector de fotos) no se abren hasta que se usan.
CP=app/memo.jar\;app/sqlite.jar\;app/android-json.jar
for j in "$D"/app/*.jar; do j=app/$(basename "$j"); case ";$CP;" in *";$j;"*) ;; *) CP="$CP;$j";; esac; done
# arranque.jsa: Java guarda ahí sus clases ya preparadas al cerrar por primera vez, y lo rehace solo si cambia algo.
printf '%s\n' -Dmemo.programa=. -Dorg.sqlite.lib.path=app/nativo -Duser.language=es -Xmx1400m -XX:+UseSerialGC -XX:MetaspaceSize=128m -XX:+AutoCreateSharedArchive -XX:SharedArchiveFile=app/arranque.jsa -Xlog:disable --enable-native-access=ALL-UNNAMED \
  -Dsun.java2d.d3d=false -Dsun.awt.noerasebackground=true -Djava.net.useSystemProxies=true -Dorg.bytedeco.javacpp.logger.debug=false "-cp \"$CP\"" escritorio.Ventana > "$D/app/opciones.txt"
javac -nowarn -Xlint:-options --release 8 -encoding UTF-8 -cp "$T/clases" -d "$T/clases" ordenador/portable/Abre.java
printf 'Main-Class: Abre\nImplementation-Title: Memo\nImplementation-Version: %s\n' $VERSION > "$T/manifiesto"
jar --create --file "$D/Memo.jar" --manifest "$T/manifiesto" -C "$T/clases" .
(cd "$T" && zip -qr -1 "$Z" Memo)
rm -rf "$T"; echo "Hecho: $Z"; du -sh "$Z"
