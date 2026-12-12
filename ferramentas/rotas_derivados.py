"""Atualiza os dados derivados do traçado (v1/mapa-rotas.json) nos outros arquivos:
- rotas-indice.json: g (até 90 pontos por parte, 2 casas), km (soma por parte, de 10 em 10), bb
- linha-do-tempo-detalhes.json: g (mesmos pontos, 1 casa) dos itens x-<rota>
- linha-do-tempo-dados.json: bb dos itens x-<rota>
Uso: python3 ferramentas/rotas_derivados.py [id1,id2,...]   (sem argumento: todas). Rodar depois de mudar traçados; depois, ferramentas/globo_tempo.py."""
import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), '..', 'v1')
def km(a, b):
    la1, la2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0] - a[0])
    return 6371 * math.acos(max(-1, min(1, math.sin(la1) * math.sin(la2) + math.cos(la1) * math.cos(la2) * math.cos(dl))))
def partes(r):
    P = r['pts']
    if not r.get('pc'): return [P]
    out, s = [], 0
    for _, c in r['pc']: out.append(P[s:s + c]); s += c
    return out
def amostra(P, n=90):
    if len(P) <= n: return P
    return [P[round(i * (len(P) - 1) / (n - 1))] for i in range(n)]
SO = set(sys.argv[1].split(',')) if len(sys.argv) > 1 else None
MR = {r['id']: r for r in json.load(open(f'{R}/mapa-rotas.json'))['rotas']}
def salva(p, J): json.dump(J, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
p = f'{R}/rotas-indice.json'; J = json.load(open(p)); feitos = set()
for x in J['rotas']:
    r = MR.get(x['id'])
    if not r or (SO and x['id'] not in SO): continue
    if x['id'].startswith('mpt'): continue  # Mundo por Terra: km e g da linha do tempo vêm do site oficial; não recalcular
    pp = partes(r); P = r['pts']
    x['g'] = [[[round(a, 2), round(b, 2)] for a, b in amostra(q)] for q in pp if len(q) > 1]
    x['km'] = round(sum(km(a, b) for q in pp for a, b in zip(q, q[1:])), -1)
    x['bb'] = [round(min(q[0] for q in P), 2), round(min(q[1] for q in P), 2), round(max(q[0] for q in P), 2), round(max(q[1] for q in P), 2)]
    feitos.add(x['id'])
salva(p, J); IX = {x['id']: x for x in J['rotas']}
p = f'{R}/linha-do-tempo/linha-do-tempo-detalhes.json'; J = json.load(open(p))
for k, d in J['det'].items():
    if k.startswith('x-') and k[2:] in feitos and 'g' in d:
        d['g'] = [[[round(a, 1), round(b, 1)] for a, b in l] for l in IX[k[2:]]['g']]
salva(p, J)
p = f'{R}/linha-do-tempo/linha-do-tempo-dados.json'; J = json.load(open(p))
for i in J['itens']:
    if i.get('k') == 'rota' and i['id'][2:] in feitos and 'bb' in i: i['bb'] = IX[i['id'][2:]]['bb']
salva(p, J)
print(len(feitos), 'rotas atualizadas')
