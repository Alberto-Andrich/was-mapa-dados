# WASlives em /lives (27/12/2026)

PROPOSTA. Nada foi aplicado no Webflow, no menu nem no worker.
Acervo das conversas ao vivo de 2020: 104 conversas, 156 vídeos. Só texto e links: nenhuma foto de pessoa, nenhum player, script ou imagem do Instagram.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/lives/lives-1.0.0.json` | dados públicos (13 KB comprimido), 4 línguas |
| `v1/lives/lives-1.0.0.js` | busca, categoria, ordem, "Mostrar mais" de 12 em 12, âncora (`/lives#id`) |
| `v1/lives/lives-1.0.0.css` | estilo, tema claro e escuro |
| `html-pt.html`, `html-en.html`, `html-es.html`, `html-fr.html` | o embed de cada língua, já com as 12 primeiras conversas e os dados estruturados |
| `seo.json` | título, descrição e H1 nas 4 línguas |
| `montar.py` | refaz tudo a partir do acervo, que fica fora do repo. Para se achar travessão, endereço fora do índice da busca, título ou descrição longos, embed com mais de 50.000 caracteres |

Campos do JSON. `pessoas`: `n` nomes, `i` perfil do Instagram, `q` quem é, `u` página no portal. `lives`: `id`, `d` data, `p` códigos dos vídeos em ordem, `c` convidados, `a` quem apresenta, `t` tema, `k` categoria, `g` guia, `l` língua (só quando não é português).
Quem aparece com @ ainda não teve o nome confirmado. Sem tema conhecido, a página diz só "Conversa com Fulano".

## Aplicar
1. **Subir os 3 arquivos de `v1/lives/`** e conferir se abrem em `https://was-mapa-dados.albertoandrich.workers.dev/v1/lives/`. Só depois mexer no Webflow.
2. **Criar a página.** `data_pages_write_tool` > `create_page`: título `WASlives`, slug `lives`, cópia de Mistérios sem Resposta (`6b2ce9ed36a23c8c19255c08`), em rascunho. É o mesmo caminho do Tribunal (`ferramentas/tribunal/APLICAR.md`, passo 5). NÃO TESTADO com esta página.
3. **Limpar a cópia.** Ficam: menu, cabeçalho com o H1 (`029b97b6-9ae0-93fe-d849-21645a9b14f9`, texto `WASlives`) e rodapé. Tirar: a seção `#inicio`, a seção `#casos` com as listas e o bloco "Antes da sua viagem". Conferir os ids com `get_all_elements` antes de apagar.
   Tirar também o código próprio da página copiada: `series-*.css` e o `og:image` no head, `series-*.js` no footer. Com o `series` na página, o endereço `/lives` não é reconhecido e nada quebra, mas é peso à toa.
4. **Pôr o embed**, um HTML Embed logo depois do cabeçalho. Duas formas:
   - **A, recomendada:** 4 embeds, cada um visível só na sua língua (Designer: Locale > embed > Element settings > Visibility).
   - **B, se a visibilidade por língua não funcionar:** os 4 embeds na página, todos visíveis. O CSS mostra só o da língua e o JS apaga os outros (testado). Ponto fraco: cada página leva o texto das 4 línguas no código.
