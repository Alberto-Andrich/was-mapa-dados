#!/bin/bash
# uso: sobe.sh "mensagem" fila1.json fila2.json...
cd /home/claude/was-mapa-dados; m="$1"; shift
git add -A; git commit -qm "$m"; git pull -q --rebase origin main && git push -q origin HEAD:main; git status -sb | head -1
for f in "$@"; do gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=ferramentas/cms/fila/$f" -f 'inputs[modo]=gravar'; echo "disparado $f"; done
