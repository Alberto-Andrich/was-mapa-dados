"""Monta e confere as filas seguranca-*.json (27/12/2026) a partir de TROCAS.json (Conta 2 C), extras.py e /tmp/w/estado.json (python3 -B estado.py).
Uso: python3 -B monta.py            monta as filas, a cópia do "antes" e as leituras em texto (/tmp/w/depois)
     python3 -B monta.py confere    confere as filas gravadas em disco contra o estado, do mesmo jeito que o gravar.py"""
import collections, gzip, html, json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path.insert(0, A)
from estado import LS, LOC, DEST, RADAR, h
FILAS = {
 'seguranca-A-1': 'old-havana murmansk northeast-passage wrangel-island cape-chelyuskin lake-baikal socotra mount-etna borobudur-merapi'.split(),
 'seguranca-A-2': 'ayutthaya-and-sukhothai khao-sok-national-park volunteer-point grytviken hunza-valley kamchatka-volcanoes kizhi-island-karelia lena-pillars'.split(),
 'seguranca-B-1': 'bwindi-mountain-gorillas rwenzori-mountains volcanoes-national-park mount-bromo stromboli villarrica-volcano santa-ana-volcano galapagos-national-park saqqara'.split(),
 'seguranca-B-2': 'petra dead-sea jebel-jais karakul-lake-tajikistan salar-de-uyuni lake-titicaca tiwanaku kgari altai-mountains-belukha putorana-plateau'.split(),
 'seguranca-C-radar': ['travel-safely-in-tense-times']}
HOJE = '2026-12-27T12:00:00.000Z'
def limpo(x):
    o = []; m = []; i = 0
    while i < len(x):
        if x[i] == '<': i = x.index('>', i) + 1; continue
        k = re.match(r'&[#\w]+;', x[i:]) if x[i] == '&' else None
        if k: u = html.unescape(k[0]); o += u; m += [(i, i + len(k[0]))] * len(u); i += len(k[0]); continue
        o.append(x[i]); m.append((i, i + 1)); i += 1
    return ''.join(o), m
def par(c, a, d):
    """(antes, depois) em HTML: o trecho real do corpo; o negrito do começo passa para o começo do texto novo"""
    if c.count(a) == 1: return a, d
    t, m = limpo(c); assert t.count(a) == 1, (t.count(a), a[:80])
    i = t.index(a); p, q = m[i][0], m[i + len(a) - 1][1]; H = c[p:q]
    if c[:p].endswith('<strong>'): p -= 8; H = c[p:q]
    k = re.fullmatch(r'<strong>([^<]*)</strong>([^<]*)', H, re.S); assert k, H[:200]
    b = html.unescape(k[1])
    if not d.startswith(b): b = re.match(r'.*?[.!](?=\s)', d)[0]
    return H, '<strong>' + b + '</strong>' + d[len(b):]
def espacos(c, l, a, d):
    """O 'antes' com o espaço que a página usa (comum ou o que não quebra); em francês, o texto novo segue a página"""
    if c.count(a) == 0:
        m = re.findall(re.sub(r'(?:\\ | |\xa0)', '[ \xa0]', re.escape(a)), c)
        if len(m) == 1: d = m[0] + d[len(a):] if d.startswith(a) else d; a = m[0]
    if l == 'fr' and '\xa0:' in c: d = re.sub(r' (?=[:;?!»])|(?<=«) ', '\xa0', d)
    return a, d
