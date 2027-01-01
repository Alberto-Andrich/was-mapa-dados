#!/usr/bin/env python3
"""Gera o índice da busca do site WAS (/search) lendo o espelho publicado.
Uso: python3 gerar_indice.py [saida.json] [--base https://was-mirror.webflow.io] [--antigo indice_antigo.json]
Formato (lido por wasbusca): {v,gerado,n,itens:[{p,s,l:{pt:[titulo,descricao,h1,kicker],en,es,fr|0},i}],fora:[...]}
"""
import sys, re, json, html, time, datetime, urllib.request, concurrent.futures as cf, subprocess

args = sys.argv[1:]
def opt(k, d):
    if k in args:
        i = args.index(k); v = args[i+1]; del args[i:i+2]; return v
    return d
BASE = opt('--base', 'https://was-mirror.webflow.io').rstrip('/')
ANT = opt('--antigo', '')
THREADS = int(opt('--threads', '12'))
# 23/12/2026 (tráfego do Webflow): antes, cada rodada relia as ~7.100 páginas sem compressão (cerca de 0,3 GB), várias vezes por dia.
# Agora lê comprimido e só: as páginas novas, as que começam com --forcar (prefixos separados por vírgula) e um rodízio de 1/56
# das antigas por rodada de 3 h (todas são relidas em 7 dias). --forcar tudo relê o site inteiro.
FORCAR = [x for x in opt('--forcar', '').split(',') if x.strip()]
def reler(p):
    if 'tudo' in FORCAR or p not in ANTIGO: return True
    if any(p.startswith(x.strip()) for x in FORCAR): return True
    import zlib
    return zlib.crc32(p.encode()) % 56 == int(time.time() // 10800) % 56
OUT = args[0] if args else 'indice.json'
EXCL = re.compile(r'^/(world/(from-the-first-elements-to-the-stars|the-origin-of-life|the-great-extinctions|languages-in-contact|physics-and-mathematics-of-travel|the-exploration-of-space)|checkout|order-confirmation|paypal-checkout|search|folha-de-fotos-uso-interno|membros|membership|planos-de-associacao|dados-lugares|product|world/itineraries|historias/um-amigo-na-fronteira|galerias/roy-rudnick-e-michelle-weiss-afeganistao|world/explorers-and-adventurers|staff|parceiros-institucionais|aventureiros-e-exploradores/(karina-oliani|maximo-kausch|max-fercondini|alcides-falanghe-e-tatiana-zanardi|allan-piccinin|alvanir-jornada-oliveira|carolina-schrappe|fernando-barros|gustavo-ziller|liz-parkinson|madhusudan-deepak-patidar)|autores/(allan-piccinin|alvanir-jornada-oliveira|fernando-barros|tatiana-zanardi)|explorers/(igor-bely|beto-pandiani|oleg-and-sophie-belly))(/|$)')  # 25/12/2026: escondidas por decisão do Alberto (ferramentas/decisoes-2026-12-25/LEIA.md)

ERRO = 'ERRO'  # falha de rede/limite (≠ página que não existe)
def get(url, tries=6):
    for k in range(tries):
        try:
            r = subprocess.run(['curl', '-s', '-L', '--compressed', '--max-time', '40', '-w', '\n%{http_code} %{url_effective}', url], capture_output=True, timeout=60)
            body, _, fim = r.stdout.decode('utf-8', 'replace').rpartition('\n'); code, _, final = fim.partition(' ')
            # 23/12/2026: endereço antigo que redireciona (/mundo-was/x -> /world/x) repetia a página na busca
            if code == '200': return 'REDIR' if final.split('?')[0].rstrip('/') != url.split('?')[0].rstrip('/') else body
            if code in ('404', '410'): return None
        except Exception: pass
        time.sleep(3 * (k + 1))
    return ERRO

def txt(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def meta(s, nome, prop=False):
    a = 'property' if prop else 'name'
    for pat in (r'<meta[^>]*content="([^"]*)"[^>]*%s="%s"' % (a, nome), r'<meta[^>]*%s="%s"[^>]*content="([^"]*)"' % (a, nome)):
        m = re.search(pat, s)
        if m: return html.unescape(m.group(1)).strip()
    return ''

def ler(path, lg):
    url = BASE + ('' if lg == 'pt' else '/' + lg) + (path if path != '/' else ('/' if lg == 'pt' else ''))
    s = get(url)
    if s is None or s == ERRO: return s
    if s == 'REDIR': return None  # a página já entra pelo endereço novo
    if re.search(r'<meta[^>]*name="robots"[^>]*noindex', s) or re.search(r'content="noindex', s): return 'noindex'
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    t = txt(t.group(1)) if t else ''
    t = re.sub(r'\s*\|\s*WAS\s*$', '', t)
    # 24/12/2026: sem os scripts, para não ler moldes de código ("'+esc(n)+'") como se fossem o título da página
    limpo = re.sub(r'<script\b.*?</script>', ' ', s, flags=re.S | re.I)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', limpo, re.S)
    k = re.search(r'class=["\']dw-kicker["\'][^>]*>(.*?)</div>', limpo, re.S)
    d = meta(s, 'description'); i = meta(s, 'og:image', True); fb = []
    body = s[s.find('<body'):]
    # página toda, na ordem; logo, ícones e bandeiras do menu são pulados pelo filtro abaixo
    # (não começar depois do h1: nas páginas de autor a foto da pessoa vem antes e depois vêm fotos de OUTROS autores)
    partes = [body]
    if not d:  # reserva: 1º parágrafo de texto do corpo
        for corpo in [limpo[limpo.find('<body'):]]:
            for m in re.finditer(r'<p[^>]*>(.*?)</p>', corpo, re.S):
                x = txt(m.group(1))
                if len(x) >= 60 and 'cookie' not in x.lower():
                    d = x if len(x) <= 180 else x[:177].rsplit(' ', 1)[0] + '…'; fb.append('d'); break
            if d: break
    if not i:  # reserva: 1ª foto do conteúdo (sem logo/ícone/bandeira/svg)
        for corpo in partes:
            # aspas simples ou duplas; fotos do CDN do Webflow, do Worker da WAS e do Wikimedia (17/12, pedido do Alberto:
            # muitas páginas apareciam sem imagem porque o corpo usa src='...' ou fotos servidas pelo Worker)
            for m in re.finditer(r'<img[^>]*?\s(?:data-src|src)=["\'](https://(?:[^"\']*website-files\.com|was-mapa-dados\.albertoandrich\.workers\.dev|upload\.wikimedia\.org)/[^"\']+)["\']', corpo):
                u = html.unescape(m.group(1))
                if not re.search(r'\.svg|logo|icon|perereca|favicon|flags-', u, re.I): i = u; fb.append('i'); break
            if i: break
    return {'r': [t, d, txt(h1.group(1)) if h1 else '', txt(k.group(1)) if k else ''], 'i': i, 'fb': fb}

ANTI, RESERVA, ANTIGO, ERROS = {}, {}, {}, []
def main():
    sm = get(BASE + '/sitemap.xml') or ''
    paths = set()
    for u in re.findall(r'<loc>([^<]+)</loc>', sm):
        p = re.sub(r'^https?://[^/]+', '', u).rstrip('/') or '/'
        if re.match(r'^/(en|es|fr)(/|$)', p): continue
        paths.add(p)
    fora = set()
    if ANT:
        a = json.load(open(ANT))
        for e in a.get('itens', []):  # limpa restos de código já guardados, sem reler as páginas
            for r in e.get('l', {}).values():
                if r:
                    for n in range(1, len(r)):
                        if "'+" in str(r[n]): r[n] = ''
        fora = set(a.get('fora', []))
        ANTI.update({e['p']: e.get('i') or '' for e in a.get('itens', [])})
        ANTIGO.update({e['p']: e for e in a.get('itens', [])})
        paths |= {e['p'] for e in a.get('itens', [])}
    paths = sorted(p for p in paths if not EXCL.match(p) and p not in fora)
    print('páginas:', len(paths), file=sys.stderr)
    itens, novos_fora = [], []
    print('a ler nesta rodada:', sum(map(reler, paths)), file=sys.stderr)
    def um(p):
        if not reler(p): return p, ANTIGO[p]
        pt = ler(p, 'pt')
        if pt is None: return p, None
        if pt == ERRO:  # não conseguiu ler agora: mantém o que já estava no índice
            ERROS.append(p); return p, ANTIGO.get(p)
        if pt == 'noindex': return p, 'noindex'
        l = {'pt': pt['r']}
        for lg in ('en', 'es', 'fr'):
            x = ler(p, lg)
            if x == ERRO: ERROS.append(p + ' ' + lg); x = None; l[lg] = (ANTIGO.get(p) or {}).get('l', {}).get(lg, 0); continue
            l[lg] = x['r'] if isinstance(x, dict) else 0
        i = pt['i'] or ANTI.get(p, '')
        if not pt['i'] and i: pt['fb'].append('i')
        if pt['fb']: RESERVA[p] = pt['fb']
        return p, {'p': p, 's': p.strip('/').split('/')[0] if p != '/' else '', 'l': l, 'i': i}
    with cf.ThreadPoolExecutor(THREADS) as ex:
        for n, (p, r) in enumerate(ex.map(um, paths), 1):
            if r == 'noindex': novos_fora.append(p)
            elif r: itens.append(r)
            if n % 100 == 0: print(n, file=sys.stderr)
    itens.sort(key=lambda e: e['p'])
    out = {'v': 1, 'gerado': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'), 'n': len(itens),
           'itens': itens, 'fora': sorted(fora | set(novos_fora))}
    # 31/12/2026: fotos em reserva (ferramentas/fotos-reserva-2026-12-31/LEIA.md); o índice lê o espelho, que ainda as mostra
    W_ = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/'
    RESERVA_FOTO = {'64c3d345e6f4de1947619a0c': W_ + '64fa230dea0a8bbd1f082a5a_aa_20050421_103243-Enhanced-NR__16x9_-960.webp', '6b148e085aeb351dd3821dc5': W_ + '6b148e08f1dd4db8d2ea0aa5_fs-trek-960.webp'}
    for e_ in out['itens']:
        for k_, v_ in RESERVA_FOTO.items():
            if k_ in (e_.get('i') or ''): e_['i'] = v_
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    sem_i = [e['p'] for e in itens if not e['i']]
    sem_d = [e['p'] for e in itens if not e['l']['pt'][1]]
    if ERROS: print('falhas de leitura (mantido o anterior):', len(ERROS), ERROS[:20], file=sys.stderr)
    print(json.dumps({'itens': len(itens), 'erros': len(ERROS), 'sem_imagem': len(sem_i), 'sem_resumo': len(sem_d)}), file=sys.stderr)
    try: velho = json.load(open(ANT.replace('indice.json', 'faltas.json')))  # páginas não relidas nesta rodada: mantém o que já se sabia
    except Exception: velho = {}
    for c, k in (('i', 'seo_sem_og_image'), ('d', 'seo_sem_meta_description')):
        for p in velho.get(k, []):
            if p in ANTIGO and not reler(p) and c not in RESERVA.setdefault(p, []): RESERVA[p].append(c)
    json.dump({'sem_imagem': sem_i, 'sem_resumo': sem_d,
               'seo_sem_og_image': sorted(p for p, f in RESERVA.items() if 'i' in f),
               'seo_sem_meta_description': sorted(p for p, f in RESERVA.items() if 'd' in f)}, open(OUT.replace('.json', '-faltas.json'), 'w'), ensure_ascii=False, indent=1)
main()
