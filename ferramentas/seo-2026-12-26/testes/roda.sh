#!/bin/bash
# Roda os testes de sempre e os novos contra a CÓPIA do porteiro, numa pasta temporária. Não mexe no repo. Uso, na raiz: MF=/tmp/mf bash ferramentas/seo-2026-12-26/testes/roda.sh
set -u; R=$(pwd); D=$R/ferramentas/seo-2026-12-26; T=$(mktemp -d); export MF=${MF:-/tmp/mf}; F=0
mkdir -p $T/v1 $T/ferramentas; cp -r $R/worker $T/worker; cp $D/porteiro/porteiro.js $T/worker/porteiro.js
for x in busca home; do ln -s $R/v1/$x $T/v1/$x; done; ln -s $R/backup-webflow $T/backup-webflow
for x in robos teaser decisoes-2026-12-25 seo-2026-12-26; do cp -r $R/ferramentas/$x $T/ferramentas/; done; cd $T
echo "== antes e depois: 1 diferença ESPERADA, a entrada / aberta, que o navegador deixa de guardar; nenhuma outra (o ^\$ não casa com nada)"; S=$(node ferramentas/robos/teste_antes_depois.mjs $R/worker/porteiro.js '^$' | tail -8); echo "$S"; [ "$(grep -c 'mudou\|devia' <<< "$S")" = 1 ] && grep -qx 'mudou sem dever aberto /' <<< "$S" && grep -q 'mudaram 0 erros 1 ' <<< "$S" || F=1
echo "== cópia na borda"; node ferramentas/robos/copia_teste.mjs || F=1
echo "== H1, teste de sempre: 7 falhas ESPERADAS (só porque a página sem foto ganhou a foto padrão)"; node ferramentas/robos/h1_teste.mjs worker/porteiro.js | tail -1
echo "== H1, teste ajustado (desconta só essa etiqueta)"; node ferramentas/seo-2026-12-26/testes/h1_teste.mjs worker/porteiro.js || F=1
echo "== decisões de 25/12"; node ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs worker/porteiro.js | tail -6; [ ${PIPESTATUS[0]} = 0 ] || F=1
echo "== teaser, link secreto e abertura, com chave de ensaio"
H=$(printf ensaio | sha256sum | cut -d' ' -f1); sed "s/const HASH = '[0-9a-f]\{64\}'/const HASH = '$H'/" -i worker/porteiro.js; S=$(node ferramentas/teaser/porteiro_teste.mjs ensaio); echo "$S"; grep -q 'falhou 0$' <<< "$S" || F=1
cp $D/porteiro/porteiro.js worker/porteiro.js
echo "== SEO de 26/12"; node ferramentas/seo-2026-12-26/testes/seo_teste.mjs worker/porteiro.js || F=1
cd $R; rm -rf $T
echo "== língua por país: tabela contra o CLDR, e todos os países no porteiro"; node $D/lingua/dados.mjs || F=1; node $D/testes/lingua_teste.mjs || F=1
echo "== 157 fichas da equipe só com o nome: fora do Google, abertas às pessoas, e nenhuma outra página"; node $D/testes/fichas_teste.mjs || F=1
echo "== segunda leitura: hoje contra o novo, em 5 horas ao redor da abertura (1 minuto)"; node $D/testes/segunda_leitura.mjs || F=1
echo "== terceira leitura: casos estranhos, rede de proteção e tempo"; node $D/testes/terceira_leitura.mjs || F=1
[ $F = 0 ] && echo TUDO CERTO || echo HOUVE FALHA
