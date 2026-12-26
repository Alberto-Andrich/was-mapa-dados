#!/usr/bin/env python3
"""Decisões de 26/12/2026, 07h16. Só escreve nesta pasta. Uso, na raiz do repo:
  python3 -B ferramentas/decisoes-2026-12-26/filas/monta.py                          gera as 2 filas
  python3 -B ferramentas/decisoes-2026-12-26/filas/monta.py confere BACKUP.json.gz    lê o backup do modo teste e diz se PODE GRAVAR
Só grava campos curtos e a lista da categoria; nunca o corpo das páginas."""
import gzip, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQUI, '../../..')
LG = {'64deae2f4b5dc28b318084c2': 'guias', '6b084c5316d65d07bf2c66dc': 'guides', '6b084c5316d65d07bf2c66dd': 'guías', '6b0db0cbbd280a2da6c9d11f': 'guides'}
POLOS, CABO, BELY = '6b1a5f8ce323dc256eb9aa7b', '6b2d5d5a6c83cbee27e502c5', '6b1ef28b324727c95a9bd9ca'
base = {i['cmsLocaleId']: i['fieldData']['guias'] for i in json.load(open(os.path.join(RAIZ, 'ferramentas/cms/fila/categorias-guias-1.json')))['itens'] if i['id'] == POLOS}
assert set(base) == set(LG) and all(len(v) == 23 and CABO not in v for v in base.values())

def grava(nome, col, itens): json.dump({'colecao': col, 'itens': itens}, open(os.path.join(AQUI, nome), 'w'), ensure_ascii=False, indent=0); print(nome, len(itens), 'itens')
def gera():
    grava('cabo-norte-polos-2026-12-26.json', '6b1a5d8df97222441280ace6', [{'id': POLOS, 'cmsLocaleId': l, 'fieldData': {'guias': base[l] + [CABO], 'contagem': f'{len(base[l]) + 1} {p}'}} for l, p in LG.items()])
    grava('igor-bely-pais-2026-12-26.json', '6b0837c0a87db1ef502abe95', [{'id': BELY, 'cmsLocaleId': l, 'fieldData': {'paises': 'fr', 'pais-principal': 'fr'}} for l in LG])
def confere(arq):
    ruim = 0
    for i in json.load(gzip.open(arq, 'rt')):
        f, l = i.get('fieldData') or {}, i['cmsLocaleId']
        if i['id'] == POLOS:
            v = f.get('guias') or []; mais, menos = set(v) - set(base[l]), set(base[l]) - set(v)
            if CABO in v: print(l, 'Cabo Norte já está na categoria: nada a gravar'); ruim = 1
            elif mais or menos: print(l, 'a lista mudou desde 24/12. Entraram', mais, 'saíram', menos, '-> corrigir a base antes'); ruim = 1
            else: print(l, 'igual à base, 23 guias')
        elif i['id'] == BELY:
            ja = (f.get('paises'), f.get('pais-principal')) == ('fr', 'fr'); print(l, 'países hoje:', f.get('paises'), '| principal:', f.get('pais-principal'), '-> já está certo, não precisa gravar' if ja else '-> gravar')
        else: print('item estranho', i['id']); ruim = 1
    print('NÃO GRAVAR' if ruim else 'PODE GRAVAR')
    sys.exit(ruim)
if __name__ == '__main__': confere(sys.argv[2]) if sys.argv[1:2] == ['confere'] else gera()
