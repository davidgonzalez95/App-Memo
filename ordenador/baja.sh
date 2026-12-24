#!/bin/bash
# Baja a $DEPS (por defecto out/deps) todo lo que Memo para ordenador lleva dentro y no está en el repo. Solo hace falta una vez.
set -e
cd "$(dirname "$0")/.."
DEPS=${DEPS:-$PWD/out/deps}; mkdir -p "$DEPS"
baja() { # nombre url  (de una en una y con pausas: Maven corta si se le pide mucho a la vez)
  [ -s "$DEPS/$1" ] && return
  for i in 1 2 3 4 5; do curl -fsSL -o "$DEPS/$1.tmp" "$2" && { mv "$DEPS/$1.tmp" "$DEPS/$1"; echo "$1"; return; }; sleep $((i * 10)); done
  echo "No se ha podido bajar $2" >&2; exit 1
}
M=https://repo1.maven.org/maven2
baja sqlite.jar $M/org/xerial/sqlite-jdbc/3.55.0.0/sqlite-jdbc-3.55.0.0.jar
baja slf4j.jar $M/org/slf4j/slf4j-api/1.7.36/slf4j-api-1.7.36.jar
baja android-json.jar $M/com/vaadin/external/google/android-json/0.0.20131108.vaadin1/android-json-0.0.20131108.vaadin1.jar
for p in pdfbox fontbox pdfbox-io; do baja $p.jar $M/org/apache/pdfbox/$p/3.0.8/$p-3.0.8.jar; done
baja cl.jar $M/commons-logging/commons-logging/1.3.4/commons-logging-1.3.4.jar
baja concentus.jar $M/io/github/jaredmdobson/concentus/1.0.2/concentus-1.0.2.jar
baja vorbis.jar $M/com/github/trilarion/java-vorbis-support/1.2.1/java-vorbis-support-1.2.1.jar
baja jlayer.jar $M/com/googlecode/soundlibs/jlayer/1.0.1.4/jlayer-1.0.1.4.jar
for s in "" -windows-x86_64 -linux-x86_64; do
  baja javacpp$s.jar $M/org/bytedeco/javacpp/1.5.14/javacpp-1.5.14$s.jar
  baja leptonica$s.jar $M/org/bytedeco/leptonica/1.87.0-1.5.14/leptonica-1.87.0-1.5.14$s.jar
  baja tesseract$s.jar $M/org/bytedeco/tesseract/5.5.3-1.5.14/tesseract-5.5.3-1.5.14$s.jar
done
baja deu.traineddata https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/deu.traineddata
baja piper_win.zip https://github.com/rhasspy/piper/releases/download/2023.11.14-2/piper_windows_amd64.zip
baja piper_lin.tgz https://github.com/rhasspy/piper/releases/download/2023.11.14-2/piper_linux_x86_64.tar.gz
for v in de_DE-thorsten-medium en_GB-cori-medium; do baja $v.tbz https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-$v.tar.bz2; done
baja jdkwin.zip "https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.12%2B8/OpenJDK21U-jdk_x64_windows_hotspot_21.0.12_8.zip"
echo "Todo en $DEPS"
