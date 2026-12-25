#!/bin/bash
# Prepara la descarga por GitHub (100 MB por archivo como mucho): un instalador sin las voces y, al lado, las voces.
# Después de construye.sh. Se sube a la rama descarga-windows, suelta y con un solo commit; el enlace es el .zip de la rama.
set -e
cd "$(dirname "$0")/.."
VERSION=$(sed -n 's/^VERSION=//p' ordenador/construye.sh); O=$PWD/out/ordenador; G=$O/github
rm -rf "$G"; mkdir -p "$G/voces"
cp "$O"/Memo/voces/*.onnx "$G/voces/"
makensis -V2 -DVOCES_APARTE=1 -DVERSION=$VERSION -DSALIDA="$G/MEMO_InstalarMemo_v${VERSION}_$(date +%Y%m%d).exe" -DICONO=$O/memo.ico -DORIGEN=$O/Memo ordenador/windows/memo.nsi
printf 'Memo para Windows v%s\r\n\r\n1. Descomprime el .zip: clic derecho, Extraer todo.\r\n2. En la carpeta que se crea, abre MEMO_InstalarMemo.\r\n3. Si Windows avisa, Más información y Ejecutar de todas formas.\r\n\r\nLa carpeta "voces" tiene que estar junto al instalador.\r\n' $VERSION > "$G/LEEME.txt"
du -sh "$G"/*
