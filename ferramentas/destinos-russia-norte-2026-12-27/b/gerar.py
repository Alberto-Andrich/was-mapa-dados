"""Dois guias novos (27/12/2026): Península de Yamal e delta do Lena. Fontes e pendências: FONTES.md, nesta pasta. Mesma receita de ferramentas/destinos-2026-12-25/gerar.py (passos: APLICAR.md de lá).
  Diferença: usam o modelo dos guias russos já no ar (build.corpo_guerra: Situação atual e Alternativas no lugar de Quando ir, Como chegar, Custos e Segurança). A galeria aceita CC BY, CC BY-SA e domínio público.
  python3 -B ferramentas/destinos-russia-norte-2026-12-27/b/gerar.py gerar            -> yamal-peninsula.json, lena-delta.json, categorias.json (com marcador no lugar do id), criar-itens.json, ids-vazio.json, fotos.txt, consultas-commons.txt, entradas.txt
  python3 -B ferramentas/destinos-russia-norte-2026-12-27/b/gerar.py conferir         -> valida os JSON desta pasta (não escreve nada)
  python3 -B ferramentas/destinos-russia-norte-2026-12-27/b/gerar.py fotos RESULTADOS -> confere autor, licença e medidas com o resultado do "Buscar Commons"
  python3 -B ferramentas/destinos-russia-norte-2026-12-27/b/gerar.py ids ids.json     -> grava em ferramentas/cms/fila/ as filas com os ids e faz os registros (alerta, atlas, cópia no gerador)
  python3 -B ferramentas/destinos-russia-norte-2026-12-27/b/gerar.py categorias COPIA -> confere a fila das categorias com a cópia que o "CMS gravar" (teste) guardou
Não grava no Webflow e não faz commit."""
import gzip, html, importlib, json, os, re, shutil, subprocess, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); G = R + '/backup-webflow/destinos-europa-2026-12-20/gerador'; F = R + '/ferramentas/cms/fila'; NOME = 'destinos-russia-norte-b'
sys.path[:0] = [R + '/ferramentas/destinos/lote11', R + '/ferramentas/destinos/peruacu-lund', R + '/ferramentas/fotos-leves', G]
from lote11 import COL, COLCAT, L, LOC, W, ORDEM, PAL, M, J, grava, frances, icones
import comum                                   # peruacu-lund: reserva(), o desenho neutro no lugar do mapa
sys.path.insert(0, A)
MOD = {'yamal_peninsula': [4], 'lena_delta': [1, 4, 8, 11]}   # categorias: campo "ordem" (ferramentas/guias/categorias.py): 1 parques e reservas, 4 polos e geleiras, 8 vida selvagem, 11 cachoeiras e rios
if os.environ.get('SO'): MOD = {os.environ['SO']: MOD[os.environ['SO']]}; NOME += '-' + os.environ['SO']   # SO=yamal_peninsula: um guia por vez
CAMPOS = {'name', 'resumo', 'titulo-seo', 'descricao-seo', 'icone-do-cabecalho', 'categorias', 'continente', 'publicado-em', 'atualizado-em', 'corpo', 'foto-de-compartilhamento-worker'}

