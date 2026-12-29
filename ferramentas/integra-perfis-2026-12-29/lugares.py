"""Guias de destino nos dois sentidos. Ids de ferramentas/guias/ids.json; a lista está em lote.json ("lugares"; "duvida" não entra).
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/lugares.py ler [letras]      grava a leitura integra-22-lugares-ler.json (só para o modo teste, NUNCA gravar) e integra-22-perfis-lugares.json (campo do perfil de Walcott, que saiu sem os guias)
         ... lugares.py somar [letras]   depois do teste e de trazer a cópia: grava integra-22-lugares.json, com a pessoa somada a quem já está no guia"""
import glob, gzip, json, os, re, sys
import comum, gerar, lote
from comum import CFG, IDS, J, R
G = {v: k for k, v in J(R + '/ferramentas/guias/ids.json').items()}; FILA = 'ferramentas/cms/fila'; LER = 'integra-22-lugares-ler.json'; CAMPO = 'exploradores-que-passaram-por-aqui'
q = comum.quais(); Ps = comum.carrega(comum.nomes(q)); alvo = {}
for n, P in Ps.items():
    for s in CFG['lugares'].get(n, []): alvo.setdefault(G[s], []).append(IDS[P['slug']]['id'])
def confere():
    "o que o perfil já grava em lugares-por-onde-passou, contra a lista daqui"
    at = {}
    for f in ('herois-artistas-1.json', 'exploradores-pessoas-1.json'):
        for i in J(f'{R}/{FILA}/{f}')['itens']: at[i['fieldData']['slug']] = (i['id'], i['fieldData'].get('lugares-por-onde-passou') or [])
    for i in J(comum.PES + '/fila/exploradores-pessoas-2.json')['itens']: at[i['fieldData']['slug']] = (i['id'], i['fieldData'].get('lugares-por-onde-passou') or [])
    falta = {}
    for n, P in Ps.items():
        i, tem = at[P['slug']]; assert i == IDS[P['slug']]['id'], n; quer = [G[s] for s in CFG['lugares'].get(n, [])]; inv = {v: k for k, v in G.items()}
        a, b = [inv[x] for x in quer if x not in tem], [inv[x] for x in tem if x not in quer]
        if a: falta[n] = tem + [x for x in quer if x not in tem]; print('perfil sem o guia:', n, a)
        if b: print('no perfil, mas fora do guia (ver "duvida"):', n, b)
    return falta
if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else ''
    if modo not in ('ler', 'somar'): raise SystemExit(__doc__)
    if modo == 'ler':
        comum.grava(f'{FILA}/{LER}', {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in sorted(alvo) for c in gerar.LOC.values()]})
        f = confere(); comum.grava(f'{FILA}/integra-22-perfis-lugares.json', {'colecao': lote.COL, 'itens': [{'id': IDS[Ps[n]['slug']]['id'], 'cmsLocaleId': c, 'fieldData': {'lugares-por-onde-passou': v}} for n, v in f.items() for c in gerar.LOC.values()]})
        print(len(alvo), 'guias:', {k: [n for n in Ps if k in CFG['lugares'].get(n, [])] for k in sorted({s for n in Ps for s in CFG['lugares'].get(n, [])})})
    else:
        b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{LER[:-5]}-*.json.gz'), key=os.path.getmtime)
        if not b: raise SystemExit('rodar antes o "CMS gravar" em modo teste com ' + LER + ' e trazer o backup')
        lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}; it = []
        for i, novos in sorted(alvo.items()):
            for c in gerar.LOC.values():
                x = lidos.get((i, c))
                if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
                if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
                it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO: list(dict.fromkeys((x['fieldData'].get(CAMPO) or []) + novos))}})
        comum.grava(f'{FILA}/integra-22-lugares.json', {'colecao': lote.DEST, 'itens': it}); print(len(it), 'itens')
