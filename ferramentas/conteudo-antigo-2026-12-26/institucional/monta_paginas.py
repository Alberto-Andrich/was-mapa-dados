"""Monta a entrega das páginas fixas a partir da leitura completa. Sem rede; não grava no site.
Uso: python3 -B monta_paginas.py [pasta da leitura] [pasta de saída]   (padrões: backup-webflow/institucionais-2026-12-26 e paginas/ aqui)
Escreve: pt-<página>.json (português, para a ferramenta de elementos), nos-<página>-<en|es|fr>.json ({localeId, nodes} para update_static_content),
pt-blocos-antigos.json (só se aqueles blocos estiverem visíveis). Se um trecho não bater, nada é escrito."""
import html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from trocas_paginas import *
from monta_cms import rx
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..')); LEIT = RAIZ + '/backup-webflow/institucionais-2026-12-26'
ARVORES = {'conhecendo': 'meet-the-was-elementos.json', 'o-que-fazemos': 'what-we-do-elementos.json'}
def velho(pg, h):
    e = re.match(r'<[^>]*>', h).group(0); c = re.search(r'class="([^"]*)"', e); c = c.group(1) if c else ''
    if pg == 'newsletter': return 'id="fx-old' in e
    return pg in ('quem-somos', 'onde-estamos') and not re.match(r'pg-avex|dw-|eq-', c)
def troca(v, a, d):
    """Troca sem repetir quando o texto novo contém o antigo (ex.: 'WAS organiza' dentro de 'A WAS organiza')."""
    n = 0; pd = re.compile(rx(d)); feitos = [m.span() for m in pd.finditer(v)] if a in d else []
    def f(m):
        nonlocal n
        if any(i <= m.start() and m.end() <= j for i, j in feitos): return m.group(0)
        n += 1; return d
    return re.sub(rx(a), f, v), n
def aplica(ns, lista):
    novo, por, erros, certos = dict(ns), {i: [] for i in ns}, [], []
    for t in lista:
        a, d, n = t[0], t[1], (t[2] if len(t) > 2 else 1); prova, k = {}, 0
        for i, v in novo.items():
            w, q = troca(v, a, d)
            if q: prova[i] = w; k += q
        if k == n:
            for i, w in prova.items(): novo[i] = w; por[i].append([a, d])
        elif k == 0 and sum(len(re.findall(rx(d), v)) for v in novo.values()) >= n: certos.append(d)
        else: erros.append(f'{k} vez(es) em vez de {n}: {a}')
    return novo, por, erros, certos
def interna(h):
    """Formatação de dentro do nó, que a troca do texto inteiro apagaria."""
    m = re.sub(r'^<[^>]+>|</\w+>$', '', h.strip()); o = []
    if re.search(r'<(strong|b)\b', m): o.append('negrito')
    if re.search(r'<(em|i)\b', m): o.append('itálico')
    if re.search(r'<a\b', m): o.append('link')
    if re.search(r'<br[^>]*>(?=.*\w)', re.sub(r'data-w-id="[^"]*"', '', re.sub(r'<br[^>]*>\s*$', '', m)), re.S) or '\n' in m: o.append('quebra de linha no meio')
    elif re.search(r'<br', m): o.append('quebra de linha no fim')
    x = re.findall(r'<(?!/|br|strong|b\b|em|i\b|a\b)(\w+)', m); return o + sorted(set(x))
def textos(pg):
    """id do nó -> [(id do texto, conteúdo)], da árvore de elementos de 25/12."""
    if pg not in ARVORES: return {}
    r = {}
    def filhos(n): return [(n['id']['element'], n.get('textContent') or '')] if n.get('type') == 'String' else [y for c in n.get('children', []) if isinstance(c, dict) for y in filhos(c)]
    def anda(n):
        if isinstance(n, dict):
            if isinstance(n.get('id'), dict) and any(isinstance(c, dict) and c.get('type') == 'String' for c in n.get('children', [])): r[n['id']['element']] = filhos(n)
            for v in n.values(): anda(v)
        elif isinstance(n, list): [anda(v) for v in n]
    anda(json.load(open(RAIZ + '/backup-webflow/consertos-2026-12-25/' + ARVORES[pg]))); return r
