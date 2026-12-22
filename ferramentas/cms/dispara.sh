#!/bin/bash
# uso: disp.sh fila.json  (espera não haver pendente e dispara; depois espera terminar se $2=fim)
R=Alberto-Andrich/was-mapa-dados
for i in $(seq 1 40); do n=$(gh run list -R $R -w "CMS gravar" -L 5 --json status --jq '[.[]|select(.status!="completed" and .status!="in_progress")]|length'); [ "$n" = 0 ] && break; sleep 12; done
[ -n "$1" ] && gh api -X POST repos/$R/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=ferramentas/cms/fila/$1" -f 'inputs[modo]=gravar' && echo "disparado $1"
if [ "$2" = fim ]; then sleep 8; for i in $(seq 1 40); do n=$(gh run list -R $R -w "CMS gravar" -L 5 --json status --jq '[.[]|select(.status!="completed")]|length'); [ "$n" = 0 ] && break; sleep 12; done; for i in $(gh run list -R $R -w "CMS gravar" -L 3 --json databaseId --jq '.[].databaseId'); do gh run view $i -R $R --log 2>/dev/null | grep -E "conferido|fim gravar" | cut -f3 | cut -c30-110 | awk '{c[$1" "$3]++} END{for(k in c)printf "%s:%d  ",k,c[k];print ""}'; done; fi
