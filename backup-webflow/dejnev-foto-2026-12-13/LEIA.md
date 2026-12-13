# Dejnev: foto trocada + home "300 rotas" (13/12/2026)

## O que mudou
1. Semion Dejnev (Grandes exploradores, item 6b1edc7a31b70066b736d69d), nos 4 idiomas:
   - foto-principal = envelope soviético de 1973 (busto em sépia + mapa do Estreito de Bering),
     asset Webflow 6b1eecec2e6bf904e6d6f901 (dezhnev-envelope-1973-busto-1600.webp). Antes: foto do mar/cabo.
   - corpo: só a 1ª figura (dw-fig-sm) trocada por essa imagem, com legenda
     "Representação artística… Não há retrato autêntico… Domínio público" (PT/EN/ES/FR).
   - Resto do corpo idêntico. Sobra menor: JSON-LD "image" e créditos ainda citam a foto do cabo (Kap_Deschnjow).
2. Home (página 64deae254b5dc28b31804160): script registrado "was300rotas" 1.0.0 no rodapé troca
   "Quase/Nearly/Casi/Près de 300" por "300" no texto da capa do Mapa (.wascapa-txt). O embed original não foi tocado.
3. Publicado só o espelho (was-mirror.webflow.io), 19:12. Verificado: 4 idiomas com "300 …"; Dejnev PT e FR com o envelope.

## Arquivos
- dejnev-antes.json: item completo nos 4 locales antes da mudança.
- dejnev-novo.json: corpos novos por locale.

## Como desfazer
- Dejnev: para cada locale (PT 64deae2f4b5dc28b318084c2, EN 6b084c5316d65d07bf2c66dc, ES 6b084c5316d65d07bf2c66dd,
  FR 6b0db0cbbd280a2da6c9d11f), update_collection_items com foto-principal e corpo de dejnev-antes.json.
- Home: remove_page_script was300rotas na página 64deae254b5dc28b31804160.
- Depois publicar só o espelho (publish_site, customDomains:[], publishToWebflowSubdomain:true).
