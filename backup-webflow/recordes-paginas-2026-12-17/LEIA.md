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

## 2. Deserto de Lut (recorde "lut"), 17/12 12h40
- Item `6b23fe03357557fe5610ad1b`, coleção Destinos, slug `lut-desert`, PT/EN/ES/FR, continente Ásia (`0a3cdd631394d6dfc8e90c02ad27061a`). Ícone parque-nacional. Categorias "Desertos, Patrimônio Mundial, Recordes" (e equivalentes).
- Antes de criar: slugs lut-desert e dasht-e-lut não existiam (API, filtro por slug).
- Foto: a mesma do card do recorde, `Desierto de Lut, Irán, 2016-09-22, DD 15.jpg`, Diego Delso, CC BY-SA 4.0 (licença relida na API do Commons em 17/12, consulta única para as 12 fotos). Capa `v1/leves-h/rec-lut-1600.webp` (crop 0,0,1,1). Vi a foto antes do alt: kalut ao entardecer. Asset `6b23fe03357557fe5610ad03`.
- Fato com critério (apresentado com as duas opções): chão mais quente 70,7 °C (MODIS, 2005; é o número do card) e 80,8 °C (estudos de 2020 e 2021, dado de 2018; o de 2021 empata com o Deserto de Sonora). O card do recorde ainda diz só 70,7 °C: ajustar o texto do card na passada de links (versão nova dos dados).
- Fontes: UNESCO 1505 (área do bem, kaluts 155 m e 40 km, dunas 475 m, nebkhas 12 m, ventos jun–out, 70,7 °C); NASA Earth Observatory 2024; MODIS (Azarderakhsh et al. 2020, 80,83 °C em 2018); Wikipedia Dasht-e Lut (51.800 km², 87 sítios). Práticas (Shahdad ~95–100 km de Kerman, kaluts 40–50 km de Shahdad, sem taxa de entrada, melhor época nov–fev) vêm de guias de viagem e ficaram com "cerca de" ou "guias dizem".
- Fora: preços (moeda instável); exploradores ligados (nenhum perfil da WAS cita o Lut).
- Mapa: rótulos sem tradução (Dasht-e Lut, Kaluts, Gandom Beryan, Shahdad, Kerman), posições aproximadas.
- Gerador novo (`gerador/`, cópia do do México): região pelo campo continente (dicionário REG), data por D["data"], legenda dos meses por D["mkey"], seção "Para continuar na WAS" (links com prefixo de língua e volta ao card `/records#rec-<id>`), créditos alternam a cor com ela. Dados: `gerador/r01_lut.py`.
- Conferência: os ecos das 4 gravações (que devolvem o que ficou salvo) bateram com os JSON; nenhuma leitura extra para não gastar.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.
- O link para /destinations/death-valley fica quebrado até o destino Vale da Morte ser criado (próximo da fila).
