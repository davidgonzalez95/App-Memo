#!/bin/bash
set -e
cd "$(dirname "$0")"
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
# Recursos del sistema de Android 12 (solo para compilar res/values-v31: arranque sin icono).
RJ=sdk/recursos-android12.jar
rm -rf out && mkdir -p out/gen out/classes
aapt package -f -m -J out/gen -M AndroidManifest.xml -S res -I $RJ -F out/memo.unsigned.apk
javac -nowarn -Xlint:-options -source 8 -target 8 -encoding UTF-8 -bootclasspath $AJ -d out/classes $(find src out/gen -name '*.java')
dalvik-exchange --dex --output=out/classes.dex out/classes
(cd out && aapt add memo.unsigned.apk classes.dex >/dev/null)
zipalign -f 4 out/memo.unsigned.apk out/memo.aligned.apk
# Firma: la clave (memo.keystore) y su contraseña NO están en el repo.
# Pon memo.keystore en esta carpeta y la contraseña en firma.env (KS_PASS=...) o en la variable KS_PASS.
[ -f firma.env ] && . ./firma.env
if [ ! -f memo.keystore ]; then
  echo "Falta memo.keystore. Cópiala aquí: sin ella el APK no se puede instalar encima de la app actual." >&2
  exit 1
fi
: "${KS_PASS:?Falta KS_PASS (ponla en firma.env)}"
export KS_PASS
apksigner sign --ks memo.keystore --ks-pass env:KS_PASS --out out/Memo.apk out/memo.aligned.apk
apksigner verify -v out/Memo.apk | head -5
