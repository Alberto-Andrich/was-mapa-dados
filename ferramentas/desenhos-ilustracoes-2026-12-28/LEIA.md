# Desenhos e ilustrações (Acervo): rascunho de 28/12/2026
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. 60 obras, 4 línguas.

## O que tem aqui
- `obras.json`: as 60 obras, com textos, crédito, licença, link interno e o endereço final das fotos. `lista-commons.txt`: os nomes para o robô.
- `textos/`: onde se corrige texto (`lote1.py` a `lote6.py` e `pagina.py`; o "Por que importa" de cada obra fica em `importa.py`, de 20 a 40 palavras). Depois rodar `python3 -B gera_pagina.py`: ele confere (4 línguas, 40 a 70 palavras, tamanho, travessão, link no índice da busca) e refaz tudo. `python3 -B fontes_md.py` refaz o `FONTES.md`.
- `pagina/`: `corpo-XX.html` (o texto inteiro no HTML), `cabeca-XX.html` (título, descrição, og, dados estruturados), `previa-XX.html` (para olhar; `?claro` mostra o tema claro), o script e o estilo 1.0.0.
- `icones/`: 3 propostas (1 desenho e lápis, 2 lápis e onda, 3 mão das cavernas). Sugestão: a 1.

## Como publicar
1. **Fotos:** juntar `lista-commons.txt` em `ferramentas/fotos-leves/commons-capas-2.txt` e rodar "Fotos leves" (faz 1600 e 800). A de Haeckel já existe. Conferir as 120 imagens em `v1/leves-h/`. Enquanto uma foto não chega, o cartão mostra "Imagem a caminho".
2. **Segunda leitura:** feita em 28/12/2026, 60 PODE. Ver `SEGUNDA-LEITURA.md`.
3. Copiar script e estilo para `v1/acervo/` e o ícone escolhido para `v1/icones-cabecalho/desenhos-1.svg`.
4. **Página** no Webflow, cópia da de Mapas, endereço sugerido `/content/drawings-and-illustrations`, sem o script de Mapas. São cerca de 100 KB de texto por língua (sem compressão): melhor o corpo sair do Worker pelo porteiro, como nos Encontros, com o texto no código da página.
5. Pôr título, descrição e dados estruturados de `cabeca-XX.html`. Se o porteiro já põe canonical, tirar o daqui.
6. **Menu:** trocar "em breve" pelo endereço, em Para ver e ouvir. Incluir na busca e no RSS.
7. Olhar no espelho: claro e escuro, celular e computador, zoom e filtros, com as fotos de verdade.

## Dúvidas para o Alberto
1. O endereço `/content/drawings-and-illustrations` serve?
2. Qual ícone: 1, 2 ou 3?
3. "O arqueiro que atira com os pés", de Debret: a segunda leitura recomenda manter. Está de costas, e a legenda explica quem ele era. O Alberto decide.
4. A gravura de De Bry: a segunda leitura recomenda manter, com o aviso "Imagem pouco fiel aos fatos".

## O que ficou de fora e por quê
- **Arquivo pequeno no Commons (menos de 1600 px):** Edward Wilson, Hans Staden, os bichos da Viagem Filosófica (entrou a vista de Barcelos), o Beagle de Martens pintado (entrou a gravura).
- **Não achado em boa versão:** Mutis e Adrien Taunay. **Hodges:** só fotos em preto e branco ou quadro de data incerta.
- **Por cuidado:** Debret com crianças nuas, cenas de castigo, Weiditz com astecas quase nus, arte aborígene.
