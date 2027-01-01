"""Link nos dois sentidos entre Edith Ronne e Lois Jones, que JÁ estão no ar: muda uma frase de cada corpo, nas 4 línguas. (Bento de Góis e António de Andrade são deste lote: o link entra sozinho, ver PARES em ajustes.py.)
Na raiz: python3 -B ferramentas/exploradores-29-2027-01-01/pares.py [mostrar|ler|gravar]
  mostrar   a troca, frase por frase, conferida contra o que foi gravado de manhã (fila exploradores-26jan-ab-*.json)
  ler       fila de leitura (exploradores-29jan-pares-ler.json), para o modo "teste": guarda a cópia do que está no ar
  gravar    monta exploradores-29jan-pares.json a partir DESSA cópia (backup-webflow/cms-gravar). Só o campo corpo; o resto do item não muda. Recusa se o trecho não estiver lá uma vez só; repetir não duplica"""
import glob, gzip, json, os, sys
import comum
from comum import J, LG, R, S
import gerar
LJ, RJ = '/explorers/lois-jones', '/explorers/edith-ronne'
# por perfil: a página do par e, em cada língua, (trecho que está no ar, trecho que entra). {a}...{/a} vira o link
T = {'edith-ronne': (LJ, {
  'pt': ('Uma equipe feminina dos Estados Unidos só desembarcou para trabalhar em 1969.', 'Uma equipe feminina dos Estados Unidos, a de {a}Lois Jones{/a}, só desembarcou para trabalhar em 1969.'),
  'en': ('An all-female team from the United States did not land there to work until 1969.', 'An all-female team from the United States, led by {a}Lois Jones{/a}, did not land there to work until 1969.'),
  'es': ('Un equipo femenino de Estados Unidos no desembarcó para trabajar hasta 1969.', 'Un equipo femenino de Estados Unidos, el de {a}Lois Jones{/a}, no desembarcó para trabajar hasta 1969.'),
  'fr': ('Une équipe féminine des États-Unis n’y débarqua pour travailler qu’en 1969.', 'Une équipe féminine des États-Unis, celle de {a}Lois Jones{/a}, n’y débarqua pour travailler qu’en 1969.')}),
 'lois-jones': (RJ, {
  'pt': ('Cinco anos depois dela, duas mulheres passaram o inverno em McMurdo', 'Em 1947, {a}Edith Ronne{/a} tinha passado o inverno na Antártica. Cinco anos depois de Jones, duas mulheres passaram o inverno em McMurdo'),
  'en': ('Five years after her, two women spent the winter at McMurdo', 'In 1947 {a}Edith Ronne{/a} had wintered in Antarctica. Five years after Jones, two women spent the winter at McMurdo'),
  'es': ('Cinco años después de ella, dos mujeres pasaron el invierno en McMurdo', 'En 1947, {a}Edith Ronne{/a} había pasado el invierno en la Antártida. Cinco años después de Jones, dos mujeres pasaron el invierno en McMurdo'),
  'fr': ('Cinq ans après elle, deux femmes passèrent l’hiver à McMurdo', 'En 1947, {a}Edith Ronne{/a} avait hiverné en Antarctique. Cinq ans après Jones, deux femmes passèrent l’hiver à McMurdo')})}
IDS = {n: J(R + '/ferramentas/exploradores-26-2027-01-01/ids.json')[n]['id'] for n in T} if os.path.exists(R + '/ferramentas/exploradores-26-2027-01-01/ids.json') else {'edith-ronne': '6b37707775ce15bed1cab7c5', 'lois-jones': '6b37707775ce15bed1cab7d4'}
FILA = 'ferramentas/cms/fila'; LER, GRAVAR = 'exploradores-29jan-pares-ler.json', 'exploradores-29jan-pares.json'
def troca(c, n, l):
    u, t = T[n]; u = ('' if l == 'pt' else '/' + l) + u; velho, novo = t[l]; novo = novo.replace('{a}', f"<a href='{u}' class='dw-link'>").replace('{/a}', '</a>')
    if novo in c: return c, 'já está'
    if c.count(velho) != 1: raise SystemExit(f'{n} {l}: o trecho aparece {c.count(velho)} vez(es) no corpo; o texto no ar mudou, conferir à mão: {velho}')
    return c.replace(velho, novo), 'troca'
def monta(pega):
    it = []
    for n in T:
        for l in LG:
            c, o = troca(pega(n, l), n, l); print(n, l, o)
            it.append({'id': IDS[n], 'cmsLocaleId': gerar.LOC[l], 'fieldData': {'corpo': c}})
    return it
if __name__ == '__main__':
    modo = next((a for a in sys.argv[1:] if a in ('mostrar', 'ler', 'gravar')), 'mostrar')
    if modo == 'mostrar':
        F = {(x['id'], x['cmsLocaleId']): x['fieldData']['corpo'] for f in glob.glob(f'{R}/{FILA}/exploradores-26jan-ab-[0-9].json') for x in J(f)['itens']}
        monta(lambda n, l: F[IDS[n], gerar.LOC[l]])
        for n in T:
            for l in LG: print(f'\n{n} {l}\n  sai:   {T[n][1][l][0]}\n  entra: {T[n][1][l][1]}')
    elif modo == 'ler': comum.grava(f'{FILA}/{LER}', {'colecao': comum.lote.COL, 'itens': [{'id': IDS[n], 'cmsLocaleId': gerar.LOC[l], 'fieldData': {}} for n in T for l in LG]})
    else:
        b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{LER[:-5]}-*.json.gz'), key=os.path.getmtime)
        if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com ' + LER + ' e trazer o backup')
        X = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}
        for k, x in X.items():
            if x.get('isDraft'): raise SystemExit(f'{k} está em rascunho: gravar tiraria do rascunho; resolver à mão')
        comum.grava(f'{FILA}/{GRAVAR}', {'colecao': comum.lote.COL, 'itens': monta(lambda n, l: X[IDS[n], gerar.LOC[l]]['fieldData']['corpo'])})
