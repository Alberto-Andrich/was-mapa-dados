# "Dos primeiros elementos às estrelas: a origem do universo": como publicar (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço: `/world/from-the-first-elements-to-the-stars`, igual nas 4 línguas.
**Falta a leitura de um astrônomo ou físico.** O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `fontes.json` | as 53 fontes |
| `FOTOS.txt` | as 11 fotos: arquivo exato no Commons, crédito, licença, chave |
| `publicar/` | corpo das 4 línguas (com dados estruturados), css, js, foto de compartilhamento |
| `montagem/montar.py` | gera `publicar/`. `rotulos.py`: SEO, legendas, mapa, cartões, data. `info.py`: os 3 infográficos |
| `montagem/criar-pagina.json` | título, SEO, head, footer e línguas da página |
| `montagem/olha.py` | página simulada, com o tema de verdade |

## 1. Fotos (antes de tudo)
Oito das 11 ainda não existem na versão leve; as outras três só têm a de 1600.
```
cat ferramentas/reportagens/primeiros-elementos-2026-12-28/montagem/lista-leves.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800`. Conferir as 11 na página. Foto que faltar no ar some sozinha, com a legenda.

## 2. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/primeiros-elementos-2026-12-28/montagem/montar.py
mkdir -p v1/reportagens/primeiros-elementos && cp ferramentas/reportagens/primeiros-elementos-2026-12-28/publicar/* v1/reportagens/primeiros-elementos/
```
Tem de dizer OK nas 4 línguas. Subir e esperar o Worker. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 3. Página no Webflow
Copiar a de "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`: `criar`, `h1` (conferir o id do elemento na cópia), `head`, `footer` e `linguas`. O head e o footer da cópia têm de ser **trocados**, não somados. Não registrar mapa nem assinatura: já vêm no corpo.

## 4. Corpo no código da página (busca)
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/from-the-first-elements-to-the-stars': ['was-primeiros-elementos', '/v1/reportagens/primeiros-elementos/corpo-1.1.0-']
```
Vale no domínio oficial. No espelho, o script busca o corpo.

## 5. Depois do ar
Menu "Conhecimento": trocar o "em breve" pelo endereço. "Índice da busca" com o endereço novo; data em `ferramentas/rss/datas.json`.

## Desfazer
Página em rascunho e tirar a linha de `CORPOS`. Os arquivos podem ficar.

## Para o especialista olhar primeiro
1. **Primeiras estrelas:** a Nasa fala em 200 milhões de anos sem estrelas; Jennifer Johnson, em 100 milhões. O texto dá as duas.
2. **Hebe (18/12/2026):** notícia de dez dias. O texto diz "a melhor explicação" e que nenhuma estrela foi vista sozinha.
3. **Carbono:** a tabela da Nasa põe as estrelas menores; Henry e colegas (2001), as grandes, com mais de 90%.
4. **Massa para explodir:** 7, 8 ou de 8 a 10 sóis, conforme a página da Nasa. Usamos 8.
5. **Antena da Austrália (2018):** a equipe indiana diz que refutou; a Scientific American diz que o quadro ficou confuso.
6. **Hess, 1912:** o CERN Courier dá 5.350 m; o CERN, 5.300. O texto diz "mais de 5.300".
7. **Tabela dos elementos:** lida a olho na imagem da Nasa, elemento por elemento.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o `tema-1.1.46.js`: sem rolagem lateral, sem texto sobre texto nos infográficos, contraste mínimo de 5,13 no texto em HTML, um H1. Ligações internas conferidas em `v1/busca/indice.json`. As telas usam quadro cinza no lugar das oito fotos.
**Não conferido:** a página real no Webflow; o relevo de satélite do mapa (sem rede aqui); as fotos já no tamanho leve; leitor de tela; leitura por falante nativo.
Parte das fontes foi lida em resumo automático ou no trecho da busca, não no original inteiro. Quem revisar deve abrir as páginas.
No mapa, o ponto do IceCube está a 85° sul: em 89,5° ele não aparecia.

## Versão 1.1.0 (29/12/2026): a regra de ouro
Entrou o bloco "Quem esteve lá" e "Lugares desta história" antes de "Leia também", uma linha dele no índice, links nos primeiros nomes do texto e fontes novas (agora são 59, as do bloco com `cap` 10). Dados em `montagem/ouro_dados.py`; guia em `../REGRA-DE-OURO.md`; pessoas sem página em `../PESSOAS-SEM-PAGINA.md`.
`publicar/` traz os arquivos 1.1.0 e os retratos (`retrato-*-1.1.0.webp`), ao lado dos 1.0.0. **Ao publicar:** copiar os 1.1.0 para `v1/`, trocar para `corpo-1.1.0-` em `worker/corpos.js` e usar o `head` e o `footer` novos de `montagem/criar-pagina.json`.
As fontes novas foram lidas no trecho que a busca mostra, não na página inteira.
