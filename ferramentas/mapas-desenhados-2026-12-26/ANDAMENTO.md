# Mapas da WAS no lugar dos desenhados: andamento (26/12, noite)
Regra do Alberto (26/12, 19h06): pessoa, guia, lugar, rota ou expedição usa o mapa da WAS, um por página, com tudo. Desenho só histórico ou de referência.
- **Lotes 1 e 2: PRONTOS em `v1/mini/`, nada publicado.** `mini-mapa-v145`, `mini-mapa-aventureiros-v6`, `mini-mapa-destinos-v89`, `mini-mapa-reportagens-v7`, `mini-mapa-expedicoes-v1`. Agora só mudam com número novo.
- **Falta (conversa principal):** enviar ao GitHub e seguir `APLICAR.md`. Fontes em `FONTES-V145.md`.
- **Lote 3:** dados prontos, não juntados. Ver `lote-3/JUNTAR.md`. Ensaio sobre a v89 e a v145: 32 e 2 mapas trocados, sem erro.
- **Conferido:** `conferir_v145.py` em TUDO CERTO; `node --check` nos 5; tela por partes, sem falha na versão final do teste: 1 (exploradores, claro, escuro, celular e computador, com e sem MapLibre), 2 (sem WebGL e sem o arquivo, 4 línguas), 5 (os 23), 6 (10 aventureiros), 7 (16 reportagens, 37 expedições, botões de Flávio Leão). As partes 3 (4 línguas) e 4 (destinos) rodaram na versão das 21h50; depois dela só mudou o botão de vista de Flávio Leão, testado na parte 7.
- **Não conferido:** satélite de verdade, página inteira do Webflow, rodapés de hoje. Reportagens testadas com corpo de mentira. Destinos na tela: só Aconcágua, Kilimanjaro e Mammoth.
- Refazer: `junta.py`, `rotas_v145.py`, `textos_v145.py`, `gerar_v145.py <pasta>`, `conferir_v145.py <pasta>`, `teste/teste-v145.py <telas> <pasta> <parte 1 a 7>`. Precisa de shapely, scipy, pillow, playwright (/usr/bin/google-chrome), MapLibre 5.24.0 em /tmp/ml (`npm pack`) e Natural Earth em /tmp/t/ne (ver `terra.py`).
- Feito antes: Léo Papini (`mini-mapa-aventureiros-v5`), no oficial desde 26/12, 20h15.
