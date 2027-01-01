"""Perrengues, lote 2 (31/12/2026, aprovados pelo Alberto às 22h50). Uso: python3 -B ferramentas/perrengues/lote2/build.py A|B  -> ferramentas/cms/fila/perrengues-lote2-A.json
Textos em dadosA.py e dadosB.py, ids em ids.json, chaves das fotos (com recorte) em fotos.json. Cartões e páginas usam a foto do Worker."""
import json, os, re, sys, urllib.parse, importlib
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(A + '/../../..'); sys.path[:0] = [A, A + '/../lote1']
import importlib.util
_s = open(A + '/../lote1/build.py', encoding='utf-8').read().split('def Q(it')[0].split("L = ['pt'")[1]
exec("L = ['pt'" + _s)
PFX = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
q = sys.argv[1]; I = getattr(importlib.import_module('dados' + q), 'ITENS' + q)
ids = json.load(open(A + '/ids.json')); K = json.load(open(A + '/fotos.json')); ORD = json.load(open(A + '/ordem.json'))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
quem = lambda it, l: it['quem'][l] if isinstance(it['quem'], dict) else it['quem']
com = lambda f: 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(f.replace(' ', '_'))
def fig(i, l, ab):
    u = W + K[i['file']]; assert os.path.exists(f"{R}/v1/leves-h/{K[i['file']]}-1600.webp"), i['file']
    return (f'<figure class="dw-fig{" rd-abertura" if ab else ""}"><img src="{u}-1600.webp" alt="{esc(i["alt"][l])}" class="dw-img" loading="{"eager" if ab else "lazy"}"><figcaption class="dw-cap">{esc(i["cap"][l])} {esc(i["cred"][l])}, {VIA[l]} '
            f'<a href="{com(i["file"])}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')
def corpo(it, l):
    h = '<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">' + fig(it['img'][0], l, True)
    h += f'<div class="dw-kicker">{KICK[l]} · {esc(quem(it, l))}</div><p class="dw-lead">{it["lead"][l]}</p>'
    for n, p in enumerate(it['ps'][l]):
        h += f'<p class="dw-p">{p}</p>' + (fig(it['img'][1], l, False) if n == 1 and len(it['img']) > 1 and K[it['img'][1]['file']] else '')
    if it.get('fato'): h += f'<h2 class="dw-h2">{FDT[l]}</h2><p class="dw-p">{it["fato"][l]}</p>'
    h += f'<p class="dw-small">{esc(it["fontes_txt"][l])} ' + ' · '.join(f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{esc(t if isinstance(t, str) else t[l])}</a>' for t, u in it['fontes']) + '</p>'
    nx = ORD[(ORD.index(it['slug']) + 1) % len(ORD)]
    return h + f'<div class="dw-btns"><a href="{PFX[l]}/mishaps/{nx}" class="dw-btn">{NEXT[l]}</a><a href="{PFX[l]}/mishaps" class="dw-btn">{ALL[l]}</a></div></div></section></div>'
out = []
for it in I:
    for l in L:
        assert len(it['seo_t'][l]) <= 65 and len(it['seo_d'][l]) <= 160, (it['slug'], l)
        for u in re.findall(r'href="(/[^"]+)"', ''.join(it['ps'][l]) + it['lead'][l] + (it.get('fato') or {l: ''})[l]): assert u.startswith(PFX[l] + '/'), (it['slug'], l, u)
        i0 = it['img'][0]
        out.append({'id': ids[it['slug']], 'cmsLocaleId': LOC[l], 'fieldData': {'name': it['name'][l], 'slug': it['slug'], 'chapeu': f'{KICK[l]} · {quem(it, l)}', 'resumo': it['resumo'][l], 'titulo-seo': it['seo_t'][l], 'descricao-seo': it['seo_d'][l], 'quando': it['quando'],
            'foto-principal': {'url': W + K[i0['file']] + '-1600.webp', 'alt': i0['alt'][l]}, 'credito-da-foto-principal': f'{i0["cred"][l]}, {VIA[l]} Wikimedia Commons', 'icone-do-cabecalho': ICONE, 'corpo': corpo(it, l), 'publicado-em': ('2026-12-31T12:00:00.000Z' if q in 'AB' else '2027-01-01T12:00:00.000Z'), 'atualizado-em': ('2026-12-31T12:00:00.000Z' if q in 'AB' else '2027-01-01T12:00:00.000Z')}})
json.dump({'colecao': '6b0a4414927d38441aee179b', 'itens': out}, open(f'{R}/ferramentas/cms/fila/perrengues-lote2-{q}.json', 'w', encoding='utf-8'), ensure_ascii=False); print(len(out), 'itens-língua')
