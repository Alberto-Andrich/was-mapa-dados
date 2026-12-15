# Linha do tempo: fatos novos dos grupos A a D (15/12/2026)

Os grupos vêm de `backup-webflow/linha-tempo-candidatos-2026-12-13.md`. Alberto aprovou os grupos A a D em 14/12, às 14h40 (pergunta 41).

## Como foi feito
- Ferramenta: `ferramentas/linha-do-tempo/adicionar.py <grupo>.py`. Ela acrescenta os itens a três arquivos: `linha-do-tempo-dados.json`, `linha-do-tempo-detalhes.json` (textos, foto e ligações) e `linha-do-tempo-fr.json` (francês). Também grava o lugar de cada fato em `globo-tempo/lugares-fatos.json`. Depois roda `ferramentas/globo_tempo.py`.
- Cada fato tem: texto curto e manchete nas 4 línguas, texto longo de 2 parágrafos nas 4 línguas, ligação para a página do portal, foto do Commons (domínio público ou CC, com crédito) e lugar no globo.
- Fatos conferidos na Wikipédia em inglês. Quando a data depende do critério, o texto mostra as opções: Mundus Novus (1502 ou 1503) e Urais (anos 1720 ou 1730).
- Não guardei cópia dos arquivos antes da mudança, porque o detalhes tem 6,4 MB e o repositório já está grande (pergunta 28).

## Como desfazer
`python3 ferramentas/linha-do-tempo/remover.py lt-a` (ou `lt-b`, `lt-c`, `lt-d`), depois `python3 ferramentas/globo_tempo.py`, commit e push. Também dá para usar `git revert` do commit do grupo.

## Grupo A (16 fatos, ids lt-a01 a lt-a16)
Ptolomeu, Al-Idrisi, Mundus Novus, Waldseemüller, Piri Reis, Mercator 1538, Mercator 1569, Ortelius, Ricci, Dejnev, Gusmão, Bering 1728, Urais, Tupaia, Inō Tadataka e Zelândia.
- No Globo do Tempo, os fatos só aparecem depois que a constante DV do script mudar. Fica para o fim dos 4 grupos (nova versão do globo).

## Grupo B (5 fatos, ids lt-b01 a lt-b05)
Torres em 1606, Weddell em 1823, a pior viagem do mundo em 1911, Ellsworth em 1935 e Fossett em 2002.
- Fora do grupo: Cook em 1908 e o Trieste em 1960, que já estavam na Linha do tempo (n223 e r44).
- Pizarro em Cajamarca espera a pergunta 32 (conquistadores).
- Origem de Torres: o texto mostra as duas versões, Galícia ou Portugal.

## Grupo C (20 fatos, ids lt-c01 a lt-c20)
Santo Domingo, Havana, Pitch Lake, Port Royal, Humboldt em Havana, Citadelle, Gruta Azul, Copán, Tikal, Tijuca, Boiling Lake, Waitomo, Drach, Carlsbad, Tortuguero, Pico da Neblina, Great Blue Hole, Abrolhos, Santa Ana e La Soufrière.
- Datas e medidas com mais de uma resposta aparecem com as opções:
  - Santo Domingo: 1496 ou 1498.
  - Tortuguero: decreto de 1970 ou lei de 1975.
  - Altitude do Neblina: 3.014 m pela medição de 1965 ou cerca de 2.995 m pelo GPS a partir de 2004.

## Grupo D (10 fatos, ids lt-d01 a lt-d10)
Sahure, Harkhuf, Hatshepsut, Necao II, Hanão, Zhang Qian, Xuanzang, Narváez e Cabeza de Vaca, Raposo Tavares e a Grande Expedição do Norte.
- Pedro Teixeira e Roncador-Xingu já estavam na Linha do tempo como rotas e não entraram de novo.
- Datas com mais de uma resposta aparecem com as opções: Zhang Qian (139 ou 138 a.C.), Xuanzang (629 ou 627) e Hanão (século 6 ou 5 a.C.). As datas egípcias aparecem como aproximadas.
- A bandeira de Raposo Tavares é tratada com o tom sóbrio combinado: o texto diz que buscava indígenas para escravizar.

## Globo
O Globo do Tempo passou para a versão 1.7.5, que só troca o DV. O rodapé da página Mapa da aventura (6b072e4ec1da4130bfc80325) foi atualizado. Para desfazer, volte para a 1.7.4 nesse rodapé.
