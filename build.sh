#!/bin/bash
set -e
cd "$(dirname "$0")"
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
# Recursos del sistema de Android 12 (solo para compilar res/values-v31: arranque sin icono).
RJ=sdk/recursos-android12.jar
# OCR en el móvil: ML Kit text-recognition 16.0.1 (el lector de Google, como en Finanzas), con modelo incluido.
# libs/mlkit lo baja la rama ocr-dependencias (GitHub Actions): jars + .so ARM; el modelo va en assets/.
ML=libs/mlkit
CP=$(ls $ML/jars/*.jar | tr '\n' ':')
# Recursos de las librerías que los usan desde código (sus clases R): libs/mlkit/res/<librería>.
rm -rf out && mkdir -p out/gen out/classes
aapt package -f -m -J out/gen -M AndroidManifest.xml -S res $(for r in $ML/res/*; do echo -S $r; done) --auto-add-overlay --extra-packages com.google.android.gms.common:com.google.android.gms.base:androidx.core:androidx.coordinatorlayout -A assets -0 binarypb -0 bincfg -0 tflite -0 fb -0 pb -0 conv_model -0 lstm_model -I $RJ -F out/memo.unsigned.apk
herramientas/clave_google.sh out/gen/com/memo/tarjetas
javac -nowarn -Xlint:-options -source 8 -target 8 -encoding UTF-8 -bootclasspath $AJ -cp "$CP" -d out/classes $(find src out/gen -name '*.java')
mkdir -p out/dex
dalvik-exchange --dex --multi-dex --output=out/dex out/classes $ML/jars/*.jar
(cd out/dex && aapt add ../memo.unsigned.apk classes*.dex >/dev/null)
# Biblioteca nativa del lector: solo la de 64 bits (arm64-v8a). El Samsung de David y casi todos los móviles
# actuales la usan; la de 32 bits (armeabi-v7a, 7 MB) se queda en libs/ pero ya no entra en el APK.
APK=$PWD/out/memo.unsigned.apk
(cd $ML && aapt add "$APK" lib/arm64-v8a/*.so >/dev/null)
zipalign -f 4 out/memo.unsigned.apk out/memo.aligned.apk
# Firma: la llave NO está en el repo. Se busca en $MEMO_FIRMA (por defecto, la carpeta privada del proyecto):
# memo2.keystore y firma2.env (KS_PASS=...). En GitHub Actions salen de los secretos (.github/workflows/apk.yml).
# firma/linaje.bin (público) demuestra que la llave nueva sustituye a la de antes de la 4.35: así se instala encima.
FIRMA=${MEMO_FIRMA:-/mnt/project-files/firma}
[ -z "$KS_PASS" ] && [ -f "$FIRMA/firma2.env" ] && . "$FIRMA/firma2.env"
if [ ! -f "$FIRMA/memo2.keystore" ]; then
  echo "Falta $FIRMA/memo2.keystore (o pon su carpeta en MEMO_FIRMA): sin ella el APK no se puede instalar encima de la app actual." >&2
  exit 1
fi
: "${KS_PASS:?Falta KS_PASS (en firma2.env o en el entorno)}"
export KS_PASS
# Solo firma v3 (Android 9+): v1 y v2 pedirían la llave antigua.
apksigner sign --ks "$FIRMA/memo2.keystore" --ks-pass env:KS_PASS --lineage firma/linaje.bin --v1-signing-enabled false --v2-signing-enabled false --v3-signing-enabled true --out out/Memo.apk out/memo.aligned.apk
apksigner verify -v out/Memo.apk | head -5
# Los audios de los Hören van aparte (desde la 4.16): se importan una vez en Ajustes › Datos › Audios de los Hören.
rm -f out/Memo-Hoeren.zip
(cd hoeren && zip -q -0 ../out/Memo-Hoeren.zip hoeren_*.ogg)
