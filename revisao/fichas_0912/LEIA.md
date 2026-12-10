# Fichas do pacote 09/12 — carga de 10/12/2026 (16h50, Brasília)

- Commit b12137a: 1.043 fichas novas em 36 arquivos de v1/fichas (+ indice.json: 5.145 → 6.188).
- PS, MX e SC já existiam: as fichas novas foram somadas e as antigas ficaram idênticas (conferido).
- Wikidata consultado em 10/12 pelo navegador (wikidata_resultado.csv). Cruzamento: conferir_wikidata_resultado.csv.
  - juntar_wikidata_v2.py corrige 2 erros da v1: a categoria IUCN vinha com o rótulo inteiro ("II: National Park") e a data da ficha era comparada inteira com o ano do Wikidata.
- Regra aplicada (decisoes_wikidata_2026-12-10.csv):
  - área: 377 iguais; 306 entraram do Wikidata; 49 saíram por divergência; os casos em que o Wikidata contradiz o mapa ficaram sem número.
  - criação: 143 entraram do Wikidata; 72 saíram por divergência.
  - IUCN: 805 entraram do Wikidata; 2 saíram (Lawachara, Nayband).
- O texto das fichas não foi mexido: onde a área saiu, o texto pode ainda citar o número da Wikipédia.
- Fotos: ainda não. A coluna wd_foto traz 857 imagens P18 como ponto de partida (falta autor e licença).
- Conferido no Worker (SHA-256) em TH, BZ, MX e indice.json: iguais ao repositório.

## Como desfazer
git revert b12137a (e o commit deste LEIA) e push no main. O Worker republica em cerca de 1 a 3 minutos.
