"""Fila respostas-2159-son-doong (CMS, guia hang-son-doong, 4 línguas): sai a entrada exata da caverna; entra a vila de Phong Nha (Alberto, 26/12/2026, 22h21).
Modo reservado (ferramentas/cms/RESERVADA.md): as coordenadas que saem não aparecem na fila nem na cópia. Uso: python3 -B monta_doong.py. Nada sai para a rede."""
from comum_hoje import *
NOME, ID = 'respostas-2159-son-doong', '6b0a1ab8a4b28fa571d5c5cb'; VX, VY = 106.3053, 17.6119
SVG = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/parados/hang-son-doong-mapa-1.svg'
M = json.load(open(R + 'ferramentas/mapas-desenhados-2026-12-26/lote-3/mapas-lote-3.json', encoding='utf-8'))['hang-son-doong']  # mapa com segunda leitura: para em Hang Én
INTRO = {'pt': ('com a caverna, o caminho das expedições e os outros pontos do parque', 'com a vila de Phong Nha, o caminho da expedição de 2009 até Hang Én e os outros pontos do parque'),
         'en': ('with the cave, the expedition route and the park', 'with the village of Phong Nha, the route of the 2009 expedition to Hang Én and the park'),
         'es': ('con la cueva, el camino de las expediciones y los otros puntos del parque', 'con el pueblo de Phong Nha, el camino de la expedición de 2009 hasta Hang Én y los otros puntos del parque'),
         'fr': ('avec la grotte, le chemin des expéditions et les autres sites du parc', 'avec le village de Phong Nha, le chemin de l’expédition de 2009 jusqu’à Hang Én et les autres sites du parc')}
CAMINHO = {'pt': ('O caminho até a caverna aparece no mapa desta página.', 'O mapa desta página mostra o caminho até Hang Én, não a entrada de Sơn Đoòng.'),
           'en': ('The way to the cave is shown on this page\'s map.', 'The map on this page shows the route as far as Hang Én, not the entrance to Sơn Đoòng.'),
           'es': ('El camino hasta la cueva aparece en el mapa de esta página.', 'El mapa de esta página muestra el camino hasta Hang Én, no la entrada de Sơn Đoòng.'),
           'fr': ('Le chemin jusqu’à la grotte figure sur la carte de cette page.', 'La carte de cette page montre le chemin jusqu’à Hang Én, pas l’entrée de Sơn Đoòng.')}
def um(rx, t): m = list(re.finditer(rx, t, re.S)); assert len(m) == 1, (rx, len(m)); return m[0]
def pares(l, t):
    fig = um(r'''<figure class="ds-fig-map" data-mm='([^']*)'><img src="([^"]*lugar-mapa-son-doong\.svg)" alt="([^"]*)" class="dw-img" loading="lazy"><figcaption class="dw-cap">(.*?)</figcaption></figure>''', t); velho = json.loads(fig[1])
    mm = {k: copy.deepcopy(v) for k, v in M.items() if k not in ('px', 'cap', 'alt')}  # px, cap e alt são só da tabela do script; aqui a legenda e o texto alternativo já vão certos
    for p in mm['pts']:  # os nomes dos outros pontos ficam como já estão em cada língua
        if isinstance(p[2], str): q, = [q for q in velho['pts'] if q[:2] == p[:2]]; p[2] = q[2]
    j = json.dumps(mm, ensure_ascii=False, separators=(',', ':')); assert "'" not in j
    geo = um(r'"geo":\{"@type":"GeoCoordinates","latitude":([\d.]+),"longitude":([\d.]+)\}', t)
    f = lambda s: s.replace(' :', '\u00a0:').replace(' ;', '\u00a0;') if l == 'fr' else s
    out = [(fig[0], f'''<figure class="ds-fig-map" data-mm='{j}'><img src="{SVG}" alt="{M['alt'][l]}" class="dw-img" loading="lazy"><figcaption class="dw-cap">{f(M['cap'][l])}</figcaption></figure>'''),
           (geo[0], '"geo":{"@type":"GeoCoordinates","latitude":%s,"longitude":%s}' % (VY, VX))]
    assert t.count(INTRO[l][0]) == 1, l; out.append(INTRO[l])
    assert t.count(CAMINHO[l][0]) == 1, l; out.append(CAMINHO[l]); return out
def hoje(l): return ATUAL[ID, l]['corpo']
if __name__ == '__main__':
    assert all(ONDE[ID, l, 'corpo'] == 'depois de seg-leitura2b-3' for l in LS), 'outra fila mexeu neste guia: conferir'
    its = []
    for l in LS:
        t = hoje(l); tr, m = reservada.trechos(t, pares(l, t))
        its.append({'id': ID, 'cmsLocaleId': LOC[l], 'slug': 'hang-son-doong', 'lingua': l, 'fieldData': {}, 'reservadas': {'corpo': tr}, 'mascarado_sha256': {'corpo': m}})
    reservada.confere_formato(copy.deepcopy(its))
    json.dump({'colecao': DEST, 'aviso': 'Sơn Đoòng: sai a entrada exata da caverna. Fila reservada. DEPOIS de v1/mini/parados/hang-son-doong-mapa-1.svg responder 200. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR. Guia: ferramentas/respostas-2159-2026-12-26/LEIA.md.', 'itens': its}, open(FI + NOME + '.json', 'w'), ensure_ascii=False, indent=1)
    print(NOME, len(its), 'itens-língua', sum(len(i['reservadas']['corpo']) for i in its), 'trechos')
