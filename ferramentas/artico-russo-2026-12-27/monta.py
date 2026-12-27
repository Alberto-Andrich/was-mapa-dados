"""Monta as filas artico-russo-*.json: os 4 guias do Ártico russo sem viagem, no modelo de Yamal (27/12/2026).
Ponto de partida: o texto DEPOIS da fila seguranca-A-1.json, refeito com o antes-completo.json.gz dela.
Uso: python3 -B monta.py            monta as filas, o antes completo e as leituras (/tmp/ar/depois)
     python3 -B monta.py confere    refaz tudo na memória e compara com as filas gravadas; confere cada troca como o gravar.py"""
import collections, gzip, html, json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); S = R + '/ferramentas/seguranca-2026-12-27'; sys.path[:0] = [A, S]
from estado import h, LS, LOC, DEST
import textos as T
HOJE = '2026-12-27T21:00:00.000Z'; SAI = ['roteiros', 'quando-ir', 'como-chegar', 'custos', 'seguranca']
ORDEM = ['inicio', 'aviso', 'o-que-fazer', 'mapa', 'natureza', 'historia', 'por-perto', 'no-mundo', 'galeria', 'creditos']
def um(c, a, d):
    assert c.count(a) == 1, (c.count(a), a[:120]); return c.replace(a, d)
def um_re(p, d, c, n=1):
    r, k = re.subn(p, lambda m: d(m) if callable(d) else d, c, flags=re.S); assert k == n, (k, p[:120]); return r
def base():
    """{slug: {língua: campos}} depois da A-1"""
    q = json.load(open(R + '/ferramentas/cms/fila/seguranca-A-1.json')); V = json.load(gzip.open(S + '/antes-completo.json.gz')); B = {}
    for i in q['itens']:
        if i['slug'] not in T.P: continue
        a = V[i['slug']]['l'][i['lingua']]; c = a['corpo']
        for t in i['trocas']: c = um(c, t['antes'], t['depois'])
        B.setdefault(i['slug'], {})[i['lingua']] = {'id': i['id'], **i['fieldData'], 'corpo': c}
    return B
def nb(t, l):
    if l != 'fr': return t
    t = re.sub(r' (?=[:;?!»])|(?<=«) ', '\xa0', t); return re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=(?:°C|km|mètres|m)\b)', '\xa0', t)
def tx(t, l, usted=False):
    """texto da tabela -> HTML: ligações na língua, espaço que não quebra em francês, tú ou usted em espanhol"""
    if l == 'es' and not usted:
        for a, b in (('de su país', 'de tu país'), ('Si encuentra algo', 'Si encuentras algo'), ('escriba a la WAS', 'escribe a la WAS')): t = t.replace(a, b)
    pre = '' if l == 'pt' else '/' + l
    return re.sub(r'\[([^\]]+)\]\((/[^)]+)\)', lambda m: f'<a href="{pre}{m[2]}" class="dw-link">{m[1]}</a>', nb(t, l))
def secoes(c, cru=False):  # cru: com a quebra de linha que duas páginas francesas têm entre as partes
    p = list(re.finditer(r'<section id="([\w-]+)" class="([\w-]+)">.*?</section>\n?', c, re.S)); ini, fim = c[:p[0].start()], c[p[-1].end():]
    assert c == ini + ''.join(m[0] for m in p) + fim; return ini, collections.OrderedDict((m[1], m[0] if cru else m[0].strip()) for m in p), fim
