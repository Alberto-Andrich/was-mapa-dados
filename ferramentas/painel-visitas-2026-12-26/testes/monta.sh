#!/bin/sh
# Monta em /tmp o Worker como está no repositório e confere o pacote sem enviar nada. Uso: sh ferramentas/painel-visitas-2026-12-26/testes/monta.sh
set -e
R=$(cd "$(dirname "$0")/../../.." && pwd); T=${PAINEL_TMP:-/tmp/painel-dev}; mkdir -p "$T"; cd "$T"
[ -d node_modules/wrangler ] || { npm init -y >/dev/null; npm i wrangler miniflare4@npm:miniflare@4 >/dev/null; }
rm -rf saida pacote; mkdir -p saida/v1/x saida/worker; cp "$R"/worker/* saida/worker/; cp "$R/wrangler.jsonc" saida/; echo oi > saida/v1/x/a.txt
cd saida; HOME=$T WRANGLER_SEND_METRICS=false WRANGLER_HIDE_BANNER=true ../node_modules/.bin/wrangler deploy --dry-run --outdir "$T/pacote"
