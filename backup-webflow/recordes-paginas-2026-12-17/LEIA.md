# Recordes e extremos: páginas próprias para os 24 recordes sem página (17/12/2026, conta que recebeu o dossiê)

Pedido de Alberto (17/12 12:03): cada recorde tem de ter página própria; da página, links para o que o site tem ligado ao tema; e passar pelos outros cards e páginas pondo links de contexto.

Levantamento (pela API, v1/recordes/recordes-dados.json 1.1.0): 91 recordes, 67 com link (campo `l`), 24 sem. Lista e destino planejado:
- Destinos (coleção 6b0837c81c01a8c7356ac72e), 12: lut, vale-da-morte, cherrapunji, baikal, denman, chimborazo, uyuni, atacama, la-rinconada, mar-morto, marajo, kola.
- Grandes exploradores, 6 perfis (7 pessoas): gabeira, harila-tenjen (dupla: 2 perfis), eustace, gabr, molchanov, gabart, kononenko.
- Expedições históricas (6b1914422cd4eee437582df2), 3: apollo-10, artemis-ii, sodebo.
- vescovo: já tem perfil (/explorers/victor-vescovo), só ligar o card.
- megaflash (raio mais longo): sem coleção que sirva; pergunta ao Alberto no fim da fila.

## 1. SEO dos modelos (17/12 12h12)
- Conferido pela API: os modelos de Grandes exploradores e Destinos puxam título SEO, descrição SEO e imagem de compartilhamento (foto principal) dos campos; os locais EN/ES/FR herdam.
- O modelo de Expedições históricas (página 6b1914422cd4eee437582df8) estava sem nada. Às 12h12 o título e a descrição SEO foram ligados aos campos titulo-seo e descricao-seo (OG copia dos dois). Antes: seo {} e openGraph sem imagem. Desfazer: update_page_settings com seo vazio.
- A imagem de compartilhamento (og:image) ligada a um campo não pode ser posta pela API (recusa valor que não seja URL). Fica para o Alberto, no Designer: Page settings do modelo > Open Graph image > ligar a "Foto principal". Mesma falta nos modelos de Descobertas por Acaso, Perrengues, Radar WAS e Filmes; Fotos e Coleções da Filmoteca não têm SEO ligado (ver PERGUNTAS-PENDENTES).
