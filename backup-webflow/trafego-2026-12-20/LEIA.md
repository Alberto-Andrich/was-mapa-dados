# Tráfego do Webflow, 20/12/2026 (chat WAS Inicial 53)

## Levantamento (só API, nenhuma página aberta)
- `list_assets`: 6.638 arquivos no Webflow. A API dá `size: 0` para todos; o tamanho foi medido pelo workflow **Trafego tamanhos** (`.github/workflows/trafego-tamanhos.yml`, `ferramentas/trafego/tamanhos.py`), que faz HEAD no CDN. Resultado: `ferramentas/trafego/tamanhos.tsv` (do maior para o menor). Total 2,37 GB (WebP 2,0 GB; JSON 110 MB; JPEG 91 MB; SVG 76 MB; JS 56 MB).
- CMS (10 coleções, 1.348 itens, só PT): Destinos somam 1,1 GB de fotos nos corpos (Salvador 31,6 MB; Vernadsky 27 MB; Ushuaia 24,9 MB; Açores 23,4 MB...). Os corpos usam `<img src>` com o ORIGINAL do Webflow.
- Já existia (07/12) o script "fotos leves" no HEAD do site: troca, no navegador, as fotos `loading=lazy` dos corpos pelas cópias WebP do Worker (`v1/leves`). Cobre 3.322 das 3.603 fotos dos corpos. **Robôs (sem JavaScript) baixam o original.**
- WAF e robots.txt pela API: recusados (exigem plano Enterprise). Só pelo painel (Alberto).

## O que foi feito
1. **281 fotos de corpos sem cópia leve** (lista `ferramentas/trafego/sem-leve-2026-12-20.txt`) entraram em `ferramentas/fotos-leves/galerias-lista.txt` (workflow Fotos leves galerias cria 480/960/1600).
2. **Mapa da aventura v93** (`v1/mapa-aventura/`): igual ao v92, com os 19 arquivos de dados (base Natural Earth 3,7 MB, batimetria 3 MB, divisas 1,8 MB, áreas protegidas 1 MB, relevo 2,4 MB, visão mundial, camadas) servidos pelo Worker. CSS v11 também no Worker. Rodapé e cabeçalho da página `mundo-was/mapa-da-aventura` (6b072e4ec1da4130bfc80325) trocados; espelho publicado; conferido no navegador embutido nos temas escuro e claro (mapa monta, camadas e painel ok; nenhum dado do mapa sai mais do Webflow).
3. **500 fotos dos popups do mapa** (`mapa-destaque-*`, `cas-*` etc.) na fila do Fotos leves (para um v94 apontar para o Worker).

## Desfazer
Colar `mapa-da-aventura-head-antes.html` e `mapa-da-aventura-footer-antes.html` na página e publicar só o espelho.

## Mini mapa (08h00)
- `v1/mini/mini-mapa-v78.js` (destinos, = v77) e `v1/mini/mini-mapa-v130.js` (exploradores, = v129): as 9 camadas (`mapa-*.json`) saem primeiro do Worker (`v1/mapa-aventura/`); o CDN do Webflow fica de reserva.
- Rodapés dos modelos Destinos (6b0837c91c01a8c7356ac753) e Grandes exploradores (6b0837c0a87db1ef502abea0) trocados e relidos idênticos (`template-*-footer-antes/depois.html`). Espelho publicado; Salvador carrega o v78.
- Falta: as 11 páginas da Burocracia ainda usam o v129 (trocar para v130 quando mexer nelas).

## Fotos dos popups do Mapa da aventura (08h00)
- 500 fotos geradas em `v1/leves` (480/960/1600) e os JSONs de `v1/mapa-aventura/` apontam para `<chave>-960.webp` no Worker.

## Fotos dos corpos do CMS (08h20)
- Chave da API (`WEBFLOW_TOKEN_CMS`, segredo do GitHub, criada pelo Alberto às 08h10; CMS leitura e escrita, Sites leitura).
- Workflow manual **Trafego corpos leves** (`ferramentas/trafego/corpos_leves.py`): troca `<img src>` do Webflow pela cópia leve do Worker (`-960`, ou `-1600` nas classes de capa/galeria) e guarda o original em `data-orig`. O Webflow tira o atributo `onerror`; não há volta automática, mas todas as cópias existem no repositório.
- Teste: 2.265 corpos, 17.150 fotos, 80 sem cópia (quase todas imagens localizadas -pt/-en). Piloto (8 corpos PT da África) conferido nos dois temas; depois gravados os 2.257 restantes. Espelho publicado; Salvador, Columbus (EN) e Vernadsky (FR): ~30 fotos do Worker por página, 0 quebradas.
- Backup dos corpos antes: `backup-webflow/trafego-corpos-2026-12-20/*.json.gz` (o do piloto está no commit do teste, `relatorio-teste.tsv`). Desfazer: script que lê o `.json.gz` e grava `valor` de volta (PATCH por item e língua).
- **Não publicar no domínio oficial sem o Alberto:** o espelho e o oficial são o mesmo site; o oficial só muda quando ele publicar lá.

