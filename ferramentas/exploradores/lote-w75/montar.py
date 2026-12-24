"""Lote W75 de Grandes exploradores, sem tocar em arquivo existente: usa o lote.py com pastas próprias. Não usa rede.
Na raiz do repositório:
  python3 -B ferramentas/exploradores/lote-w75/montar.py --rascunho      confere tudo, menos a segunda leitura, e grava
  python3 -B ferramentas/exploradores/lote-w75/montar.py                 o mesmo, mas exige a segunda leitura no ANDAMENTO.md
  python3 -B ferramentas/exploradores/lote-w75/montar.py ids ferramentas/exploradores/lote-w75/ids.json
       põe os ids reais: fila dos perfis, fila de leitura dos destinos, base e páginas de categoria (v1/exploradores/cat-2, pasta nova)
  python3 -B ferramentas/exploradores/lote-w75/montar.py lugares         depois do "teste" da fila de leitura: soma os exploradores a cada destino
Sem "ids", grava: mapas/*.svg (e cópia em v1/exploradores/mapas), fotos-lote-w75.txt, criar-lote-w75.json e a fila com marcadores. Rodar "ids" em seguida.
Passo a passo: APLICAR.md."""
import copy, glob, gzip, html, json, os, re, shutil, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(B))
import lote, gerar, mapa
lote.C2 = B
FILA = os.path.join(lote.FILA, 'exploradores-w75-1.json')
cfg = lote.le(os.path.join(B, 'lote.json')); Ps = lote.carrega(cfg)

def segunda_leitura():
    t = open(os.path.join(B, 'ANDAMENTO.md'), encoding='utf-8').read().split('## Dúvidas')[0]
    return [l.split('|')[2].strip() for l in t.splitlines() if l.startswith('|') and 'PENDENTE' in l]

def extra():
    "conferências que o lote.py não faz: travessão longo, tamanho de título e descrição, etiqueta solta"
    er = []
    for n, P in Ps.items():
        for cam, o in lote.textos(P):
            for l in lote.LG:
                for x in ([o[l]] if isinstance(o[l], str) else o[l]):
                    if isinstance(x, str) and re.search('—|  |<', x): er.append(f'{n} {cam} {l}: travessão, espaço duplo ou etiqueta: {x[:60]}')
        for l in lote.LG:
            if len(P['seo_t'][l]) > 65: er.append(f"{n} seo_t {l}: {len(P['seo_t'][l])} letras")
            if len(P['seo_d'][l]) > 160: er.append(f"{n} seo_d {l}: {len(P['seo_d'][l])} letras")
    return er

def campos(n, P, l):
    "foto menor que a coluna do corpo não é ampliada: largura máxima igual à do arquivo (o sem-ampliar do modelo ainda deixa crescer 1,5 vez)"
    from PIL import Image
    fd = lote.campos(cfg, n, P, l)
    for j, k in enumerate(lote.chaves(cfg, n, P)):
        w = Image.open(f'{lote.R}/v1/leves-h/{k}-1600.webp').width; a = f"<img src='{lote.W}leves-h/{k}-1600.webp' "
        assert fd['corpo'].count(a) == 1, (n, k)
        if w < 1100: fd['corpo'] = fd['corpo'].replace(a, a + f"style='max-width:{w}px{';margin:0 auto' if j else ''}' ")
    return fd

def fila(ids=None):
    itens = [{'id': ids[P['slug']]['id'] if ids else 'ID:' + P['slug'], 'cmsLocaleId': gerar.LOC[l], 'fieldData': campos(n, P, l)} for n, P in Ps.items() for l in lote.LG]
    lote.grava(FILA, {'colecao': lote.COL, 'itens': itens})

LER = os.path.join(lote.FILA, 'exploradores-w75-1-lugares-ler.json'); SOMA = LER.replace('-ler.json', '.json'); CAMPO_D = 'exploradores-que-passaram-por-aqui'
def lugares_ler():
    ds = sorted({i for d in cfg['lugares'].values() for i in d.values()})
    lote.grava(LER, {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in ds for c in gerar.LOC.values()]})

