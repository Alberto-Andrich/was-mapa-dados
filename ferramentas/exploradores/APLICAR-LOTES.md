# Publicar lotes de Grandes exploradores (preparado em 24/12/2026)

Os perfis vêm de `ferramentas/destinos/conta2/exploradores/<nome>.py` e **não são alterados**. Tudo passa por `lote.py`. Nada foi aplicado: sem commit, sem gravação no Webflow, sem publicação.

Site `5c8fb586e1e6032286bcf1ef`. Coleção `6b0837c0a87db1ef502abe95`. Modelo do perfil `6b0837c0a87db1ef502abea0`. Rodar tudo na raiz do repositório, com `python3 -B`.

## Uma vez só (antes do primeiro lote)

### A. Campo novo
Hoje o perfil só conhece a foto do Webflow (`foto-principal`). `data_cms_tool` > `create_collection_static_field`, coleção dos exploradores:
`{"type":"PlainText","displayName":"Foto de compartilhamento Worker","isRequired":false,"helpText":"Endereço v1/leves-h do Worker (-1600.webp). Só perfil sem Foto principal."}`
Conferir que o slug saiu `foto-de-compartilhamento-worker` (o mesmo de Destinos, livros e séries). Anotar o id: `CAMPO`. **Sem o campo, a fila dá erro.**

### B. Imagem de compartilhamento
`data_scripts_tool` > `set_page_freeform_code`, página do modelo, location `head` (lido hoje: vazio). É a linha que já funciona em Destinos:
```html
<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\} }}">
```
Nos 246 perfis antigos sai uma segunda etiqueta vazia, depois da boa. Destinos já funciona assim.

### C. Listas e cartões
| Lugar | Hoje, sem Foto principal | Conserto |
|---|---|---|
| Home (5 sorteados e Destaque do dia) e perfis que passam do nº 200 no índice | o Worker tira o perfil da lista | `git apply ferramentas/exploradores/worker-index.patch` |
| Índice /world/great-explorers ("Últimos publicados" e "Explore por país") | cartão com foto quebrada | script registrado `gpcomplemento` 1.0.1 → **1.0.2** |
| Destinos, "Exploradores que passaram por aqui" | cartão sem foto | atributo `data-foto` + `explorador-foto-1.0.0.js` |
| 11 páginas de categoria | lê `v1/exploradores/cat/*.json` | nada: o JSON novo já traz a foto do Worker |
| Corpo do perfil | a foto já é endereço do Worker | nada |

Scripts (`register_hosted_script`, depois `add_page_script` em `footer`; nunca `set_page_scripts`):
- `gpcomplemento` 1.0.2, `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/gp-complemento-1.0.2.js`, `sha384-BVV9QLaLUSEBaOce/riBd4XxlPGJi+d2rB5I3gKvNilbW4N+CnADPx9rZ+mHHfoG`. Página `6b06eba4a94eb08bc36d10e3`.
- `exploradorfoto` 1.0.0, `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/explorador-foto-1.0.0.js`, `sha384-Zdf4tlWRjH6xuL2tSXZRFpxgnRcsm+BHYQSnertP7JpYGJvn+DMhHBBzqD9rgjJH`. Página `6b0837c91c01a8c7356ac753` (modelo Destinos).

Atributo, com `set_settings` (a chave troca a lista inteira; por isso o atributo de hoje vai junto). Página `6b0837c91c01a8c7356ac753`, elemento `e0bd4003-8252-6251-8a39-e39127085743`, chave `attributes`:
**ATENÇÃO: esta chamada troca a lista INTEIRA de atributos. Ler antes (get_settings) e repetir todos, inclusive `data-xc-slug` (campo Slug, ed2453e7011bf0b444bcfd575954bf40): sem ele o cartão fica sem link. Aconteceu em 24/12, corrigido às 14h30.**
`[{"name_static":"data-xc-slug","value_binding":{"source_type":"cms","collection_id":"6b0837c0a87db1ef502abe95","field_id":"ed2453e7011bf0b444bcfd575954bf40"}},{"name_static":"data-xc-base","value_static":"/explorers/"},{"name_static":"data-foto","value_binding":{"source_type":"cms","collection_id":"6b0837c0a87db1ef502abe95","field_id":"CAMPO"}}]`

Os scripts só podem ser registrados depois que o Worker servir os dois arquivos (passo 2).

### D. Ícone do quadrado vermelho
Nada a criar no modelo. O ícone já é ligado ao campo `icone-do-cabecalho`, e a fila põe o da categoria principal com o **id de um arquivo que já está no CMS** (nenhum arquivo novo). Polos, Montanhas, Aviação, Oceanos e Desertos têm o seu. Selvas (Mexía) e Rios (Sampaio) usam o de expedição, porque o próprio nunca foi guardado com id. Se algum voltar vazio, o CSS `icones-cabecalho-1.0.0.css`, que já está no head do site, põe a bússola: o quadrado nunca fica vazio.

