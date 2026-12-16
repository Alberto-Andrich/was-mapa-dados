# Home: ordem nova em 23 posições (16/12/2026)

Pedido do Alberto (16/12, 09h50). Arquivo novo: v1/home/rodizio-capas-2.2.0.js (= 2.1.1 com outra lista ORDEM; o resto igual).

Ordem aplicada:
1. Mapa da Aventura (embed antes de #materias-home; já era o primeiro, continua)
2. Grande reportagem: a última publicada
3. Guia de destino: o último publicado
4. Radar
5. Grande reportagem: a penúltima publicada
6. Guia de destino: o penúltimo publicado
7. Neste dia
8. Guia de destino sorteado
9. Destinos de Aventura
10. Grande reportagem sorteada (linha em branco na lista do Alberto; entrou reportagem para Destinos e Recordes não ficarem colados)
11. Recordes
12. Guia sorteado
13. Grandes exploradores
14. Reportagem sorteada
15. Biblioteca
16. Guia sorteado
17. Perrengues da aventura
18. Reportagem sorteada
19. Descobertas por acaso
20. Guia sorteado
21. Galeria
22. Reportagem sorteada
23. Linha do tempo (fora do rodízio, fecha a home)

Mais recentes: o script ordena os painéis pela data de publicação, lida do atributo data-data do painel ou, sem ele, da tabela DATA do script (datas levantadas pela API do Webflow em 15/12). Hoje: reportagens Astrofotografia (15/12 17h49) e Auroras (15/12 15h39); guias Thistlegorm (26/11 15h54) e Bwindi (26/11 15h49). Painel novo: dar data-data="AAAA-MM-DDTHH:MM" (ou incluir na tabela DATA numa versão nova).

Contagem: a ordem pede 6 reportagens e 6 guias (posições 2, 5, 10, 14, 18, 22 e 3, 6, 8, 12, 16, 20). Há 11 reportagens e 6 guias: nenhum repete; as 5 reportagens que sobram ficam na reserva (#rodizio-reserva). Se um dia faltar guia (ou reportagem), a vaga recebe um painel que sobrou do outro tipo, sem repetir, para nunca colar duas seções fixas; só se não sobrar nada a vaga some.

Cores: ciclo de 3 do script recalculado sobre a ordem nova (regra de ouro: nunca a cor do vizinho). CSS de contraste igual ao da 2.1.1.

Rodapé da Home (código livre, página 64deae254b5dc28b31804160): só o comentário e o src do rodízio mudaram (2.1.1 -> 2.2.0). Cópia de antes: rodape-home-antes.json.

Desfazer: no rodapé da Home, voltar o src para https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.1.1.js e publicar só o espelho.

## Publicação e teste (11h00)
- 10h58: rodapé com 2.2.0 e espelho publicado (só webflow.io). Ordem conferida na home do espelho pelo data-rodizio; cores 1·2·3 em ciclo, nenhum vizinho igual (Linha do tempo também).
- Verificador de contraste: escuro zero itens; claro: a dica "Use as setas para ver outros perrengues" (.pgh-dica) ficou 4,46 porque Perrengues caiu na Cor 1, e o H1 invisível (.so-leitor, falso positivo).

## 2.2.1 (11h05) = 2.2.0 + .pgh-dica #4a5361 no tema claro
Testada com o CSS injetado na home do espelho: claro e escuro sem itens (só o falso positivo do .so-leitor). O src do rodapé foi trocado para 2.2.1 SEM publicar de novo (uma publicação por tarefa): vale na próxima publicação do espelho.
Desfazer: src do rodapé para rodizio-capas-2.2.0.js (só o ajuste de contraste) ou 2.1.1.js (ordem anterior).
