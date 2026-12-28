#!/usr/bin/env python3
"""Junta textos/lote*.py e grava obras.json e lista-commons.txt. Uso: python3 montar.py
Confere: 4 línguas em tudo, legenda de 40 a 70 palavras, "por que importa" (textos/importa.py) de 20 a 40, sem travessão, tamanho >= 1600, link interno no índice da busca."""
import glob, importlib.util, json, os, re, sys, urllib.parse
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
sys.dont_write_bytecode = True
def carrega(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_src = open(os.path.join(R, 'ferramentas/fotos-leves/commons.py'), encoding='utf8').read()
_ns = {'re': re, 'urllib': urllib}
for f in ('norm', 'djb2', 'chave'): exec(re.search(r'^def %s\(.*?(?=^def |\Z)' % f, _src, re.S | re.M).group(0), _ns)
chave = _ns['chave']
LG = ['pt', 'en', 'es', 'fr']
def l4(v): return dict(zip(LG, v)) if isinstance(v, list) else {l: v for l in LG}
def carregar():
    obras, avisos = [], []; IMP = carrega(os.path.join(D, 'textos/importa.py'), 'importa').IMPORTA
    caminhos = {i['p'] for i in json.load(open(os.path.join(R, 'v1/busca/indice.json'), encoding='utf8'))['itens']}
    for p in sorted(glob.glob(os.path.join(D, 'textos/lote*.py')), key=lambda x: int(re.search(r'(\d+)\.py', x).group(1))):
        for o in carrega(p, 'lote').OBRAS:
            i = o['id']
            if max(o['w'], o['h']) < 1600: avisos.append(f'{i}: tamanho {o["w"]}x{o["h"]}')
            if '?' in o['lic']: avisos.append(f'{i}: licença')
            if o['link'] and o['link'] not in caminhos: avisos.append(f'{i}: link {o["link"]} fora do índice')
            for k in ('t', 'c', 'a', 'data', 'lugar', 'acervo', 'autor'):
                v = o[k]
                if isinstance(v, list) and len(v) != 4: avisos.append(f'{i}: {k} com {len(v)} línguas')
                for x in (v if isinstance(v, list) else [v]):
                    if re.search('[—–]', x): avisos.append(f'{i}: travessão em {k}')
            for l, x in zip(LG, o['c']):
                n = len([w for w in x.split() if re.search(r'\w', w)])
                if not 40 <= n <= 70: avisos.append(f'{i}: legenda {l} com {n} palavras')
            imp = IMP.get(i, {'t': [], 'f': []})
            if len(imp['t']) != 4: avisos.append(f'{i}: por que importa com {len(imp["t"])} línguas')
            for l, x in zip(LG, imp['t']):
                n = len([w for w in x.split() if re.search(r'\w', w)])
                if not 20 <= n <= 40: avisos.append(f'{i}: por que importa {l} com {n} palavras')
                if re.search('[—–]', x): avisos.append(f'{i}: travessão em por que importa')
            arq = o['arq']; k = chave(arq)
            obras.append({'id': i, 'arquivo': arq, 'chave': k, 'w': o['w'], 'h': o['h'],
              'pagina': 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(arq.replace(' ', '_'), safe="(),!:'"),
              'imagem1600': f'v1/leves-h/{k}-1600.webp', 'imagem800': f'v1/leves-h/{k}-800.webp',
              'autor': l4(o['autor']), 'foto': o.get('foto', ''), 'data': l4(o['data']), 'ano': o['ano'], 'seculo': o['sec'],
              'epoca': o['epoca'], 'regiao': o['regiao'], 'tema': o['tema'], 'lugar': l4(o['lugar']), 'acervo': l4(o['acervo']),
              'licenca': o['lic'], 'link': o['link'], 'titulo': l4(o['t']), 'legenda': l4(o['c']), 'importa': l4(imp['t']), 'alt': l4(o['a']),
              'aviso': o.get('aviso', ''), 'fontes': o['fontes'], 'fontes_importa': imp['f']})
    ids = [o['id'] for o in obras]
    for x in set(IMP) - set(ids): avisos.append('por que importa sem obra: ' + x)
    for x in {x for x in ids if ids.count(x) > 1}: avisos.append('id repetido: ' + x)
    return obras, avisos
if __name__ == '__main__':
    obras, avisos = carregar()
    ordem = ['rupestre', 'antiguidade', 'medieval', 's15', 's16', 's17', 's18', 's19']
    obras.sort(key=lambda o: (ordem.index(o['epoca']), o['ano']))
    json.dump({'v': '1.0.0', 'gerado': '2026-12-28', 'n': len(obras), 'obras': obras}, open(os.path.join(D, 'obras.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    open(os.path.join(D, 'lista-commons.txt'), 'w', encoding='utf8').write('\n'.join(o['arquivo'] for o in obras) + '\n')
    print(len(obras), 'obras'); print('\n'.join(avisos) or 'sem avisos')
