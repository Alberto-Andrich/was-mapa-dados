# SEO da abertura: segunda leitura e peças prontas (26/12/2026)
**Já teve segunda leitura, em 25/12/2026: ver `SEGUNDA-LEITURA.md`. Onde os dois diferem, vale ele, e a ordem de aplicação é a dele. Terceira leitura, só do porteiro, em 26/12: `TERCEIRA-LEITURA.md`.**

Nada foi aplicado: `worker/` e `v1/` estão como estavam. Parte de `dossies/SEO-ABERTURA-2026-12-25.md`.

| Peça | Arquivo | Estado |
|---|---|---|
| Porteiro novo, com as 4 trocas do item A1 | `porteiro/porteiro.js` | pronto para subir |
| hreflang | constante `HREFLANG` no mesmo arquivo | pronto, **desligado** |
| Língua na entrada, pelo país | constante `ENTRADA` no mesmo arquivo | pronto, **ligado** (decisão de 25/12, 23h10): `LINGUA-POR-PAIS.md` |
| 157 fichas da equipe fora do Google | lista `SO_NOME` no mesmo arquivo | pronto, **ligado** (decisão de 26/12, 07h16): parte 7 |
| Menu que grava a língua | `menu/menu-3.60.js` | pronto; trocar o número no rodapé do Webflow **antes** de subir o porteiro |
| Descrições | `descricoes/DESCRICOES.md` e `.json` | aprovadas, com 11 trechos corrigidos; filas em `ferramentas/cms/fila/seo-descricoes-*` |

## 1. O que a segunda leitura mudou nas 4 trocas
**Endereços antigos.** Os 52 estão certos: todos no mapa do site antigo, nenhum no índice de hoje. O destino mudou em 28 (lista em `ENDERECOS.md`):
- as 2 galerias (`al-andrich-...`) não acabaram, só trocaram de nome: agora vão para a própria galeria, com desvio definitivo (301), e não para a lista;
- vídeos com nome de pessoa ou do projeto dela (19) vão para a página da pessoa. A Filmoteca é de filmes históricos e não tem esses vídeos;
- as 7 lives vão para a página "WAS inova com lives inspiradoras", que conta essa história. A antiga página Canal WAS também, porque era a lista das lives.

O resto segue a proposta, com desvio provisório (302). Os 6 aventureiros sem perfil continuam assim até o dono dizer se voltam.

**Foto padrão.** Certa. A foto existe (1200 x 608). Uma página com foto própria fica só com a dela.

**Mapa do site.** Entraram também os 52 endereços antigos, os nomes em português das páginas internas e a página de teste `em-breve`. Conferido: nenhuma das páginas do índice, nas 4 línguas, sai do mapa.

**Robô do Google.** O nome está certo ([lista oficial](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers)). Acrescentei outros leitores que hoje também seriam mandados para o inglês: Google-CloudVertexBot, Claude-User e Perplexity-User.

A falha antiga do `h1_teste` (5) citada no dossiê já não existe: o teste foi trocado em 25/12.

## 2. Subir o porteiro (até 29/12)
**Antes: o menu 3.60 no ar** (parte 4).
1. `cmp worker/porteiro.js ferramentas/seo-2026-12-26/porteiro/porteiro-antes.js`. Se for diferente, alguém mexeu: rodar `node ferramentas/seo-2026-12-26/porteiro/monta.mjs` (refaz a partir do atual e para se um trecho mudou).
2. `MF=/tmp/mf bash ferramentas/seo-2026-12-26/testes/roda.sh` tem de terminar em TUDO CERTO.
3. Pelo link secreto, ANTES de subir: abrir /videos/7k, /waslives/observando-baleias-parte-1 e /galerias-de-videos/mundo-por-terra-videos. Os 3 modelos ainda estavam publicados no Webflow em 22/12. Se a página existir, tirar a linha dela de `VELHOS`.
4. Copiar `porteiro/porteiro.js` por cima de `worker/porteiro.js` e `testes/h1_teste.mjs` por cima de `ferramentas/robos/h1_teste.mjs`. Subir.
5. Conferir o teaser nas 4 línguas (`ferramentas/cms/ver-oficial.sh`). Pelo link secreto: 1 destino, 1 autor, 1 ficha da equipe, /videos/7k e /galerias/al-andrich-santorini.

