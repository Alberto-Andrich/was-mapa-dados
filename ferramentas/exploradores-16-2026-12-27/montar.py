"""Lote dos 16 exploradores da Conta 2 (27/12/2026). Não usa rede, não mexe nos .py da Conta 2. Rodar na raiz do repositório, com P=ferramentas/exploradores-16-2026-12-27:
  python3 -B $P/montar.py                 confere tudo e grava: filas com marcador (ID:slug) em ferramentas/cms/fila, criar-lote-A/B.json, lista de fotos e texto.md
  python3 -B $P/montar.py fotos           diz quais das 32 fotos já estão em v1/leves-h
  python3 -B $P/montar.py ids A           (ou B, ou AB) exige as fotos e ids.json: filas com id e leitura dos destinos
  python3 -B $P/montar.py lugares A       (ou B, ou AB) depois do "teste" da leitura: soma os exploradores aos guias
  python3 -B $P/montar.py categorias AB   base nova, pasta v1/exploradores/cat-N nova e os 2 scripts de categoria em versão nova (não toca nas antigas)
Teste sem tocar no repositório: variável RAIZ_TESTE=<cópia>."""
import glob, gzip, html, json, os, re, sys, urllib.parse
import comum, gerar, lote
from comum import B, CFG, LG, ajustes
R = lote.R; MODO = sys.argv[1] if len(sys.argv) > 1 else ''; QUAIS = sys.argv[2] if len(sys.argv) > 2 else 'AB'
RESERVA = lote.W + 'mini/reserva-1.0.0.svg'  # regra de 27/12, 12h49: explorador nenhum com mapa desenhado; se o mapa da WAS não abrir, aparece um desenho neutro
RESERVA_ALT = ajustes.L('Desenho de um globo, no lugar do mapa interativo', 'Drawing of a globe, in place of the interactive map', 'Dibujo de un globo, en lugar del mapa interactivo', 'Dessin d’un globe, à la place de la carte interactive')
cfg = dict(lote='16', data=CFG['data'], perfis=comum.ORDEM, lugares=CFG['lugares'], livros={}, livros_ids={}, nome_cms=ajustes.NOME_CMS, variantes=ajustes.VARIANTES, chaves=CFG['chaves'])
Ps = comum.carrega()
FILA = lambda l: f'{lote.FILA}/exploradores-16{l.lower()}-1.json'; LER = lambda l: FILA(l).replace('-1.json', '-lugares-ler.json')
def existe(k, w=1600): return os.path.exists(f'{R}/v1/leves-h/{k}-{w}.webp')
def nomes(q=QUAIS): return [n for l in q for n in CFG['lotes'][l]]

def confere():
    er = [x for x in lote.confere(cfg, Ps) if not ('endereço já existe no site' in x and x.split()[0].rstrip(':') in CFG['lotes']['A'])]  # o lote A já está no ar
    for n, P in Ps.items():
        for cam, o in lote.textos(P):
            if '.mapa.spec' in cam: continue
            for l in LG:
                for x in ([o[l]] if isinstance(o[l], str) else o[l]):
                    if isinstance(x, str) and re.search("—|  |<|'", x): er.append(f'{n} {cam} {l}: travessão, espaço duplo, etiqueta ou apóstrofo reto: {x[:60]}')
                a, b = (sorted(re.findall(r'\|([^\]]+)\]\]', ' '.join([o[y]] if isinstance(o[y], str) else o[y]))) for y in ('pt', l))
                if a != b: er.append(f'{n} {cam} {l}: links diferentes do português')
        for l in LG:
            if len(P['seo_t'][l]) > 65: er.append(f"{n} seo_t {l}: {len(P['seo_t'][l])} letras")
            if not 110 <= len(P['seo_d'][l]) <= 160: er.append(f"{n} seo_d {l}: {len(P['seo_d'][l])} letras")
    return er

def campos(n, P, l):
    fd = lote.campos(cfg, n, P, l); c = fd['corpo']
    a = html.escape(P['mapa']['alt'][l], quote=True).replace('&#x27;', '&#39;')
    c, k = re.subn(r"<img src='[^']+/exploradores/mapas/[^']+\.svg' loading='lazy' alt='[^']*' class='dw-img'>", lambda _: f"<img src='{RESERVA}' width='1200' height='800' loading='lazy' alt='{html.escape(RESERVA_ALT[l], quote=True)}' data-mapa-alt='{a}' class='dw-img'>", c); assert k == 1, n
    for ch in lote.chaves(cfg, n, P):  # foto menor que a coluna do corpo não é ampliada
        if existe(ch):
            from PIL import Image
            w = Image.open(f'{R}/v1/leves-h/{ch}-1600.webp').width; t = f"<img src='{lote.W}leves-h/{ch}-1600.webp' "; assert c.count(t) == 1, (n, ch)
            if w < 1100: c = c.replace(t, t + f"style='max-width:{w}px' ")
    nm = lote.nome(cfg, n, P, l)
    if nm != P['nome']: v = f'"@type": "Person", "name": "{P["nome"]}"'; assert c.count(v) == 1; c = c.replace(v, f'"@type": "Person", "name": "{nm}"')
    if l == 'fr': assert not re.search(r"\bde (Enrique|Uemura|Evliya|Ibn|Isabel)\b", c), (n, re.search(r".{30}\bde (Enrique|Uemura|Evliya|Ibn|Isabel)\b", c)[0])
    m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c); json.loads(m[1])
    fd['corpo'] = c; fd['publicado-em'] = P['publicado_em']; return fd

