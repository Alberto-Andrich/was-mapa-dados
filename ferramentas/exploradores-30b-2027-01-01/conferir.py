"""Confere saida/ antes de instalar: filas, categorias, scripts, mini-mapa, eventos e fichas. Não grava nada. Sai com erro se faltar foto ou houver marcador ID:.
Na raiz: python3 -B ferramentas/exploradores-30b-2027-01-01/conferir.py [letras]"""
import glob, json, os, re, subprocess, sys
import comum, recortes30 as recortes
from comum import J, LG, R, S, ajustes
NS = comum.nomes(); Ps = comum.carrega(NS); B = {x['p'] for x in J(R + '/v1/busca/indice.json')['itens']} | {'/explorers/' + n for n in Ps} | comum.NO_AR
erro = []; falta = set(); marc = 0; maior = 0; tot = 0
tem = lambda u: os.path.exists(comum.acha(u.split('.workers.dev/')[1]))
fs = glob.glob(f"{S}/ferramentas/cms/fila/exploradores-30b-{''.join(comum.quais()).lower()}-[0-9].json")
if not fs: raise SystemExit('falta a fila destas letras: rodar montar.py filas ou ids')
F = {'itens': []}
for f in sorted(fs): x = J(f); assert x['colecao'] == '6b0837c0a87db1ef502abe95'; F['itens'] += x['itens']
assert len(F['itens']) == 4 * len(NS), 'a fila não tem 4 línguas de cada perfil: rodar montar.py ids de novo'
for i, it in enumerate(F['itens']):
    tot += 1; f = it['fieldData']; c = f['corpo']; y = LG[i % 4]; s = f['slug']; P = Ps[s]; e = lambda t: erro.append(f'{s} {y}: {t}'); marc += it['id'].startswith('ID:'); maior = max(maior, len(c.encode()))
    for k, v in f.items():
        if isinstance(v, str):
            if not v.strip(): e('campo vazio ' + k)
            m = re.search(r'.{0,30}(—|undefined|>None<|@@|\[\[|\]\]|(?<!\w)a conferir\.|to be checked|por comprobar\b|à vérifier).{0,30}', v)
            if m: e(f'{k}: {m[0]}')
    ld = json.loads(re.search(r"ld\+json'>(.*?)</script>", c)[1]); p = ld['about']; links = set(re.findall(r"href='(/[^'#]*)'", c))
    ruim = [u for u in links if re.sub('^/(en|es|fr)(?=/)', '', u) not in B]
    if ruim: e(f'link sem página {ruim}')
    if y != 'pt' and not all(u.startswith(f'/{y}/') for u in links): e('link sem a língua')
    for k, v, n_ in (('birthDate', P['nasc'], 1), ('deathDate', P['morte'], 2)):
        if p.get(k, '') != v: e(f'{k} {p.get(k)} diferente do perfil')
        if P['fatos'][n_][y].replace('&', '&amp;') not in c: e(f'a ficha não mostra o texto da data: {P["fatos"][n_][y]}')
    im = re.findall(r"<img src='([^']+)'", c)
    if len(im) != 1 + len(P['creditos']): e(f'{len(im)} imagens')
    falta |= {u.split('/')[-1] for u in im + [f['foto-de-compartilhamento-worker'], ld['image']] if not tem(u)}
    if any(not a.strip() for a in re.findall(r"<img [^>]*?alt='([^']*)'", c)): e('imagem sem texto alternativo')
    if len(f['titulo-seo']) > 60 or not 120 <= len(f['descricao-seo']) <= 160: e('título ou descrição fora do tamanho')
    if ld['url'] != f"https://www.worldadventuresociety.org{'' if y == 'pt' else '/' + y}/explorers/{s}": e('endereço no JSON-LD')
    if c.count('<div') != c.count('</div>') or c.count('<p') - c.count('<path') != c.count('</p>'): e('etiqueta aberta')
    if y == 'pt': print(s, '|', len(links), 'links | nasc', p.get('birthDate'), '| morte', p.get('deathDate'), '| guias', len(f.get('lugares-por-onde-passou', [])), '|', f['categorias'], '|', f['paises'], '|', f['publicado-em'])
