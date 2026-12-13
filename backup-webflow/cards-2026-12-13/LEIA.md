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
