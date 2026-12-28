"""Grava itens do CMS do Webflow a partir de um arquivo JSON (20/12/2026, chat WAS Inicial 54).
Economiza tokens: corpos longos (destinos em 4 línguas) vão pelo GitHub Actions, não pelo chat.
Arquivo (ferramentas/cms/fila/<nome>.json): {"colecao": "<id>", "itens": [{"id": "...", "cmsLocaleId": "...", "fieldData": {...}}, ...]}
Uso: python3 gravar.py <arquivo> teste|gravar
- teste: lê cada item/locale atual e guarda o backup (não muda nada).
- gravar: guarda o backup e faz PATCH (até 50 por chamada). Itens ficam "prontos" (isDraft false); publicar SÓ o espelho depois.
Backup: backup-webflow/cms-gravar/<nome>-<HHMM>.json.gz. Desfazer: gravar o backup de volta com este mesmo script.
Fila RESERVADA (26/12/2026), para tirar dado pessoal sem expor o que sai: ferramentas/cms/RESERVADA.md."""
import gzip, json, os, sys, time, urllib.request, urllib.error
import reservada  # ao lado deste arquivo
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
d = json.load(open(arq)); col = d['colecao']
if d.get('tirar_do_ar'):  # 27/12/2026: fila {"colecao", "tirar_do_ar": [ids]}: tira do ar nas 4 linguas e deixa em rascunho (nada se apaga). So conta, nao guarda copia aqui: faca antes uma copia PARTICULAR.
    LINGUAS = ['64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f']
    ids = d['tirar_do_ar']; from collections import Counter
    def conta():
        c = Counter(); alvo = set(ids)
        for l in LINGUAS:
            o = 0
            while True:
                r = api('GET', f'/collections/{col}/items?cmsLocaleId={l}&limit=100&offset={o}'); time.sleep(1.1)
                for i in r['items']:
                    if i['id'] in alvo: c['rascunho' if i.get('isDraft') else 'no ar'] += 1
                o += 100
                if o >= r['pagination']['total']: break
        return dict(c)
    print('antes', conta(), flush=True)
    if modo == 'gravar':
        for l in LINGUAS:
            for i in range(0, len(ids), 50):
                lote = {'items': [{'id': x, 'cmsLocaleIds': [l]} for x in ids[i:i + 50]]}
                r = api('DELETE', f'/collections/{col}/items/live', lote, falta_ok=True)
                print('tirados', l[-4:], len(lote['items']), 'ja estavam fora' if r is None else 'ok', flush=True); time.sleep(1.5)
        print('conferido depois', conta(), flush=True)
    print('fim', modo, len(ids)); raise SystemExit(0)
itens = d['itens']
reservada.confere_formato(itens)  # fila mal montada para aqui, antes de ler o CMS
PESSOAIS = {'e-mail', 'email', 'e-mail-2', 'telefone', 'celular', 'whatsapp', 'endereco', 'data-de-nascimento', 'cpf', 'rg'}  # campos de pessoas: nunca entram na copia de seguranca
import re as _re
def pessoal(k):  # 26/12/2026: pega tambem telefone-para-informacoes, email-do-autor etc.
    k = k.lower().replace('_', '-')
    return k in PESSOAIS or any(p in ('email', 'telefone', 'celular', 'whatsapp', 'cpf', 'rg') for p in k.split('-')) or 'e-mail' in k
def limpa(k, v): return '(fora da copia: dado pessoal, o repositorio e publico)' if v and pessoal(k) else sem_email(v)  # 26/12/2026: so para o arquivo da copia
def sem_email(v):  # e-mail de terceiros no meio do texto nao entra na copia; o item fica fora da trava (NAO GRAVE) e se grava por outro caminho
    if not isinstance(v, str): return v
    return _re.sub(r'[\w.+-]+@(?!worldadventuresociety\.org)(?!\d+x\.)[\w-]+(?:\.[\w-]+)+', '(e-mail fora da copia)', v)
antes = []
for it in itens:
    r = api('GET', f"/collections/{col}/items/{it['id']}?cmsLocaleId={it['cmsLocaleId']}", falta_ok=True)
    if r is None: it['_novo'] = True; antes.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'novo': True}); print('falta a língua (será criada)', it['cmsLocaleId'], flush=True); time.sleep(1.1); continue
    fd = r.get('fieldData') or {}  # o texto verdadeiro fica so na memoria: as trocas sao feitas sobre ele
    antes.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': fd, 'isDraft': r.get('isDraft')})
    if it.get('reservadas'): print('lido (reservado)', it['id'], it['cmsLocaleId'], flush=True); time.sleep(1.1); continue  # sem tamanho: a diferenca entre antes e depois diria o tamanho do trecho
    print('lido', it['id'], it['cmsLocaleId'], 'corpo atual:', len((r.get('fieldData') or {}).get('corpo') or ''), flush=True)
    time.sleep(1.1)
