# Páginas de autor: resumo curto, seção vazia e rótulos (25/12/2026)
**Estado: pronto para testar, NÃO ligado.** O HTML real da página não está no repo. O teste foi feito em páginas imitadas.

## Qual página é
Os autores ficam em **/autores/<nome>** (18 na busca), não em /staff.

| | Autores | Equipe |
|---|---|---|
| Endereço | /autores/ (en, es, fr: /en/autores/ etc.) | /staff/ (159) |
| Modelo | `64deae254b5dc28b31804207` (detail_autores) | `64deae254b5dc28b31804247` (detail_staff) |
| Coleção | `64deae254b5dc28b318043d1` | `64deae254b5dc28b318042a4` |

Fonte: `backup-webflow/compartilhar-2026-12-22/paginas-antes.json`. O script não age em /staff. Se lá também houver esses rótulos, é preciso versão nova.

## O que o script faz
`v1/autores/autores-1.0.0.js` (6,8 KB; 2,9 KB comprimido)
1. **Resumo:** até 4 linhas, termina em palavra inteira e "…", e se refaz quando a largura muda. Só age em cartão com link para `/historias/...`; o texto inteiro continua na página da história. O leitor de tela ouve o mesmo resumo que se vê.
2. **Seção vazia:** se todas as listas entre um rótulo e o próximo título estiverem sem item, somem as listas, o rótulo e a moldura que ficar vazia.
3. **Rótulos:** Histórias, Fotos, Vídeos e Outros autores, na língua do endereço. Menu, rodapé e cartões ficam de fora.
4. Não põe cor. Se a página for diferente do esperado, não mexe.

Só usa o que é padrão do Webflow (`w-dyn-list`, `w-dyn-item`, `w-dyn-empty`, `w-richtext`), o endereço das histórias e o texto dos rótulos, que veio do relatório de pendências. **Nenhuma classe própria do modelo foi confirmada, e nenhuma é usada.**

## Ler antes de ligar (Webflow, modelo `64deae254b5dc28b31804207`)
1. A árvore da seção **Histórias**: o elemento do rótulo, a lista, o item, onde está o link para a história e o elemento do resumo. Ver a qual campo ele está ligado (`historia` ou `historia-html`), e se é texto simples, Rich Text ou Embed.
2. A árvore de **Vídeos**: há uma lista (`w-dyn-list`) depois do rótulo? O rótulo está fora do item? Se não houver lista, o script deixa a seção como está.
3. O texto exato dos 4 rótulos em cada língua, e se há outros textos fixos.
4. O filtro da lista de histórias: usa o campo `publicar`? As 5 retidas e "Um Amigo na Fronteira" aparecem ali, e este script não as esconde.
5. O código que já existe no rodapé do modelo.

## Onde ligar
No rodapé do **modelo de autores** (não no site todo), depois de o arquivo responder no Worker:
```html
<script defer src="https://was-mapa-dados.albertoandrich.workers.dev/v1/autores/autores-1.0.0.js" integrity="sha384-qU5Bk200Rg3FEOsYx1cB7L5zTR5TjKjyA+3mS9FCVE8tDBzhlyP/osehYWi9mYlj" crossorigin="anonymous"></script>
```
Conferir com uma página só, por exemplo /autores/arthur-simoes: `<html data-was-autores="1.0.0 rotulos=4 vazias=1 resumos=N">`. `rotulos=0` ou `resumos=0` quer dizer que a página é diferente do esperado.
**Desfazer:** tirar essa linha e publicar. O script não grava nada.

## Peso: o conserto de verdade é no Webflow
O script encurta só na tela. O texto inteiro continua no HTML que o robô baixa. Medida nos textos revisados (12 histórias), não na página real:

| Autor (pt) | Histórias | Texto inteiro | Comprimido |
|---|---|---|---|
| Arthur Simões | 3 | 8,2 KB | 3,7 KB |
| Alberto Andrich | 3 | 4,5 KB | 2,3 KB |
| Alexandre Socci | 3 | 3,5 KB | 1,8 KB |
| Valter Patrial | 2 | 3,5 KB | 1,8 KB |

É pouco por página, e são 18 páginas em 4 línguas. O ganho maior é não repetir a história inteira em dois endereços (SEO).

**O campo já existe:** `leading-de-destaque-do-texto`, na coleção de histórias `64deae254b5dc28b318043ce`. Só 4 das 12 histórias o têm preenchido (189 a 359 letras em pt).
**Os textos também existem:** `v1/uma-foto/entrada-1.0.1.json`, campo `r`, 98 a 128 letras, 7 histórias liberadas em 4 línguas. Cabem em 4 linhas.

Passos (conversa principal):
1. Ver onde mais o campo aparece (Home, página de conteúdo). Se aparecer, criar um campo novo, "Resumo curto".
2. Gerar a fila com 7 histórias x 4 línguas (28 itens), só com esse campo. Rodar `gravar.py` em teste, conferir com `confere_trava.py` e gravar.
3. No modelo de autores, ligar o elemento do resumo a esse campo, no lugar do texto da história.
4. Histórias sem resumo ficam com o espaço vazio: preencher todas as que aparecem, ou mostrar o elemento só quando o campo estiver preenchido.
5. Publicar. O script continua útil para os rótulos e as seções vazias; o resumo curto passa por ele sem mudar.

Do mesmo jeito, "Vídeos" vazio e os rótulos ficam melhores no Webflow (visibilidade condicional e tradução do modelo): o robô já recebe a página certa. Se isso for feito, o script pode sair.

## Teste local
`node --check` sem erro. Chromium, um por vez, com o tema 1.1.37 de verdade e os textos reais de 3 histórias: 2 montagens de página x 4 línguas x 390, 768 e 1440 x claro e escuro = 48 combinações, 0 falha.
Conferido em cada uma: rótulos, "Vídeos" some, 3 ou 4 linhas, palavra inteira, menu, rodapé e biografia intactos, contraste de 4,5 ou mais (também trocando o tema com a página aberta), sem rolagem lateral, sem erro. À parte: mudança de largura, lista escondida que abre depois, cartão sem link (não encurta) e 5 endereços de outras páginas (nada muda).

## Pendências
- Ver na página real, nas 4 línguas, 3 larguras e 2 temas. Safari e Firefox não foram testados.
- O texto inteiro pode aparecer por um instante antes de encurtar. Some com o passo 3 do peso.
- /staff não foi avaliada.
