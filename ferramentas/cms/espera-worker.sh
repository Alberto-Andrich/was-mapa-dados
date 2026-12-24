#!/bin/bash
# Espera o Worker publicar o commit atual. Sai com erro se não terminar bem. SÓ publicar no Webflow depois de "PRONTO".
cd /home/claude/was-mapa-dados; h=$(git rev-parse ${1:-HEAD})
for i in $(seq 55); do s=$(gh api repos/Alberto-Andrich/was-mapa-dados/commits/$h/check-runs --jq '.check_runs[]|select(.name|startswith("Workers"))|.status+" "+(.conclusion//"")'); [ "$s" = "completed success" ] && { echo PRONTO; exit 0; }; sleep 10; done; echo "NAO PRONTO: $s"; exit 1
