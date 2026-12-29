"""Os 10 artistas para Heróis Invisíveis: confere tudo e grava em saida/. Sem rede; não escreve fora desta pasta.
  python3 -B ferramentas/herois-artistas-2026-12-29/montar.py          confere e gera (com ID:slug se ainda não houver ids.json)
ids.json (depois de criar os itens em rascunho): {"sydney-parkinson":{"id":"24 letras"}, ...}"""
import importlib, json, os, re, shutil, sys
import base
from base import B, R, LG, PFX, OBRA, render
from PIL import Image
sys.path.insert(0, B + '/dados')
ORDEM = 'parkinson balugani zain govindoo keiga sakeouse freire gould breton hopkins'.split()
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
# anos da lista: a página mostra o mesmo texto nas 4 línguas, então só números
ANOS = {'shaikh-zain-ud-din': '1777–1782', 'govindoo': 'c. 1845–1855', 'jose-joaquim-freire': '1760–1844/47'}
SO_LEITURA = {'simien-mountains', 'kaziranga-national-park', 'galapagos-national-park'}  # link no texto, mas a pessoa não passou por lá
COL = '6b0837c0a87db1ef502abe95'
ICONE = json.load(open(R + '/ferramentas/herois/saida/bungaree-pt.final.json', encoding='utf-8'))['icone-do-cabecalho']
DEST = json.load(open(R + '/ferramentas/guias/ids.json', encoding='utf-8'))
S = B + '/saida'; er = []; Hs = [(n, importlib.import_module(n).H) for n in ORDEM]
BUSCA = {x['p'] for x in json.load(open(R + '/v1/busca/indice.json', encoding='utf-8'))['itens']} | {'/explorers/' + h['slug'] for _, h in Hs}
ids = json.load(open(B + '/ids.json', encoding='utf-8')) if os.path.exists(B + '/ids.json') else {}
corpo_obras = {l: open(R + f'/ferramentas/desenhos-300/pagina/corpo-2.2.0-{l}.html', encoding='utf-8').read() for l in LG}
def dest_id(s): return next((i for i, x in DEST.items() if x == s), None)
def plano(x):
    if isinstance(x, str): yield x
    elif isinstance(x, (list, tuple)):
        for y in x: yield from plano(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from plano(y)
shutil.rmtree(S, ignore_errors=True); os.makedirs(S + '/perfis'); os.makedirs(S + '/textos')
fila, novos, cat, criar, md = [], [], [], [], {l: [] for l in LG}
JA = {h['slug'] for h in json.load(open(R + '/v1/herois/herois.json', encoding='utf-8'))['herois']}
PROIB = re.compile(r'—|  |\[\[|\]\]|\bfascinante\b|\bicônic|\bicônico|obra-prima|masterpiece|iconic|\bfascinating\b|chef-d’œuvre|obra maestra|undefined', re.I)
# cartões 4:3 com a cabeça inteira (a lista corta no meio): chave da foto, caixa e nome novo
CARTAO = {'elizabeth-gould': ('Cactornis_assimilis-5501102f', (0, 20, 1600, 1220), 'elizabeth-gould-tentilhao-cartao'), 'john-sakeouse': ('desenho-encontro-1818-sakeouse', (344, 0, 1600, 942), 'john-sakeouse-encontro-cartao')}
REC = dict(pt=' Recorte da WAS.', en=' Cropped by WAS.', es=' Recorte de la WAS.', fr=' Recadrage de la WAS.')
os.makedirs(S + '/v1/leves-h')
for k, cx, novo in CARTAO.values():
    im = Image.open(f'{R}/v1/leves-h/{k}-1600.webp').convert('RGB').crop(cx)
    for w in (1600, 800): im.resize((min(w, im.width), round(im.height * min(w, im.width) / im.width)), Image.LANCZOS).save(f'{S}/v1/leves-h/{novo}-{w}.webp', quality=86)
for n, h in Hs:
    H = base.monta(h); card = base.img(CARTAO[h['slug']][2]) if h['slug'] in CARTAO else H['img']; e = lambda t: er.append(f"{h['slug']}: {t}")
    if h['slug'] in JA or ('/explorers/' + h['slug']) in {x['p'] for x in json.load(open(R + '/v1/busca/indice.json', encoding='utf-8'))['itens']}: e('já está no site')
    for k in h['chaves']:
        for w in (800, 1600):
            if not os.path.exists(f'{R}/v1/leves-h/{k}-{w}.webp'): e(f'falta a foto {k}-{w}')
    for o in h['obras'] + h.get('mais_obras', []):
        for l in LG:
            if not re.search(r'id=["\']?' + re.escape(o) + r'["\'> ]', corpo_obras[l]): e(f'{l}: obra {o} não está na página de desenhos')
    lugares = []
    for l in LG:
        x = h[l]; f = render.field(H, l); c = f['corpo']
        for s in plano(x):
            m = PROIB.search(re.sub(r'\[\[[^\]]+\]\]', 'x', s))
            if m: e(f'{l}: "{m[0]}" em {s[:60]}')
            if "'" in s: e(f'{l}: apóstrofo reto em {s[:60]}')
        for k in ('facts', 'secs', 'conf', 'nconf', 'espec', 'tl', 'legado'):
            if len(x[k]) != len(h['pt'][k]): e(f'{l}: {k} com tamanho diferente do pt')
        for a, b in zip(x['secs'], h['pt']['secs']):
            if len(a[1]) != len(b[1]): e(f'{l}: parágrafos diferentes em {a[0]}')
        lk = lambda y: sorted(re.findall(r'\[\[[^|\]]+\|([^\]]+)\]\]', ' '.join(plano(y))))
        if lk(x) != lk(h['pt']): e(f'{l}: links diferentes do pt')
        if len(x['seot']) > 60: e(f"{l}: título de busca com {len(x['seot'])}")
        if not 120 <= len(x['seod']) <= 160: e(f"{l}: descrição com {len(x['seod'])}")
        if len(x['resumo']) > 215: e(f"{l}: resumo com {len(x['resumo'])}")
        L = set(re.findall(r"href='(/[^'#]*)(?:#[^']*)?'", c))
        ruim = [u for u in L if re.sub('^/(en|es|fr)(?=/)', '', u) not in BUSCA]
        if ruim: e(f'{l}: link sem página {ruim}')
        if l != 'pt' and not all(u.startswith(PFX[l] + '/') for u in L): e(f'{l}: link sem a língua')
        if not any('/explorers/' in u for u in L): e(f'{l}: sem link para explorador')
        if c.count('<div') != c.count('</div>') or c.count("<p class") != c.count('</p>'): e(f'{l}: etiqueta aberta')
        ld = json.loads(re.search(r"ld\+json'>(.*?)</script>", c)[1])
        if any(not a.strip() for a in re.findall(r"<img [^>]*?alt='([^']*)'", c)): e(f'{l}: imagem sem texto alternativo')
        for im in re.findall(r"<img src='([^']+)'", c):
            if not os.path.exists(R + '/' + im.split('.workers.dev/')[1]): e(f'{l}: imagem {im}')
        for sl in re.findall(r"/destinations/([a-z0-9-]+)'", c):
            if sl not in lugares and sl not in SO_LEITURA: lugares.append(sl)
        f['publicado-em'] = '2026-12-29T15:%02d:00' % ORDEM.index(n); f['atualizado-em'] = '2026-12-29T12:00:00.000Z'
        f['ordem'] = h['ordem']; f['paises'] = h['paises']; f['pais-principal'] = h['paises'].split()[0]
        f['icone-do-cabecalho'] = ICONE; f['foto-de-compartilhamento-worker'] = card
        json.dump(f, open(f"{S}/perfis/{h['slug']}-{l}.json", 'w', encoding='utf-8'), ensure_ascii=False)
        fila.append({'id': ids.get(h['slug'], {}).get('id') or 'ID:' + h['slug'], 'cmsLocaleId': LOC[l], 'fieldData': f})
        lim = lambda s: re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s); T = render.L[l]; o = md[l]
        o += ['# ' + f['name'], '/explorers/' + h['slug'], '', '**' + x['seot'] + '**  ', x['seod'], '', x['resumo'], '', lim(x['lead']), '', '; '.join(x['facts']), '']
        for t, ps in x['secs']: o += ['## ' + t, ''] + [lim(p) + '\n' for p in ps]
        for t, k in ((T['c1'], 'conf'), (T['c2'], 'nconf'), (T['c3'], 'espec')): o += [f'**{t}**', ''] + ['- ' + p for p in x[k]] + ['']
        o += [f'- **{a}**: {b}' for a, b in x['tl']] + ['', '## ' + x['legtit'], ''] + [lim(p) + '\n' for p in x['legado']] + [x['porque'], '', '---', '']
    novos.append({'g': 'arti', 'slug': h['slug'], 'nome': [h['nome']] * 4, 'anos': ANOS.get(h['slug'], h['pt']['anos']), 'pub': True, 'img': card, 'resumo': [h[l]['resumo'] for l in LG]})
    cat.append({'s': h['slug'], 'f': card.replace('-1600.webp', '-800.webp'), 'c': ['herois-invisiveis'], 'L': {l: {'n': h['nome'], 'k': render.L[l]['k'] + ' · ' + h[l]['anos'], 'r': h[l]['resumo'], 'a': H[l]['alt'], 'o': h['ordem'], 'cr': h[l]['cap'] + (REC[l] if h['slug'] in CARTAO else '')} for l in LG}})
    criar.append({'name': h['nome'], 'slug': h['slug']})
    di = [dest_id(s) for s in lugares]
    if None in di: e(f'guia sem id: {[s for s, i in zip(lugares, di) if not i]}')
    for it in fila[-4:]: it['fieldData']['lugares-por-onde-passou'] = [i for i in di if i]
    print(h['slug'], '|', len(set(re.findall(r"href='(/[^']*)'", fila[-4]['fieldData']['corpo']))), 'links | corpo', [len(i['fieldData']['corpo'].encode()) for i in fila[-4:]], '| guias', lugares)
def g(nome, x): json.dump(x, open(f'{S}/{nome}', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada mais gravado')
g('herois-artistas-1.json', {'colecao': COL, 'itens': fila}); g('criar-herois-artistas.json', criar); g('categorias-herois-invisiveis-itens.json', cat)
J = json.load(open(R + '/v1/herois/herois.json', encoding='utf-8')); J['v'] = '1.1.0'; J['gerado'] = '2026-12-29'
J['grupos'].append({'id': 'arti', 'nome': ['Artistas e desenhistas das viagens', 'Artists of the voyages', 'Artistas y dibujantes de los viajes', 'Artistes et dessinateurs des voyages']}); J['herois'] += novos
g('herois.json', J)
for l in LG: open(f'{S}/textos/{l}.md', 'w', encoding='utf-8').write('\n'.join(md[l]))
print(len(fila), 'itens,', 'com id' if ids else 'com marcador ID:', '| herois.json com', len(J['herois']), '| sem erro')