def dados():
    import build, commons
    build._tem800 = lambda u: u.endswith('-1600.webp')   # as fotos ainda vão ser feitas pelo workflow, em 800 e 1600
    b = build.L['es']                                     # textos fixos em "tú"
    for a, n in (('Toque el mapa', 'Toca el mapa'), ('Explore el Mapa', 'Explora el Mapa'), ('Conozca a', 'Conoce a'), ('confírmelos', 'confírmalos'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe')):
        for k in [k for k in b if isinstance(b[k], str) and a in b[k]]: b[k] = b[k].replace(a, n)
        assert any(n in v for v in b.values() if isinstance(v, str)), n
    for k in ('mapcap', 'cred_p', 'cred_s'): build.L['fr'][k] = frances(build.L['fr'][k])
    g = build.G['es']                                     # os textos fixos do modelo russo, também em "tú"
    for a, n in (('consulte el aviso de viaje de su país', 'consulta el aviso de viaje de tu país'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe'), ('Conozca el destino', 'Conoce el destino')):
        for k in [k for k in g if isinstance(g[k], str) and a in g[k]]: g[k] = g[k].replace(a, n)
        assert any(n in v for v in g.values() if isinstance(v, str)), n
    build.G['fr']['cred_p'] = frances(build.G['fr']['cred_p'])
    out = {}
    for m in MOD:
        D = dict(importlib.import_module(m).D); assert D['key'] == 'PENDENTE'; D['key'] = commons.chave(D['photo_file'])
        D['fr'] = {k: ([(u, frances(t)) for u, t in v] if k == 'src' else frances(v)) for k, v in D['fr'].items()}
        D['xl'] = dict(D['xl'], fr=[(frances(t), u) for t, u in D['xl']['fr']]); out[m] = D
    return build, out

def lic_url(t):
    """Endereço da licença. Domínio público não tem licença: o crédito leva à página do arquivo no Commons, que diz o motivo."""
    if t == 'PD': return ''
    x = re.fullmatch(r'CC (BY|BY-SA) (\d\.\d)( IGO)?', t); assert x, ('licença fora da regra', t)
    return f"https://creativecommons.org/licenses/{x[1].lower()}/{x[2]}/" + ('igo/' if x[3] else '')

def galeria(D, l, corpo):
    """Galeria antes de Fontes e créditos, com o código de ferramentas/fotos-guias/galeria.py. A legenda é própria, diferente do alt."""
    sys.path.insert(0, R + '/ferramentas/fotos-guias'); import galeria as GA, base as B; sys.path.pop(0); fs = []
    GA.NOTA['es'] = GA.NOTA['es'].replace('Abra la foto', 'Abre la foto')
    for z in D['galeria']:
        w = min(1600, z['w'])   # foto pequena: declara a largura verdadeira
        fs.append(dict(chave=B.chave(z['arquivo']), fp=B.pagina(z['arquivo']), autor=z['autor'], lic={x: B.DP[x] if z['lic'] == 'PD' else z['lic'] for x in L}, lic_url=lic_url(z['lic']),
                       w=w, h=round(z['h'] * w / z['w']), w800=min(800, w), fx=z['foco'][0], fy=z['foco'][1], alt={x: frances(z['alt'][x]) if x == 'fr' else z['alt'][x] for x in L}))
    novo, erro = GA.poe(corpo, fs, l, '00'); assert not erro, (D['slug'], l, erro)
    for z, f in zip(D['galeria'], fs):
        a = f'<figcaption class="dw-cap">{GA.e(f["alt"][l])}. '; c = frances(z['cap'][l]) if l == 'fr' else z['cap'][l]; assert novo.count(a) == 1, a
        novo = novo.replace(a, f'<figcaption class="dw-cap">{GA.e(c)} ')
    return novo

def catbase():
    """Lista de guias por categoria: a primeira fila, com as mais novas por cima, na ordem em que foram feitas."""
    b = {}
    for n in ('categorias-guias-1', 'lote11-categorias', 'destinos-peruacu-lund-categorias', 'guia-saqqara-2-categoria'):
        b.update({(i['id'], i['cmsLocaleId']): i for i in J(f'{F}/{n}.json')['itens']})
    assert '__ID_' not in json.dumps(list(b.values())), 'a base das categorias ainda tem marcador'
    return list(b.values())

def itens_de(build, D, IC):
    img = W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}; out = []
    for l in L:
        c = D[l]; assert set(c) == set(D['pt']); assert len(c['seo_t']) <= 65 and 110 <= len(c['seo_d']) <= 160 and len(c['resumo']) <= 330, (D['slug'], l, len(c['seo_t']), len(c['seo_d']), len(c['resumo']))
        for k, v in D['pt'].items(): assert not isinstance(v, (list, tuple)) or len(v) == len(c[k]), (D['slug'], l, k)
        fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal')   # foto nova nunca em campo de imagem do CMS
        fd['corpo'] = galeria(D, l, comum.reserva(build.corpo_guerra(D, l, img), l).replace(' Photo : ', ' Photo\u00a0: ')); fd['foto-de-compartilhamento-worker'] = img
        out.append({'id': M(D['slug']), 'cmsLocaleId': LOC[l], 'fieldData': fd})
    return out

def gerar():
    build, DD = dados(); IC = icones(); usados = set(J(R + '/ferramentas/guias/ids.json').values()) | set(J(R + '/v1/alerta/destinos-paises.json')['d'])
    for m, D in DD.items():
        assert D['slug'] not in usados and D['icon'] in IC, m
        grava(f"{A}/{D['slug']}.json", {'colecao': COL, 'itens': itens_de(build, D, IC)})
    sl = J(R + '/ferramentas/guias/categorias-ids.json'); inv = {v: k for k, v in LOC.items()}; cats = []
    for it in catbase():
        o = next(k for k, v in ORDEM.items() if v == sl[it['id']]); mais = [M(D['slug']) for m, D in DD.items() if o in MOD[m]]
        if mais: g = it['fieldData']['guias'] + mais; assert len(g) == len(set(g)); cats.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': {'guias': g, 'contagem': f"{len(g)} {PAL[inv[it['cmsLocaleId']]]}"}})
    grava(A + '/categorias.json', {'colecao': COLCAT, 'itens': cats})
    grava(A + '/criar-itens.json', {'collection_id': COL, 'request': {'items': [{'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': D['pt']['name'], 'slug': D['slug']}} for D in DD.values()]}})
    grava(A + '/ids-vazio.json', {D['slug']: '' for D in DD.values()})
    w = lambda f, ls: open(f'{A}/{f}', 'w', encoding='utf8').write('\n'.join(ls) + '\n')
    fs = [a for D in DD.values() for a in [D['photo_file']] + [z['arquivo'] for z in D['galeria']]]
    w('fotos.txt', fs); w('consultas-commons.txt', ['intitle:"' + re.sub(r'\.[A-Za-z]+$', '', x) + '"' for x in fs + [c for D in DD.values() for c in D.get('candidatas', [])]])   # as candidatas também: falta ler autor e licença
    w('entradas.txt', [f"- 27/12 · Destinos · {D['pt']['name'].split(' — ')[0]} · /destinations/{D['slug']} · alimenta: mapa, busca, categorias, alerta" for D in DD.values()])
    print('guias', len(DD), '| gravações', 4 * len(DD), '| categorias', len(cats)); conferir()

def conferir():
    """Lê os JSON prontos e confere campos, línguas, HTML, travessões, links internos e tamanho."""
    from html.parser import HTMLParser
    idx = {i['p'] for i in J(R + '/v1/busca/indice.json')['itens']} | {'/world/adventure-map', '/world/great-explorers'}; inv = {v: k for k, v in LOC.items()}; VOID = {'img', 'br', 'meta', 'link', 'input', 'hr'}
    class H(HTMLParser):
        def __init__(s): super().__init__(); s.p = []; s.l = []; s.semalt = 0
        def handle_starttag(s, t, a):
            a = dict(a)
            if t == 'a': s.l.append(a.get('href', ''))
            if t == 'img' and not a.get('alt'): s.semalt += 1
            if t not in VOID: s.p.append(t)
        def handle_endtag(s, t): assert s.p and s.p.pop() == t, ('tag fora de ordem', t)
    _, DD = dados(); novos = {'/destinations/' + D['slug'] for D in DD.values()}; ruim = 0
    for D in DD.values():
        d = J(f"{A}/{D['slug']}.json"); assert d['colecao'] == COL and [inv[i['cmsLocaleId']] for i in d['itens']] == L; heads = []
        for it in d['itens']:
            l = inv[it['cmsLocaleId']]; fd = it['fieldData']; assert set(fd) == CAMPOS and all(fd.values()), set(fd) ^ CAMPOS
            c = fd['corpo']; h = H(); h.feed(c); assert not h.p and not h.semalt, (l, h.p, h.semalt); assert len(c) <= 60000, len(c)
            t = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', c, flags=re.S)); assert '—' not in t, (D['slug'], l, 'travessão')
            assert 'PENDENTE' not in c and 'website-files' not in c and D['photo_author'] in c
            json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S)[1]); json.loads(html.unescape(re.search(r"data-mm='([^']*)'", c)[1]))
            heads.append(re.findall(r'<section id="([^"]+)"', c)); inter = {x for x in h.l if x.startswith('/')}
            for x in inter:
                if x not in idx: ruim += 1; print('LINK FORA DO ÍNDICE', D['slug'], l, x)
            for _, u in D['xl'][l]: assert u in inter, (l, u)
            for x in h.l: assert x.startswith(('/', '#', 'https://')), x
            print(D['slug'], l, '| corpo', len(c), '| palavras', len(t.split()), '| título', len(fd['titulo-seo']), '| descrição', len(fd['descricao-seo']), '| resumo', len(fd['resumo']), '| links internos', len(inter), '| fontes', len(D[l]['src']))
        assert all(x == heads[0] for x in heads), 'seções diferentes entre as línguas'; print(D['slug'], 'seções:', ' '.join(heads[0]))
    for i in J(A + '/categorias.json')['itens']: assert set(i['fieldData']) == {'guias', 'contagem'}
    for D in DD.values():
        for x in D.get('pendente', []): print('ANTES DE PUBLICAR', D['slug'], '|', x)
    print('TUDO CERTO' if not ruim else f'{ruim} links para olhar'); sys.exit(1 if ruim else 0)

