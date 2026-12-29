# Pessoas das reportagens, 29/12/2026
Nada foi gravado no Webflow nem publicado, e nada fora desta pasta mudou.

| Arquivo | O que é |
|---|---|
| LEVANTAMENTO.md | quem já está no site, quem falta, explorador, mestre ou citação |
| MESTRES.md | proposta da página, 42 nomes |
| origem/*.txt | os 12 textos, 4 línguas em linhas seguidas (pt, en, es, fr). **Corrigir aqui** |
| *.py | os 12 perfis no molde de exploradores-duelos-d (`P = {...}`), gerados |
| FONTES.md, FOTOS.md, lista-commons.txt | fontes, fotos, nomes para a fila de fotos leves |
| fila/exploradores-pessoas-1.json | 48 itens (12 x 4) no formato do "CMS gravar", com marcador `ID:slug` no lugar do id |
| fila/criar-lote.json | nome e slug dos 12, para criar os rascunhos |

## Refazer, na raiz do repositório
```
P=ferramentas/pessoas-das-reportagens-2026-12-29
python3 -B $P/montar_perfis.py     # origem/*.txt -> *.py
python3 -B $P/conferir.py          # tem de dizer "sem erros"
python3 -B $P/gerar_fila.py        # fila/ e lista-commons.txt; com ids.json preenchido, põe os ids
```

## Falta antes de gravar
1. **Segunda leitura** por outra pessoa, nas 4 línguas (LEITURA.md com PODE, como nos lotes anteriores). O `montar.py` dos 23 recusa perfil sem isso.
2. **Fotos:** conferir licença e imagem dos 18 arquivos novos, baixar, fazer o cartão 3:2 sem cortar cabeça (FOTOS.md).
3. Criar os 12 rascunhos e preencher `ids.json`.
4. **Mini-mapa** interativo: os pontos estão em `mapa.spec` de cada .py. O corpo já usa o desenho neutro de reserva.
5. Categorias, Mapa dos exploradores, Neste dia, Linha do tempo e guias nos dois sentidos, como no LEIA.md dos 23. Guias ligados na fila: Everest, Mont Blanc e Salvador. Faltam os ids de Ngorongoro (Mary Leakey) e do nordeste da Groenlândia (Jennifer Clack).
6. Pôr os links dos 12 nas reportagens.

**Subir juntos:** Kimeu e Mary Leakey; Price e Brown. Um aponta para o outro.

## Tamanho
Os textos são mais curtos que os do lote dos duelos: as seções somam de 270 a 420 palavras por língua, contra 720 a 790. Todas as outras partes do molde estão lá. Dá para alongar os que o Alberto preferir.
