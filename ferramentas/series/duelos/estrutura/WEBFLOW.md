# Duelo de ideias: criar no Webflow (preparado em 28/12/2026)
**Nada foi criado, gravado, publicado nem enviado ao GitHub.** Mesmo caminho dos Encontros: o texto mora no Worker; o CMS guarda só endereço, título, SEO e cartão. Site `5c8fb586e1e6032286bcf1ef`. `<...>` = id que nasce num passo e entra nos seguintes.

## O que muda em relação aos Encontros
| | Encontros | Duelo de ideias |
|---|---|---|
| Endereço | `/encounters` | `/duel-of-ideas` |
| Coleção | 7 campos de texto | os mesmos 7. Lados, frases e fim ficam só na página do Worker: nada no site os lê do CMS |
| Entrada | cópia do fim do mundo | cópia da entrada dos Encontros, `6b317b7d564f46cadb4c9b90` |
| Etiqueta | 7 tipos | 3 finais |
| Página | texto corrido | dois lados, frase de cada um, "O que se conta errado", linha do tempo |
| og:image do modelo | não está no `webflow.json` deles | no `head`, ligada ao campo de texto, como no Tribunal |
| Ligação | outras séries | bloco com o Tribunal, nos dois sentidos |

## 0. Antes
1. Alberto escolhe o ícone (`icone/opcoes-icone.png`).
2. Os textos nas 4 línguas em `../textos/`, lidos por quem não escreveu.
3. **Fotos:** `imagens.json`, pronto em 28/12/2026, nas 4 línguas. Papéis: `abertura`, `a`, `b`, `corpo`. `pos` acerta o corte no retrato e no cartão. `casa` = arquivo nosso; `reserva` = foto usada enquanto a principal não chega. **O retrato só aparece se houver o dos dois lados:** hoje, Haeckel e Agassiz.
   - Pedir as de `FOTOS-A-PEDIR.txt` em "Fotos leves". Quando chegarem: `recorta.py` (corta o retrato de Muir; olhar), depois `--gera`. Muir x Pinchot ganha os retratos e o canal ganha foto grande, sem mexer em mais nada.
   - Não usar: Wegener com Villumsen (direitos em dúvida), "Jacques Cassini.png" (é o pai), Blount 1904 (pode não ser livre fora dos Estados Unidos).
4. **Mapas:** `mapas.json`, um por duelo, pronto. Fontes em `MAPAS-FONTES.md`.
5. `ORDEM` está posta; conferir `DATA` em `montar.py`.
6. Foto de compartilhamento da entrada: `og-entrada-1.0.0.jpg`, pronta em `v1-novos/series/duelos/`.
```
python3 -B ferramentas/series/duelos/estrutura/montar.py            # confere; tem de dizer OK
python3 -B ferramentas/series/duelos/estrutura/montar.py --gera     # páginas, css, js e webflow.json
python3 -B ferramentas/series/duelos/estrutura/porteiro/gera.py     # corpos.js, a partir do que está em worker/ na hora
MF=/tmp/mf PG=ferramentas/series/duelos/estrutura/v1-novos/series/duelos/ DUELO=<um slug> node ferramentas/series/duelos/estrutura/porteiro/teste.mjs   # "falhou 0"
```
Ligação para perfil que ainda não está no ar vira texto simples, com aviso. Quando o perfil entrar na busca, gerar versão nova.

## 1. Arquivos
1. `v1-novos/series/duelos/` → `v1/series/duelos/`. Conferir que lá ainda não há nada com o mesmo número. **E `v1-novos/leves-h/` → `v1/leves-h/`** (recortes e o desenho do canal, de `desenho-canal.svg`): sem eles, há foto quebrada em Haeckel, Wallace e Agassiz.
2. O ícone escolhido → `v1/icones-cabecalho/duelos-1.svg` (o nome final é este, mesmo se for a opção 2).
3. `git status` antes de enviar: `roda.sh` e `sobe.sh` levam trabalho dos outros.
4. `bash ferramentas/cms/espera-worker.sh` até PRONTO. **`worker/corpos.js` ainda não:** é o passo 6.

## 2. Coleção (`data_cms_tool`)
1. `create_collection`: `{"siteId":"5c8fb586e1e6032286bcf1ef","request":{"displayName":"Duelo de ideias","singularName":"Duelo","slug":"duel-of-ideas"}}` → `<COL>`. Se o plano recusar, parar e avisar o Alberto.
2. `create_collection_static_field`, um por vez, todos `PlainText`, `"isRequired":false`:

| displayName | slug que tem de sair |
|---|---|
| Chapéu | chapeu |
| Resumo | resumo |
| Título SEO | titulo-seo |
| Descrição SEO | descricao-seo |
| Quando | quando |
| Onde | onde |
| Foto de compartilhamento Worker | foto-de-compartilhamento-worker |

