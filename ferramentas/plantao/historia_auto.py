# Plantão WAS: notas de História automáticas (21/12/2026, chat "WAS Inicial 64", pedido do Alberto:
# "História automática pelo Neste dia e pela Linha do tempo, 'Há X anos', link interno").
# Lê só dados da própria WAS (v1/neste-dia/neste-dia-dados.json e v1/linha-do-tempo/), já revisados,
# e grava em v1/plantao/notas.json até 3 notas "Há X anos" do dia de hoje (horário de Brasília).
# Idempotente: rodar de novo no mesmo dia não duplica. Apaga as notas automáticas (id "ha-") com mais de 10 dias.
# Não repete efeméride que já tenha nota de História feita à mão (mesmo ano no id, ex.: h-challenger-1872).
# Foto: a cópia leve do Neste dia (v1/leves-c/<chave>-480/960.webp) é copiada para v1/plantao/img/<id>-*.webp.
# Uso: python3 ferramentas/plantao/historia_auto.py [AAAA-MM-DD]
# Desfazer: tirar o passo "História automática" de .github/workflows/plantao.yml (as notas "ha-" somem em 10 dias).
import json, os, sys, shutil, struct, datetime as dt
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V = os.path.join(RAIZ, 'v1')
P = os.path.join(V, 'plantao/notas.json')
SP = dt.timezone(dt.timedelta(hours=-3))
hoje = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(SP).date()
MAX, GUARDA = 3, 10

def fnv(s):  # FNV-1a 32 sobre unidades UTF-16 (igual ao JS das páginas)
    h = 0x811c9dc5; b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h = ((h ^ struct.unpack('<H', b[i:i+2])[0]) * 0x01000193) & 0xffffffff
    return '%08x' % h
def fnv8(s):  # FNV-1a 32 sobre bytes UTF-8: chave do linha-do-tempo-fr.json (o Neste dia usa UTF-16, acima). 25/12/2026: antes o robô usava UTF-16 nos dois e o título saía em inglês na página francesa
    h = 0x811c9dc5
    for b in s.encode('utf-8'): h = ((h ^ b) * 0x01000193) & 0xffffffff
    return '%08x' % h
def lvck(f):  # chave das fotos leves (mesma regra de neste-dia-1.1.6.js / ferramentas/fotos-leves/commons.py)
    import re, urllib.parse
    try: f = urllib.parse.unquote(f)
    except Exception: pass
    f = f.replace(' ', '_'); h = 5381
    for ch in [ord(c) for c in f]:
        h = ((h * 33) ^ ch) & 0xffffffff
    return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', f))[:60] + '-' + format(h, 'x')

ND = json.load(open(os.path.join(V, 'neste-dia/neste-dia-dados.json')))['fatos']
NDFR = json.load(open(os.path.join(V, 'neste-dia/neste-dia-fr.json')))['t']
LT = json.load(open(os.path.join(V, 'linha-do-tempo/linha-do-tempo-dados.json')))['itens']
LTD = json.load(open(os.path.join(V, 'linha-do-tempo/linha-do-tempo-detalhes.json')))['det']
LTFR = dict(json.load(open(os.path.join(V, 'linha-do-tempo/linha-do-tempo-fr.json')))['t'])
try: LVC = set(json.load(open(os.path.join(V, 'leves-c/indice.json'))))
except Exception: LVC = set()

md = hoje.strftime('%m-%d')
LTD_DIA = {}
for it in LT:
    d = it.get('d') or ''
    if d[5:] == md and d[:1] != '-': LTD_DIA[int(d[:4])] = it

PESO = {'exped': 3, 'descob': 3, 'espaco': 3, 'voo': 3, 'cume': 3, 'naufragio': 3, 'vulcao': 3,
        'parque': 2, 'natureza': 2, 'marco': 2, 'nasc': 1, 'morte': 1}
