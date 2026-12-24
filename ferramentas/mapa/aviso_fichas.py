"""Fichas do mapa em lugares desaconselhados (CONVITES-2026-12-24.md, seção 3): grava VERSÃO NOVA dos JSONs do mapa sem "o que fazer" e sem meses, com o aviso oficial em 4 línguas.
Uso: python3 ferramentas/mapa/aviso_fichas.py   (rodar depois de gerar_guias.py; nunca edita o arquivo antigo)
Para acrescentar uma ficha: pôr a linha em LISTA e rodar; depois trocar o nome dos arquivos em URLS, no mapa.
Campo novo na ficha: al = {cc: país do aviso ('' = texto do guia), d: dia, t: {pt,en,es,fr}, f: [[fonte, endereço]]}."""
import json, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, 'ferramentas/mapa')
import gerar_guias as G
# (arquivo, chave, nome da ficha, país do aviso, guia de onde sai o texto)
LISTA = [('cumes', '', 'Elbrus', 'ru', ''), ('cumes', '', 'Puncak Jaya (Carstensz)', '', 'carstensz-pyramid'), ('cumes', '', 'Monte Damavand', 'ir', ''), ('cumes', '', 'Monte Roraima', '', 'mount-roraima'),
         ('destaques', '', 'Parque Nacional Canaima', '', 'canaima-national-park'), ('destaques', '', 'Parque Nacional de Virunga', 'cd', ''), ('vulcoes', 'VU', 'Nyiragongo', '', 'mount-nyiragongo'), ('vulcoes', 'VU', 'Erta Ale', '', 'erta-ale'),
         ('vulcoes', 'VU', 'Avachinsky', 'ru', ''), ('vulcoes', 'VU', 'Monte Camarões', 'cm', ''), ('mergulho-trekking', 'trek', 'Montes Simien', '', 'simien-mountains'), ('fauna-ativ', 'FA', 'Gorilas-das-montanhas em Bwindi', 'ug', ''),
         ('fauna-ativ', 'FA', 'Chimpanzés de Kibale', 'ug', ''), ('naufragios', 'NF', 'Umbria', 'sd', ''), ('cavernas', 'CV', 'Gruta de Jeita', 'lb', ''), ('cavernas', 'CV', 'Cueva del Guácharo', 've', ''), ('camadas2', 'O', 'Estrada dos Ossos', 'ru', ''),
         # não tinham "o que fazer" nem meses, mas ficam em país ou região desaconselhada: só ganham o aviso
         ('castelos', 'CS', 'Arg-e Bam', 'ir', ''), ('castelos', 'CS', 'Krak des Chevaliers', 'sy', ''), ('castelos', 'CS', 'Fasil Ghebbi, Gondar', 'et', '')]
AV = {x['p'][0]: x for x in G.J('v1/alerta/alertas.json')['itens'] if x['id'].startswith('aviso-')}
GU = {l: {g['s']: g for g in G.J(f'v1/mapa-aventura/guias/guias-{G.N}-{l}.json')['g']} for l in G.LG}
novos = {}
for arq, ch, nome, cc, gu in LISTA:
    p = G.ultimo(arq)
    if arq not in novos: novos[arq] = (p, G.J(p))
    d = novos[arq][1]; d = d[ch] if ch else d; l = [x for x in (d if isinstance(d, list) else d['pontos']) if x['n'] == nome]
    if len(l) != 1: sys.exit(f'{arq}: {len(l)} fichas com o nome {nome}')
    x = l[0]
    if x.get('al'): continue
    if cc: a = AV[cc]; al = {'cc': cc, 'd': a['d'], 't': dict(zip(G.LG, a['txt'])), 'f': [[z['n'], z['u']] for z in a['f']]}
    else: al = {'cc': '', 'd': G.J('v1/alerta/alertas.json')['atualizado'][:10], 't': {l: GU[l][gu]['at'] for l in G.LG}, 'f': []}
    for k in ('fazer', 'meses'):
        if k in x: x[k] = [] if k == 'meses' else ''
    x['al'] = al
for arq, (p, d) in novos.items():
    v = int(re.search(r'-v(\d+)\.json', p)[1]); q = p.replace(f'-v{v}.json', f'-v{v + 1}.json')
    if json.dumps(d, sort_keys=True) == json.dumps(G.J(p), sort_keys=True): print(arq, 'sem mudança'); continue
    json.dump(d, open(q, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(q)
