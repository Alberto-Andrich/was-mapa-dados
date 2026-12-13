# Cards: fotos quebradas e créditos sobre a foto (13/12/2026)

Pedido do Alberto (15h05), a partir de um print de /mundo-was/grandes-exploradores, "Últimos publicados".

## Causas

1. **Fotos quebradas nos perfis novos** (Wilson, Cook, Dejnev, Fossett, e qualquer perfil novo):
   - O bloco "fotos leves" troca o `src` das imagens escondidas `#gp-src .gp-d img` pela cópia WebP do Worker (`/v1/leves/<chave>-960.webp`) e guarda o original em `data-orig`.
   - Depois, o `wasultimospublicados-1.1.0.js` monta os cards copiando `img.src`, que a essa altura já é o endereço trocado.
   - Nas fotos novas essa cópia ainda não existe (dá 404). O card nasce com esse endereço e sem `data-orig`, por isso a volta automática ao original não acontece.
   - Os campos do CMS estão certos.
2. **Crédito solto no corpo do card:** o `waslegendas-1.0.23.js` insere `<p class="ds-card-cred dw-card-cred">` depois da foto. O parágrafo fica entre a foto e a categoria, com altura e quebra diferentes em cada card.

## Correção

O script novo `v1/cards/cards-1.0.0.js`, servido pelo Worker, não altera nenhum arquivo já publicado:
- **Fotos:** se uma imagem com `src` em `/v1/leves/` falhar, ele tenta o outro tamanho e depois o original. O original vem do `data-orig` de uma imagem igual na página ou é procurado pela chave do arquivo.
- **Créditos:** `.ds-card-cred` vira uma faixa de uma linha sobre a base da foto, com letra branca de 11 px e fundo escuro translúcido. O texto completo fica no `title`. Vale para os dois temas e as 4 línguas.

## Onde foi ligado

- **Rodapé da página Grandes exploradores** (6b06eba4a94eb08bc36d10e3): o código anterior foi mantido inteiro, e a linha do script foi acrescentada no fim.
- **Uso no site todo:** basta carregar o mesmo script uma vez, no tema ou no rodapé do site. Ele tem uma guarda (`window.WASCARDS`) contra carga dupla.

## Como desfazer

Colar `grandes-exploradores-footer-antes.html` de volta no rodapé da página e publicar só o espelho.

## 13/12, 15h35: cards 1.0.1 e recorte de Dejnev (pedido do Alberto às 15h19)
- `v1/cards/cards-1.0.1.js`: é a 1.0.0 mais o enquadramento dos retratos nos cards.
  - Retratos verticais descem para 50% 15%.
  - Daniel Boone: zoom de 1,4× no rosto (transform + clip-path, sem mexer no layout).
  - De Agostini: posição 50% 58%, para o queixo não ser cortado.
  - O enquadramento roda mesmo quando a 1.0.0 já está carregada.
  - Como desfazer: voltar o carregador para `cards-1.0.0.js`.
- `ferramentas/fotos-leves/recortes.py`, `ferramentas/fotos-leves/commons-recortes.txt` e um passo novo em `.github/workflows/fotos-capas.yml`: recortam fotos do Commons.
  - Primeiro recorte: o busto de Dejnev no envelope soviético de 1973, em domínio público. Sai em `v1/leves-h/dezhnev-envelope-1973-busto-1600.webp`.
  - Como desfazer: tirar a linha do passo `recortes` do workflow.
- Página Grandes exploradores (6b06eba4a94eb08bc36d10e3): recebeu o script registrado `wascards101` (1.0.1), que carrega `cards-1.0.1.js`. Ele foi reaplicado às 15h58, porque outro assistente tinha trocado a lista de scripts da página. Como desfazer: remove_page_script wascards101.
- Eratóstenes (6b1edb2532f8e0f592386528): o campo `foto-principal` estava vazio (null) nas 4 línguas e passou a ter a pintura de Strozzi (fileId 6b1ee5dd6653390a4317638d). Como desfazer: esvaziar o campo nas 4 línguas.
- Dejnev: o recorte do busto (`dezhnev-envelope-1973-busto-1600.webp`) está na fila do Action "Fotos capas". Quando o arquivo existir no Worker, trocar a `foto-principal` do item 6b1edc7a31b70066b736d69d nas 4 línguas e a imagem de abertura no corpo. Legenda sugerida: "Representação artística de Semyon Dejnev em envelope soviético de 1973 (não há retrato autêntico). Domínio público."
