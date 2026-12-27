# Fontes dos mapas da v145 (26/12/2026)
## Datas e textos
- **23 exploradores:** cada data e cada texto de ficha é uma frase do perfil publicado, a mesma nas 4 línguas (`textos_v145.py`; `conferir_v145.py` procura uma por uma). As fontes de cada perfil estão no fim da própria página.
- **13 textos reescritos** (tabela `PROPRIO`), com fatos do mesmo perfil. Só Siwa e Jalo, em Ahmed Hassanein, vieram de fora: a ordem Sollum, Siwa, Jaghbub, Jalo e Kufra (1º de abril de 1923) está no [AramcoWorld, nov./dez. de 2002](https://archive.aramcoworld.com/issue/200206/searching.for.zerzura.htm). Essa revista dá El Fasher no fim de maio e Arkenu em 24 de abril; o perfil, feito sobre o livro dele, diz 19 de junho e 23 de abril. Fica o perfil.
- **Flávio Leão:** as 29 etapas foram lidas no infográfico em português da WAS (fontes dele: livros de Flávio Leão) e conferidas com os pontos e as datas que o mapa já tinha.
  Os três botões de vista agora abrem também a ficha da caminhada: Estrada Real (2000), Diamantes (etapas 11 a 29), Santiago e Portugal (1995). O texto é o que já estava no mapa.
- **Richard Burton:** textos dos dois mapas que a página já tinha; nenhum fato novo. Mudou em que rota entra cada lugar do Brasil, pelo texto da página.
- **Expedições históricas:** dados de `v1/site/wasexphistmapas-1.11.0.js`; entrou só o francês que faltava em nomes e anos (iguais nas outras línguas).
- **Waldemar Niclevicz e Aconcágua:** `../respostas-1944-2026-12-26/trocas-v1.json`, versão de 21h21 ("segundo o piloto").

## Saiu
- **Alexandria, no mapa de Jean-Philippe Lauer:** estava no desenho, mas o perfil não a cita. A [Wikipédia](https://en.wikipedia.org/wiki/Jean-Philippe_Lauer) também não, nem a parte aberta da [Universalis](https://www.universalis.fr/encyclopedie/jean-philippe-lauer/).

## Coordenadas
- **Cidades:** `coordenadas.py` mede a distância ao GeoNames (CC BY 4.0). Quase todas a até 6 km; Gizé, 8 km (o ponto é o das pirâmides). As diferenças grandes são de propósito: Gurgan é a cidade medieval, hoje Gonbad-e Kavus, a 79 km da Gorgan atual; Kushmurun é o forte, a 17 km da vila; Issyk-Kul é o lago.
- **Lugares que não são cidade, até 5 km da posição da Wikipédia em inglês (abertas em 26/12):** Kufra, Jalo, Uweinat (pé oeste, posição de Hassanein), Kath, Nandana, Bacan, Manokwari (antiga Dorey), San Sebastián de Urabá, caverna de Tabun (Monte Carmelo), Adlun, Mênfis, Dahshur, Etah, cabo Sheridan, cabo Columbia, ilha Ward Hunt, Eureka, Fort Myer.
- **Vistos no resultado da busca, sem abrir a página:** cabo de la Vela, Cuevas del Drach, Huarochirí, Chavín de Huántar, mar de Skyring, Point Barrow (USGS: 71°23′N 156°29′O), Vesle Tavleøya (Instituto Polar Norueguês, pela Wikipédia), Erdi Ma (GeoNames, a uns 25 km: o ponto é o planalto, não um lugar exato).
- **Sem coordenada publicada achada:** Zarzi. As fontes só dizem que fica na área de Surdash, na província de Sulaimaniya. O ponto é aproximado.
- **Não procurados um a um:** Everest, Kangchenjunga, Saqqara, Abidos, Lascaux, Mangareva, Rapa Nui, Aitutaki, Samoa, Urenui, Taiti, Islândia, Antananarivo e as ilhas de Ali Wallace. Só se conferiu que estão em terra.
- **De propósito vagos:** "Brasil, 1498? (sem prova)", litoral do Paraná, Sumatra, Batak.
- Todos os pontos foram testados contra a terra do Natural Earth 1:10 milhões (domínio público).

## Rotas
Todas trazem "traçado aproximado" no nome. Vieram do desenho publicado. Os trechos de navio (Hojeda, Pacheco Pereira, Odorico, Ootah) foram refeitos só pelo mar do mapa, e o de Mariette segue o Nilo do mapa (`rotas_v145.py`). O caminho exato de nenhuma é conhecido por nós: são ligações entre os lugares do perfil.