ruins_res = reservada.aplica(itens, antes)  # poe o texto novo em it['fieldData'] e devolve as recusas; a copia desses itens sai mascarada logo abaixo
copia = [reservada.para_copia(it, a) for it, a in zip(itens, antes)]
os.makedirs('backup-webflow/cms-gravar', exist_ok=True)
nome = os.path.basename(arq).rsplit('.', 1)[0]
with gzip.open(f"backup-webflow/cms-gravar/{nome}-{time.strftime('%H%M')}.json.gz", 'wt', encoding='utf-8') as g: json.dump([dict(a, fieldData={k: limpa(k, v) for k, v in a['fieldData'].items()}) if 'fieldData' in a else a for a in copia], g, ensure_ascii=False)
ruins = ruins_res  # trava (24/12, chat 75): item com "trocas" (antes/depois) so grava se cada "antes" existir UMA vez no corpo atual; a troca e feita sobre o texto atual
MARCA = '{{EMAIL_ATUAL}}'  # 26/12/2026: a fila publica nao leva e-mail de terceiros; aqui a marca vira o e-mail que ja esta no mesmo campo do CMS. Exige antes_sha256 igual.
import hashlib as _hl
for it, bk in zip(itens, antes):
    for campo, v in list(it['fieldData'].items()):
        if not (isinstance(v, str) and MARCA in v): continue
        atual = (bk.get('fieldData') or {}).get(campo) or ''
        soma = _hl.sha256(json.dumps(atual or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        achados = {m for m in _re.findall(r'[\w.+-]+@(?!worldadventuresociety\.org)(?!\d+x\.)[\w-]+(?:\.[\w-]+)+', atual)}
        if soma != (it.get('antes_sha256') or {}).get(campo): ruins.append((it.get('slug'), it.get('lingua'), campo, 'texto atual diferente')); continue
        if len(achados) != 1: ruins.append((it.get('slug'), it.get('lingua'), campo, 'achei', len(achados), 'e-mails')); continue
        it['fieldData'][campo] = v.replace(MARCA, achados.pop())
for it, bk in zip(itens, antes):
    if not it.get('trocas') or bk.get('novo'): continue
    c = (bk.get('fieldData') or {}).get('corpo') or ''
    for t in it['trocas']:
        if c.count(t['antes']) != 1: ruins.append((it.get('slug'), it.get('lingua'), c.count(t['antes']), t['antes'][:70])); continue
        c = c.replace(t['antes'], t['depois'])
    it['fieldData']['corpo'] = c
if ruins: raise SystemExit('NADA FOI GRAVADO, o texto atual nao bate: ' + repr(ruins))
if modo == 'gravar':
    novos = [x for x in itens if x.get('_novo')]; velhos = [x for x in itens if not x.get('_novo')]
    if novos:  # 20/12: POST /collections/{id}/items com "id" CRIA ITEM NOVO (erro do chat 54). Crie a língua antes pelo MCP (create_collection_items com id) e rode de novo.
        raise SystemExit('faltam línguas: ' + ', '.join(x['cmsLocaleId'] for x in novos) + ' (crie pelo MCP com id e rode de novo)')
    for i in range(0, len(velhos), 50):
        lote = [{'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'isDraft': False, 'fieldData': x['fieldData']} for x in velhos[i:i + 50]]
        r = api('PATCH', f'/collections/{col}/items', {'items': lote})
        print('gravados', len(r.get('items', lote)), flush=True); time.sleep(1.5)
    for it in itens:
        r = api('GET', f"/collections/{col}/items/{it['id']}?cmsLocaleId={it['cmsLocaleId']}")
        ok = all(r['fieldData'].get(k) == v for k, v in it['fieldData'].items() if isinstance(v, str))
        if it.get('reservadas'): print('conferido (reservado)', it['cmsLocaleId'], 'igual' if ok else 'DIFERENTE', flush=True); time.sleep(1.1); continue
        print('conferido', it['cmsLocaleId'], 'igual' if ok else 'DIFERENTE', len(r['fieldData'].get('corpo') or ''), flush=True); time.sleep(1.1)
print('fim', modo, len(itens))
