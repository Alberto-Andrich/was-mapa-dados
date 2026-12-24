"""Lote de Grandes exploradores a partir dos perfis da Conta 2 (24/12/2026). NÃO altera os arquivos da Conta 2, não usa rede.
Uso, na raiz do repositório (sempre com python3 -B):
  lote.py <N>              confere e grava: mapas SVG, lista de fotos, itens a criar, fila (com marcadores) e corpo de cada língua
  lote.py <N> fotos        diz quais fotos já estão em v1/leves-h e a medida de cada uma
  lote.py <N> ids <ids.json>   põe os ids reais: filas dos perfis, livros e leitura dos destinos; base das categorias
  lote.py <N> lugares      depois do "teste" dos destinos: monta a fila que soma os exploradores a cada destino
  lote.py <N> datas        põe o link do perfil no Neste dia e na Linha do tempo e os outros nomes no ligador (muda 3 JSON de v1/)
Configuração: lotes/lote<N>.json. Passo a passo: APLICAR-LOTES.md."""
import copy, glob, gzip, html, importlib.util, json, os, re, sys, urllib.parse
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..'))
sys.path[:0] = [A, os.path.join(R, 'ferramentas/fotos-leves')]
import gerar, mapa
C2 = os.path.join(R, 'ferramentas/destinos/conta2/exploradores'); FILA = os.path.join(R, 'ferramentas/cms/fila')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; LG = ('pt', 'en', 'es', 'fr'); COL = '6b0837c0a87db1ef502abe95'
DEST, LIV = '6b0837c81c01a8c7356ac72e', '64deae254b5dc28b318043cb'
CAMPO_FOTO = 'foto-de-compartilhamento-worker'
CDN = 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/'
# Ícones que JÁ estão no CMS (nenhum arquivo novo). Categoria sem ícone próprio no CMS usa o de expedição.
IC = {'Polos': ('6b0c6be3a39f7805db18bf2a', '6b0c68cd15bd64a9b38aa962_perereca-polo.svg'), 'Montanhas': ('6b0c6a073e4266c4b6151801', '6b0c68bf3e4266c4b6149e11_perereca-cume.svg'),
      'Aviação': ('6b0c6a4b67f0b8c243a7eeea', '6b0c68bcf373dab5bba6c60d_perereca-aviao.svg'), 'Oceanos e navegação': ('6b1edd8d60a1d8f8ab319069', '6b0c68bc1f0feb4f7f24e900_perereca-bussola.svg'),
      'Desertos e grandes travessias': ('6b0c6be4a39f7805db18bf67', '6b0c68ce5e8ff86f0c37e348_perereca-travessia.svg'), 'Espaço e estratosfera': ('6b1edd8e60a1d8f8ab31908b', '6b0c68c773543227ac4408ca_perereca-globo.svg'),
      'Cavernas e mundo subterrâneo': ('6b0c6b727cea50ef88efe0de', '6b0c68bf08995e04711b1d72_perereca-caverna.svg'), '': ('6b0c6b727cea50ef88efe0e1', '6b0c68c004b46d653163a7a0_perereca-expedicao.svg')}
LUGARES = {'York', 'Bombay', 'Columbia', 'Hudson', 'Ross', 'Cook'}  # nomes de uma palavra que também são lugares; somar quando aparecer outro
CATS = {l.rsplit(' ', 1)[1].strip(): l.rsplit(' ', 1)[0] for l in open(os.path.join(A, 'CATEGORIAS.md'), encoding='utf-8') if re.search(r' [0-9a-f]{32}\s*$', l)}
FEM = [('é um grande explorador', 'é uma grande exploradora'), ('is a great explorer', 'is a great explorer'), ('es un gran explorador', 'es una gran exploradora'), ('est un grand explorateur', 'est une grande exploratrice')]

