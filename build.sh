#!/bin/bash
set -e
cd "$(dirname "$0")"
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
# Recursos del sistema de Android 12 (solo para compilar res/values-v31: arranque sin icono).
RJ=sdk/recursos-android12.jar
# OCR en el móvil: tess-two 9.1.0 (Tesseract 3.05, Maven Central) + assets/tessdata/deu.traineddata.
TESS=libs/tess-two
rm -rf out && mkdir -p out/gen out/classes
aapt package -f -m -J out/gen -M AndroidManifest.xml -S res -A assets -I $RJ -F out/memo.unsigned.apk
javac -nowarn -Xlint:-options -source 8 -target 8 -encoding UTF-8 -bootclasspath $AJ -cp $TESS/classes.jar -d out/classes $(find src out/gen -name '*.java')
dalvik-exchange --dex --output=out/classes.dex out/classes $TESS/classes.jar
(cd out && aapt add memo.unsigned.apk classes.dex >/dev/null)
# Bibliotecas nativas de Tesseract (solo ARM: los móviles reales).
APK=$PWD/out/memo.unsigned.apk
(cd $TESS && aapt add "$APK" lib/*/*.so >/dev/null)
zipalign -f 4 out/memo.unsigned.apk out/memo.aligned.apk
# La llave (memo.keystore) y su contraseña (firma.env) están en el repo privado.
[ -f firma.env ] && . ./firma.env
if [ ! -f memo.keystore ]; then
  echo "Falta memo.keystore. Cópiala aquí: sin ella el APK no se puede instalar encima de la app actual." >&2
  exit 1
fi
: "${KS_PASS:?Falta KS_PASS (ponla en firma.env)}"
export KS_PASS
apksigner sign --ks memo.keystore --ks-pass env:KS_PASS --out out/Memo.apk out/memo.aligned.apk
apksigner verify -v out/Memo.apk | head -5
