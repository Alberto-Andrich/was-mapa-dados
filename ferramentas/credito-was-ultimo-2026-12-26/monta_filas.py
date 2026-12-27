"""Monta as filas do CMS com a WAS por último. Uso: python3 -B monta_filas.py. Nada sai para a rede.
Parte do texto de hoje (atual.py). Reescreve só ferramentas/cms/fila/credito-*.json desta tarefa e levantamento-cms.json."""
from atual import *
from regra import *
from collections import Counter
AVISO = 'SÓ COM SEGUNDA LEITURA. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR. Guia: ferramentas/credito-was-ultimo-2026-12-26/LEIA.md'
GRAV = '64deae264b5dc28b318046cc'  # perfil de Roy e Michelle
SL = {}  # nome dos livros que não têm slug na cópia: sai do relatório de 24/12 (mesma ordem da cópia, conferida pelo texto)
_rel = [(m[1], m[2], m[3]) for m in re.finditer(r'- indicacoes-de-literatura · pt-BR · (\S+) · (\S+) - antes: .*? - depois: (.*?)(?= - [a-z]+-| ## |$)', REL)]
_nos = [(i, c, liso(v)) for (i, l), fd in ATUAL.items() if l == 'pt' and COL.get(i) == LIV for c, v in fd.items() if isinstance(v, str) and 'credito' in c and re.search(r'/ WAS', v)]
for i, c, v in _nos:
    q = {s for s, c2, t in _rel if c2 == c and t.strip() in v}
    if len(q) == 1: SL[i] = q.pop()
    elif q: SL.setdefault(i, 'um de ' + ', '.join(sorted(q)) + ' (' + i[-5:] + ')')
for i, s_ in re.findall(r'"id": "(\w{24})",\s*"cmsLocaleId": "\w+",\s*"slug": "(mundo-por-terra[\w-]*)"', open(FI + 'livros-302-mil-2026-12-26.json', encoding='utf-8').read()): SL[i] = s_
nome = lambda i: SLUG.get(i) or SL.get(i) or 'livro ' + i[-5:]

def trocas(v, n):
    """pares antes/depois: cada "antes" existe uma vez só, no texto de hoje e na hora da troca (o gravar.py aplica um depois do outro)."""
    def casos(s): return sorted([(m.start(), m.end()) for m in ROY.finditer(s) if regra(m[0]) != m[0]] + [(m.start(), m.end()) for m in MEIO.finditer(s) if not any(r.start() <= m.start() < r.end() for r in ROY.finditer(s))])
    c, pares = v, []
    while casos(c):
        a, z = casos(c)[0]; i, f = a, z
        while c.count(c[i:f]) != 1 or v.count(c[i:f]) != 1 or i > a - 14:
            i -= 1; assert i > 0 and a - i < 600, c[a:z]
        while i and c[i - 1] not in ' >': i -= 1
        antes = c[i:f]; dep = regra(antes); assert antes != dep and c.count(antes) == 1 and v.count(antes) == 1, antes
        pares.append({'antes': antes, 'depois': dep}); c = c[:i] + dep + c[f:]
    assert c == n; return pares

filas, conta = {}, []
for (i, l), fd in ATUAL.items():
    if not l: continue
    for c, v in fd.items():
        if not isinstance(v, str): assert not (v and QUALQUER.search(json.dumps(v, ensure_ascii=False))), (i, c); continue
        n = regra(v); assert not QUALQUER.search(n), (nome(i), l, c, QUALQUER.search(n))
        if n == v: continue
        assert 'fora da copia' not in v and reservada.MARCA not in v and v.count("'") == n.count("'") and re.findall('<[^>]*>', re.sub(r"data-mm='[^']*'", '', v)) == re.findall('<[^>]*>', re.sub(r"data-mm='[^']*'", '', n))
        for t in re.findall(r"ld\+json['\"]>(.*?)</script>", n, flags=re.S) + re.findall(r"data-mm='([^']*)'", n): json.loads(t)
        roy = 'Michelle Weiss' in ''.join(m[0] for m in ROY.finditer(v)); area = {AV: 'aventureiros', LIV: 'livros', GAL: 'galerias'}[COL[i]]
        assert not roy or not re.search('/ WAS / (Rota|Green)', v), nome(i)
        f = ('credito-mundo-por-terra-' if roy else 'credito-was-ultimo-') + area
        it = filas.setdefault((f, COL[i]), {}).setdefault((i, l), {'id': i, 'cmsLocaleId': LOC[l], 'slug': nome(i), 'lingua': l, 'antes_sha256': {}, 'fieldData': {}})
        it['antes_sha256'][c] = h(v)
        if c == 'corpo': it['trocas'] = trocas(v, n)
        else: it['fieldData'][c] = n
        conta.append({'fila': f, 'slug': nome(i), 'lingua': l, 'campo': c, 'copia': ONDE[i, l, c], 'antes': [v[max(0, m.start() - 45):m.end()].split('>')[-1] for r in (ROY, MEIO) for m in r.finditer(v) if regra(m[0]) != m[0] and not (r is MEIO and 'Weiss' in v[max(0, m.start() - 6):m.start()])]})
if __name__ == '__main__':
    for (f, col), its in filas.items():
        L = sorted(its.values(), key=lambda x: (x['id'], LS.index(x['lingua'])))
        assert len(L) == 4 * len({x['id'] for x in L}), f
        json.dump({'colecao': col, 'aviso': AVISO, 'itens': L}, open(FI + f + '.json', 'w'), ensure_ascii=False, indent=1)
        print(f, len(L), 'itens-língua,', sum(len(x['fieldData']) + len(x.get('trocas', [])) for x in L), 'trocas')
    json.dump(conta, open(AQ + '/levantamento-cms.json', 'w'), ensure_ascii=False, indent=1)
    S = {x['slug'] for x in conta}; print('quebras nos itens:', [q for q in QUEBRAS if q[1] in S and 'creditos-was' not in str(q) and 'trafego' not in str(q)])
    print(Counter((x['fila'], x['slug'], x['campo'], len(x['antes'])) for x in conta))
