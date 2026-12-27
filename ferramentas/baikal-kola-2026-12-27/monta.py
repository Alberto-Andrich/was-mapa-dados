"""Monta as filas dos guias Lago Baikal e Poço de Kola sem viagem, no modelo dos quatro guias do Ártico russo (27/12/2026).
Ponto de partida: a cópia do CMS feita na hora da última gravação (Baikal: seguranca-A-1; Kola: avisos-lugar-certo-03) mais as trocas daquela fila.
Uso: python3 -B monta.py            grava fila/*.json e antes-completo.json.gz
     python3 -B monta.py confere    refaz na memória e compara com o que está gravado
     python3 -B monta.py cms <cópia-do-gravar.json.gz>   parte do texto lido agora no CMS (fila baikal-kola-ler.json) e diz se mudou"""
import collections, gzip, hashlib, json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path.insert(0, A)
import textos as T
LS = ('pt', 'en', 'es', 'fr'); LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
DEST = '6b0837c81c01a8c7356ac72e'; HOJE = '2026-12-27T23:30:00.000Z'
G = {'lake-baikal': ('6b2411322bb1210623432b9b', 'seguranca-A-1', 'seguranca-A-1-2025', 'baikal-sem-viagem'), 'kola-superdeep-borehole': ('6b24541c9f88219af365e28a', 'avisos-lugar-certo-03', 'avisos-lugar-certo-03-0205', 'kola-sem-viagem')}
VELHA = ['inicio', 'o-que-fazer', 'mapa', 'quando-ir', 'como-chegar', 'custos', 'seguranca', 'natureza', 'historia', 'relacionados', 'creditos']
ORDEM = ['inicio', 'aviso', 'o-que-fazer', 'mapa', 'natureza', 'historia', 'relacionados', 'creditos']; NAV = ['aviso', 'o-que-fazer', 'mapa', 'natureza', 'historia']
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # a mesma soma do confere_trava.py
def um(c, a, d):
    assert c.count(a) == 1, (c.count(a), a[:120]); return c.replace(a, d)
def um_re(p, d, c, n=1):
    r, k = re.subn(p, lambda m: d(m) if callable(d) else d, c, flags=re.S); assert k == n, (k, p[:120]); return r
def base(lida=None):
    """{slug: {língua: campos}} como o CMS está hoje"""
    B = {}
    for s, (i, fila, copia, _) in G.items():
        its = json.load(gzip.open(lida or f'{R}/backup-webflow/cms-gravar/{copia}.json.gz')); q = [] if lida else json.load(open(f'{R}/ferramentas/cms/fila/{fila}.json'))['itens']; B[s] = {}
        for l in LS:
            fd = dict(next(x for x in its if x['id'] == i and x['cmsLocaleId'] == LOC[l])['fieldData'])
            for x in q:
                if (x['id'], x['cmsLocaleId']) != (i, LOC[l]): continue
                for t in x['trocas']: fd['corpo'] = um(fd['corpo'], t['antes'], t['depois'])
                fd.update(x['fieldData'])
            B[s][l] = fd
    return B
def nb(t, l):
    if l != 'fr': return t
    t = re.sub(r' (?=[:;?!»])|(?<=«) ', '\xa0', t); return re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=(?:°C|km|mètres|m)\b)', '\xa0', t)
def tx(t, l):
    pre = '' if l == 'pt' else '/' + l
    return re.sub(r'\[([^\]]+)\]\((/[^)]+)\)', lambda m: f'<a href="{pre}{m[2]}" class="dw-link">{m[1]}</a>', nb(t, l))
def secoes(c):
    p = list(re.finditer(r'<section id="([\w-]+)" class="([\w-]+)">.*?</section>', c, re.S)); ini, fim = c[:p[0].start()], c[p[-1].end():]
    assert c == ini + ''.join(m[0] for m in p) + fim; return ini, collections.OrderedDict((m[1], m[0]) for m in p), fim