## Créditos dos cards (08h32)
- `wascredcards-12` (299 KB, baixado por TODAS as páginas pelo script do site WASlegendas) foi para o Worker: `v1/legendas/wascredcards-12.json`; `v1/legendas/waslegendas-1.0.24.js` = 1.0.23 com esse endereço.
- Registrado como script hospedado `waslegendas` versão 1.0.24 (SRI sha384-xlePHeMRtH9nYwHT2nalCtCFQbdHwxrNoSfclv+0ILyjZnDpEn2jjPTVL1X2WCKb, conferido no navegador) e aplicado no site (add_site_script, rodapé). **A 1ª publicação depois do add_site_script ainda saiu com o 1.0.23; a 2ª (1 min depois) saiu com o 1.0.24.** Salvador: 18 créditos nos cards, arquivo vindo do Worker.
- Desfazer: `add_site_script` waslegendas versão 1.0.23 e publicar só o espelho.

## Painel SEO do Webflow (09h05, Alberto)
- "Webflow subdomain indexing" já estava desligada: o espelho serve "User-agent: * / Disallow: /". O tráfego pesado vinha de robôs que ignoram o robots.txt.
- robots.txt (lista de robôs de IA e SEO) colado e salvo pelo Alberto; vale para o domínio oficial no lançamento. Espelho publicado só no subdomínio; robots.txt do espelho conferido (continua bloqueando tudo).
- 09h10: "Allow Artificial Intelligence Bots" = Off (Traffic controls), confirmado pelo Alberto; espelho publicado de novo (só subdomínio).

## Burocracia com mini mapa v130 (chat 54, 09h13)
- Rodapés das 11 páginas da Burocracia (`/burocracia` e as 10 fichas): `mini-mapa-v129.js` → `mini-mapa-v130.js` (camadas do Worker). Antes/depois em `burocracia/`. Durante a gravação, o rodapé do Nepal ficou ~1 min com um texto errado; regravado certo na chamada seguinte, antes da publicação. Espelho publicado (só subdomínio).
- Desfazer: colar `burocracia/<página>-footer-antes.html` e publicar só o espelho.

## Painel de uso do Webflow (chat 54, 09h13, print do Alberto; dados de 20/12 12h12 UTC, com até 24 h de atraso)
- Mês de cobrança: 4/12/2026 a 3/1/2027. **Total 245,34 GB (490% de 50 GB)**; média 14,43 GB/dia; pico **37,72 GB em 15/12**; o painel aponta salto em 16/12 (26,75 GB, 2,2× a média de 7 dias de 12,19 GB); +551% contra 3/11–3/12 (≈ 37,7 GB, abaixo do limite → este é o 1º mês acima).
- Curva acumulada: 4–7/12 sobe até ~58 GB; 7–12/12 quase parada; **13–19/12 sobe forte (~25–37 GB/dia)**; 19→20/12 achata (dia 20 incompleto).
- **Arquivos (assets) = só 19,89 GB (8%)**: imagens 95%, scripts 3%, outros 2%. Maiores: `logo WAS 2-B.png` 577,8 MB; `.webp` 302 MB; `capa-v12-rotas299.jpg` 277,6 MB; `cas-sigiriya.webp` 209,7 MB; `ant-paradise.jpg` 204 MB. **Os outros ~225 GB (92%) não são arquivos: são as próprias páginas (HTML)** — visitas/robôs às milhares de páginas do CMS em 4 línguas.
- Page Views e Sessions: "–" (sem Analyze).
- Cobrança (ajuda do Webflow): 1º mês acima do limite não é cobrado ("surge protection"); se o 2º mês seguido (4/1–3/2/2027) também passar de 50 GB, o plano é promovido automaticamente e cobrado.
- Código do site (head + rodapé) = ~26 KB, repetido em cada página (maior parte comentários).

