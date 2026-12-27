"""Lote dos 13 exploradores novos (27/12/2026), a partir do montar.py do lote dos 16. Não usa rede, não mexe nos .py dos grupos. Rodar na raiz, com P=ferramentas/exploradores-13-2026-12-27:
  python3 -B $P/montar.py               confere tudo e grava: fila com marcador (ID:slug), criar-lote.json, leitura dos guias, fotos-13.txt e textos/
  python3 -B $P/montar.py fotos         diz se falta alguma das 26 fotos em v1/leves-h
  python3 -B $P/montar.py categorias    base nova, v1/exploradores/cat-N nova e os 2 scripts de categoria em versão nova (não precisa dos ids; não toca nas antigas)
  python3 -B $P/montar.py ids           COMANDO ÚNICO depois de preencher ids.json: fila com id (ferramentas/cms/fila/exploradores-13-1.json) e ids reais na base das categorias
  python3 -B $P/montar.py lugares       depois do "teste" da leitura: soma os exploradores aos guias"""
import glob, gzip, html, json, os, re, sys, urllib.parse
import comum, gerar, lote
from comum import B, CFG, LG, ORDEM, ajustes
R = lote.R; MODO = sys.argv[1] if len(sys.argv) > 1 else ''
RESERVA = lote.W + 'mini/reserva-1.0.0.svg'  # regra de 27/12, 12h49: explorador nenhum com mapa desenhado; se o mapa da WAS não abrir, aparece um desenho neutro
RESERVA_ALT = ajustes.L('Desenho de um globo, no lugar do mapa interativo', 'Drawing of a globe, in place of the interactive map', 'Dibujo de un globo, en lugar del mapa interactivo', 'Dessin d’un globe, à la place de la carte interactive')
cfg = dict(lote='13', data=CFG['data'], perfis=comum.ORDEM, lugares=CFG['lugares'], livros={}, livros_ids={}, nome_cms=ajustes.NOME_CMS, variantes=ajustes.VARIANTES, chaves=CFG['chaves'])
Ps = comum.carrega()
FILA = f'{lote.FILA}/exploradores-13-1.json'; LER = FILA.replace('-1.json', '-lugares-ler.json'); BASE = f"{lote.R}/ferramentas/exploradores/categorias/base-{CFG['data']}-treze.json"
def existe(k, w=1600): return os.path.exists(f'{R}/v1/leves-h/{k}-{w}.webp')
ANOTA = [l.split('|') for g in (1, 2) for l in lote.le(f'{comum.GR}{g}/lote-grupo{g}.json')['andamento']]

def confere():
    er = [x for x in lote.confere(cfg, Ps) if 'não está em "Prontos e conferidos"' not in x]  # o registro destes 13 está nos grupos e nas duas LEITURAS, não no ANDAMENTO da Conta 2
    for n, P in Ps.items():
        ln = next((c for c in ANOTA if c[2].strip() == P['slug']), None)
        if comum.GRUPO[n] < 3 and (not ln or len(ln[3].split(';')) < 3): er.append(f'{n}: menos de 3 fontes anotadas')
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
    if l == 'fr': assert not re.search(r"\bde (Aida|Octavie|Amir|Agustín|Acosta de)\b", c), (n, re.search(r".{30}\bde (Aida|Octavie|Amir|Agustín|Acosta de)\b", c)[0])
    m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c); json.loads(m[1])
    fd['corpo'] = c; fd['publicado-em'] = P['publicado_em']; return fd

def filas(ids=None):
    lote.grava(FILA, {'colecao': lote.COL, 'itens': [{'id': ids[P['slug']]['id'] if ids else 'ID:' + P['slug'], 'cmsLocaleId': gerar.LOC[y], 'fieldData': campos(n, P, y)} for n, P in Ps.items() for y in LG]})

def falta_foto(ns): return [f"{Ps[n]['slug']} {pos} {k}" for n in ns for pos, k in zip(('principal', 'segunda'), lote.chaves(cfg, n, Ps[n])) if not existe(k) or (pos == 'principal' and not existe(k, 800))]
def le_ids(ns):
    ids = lote.le(B + '/ids.json'); v = [(ids.get(Ps[n]['slug']) or {}).get('id', '') for n in ns]
    if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
    return ids

