"""Lote W75b de Grandes exploradores, sem tocar em arquivo existente: usa o lote.py com pastas próprias. Não usa rede.
Na raiz do repositório:
  python3 -B ferramentas/exploradores/lote-w75b/montar.py --rascunho      confere tudo, menos a segunda leitura, e grava
  python3 -B ferramentas/exploradores/lote-w75b/montar.py                 o mesmo, mas exige a segunda leitura no ANDAMENTO.md
  python3 -B ferramentas/exploradores/lote-w75b/montar.py ids ferramentas/exploradores/lote-w75b/ids.json
       põe os ids reais: fila dos perfis, fila de leitura dos destinos, base e páginas de categoria (v1/exploradores/cat-3, pasta nova).
       Antes, criar lote-mariette/ids.json: a base nova junta W75 + Mariette + W75b
  python3 -B ferramentas/exploradores/lote-w75b/montar.py lugares         depois do "teste" da fila de leitura: soma os exploradores a cada destino
Sem "ids", grava: mapas/*.svg (e cópia em v1/exploradores/mapas), fotos-lote-w75b.txt, fotos-falta-baixar.txt, criar-lote-w75b.json e a fila com marcadores. Rodar "ids" em seguida.
Diferenças do lote W75: mapa do Ártico (mapa_norte.py), perfis de mais de uma pessoa (genero='p' e 'pessoas') e foto que ainda não foi baixada só dá aviso no rascunho."""
import copy, glob, gzip, html, json, os, re, shutil, sys, urllib.parse
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [B, os.path.dirname(B)]
import lote, gerar, mapa, mapa_norte
lote.C2 = B
gerar.LB['pt']['ele']['p'] = 'eles'; gerar.LB['en']['ele']['p'] = 'they'; gerar.LB['es']['ele']['p'] = 'ellos'; gerar.LB['fr']['ele']['p'] = 'ils'
FILA = os.path.join(lote.FILA, 'exploradores-w75b-1.json')
cfg = lote.le(os.path.join(B, 'lote.json')); Ps = lote.carrega(cfg)
PLURAL = {'pt': [('eles é um grande explorador', 'eles são grandes exploradores'), ('de os ', 'dos ')],
          'en': [('they is a great explorer', 'they are great explorers'), ('s’s greatest', 's’ greatest'), ('>the Wright brothers’', '>The Wright brothers’'), ('>the four Inughuit’', '>The four Inughuit’')],
          'es': [('ellos es un gran explorador', 'ellos son grandes exploradores')],
          'fr': [('ils est un grand explorateur', 'ils sont de grands explorateurs'), ('de les ', 'des ')]}

def segunda_leitura():
    t = open(os.path.join(B, 'ANDAMENTO.md'), encoding='utf-8').read().split('## Dúvidas')[0]
    return [l.split('|')[2].strip() for l in t.splitlines() if l.startswith('|') and 'PENDENTE' in l]

def existe(k, w=1600): return os.path.exists(f'{lote.R}/v1/leves-h/{k}-{w}.webp')

def extra():
    "conferências que o lote.py não faz: travessão longo, espaço duplo, etiqueta solta, apóstrofo reto, tamanho de título e descrição"
    er = []
    for n, P in Ps.items():
        for cam, o in lote.textos(P):
            for l in lote.LG:
                for x in ([o[l]] if isinstance(o[l], str) else o[l]):
                    if isinstance(x, str) and re.search("—|  |<|'", x): er.append(f'{n} {cam} {l}: travessão, espaço duplo, etiqueta ou apóstrofo reto: {x[:60]}')
                if cam.endswith('.ps'):  # os mesmos links nas 4 línguas
                    a, b = (sorted(re.findall(r'\|([^\]]+)\]\]', ' '.join(o[y]))) for y in ('pt', l))
                    if a != b: er.append(f'{n} {cam} {l}: links diferentes do português')
        for l in lote.LG:
            if len(P['seo_t'][l]) > 65: er.append(f"{n} seo_t {l}: {len(P['seo_t'][l])} letras")
            if len(P['seo_d'][l]) > 160: er.append(f"{n} seo_d {l}: {len(P['seo_d'][l])} letras")
    return er

def falta_foto():
    return [f'{n}.{pos} {k}' for n, P in Ps.items() for pos, k in zip(('main', 'sec'), lote.chaves(cfg, n, P)) if not existe(k) or (pos == 'main' and not existe(k, 800))]