## A cada lote

1. **Configurar** `lotes/lote<N>.json` (copiar o `lote1.json`): `data`, `perfis` (só os de "Prontos e conferidos"), `ligar` (links entre perfis do lote), `lugares` e `livros` (ids do CMS; em `livros_ids.tem`, o valor atual de `exploradores-ligados`), `variantes` (outros nomes), `nome_cms` (nome que também é lugar), `datas`.
   `python3 -B ferramentas/exploradores/lote.py <N>`. O programa para se faltar segunda leitura, 3 fontes, uma língua, uma foto, ou se um link não existir no site. Depois olhar os mapas (`rsvg-convert -w 900 arquivo.svg -o x.png`).
2. **Fotos.** No lote 1:
   ```
   grep -v '^#' ferramentas/exploradores/fotos-lote-2026-12-24.txt | grep . >> ferramentas/fotos-leves/commons-capas-2.txt
   ```
   (ver antes se o arquivo termina em quebra de linha). Commit e push com mapas, scripts, patch, fotos e mini mapa. O workflow "Fotos leves" baixa e faz o commit dele. `git pull` e `lote.py <N> fotos`: nenhuma pode dizer FALTA. **Abrir as 32 fotos** e comparar com a descrição (campo `alt` do `.py`).
   Borda preta (Workman e Bird, segunda foto): pôr uma linha em `commons-recortes.txt` (`Arquivo.jpg | x0,y0,x1,y1 | chave-nova`), depois `"chaves": {"bird": {"sec": "chave-nova"}}` no lote e rodar de novo. Só serve para a segunda foto: o recorte não gera a cópia de 800 que os cartões usam.
3. **Criar os itens** de `lotes/criar-lote<N>.json`: `create_collection_items`, com `fieldData` = nome e slug, `isDraft: true` e as 4 línguas em `cmsLocaleIds`: `64deae2f4b5dc28b318084c2`, `6b084c5316d65d07bf2c66dc`, `6b084c5316d65d07bf2c66dd`, `6b0db0cbbd280a2da6c9d11f`. São 64 variantes (limite da API: 100 por chamada). Montar `ids.json`: `{"ada-blackjack":{"id":"..."}, ...}`.
4. **Pôr os ids:** `lote.py <N> ids ids.json`. Troca os marcadores `ID:<slug>` nas filas e cria as dos livros e a leitura dos destinos. Fila com marcador é recusada pela API: não grava nada.
5. **Push e gravar**, uma por vez: `bash ferramentas/cms/dispara.sh exploradores-lote1.json fim`, depois `exploradores-lote1-2.json`, `exploradores-lote1-livros.json`. A gravação tira do rascunho: só fazer com as fotos no Worker.
6. **Destinos (mão dupla).** Workflow "CMS gravar" com `modo=teste` em `exploradores-lote1-lugares-ler.json` e `-ler-2.json` (só lê). `git pull`, `lote.py <N> lugares`, push e gravar `exploradores-lote1-lugares.json` e `-lugares-2.json`. A lista atual é mantida e o novo é somado. Fazer tudo seguido, para ninguém mudar o destino no meio.
7. **Categorias:** `python3 ferramentas/exploradores/categorias/gerar_cat.py ferramentas/exploradores/categorias/base-2026-12-24-lote1.json`.
8. **Datas e nomes:** `lote.py <N> datas`. Põe o link no Neste dia (5 datas) e na Linha do tempo (2) e os outros nomes em `v1/links/grupos.json`.
9. **Mini mapa interativo:** `v1/mini/mini-mapa-v134.js` já está gerado (v133 + 16 perfis). No footer do modelo, reler e trocar só `mini-mapa-v133.js` por `mini-mapa-v134.js`. Sem isso, a página mostra o mapa SVG. Próximo lote:
   `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=ferramentas/destinos/conta2/exploradores python3 -B ferramentas/mini/gerar_perfis.py 134 135 (v136 = v135 com o ponto de Sally Ride; o próximo lote parte da 136) nome1 nome2`
10. Commit, push, publicar **só o espelho** e conferir por amostra 2 perfis (um em francês), o índice, uma categoria e `/destinations/wrangel-island`, nos 2 temas. No código-fonte, o `og:image` termina em `-1600.webp`.
11. Linha em `ENTRADAS-NO-SITE.md`: dispara a busca e o registro de atualizações.

## O que se atualiza sozinho
- Busca (de 3 em 3 horas, e a cada linha em ENTRADAS), sitemap, home, "Últimos publicados", "Explore por país", contagens do Worker. Depois do item C.
- **Links para o perfil dentro de outras páginas:** o ligador (`xclinks`) lê o nome no CMS e liga a primeira menção de cada seção nas páginas onde está instalado. Os nomes diferentes entram por `variantes`. Por amostra, conferir as da lista abaixo.

