"""Trava pelo texto anterior para a fila de "Uma foto, uma história" (25/12/2026).
O gravar.py só trava o campo "corpo"; esta coleção usa "historia". Por isso:
1) rode gravar.py <fila> teste (só lê e guarda o backup);
2) rode python3 confere_trava.py <fila> <backup .json.gz>;
3) só grave se a resposta for PODE GRAVAR.
Compara o texto de cada campo que vai mudar com o texto da exportação de 25/12 (antes_sha256).
Fila reservada (26/12, ferramentas/cms/RESERVADA.md): a cópia já vem com [RETIRADO] no lugar dos trechos e é comparada com mascarado_sha256."""
import gzip, hashlib, json, sys
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
fila = json.load(open(sys.argv[1])); bk = json.load(gzip.open(sys.argv[2], 'rt', encoding='utf-8'))
atual = {(x['id'], x['cmsLocaleId']): x for x in bk}
ruins = []
for it in fila['itens']:
    a = atual.get((it['id'], it['cmsLocaleId']))
    if not a or a.get('novo') or a.get('fieldData') is None: ruins.append((it['slug'], it['lingua'], 'item não lido')); continue
    for campo, soma in it.get('mascarado_sha256', {}).items():
        if h(a['fieldData'].get(campo) or None) != soma: ruins.append((it['slug'], it['lingua'], campo, 'reservado'))
    for campo, soma in (it.get('antes_sha256') or {} if it.get('reservadas') else it['antes_sha256']).items():
        v = a['fieldData'].get(campo)
        if isinstance(v, dict): v = {k: v.get(k) for k in ('fileId', 'alt')}
        if h(v or None) != soma: ruins.append((it['slug'], it['lingua'], campo))
if ruins:
    print('NÃO GRAVE, o texto atual não bate:'); [print(' ', *r) for r in ruins]; sys.exit(1)
print('PODE GRAVAR', len(fila['itens']), 'itens conferidos')
