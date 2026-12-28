# Menu Exploradores em três colunas e página "Exploradores de hoje" (28/12/2026)

**Pronto e testado aqui. Nada foi publicado**, nem mexido em `v1/`, em `worker/` ou no Webflow.

## O que há nesta pasta
- `v1-novos/menu/menu-3.76.js`: o menu, nas 4 línguas.
- `v1-novos/exploradores/hoje/`: a página, corpo nas 4 línguas, estilo e script.
- `VIVOS.md` e `vivos.json`: quem está vivo, com fonte e data, e as dúvidas.
- `GRUPOS.md`: quem dos 26 iria em cada grupo. Só proposta; o Alberto decide.
- `pagina/seo.json`: endereço, H1, título, descrição e imagem de compartilhar, nas 4 línguas.
- Para refazer: `python3 -B vivos.py`, `python3 -B pagina/gerar.py`, `python3 -B menu.py`. Texto se corrige em `pagina/textos.py`. Não editar os arquivos gerados.

## O que muda no menu (3.75 para 3.76)
- **Exploradores:** (1) Exploradores da História, com as 11 áreas e os Heróis Invisíveis; (2) Exploradores de hoje, por área, abrindo a página nova já filtrada; (3) Da WAS, só com "Exploradores", porque os outros grupos não têm página. As duas sugestões ficam embaixo da terceira coluna.
- **Acervo:** "Filmes" vira "Filmes e vídeos"; sai "Vídeos" em breve.
- **Conhecimento, História natural:** entra "As grandes extinções", em breve.
- O cartão "Grande explorador" passa a dizer "Explorador da História".

## Como publicar, nesta ordem
1. Copiar `v1-novos/exploradores/hoje/` para `v1/exploradores/hoje/` e `v1-novos/menu/menu-3.76.js` para `v1/menu/`. Esperar 200.
2. Em `worker/corpos.js`, na lista `CORPOS`, somar:
   `'/world/explorers-today': ['was-exploradores-hoje', '/v1/exploradores/hoje/corpo-1.0.0-']`
3. No Webflow, criar a página `explorers-today` na pasta `world`, nas 4 línguas, com o cabeçalho padrão (`header.pg-avex-section`). H1, título, descrição e imagem em `pagina/seo.json`. Ícone: sugiro `v1/icones-cabecalho/exploradores-rota-1.svg`, o mesmo de Exploradores da WAS, até ele escolher outro. O texto de abertura já vem no corpo.
4. No head da página:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/hoje/exploradores-hoje-1.0.0.css">`
5. No rodapé da página:
   `<script defer src="https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/hoje/exploradores-hoje-1.0.0.js"></script>`
6. Publicar a página e conferir nas 4 línguas. **Só depois** trocar `menu-3.75.js` por `menu-3.76.js` no rodapé do site.
7. Refazer o índice da busca.

Desfazer: voltar ao `menu-3.75.js` e tirar a linha do `corpos.js`.

## Testes
- `testes/menu_t.py`: adaptado do `/tmp/menu_t.py`. 4 línguas; 1150, 1180, 1280, 1366, 1440 e 1920 px; gaveta em 320, 360, 390, 768 e 1149 px; com e sem o script de sugestões. Nada cortado nem sobreposto, e a barra ficou igual à da 3.75. Abaixo de 1150 px o site já usa a gaveta.
- `testes/pagina_t.py`: 4 línguas, claro e escuro, 6 larguras, filtro, endereço com `#montanhas`, contraste de 4,5 ou mais, botões de 44 px.
- Os dois rodam fora do site, com uma página de mentira. Falta olhar na página real do Webflow, nos dois temas e no celular.

## Cuidados
- Na página nova não há "relacionados", nem ligação entre perfis. Manter assim.
- Página nova de grupo: conferir com a Conta 1 antes de pôr nomes juntos.
- Para acender um grupo no menu: somar o item em `Da WAS`, no `menu.py`, na ordem do Alberto: Exploradores, Mestres, Referências, Especialistas, Documentaristas, Autores, Fotógrafos.

## O que ainda falta da decisão das 18h
- As 11 páginas de área ainda misturam vivos e mortos. Falta separar em "Na história" e "Em atividade hoje". Enquanto isso, a coluna 1 leva a páginas onde os vivos também aparecem.
- O título dessas páginas ainda diz "Grandes exploradores".
- Foto: Anna Roosevelt, Bill Stone e Victor Vescovo não têm retrato livre; o cartão mostra o lugar ou o submarino, e a legenda diz isso.
