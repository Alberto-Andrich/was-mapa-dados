# Relatório do que ainda falta fazer (20/12/2026, 12h00, fim do chat WAS Inicial 56)

**Mudou no chat 56:** Europa começou: **Alpes albaneses, Suíça Saxônica, vale do Madriu (Andorra) e Hautes Fagnes (Bélgica)**, todos no espelho. **Burocracia 1.0.3** (pedido do Alberto às 11h31): botões do mapa legíveis no tema claro e card de resumo ao lado do mapa (embaixo no celular). **Endereços em inglês:** o Alberto renomeou as 6 pastas no Designer (world, content, about, contact, membership, contact/members-area). A **ponte** no tema 1.1.33 mantém os scripts antigos funcionando. Menu 3.34. Espelho publicado às 11h57 e conferido. Google Analytics: **não há etiqueta instalada** no site.

## A0. Endereços em inglês (prioridade, pedido do Alberto 11h35). LEIA: `backup-webflow/slugs-ingles-2026-12-20/LEIA.md`
1. **Alberto:** 6 redirecionamentos 301 com curinga no painel (Site settings → Publishing → 301 redirects). Tutorial já enviado: `/mundo-was/(.*)`→`/world/%1`, `/conteudo/(.*)`→`/content/%1`, `/sobre-a-was/(.*)`→`/about/%1`, `/contato/area-restrita/(.*)`→`/contact/members-area/%1`, `/contato/(.*)`→`/contact/%1`, `/membros/(.*)`→`/membership/%1`. **Sem eles, os links antigos dentro dos textos e dos dados dão 404 no espelho** (o menu já usa os endereços novos). Depois que ele fizer: publicar o espelho e testar 1 link antigo.
2. Conferido às 11h58: em /world/rota-polar a ponte troca para /mundo-was/rota-polar e devolve /world/rota-polar; o mini mapa (v68) monta com a config própria da reportagem; o menu tem 60 links /world (sobram 17 /mundo-was, vindos de blocos do head do site e da página, que os 301 vão cobrir).
3. **Slugs das páginas** (mapa proposto em `mapa-slugs.json`; corrigir members-area, que fica dentro de contact): começar pelas soltas com `bulk_update_pages`. /burocracia → /travel-requirements (+10 fichas; a Burocracia 1.0.3 já aceita), /alerta-was → /alerts (precisa de alerta-was 1.1.8 aceitando /alerts), /guias-de-destino, /reenquadrar etc. As páginas dentro de /world: o mini mapa usa o slug da página como chave → estender a ponte para slugs (tabela novo→antigo) ou fazer mini mapas com apelidos ANTES de trocar.
4. 301 de cada página renomeada (o Alberto, no painel).
5. Trocar os links antigos nos dados (busca, linha do tempo, Neste dia, recordes, corpos do CMS) pelo workflow, com backup; depois tirar a ponte (tema 1.1.34 sem ela).
6. O script registrado `wasponteenderecos` 1.0.0 ficou sem uso (o site já tem o limite de 15 scripts). Pode ficar.

## B0. Burocracia (pedidos do Alberto às 11h31 e 11h32)
1. ~~Contraste do mapa e card vazio~~ **FEITO (1.0.3, 11h55, 11 rodapés)**: medido em 1440, 820 e 390 px nos 2 temas, 0 textos baixos, ícones 15 a 19.
2. **Passaporte de qualquer país** (199 na base): trocar os 4 botões por uma lista com busca; dados em um arquivo por passaporte no Worker (`gerar.py`: lista `PASS`).
3. **Todos os países de destino, não só os 10 do piloto:** proposta de **uma página só de ficha** (`?pais=XX`) em vez de 199 páginas. Fazer junto com a troca para /travel-requirements.
4. Alberto olhar no celular (mapa e card).

## B. Tráfego (sem mudança)
1. Alberto, 21 e 22/12: número do dia no "View details" (meta 1 a 3 GB/dia).
2. Alberto: apagar o Code Embed do mosaico antigo no modelo Grandes exploradores (B0.2b do relatório anterior); eu publico e confiro 1 perfil.
3. B0.4 foto do Manaslu quebrada em 4 corpos; B0.5 campos de imagem do CMS no CDN (avaliar).

## C. Conteúdo: Europa (LEIA `backup-webflow/destinos-europa-2026-12-20/LEIA.md`)
1. ~~Albânia~~ · ~~Alemanha~~ · ~~Andorra~~ · ~~Bélgica~~ (chat 56).
2. **Próximos, na ordem:** Bielorrússia (**modo alerta**: EUA nível 4, 29/12/2025; usar `e48.py` como modelo), Bósnia e Herzegovina, Bulgária (EUA nível 1, 9/10/2025), Dinamarca (EUA nível 2 terrorismo), Eslováquia, Estônia (nível 1, 31/3/2026), Finlândia (nível 1, 13/3/2026), França (nível 2, 21/10/2026), Hungria (nível 1, 15/4/2026), Irlanda, Kosovo (alerta, status disputado), Letônia, Liechtenstein, Lituânia, Luxemburgo, Macedônia do Norte, Malta, Moldávia, Mônaco, Montenegro, Noruega, Países Baixos, Polônia, Reino Unido, Tchéquia, Romênia, San Marino, Sérvia, Suíça, Ucrânia (**modo alerta**), Vaticano; depois os territórios (Faroé, Gibraltar, Ilha de Man, Ilhas do Canal, Åland, Madeira, Jan Mayen).
3. Mini mapas dos 4 destinos novos: Alberto olhar no celular.
4. Candidato: grutas de Han (Bélgica), ligando o perfil de Martel (fotos fracas no Commons).

## A. Esperando o Alberto (sem mudança, menos o que está acima)
- Semáforo do "Quando ir" (tema agora 1.1.33): ajustes, se vierem, passam na frente.
- Perguntas 1 a 20 (menos a 18), 26, 27, 29, 30 (a pasta /servicos: com os nomes em inglês, a proposta é /travel-requirements na raiz), 31 (senha no espelho).
- Só ele, no Designer: Curaçao duplicado; contagem de destinos parada em 100; imagem Open Graph em 5 modelos; H1 e textos fixos de /alerta-was.
