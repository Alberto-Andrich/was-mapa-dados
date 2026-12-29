"""Peças comuns da integração dos 22 perfis (29/12/2026): lê os 12 de pessoas-das-reportagens e os 10 de herois-artistas, sem mudar nada neles.
Os artistas usam outro molde; aqui entram no mesmo formato dos outros. Tudo o que se gera vai para saida/, com o mesmo caminho do repositório. Quem copia é instalar.py.
Lotes: P (10 das reportagens), L (Kimeu e Mary Leakey, cujas 3 fotos chegaram em 29/12), H (10 artistas). Nos comandos, letras juntas (PH, PLH); sem letra, todos os que estão prontos."""
import importlib, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); FER = R + '/ferramentas'; S = B + '/saida'
PES = FER + '/pessoas-das-reportagens-2026-12-29'; ART = FER + '/herois-artistas-2026-12-29'
sys.path[:0] = [B, FER + '/exploradores', FER + '/fotos-leves']
import commons, lote
LG = lote.LG; W = lote.W; CFG = json.load(open(B + '/lote.json', encoding='utf-8')); LOTES = CFG['lotes']; DATA = CFG['data']
def J(p): return json.load(open(p, encoding='utf-8'))
def modulo(nome, p):
    s = importlib.util.spec_from_file_location(nome, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sys.path.append(PES); cartoes = modulo('cartoes22', PES + '/cartoes.py')
REC = dict(pt=' Recorte da WAS.', en=' Cropped by WAS.', es=' Recorte de la WAS.', fr=' Recadrage de la WAS.')
DESF = dict(pt=' Recorte da WAS, com as laterais desfocadas.', en=' Cropped by WAS, with blurred sides.', es=' Recorte de la WAS, con los lados desenfocados.', fr=' Recadrage de la WAS, avec les côtés floutés.')
FAIXA = dict(pt=' Recorte da WAS, com faixas desfocadas em cima e embaixo.', en=' Cropped by WAS, with blurred strips above and below.', es=' Recorte de la WAS, con franjas desenfocadas arriba y abajo.', fr=' Recadrage de la WAS, avec des bandes floutées en haut et en bas.')  # foto mais larga que 3:2
IDS = {**J(PES + '/ids.json'), **J(ART + '/ids.json')}
def acha(rel): return next((p for p in (f'{S}/{rel}', f'{R}/{rel}') if os.path.exists(p)), f'{R}/{rel}')
def tem(k, w=1600): return os.path.exists(acha(f'v1/leves-h/{k}-{w}.webp'))
def _pessoa(n):
    P = modulo('pp_' + n, f'{PES}/{n}.py').P; k = cartoes.cartao(n, P); tipo = cartoes.C[n][1] if n in cartoes.C and k == cartoes.C[n][3] else ''
    if tipo == 'inteira' and n in ('walcott', 'clack'): tipo = 'faixa'
    P['card'] = k; P['card_cr'] = {l: P['foto']['cap'][l] + ({'inteira': DESF, 'corte': REC, 'faixa': FAIXA}[tipo][l] if tipo else '') for l in LG}
    P['fotos'] = [commons.chave(c['arquivo']) for c in P['creditos']]; P['nomes'] = {l: P['nome'] for l in LG}; return P
_A = {}
def _artista(n):
    if not _A:
        sys.path.append(ART); sys.path.append(ART + '/dados'); _A['base'] = importlib.import_module('base')
        _A['cat'] = {x['s']: x for x in J(ART + '/saida/categorias-herois-invisiveis-itens.json')}
    b = _A['base']; H = importlib.import_module(n).H; c = _A['cat'][H['slug']]; ob = [b.OBRA[o] for o in H['obras']]
    P = dict(nome=H['nome'], nomes={l: H['nome'] for l in LG}, slug=H['slug'], genero='f' if H.get('fem') else 'm', nasc=H.get('birth') or '', morte=H.get('death') or '', categorias='Heróis Invisíveis', paises=H['paises'],
             kicker={l: c['L'][l]['k'] for l in LG}, resumo={l: H[l]['resumo'] for l in LG}, ordem={l: H['ordem'] for l in LG}, fatos=[{l: H[l]['facts'][i] for l in LG} for i in range(5)],
             secoes=[dict(id=i, h2={l: H[l]['secs'][k][0] for l in LG}, ps={l: H[l]['secs'][k][1] for l in LG}) for k, i in enumerate(H['ids'])], legado={l: H[l]['legado'] for l in LG}, tl=[({l: H[l]['tl'][i][0] for l in LG}, {l: H[l]['tl'][i][1] for l in LG}) for i in range(len(H['pt']['tl']))],
             fotos=H['chaves'], creditos=[dict(arquivo=o['arquivo'], autor=o['autor'], licenca=o['licenca']) for o in ob], foto=dict(alt=ob[0]['alt'], cap={l: H[l]['cap'] for l in LG}), card=c['f'].split('/')[-1][:-9], card_cr={l: c['L'][l]['cr'] for l in LG})
    if len(ob) > 1: P['foto2'] = dict(alt=ob[1]['alt'], cap={l: H[l]['cap2'] for l in LG})
    P['mapa'] = dict(cap=CAPA[n], spec=dict(rotas=[])); P['cat_nome'] = c['L']; return P
def _c(pt, en, es, fr): return dict(pt=pt + ' Pontos aproximados.', en=en + ' Approximate points.', es=es + ' Puntos aproximados.', fr=fr + ' Points approximatifs.')
CAPA = {n: _c(f'Os lugares de {x}.', f'The places of {x}.', f'Los lugares de {x}.', f'Les lieux {"d’" if x[0] in "AEIOU" else "de "}{x}.') for n, x in dict(parkinson='Sydney Parkinson', balugani='Luigi Balugani', zain='Shaikh Zain ud-Din', govindoo='Govindoo', keiga='Kawahara Keiga', sakeouse='John Sakeouse', freire='José Joaquim Freire', gould='Elizabeth Gould', breton='Adela Breton', hopkins='Frances Anne Hopkins').items()}
def nomes(q): return [n for l in LOTES if l in q for n in LOTES[l]]
TODOS = nomes('PLH')
def carrega(ns=None): return {n: (_artista if n in LOTES['H'] else _pessoa)(n) for n in (ns or TODOS)}
def falta(n, P): return [k for k in dict.fromkeys(P['fotos'] + [P['card']]) if not tem(k)] + ([P['card'] + '-800'] if tem(P['card']) and not tem(P['card'], 800) else [])
def prontos(): Ps = carrega(); return [l for l in LOTES if not any(falta(n, Ps[n]) for n in LOTES[l])]
def quais():
    "letras pedidas; sem letra, só os lotes com todas as fotos em v1/leves-h"
    q = next((a for a in sys.argv[1:] if a and set(a) <= set(LOTES)), None); return [l for l in LOTES if l in q] if q else prontos()
def grava(rel, d, **k):
    p = f'{S}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, **(k or dict(indent=1))); print('gravado saida/' + rel)