## Tráfego dia a dia (print do Alberto, 09h21; dias em UTC)
| Dia | GB | | Dia | GB |
|---|---|---|---|---|
| 04/12 | 10,11 | | 13/12 | 9,92 |
| 05/12 | 24,37 | | 14/12 | 31,73 |
| 06/12 | 14,23 | | 15/12 | 37,72 |
| 07/12 | 11,21 | | 16/12 | 26,75 |
| 08/12 | 2,86 | | 17/12 | 23,52 |
| 09/12 | 2,34 | | 18/12 | 18,00 |
| 10/12 | 1,50 | | 19/12 | 23,78 |
| 11/12 | 1,00 | | 20/12 | 5,15 (até 12h12 UTC, parcial) |
| 12/12 | 1,15 | | | |
- Duas ondas: 4–7/12 (~60 GB) e 13–19/12 (~172 GB). Em 8–12/12 o site gastou ~1–3 GB/dia, apesar de 97 commits em 11/12 e 96 em 12/12: o gasto NÃO acompanha o ritmo do nosso trabalho (19/12, com 525 commits, gastou o mesmo que 17/12, com 152) → sinal de robôs externos.
- 20/12: 5,15 GB em ~12 h (ritmo ~10 GB/dia), quase todo ANTES das medidas das 08h–09h10 (Brasília) fazerem efeito. Medir de novo em 21 e 22/12.
- 09h27: o painel só separa por arquivo ou por tipo de arquivo (não por página). Arquivos = 20,03 GB às 12h26 UTC. Candidato rápido: `logo WAS 2-B.png` (578 MB no mês, em todas as páginas) → Worker, se não estiver preso no Designer.

## Últimas fotos dos corpos sem cópia leve (chat 54, 09h30–09h50)
- 31 imagens localizadas (en/es/fr: infográficos do Flávio Leão, mapas de Fernão Dias, Lund, Burton e dos 9 da Costa Rica) + 15 retratos `-1600.webp` (Buhl, Aston, Cox, Markham, Ederle, Peck, Stone, Vescovo, Cabeza de Vaca, Bingham, A. R. Ferreira, Snethlage, Euclides, Florence, Langsdorff) entraram em `ferramentas/fotos-leves/galerias-lista.txt`; cópias 480/960/1600 geradas e conferidas no Worker (92 arquivos, 0 faltando).
- `corpos_leves.py`: backup novo por rodada (`trafego-corpos-2026-12-20-HHMM`, não sobrescreve o de 08h20) e lista `sem-leve.txt` do que ficou sem cópia.
- Teste (1234) → piloto 8 itens (1243; Buhl EN conferido nos 2 temas) → 65 restantes (09h49). 73 itens-língua, 76 fotos, todos em Grandes exploradores. Espelho publicado; /fr/explorers/flavio-leao conferido nos 2 temas (16 fotos do Worker, 0 quebradas).
- Sobra só `lugar-manaslu-monal.jpg` (4 corpos): o arquivo não existe mais no Webflow (HTTP 403) → a foto já está quebrada nesses corpos; não gasta tráfego. Vai para a fila de conteúdo (trocar ou tirar a foto).
- Desfazer: backups `backup-webflow/trafego-corpos-2026-12-20-1243/` e `-1247/` (gravar `valor` de volta).

## wasmos6 da home (chat 54, 09h55)
- A home do espelho baixa `wasmosaico-1.0.5.js` + `wasmosaicolivros-1.2.3.js` (CDN do Webflow), e este busca `wasmos6.txt` (92 KB) a cada visita, mas a home NÃO tem nenhum card `[data-livro]`: o download é inútil.
- Os dois scripts não estão nos scripts aplicados da home (get_page_scripts), nem no código da página, nem no código do site → vêm de um **Code Embed no Designer** (só o Alberto). Fila do Alberto: apagar esse embed da home (ou me dizer onde está). Não mexi.
- Idem para `logo WAS 2-B.png` (578 MB no mês): é a imagem do logo no cabeçalho/rodapé do Designer.

## Logos (chat 54, 10h19, Alberto no Designer)
- Alberto trocou no Designer o logo do topo (`manu-masterlogo`, era `logo WAS WEBCLIP WEBFLOW.webp` 256 px, 16,9 KB) por `logo-topo-170.webp` (170 px, ~10 KB) e o do rodapé (`footer-logolink-img`, era `logo WAS 2-B.webp` 400 px, 15,7 KB; 578 MB no mês) por `logo-rodape-200.webp` (200 px, ~10 KB). Arquivos feitos por mim a partir dos originais (baixados pelo workflow Baixar). Espelho publicado por mim (só subdomínio); conferido nos 2 temas.
- Desfazer: no Designer, Replace image com os arquivos antigos (continuam nos Assets).