## O que pede ação
- Categorias, datas, nomes, livros, destinos e mini mapa: passos 5 a 9.
- **Destaque do dia** (`v1/home/destaques-1.0.0.json`): listas à mão, por tema.
- **Heróis Invisíveis** (`v1/herois/herois.json`, grupo "guia"): cabem Bombay, Suersaq, Taqulittuq, Thanadelthur, Matonabbee, Estevanico, York e Galmahra. Decisão editorial.
- **Laços de aventura** (`ferramentas/lacos/dados.py`), **Linha do tempo** e **Neste dia** com fatos novos, e **rotas no Mapa da aventura**: à mão. A rota de cada um já está no mini mapa.
- Páginas que devem apontar para o perfil (botão ou frase, se o ligador não alcançar):
  | Perfil | Páginas |
  |---|---|
  | Ada Blackjack | /mishaps/ada-blackjack-wrangel, /destinations/wrangel-island, os 2 livros |
  | Bombay | /mishaps/stanley-livingstone; Burton, Speke, Stanley, Livingstone, Susi, Chuma |
  | Suersaq, Taqulittuq | Charles Francis Hall, /historic-expeditions/franklin-lost-expedition, /world/inuit |
  | Thanadelthur, Matonabbee | /destinations/churchill-manitoba, /world/northwest-passage |
  | Estevanico | /mishaps/cabeza-de-vaca-doctor, /historic-expeditions/narvaez-cabeza-de-vaca, Cabeza de Vaca |
  | York | /historic-expeditions/lewis-and-clark-expedition; Clark, Lewis, Sacagawea |
  | Manjirō | /mishaps/manjiro-castaway |
  | Workman | Annie Smith Peck, Matthias Zurbriggen |
  | Teodoro Sampaio | Euclides da Cunha, livro Os sertões |

## Corrigir junto (páginas no ar que contradizem os perfis novos)
1. `/mishaps/ada-blackjack-wrangel`, descrição de busca em português: "sozinha quase dois anos". Foram cerca de 2 meses.
2. Neste dia, 20/8/1923: diz que Ada passou "oito meses sozinha". Mesmo erro, nas línguas todas. Quem partiu saiu no fim de janeiro, mas Knight viveu até junho.
3. Neste dia e Linha do tempo, Isabella Bird: morte em 8/10/1904 (o perfil diz 7/10) e "primeira mulher" da Royal Geographical Society (foi uma das primeiras).
4. `/explorers/alvar-nunez-cabeza-de-vaca`: ano do reencontro com Estevanico (1532 no Handbook of Texas).
5. `/mishaps/manjiro-castaway`: papel dele em 1854 e descrição da foto.
6. Deriva do Polaris: o site usa 2.900 km; o perfil dá de 1.900 a 2.900.

Os itens 1 e 3 a 6 vêm do ANDAMENTO da Conta 2; o 2 foi achado aqui.

## O que o programa ajusta (sem tocar nos `.py`)
- Países separados por espaço: Estevanico vinha com vírgula, o que quebraria "Explore por país".
- "Morte" aparece na ficha mesmo sem data certa (Hasekura e York); o gerador antigo escondia a linha.
- Nome no CMS de York: "York (Lewis e Clark)". Só "York" faria o ligador criar links errados em "Nova York".
- Endereço do Commons com `?` e apóstrofo codificados (foto de Suersaq). "D’" em francês só antes de vogal, não antes de H.
- Links entre Suersaq e Taqulittuq, Matonabbee para Thanadelthur, Workman para Isabella Bird.

## Desfazer
- **Perfis:** itens de volta a `isDraft: true` e publicar o espelho. Não apagar.
- **Livros e destinos:** gravar de volta `backup-webflow/cms-gravar/exploradores-lote1-*.json.gz`, que o próprio workflow guarda.
- **Categorias:** rodar `gerar_cat.py` com `base-2026-12-21.json`. **Datas e nomes:** `git checkout <commit anterior> --` os três JSON.
- **Mini mapa:** footer de volta para v133. **Índice:** `gpcomplemento` 1.0.1. **Destinos:** `remove_page_script` `exploradorfoto`; o atributo pode ficar.
- **Compartilhamento:** esvaziar o head do modelo. **Worker:** `git apply -R ferramentas/exploradores/worker-index.patch`. O campo pode ficar.

## Testado e não testado
- Testado sem rede: `node ferramentas/exploradores/teste-lote.mjs` (perfis antigos com resposta igual; os 16 com foto, alt e crédito); os comandos `ids`, `lugares` e `datas` numa cópia, com ids falsos; as listas numa página de prova; prévia de Ada Blackjack e Fanny Workman em 390 e 1440, claro e escuro (`/home/claude/w74/expl/`).
- Não testado: gravação no Webflow; as fotos (o Commons e o Worker não abrem desta sessão); o mini mapa v134 na tela; o ligador em cada página da lista.