def fatos(pares): return '<div class="dw-facts">' + ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a, b in pares) + '</div>'
def pagina(s, l, fd):
    d = T.P[s]; n = LS.index(l); us = d.get('usted'); t = lambda q: tx(q[n], l, us); ini, X, fim = secoes(fd['corpo']); assert set(SAI) < set(X)
    # 1. começo: fatos e menu (o aviso curto fica como a A-1 deixou)
    c = X['inicio']; f = re.search(r'<div class="dw-facts">(.*?</div>)</div>', c, re.S); ps = re.findall(r'<div class="dw-fact-l">(.*?)</div><div class="dw-fact-v">(.*?)</div>', f[1], re.S); assert fatos(ps) == f[0] and len(ps) == 6
    for k, (a, b) in d['fatos'].items(): ps[k] = (t(a) if a else ps[k][0], t(b))
    c = um(c, f[0], fatos(ps)); nav = re.search(r'<div class="dw-nav">(.*?)</div>', c, re.S); rot = dict(re.findall(r'<a href="#([\w-]+)" class="dw-nav-a">(.*?)</a>', nav[1])); rot.update({k: v[n] for k, v in T.NAV.items()})
    X['inicio'] = um(c, nav[0], '<div class="dw-nav">' + ''.join(f'<a href="#{k}" class="dw-nav-a">{rot[k]}</a>' for k in ORDEM[1:-1]) + '</div>')
    # 2. situação atual: o aviso comprido da A-1, agora em parte própria, como em Yamal
    c = X['o-que-fazer']; av = re.search(r'<div class="ds-note">.*?</div>', c, re.S)[0]; c = um(c, av, '')
    av = um(av.replace('\xa0', ' ') if l == 'fr' and T.AV_SAI[n] not in av else av, T.AV_SAI[n], T.AV_ENTRA[n]); av = nb(av, l) if l == 'fr' else av
    X['aviso'] = f'<section id="aviso" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{T.NAV["aviso"][n]}</h2>{av}<div class="dw-grid2"><div><p class="dw-p">{t(d["aviso"])}</p><p class="dw-p">{t(T.AV_WAS)}</p></div>' + fatos([(t(a), t(b)) for a, b in T.AV_FATOS]) + '</div></div></section>'
    # 3. o lugar
    c = um_re(r'<h2 class="dw-h2">.*?</h2><p class="dw-p">.*?</p>', f'<h2 class="dw-h2">{T.H_LUGAR[n]}</h2><p class="dw-p">{t(d["intro"])}</p>', c); it = iter(d['cards'])
    def card(m):
        me, h3, p = next(it); return f'<div class="ds-meta">{t(me) if me else m[1]}</div><h3 class="dw-card-h">{t(h3)}</h3><p class="dw-card-p">{t(p) if p else m[3]}</p>'
    X['o-que-fazer'] = um_re(r'<div class="ds-meta">(.*?)</div><h3 class="dw-card-h">(.*?)</h3><p class="dw-card-p">(.*?)</p>', card, c, 9); assert next(it, None) is None
    # 4. mapa
    if d.get('mapa'): X['mapa'] = um(X['mapa'], *d['mapa'][n])
    if s in T.MM: X['mapa'] = um_re(r'\{"pt":"' + re.escape(T.MM[s][0]) + r'[^}]*\}', json.dumps(T.MM[s][1], ensure_ascii=False, separators=(',', ':')), X['mapa'])
    # 5. natureza: o ano no lugar e a foto que estava em "Como chegar"
    c = X['natureza']; ft = re.search(r'<figure class="dw-fig">.*?</figure>', X['como-chegar'], re.S)[0]
    if d.get('legenda'): ft = um_re(r'(<figcaption class="dw-cap">).*?(?=\s(?:Foto|Photo)\s?:)', lambda m: m[1] + t(d['legenda']), ft)
    if d.get('mamutes'):
        ma = [p for p in re.findall(r'<p class="dw-p"><strong>.*?</p>', c, re.S) if re.search('Mamute|Mammoth|Mamut|Mammouth', p[:60])]; assert len(ma) == 1; c = um(c, ma[0], f'<p class="dw-p">{t(d["mamutes"])}</p>')
    i = c.index('<figure class="dw-fig">'); c = c[:i] + f'<p class="dw-p">{t(d["natureza"])}</p>' + c[i:]; fe = '</div></div></div></section>'; assert c.endswith('</figure>' + fe); X['natureza'] = c[:-len(fe)] + ft + fe
    # 6. história
    c = X['historia']; m = re.match(r'(<section[^>]*><div class="dw-wrap"><h2 class="dw-h2">.*?</h2>)((?:<p class="dw-p">.*?</p>){3})(?=<div class="dw-grid2">)', c, re.S); assert m
    c = m[1] + ''.join(f'<p class="dw-p">{t(p)}</p>' for p in d['historia']) + c[m.end():]
    tl = re.search(r'<div class="dw-tl">((?:<div class="dw-tl-item">.*?</div></div>)+)</div>', c, re.S); velho = dict(re.findall(r'<div class="dw-tl-y">(.*?)</div><div class="dw-tl-t">(.*?)</div>', tl[1], re.S)); assert set(velho) <= {a for a, _ in d['tempo']}
    X['historia'] = um(c, tl[0], '<div class="dw-tl">' + ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{a}</div><div class="dw-tl-t">{t(b) if b else velho[a]}</div></div>' for a, b in d['tempo']) + '</div>')
    # 7. cartões de "Por perto" e "Parecidos" que ganharam guia na WAS
    mais = re.search(r'<div class="ds-more">.*?</div>', X['por-perto'])[0]
    for k, lg in d['ligar'].items():
        cs = re.findall(r'<a href="[^"]*" class="ds-card ds-card-link">.*?</a>|<div class="ds-card"><div class="ds-card-body">.*?</div></div>', X[k], re.S); assert len(cs) == 6, (k, len(cs))
        for i, g in lg.items():
            assert cs[i].startswith('<div class="ds-card">'), cs[i][:200]; X[k] = um(X[k], cs[i], f'<a href="{"" if l == "pt" else "/" + l}/destinations/{g}" class="ds-card ds-card-link">' + cs[i][len('<div class="ds-card">'):-len('</div></div>')] + mais + '</div></a>')
    # 8. fontes
    c = X['creditos']; c = um_re(r'(<h2 class="dw-h2">.*?</h2><p class="dw-p">).*?</p>', lambda m: m[1] + tx(T.CRED[n].replace('{d}', d['conferido']), l, us) + '</p>', c)
    ln = lambda u, x: f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{nb(x, l)}</a></p>'
    c = um_re(r'<p class="dw-small"><a href="https://travel\.state\.gov/[^"]*"[^>]*>.*?</a></p>', ''.join(ln(u, q[n]) for u, q in d['fontes']) + ''.join(ln(u, q[n]) for u, q in T.F_GOV), c)
    if d.get('tira_fonte'): c = um_re(r'<p class="dw-small"><a href="https://' + re.escape(d['tira_fonte']) + r'[^"]*"[^>]*>.*?</a></p>', '', c)
    X['creditos'] = c
    # 9. dados para o Google: lugar, e não atração turística
    def ld(m):
        j = json.loads(m[2]); g = j['@graph']; assert len(g) == 2 and g[1]['@type'] == 'Article'; p, a = g
        p['@type'] = 'City' if 'City' in p['@type'] else 'Place'; p['description'] = d['ld'][n]; p.pop('touristType'); p.pop('isAccessibleForFree'); a['dateModified'] = '2026-12-27'; a['mainEntityOfPage'] = p['url']
        w = 'https://worldadventuresociety.org' + ('' if l == 'pt' else '/' + l); g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'WAS', 'item': w}, {'@type': 'ListItem', 'position': 2, 'name': MAPA[l], 'item': w + '/world/adventure-map'}, {'@type': 'ListItem', 'position': 3, 'name': p['name']}]})
        return m[1] + json.dumps(j, ensure_ascii=False, separators=(',', ':')) + m[3]
    MAPA = dict(zip(LS, ('Mapa da aventura', 'Adventure map', 'Mapa de la aventura', 'Carte de l’aventure'))); tudo = lambda: ini + ''.join(X[k] for k in ORDEM) + fim
    for i, k in enumerate(ORDEM): X[k] = um_re(r'^<section id="[\w-]+" class="[\w-]+"', f'<section id="{k}" class="{"ds-sec-alt" if i % 2 else "dw-section"}"', X[k])
    c = um_re(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, tudo())
    if s == 'wrangel-island' and l == 'es': c = c.replace('Paso del Nordeste', 'Paso del Noreste')  # o nome do guia ligado
    if l == 'fr':  # espaço que não quebra antes de : ; ? ! em toda a página, e não só no texto novo
        q = c; c = ''.join(x if x[:1] == '<' else nb(x, l) for x in re.split(r'(<script.*?</script>|<[^>]+>)', c, flags=re.S)); assert q.replace('\xa0', ' ') == c.replace('\xa0', ' ')
    return c
