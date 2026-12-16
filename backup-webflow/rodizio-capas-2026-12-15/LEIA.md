# Rodízio das capas da home 2.0.0 (15/12/2026 23h05)
Pedido do Alberto (21h49): P1 última grande reportagem, P2 penúltima (fixas); Altos e baixos; P3 último guia de destino; Neste dia; P4 penúltimo guia; Destinos; P5 reportagem sorteada; Recordes; P6 guia sorteado; Grandes exploradores; P7 reportagem sorteada; Biblioteca; P8 guia sorteado; Perrengues; Descobertas; Galeria; P9 reportagem sorteada; Linha do tempo; rodapé. Sorteios sem repetir o que já apareceu.
- Arquivo: v1/home/rodizio-capas-2.0.0.js. Tipo e data de cada painel na tabela DATA (datas de criação das páginas e dos itens do CMS, levantadas pela API).
- Painéis novos de Auroras e Astrofotografia montados pelo script nas 4 línguas (cópia da estrutura de um painel de reportagem).
- Rodapé da Home (código livre): só a linha do src mudou, de rodizio-capas-1.0.1.js para 2.0.0.js.
- Desfazer: no rodapé da Home, voltar o src para https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-1.0.1.js e publicar só o espelho.

## 2.0.1 (15/12 23h30)
Cores de fundo em ciclo de 3 (regra do Alberto 23h00: painel nunca com a cor do vizinho). Depois do Mapa (cor 2): Cor 1, 2, 3, 1... até a Linha do tempo. Escuro #11161d/#000000/#080b0f; claro #e9e4d8/#f7f5f0/#efece5. Ajustes de contraste: links vermelhos dos Grandes exploradores #ef5a48 no escuro, números das abas do Radar e créditos da Biblioteca mais claros. Desfazer: src do rodapé para 2.0.0.

## 2.0.2 e 2.0.3 (15/12 23h45)
Tira do mosaico da Galeria da home (wasmosaico 1.0.5, lista window.__WASMOS_DADOS) a montagem do cume do Carstensz (lugar-carstensz-cume, Mário Simoes), a pedido do Alberto (23h10: montagem, baixa qualidade). 2.0.3 filtra também quando o mosaico carrega depois do rodízio. O mosaico segue com 18 fotos, sorteadas entre 254. Desfazer: src do rodapé para 2.0.1. Cópia do wasmosaico 1.0.5 em ferramentas/baixar/arquivos/.
