# Aviso "Antes de ir" (aviso-aventura 1.0.0, 24/12/2026)
Um arquivo só (`v1/aviso/aviso-aventura-1.0.0.js`, 8 KB, sem dependência) põe o aviso no fim de destinos, lugares, atividades e serviços de viagem, nas 4 línguas. Textos: `TEXTO.md`. **Ainda não está no ar.**

## Instalar
1. Commit e push; esperar o Worker servir o arquivo (abrir o endereço abaixo: 200).
2. Webflow, Site settings > Custom code > **Footer code**, no fim (backup do rodapé antes):

```html
<script defer src="https://was-mapa-dados.albertoandrich.workers.dev/v1/aviso/aviso-aventura-1.0.0.js" integrity="sha384-IlYp3g5xEnZ7gV7niYYOjF6xMtnRSx+ve7HHT3EmgErrGACfWabUEmag7NMI+DKA" crossorigin="anonymous"></script>
```
3. Publicar o espelho e olhar uma página de destino, um serviço e uma reportagem.

Qualquer mudança no arquivo publicado: criar 1.0.1 e recalcular o SRI (`openssl dgst -sha384 -binary ARQUIVO | base64 -w0`).
**Desfazer:** tirar a linha do rodapé e publicar.
**Tirar de uma página só:** pôr `data-aviso-aventura` em qualquer elemento dela, ou incluir o caminho em `FORA`.

## Onde aparece (vale para /, /en, /es, /fr; 606 páginas do índice de 24/12, por língua)
- `/destinations/*` (482), `/expedicoes/*` (2), `/paises/*` (42, menos `/paises/global`), `/atividades-outdoor/*` (0 hoje: existe só o modelo; fica pronto).
- `/guias-de-destino` e as 12 categorias (e `/destination-guides`, se o endereço mudar).
- Serviços: `/adventure-calculators`, `/adventure-calendar`, `/packing-lists`, `/trip-plan`, `/when-to-go`, `/emergency-numbers`, `/travel-health`, `/travel-requirements` e as fichas `/travel-requirements-*`.
- `/radar/*` (12): toda notícia, porque a seção é escrita para quem viaja; menos `high-seas-treaty-in-force`. Notícia nova já entra.
- `/world/*`, lista fechada (23): adventure-territories, antarctica, astrophotography, auroras, brejoes-connection, calculated-risk, cambridge-bay, castles, costa-rica, expeditions, itineraries, living-jewels-of-costa-rica, northeast-greenland, northwest-passage, pantanal, partner-expeditions, polar-route, routes-and-trails, socotra, the-leap, weather, world-by-land, yellowstone.
- `/conteudo-geral/*`, lista fechada (14 de 29): mergulho, cânion, trekking no Nepal, remada, sertão, catamarã, Marrakech, hipotermia (nomes no script). A coleção mistura crônica pessoal, então página nova só entra se for acrescentada.

Página nova em `/world` ou `/conteudo-geral` precisa ser posta na lista (versão nova do script).

## Onde não aparece
Início, busca, 404 (mesmo num endereço da lista), contato, `/about`, equipe, exploradores, expedições históricas, biblioteca, filmes, galerias, "uma foto, uma história", e em `/world`: mapa da aventura (tela cheia), grandes exploradores, história, povos, bichos.
`/mishaps`, `/survivors`, `/unsolved-mysteries`, `/accidental-discoveries`: proposta é **não**. São história; "serve para conhecer o lugar e começar a planejar" soa mal depois do relato de uma morte.

## Como funciona
- Entra antes do primeiro destes: Outros serviços (`.os-sec`), Compartilhar, Ajude a melhorar, rodapé. Confere a ordem 5 vezes em 7 s, porque esses blocos chegam por outros scripts.
- Conhece a "ponte" do tema, que mostra o endereço antigo (`/mundo-was/…`) nos primeiros segundos.
- Uma vez por página. `<aside>` ligado ao título, que é `h2`, como as seções.
- Impressão: preto no branco, sem quebrar no meio. O plano de `/trip-plan` sai sozinho na folha, sem o aviso, como já era.

## Testado (24/12, Chromium)
Páginas simuladas com corpos guardados em `backup-webflow` (Somália pt e Mali en e Líbia es, com modelo de guerra; Kakum fr), as regras de estilo copiadas do espelho e os scripts reais do repositório (tema 1.1.37, livros, fundo, melhorar, ajustes, outros-servicos, plano). 4 línguas, 2 temas, 390 e 1440 px: um aviso só, no lugar certo, sem rolagem lateral, sem erro de script.
Contraste: claro 16,9 (título) e 13,3 (texto); escuro 18,2 e 13,0.
Salto de layout: nas páginas longas, nenhum causado pelo aviso. Em página que cabe quase toda na tela, o rodapé desce quando os blocos do fim entram; isso já acontecia sem o aviso.
Não testado: o script rodando no espelho de verdade (falta publicar).

## Para decidir (Alberto)
1. `/alerts`, `/news-now` e a página inicial `/radar`: ficaram fora. Sugestão: pôr em `/alerts`.
2. Páginas de guerra ("não viaje"): o aviso diz "começar a planejar", que destoa do "não vá" do corpo. Sugestão: uma versão curta para elas.
3. `/world/huni-kuin`, `/world/inuit`, `/world/adventure-in-education`, `/world/pantanal-fires-2020`: fora por serem sobre povo, escola e história. Entram?
4. Nos destinos, o bloco de links no fim de Segurança já se chama "Antes de ir: <país>", e algumas notícias do Radar têm uma seção "Antes de ir". O conteúdo é outro, mas o título repete.
