#!/bin/bash
# Como trava-e-grava.sh, mas com outro conferidor. Uso: bash trava-e-grava-com.sh <conferidor.py> fila1.json ...
cd /home/claude/was-mapa-dados; C=$1; shift
sed "s#ferramentas/uma-foto/confere_trava.py#$C#" ferramentas/cms/trava-e-grava.sh > /tmp/tg-$$.sh; bash /tmp/tg-$$.sh "$@"