def lugares_ler():
    ds = sorted({i for n in ORDEM for i in CFG['lugares'].get(n, {}).values()})
    lote.grava(LER, {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in ds for c in gerar.LOC.values()]})
def lugares(ids):
    CAMPO = 'exploradores-que-passaram-por-aqui'
    b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{os.path.basename(LER)[:-5]}-*.json.gz'), key=os.path.getmtime)
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com ' + os.path.basename(LER) + ' e dar git pull')
    lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}; it = []
    for i in sorted({i for n in ORDEM for i in CFG['lugares'].get(n, {}).values()}):
        novos = [ids[Ps[n]['slug']]['id'] for n in ORDEM if i in CFG['lugares'].get(n, {}).values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO: list(dict.fromkeys((x['fieldData'].get(CAMPO) or []) + novos))}})
    lote.grava(LER.replace('-ler.json', '.json'), {'colecao': lote.DEST, 'itens': it})

def therese(X):
    "foto nova de Teresa da Baviera: alt e legenda vêm de ajustes.py do lote dos 16, a chave vem do lote.json de lá"
    D = lote.R + '/ferramentas/exploradores-16-2026-12-27/'; a16 = comum.modulo('ajustes16', D + 'ajustes.py'); T = lote.carrega({'perfis': ['therese']})['therese']; a16.therese(T)
    k = lote.le(D + 'lote.json')['chaves']['therese']['main']; assert existe(k, 800); v = next(v for v in X.values() if v['s'] == T['slug']); print('Teresa da Baviera:', os.path.basename(v['f']), '->', k + '-800.webp'); v['f'] = lote.W + f'leves-h/{k}-800.webp'
    for l in LG: v['L'][l]['a'] = T['foto']['alt'][l]; v['L'][l]['cr'] = T['foto']['cap'][l]
def categorias(ns):
    "parte da base mais nova (a que tem mais registros entre as do último dia) e dos scripts de maior versão; cria só arquivos novos"
    CAT = os.path.join(R, 'ferramentas/exploradores/categorias'); V = R + '/v1/exploradores'
    base0 = max((p for p in glob.glob(CAT + '/base-*.json') if p != BASE), key=lambda p: (len(lote.le(p)), os.path.getmtime(p))); X = lote.le(base0); print('base de partida', os.path.basename(base0), len(X))
    novos = {'ID:' + Ps[n]['slug']: {'s': Ps[n]['slug'], 'f': lote.W + f'leves-h/{lote.chaves(cfg, n, Ps[n])[0]}-800.webp', 'c': [x.strip() for x in Ps[n]['categorias'].split(',')],
             'L': {l: {'n': lote.nome(cfg, n, Ps[n], l), 'k': Ps[n]['kicker'][l], 'r': Ps[n]['resumo'][l], 'a': Ps[n]['foto']['alt'][l], 'o': Ps[n]['ordem'][l], 'cr': Ps[n]['foto']['cap'][l]} for l in LG}} for n in ns}
    if {v['s'] for v in X.values()} & {v['s'] for v in novos.values()} or set(X) & set(novos): raise SystemExit('id ou endereço já está na base')
    X.update(novos); therese(X); base1 = BASE; assert not os.path.exists(base1), base1 + ' já existe'; lote.grava(base1, X)
    N = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(r'cat-(\d+)', d))); os.makedirs(f'{V}/cat-{N + 1}')
    src = open(CAT + '/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
    os.chdir(R); a = sys.argv; sys.argv = ['gerar_cat.py', base1]; exec(src.replace("out='v1/exploradores/cat'", f"out='v1/exploradores/cat-{N + 1}'"), {'__name__': 'gerar_cat'}); sys.argv = a
    for nome in ('categorias-exploradores', 'catgaleria'):
        v = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(nome + r'-1\.0\.(\d+)\.js', d))); s = open(f'{V}/{nome}-1.0.{v}.js', encoding='utf-8').read(); assert s.count(f'cat-{N}/') == 1, (nome, v, 'não lê a cat mais nova')
        s = s.split('\n', 1)[1].replace(f'cat-{N}/', f'cat-{N + 1}/'); p = f'{V}/{nome}-1.0.{v + 1}.js'; assert not os.path.exists(p)
        open(p, 'w', encoding='utf-8').write(f'/* {nome} 1.0.{v + 1} ({CFG["data"]}): = 1.0.{v}, lendo v1/exploradores/cat-{N + 1} ({len(ns)} perfis novos e foto nova de Teresa da Baviera). Desfazer: voltar para 1.0.{v}. */\n' + s)
        import base64, hashlib; print(os.path.basename(p), 'sha384-' + base64.b64encode(hashlib.sha384(open(p, 'rb').read()).digest()).decode())

