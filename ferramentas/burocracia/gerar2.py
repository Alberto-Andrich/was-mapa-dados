#!/usr/bin/env python3
"""Burocracia WAS, dados v2 (20/12/2026, chat 58, pedido do Alberto: passaporte de qualquer país e todos os destinos).
Fonte: Entry Requirements Dataset (TravelRequirements.info, AXG Sp. z o.o., CC BY 4.0,
https://github.com/travel-requirements/entry-requirements).
Uso: python3 -I gerar2.py <pasta-do-dataset> <pasta-v1-burocracia>
Gera em <v1/burocracia>/v2/:
  indice.json       lista de destinos {iso: {en, slug?}} e de passaportes (códigos)
  pass/<XX>.json    para o passaporte XX: {iso: [exigência, dias, prorrogação]} de todos os destinos (mapa e lista)
  p/<iso>.json      ficha completa de um destino, com a regra de visto para todos os passaportes
                    (tipos de visto por id na tabela vt; fonte nula = fonte padrão fd)
Os 10 países do piloto mantêm a ficha própria (/travel-requirements-<país>); os outros usam /travel-requirements?pais=<iso>."""
import json, sys, os, glob, datetime
DS, OUT = sys.argv[1], os.path.join(sys.argv[2], 'v2')
FICHAS = {'np':'nepal','pe':'peru','tz':'tanzania','ar':'argentina','cl':'chile',
          'is':'iceland','ke':'kenya','au':'australia','id':'indonesia','ca':'canada'}
os.makedirs(os.path.join(OUT,'pass'), exist_ok=True); os.makedirs(os.path.join(OUT,'p'), exist_ok=True)
def src(s):
    if not s: return None
    return {k:s[k] for k in ('url','name','lastVerified','lastChanged') if s.get(k)} or None
def txt(o): return (o or {}).get('text') or None
def dump(obj, path):
    json.dump(obj, open(path,'w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
agora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
CRED = 'TravelRequirements.info — Entry Requirements Dataset, AXG Sp. z o.o., https://travelrequirements.info/data/ (CC BY 4.0)'
LIC = 'https://creativecommons.org/licenses/by/4.0/'
dests = []
for f in sorted(glob.glob(os.path.join(DS,'destinations','*.json'))):
    d = json.load(open(f, encoding='utf-8')); dests.append(d)
PASS = sorted({q for d in dests for q in d['visaPolicy']['byPassport']})
porpass = {q:{} for q in PASS}
indice = {'v':2,'gerado':agora,'credito':CRED,'licenca':LIC,'passaportes':PASS,'p':{}}
for d in dests:
    iso = d['iso2'].lower()
    vp, er = d['visaPolicy'], d['entryRequirements']
    vtab = {v['id']:v for v in d.get('visaTypes',[])}
    defs = src(vp.get('defaultSource'))
    vt = {}
    for vid, v in vtab.items():
        fee = v.get('fee') or {}
        vt[vid] = {'n':v.get('name'),'m':v.get('method'),'dias':v.get('stayDays'),
                   'taxa':[fee.get('amount'),fee.get('currency')] if fee.get('amount') is not None else None,'url':v.get('applyUrl')}
    pp = {}
    for q, b in vp['byPassport'].items():
        s = b.get('source')
        if not s and (b.get('quote') or b.get('evidence')):
            s = {'url':(b.get('quote') or b.get('evidence') or {}).get('url'),'name':(vp.get('defaultSource') or {}).get('name'),'lastVerified':(vp.get('defaultSource') or {}).get('lastVerified')}
        s = src(s)
        x = {'r':b.get('requirement','unconfirmed')}
        if b.get('maxStayDays'): x['dias'] = b['maxStayDays']
        if b.get('extendableDays'): x['ext'] = b['extendableDays']
        if b.get('notes'): x['nota'] = b['notes']
        t = [i for i in (b.get('visaTypes') or []) if i in vt]
        if t: x['tipos'] = t
        if s and s != defs: x['fonte'] = s
        pp[q] = x
        porpass[q][iso] = [x['r'], x.get('dias'), x.get('ext')]
    vac = [{'id':v.get('id'),'quando':v.get('requiredWhen'),'cert':v.get('certificate'),'t':v.get('text'),'fonte':src(v.get('source'))} for v in er.get('vaccinations',[])]
    ins, onw, fun, ov = er.get('travelInsurance',{}), er.get('onwardTicket',{}), er.get('proofOfFunds',{}), er.get('overstay',{})
    pv = er.get('passportValidity',{})
    c = {'en':d['names']['common'],'atual':d['meta'].get('lastUpdated'),
         'fontes':[src(s) for s in d['meta'].get('primarySources',[])],'fd':defs,'vt':vt,'pp':pp,
         'passaporte':{'regra':pv.get('rule'),'t':txt(pv),'fonte':src(pv.get('source'))},
         'vac':vac,
         'seguro':{'obr':ins.get('required'),'quem':ins.get('appliesTo'),'t':txt(ins),'fonte':src(ins.get('source'))},
         'volta':{'obr':onw.get('required'),'t':txt(onw),'fonte':src(onw.get('source'))},
         'dinheiro':{'obr':fun.get('required'),'t':txt(fun),'fonte':src(fun.get('source'))},
         'forms':[{'n':x.get('name'),'obr':x.get('mandatory'),'quando':x.get('submitAt'),'url':x.get('url'),'fonte':src(x.get('source'))} for x in er.get('declarations',[])],
         'multa':{'f':ov.get('fine'),'t':txt(ov),'fonte':src(ov.get('source'))}}
    if iso in FICHAS: c['slug'] = 'burocracia-' + FICHAS[iso]
    dump(c, os.path.join(OUT,'p',iso+'.json'))
    e = {'en':c['en']}
    if iso in FICHAS: e['slug'] = c['slug']
    indice['p'][iso] = e
for q, m in porpass.items():
    dump({'v':2,'gerado':agora,'pass':q,'r':m}, os.path.join(OUT,'pass',q+'.json'))
dump(indice, os.path.join(OUT,'indice.json'))
tam = lambda p: sum(os.path.getsize(x) for x in glob.glob(os.path.join(OUT,p)))
print('ok', len(dests), 'destinos', len(PASS), 'passaportes;', 'p/', tam('p/*.json'), 'pass/', tam('pass/*.json'), 'indice', os.path.getsize(os.path.join(OUT,'indice.json')))
