# Reportagem de Socotra: antes da troca de 24/12/2026

Conteúdo lido do Webflow às 14h30 de 24/12/2026, antes de qualquer gravação. Texto novo: `dossies/conferencia-seguranca/SOCOTRA-REPORTAGEM-FINAL-2026-12-24.md`. Tudo foi gravado só como rascunho; nada foi publicado por este trabalho.

## Arquivos
- `reportagem-pt|en|es|fr.json`: textos com HTML, por nó (página 6b0758ef3ca17c7561d8f6c0).
- `reportagem-arvore-elementos.json`: árvore inteira, com classes, atributos, links e legendas (inclui os cartões apagados).
- `metadados.json`: título e descrição do Google e de compartilhamento, e JSON-LD, nas 4 línguas.
- `home-territorios-pt-en.json` e `home-territorios-es-fr.json`: Home (64deae254b5dc28b31804160) e Territórios (6b0791630a3b807f6c9261bc).

## Como desfazer
1. **Se nada mais mudou no site:** no painel do Webflow, Backups, restaurar o ponto anterior às 14h30 de 24/12. Isso desfaz TUDO o que foi feito no site depois, não só Socotra.
2. **Por texto, em português:** `data_element_tool > set_text` com o id do nó e o `text.text` de `reportagem-pt.json`.
3. **EN, ES, FR:** `data_localization_tool > update_static_content` com o `text.html` do arquivo da língua.
4. **Descrições e JSON-LD:** `data_pages_write_tool`, com `metadados.json`.
5. **Elementos apagados** (voltam com id novo; depois gravar as 3 línguas no id novo): recriar com `data_whtml_builder`, copiando da árvore:
   - cartões `f86acc` (Dinheiro e comunicação) e `f86adc` (Regras da ilha), dentro de `dw-cards` `f86add`;
   - barra dos meses `f86af6` e legenda das cores `f86b00`, depois de `f86add`;
   - caixas `4b2242` (Avisos oficiais) e `f86b04` (Antes de comprar), trocadas por elementos novos;
   - fontes `01440f` (socotra.guide) e `014412` (Minimalist Journeys), depois de `01440c`.
6. **Elementos novos, para apagar:** aviso do topo `cbe94ab3-40e6-fd3c-4e37-a67d22109515`; caixas `6cd70fb1-108d-7e9f-d48e-014247ff11f0` e `5bc89c73-d073-a0ad-db44-220755249736`; fontes `d02831bd-4330-be66-12ae-a99c459507e0`, `61bb9de4-6e12-07d1-3ae6-ed70ec4545df`, `18c5d68b-fccb-6cb8-0f60-517010fc8fb9`, `4f3c1a73-5430-7cb5-a866-6b7e6b959139`, `bcaaff2f-5b45-8507-361c-f5fa0f651abf`, `3e578ccc-9043-1e5b-eb74-7d9ba2f7bd4a`, `30f9d345-2936-3c1c-ff34-04972da1d061`, `8d4a4c7b-68df-9ee7-9db1-22200324e01a`.
7. **Mapa:** texto alternativo em `bf8eb29c-7cfd-b683-033c-e1a2a1fbceb4` (chave altText) e legenda em `97902fcd-8ec6-4fa8-11db-21d6305cea7f` (chave text), com `data_element_settings_tool`.