def registros(DD):
    p = R + '/v1/alerta/destinos-paises.json'; s = open(p, encoding='utf8').read(); at = R + '/ferramentas/destinos/atlas-rascunho.js'; a = open(at, encoding='utf8').read()
    com = open(A + '/comum25.py', encoding='utf8').read()
    for m, D in DD.items():
        src = open(f'{A}/{m}.py', encoding='utf8').read(); assert src.count("key='PENDENTE'") == 1
        open(f'{G}/{m}.py', 'w', encoding='utf8').write(src.replace("key='PENDENTE'", f"key='{D['key']}'").replace('from comum25 import *', com))
        d = json.loads(s)['d']
        if D['slug'] not in d:
            u = list(d)[-1]; q = re.search(re.escape(json.dumps(u)) + r'\s*:\s*\[[^\]]*\]', s); s = s[:q.end()] + f', "{D["slug"]}": ["{D["cc"].lower()}"]' + s[q.end():]; assert json.loads(s)['d'][D['slug']]
        if "'" + D['slug'] + "':[" not in a: a = a.replace('var FOTOW={', "var FOTOW={'%s':['%s','%s']," % (D['slug'], W % D['key'], D['pt']['alt'].replace("'", '’')), 1)
    open(p, 'w', encoding='utf8').write(s); open(at, 'w', encoding='utf8').write(a); subprocess.run(['node', '--check', at], check=True)
    v = max(int(x) for x in re.findall(r'destinos-atlas-1\.0\.(\d+)\.js', ' '.join(os.listdir(R + '/v1/home'))))
    if open(f'{R}/v1/home/destinos-atlas-1.0.{v}.js', encoding='utf8').read() != a: v += 1; shutil.copy(at, f'{R}/v1/home/destinos-atlas-1.0.{v}.js')
    print('registros prontos. Atlas: v1/home/destinos-atlas-1.0.%d.js' % v)

