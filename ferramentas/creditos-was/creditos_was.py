"""Põe "/WAS" no crédito das fotos dos autores da casa, nos campos de texto do CMS (24/12/2026, WAS Inicial 75). Molde: ferramentas/trafego/otimiza_corpos.py.
Uso: python3 ferramentas/creditos-was/creditos_was.py teste|gravar   (roda no GitHub Actions: creditos-was.yml)
Ambiente: WEBFLOW_TOKEN_CMS; COLECOES (ids com vírgula; vazio = todas); LIMITE (itens-língua a gravar);
          PADRONIZAR=sim ("Nome / WAS" e "Nome / World Adventure Society" viram "Nome/WAS"); OUTRA=somar ("Nome / Rota Polar" vira "Nome/WAS / Rota Polar").
teste: só lê; guarda o valor de antes e o relatório. gravar: relê cada item, pula o que mudou no meio do caminho, grava e confere. Não publica nada.
Backup: backup-webflow/creditos-was-<data>-<hora>/<coleção>.json.gz, [{id, loc, campo, valor}]. Desfazer: python3 .../creditos_was.py desfazer <pasta do backup>."""
import glob, gzip, json, os, re, sys, time, urllib.error, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regra import CLASSES, aplica
SITE = '5c8fb586e1e6032286bcf1ef'
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', '')
# campos onde o nome é nome (ou texto de busca), nunca crédito
FORA = {'name', 'slug', 'titulo-seo', 'descricao-seo', 'nome-completo', 'autor-es', 'indicado-por'}
# campos que são só o crédito: valem mesmo sem o rótulo "Foto:"
CRU = re.compile(r'^credito-da-foto|^credito-da-capa$|^copyright$')

def api(metodo, caminho, corpo=None):
    for t in range(6):
        q = urllib.request.Request('https://api.webflow.com/v2' + caminho, method=metodo,
            data=json.dumps(corpo).encode() if corpo is not None else None,
            headers={'Authorization': 'Bearer ' + TOK, 'accept': 'application/json', 'content-type': 'application/json'})
        try:
            with urllib.request.urlopen(q, timeout=120) as r: return json.loads(r.read() or b'{}')
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500: time.sleep(10 * (t + 1)); continue
            raise SystemExit(f'{metodo} {caminho}: HTTP {e.code} {e.read()[:400]}')
        except (urllib.error.URLError, TimeoutError): time.sleep(10 * (t + 1))
    raise SystemExit('muitas tentativas: ' + caminho)

def trata(fd, padronizar=False, outra=False):
    """Campos de um item -> (campos novos, [(campo, achado)])."""
    novo, ach = {}, []
    for campo, v in fd.items():
        if campo in FORA or not isinstance(v, str) or not v: continue
        n, a = aplica(v, bool(CRU.match(campo)), padronizar, outra)
        ach += [(campo, x) for x in a]
        if n != v: novo[campo] = n
    return novo, ach

def relatorio(linhas, modo, opc, gravados, pulados):
    """linhas: [(coleção, língua, slug, campo, achado)] -> Markdown."""
    cont = {}
    for *_, x in linhas:
        for p in x['pessoas']: cont.setdefault(x['classe'], {}).setdefault(p, 0); cont[x['classe']][p] += 1
    s = [f'# Crédito "/WAS" no CMS: {modo}', '', f'Opções: {opc}. Itens-língua gravados: {gravados}. Pulados porque mudaram no meio: {pulados}.', '',
         'Um crédito com duas pessoas conta uma vez para cada uma.', '', '| classe | o que é | por pessoa |', '|---|---|---|']
    for c in CLASSES:
        if c in cont: s.append(f'| {c} | {CLASSES[c]} | ' + '; '.join(f'{p}: {q}' for p, q in sorted(cont[c].items())) + ' |')
    esc = lambda t: re.sub(r'\s+', ' ', t).replace('|', '/')
    s += ['', '## Trocas', '']
    s += [f'- {col} · {tag} · {slug} · {campo}\n  - antes: {esc(x["antes"])}\n  - depois: {esc(x["depois"])}' for col, tag, slug, campo, x in linhas if 'depois' in x]
    s += ['', '## Créditos que não mudaram (para olhar)', '']
    s += [f'- [{x["classe"]}] {col} · {tag} · {slug} · {campo}: {esc(x["antes"])}' for col, tag, slug, campo, x in linhas if 'depois' not in x and x['classe'] != 'texto']
    return '\n'.join(s) + '\n'

