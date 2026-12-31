# Abertura dos perfis: foto e quadro antes do texto (30/12/2026)
**APLICADA e no OFICIAL desde 31/12/2026, 13h23 (Conta 2). O que segue foi escrito antes.**
**Nada foi aplicado.** Preparado para a conversa principal gravar e publicar, primeiro só no espelho.

## O que muda
Um bloco `<style id="was-perfis-abertura">` (`bloco-abertura.html`) no fim do código **head** de duas páginas-modelo. Só CSS (`order`): o HTML, os textos e os scripts não mudam. Vale nas 4 línguas. Nada em v1/ e nada no Worker.

| Página-modelo | page_id | Campo | Antes | Depois |
|---|---|---|---|---|
| Grandes exploradores (`/explorers`) | `6b0837c0a87db1ef502abea0` | head | `explorers-head-antes.html` | `explorers-head-depois.html` |
| Aventureiros e Exploradores (`/aventureiros-e-exploradores`) | `64deae254b5dc28b31804208` | head | `aventureiros-head-antes.html` | `aventureiros-head-depois.html` |

"Depois" = "antes" inteiro + o bloco. O rodapé não muda.

## Aplicar
1. `get_page_freeform_code` (location head) nas duas páginas. Tem de ser igual ao arquivo "antes". Se não for, parar: alguém mexeu; acrescentar só o bloco ao que estiver lá.
2. `set_page_freeform_code`, location `head`, content = o arquivo "depois" inteiro. Uma página por vez. Reler e comparar.
3. Publicar SÓ no espelho. ATENÇÃO: publicar no oficial leva junto tudo o que estiver pendente no site.
4. Ver no espelho, em 1440 e no celular, claro e escuro: /explorers/taqulittuq, /explorers/xuanzang, /en/explorers/ootah-egingwah-seegloo-ooqueah, /aventureiros-e-exploradores/celso-cavallini. Clicar em Compartilhar e num item do índice.
5. Oficial só com o ok do dono.

## Desfazer
Gravar os dois arquivos "antes" no head e publicar.

## Decisões
- **Nome:** tamanho igual ao de hoje (já é grande). O mais longo, "Ootah, Egingwah, Seegloo and Ooqueah", já ocupa 2 linhas no espelho a 1440; maior, quebraria mais.
- **Sem retrato:** só `guilherme-kodja` ("Ainda sem retrato"): fica como hoje. Quando a foto entrar, a ordem nova vale sozinha.
- **Até 991 px** foto e quadro já ficam um embaixo do outro hoje; não mudou.
- **Navegador antigo, sem `:has()`:** vê a página como hoje.

## Opcional, NÃO incluído (decisão do dono)
Limita retrato muito alto a 760 px no computador, sem cortar. Xuanzang: de 640 x 1432 para 340 x 760. Medido só nele. Entra antes de `</style>`:
`@media(min-width:992px){.dw-wrap:has(>.dw-kicker)>.dw-grid2>figure img{width:auto;max-width:100%;max-height:760px}}`

## Testes
Scripts em /home/claude/pa (todos.py, previas.py). Páginas montadas com os corpos lidos do Webflow; o CSS do cabeçalho e o da assinatura foram imitados pelas medidas do espelho e a letra Lato faltava no teste. Falta ver no espelho depois de gravar.

30/12, 21h40: a linha opcional de 760 px foi INCLUIDA pela conversa principal nos arquivos 'depois'.
