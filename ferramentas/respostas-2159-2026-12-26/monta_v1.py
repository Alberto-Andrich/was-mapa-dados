"""Versões novas de v1/ e i18n/: Alexandre Socci com "/ WAS" no fim onde faltava (Alberto, 26/12/2026, 21h59) e a ordem do crédito posta na tela pela waslegendas (ordem.js).
Uso: python3 -B monta_v1.py. Lê v1/ e i18n/; escreve SÓ em v1-novos/ e i18n-novos/ desta pasta. Números fixos: se alguém publicar outra versão antes, mudar aqui."""
import base64, hashlib, json, os, re, shutil
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../..') + '/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
G = ' Gerador e guia: ferramentas/respostas-2159-2026-12-26/.'
SOCCI = re.compile(r'(Alexandre Socci / (?:Rota Polar|Green Pixel))\b(?! / WAS)')
le = lambda f: open(RZ + f, encoding='utf8', newline='').read()
def troca(s, a, b, n=1): assert s.count(a) == n, (s.count(a), n, a[:90]); return s.replace(a, b)
for d in ('v1-novos', 'i18n-novos'): shutil.rmtree(f'{AQ}/{d}', ignore_errors=True)
TAB = []
def grava(novo, s, sai, onde, muda):
    assert not os.path.exists(RZ + novo), novo + ' já existe'
    p = f'{AQ}/' + novo.replace('v1/', 'v1-novos/', 1).replace('i18n/', 'i18n-novos/', 1); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf8', newline='').write(s)
    TAB.append({'novo': novo, 'sai': sai, 'onde': onde, 'muda': muda, 'sha384': 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode()})
def dados(sai, novo, n, onde, muda):
    s, q = SOCCI.subn(r'\1 / WAS', le(sai)); assert q == n, (sai, q, n); json.loads(s); grava(novo, s, sai, onde, muda)

dados('v1/livros/wasmos6-2.json', 'v1/livros/wasmos6-3.json', 5, 'wasmosaicolivros-1.2.6.js', '5 créditos do Socci')
dados('v1/legendas/wascredcards-14.json', 'v1/legendas/wascredcards-15.json', 1, 'waslegendas-1.0.28.js', '1 crédito do Socci (Green Pixel)')
dados('i18n/legendas/world_polar-route-2.json', 'i18n/legendas/world_polar-route-3.json', 12, 'waslegendas-1.0.28.js', '12 créditos do Socci (en e es)')

s = troca(le('v1/livros/wasmosaicolivros-1.2.5.js'), W + 'livros/wasmos6-2.json', W + 'livros/wasmos6-3.json')
grava('v1/livros/wasmosaicolivros-1.2.6.js', f'/* wasmosaicolivros (26/12/2026) = 1.2.5 + dados wasmos6-3.json: "Alexandre Socci / Rota Polar / WAS".{G} Desfazer: voltar para 1.2.5. */\n' + s, 'v1/livros/wasmosaicolivros-1.2.5.js', 'livros-home-1.0.5.js', 'dados novos')
s = troca(le('v1/home/livros-home-1.0.4.js'), W + 'livros/wasmosaicolivros-1.2.5.js', W + 'livros/wasmosaicolivros-1.2.6.js')
grava('v1/home/livros-home-1.0.5.js', f'/* livros-home (26/12/2026) = 1.0.4 + mosaico wasmosaicolivros-1.2.6.js (Alexandre Socci com a WAS).{G} Desfazer: voltar para livros-home-1.0.4.js. */\n' + s, 'v1/home/livros-home-1.0.4.js', 'home, rodapé, <script id="was-livros-home-js">', 'chama o mosaico novo')

