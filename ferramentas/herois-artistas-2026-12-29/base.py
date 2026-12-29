"""Peças comuns dos 10 artistas para Heróis Invisíveis (29/12/2026). Usa o molde ../herois/render.py sem mudar nada nele.
d(...) monta o bloco de uma língua na ordem do molde; [[texto|/caminho]] vira link com o prefixo da língua."""
import glob, json, os, re, sys, importlib.util
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(B + '/../..')
s = importlib.util.spec_from_file_location('render_herois', R + '/ferramentas/herois/render.py'); render = importlib.util.module_from_spec(s); s.loader.exec_module(render)
LG = ('pt', 'en', 'es', 'fr'); PFX = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
for l in LG: render.L[l]['url'] = PFX[l] + '/world/unsung-heroes'   # endereço de hoje da página (o molde de 13/12 trazia o antigo)
OBRA = {}
for f in [R + '/ferramentas/desenhos-ilustracoes-2026-12-28/obras.json'] + sorted(glob.glob(R + '/ferramentas/desenhos-300/lote*/obras.json')):
    x = json.load(open(f, encoding='utf-8')); x = x if isinstance(x, list) else x.get('obras', list(x.values()))
    for o in x: OBRA[o['id']] = o
PAG = '/content/drawings-and-illustrations#'
VEROBRA = dict(pt='Ver a obra: ', en='See the work: ', es='Ver la obra: ', fr='Voir l’œuvre : ')
FONTES = dict(pt='Fontes consultadas em 29 de dezembro de 2026: ', en='Sources consulted on 29 December 2026: ', es='Fuentes consultadas el 29 de diciembre de 2026: ', fr='Sources consultées le 29 décembre 2026 : ')
PD = {'Domínio público': dict(pt='Domínio público', en='Public domain', es='Dominio público', fr='Domaine public')}
def d(anos, area, resumo, seot, seod, headline, lead, cap, cap2, facts, secs, conf, nconf, espec, tl, legtit, legado, porque):
    return dict(anos=anos, area=area, resumo=resumo, seot=seot + ' | WAS', seod=seod, headline=headline, lead=lead, cap=cap, cap2=cap2, facts=facts, secs=secs, conf=conf, nconf=nconf, espec=espec, tl=tl, legtit=legtit, legado=legado, porque=porque)
def liga(x, l):
    if isinstance(x, str): return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: f"<a href='{PFX[l]}{m[2]}' class='dw-link'>{m[1]}</a>", x)
    if isinstance(x, (list, tuple)): return type(x)(liga(y, l) for y in x)
    return x
def img(k): return render.W + k + '-1600.webp'
def monta(H):
    "do formato curto para o H do molde"
    o1, o2 = OBRA[H['obras'][0]], OBRA[H['obras'][1]] if len(H['obras']) > 1 else None
    out = dict(slug=H['slug'], img=img(H['chaves'][0]), ldname=H['ldname'], wiki=H['wiki'], fem=H.get('fem'), birth=H.get('birth'), death=H.get('death'))
    for i, l in enumerate(LG):
        x = dict(H[l]); x['nomecurto'] = H['nome'][i] if isinstance(H['nome'], tuple) else H['nome']; x['ordem'] = H['ordem']; x['alt'] = o1['alt'][l].rstrip('.')
        S = []
        for k, (sid, sec) in enumerate(zip(H['ids'], x['secs'])):
            t = (sid, sec[0], sec[1]); 
            if o2 and k == H['fig2']: t += ((img(H['chaves'][1]), o2['alt'][l].rstrip('.'), x['cap2']),)
            S.append(t)
        x['secs'] = S; assert len(H['ids']) == len(H[l]['secs']), (H['slug'], l)
        x['btns'] = [(PFX[l] + PAG + o, VEROBRA[l] + OBRA[o]['titulo'][l]) for o in H['obras'] + H.get('mais_obras', [])] + [(PFX[l] + p, n[i]) for p, n in H['btns']]
        x['fontes'] = FONTES[l] + (H['fontes'] if isinstance(H['fontes'], str) else H['fontes'][i])
        x['creditos'] = [(f"{o['titulo'][l]}, {o['autor'][l]}, {o['data'][l]}. {PD.get(o['licenca'], {}).get(l, o['licenca'])}.", re.sub(r'%27', '’', __import__('urllib.parse').parse.quote(o['arquivo'].replace(' ', '_'), safe='()_-.,')).replace('’', '%27')) for o in (o1, o2) if o]
        x['kicker'] = render.L[l]['k'] + ' · ' + x['anos']
        out[l] = liga_dict(x, l)
    return out
def liga_dict(x, l): return {k: (v if k in ('seot', 'seod', 'resumo', 'headline', 'btns', 'creditos') else liga(v, l)) for k, v in x.items()}
