# Radar WAS: 4 assuntos novos (12/12/2026)

## O que tem aqui
- `radar-itens-existentes.json`: cópia de segurança, lida em 12/12/2026, de 3 itens da coleção Radar WAS (`6b0980a99af63138cccd2430`, site `5c8fb586e1e6032286bcf1ef`), nas 4 línguas (PT, EN, ES, FR): `bird-flu-subantarctic-wildlife`, `super-el-nino-2026` e `chiricahua-new-national-park`. Nenhum deles foi alterado.
- `novos-itens-rascunho.json`: os 4 itens novos prontos para criar no CMS, com todos os campos e o corpo da matéria nas 4 línguas, no mesmo formato dos itens existentes:
  - `death-valley-lake-manly-2026`
  - `wiinipaakw-james-bay-protected-area`
  - `patagonia-fire-emergency-2026-27`
  - `kangra-winter-trekking-ban-2026`

## Situação em 12/12/2026
- **Nada foi criado no Webflow.** O envio das fotos para o Webflow foi bloqueado pela checagem de permissões desta sessão. Por isso, os itens não foram criados e o site não foi publicado.
- Os 4 assuntos continuam fora do `v1/radar/radar-dados.json`, porque ainda não existe a página `/radar/<slug>`. Eles estão em `v1/radar/radar-propostas-2026-12-12.json`.

## Marcadores que faltam preencher no rascunho
- `{{IMG}}`: endereço hospedado da foto, depois de enviada ao Webflow.
- `{{ASSET_ID}}`: id da foto, para o campo `foto-principal`.
- **Kangra:** ainda tem `{{ALT}}` e `{{LEGENDA_E_CREDITO}}`.
  - Não consegui confirmar o autor e a licença de uma foto livre da serra Dhauladhar, porque o Wikimedia Commons não abriu desta sessão.
  - A proposta é reusar a foto do assunto `himalaya-trekking-disasters-2026`, com o crédito dele, ou escolher outra foto livre.

## Fotos escolhidas
O autor e a licença foram confirmados por fontes que citam cada arquivo. Vale conferir na página do Commons antes de usar.

| Assunto | Arquivo | Crédito | Observação |
|---|---|---|---|
| Vale da Morte | `File:LakeManly201003.jpg` | TimShell, CC0 | É de 2010, numa cheia anterior; a legenda diz isso. |
| Baía James | `File:James_Bay_(MODIS_2018-09-14).jpg` | NASA (MODIS), domínio público | Imagem de satélite. |
| Patagônia | `File:Parque_Nacional_Los_Alerces_-_Chubut_-_Argentina_-_panoramio_(2).jpg` | littletroll, CC BY-SA 3.0 | Antes de usar, confira se não aparece nenhuma pessoa identificável. |

## Como criar (quando houver permissão)
1. Enviar cada foto como asset do site.
2. Criar cada item em `create_collection_items`:
   - primeiro o item em PT (`cmsLocaleId` `64deae2f4b5dc28b318084c2`);
   - depois as variantes EN, ES e FR com o mesmo `id`;
   - todos como rascunho, sem usar `publish_collection_items`.
3. Publicar só no subdomínio do Webflow:
   - usar `publish_site` com `customDomains: []` e `publishToWebflowSubdomain: true`;
   - nunca publicar no domínio worldadventuresociety.org.
4. Conferir `https://was-mirror.webflow.io/radar/<slug>`.
5. Só então mover os itens de `radar-propostas-2026-12-12.json` para os "ativos" em `v1/radar/radar-dados.json` e pôr o `fr` em `radar-fr.json`.

## Como desfazer
Para tirar do ar, nunca apague nada:
- passe os itens para rascunho com `unpublish_collection_items`, ou arquive-os com `isArchived: true`;
- tire os 4 itens de "ativos" no `radar-dados.json`.

Os itens existentes não foram alterados. Se algum dia for preciso restaurá-los, os dados estão em `radar-itens-existentes.json`.