def fatos(pares): return '<div class="dw-facts">' + ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a, b in pares) + '</div>'
def pagina(s, l, corpo):
    d = T.P[s]; n = LS.index(l); t = lambda q: tx(q[n], l); ini, X, fim = secoes(corpo); assert list(X) == VELHA; pp = lambda q: f'<p class="dw-p">{t(q)}</p>'
    # 1. começo: aviso curto, segundo parágrafo e menu
    c = um_re(r'(<div class="ds-alerta"[^>]*><p class="dw-p">).*?(</p></div>)', lambda m: f'{m[1]}<strong>{nb(T.CURTO[n][0], l)}</strong> {nb(T.CURTO[n][1], l)}{m[2]}', X['inicio'])
    if d['intro2']: c = um_re(r'(</figure><div class="dw-grid2"><div><p class="dw-p">.*?</p>)<p class="dw-p">.*?</p>', lambda m: m[1] + pp(d['intro2']), c)
    nav = re.search(r'<div class="dw-nav">(.*?)</div>', c, re.S); rot = dict(re.findall(r'<a href="#([\w-]+)" class="dw-nav-a">(.*?)</a>', nav[1])); rot.update({k: v[n] for k, v in T.NAV.items()})
    X['inicio'] = um(c, nav[0], '<div class="dw-nav">' + ''.join(f'<a href="#{k}" class="dw-nav-a">{rot[k]}</a>' for k in NAV) + '</div>')
    # 2. situação atual
    X['aviso'] = f'<section id="aviso" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{T.NAV["aviso"][n]}</h2><div class="ds-note"><strong>{T.LONGO[n][0]}</strong> {nb(T.LONGO[n][1], l)}</div><div class="dw-grid2"><div>{pp(d["aviso"])}{pp(T.AV_WAS)}</div>' + fatos([(t(a), t(b)) for a, b in T.AV_FATOS]) + '</div></div></section>'
    # 3. o lugar
    X['o-que-fazer'] = f'<section id="o-que-fazer" class="x"><div class="dw-wrap"><h2 class="dw-h2">{T.H_LUGAR[n]}</h2>{pp(d["intro"])}<div class="dw-cards">' + ''.join(f'<div class="ds-card"><div class="ds-card-body"><div class="ds-meta">{t(a)}</div><h3 class="dw-card-h">{t(b)}</h3><p class="dw-card-p">{t(p)}</p></div></div>' for a, b, p in d['cards']) + '</div></div></section>'
    # 4. mapa: nomes na língua da página
    def mm(m):
        j = m[1]
        for a, b in d['mm'].get(l, {}).items(): j = um(j, f'"{a}"', f'"{b}"')
        json.loads(j); return f"data-mm='{j}'"
    X['mapa'] = um_re(r"data-mm='([^']*)'", mm, X['mapa'])
    # 5. natureza (None = parágrafo que fica como está)
    c = X['natureza']; m = re.match(r'(<section[^>]*><div class="dw-wrap"><h2 class="dw-h2">.*?</h2>)((?:<p class="dw-p">.*?</p>)+)(</div></section>)$', c, re.S); ve = re.findall(r'<p class="dw-p">.*?</p>', m[2], re.S)
    f = d.get('foto'); fg = f'<figure class="dw-fig"><img src="{f["src"]}" data-orig="{f["orig"]}" onerror="this.onerror=null;this.src=this.dataset.orig" alt="{f["alt"][n]}" class="dw-img" loading="lazy"><figcaption class="dw-cap">{t(f["cap"])}</figcaption></figure>' if f else ''
    X['natureza'] = m[1] + ''.join(pp(q) if q else ve[i] for i, q in enumerate(d['natureza'])) + fg + m[3]
    # 6. história e linha do tempo
    c = X['historia']; m = re.match(r'(<section[^>]*><div class="dw-wrap"><h2 class="dw-h2">.*?</h2>)(?:<p class="dw-p">.*?</p>)+<div class="dw-tl">(.*)</div>(</div></section>)$', c, re.S)
    velho = dict(re.findall(r'<div class="dw-tl-y">(.*?)</div><div class="dw-tl-t">(.*?)</div>', m[2], re.S)); anos = [a for a, _ in d['tempo']]; assert set(velho) - set(d['sai_tempo']) <= set(anos), (velho, anos)
    X['historia'] = m[1] + ''.join(pp(p) for p in d['historia']) + '<div class="dw-tl">' + ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{a}</div><div class="dw-tl-t">{t(b) if b else velho[a]}</div></div>' for a, b in d['tempo']) + '</div>' + m[3]
    # 7. fontes: texto de abertura; saem as ligações antigas dos três governos (fica a página de segurança do Reino Unido), entram as novas
    c = um_re(r'(<h2 class="dw-h2">.*?</h2><p class="dw-p">).*?</p>', lambda m: m[1] + t(T.CRED) + '</p>', X['creditos']); ln = lambda u, x: f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{nb(x, l)}</a></p>'
    c = re.sub(r'<p class="dw-small"><a href="https://travel\.gc\.ca/[^"]*"[^>]*>.*?</a></p>', '', c)
    X['creditos'] = um_re(r'<p class="dw-small"><a href="https://travel\.state\.gov/[^"]*"[^>]*>.*?</a></p>', ''.join(ln(u, q[n] + T.RES[n]) for u, q in d['fontes']) + ''.join(ln(u, q[n]) for u, q in T.F_GOV), c)
    # 8. dados para o Google
    def ld(m):
        j = json.loads(m[2]); p, a = j['@graph']; assert p['@type'] == 'TouristAttraction' and a['@type'] == 'Article'; w = 'https://worldadventuresociety.org' + ('' if l == 'pt' else '/' + l)
        p['@type'] = d['tipo']; p['name'] = d['nome'][n]; p['description'] = d['ld'][n]; p['url'] = f'{w}/destinations/{s}'; a['dateModified'] = '2026-12-27'; a['mainEntityOfPage'] = p['url']
        j['@graph'].append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'WAS', 'item': w}, {'@type': 'ListItem', 'position': 2, 'name': ('Mapa da aventura', 'Adventure map', 'Mapa de la aventura', 'Carte de l’aventure')[n], 'item': w + '/world/adventure-map'}, {'@type': 'ListItem', 'position': 3, 'name': p['name']}]})
        return m[1] + json.dumps(j, ensure_ascii=False, separators=(',', ':')) + m[3]
    for i, k in enumerate(ORDEM): X[k] = um_re(r'^<section id="[\w-]+" class="[\w-]+"', f'<section id="{k}" class="{"ds-sec-alt" if i % 2 else "dw-section"}"', X[k])
    c = um_re(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, ini + ''.join(X[k] for k in ORDEM) + fim)
    if l != 'pt': c = c.replace('href="/world/', f'href="/{l}/world/')
    if l == 'fr':
        q = c; c = ''.join(x if x[:1] == '<' else nb(x, l) for x in re.split(r'(<script.*?</script>|<[^>]+>)', c, flags=re.S)); assert q.replace('\xa0', ' ') == c.replace('\xa0', ' ')
    return c
