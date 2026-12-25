# "Burocracia de viagem" vira "Antes de embarcar", 4 idiomas e teaser 3.1.14
Pedidos do Alberto em 24/12/2026: 20h16 (idiomas), 20h18 (nome), 20h28 (frase do teaser). Nada foi publicado. Endereços não mudam.

Nome: **Antes de embarcar · Before you board · Antes de embarcar · Avant d’embarquer**
Subtítulo: Visto, passaporte e regras de entrada em cada país e território · Visa, passport and entry rules for each country and territory · Visado, pasaporte y reglas de entrada en cada país y territorio · Visa, passeport et règles d’entrée dans chaque pays et territoire

## 1. Ordem
1. Enviar ao GitHub os arquivos da seção 2, esperar o Worker servir (`bash ferramentas/cms/espera-worker.sh`).
2. Webflow, seção 3 (reler cada campo na hora e guardar o antes). A Home, o rodízio e o menu seguem `ferramentas/home/APLICAR-SERIES-HOME.md`, na mesma publicação.
3. Publicar só o espelho e conferir: menu Serviços, /travel-requirements, uma ficha, um botão em /travel-health?pais=ar, claro e escuro, 4 línguas.
4. Teaser, seção 4. É outro envio: muda o que o público já vê.
5. Oficial, só com o sim do Alberto. Depois, reler a busca com `--forcar /travel-requirements` (`gerar_indice.py`); sem isso os nomes velhos somem da busca em até 7 dias.

## 2. Arquivos para o git
Desta tarefa:
- `v1/burocracia/burocracia-1.0.24.js`
- `v1/servicos/outros-servicos-1.0.11.js`
- `v1/emergencia/emergencia-1.0.4.js`
- `v1/saude/saude-1.0.7.js`
- `v1/teaser/teaser-3.1.14.js`, `v1/teaser/teaser-3.1.14.css`
- `ferramentas/teaser/head-3.1.14.html`, `ferramentas/teaser/footer-3.1.14.html`
- `ferramentas/burocracia/antes_de_embarcar.py`, `ferramentas/burocracia/APLICAR-ANTES-DE-EMBARCAR.md`

Da home e do menu (outro assistente, já com o nome novo):
- `v1/menu/menu-3.55.js`
- `v1/home/serie-home-1.1.0.js`, `v1/home/rodizio-capas-2.3.0.js`, `v1/home/series-home-1.0.0-pt.json`, `-en.json`, `-es.json`, `-fr.json`
- `ferramentas/home/`: `APLICAR-SERIES-HOME.md`, `gera-series.py`, `monta.py`, `menu-355.py`, `src/novas.js`
- `dossies/PAGINAS-FORA-DO-MENU-2026-12-24.md`

## 3. Webflow
### 3a. Scripts (trocar só o número)
| Onde | Id | Antes | Depois |
|---|---|---|---|
| Rodapé do site | site | menu-3.54.js | menu-3.55.js |
| Home, rodapé | 64deae254b5dc28b31804160 | rodizio-capas-2.2.7.js | rodizio-capas-2.3.0.js |
| Home, scripts de página | idem | seriehome 1.0.0 | seriehome 1.1.0 |
| /travel-health | 6b2be745aa1d90d85a1958fa | saude-1.0.6.js | saude-1.0.7.js |
| /emergency-numbers | 6b2be9bca2411284e6fabf24 | emergencia-1.0.3.js | emergencia-1.0.4.js |
| /travel-requirements e 8 fichas (todas menos Peru e Chile) | 6b2740e198044dd0f43c036a e tabela 3c | burocracia-1.0.23.js | burocracia-1.0.24.js |

outros-servicos-1.0.10.js → **1.0.11.js** no rodapé de: /travel-health e /emergency-numbers (acima), /news-now 6b2863c78efc6ecc106fde90, /radar 6b098554864ce792bcfd2c31, /alerts 6b247dc9699b26eac907a3bb, /trip-plan 6b2c5f149e124f13db34d015, /packing-lists 6b2c5f1526e271aad4805da8, /when-to-go 6b2c6a5af7eb7235a21f9ee0, /adventure-calendar 6b2c6a5a5a2bbb454b510faf, /adventure-calculators 6b2c6a5c5a2bbb454b511019. Na página Antes de embarcar e nas fichas o card dela não aparece: a troca ali é opcional, só para manter tudo igual.

