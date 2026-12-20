# Relatório do que ainda falta fazer (20/12/2026, 16h20, fim do chat WAS Inicial 58)

**Mudou no chat 58 (tudo publicado só no espelho):** capa no alto da página de cada filme (filmes-capa 1.0.1); contagem de Destinos de Aventura passa de 100 (destinos-atlas 1.0.2: 251); Neste dia 1.1.5/1.1.6 (calendário sem piscar preto no claro; miniaturas de Lewis e Clark e de Wilkins reenquadradas); Navios da ciência reenquadrado (abertura 50% 84%, painel da home 50% 88%, rodízio 2.2.7); home volta a rolar no tablet (768–991 px; rodízio 2.2.7); endereços em inglês, leva 2 (18 páginas de About, Content, Contact, Membership; tema 1.1.34 com a ponte dessas páginas); Burocracia 1.0.6/1.0.7 (199 passaportes, 199 destinos, dados v2, /travel-requirements?pais=<iso>); ferramenta Reenquadrar 1.0.2 → 1.0.6 (Copiar todos, confirmação com "onde aplicar" e reCAPTCHA visível, Limpar lista, toque fora cancela).

## A0. Esperando o Alberto (vem antes de tudo)
1. **301 da leva 2:** importar `redirects-WAS-2026-12-20-leva2.csv` (197 regras; também em `backup-webflow/slugs-ingles-2026-12-20/redirects-2026-12-20-leva2.csv`): print da lista atual → Delete all → Import ("Yes, it has a header") → conferir 197 → avisar. Depois: publicar o espelho e testar amostra (`/conteudo/filmoteca`, `/content/filmoteca`, `/en/sobre-a-was/linha-do-tempo`, `/contato/enviar-mensagem`).
2. **Imagem nova do Mapa da aventura na home:** pedida autorização (16h00) para o navegador embutido salvar `mapa-capa-home.png` em Downloads e para acesso só de leitura à pasta Downloads. Plano: no navegador embutido, página `/world/mapa-da-aventura`, `setViewportSize(1600x812)`, fechar tutorial, `__wasmapa.fitBounds([[-168,-60],[192,80]])`, esperar `idle`, juntar os 2 canvas (3200×1484) num canvas e baixar PNG; depois gerar WebP 480/960/1600/2400 no Worker (`v1/home/mapa-capa-*.webp`). Trocar na home: a imagem está no Designer (elemento Image dentro de `span.wascapa-img`, CDN `capa-v12-rotas299`) e o head da home tem `<link rel=preload>` dela → Alberto troca o elemento Image por um Code Embed com `<img>` do Worker (passo a passo + código pronto) e eu troco o preload do head da home. Também trocar o og:image da home e de `/contact/report-an-error` (usam `capa-v12-rotas299.jpg`, ~278 MB/mês de tráfego) pela versão do Worker (`bulk_update_pages` openGraph.imageUrl).
3. **Fotos que sumiram (16h16) em Destinos de Aventura e Recordes:** às 16h17 todas carregavam no espelho; provável falha passageira do Worker durante as publicações seguidas. Confirmar com o Alberto; se voltar, investigar (limite diário de requisições do Worker? deploy com ~21 mil arquivos?). Regra nova: juntar mudanças em menos pushes.
4. **Radar "Altos e baixos no mundo da aventura": "Última semana" com 0 entradas** (pedido 16h18, corrigir). Causa achada: `v1/radar/radar-dados.json` (versão 2026-12-12) tem 13 assuntos ativos e o mais recente foi atualizado em 12/12; a aba conta os assuntos com `atu` nos últimos 7 dias, então desde 19/12 dá 0 (o radar-home 1.0.11 abre no "Último mês" quando a semana tem menos de 3, mas a aba continua mostrando 0). Correção em duas partes: (a) conteúdo: atualizar o Radar com notícias da semana (pesquisa na web, itens novos na coleção Radar `6b0980a99af63138cccd2430` nas 4 línguas e `radar-dados.json` com `pub`/`atu` novos), e combinar com o Alberto uma rotina semanal (tarefa agendada?); (b) código: radar-home 1.0.13 esconde a aba "Última semana" (ou mostra "sem novidades nesta semana") quando tiver 0, e a página /radar idem. Scripts: página da home `wasradarhome9` 1.0.12 (`v1/radar/radar-home-1.0.12.js`).
5. Semáforo (tema agora **1.1.34**), Burocracia, número do tráfego: passam na frente se vierem.

## A1. Pendências novas pedidas no chat 58
1. **Foto de Oleg e Sophie Bely para o perfil deles em Grandes exploradores** (pedido 16h17): achar foto livre (Commons) ou combinar com o Alberto; gravar pelo CMS gravar (foto pelo Worker).
2. Página `/on-this-day` (calendario-1.2.0.js): pode ter o mesmo piscar preto no tema claro ao trocar de mês (não conferido).
3. Burocracia: os 10 países com ficha própria ainda carregam 1.0.6 (só a principal está em 1.0.7); se for preciso o enquadramento novo nas fichas, trocar os 10 rodapés para 1.0.7. Frase "Com passaporte de Brasil/Japão" sem artigo (mesmo texto antigo). 31 países pequenos sem contorno no mapa (Natural Earth 1:110m; estão na lista e na busca).
4. Ferramenta Reenquadrar: conferir com o Alberto se a caixa "Não sou um robô" aparece no Chrome dele depois de Cmd+Shift+R (no navegador embutido aparece).

## A2. Endereços em inglês (continua). LEIA: `backup-webflow/slugs-ingles-2026-12-20/LEIA.md`
1. Feito: pastas (chat 56), /travel-requirements e /alerts (57), leva 2 com 18 páginas (58, `leva2-paginas.json`).
2. Falta: páginas do World (o mini mapa usa o slug como chave: estender a ponte do tema como na leva 2, tabela P) e /guias-de-destino, /reenquadrar, páginas internas. Para cada leva: tema novo com a ponte + `bulk_update_pages` + CSV completo de 301 (partir de `redirects-2026-12-20-leva2.csv`).
3. Trocar links antigos nos dados (menu, busca, linha do tempo, Neste dia, recordes, CMS, o "← Filmoteca" do modelo Filmes) pelo workflow, com backup; tirar a ponte no fim.

## B. Tráfego
1. Alberto, 21 e 22/12: número do dia (meta 1 a 3 GB/dia).
2. Foto do Manaslu quebrada em 4 corpos; campos de imagem do CMS no CDN (avaliar).

## C. Conteúdo: Europa (LEIA `backup-webflow/destinos-europa-2026-12-20/LEIA.md`) — não andou no chat 58
1. Feitos: Albânia, Alemanha, Andorra, Bélgica.
2. **Próximos, na ordem:** Bielorrússia (**modo alerta**, `e48.py` como modelo), Bósnia e Herzegovina, Bulgária, Dinamarca, Eslováquia, Estônia, Finlândia, França, Hungria, Irlanda, Kosovo (alerta, status disputado), Letônia, Liechtenstein, Lituânia, Luxemburgo, Macedônia do Norte, Malta, Moldávia, Mônaco, Montenegro, Noruega, Países Baixos, Polônia, Reino Unido, Tchéquia, Romênia, San Marino, Sérvia, Suíça, Ucrânia (**modo alerta**), Vaticano; depois os territórios.

## D. Esperando o Alberto (antigas)
- Perguntas 1 a 20 (menos a 18), 26, 27, 29, 30, 31.
