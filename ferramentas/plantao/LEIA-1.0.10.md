# Home · Plantão WAS 1.0.10: meio cartão à vista e seta (27/12/2026)
Pedido do Alberto (iPhone 16 Pro Max): o segundo cartão da fileira saía quase inteiro e ninguém percebia que dava para rolar. **Nada foi publicado.**

## O que muda (só `v1/plantao/home-plantao-1.0.10.js`; = 1.0.9 + isto)
- Largura dos cartões da fileira: o próximo aparece sempre 48%. Até 560 px, 1 cartão e meio; até 800, 2 e meio; até 1060, 3 e meio. Antes eram 210 px fixos (em 440 px o segundo aparecia 88%).
- Seta vermelha redonda (#b90000, borda branca, 48 px) no meio da foto, na borda direita. Balança 3 vezes quando entra na tela (não com movimento reduzido). Tocar, ou arrastar a partir dela, passa um cartão. Some no primeiro toque ou na primeira rolagem da fileira.
- "Não volta naquela visita": `sessionStorage`, chave `wasPlantaoSeta`. **Para ver a seta de novo no teste, abrir a página em outra aba.**
- Título com até 7 linhas nessa fileira (eram 5), porque em 320 px o cartão ficou mais estreito.
- Computador (acima de 1060 px): igual ao 1.0.9, sem seta.

## Aplicar
1. Subir o arquivo e esperar o Worker responder com ele.
2. Webflow, Home (`64deae254b5dc28b31804160`), rodapé: o script **registrado** `wasplantaohome`. Registrar a versão **1.0.10** e aplicar no lugar da 1.0.9, mantendo os outros scripts e a ordem:
   - `https://was-mapa-dados.albertoandrich.workers.dev/v1/plantao/home-plantao-1.0.10.js`
   - `sha384-5tTK8yvLFbE9dBYYk68Pj0mwySRzi2yJ2P9aHuevayDKZlkJrFE6GVeDSRCg3JX2`
3. Publicar no espelho e olhar a home no celular, claro e escuro.

**Desfazer:** `wasplantaohome` de volta para 1.0.9 (`sha384-julCBBUO+ifiAcfiaeLcua5tN0Zy376p3lXllNLmNTZa+U+LBo2NllnxxM5V1Kc6`).

## Teste
Página de ensaio local com os dados do repositório, **não a home real**. Só Chromium; o Safari do iPhone falta conferir no espelho. Programa e capturas: `/home/claude/w80/plantao-seta/` (`testa.py`, `extra.py`), fora do repositório.
- 7 larguras (320 a 1440), claro e escuro, 4 línguas: próximo cartão sempre 48%, seta sobre a foto sem cobrir texto, nada vaza, sem erro de script.
- Um título em espanhol ainda corta em 320 px (no 1.0.9 eram dois).
- Computador, 1061 e 1440 px: posições, tamanhos e cores idênticos ao 1.0.9.

## Outras fileiras da home (só lista, nada mudado; contas pelo CSS, supondo 16 px de margem)
| Fileira | Onde | Próximo cartão no celular |
|---|---|---|
| Grandes exploradores | `v1/site/home-head-1.0.1.css`, `.ge-4col` (78% até 479 px) | só 22% a 24% de 320 a 440 px: pouco à vista, em todo celular |
| Filmes, no bloco das séries | `v1/home/serie-home-1.2.0.js`, `.wsh-fi` (até 270 px) | 18% em 320, 20% em 360, 27% em 390, 45% em 440: pouco à vista nos menores |
| Abas de Destinos e do Radar | `.dsa-tabs`, `.rdh-tabs` | são abas de texto, não cartões; as de Destinos já têm a borda esmaecida, ver a do Radar no aparelho |

Nenhuma repete o defeito do Plantão (cartão quase inteiro); nas duas primeiras é o contrário, aparece pouco.