def filas(q, ids=None):
    for l in q: lote.grava(FILA(l), {'colecao': lote.COL, 'itens': [{'id': ids[Ps[n]['slug']]['id'] if ids else 'ID:' + Ps[n]['slug'], 'cmsLocaleId': gerar.LOC[y], 'fieldData': campos(n, Ps[n], y)} for n in CFG['lotes'][l] for y in LG]})

def falta_foto(ns): return [f"{Ps[n]['slug']} {pos} {k}" for n in ns for pos, k in zip(('principal', 'segunda'), lote.chaves(cfg, n, Ps[n])) if not existe(k) or (pos == 'principal' and not existe(k, 800))]
def le_ids(ns):
    ids = lote.le(B + '/ids.json'); v = [(ids.get(Ps[n]['slug']) or {}).get('id', '') for n in ns]
    if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
    return ids

def lugares_ler(l):
    ds = sorted({i for n in CFG['lotes'][l] for i in CFG['lugares'].get(n, {}).values()})
    lote.grava(LER(l), {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in ds for c in gerar.LOC.values()]})
def lugares(l, ids):
    CAMPO = 'exploradores-que-passaram-por-aqui'
    b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{os.path.basename(LER(l))[:-5]}-*.json.gz'), key=os.path.getmtime)
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com ' + os.path.basename(LER(l)) + ' e dar git pull')
    lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}; it = []
    for i in sorted({i for n in CFG['lotes'][l] for i in CFG['lugares'].get(n, {}).values()}):
        novos = [ids[Ps[n]['slug']]['id'] for n in CFG['lotes'][l] if i in CFG['lugares'].get(n, {}).values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO: list(dict.fromkeys((x['fieldData'].get(CAMPO) or []) + novos))}})
    lote.grava(LER(l).replace('-ler.json', '.json'), {'colecao': lote.DEST, 'itens': it})

def categorias(ns, ids):
    "parte da base mais nova (a que tem mais registros entre as do último dia) e dos scripts de maior versão; cria só arquivos novos"
    CAT = os.path.join(R, 'ferramentas/exploradores/categorias'); V = R + '/v1/exploradores'
    base0 = max(glob.glob(CAT + '/base-*.json'), key=lambda p: (len(lote.le(p)), os.path.getmtime(p))); X = lote.le(base0); print('base de partida', os.path.basename(base0), len(X))
    novos = {ids[Ps[n]['slug']]['id']: {'s': Ps[n]['slug'], 'f': lote.W + f'leves-h/{lote.chaves(cfg, n, Ps[n])[0]}-800.webp', 'c': [x.strip() for x in Ps[n]['categorias'].split(',')],
             'L': {l: {'n': lote.nome(cfg, n, Ps[n], l), 'k': Ps[n]['kicker'][l], 'r': Ps[n]['resumo'][l], 'a': Ps[n]['foto']['alt'][l], 'o': Ps[n]['ordem'][l], 'cr': Ps[n]['foto']['cap'][l]} for l in LG}} for n in ns}
    if {v['s'] for v in X.values()} & {v['s'] for v in novos.values()} or set(X) & set(novos): raise SystemExit('id ou endereço já está na base')
    X.update(novos); base1 = f"{CAT}/base-{CFG['data']}-dezesseis-{QUAIS.lower()}.json"; assert not os.path.exists(base1), base1 + ' já existe'; lote.grava(base1, X)
    N = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(r'cat-(\d+)', d))); os.makedirs(f'{V}/cat-{N + 1}')
    src = open(CAT + '/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
    os.chdir(R); a = sys.argv; sys.argv = ['gerar_cat.py', base1]; exec(src.replace("out='v1/exploradores/cat'", f"out='v1/exploradores/cat-{N + 1}'"), {'__name__': 'gerar_cat'}); sys.argv = a
    for nome in ('categorias-exploradores', 'catgaleria'):
        v = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(nome + r'-1\.0\.(\d+)\.js', d))); s = open(f'{V}/{nome}-1.0.{v}.js', encoding='utf-8').read(); assert s.count(f'cat-{N}/') == 1, (nome, v, 'não lê a cat mais nova')
        s = s.split('\n', 1)[1].replace(f'cat-{N}/', f'cat-{N + 1}/'); p = f'{V}/{nome}-1.0.{v + 1}.js'; assert not os.path.exists(p)
        open(p, 'w', encoding='utf-8').write(f'/* {nome} 1.0.{v + 1} ({CFG["data"]}): = 1.0.{v}, lendo v1/exploradores/cat-{N + 1} ({len(ns)} perfis novos da Conta 2). Desfazer: voltar para 1.0.{v}. */\n' + s)
        import base64, hashlib; print(os.path.basename(p), 'sha384-' + base64.b64encode(hashlib.sha384(open(p, 'rb').read()).digest()).decode())

