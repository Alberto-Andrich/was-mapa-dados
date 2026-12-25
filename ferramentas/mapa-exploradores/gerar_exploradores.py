"""Camada "Grandes exploradores" do Mapa da aventura (24/12/2026): cruza os perfis publicados no CMS com nascimentos.json
e grava exploradores-1-{pt,en,es,fr}.json (padrão: v1/mapa-aventura/exploradores/).
Uso: python3 ferramentas/mapa-exploradores/gerar_exploradores.py                          (rotina mapa-exploradores.yml: API do CMS, segredo WEBFLOW_TOKEN_CMS; não abre páginas)
     python3 ferramentas/mapa-exploradores/gerar_exploradores.py --local x.json --saida pasta   (teste, sem API: x.json = {"pt":[{id,isDraft,fieldData}],...})
     python3 ferramentas/mapa-exploradores/gerar_exploradores.py --conferir                (só confere nascimentos.json, sem CMS)
Grava também, para o mapa v99: exploradores-2-*.json (igual ao 1, mais a ficha: nascimento, morte, idade, grande feito e "quem passou por aqui")
e exploradores-vida-2-*.json (lugares da vida e teses, pedido só quando alguém abre um explorador). Vêm de fichas/{fichas,vida,teses}.json (--fichas pasta, para teste);
se um desses arquivos faltar ou tiver erro, o que falta não aparece e o resto sai igual.
Só entra perfil publicado. Sem registro em nascimentos.json, o perfil fica fora do mapa e aparece no topo do log.
Formato, regras e como incluir gente nova: ferramentas/mapa-exploradores/LEIA.md. Log: exploradores-log.txt (ao lado deste arquivo; no teste, na pasta de saída)."""
import collections, html, json, os, re, sys, time, urllib.parse
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(RAIZ)
sys.dont_write_bytecode = True; sys.path.insert(0, 'ferramentas/mapa')
import gerar_guias as G  # países, distância, corte de texto e API (sem alterar)
N = 1; LG = G.LG; COL = '6b0837c0a87db1ef502abe95'; AQUI = 'ferramentas/mapa-exploradores/'
COR = G.J(AQUI + 'cores.json'); PREC = ('cidade', 'regiao', 'disputado', 'pais', 'desconhecido')
# ponto certo que o Natural Earth 1:50m não reconhece: ilha pequena demais (Satawal); Ceuta aparece dentro de Marrocos
CONFERIDO = {'mau-piailug', 'al-idrisi'}
arg = lambda n: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else None

def conferir(nasc):
    erro = []; vistos = set()
    for r in nasc:
        s = r['slug']
        if s in vistos: erro.append((s, 'repetido em nascimentos.json'))
        vistos.add(s)
        if r['precisao'] not in PREC: erro.append((s, 'precisão inválida: ' + str(r['precisao'])))
        for c in ('lugar', 'frase') + (('nota',) if r['precisao'] != 'cidade' else ()):
            if any(not (r.get(c) or {}).get(l) for l in LG): erro.append((s, f'falta {c} em alguma língua'))
        x, y = r.get('lon'), r.get('lat')
        if (x is None) != (y is None): erro.append((s, 'coordenada pela metade')); continue
        if x is None:
            if r['precisao'] in ('cidade', 'regiao'): erro.append((s, 'sem coordenada'))
            continue
        if r['precisao'] in ('pais', 'desconhecido'): erro.append((s, 'não pode ter ponto com esta precisão')); continue
        if not (-180 <= x <= 180 and -90 <= y <= 90): erro.append((s, f'coordenada impossível {x},{y}')); continue
        d = G.no_pais(r['pais'], x, y); q = G.de_quem(x, y) if d else None
        # 25 km de folga: cidade de costa ou de fronteira no contorno simplificado; mais perto que isso, dentro do vizinho, também passa
        if d > 25 and s not in CONFERIDO: erro.append((s, f'ponto {x},{y} a {d:.0f} km de {r["pais"]}' + (f', dentro de {q}' if q else ', no mar')))
    return erro

