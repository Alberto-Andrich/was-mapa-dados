"""Gera a correcao dos dois defeitos (30/12/2026). So le v1/ e a copia particular; escreve so nesta pasta.
Uso: python3 -B gerar.py <pasta da copia particular>   (precisa de explorers- e aventureiros-itens-4-linguas.json.gz)"""
import base64, gzip, hashlib, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../../v1/'; P = sys.argv[1] + '/'
LG = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
le = lambda f: open(V + f, encoding='utf-8', newline='').read()
def um(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
def grava(f, s):
    open(A + '/v1-novo/' + f, 'w', encoding='utf-8', newline='').write(s)
    print(f, 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
# ---- 1. Lacos
s = le('lacos/lacos-1.0.9.js'); i = s.index('var CFG=') + 8; cfg, n = json.JSONDecoder().raw_decode(s[i:])
assert json.dumps(cfg, ensure_ascii=False) == s[i:i + n]
NOMES = {'igor-bely': 'Igor Bely', 'beto-pandiani': 'Beto Pandiani'}
sug = json.loads(le('sugestoes/wassugestoes09.json'))['P']['igor-bely']
FOTO = 'https://cdn.prod.website-files.com/' + sug[2]; CRED = dict(zip(('pt', 'en', 'es', 'fr'), sug[4]))
q = 0
for c in cfg.values():
    for l in c['lacos']:
        if l['s'] not in NOMES: continue
        l['n'] = {'pt': NOMES[l['s']]}; l['c'] = 'a'; q += 1
        if l['s'] == 'igor-bely': assert not l['f'] and 'cr' not in l; l['f'] = FOTO; l['cr'] = CRED
assert q == 7, q
s = s[:i] + json.dumps(cfg, ensure_ascii=False) + s[i + n:]
s = um(s, "a.href=pre+'/explorers/'+x.s;", "a.href=pre+(x.c=='a'?'/aventureiros-e-exploradores/':'/explorers/')+x.s;")
grava('lacos/lacos-1.0.10.js', '/* WAS Laços de aventura 1.0.10 (30/12/2026) = 1.0.9 + laço com outro aventureiro (Igor Bely, Beto Pandiani): nome, foto do Igor e link em /aventureiros-e-exploradores/. Guia: ferramentas/perfis-abertura-2026-12-30/defeitos/LEIA.md. Desfazer: 1.0.9. Base: */\n' + s)
s = um(le('ajustes/ajustes-1.0.58.js'), "/v1/lacos/lacos-1.0.9.js'", "/v1/lacos/lacos-1.0.10.js'")
grava('ajustes/ajustes-1.0.59.js', '/* WAS ajustes 1.0.59 (30/12/2026) = 1.0.58 + carrega lacos-1.0.10.js. Desfazer: 1.0.58. Base: */\n' + s)
s = um(le('tema/tema-1.1.46.js'), "'ajustes/ajustes-1.0.58.js'", "'ajustes/ajustes-1.0.59.js'")
grava('tema/tema-1.1.47.js', '/* tema-1.1.47 (30/12/2026): = 1.1.46 + ajustes-1.0.59. Só isso. Desfazer: tema-1.1.46.js. */\n' + s)
# ---- 2. Indice
HUM = ['viagem', 'orinoco', 'chimborazo', 'teia', 'mapa', 'feitos', 'linha-do-tempo', 'legado']
DAR = ['jovem', 'viagem', 'america-do-sul', 'galapagos', 'feitos', 'linha-do-tempo', 'legado', 'creditos']
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def secoes(b, padrao, ids):
    m = re.findall(padrao, b); assert len(m) >= len(ids), len(m)
    return [{'antes': x, 'depois': um(x, "<div class='dw-wrap'><h2" if x.startswith("<div class='dw-wrap'>") else x[:x.index('>')], ("<div class='dw-wrap' id='%s'><h2" % k) if x.startswith("<div class='dw-wrap'>") else x[:x.index('>')] + " id='%s'" % k)} for x, k in zip(m, ids)]
def fila(nome, arq, col, faz, aviso):
    its = []
    for it in json.load(gzip.open(P + arq)):
        f = it['fieldData']; b = f.get('corpo') or ''
        if it['isDraft'] or it['isArchived']: continue
        t = faz(f['slug'], LG[it['cmsLocaleId']], b)
        if not t: continue
        for x in t: assert b.count(x['antes']) == 1, (f['slug'], x)
        its.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'slug': f['slug'], 'lingua': LG[it['cmsLocaleId']], 'antes_sha256': {'corpo': h(b)}, 'fieldData': {}, 'trocas': t})
    its.sort(key=lambda x: (x['slug'], ['pt', 'en', 'es', 'fr'].index(x['lingua'])))
    json.dump({'colecao': col, 'aviso': aviso, 'itens': its}, open(A + '/' + nome, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(nome, len(its), 'itens', sum(len(x['trocas']) for x in its), 'trocas')
def av(slug, l, b):
    if slug not in ('al-andrich', 'roy-rudnick-e-michelle-weiss'): return
    m = re.findall(r"<a href='#videos' class='dw-nav-a'>[^<]*</a>", b); assert len(m) == 1
    return [{'antes': m[0], 'depois': ''}]
def ex(slug, l, b):
    if slug == 'alexander-von-humboldt': return secoes(b, r"<div class='dw-(?:section|alt)'><div class='dw-wrap'><h2 class='dw-h2'>[^<]*</h2>", HUM)
    if slug == 'charles-darwin' and l in ('en', 'es'): return secoes(b, r"<div class='dw-wrap'><h2 class='dw-h2'>[^<]*</h2>", DAR)
fila('fila-indice-aventureiros.json', 'aventureiros-itens-4-linguas.json.gz', '64deae254b5dc28b3180428d', av, 'Perfis: tira do indice o item Videos, que nao tem secao (Al Andrich e Roy e Michelle, 4 linguas). Rodar teste antes.')
fila('fila-indice-exploradores.json', 'explorers-itens-4-linguas.json.gz', '6b0837c0a87db1ef502abe95', ex, 'Perfis: poe id nas secoes que o indice chama (Humboldt, 4 linguas; Darwin, en e es). So atributo, nenhum texto. Rodar teste antes.')
