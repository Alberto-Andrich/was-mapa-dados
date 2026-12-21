# Leva 5 de redirecionamentos 301 (21/12/2026, chat 67): /servicos/burocracia

## O problema
A regra genérica `/(.*)/burocracia(.*) → /%1/travel-requirements%2` (feita para /en, /es, /fr) também pega `/servicos/burocracia` e manda para `/servicos/travel-requirements`, que não existe (404). A página certa é `/travel-requirements`.

## A correção
`redirects-2026-12-21-leva5.csv` = leva 4 (825 regras) + 4 regras novas, postas ANTES das genéricas (a 1ª regra que casa vence):

```
/servicos/burocracia(.*),/travel-requirements%1
/en/servicos/burocracia(.*),/en/travel-requirements%1
/es/servicos/burocracia(.*),/es/travel-requirements%1
/fr/servicos/burocracia(.*),/fr/travel-requirements%1
```

A API de redirecionamentos do Webflow só funciona no plano Enterprise (testado às 10h00: recusado), então a troca é no painel, pelo Alberto, no computador.

## Passo a passo (Alberto, no computador)
1. Baixe o arquivo `redirects-2026-12-21-leva5.csv` desta pasta no GitHub (botão "Download raw file").
2. No Webflow, abra o site WAS → engrenagem **Site settings** → aba **Publishing** → seção **301 redirects**.
3. **Antes de apagar:** clique em **Export** (ou tire um print da lista) e guarde o arquivo; é o backup.
4. Clique em **Delete all** e confirme.
5. Clique em **Import**, escolha `redirects-2026-12-21-leva5.csv` (tem cabeçalho `source,target`) e confirme. Devem aparecer 829 regras.
6. Clique em **Save changes**.
7. **NÃO clique no botão azul Publish.** Avise o Claude: ele publica só o espelho (was-mirror.webflow.io) e testa.

## Teste depois (Claude)
- `/servicos/burocracia` → `/travel-requirements`
- `/en/servicos/burocracia` → `/en/travel-requirements`
- `/burocracia-nepal` → `/travel-requirements-nepal` (regra antiga continua certa)
- `/en/burocracia` → `/en/travel-requirements`

Desfazer: Delete all + Import do `redirects-2026-12-20-leva4.csv`.
