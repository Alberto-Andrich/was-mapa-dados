#!/bin/bash
# REGRA (25/12/2026): teaser em DOIS envios. 1º o teaser-X.js/.css; só depois de abrir o .js no navegador, o worker/teaser-html.js. Juntos, a página chega antes do código e a contagem fica zerada (aconteceu às 10h10, 2 minutos).
# 27/12/2026: o repo passou a ter dois Workers (was-certificados, da Conta 2); olhar só o was-mapa-dados.
# Espera o Worker publicar o commit atual OU um mais novo que o contenha. Sai com erro se não terminar bem. SÓ publicar no Webflow depois de "PRONTO".
# 25/12/2026: pushes seguidos (robôs do CMS e do Plantão) fazem a Cloudflare pular commits; o conteúdo entra no build seguinte.
cd /home/claude/was-mapa-dados; h=$(git rev-parse ${1:-HEAD})
# commit que só mexe em ferramentas/, dossies/ ou backup não gera build: volta até o último que toca o que é servido (25/12)
while git diff --quiet $h~1 $h -- . ':!ferramentas' ':!dossies' ':!backup-webflow' 2>/dev/null; do h=$(git rev-parse $h~1); done
for i in $(seq 55); do git fetch -q origin main
  for c in $h $(git rev-list --reverse --ancestry-path $h..origin/main | head -20); do
    s=$(gh api repos/Alberto-Andrich/was-mapa-dados/commits/$c/check-runs --jq '.check_runs[]|select(.name=="Workers Builds: was-mapa-dados")|.status+" "+(.conclusion//"")')
    [ "$s" = "completed success" ] && { echo "PRONTO (${c:0:8})"; exit 0; }
  done; sleep 10; done; echo "NAO PRONTO: $s"; exit 1
