"""Guia licenciado obrigatório (26/12/2026): Everest, Annapurna e Sagarmatha, 4 línguas. Fontes e divergências: ../SEGUNDA-LEITURA.md
Uso, na raiz do repositório: python3 -B ferramentas/respostas-2026-12-25/guia-obrigatorio/monta.py
Grava ferramentas/cms/fila/guia-obrigatorio-2026-12-26.json. Cada "antes" tem de existir uma única vez no corpo mais novo, com ou sem as filas nepal-guias e langtang-alt."""
import json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../mapa'); import regras_dos_guias as R  # muda para a raiz
FILA = 'ferramentas/cms/fila/guia-obrigatorio-2026-12-26.json'; LG = R.LG
P2 = lambda *a: dict(zip(LG, a))
fr = lambda t: re.sub(r' ([:;?!])', '\u00a0\\1', t)
GOV = P2('Os EUA e o Canadá também falam em guia local licenciado; o Reino Unido fala em guia ou carregador.', 'The US and Canada also call for a licensed local guide; the UK says a guide or a porter.', 'EE. UU. y Canadá también hablan de un guía local con licencia; el Reino Unido habla de guía o porteador.', 'Les États-Unis et le Canada parlent aussi d’un guide local agréé ; le Royaume-Uni parle d’un guide ou d’un porteur.')
KH = P2('O município do Khumbu disse em 2023 que o guia não é obrigatório ali, e não achamos aviso oficial mais novo. Sem acordo entre as regras, não conte com a exceção: confirme com uma agência registrada antes de ir.',
 'The Khumbu municipality said in 2023 that a guide is not mandatory there, and we found no newer official notice. Since the rules conflict, do not count on the exception: check with a registered agency before you go.',
 'El municipio del Khumbu dijo en 2023 que allí el guía no es obligatorio, y no encontramos un aviso oficial más reciente. Como las reglas no coinciden, no cuentes con la excepción: confírmalo con una agencia registrada antes de ir.',
 'La municipalité du Khumbu a déclaré en 2023 que le guide n’y est pas obligatoire, et nous n’avons pas trouvé d’avis officiel plus récent. Comme les règles se contredisent, ne comptez pas sur l’exception : vérifiez auprès d’une agence enregistrée avant de partir.')
NTBE = P2('Vá com guia licenciado. O Nepal Tourism Board, órgão oficial de turismo, exige esse guia nas trilhas da região do Everest, como a do campo-base.', 'Go with a licensed guide. The Nepal Tourism Board, the official tourism body, requires one on the trails of the Everest region, including the base camp trek.', 'Ve con un guía con licencia. El Nepal Tourism Board, el organismo oficial de turismo, lo exige en los senderos de la región del Everest, como el del campo base.', 'Partez avec un guide agréé. Le Nepal Tourism Board, l’organisme officiel du tourisme, l’exige sur les sentiers de la région de l’Everest, comme celui du camp de base.')
TIT = P2('Guia no trekking', 'A guide for the trek', 'Guía en el trekking', 'Un guide pour le trek')
ACL = P2('Aclimatação', 'Acclimatisation', 'Aclimatación', 'Acclimatation')
SAG = P2(('Ande com guia licenciado, que os governos dos EUA e do Reino Unido dizem ser obrigatório, e avise a pousada para onde vai.', 'Ande com guia licenciado e avise a pousada para onde vai. O Nepal Tourism Board, órgão oficial de turismo, exige esse guia nas trilhas da região do Everest.'),
 ('Walk with a licensed guide, which the US and UK governments say is mandatory, and tell your lodge where you are going.', 'Walk with a licensed guide and tell your lodge where you are going. The Nepal Tourism Board, the official tourism body, requires a guide on the trails of the Everest region.'),
 ('Camina con un guía con licencia, que los gobiernos de EE. UU. y del Reino Unido dan por obligatorio, y avisa en el albergue adónde vas.', 'Camina con un guía con licencia y avisa en el albergue adónde vas. El Nepal Tourism Board, el organismo oficial de turismo, exige ese guía en los senderos de la región del Everest.'),
 ('Marchez avec un guide agréé, que les gouvernements américain et britannique disent obligatoire, et prévenez votre auberge de votre destination.', 'Marchez avec un guide agréé et prévenez votre auberge de votre destination. Le Nepal Tourism Board, l’organisme officiel du tourisme, exige ce guide sur les sentiers de la région de l’Everest.'))
