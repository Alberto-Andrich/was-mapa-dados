"""Lê o corpo vivo dos 4 perfis e gera a fila do CMS. Não grava nada fora desta pasta.
Uso: python3 aplicar.py [resposta-do-cms.txt] [fila.json]   Para sem gerar nada se um trecho não aparecer o número certo de vezes."""
import json, os, re, sys
sys.dont_write_bytecode = True
from trocas import T, LG, LOC, IDS
AQUI = os.path.dirname(os.path.abspath(__file__))
ENT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/quatro-perfis-cms.txt'
SAI = sys.argv[2] if len(sys.argv) > 2 else AQUI + '/quatro-perfis-2027-01-01.json'
t = open(ENT, encoding='utf-8').read()
d = json.JSONDecoder().raw_decode(t[t.index('{"label"') if '{"label"' in t else t.index('{'):])[0]
vivos = {(i['id'], i['cmsLocaleId']): i['fieldData'] for i in d['result']['items']}
erros, novo, lista = [], {}, []
for slug, campo, l, a, b, n in T:
    k = (IDS[slug], LOC[l]); f = vivos.get(k)
    if not f or f.get('slug') != slug: erros.append(f'{slug} {l}: item não está na resposta'); continue
    v = novo.setdefault(k, {}).get(campo, f.get(campo) or ''); c = v.count(a)
    if c != n: erros.append(f'{slug} {l} {campo}: {c} vez(es), esperado {n}: {a[:90]}'); continue
    novo[k][campo] = v.replace(a, b); lista.append((slug, campo, l, a, b, n))
for k, fs in novo.items():
    for campo, v in fs.items():
        for tag in ('figure', 'p', 'div', 'a', 'figcaption'):
            dif = lambda x: len(re.findall(f'<{tag}[ >]', x)) - x.count(f'</{tag}>')
            if dif(v) != dif(vivos[k][campo]): erros.append(f'{k} {campo}: <{tag}> ficou aberto')
        if campo == 'corpo':
            for j in re.findall(r"<script type='application/ld\+json'>(.*?)</script>", v, re.S): json.loads(j)
if erros: print('PAREI, nada gerado:'); print('\n'.join(erros)); sys.exit(1)
fila = {'colecao': '6b0837c0a87db1ef502abe95', 'itens': [{'id': k[0], 'cmsLocaleId': k[1], 'fieldData': fs} for k, fs in novo.items()]}
json.dump(fila, open(SAI, 'w', encoding='utf-8'), ensure_ascii=False)
with open(AQUI + '/TROCAS.md', 'w', encoding='utf-8') as o:
    o.write('# Trocas por campo e língua\n')
    for s, c, l, a, b, n in lista: o.write(f'\n## {s} · {c} · {l} · {n} vez\n\nSai:\n```\n{a}\n```\nEntra:\n```\n{b}\n```\n')
print(len(fila['itens']), 'itens,', len(lista), 'trocas ->', SAI)
