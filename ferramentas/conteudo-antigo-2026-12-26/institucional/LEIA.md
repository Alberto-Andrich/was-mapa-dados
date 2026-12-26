# Lotes 1 a 4: autores, países, institucionais e Histórico A (26/12/2026)
Estado: tudo lido nas 4 línguas e **filas finais prontas**. Nada gravado. Segunda leitura feita: ver `SEGUNDA-LEITURA.md`.

| Arquivo | Para quê |
|---|---|
| `../../cms/fila/historico-a-revisao-2026-12-26.json` | fila final, 8 textos, 12 itens-língua |
| `../../cms/fila/autores-a-revisao-2026-12-26.json` | fila final, 5 autores, 6 itens-língua |
| `PROPOSTA-sete-cumes.json` | 4 itens-língua; **só depois do sim do Alberto** |
| `paginas/pt-*.json` | português das páginas fixas, para a ferramenta de elementos |
| `paginas/APLICAR-PT.json` | o mesmo português, junto: nós que aceitam o texto inteiro e, à parte, os 8 com formatação (`monta_aplicar_pt.py`) |
| `paginas/nos-*-<língua>.json` | en, es, fr: `localeId` e `nodes` para `update_static_content` |
| `paginas/pt-blocos-antigos.json`, `paginas/formulario-newsletter.json` | dois casos a conferir antes (abaixo) |
| `LER-historico.md`, `LER-autores.md` | textos como ficam, para a segunda leitura |
| `ANTES-DEPOIS.md`, `PERGUNTAS.md`, `APOIO-VISIVEL.md` | mudanças, dúvidas, pedidos de apoio à vista |

## Gravar o CMS
1. `gravar.py` com a fila em modo **teste**.
2. `python3 ferramentas/uma-foto/confere_trava.py <fila> <backup novo>`. Só gravar com PODE GRAVAR.
Com os backups das 12h27 e 12h30, as duas filas deram PODE GRAVAR.

## Páginas fixas em português
Cada item de `pt-*.json` traz `nodeId`, `texto_antigo`, `texto_novo` e `formatacao_interna`.
- `formatacao_interna` vazia: pode trocar o texto inteiro.
- Com negrito, link ou quebra de linha: **não trocar o nó inteiro**. Usar `por_partes`: o id de cada pedaço de texto, com o antigo e o novo. Os ids dos pedaços vêm da árvore de 25/12: conferir se o texto do pedaço é o mesmo antes de trocar. Se a ferramenta não aceitar esse id, trocar à mão no Designer.
- Fazer o português antes das outras línguas e reler as 4 depois. Não testei se a troca do português mexe nas traduções.

## Conferir antes
- **Blocos antigos.** Quem somos e Onde estamos ainda têm dentro a versão velha (classes `pg-equipe-*` e `sobre-*`), sem tradução em inglês e espanhol. Parecem escondidos; não dá para confirmar pela leitura. Escondidos: ignorar `pt-blocos-antigos.json`, e vale apagá-los um dia (peso e dois H1 na página). Visíveis: aplicar.
- **Quem somos tem ainda dois blocos novos** com a mesma lista (`90998d09...` e `c88e3897...`). Ver se um deles está escondido. As trocas valem para os dois.
- **Conselho Técnico** só existe no bloco antigo de Quem somos: se ele estiver escondido, o conselho não aparece no site.
- **Newsletter:** na leitura, os campos do formulário em en, es e fr estão em português ("informe seu nome completo", "Aguarde..."). Pode haver script que troca. Se não houver, usar `formulario-newsletter.json`.
- **Texto das fotos (alt):** as 8 fotos de Conhecendo a WAS têm o mesmo alt, "Expedição... Salar de Uyuni", nas 4 línguas em português. O alt do mapa de Onde estamos também só existe em português.

## Países
Trocar a descrição de SEO do modelo `64deae254b5dc28b3180422e` em pt, en e es (tabela em `ANTES-DEPOIS.md`).

## Refazer e testar
`python3 -B testes_cms.py`, `python3 -B testes_paginas.py`: usam a leitura real, sem rede. Montar de novo: `monta_cms.py historico|autores <backup>` e `monta_paginas.py`. A proposta do Sete Cumes não trava mais a fila principal.

## Vistos fora destes lotes (não mexi)
- Lote 7: Fernando Barros ("somado ao olhar", "dão destaques para"); vírgulas em Rapha Raine, Fred Furtado, Marlon Macarini, Ruver Bandeira e Entre Trilhas.
- Lote 16: o país "Bangladeche" tem o nome no CMS; trocar lá também para "Bangladesh".
- Resumos curtos demais para o Google em lançamento, Mike O'Shea, prevenção, Nepal, Uyuni e edital.
- A página Contato não foi lida hoje (sem cópia nova).