## Mosaico da Biblioteca da home (chat 54, 10h22–10h28)
- O `wasmos6` (92 KB) É usado: monta as imagens dos cards da Biblioteca da home (5 `[data-livro]`). Antes: `wasmosaicolivros-1.2.3.js` e `wasmos6.txt` do CDN, e as fotos do mosaico pelos originais do CDN.
- Agora: `v1/livros/wasmos6.json` + `v1/livros/wasmosaicolivros-1.2.4.js` (fotos pelas cópias `-480` de `v1/leves`, com volta ao original se faltar; 422 fotos geradas) + `v1/home/livros-home-1.0.1.js` (o 1.0.0 reinjetava o 1.2.3 do CDN). Rodapé da home trocado duas vezes (10h22 e 10h27); antes/depois em `home/`. Espelho publicado; conferido: livros-home 1.0.1, mosaico 1.2.4, wasmos6 do Worker, 6 de 6 fotos do Worker, 0 do CDN.
- Desfazer: colar `home/home-footer-antes.html` no rodapé da home e publicar só o espelho.
- **Próximo (maior):** `wasmosaicolivros-1.2.47` (perfis, biblioteca, reportagens) baixa `wasmos46/47` (~333 KB) do CDN.

## Mosaico 1.2.48: Biblioteca, perfis e reportagens (chat 55, 10h33–10h44)
- Antes: `wasmosaicolivros-1.2.47.js` (script registrado inline, hospedado no CDN do Webflow) baixava `wasmos47.txt` (333 KB) do CDN a cada visita, e as fotos do mosaico pelos originais do CDN. Usado na Biblioteca (script de página), no modelo de Grandes exploradores (script de página) e injetado por `perfil-livros`, `perfil-livros-explorador`, `reportagem-livros` e `bib-complemento`. (O `wasmos46.txt` não é usado pelo 1.2.47.)
- Agora: `v1/livros/wasmos47.json` + `v1/livros/wasmosaicolivros-1.2.48.js` (= 1.2.47 + dados e fotos pelo Worker, cópias `-480` de `v1/leves` com volta ao original se faltar; 321 fotos novas na fila `galerias-lista.txt`). Versões novas: `perfil-livros-1.0.2`, `perfil-livros-explorador-1.0.2`, `reportagem-livros-1.0.1`, `bib-complemento-1.0.1`.
- Webflow: registrados `wasmosaicolivros` 1.2.48 (hospedado no Worker, SRI), `reportagemlivros` 1.0.1 e `bibcomplemento` 1.0.1; aplicados na Biblioteca (64deae254b5dc28b3180426b), no modelo de Grandes exploradores (6b0837c0a87db1ef502abea0, scripts de página) e na Rota Polar (6b08111f9e65b4d1cf73b288, mesmos atributos). Rodapés dos modelos Aventureiros (64deae254b5dc28b31804208) e Grandes exploradores trocados para as versões novas; antes/depois em `mosaico-1.2.48/`. Espelho publicado 2 vezes (a 1ª saiu com o 1.2.47, como na dica 163).
- Conferido no espelho: Biblioteca (1.689 fotos, 1.060 do Worker; as outras 626 voltaram ao original porque as cópias leves ainda estavam sendo geradas), Amundsen (18/18 Worker), Beto Pandiani (24/24), /mundo-was/rota-polar (12/12); contraste dos cards nos temas claro e escuro pelo botão de tema: 0 textos baixos.
- **Achado:** os perfis de exploradores ainda baixam `wasmosaicolivros-1.2.3.js` + `wasmos6.txt` (92 KB) do CDN, que não estão em nenhum script nem código de página ou do site → vêm de um **Code Embed no Designer** do modelo Grandes exploradores (só o Alberto pode apagar; fila do Alberto). Outras páginas que ainda tenham o script de página `wasmosaicolivros` 1.2.47 continuam funcionando (não achei outras nas 5 conferidas).
- Desfazer: Biblioteca e modelo de exploradores: `add_page_script` com `wasmosaicolivros` 1.2.47 e `bibcomplemento`/`reportagemlivros` 1.0.0; rodapés: colar os `*-antes.html`; publicar só o espelho.

## Mosaico antigo removido do modelo Grandes exploradores (chat 57, 13h25)
- O Alberto apagou no Designer a linha `wasmosaicolivros-1.2.3.js` do Code Embed da seção "Para ler" (2º dw-section, embaixo da Collection List). As linhas `wasidiomascss-1.0.0.js` e `wasidiomas-1.0.0.js` ficaram.
- Espelho publicado; conferido em /explorers/vicente-yanez-pinzon: não baixa mais `wasmosaicolivros-1.2.3.js` nem `wasmos6.txt` (92 KB por visita de perfil); o 1.2.48 e o `wasmos47.json` vêm do Worker.
