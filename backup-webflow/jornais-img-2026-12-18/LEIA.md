# Jornais e revistas: imagens próprias e plano B (18/12/2026, 09h30 de Brasília)

Pedido do Alberto (09h14): na página /conteudo/jornais-e-revistas, várias imagens apareciam como um quadradinho azul com "?".

Causa: as 13 imagens vinham direto do servidor IIIF da Library of Congress (tile.loc.gov), que vem falhando desde 18/12 de madrugada. O script 1.0.1 não tinha plano B para imagem que não carrega.

O que foi feito
1. Workflow novo `.github/workflows/jornais-img.yml`: baixa as imagens listadas em `hemeroteca/imagens-loc.json` para `v1/acervo/jornais-img/<lccn>-<data>-<página>.jpg`. Rodou às 09h15; as 13 chegaram (uma precisou de nova tentativa).
2. `hemeroteca/gerar_jornais.py`: usa a cópia do Worker quando ela existe; senão, o link da LOC. `v1/acervo/jornais.json` regerado: 13 imagens pelo Worker, 0 pelo tile.loc.gov.
3. Script da página 1.0.2 (`v1/acervo/jornais-pagina-1.0.2.js`, registrado como wasacervojornais 1.0.2 e aplicado no rodapé da página 6b24966343e5a0682f03e1c2 às 09h26): se uma imagem falha, some e aparece o cabeçalho desenhado do jornal.
4. Espelho publicado às 09h30. Conferido a 600 px nos temas claro e escuro: imagens carregando, cabeçalhos desenhados nos jornais sem imagem.

Como desfazer
- Dados: copiar `jornais-antes.json` (nesta pasta) para `v1/acervo/jornais.json`.
- Script: aplicar de novo wasacervojornais 1.0.1 na página e publicar o espelho.
- Workflow: apagar `.github/workflows/jornais-img.yml` (as imagens podem ficar).

Quando a LOC voltar, as 4 imagens que faltam (The Sun ×3, L'Italia) entram em `hemeroteca/imagens-loc.json`; o workflow as copia sozinho.
