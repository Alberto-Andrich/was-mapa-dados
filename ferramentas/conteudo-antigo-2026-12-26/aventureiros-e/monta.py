"""Monta a fila e o MUDANCAS.md do lote 14. Uso: python3 -B monta.py [copia-atual.json.gz]
Sem argumento: "antes" = última cópia do corpo no repositório (Marco Brotto e Waldemar 22/12; Marcos, Maximo e Ruver 20/12; Max 25/12/2026, o texto gravado naquele dia) e índice da busca de 26/12 para "descricao-seo".
Com argumento: o backup que o gravar.py em teste acabou de guardar. Aí confere tudo contra o CMS de agora e grava também a soma do corpo."""
import gzip, hashlib, json, os, re, sys
from trocas import T, SEO, RESUMO, TITULO
R = '/home/claude/was-mapa-dados/'; A = os.path.dirname(os.path.abspath(__file__)) + '/'; COL = '64deae254b5dc28b3180428d'
FILA = R + 'ferramentas/cms/fila/aventureiros-e-2026-12-26.json'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
IDS = {'marco-brotto': '64deae264b5dc28b318046f0', 'marcos-palhares': '64deae264b5dc28b3180471e', 'max-fercondini': '64deae264b5dc28b31804799', 'maximo-kausch': '64deae264b5dc28b3180476b',
 'ruver-bandeira': '64ef9bba94d80826aa2ed7bc', 'waldemar-niclevicz': '64deae264b5dc28b3180474b'}
h = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
N = '\u00a0'; SLUG = {v: k for k, v in IDS.items()}; LING = {v: k for k, v in LOC.items()}
corpo, desc, resu, titu, cru = {}, {}, {}, {}, len(sys.argv) > 1
if cru:
    for x in json.load(gzip.open(sys.argv[1], 'rt')):
        k = SLUG[x['id']], LING[x['cmsLocaleId']]; corpo[k] = x['fieldData']['corpo']; desc[k] = x['fieldData'].get('descricao-seo'); resu[k] = x['fieldData'].get('resumo'); titu[k] = x['fieldData'].get('titulo-seo')
else:
    for p in ('trafego-corpos-2026-12-20', 'trafego-corpos-otimiza-2026-12-22-0144'):
        for x in json.load(gzip.open(f'{R}backup-webflow/{p}/{COL}.json.gz', 'rt')):
            if x['id'] in SLUG: corpo[SLUG[x['id']], LING[x['loc']]] = x['valor']
    for x in json.load(open(R + 'ferramentas/cms/fila/hk-fora-max.json'))['itens']: corpo[SLUG[x['id']], LING[x['cmsLocaleId']]] = x['fieldData']['corpo']
    for it in json.load(open(R + 'v1/busca/indice.json'))['itens']:
        if it['p'].startswith('/aventureiros-e-exploradores/') and it['p'].split('/')[-1] in IDS:
            for l, v in it['l'].items(): desc[it['p'].split('/')[-1], l] = v[1]
def acha(txt, a, onde):  # aceita espaço comum ou fixo no texto atual; tem de existir uma vez só
    m = re.findall('[ \u00a0\u202f]'.join(re.escape(p) for p in a.split(' ')), txt); assert len(m) == 1, (onde, len(m), a[:80]); return m[0]
def marcas(v): return re.findall('<[^>]*>', re.sub("alt='[^']*'", '', re.sub("data-mm='[^']*'", '', v)))  # texto alternativo pode mudar
def tipo(l, d):  # espaço fixo da tipografia
    d = re.sub(r' (?=°C)', N, d)
    if l == 'fr': d = re.sub(r' (?=[:;!?»])', N, d); d = re.sub(r'(?<=«) ', N, d); d = re.sub(r'(?<=\d) (?=\d{3}\b)', N, d); d = re.sub(r'(?<=\d) (?=h\b)', N, d)
    return d
def troca(l, a, d):  # guarda os espaços fixos do original quando só muda uma ou outra palavra
    p, q = re.split('[ \u00a0\u202f]', a), d.split(' ')
    if len(p) == len(q) and sum(x != y for x, y in zip(p, q)) <= 2: return ''.join(x + y for x, y in zip(q, re.findall('[ \u00a0\u202f]', a) + ['']))
    return tipo(l, d)
