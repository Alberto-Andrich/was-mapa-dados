#!/usr/bin/env python3
"""Ficha do fundador, /staff/al-andrich: grava só a apresentação curta, nas 4 línguas. Só escreve nesta pasta. Uso, na raiz do repo:
  python3 -B ferramentas/decisoes-2026-12-26/filas/ficha_fundador.py ID_DO_ITEM              monta a fila com o número do item
  python3 -B ferramentas/decisoes-2026-12-26/filas/ficha_fundador.py confere BACKUP.json.gz   lê o backup do modo teste e diz se PODE GRAVAR
O número do item não está no repositório: ler no CMS, coleção "Membros do Staff", nome no endereço al-andrich."""
import gzip, json, os, re, sys
COL, CAMPO = '64deae254b5dc28b318042a4', 'apresentacao-curta'
ARQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ficha-fundador-2026-12-26.json')
OUTRO = '64deae264b5dc28b318046fb'  # o perfil dele em Aventureiros, que já tem a frase: não é este
T = {'64deae2f4b5dc28b318084c2': ('pt', 'Pesquisador, documentarista, fotógrafo e fundador da World Adventure Society.'),
     '6b084c5316d65d07bf2c66dc': ('en', 'Researcher, documentary filmmaker, photographer and founder of the World Adventure Society.'),
     '6b084c5316d65d07bf2c66dd': ('es', 'Investigador, documentalista, fotógrafo y fundador de la World Adventure Society.'),
     '6b0db0cbbd280a2da6c9d11f': ('fr', 'Chercheur, documentariste, photographe et fondateur de la World Adventure Society.')}
def monta(i):
    if i != 'COLOCAR-O-ID' and (not re.fullmatch('[0-9a-f]{24}', i) or i == OUTRO): sys.exit('PAREI: número de item errado')
    json.dump({'colecao': COL, 'itens': [{'id': i, 'cmsLocaleId': l, 'slug': 'al-andrich', 'lingua': g, 'fieldData': {CAMPO: t}} for l, (g, t) in T.items()]}, open(ARQ, 'w'), ensure_ascii=False, indent=1); print('fila pronta', i)
def confere(arq):
    bk = {x['cmsLocaleId']: x for x in json.load(gzip.open(arq, 'rt'))}; ruim = 0; ja = 0
    for l, (g, t) in T.items():
        x = bk.get(l) or {}; f = x.get('fieldData')
        if not f: d = 'o item não existe nesta língua (criar a língua antes)'
        elif f.get('slug') != 'al-andrich' or f.get('name') != 'Alberto Andrich': d = f"não é a ficha dele: {f.get('slug')!r}, {f.get('name')!r}"
        elif CAMPO not in f: d = f'o campo {CAMPO} não veio. Campos: ' + ', '.join(sorted(f))
        elif x.get('isDraft'): d = 'está em rascunho: gravar poria a ficha no ar'
        elif f[CAMPO] == t: d = ''; ja += 1; print(g, 'já está certo')
        elif (f[CAMPO] or '').strip(): d = f'o campo já tem outro texto: {f[CAMPO]!r}'
        else: d = ''; print(g, 'vazio, como esperado')
        if d: ruim = 1; print(g, 'PROBLEMA:', d)
    print('NÃO GRAVAR' if ruim else 'JÁ ESTÁ FEITO, nada a gravar' if ja == 4 else 'PODE GRAVAR'); sys.exit(ruim)
if __name__ == '__main__': confere(sys.argv[2]) if sys.argv[1] == 'confere' else monta(sys.argv[1])
