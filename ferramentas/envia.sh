#!/bin/bash
# envia.sh "msg" arquivos... : commit só destes, junta o remoto por merge (sem mexer nos arquivos abertos dos assistentes) e push
cd /home/claude/was-mapa-dados; m="$1"; shift
case " $* " in *v1/plantao/notas.json*) python3 ferramentas/plantao/sem-foto.py || exit 1;; esac  # 28/12/2026: nenhuma nota do Plantão sem imagem
[ $# -gt 0 ] && { git add -- "$@" && git commit -qm "$m" -- "$@"; }
for k in 1 2 3 4; do git fetch -q origin main; git merge -q --no-edit origin/main || { echo MERGE-FALHOU; git status -sb | head; exit 1; }; git push -q origin HEAD:main && break; done
git fetch -q origin main; git status -sb | head -1; git log --oneline -1
