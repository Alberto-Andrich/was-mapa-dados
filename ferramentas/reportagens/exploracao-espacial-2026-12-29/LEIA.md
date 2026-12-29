# "Da pipa ao foguete que volta": como publicar (29/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço proposto: `/world/the-exploration-of-space`, igual nas 4 línguas.
**Falta a leitura de um astrônomo** (`FALTA-ESPECIALISTA.md`). O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json`; `{F}`, `{T}`, `{I}` são os selos fato, em teste e só teoria |
| `fontes.json`, `FONTES.md` | as 147 fontes; afirmação por afirmação |
| `FOTOS.txt`, `lista-commons.txt` | as 15 fotos com crédito e licença; só os nomes, para o robô |
| `PESSOAS.md`, `FALTA-ESPECIALISTA.md` | quem é citado e quem falta criar; o que conferir |
| `publicar/` | corpo das 4 línguas, css, js, foto de compartilhamento |
| `montagem/` | `montar.py` gera `publicar/`; `info.py`, os 6 infográficos; `rotulos.py`, SEO, legendas, mapa, "Quem esteve lá" e "Lugares desta história"; `contas.py`, as contas; `fontes_md.py` refaz `FONTES.md`; `olha.py`, os testes |

## 1. Antes: as três reportagens irmãs
O texto liga para `/world/physics-and-mathematics-of-travel`, `/world/from-the-first-elements-to-the-stars` e `/world/the-origin-of-life`. Elas têm de estar no ar antes, ou as ligações dão erro.

## 2. Fotos
Ver "já no repositório" em `FOTOS.txt`: a maioria falta na versão leve.
```
cat ferramentas/reportagens/exploracao-espacial-2026-12-29/lista-commons.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800` em `v1/leves-h`. Foto que faltar no ar some sozinha, com a legenda.

## 3. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/exploracao-espacial-2026-12-29/montagem/montar.py
mkdir -p v1/reportagens/exploracao-espacial && cp ferramentas/reportagens/exploracao-espacial-2026-12-29/publicar/* v1/reportagens/exploracao-espacial/
```
Tem de dizer OK nas 4 línguas. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 4. Página no Webflow
Como nas irmãs: copiar "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`. O head e o footer da cópia têm de ser **trocados**, não somados.

## 5. Corpo no código da página
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/the-exploration-of-space': ['was-exploracao-espacial', '/v1/reportagens/exploracao-espacial/corpo-1.0.0-']
```

## 6. Depois do ar
Menu "Conhecimento", "Índice da busca" e data em `ferramentas/rss/datas.json`. **Desfazer:** página em rascunho e tirar a linha de `CORPOS`.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o tema de verdade: sem rolagem lateral da página, sem texto sobre texto nos infográficos, contraste mínimo de 5,44 no texto em HTML, um H1. Filtro e setas testados em francês. Vistos com os olhos: página inteira em português (1280 escuro e 390 claro, antes do bloco "Quem esteve lá"), esse bloco em francês, infográficos em português, dois em francês e o mapa.
**Não conferido:** a página real no Webflow; as fotos no tamanho leve (nos testes, as que faltam são quadros cinza); o relevo do mapa; leitor de tela; leitura por falante nativo. Houve segunda leitura em 29/12/2026, com correções: `SEGUNDA-LEITURA.md`. Inglês e espanhol já foram vistos com os olhos.
O pedido era de duas fontes por fato central. Alguns ainda têm uma só: a tabela 1 de `FONTES.md` mostra quais.
