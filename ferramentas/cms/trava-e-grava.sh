#!/bin/bash
# Uso: bash trava-e-grava.sh fila1.json fila2.json ... (nomes em ferramentas/cms/fila/, já no GitHub). Para cada uma: teste, trava, e só com PODE GRAVAR grava e confere. Para na primeira que falhar se PARA=1.
cd /home/claude/was-mapa-dados; R=Alberto-Andrich/was-mapa-dados
roda(){ # fila modo -> espera a execução desta chamada
  git cat-file -e origin/main:ferramentas/cms/fila/$1 || { echo "$1: não está no GitHub"; return 1; }
  T=$(date -u +%FT%TZ); gh api -X POST repos/$R/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=ferramentas/cms/fila/$1" -f "inputs[modo]=$2" || return 1
  sleep 8; for i in $(seq 1 120); do L=$(gh run list -R $R -w "CMS gravar" -L 8 --json databaseId,status,conclusion,createdAt --jq "[.[]|select(.createdAt>=\"$T\")]|last|\"\(.databaseId) \(.status) \(.conclusion)\""); case "$L" in *completed*) break;; esac; sleep 8; done
  echo "$1 $2: $L"; ID=${L%% *}; [[ "$L" == *success ]]; }
for f in "$@"; do n=${f%.json}
  if roda $f teste; then
    for k in 1 2 3; do git fetch -q origin main && git merge -q --no-edit origin/main && break; sleep 5; done
    b=$(git log -1 --format= --name-only -- "backup-webflow/cms-gravar/$n-[0-9][0-9][0-9][0-9].json.gz" | tail -1)
    [ -f "$b" ] || { echo "$f: sem cópia do teste"; [ "$PARA" ] && exit 1; continue; }
    if python3 -B ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/$f $b; then roda $f gravar; gh run view $ID -R $R --log 2>/dev/null | grep -E "conferido|NADA|fim gravar" | cut -f3 | cut -c30-140; else echo "$f: NÃO GRAVADA"; [ "$PARA" ] && exit 1; fi
  else gh run view $ID -R $R --log 2>/dev/null | grep -E "NADA|Error|falta" | cut -f3 | cut -c30-260 | head -5; echo "$f: teste falhou"; [ "$PARA" ] && exit 1; fi
done; echo FIM
