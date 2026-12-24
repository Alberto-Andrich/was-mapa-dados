"""Lote 11 da conta 2 (24/12/2026): 17 guias, e288 a e305, sem o e303. Passo a passo: APLICAR.md, nesta pasta.
  python3 -B ferramentas/destinos/lote11/lote11.py gerar             -> modelos/ (filas com marcadores), criar-itens.json, fotos.txt, consultas-fotos.txt, entradas.txt, ids-vazio.json
  python3 -B ferramentas/destinos/lote11/lote11.py ids ids.json      -> troca os marcadores pelos ids, grava ferramentas/cms/fila/lote11-*.json e faz os registros
  python3 -B ferramentas/destinos/lote11/lote11.py categorias COPIA  -> confere a fila das categorias com a cópia que o "CMS gravar" (teste) guardou
  python3 -B ferramentas/destinos/lote11/lote11.py fotos RESULTADOS  -> confere autor, licença e tamanho com o resultado do workflow "Buscar Commons"
Não grava no Webflow e não faz commit."""
import gzip, importlib, json, os, re, shutil, subprocess, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); G = R + '/backup-webflow/destinos-europa-2026-12-20/gerador'
sys.path[:0] = [R + '/ferramentas/destinos/conta2', R + '/ferramentas/fotos-leves', G]
NUM = [288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 304, 305]  # 303 (Ilha de Moçambique): o dono mandou esperar
COL, COLCAT, L = '6b0837c81c01a8c7356ac72e', '6b1a5d8df97222441280ace6', ['pt', 'en', 'es', 'fr']
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/%s-1600.webp'
# categoria = campo "ordem" (nomes em ferramentas/guias/categorias.py). Nenhum guia fica sem.
CAT = {288: [9, 11], 289: [12], 290: [12], 291: [12], 292: [1, 9], 293: [1, 9, 12], 294: [10], 295: [2, 12], 296: [9], 297: [9, 12], 298: [2, 9], 299: [8, 9], 300: [12], 301: [2, 12], 302: [12], 304: [11, 12], 305: [12]}
ORDEM = dict(zip(range(1, 13), 'parques-nacionais-e-reservas montanhas-e-grandes-cumes vulcoes polos-e-geleiras mares-ilhas-e-mergulho cavernas-e-mundo-subterraneo desertos-dunas-e-canions safaris-e-vida-selvagem trilhas-e-trekking rotas-passagens-e-portos-historicos cachoeiras-e-rios patrimonio-mundial'.split()))
PAL = {'pt': 'guias', 'en': 'guides', 'es': 'guías', 'fr': 'guides'}
M = lambda slug: f'__ID_{slug}__'
J = lambda p: json.load(open(p, encoding='utf8'))
def grava(p, d): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)

def frances(x):
    """Espaço que não quebra antes de : ; ! ? » %, depois de « e no meio dos milhares. Não mexe em endereços."""
    if isinstance(x, str):
        x = re.sub(r' (?=[:;?!»%](?!//))', '\u00a0', x).replace('« ', '«\u00a0'); return re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', x)
    if isinstance(x, (list, tuple)): return type(x)(frances(y) for y in x)
    return x

