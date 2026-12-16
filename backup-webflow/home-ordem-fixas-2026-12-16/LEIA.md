# Home: nenhuma seção fixa colada em outra (16/12/2026)

Pedido do Alberto (16/12, 09h13): "Perrengues da aventura" e "Descobertas por acaso" estavam uma logo depois da outra; entre seções fixas tem que haver um conteúdo (grande reportagem).

Causa: a ordem registrada em 15/12 21h49 (rodízio 2.0.0 a 2.0.3) tinha Perrengues · Descobertas · Galeria seguidas (três seções fixas). As demais seções fixas já tinham painel entre elas.

Ordem antes (trecho): ... Biblioteca · P8 guia · Perrengues · Descobertas · Galeria · P9 reportagem · [Linha do tempo]
Ordem agora (trecho): ... Biblioteca · P8 guia · Perrengues · P9 grande reportagem sorteada · Descobertas · P10 guia de destino sorteado · Galeria · P11 grande reportagem sorteada · [Linha do tempo]
(Entre Descobertas e Galeria entrou um guia, para alternar reportagem/guia como no resto da home. Sorteios sem repetir: 11 reportagens e 6 guias, usados 6 e 5.)

Arquivos:
- v1/home/rodizio-capas-2.1.0.js: ordem nova (só a lista ORDEM mudou).
- v1/home/rodizio-capas-2.1.1.js: = 2.1.0 + contraste. Com a ordem nova a Galeria passou para a Cor 1 e a nota "Créditos completos..." (.wmh-nota) caiu para 4,46 (claro) e 4,06 (escuro). Agora #4a5361 (claro) e #8a939d (escuro). Também os números das abas dos Destinos (.dsa-tab sup, 3,83 no escuro, problema antigo) em #8a939d, exceto a aba ativa (vermelha).
- Cores de fundo: o ciclo de 3 é recalculado sobre a ordem nova; a regra de ouro (painel nunca com a cor do vizinho) continua valendo.
- Rodapé da Home (código livre, página 64deae254b5dc28b31804160): só o comentário e o src do rodízio mudaram. Cópia de antes: rodape-home-antes.json.

Publicação: 09h45 o espelho foi publicado com 2.1.0 (só webflow.io). Depois o src do rodapé foi trocado para 2.1.1 SEM publicar (limite de uma publicação): vale na próxima publicação do espelho.

Teste (home do espelho, 1 página): ordem conferida pelo atributo data-rodizio; cores 3·1·2 nos vizinhos de Perrengues/Descobertas/Galeria, nenhum vizinho igual. Verificador de contraste com o CSS da 2.1.1 injetado: escuro zero itens; claro só o H1 invisível para leitores de tela (.so-leitor, 1x1 px, falso positivo). Tema limpo depois (localStorage was-tema e data-tema).

Desfazer: no rodapé da Home, voltar o src para https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.0.3.js (ordem antiga) ou 2.1.0 (sem o ajuste de contraste) e publicar só o espelho.
