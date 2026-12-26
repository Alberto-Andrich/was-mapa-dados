#!/bin/bash
# Testa a proposta sem rede e sem mexer no repo. Uso, na raiz: MF=/tmp/mf bash ferramentas/uma-foto/caiaque-vs-lava/testes/roda.sh
set -u; R=$(pwd); D=$R/ferramentas/uma-foto/caiaque-vs-lava; T=$(mktemp -d); export MF=${MF:-/tmp/mf}; F=0
mkdir -p $T/v1 $T/ferramentas; cp -r $R/worker $T/worker; cp $D/porteiro/porteiro.js $T/worker/porteiro.js
for x in home busca; do ln -s $R/v1/$x $T/v1/$x; done; ln -s $R/backup-webflow $T/backup-webflow; ln -s $R/ferramentas/seo-2026-12-26 $T/ferramentas/seo-2026-12-26; cd $T
# o índice da busca de hoje não tem a história: entra uma cópia com ela, para o antes e depois a experimentar nas 4 línguas
rm v1/busca; mkdir v1/busca; node -e "const f=require('fs'),d=JSON.parse(f.readFileSync('$R/v1/busca/indice.json'));d.teste=['/historias/caiaque-vs-lava'];f.writeFileSync('v1/busca/indice.json',JSON.stringify(d))"
echo "== antes e depois: só /historias/caiaque-vs-lava pode mudar"; node $R/ferramentas/robos/teste_antes_depois.mjs $R/worker/porteiro.js '^/((en|es|fr)/)?historias/caiaque-vs-lava$' | tail -4; [ ${PIPESTATUS[0]} = 0 ] || F=1
rm -r v1/busca; ln -s $R/v1/busca v1/busca
echo "== decisões, com a história de volta"; node $D/testes/decisoes_teste.mjs worker/porteiro.js | tail -5; [ ${PIPESTATUS[0]} = 0 ] || F=1
echo "== SEO"; node $D/testes/seo_teste.mjs worker/porteiro.js | tail -5; [ ${PIPESTATUS[0]} = 0 ] || F=1
cd $R; rm -rf $T
echo "== busca"; python3 -I - $D/busca/gerar_indice.py <<'P' || F=1
import re, sys
l = next(x for x in open(sys.argv[1], encoding='utf-8') if x.startswith('EXCL')); exec(l)
assert not EXCL.match('/historias/caiaque-vs-lava') and EXCL.match('/historias/escoltado-no-iemen') and EXCL.match('/historias/um-amigo-na-fronteira') and EXCL.match('/world/itineraries'); print('ok: a história entra na busca; as outras duas seguem fora')
P
[ $F = 0 ] && echo TUDO CERTO || { echo HOUVE FALHA; exit 1; }