def dados():
    import build, commons
    build._tem800 = lambda u: u.endswith('-1600.webp')   # as fotos ainda vão ser feitas pelo workflow, em 800 e 1600
    b = build.L['es']                                     # textos fixos em "tú" (os do build.py ainda estão em "usted")
    for a, n in (('Toque el mapa', 'Toca el mapa'), ('Explore el Mapa', 'Explora el Mapa'), ('Conozca a', 'Conoce a'), ('confírmelos', 'confírmalos'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe')):
        ks = [k for k in b if isinstance(b[k], str) and a in b[k]]; assert ks, a
        for k in ks: b[k] = b[k].replace(a, n)
    for k in ('mapcap', 'cred_p', 'cred_s'): build.L['fr'][k] = frances(build.L['fr'][k])
    out = {}
    for n in NUM:
        D = dict(importlib.import_module(f'e{n}').D); assert D['key'] == 'PENDENTE'; D['key'] = commons.chave(D['photo_file'])
        D['fr'] = {k: ([(u, frances(t)) for u, t in v] if k == 'src' else frances(v)) for k, v in D['fr'].items()}
        D['legend'] = dict(D['legend'], fr=frances(D['legend']['fr'])); out[n] = D
    return build, out

def icones():
    s = open(G + '/mk.py', encoding='utf8').read(); m = re.search(r'^ICON=(\{.*?\)\})', s, re.S | re.M); return eval(m[1])

def gerar():
    build, DD = dados(); IC = icones(); ex = J(R + '/v1/alerta/destinos-paises.json')['d']; ids = set(J(R + '/ferramentas/guias/ids.json').values())
    itens = []
    for n, D in DD.items():
        assert D['slug'] not in ids and D['icon'] in IC and CAT[n], n
        img = W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}
        for l in L:
            c = D[l]; assert set(c) == set(D['pt']); assert len(c['seo_t']) <= 65 and 110 <= len(c['seo_d']) <= 185, (n, l, len(c['seo_t']), len(c['seo_d']))
            fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal')   # foto nova nunca em campo de imagem do CMS
            fd['corpo'] = build.corpo(D, l, img).replace(' Photo : ', ' Photo\u00a0: '); fd['foto-de-compartilhamento-worker'] = img
            assert 'PENDENTE' not in fd['corpo'] and D['photo_author'] in fd['corpo'] and 'website-files' not in fd['corpo'], (n, l)
            assert all(fd.values()), (n, l); itens.append({'id': M(D['slug']), 'cmsLocaleId': LOC[l], 'fieldData': fd})
    shutil.rmtree(A + '/modelos', ignore_errors=True)
    for i in range(0, len(itens), 36): grava(f'{A}/modelos/lote11-{i // 36 + 1}.json', {'colecao': COL, 'itens': itens[i:i + 36]})
    # categorias: lista gravada em 24/12 às 13h51 (só acrescenta) + contagem
    base = J(R + '/ferramentas/cms/fila/categorias-guias-1.json')['itens']; sl = J(R + '/ferramentas/guias/categorias-ids.json'); inv = {v: k for k, v in LOC.items()}; cats = []
    for it in base:
        o = next(k for k, v in ORDEM.items() if v == sl[it['id']]); mais = [M(DD[n]['slug']) for n in NUM if o in CAT[n]]
        if mais: g = it['fieldData']['guias'] + mais; cats.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': {'guias': g, 'contagem': f"{len(g)} {PAL[inv[it['cmsLocaleId']]]}"}})
    grava(A + '/modelos/lote11-categorias.json', {'colecao': COLCAT, 'itens': cats})
    grava(A + '/criar-itens.json', {'collection_id': COL, 'request': {'items': [{'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': D['pt']['name'], 'slug': D['slug']}} for D in DD.values()]}})
    grava(A + '/ids-vazio.json', {D['slug']: '' for D in DD.values()})
    w = lambda f, ls: open(f'{A}/{f}', 'w', encoding='utf8').write('\n'.join(ls) + '\n')
    w('fotos.txt', [D['photo_file'] for D in DD.values()])
    w('consultas-fotos.txt', ['intitle:"' + re.sub(r'\.[A-Za-z]+$', '', D['photo_file']) + '"' for D in DD.values()])
    w('entradas.txt', [f"- 24/12 · Destinos · {D['pt']['name'].split(' — ')[0]} · /destinations/{D['slug']} · alimenta: mapa, quando ir, busca, categorias, alerta" for D in DD.values()])
    print('guias', len(DD), '| gravações', len(itens), '| categorias', len(cats), '| países novos no alerta', [D['slug'] for D in DD.values() if D['slug'] not in ex])

