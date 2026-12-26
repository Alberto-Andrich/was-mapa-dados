# SEO da abertura: segunda leitura e peças prontas (26/12/2026)
**Já teve segunda leitura, em 25/12/2026: ver `SEGUNDA-LEITURA.md`. Onde os dois diferem, vale ele, e a ordem de aplicação é a dele.**

Nada foi aplicado: `worker/` e `v1/` estão como estavam. Parte de `dossies/SEO-ABERTURA-2026-12-25.md`.

| Peça | Arquivo | Estado |
|---|---|---|
| Porteiro novo, com as 4 trocas do item A1 | `porteiro/porteiro.js` | pronto para subir |
| hreflang | constante `HREFLANG` no mesmo arquivo | pronto, **desligado** |
| Língua na entrada | constante `ENTRADA` no mesmo arquivo | pronto, **desligado** |
| Menu que grava a língua | `menu/menu-3.60.js` | pronto; precisa trocar o número no rodapé do Webflow |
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
O x-default aponta para o inglês, a língua que o site já usa para quem não fala nenhuma das 4. Na página inicial, aponta para / se a escolha automática estiver ligada. As regras seguem a [ajuda do Google](https://developers.google.com/search/docs/specialty/international/localized-versions). **Desligar:** `false`.

## 4. Língua na entrada
### Para o Alberto, em 6 linhas
1. Hoje, depois da abertura, quem digita o endereço vê o site em português, em qualquer país.
2. Com isto ligado, na chegada o site abre na língua do país da pessoa; fora dos nossos países, na língua do aparelho; se não for uma das 4, em inglês.
3. Quem escolhe a língua no menu fica com ela por 30 dias. Quem já está no site e clica num link nunca é trocado de língua.
4. O Google e as prévias do WhatsApp continuam lendo cada endereço como ele é.
5. **Risco:** o próprio Google aconselha a não trocar a língua sozinho, porque o palpite pode errar (um brasileiro em viagem com o celular em inglês, por exemplo).
6. **Minha sugestão:** abrir no dia 31 com isto desligado, pôr o menu novo logo, e decidir em janeiro entre ligar ou mostrar só uma faixa "Ver em inglês".

### Como funciona
Só age em `/`, depois da abertura. Ordem: robô ou pedido sem língua (o Googlebot [não manda](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages)) → português; clique de dentro do site → português, mesmo sem a escolha gravada; escolha gravada (`was_lg`, o mesmo cookie do teaser) → ela; país das listas do teaser → a língua dele; senão, a primeira língua do aparelho; senão, inglês.
**Cópia na borda:** o desvio é decidido antes dela e nunca é guardado. Cada língua tem endereço próprio, logo cópia própria. Só a página `/` deixa de ficar no navegador do visitante por 1 minuto.
**Conselho do Google contra o desvio:** [página oficial](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites).

### Ligar, nesta ordem
1. Copiar `menu/menu-3.60.js` para `v1/menu/`, subir, esperar responder 200. No rodapé do site no Webflow, trocar `menu-3.59.js` por `menu-3.60.js` e publicar. Se a linha tiver `integrity`: `sha384-zn29ZGm9q+pTdBhoOAptvZIHayvIqXcs8g3ssxA7Qr3VWpqYu8HROn5/Ox0CowTl`. O menu pode ir antes, sozinho: a tela não muda.
2. No painel Localize do Webflow, conferir que o desvio automático por língua do navegador está desligado, para não haver dois.
3. Ensaiar pelo link secreto, mesmo desligado: `/?ensaio-lingua=FR` (ou US, AR, CH). Digitar o endereço, não clicar.
4. `const ENTRADA = true;` e subir.

**Desligar:** `false` e subir; vale na hora. **Menu:** voltar o número 3.59.
**Limite conhecido:** com cookies bloqueados, quem está fora do Brasil, escolhe PT e depois digita o endereço de novo volta à língua do país.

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
| antes e depois, em todas as páginas de hoje | 25.440 iguais, 0 diferenças (não vê o HTML) |
| cópia na borda | 14 de 14 |
| H1 de sempre | 95 de 102: as 7 falhas são esperadas, a página sem foto ganhou a foto padrão |
| H1 ajustado (desconta só essa etiqueta) | 102 de 102 |
| decisões de 25/12 | 173 de 173 |
| teaser, link secreto e abertura, com chave de ensaio | 44 de 44 |
| SEO de 26/12 (`testes/seo_teste.mjs`) | 2.547 de 2.547 (a conta varia com o índice do dia) |
| menu 3.60 no navegador, 4 línguas, computador e celular (`testes/menu_teste.py`) | 144 de 144; o menu sai idêntico ao 3.59 |

`ABERTURA`, `HASH`, o teaser e a escolha de língua do teaser são os mesmos: `monta.mjs` para se mudarem. Única diferença no teaser: os leitores do item "Robô do Google" passam a ver / em português.

**Não conferido:** o site, o espelho, o Webflow e o CMS de hoje; se há hreflang; o que são os vídeos sem cópia; o mapa do site real; navegadores além do Chromium.
