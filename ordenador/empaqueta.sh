#!/bin/bash
# Monta la carpeta de Windows y el instalador. Lo llama construye.sh, con la versión como argumento.
set -e
cd "$(dirname "$0")/.."
VERSION=$1; DEPS=${DEPS:-$PWD/out/deps}; O=$PWD/out/ordenador; T=$O/tmp; D=$O/Memo
rm -rf $D $T; mkdir -p $D/app $D/voces $D/ocr $D/licencias $T/jdk $T/piper
# 1. Java de Windows, solo con las piezas que usa Memo.
unzip -q "$DEPS/jdkwin.zip" -d $T/jdk; J=$(echo $T/jdk/*)
jlink --module-path $J/jmods --add-modules java.desktop,java.sql,java.management,java.naming,java.logging,jdk.unsupported,jdk.crypto.ec,jdk.crypto.mscapi,jdk.localedata,jdk.charsets,jdk.zipfs \
  --include-locales es,de,en --strip-java-debug-attributes --no-header-files --no-man-pages --compress zip-0 --output $D/jre
# 2. El programa y las librerías (de las que traen partes para varios sistemas, solo la de Windows).
cp $O/memo.jar $D/app/
L=
for l in android-json pdfbox fontbox pdfbox-io cl concentus vorbis jlayer javacpp leptonica tesseract javacpp-windows-x86_64 leptonica-windows-x86_64 tesseract-windows-x86_64 sqlite; do cp "$DEPS/$l.jar" $D/app/; L="$L;app/$l.jar"; done
# Sueltas, para que Java no las copie a una carpeta temporal cada vez que se abre: la base de datos y las letras.
mkdir -p $D/app/nativo; unzip -qoj "$DEPS/sqlite.jar" org/sqlite/native/Windows/x86_64/sqlitejdbc.dll -d $D/app/nativo; cp -r $O/cont/fuentes $D/app/fuentes
zip -q -d $D/app/sqlite.jar 'org/sqlite/native/Linux*' 'org/sqlite/native/Mac/*' 'org/sqlite/native/FreeBSD/*' 'org/sqlite/native/Windows/x86/*' 'org/sqlite/native/Windows/aarch64/*' 'org/sqlite/native/Windows/arm*' || true
# 3. Voces y lector de fotos.
unzip -q "$DEPS/piper_win.zip" -d $T/piper; cp -r $T/piper/piper $D/voces/piper; rm -rf $D/voces/piper/pkgconfig
cp $J/bin/{vcruntime140,vcruntime140_1,msvcp140}.dll $D/voces/piper/
for v in de_DE-thorsten-medium en_GB-cori-medium; do
  mkdir -p $T/$v; tar xjf "$DEPS/$v.tbz" -C $T/$v --wildcards "*/$v.onnx*" '*/MODEL_CARD'; cp $T/$v/*/$v.onnx $T/$v/*/$v.onnx.json $D/voces/; cp $T/$v/*/MODEL_CARD $D/licencias/voz_$v.txt
  # El modelo va marcado como formato 9 y este Piper solo acepta hasta el 8, aunque por dentro es igual: se corrige la marca.
  python3 - $D/voces/$v.onnx <<'P'
import sys
with open(sys.argv[1], "r+b") as f:
    c = f.read(2); assert c[0] == 8 and c[1] in (8, 9), c
    f.seek(1); f.write(b"\x08")
P
done
cp "$DEPS/deu.traineddata" $D/ocr/
# 4. Memo.exe
printf '1 ICON "%s"\n1 24 "%s"\n' $O/memo.ico $PWD/ordenador/windows/memo.manifest > $T/memo.rc
printf '1 VERSIONINFO\nFILEVERSION %s,0,0\nBEGIN\nBLOCK "StringFileInfo"\nBEGIN\nBLOCK "0c0a04b0"\nBEGIN\nVALUE "FileDescription","Memo"\nVALUE "ProductName","Memo"\nVALUE "FileVersion","%s"\nEND\nEND\nBLOCK "VarFileInfo"\nBEGIN\nVALUE "Translation",0x0c0a,1200\nEND\nEND\n' ${VERSION/./,} $VERSION >> $T/memo.rc
x86_64-w64-mingw32-windres $T/memo.rc $T/memo.o
x86_64-w64-mingw32-gcc -O2 -municode -mwindows -static -DLIBS="\"${L#;}\"" -I $J/include -I $J/include/win32 -o $D/Memo.exe ordenador/windows/memo.c $T/memo.o
# 5. Licencias de lo que va dentro.
cp ordenador/LICENCIAS.txt $D/licencias/; cp -r $D/jre/legal/java.base/LICENSE $D/licencias/java.txt
# 6. Instalador
[ "$SIN_INSTALADOR" ] && exit 0   # para probar la carpeta sin esperar al instalador (tarda 2 minutos)
S=$O/MEMO_MemoWindows_v${VERSION}_$(date +%Y%m%d).exe
makensis -V2 -DVERSION=$VERSION -DSALIDA=$S -DICONO=$O/memo.ico -DORIGEN=$D ordenador/windows/memo.nsi
rm -rf $T; echo "Hecho: $S"; du -sh $D $S