itens = []; md = ['# Lote 14, aventureiros E: antes e depois (26/12/2026)', 'Gerado por `monta.py`. **Nada foi gravado.** **Segunda leitura feita: `SEGUNDA-LEITURA.md`.** Pendências em `PERGUNTAS.md`.', 'Trocas no campo `corpo`; onde está escrito, também em `resumo` e `titulo-seo`. O que não aparece aqui foi lido nas 4 línguas e ficou igual.', '']
for s in IDS:
    md += [f'## {s}', '']
    its = {l: {'id': IDS[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}, 'trocas': []} for l in LOC if (s, l) in corpo}; novo = {l: corpo[s, l] for l in its}  # o backup do teste só traz o que está na fila
    for n, (motivo, ls) in enumerate(T[s], 1):
        md += [f'**{n}. {motivo}**', '', '| | Antes | Depois |', '|---|---|---|']
        for l, (a, d) in ls.items():
            a = acha(corpo[s, l], a, (s, l, n)); d = troca(l, a, d); assert a != d and "'" not in d and not re.search('[—–]', d), (s, l, n)
            acha(novo[l], a, (s, l, n, 'depois das outras trocas')); novo[l] = novo[l].replace(a, d)
            its[l]['trocas'].append({'antes': a, 'depois': d}); md.append(f'| {l} | {a} | {d} |')
        md.append('')
    for l in its:
        assert marcas(corpo[s, l]) == marcas(novo[l]), (s, l, 'marcas')
        for t in re.findall(r"ld\+json'>(.*?)</script>", novo[l], flags=re.S) + re.findall(r"data-mm='([^']*)'", novo[l]): json.loads(t)
        if l in SEO.get(s, {}):
            a = desc[s, l]; x, y = SEO[s][l]; x = acha(a, x, (s, l, 'seo')); d = a.replace(x, troca(l, x, y)); assert len(d) <= max(160, len(a)), (s, l, len(d), d)
            its[l]['fieldData']['descricao-seo'] = d; its[l]['antes_sha256']['descricao-seo'] = h(a); md += [f'- **{l}, `descricao-seo`** ({len(d)} letras). Antes: {a} Depois: {d}']
        if cru and l in RESUMO.get(s, {}):  # resumo do cartão: só com o backup do teste
            a = resu[s, l] or ''; x, y = RESUMO[s][l]
            if not re.search(x.replace(' ', '[ \u00a0\u202f]'), a): print('resumo sem o trecho, fica igual:', s, l); a = None
        else: a = None
        if a:
            x = acha(a, x, (s, l, 'resumo')); d = a.replace(x, troca(l, x, y))
            its[l]['fieldData']['resumo'] = d; its[l]['antes_sha256']['resumo'] = h(a); md += [f'- **{l}, `resumo`** ({len(d)} letras). Antes: {a} Depois: {d}']
        if cru and l in TITULO.get(s, {}):
            a = titu[s, l]; x, y = TITULO[s][l]; x = acha(a, x, (s, l, 'titulo')); d = a.replace(x, troca(l, x, y))
            its[l]['fieldData']['titulo-seo'] = d; its[l]['antes_sha256']['titulo-seo'] = h(a); md += [f'- **{l}, `titulo-seo`** ({len(d)} letras). Antes: {a} Depois: {d}']
        if cru: its[l]['antes_sha256']['corpo'] = h(corpo[s, l])
        if its[l]['trocas'] or its[l]['fieldData']: itens.append(its[l])  # língua sem mudança fica fora da fila
    if cru: [print('  resumo no CMS', s, l, '|', resu[s, l]) for l in its]
    md.append(''); print(s, {l: len(its[l]['trocas']) for l in its})
json.dump({'colecao': COL, 'aviso': 'Lote 14, aventureiros E. Segunda leitura feita. gravar.py em teste; python3 -B monta.py <backup do teste>; confere_trava.py; gravar só com PODE GRAVAR.', 'itens': itens}, open(FILA, 'w'), ensure_ascii=False, indent=1)
open(A + 'MUDANCAS.md', 'w').write('\n'.join(md) + '\n'); print('itens', len(itens), 'trocas', sum(len(i['trocas']) for i in itens), 'cópia do CMS' if cru else 'cópia do repositório')