cands = []
for f in ND:
    if f['d'] != md or f['y'] <= 0: continue
    X = hoje.year - f['y']
    if X <= 0: continue
    lt = LTD_DIA.get(f['y'])
    if lt and lt['t'][0][:25].lower() != f['t'][0][:25].lower():
        # ano igual, fato diferente: só aproveita o item se o texto bater em parte
        if not any(w in f['t'][0] for w in lt['t'][0].split()[:6] if len(w) > 5): lt = None
    # 28/12/2026 (regra do Alberto, 10h38): "Nunca vamos deixar nada sem imagem". Fato sem foto livre pronta não vira nota.
    _p = f.get('p') or {}; _k = lvck(_p['f']) if _p.get('f') else None
    if not (_k and _k in LVC and os.path.exists(os.path.join(V, f'leves-c/{_k}-960.webp'))): continue
    s = PESO.get(f['k'], 2) + (3 if X % 50 == 0 else 2 if X % 25 == 0 else 1 if X % 10 == 0 else 0) + (lt['imp'] if lt else 0) * 0.5
    cands.append((s, f, lt, X))
cands.sort(key=lambda c: (-c[0], c[1]['y']))

MES = {'pt': ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'],
       'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
       'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
       'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']}
def data_ext(lg, y):
    d, m = hoje.day, MES[lg][hoje.month - 1]
    return {'pt': f'{d} de {m} de {y}', 'en': f'{d} {m} {y}', 'es': f'{d} de {m} de {y}', 'fr': f'{"1er" if d == 1 else d} {m} {y}'}[lg]
def ha(lg, X):
    return {'pt': f'Há {X} ano' if X == 1 else f'Há {X} anos', 'en': f'{X} year ago' if X == 1 else f'{X} years ago',
            'es': f'Hace {X} año' if X == 1 else f'Hace {X} años', 'fr': f'Il y a {X} an' if X == 1 else f'Il y a {X} ans'}[lg]
MAIS = {'pt': ['Mais fatos deste dia em Neste dia na aventura, da WAS.', 'Este fato está na Linha do tempo da aventura e das descobertas, da WAS.'],
        'en': ['More events from this day in On this day in adventure, by WAS.', 'This event is on the Timeline of adventure and discovery, by WAS.'],
        'es': ['Más hechos de este día en Este día en la aventura, de la WAS.', 'Este hecho está en la Línea del tiempo de la aventura y los descubrimientos, de la WAS.'],
        'fr': ['D’autres faits de ce jour dans « Ce jour-là dans l’aventure », de la WAS.', 'Ce fait figure dans la « Chronologie de l’aventure et des découvertes » de la WAS.']}
SEP = {'pt': ': ', 'en': ': ', 'es': ': ', 'fr': ' : '}
IDX = {'pt': 0, 'en': 1, 'es': 2}
def tr(arr, lg, frmap, chave=fnv):
    if lg == 'fr': return frmap.get(chave(arr[0])) or ''  # sem francês: vazio (nunca inglês na página francesa)
    return arr[IDX[lg]]
def frase1(s):
    import re
    s = s.strip()
    for m in re.finditer(r'\. (?=[A-ZÀ-Ý«“"])', s):
        ant = s[:m.start()].split()[-1] if s[:m.start()].split() else ''
        if len(ant) > 3 or ant.isdigit(): return s[:m.start()]
    return s.rstrip('.')
def corta(ps, lim=120):
    out, n = [], 0
    for p in ps:
        w = p.split()
        if n + len(w) > lim:
            if out: break
            p = ' '.join(w[:lim]) + '…'; w = p.split()
        out.append(p); n += len(w)
    return out

