"""Monta paginas-estaticas.json: textos fixos do Webflow em que o crédito muda. Uso: python3 -B estaticas.py. Só lê cópias do repositório."""
import json, os, re, sys
sys.dont_write_bytecode = True
from regra import regra
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'; B = R + 'backup-webflow/'; LS = ('pt', 'en', 'es', 'fr')
def nos(o):
    if isinstance(o, dict):
        if 'id' in o and isinstance(o.get('text'), dict): yield o
        for v in o.values(): yield from nos(v)
    elif isinstance(o, list):
        for v in o: yield from nos(v)
def lingua(t): return 'en' if 'Photo:' in t or 'Photos:' in t else 'fr' if re.search(r'Photos?[ \u00a0]:', t) else None
rp = {}
for f in ('rota-polar-pt.json', 'rota-polar-en-es-fr.json'):
    for bl in json.load(open(B + 'rodada-16-2026-12-26/' + f)):
        for n in nos(bl['result']):
            m = re.search(r'(Igor Bely|Alexandre Socci) / Rota Polar', n['text']['text'])
            if m:
                s = lambda x: x.replace(m[0], m[1] + ' / WAS / Rota Polar'); a, h = s(n['text']['text']), s(n['text']['html'])
                assert n['text']['text'].count(m[0]) == 1; rp.setdefault(n['id'], {})[bl['label'][:2]] = {'atual': a, 'novo': regra(a), 'html_atual': h, 'html_novo': regra(h)}
assert len(rp) == 17 and all(set(v) == set(LS) for v in rp.values()) and all(x['novo'].endswith(' / Rota Polar / WAS.') for v in rp.values() for x in v.values())
velho = {i['elemento']: i['textos'] for i in json.load(open(R + 'ferramentas/respostas-1944-2026-12-26/textos-webflow.json'))['itens']}
for k, t in velho.items():
    for l in LS:
        if t[l]: assert rp[k][l]['atual'] == t[l], (k, l, t[l], rp[k][l]['atual'])
home = {}
for f in ('home-territorios-pt-en.json', 'home-territorios-es-fr.json'):
    for bl in json.load(open(B + 'socotra-reportagem-2026-12-24/' + f)):
        for n in nos(bl):
            t = n['text']['text']
            if 'Michelle Weiss /' in t: l = lingua(t) or ('es' if ' y Michelle' in t else 'pt'); home.setdefault(n['id'], {})[l] = {'atual': t, 'novo': regra(t), 'html_atual': n['text']['html'], 'html_novo': regra(n['text']['html'])}
assert all(set(v) == set(LS) for v in home.values()), home
leg = json.load(open(R + 'i18n/legendas/world_world-by-land.json')); wbl = [{'chave': k, 'en': {'atual': v[0], 'novo': regra(v[0])}, 'es': {'atual': v[1], 'novo': regra(v[1])}} for k, v in leg.items() if regra(v[0]) != v[0]]
par = {l: [f'{F}Roy Rudnick {j} Michelle Weiss / Mundo por Terra', f'{F}Roy Rudnick {j} Michelle Weiss / Mundo por Terra / WAS'] for l, F, j in (('pt', '', 'e'), ('en', '', 'and'), ('es', '', 'y'), ('fr', '', 'et'))}
json.dump({'aviso': 'Reler cada nó no Webflow antes de trocar: "atual" é a cópia mais a troca feita na 16ª rodada. Nada aqui foi gravado.',
 'paginas': [
  {'pagina': '6b08111f9e65b4d1cf73b288', 'endereco': '/world/polar-route', 'legendas': 17, 'nos': [{'no': k, 'textos': {l: v[l] for l in LS}} for k, v in rp.items()]},
  {'pagina': '64deae254b5dc28b31804160', 'endereco': '/', 'nota': 'cópia de 24 e 25/12', 'nos': [{'no': k, 'textos': {l: v[l] for l in LS}} for k, v in home.items()]},
  {'pagina': '6b079f60d5a645e8c1acc3ea', 'endereco': '/world/world-by-land', 'legendas': len(wbl), 'nota': 'Não há cópia desta página no repositório: faltam os ids e os textos em português e em francês. Ler os nós e, em cada legenda, trocar só o par abaixo. Os textos em inglês e espanhol vêm de i18n/legendas/world_world-by-land.json. Com waslegendas 1.0.27 no ar antes, a tradução em inglês e espanhol continua funcionando; com a 1.0.26 a legenda apareceria em português.', 'trocar': par, 'legendas_en_es': wbl}]},
 open(os.path.dirname(os.path.abspath(__file__)) + '/paginas-estaticas.json', 'w'), ensure_ascii=False, indent=1)
print(len(rp), 'legendas da Rota Polar;', {k: v['pt'] for k, v in home.items()}, len(wbl), 'legendas de World by Land')
