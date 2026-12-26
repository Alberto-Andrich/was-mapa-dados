"""Fila privada (fora do repositório) -> ferramentas/cms/fila/respostas-1754-reservada.json, no modo reservado. Uso: python3 -B monta_reservada.py /tmp/fila-privada-2026-12-26.json
Prova: resultado igual ao da privada nos campos inteiros, e nenhum trecho retirado (nem a parte que só existia nele) na fila, na soma ou no aviso."""
import sys
from comum import *
sys.path.insert(0, R + 'ferramentas/cms')
import reservada
PRIV = json.load(open(sys.argv[1])); A = atual(); itens = []
for it in PRIV['itens']:
    c = A[it['slug'], it['lingua']][1]['corpo']; assert h(c) == it['antes_sha256']['corpo']
    trocas, masc = reservada.trechos(c, [(t['antes'], t['depois']) for t in it['trocas']])
    itens.append({k: it[k] for k in ('id', 'cmsLocaleId', 'slug', 'lingua')} | {'fieldData': {}, 'reservadas': {'corpo': trocas}, 'mascarado_sha256': {'corpo': masc}})
    certo = c
    for t in it['trocas']: certo = certo.replace(t['antes'], t['depois'])
    assert reservada.separa(c, trocas)[0] == certo
fila = {'colecao': PRIV['colecao'], 'aviso': 'Fila reservada (ferramentas/cms/RESERVADA.md): o que sai não aparece aqui. Gravar ANTES de respostas-1754-aventureiros.json. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': itens}
reservada.confere_formato(itens); txt = json.dumps(fila, ensure_ascii=False, indent=1)
solto = json.dumps(fila, ensure_ascii=False).replace('\\"', '"')
for it in PRIV['itens']:
    assert it['antes_sha256']['corpo'] not in solto
    for t in it['trocas']:
        assert t['antes'] not in solto and t['antes'].replace('"', '\\"') not in txt
        for tam in range(2, 5):  # todo grupo de 2 a 4 palavras que sai e não fica no texto novo
            p = t['antes'].split(' ')
            for g in {' '.join(p[i:i + tam]) for i in range(len(p) - tam + 1)}:
                if not any(g in x['depois'] or g in x['ate'] for y in itens for x in y['reservadas']['corpo']): assert g not in solto, 'trecho retirado na fila'
open(R + 'ferramentas/cms/fila/respostas-1754-reservada.json', 'w').write(txt)
print('reservada:', len(itens), 'itens,', sum(len(i['reservadas']['corpo']) for i in itens), 'trocas; resultado igual ao da privada')
