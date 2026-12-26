# RSS nas 4 línguas (26/12/2026)

Aprovado pelo Alberto para a abertura, 31/12/2026, 23h59 UTC. Nada aqui foi aplicado: são cópias prontas.

**Endereços:** /rss.xml, /en/rss.xml, /es/rss.xml, /fr/rss.xml em www.worldadventuresociety.org. RSS 2.0, 40 itens, os mesmos nas 4 línguas, cerca de 27 KB (perto de 7 KB comprimido). Só título, resumo, assunto, data, link e foto.

## Como funciona
1. A rotina da busca (a cada 3 horas) termina o índice e chama `ferramentas/rss/gerar.mjs`, que escreve `worker/rss-dados.js`. Não lê o Webflow, nem a rede. Só grava se a lista mudou.
2. `worker/rss.js` monta o XML dentro do Worker, uma vez por língua, e guarda na memória. O arquivo não é público em workers.dev (a pasta worker/ está no .assetsignore), por isso ninguém o vê ali antes da hora. O repositório do GitHub é público: quem abrir o código vê a lista de títulos, como já vê no índice da busca.
3. O porteiro decide quando: antes da abertura, desvia como qualquer página; pelo link secreto, abre para ensaio, sem cópia guardada; depois, abre para todos.
4. Cópia guardada: 30 minutos no navegador e nos leitores, e resposta 304 (sem corpo) quando nada mudou. Não precisa do cofre da borda, porque o texto já está na memória do Worker.
5. Robôs: os de treino de IA e de SEO continuam com 403, pela mesma lista. Google, Bing e leitores de RSS passam.
6. Cada página ganha uma etiqueta `<link rel="alternate" type="application/rss+xml">`, só a da sua língua, cerca de 150 letras.

## O que entra
- Guias (até 12), exploradores (10), histórias (10), reportagens (8), galerias (5), filmes (5), no máximo 40, da mais nova para a mais velha. O teto por assunto evita que um dia com 100 guias novos expulse o resto.
- Fica fora: o que o porteiro esconde (mesma função do mapa do site, `escondida`), página sem uma das 4 línguas, resumo ainda em português, listas, ferramentas, e os lugares que a WAS desaconselha (lista FORA de `ferramentas/servicos/quando/coleta.py`).
- O porteiro filtra de novo na hora de servir: retirou uma página, ela some do RSS assim que o porteiro novo sobe.
- Foto: `enclosure` com o tamanho real do arquivo, só do nosso Worker. Foto que só existe no Webflow não entra; hoje são 9 itens sem foto.

## Datas
`ferramentas/rss/datas.json` guarda a data de cada página.
- **Antigas:** campo "publicado-em" do CMS ou linha de página nova em ENTRADAS-NO-SITE.md, a mais antiga das duas. Conferidas contra a hora de criação do item no Webflow; 2 recusadas por serem anteriores à criação (Shackleton e Messner). Quando o registro só tem o dia, a hora é meio-dia UTC. São datas de publicação no portal novo, ainda escondido.
- **Novas:** a hora em que a busca viu a página pela primeira vez (erro de poucas horas).
- **Sem data confiável, fora:** os 14 filmes, as 10 de "Uma foto, uma história", 29 das 30 galerias, a maioria das reportagens. Para incluir uma, ache a data e troque `"d":null` por `"d":"2026-12-04T12:00:00Z"`. Quem pode usar git descobre quando a busca a viu: `git log --reverse --format=%cI -S'"p":"/films/moana"' -- v1/busca/indice.json | head -1`. Só vale se a página não estava já no primeiro índice.

## Aplicar (até 30/12, para sobrar ensaio)
1. Na raiz do repo: `node ferramentas/rss-2026-12-26/monta.mjs`. Refaz as cópias a partir dos arquivos de hoje; se parar, um trecho mudou: olhar antes.
2. `MF=/tmp/mf bash ferramentas/rss-2026-12-26/testes/roda.sh`. Tem de acabar em TUDO CERTO (uns 3 minutos).
3. Copiar:
   - `worker/porteiro.js`, `worker/index.js`, `worker/rss.js`, `worker/rss-dados.js` para `worker/`
   - `rss/gerar.mjs`, `rss/datas.json`, `rss/semente.py` para `ferramentas/rss/`
   - `busca-indice.yml` para `.github/workflows/`
4. `node ferramentas/rss/gerar.mjs` (atualiza com o índice do momento). Subir tudo junto num commit só: o index.js não monta sem rss.js e rss-dados.js.
5. Conferir: `/rss.xml` sem o link secreto volta para a entrada; com o link secreto mostra o XML nas 4 línguas. Depois da próxima rodada da busca, ver em Actions se não há o aviso "RSS não gerado".
6. Depois da abertura: abrir os 4 endereços e passar um deles no validador do W3C (validator.w3.org/feed).

## Desfazer
- **Só desligar, rápido:** em `worker/index.js`, trocar `Date.now(), ctx, rss)` por `Date.now(), ctx)`. Somem o RSS e as etiquetas; o resto fica como antes.
- **Tudo:** reverter o commit do passo 4.

## RSS antigos do Webflow
O Webflow pode criar um RSS por coleção, em /colecao/rss.xml. **Hoje:** antes da abertura o porteiro desvia; depois, deixaria passar direto ao Webflow, sem cópia guardada e sem filtro, inclusive com páginas escondidas. Não deu para ver se algum está ligado: o espelho recusa robôs e não contornei. **Proposta, já nestas cópias:** todo /…/rss.xml, /rss, /feed, /feed.xml e /atom.xml vai por 301 ao RSS novo da língua, e a etiqueta que o Webflow escreva na página é trocada pela nossa. No Designer, vale conferir em cada modelo de coleção se "RSS Feed Settings" está desligado.

## Link no rodapé (proposta, não aplicada)
Lugar: última posição da fila de ícones de redes sociais (classe `footer-iconlink-link`), do mesmo tamanho e cor dos outros, com o nome "RSS" para leitor de tela. Um só, sem texto ao lado.
```html
<a class="footer-iconlink-link" href="/rss.xml" aria-label="RSS" title="RSS" data-was-rss><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 11a8 8 0 0 1 8 8M5 5a14 14 0 0 1 14 14"/><circle cx="6" cy="18" r="1.4" fill="currentColor" stroke="none"/></svg></a>
```
Para o link levar ao RSS da língua, uma linha no porteiro, em `completa`, depois de `.on('img', altDaFoto(url))`:
`.on('a[data-was-rss]', { element(e) { const m = url.pathname.match(/^\/(en|es|fr)(?:\/|$)/); if (m) e.setAttribute('href', '/' + m[1] + '/rss.xml'); } })`
Conferir o contraste nos temas claro e escuro antes de publicar. Quem clica vê o XML cru no navegador: é normal, o endereço serve para colar num leitor.

## Conferido e não conferido
- Conferido: `testes/roda.sh` em 26/12, TUDO CERTO. Regras em rssboard.org (especificação e perfil).
- Não conferido: validador do W3C, um leitor de verdade (Feedly), a rotina no GitHub, o Worker no ar, e se o Webflow tem RSS ligado.
- A especificação pede endereço http no enclosure; usamos https, como a prática de hoje.
- Testes avulsos que montam o index.js com lista fixa de módulos (`ferramentas/alts/principais/teste.mjs`, e talvez `ferramentas/livros/teste-worker-foto.mjs`) não foram rodados e podem precisar de rss.js e rss-dados.js na lista. Os testes do porteiro não mudam.