def campos(n, P, l):
    "foto menor que a coluna do corpo não é ampliada; perfil de mais de uma pessoa ganha plural e a lista de pessoas nos dados para o Google"
    from PIL import Image
    fd = lote.campos(cfg, n, P, l); c = fd['corpo']
    for pos, k in zip(('main', 'sec'), lote.chaves(cfg, n, P)):
        w = Image.open(f'{lote.R}/v1/leves-h/{k}-1600.webp').width if existe(k) else cfg['largura_original'].get(f'{n}.{pos}', 1600)
        a = f"<img src='{lote.W}leves-h/{k}-1600.webp' "; assert c.count(a) == 1, (n, k)
        if w < 1100: c = c.replace(a, a + f"style='max-width:{w}px' ")
    if P.get('genero') == 'p':
        for a, b in PLURAL[l]: c = c.replace(a, b)
        assert not re.search(r'eles é|they is|ellos es un|ils est un', c), (n, l)
    if P.get('pessoas'):
        m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c); ld = json.loads(m.group(1))
        ld['about'] = [{'@type': 'Person', **p, 'nationality': gerar.t(P['nacionalidade'], l)} for p in P['pessoas']]
        c = c.replace(m.group(1), json.dumps(ld, ensure_ascii=False))
    nm = cfg['nome_cms'].get(n, {}).get(l)
    if nm and not P.get('pessoas'): c = c.replace(f'"@type": "Person", "name": "{P["nome"]}"', f'"@type": "Person", "name": "{nm}"')
    fd['corpo'] = c; fd['publicado-em'] = P['publicado_em']  # hora do perfil: depois do lote Mariette (12:16), sem empate
    return fd

def fila(ids=None):
    itens = [{'id': ids[P['slug']]['id'] if ids else 'ID:' + P['slug'], 'cmsLocaleId': gerar.LOC[l], 'fieldData': campos(n, P, l)} for n, P in Ps.items() for l in lote.LG]
    lote.grava(FILA, {'colecao': lote.COL, 'itens': itens})

LER = os.path.join(lote.FILA, 'exploradores-w75b-1-lugares-ler.json'); SOMA = LER.replace('-ler.json', '.json'); CAMPO_D = 'exploradores-que-passaram-por-aqui'
def lugares_ler():
    ds = sorted({i for d in cfg['lugares'].values() for i in d.values()})
    lote.grava(LER, {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in ds for c in gerar.LOC.values()]})

def lugares(ids):
    "soma os perfis novos à lista que cada destino tem HOJE (backup do modo teste); nunca troca a lista"
    b = sorted(glob.glob(f'{lote.R}/backup-webflow/cms-gravar/exploradores-w75b-1-lugares-ler-*.json.gz'), key=os.path.getmtime)
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com exploradores-w75b-1-lugares-ler.json e dar git pull')
    lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}; it = []
    for i in sorted({i for d in cfg['lugares'].values() for i in d.values()}):
        novos = [ids[Ps[n]['slug']]['id'] for n, d in cfg['lugares'].items() if i in d.values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO_D: list(dict.fromkeys((x['fieldData'].get(CAMPO_D) or []) + novos))}})
    lote.grava(SOMA, {'colecao': lote.DEST, 'itens': it})

BASE0 = os.path.join(lote.A, 'categorias/base-2026-12-24-w75.json'); BASE1 = os.path.join(lote.A, f"categorias/base-{cfg['data']}-w75b.json")
MAR = os.path.join(lote.A, 'lote-mariette')
def itens_cat(c, Q, ids):
    return {ids[P['slug']]['id']: {'s': P['slug'], 'f': lote.W + f'leves-h/{lote.chaves(c, n, P)[0]}-800.webp', 'c': [x.strip() for x in P['categorias'].split(',')],
            'L': {l: {'n': lote.nome(c, n, P, l), 'k': P['kicker'][l], 'r': P['resumo'][l], 'a': P['foto']['alt'][l], 'o': P['ordem'][l], 'cr': P['foto']['cap'][l]} for l in lote.LG}} for n, P in Q.items()}

def mariette():
    "o lote Mariette entra antes e não mexe nas categorias: este passo põe o perfil dele na mesma base. Precisa de lote-mariette/ids.json"
    f = os.path.join(MAR, 'ids.json')
    if not os.path.exists(f): raise SystemExit('falta ferramentas/exploradores/lote-mariette/ids.json ({"auguste-mariette": {"id": "..."}}): o lote Mariette vem antes. Nada foi gravado')
    c = lote.le(os.path.join(MAR, 'lote.json')); lote.C2 = MAR; Q = lote.carrega(c); lote.C2 = B; ids = lote.le(f)
    if not all(re.fullmatch('[0-9a-f]{24}', (ids.get(P['slug']) or {}).get('id', '')) for P in Q.values()): raise SystemExit('lote-mariette/ids.json incompleto ou inválido. Nada foi gravado')
    return itens_cat(c, Q, ids)

