"""Dois guias novos (24/12/2026): Cavernas do Peruaçu e Rota Lund. Passo a passo: LEIA.md, nesta pasta. Mesma receita do lote11.py.
  python3 -B ferramentas/destinos/peruacu-lund/gerar.py gerar             -> guias.json e ferramentas/cms/fila/destinos-peruacu-lund-*.json (com marcador no lugar do id), criar-itens.json, fotos.txt, consultas-commons.txt, entradas.txt, ids-vazio.json
  python3 -B ferramentas/destinos/peruacu-lund/gerar.py fotos RESULTADOS  -> confere autor, licença e tamanho das fotos (principal e galeria) com o resultado do "Buscar Commons"
  python3 -B ferramentas/destinos/peruacu-lund/gerar.py ids ids.json      -> troca os marcadores pelos ids nas filas e faz os registros (alerta, atlas, cópia no gerador)
  python3 -B ferramentas/destinos/peruacu-lund/gerar.py categorias COPIA  -> confere a fila das categorias com a cópia que o "CMS gravar" (teste) guardou
Não grava no Webflow e não faz commit."""
import gzip, importlib, json, os, re, shutil, subprocess, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); G = R + '/backup-webflow/destinos-europa-2026-12-20/gerador'; F = R + '/ferramentas/cms/fila'; NOME = 'destinos-peruacu-lund'
sys.path[:0] = [A, R + '/ferramentas/fotos-leves', G, R + '/ferramentas/destinos/lote11']
from lote11 import COL, COLCAT, L, LOC, W, ORDEM, PAL, M, J, grava, frances, icones
sys.path.insert(0, A)   # o lote11 põe a pasta do gerador na frente; depois do passo "ids" há cópias dos guias lá
MOD = {'peruacu': [1, 6, 7, 12], 'rota_lund': [1, 6, 10]}   # categoria = campo "ordem" (ferramentas/guias/categorias.py)

