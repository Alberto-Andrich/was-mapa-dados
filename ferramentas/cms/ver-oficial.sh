#!/bin/bash
# Mostra o que o público vê no domínio oficial (títulos, versão do teaser, desvio das páginas internas). Uso: antes e depois de publicar.
R=Alberto-Andrich/was-mapa-dados; T=$(date -u +%FT%TZ)
gh api -X POST repos/$R/actions/workflows/ver-fotos-html.yml/dispatches -f ref=main -f "inputs[paginas]=${*:-/x}"
sleep 12; for i in $(seq 30); do L=$(gh run list -R $R -w "Ver fotos no HTML" -L 3 --json databaseId,status,createdAt --jq "[.[]|select(.createdAt>=\"$T\")][0]|\"\(.databaseId) \(.status)\""); case "$L" in *completed*) break;; esac; sleep 5; done
gh run view ${L%% *} -R $R --log | cut -f3 | cut -c30- | grep -E '^OFICIAL|^LISTA'
