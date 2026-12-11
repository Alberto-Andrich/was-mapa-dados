# Perfil Alexandre Socci — atualização pelo dossiê editorial (10/12/2026)

Ordem de Alberto: "siga o dossiê".

## O que mudou (PT, EN, ES, FR)
- Socci passa a ser apresentado como vice-presidente da WAS e membro do Conselho Editorial.
- Brejões Connection: "dirigiu" (não "codirigiu").
- Novas seções: "Corridas de aventura e esportes na água" (#esportes) e "Cinema e televisão" (#cinema).
- Atualizados: abertura, ficha, menu interno, quem é, Rota Polar, oceanos, cavernas, na WAS, card do Brejões, linha do tempo (17 itens), fontes e JSON-LD.
- Campos: corpo, resumo, titulo-seo, descricao-seo.

## Arquivos
- `item-antes_2026-12-10.json`: item como estava antes (os 4 idiomas).
- `final_2026-12-10/corpo-final-<cmsLocaleId>.html`: corpo gravado, idêntico ao que está no CMS (conferido por leitura de volta).
  - PT 64deae2f4b5dc28b318084c2 · EN 6b084c5316d65d07bf2c66dc · ES 6b084c5316d65d07bf2c66dd · FR 6b0db0cbbd280a2da6c9d11f
- `final_2026-12-10/atualizacao.json`, `textos.py`, `montar.py`: textos e montagem.

## Como desfazer
1. Abrir `item-antes_2026-12-10.json`.
2. Para cada idioma, copiar `corpo`, `resumo`, `titulo-seo` e `descricao-seo` daquele idioma.
3. Atualizar o item 64deae264b5dc28b31804755 da coleção 64deae254b5dc28b3180428d (update_collection_items com o cmsLocaleId do idioma).
4. Publicar só no espelho (publish_site, customDomains vazio, publishToWebflowSubdomain true).
Nenhum item ou asset foi apagado.