As linhas de saúde e emergência têm `integrity`; usar:
- saude-1.0.7.js `sha384-i+TE29QGc31tqqjzuAcGGjXrkADL71aSW5rI+xrguePhTEb909OG1LHp37gvRNlf`
- emergencia-1.0.4.js `sha384-b7SywWYSrxzFh4wiJcW4T3+NzNP0nfMiGqMvDp/KDYv1wxMQZXUCmrWLDbIOfgbJ`

### 3b. Página principal 6b2740e198044dd0f43c036a
| Campo | Língua | Antes | Depois |
|---|---|---|---|
| Nome da página | pt | Burocracia de viagem | Antes de embarcar |
| H1 | pt | Burocracia de viagem | Antes de embarcar |
| H1 | en | Travel paperwork | Before you board |
| H1 | es | Burocracia de viaje | Antes de embarcar |
| H1 | fr | Formalités de voyage | Avant d’embarquer |
| Título SEO | pt | Burocracia de viagem: visto, passaporte e entrada por país \| WAS | Visto e passaporte por país: antes de embarcar \| WAS |
| Título SEO | en | Travel paperwork: visa, passport and entry rules by country (reler o fim) | Visa and passport rules by country: before you board \| WAS |
| Título SEO | es | Burocracia de viaje: visado, pasaporte y entrada por país (reler o fim) | Visado y pasaporte por país: antes de embarcar \| WAS |
| Título SEO | fr | Formalités de voyage : visa, passeport et entrée par pays (reler o fim) | Visa et passeport par pays : avant d’embarquer \| WAS |

Descrição SEO: não cita o nome, fica. Open Graph copia título e descrição (lido em 22/12); a foto não tem texto.

Abertura, embaixo do H1 (o texto no Webflow não está em nenhum backup: **ler e guardar o antes**). Depois:
- pt: Visto, passaporte e regras de entrada em cada país e território. Escolha o seu passaporte e veja também vacinas exigidas, seguro, formulários e multas.
- en: Visa, passport and entry rules for each country and territory. Pick your passport to see required vaccinations, insurance, forms and fines too.
- es: Visado, pasaporte y reglas de entrada en cada país y territorio. Elige tu pasaporte y consulta también las vacunas exigidas, el seguro, los formularios y las multas.
- fr: Visa, passeport et règles d’entrée dans chaque pays et territoire. Choisissez votre passeport et voyez aussi les vaccins exigés, l’assurance, les formulaires et les amendes.

### 3c. As 10 fichas
- H1: `Burocracia de viagem: X` → `Antes de embarcar: X`; `Travel paperwork: X` → `Before you board: X`; `Burocracia de viaje: X` → `Antes de embarcar: X`; `Formalités de voyage : X` → `Avant d’embarquer : X`.
- Nome da página: `Burocracia: X` → `Antes de embarcar: X`.
- Título SEO, só o fim: `| Burocracia WAS`, `| WAS Travel paperwork`, `| Burocracia WAS`, `| Formalités WAS` → `| WAS`. O começo ("X: visto, passaporte e regras de entrada") fica.

| Id | pt | en | es | fr |
|---|---|---|---|---|
| 6b27414475958e90525e474c | Nepal | Nepal | Nepal | Népal |
| 6b274145fdab2014a65c7c7f | Peru | Peru | Perú | Pérou |
| 6b274145b6e60066769dd91e | Tanzânia | Tanzania | Tanzania | Tanzanie |
| 6b274147abddd31f1a4a1e27 | Argentina | Argentina | Argentina | Argentine |
| 6b2741487c0444bf13872a19 | Chile | Chile | Chile | Chili |
| 6b2741498cc26aabb1b89a15 | Islândia | Iceland | Islandia | Islande |
| 6b274149b6e60066769ddaa8 | Quênia | Kenya | Kenia | Kenya |
| 6b27414ac46ad96859eac735 | Austrália | Australia | Australia | Australie |
| 6b27414b80ed56f6dc3c9d05 | Indonésia | Indonesia | Indonesia | Indonésie |
| 6b27414c225a58cb2d82071e | Canadá | Canada | Canadá | Canada |