s = troca(le('v1/legendas/waslegendas-1.0.27.js'), W + 'legendas/wascredcards-14.json', W + 'legendas/wascredcards-15.json')
s = troca(s, "'world_polar-route-2'", "'world_polar-route-3'", 2)
# tradutor: acha a frase com o texto antigo (sem WAS, ou WAS no meio) e com o novo (WAS no fim); a resposta sai na ordem certa
i = s.index('function t(s){'); j = s.index('\n', i); velha = s[i:j]
assert velha.startswith("function t(s){var k=(s||'').replace(/\\s+/g,' ').trim(),v=k&&(D[h(k)]||C[k]),z;if(!v&&k){") and velha.endswith('return v?v[L]:0}')
PR = 'Rota Polar|Mundo por Terra|Green Pixel'
nova = ("function t(s){var k=(s||'').replace(/\\s+/g,' ').trim(),v=k&&(D[h(k)]||C[k]),z,O=window.__wasOrdem||function(x){return x};if(!v&&k){"
        f"z=k.replace(/ \\/ (?:WAS \\/ ({PR})|({PR}) \\/ WAS)/g,' / $1$2');if(z!=k&&!(v=D[h(z)]))v=D[h(k.replace(/ \\/ ({PR}) \\/ WAS/g,' / WAS / $1'))];"
        f"if(v&&v[L])return O(O(v[L]).replace(/ \\/ ({PR})(?! \\/ WAS)/g,' / $1 / WAS'))}}return v?O(v[L]):0}}")
s = s[:i] + nova + s[j:]
ORD = open(AQ + '/ordem.js', encoding='utf8').read().rstrip('\n') + '\n'
marca = '/* WASlegendas 1.0.10 (06/12, Capri)'; assert s.count(marca) == 1; s = s.replace(marca, ORD + marca)  # antes do tradutor (usa __wasOrdem) e antes das legendas coladas (que medem a caixa)
grava('v1/legendas/waslegendas-1.0.28.js', f'/* WASlegendas 1.0.28 (26/12/2026): = 1.0.27 + a ordem do crédito é posta na tela em toda legenda (WAS por último; módulo "ordem do crédito"), sem regravar os textos do Webflow; créditos em wascredcards-15.json; Rota Polar em world_polar-route-3.json (Alexandre Socci com a WAS).{G} Desfazer: registro waslegendas 1.0.27. */\n' + s, 'v1/legendas/waslegendas-1.0.27.js', 'script registrado waslegendas (site)', 'ordem do crédito na tela, dados novos, tradução com o texto antigo e o novo')
# D1. Caverna Sơn Đoòng: sai a entrada exata, entra a vila de Phong Nha, com o centro de turismo (Alberto, 26/12/2026, 22h21)
VX, VY = 106.3053, 17.6119
NOTA = {'pt': ' O ponto do mapa marca a vila de Phong Nha, onde fica o centro de turismo do parque; a entrada da caverna não é mostrada.',
        'en': ' The point on the map marks the village of Phong Nha, home to the park’s tourism centre; the cave entrance is not shown.',
        'es': ' El punto del mapa marca el pueblo de Phong Nha, donde está el centro de turismo del parque; la entrada de la cueva no se muestra.',
        'fr': ' Le point sur la carte indique le village de Phong Nha, où se trouve le centre touristique du parc\u00a0; l’entrée de la grotte n’est pas montrée.'}
J = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
MA = 'v1/mapa-aventura/'
s = le(MA + 'mapa-cavernas-v5.json'); d = json.loads(s); fim = s[len(s.rstrip()):]; assert J(d) + fim == s
p, = [p for p in d['CV']['pontos'] if p['n'] == 'Hang Sơn Đoòng']; onde = p['info'][0]; assert onde[0] == 'Onde'; a = onde[1]; b = a + NOTA['pt']
p['x'], p['y'] = VX, VY; onde[1] = b
for l in ('en', 'es', 'fr'): t = d['i18n'][l]; d['i18n'][l] = {(b if k == a else k): (v + NOTA[l] if k == a else v) for k, v in t.items()}; assert b in d['i18n'][l]
grava(MA + 'mapa-cavernas-v6.json', J(d) + fim, MA + 'mapa-cavernas-v5.json', 'mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles)', 'Sơn Đoòng na vila de Phong Nha, com aviso, 4 línguas')
s = le(MA + 'mapa-fauna-ativ-v5.json'); s, q = re.subn(r'(\{"n":"Hang Son Doong",)"x":[\d.]+,"y":[\d.]+,', r'\g<1>"x":%s,"y":%s,' % (VX, VY), s); assert q == 1
grava(MA + 'mapa-fauna-ativ-v6.json', s, MA + 'mapa-fauna-ativ-v5.json', 'mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles)', 'o mesmo ponto na camada Atividades')
AT0 = 'Maior caverna do mundo em volume, no Parque Nacional Phong Nha-Kẻ Bàng.'; assert s.count(AT0) == 1
AT = {'pt': AT0 + NOTA['pt'], **{l: json.loads(le(f'v1/i18n/dados-v7-{l}.json'))[AT0] + NOTA[l] for l in ('en', 'es', 'fr')}}
s = le(MA + 'mapa-aventura-v109.js')
s = troca(s, 'mapa-aventura/mapa-cavernas-v5.json', 'mapa-aventura/mapa-cavernas-v6.json'); s = troca(s, 'mapa-aventura/mapa-fauna-ativ-v5.json', 'mapa-aventura/mapa-fauna-ativ-v6.json')
s = troca(s, 'function cor105(k,d){', '// v110: a ficha de Hang Son Doong na camada Atividades diz que o ponto é a vila, não a entrada\nCOR105.fa=' + J([AT0, AT]) + ';\nfunction cor105(k,d){')
s = troca(s, "  else if(k==='rot') d.rotas", "  else if(k==='fa') d.AT.pontos.forEach(p=>(p.info||[]).forEach(i=>{if(i[1]===a) i[1]=b}));\n  else if(k==='rot') d.rotas")
grava(MA + 'mapa-aventura-v110.js', f'/* mapa-aventura-v110 (26/12/2026): = v109 + mapa-cavernas-v6 e mapa-fauna-ativ-v6: a caverna Sơn Đoòng aparece na vila de Phong Nha (centro de turismo do parque), sem a entrada.{G} Desfazer: voltar para mapa-aventura-v109.js. */\n' + s, MA + 'mapa-aventura-v109.js', 'página Mapa da aventura (onde hoje está a v109)', 'camadas novas e aviso na ficha, 4 línguas')
# mapa parado da página do guia (fica por baixo do mini-mapa e aparece se ele não abrir): o desenho do Webflow leva a linha até a entrada
import mapa_parado; grava('v1/mini/parados/hang-son-doong-mapa-1.svg', mapa_parado.svg(), 'lugar-mapa-son-doong.svg (Webflow)', 'CMS, guia hang-son-doong (fila respostas-2159-son-doong)', 'desenho sem a entrada')

# D3. "Uma foto, uma história": abertura (Alberto, 26/12/2026, 22h17)
s = le('v1/uma-foto/entrada-1.1.6.js')
for a, b in (('Fotografias de aventureiros da WAS e a história por trás de cada uma.', 'Fotografias de exploradores e aventureiros, com a história por trás de cada uma.'),
             ('Photographs by WAS adventurers and the story behind each one.', 'Photographs by explorers and adventurers, with the story behind each one.'),
             ('Fotografías de aventureros de la WAS y la historia detrás de cada una.', 'Fotografías de exploradores y aventureros, con la historia detrás de cada una.'),
             ('Des photographies d’aventuriers de la WAS et l’histoire derrière chacune.', 'Des photographies d’explorateurs et d’aventuriers, avec l’histoire derrière chacune.')): s = troca(s, a, b)
grava('v1/uma-foto/entrada-1.1.7.js', f'/* uma-foto/entrada 1.1.7 (26/12/2026) = 1.1.6 + abertura "Fotografias de exploradores e aventureiros", nas 4 línguas.{G} Desfazer: 1.1.6. */\n' + s, 'v1/uma-foto/entrada-1.1.6.js', 'página Uma foto, uma história, rodapé (página 64deae254b5dc28b31804315)', 'frase de abertura, 4 línguas')
json.dump(TAB, open(AQ + '/versoes.json', 'w'), ensure_ascii=False, indent=1)
for t in TAB: print(t['novo'], '<-', t['sai'], t['sha384'])
