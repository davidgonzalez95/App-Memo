#!/bin/bash
# Versión sin instalar para Windows: la misma carpeta que deja construye.sh, sin Memo.exe ni el Java incluido. Se abre con
# Memo.bat y el Java del equipo (21 o posterior). Después de construye.sh.
set -e
cd "$(dirname "$0")/.."
VERSION=$(sed -n 's/^VERSION=//p' ordenador/construye.sh); O=$PWD/out/ordenador; T=$O/portable
Z=$O/MEMO_MemoPortable_v${VERSION}_$(date +%Y%m%d).zip
rm -rf "$T" "$Z"; mkdir -p "$T/Memo"
cp -r "$O"/Memo/{app,voces,ocr,licencias} "$T/Memo/"
rm -f "$T/Memo/licencias/java.txt"
cp "$O/memo.ico" "$T/Memo/Memo.ico"
cp ordenador/windows/portable/{Memo.bat,LEEME.txt} "$T/Memo/"
# Memo.bat lleva la lista de librerías escrita: que no falte ni sobre ninguna.
diff <(tr ';"' '\n\n' < "$T/Memo/Memo.bat" | sed 's/^CP=//' | grep '^app' | tr -d '\r' | sed 's/.*\\//' | sort) <(ls "$T/Memo/app" | sort)
(cd "$T" && zip -qr -1 "$Z" Memo)
rm -rf "$T"; echo "Hecho: $Z"; du -sh "$Z"