def monta():
    from extras import EXTRAS, TROCA_POR, FORA, CAMPOS
    E = json.load(open('/tmp/w/estado.json')); T = json.load(open(R + '/ferramentas/conta2-c/seguranca/TROCAS.json')); prov = []; antes = {}; os.makedirs('/tmp/w/depois', exist_ok=True)
    for nome, slugs in FILAS.items():
        its = []
        for s in slugs:
            for l in LS:
                y = E[s]['l'][l]; fd = y['fd']; c = fd['corpo']; tr = []
                for n, t in enumerate(T):
                    if t['slug'] != s or n in FORA: continue
                    if n in TROCA_POR: tr += TROCA_POR[n](c, l, t['antes'][l], t['depois'][l]); continue
                    tr.append(par(c, t['antes'][l], t['depois'][l]))
                for x in EXTRAS.get(s, []): tr += x(c, l)
                n = c; tr = [espacos(c, l, a, d) for a, d in tr]
                for a, d in tr:
                    if n.count(a) != 1: raise SystemExit(f'{s} {l}: "antes" aparece {n.count(a)} vez(es): {a[:120]}')
                    n = n.replace(a, d)
                cp = {k: v[l] for k, v in CAMPOS.get(s, {}).items()}
                its.append({'id': E[s]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'base': y['fonte'], 'antes_sha256': {'corpo': h(c), 'atualizado-em': h(fd.get('atualizado-em')), **{k: h(fd[k]) for k in cp}}, 'fieldData': {'atualizado-em': HOJE, **cp}, 'trocas': [{'antes': a, 'depois': d} for a, d in tr]})
                antes.setdefault(s, {'id': E[s]['id'], 'colecao': E[s]['colecao'], 'fila': nome, 'l': {}})['l'][l] = {'cmsLocaleId': LOC[l], 'base': y['fonte'], 'lida': y['hora'], 'corpo': c, 'atualizado-em': fd.get('atualizado-em'), **{k: fd[k] for k in cp}}
                z = re.sub(r'<(script|style)\b.*?</\1>', '', n, flags=re.S); z = re.sub(r'<h2[^>]*>', '\n## ', z); z = re.sub(r'</(p|li|div|h\d|td|tr|summary|section|figcaption)>', '\n', z)
                open(f'/tmp/w/depois/{s}.{l}.txt', 'w').write(re.sub(r'\n\s*\n+', '\n', limpo(z)[0]))
        json.dump({'colecao': E[slugs[0]]['colecao'], 'aviso': 'Avisos de segurança relidos em 27/12/2026 (ferramentas/seguranca-2026-12-27/LEIA.md). Gravar com trava-e-grava.sh: teste, confere_trava.py e só com PODE GRAVAR. Depois, publicar só o espelho.', 'itens': its}, open(f'{R}/ferramentas/cms/fila/{nome}.json', 'w'), ensure_ascii=False, indent=1)
        print(nome, len(slugs), 'páginas', len(its), 'itens', sum(len(i['trocas']) for i in its), 'trocas')
    with gzip.GzipFile(A + '/antes-completo.json.gz', 'wb', mtime=0) as g: g.write(json.dumps(antes, ensure_ascii=False).encode())
def confere():
    E = json.load(open('/tmp/w/estado.json')); ruim = 0
    for nome, slugs in FILAS.items():
        q = json.load(open(f'{R}/ferramentas/cms/fila/{nome}.json')); vistos = collections.Counter(); tt = 0
        for it in q['itens']:
            y = E[it['slug']]['l'][it['lingua']]['fd']; c0 = c = y['corpo']; vistos[it['slug']] += 1; e = []
            if it['cmsLocaleId'] != LOC[it['lingua']] or it['id'] != E[it['slug']]['id'] or q['colecao'] != E[it['slug']]['colecao']: e.append('id, língua ou coleção')
            for k, v in it['antes_sha256'].items():
                if h(y.get(k)) != v: e.append('soma de ' + k)
            for t in it['trocas']:
                tt += 1
                if c0.count(t['antes']) != 1 or c.count(t['antes']) != 1: e.append((c0.count(t['antes']), c.count(t['antes']), t['antes'][:60]))
                c = c.replace(t['antes'], t['depois'])
            for g in ('div', 'p', 'strong', 'a', 'li', 'ul', 'section', 'details', 'summary', 'h2', 'h3', 'table', 'tr', 'td', 'script'):
                f = lambda x: len(re.findall(rf'<{g}\b', x)) - x.count(f'</{g}>')
                if f(c) != f(c0): e.append('etiqueta aberta: ' + g)
            for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', c, re.S):
                try: json.loads(j)
                except Exception as x: e.append('ld+json ' + str(x))
            if any(t['depois'].count('—') > t['antes'].count('—') for t in it['trocas']): e.append('travessão novo')
            if e: ruim += 1; print('ERRO', nome, it['slug'], it['lingua'], e)
        n = {s: {l: len(i['trocas']) for i in q['itens'] if i['slug'] == s for l in [i['lingua']]} for s in vistos}
        for s, v in n.items():
            if len(set(v.values())) != 1 or set(v) != set(LS): ruim += 1; print('ERRO línguas', s, v)
        assert sorted(vistos) == sorted(slugs); print(nome, len(q['itens']), 'itens', tt, 'trocas conferidas')
    print('TUDO CERTO' if not ruim else f'{ruim} ERROS'); sys.exit(bool(ruim))
if __name__ == '__main__': confere() if sys.argv[1:] == ['confere'] else monta()