if not os.path.exists(comum.B + '/mapas-30.json'): raise SystemExit('falta mapas-30.json: rodar mapas_json.py')
import mapas_json; C = J(comum.B + '/mapas-30.json')
if {n: C.get(n) for n in NS} != json.loads(json.dumps(mapas_json.gera(NS))): erro.append('mapas-30.json não é o que mapas.py gera agora: rodar mapas_json.py de novo')
mm = glob.glob(S + '/v1/mini/mini-mapa-v*.js')  # saída do somar.py
if mm:
    for n in NS:
        k = [J(f) for f in glob.glob(f'{S}/v1/mini/dados-1/{n}-????????.json')]
        if C.get(n) not in k: erro.append(n + ': o mapa de saida/v1/mini/dados-1 não bate com mapas-30.json; apagar saida/v1/mini e rodar o somar.py de novo')
for n in NS:
    c = C.get(n)
    if not c: erro.append(n + ' fora de mapas-30.json: rodar mapas_json.py'); continue
    for q in c['pts']:
        if not c.get('pol') and not any(b[0] <= q[0] + g <= b[1] and b[2] <= q[1] <= b[3] for g in (-360, 0, 360) for b in ([c['bb']] if 'bb' in c else []) + [v['bb'] for v in c.get('vs', []) if 'bb' in v]): erro.append(f"{n}: {q[2]['pt']} fora de todas as vistas")
        x = comum.faltam_no_perfil(Ps[n], q[4]['pt'] + ' ' + q[5]['pt'])
        if x: print(f"AVISO {n}, ponto {q[2]['pt']}: número que não está no perfil {x}")
vistos = set(); cats = glob.glob(S + '/v1/exploradores/cat-*'); assert len(cats) == 1, 'rodar categorias.py'
for a in sorted(os.listdir(cats[0])):
    for i in J(f'{cats[0]}/{a}')['itens']:
        if i['s'] not in Ps: continue
        vistos.add(i['s'])
        if not tem(i['f']): falta.add(i['f'].split('/')[-1])
        for l in LG:
            for k in ('n', 'k', 'r', 'a', 'o', 'cr'):
                v = i['L'][l].get(k, '')
                if not v or re.search('—|undefined|\\[\\[', v): erro.append(f"{a} {i['s']} {l} {k}: {v[:60]!r}")
        if i['L']['pt']['r'] != Ps[i['s']]['resumo']['pt']: erro.append(f"{i['s']}: o resumo mudou no texto; rodar categorias.py de novo")
if set(NS) - vistos: erro.append(f'fora das categorias: {sorted(set(NS) - vistos)}')
for f in glob.glob(S + '/v1/**/*.js', recursive=True): r = subprocess.run(['node', '--check', f], capture_output=True, text=True); r.returncode and erro.append(f + r.stderr)
ev = J(comum.B + '/eventos.json')
for x in ev['eventos']:
    if x['n'] not in Ps: continue
    for l in x['l']: l['u'] in B or erro.append(f"{x['id']}: {l['u']}")
AN = next(i for i in J(f'{cats[0]}/aviacao.json')['itens'] if i['s'] == 'anesia-pinheiro-machado')['f']
if not tem(AN): falta.add(AN.split('/')[-1])
v = recortes.nao_vistos(NS, Ps); sem = [n for n in NS if not comum.liberado(n)]
print(tot, 'itens |', f'{marc} com marcador ID:' if marc else 'com id', '| maior corpo', maior, 'bytes |', os.path.basename(mm[0]) if mm else 'SEM mini-mapa em saida/: rodar o somar.py', '|', os.path.basename(cats[0]), '|', len(ev['eventos']), 'fatos')
print('sem OK PARA PUBLICAR:', sem or 'nenhum'); print('recortes por olhar:', v or 'nenhum')
print('\n'.join('FALTA A FOTO ' + x for x in sorted(falta)) or 'todas as fotos existem'); print('\n'.join('ERRO ' + x for x in erro) or 'sem erro')
sys.exit(bool(erro or falta or marc or v or sem))
