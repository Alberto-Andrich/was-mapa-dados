#!/bin/bash
# Todos os testes do RSS e os de sempre do porteiro, em cópias dentro de /tmp. Não mexe no repo. Uso, na raiz do repo: MF=/tmp/mf bash ferramentas/rss-2026-12-26/testes/roda.sh
set -u; R=$(pwd); D=$R/ferramentas/rss-2026-12-26; export MF=${MF:-/tmp/mf}; F=0; T=$(mktemp -d /tmp/rss-XXXXXX); C=$T/copia
echo "== monta a cópia e gera os dados com o índice de hoje"; bash "$D/testes/copia.sh" "$C" && cd "$C" && node ferramentas/rss/gerar.mjs || exit 1
echo "== RSS no Worker"; node "$D/testes/rss_teste.mjs" "$T/saida" || F=1
echo "== XML"; python3 -I "$D/testes/xml_teste.py" "$T/saida" || F=1; if command -v xmllint >/dev/null; then xmllint --noout "$T"/saida/*.xml && echo "xmllint: certo" || F=1; fi
echo "== gerador e index.js"; node "$D/testes/gerador_teste.mjs" || F=1
echo "== testes de sempre do porteiro, com o porteiro novo"
mkdir -p "$T/repo/ferramentas"; for x in v1 backup-webflow; do ln -s "$R/$x" "$T/repo/$x"; done; cp -r "$C/worker" "$T/repo/worker"; for x in robos teaser decisoes-2026-12-25 seo-2026-12-26; do cp -r "$R/ferramentas/$x" "$T/repo/ferramentas/"; done
cp "$C/worker/porteiro.js" "$T/repo/ferramentas/seo-2026-12-26/porteiro/porteiro.js"
echo "-- o porteiro de hoje contra o novo, sem o módulo do RSS: nenhuma diferença"; cd "$T/repo"; S=$(node ferramentas/robos/teste_antes_depois.mjs "$R/worker/porteiro.js" '^$' | tail -3); echo "$S"; grep -q 'mudaram 0 erros 0 ' <<< "$S" || F=1
S=$(bash ferramentas/seo-2026-12-26/testes/roda.sh 2>&1); echo "$S" | grep -E '^(ok|passou|iguais|TUDO|HOUVE|FALHOU|pedidos)|falhas' | cut -c1-200; grep -q 'TUDO CERTO' <<< "$S" || F=1
cd "$R"; rm -rf "$T"; [ $F = 0 ] && echo TUDO CERTO || echo HOUVE FALHA; exit $F