def lista_fotos():
    NOTA = lote.le(B + '/notas-fotos.json'); L = ['# Fotos dos 16 perfis. Mesmo formato de ferramentas/fotos-leves/commons-capas-2.txt: 1 nome de arquivo do Commons por linha.', '# Comentário: perfil, posição | chave | crédito com autor e licença (lidos no Commons pela Conta 2) | página | o que olhar.']; so = []
    for l in 'AB':
        L += ['', f'# ===== LOTE {l} =====']
        for n in CFG['lotes'][l]:
            for pos, k, c in zip(('principal', 'segunda'), lote.chaves(cfg, n, Ps[n]), Ps[n]['creditos']):
                u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.')
                L += [f"# {Ps[n]['slug']}, {pos} | {k} | {c['txt']['pt']} | {u} | {NOTA[n][0 if pos == 'principal' else 1]}", c['arquivo']]; so.append(c['arquivo'])
    open(B + '/fotos-16.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); open(B + '/fotos-so-nomes.txt', 'w', encoding='utf-8').write('\n'.join(so) + '\n'); print('fotos', len(so))

def texto():
    t = lambda x, l: x[l] if isinstance(x, dict) else x; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s); os.makedirs(B + '/textos', exist_ok=True)
    for l in LG:
        o = []
        for n in comum.ORDEM:
            P = Ps[n]; o += [f"# {lote.nome(cfg, n, P, l)}", f"/explorers/{P['slug']}", '', f"**Título de busca:** {t(P['seo_t'], l)}", f"**Descrição:** {t(P['seo_d'], l)}", f"**Resumo:** {t(P['resumo'], l)}", '', lim(t(P['lead'], l)), '']
            for s in P['secoes']: o += [f"## {t(s['h2'], l)}", ''] + [lim(x) + '\n' for x in s['ps'][l]]
            for k, v in P['certezas'].items(): o += [f'**{gerar.LB[l]["cc"][("confirmado", "nao", "espec").index(k)]}**', ''] + ['- ' + x for x in v[l]] + ['']
            o += [f"## {t(P['mapa']['h2'], l)}", '', lim(t(P['mapa']['txt'], l)), '', f"## {gerar.LB[l]['tl']}", ''] + [f'- **{t(y, l)}**: {t(x, l)}' for y, x in P['tl']] + [''] + [lim(x) + '\n' for x in P['legado'][l]] + [lim(t(P['porque'], l)), '', '---', '']
        open(f'{B}/textos/{l}.md', 'w', encoding='utf-8').write('\n'.join(o))

if __name__ == '__main__':
    er = confere()
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    if MODO == '':
        if os.path.exists(B + '/ids.json'): raise SystemExit('ids.json já existe: usar "ids A" ou "ids B" (sem isso os marcadores voltariam às filas)')
        for l in 'AB': lote.grava(f'{B}/criar-lote-{l}.json', [{'name': lote.nome(cfg, n, Ps[n], 'pt'), 'slug': Ps[n]['slug']} for n in CFG['lotes'][l]])
        filas('AB'); [lugares_ler(l) for l in 'AB']; lista_fotos(); texto(); print(len(Ps), 'perfis conferidos | fotos por baixar:', len(falta_foto(comum.ORDEM)))
    elif MODO == 'fotos': f = falta_foto(nomes()); print('\n'.join('FALTA ' + x for x in f) or 'todas em v1/leves-h')
    elif MODO in ('ids', 'categorias'):
        f = falta_foto(nomes())
        if f: raise SystemExit('faltam fotos:\n' + '\n'.join(f))
        ids = le_ids(nomes()); filas(QUAIS, ids) if MODO == 'ids' else categorias(nomes(), ids)
    elif MODO == 'lugares': ids = le_ids(nomes()); [lugares(l, ids) for l in QUAIS]
    else: raise SystemExit(__doc__)