def le(p): return json.load(open(p, encoding='utf-8'))
def grava(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado', os.path.relpath(p, R))

def carrega(cfg):
    out = {}
    for n in cfg['perfis']:
        s = importlib.util.spec_from_file_location('c2_' + n, os.path.join(C2, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        P = copy.deepcopy(m.P)
        P['paises'] = ' '.join(re.findall(r'[a-z]{2}', P['paises']))  # o site separa por espaço; vírgula quebra "Explore por país"
        for termo, url in cfg.get('ligar', {}).get(n, []):  # link entre perfis do lote, na 1ª menção fora de outro link
            for l in LG:
                feito = False
                for sec in P['secoes']:
                    for i, x in enumerate(sec['ps'][l]):
                        partes = re.split(r'(\[\[.*?\]\])', x)
                        for j in range(0, len(partes), 2):
                            t = re.sub(r'(?<!\w)' + re.escape(termo) + r'(?!\w)', lambda _: f'[[{termo}|{url}]]', partes[j], count=1)
                            if t != partes[j]: partes[j] = t; feito = True; break
                        if feito: sec['ps'][l][i] = ''.join(partes); break
                    if feito: break
                if not feito: print('AVISO', n, l, 'não achei', termo)
        out[n] = P
    return out

def textos(o, p=''):
    if isinstance(o, dict):
        if set(o) == set(LG): yield p, o
        else:
            for k, v in o.items(): yield from textos(v, p + '.' + str(k))
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o): yield from textos(v, p + '.' + str(i))

def confere(cfg, Ps):
    erros = []; and_ = open(os.path.join(C2, 'ANDAMENTO.md'), encoding='utf-8').read().split('## Dúvidas')[0]
    linhas = {c[2].strip(): c for c in (l.split('|') for l in and_.splitlines() if l.startswith('|')) if len(c) > 7}
    busca = {x['p'] for x in le(os.path.join(R, 'v1/busca/indice.json'))['itens']}
    lote = {'/explorers/' + P['slug'] for P in Ps.values()}
    for n, P in Ps.items():
        e = lambda t: erros.append(f'{n}: {t}')
        ln = linhas.get(P['slug'])
        if not ln: e('não está em "Prontos e conferidos"')
        elif not re.search(r'assistente|Conta|confer', ln[5], re.I): e('sem registro de quem conferiu')
        elif len(ln[3].split(';')) < 3: e('menos de 3 fontes no ANDAMENTO')
        if '/explorers/' + P['slug'] in busca: e('o endereço já existe no site')
        if len(P['nome']) > 3 and ' ' not in P['nome'] and P['nome'] in LUGARES and n not in cfg.get('nome_cms', {}): e('nome igual ao de um lugar: o ligador criaria links errados; pôr nome_cms')
        if P['cat_id'] not in CATS or CATS[P['cat_id']] != P['categorias'].split(',')[0].strip(): e('categoria principal e lista de categorias não combinam')
        for c in P['categorias'].split(','):
            if c.strip() not in CATS.values(): e('categoria desconhecida: ' + c)
        if P['pais_principal'] not in P['paises'].split(): e('país principal fora da lista')
        if len(P['creditos']) != 2: e('esperava 2 fotos com crédito')
        for cam, o in textos(P):
            for l in LG:
                xs = [o[l]] if isinstance(o[l], str) else o[l]
                if not isinstance(xs, list) or len(xs) != len([o['pt']] if isinstance(o['pt'], str) else o['pt']): e(f'{cam} {l}: tamanho diferente do português'); continue
                for x in xs:
                    if isinstance(x, str) and not x.strip(): e(f'{cam} {l}: vazio')
                    for u in re.findall(r'\[\[[^|\]]+\|([^\]]+)\]\]', x if isinstance(x, str) else ''):
                        if u not in busca and u not in lote: e(f'link sem página: {u}')
        for _, u in P['botoes']:
            if u not in busca and u not in lote and u != '/mundo-was/grandes-exploradores': e(f'botão sem página: {u}')
    return erros

def chaves(cfg, n, P):
    import commons
    k = [commons.chave(c['arquivo']) for c in P['creditos']]; t = cfg.get('chaves', {}).get(n, {})
    return t.get('main', k[0]), t.get('sec', k[1])

def nome(cfg, n, P, l): return cfg.get('nome_cms', {}).get(n, {}).get(l, P['nome'])

def campos(cfg, n, P, l):
    km, ks = chaves(cfg, n, P); im, is_ = W + f'leves-h/{km}-1600.webp', W + f'leves-h/{ks}-1600.webp'
    Q = copy.deepcopy(P); sem = not P['morte'] and gerar.t(P['fatos'][2], l).strip()
    if sem: Q['morte'] = '@@'  # morte sem data certa: a ficha mostra o texto; os dados para o Google ficam sem data
    fd = gerar.field_data(Q, l, im, is_, W + f"exploradores/mapas/{P['slug']}-mapa-{l}.svg", None); c = fd['corpo']
    if sem: assert '"deathDate": "@@", ' in c; c = c.replace('"deathDate": "@@", ', '')
    if P.get('genero') == 'f':
        for a, b in FEM: c = c.replace(a, b)
    nf = P['nome_curto']['fr']
    if l == 'fr' and nf[0] in 'AEIOUÉÈÊÎÔ': c = re.sub(r'\bde ' + re.escape(nf), 'd’' + nf, c)
    for cr in P['creditos']:  # endereço do Commons: "?", apóstrofo, vírgula e acento codificados
        u = cr['arquivo'].replace(' ', '_'); velho = f"/wiki/File%3A{gerar.a(u)}'"; assert velho in c, cr['arquivo']
        c = c.replace(velho, '/wiki/File:' + urllib.parse.quote(u, safe="()_-.") + "'")
    fd['name'] = nome(cfg, n, P, l); fd['corpo'] = c; fd['atualizado-em'] = cfg['data'] + 'T12:00:00.000Z'
    fd['publicado-em'] = f"{cfg['data']}T12:{cfg['perfis'].index(n):02d}:00"
    fd[CAMPO_FOTO] = im
    i = IC.get(CATS[P['cat_id']], IC['']); fd['icone-do-cabecalho'] = {'fileId': i[0], 'url': CDN + i[0] + '_' + i[1]}
    if cfg['lugares'].get(n): fd['lugares-por-onde-passou'] = list(cfg['lugares'][n].values())
    if cfg['livros'].get(n): fd['livros-para-ler'] = [cfg['livros_ids'][s]['id'] for s in cfg['livros'][n]]
    return fd

def filas(cfg, Ps, ids=None):
    it = [{'id': (ids[P['slug']]['id'] if ids else 'ID:' + P['slug']), 'cmsLocaleId': gerar.LOC[l], 'fieldData': campos(cfg, n, P, l)} for n, P in Ps.items() for l in LG]
    for k in range(0, len(it), 48): grava(f"{FILA}/exploradores-lote{cfg['lote']}{'' if not k else '-' + str(k // 48 + 1)}.json", {'colecao': COL, 'itens': it[k:k + 48]})

def principal(cfg, Ps):
    er = confere(cfg, Ps)
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado: tirar o perfil do lote ou esperar a correção da Conta 2')
    os.makedirs(R + '/v1/exploradores/mapas', exist_ok=True)
    for P in Ps.values():
        for l in LG:
            sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = [[*p[:2], html.escape(p[2]), *p[3:]] for p in sp['pts'][l]]; sp['titulo'] = html.escape(gerar.t(P['mapa']['alt'], l), quote=True)
            open(f"{R}/v1/exploradores/mapas/{P['slug']}-mapa-{l}.svg", 'w', encoding='utf-8').write(mapa.svg(sp))
    L = [f"# Fotos do lote {cfg['lote']} de Grandes exploradores ({cfg['data']}). Mesmo formato de ferramentas/fotos-leves/commons-capas-2.txt:", '# 1 nome de arquivo do Commons por linha; # é ignorado. Saída: v1/leves-h/<chave>-1600.webp e -800.webp.', '# Ordem do comentário: perfil, posição | chave | crédito com autor e licença | nota. Ninguém viu as fotos nesta sessão (o Commons não abre daqui).']
    for n, P in Ps.items():
        for pos, k, c, f in zip(('main', 'sec'), chaves(cfg, n, P), P['creditos'], ('foto', 'foto2')):
            L += ['', f"# {P['slug']}, {'principal' if pos == 'main' else 'segunda'} | {k} | {gerar.t(c['txt'], 'pt')} | {cfg.get('notas_fotos', {}).get(n + '.' + pos, 'sem nota')}", c['arquivo']]
    p = f"{A}/fotos-lote-{cfg['data']}.txt" if cfg['lote'] == 1 else f"{A}/fotos-lote{cfg['lote']}-{cfg['data']}.txt"
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('gravado', os.path.relpath(p, R))
    grava(f"{A}/lotes/criar-lote{cfg['lote']}.json", [{'name': nome(cfg, n, P, 'pt'), 'slug': P['slug']} for n, P in Ps.items()])
    filas(cfg, Ps)
    print(len(Ps), 'perfis,', len(Ps) * 4, 'textos,', len(Ps) * 4, 'mapas')

def fotos(cfg, Ps):
    from PIL import Image
    for n, P in Ps.items():
        for pos, k in zip(('principal', 'segunda'), chaves(cfg, n, P)):
            fs = [f'{R}/v1/leves-h/{k}-{w}.webp' for w in (1600, 800)]
            tem = [os.path.exists(f) for f in fs]
            print(P['slug'], pos, k, Image.open(fs[0]).size if tem[0] else 'FALTA BAIXAR', '' if tem[1] or pos == 'segunda' else '(falta a de 800, usada nos cards)')

def poe_ids(cfg, Ps, arq):
    ids = le(arq); falta = [P['slug'] for P in Ps.values() if not re.fullmatch(r'[0-9a-f]{24}', (ids.get(P['slug']) or {}).get('id', ''))]
    if falta: raise SystemExit('ids.json sem id válido para: ' + ', '.join(falta))
    v = [ids[P['slug']]['id'] for P in Ps.values()]
    if len(set(v)) != len(v): raise SystemExit('ids.json com id repetido')
    grava(f"{A}/lotes/ids-lote{cfg['lote']}.json", {P['slug']: {'id': ids[P['slug']]['id']} for P in Ps.values()})
    filas(cfg, Ps, ids); N = cfg['lote']
    por = {}
    for n, ls in cfg['livros'].items():
        for s in ls: por.setdefault(s, []).append(ids[Ps[n]['slug']]['id'])
    if por: grava(f'{FILA}/exploradores-lote{N}-livros.json', {'colecao': LIV, 'itens': [{'id': cfg['livros_ids'][s]['id'], 'cmsLocaleId': gerar.LOC[l], 'fieldData': {'exploradores-ligados': list(dict.fromkeys(cfg['livros_ids'][s]['tem'] + x))}} for s, x in por.items() for l in LG]})
    ds = sorted({i for d in cfg['lugares'].values() for i in d.values()})
    ler = [{'id': i, 'cmsLocaleId': gerar.LOC[l], 'fieldData': {}} for i in ds for l in LG]
    for k in range(0, len(ler), 48): grava(f"{FILA}/exploradores-lote{N}-lugares-ler{'' if not k else '-' + str(k // 48 + 1)}.json", {'colecao': DEST, 'itens': ler[k:k + 48]})
    # base das páginas de categoria (v1/exploradores/cat)
    bases = sorted(b for b in glob.glob(A + '/categorias/base-*.json') if not b.endswith(f"-lote{N}.json")); B = le(bases[-1])
    for n, P in Ps.items():
        km = chaves(cfg, n, P)[0]
        B[ids[P['slug']]['id']] = {'s': P['slug'], 'f': W + f'leves-h/{km}-800.webp', 'c': [c.strip() for c in P['categorias'].split(',')], 'L': {l: {'n': nome(cfg, n, P, l), 'k': gerar.t(P['kicker'], l), 'r': gerar.t(P['resumo'], l), 'a': gerar.t(P['foto']['alt'], l), 'o': gerar.t(P['ordem'], l), 'cr': gerar.t(P['foto']['cap'], l)} for l in LG}}
    grava(f"{A}/categorias/base-{cfg['data']}-lote{N}.json", B)

def lugares(cfg, Ps):
    N = cfg['lote']; ids = le(f'{A}/lotes/ids-lote{N}.json')
    b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/exploradores-lote{N}-lugares-ler-*.json.gz'))
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com exploradores-lote%s-lugares-ler.json e dar git pull' % N)
    it = []; lidos = {(x['id'], x['cmsLocaleId']): x for f in b for x in json.load(gzip.open(f, 'rt', encoding='utf-8'))}
    falta = {(i, l) for d in cfg['lugares'].values() for i in d.values() for l in gerar.LOC.values()} - set(lidos)
    if falta: raise SystemExit(f'faltam {len(falta)} leituras: rodar em modo teste todos os arquivos -lugares-ler')
    for x in lidos.values():
        if x.get('novo'): print('sem esta língua, pulado:', x['id'], x['cmsLocaleId']); continue
        novos = [ids[Ps[n]['slug']]['id'] for n, d in cfg['lugares'].items() if x['id'] in d.values()]
        it.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'fieldData': {'exploradores-que-passaram-por-aqui': list(dict.fromkeys((x['fieldData'].get('exploradores-que-passaram-por-aqui') or []) + novos))}})
    for k in range(0, len(it), 48): grava(f"{FILA}/exploradores-lote{N}-lugares{'' if not k else '-' + str(k // 48 + 1)}.json", {'colecao': DEST, 'itens': it[k:k + 48]})