3. `get_collection_details`: conferir os 7 slugs, anotar `<F_NAME>`. **Sem campo de corpo e sem campo de imagem.**

## 3. Página modelo
Nasce com a coleção: `list_pages`, slug `detail_duel-of-ideas` → `<MOD>`. `get_all_elements` dá o Body.
1. `data_component_builder`, `append` no Body, nesta ordem: `WAS-MENU-TrigGER`, `WAS-MENU-HomeLink`, `WAS-MENU-TopBAR`, `WAS-MENU-MasterDIV`.
2. `data_element_builder`, `append` no Body, `return_element_info:true`, SEM ligação:
`{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Section"]},"children":[{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Container-A"]},"children":[{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Head-Div"]},"children":[{"type":"Heading","set_heading_level":{"heading_level":1},"set_style":{"style_names":["PG-AVEX-Head-Title"]},"set_text":{"text":"nome"}},{"type":"DOM","set_dom_config":{"dom_tag":"img"},"set_style":{"style_names":["ds-head-icon"]},"set_attributes":{"attributes":[{"name":"src","value":"https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/duelos-1.svg"},{"name":"alt","value":""}]}}]}]}]}`
3. No bloco de fora, `data_element_settings_tool` > `set_tag`, `static_value` = `header`. **É onde o texto entra:** o Worker procura `header.pg-avex-section`.
4. Componente `WAS-FOOTER` no fim.
5. H1: `set_settings`, chave `text`, `binding` = `{"source_type":"cms","collection_id":"<COL>","field_id":"<F_NAME>"}`.
6. Comparar com o modelo dos Encontros, `6b317b7d33d0dd7ce56afd44`: a árvore tem de ser igual. Se lá houver um bloco de estilo (`HtmlEmbed`) no Body, repetir.
7. `update_page_settings` em `<MOD>`:
`{"seo":{"title":"{{wf {\"path\":\"titulo-seo\",\"type\":\"PlainText\"\\} }}","description":"{{wf {\"path\":\"descricao-seo\",\"type\":\"PlainText\"\\} }}"},"openGraph":{"titleCopied":true,"descriptionCopied":true,"imageUrl":null}}`
8. `set_page_freeform_code`: `head` e `footer` de `webflow.json` > `modelo`. Ler antes o código do modelo dos Encontros: se a og:image deles estiver escrita de outro jeito, copiar o deles.

Não pôr mini-mapa, `espera-1.0.1.js` nem `wasassinatura`: já vêm no texto e no `duelos-1.0.0.js`.

## 4. Página de entrada (`webflow.json` > `entrada`)
1. `create_page` com `criar`, em rascunho → `<PAG>`. `get_all_elements`: conferir os ids. Esperado, por ser cópia de cópia: H1 `029b97b6-9ae0-93fe-d849-21645a9b14f9`, ícone `016438a0-a98f-994e-921a-f6ba1d5a5beb`. **Valem os lidos na hora.**
2. `set_text` do H1: "Duelo de ideias". Ícone: `set_attributes`, `src` = `.../v1/icones-cabecalho/duelos-1.svg`.
3. `set_page_freeform_code` com `head` e `footer`. **Conferir que não sobrou linha dos Encontros:** a cópia pode trazer o código deles.
4. en, es, fr: `update_page_settings` (`localeId`, `title`, `seo`) e `update_static_content` no H1.

## 5. Itens e fila
1. `create_collection_items` com `webflow.json` > `criar_itens`: todas as línguas, `isDraft:true`, só nome e slug. Uma chamada só.
2. `ids.json` nesta pasta: `{"colecao":"<COL>","<slug>":"<id>", ...}`.
3. `python3 -B ferramentas/series/duelos/estrutura/montar.py --fila=1` → `fila/duelos-1.json`, com os mesmos campos de `encontros-1.json` (comparei). Copiar para `ferramentas/cms/fila/`.
4. Enviar e `bash ferramentas/cms/dispara.sh duelos-1.json fim`. Esperado: 4 "conferido igual" por duelo. A gravação tira os itens do rascunho.

## 6. Publicar
1. Entrada: `draft:false`. Publicar **só o espelho**. Lá quem põe o texto é o `duelos-1.0.0.js`.
2. Olhar a entrada e 2 duelos: claro e escuro, 1440 e 390, pt e fr. Um H1 só, ícone no quadrado, dois lados alinhados, rostos inteiros, mapa abrindo.
3. Com o sim do Alberto, nesta ordem: publicar o oficial; rodar `porteiro/gera.py` de novo (o arquivo do Worker muda); `porteiro/corpos.js` → `worker/corpos.js`; enviar e esperar o Worker. O bloco no Tribunal liga nesse último passo e aponta para páginas que já têm de existir. Entre um e outro, o texto dos duelos aparece pelo script.
4. Conferir no código-fonte do oficial: `was-duelos` uma vez; em um caso do Tribunal, `was-duelos-volta` uma vez, depois do texto.

