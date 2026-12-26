# perfil-livros 1.0.6, autores na língua da página e margem dos perfis no celular (26/12/2026)
**Nada foi publicado.** Nenhum arquivo já enviado foi mexido.

## Arquivos novos e onde trocar
| Arquivo | Onde | integrity |
|---|---|---|
| `v1/livros/perfil-livros-1.0.6.js` | rodapé do modelo **Aventureiros**, no lugar de `perfil-livros-1.0.5.js` | `sha384-+zPJCitlsDgDlsInXXkUUICB2Ig2NVNMoLnW9AwpXrOpWJpjd0wdQgu4XOX+qcTL` |
| `v1/mini/mini-mapa-aventureiros-v2.js` | mesmo rodapé, no lugar de `mini-mapa-aventureiros-v1.js` | `sha384-5GnD6GhSaHq7BNZ3e6BhYvP6mAAL46vOpdp3Wz6WJxDgM0086AHpUpeLeAtuRBij` |
| `v1/livros/autores-lingua-1.0.0.js` (2 KB) | **só se o CMS for demorar:** uma linha no rodapé do site | `sha384-1iCyXTwMyXaQqvFUu5dZYHVMTCer1L3Jyg/H1C8scAQ7WSPeHvmnTE9QRu6YmWSd` |

Com `integrity`, juntar `crossorigin="anonymous"`. Ordem: enviar ao GitHub, esperar a Cloudflare, trocar o rodapé, publicar só no espelho.
Ver no espelho: Carolina Schrappe (1400 px, abrir no escuro e passar para o claro) e Marcos Palhares num celular de verdade, esperando o mapa carregar.
Desfazer: voltar a 1.0.5 e à v1 do mapa; tirar a linha do autores-lingua.

## 1. "e" entre autores
**Quantos:** o repo só tem o autor de 54 dos 506 livros. Nesses 54, 5 têm dois autores ligados por "e", e 4 têm erro em alguma língua. **O total dos 506 não foi contado.** Para contar, salvar a resposta de `/v1/cms/livros-bib-1.json?l=en` num arquivo e rodar `node teste-autores.mjs arquivo.json en` (depois `es` e `fr`): lista o que muda e o que fica com "e", para ler um a um.

**Onde o autor aparece** (sempre o campo `autor-es`, que já é separado por língua):
| Lugar | De onde vem | 1.0.6 | autores-lingua |
|---|---|---|---|
| "Para ler" e "Livros de" dos aventureiros | Worker | sim | sim |
| As mesmas faixas dos exploradores e das reportagens | Worker ou CMS | não | sim |
| Biblioteca | CMS | não | sim |
| Página do livro | CMS | não | sim |
| Livros da home | Worker | não | sim |
| Mosaico de fotos | não mostra autor | | |

**Regra:** troca só quando depois do "e" vem nome e sobrenome. "Costa e Silva" e "Costa e Silva Neto" ficam. Espanhol: "e" antes de som de i (Irene, Hilda, Yves), "y" no resto. "e outros" também muda. Limite: um nome como "João Costa e Souza Lima" seria tomado por duas pessoas; por isso ler a lista antes.

**Recomendação:** corrigir o `autor-es` de en, es e fr no CMS. Conserta tudo de uma vez, também para o Google, sem script. O português não muda, então "Livros de <nome>" continua achando o autor.

**Mudança no CMS (só lista, nada gravado):**
| Livro | Línguas | Fica |
|---|---|---|
| `my-life-at-the-limit` | en (visto no site); conferir es, fr | Reinhold Messner and / y / et Thomas Hüetlin |
| `two-sides-of-the-moon` | conferir en, es, fr | David Scott and / y / et Alexei Leonov |
| `o-povo-de-luzia` | en, es, fr | Walter Alves Neves and / y / et Luís Beethoven Piló |
| `niede-guidon-a-arqueologa-da-humanidade` | en, es, fr | Valeska Zanello and / y / et Ana Míriam Wuensch (illustrations by / ilustraciones de / illustrations de Maria Clara Palma) |
| `una-isi-kayawa` | fr | Agostinho Manduca Mateus Ika Muru et le peuple Huni Kuin du fleuve Jordão |
| `mundo-por-terra` | fr | já está no lote 15 (Roy Rudnick et Michelle Weiss); conferir se foi gravado |

## 2. Faixa com um livro e troca de tema
- **Um livro:** o cartão ficava solto no meio (a regra `was-livros-centro` do tema centraliza). Agora, de 768 px para cima, é um cartão deitado, na mesma largura e margem do título: capa à esquerda, texto à direita. No celular nada muda. Vale também para "Livros de <nome>".
- **Escuro para claro:** o tema marca cada peça pela cor que viu primeiro. Aberto no escuro, o cartão tem a cor da faixa e ficava transparente no claro, com o texto e o "Sobre o livro" em outra cor. Agora as cores são fixas no claro.
- As faixas dos exploradores e das reportagens usam o mesmo modelo de cartão e devem ter o mesmo defeito. Não testei nem mexi.

## 3. Marcos Palhares: não é só ao estreitar, e não é só a Linha do tempo
**Visto no espelho, abrindo já em 500 px** (pt e en): a página abre certa e, quando o mapa vai carregar, **todo o texto e as fotos** colam nas bordas. A Linha do tempo é onde mais aparece. A 760 e 800 px está certo.

**Causa:** `mini-mapa-aventureiros-v1.js` (e a v74 antes dela), função `sangra`. Até 600 px o mapa ganha a largura da tela, sem compensar. Isso estica a coluna do perfil, que é centrada, e a margem de 20 px sai da tela. Reproduzido aqui com os mesmos números. Que a coluna seja centrada no Webflow é dedução: explica tudo o que se viu, mas o CSS de lá não está no repo.

**Alcance:** o código vale para todo perfil de aventureiro com mapa. No espelho vi só o Marcos; na Carolina não desci até o mapa carregar.

**Conserto (v2):** o mapa continua de borda a borda, com margem que compensa a largura. E, se o mapa não carregar, some também a faixa escura vazia da ficha, que ficava no lugar. Os dados são os da v1.
O mesmo código está em `mini-mapa-v142.js`, `mini-mapa-v143.js` e no mapa dos destinos. Se a coluna desses modelos não for centrada, não há defeito. Conferir um explorador a 500 px.

## Achado fora da tarefa
Marcos Palhares, seção "O fundo do mar": a legenda diz "Pela janela do submergível", mas a foto é de uma pessoa em ruínas no deserto (arquivo `5cf5bfa01931d99362e4fb40`). Trocar a foto ou a legenda e o alt, nas 4 línguas.

## Testes
- `teste-106.py`: scripts reais; claro, escuro e troca; 390, 500, 800 e 1400 px; 4 línguas. Título e cartão alinhados, contraste mínimo 5,7, troca igual a abrir no claro. Mapa a 390 e 500, claro e escuro, com ele carregando e com ele falhando, e mudando a janela 1400, 500, 390, 360, 500, 1400. O último ajuste foi só no mapa; depois dele repeti só a parte do mapa.
- `teste-autores.mjs` (regra) e `teste-autores-pagina.py` (nas páginas): tudo certo.
- **Não testado:** os arquivos novos no Webflow; o mapa desenhado de verdade (aqui ele para em "Carregando", já no tamanho final); celular real. Capas e a maioria dos autores são substitutos, e o CSS do Webflow é imitado.