def le_api():
    its = {}
    for lg, loc in G.LOC.items():
        its[lg] = []; o = 0
        while True:
            r = G.GT.api(f'/collections/{COL}/items/live?cmsLocaleId={loc}&limit=100&offset={o}'); its[lg] += r['items']; o += 100
            if o >= r['pagination']['total']: break
            time.sleep(1.1)
    return its

def anos(f):
    """'1880–1930', 'nascido em 1955'...: última parte do kicker do card; na falta, os dados para o Google"""
    if f.get('slug') in ('kintup', 'abdullah-susi'): return ''  # 24/12: anos de vida desconhecidos; o kicker traz os anos da viagem. A morte de Susi vem da ficha
    k = [z.strip() for z in (f.get('kicker-do-card') or '').split('·')]
    if len(k) > 1 and re.search(r'\d', k[-1]): return k[-1]
    b = html.unescape(f.get('corpo') or ''); a, m = (re.search(rf'"{c}"\s*:\s*"(-?\d{{3,4}})', b) for c in ('birthDate', 'deathDate'))
    if a: return a[1] + ('–' + m[1] if m else '')
    v = re.search(r"dw-fact-l[^>]*>(?:Vida|Life|Vie)</div>\s*<div[^>]*>(.*?)</div>", f.get('corpo') or '', re.S); y = re.findall(r'(?:\b[cv]\. )?\b\d{4}\b', G.tx(v[1])) if v else []
    return (y[0] + '–' + y[-1]) if len(y) > 1 else ''

