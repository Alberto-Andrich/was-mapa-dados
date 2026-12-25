#!/bin/bash
# Roda os testes existentes e os novos contra a CÓPIA do porteiro, numa pasta temporária. Não mexe no repo. Uso, na raiz: MF=/tmp/mf bash ferramentas/decisoes-2026-12-25/testes/roda.sh
set -u; R=$(pwd); D=$R/ferramentas/decisoes-2026-12-25; T=$(mktemp -d); export MF=${MF:-/tmp/mf}
mkdir -p $T/v1/busca; cp -r $R/worker $T/worker; cp $D/porteiro/porteiro.js $T/worker/porteiro.js; cp $R/v1/busca/indice.json $T/v1/busca/; ln -s $R/ferramentas $T/ferramentas-real; ln -s $R/backup-webflow $T/backup-webflow
mkdir -p $T/ferramentas; cp -r $R/ferramentas/robos $R/ferramentas/teaser $T/ferramentas/; cp -r $D $T/ferramentas/decisoes; cd $T
echo "== antes e depois (só os endereços da decisão podem mudar)"
node ferramentas/robos/teste_antes_depois.mjs $R/worker/porteiro.js '^/((en|es|fr)/)?(historias/(um-amigo-na-fronteira|caiaque-vs-lava|escoltado-no-iemen)|world/itineraries)$' | tail -5
echo "== cópia na borda"; node ferramentas/robos/copia_teste.mjs
echo "== H1, teste de hoje com o porteiro de hoje (referência)"; node ferramentas/robos/h1_teste.mjs $R/worker/porteiro.js
echo "== H1, teste de hoje com a cópia: 9 falhas ESPERADAS (2 de /world/itineraries, que agora desvia; 7 porque o HTML de maio tem o ícone do Facebook)"; node ferramentas/robos/h1_teste.mjs worker/porteiro.js | tail -1
echo "== H1, teste ajustado (sem itineraries, descontando só o ícone)"; node ferramentas/decisoes/testes/h1_teste.mjs worker/porteiro.js
echo "== teaser, link secreto e abertura (porteiro_teste, com chave de ensaio)"
H=$(printf ensaio | sha256sum | cut -d' ' -f1); sed "s/const HASH = '[0-9a-f]\{64\}'/const HASH = '$H'/" -i worker/porteiro.js; node ferramentas/teaser/porteiro_teste.mjs ensaio
cp $D/porteiro/porteiro.js worker/porteiro.js
echo "== decisões de 25/12"; node ferramentas/decisoes/testes/decisoes_teste.mjs worker/porteiro.js
cd $R; rm -rf $T