def aplica(arq):
    from commons import chave
    _, DD = dados(); ids = J(arq); q = {D['slug'] for D in DD.values()}
    assert set(ids) == q, ('faltam ou sobram', set(ids) ^ q); assert all(re.fullmatch(r'[0-9a-f]{24}', v) for v in ids.values()), 'há id vazio ou errado'; assert len(set(ids.values())) == len(q), 'há id repetido'
    for D in DD.values():
        for k in [D['key']] + [chave(z['arquivo']) for z in D['galeria']]:
            for t in ('800', '1600'): assert os.path.exists(f"{R}/v1/leves-h/{k}-{t}.webp"), ('falta a foto: rode antes o passo das fotos', k, t)
    its = [i for D in DD.values() for i in J(f"{A}/{D['slug']}.json")['itens']]
    for nome, d in ((f'{NOME}-1', {'colecao': COL, 'itens': its}), (f'{NOME}-categorias', J(A + '/categorias.json'))):
        s = json.dumps(d, ensure_ascii=False, indent=1)
        for k, v in ids.items(): s = s.replace(M(k), v)
        assert '__ID_' not in s; json.loads(s); open(f'{F}/{nome}.json', 'w', encoding='utf8').write(s); print('fila pronta:', f'{F}/{nome}.json')
    registros(DD)

