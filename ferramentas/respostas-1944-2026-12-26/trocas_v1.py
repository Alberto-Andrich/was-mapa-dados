"""O que trocar nos arquivos de v1/ servidos hoje. NÃO edita nada em v1/: confere que cada trecho existe o número certo de vezes e escreve trocas-v1.json.
Regra do repositório: arquivo publicado não muda; cada troca pede versão nova. Uso: python3 -B trocas_v1.py
"re": true quer dizer expressão regular (usada no Waldemar para não escrever a data aqui)."""
import json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/v1/'
CERTO = 'Igor Bely / WAS / Rota Polar'
MINIS = [('mini/mini-mapa-aventureiros-v5.js', 'modelo Aventureiros'), ('mini/mini-mapa-destinos-v88.js', 'modelo Destinos'), ('mini/mini-mapa-v144.js', 'modelo Grandes exploradores')]
WAL = [(r'Onde Waldemar nasceu, em \d{1,2} de [a-zç]+ de 1966\.', 'Onde Waldemar nasceu, em 1966.'), (r'Where Waldemar was born, on \d{1,2} [A-Za-z]+ 1966\.', 'Where Waldemar was born, in 1966.'),
       (r'Donde nació Waldemar, el \d{1,2} de [a-z]+ de 1966\.', 'Donde nació Waldemar, en 1966.'), (r'Là où Waldemar est né, le \d{1,2}(?:er)? [a-zéû]+ 1966\.', 'Là où Waldemar est né, en 1966.')]
ACO = [('da porta aberta de um helicóptero de resgate, a cerca de 7 mil metros, com uns 20 graus negativos.', 'da porta aberta de um helicóptero de resgate que atingiu 7.000 metros no voo, com uns 20 graus negativos. O cume tem 6.961 metros.'),
       ('from the open door of a rescue helicopter, at about 7,000 metres and around minus 20 degrees.', 'from the open door of a rescue helicopter that reached 7,000 metres in flight, at around minus 20 degrees. The summit is at 6,961 metres.'),
       ('desde la puerta abierta de un helicóptero de rescate, a unos 7.000 metros y con unos 20 grados bajo cero.', 'desde la puerta abierta de un helicóptero de rescate que alcanzó 7.000 metros en vuelo, a unos -20 °C. La cumbre está a 6.961 metros.'),
       ('depuis la porte ouverte d’un hélicoptère de secours, à environ 7 000 mètres, par quelque 20 degrés sous zéro.', 'depuis la porte ouverte d’un hélicoptère de secours qui a atteint 7\u00a0000\u00a0mètres en vol, par environ -20\u00a0°C. Le sommet est à 6\u00a0961\u00a0mètres.')]
from monta import GUIA, acha
T = []
def poe(arq, onde, pares, tarefa, n=None, rx=False):
    t = open(R + arq, encoding='utf8', newline='').read()
    for a, d in pares:
        if rx: q = len(re.findall(a, t))
        else:
            m = re.findall('[ \u00a0\u202f]'.join(re.escape(p) for p in a.split(' ')), t); q = len(m); assert len(set(m)) == 1, (arq, a, set(m)); a = m[0]
        assert q and (n is None or q == n), (arq, a[:60], q); assert not re.search('[—–]', d)
        T.append({'tarefa': tarefa, 'arquivo_hoje': 'v1/' + arq, 'onde': onde, 'vezes': q, 'antes': a, 'depois': d} | ({'re': True} if rx else {}))
for a, o in MINIS:
    poe(a, o, WAL, 'waldemar', 1, True); poe(a, o, ACO, 'aconcagua')
    t = open(R + a, encoding='utf8').read()
    for x, y in ACO:  # a ficha do mapa corta depois de 280 letras
        for m in re.finditer('"([^"]*)' + '[ \u00a0\u202f]'.join(re.escape(p) for p in x.split(' ')), t): assert len(m[1] + y) <= 280, (a, len(m[1] + y), y)
poe('legendas/wascredcards-12.json', 'créditos dos cartões no site todo; são os 3 cartões do Léo Papini', [('Igor Belly / Rota Polar', CERTO), ('Igor Bely / Rota Polar', CERTO)], 'credito')
poe('livros/wasmos48.json', 'mosaico dos livros', [('Igor Belly / Rota Polar', CERTO)], 'credito')
poe('site/wasmosaico-1.0.7.js', 'mosaico da home', [('Igor Belly / WAS', CERTO)], 'credito')
poe('home/wasreportagenshome-1.1.10.js', 'reportagens da home', [('Igor Bely / Rota Polar', CERTO)], 'credito')
poe('linha-do-tempo/linha-do-tempo-detalhes.json', 'linha do tempo (home)', [('"cr":"Igor Bely / Rota Polar"', f'"cr":"{CERTO}"')], 'credito')
poe('teaser/teaser-3.1.19.js', 'contagem regressiva, foto 72; sai do ar em 31/12', [('"Igor Bely / WAS"', f'"{CERTO}"')], 'credito')
for l in ('pt', 'en', 'es', 'fr'):
    t = open(f'{R}mapa-aventura/guias/fotos/{l}-2.json', encoding='utf8').read(); poe(f'mapa-aventura/guias/fotos/{l}-2.json', 'Mapa da aventura, fotos do guia', [acha(t, *GUIA[l][0])], 'aconcagua', 1)
# prova: nas imagens com crédito "/ WAS" do mosaico e da contagem, a foto é mesmo da Rota Polar
m = open(R + 'site/wasmosaico-1.0.7.js', encoding='utf8').read(); assert all('_rp-' in m[max(0, x.start() - 130):x.start()] for x in re.finditer('Igor Belly / WAS', m))
json.dump(T, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trocas-v1.json'), 'w'), ensure_ascii=False, indent=1)
for x in T: print(x['tarefa'], x['arquivo_hoje'], x['vezes'])