def limpo(h): return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<br[^>]*>', '\n', h)))
def monta(pg, leitura):
    """-> ({língua: itens}, itens dos blocos antigos em pt, erros, já certos)"""
    sai, ant, erros, certos = {}, [], [], []
    if {b['label'] for b in leitura} != {'pt', 'en', 'es', 'fr'}: erros.append('faltam línguas')
    base = {n['id']: n['text']['html'] for n in leitura[0]['result']['nodes'] if n['type'] == 'text'}; arv = textos(pg)
    for b in leitura:
        lg = b['label']; ns = b['result']['nodes']
        if len(ns) != b['result']['pagination']['total']: erros.append(f'{lg}: leitura incompleta')
        tx = {n['id']: n['text']['html'] for n in ns if n['type'] == 'text'}
        for lista, cond in ((T.get((pg, lg), []), False), (ANTIGO.get((pg, lg), []), True)):
            g = {i: v for i, v in tx.items() if velho(pg, v) == cond}; novo, por, e, c = aplica(g, lista); erros += [f'{lg}: {x}' for x in e]; certos += [f'{lg}: {x}' for x in c]
            for i, v in novo.items():
                if v == g[i]: continue
                if re.findall(r'<[^>]+>', v) != re.findall(r'<[^>]+>', g[i]): erros.append(f'{lg} {i}: etiqueta mudou')
                if lg != 'pt': sai.setdefault(lg, []).append({'nodeId': i, 'text': v, '_antes': g[i]}); continue
                it = {'nodeId': i, 'texto_antigo': limpo(g[i]), 'texto_novo': limpo(v), 'formatacao_interna': interna(g[i]), 'trocas': por[i], 'html_antigo': g[i], 'html_novo': v}
                ps, atual_txt = arv.get(i), limpo(g[i])
                if ps and len(ps) == 1: ps = [(ps[0][0], atual_txt.strip('\n'))]  # a árvore é de 25/12; o texto, de 26/12
                if ps and it['formatacao_interna'] and ''.join(t for _, t in ps) == atual_txt.replace('\n', ''):
                    q = []
                    for sid, s in ps:
                        w = s
                        for a, d in por[i]: w, _ = troca(w, a, d)
                        q.append((sid, s, w))
                    if ''.join(w for _, _, w in q) == limpo(v).replace('\n', ''): it['por_partes'] = [{'textoId': a, 'antigo': b, 'novo': c} for a, b, c in q if b != c]
                (ant if cond else sai.setdefault('pt', [])).append(it)
        for fim, a, d in NOVOS.get((pg, lg), []):
            i = [k for k in base if k.endswith(fim)]
            if len(i) != 1 or i[0] in tx or limpo(base[i[0]]) != a: erros.append(f'{lg} {fim}: nó novo não confere'); continue
            sai.setdefault(lg, []).append({'nodeId': i[0], 'text': base[i[0]].replace(a, d), '_antes': base[i[0]]})
    return sai, ant, erros, certos
if __name__ == '__main__':
    le = sys.argv[1] if len(sys.argv) > 1 else LEIT; out = sys.argv[2] if len(sys.argv) > 2 else AQUI + '/paginas'
    r, ruim = {}, []
    for pg in PAGINAS:
        if not os.path.exists(f'{le}/{pg}.json'): continue
        r[pg] = monta(pg, json.load(open(f'{le}/{pg}.json'))); ruim += [f'{pg} {e}' for e in r[pg][2]]
        for c in r[pg][3]: print('já estava certo:', pg, c)
    if ruim: print('NADA FOI ESCRITO:'); [print('  ', e) for e in ruim]; sys.exit(1)
    os.makedirs(out, exist_ok=True); velhos = []
    for pg, (sai, ant, _, _) in r.items():
        for lg, its in sai.items():
            if lg == 'pt': o = {'pagina': pg, 'page_id': PAGINAS[pg], 'lingua': 'pt', 'itens': its}
            else: o = {'pagina': pg, 'page_id': PAGINAS[pg], 'lingua': lg, 'localeId': LOCALES[lg], 'nodes': [{k: v for k, v in x.items() if k != '_antes'} for x in its], 'antes': {x['nodeId']: x['_antes'] for x in its}}
            nome = f'pt-{pg}.json' if lg == 'pt' else f'nos-{pg}-{lg}.json'
            json.dump(o, open(f'{out}/{nome}', 'w'), ensure_ascii=False, indent=1); print('escrito', nome, len(its), 'nós', f'({sum(bool(x["formatacao_interna"]) for x in its)} com formatação interna)' if lg == 'pt' else '')
        velhos += [{'pagina': pg, 'page_id': PAGINAS[pg], **x} for x in ant]
    json.dump({'aviso': 'Só se estes blocos antigos estiverem visíveis. Parecem escondidos: ver LEIA.md.', 'itens': velhos}, open(f'{out}/pt-blocos-antigos.json', 'w'), ensure_ascii=False, indent=1); print('escrito pt-blocos-antigos.json', len(velhos), 'nós')