def lugares(ids):
    "soma os perfis novos à lista que cada destino tem HOJE (backup do modo teste); nunca troca a lista"
    b = sorted(glob.glob(f'{lote.R}/backup-webflow/cms-gravar/exploradores-w75-1-lugares-ler-*.json.gz'), key=os.path.getmtime)
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com exploradores-w75-1-lugares-ler.json e dar git pull')
    lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}; it = []
    for i in sorted({i for d in cfg['lugares'].values() for i in d.values()}):
        novos = [ids[Ps[n]['slug']]['id'] for n, d in cfg['lugares'].items() if i in d.values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO_D: list(dict.fromkeys((x['fieldData'].get(CAMPO_D) or []) + novos))}})
    lote.grava(SOMA, {'colecao': lote.DEST, 'itens': it})

BASE0 = os.path.join(lote.A, 'categorias/base-2026-12-25-lote2.json'); BASE1 = os.path.join(lote.A, f"categorias/base-{cfg['data']}-w75.json")
def categorias(ids):
    "pasta nova v1/exploradores/cat-2 (a cat, já publicada, não muda), com o mesmo gerar_cat.py"
    X = lote.le(BASE0)
    for n, P in Ps.items():
        X[ids[P['slug']]['id']] = {'s': P['slug'], 'f': lote.W + f'leves-h/{lote.chaves(cfg, n, P)[0]}-800.webp', 'c': [c.strip() for c in P['categorias'].split(',')],
            'L': {l: {'n': lote.nome(cfg, n, P, l), 'k': P['kicker'][l], 'r': P['resumo'][l], 'a': P['foto']['alt'][l], 'o': P['ordem'][l], 'cr': P['foto']['cap'][l]} for l in lote.LG}}
    lote.grava(BASE1, X); os.makedirs(lote.R + '/v1/exploradores/cat-2', exist_ok=True)
    src = open(lote.A + '/categorias/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
    os.chdir(lote.R); sys.argv = ['gerar_cat.py', BASE1]; exec(src.replace("out='v1/exploradores/cat'", "out='v1/exploradores/cat-2'"), {'__name__': 'gerar_cat'})

if __name__ == '__main__':
    pend = segunda_leitura(); rasc = '--rascunho' in sys.argv
    er = [x for x in lote.confere(cfg, Ps) if not (rasc and 'sem registro de quem conferiu' in x)] + extra()
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    if pend and not rasc: raise SystemExit('falta a segunda leitura de: ' + ', '.join(pend))
    if 'ids' in sys.argv:
        ids = lote.le(sys.argv[sys.argv.index('ids') + 1]); v = [(ids.get(P['slug']) or {}).get('id', '') for P in Ps.values()]
        if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
        fila(ids); lugares_ler(); categorias(ids); raise SystemExit
    if 'lugares' in sys.argv: lugares(lote.le(B + '/ids.json')); raise SystemExit
    os.makedirs(B + '/mapas', exist_ok=True)
    for P in Ps.values():
        for l in lote.LG:
            sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = [[*p[:2], html.escape(p[2]), *p[3:]] for p in sp['pts'][l]]; sp['titulo'] = html.escape(P['mapa']['alt'][l], quote=True)
            open(f"{B}/mapas/{P['slug']}-mapa-{l}.svg", 'w', encoding='utf-8').write(mapa.svg(sp))
            shutil.copyfile(f"{B}/mapas/{P['slug']}-mapa-{l}.svg", f"{lote.R}/v1/exploradores/mapas/{P['slug']}-mapa-{l}.svg")
    L = [f"# Fotos do lote W75 de Grandes exploradores ({cfg['data']}). Mesmo formato de ferramentas/fotos-leves/commons-capas-2.txt:", '# 1 nome de arquivo do Commons por linha; # é ignorado. Saída: v1/leves-h/<chave>-1600.webp e -800.webp.', '# Ordem do comentário: perfil, posição | chave | crédito com autor e licença | página no Commons | nota. As 16 fotos foram baixadas e vistas em 24/12/2026.']
    import urllib.parse
    for n, P in Ps.items():
        for pos, k, c in zip(('main', 'sec'), lote.chaves(cfg, n, P), P['creditos']):
            u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.')
            L += ['', f"# {P['slug']}, {'principal' if pos == 'main' else 'segunda'} | {k} | {c['txt']['pt']} | {u} | {cfg['notas_fotos'].get(n + '.' + pos, 'sem nota')}", c['arquivo']]
    open(B + '/fotos-lote-w75.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    lote.grava(B + '/criar-lote-w75.json', [{'name': lote.nome(cfg, n, P, 'pt'), 'slug': P['slug']} for n, P in Ps.items()])
    fila(); print(len(Ps), 'perfis,', len(Ps) * 4, 'textos e mapas. Segunda leitura pendente:', len(pend))
