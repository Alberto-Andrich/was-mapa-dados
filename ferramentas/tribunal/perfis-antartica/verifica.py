"""Aplica uma fila perfis-antartica-N.json sobre a leitura do CMS e confere. Sai com 1 se algo falhar.
Uso: python3 -B verifica.py [leitura.json] [perfis-antartica-1.json]"""
import hashlib, json, os, re, sys
from collections import Counter
from html.parser import HTMLParser
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..')
ATUAL = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/w80/bell.json'
fila = json.load(open(RAIZ + '/ferramentas/cms/fila/' + (sys.argv[2] if len(sys.argv) > 2 else 'perfis-antartica-1.json')))
atual = {(i['id'], i['cmsLocaleId']): i['fieldData'] for i in json.load(open(ATUAL))}
LIM = {'titulo-seo': 65, 'descricao-seo': 160}
PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
CASO = '/court-of-history/who-saw-antarctica-first-1820'
RUSSIA = re.compile(r'Rússia|Russia|Rusia|Russie')
D28 = re.compile(r'\b28(?:th)?\b')
RUINS = [r'\b2 (dias|days|días|jours)\b', r'\b(dois dias|two days|dos días|deux jours)\b(?! e )',
 r'28 (de )?(janeiro|January|enero|janvier)', r'\b(foi|fue|fut|was) (o|a|el|la|le|the) (primeir|primer|premi|first)\w* (a|en|à|to) (ver|avistar|voir|apercevoir|see|sight)',
 r'Bellingshausen, (o primeiro|the first|el primero|le premier)', r'>(Primeiro a avistar|First to sight|Primero en avistar|Premier à apercevoir)',
 r'(avistou pela primeira vez|viu pela primeira vez a borda|vio por primera vez el borde|vit pour la première fois le bord|first saw the edge|diários de bordo registram|logs record|diarios de a bordo registran|journaux de bord indiquent|first sighted the Antarctic|avistó por primera vez|aperçut pour la première fois)']
VAZIAS = {'img', 'br', 'hr', 'meta', 'link', 'input', 'source', 'wbr'}
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
class P(HTMLParser):
    def __init__(s): super().__init__(); s.pilha, s.erros, s.tags = [], [], Counter()
    def handle_starttag(s, t, a):
        s.tags[t] += 1
        if t not in VAZIAS: s.pilha.append(t)
    def handle_endtag(s, t):
        s.tags['/' + t] += 1
        if not s.pilha or s.pilha.pop() != t: s.erros.append(t)
def le(x): p = P(); p.feed(x); p.close(); return p
def ld(x): return [json.loads(m) for m in re.findall(r"<script type='application/ld\+json'>(.*?)</script>", x, re.S)]
def texto(x): return re.sub(r'<[^>]+>', '\n', re.sub(r'<script.*?</script>', '', x, flags=re.S))
falhas = []; n = 0
def ok(c, *q):
    global n; n += 1
    if not c: falhas.append(q)
assert len(fila['itens']) == len(atual) == (4 if '-2' in sys.argv[-1] else 8) and fila['colecao'] == '6b0837c0a87db1ef502abe95'
for it in fila['itens']:
    fd = atual[it['id'], it['cmsLocaleId']]; l = it['lingua']; q = (it['slug'], l); novo = dict(fd)
    ok(set(it['antes_sha256']) == {'corpo', *it['fieldData']}, *q, 'antes_sha256 não cobre os campos')
    ok('corpo' not in it['fieldData'], *q, 'corpo em fieldData')
    for c, s in it['antes_sha256'].items(): ok(h(fd[c]) == s, *q, c, 'sha256')
    c = fd['corpo']
    for t in it['trocas']:
        ok(fd['corpo'].count(t['antes']) == 1 and c.count(t['antes']) == 1, *q, 'antes não é único', t['antes'][:60])
        ok(t['antes'] != t['depois'], *q, 'troca sem efeito'); c = c.replace(t['antes'], t['depois'])
        ok('—' not in t['depois'] and '–' not in t['depois'], *q, 'travessão', t['depois'][:60])
    novo.update(it['fieldData']); novo['corpo'] = c
    a, d = le(fd['corpo']), le(c)
    ok(d.erros == a.erros and d.pilha == a.pilha, *q, 'html desequilibrado', d.erros, d.pilha)
    dif = Counter(d.tags); dif.subtract(a.tags); dif = {k: v for k, v in dif.items() if v}
    ok(dif == {'a': 1, '/a': 1}, *q, 'tags além da ligação nova', dif)
    ok(c.count(f"<a href='{PRE[l]}{CASO}' class='dw-link'>") == 1 and c.count(CASO) == 1, *q, 'ligação do caso')
    ja, jd = ld(fd['corpo']), ld(c); ok(len(ja) == len(jd) == 1, *q, 'JSON-LD')
    ok({k: v for k, v in ja[0].items() if k not in ('headline', 'description')} == {k: v for k, v in jd[0].items() if k not in ('headline', 'description')}, *q, 'JSON-LD mudou fora do combinado')
    ok(jd[0]['description'].replace('\xa0', ' ') == novo['descricao-seo'].replace('\xa0', ' '), *q, 'description diferente do campo')
    for k, v in it['fieldData'].items():
        ok(v != fd[k], *q, k, 'igual ao atual'); ok(k not in LIM or len(v) <= LIM[k], *q, k, len(v))
        if k == 'fotos-das-secoes':
            x, y = le(fd[k]), le(v); ok(x.tags == y.tags and y.erros == x.erros and y.pilha == x.pilha, *q, k, 'tags')
        else: ok('—' not in v and '–' not in v, *q, k, 'travessão')
    for k in ('corpo', 'fotos-das-secoes', 'titulo-seo', 'descricao-seo', 'resumo'):
        v = novo.get(k) or ''
        for r in RUINS:
            m = re.search(r, texto(v) + '\n' + json.dumps([jd[0]['headline'], jd[0]['description']], ensure_ascii=False) if k == 'corpo' else (texto(v) if '<' in v else v), re.I)
            ok(not m, *q, k, 'sobrou', m and m.group(0))
        for m in D28.finditer(texto(v)):  # todo 28 tem de vir com a Rússia ao lado
            ok(RUSSIA.search(texto(v)[max(0, m.start() - 60):m.end() + 60]), *q, k, '28 sem ressalva', texto(v)[max(0, m.start() - 40):m.end() + 40])
    print(it['slug'][:14], l, 'trocas', len(it['trocas']), '| título', len(novo['titulo-seo']), '| descrição', len(novo['descricao-seo']), '| resumo', len(novo['resumo']), '| corpo', len(fd['corpo']), '->', len(c))
for f in falhas: print('FALHOU', f)
print(f'{n - len(falhas)} de {n} conferências certas:', 'PODE' if not falhas else 'NÃO PODE'); sys.exit(bool(falhas))
