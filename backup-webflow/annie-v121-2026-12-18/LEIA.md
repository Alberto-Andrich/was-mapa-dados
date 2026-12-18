# Mini mapa v121: Annie Peck, rótulos de Orizaba e Popocatépetl (18/12/2026, chat WAS Inicial 21)

- Pendência 12 (16/12): em Annie Peck, os dois vulcões ficam a 1,3° um do outro e, na v98–v120, o rótulo do Orizaba ia para a esquerda, perto dos botões do mapa.
- Mudança: `gerar_perfis.py` aceita `spec['sk']` = {índice do ponto: chave}; a chave troca a longitude na ordem em que os rótulos escolhem o lado (JS: `sk:q[8]` e `x:(q.sk!=null?q.sk:q.xy[0])`). Em `annie_peck.py`, o Orizaba (índice 2) escolhe primeiro (sk −200) e fica à direita; o Popocatépetl vai para cima ou para baixo. Os outros perfis não têm `sk`: nada muda neles.
- `python3 ferramentas/mini/gerar_perfis.py 120 121 annie_peck` (commit 72a82751, deploy do Worker com sucesso).
- Rodapé do modelo de Grandes exploradores (página 6b0837c0a87db1ef502abea0): relido antes (igual ao backup da v120), gravado às 20h22 com v121 (o comentário dentro do rodapé diz "20h30": hora estimada, a certa é 20h22), relido depois (igual a `rodape-template-depois.html`). Espelho publicado às 20h23 (publishTaskId 845b3635-b731-4f36-928d-19f74611ecfb).
- Desfazer: gravar `rodape-template-antes.html` no rodapé do modelo (volta para a v120) e publicar o espelho.
- Conferido 20h27 em /explorers/annie-smith-peck (escuro e claro escolhido): Orizaba à direita e Popocatépetl em cima, os dois longe dos botões. Tema do Chrome devolvido ao escuro.