def categorias(copia):
    vivo = {(i['id'], i['cmsLocaleId']): i['fieldData'].get('guias') or [] for i in json.load(gzip.open(copia, 'rt', encoding='utf8'))}; ruim = 0
    for it in J(f'{F}/{NOME}-categorias.json')['itens']:
        falta = set(vivo[it['id'], it['cmsLocaleId']]) - set(it['fieldData']['guias'])
        if falta: ruim += 1; print('PARE:', it['id'], it['cmsLocaleId'], 'a fila tiraria', len(falta), 'guias', sorted(falta)[:5])
    print('PODE GRAVAR' if not ruim else 'NÃO GRAVE: a categoria mudou depois desta lista'); sys.exit(1 if ruim else 0)

def fotos(arq):
    _, DD = dados(); n_ = lambda s: re.sub(r'\W+', '', s).lower(); res = {r['t'][5:].replace('_', ' '): r for r in J(arq)}; ruim = 0
    for m, D in DD.items():
        for a, au, li in [(D['photo_file'], D['photo_author'], D['photo_lic'])] + [(z['arquivo'], z.get('autor_commons', z['autor']), 'Public domain' if z['lic'] == 'PD' else z['lic']) for z in D['galeria']]:
            r = res.get(a)
            if not r: ruim += 1; print(m, 'não veio no resultado: conferir à mão', a); continue
            z = next((z for z in D['galeria'] if z['arquivo'] == a), None); livre = (z or {}).get('formato_livre')   # foto alta, quadrada ou pequena, aceita de propósito
            ok = n_(li) == n_(r['lic']) and n_(au) == n_(r['autor']) and (livre or (r['w'] > r['h'] and r['w'] >= 1600)); ok = ok and (not z or (z['w'], z['h']) == (r['w'], r['h']))
            ruim += not ok; print(m, 'ok' if ok else 'OLHAR', '|', a, '|', li, '=', r['lic'], '|', au, '=', r['autor'], '|', r['w'], 'x', r['h'])
    for D in DD.values():
        for a in D.get('candidatas', []):
            r = res.get(a); print('candidata |', a, '|', (r['lic'], r['autor'], r['w'], r['h']) if r else 'não veio')
    print('tudo certo' if not ruim else f'{ruim} para olhar')

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c in ('gerar', 'conferir'): {'gerar': gerar, 'conferir': conferir}[c]()
    elif c in ('ids', 'categorias', 'fotos') and len(sys.argv) == 3: {'ids': aplica, 'categorias': categorias, 'fotos': fotos}[c](sys.argv[2])
    else: print(__doc__)