def grava(cid, mud, limite):
    """mud: [{id, cmsLocaleId, slug, antes, fieldData}]. Devolve (gravados, pulados)."""
    ok, pul = 0, 0
    for m in mud[:limite]:
        cam = f"/collections/{cid}/items/{m['id']}?cmsLocaleId={m['cmsLocaleId']}"
        agora = api('GET', cam).get('fieldData', {}); time.sleep(1.1)
        if any(agora.get(k) != v for k, v in m['antes'].items()): pul += 1; print('mudou no meio, pulado:', m['slug'], m['cmsLocaleId'], flush=True); continue
        api('PATCH', f'/collections/{cid}/items', {'items': [{'id': m['id'], 'cmsLocaleId': m['cmsLocaleId'], 'fieldData': m['fieldData']}]}); time.sleep(1.1)
        dep = api('GET', cam).get('fieldData', {}); time.sleep(1.1); ok += 1
        print('gravado', m['slug'], m['cmsLocaleId'], 'igual' if all(dep.get(k) == v for k, v in m['fieldData'].items()) else 'DIFERENTE: CONFERIR', flush=True)
    return ok, pul

def desfazer(pasta):
    """Devolve o valor do backup, só onde o campo ainda está como este programa deixou (opções iguais às da gravação)."""
    pad, out = os.environ.get('PADRONIZAR') == 'sim', os.environ.get('OUTRA') == 'somar'
    for arq in sorted(glob.glob(f'{pasta}/*.json.gz')):
        cid = os.path.basename(arq)[:-8]; por = {}
        with gzip.open(arq, 'rt', encoding='utf-8') as g:
            for r in json.load(g): por.setdefault((r['id'], r['loc']), {})[r['campo']] = r['valor']
        mud = [{'id': i, 'cmsLocaleId': l, 'slug': i, 'antes': trata(f, pad, out)[0], 'fieldData': f} for (i, l), f in por.items()]
        print(cid, 'devolvidos, pulados:', grava(cid, mud, len(mud)))

def main(modo):
    if modo not in ('teste', 'gravar'): raise SystemExit('modo: teste ou gravar')
    pad, out = os.environ.get('PADRONIZAR', 'nao') == 'sim', os.environ.get('OUTRA', 'manter') == 'somar'
    limite = int(os.environ.get('LIMITE') or 100000)
    bk = time.strftime('backup-webflow/creditos-was-%Y-%m-%d-%H%M'); os.makedirs(bk)
    site = api('GET', f'/sites/{SITE}')
    locs = [site['locales']['primary']] + site['locales'].get('secondary', [])
    locs = [(l['cmsLocaleId'], l.get('tag') or l.get('displayName')) for l in locs if l.get('cmsLocaleId')]
    if len(locs) != 4: print('ATENÇÃO: esperava 4 línguas, vieram', locs)
    nomes = {c['id']: c.get('slug') or c['id'] for c in api('GET', f'/sites/{SITE}/collections')['collections']}
    cols = [c.strip() for c in (os.environ.get('COLECOES') or '').split(',') if c.strip()] or list(nomes)
    linhas, gravados, pulados = [], 0, 0
    try:
        for cid in cols:
            mud, antes = [], []
            for lid, tag in locs:
                off = 0
                while True:
                    r = api('GET', f'/collections/{cid}/items?cmsLocaleId={lid}&limit=100&offset={off}')
                    for it in r.get('items', []):
                        fd = it.get('fieldData', {}); novo, ach = trata(fd, pad, out)
                        linhas += [(nomes.get(cid, cid), tag, fd.get('slug'), c, x) for c, x in ach]
                        if novo:
                            v = {k: fd[k] for k in novo}
                            mud.append({'id': it['id'], 'cmsLocaleId': lid, 'slug': fd.get('slug'), 'antes': v, 'fieldData': novo})
                            antes += [{'id': it['id'], 'loc': lid, 'campo': k, 'valor': x} for k, x in v.items()]
                    off += 100
                    if off >= r.get('pagination', {}).get('total', 0): break
                    time.sleep(1.1)
            if antes:  # o backup vai para o disco antes de qualquer gravação
                with gzip.open(f'{bk}/{cid}.json.gz', 'wt', encoding='utf-8') as g: json.dump(antes, g, ensure_ascii=False)
            if modo == 'gravar':
                g, p = grava(cid, mud, max(0, limite - gravados)); gravados += g; pulados += p
            print(nomes.get(cid, cid), 'itens-língua com troca:', len(mud), flush=True)
    finally:  # mesmo se cair no meio, o relatório do que já foi lido fica
        with open(f'{bk}/relatorio-{modo}.md', 'w', encoding='utf-8') as f:
            f.write(relatorio(linhas, modo, f'PADRONIZAR={"sim" if pad else "nao"}, OUTRA={"somar" if out else "manter"}', gravados, pulados))
    print('TOTAL trocas', sum('depois' in x for *_, x in linhas), 'gravados', gravados, 'pulados', pulados, 'modo', modo, 'pasta', bk)

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'desfazer': desfazer(sys.argv[2])
    else: main(sys.argv[1] if len(sys.argv) > 1 else 'teste')
