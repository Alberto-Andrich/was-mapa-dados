"""Confere os 4 perfis do grupo 2 sem gravar nada fora desta pasta. Na raiz: python3 -B ferramentas/exploradores-novos-2026-12-27/grupo-2/conferir.py
Usa as regras de ferramentas/exploradores/lote.py e de exploradores-16/montar.py, e monta o corpo nas 4 línguas para ver se nada quebra. Com "ler pt" (en, es, fr) mostra o texto inteiro."""
import importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '../../..')); sys.path[:0] = [B, R + '/ferramentas/exploradores', R + '/ferramentas/fotos-leves']
import gerar, lote, mapas, mapa, html, copy
LG = ('pt', 'en', 'es', 'fr'); NS = ('nimuendaju', 'manuelurbano', 'thomazreis', 'guamanpoma')
Ps = {n: importlib.import_module(n).P for n in NS}; er = []
for P in Ps.values(): P['paises'] = ' '.join(re.findall('[a-z]{2}', P['paises']))
cfg = dict(perfis=list(NS), lugares={}, livros={}, data='2026-12-28', chaves={})
er += [e for e in lote.confere(cfg, Ps) if 'Prontos e conferidos' not in e]
num = lambda s: sorted(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\u00a0 ](?=\d{3}(?!\d))', '', re.sub(r'(?<=\d)(st|nd|rd|th|er|e|º|ª)\b', '', re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', s)))))
dif = []
for n, P in Ps.items():
    for cam, o in lote.textos(P):
        if '.mapa.spec' in cam: continue
        for k in range(1 if isinstance(o['pt'], str) else len(o['pt'])):
            x = {l: (o[l] if isinstance(o[l], str) else o[l][k]) for l in LG}
            if not isinstance(x['pt'], str): continue
            for l in LG:
                if re.search("—|  |<|'", x[l]): er.append(f'{n} {cam} {l}: travessão, espaço duplo, etiqueta ou apóstrofo reto: {x[l][:60]}')
                if sorted(re.findall(r'\|([^\]]+)\]\]', x[l])) != sorted(re.findall(r'\|([^\]]+)\]\]', x['pt'])): er.append(f'{n} {cam} {l}: links diferentes do português')
            if len({tuple(num(x[l])) for l in LG}) > 1: dif.append((n, cam, k, {l: num(x[l]) for l in LG}))
    for l in LG:
        if len(P['seo_t'][l]) > 60: er.append(f'{n} seo_t {l}: {len(P["seo_t"][l])}')
        if not 120 <= len(P['seo_d'][l]) <= 155: er.append(f'{n} seo_d {l}: {len(P["seo_d"][l])}')
        sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = [[*p[:2], html.escape(p[2]), *p[3:]] for p in sp['pts'][l]]; sp['titulo'] = 'x'; assert mapa.svg(sp).startswith('<svg')
        c = lote.campos(cfg, n, P, l)['corpo']; json.loads(re.search(r"<script type='application/ld\+json'>(.*?)</script>", c)[1])
    e = mapas.monta(n, P)
    for q in e['pts']:
        t = {l: q[5][l] + ' ' + q[4][l] for l in LG}
        if len({tuple(num(t[l])) for l in LG}) > 1: dif.append((n, 'mapa', q[2]['pt'], {l: num(t[l]) for l in LG}))
    pal = {l: sum(len(re.sub(r'\|[^\]]+\]\]', '', y).split()) for _, o in lote.textos(P) for y in ([o[l]] if isinstance(o[l], str) else [z for z in o[l] if isinstance(z, str)])) for l in LG}; print(n, 'palavras', pal)
print('\n'.join('ERRO ' + x for x in er) or 'sem erros'); print('números diferentes entre línguas:'); [print('  ', *d) for d in dif]
if sys.argv[1:2] == ['ler']:
    l = sys.argv[2]
    for n in (sys.argv[3:] or NS):
        P = Ps[n]; t = lambda o: o[l] if isinstance(o, dict) else o
        for k in ('nome', 'seo_t', 'seo_d', 'resumo', 'lead', 'fatos'): print(k.upper(), t(P[k]) if k != 'fatos' else [t(z) for z in P[k]])
        for s in P['secoes']: print('##', t(s['h2'])); print('\n'.join(t(s['ps'])))
        print('STATS', [(t(a), t(b)) for a, b in P['stats']]); print('CERT', {k: t(v) for k, v in P['certezas'].items()}); print('FEITOS', [(t(a), t(b)) for a, b in P['feitos']]); print('TL', [(t(a), t(b)) for a, b in P['tl']])
        print('LEG', '\n'.join(t(P['legado'])), '\n', t(P['porque']), '\nMAPA', t(P['mapa']['txt']), '\n')
