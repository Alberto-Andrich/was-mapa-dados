# Pessoas das reportagens, 29/12/2026
Nada foi gravado no Webflow nem publicado, e nada fora desta pasta mudou.

| Arquivo | O que é |
|---|---|
| LEVANTAMENTO.md | quem já está no site, quem falta, explorador, mestre ou citação |
| MESTRES.md | proposta da página, 42 nomes |
| origem/*.txt | os 12 textos, 4 línguas em linhas seguidas (pt, en, es, fr). **Corrigir aqui** |
| *.py | os 12 perfis no molde de exploradores-duelos-d (`P = {...}`), gerados |
| FONTES.md, FOTOS.md, FOTOS-A-PEDIR.txt | fontes, fotos, as 3 que faltam |
| fila/exploradores-pessoas-1.json e -2.json | 40 itens (10 perfis) e 8 itens (Kimeu e Mary Leakey) no formato do "CMS gravar", com marcador `ID:slug` no lugar do id |
| fila/criar-lote.json | nome e slug dos 12, para criar os rascunhos |

## Refazer, na raiz do repositório
```
P=ferramentas/pessoas-das-reportagens-2026-12-29
python3 -B $P/montar_perfis.py     # origem/*.txt -> *.py
python3 -B $P/conferir.py          # tem de dizer "sem erros"
python3 -B $P/gerar_fila.py        # fila/ e lista-commons.txt; com ids.json preenchido, põe os ids
```

**Para publicar: PRONTO.md.** Segunda leitura: LEITURA.md. Correções de outras páginas: CORRECOES.md.