**Desfazer:** voltar `porteiro/porteiro-antes.js`. As galerias usam 301: o navegador de quem já passou por lá pode lembrar do desvio por até 1 hora.

## 3. hreflang (ligar só se faltar)
São as etiquetas que dizem ao Google "esta página existe em 4 línguas". Antes, fazer o item A2 do dossiê (procurar `hreflang` no código de uma página pelo link secreto).
- **O Webflow já põe, com o domínio oficial:** deixar desligado.
- **Não põe:** `const HREFLANG = true;` e subir. O porteiro escreve pt, en, es, fr e x-default.
- **Põe com o endereço do espelho:** o porteiro não corrige, porque só age quando não há nenhuma. Corrigir no painel Localize.

Não escreve em: página que já tem, página com "noindex", página cujo endereço principal é outro, busca, páginas internas e 3 histórias que o índice só achou em português (`SO_PT`; tirar o nome depois de conferir as outras línguas).
O x-default aponta para o inglês, a língua que o site já usa para quem não fala nenhuma das 4. Na página inicial, aponta para /, porque a escolha automática está ligada. As regras seguem a [ajuda do Google](https://developers.google.com/search/docs/specialty/international/localized-versions). **Desligar:** `false`.

## 4. Língua na entrada: LIGADA, por decisão do Alberto (25/12, 23h10)
O site abre na língua do país de quem chega; país que não fala nenhuma das 4, inglês. Sem faixa. Regras, países, casos discutíveis e testes: **`LINGUA-POR-PAIS.md`**. Só age em `/`, a partir da abertura.

### Ordem
1. **Menu 3.60 primeiro.** Copiar `menu/menu-3.60.js` para `v1/menu/`, subir, esperar responder 200. No rodapé do site no Webflow, trocar `menu-3.59.js` por `menu-3.60.js` e publicar. Se a linha tiver `integrity`: `sha384-zn29ZGm9q+pTdBhoOAptvZIHayvIqXcs8g3ssxA7Qr3VWpqYu8HROn5/Ox0CowTl`.
2. No painel Localize do Webflow, conferir que o desvio automático por língua do navegador está desligado, para não haver dois.
3. Só então subir o porteiro (parte 2). Ele já vem com `ENTRADA = true`.
4. Ensaiar pelo link secreto: `/` abre em português no Brasil; `/?ensaio-lingua=FR` (ou US, AR, JP) finge outro país. Digitar o endereço, não clicar.

**Se o menu 3.60 não estiver no ar até a abertura:** pôr `ENTRADA = false` e subir. **Desligar depois:** o mesmo; vale na hora.

## 5. Descrições
18 páginas x 4 línguas. Segunda leitura feita em 25/12.
- **Sem texto no repositório:** Um Amigo na Fronteira. O que há é o texto de outra história, colado por engano. Não escrevi.
- **Retidas:** Caiaque vs Lava e As Aparências Enganam têm descrição pronta, mas só para quando voltarem.
- **Histórico:** no repositório há o texto em português (site antigo) e em francês. Inglês e espanhol foram traduzidos daqui.
- **Socorro:** a descrição de hoje é só "Pedra Bela Vista", o nome do lugar, igual nas 4 línguas. Não era tradução que faltava, e sim uma descrição: escrevi uma nova, também em português.
- **Campo no CMS** (deduzido dos arquivos, conferir): histórias, `leading-de-destaque-do-texto`; Histórico, `subtitulo`. Os dois podem aparecer na página, não só no Google. **Ver uma página antes de gravar todas.**
- **Dúvidas dos textos:** há dois "décimos" Adventure Crossroads (AMAN, 9/3/2017, e Vitória, 24 de junho); por isso não pus número nem ano no de Vitória. O XI também não diz o ano.

## 6. Testes (sem rede; motor real do Worker, miniflare 4)
| Teste | Resultado |
|---|---|
| antes e depois, em todas as páginas de hoje | 25.439 iguais; 1 diferença esperada, a entrada `/`, que o navegador deixa de guardar (não vê o HTML) |
| cópia na borda | 14 de 14 |
| H1 de sempre | 95 de 102: as 7 falhas são esperadas, a página sem foto ganhou a foto padrão |
| H1 ajustado (desconta só essa etiqueta) | 102 de 102 |
| decisões de 25/12 | 173 de 173 |
| teaser, link secreto e abertura, com chave de ensaio | 44 de 44 |
| 157 fichas da equipe (`testes/fichas_teste.mjs`) | 9.144 de 9.144 |
| SEO de 26/12 (`testes/seo_teste.mjs`) | 2.550 de 2.550 (a conta varia com o índice do dia) |
| língua por país, 249 países (`testes/lingua_teste.mjs`) | 48.815 de 48.815 |
| terceira leitura: pedidos estranhos, peças quebradas de propósito e tempo (`testes/terceira_leitura.mjs`) | 96.662 de 96.662 |
| menu 3.60 no navegador, 4 línguas, computador e celular (`testes/menu_teste.py`) | 144 de 144; o menu sai idêntico ao 3.59 |

`ABERTURA`, `HASH`, o teaser e a escolha de língua do teaser são os mesmos: `monta.mjs` para se mudarem. Única diferença no teaser: os leitores do item "Robô do Google" passam a ver / em português.

**Não conferido:** o site, o espelho, o Webflow e o CMS de hoje; se há hreflang; o que são os vídeos sem cópia; o mapa do site real; navegadores além do Chromium.

## 7. As 157 fichas da equipe que só têm o nome (decisão do Alberto, 26/12, 07h16)
Continuam abertas às pessoas, com todos os links. Para os buscadores, a partir da abertura:
- a página diz `noindex, follow`, na etiqueta do código e no cabeçalho `x-robots-tag`;
- saem do mapa do site, nas 4 línguas (628 endereços).

**Quais são:** `porteiro/fichas-so-nome.txt`, um endereço por linha. São as fichas de `/staff/` sem descrição nem parágrafo de 60 letras ou mais em nenhuma língua, pelo índice da busca de 26/12. Das 159, só `alvanir-jornada-oliveira` tem texto e segue no Google. **Não abri as páginas:** uma ficha com uma frase bem curta contaria como "só o nome". A ficha do próprio Alberto (`al-andrich`) também só tem o nome hoje, mas saiu da lista em 26/12, porque vai ganhar texto: segue no Google e no mapa do site.

**A ficha ganhou texto? Para ela voltar:**
1. `node ferramentas/seo-2026-12-26/porteiro/fichas.mjs worker/porteiro.js` diz quais já têm texto (o índice relê cada página em até 7 dias).
2. Em `worker/porteiro.js`, apagar o nome dela em `SO_NOME` e subir. Só isso: ela volta ao mapa do site e perde o aviso na hora. Se o arquivo ainda for montado por `monta.mjs`, apagar também em `fichas-so-nome.txt`.
3. No Search Console, pedir a indexação do endereço, se houver pressa.

**Desfazer tudo:** deixar a lista vazia: `new Set(''.split(' '))`.
**Não fechar `/staff` no robots.txt:** o Google precisa ler a página para ver o aviso.
**Teste:** em todas as páginas do índice, nas 4 línguas, só essas 628 respostas mudam; todas as outras saem idênticas, cabeçalhos e texto. Na abertura, antes dela e no link secreto.
Se uma ficha ganhar texto no índice (ou entrar ficha nova só com nome), o teste falha de propósito em "157 na lista" ou "a lista é igual": acertar `fichas-so-nome.txt` e o número no teste.
**Ver no ar:** pelo link secreto, o código de `/staff/adson-lins` traz `noindex, follow`. O cabeçalho ali é o do próprio link secreto (`noindex, nofollow`); o certo só aparece depois da abertura.

**Segunda leitura:** estas duas mudanças (Líbano e fichas) são posteriores a `SEGUNDA-LEITURA.md`. Lidas na terceira leitura, 26/12: `TERCEIRA-LEITURA.md`.
