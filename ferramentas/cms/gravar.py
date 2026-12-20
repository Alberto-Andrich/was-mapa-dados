"""Grava itens do CMS do Webflow a partir de um arquivo JSON (20/12/2026, chat WAS Inicial 54).
Economiza tokens: corpos longos (destinos em 4 línguas) vão pelo GitHub Actions, não pelo chat.
Arquivo (ferramentas/cms/fila/<nome>.json): {"colecao": "<id>", "itens": [{"id": "...", "cmsLocaleId": "...", "fieldData": {...}}, ...]}
Uso: python3 gravar.py <arquivo> teste|gravar
- teste: lê cada item/locale atual e guarda o backup (não muda nada).
- gravar: guarda o backup e faz PATCH (até 50 por chamada). Itens ficam "prontos" (isDraft false); publicar SÓ o espelho depois.
Backup: backup-webflow/cms-gravar/<nome>-<HHMM>.json.gz. Desfazer: gravar o backup de volta com este mesmo script."""
import gzip, json, os, sys, time, urllib.request, urllib.error
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', '')
arq, modo = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'teste')

def api(metodo, caminho, corpo=None, falta_ok=False):
    for t in range(6):
        q = urllib.request.Request('https://api.webflow.com/v2' + caminho, method=metodo,
            data=json.dumps(corpo).encode() if corpo is not None else None,
            headers={'Authorization': 'Bearer ' + TOK, 'accept': 'application/json', 'content-type': 'application/json'})
        try:
            with urllib.request.urlopen(q, timeout=120) as r: return json.loads(r.read() or b'{}')
        except urllib.error.HTTPError as e:
            if e.code == 404 and falta_ok: return None
            if e.code == 429 or e.code >= 500: time.sleep(10 * (t + 1)); continue
            raise SystemExit(f'{metodo} {caminho}: HTTP {e.code} {e.read()[:600]}')
    raise SystemExit('muitas tentativas: ' + caminho)

if not TOK: raise SystemExit('falta o segredo WEBFLOW_TOKEN_CMS')
d = json.load(open(arq)); col = d['colecao']; itens = d['itens']
antes = []
for it in itens:
    r = api('GET', f"/collections/{col}/items/{it['id']}?cmsLocaleId={it['cmsLocaleId']}", falta_ok=True)
    if r is None: it['_novo'] = True; antes.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'novo': True}); print('falta a língua (será criada)', it['cmsLocaleId'], flush=True); time.sleep(1.1); continue
    antes.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': r.get('fieldData'), 'isDraft': r.get('isDraft')})
    print('lido', it['id'], it['cmsLocaleId'], 'corpo atual:', len((r.get('fieldData') or {}).get('corpo') or ''), flush=True)
    time.sleep(1.1)
os.makedirs('backup-webflow/cms-gravar', exist_ok=True)
nome = os.path.basename(arq).rsplit('.', 1)[0]
with gzip.open(f"backup-webflow/cms-gravar/{nome}-{time.strftime('%H%M')}.json.gz", 'wt', encoding='utf-8') as g: json.dump(antes, g, ensure_ascii=False)
if modo == 'gravar':
    novos = [x for x in itens if x.get('_novo')]; velhos = [x for x in itens if not x.get('_novo')]
    for x in novos:  # variante de língua de um item que já existe (mesmo formato do create com id do MCP)
        r = api('POST', f'/collections/{col}/items', {'items': [{'id': x['id'], 'cmsLocaleIds': [x['cmsLocaleId']], 'isDraft': False, 'fieldData': x['fieldData']}]})
        print('criada', x['cmsLocaleId'], str(r)[:200], flush=True); time.sleep(1.5)
    for i in range(0, len(velhos), 50):
        lote = [{'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'isDraft': False, 'fieldData': x['fieldData']} for x in velhos[i:i + 50]]
        r = api('PATCH', f'/collections/{col}/items', {'items': lote})
        print('gravados', len(r.get('items', lote)), flush=True); time.sleep(1.5)
    for it in itens:
        r = api('GET', f"/collections/{col}/items/{it['id']}?cmsLocaleId={it['cmsLocaleId']}")
        ok = all(r['fieldData'].get(k) == v for k, v in it['fieldData'].items() if isinstance(v, str))
        print('conferido', it['cmsLocaleId'], 'igual' if ok else 'DIFERENTE', len(r['fieldData'].get('corpo') or ''), flush=True); time.sleep(1.1)
print('fim', modo, len(itens))
