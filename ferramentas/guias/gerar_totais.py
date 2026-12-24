"""Números dos Guias de destino (24/12/2026): total, contagem por categoria, fotos dos cartões e guias além do 100º.
Não lê nenhuma página do Webflow: usa v1/busca/indice.json (já feito pela rotina da busca) e poucas chamadas à API (segredo WEBFLOW_TOKEN_CMS).
Uso: python3 ferramentas/guias/gerar_totais.py                  (rotina; sem o segredo, só o total e as fotos são refeitos, pelo índice)
     python3 ferramentas/guias/gerar_totais.py --fila arquivo   (à mão, sem API: usa a fila do CMS como se já estivesse gravada)
Saída em v1/guias/: totais-1.json, fotos-1.json, mais-pt-1.json, mais-en-1.json, mais-es-1.json, mais-fr-1.json. Guarda os pares id -> endereço em ferramentas/guias/ids.json."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = lambda *a: os.path.join(RAIZ, *a)
CAT, DEST = '6b1a5d8df97222441280ace6', '6b0837c81c01a8c7356ac72e'
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', '')
LIM = 100  # máximo de itens que uma lista do Webflow mostra

def le(c, padrao):
    try: return json.load(open(c, encoding='utf-8'))
    except FileNotFoundError: return padrao

def grava(c, o):
    novo = json.dumps(o, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    try:
        if open(c, encoding='utf-8').read() == novo: return False
    except FileNotFoundError: pass
    os.makedirs(os.path.dirname(c), exist_ok=True); open(c, 'w', encoding='utf-8').write(novo); return True

def api(cam):
    for t in range(5):
        try:
            q = urllib.request.Request('https://api.webflow.com/v2' + cam, headers={'Authorization': 'Bearer ' + TOK, 'accept': 'application/json'})
            with urllib.request.urlopen(q, timeout=60) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            if e.code != 429 and e.code < 500: raise
        except OSError: pass
        time.sleep(8 * (t + 1))
    raise RuntimeError('API sem resposta: ' + cam)

def fotos_e_nomes():
    fo, no, cdn = {}, {l: {} for l in ('pt', 'en', 'es', 'fr')}, {}
    for e in json.load(open(P('v1/busca/indice.json'), encoding='utf-8'))['itens']:
        m = re.fullmatch(r'/destinations/([a-z0-9-]+)', e['p'])
        if not m: continue
        s, i = m[1], e.get('i') or ''
        if '/v1/leves-h/' in i:  # guia sem Foto principal no CMS: a foto está no Worker
            f = i.split('/v1/leves-h/')[1]; leve = re.sub(r'-1600\.webp$', '-800.webp', f)
            fo[s] = leve if os.path.exists(P('v1/leves-h', leve)) else f
        else:  # com Foto principal: cópia leve do Worker (mesma regra de nome de ferramentas/fotos-leves); sem cópia, a original
            k = re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', urllib.parse.unquote(i.split('?')[0].split('/')[-1]))) + '-960.webp'
            cdn[s] = 'leves/' + k if os.path.exists(P('v1/leves', k)) else i
        for l in no: no[l][s] = ((e['l'].get(l) or [0, 0, ''])[2] or e['l']['pt'][2] or e['l']['pt'][0])
    return fo, no, cdn

def pela_api(ids):
    r = api(f'/collections/{DEST}/items/live?limit=1'); total = r['pagination']['total']
    cats = {}
    for c in api(f'/collections/{CAT}/items/live?limit=100')['items']:
        sl = []
        for g in c['fieldData'].get('guias') or []:
            if g not in ids:
                it = api(f'/collections/{DEST}/items/{g}/live'); time.sleep(1.1)
                ids[g] = it['fieldData']['slug'] if it else ''
            if ids[g]: sl.append(ids[g])  # guia fora do ar não conta
        cats[c['fieldData']['slug']] = sl
    return total, cats

def pela_fila(arq, ids):
    nomes = le(P('ferramentas/guias/categorias-ids.json'), {})
    return None, {nomes[i['id']]: [ids[g] for g in i['fieldData']['guias']] for i in json.load(open(arq))['itens'] if i['cmsLocaleId'] == '64deae2f4b5dc28b318084c2'}

def main():
    fo, no, cdn = fotos_e_nomes(); noindice = set(no['pt']); velho = le(P('v1/guias/totais-1.json'), {})
    ids = le(P('ferramentas/guias/ids.json'), {}); total, cats = None, None
    try:
        if '--fila' in sys.argv: total, cats = pela_fila(sys.argv[sys.argv.index('--fila') + 1], ids)
        elif TOK: total, cats = pela_api(ids)
    except Exception as e: print('API falhou, fico com o índice:', str(e)[:200])
    total = total or len(noindice)
    # travas: não publica número que despenca (site fora do ar, erro de leitura)
    if velho and total < 0.9 * velho['total']: sys.exit(f"total {total} contra {velho['total']}: não publicado")
    if cats is not None and velho and sum(map(len, cats.values())) < 0.7 * sum(velho['cats'].values()): sys.exit('categorias encolheram demais: não publicado')
    mudou = []
    if cats is not None:
        n = {c: len(v) for c, v in cats.items()}
        for l in no:
            mais = {c: sorted([[s, no[l].get(s) or no['pt'].get(s) or s] + ([cdn[s]] if s in cdn else []) for s in v], key=lambda x: x[0]) for c, v in cats.items() if len(v) > LIM}
            if grava(P(f'v1/guias/mais-{l}-1.json'), mais): mudou.append('mais-' + l)
        sem = sorted(noindice - {s for v in cats.values() for s in v}); print('sem categoria:', len(sem), ', '.join(sem))
    else: n = velho.get('cats', {})
    if grava(P('v1/guias/totais-1.json'), {'v': 1, 'total': total, 'cats': n}): mudou.append('totais')
    if grava(P('v1/guias/fotos-1.json'), fo): mudou.append('fotos')
    if grava(P('ferramentas/guias/ids.json'), ids): mudou.append('ids')
    print('total', total, '| no índice', len(noindice), '| categorias', n, '| mudou:', mudou or 'nada')
if __name__ == '__main__': main()
