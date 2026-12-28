"""Confere o que está em saida/ antes de instalar: filas (links, fotos, travessão, dados para o Google, ids), categorias e mini-mapa. Não grava nada.
Na raiz: python3 -B ferramentas/exploradores-23-2026-12-28/conferir_fila.py [N|A|C|D|NACD]"""
import glob, json, os, re, sys
import comum
from comum import LG, R, S
J = lambda p: json.load(open(p, encoding='utf-8')); q = comum.quais(); B = {x['p'] for x in J(R + '/v1/busca/indice.json')['itens']}; Ps = comum.carrega(); B |= {'/explorers/' + P['slug'] for P in Ps.values()}
JUNTOS = [('ernst-haeckel', 'nikolai-miklouho-maclay'), ('alexandre-de-serpa-pinto', 'hermenegildo-capelo'), ('hermenegildo-capelo', 'roberto-ivens'), ('charles-marie-de-la-condamine', 'pierre-louis-maupertuis'), ('louis-agassiz', 'charles-frederick-hartt'), ('louis-agassiz', 'fritz-muller'),
          ('peter-habeler', 'alexander-kellas'), ('anna-curtenius-roosevelt', 'betty-meggers'), ('elisha-kent-kane', 'isaac-israel-hayes'), ('isaac-israel-hayes', 'george-w-de-long')]
erro = []; falta = set(); liga = {}; maior = 0; marc = 0; tot = 0
def tem(u): return os.path.exists(comum.acha(u.split('.workers.dev/')[1]))
for l in q:
    F = J(f'{S}/ferramentas/cms/fila/exploradores-23{l.lower()}-1.json')['itens']; assert len(F) == 4 * len(comum.LOTES[l])
    for i, it in enumerate(F):
        tot += 1; f = it['fieldData']; c = f['corpo']; y = LG[i % 4]; s = f['slug']; e = lambda t: erro.append(f'{s} {y}: {t}'); marc += it['id'].startswith('ID:'); maior = max(maior, len(c.encode()))
        for k, v in f.items():
            if isinstance(v, str):
                if not v.strip(): e('campo vazio ' + k)
                m = re.search(r'.{0,30}(—|undefined|>None<|\[\[|\]\]|a conferir\.|to be checked|por comprobar\b|à vérifier).{0,30}', v)
                if m: e(f'{k}: {m[0]}')
        ld = json.loads(re.search(r"ld\+json'>(.*?)</script>", c)[1]); p = ld['about']; links = set(re.findall(r"href='(/[^'#]*)'", c)); liga[(s, y)] = links
        ruim = [u for u in links if re.sub('^/(en|es|fr)(?=/)', '', u) not in B]
        if ruim: e(f'link sem página {ruim}')
        if y != 'pt' and not all(u.startswith(f'/{y}/') for u in links): e('link sem a língua')
        im = re.findall(r"<img src='([^']+)'", c)
        if len(im) != 3: e(f'{len(im)} imagens')
        falta |= {u.split('/')[-1] for u in im + [f['foto-de-compartilhamento-worker'], ld['image']] if not tem(u)}
        if any(not a.strip() for a in re.findall(r"<img [^>]*?alt='([^']*)'", c)): e('imagem sem texto alternativo')
        if len(f['titulo-seo']) > 60 or not 120 <= len(f['descricao-seo']) <= 160: e('título ou descrição fora do tamanho')
        if ld['url'] != f"https://www.worldadventuresociety.org{'' if y == 'pt' else '/' + y}/explorers/{s}": e('endereço no JSON-LD')
        if c.count('<div') != c.count('</div>') or c.count('<p') - c.count('<path') != c.count('</p>'): e('etiqueta aberta')
        if y == 'pt': print(s, '|', len(links), 'links | nasc', p.get('birthDate'), '| morte', p.get('deathDate'), '| guias', len(f.get('lugares-por-onde-passou', [])), '|', f['categorias'], '|', f['paises'], '|', f['publicado-em'])
for a, b in JUNTOS:
    for y in LG:
        for o, d in ((a, b), (b, a)):
            if (o, y) in liga and not any(u.endswith('/explorers/' + d) for u in liga[(o, y)]): erro.append(f'{o} {y} não aponta para {d}')
mm = glob.glob(S + '/v1/mini/mini-mapa-v*.js'); assert len(mm) == 1; t = open(mm[0], encoding='utf-8').read()
for n in comum.nomes(q):
    if f'"{Ps[n]["slug"]}":{{' not in t: erro.append(n + ' fora do mini-mapa')
for d in glob.glob(S + '/v1/exploradores/cat-*'):
    for a in os.listdir(d):
        for i in J(f'{d}/{a}')['itens']:
            if i['s'] in {P['slug'] for P in Ps.values()} | {'amir-mehdi'} and not tem(i['f']): falta.add(i['f'].split('/')[-1])
print(tot, 'itens |', 'com marcador ID:' if marc else 'com id', '| maior corpo', maior, 'bytes |', os.path.basename(mm[0]))
print('\n'.join('FALTA A FOTO ' + x for x in sorted(falta)) or 'todas as fotos existem'); print('\n'.join('ERRO ' + x for x in erro) or 'sem erro')
if erro or falta: sys.exit(1)
