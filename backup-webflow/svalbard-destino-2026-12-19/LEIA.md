# Destino Svalbard (Spitsbergen), 19/12/2026 (chats WAS Inicial 27/28)

Item 5 da fila (aprovado pelo Alberto em 18/12 21h56).

## O que entrou
- **CMS Destinos** (`6b0837c81c01a8c7356ac72e`), item `6b264ad50211c08b0c71878a`, slug `svalbard`, 4 línguas (PT criado primeiro sem corpo; depois corpo PT + EN/ES/FR). Continente Europa; ícone perereca-polo; exploradores ligados: 5 (lista em `svalbard-pt-criacao.json`).
- Gerador: `gerador/s01_svalbard.py` (texto 4 línguas e fontes no cabeçalho), `gerador/build.py`, `gerador/mk.py` (`create` e `rest`). Envio por língua: `gerador/envio-<lg>.json` (cópia de `chamadas.json`). fieldData final por língua: `svalbard-<lg>.json`.
- Foto principal: `Aurora_over_Svalbard` (Commons), recorte `v1/leves-h/Aurora_over_Svalbard-efc71fdf-1600.webp`, fileId no CDN `6b264ad50211c08b0c718740`.
- `v1/alerta/destinos-paises.json`: `"svalbard":["sj"]`.
- **Ligador:** `v1/ajustes/ajustes-1.0.49.js` (= 1.0.48 + "Spitsbergen" no perfil de Andrew Irvine leva a `/destinations/svalbard`, nas 4 línguas, com o prefixo da língua). Carregador `wasrolagemmelhorar` **1.0.58** (registrado e aplicado 19/12 06h19; cópia em `carregador/`).

## Como desfazer
- Item: `isDraft: true` não tira do ar; usar `data_publish_tool > unpublish_collection_items` com o id acima (nunca apagar).
- Ligador: aplicar de novo `wasrolagemmelhorar` 1.0.57 (`add_site_script`, header) e publicar.
- destinos-paises: tirar a chave `svalbard`.

## Pendências anotadas
- A interrupção de 19/12 ~06h14 parou a 1ª gravação do corpo/traduções; refeita no chat 28 por um só assistente, conferindo o que já existia.
- Ligador fixo (#xc-var de /dados-lugares ou xclinks): levar a regra do Spitsbergen para lá quando houver ocasião (item técnico condicional).
