#!/bin/bash
# Escribe ClaveGoogle.java en la carpeta dada: con qué se identifica Memo ante Google para sincronizar con Drive.
# Sale del JSON del cliente OAuth (tipo «TVs y dispositivos de entrada limitada») que David descargó de Google Cloud. No está en
# el repo: se busca en $MEMO_FIRMA/google_oauth.json (por defecto, la carpeta privada del proyecto) o en las variables
# MEMO_GOOGLE_ID y MEMO_GOOGLE_SECRETO. Sin él Memo se compila igual, pero no enseña «Sincronizar».
F=${MEMO_FIRMA:-/mnt/project-files/firma}/google_oauth.json
mkdir -p "$1"
python3 -I - "$F" "$1/ClaveGoogle.java" <<'P'
import json, os, sys
i, s = os.environ.get("MEMO_GOOGLE_ID", ""), os.environ.get("MEMO_GOOGLE_SECRETO", "")
if not i and os.path.isfile(sys.argv[1]):
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    j = next(iter(j.values())) if "client_id" not in j else j
    i, s = j["client_id"], j.get("client_secret", "")
if not i: print("Aviso: sin google_oauth.json, esta compilación no puede sincronizar.", file=sys.stderr)
open(sys.argv[2], "w", encoding="utf-8").write('package com.memo.tarjetas;\n\n/** Generado al compilar por herramientas/clave_google.sh. */\nfinal class ClaveGoogle { static final String ID = %s, SECRETO = %s; }\n' % (json.dumps(i), json.dumps(s)))
P