def datas(cfg, Ps):
    fn, fl = R + '/v1/neste-dia/neste-dia-dados.json', R + '/v1/linha-do-tempo/linha-do-tempo-detalhes.json'; dn, dl = le(fn), le(fl)
    for d, y, n, det in cfg.get('datas', []):
        P = Ps[n]; u = '/explorers/' + P['slug']; e = lambda k: {'u': u, 'n': [P['nome']] * k}  # Neste dia: 3 nomes (o francês fica em arquivo próprio); Linha do tempo: 4
        alvo = [f for f in dn['fatos'] if f['d'] == d and f['y'] == y and any(w in f['t'][0] for w in {P['nome'], gerar.t(P['nome_curto'], 'pt')})] + ([dl['det'][det]] if det else [])
        if not alvo: raise SystemExit(f'não achei {d} {y} {n}')
        for f in alvo:
            if not any(x['u'] == u for x in f['l']): f['l'].insert(0, e(3 if 'd' in f else 4)); print('link', u, d if 'd' in f else det)
    fg = R + '/v1/links/grupos.json'; g = le(fg)  # outros nomes da pessoa, para o ligador automático
    for n, vs in cfg.get('variantes', {}).items(): u = '/explorers/' + Ps[n]['slug']; g['v'][u] = list(dict.fromkeys(g['v'].get(u, []) + vs))
    fim = open(fg, encoding='utf-8').read().endswith('\n'); open(fg, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if fim else ''))
    for f, x in ((fn, dn), (fl, dl)): open(f, 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False, separators=(',', ':')))

if __name__ == '__main__':
    cfg = le(f'{A}/lotes/lote{sys.argv[1]}.json'); Ps = carrega(cfg); cmd = sys.argv[2] if len(sys.argv) > 2 else ''
    {'': lambda: principal(cfg, Ps), 'fotos': lambda: fotos(cfg, Ps), 'ids': lambda: poe_ids(cfg, Ps, sys.argv[3]), 'lugares': lambda: lugares(cfg, Ps), 'datas': lambda: datas(cfg, Ps)}[cmd]()