ANN = P2('Vá também com guia licenciado. O Nepal Tourism Board, órgão oficial de turismo, exige esse guia e o cartão TIMS, emitido por agência registrada, nas trilhas da região, inclusive o Circuito e a do campo-base do Annapurna. {G} Em 27 de setembro de 2026, depois de enchentes, a área de conservação pediu guia licenciado nas trilhas, mas disse que ele não é obrigatório para ir a Jomsom, Muktinath e Ghandruk. Confirme com uma agência registrada antes de ir.',
 'Go with a licensed guide too. The Nepal Tourism Board, the official tourism body, requires a guide and a TIMS card, issued by a registered agency, on the trails of the region, including the Circuit and the Annapurna Base Camp trek. {G} On 27 September 2026, after floods, the conservation area asked trekkers to take a licensed guide, but said one is not mandatory for going to Jomsom, Muktinath and Ghandruk. Check with a registered agency before you go.',
 'Ve también con un guía con licencia. El Nepal Tourism Board, el organismo oficial de turismo, exige ese guía y la tarjeta TIMS, emitida por una agencia registrada, en los senderos de la región, incluidos el Circuito y el del campo base del Annapurna. {G} El 27 de septiembre de 2026, tras unas inundaciones, el área de conservación pidió ir con guía con licencia en los senderos, pero dijo que no es obligatorio para ir a Jomsom, Muktinath y Ghandruk. Confírmalo con una agencia registrada antes de ir.',
 'Partez aussi avec un guide agréé. Le Nepal Tourism Board, l’organisme officiel du tourisme, exige ce guide et la carte TIMS, délivrée par une agence enregistrée, sur les sentiers de la région, y compris le Circuit et celui du camp de base de l’Annapurna. {G} Le 27 septembre 2026, après des inondations, l’aire de conservation a demandé de prendre un guide agréé sur les sentiers, mais a dit qu’il n’est pas obligatoire pour aller à Jomsom, Muktinath et Ghandruk. Vérifiez auprès d’une agence enregistrée avant de partir.')
DATA = P2(('segurança conferidos em 24 de dezembro de 2026.', 'segurança conferidos em 24 de dezembro de 2026; regra do guia, em 25 de dezembro.'), ('rules checked on 24 December 2026.', 'rules checked on 24 December 2026; guide rule, on 25 December.'), ('seguridad verificados el 24 de diciembre de 2026.', 'seguridad verificados el 24 de diciembre de 2026; regla del guía, el 25 de diciembre.'), ('sécurité vérifiés le 24 décembre 2026.', 'sécurité vérifiés le 24 décembre 2026 ; règle du guide, le 25 décembre.'))
F = {'ntb': ('https://ntb.gov.np/plan-your-trip/before-you-come/tims-card', P2('Nepal Tourism Board, cartão TIMS e guia licenciado (consultado em 25/12/2026)', 'Nepal Tourism Board, TIMS card and licensed guide (checked 25 Dec 2026)', 'Nepal Tourism Board, tarjeta TIMS y guía con licencia (consultado el 25/12/2026)', 'Nepal Tourism Board, carte TIMS et guide agréé (consulté le 25/12/2026)')),
 'gb': ('https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security', P2('Governo do Reino Unido, segurança no Nepal', 'UK government, safety in Nepal', 'Gobierno del Reino Unido, seguridad en Nepal', 'Gouvernement britannique, sécurité au Népal')),
 'ca': ('https://travel.gc.ca/destinations/nepal', P2('Governo do Canadá, Nepal (07/12/2026)', 'Government of Canada, Nepal (7 Dec 2026)', 'Gobierno de Canadá, Nepal (07/12/2026)', 'Gouvernement du Canada, Népal (07/12/2026)')),
 'us': ('https://travel.state.gov/content/travel/en/international-travel/International-Travel-Country-Information-Pages/Nepal.html', P2('Governo dos Estados Unidos, Nepal', 'US government, Nepal', 'Gobierno de Estados Unidos, Nepal', 'Gouvernement des États-Unis, Népal')),
 'kh': ('https://kathmandupost.com/money/2023/04/03/everest-region-nepal-tourism-board-dispute-over-solo-trek-ban-heats-up', P2('The Kathmandu Post, 03/04/2023: o município do Khumbu e a regra do guia', 'The Kathmandu Post, 3 Apr 2023: the Khumbu municipality and the guide rule', 'The Kathmandu Post, 03/04/2023: el municipio del Khumbu y la regla del guía', 'The Kathmandu Post, 03/04/2023 : la municipalité du Khumbu et la règle du guide')),
 'ac': ('https://english.onlinekhabar.com/acap-trek-hire-guide.html', P2('OnlineKhabar, 27/09/2026: a área de conservação do Annapurna pede guia', 'OnlineKhabar, 27 Sep 2026: the Annapurna conservation area asks for guides', 'OnlineKhabar, 27/09/2026: el área de conservación del Annapurna pide guía', 'OnlineKhabar, 27/09/2026 : l’aire de conservation de l’Annapurna demande un guide'))}