def registros(ids, DD):
    p = R + '/v1/alerta/destinos-paises.json'; s = open(p, encoding='utf8').read(); at = R + '/ferramentas/destinos/atlas-rascunho.js'; a = open(at, encoding='utf8').read(); leia = G + '/../LEIA.md'; lt = open(leia, encoding='utf8').read(); novo = ''
    for n, D in DD.items():
        for t in ('800', '1600'): assert os.path.exists(f"{R}/v1/leves-h/{D['key']}-{t}.webp"), ('falta a foto: rode antes o passo das fotos', n, D['key'], t)
    for n, D in DD.items():
        f = f'e{n}.py'; src = open(f'{R}/ferramentas/destinos/conta2/{f}', encoding='utf8').read(); m = re.search(r"key\s*=\s*'PENDENTE'", src); assert m, n
        open(f'{G}/{f}', 'w', encoding='utf8').write(src.replace(m[0], m[0].replace('PENDENTE', D['key']), 1))
        d = json.loads(s)['d']
        if D['slug'] not in d:
            u = list(d)[-1]; q = re.search(re.escape(json.dumps(u)) + r'\s*:\s*\[[^\]]*\]', s); s = s[:q.end()] + f', "{D["slug"]}": ["{D["cc"].lower()}"]' + s[q.end():]; assert json.loads(s)['d'][D['slug']]
        if "'" + D['slug'] + "':[" not in a: a = a.replace('var FOTOW={', "var FOTOW={'%s':['%s','%s']," % (D['slug'], W % D['key'], D['pt']['alt'].replace("'", '’')), 1)
        if f'## e{n} ·' not in lt: novo += f"\n## e{n} · {D['pt']['name'].split(' — ')[0]} ({D['cc']}), {D['data']}\n- Item `{ids[D['slug']]}`, slug `{D['slug']}`, fila `lote11`, alerta `{D['cc'].lower()}`, atlas-rascunho. Foto `{D['photo_file']}`, {D['photo_author']}, {D['photo_lic']}; chave `{D['key']}`.\n"
    open(p, 'w', encoding='utf8').write(s); open(at, 'w', encoding='utf8').write(a); subprocess.run(['node', '--check', at], check=True); open(leia, 'a', encoding='utf8').write(novo)
    v = max(int(x) for x in re.findall(r'destinos-atlas-1\.0\.(\d+)\.js', ' '.join(os.listdir(R + '/v1/home'))))
    if open(f'{R}/v1/home/destinos-atlas-1.0.{v}.js', encoding='utf8').read() != a: v += 1; shutil.copy(at, f'{R}/v1/home/destinos-atlas-1.0.{v}.js')
    print('registros prontos. Atlas novo: v1/home/destinos-atlas-1.0.%d.js' % v)

def aplica(arq):
    _, DD = dados(); ids = J(arq); q = {D['slug'] for D in DD.values()}
    assert set(ids) == q, ('faltam ou sobram', set(ids) ^ q); assert all(re.fullmatch(r'[0-9a-f]{24}', v) for v in ids.values()), 'há id vazio ou errado'; assert len(set(ids.values())) == len(q), 'há id repetido'
    registros(ids, DD)
    for f in sorted(os.listdir(A + '/modelos')):
        s = open(f'{A}/modelos/{f}', encoding='utf8').read()
        for k, v in ids.items(): s = s.replace(M(k), v)
        assert '__ID_' not in s and 'PENDENTE' not in s, f; json.loads(s); open(f'{R}/ferramentas/cms/fila/{f}', 'w', encoding='utf8').write(s); print('fila pronta: ferramentas/cms/fila/' + f)

def categorias(copia):
    vivo = {(i['id'], i['cmsLocaleId']): i['fieldData'].get('guias') or [] for i in json.load(gzip.open(copia, 'rt', encoding='utf8'))}; ruim = 0
    for it in J(R + '/ferramentas/cms/fila/lote11-categorias.json')['itens']:
        falta = set(vivo[it['id'], it['cmsLocaleId']]) - set(it['fieldData']['guias'])
        if falta: ruim += 1; print('PARE:', it['id'], it['cmsLocaleId'], 'a fila tiraria', len(falta), 'guias', sorted(falta)[:5])
    print('PODE GRAVAR' if not ruim else 'NÃO GRAVE: a categoria mudou depois de 24/12 13h51'); sys.exit(1 if ruim else 0)

def fotos(arq):
    _, DD = dados(); n_ = lambda s: re.sub(r'\W+', '', s).lower(); res = {r['t'][5:].replace('_', ' '): r for r in J(arq)}; ruim = 0
    for n, D in DD.items():
        r = res.get(D['photo_file'])
        if not r: ruim += 1; print(n, 'não veio no resultado: conferir à mão', D['photo_page']); continue
        lic = D['photo_lic'] if isinstance(D['photo_lic'], str) else D['photo_lic']['pt']; ok = n_(lic) == n_(r['lic']) and n_(D['photo_author'])[:12] in n_(r['autor']) and r['w'] > r['h'] and r['w'] >= 1600
        ruim += not ok; print(n, 'ok' if ok else 'OLHAR', '|', lic, '=', r['lic'], '|', D['photo_author'], '=', r['autor'], '|', r['w'], 'x', r['h'])
    print('tudo certo' if not ruim else f'{ruim} para olhar')

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'gerar': gerar()
    elif c in ('ids', 'categorias', 'fotos') and len(sys.argv) == 3: {'ids': aplica, 'categorias': categorias, 'fotos': fotos}[c](sys.argv[2])
    else: print(__doc__)
