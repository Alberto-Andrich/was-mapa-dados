"""Peças comuns das fichas de territórios (Burocracia WAS, 24/12/2026). Textos sempre em 4 línguas: [pt, en, es, fr].
As fichas de territórios são pesquisa da própria WAS em fonte oficial; não vêm do Entry Requirements Dataset."""
import json, os
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V2 = os.path.join(RAIZ, 'v1/burocracia/v2')
TODOS = json.load(open(os.path.join(V2, 'indice.json'), encoding='utf-8'))['passaportes']
HOJE = '2026-12-24'
def F(url, name, d=HOJE): return {'url': url, 'name': name, 'lastVerified': d}
def base(iso): return json.load(open(os.path.join(V2, 'p', iso + '.json'), encoding='utf-8'))['pp']
BIO = ['Só com passaporte biométrico (eletrônico).', 'Only with a biometric (electronic) passport.', 'Solo con pasaporte biométrico (electrónico).', 'Uniquement avec un passeport biométrique (électronique).']
def grupos(pp):
    """{passaporte: regra} -> [[regra, 'AA BB CC']], para o arquivo ficar pequeno."""
    g = {}
    for q in TODOS:
        k = json.dumps(pp.get(q) or {'r': 'unconfirmed'}, ensure_ascii=False, sort_keys=True); g.setdefault(k, []).append(q)
    return [[json.loads(k), ' '.join(v)] for k, v in g.items()]
def ficha(en, nota, fd, pp, passaporte, vac=(), seguro=None, volta=None, dinheiro=None, forms=(), multa=None, lic=None, vt=None, fontes=()):
    """Campo None (ou sem fonte) = não confirmado em fonte oficial aberta: a página mostra 'confirme no consulado'."""
    nc = {'nc': 1}
    return {'terr': 1, 'en': en, 'atual': HOJE, 'nota': nota, 'fontes': list(fontes) or [fd], 'fd': fd, 'vt': vt or {}, 'g': grupos(pp),
            'passaporte': passaporte or nc, 'vac': list(vac) if vac is not None else [], **({'vacnc': 1} if vac is None else {}),
            'seguro': seguro or nc, 'volta': volta or nc, 'dinheiro': dinheiro or nc, 'forms': list(forms) if forms is not None else [],
            **({'formsnc': 1} if forms is None else {}), 'multa': multa or nc, **({'lic': lic} if lic else {})}
def C(obr, t, fonte, **k): return {'obr': obr, 't': t, 'fonte': fonte, **k}
# frases prontas, iguais em todas as fichas
PODE_VOLTA = ['Pode ser pedida na entrada.', 'You may be asked for it on entry.', 'Pueden pedirlo a la entrada.', 'Il peut être demandé à l’entrée.']
PODE_DIN = ['Pode ser pedida na entrada; a fonte não dá um valor.', 'You may be asked for it on entry; the source gives no amount.', 'Pueden pedirla a la entrada; la fuente no da una cantidad.', 'Il peut être demandé à l’entrée ; la source ne donne pas de montant.']
SEM_VALOR = ['Dinheiro suficiente para toda a estadia; a fonte não dá um valor.', 'Enough funds for the whole stay; the source gives no amount.', 'Fondos suficientes para toda la estancia; la fuente no da una cantidad.', 'Ressources suffisantes pour tout le séjour ; la source ne donne pas de montant.']
def febre(fonte, t=None): return {'id': 'yellow-fever', 'quando': 'arriving-from-risk-country', 'cert': 'ICVP', 't': t, 'fonte': fonte}
def lista(s):
    q = s.split(); assert len(q) == len(set(q)), [x for x in q if q.count(x) > 1]
    assert not [x for x in q if x not in TODOS], [x for x in q if x not in TODOS]
    return q
def canada(slug, nome, d): return F('https://travel.gc.ca/destinations/' + slug, f'Government of Canada — {nome} travel advice', d)
def reino_unido(slug, nome, d): return F(f'https://www.gov.uk/foreign-travel-advice/{slug}/entry-requirements', f'UK Foreign, Commonwealth & Development Office — {nome} entry requirements', d)
def igual(iso, en, nota, fd, fontes=(), **troca):
    """Território que segue as regras do país: copia a ficha do país (com as fontes dela) e troca só o que muda."""
    b = json.load(open(os.path.join(V2, 'p', iso + '.json'), encoding='utf-8')); pp = {}
    for q, x in b['pp'].items():
        x = dict(x)
        if q == iso.upper(): x = {'r': 'freedom-of-movement', 'rot': 'casa', 'fonte': fd}
        elif not x.get('fonte'): x['fonte'] = b['fd']
        pp[q] = x
    lim = lambda c: c if c and (c.get('t') or c.get('obr') is not None or c.get('f')) and c.get('fonte') else None
    k = dict(passaporte=b['passaporte'], vac=b['vac'], seguro=lim(b['seguro']), volta=lim(b['volta']), dinheiro=lim(b['dinheiro']), forms=b['forms'], multa=lim(b['multa']), vt=b['vt'])
    pt = troca.pop('pp', None); k.update(troca)
    if pt: pp.update(pt)
    return ficha(en, nota, fd, pp, fontes=list(fontes) or [fd, b['fd']], **k)
