# Relatório do que ainda falta fazer (20/12/2026, 15h15, fim do chat WAS Inicial 57)

**Mudou no chat 57:** Burocracia 1.0.4 (mapa sempre escuro, título e conteúdo num painel só); **301 resolvidos** (lista limpa de 55 regras importada pelo Alberto: pastas nas 4 línguas, Burocracia, Alerta, perfis, regras antigas); **/burocracia → /travel-requirements** (+10 fichas) e **/alerta-was → /alerts** (Alerta 1.1.8, Outros serviços 1.0.2, menu 3.35); mosaico antigo fora dos perfis de exploradores (Alberto, Designer); Curaçao duplicado apagado (Alberto); Open Graph ligado em Expedições históricas, Radar, Perrengues, Descobertas (Foto principal) e Filmes (Capa); **capas dos 14 filmes** (quadros do Commons, Worker, CMS nas 4 línguas). O Alerta já tinha H1 e textos certos (item fechado).

## A0. Pedidos do Alberto para o próximo chat (na ordem)
1. **Capa do filme no alto da página do filme** (pedido 15h15): mostrar `v1/filmes/capas/<slug>-1280.webp` (Worker, não o CDN) no topo do modelo Filmes (`/films/<slug>`), com crédito (campo `credito-da-capa`) e texto alternativo; conferir nos 2 temas e no celular. Caminho provável: script no rodapé do modelo Filmes (o slug está no endereço; `v1/filmes/capas/capas.json` tem a lista) ou campo de link no CMS. LEIA: `ferramentas/filmes/LEIA.md`.
2. **Contagem de destinos parada em 100 na home** (código meu, não do Alberto): `destinos-atlas-1.0.1.js` monta com os 100 do Webflow se o JSON do Worker (`/v1/cms/destinos-home-1.json`, 141 KB, 251 destinos) demora mais de 2,5 s, e não remonta quando ele chega. Versão 1.0.2: remontar quando o JSON chegar (ou esperar mais / usar só o JSON). Rodapé da home.

## A1. Endereços em inglês (continua). LEIA: `backup-webflow/slugs-ingles-2026-12-20/LEIA.md`
1. Próximas páginas: About, Content, Contact, Membership (pela API `bulk_update_pages`; conferir scripts que testam o slug antes). Depois as do World: o mini mapa usa o slug como chave → estender a ponte (tabela novo→antigo) ou mini mapas com apelidos ANTES de trocar.
2. Para cada leva: gerar CSV novo COMPLETO (a lista limpa `redirects-limpo-2026-12-20.csv` + as páginas novas nas 4 línguas; tirar `/content/colunas` e `/content/nossos-autores`, que apontam para rascunhos) → Alberto: Delete all + Import (com cabeçalho) → publicar o espelho e testar amostra.
3. Ficam para depois: /guias-de-destino (tem páginas de coleção /guias-de-destino/<tema>), /reenquadrar, páginas internas (dados-lugares, folha-de-fotos-uso-interno, em-breve-k7x27: `wasbusca 1.1.0` testa os nomes antigos).
4. Trocar links antigos nos dados (busca, linha do tempo, Neste dia, recordes, corpos do CMS) pelo workflow, com backup; depois tirar a ponte (tema 1.1.34).

## B0. Burocracia
1. **Passaporte de qualquer país** (199 na base): lista com busca no lugar dos 4 botões; um arquivo por passaporte no Worker (`gerar.py`, lista `PASS`).
2. **Todos os países de destino:** uma página só de ficha (`/travel-requirements?pais=XX` ou mantendo as fichas) em vez de 199 páginas.
3. Alberto olhar no celular (mapa e card). Dúvida: apagar a frase curta "Confirme no consulado…" da abertura, que repete o aviso logo abaixo?

## B. Tráfego
1. Alberto, 21 e 22/12: número do dia no "View details" (meta 1 a 3 GB/dia).
2. B0.4 foto do Manaslu quebrada em 4 corpos; B0.5 campos de imagem do CMS no CDN (avaliar).

## C. Conteúdo: Europa (LEIA `backup-webflow/destinos-europa-2026-12-20/LEIA.md`)
1. Feitos: Albânia, Alemanha, Andorra, Bélgica.
2. **Próximos, na ordem:** Bielorrússia (**modo alerta**: EUA nível 4; `e48.py` como modelo), Bósnia e Herzegovina, Bulgária, Dinamarca, Eslováquia, Estônia, Finlândia, França, Hungria, Irlanda, Kosovo (alerta, status disputado), Letônia, Liechtenstein, Lituânia, Luxemburgo, Macedônia do Norte, Malta, Moldávia, Mônaco, Montenegro, Noruega, Países Baixos, Polônia, Reino Unido, Tchéquia, Romênia, San Marino, Sérvia, Suíça, Ucrânia (**modo alerta**), Vaticano; depois os territórios.
3. Mini mapas dos destinos novos: Alberto olhar no celular.

## A. Esperando o Alberto
- Semáforo do "Quando ir" (tema 1.1.33): ajustes, se vierem, passam na frente.
- Perguntas 1 a 20 (menos a 18), 26, 27, 29, 30, 31 (senha no espelho).
- Nenhum item pendente dele no Designer (mosaico, Curaçao e Open Graph feitos; Alerta já estava certo).