def trocas(a, b):
    """trocas grandes, uma por parte da página que mudou; cada "antes" existe uma vez só, na ordem em que o gravar.py aplica"""
    ia, A_, fa = secoes(a, True); ib, B_, fb = secoes(b, True); assert ia == ib; o = []; ks = list(A_)
    grupos = [['inicio'], ['o-que-fazer', 'mapa', 'roteiros', 'quando-ir', 'como-chegar', 'custos', 'seguranca', 'natureza', 'historia', 'por-perto', 'no-mundo'], ['galeria'], ['creditos']]; assert sum(grupos, []) == ks
    for g in grupos:
        x = ''.join(A_[k] for k in g); y = ''.join(B_[k] for k in B_ if k in g or (k == 'aviso' and 'o-que-fazer' in g))
        if g == ['creditos']: x += fa; y += fb
        if x != y: o.append({'antes': x, 'depois': y})
    c = a
    for t in o: c = um(c, t['antes'], t['depois'])
    assert c == b; return o
def monta():
    B = base(); E = json.load(gzip.open(S + '/antes-completo.json.gz')); CAMPOS = json.load(open(A + '/campos-de-hoje.json')); F = {}; antes = {}
    for s in T.P:
        its = []
        for l in LS:
            n = LS.index(l); fd = {**CAMPOS[s][l], **{k: v for k, v in B[s][l].items() if k != 'id'}}; novo = pagina(s, l, fd)
            v = {'atualizado-em': HOJE, 'resumo': fd['resumo'].rstrip() + nb(T.RESUMO_FIM[n], l), 'descricao-seo': nb(T.P[s]['seo'][n], l)}
            antes.setdefault(s, {'id': B[s][l]['id'], 'l': {}})['l'][l] = {'cmsLocaleId': LOC[l], **{k: fd[k] for k in ('corpo', *v)}}
            its.append({'id': B[s][l]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'base': 'depois da seguranca-A-1', 'antes_sha256': {'corpo': h(fd['corpo']), **{k: h(fd[k]) for k in v}}, 'depois_sha256': h(novo), 'fieldData': v, 'trocas': trocas(fd['corpo'], novo)})
            F.setdefault('_novo', {})[s, l] = novo
        F[s] = {'colecao': DEST, 'aviso': 'Guias do Ártico russo sem roteiro, como chegar e custos (ferramentas/artico-russo-2026-12-27/LEIA.md). SÓ DEPOIS da seguranca-A-1. Gravar com trava-e-grava.sh; depois publicar só o espelho.', 'itens': its}
    return F, antes
def arq(s): return f'{R}/ferramentas/cms/fila/artico-russo-{s}.json'
if __name__ == '__main__':
    F, antes = monta(); novo = F.pop('_novo'); os.makedirs('/tmp/ar/depois', exist_ok=True)
    if sys.argv[1:] == ['confere']:
        for s, q in F.items(): assert json.load(open(arq(s))) == q, s
        assert json.load(gzip.open(A + '/antes-completo.json.gz')) == antes; print('filas em disco iguais às montadas agora'); sys.exit()
    with gzip.GzipFile(A + '/antes-completo.json.gz', 'wb', mtime=0) as g: g.write(json.dumps(antes, ensure_ascii=False).encode())
    for s, q in F.items(): json.dump(q, open(arq(s), 'w'), ensure_ascii=False, indent=1); print(s, [(len(antes[s]['l'][l]['corpo']), len(novo[s, l])) for l in LS])
    json.dump({f'{s}|{l}': c for (s, l), c in novo.items()}, open('/tmp/ar/novo.json', 'w'), ensure_ascii=False)
