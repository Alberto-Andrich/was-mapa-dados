"""Lote W75: os 3 JSON de endereço fixo que robôs e páginas usam (24/12/2026). NÃO FOI RODADO NO REPO: decisão de quem envia.
Por que não há versão nova deles: neste-dia-dados.json e linha-do-tempo-detalhes.json são reescritos por ferramentas/plantao/historia_auto.py e pelo workflow
"Fotos leves"; uma cópia com outro nome pararia de receber as notas novas. grupos.json tem o endereço fixo dentro de site-registrados-1.0.0.js.
Os lotes 1 e 2 mudaram os três no lugar (lote.py datas). Este programa faz o mesmo sobre o conteúdo ATUAL, só soma, e desfaz só o que somou.
Uso, na raiz, depois de publicar os perfis e de git pull:
  python3 -B ferramentas/exploradores/lote-w75/dados_vivos.py            só mostra o que mudaria
  python3 -B ferramentas/exploradores/lote-w75/dados_vivos.py aplicar
  python3 -B ferramentas/exploradores/lote-w75/dados_vivos.py desfazer"""
import json, os, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
J = lambda p: json.load(open(p, encoding='utf-8')); cfg = J(B + '/lote.json')
SL = {'arnarulunnguaq': 'arnarulunnguaq', 'dersu': 'dersu-uzala', 'barsauma': 'rabban-bar-sauma', 'hyecho': 'hyecho', 'baptista': 'pedro-joao-baptista', 'isabelgodin': 'isabel-godin-des-odonais', 'galwan': 'ghulam-rassul-galwan', 'chawla': 'kalpana-chawla'}
modo = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'
assert modo in ('mostrar', 'aplicar', 'desfazer')
FN, FL, FG = 'v1/neste-dia/neste-dia-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/links/grupos.json'
dn, dl, g = J(FN), J(FL), J(FG); U, NOME = '/explorers/kalpana-chawla', 'Kalpana Chawla'
nd = [f for f in dn['fatos'] if f['d'] == '02-01' and f['y'] == 2003 and 'Columbia' in f['t'][0]]; assert len(nd) == 1
for f, k, onde in ((nd[0], 3, 'Neste dia, 1/2/2003'), (dl['det']['n63'], 4, 'Linha do tempo, n63')):
    assert 'Columbia' in json.dumps(f, ensure_ascii=False)
    tem = [x for x in f['l'] if x['u'] == U]
    if modo == 'desfazer': f['l'] = [x for x in f['l'] if x['u'] != U]
    elif not tem: f['l'].insert(0, {'u': U, 'n': [NOME] * k})
    print(onde, '| já tinha' if tem else '| link novo', U)
for n, vs in cfg['variantes'].items():
    u = '/explorers/' + SL[n]; velho = g['v'].get(u, [])
    novo = [x for x in velho if x not in vs] if modo == 'desfazer' else list(dict.fromkeys(velho + vs))
    if novo: g['v'][u] = novo
    else: g['v'].pop(u, None)
    print('ligador', u, novo)
if modo != 'mostrar':
    for p, d in ((FN, dn), (FL, dl)): open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    open(FG, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + '\n')
print(modo)
