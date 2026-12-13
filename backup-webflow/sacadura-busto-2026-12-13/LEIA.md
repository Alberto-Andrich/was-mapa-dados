# Pei Xiu (Heróis Invisíveis) e foto de Sacadura Cabral, 13/12/2026

## Pei Xiu
- Item `6b1ee8a4f9810ae89695590f`, nas 4 línguas, publicado (`isDraft` false).
- Foto principal: Yu ji tu (Biblioteca do Congresso dos EUA, domínio público), fileId `6b1ee8a4f9810ae896955907`.
- `v1/herois/herois.json`: Pei Xiu passou para `"pub": true`.
- **Como desfazer:**
  1. Marcar o item como rascunho nas 4 línguas.
  2. Voltar `"pub"` para false em `herois.json`.
  3. Publicar só o espelho.

## Sacadura Cabral (`6b1ee7659558554e0a53140f`)
- A foto do Commons `Sacadura cabral.JPG` mostra um busto de bronze no Museu de Marinha de Lisboa (foto de Carlos Luis M. C. da Cruz, domínio público). O texto dizia "retrato de uniforme".
- **O que foi corrigido:**
  - o alt da foto principal, nas 4 línguas;
  - em PT, o alt, a legenda e o crédito dentro do corpo.
- **Pendente:** o corpo em EN, ES e FR. Os corpos novos já estão prontos em `en-novo.json`, `es-novo.json` e `fr-novo.json` (campo `corpo`). Basta um update com esse campo.
- **Como desfazer:** regravar o corpo PT a partir de `backup-webflow/exploradores-lote-b1-2026-12-13/sacadura-cabral-pt.json` e voltar os alts antigos, que estão nesses mesmos JSON.