def dados():
    import build, commons
    build._tem800 = lambda u: u.endswith('-1600.webp')   # as fotos ainda vão ser feitas pelo workflow, em 800 e 1600
    b = build.L['es']                                     # textos fixos em "tú", como no lote 11
    for a, n in (('Toque el mapa', 'Toca el mapa'), ('Explore el Mapa', 'Explora el Mapa'), ('Conozca a', 'Conoce a'), ('confírmelos', 'confírmalos'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe')):
        ks = [k for k in b if isinstance(b[k], str) and a in b[k]]; assert ks or n in ' '.join(v for v in b.values() if isinstance(v, str)), a
        for k in ks: b[k] = b[k].replace(a, n)
    for k in ('mapcap', 'cred_p', 'cred_s'): build.L['fr'][k] = frances(build.L['fr'][k])
    out = {}
    for m in MOD:
        D = dict(importlib.import_module(m).D); assert D['key'] == 'PENDENTE'; D['key'] = commons.chave(D['photo_file'])
        D['fr'] = {k: ([(u, frances(t)) for u, t in v] if k == 'src' else frances(v)) for k, v in D['fr'].items()}
        D['legend'] = dict(D['legend'], fr=frances(D['legend']['fr']))
        D['xl'] = dict(D['xl'], fr=[(frances(t), u) for t, u in D['xl']['fr']]); out[m] = D
    return build, out

def galeria(D, l, corpo):
    """Põe a Galeria antes de Fontes e créditos, com o mesmo código dos outros guias (ferramentas/fotos-guias/galeria.py). A legenda é própria, diferente do alt."""
    sys.path.insert(0, R + '/ferramentas/fotos-guias'); import galeria as GA, base as B; sys.path.pop(0); fs = []
    GA.NOTA['es'] = GA.NOTA['es'].replace('Abra la foto', 'Abre la foto')   # estes guias tratam por "tú"
    for z in D['galeria']:
        fs.append(dict(chave=B.chave(z['arquivo']), fp=B.pagina(z['arquivo']), autor=z['autor'], lic={x: z['lic'] for x in L}, lic_url='https://creativecommons.org/licenses/by-sa/%s/' % z['lic'].split()[-1],
                       w=1600, h=round(z['h'] * 1600 / z['w']), w800=800, fx=z['foco'][0], fy=z['foco'][1], alt={x: frances(z['alt'][x]) if x == 'fr' else z['alt'][x] for x in L}))
        assert re.fullmatch(r'CC BY-SA [34]\.0', z['lic']), z['arquivo']
    novo, erro = GA.poe(corpo, fs, l, '00'); assert not erro, (D['slug'], l, erro)
    for z, f in zip(D['galeria'], fs):
        a = f'<figcaption class="dw-cap">{GA.e(f["alt"][l])}. '; c = frances(z['cap'][l]) if l == 'fr' else z['cap'][l]; assert novo.count(a) == 1, a
        novo = novo.replace(a, f'<figcaption class="dw-cap">{GA.e(c)} ')
    return novo

def catbase():
    """Lista de guias por categoria: a fila de 24/12 às 13h51 com a do lote 11 por cima (28 linhas mais novas)."""
    b = {(i['id'], i['cmsLocaleId']): i for i in J(F + '/categorias-guias-1.json')['itens']}
    b.update({(i['id'], i['cmsLocaleId']): i for i in J(F + '/lote11-categorias.json')['itens']}); return list(b.values())

def gerar():
    import comum; build, DD = dados(); IC = icones(); ids = set(J(R + '/ferramentas/guias/ids.json').values()); itens = []
    for m, D in DD.items():
        assert D['slug'] not in ids and D['icon'] in IC and MOD[m], m
        img = W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}
        for l in L:
            c = D[l]; assert set(c) == set(D['pt']); assert len(c['seo_t']) <= 65 and 110 <= len(c['seo_d']) <= 185, (m, l)
            for k, v in D['pt'].items(): assert not isinstance(v, (list, tuple)) or len(v) == len(c[k]), (m, l, k)
            fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal')   # foto nova nunca em campo de imagem do CMS
            fd['corpo'] = galeria(D, l, comum.reserva(build.corpo(D, l, img), l).replace(' Photo : ', ' Photo\u00a0: ')); fd['foto-de-compartilhamento-worker'] = img
            if D['explorers']: fd['exploradores-que-passaram-por-aqui'] = D['explorers']
            t = re.sub(r'<script.*', '', fd['corpo']); t = re.sub(r'<[^>]+>', ' ', t); assert '—' not in t, (m, l, 'travessão no texto')
            assert 'PENDENTE' not in fd['corpo'] and D['photo_author'] in fd['corpo'] and 'website-files' not in fd['corpo'], (m, l)
            for _, u in D['xl'][l]: assert f'href="{u}"' in fd['corpo'], (m, l, u)
            assert all(fd.values()), (m, l); itens.append({'id': M(D['slug']), 'cmsLocaleId': LOC[l], 'fieldData': fd})
    grava(f'{F}/{NOME}-1.json', {'colecao': COL, 'itens': itens})
    sl = J(R + '/ferramentas/guias/categorias-ids.json'); inv = {v: k for k, v in LOC.items()}; cats = []
    for it in catbase():
        o = next(k for k, v in ORDEM.items() if v == sl[it['id']]); mais = [M(D['slug']) for m, D in DD.items() if o in MOD[m]]
        if mais: g = it['fieldData']['guias'] + mais; cats.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': {'guias': g, 'contagem': f"{len(g)} {PAL[inv[it['cmsLocaleId']]]}"}})
    grava(f'{F}/{NOME}-categorias.json', {'colecao': COLCAT, 'itens': cats})
    grava(A + '/guias.json', {D['slug']: {k: v for k, v in D.items()} for D in DD.values()})
    grava(A + '/criar-itens.json', {'collection_id': COL, 'request': {'items': [{'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': D['pt']['name'], 'slug': D['slug']}} for D in DD.values()]}})
    grava(A + '/ids-vazio.json', {D['slug']: '' for D in DD.values()})
    w = lambda f, ls: open(f'{A}/{f}', 'w', encoding='utf8').write('\n'.join(ls) + '\n')
    w('fotos.txt', [a for D in DD.values() for a in [D['photo_file']] + [z['arquivo'] for z in D['galeria']]])
    w('consultas-commons.txt', ['intitle:"' + re.sub(r'\.[A-Za-z]+$', '', x['arquivo']) + '"' for g in J(A + '/fotos-propostas.json').values() for x in g])
    w('entradas.txt', [f"- 24/12 · Destinos · {D['pt']['name'].split(' — ')[0]} · /destinations/{D['slug']} · alimenta: mapa, quando ir, busca, categorias, alerta" for D in DD.values()])
    print('guias', len(DD), '| gravações', len(itens), '| categorias', len(cats))

