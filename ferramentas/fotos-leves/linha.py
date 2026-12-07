"""Troca as fotos da Linha do tempo (detalhes) pelas versões leves do Worker, quando existem.
Original guardado em "imgo" (idempotente: sempre parte de imgo). Uso: python3 linha.py <repo> <indice.json> <lista-leves-webflow>"""
import json, re, sys, urllib.parse
sys.path.insert(0, sys.argv[1] + '/ferramentas/fotos-leves')
import commons, webflow
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
arq = sys.argv[1] + '/v1/linha-do-tempo/linha-do-tempo-detalhes.json'
txt = open(arq, encoding='utf-8').read(); d = json.loads(txt)
ind = set(json.load(open(sys.argv[2]))); wf = set(open(sys.argv[3]).read().split())
c = {'commons': 0, 'webflow': 0, 'fica': 0}
for v in d['det'].values():
    o = v.get('imgo') or v.get('img') or ''
    if not o: continue
    novo = None
    m = re.search(r'Special:FilePath/([^?#]+)', o)
    if m and commons.chave(urllib.parse.unquote(m.group(1))) in ind:
        novo = W + 'leves-c/' + commons.chave(urllib.parse.unquote(m.group(1))) + '-960.webp'; c['commons'] += 1
    elif 'website-files.com' in o and webflow.chave(o) + '-1600.webp' in wf:
        novo = W + 'leves/' + webflow.chave(o) + '-1600.webp'; c['webflow'] += 1
    if novo: v['imgo'] = o; v['img'] = novo
    else:
        c['fica'] += 1
        if 'imgo' in v: v['img'] = v.pop('imgo')
compacto = ',"det"' in txt[:20] or '\n' not in txt[:2000]
open(arq, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) if compacto else json.dumps(d, ensure_ascii=False))
print(c)
