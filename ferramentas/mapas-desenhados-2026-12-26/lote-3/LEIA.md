# Lote 3: rotas e lugares que faltavam em 35 páginas (26/12/2026)
Só dados. Nada foi publicado, nem copiado para `v1/`. **Quem conferir não pode ser quem escreveu.**

| Estado em `dados-lote-3.json` | Páginas |
|---|---|
| `pronta` | 29 |
| `pronta, decidir` | 4: K2, Broad Peak, Gasherbrum I, Nanga Parbat |
| `retida por segurança` | 1: Carstensz (só a legenda muda) |
| `nada faltava` | 1: Iguaçu (as trilhas já estão no mapa, no campo `rio`; o levantamento só contou `lin`) |

Entram 40 lugares, 29 rotas, 7 linhas de rio ou estrada e 15 nomes sobre o mapa, nas 4 línguas.

## Arquivos
- `dados-lote-3.json`: só o que muda em cada página (`entra`, `trocas`, `cap`, `aviso`, `fora`, `sem_fonte_aberta`).
- `mapas-lote-3.json`: o mapa inteiro de 34 páginas, pronto para trocar no `CFG`.
- `fontes.py` e `FONTES.md`: cada coordenada com link e data. `textos.py`, `gera_lote3.py`, `linhas_ne.py`, `linhas-ne.json`, `legendas-atuais.json`: de onde tudo sai.
- `conferir_lote3.py [ne_10m_admin_0_countries.geojson]`: região e país, ordem lon/lat, distâncias, 4 línguas, aviso, travessão e propaganda. Está em "TUDO CERTO"; com 4 erros plantados, acusou os 4.

## Como juntar
1. No `CFG` da versão nova, trocar as chaves pelas de `mapas-lote-3.json`: 32 em `mini-mapa-destinos`, 2 em `mini-mapa` (John Rae e Dumont d’Urville). A base é destinos-v88 e v144: se outra versão mexer nestas páginas, rodar `gera_lote3.py` de novo em cima dela.
2. **26 destinos têm o mapa também no `data-mm` da página (CMS), que hoje vence o script.** Por isso cada mapa leva `px:1`. Só funciona com o conserto `tabela_vale` do `gerar_v145.py`: ele precisa entrar também no `mini-mapa-destinos`. Sem ele, estas páginas não mudam.
3. `cap` troca a legenda da figura e já traz o aviso.

## Mudanças em coisas que já estão no ar
- **Linhas antigas fora do lugar.** O suavizador foi feito para rotas longas (mínimo de 15 km) e, nos mapas de montanha, entorta e desloca as linhas históricas. Vi hoje na v88 em Dhaulagiri, Lhotse, Kangchenjunga e Broad Peak. Nestas páginas as linhas levam `cru:1`, que passa pelos pontos exatos. Outros mapas pequenos, fora do lote, devem ter o mesmo defeito: não conferi.
- **Pontos corrigidos com fonte:** Gondogoro La (7 km), Paiju (7 km), Darbang (7 km), Goecha La (4 km), Hushe (3 km).
- **Sai do mapa:** Lechuguilla (o parque só admite pesquisadores aprovados). A linha de Sơn Đoòng para em Hang Én.
- **Legendas** que falavam de linha vermelha ou tracejada que o mapa não tinha foram acertadas.
- Kosciuszko abre nas caminhadas, com botões "Caminhadas" e "Região".

## Dúvidas de segurança, para decidir
1. **Paquistão (4 páginas).** O Canadá diz para não ir por estrada a Gilgit-Baltistan, e K2, Broad Peak e Gasherbrum I ficam na faixa da fronteira com a China onde o Reino Unido diz que estrangeiro não pode ir. A rota está pronta, com o aviso na legenda e na ficha. Alternativa: não pôr a rota nova; as linhas históricas já mostram parte do caminho.
2. **Sơn Đoòng:** o alfinete da própria caverna vem da camada Cavernas e continua no ponto exato. Fica fora deste lote.
3. **Everest pelo Tibete:** entrou como história (1960), dizendo que em 2026 o lado ficou fechado a equipes estrangeiras.
4. **Circuito do Manaslu:** as enchentes de 2026 vêm da ficha da WAS já revista; não reabri a fonte.

## O que ficou faltando
- **Sem coordenada em página aberta, ficou fora:** refúgio Tejos, Kambachen, Cala Varques, ponto próprio da caverna Aranui, alto do teleférico de Thredbo.
- **Só o nome, sem a linha:** rios Sentino, Esino e Nolin. **Linha simplificada:** estrada Ma-4020 (3 pontos) e rio Reka (4 pontos).
- **31 nomes sem página aberta que confirme** (campos-base, passos altos, rótulos): não são coordenadas novas, já estavam no mapa da WAS e só foram ligadas pela rota. Pesa mais em Makalu, Dhaulagiri, Manaslu, Nanga Parbat e Vinson. Lista em `FONTES.md`.
- **Renjo La:** a Wikipedia dá outro lugar, a 3 km, mas parece falar dos lagos. Mantive o do mapa.
- **John Rae:** a linha de 1853 começa em Churchill, mas o Dicionário Biográfico do Canadá diz que ele saiu de York Factory. Não mexi.
- OpenStreetMap, Overpass, Nominatim e Wikidata recusam a leitura; não contornei. Os trechos entre pontos são retos, com até 39 km.

## Tela
Abri os 34 mapas num navegador local, sem rede e fora do repositório, misturando as 4 línguas e os 2 temas; 4 também em largura de celular. Nenhum erro, contraste mínimo 4,5. O satélite não abre aqui: falta ver as linhas sobre a imagem de verdade.