def registros(ids, DD):
    p = R + '/v1/alerta/destinos-paises.json'; s = open(p, encoding='utf8').read(); at = R + '/ferramentas/destinos/atlas-rascunho.js'; a = open(at, encoding='utf8').read()
    from commons import chave
    for D in DD.values():
        for k in [D['key']] + [chave(z['arquivo']) for z in D['galeria']]:
            for t in ('800', '1600'): assert os.path.exists(f"{R}/v1/leves-h/{k}-{t}.webp"), ('falta a foto: rode antes o passo das fotos', k, t)
    com = open(A + '/comum.py', encoding='utf8').read()
    for m, D in DD.items():
        src = open(f'{A}/{m}.py', encoding='utf8').read(); assert src.count("key='PENDENTE'") == 1
        open(f'{G}/{m}.py', 'w', encoding='utf8').write(src.replace("key='PENDENTE'", f"key='{D['key']}'").replace('from comum import *', com))   # cópia sozinha, sem depender de comum.py
        d = json.loads(s)['d']
        if D['slug'] not in d:
            u = list(d)[-1]; q = re.search(re.escape(json.dumps(u)) + r'\s*:\s*\[[^\]]*\]', s); s = s[:q.end()] + f', "{D["slug"]}": ["{D["cc"].lower()}"]' + s[q.end():]; assert json.loads(s)['d'][D['slug']]
        if "'" + D['slug'] + "':[" not in a: a = a.replace('var FOTOW={', "var FOTOW={'%s':['%s','%s']," % (D['slug'], W % D['key'], D['pt']['alt'].replace("'", '’')), 1)
    open(p, 'w', encoding='utf8').write(s); open(at, 'w', encoding='utf8').write(a); subprocess.run(['node', '--check', at], check=True)
    v = max(int(x) for x in re.findall(r'destinos-atlas-1\.0\.(\d+)\.js', ' '.join(os.listdir(R + '/v1/home'))))
    if open(f'{R}/v1/home/destinos-atlas-1.0.{v}.js', encoding='utf8').read() != a: v += 1; shutil.copy(at, f'{R}/v1/home/destinos-atlas-1.0.{v}.js')
    print('registros prontos. Atlas novo: v1/home/destinos-atlas-1.0.%d.js' % v)

def aplica(arq):
    _, DD = dados(); ids = J(arq); q = {D['slug'] for D in DD.values()}
    assert set(ids) == q, ('faltam ou sobram', set(ids) ^ q); assert all(re.fullmatch(r'[0-9a-f]{24}', v) for v in ids.values()), 'há id vazio ou errado'; assert len(set(ids.values())) == len(q), 'há id repetido'
    gerar(); registros(ids, DD)
    for f in (f'{F}/{NOME}-1.json', f'{F}/{NOME}-categorias.json'):
        s = open(f, encoding='utf8').read()
        for k, v in ids.items(): s = s.replace(M(k), v)
        assert '__ID_' not in s and 'PENDENTE' not in s, f; json.loads(s); open(f, 'w', encoding='utf8').write(s); print('fila pronta:', f)

def categorias(copia):
    vivo = {(i['id'], i['cmsLocaleId']): i['fieldData'].get('guias') or [] for i in json.load(gzip.open(copia, 'rt', encoding='utf8'))}; ruim = 0
    for it in J(f'{F}/{NOME}-categorias.json')['itens']:
        falta = set(vivo[it['id'], it['cmsLocaleId']]) - set(it['fieldData']['guias'])
        if falta: ruim += 1; print('PARE:', it['id'], it['cmsLocaleId'], 'a fila tiraria', len(falta), 'guias', sorted(falta)[:5])
    print('PODE GRAVAR' if not ruim else 'NÃO GRAVE: a categoria mudou depois do lote 11'); sys.exit(1 if ruim else 0)

def fotos(arq):
    _, DD = dados(); n_ = lambda s: re.sub(r'\W+', '', s).lower(); res = {r['t'][5:].replace('_', ' '): r for r in J(arq)}; ruim = 0
    for m, D in DD.items():
        for a, au, li in [(D['photo_file'], D['photo_author'], D['photo_lic'])] + [(z['arquivo'], z['autor'], z['lic']) for z in D['galeria']]:
            r = res.get(a)
            if not r: ruim += 1; print(m, 'não veio no resultado: conferir à mão', a); continue
            z = next((z for z in D['galeria'] if z['arquivo'] == a), None)
            ok = n_(li) == n_(r['lic']) and n_(au) == n_(r['autor']) and r['w'] > r['h'] and r['w'] >= 1600 and (not z or (z['w'], z['h']) == (r['w'], r['h']))
            ruim += not ok; print(m, 'ok' if ok else 'OLHAR', '|', a, '|', li, '=', r['lic'], '|', au, '=', r['autor'], '|', r['w'], 'x', r['h'])
    print('tudo certo' if not ruim else f'{ruim} para olhar')

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'gerar': gerar()
    elif c in ('ids', 'categorias', 'fotos') and len(sys.argv) == 3: {'ids': aplica, 'categorias': categorias, 'fotos': fotos}[c](sys.argv[2])
    else: print(__doc__)