5. **SEO** nas 4 línguas, por `seo.json`. Open Graph copiando título e descrição. Imagem de compartilhamento: a padrão da WAS, até haver uma própria.
6. **Publicar só o espelho.** Conferir 4 línguas, claro e escuro, 1440 e 390: um H1, uma língua só, 12 conversas, busca por "Everest" (7 resultados) e um vídeo de cada tipo abrindo no Instagram. Depois, oficial.
7. **Menu**, só com a página no ar: versão nova (`menu-3.65.js`, se a no ar for a 3.64). Em Acervo > Para ver, trocar `['Vídeos','']` por `['Vídeos','/lives']`. "Vídeos" já tem tradução.
8. **Endereços antigos**, só com a página no ar. Em `worker/porteiro.js`, lista `VELHOS`, trocar a linha de `waslives` por estas duas (testadas no node), nesta ordem:
```js
  [/^waslives\/(de-bicicleta-no-tajiquistao|nos-himalaias-de-bicicleta|observando-baleias|na-natureza-selvagem-do-alaska)(?:-parte-\d)?$/, m => '/lives#' + { d: '2020-05-22-isra', n: '2020-06-15-olintoerafaela', o: '2020-06-04-danibaleia', a: '2020-06-26-sobrevivernoalaska' }[/alaska/.test(m[1]) ? 'a' : m[1][0]]],
  [/^(?:waslives(?:\/[a-z0-9-]+)?|(?:conteudo|content)\/(?:canal-was|was-channel))$/, () => '/lives'],
```
   Ficam em 302. Conferir `/waslives/observando-baleias-parte-1`, `/en/waslives/x` e `/conteudo/canal-was`.
9. **Busca:** rodar o "Índice da busca" com `forcar` = `/lives`.
10. **Ligações:** a notícia do Histórico "WAS inova com lives" e o programa WASlives em "O que fazemos" ganham um link para `/lives`. Hoje o programa aponta para a notícia.

## Desfazer
Página em rascunho (ou despublicar); menu de volta para a versão anterior; no `porteiro.js`, voltar a linha única, que manda para `/historico-de-atividades/was-inova-com-lives-inspiradoras-conectando-e-promovendo-a-aventura-responsavel`. Os arquivos de `v1/lives/` podem ficar.

## Mudar depois
Arquivo publicado não se edita. Nome confirmado, conversa nova ou retirada: corrigir o acervo, rodar `montar.py` com a versão trocada para 1.0.1 (nomes dos arquivos em `montar.py` e o nome do JSON dentro do JS) e colar de novo os 4 embeds.
Os totais ("+100", "mais de 100") saem da contagem.

## SEO e dados estruturados
`CollectionPage` com `ItemList`: total de conversas e as 12 primeiras. Sem `VideoObject`: o Google pede miniatura, que não temos sem copiar imagem do Instagram.

| | Título (até 65) | Descrição (até 160) |
|---|---|---|
| pt | WASlives: mais de 100 conversas de aventura de 2020 \| WAS | Montanha, mar, bicicleta, trilhas e conservação: as gravações das conversas ao vivo da WAS em 2020, com busca por nome e por assunto. |
| en | WASlives: over 100 adventure conversations from 2020 \| WAS | Mountains, sea, cycling, trails and conservation: recordings of the live conversations the WAS held in 2020, searchable by name and subject. |
| es | WASlives: más de 100 conversaciones de aventura de 2020 \| WAS | Montaña, mar, bicicleta, senderos y conservación: las grabaciones de las conversaciones en vivo de la WAS en 2020, con búsqueda por nombre y tema. |
| fr | WASlives : plus de 100 conversations d’aventure de 2020 \| WAS | Montagne, mer, vélo, sentiers et conservation : les enregistrements des conversations en direct de la WAS en 2020, par nom et par thème. |

## Conferido
Chromium local, página simulada: 1440, 820, 390 e 320, claro e escuro, 4 línguas por amostra, três casos com o `tema-1.1.44.js` de verdade. As 104 conversas abertas de uma vez: menor contraste 6,86, alvos de 44 px ou mais, sem rolagem lateral, sem id repetido, nenhum pedido ao Instagram. Sem JavaScript aparecem 12 conversas e o link do Instagram da WAS. Se o JSON falhar, as 12 continuam, com aviso. Endereços internos conferidos no índice da busca.
As classes começam com `wlv-`, e não `wl-`: o tema do portal já usa `.wl-m` no menu de línguas, e o cartão quebrava no claro.

**Não conferido:** a página real no Webflow; os links do Instagram um a um; leitor de tela; en, es e fr por outra pessoa.