def categorias(ids, mar):
    "BASE0 (lote W75) + Mariette + este lote = BASE1; pasta nova v1/exploradores/cat-3 (cat e cat-2 não mudam), com o mesmo gerar_cat.py"
    X = lote.le(BASE0); novos = {**mar, **itens_cat(cfg, Ps, ids)}; rep = {v['s'] for v in X.values()} & {v['s'] for v in novos.values()}
    if rep or set(X) & set(novos) or len(novos) != len(mar) + len(Ps): raise SystemExit('id ou endereço repetido na base: ' + str(rep))
    X.update(novos)
    lote.grava(BASE1, X); os.makedirs(lote.R + '/v1/exploradores/cat-3', exist_ok=True)
    src = open(lote.A + '/categorias/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
    os.chdir(lote.R); sys.argv = ['gerar_cat.py', BASE1]; exec(src.replace("out='v1/exploradores/cat'", "out='v1/exploradores/cat-3'"), {'__name__': 'gerar_cat'})

if __name__ == '__main__':
    pend = segunda_leitura(); rasc = '--rascunho' in sys.argv; ff = falta_foto()
    er = [x for x in lote.confere(cfg, Ps) if not (rasc and 'sem registro de quem conferiu' in x)] + extra()
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    for x in ff: print('FOTO QUE FALTA BAIXAR', x)
    if pend and not rasc: raise SystemExit('falta a segunda leitura de: ' + ', '.join(pend))
    if ff and not rasc: raise SystemExit('faltam fotos em v1/leves-h: baixar antes (fotos-falta-baixar.txt)')
    if 'ids' in sys.argv:
        ids = lote.le(sys.argv[sys.argv.index('ids') + 1]); v = [(ids.get(P['slug']) or {}).get('id', '') for P in Ps.values()]
        if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
        mar = mariette(); fila(ids); lugares_ler(); categorias(ids, mar); raise SystemExit
    if 'lugares' in sys.argv: lugares(lote.le(B + '/ids.json')); raise SystemExit
    os.makedirs(B + '/mapas', exist_ok=True)
    for P in Ps.values():
        for l in lote.LG:
            sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = [[*p[:2], html.escape(p[2]), *p[3:]] for p in sp['pts'][l]]; sp['titulo'] = html.escape(P['mapa']['alt'][l], quote=True)
            open(f"{B}/mapas/{P['slug']}-mapa-{l}.svg", 'w', encoding='utf-8').write((mapa_norte if sp['proj'] == 'norte' else mapa).svg(sp))
            shutil.copyfile(f"{B}/mapas/{P['slug']}-mapa-{l}.svg", f"{lote.R}/v1/exploradores/mapas/{P['slug']}-mapa-{l}.svg")
    L = [f"# Fotos do lote W75b de Grandes exploradores ({cfg['data']}). Mesmo formato de ferramentas/fotos-leves/commons-capas-2.txt:", '# 1 nome de arquivo do Commons por linha; # é ignorado. Saída: v1/leves-h/<chave>-1600.webp e -800.webp.', '# Ordem do comentário: perfil, posição | chave | crédito com autor e licença | página no Commons | nota.']; falta = []
    for n, P in Ps.items():
        for pos, k, c in zip(('main', 'sec'), lote.chaves(cfg, n, P), P['creditos']):
            u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.')
            L += ['', f"# {P['slug']}, {'principal' if pos == 'main' else 'segunda'} | {k} | {c['txt']['pt']} | {u} | {cfg['notas_fotos'].get(n + '.' + pos, 'sem nota')}", c['arquivo']]
            if not existe(k): falta.append(c['arquivo'])
    open(B + '/fotos-lote-w75b.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    open(B + '/fotos-falta-baixar.txt', 'w', encoding='utf-8').write('\n'.join(falta) + '\n')
    lote.grava(B + '/criar-lote-w75b.json', [{'name': lote.nome(cfg, n, P, 'pt'), 'slug': P['slug']} for n, P in Ps.items()])
    fila(); print(len(Ps), 'perfis,', len(Ps) * 4, 'textos e mapas. Segunda leitura pendente:', len(pend), '| fotos por baixar:', len(falta))
