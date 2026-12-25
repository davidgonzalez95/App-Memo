#!/bin/bash
# Compila Memo para ordenador (Windows). Uso:
#   ordenador/construye.sh jar        solo el programa (out/ordenador/memo.jar), para probarlo en Linux
#   ordenador/construye.sh            todo: carpeta lista para usar e instalador .exe en out/ordenador/
# Antes, una vez: ordenador/baja.sh (baja a $DEPS las librerías, las voces, el lector de fotos y el Java de Windows).
# Herramientas: apt-get install openjdk-21-jdk-headless mingw-w64 nsis fonts-roboto-unhinted fonts-jetbrains-mono fonts-dejavu-core python3-pil
set -e
cd "$(dirname "$0")/.."
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
VERSION=0.12
DEPS=${DEPS:-$PWD/out/deps}
O=out/ordenador
LIBS="sqlite slf4j android-json pdfbox fontbox pdfbox-io cl concentus vorbis jlayer javacpp leptonica tesseract"
CP=$(for l in $LIBS; do printf '%s:' "$DEPS/$l.jar"; done)
mkdir -p $O; rm -rf $O/clases $O/fuentes $O/cont; mkdir -p $O/clases $O/fuentes $O/cont/fuentes $O/cont/icono

# 1. El mismo código que el móvil. Solo se cambian Ocr y Plataforma, que aquí tienen su versión, se quita TrabajoNube (tareas en segundo plano de Android) y los textos que dicen «móvil».
cp src/com/memo/tarjetas/*.java $O/fuentes/
rm $O/fuentes/Ocr.java $O/fuentes/Plataforma.java $O/fuentes/TrabajoNube.java
herramientas/clave_google.sh $O/fuentes
python3 - $O/fuentes $VERSION <<'P'
import sys, glob, re
d, v = sys.argv[1], sys.argv[2]
cambios = [("voz del móvil", "voz del ordenador"), ("Voz del móvil", "Voz del ordenador"), ("u otro móvil", "o para el móvil"),
           ("de este móvil", "de este ordenador"), ("Este móvil no tiene app de cámara disponible.", "No se ha podido leer la imagen copiada."),
           ("Hacer otra foto", "Pegar otra imagen"), ('"versión %s"' % re.search(r'"versión ([\d.]+)"', open(d + "/MainActivity.java", encoding="utf-8").read()).group(1), '"versión %s para ordenador"' % v)]
hechos = {a: 0 for a, _ in cambios}
for f in glob.glob(d + "/*.java"):
    s = o = open(f, encoding="utf-8").read()
    # Solo dentro de los textos entre comillas, no en los comentarios.
    s = re.sub(r'"(?:[^"\\\n]|\\.)*"', lambda m: __import__("functools").reduce(lambda t, c: (hechos.__setitem__(c[0], hechos[c[0]] + t.count(c[0])), t.replace(*c))[1], cambios, m.group(0)), s)
    if s != o: open(f, "w", encoding="utf-8").write(s)
sin = [a for a, n in hechos.items() if not n]
if sin: sys.exit("Textos que ya no están en el código: %s" % sin)
P
javac -nowarn -Xlint:none --release 21 -encoding UTF-8 -d $O/clases -cp "$CP" $O/fuentes/*.java $(find ordenador/src -name '*.java') 2>&1 | grep -v '^Note' || true
[ -f $O/clases/com/memo/tarjetas/MainActivity.class ] || { echo "No compila" >&2; exit 1; }

# 2. Recursos: res/ tal cual, la lista de lo que hay, las letras y el icono.
cp -r res $O/cont/res; rm -rf $O/cont/res/values*
(cd $O/cont && find res -type f | LC_ALL=C sort > recursos.txt)
for f in /usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/Roboto-*.ttf; do cp $f $O/cont/fuentes/; done
for e in Regular Bold; do cp /usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-$e.ttf $O/cont/fuentes/Mono-$e.ttf; done
cp /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf $O/cont/fuentes/Simbolos-Regular.ttf; cp /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf $O/cont/fuentes/Simbolos-Bold.ttf
python3 - res/drawable/icon.png $O <<'P'
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGBA")
for n in (16, 32, 48, 256): im.resize((n, n), Image.LANCZOS).save("%s/cont/icono/%d.png" % (sys.argv[2], n))
im.resize((256, 256), Image.LANCZOS).save(sys.argv[2] + "/memo.ico", sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)])
P
jar --create --file $O/memo.jar -C $O/clases . -C $O/cont .
echo "Hecho: $O/memo.jar"
[ "$1" = jar ] && exit 0
exec ordenador/empaqueta.sh $VERSION