def fontes(ks, l, q): return ''.join(f"<p class={q}dw-small{q}><a href={q}{F[k][0]}{q} class={q}dw-link{q} target={q}_blank{q} rel={q}noopener{q}>{F[k][1][l]}</a></p>" for k in ks)
ANCORA = {'mount-everest': 'https://www.alanarnette.com/2025/09/03/', 'annapurna-i': 'https://tourismdepartment.gov.np/pages/mountaineering-fee/', 'sagarmatha-national-park': 'https://explorersweb.com/solo-trekking-banned-nepal/'}
def trocas(s, l, b):
    t, q = [], '"' if s != 'sagarmatha-national-park' else "'"; f = (lambda x: fr(x)) if l == 'fr' and '\u00a0:' in b else (lambda x: x)
    if s == 'sagarmatha-national-park': t.append((SAG[l][0], SAG[l][1] + ' ' + GOV[l] + ' ' + KH[l]))
    if s == 'mount-everest':
        m = re.search(r'<h3 class="dw-card-h">' + ACL[l][:9] + r'[^<]*</h3><p class="dw-card-p">(?=[^<]*3.000)', b); a = m[0]
        t.append((a, f'<h3 class="dw-card-h">{TIT[l]}</h3><p class="dw-card-p">{NTBE[l]} {GOV[l]} {KH[l]}</p></div></div><div class="ds-card"><div class="ds-card-body">' + a))
    if s == 'annapurna-i':
        i = b.index('<section id="custos"'); m = re.search(r'<p class="dw-p">[^<]*</p>', b[i:]); a = m[0]; assert 'Annapurna' in a
        t.append((a, a + f'<p class="dw-p">{ANN[l].replace("{G}", GOV[l])}</p>'))
    if s != 'sagarmatha-national-park': t.append(DATA[l])
    m = re.search(r'<p class=.dw-small.><a href=.' + re.escape(ANCORA[s]) + r'(?:(?!</p>).)*</p>', b)
    t.append((m[0], m[0] + fontes(['ntb', 'us', 'ca', 'gb', 'ac' if s == 'annapurna-i' else 'kh'], l, q)))
    return [{'antes': a, 'depois': a + f(d[len(a):]) if d.startswith(a) else f(d)} for a, d in t]
if __name__ == '__main__':
    if os.path.exists(FILA): os.remove(FILA)  # a própria fila não conta como "guia mais novo"
    C, T = R.acervo(set(ANCORA)); ids = {s: i for i, s in json.load(open('ferramentas/guias/ids.json')).items() if s in ANCORA}; LOC = {v: k for k, v in R.LO.items()}; itens = []
    lt = {(x['slug'], x['lingua']): x['trocas'] for x in json.load(open('ferramentas/consertos-2026-12-26/fila/langtang-alt-2026-12-26.json'))['itens']}
    for s in ANCORA:
        for l in LG:
            k = (s, l); b = R.novo(C, T, k)[0]; tr = trocas(s, l, b); vers = [b, R.novo(C, {}, k)[0]]; b3 = b
            for z in lt.get(k, []): b3 = b3.replace(z['antes'], z['depois'])
            for v in vers + [b3]:  # com e sem nepal-guias, e depois do langtang
                for z in tr: assert v.count(z['antes']) == 1, (k, v.count(z['antes']), z['antes'][:90])
                for z in tr: assert v.count(z['antes']) == 1; v = v.replace(z['antes'], z['depois'])
                assert v.count('<div') == v.count('</div>') and v.count('<p') - v.count('<path') - v.count('<pre') - v.count('<picture') - v.count('<polygon') - v.count('<polyline') <= v.count('</p>') + 0, k
            assert not any('—' in z['depois'][len(z['antes']):] for z in tr)
            itens.append({'id': ids[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'fieldData': {'atualizado-em': '2026-12-26T12:00:00.000Z'}, 'trocas': tr}); print(s, l, len(tr), 'trocas, cada antes uma vez')
    json.dump({'colecao': '6b0837c81c01a8c7356ac72e', 'aviso': 'Rodar gravar.py em modo TESTE antes: se um "antes" não bater, nada é gravado. Depois de nepal-guias-2026-12-26 e langtang-alt-2026-12-26. Fontes conferidas em 25 e 26/12/2026.', 'itens': itens}, open(FILA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(FILA, len(itens))
