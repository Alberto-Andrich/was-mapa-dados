"""Lê consultas-extra.txt com o leitor VERDADEIRO do buscar_guias.py e confere slugs, formato e que cada guia ainda mostra 1 foto. Sem rede. Uso: python3 -B testes_consultas.py"""
import glob, json, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); F = AQ + '/../fotos-guias/'; sys.path.insert(0, F); import buscar_guias as G
q = G.le_consultas(AQ + '/consultas-extra.txt'); P = {g['slug']: g for g in json.load(open(F + 'prioridade.json'))['guias']}
alb = {}
for p in glob.glob(AQ + '/../../v1/mapa-aventura/guias/fotos/pt-*.json'):
    d = json.load(open(p)); d = d.get('guias', d)
    for k, v in d.items(): alb[k] = len(v) if hasattr(v, '__len__') else v
assert len(q) == 11 and [P[s]['n'] for s in q] == sorted(P[s]['n'] for s in q)
for s, x in q.items():
    assert set(x) == {'C', 'B'} and 2 <= len(x['C']) <= 4 and len(x['B']) == 6 and len({b.lower() for b in x['B']}) == 6 and all(len(b.split()) <= 6 for b in x['B']), s
    assert alb[s] == 1, (s, alb[s])
outros = {p: G.le_consultas(p) for p in glob.glob(F + 'consultas/*.txt') if not p.endswith('lote-06.txt')}; ja = {s: os.path.basename(p) for p, d in outros.items() for s in d if s in q}
assert ja == {'sotano-de-las-golondrinas': 'lote-05.txt'}, ja
assert 'sotano-de-las-golondrinas' not in json.load(open(F + 'lote5-2026-12-26/escolha.json'))
print('ok 11 guias, todos em prioridade.json, todos com 1 foto; só o sotano já teve busca (lote 5, e ficou fora da escolha)')
