#!/bin/bash
set -- "$(basename "$1")" "${@:2}"  # aceita nome ou caminho (25/12: caminho inteiro falhava e mandava e-mail de erro)
[ -f "$(dirname "$0")/fila/$1" ] || { echo "nao existe na fila: $1"; exit 1; }
# 25/12/2026: o GitHub pode demorar minutos para criar a execução e só guarda UMA na espera (a do meio é cancelada). Agora espera a execução DESTA fila nascer e terminar.
# uso: dispara.sh fila.json [fim|teste]  (espera não haver pendente e dispara; fim: espera terminar; teste: só lê e guarda a cópia, não grava)
R=Alberto-Andrich/was-mapa-dados
for i in $(seq 1 40); do n=$(gh run list -R $R -w "CMS gravar" -L 5 --json status --jq '[.[]|select(.status!="completed" and .status!="in_progress")]|length'); [ "$n" = 0 ] && break; sleep 12; done
T=$(date -u +%FT%TZ)
[ -n "$1" ] && gh api -X POST repos/$R/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=ferramentas/cms/fila/$1" -f "inputs[modo]=$([ "$2" = teste ] && echo teste || echo gravar)" && echo "disparado $1"
if [ "$2" = fim ]; then
  sleep 10; for i in $(seq 1 70); do L=$(gh run list -R $R -w "CMS gravar" -L 5 --json databaseId,status,conclusion,createdAt --jq "[.[]|select(.createdAt>=\"$T\")][0]|\"\(.databaseId) \(.status) \(.conclusion)\""); case "$L" in *completed*) break;; esac; sleep 12; done
  echo "$1: $L"; gh run view ${L%% *} -R $R --log 2>/dev/null | grep -E "conferido|fim gravar|NADA FOI" | cut -f3 | cut -c30-110 | awk '{c[$1" "$3]++} END{for(k in c)printf "%s:%d  ",k,c[k];print ""}'
fi
