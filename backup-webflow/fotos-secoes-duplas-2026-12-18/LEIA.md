# Fotos de seção nos perfis separados de Lewis, Clark, Harper e Stuck (18/12/2026, 21h59–22h10)

1. **Campo `fotos-das-secoes`** gravado nas 4 línguas (16 variantes; só esse campo) com as fotos que estavam nos itens antigos (rascunho) lewis-and-clark e harper-and-stuck:
   - meriwether-lewis (6b257925e9dcf51eb005da4b): Missouri Breaks, `fs-1-1` (seção "A dupla", depois do 1º parágrafo);
   - william-clark (6b257925e9dcf51eb005da4d): Cabo Disappointment, `fs-1-2` (seção "A dupla");
   - walter-harper (6b25ae65b859bd36378c4d06): rio Yukon, `fs-0-2` (seção "O filho do Yukon");
   - hudson-stuck (6b25ae65b859bd36378c4d08): Denali `fs-1-2` (seção "O arcediago do Yukon") e geleira Muldrow `fs-2-1` (seção "A dupla").
   Gerador: `ferramentas/fotos-secoes/duplas_lc_hs.py` → `depois.json`. Legendas EN/ES/FR traduzidas das PT dos itens antigos (sem ler os itens antigos nas outras línguas, para poupar). Sem `fs-intro`, de propósito: ela trocaria o 1º parágrafo dos créditos, que diz a data da conferência dos fatos.
   Antes: o campo estava vazio nos 4 perfis novos. Desfazer: gravar `fotos-das-secoes` vazio.
2. **Achado:** o script registrado `wasfotossecoes` 1.0.0 procura o corpo no irmão anterior de `#fotos-secoes`, mas hoje `#fotos-secoes` está solto no body; ele marcava `__d` e não posicionava nada (nenhum perfil mostrava fotos de seção). Não se achou pela API onde ele é aplicado (nem nos scripts da página nem nos do site). Correção pelo carregador: **ajustes 1.0.47** = 1.0.46 + posicionador (acha o corpo pelo `.dw-kicker`; repete até 10 s; marca `__d` para o 1.0.0 não agir depois). **Carregador 1.0.56** chama ajustes 1.0.47. Desfazer: aplicar `wasrolagemmelhorar` 1.0.55. Cópia: `wasfotossecoes-1.0.1.js` (versão de referência, não registrada).
3. Espelho publicado às 21h59 (teste) e 22h07. Conferido por amostra: Lewis PT (escuro) e Stuck FR (escuro e claro escolhido; legenda #4a5361 sobre #e9e4d8). Tema do Chrome devolvido ao escuro.
4. ES de Stuck: "EE. UU.." corrigido para "Estados Unidos" (22h06).
5. **Efeito nos perfis antigos (22h27):** 86 perfis têm `fotos-das-secoes`, e nenhum mostrava as fotos antes do ajustes 1.0.47. Conferido por amostra em /explorers/abel-tasman (PT): as 3 fotos entraram nas seções certas (fs-0-2, fs-1-2, fs-3-1), os 3 créditos foram para "Créditos das imagens e fontes" e o bloco escondido ficou oculto. Nada mais a fazer.
