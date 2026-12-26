"""Monta a fila e o MUDANCAS.md do lote 12. Uso: python3 -B monta.py [copia-atual.json.gz]
Sem argumento: "antes" = última cópia do corpo no repositório (Arthur e Carolina 22/12, Valter 24/12 23h45, os outros quatro 20/12/2026, todas de antes da última gravação) e índice da busca de 26/12 para "descricao-seo".
Com argumento: o backup que o gravar.py em teste acabou de guardar. Aí confere tudo contra o CMS de agora e grava também a soma do corpo."""
import gzip, hashlib, json, os, re, sys
from trocas import T, SEO, RESUMO
R = '/home/claude/was-mapa-dados/'; A = os.path.dirname(os.path.abspath(__file__)) + '/'; COL = '64deae254b5dc28b3180428d'
FILA = R + 'ferramentas/cms/fila/aventureiros-c-2026-12-26.json'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
IDS = {'ale-dupont': '64deae264b5dc28b3180470a', 'arthur-simoes': '64deae264b5dc28b3180471b', 'carolina-schrappe': '64deae264b5dc28b318047a5', 'celso-cavallini': '64deae264b5dc28b31804700',
 'coronel-leite': '64deae264b5dc28b318047aa', 'cristian-dimitrius': '64deae264b5dc28b31804796', 'valter-patrial': '64deae264b5dc28b3180476f'}
h = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
N = '\u00a0'; SLUG = {v: k for k, v in IDS.items()}; LING = {v: k for k, v in LOC.items()}
corpo, desc, resu, cru = {}, {}, {}, len(sys.argv) > 1
if cru:
    for x in json.load(gzip.open(sys.argv[1], 'rt')):
        k = SLUG[x['id']], LING[x['cmsLocaleId']]; corpo[k] = x['fieldData']['corpo']; desc[k] = x['fieldData'].get('descricao-seo'); resu[k] = x['fieldData'].get('resumo')
else:
    for p in ('trafego-corpos-2026-12-20', 'trafego-corpos-otimiza-2026-12-22-0144', 'creditos-was-2026-12-24-2345'):
        for x in json.load(gzip.open(f'{R}backup-webflow/{p}/{COL}.json.gz', 'rt')):
            if x['id'] in SLUG: corpo[SLUG[x['id']], LING[x['loc']]] = x['valor']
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
itens = []; md = ['# Lote 12, aventureiros C: antes e depois (26/12/2026)', 'Gerado por `monta.py`. **Nada foi gravado.** Segunda leitura feita: ver `SEGUNDA-LEITURA.md`. Pendências em `PERGUNTAS.md`.', 'Trocas no campo `corpo`; onde está escrito, também em `descricao-seo`. O que não aparece aqui foi lido nas 4 línguas e ficou igual.', '']
for s in IDS:
    md += [f'## {s}', '']
    its = {l: {'id': IDS[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}, 'trocas': []} for l in LOC if (s, l) in corpo}; novo = {l: corpo[s, l] for l in its}  # o backup do teste só traz o que está na fila
    for n, (motivo, ls, *par) in enumerate(T[s], 1):
        if ls == 'MAPA':  # a mesma palavra em vários pontos do mapa: uma troca só, do primeiro ao último ponto (o gravar.py exige trecho único)
            x, y = par[0]; md += [f'**{n}. {motivo}**', '']
            for l in its:
                mm, = [m for m in re.findall("data-mm='([^']*)'", novo[l]) if x in m]; i = mm.index('"pts"'); a = mm[mm.index(x, i):mm.rindex(x) + len(x) + 2]; d = re.sub(re.escape(x) + r'\b', y, a)
                assert novo[l].count(a) == 1 and y not in a; novo[l] = novo[l].replace(a, d); its[l]['trocas'].append({'antes': a, 'depois': d}); md.append(f'- {l}: "{x}" vira "{y}" {a.count(x)} vezes dentro do mapa')
            md.append(''); continue
        md += [f'**{n}. {motivo}**', '', '| | Antes | Depois |', '|---|---|---|']
        for l, (a, d) in ls.items():
            a = acha(corpo[s, l], a, (s, l, n)); d = tipo(l, d); assert a != d and d.count("'") == a.count("'") and not re.search('[—–]', d), (s, l, n)
            acha(novo[l], a, (s, l, n, 'depois das outras trocas')); novo[l] = novo[l].replace(a, d)
            its[l]['trocas'].append({'antes': a, 'depois': d}); md.append(f'| {l} | {a} | {d} |' if 'filhos' not in motivo else f'| {l} | (frase com os três nomes, omitida aqui) | (sem a frase) |')
        md.append('')
    for l in its:
        assert marcas(corpo[s, l]) == marcas(novo[l]), (s, l, 'marcas')
        for t in re.findall(r"ld\+json'>(.*?)</script>", novo[l], flags=re.S) + re.findall(r"data-mm='([^']*)'", novo[l]): json.loads(t)
        if l in SEO.get(s, {}):
            a = desc[s, l]; x, y = SEO[s][l]; x = acha(a, x, (s, l, 'seo')); d = a.replace(x, tipo(l, y)); assert len(d) <= 160, (s, l, len(d), d)
            its[l]['fieldData']['descricao-seo'] = d; its[l]['antes_sha256']['descricao-seo'] = h(a); md += [f'- **{l}, `descricao-seo`** ({len(d)} letras). Antes: {a} Depois: {d}']
        if cru and l in RESUMO.get(s, {}):  # resumo do cartão: só com o backup do teste
            a = resu[s, l]; x, y = RESUMO[s][l]; x = acha(a, x, (s, l, 'resumo')); d = a.replace(x, tipo(l, y))
            its[l]['fieldData']['resumo'] = d; its[l]['antes_sha256']['resumo'] = h(a); md += [f'- **{l}, `resumo`** ({len(d)} letras). Antes: {a} Depois: {d}']
        if cru: its[l]['antes_sha256']['corpo'] = h(corpo[s, l])
        if its[l]['trocas'] or its[l]['fieldData']: itens.append(its[l])  # língua sem mudança fica fora da fila
    md.append(''); print(s, {l: len(its[l]['trocas']) for l in its})
json.dump({'colecao': COL, 'aviso': 'Lote 12, aventureiros C. SÓ COM SEGUNDA LEITURA. gravar.py em teste; python3 -B monta.py <backup do teste>; confere_trava.py; gravar só com PODE GRAVAR.', 'itens': itens}, open(FILA, 'w'), ensure_ascii=False, indent=1)
open(A + 'MUDANCAS.md', 'w').write('\n'.join(md) + '\n'); print('itens', len(itens), 'trocas', sum(len(i['trocas']) for i in itens), 'cópia do CMS' if cru else 'cópia do repositório')