def lista_fotos():
    L = ['# Fotos dos 13 perfis: perfil, posição | chave usada | medida | crédito | página | texto alternativo. Todas vistas em 27/12/2026.']
    from PIL import Image
    for n, P in Ps.items():
        for pos, k, c, f in zip(('principal', 'segunda'), lote.chaves(cfg, n, P), P['creditos'], ('foto', 'foto2')):
            u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.'); w, h = Image.open(f'{R}/v1/leves-h/{k}-1600.webp').size
            L.append(f"{P['slug']}, {pos} | {k} | {w} x {h} | {c['txt']['pt']} | {u} | {P[f]['alt']['pt']}")
    open(B + '/fotos-13.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('fotos', len(L) - 1)

def texto():
    t = lambda x, l: x[l] if isinstance(x, dict) else x; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s); os.makedirs(B + '/textos', exist_ok=True)
    for l in LG:
        o = []
        for n in ORDEM:
            P = Ps[n]; o += [f"# {lote.nome(cfg, n, P, l)}", f"/explorers/{P['slug']}", '', f"**Título de busca:** {t(P['seo_t'], l)}", f"**Descrição:** {t(P['seo_d'], l)}", f"**Resumo:** {t(P['resumo'], l)}", '', lim(t(P['lead'], l)), '']
            for s in P['secoes']: o += [f"## {t(s['h2'], l)}", ''] + [lim(x) + '\n' for x in s['ps'][l]]
            for k, v in P['certezas'].items(): o += [f'**{gerar.LB[l]["cc"][("confirmado", "nao", "espec").index(k)]}**', ''] + ['- ' + x for x in v[l]] + ['']
            o += [f"## {t(P['mapa']['h2'], l)}", '', lim(t(P['mapa']['txt'], l)), '', f"## {gerar.LB[l]['tl']}", ''] + [f'- **{t(y, l)}**: {t(x, l)}' for y, x in P['tl']] + [''] + [lim(x) + '\n' for x in P['legado'][l]] + [lim(t(P['porque'], l)), '', '---', '']
        open(f'{B}/textos/{l}.md', 'w', encoding='utf-8').write('\n'.join(o))

if __name__ == '__main__':
    er = confere()
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    f = falta_foto(ORDEM)
    if f or MODO == 'fotos': print('\n'.join('FALTA ' + x for x in f) or 'as 26 fotos estão em v1/leves-h'); raise SystemExit(1 if f else 0)
    if MODO == '':
        if os.path.exists(B + '/ids.json'): raise SystemExit('ids.json já existe: usar "ids" (sem isso os marcadores voltariam à fila)')
        lote.grava(B + '/criar-lote.json', [{'name': lote.nome(cfg, n, P, 'pt'), 'slug': P['slug']} for n, P in Ps.items()]); filas(); lugares_ler(); lista_fotos(); texto(); print(len(Ps), 'perfis conferidos, sem erro')
    elif MODO == 'categorias': categorias(ORDEM)
    elif MODO == 'ids':
        ids = le_ids(ORDEM); filas(ids)
        if os.path.exists(BASE): X = lote.le(BASE); lote.grava(BASE, {(ids[v['s']]['id'] if k.startswith('ID:') else k): v for k, v in X.items()})
    elif MODO == 'lugares': lugares(le_ids(ORDEM))
    else: raise SystemExit(__doc__)
