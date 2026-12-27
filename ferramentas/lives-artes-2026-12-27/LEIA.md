# As artes das conversas em /lives (1.1.0, 27/12/2026)

PROPOSTA. Nada foi aplicado no Webflow. Pedido do Alberto: ilustrar a página com as artes feitas em 2020.
**43 das 104 conversas** ganham a arte. As outras 61 continuam com a data na coluna da esquerda, sem buraco.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/lives/lives-1.1.0.json` | dados; `r: 1` na conversa que tem arte |
| `v1/lives/lives-1.1.0.js` e `.css` | a lista, com a imagem |
| `v1/lives/pagina-1.1.0-{pt,en,es,fr}.js` | abertura e as 12 primeiras conversas; puxa o js 1.1.0 |
| `montar.py` | refaz o JSON e as 4 páginas |
| `fotos.py` | faz as imagens a partir dos originais |
| `ids.txt` | as 43 conversas com arte |

## O que mudou da 1.0.0
- Arte 4:5 com canto de 5 px: 220 px de largura no computador, 180 no tablet, 150 e 116 no celular, sempre ao lado do texto. No celular estreito, só data, título e nomes ficam ao lado; o resto desce.
- `width` e `height` no HTML (a página não pula), `loading="lazy"` menos nas 2 primeiras posições da lista, `alt` nas 4 línguas.
- Com arte, a data vai para cima do título. Sem arte, fica na coluna da imagem, e os títulos seguem alinhados.
- 8 nomes saíram do @, porque estão impressos na arte oficial: André Fuão, Ana Wanke, JP e Dri, Mariana Britto, Caio Queiroz, Maria Ulbrich, Oscar Bressane e Rose Eidman. A busca ainda acha pelo perfil. Para desfazer: lista `NOMES` em `montar.py`.
- Busca, categoria, ordem, "Mostrar mais" e âncora são os mesmos. Título, descrição e H1 também: valem os de `ferramentas/waslives-2026-12-27/seo.json`.

## Aplicar, nesta ordem
1. **Imagens primeiro.** Com os 43 originais numa pasta fora do repo:
   `python3 -I ferramentas/lives-artes-2026-12-27/fotos.py CASAMENTO.json ORIGINAIS v1/leves-h/lives`
   Tem de dizer "feitas 43 de 43". Saem 86 arquivos, `<id>-640.webp` (640x800) e `<id>-320.webp` (320x400), cerca de 5 MB. Ele para se o arquivo não tiver o tamanho do original: cópia leve não serve.
2. **Subir** `v1/leves-h/lives/` e os 7 arquivos 1.1.0 de `v1/lives/`. Conferir no ar uma imagem, o css, o js e o json.
3. **No Webflow, página `/lives`:** trocar, em cada língua, `lives-1.0.0.css` por `lives-1.1.0.css` e `pagina-1.0.0-<língua>.js` por `pagina-1.1.0-<língua>.js`. Trocar **os dois juntos**: o js novo com o css velho desarruma os cartões.
4. **Publicar só o espelho.** Conferir por amostra: pt e fr, claro e escuro, 1440 e 390. Primeira conversa com a arte do Aconcágua; "Everest" dá 7 resultados; "Mostrar mais" traz imagens; "Mais novas primeiro" fica sem imagem no começo (a última arte é de 1/7). Depois, oficial.

## Desfazer
No Webflow, voltar os dois nomes para 1.0.0 e publicar. Os arquivos 1.0.0 não foram tocados. As imagens podem ficar.

## Tirar ou pôr uma arte depois
Arquivo no ar não se edita. Tirar ou incluir o id no CASAMENTO, trocar 1.1.0 por 1.1.1 em `montar.py` e nas cópias do js e do css, rodar `montar.py ACERVO.json CASAMENTO.json` e, se for arte nova, `fotos.py`.

## Conferido
Chromium local, página simulada, com cópias leves das artes: pt e fr em 1440, 820 e 390, claro e escuro; en em 320 e es em 600; claro também com o `tema-1.1.45.js`. As 104 conversas abertas de uma vez: 43 imagens carregadas, todas 4:5, sem id repetido. Sem erro no console, sem rolagem lateral, sem salto medido ao abrir. Menor contraste dos textos dos cartões no claro: 7,1.

**Não conferido:** a página real no Webflow; as imagens feitas dos originais; Safari e Firefox; leitor de tela.