def trocas(a, b):
    ia, A_, fa = secoes(a); ib, B_, fb = secoes(b); assert ia == ib
    o = [{'antes': A_['inicio'], 'depois': B_['inicio']}, {'antes': ''.join(A_[k] for k in VELHA[1:]) + fa, 'depois': ''.join(B_[k] for k in ORDEM[1:]) + fb}]; c = a
    for t in o: c = um(c, t['antes'], t['depois'])
    assert c == b; return o
def monta(lida=None):
    B = base(lida); F = {}; antes = {}; N = {}
    for s, (i, fila, _, arq) in G.items():
        its = []; d = T.P[s]
        for l in LS:
            n = LS.index(l); fd = B[s][l]; novo = pagina(s, l, fd['corpo']); N[s, l] = novo
            v = {'atualizado-em': HOJE, 'resumo': nb((d['resumo'][n] or fd['resumo'].rstrip()) + T.RESUMO_FIM[n], l), 'descricao-seo': nb(d['seo'][n], l)}
            if d['titulo'][n]: v['titulo-seo'] = nb(d['titulo'][n], l)
            antes.setdefault(s, {'id': i, 'l': {}})['l'][l] = {'cmsLocaleId': LOC[l], **{k: fd[k] for k in ('corpo', *v)}}
            its.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'base': 'depois da ' + fila, 'antes_sha256': {k: h(fd[k]) for k in ('corpo', *v)}, 'depois_sha256': h(novo), 'fieldData': v, 'trocas': trocas(fd['corpo'], novo)})
        F[arq] = {'colecao': DEST, 'aviso': f'Guia {s} sem quando ir, como chegar e custos (ferramentas/baikal-kola-2026-12-27/LEIA.md). Gravar com trava-e-grava.sh; depois publicar só o espelho.', 'itens': its}
    F['baikal-kola-ler'] = {'colecao': DEST, 'aviso': 'SO LER: rodar gravar.py em modo teste. fieldData vazio. Traz o texto de hoje dos guias russos conferidos em ferramentas/baikal-kola-2026-12-27/LEIA.md', 'itens': [{'id': i, 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'fieldData': {}} for s, (i, *_) in G.items() for l in LS]}
    return F, antes, N
if __name__ == '__main__':
    if sys.argv[1:2] == ['cms']:
        a, b = base(), base(sys.argv[2]); print({(s, l, k): 'MUDOU' for s in G for l in LS for k in ('corpo', 'resumo', 'descricao-seo', 'titulo-seo', 'atualizado-em') if a[s][l].get(k) != b[s][l].get(k)} or 'o CMS está igual ao ponto de partida'); F, antes, N = monta(sys.argv[2])
    else: F, antes, N = monta()
    if sys.argv[1:] == ['confere']:
        for a, q in F.items(): assert json.load(open(f'{A}/fila/{a}.json')) == q, a
        assert json.load(gzip.open(A + '/antes-completo.json.gz')) == antes; print('filas em disco iguais às montadas agora'); sys.exit()
    os.makedirs(A + '/fila', exist_ok=True)
    with gzip.GzipFile(A + '/antes-completo.json.gz', 'wb', mtime=0) as g: g.write(json.dumps(antes, ensure_ascii=False).encode())
    for a, q in F.items(): json.dump(q, open(f'{A}/fila/{a}.json', 'w'), ensure_ascii=False, indent=1); print(a, len(q['itens']), 'itens')
    for (s, l), c in N.items(): print(s, l, len(antes[s]['l'][l]['corpo']), '->', len(c))