### 3d. Idiomas (propostas; o teaser já traz a frase)
1. **O que fazemos** (/about/what-we-do), no texto do programa de conteúdo; e 2. **Conhecendo a WAS** (/about/meet-the-was), no fim do primeiro bloco. O corpo destas páginas não está nos backups: ler antes e pôr como frase nova, sem apagar nada:
   - pt: Conteúdo próprio em 4 idiomas: português, inglês, espanhol e francês.
   - en: Original content in 4 languages: Portuguese, English, Spanish and French.
   - es: Contenido propio en 4 idiomas: portugués, inglés, español y francés.
   - fr: Contenu original en 4 langues : portugais, anglais, espagnol et français.
- Não pôr no menu de idioma (é um botão) nem no rodapé (repetiria em todas as páginas).
- Para a frase ser exata: 42 textos antigos só existem em português na busca (29 em /conteudo-geral, 13 em /historias). O portal é em 4 idiomas; esses artigos, não.
- Na busca, o H1 de /fr/about/what-we-do aparece em português ("O que fazemos"). Conferir; o certo é "Ce que nous faisons".

## 4. Teaser: usar a 3.1.15 (a 3.1.14 foi enviada, nunca ativada)
A 3.1.15 inclui tudo o que está abaixo da 3.1.14 e mais: rótulos "grandes exploradores de todos os tempos" e "livros de aventura, exploração, ciência e natureza", números dos cartões ("Mais de 200", "Mais de 500"), O Tribunal da História em "E tem mais" e créditos "Nome / WAS". Gerador: `ferramentas/teaser/versao_3_1_15.py`.
`worker/teaser-html.js` já está gerado com a 3.1.15: enviar **depois** que o Worker servir `teaser-3.1.15.js` e `.css`.

### O que veio da 3.1.14
Muda: "200+ países e territórios com visto e passaporte explicados" (escolha do Alberto); "em quatro idiomas" vira a frase dos 4 idiomas; o cartão chama-se "Antes de embarcar"; no cartão do Alerta, "Confira antes de embarcar" vira "Confira antes de viajar" (pt e es), para não confundir com o nome novo.
- Frase num só lugar: `var FRASE_200=` em `teaser-3.1.14.js` (e `FRASE_200` no gerador).
- O Worker não tem uma linha a trocar: a página vai inteira em `worker/teaser-html.js`. Depois de o Worker servir o .js e o .css novos, rodar da raiz `node ferramentas/teaser/porteiro_html.mjs 3.1.15` (já rodado) e enviar **só** `worker/teaser-html.js`.
- As telas do cartão (`v1/teaser/telas-5/burocracia-*.webp`) não mostram o nome, mas mostram "199 países" (foto de antes dos territórios). Refazer se quiser.

## 5. Desfazer
- Scripts: voltar os números da coluna "Antes" e publicar. Textos: gravar o antes.
- Teaser: `node ferramentas/teaser/porteiro_html.mjs 3.1.13` (testado: gera arquivo idêntico ao que está no ar) e enviar `worker/teaser-html.js`.

## 6. Onde não precisa mexer
Busca (`wasbusca` lê o índice), tutorial, i18n, guias, alerta, `servicos-destino` (o botão já diz "Visto e documentos"), nomes de arquivos e comentários. Quem digitar "burocracia" na busca do site deixa de achar a página depois da releitura do índice; se incomodar, tratar como sinônimo numa versão nova do `wasbusca`.
A página de revisão (`ferramentas/revisao-pagina/gera.py`, de outro assistente) ainda escreve "Burocracia de viagem".

## 7. Regerar
`python3 ferramentas/burocracia/antes_de_embarcar.py` (esta parte); `python3 ferramentas/home/monta.py` e `python3 ferramentas/home/menu-355.py` (home e menu). Só antes de publicar; depois, número novo. O `integrity` muda.
