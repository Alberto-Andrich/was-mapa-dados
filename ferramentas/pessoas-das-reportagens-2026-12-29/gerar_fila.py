"""Grava, só nesta pasta (fila/), os dados no formato que "CMS gravar" lê. NÃO envia nada. Na raiz: python3 -B ferramentas/pessoas-das-reportagens-2026-12-29/gerar_fila.py
Os ids são marcadores ("ID:<slug>"): criar antes os itens de criar-lote.json, preencher ids.json ({"slug": {"id": "24 letras"}}) e rodar de novo. Como no lote dos 23, o corpo leva o desenho neutro de reserva no lugar do mapa (regra de 27/12: mapa desenhado não), e os pontos do mapa ficam em mapa.spec de cada .py para o mini-mapa. Também grava lista-commons.txt."""
import copy, html, json, os, re, sys
sys.dont_write_bytecode = True
import conferir, gerar, lote
B = conferir.B; F = B + '/fila'; Ps = conferir.carrega(); er = conferir.confere(Ps)
if er: raise SystemExit('\n'.join(er))
LUG = {'angrita': {'mount-everest': '6b098113de100dd4fdedcf01'}, 'lambton': {'mount-everest': '6b098113de100dd4fdedcf01'}, 'janssen': {'mont-blanc-chamonix': '6b2c08911bcdac593d27a6e3'}, 'yeda': {'salvador': '6b0965223dd0ed999433caf4'}}  # ids tirados dos lotes antigos; faltam ngorongoro-crater (maryleakey) e northeast-greenland-national-park (clack)
cfg = dict(lote='pessoas', data='2026-12-29', perfis=list(Ps), lugares=LUG, livros={}, livros_ids={}, chaves={}, nome_cms={})
ids = json.load(open(B + '/ids.json')) if os.path.exists(B + '/ids.json') else None
RES = lote.W + 'mini/reserva-1.0.0.svg'; RALT = dict(pt='Desenho de um globo, no lugar do mapa interativo', en='Drawing of a globe, in place of the interactive map', es='Dibujo de un globo, en lugar del mapa interactivo', fr='Dessin d’un globe, à la place de la carte interactive')
def campos(n, P, l):
    fd = lote.campos(cfg, n, P, l); a = html.escape(P['mapa']['alt'][l], quote=True).replace('&#x27;', '&#39;')
    fd['corpo'], k = re.subn(r"<img src='[^']+/exploradores/mapas/[^']+\.svg' loading='lazy' alt='[^']*' class='dw-img'>", lambda _: f"<img src='{RES}' width='1200' height='800' loading='lazy' alt='{html.escape(RALT[l], quote=True)}' data-mapa-alt='{a}' class='dw-img'>", fd['corpo']); assert k == 1, n
    return fd
def grava(n, d): os.makedirs(F, exist_ok=True); json.dump(d, open(f'{F}/{n}', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado', n)
grava('criar-lote.json', [{'name': P['nome'], 'slug': P['slug']} for P in Ps.values()])
it = [{'id': ids[P['slug']]['id'] if ids else 'ID:' + P['slug'], 'cmsLocaleId': gerar.LOC[l], 'fieldData': campos(n, P, l)} for n, P in Ps.items() for l in lote.LG]
grava('exploradores-pessoas-1.json', {'colecao': lote.COL, 'itens': it}); print(len(it), 'itens; maior corpo', max(len(i['fieldData']['corpo']) for i in it))
for P in Ps.values():
    for l in lote.LG:
        sp = copy.deepcopy(P['mapa']['spec']); x0, x1, y0, y1 = sp['bbox']
        for p in sp['pts'][l]: assert x0 < p[0] < x1 and y0 < p[1] < y1, (P['slug'], p)
L = []
for n, P in Ps.items():
    for k, c in zip(lote.chaves(cfg, n, P), P['creditos']):
        if c['arquivo'] not in L: L.append(c['arquivo'])
        print(P['slug'], k, 'JÁ TEM' if os.path.exists(f'{lote.R}/v1/leves-h/{k}-1600.webp') else 'falta')
open(B + '/lista-commons.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
