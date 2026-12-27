#!/bin/bash
# Ensaio da virada. Na raiz do repositório: bash ferramentas/ensaio-abertura-2026-12-27/roda.sh
# 1º: o Worker de hoje. 2º: uma cópia em /tmp com os remendos que ainda não estão no ar. Não muda nada no repositório, não usa rede. Precisa do miniflare 4 em MF (padrão /tmp/mf).
export MF=${MF:-/tmp/mf}; R=$(pwd); D=$R/ferramentas/ensaio-abertura-2026-12-27; limpo() { grep -vE '^\s+at |^\s*$|workerd|stack:|MF-' ; }
echo "##### Worker de hoje"; for t in 1_virada 2_cache_e_teaser_aberto 3_webflow_ruim 4_escondidas_e_desvios; do echo "== $t"; node $D/$t.mjs 2>&1 | limpo; done
T=$(mktemp -d); cp -r $R/worker $T/; for p in $D/[123]-*.patch; do (cd $T && patch -p1 -s --dry-run -i $p >/dev/null 2>&1 && patch -p1 -s -i $p && echo "aplicado na cópia: $(basename $p)" || echo "NÃO encaixou (já aplicado, ou o porteiro mudou): $(basename $p)"); done
echo "##### cópia com os remendos"; export WORKER=$T/worker; for t in 1_virada 2_cache_e_teaser_aberto 3_webflow_ruim 4_escondidas_e_desvios 5_remendos; do echo "== $t"; node $D/$t.mjs 2>&1 | limpo; done
echo "##### testes antigos, contra a cópia com os remendos"; for x in robos teaser; do mkdir -p $T/ferramentas; cp -r $R/ferramentas/$x $T/ferramentas/; done; for x in v1 backup-webflow; do ln -s $R/$x $T/$x; done
cd $T; node ferramentas/robos/copia_teste.mjs; H=$(printf ensaio | sha256sum | cut -d' ' -f1); cp worker/porteiro.js p.js; sed -i "s/const HASH = '[0-9a-f]\{64\}'/const HASH = '$H'/" worker/porteiro.js; node ferramentas/teaser/porteiro_teste.mjs ensaio; cp p.js worker/porteiro.js
for t in decisoes-2026-12-25/testes/decisoes_teste.mjs seo-2026-12-26/testes/seo_teste.mjs; do echo "== $t"; (cd $R && node ferramentas/$t $T/worker/porteiro.js 2>&1 | limpo | tail -4); done # seo_teste: 2 falhas já conhecidas (edital de 2022 no índice da busca)
cd $R; rm -rf $T
