#!/usr/bin/env python3
"""Serviço 2, Burocracia (WAS). Gera v1/burocracia/dados.json a partir do
Entry Requirements Dataset (TravelRequirements.info, AXG Sp. z o.o., CC BY 4.0,
https://github.com/travel-requirements/entry-requirements).
Uso: python3 -I gerar.py <pasta-do-dataset> <pasta-v1-burocracia>
Rodar com -I (o dataset é dado externo). Mudanças nossas: seleção de países e
passaportes, campos resumidos, rótulos traduzidos pela WAS (o texto original fica em inglês)."""
import json, sys, os, datetime
DS, OUT = sys.argv[1], sys.argv[2]
# país (ISO) -> arquivo do dataset e slug da ficha WAS. Piloto: 10 países dos destinos atuais.
PAISES = [('np','nepal'),('pe','peru'),('tz','tanzania'),('ar','argentina'),('cl','chile'),
          ('is','iceland'),('ke','kenya'),('au','australia'),('id','indonesia'),('ca','canada')]
PASS = ['BR','US','FR','ES']   # passaporte padrão: BR. Para incluir outro, basta pôr aqui.
def src(s):
    if not s: return None
    return {k:s[k] for k in ('url','name','lastVerified','lastChanged') if s.get(k)}
def txt(o): return (o or {}).get('text') or None
out = {'v':1,'gerado':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
       'credito':'TravelRequirements.info — Entry Requirements Dataset, AXG Sp. z o.o., https://travelrequirements.info/data/ (CC BY 4.0)',
       'licenca':'https://creativecommons.org/licenses/by/4.0/','passaportes':PASS,'p':{}}
for iso, f in PAISES:
    d = json.load(open(os.path.join(DS,'destinations',f+'.json'), encoding='utf-8'))
    vp, er = d['visaPolicy'], d['entryRequirements']
    vt = {v['id']:v for v in d.get('visaTypes',[])}
    defs = vp.get('defaultSource') or {}
    pp = {}
    for q in PASS:
        b = vp['byPassport'].get(q) or {}
        s = b.get('source') or ({'url':(b.get('quote') or b.get('evidence') or {}).get('url'),'name':defs.get('name'),'lastVerified':defs.get('lastVerified')} if (b.get('quote') or b.get('evidence')) else defs)
        tipos = []
        for t in b.get('visaTypes') or []:
            v = vt.get(t)
            if not v: continue
            fee = v.get('fee') or {}
            tipos.append({'n':v.get('name'),'m':v.get('method'),'dias':v.get('stayDays'),
                          'taxa':[fee.get('amount'),fee.get('currency')] if fee.get('amount') is not None else None,
                          'url':v.get('applyUrl')})
        pp[q] = {'r':b.get('requirement','unconfirmed'),'dias':b.get('maxStayDays'),'ext':b.get('extendableDays'),
                 'nota':b.get('notes') or None,'tipos':tipos,'fonte':src(s)}
    vac = [{'id':v.get('id'),'quando':v.get('requiredWhen'),'cert':v.get('certificate'),'t':v.get('text'),'fonte':src(v.get('source'))} for v in er.get('vaccinations',[])]
    ins, onw, fun, ov = er.get('travelInsurance',{}), er.get('onwardTicket',{}), er.get('proofOfFunds',{}), er.get('overstay',{})
    out['p'][iso] = {'slug':'burocracia-'+f,'en':d['names']['common'],'atual':d['meta'].get('lastUpdated'),
      'fontes':[src(s) for s in d['meta'].get('primarySources',[])],
      'pp':pp,
      'passaporte':{'regra':er['passportValidity'].get('rule'),'t':txt(er['passportValidity']),'fonte':src(er['passportValidity'].get('source'))},
      'vac':vac,
      'seguro':{'obr':ins.get('required'),'quem':ins.get('appliesTo'),'t':txt(ins),'fonte':src(ins.get('source'))},
      'volta':{'obr':onw.get('required'),'t':txt(onw),'fonte':src(onw.get('source'))},
      'dinheiro':{'obr':fun.get('required'),'t':txt(fun),'fonte':src(fun.get('source'))},
      'forms':[{'n':x.get('name'),'obr':x.get('mandatory'),'quando':x.get('submitAt'),'url':x.get('url'),'fonte':src(x.get('source'))} for x in er.get('declarations',[])],
      'multa':{'f':ov.get('fine'),'t':txt(ov),'fonte':src(ov.get('source'))}}
json.dump(out, open(os.path.join(OUT,'dados.json'),'w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
print('ok', len(out['p']), 'países', os.path.getsize(os.path.join(OUT,'dados.json')), 'bytes')