CRED = r'(?i)\b(?:fotos?|photos?|photograph\w*|fotograf\w*|photographie|imagem|image|imagen|dom[ií]nio p[uú]blico|dominio p[uú]blico|public domain|domaine public|CC0|CC BY|cr[eé]dit\w*|acervo|archivo|arquivo|courtesy|cortesia|cortes[ií]a|avec l’aimable|wikimedia|NASA)\b'
def foto(f):
    """retrato: a primeira figura da ficha que já esteja no Worker (v1/leves), com o crédito da legenda; sem crédito, sem foto"""
    for fg in re.findall(r'<figure.*?</figure>', f.get('corpo') or '', re.S)[:1]:
        c = re.search(r'<figcaption.*?</figcaption>', fg, re.S)
        if not c: return None
        fr = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý])', G.tx(c[0])); i = next((i for i, z in enumerate(fr) if re.search(CRED, z)), None)
        if i is None: return None
        cand = [m for m in re.findall(r'v1/(leves(?:-h)?/[^"\'\s]+?\.webp)', fg)]
        u = (f.get('foto-principal') or {}).get('url') or ''
        if u: cand.append('leves/' + re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', urllib.parse.unquote(u.split('?')[0].split('/')[-1]))) + '-960.webp')
        for a in cand:
            for t in ('-480', '-960', '-800', '-1600'):
                q = re.sub(r'-(?:480|800|960|1600|2400)\.webp$', t + '.webp', a)
                if os.path.exists('v1/' + q): return q, G.corta(' '.join(fr[i:]), 200)
    return None

# ---------- v2: ficha, lugares da vida e teses ----------
CERCA = {'pt': 'cerca de {}', 'en': 'about {}', 'es': 'hacia {}', 'fr': 'vers {}'}; AC = {'pt': '{} a.C.', 'en': '{} BC', 'es': '{} a. C.', 'fr': '{} av. J.-C.'}
def ano(v, aprox, l):
    if v in (None, ''): return ''
    if isinstance(v, dict): return v.get(l) or ''
    t = AC[l].format(-int(v)) if re.fullmatch(r'-\d+', str(v)) else str(v)
    return CERCA[l].format(t) if aprox and re.match(r'\d', t) else t
def datas(f):
    """(nascimento, morte) como o perfil dá aos dados do Google: '1874-02-15', '1898', '-0194' ou None"""
    b = html.unescape(f.get('corpo') or ''); return [(lambda m: m and m[1])(re.search(rf'"{c}"\s*:\s*"(-?\d{{3,4}}(?:-\d\d(?:-\d\d)?)?)"', b)) for c in ('birthDate', 'deathDate')]
def do_kicker(k):
    """'c. 1737–1782' -> [(1737, True), (1782, False)]; na falta, None"""
    if re.search(r'C\.|BC', k): return None, None
    p = k.split('–'); o = []
    for z in (p + [''])[:2]:
        m = re.fullmatch(r'\s*(c\. |v\. |vers )?(\d{3,4})\s*', z); o.append((int(m[2]), bool(m[1])) if m else None)
    return o if len(p) == 2 else (None, None)
def idade(n, m):
    if not (n and m and len(n) == len(m) == 10) or '-' in (n[0], m[0]): return None
    return int(m[:4]) - int(n[:4]) - (m[5:] < n[5:])
def le_fichas(pasta, avisos):
    o = {}
    for a in ('fichas', 'vida', 'teses'):
        try: o[a] = G.J(f'{pasta}/{a}.json'); assert isinstance(o[a], dict)
        except FileNotFoundError: o[a] = {}; avisos.append(f'{a}.json ainda não existe')
        except Exception as e: o[a] = {}; avisos.append(f'{a}.json com erro, ignorado: {e}')
        o[a] = {k: v for k, v in o[a].items() if not k.startswith('_')}
    t4 = lambda v: isinstance(v, dict) and all(isinstance(v.get(l), str) and v[l].strip() for l in LG)
    ok = lambda z: isinstance(z, dict) and isinstance(z.get('lon'), (int, float)) and isinstance(z.get('lat'), (int, float)) and abs(z['lon']) <= 180 and abs(z['lat']) <= 90
    for a, cs in (('vida', ('nome', 'data', 'texto')), ('teses', ('titulo', 'tese', 'defensores', 'maioria'))):
        for s, l in list(o[a].items()):
            bom = []
            for z in l if isinstance(l, list) else []:
                falta = [c for c in cs if not t4(z.get(c))] if ok(z) else ['coordenada']
                if a == 'teses' and not falta and len({f.get('lado') for f in z.get('fontes') or [] if f.get('u')}) < 2: falta = ['fontes dos dois lados']
                if falta: avisos.append(f'{a} de {s}: fora, falta {", ".join(falta)}')
                else: bom.append(z)
            o[a][s] = bom
    return o
def fontes(z):
    v = z.get('fontes') or z.get('fonte') or []
    v = v if isinstance(v, list) else [v]
    return [[f.get('t') or f.get('titulo') or f['u'], f.get('u') or f.get('url') or ''] + ([f['lado']] if f.get('lado') else []) if isinstance(f, dict) else [re.sub(r'^https?://(?:www\.)?([^/]+).*', r'\1', f), f] if str(f).startswith('http') else [str(f), ''] for f in v if f]
def quem_passou(F, por, no_mapa):
    """{guia: [[explorador, motivo {4}]]} e {camada:ficha: ...}: campo 'lugares por onde passou' do perfil e lugares da vida a menos de 30 km"""
    ids = G.J('ferramentas/guias/ids.json'); quem = collections.defaultdict(dict); pts = []
    for s in no_mapa:
        for i in por['pt'][s].get('lugares-por-onde-passou') or []:
            if i in ids: quem['A:' + ids[i]].setdefault(s, None)
        pts += [(s, z) for z in F['vida'].get(s, [])]
    if pts:
        alvo = [('A:' + g['s'], g['x'], g['y']) for g in G.J('v1/mapa-aventura/guias/guias-1-pt.json')['g']] + [(k + ':' + G.slug(p['n']), p['x'], p['y']) for k, p in G.fichas()]
        for a, x, y in alvo:
            for s, z in pts:
                if abs(z['lat'] - y) < .5 and G.km(x, y, z['lon'], z['lat']) < 30 and not quem[a].get(s): quem[a][s] = z
    return {a: v for a, v in quem.items() if v}

def main():
    doc = G.J(AQUI + 'nascimentos.json')['itens']; erro = conferir(doc)
    if '--conferir' in sys.argv:
        print(len(doc), 'registros |', dict(collections.Counter(r['precisao'] for r in doc)), '|', dict(collections.Counter(r['confirmacao'] for r in doc))); [print('ERRO', *e) for e in erro]; sys.exit(bool(erro))
    ruim = {e[0] for e in erro}; nasc = {r['slug']: r for r in doc}; loc = arg('--local'); saida = arg('--saida') or 'v1/mapa-aventura/exploradores'
    its = G.J(loc) if loc else le_api()
    por = {l: {i['fieldData']['slug']: i['fieldData'] for i in its[l] if not i.get('isDraft') and not i.get('isArchived')} for l in LG}
    ci = {c[2]: i for i, c in enumerate(COR)}; semreg = sorted(s for s in por['pt'] if s not in nasc); fora = sorted(s for s in nasc if s not in por['pt']); log = []; conta = collections.Counter(); mudou = []; avisos = []; F = le_fichas(arg('--fichas') or AQUI + 'fichas', avisos)
    for s in list(por['pt']):
        c = por['pt'][s].get('categoria-principal') or ''
        if c not in ci: log.append(f'  {s}: categoria nova no CMS ({c}), sem cor em cores.json; perfil fora do mapa'); [por[l].pop(s, None) for l in LG]
    os.makedirs(saida, exist_ok=True)
    no_mapa = [s for s in sorted(por['pt']) if s in nasc and s not in ruim and nasc[s]['lon'] is not None]; quem = quem_passou(F, por, no_mapa)
    for i, l in enumerate(LG):
        o = {'v': N, 'cats': [[c[0], c[4][i], c[3]] for c in COR], 'e': [], 'sem': []}
        for s, f0 in sorted(por['pt'].items()):
            r = nasc.get(s)
            if not r or s in ruim: continue
            f = por[l].get(s) or f0; c = ci[f0.get('categoria-principal') or '']
            if l != 'pt' and s not in por[l]: log.append(f'  {s}: sem versão {l}; usei a portuguesa')
            q = {'s': s, 'n': (f.get('name') or s).strip(), 'c': c, 'k': anos(f), 'fr': r['frase'][l], 'l': r['lugar'][l]}
            if r.get('nota'): q['nt'] = r['nota'][l]
            if r['lon'] is None:  # sem ponto: a página lista o nome e a frase, o mapa não
                o['sem'].append(q); conta['sem ponto'] += l == 'pt'; continue
            q.update(x=round(r['lon'], 3), y=round(r['lat'], 3), t=G.corta(G.tx(f.get('resumo') or ''), 220))
            if r['precisao'] != 'cidade': q['p'] = r['precisao'][0]  # r = região, d = disputado
            elif r.get('ponto') == 'aproximado': q['p'] = 'a'  # a = lugar certo, ponto posto à mão: o card diz que é aproximado
            ft = foto(f)
            if ft: q['f'], q['fc'] = ft
            elif l == 'pt': conta['sem retrato leve com crédito'] += 1; log.append(f'  {s}: sem retrato leve com crédito')
            if not q['k'] and l == 'pt': log.append(f'  {s}: sem anos no kicker nem nos dados para o Google')
            o['e'].append({k: v for k, v in q.items() if v not in ('', None)})
        c = f'{saida}/exploradores-{N}-{l}.json'
        try: velho = G.J(c)
        except FileNotFoundError: velho = None
        if velho and len(o['e']) < .9 * len(velho['e']): sys.exit(f"{len(o['e'])} exploradores contra {len(velho['e'])} de antes: não publicado")
        def grava(c, o):
            t = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
            if not os.path.exists(c) or open(c, encoding='utf-8').read() != t: open(c, 'w', encoding='utf-8').write(t); mudou.append(os.path.basename(c))
        grava(c, o)
        # v2 (mapa v99)
        o2 = dict(o, v=2, e=[], q={}); vd = {'v': 2, 'v_': {}, 't': {}}
        for q in o['e']:
            s = q['s']; q = dict(q); fi = F['fichas'].get(s) or {}; nap = fi.get('nasc_aprox', fi.get('aprox')); mo = fi.get('morte') or {}; dn, dm = datas(por['pt'][s]); kn, km_ = do_kicker(anos(por['pt'][s]))
            q['na'] = ano(fi.get('nasc_ano'), nap, l) or (ano(*kn, l) if kn else ano(dn and (str(int(dn)) if dn[0] == '-' else dn[:4]), False, l))
            q['ma'] = '' if fi.get('vivo') else ano(mo.get('ano'), mo.get('aprox'), l) or (ano(*km_, l) if km_ else (lambda z: z[1].strip() if len(z) == 2 and not re.search(r'C\.|BC', z[1]) else '')((q.get('k') or '').split('–')))
            lu, pa = ((mo.get(c) or {}).get(l) or '' for c in ('lugar', 'pais')); q['ml'] = lu + (', ' + pa if lu and pa and pa.lower() not in lu.lower() else pa if not lu else '')
            certo = not nap and not mo.get('aprox') and not fi.get('vivo') and not (kn and kn[1]) and not (km_ and km_[1]) and (not fi.get('nasc_ano') or str(fi['nasc_ano']) == (dn or '')[:4]) and (not mo.get('ano') or str(mo['ano']) == (dm or '')[:4])
            i_ = idade(dn, dm) if certo else None
            if i_ is not None and 5 < i_ < 115: q['id'] = i_
            q['ft'] = (fi.get('feito') or {}).get(l) or ''; q['nv'] = len(F['vida'].get(s, [])); q['nq'] = len(F['teses'].get(s, []))
            g = [t for t in (2400, 1600) if q.get('f') and os.path.exists('v1/' + re.sub(r'-\d+\.webp$', f'-{t}.webp', q['f']))]
            if g: q['fg'] = 1600 if 1600 in g else g[0]
            o2['e'].append({k: v for k, v in q.items() if v not in ('', None) and not (k in ('nv', 'nq') and not v)})
        pos = {q['s']: i for i, q in enumerate(o2['e'])}
        o2['q'] = {a: sorted([[pos[s]] + ([z['data'][l]] if z else []) for s, z in v.items() if s in pos], key=lambda z: z[0]) for a, v in sorted(quem.items())}
        vd['v_'] = {s: [[round(z['lon'], 3), round(z['lat'], 3), z['nome'][l], z['data'][l], z['texto'][l], fontes(z)] for z in v] for s, v in sorted(F['vida'].items()) if v and s in pos}
        vd['t'] = {s: [[round(z['lon'], 3), round(z['lat'], 3), z['titulo'][l], z['tese'][l], z['defensores'][l], z['maioria'][l], fontes(z), {'rejeitada pela maioria': 'r', 'em debate': 'd', 'provável': 'p'}.get(z.get('peso'), 'd')] for z in v] for s, v in sorted(F['teses'].items()) if v and s in pos}
        vd['vi'] = vd.pop('v_'); grava(f'{saida}/exploradores-2-{l}.json', o2); grava(f'{saida}/exploradores-vida-2-{l}.json', vd)
    vivos = [nasc[s] for s in por['pt'] if s in nasc]
    cab = [f"publicados {len(por['pt'])} | no mapa {len(o['e'])} | sem ponto {len(o['sem'])} | SEM REGISTRO {len(semreg)}", 'por precisão: ' + str(dict(collections.Counter(r['precisao'] for r in vivos))),
           'por confirmação: ' + str(dict(collections.Counter(r['confirmacao'] for r in vivos))), 'por categoria: ' + ', '.join(f"{COR[c][4][0]} {n}" for c, n in collections.Counter(e['c'] for e in o['e'] + o['sem']).most_common()), str(dict(conta))]
    txt = cab + ['SEM REGISTRO em nascimentos.json (incluir, ver LEIA.md):'] + ['  ' + s for s in semreg] + ['ERROS de conferência (fora do mapa):'] + [f'  {a}: {b}' for a, b in erro] + ['registro pronto, perfil ainda não publicado:'] + ['  ' + s for s in fora] + ['atenção:'] + sorted(set(log)) + ['fichas, lugares da vida e teses:', f"  com ficha {len(F['fichas'])} | com lugares {len(F['vida'])} | com teses {len(F['teses'])}"] + ['  ' + z for z in avisos]
    open((saida if loc else AQUI.rstrip('/')) + '/exploradores-log.txt', 'w', encoding='utf-8').write('\n'.join(txt) + '\n'); print('\n'.join(cab)); print('mudou:', mudou or 'nada')
    for s in semreg: print(f'::warning::Explorador sem lugar de nascimento: {s}')
if __name__ == '__main__': main()
