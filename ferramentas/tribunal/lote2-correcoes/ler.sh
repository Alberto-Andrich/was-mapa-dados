#!/bin/bash
# Lê o texto ATUAL do CMS pelo GitHub Actions (CMS gravar, modo TESTE: não muda nada). Uma leitura por vez: o grupo "cms-gravar" só guarda uma na espera.
# Antes: os arquivos de leitura/ precisam estar no main. Depois: git pull e gerar.py montar.
R=Alberto-Andrich/was-mapa-dados; P=ferramentas/tribunal/lote2-correcoes/leitura
for n in exploradores expedicoes descobertas destinos tribunal perrengues; do
  for i in $(seq 60); do p=$(gh run list -R $R -w "CMS gravar" -L 8 --json status --jq '[.[]|select(.status!="completed")]|length'); [ "$p" = 0 ] && break; sleep 10; done
  T=$(date -u +%FT%TZ)
  gh api -X POST repos/$R/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f "inputs[arquivo]=$P/lote2-ler-$n.json" -f 'inputs[modo]=teste' || exit 1
  sleep 10; L=; for i in $(seq 90); do L=$(gh run list -R $R -w "CMS gravar" -L 5 --json status,conclusion,createdAt --jq "[.[]|select(.createdAt>=\"$T\")][-1]|\"\(.status) \(.conclusion)\""); case "$L" in completed*) break;; esac; sleep 8; done
  echo "$n: $L"; [ "$L" = "completed success" ] || exit 1
done
