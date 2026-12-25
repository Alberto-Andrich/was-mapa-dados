#!/bin/bash
# Roda os testes de sempre e os novos contra a CÓPIA do porteiro, numa pasta temporária. Não mexe no repo. Uso, na raiz: MF=/tmp/mf bash ferramentas/seo-2026-12-26/testes/roda.sh
set -u; R=$(pwd); D=$R/ferramentas/seo-2026-12-26; T=$(mktemp -d); export MF=${MF:-/tmp/mf}; F=0
mkdir -p $T/v1 $T/ferramentas; cp -r $R/worker $T/worker; cp $D/porteiro/porteiro.js $T/worker/porteiro.js
for x in busca home; do ln -s $R/v1/$x $T/v1/$x; done; ln -s $R/backup-webflow $T/backup-webflow
for x in robos teaser decisoes-2026-12-25 seo-2026-12-26; do cp -r $R/ferramentas/$x $T/ferramentas/; done; cd $T
echo "== antes e depois: nenhuma página de hoje pode mudar (o ^\$ não casa com nada)"; node ferramentas/robos/teste_antes_depois.mjs $R/worker/porteiro.js '^$' | tail -4 || F=1
echo "== cópia na borda"; node ferramentas/robos/copia_teste.mjs || F=1
echo "== H1, teste de sempre: 7 falhas ESPERADAS (só porque a página sem foto ganhou a foto padrão)"; node ferramentas/robos/h1_teste.mjs worker/porteiro.js | tail -1
echo "== H1, teste ajustado (desconta só essa etiqueta)"; node ferramentas/seo-2026-12-26/testes/h1_teste.mjs worker/porteiro.js || F=1
echo "== decisões de 25/12"; node ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs worker/porteiro.js | tail -6; [ ${PIPESTATUS[0]} = 0 ] || F=1
echo "== teaser, link secreto e abertura, com chave de ensaio"
H=$(printf ensaio | sha256sum | cut -d' ' -f1); sed "s/const HASH = '[0-9a-f]\{64\}'/const HASH = '$H'/" -i worker/porteiro.js; node ferramentas/teaser/porteiro_teste.mjs ensaio
cp $D/porteiro/porteiro.js worker/porteiro.js
echo "== SEO de 26/12"; node ferramentas/seo-2026-12-26/testes/seo_teste.mjs worker/porteiro.js || F=1
cd $R; rm -rf $T; [ $F = 0 ] && echo TUDO CERTO || echo HOUVE FALHA
