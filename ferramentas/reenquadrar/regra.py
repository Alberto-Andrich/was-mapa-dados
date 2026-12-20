"""Acrescenta pedidos da ferramenta Reenquadrar em v1/reenquadrar/regras.json e no LOG.
Uso: python3 ferramentas/reenquadrar/regra.py pedidos.txt  (cada linha: [REENQUADRAR v1] {...})
- pag recebe o endereço do pedido E o equivalente antigo/novo (leva 3 de endereços em inglês), porque a ponte do tema
  mostra o endereço antigo durante a carga.
- sel = '#<id da seção> <tag>.<1a classe>' a partir do seletor do pedido; arq = id + nome do arquivo (sem tamanho/extensão).
"""
import json, re, sys, os
R = 'v1/reenquadrar/regras.json'; L = 'backup-webflow/reenquadrar-pedidos/LOG.md'
mp = {}
for f in ['backup-webflow/slugs-ingles-2026-12-20/leva3-paginas.json']:
    for x in json.load(open(f)):
        mp[x['novo']] = x['meio']; mp[x['meio']] = x['novo']
def arq(u):
    b = u.split('?')[0].split('/').pop()
    b = re.sub(r'\.[A-Za-z0-9]+$', '', b)
    b = re.sub(r'(-p-\d+|-\d{3,4})+$', '', b)
    return b
def sel(s, tipo):
    m = re.match(r'#([\w-]+)', s); last = s.split('>')[-1].strip()
    last = re.sub(r':nth-of-type\(\d+\)', '', last)
    tag = last.split('.')[0]; cls = [c for c in last.split('.')[1:] if c and not c.startswith('w-')]
    t = tag + ('.' + cls[0] if cls else '')
    return ('#' + m.group(1) + ' ' + t) if m else t
j = json.load(open(R)); log = open(L).read(); hdr = '|---|---|---|---|---|---|\n'; linhas = []
ids = {r['id'] for r in j['regras']}
for line in open(sys.argv[1]):
    line = line.strip()
    if not line.startswith('[REENQUADRAR'): continue
    d = json.loads(line.split('] ', 1)[1])
    if d['id'] in ids: print('já existe', d['id']); continue
    pg = re.sub(r'^/(en|es|fr)(?=/|$)', '', d['pagina'])
    pg = re.sub(r'^/mundo-was(?=/)', '/world', pg)
    pags = [pg] + ([mp[pg]] if pg in mp else [])
    if d.get('onde') == 'site': pags = ['*']
    r = {'id': d['id'], 'pag': pags}
    if d['elemento']['tipo'] == 'fundo': r['tipo'] = 'fundo'
    r['sel'] = sel(d['elemento']['seletor'], d['elemento']['tipo']); r['arq'] = arq(d['foto'].get('orig') or d['foto']['url'])
    r['pos'] = d['depois']['pos']
    if d['depois'].get('z', 1) > 1.005: r['z'] = d['depois']['z']
    if d['depois'].get('rot'): r['rot'] = d['depois']['rot']
    j['regras'].append(r); ids.add(d['id'])
    nome = d['elemento'].get('perto') or d['elemento'].get('alt') or ''
    extra = (", zoom " + str(r['z']).replace('.', ',')) if 'z' in r else ''
    extra += (", giro " + str(r['rot']).replace('.', ',') + "°") if 'rot' in r else ''
    antes = " (antes 'contain')" if d['antes'].get('ajuste') == 'contain' else ''
    hm = d['quando'][11:16]
    linhas.append("| 20/12 (colado) | %s | %s | %s%s | %s%s, %s | regras.json, espelho |" % (d['id'], d['pagina'], nome[:60], antes, d['depois']['pos'].replace('.', ','), extra, 'todo o site' if d.get('onde') == 'site' else 'só aqui'))
    print('ok', d['id'], r)
from datetime import datetime, timezone, timedelta
j['versao'] = datetime.now(timezone(timedelta(hours=-3))).strftime('%Y-%m-%d %Hh%M')
open(R, 'w').write(json.dumps(j, ensure_ascii=False, indent=1) + '\n')
if linhas: open(L, 'w').write(log.replace(hdr, hdr + '\n'.join(reversed(linhas)) + '\n', 1))
print('total', len(j['regras']))
