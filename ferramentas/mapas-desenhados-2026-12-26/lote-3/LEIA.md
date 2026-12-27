# Lote 3: rotas e lugares que faltavam em 35 páginas (26/12/2026)
Só dados. Nada foi publicado, nem copiado para `v1/`. **Segunda leitura feita em 26/12/2026 por outro assistente: ver `SEGUNDA-LEITURA.md`. Para juntar: `JUNTAR.md`.**

| Estado em `dados-lote-3.json` | Páginas |
|---|---|
| `pronta` | 29 |
| `pronta, sem rota por segurança` | 4: K2, Broad Peak, Gasherbrum I, Nanga Parbat (só expedições históricas) |
| `retida por segurança` | 1: Carstensz (só a legenda muda) |
| `nada faltava` | 1: Iguaçu (as trilhas já estão no mapa, no campo `rio`; o levantamento só contou `lin`) |

Entram 37 lugares, 21 rotas, 7 linhas de rio ou estrada e 15 nomes sobre o mapa, nas 4 línguas.

## Arquivos
- `dados-lote-3.json`: só o que muda em cada página (`entra`, `trocas`, `cap`, `aviso`, `fora`, `sem_fonte_aberta`).
- `mapas-lote-3.json`: o mapa inteiro de 34 páginas, pronto para trocar no `CFG`.
- `fontes.py` e `FONTES.md`: cada coordenada com link e data. `textos.py`, `gera_lote3.py`, `linhas_ne.py`, `linhas-ne.json`, `legendas-atuais.json`: de onde tudo sai.
- `juntar_lote3.py`: junta os mapas às versões novas (ver `JUNTAR.md`).
- `conferir_lote3.py [ne_10m_admin_0_countries.geojson]`: região e país, ordem lon/lat, distâncias, 4 línguas, aviso, travessão e propaganda. Está em "TUDO CERTO"; com erros plantados nas duas leituras, acusou todos.

## Como juntar
Ver `JUNTAR.md`. O programa é `juntar_lote3.py`.

## Mudanças em coisas que já estão no ar
- **Linhas antigas fora do lugar.** O suavizador foi feito para rotas longas (mínimo de 15 km) e, nos mapas de montanha, entorta e desloca as linhas históricas. Vi hoje na v88 em Dhaulagiri, Lhotse, Kangchenjunga e Broad Peak. Nestas páginas as linhas levam `cru:1`, que passa pelos pontos exatos. Outros mapas pequenos, fora do lote, devem ter o mesmo defeito: não conferi.
- **Pontos corrigidos com fonte:** Gondogoro La (7 km), Paiju (7 km), Darbang (7 km), Goecha La (4 km), Hushe (3 km).
- **Mais 3 pontos corrigidos na segunda leitura:** Tashigaon (2 km), Jagat (1,8 km), Renjo La (1,6 km); Gokyo, no mapa do Everest (1 km). As linhas antigas que passavam por eles vão junto.
- **John Rae:** a linha de 1853 sai de York Factory, e não mais de Churchill.
- **Sơn Đoòng:** o mapa da página não mostra mais o alfinete na entrada exata (`so:1`, sem `p`).
- **Sai do mapa:** Lechuguilla (o parque só admite pesquisadores aprovados). A linha de Sơn Đoòng para em Hang Én.
- **Legendas** que falavam de linha vermelha ou tracejada que o mapa não tinha foram acertadas.
- Kosciuszko abre nas caminhadas, com botões "Caminhadas" e "Região".

## Segurança
Paquistão sem rota de acesso, Everest norte só como história (1960), Carstensz sem voo, Sơn Đoòng até Hang Én. Detalhes, fontes e o que segue pendente fora desta pasta: `SEGUNDA-LEITURA.md`.

## O que ficou faltando
- **Sem coordenada em página aberta, ficou fora:** refúgio Tejos, Kambachen, Cala Varques, ponto próprio da caverna Aranui, alto do teleférico de Thredbo.
- **Só o nome, sem a linha:** rios Sentino, Esino e Nolin. **Linha simplificada:** estrada Ma-4020 (3 pontos) e rio Reka (4 pontos).
- **Nomes sem página aberta que confirme:** lista em `FONTES.md`. Já estavam no mapa da WAS e só foram ligados pela rota.
- OpenStreetMap, Overpass, Nominatim e Wikidata recusam a leitura; não contornei. Os trechos entre pontos são retos, com até 26 km nas rotas novas.

## Tela
Abri os 34 mapas num navegador local, sem rede e fora do repositório, misturando as 4 línguas e os 2 temas; 4 também em largura de celular. Nenhum erro, contraste mínimo 4,5. O satélite não abre aqui: falta ver as linhas sobre a imagem de verdade.
