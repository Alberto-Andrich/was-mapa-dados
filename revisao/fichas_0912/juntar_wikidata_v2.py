"""Junta o resultado do Wikidata (wikidata_conferir.js) com conferir_wikidata.csv.

Uso: python3 ferramentas/juntar_wikidata.py wikidata_resultado.csv
Gera conferir_wikidata_resultado.csv com colunas novas:
  wd_km, wd_cr, wd_iucn, wd_foto, ok_km, ok_cr, ok_iucn
Regra (a mesma das fichas): número só vale se ficha e Wikidata concordam dentro de ~1 %.
  ok_* = sim | nao | so_wd (ficha sem número, Wikidata tem) | so_ficha | vazio
Ficha com ok_* = nao: o número sai da ficha (None) até alguém conferir na fonte primária.
Ficha com so_wd: pode entrar o número do Wikidata se o km do mapa (mapa_km) não contradiz.
Não grava nada nas fichas: a decisão fica registrada na planilha e no LEIA do lote.
"""
import csv, sys

IUCN = {'Ia': 'Ia', 'Ib': 'Ib', 'II': 'II', 'III': 'III', 'IV': 'IV', 'V': 'V', 'VI': 'VI'}


def iucn_curta(rot):
    # rótulos do Wikidata: "IUCN category II", "IUCN category Ia" etc.
    rot = (rot or '').replace('IUCN category', '').split(':')[0].strip()
    return IUCN.get(rot, rot)


def compara_km(a, b):
    if not a and not b: return ''
    if a and not b: return 'so_ficha'
    if b and not a: return 'so_wd'
    a, b = float(a), float(b)
    return 'sim' if abs(a - b) <= 0.011 * max(a, b) else 'nao'


def compara(a, b):
    if not a and not b: return ''
    if a and not b: return 'so_ficha'
    if b and not a: return 'so_wd'
    return 'sim' if str(a).strip() == str(b).strip() else 'nao'


wd = {r['q']: r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter=';')}
linhas = list(csv.DictReader(open('conferir_wikidata.csv', encoding='utf-8')))
campos = list(linhas[0].keys()) + ['wd_km', 'wd_cr', 'wd_iucn', 'wd_foto', 'ok_km', 'ok_cr', 'ok_iucn']
with open('conferir_wikidata_resultado.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, campos); w.writeheader()
    cont = {}
    for r in linhas:
        x = wd.get(r['q'], {})
        r['wd_km'] = x.get('area_km2', '')
        r['wd_cr'] = (x.get('inicio', '') or '')[:4]
        r['wd_iucn'] = iucn_curta(x.get('iucn', ''))
        r['wd_foto'] = x.get('foto', '')
        r['ok_km'] = compara_km(r['km'], r['wd_km'])
        r['ok_cr'] = compara((r['cr'] or '')[:4], r['wd_cr'])
        r['ok_iucn'] = compara(r['iucn'], r['wd_iucn'])
        for k in ('ok_km', 'ok_cr', 'ok_iucn'):
            cont[(k, r[k])] = cont.get((k, r[k]), 0) + 1
        w.writerow(r)
for k in sorted(cont): print(k, cont[k])
