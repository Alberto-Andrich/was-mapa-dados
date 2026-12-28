#!/bin/bash
# Prova da proteção: Worker de hoje x Worker com os 3 remendos. Na raiz do repositório: bash ferramentas/protecao-abertura-2026-12-28/testes/roda.sh
# Trabalha numa cópia em /tmp: não muda nada no repositório e não usa a internet. Precisa do miniflare 4 em MF (padrão /tmp/mf); as telas pedem Chrome e Playwright para Python. Cerca de 5 minutos.
export MF=${MF:-/tmp/mf}; R=$(pwd); P=$R/ferramentas/protecao-abertura-2026-12-28; E=$R/ferramentas/ensaio-abertura-2026-12-27; T=$(mktemp -d); limpo() { grep -vE '^\s+at |^\s*$|workerd|stack:|MF-'; }
[ -d worker ] && [ -d "$P/patches" ] || { echo "rode na raiz do repositório"; exit 1; }
cp -r worker $T/hoje; mkdir $T/r; cp -r worker $T/r/; cd $T/r; git init -q
for p in $P/patches/*.patch; do git apply --check $p && git apply $p && echo "encaixou: $(basename $p)" || { echo "NÃO ENCAIXOU: $(basename $p). O worker mudou; refazer o remendo."; exit 1; }; done
echo "arquivos mudados: $(diff -rq $T/hoje worker | grep -oE '[a-z-]+\.js' | sort -u | tr '\n' ' ')"; for f in worker/*.js; do node --check $f || exit 1; done
ENTRE() { for t in "$@"; do echo "== $(basename $t)"; WORKER=$W node $t 2>&1 | limpo; done; }
echo "##### HOJE, sem os remendos"; W=$T/hoje; ENTRE $E/1_virada.mjs $E/2_cache_e_teaser_aberto.mjs $E/3_webflow_ruim.mjs $E/4_escondidas_e_desvios.mjs
echo "##### NOVO, com os remendos"; W=$T/r/worker; ENTRE $E/[1-5]_*.mjs $P/testes/6_espera.mjs
echo "== 7_hoje_x_novo.mjs"; HOJE=$T/hoje WORKER=$W node $P/testes/7_hoje_x_novo.mjs 2>&1 | limpo
echo "== telas"; WORKER=$W node $P/testes/telas.mjs $T/telas && python3 $P/testes/telas.py $T/telas $R
echo "##### testes antigos do ensaio (cópia, teaser, decisões, SEO), hoje x novo"
mkdir $T/r/ferramentas; cp -r $R/ferramentas/{robos,teaser} $T/r/ferramentas/; ln -s $R/v1 $R/backup-webflow $T/r/; H=$(printf ensaio | sha256sum | cut -d' ' -f1)
for v in hoje novo; do [ $v = hoje ] && O=$T/hoje || O=$W.guardado; [ -d $W.guardado ] || cp -r $W $W.guardado; rm -rf $W; cp -r $O $W; echo "-- $v"; node ferramentas/robos/copia_teste.mjs; sed -i "s/const HASH = '[0-9a-f]\{64\}'/const HASH = '$H'/" worker/porteiro.js; node ferramentas/teaser/porteiro_teste.mjs ensaio | tail -1
  for t in decisoes-2026-12-25/testes/decisoes_teste.mjs seo-2026-12-26/testes/seo_teste.mjs; do echo "$(basename $t): $(cd $R && node ferramentas/$t $O/porteiro.js 2>&1 | limpo | tail -3 | tr '\n' ' ')"; done; done
cd $R; rm -rf $T