d = json.load(open(P))
notas = d['notas']
limite = hoje - dt.timedelta(days=GUARDA)
notas = [n for n in notas if not (n['id'].startswith('ha-') and dt.date.fromisoformat(n['id'][3:13]) < limite)]
manuais = {n['id'].rsplit('-', 1)[-1] for n in notas if n.get('cat') == 'historia' and not n['id'].startswith('ha-')}
ja = {n['id'] for n in notas}
novas = []
for s, f, lt, X in cands:
    if len(novas) >= MAX: break
    if str(f['y']) in manuais: continue
    if s < 2 and novas: continue
    nid = f'ha-{hoje.isoformat()}-{f["y"]}'
    t = {}
    for lg in ('pt', 'en', 'es', 'fr'):
        txt = tr(f['t'], lg, NDFR) or f['t'][1]
        tit = tr(lt['t'], lg, LTFR, fnv8) if lt else ''
        if not tit or tit.endswith('…'): tit = frase1(txt)
        ps = [data_ext(lg, f['y']) + '. ' + txt]
        det = LTD.get(lt['id'], {}).get('x') if lt else None
        if det and det[0][:40] not in f['t'][0]:
            dx = LTFR.get(fnv8(det[0])) if lg == 'fr' else det[IDX[lg]]
            if dx: ps.append(dx)
        ps.append(MAIS[lg][1 if lt else 0])
        t[lg] = {'titulo': ha(lg, X) + SEP[lg] + tit.rstrip('.'), 'resumo': corta(ps)}
    n = {'id': nid, 'cat': 'historia', 'auto': 1,
         'fonte': 'WAS · ' + ('Linha do tempo' if lt else 'Neste dia'),
         'link': f'/#lt-{lt["id"]}' if lt else f'/on-this-day#{md}-{f["y"]}',
         'int': 'lt' if lt else 'nd', 'lic': 'com', 'lang_fonte': 'pt',
         'data': f'{hoje.isoformat()}T03:{5 + len(novas):02d}:00+00:00', 't': t}
    p = f.get('p') or {}
    k = lvck(p['f']) if p.get('f') else None
    if k and k in LVC and os.path.exists(os.path.join(V, f'leves-c/{k}-960.webp')):
        os.makedirs(os.path.join(V, 'plantao/img'), exist_ok=True)
        for w in (480, 960):
            src = os.path.join(V, f'leves-c/{k}-{w}.webp'); dst = os.path.join(V, f'plantao/img/{nid}-{w}.webp')
            if os.path.exists(src) and not os.path.exists(dst): shutil.copyfile(src, dst)
        n['img'] = nid
        n['img_credito'] = ' · '.join(x for x in (p.get('a'), p.get('c'), 'Wikimedia Commons') if x)
        for lg in t: t[lg]['alt'] = t[lg]['titulo']
    novas.append(n)

mudou = False
for n in novas:
    if n['id'] in ja:
        velho = next(x for x in notas if x['id'] == n['id'])
        if not n.get('img') and velho.get('img'):  # 28/12: foto posta à mão não se perde
            for c in ('img', 'img_src', 'img_credito', 'img_ilustr'):
                if c in velho: n[c] = velho[c]
            for lg in n['t']:
                if velho['t'].get(lg, {}).get('alt'): n['t'][lg]['alt'] = velho['t'][lg]['alt']
        if 'foco' in velho: n['foco'] = velho['foco']  # 25/12: o foco da foto vem de foco.py
        if velho != n: notas = [n if x['id'] == n['id'] else x for x in notas]; mudou = True
    else: notas.append(n); mudou = True
if len(notas) != len(d['notas']): mudou = True
# apaga fotos de notas automáticas que saíram
vivos = {n['id'] for n in notas}
pasta = os.path.join(V, 'plantao/img')
for fn in os.listdir(pasta) if os.path.isdir(pasta) else []:
    if fn.startswith('ha-') and fn.rsplit('-', 1)[0] not in vivos: os.remove(os.path.join(pasta, fn)); mudou = True
if mudou:
    notas.sort(key=lambda x: x['data'], reverse=True)
    d['notas'] = notas
    d['atualizado'] = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M+00:00')
    json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print(hoje, 'candidatos', len(cands), 'notas automáticas', [(n['id'], n['t']['pt']['titulo'], n.get('img')) for n in novas], 'mudou' if mudou else 'sem mudança')
