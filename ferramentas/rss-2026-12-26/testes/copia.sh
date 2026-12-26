#!/bin/bash
# Cria uma cópia do repo em $1 com as propostas já aplicadas (o que é grande entra por atalho). Uso, na raiz do repo: bash ferramentas/rss-2026-12-26/testes/copia.sh /tmp/rss-copia
set -eu; R=$(pwd); D=$R/ferramentas/rss-2026-12-26; T=$1; rm -rf "$T"; mkdir -p "$T/v1" "$T/ferramentas/rss" "$T/ferramentas/servicos"
cp -r "$R/worker" "$T/worker"; cp "$D"/worker/*.js "$T/worker/"; for x in "$R"/v1/*; do [ "$(basename "$x")" = busca ] || ln -s "$x" "$T/v1/"; done; cp -r "$R/v1/busca" "$T/v1/busca"
cp -r "$R/ferramentas/servicos/quando" "$T/ferramentas/servicos/"; cp "$D"/rss/gerar.mjs "$D"/rss/datas.json "$T/ferramentas/rss/"; ln -s "$R/backup-webflow" "$T/backup-webflow"