## O bloco no Tribunal da História
- **Duelo → Tribunal:** "No Tribunal da História", no fim de cada duelo e da entrada. Usa a frase e o caso que o próprio texto traz em "Para ir mais longe"; completa pela tabela `PAR` de `montar.py`.
- **Tribunal → Duelo (proposta):** "No Duelo de ideias", depois do texto de cada um dos 20 casos e depois da lista da entrada, com até 3 duelos. Primeiro os que ligam para aquele caso. São arquivos `volta-<caso>-1.0.0-<língua>.html`, com o estilo dentro.
- **Não mexe no CMS nem no modelo do Tribunal.** Quem põe é o `corpos.js`, por isso só aparece no oficial, não no espelho.
- Conta com `#casos` na entrada e `.w-richtext` no caso. Testei numa página simulada: conferir na de verdade.
- Caso novo do Tribunal: gerar versão nova, senão ele fica sem o bloco (a página continua normal).

## Presença nos outros lugares (não mexi em nenhum)
| Lugar | O que fazer | Quando |
|---|---|---|
| Menu | versão nova sobre a que estiver no ar (hoje `menu-3.69.js`): `['Duelo de ideias','/duel-of-ideas',1]` em Histórias > Séries, junto do Tribunal, nas 4 línguas | com a entrada no oficial |
| Busca, índice | entra sozinho pelo sitemap a cada 3 horas. Para já: "Índice da busca" com `forcar` = `/duel-of-ideas` | depois do ar |
| Busca, nome da seção | `wasbusca-1.1.7.js` = 1.1.6 + `'duel-of-ideas': [['Duelo de ideias','Duel of Ideas','Duelo de ideas','Duel d’idées'],'rep',1.0]`. **Os Encontros também faltam ali** e devem cair em "A WAS": pôr os dois | idem |
| Sitemap | automático no Webflow. Conferir entrada e itens nas 4 línguas | depois do ar |
| RSS | `ferramentas/rss/gerar.mjs`, lista `TIPO`: `'duel-of-ideas': 'historia'`. **`encounters` também não está lá**, então os Encontros ficam fora do RSS: pôr os dois | antes de o índice ler as páginas |
| Home | faixa como a dos Encontros (3 com foto, 6 só texto). Pede 9 duelos; temos 6. Molde: `ferramentas/home-encontros-2026-12-28/`. Pede o sim do Alberto | no lote 2 |
| Teaser | uma linha na próxima versão, como o Tribunal | se o Alberto quiser |
| Entradas das outras séries | "Outras séries": pôr o Duelo na próxima versão dos Encontros | próxima versão |
| Perfis e guias | ligação de volta em Wegener, Muir, Wallace, Yosemite, Chimborazo, Rovaniemi e nos perfis novos | depois do ar |
| Registro | uma linha por página em `ENTRADAS-NO-SITE.md` | no dia |

Nenhum destes precisa de foto ou arquivo no CDN do Webflow.

## Versão nova
Texto, foto ou mapa mudou depois do ar: `VER` e `DATA` em `montar.py` (e em `DATAS` o dia dos antigos), `--gera`, subir, trocar o número no `head` e no `footer` do modelo e da entrada e nas **duas** linhas do `corpos.js` (`SERIES` e `VOLTA`). Nunca regravar arquivo publicado. `olha.py` também tem o número.

## Desfazer
- **Só o bloco no Tribunal:** tirar a linha de `VOLTA`, deixando `const VOLTA = {};`.
- **A série:** tirar `'duel-of-ideas'` de `SERIES` e o bloco de `VOLTA`; entrada em rascunho; `unpublish_collection_items`; menu, busca e RSS de volta. Não apagar a coleção: vazia, ela não aparece no site. Os arquivos em `v1/` podem ficar.

## Ver e testar aqui
```
sh ferramentas/series/duelos/estrutura/teste/gera.sh
MAPA=1 python3 -B ferramentas/series/duelos/estrutura/olha.py ferramentas/series/duelos/estrutura/teste/saida /tmp/fotos teste-haeckel-maclay
MF=/tmp/mf node ferramentas/series/duelos/estrutura/porteiro/teste.mjs
```
Rascunho só em português: `montar.py --gera --linguas=pt --sai=/tmp/reais`, depois `olha.py /tmp/reais /tmp/fotos <slug>`.

**Medido em página simulada** (classes do Webflow lidas em 24/12, tema 1.1.45): 1440 e 390, claro e escuro, em pt; en, es e fr no claro. Menor contraste 5,19; nada sai da tela; os dois lados começam na mesma linha. O site não abre deste ambiente: cabeçalho, menu e cartões de verdade só serão vistos no espelho.
