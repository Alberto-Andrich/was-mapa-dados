# Tribunal, lote 2: ligações de volta e correções (27/12/2026)
**Nada foi gravado nem enviado.** Pedido em `../LIGAR-DE-VOLTA-LOTE2.md`. Os 18 casos já estão no ar.

| Arquivo | O que é |
|---|---|
| `trocas.json` | 202 trocas em 31 páginas, 4 línguas: trecho de hoje e trecho novo. `{{caso}}` vira a ligação |
| `gerar.py` | confere e monta as filas do CMS. Para com erro se um trecho não existir ou aparecer mais de uma vez |
| `copia.py`, `paginas.json` | a cópia local para o ensaio: 22/12, mais o que foi gravado depois |
| `leitura/`, `ler.sh` | pedidos de leitura do CMS (modo teste, não muda nada) |
| `dados_v1.py` | refaz o espelho `v1/` e `ferramentas/` desta pasta a partir dos arquivos de agora e confere |

## Ordem
1. Pôr esta pasta no `main`.
2. `ferramentas/tribunal/lote2-correcoes/ler.sh` e depois `git pull`.
3. `python3 -B ferramentas/tribunal/lote2-correcoes/gerar.py montar $(for n in exploradores expedicoes descobertas destinos tribunal; do ls -t backup-webflow/cms-gravar/lote2-ler-$n-*.json.gz | head -1; done)`
   Escreve `ferramentas/cms/fila/tribunal-lote2-voltas-*.json` (5 arquivos). As linhas `LER` são só para uma pessoa olhar. Depois do `git pull` os horários dos arquivos podem ser iguais: se houver mais de uma leitura da mesma coleção, passar o nome da mais nova.
4. Pôr as filas no `main` e gravar uma por vez: `for n in exploradores expedicoes descobertas destinos tribunal; do ferramentas/cms/dispara.sh tribunal-lote2-voltas-$n.json fim; done`
5. Publicar só o espelho, conferir por amostragem, claro e escuro, e depois o oficial.
6. Dados: `python3 -B ferramentas/tribunal/lote2-correcoes/dados_v1.py` de novo (outros mexem nesses arquivos) e copiar: `cp -r ferramentas/tribunal/lote2-correcoes/{v1,ferramentas} .` (na raiz). Enviar ao `main`.
   Fazer **depois** do passo 4: `exploradores-2-*` é refeito todo dia às 6h20 com o resumo do CMS, e sem o resumo novo a troca volta atrás. `vida.json` vai junto pelo mesmo motivo.
7. Depois: refazer `v1/exploradores/cat-6` e `v1/sugestoes/wassugestoes08.json` (resumo de Speke; em Burton, só o francês). O índice da busca lê o CMS.

`gravar.py` só confere os trechos do corpo. `descricao-seo` e `resumo` (Speke; Burton em francês) vão inteiros: gravar no mesmo dia da leitura.

## Além do documento
- **Resumo de Speke** (cartão e Mapa da aventura): também dizia "descobriu… em 1862". O campo `t` do mapa vem daí, não de `fichas/`.
- **ld+json de Speke**: a descrição se repete dentro do corpo; trocada junto.
- **18 km** também em `n177`, `n315` e no texto longo de `x-scott`, na Linha do tempo.
- **Título cortado do Oates**: tem chave própria no francês, `fd5c744a` → `14199a1c`. `x-scott`: `58e5c0b1` → `fdf5f683`.
- **Gusmão**: "Era a prova de que o ar quente…" ficou logo depois do dia 5; na ordem do documento, cairia depois da carta do núncio. Na Linha do tempo e no globo a data agora diz "agosto de 1709" (campos `dl` e `per`, como `globo_tempo.py` faria).
- **Paradas de Wallace** (`rotas-paradas.json`): a frase sobre julho de 1858 foi mantida.

## Fontes conferidas em busca (27/12/2026)
- Yale: primeira remessa em março de 2011 ([Yale News](https://news.yale.edu/2015/06/04/peru-yale-partnership-future-machu-picchu-artifacts)).
- Wallace em Gilolo durante fevereiro de 1858 ([Beccaloni, Wallace Memorial Fund](https://wallacefund.myspecies.info/node/2562/revisions/6230/view)).
- Gusmão, dias 3 e 5, e a carta de Conti ([Pesquisa FAPESP](https://revistapesquisa.fapesp.br/proezas-de-um-padre-voador/)).
- Oates "em 16 de março ou pouco depois"; barraca a 79° 40’ S ([Headland, Polar Record](https://www.cambridge.org/core/journals/polar-record/article/abs/captain-scotts-last-camp-ross-ice-shelf/84D4D3674F9DE7200B98693B3E0DF8AC)). Com o depósito a 79° 29’, são 11 minutos de latitude: 20,4 km.
- 239 embarcados na relação do Archivo General de Indias ([Google Arts & Culture](https://artsandculture.google.com/asset/details-and-account-of-the-people-who-helped-magellan-discover-the-spice-islands/vgEB7qtwSBWoWw)).
- Speke ao norte sem Burton, agosto de 1858; Ripon em 28/7/1862 ([History Today](https://www.historytoday.com/archive/nile%E2%80%99s-source-discovered)).
- Livro de Messner de 2009 contra a subida de 1959 ([Montagna.tv](https://www.montagna.tv/10214/torre-maestri-non-arrivo-in-vetta-parola-di-messner/)).

## Ficou de fora
- **Próxima versão do Mapa da aventura e dos mini-mapas:** `mapa-rotas-v4.json` (`rotas[27].txt`), `mapa-paradas-v3.json` (`scott` parada 1; `pa-alfred-russel-wallace-0-0` e `pa-juan-sebastian-elcano-0-1`, parada 5), `i18n/dados-v8-{en,es,fr}.json` (a chave é a frase em português), e as mesmas frases de Wallace e Elcano dentro de `mini-mapa-v149`, `mini-mapa-aventureiros-v9` e `mini-mapa-destinos-v93`. `rotas-paradas.json` já sai com o texto novo.
- **Sem ligação ainda:** Perrengues `speke-beetle-ear` e `cherry-garrard-penguin-eggs` (o passo 2 já lê o texto deles); 7 livros da coluna "Também" e as páginas `/world/antarctica` e `/content/maps` (sem cópia do texto aqui).
- **Não liguei de propósito:** galeria de Valter Patrial e o caso Bonatti: nenhum fala do Cerro Torre, e a frase ficaria solta.
- **Conta 2:** ficha do Enrique (item 2.8). `ferramentas/tribunal/casos/voo.py` não foi tocado: a ligação para Gusmão entra só no CMS.
