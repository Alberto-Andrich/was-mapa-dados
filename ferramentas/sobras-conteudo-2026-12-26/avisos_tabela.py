"""Monta AVISOS-PENDENTES.md. O estado de cada guia foi dado lendo a seção Segurança inteira (26/12/2026, textos do repo). Uso: python3 -B avisos_tabela.py"""
import json, os, re
A = os.path.dirname(os.path.abspath(__file__)) + '/'; R = A + '../../'
nome = {m[2]: (m[1], m[3], m[4]) for m in (re.match(r'\| ([ABC]) \| .*?\(`([a-z0-9-]+)`\) \| (.*) \|()$', l) for l in open(R + 'ferramentas/releitura-guias/FALTAM-AVISOS.md')) if m}
tit = {m[2]: m[1] for m in (re.match(r'\| [ABC] \| (.*?) \(`([a-z0-9-]+)`\)', l) for l in open(R + 'ferramentas/releitura-guias/FALTAM-AVISOS.md')) if m}
# slug: (estado, falta hoje, onde está, fonte a abrir). P = pendente, M = pela metade, R = já resolvido
S = 'Quando ir'; F = 'O que fazer'; C = 'Como chegar'; T = 'abertura'; PQ = 'serviço do parque'
L = {
'rwenzori-mountains': ('P', 'Altitude, frio e fendas', f'O que ver, {T}, Natureza', 'Uganda Wildlife Authority; CDC (altitude)'), 'mount-rinjani': ('M', 'Dizer que a queda na crista mata; gases do Barujari', T, 'parque Rinjani; PVMBG/MAGMA'),
'qadisha-valley': ('P', 'Queda no penhasco', T, 'município ou Unesco; senão, não entra'), 'antigua-guatemala-and-lake-atitlan': ('R', '', '', ''), 'mount-sinai-saint-catherine': ('P', 'Altitude e sol forte', f'{T}, {S}', 'CDC (altitude, calor)'),
'wadi-rum-protected-area': ('P', 'Queda na escalada', F, 'gestora do Wadi Rum'), 'barranca-del-cobre': ('M', 'Calor no fundo do cânion (a Segurança já não recomenda descer)', S, 'Protección Civil de Chihuahua'), 'karakul-lake-tajikistan': ('P', 'Frio', F, 'aviso britânico ou serviço de meteorologia'),
'aoraki-mount-cook': ('P', 'Queda no trecho íngreme', F, 'DOC'), 'arches-canyonlands-moab': ('P', 'Queda na pedra lisa e nas bordas', T, 'NPS'), 'forbidden-island-saipan': ('P', 'Queda nas cordas e calor', f'{F}, {S}', 'governo das Marianas (DLNR)'),
'taroko-gorge': ('M', 'Dizer "deslizamento" (já avisa de pedra, chuva e rio)', T, 'parque Taroko'), 'hekla': ('P', 'Queda e pedra solta', F, 'SafeTravel, Islândia'), 'khao-sok-national-park': ('R', '', '', ''), 'klondike-chilkoot-trail': ('P', 'Avalanche até meados de julho', S, 'NPS e Parks Canada'),
'la-soufriere-guadeloupe': ('M', 'Dizer o porquê do casaco: frio e nuvem no topo', S, 'Parc national de la Guadeloupe'), 'merzouga-erg-chebbi': ('M', 'Estrada longa (a enxurrada já está)', C, 'aviso britânico (estradas)'), 'grand-teton-national-park': ('P', 'Queda; avalanche no inverno', 'não está', 'NPS; centro de avalanche Bridger-Teton'),
'gunung-mulu-national-park': ('P', 'Queda na subida dos Pinnacles', F, 'parque Mulu'), 'jasper-national-park': ('P', 'Frio', S, 'Parks Canada'), 'kakadu-national-park': ('M', 'Cheia nas trilhas (já fala da estrada)', F, 'Parks Australia; BoM'), 'los-glaciares-national-park': ('M', 'Fendas (já exige guia no gelo)', F, 'APN'),
'triglav-national-park': ('P', 'Avalanche no inverno', S, 'ARSO; parque Triglav'), 'jotunheimen-national-park': ('M', 'Dizer que se cai de Besseggen (já manda evitar com chuva ou gelo)', F, 'DNT ou parque'), 'ordesa-y-monte-perdido-national-park': ('M', 'Avalanche (o gelo já está)', S, 'AEMET; parque'), 'toubkal-national-park': ('R', '', '', ''),
'yosemite-national-park': ('P', 'Queda de pedra', F, 'NPS'), 'pico-da-neblina-national-park': ('P', 'Frio no topo', f'{T}', 'ICMBio'), 'saba': ('P', 'Mar agitado e corrente no mergulho', C, 'Saba Conservation Foundation'), 'salar-de-uyuni': ('P', 'Frio, com o número', f'{T}, {S}', 'SENAMHI Bolívia'),
'skellig-michael': ('P', 'Onda no desembarque', f'{T}, {S}', 'OPW'), 'mount-teide': ('P', 'Gases na cratera', T, 'parque Teide; IGN ou INVOLCAN'), 'tongariro-alpine-crossing': ('P', 'Avalanche de maio a outubro', S, 'DOC'), 'arenal-monteverde': ('P', 'Vulcão: área proibida e explosão possível', T, 'SINAC; OVSICORI'),
'juan-fernandez-islands': ('P', 'Mar grosso na lancha', C, 'Armada de Chile; CONAF'), 'bounty-bay-pitcairn': ('P', 'Onda no desembarque', f'{T}, {C}', 'governo de Pitcairn'), 'caminito-del-rey': ('P', 'Calor', S, 'gestora do Caminito; AEMET'), 'kong-lor-cave': ('M', 'Dizer que a caverna enche e fecha (já manda esperar)', S, 'turismo do Laos'),
'cradle-mountain-tasmania': ('P', 'Queda no trecho de pedra do cume', F, 'Tasmania Parks'), 'grace-bay': ('P', 'Corrente no canal; 18 horas entre mergulho e voo', C, 'DECR (Turks e Caicos); DAN'), 'kuelap-chachapoyas': ('R', '', '', ''), 'la-coupee-sark': ('P', 'Onda e maré nas piscinas', F, 'turismo ou governo de Sark'),
'lake-district-national-park': ('P', 'Queda na Striding Edge', 'só o cartão do passeio', 'parque; Mountain Rescue'), 'belem-lisbon-and-sagres': ('M', 'Mar bravo (a falésia já está)', S, 'Autoridade Marítima; IPMA'), 'mesa-verde-national-park': ('M', 'Calor (a altitude já está)', S, 'NPS'), 'chimgan-mountains': ('P', 'Frio e queda na crista', F, 'Ministério de Emergências do Uzbequistão'),
'monument-valley': ('R', '', '', ''), 'paro-taktsang-tigers-nest': ('R', '', '', ''), 'new-caledonia': ('P', '18 a 24 horas entre mergulho e voo', F, 'DAN; governo da Nova Caledônia'), 'arikok': ('P', 'Onda e queda na pedra', F, 'Aruba Conservation Foundation'), 'retezat-national-park': ('M', 'Avalanche; dizer que se cai (já manda descer da crista)', S, 'ANM; Salvamont'),
'swiss-national-park': ('P', 'Queda nas trilhas altas; neve de novembro a maio', S, 'parque; SLF'), 'chapada-dos-guimaraes-national-park': ('R', '', '', ''), 'serra-da-canastra-national-park': ('R', '', '', ''), 'serra-do-cipo-national-park': ('R', '', '', ''), 'jericoacoara-national-park': ('R', '', '', ''), 'pico-basile': ('P', 'Frio no topo', T, 'aviso britânico; senão, não entra'),
'mlilwane-wildlife-sanctuary': ('P', 'Malária em Hlane e Mkhaya, de novembro a maio', C, 'CDC; Ministério da Saúde de Essuatíni'), 'mount-vesuvius': ('P', 'Gases', f'{F}, Natureza', 'INGV; parque do Vesúvio')}
SI = 'Situação atual'; SEG = 'Segurança'
MA = 'CDC, página do país'; MN = 'aviso dos EUA ou do Reino Unido do país; UNMAS'
N = {'mount-elbrus': (SI, 'Altitude, fendas e tempestade: já estão em "A montanha, de longe". Basta citar', 'já citada no guia'), 'mount-nyiragongo': (SEG, None, MA + '; ' + MN), 'virunga-national-park': (SI, None, 'OMS (ebola); CDC; observatório de Goma'), 'erta-ale': (SEG, None, MN),
'citadelle-laferriere': (SEG, 'Malária e cólera', 'CDC, Haiti; OPAS'), 'libya': (SI, None, 'aviso britânico; CDC (calor)'), 'mount-paektu': (SI, None, 'aviso britânico; senão, não entra'), 'altai-mountains-belukha': (SI, None, 'MChS, Rússia'), 'band-e-amir-national-park': (SI, None, MN), 'carpathian-national-nature-park': (SI, None, 'Serviço de Emergência da Ucrânia; ' + MN),
'putorana-plateau': (SI, None, 'reserva Putoransky'), 'socotra': (SI, None, 'aviso britânico (mar); ver ferramentas da reportagem Socotra'), 'somalia': (SI, None, MN + '; CDC'), 'lalibela': (SI, None, MN), 'simien-mountains': (SI, None, MN), 'western-sahara': (SI, None, 'aviso britânico; CDC (calor)'), 'kola-superdeep-borehole': (SEG, 'Socorro longe', 'aviso britânico, Rússia')}
dados = {x['slug']: x for x in json.load(open(A + 'avisos-dados.json'))}; assert set(L) == {s for s, x in dados.items() if x['tipo'] == 'LUGAR'} and len(L) == 59
nao = [s for s, x in dados.items() if x['tipo'] == 'NAOIR']; assert len(nao) == 28 and set(N) <= set(nao)
cont = {e: [s for s in L if L[s][0] == e] for e in 'PMR'}; pr = lambda s: nome[s][0]
o = [f'''# Avisos ainda pendentes: 59 fora da Segurança e 28 "não vá" (26/12/2026)
**Só levantamento e proposta. Nenhum aviso foi escrito e nenhum guia mudou.** Lista de partida: `ferramentas/releitura-guias/FALTAM-AVISOS.md`, seções 3 e 4.

**Como foi feito:** li a seção Segurança inteira, em português, dos 59 guias (Qadisha e Rwenzori não têm essa seção) e dos 4 guias "não vá" que ainda têm essa seção; nos outros 24, procurei por palavra nos textos mais novos do repositório (cópias do CMS mais filas gravadas). Não abri o site nem as outras 3 línguas.

| Grupo | Total | Pendentes | Pela metade | Já resolvidos |
|---|---|---|---|---|
| Fora da Segurança | 59 | {len(cont["P"])} | {len(cont["M"])} | {len(cont["R"])} |
| "Não vá" | 28 | 27 | 1 (Elbrus) | 0 |

**Regra para escrever:** cada aviso só entra com fonte oficial aberta no dia, com data, e segunda leitura. A coluna "Fonte a abrir" é sugestão: nenhuma foi aberta nesta tarefa.

## 1. Fora da Segurança: já resolvidos ({len(cont["R"])})
Riscar da lista: ''' + ', '.join(f'{tit[s]} (`{s}`)' for s in cont['R']) + '.\n']
for e, t in (('P', 'pendentes'), ('M', 'pela metade')):
    o += [f'## {2 if e == "P" else 3}. Fora da Segurança: {t} ({len(cont[e])})', 'Onde deve ir: **um item novo na lista ou um cartão novo em Segurança**, no fim dos perigos do lugar e antes dos avisos de governo. A frase que já existe em outra seção fica onde está. Qadisha e Rwenzori não têm seção Segurança: vai em "Situação atual".' if e == 'P' else 'Onde deve ir: **completar a frase que já está em Segurança**, sem item novo.', '', '| Prioridade | Guia | Falta dizer | Onde está hoje | Fonte a abrir |', '|---|---|---|---|---|']
    o += [f'| {pr(s)} | {tit[s]} (`{s}`) | {L[s][1]} | {L[s][2]} | {L[s][3]} |' for s in sorted(cont[e], key=lambda s: (pr(s), list(tit).index(s)))] + ['']
mal = sum('alária' in dados[s]['falta'] for s in nao); mi = sum('inas' in dados[s]['falta'] for s in nao)
o += ['## 4. Guias que já dizem "não vá" (28)', f'''Onde deve ir: **uma frase só, no fim de "Situação atual"**, depois dos avisos de governo, no mesmo molde em todos: "Outros riscos do lugar: ...". Não abrir seção Segurança nova: a página não pode parecer convite. Nos 4 que ainda têm Segurança (Nyiragongo, Erta Ale, Citadelle e Kola), vai lá.

Render mais: fazer por assunto, não por guia. **Malária** ({mal} guias) sai de uma fonte só, as páginas de país do CDC. **Minas** ({mi} guias) quase sempre está no aviso de governo que o guia já cita. O resto é clima, montanha e mar.
''', '| Guia | Falta dizer | Onde deve ir | Fonte a abrir |', '|---|---|---|---|']
fal = lambda s: re.sub(r', que est(á|ão) no alerta do próprio site( para a Etiópia)?', '', nome[s][1])
for s in sorted(nao, key=list(tit).index):
    onde, f, fo = N.get(s, (SI, None, MA)); o.append(f'| {tit[s]} (`{s}`) | {f or fal(s)} | {onde} | {fo} |')
print('malária', mal, 'minas', mi, {k: len(v) for k, v in cont.items()})
o += [f'''
## Ordem sugerida
1. "Não vá": minas ({mi}) e malária ({mal}), em uma fila por assunto.
2. Pendentes de prioridade A que matam na atividade do guia: Tongariro, Triglav, Klondike e Grand Teton (avalanche); Teide e Vesúvio (gases); Skellig e Bounty Bay (desembarque); Wadi Rum, Lake District, Aoraki e Mulu (queda).
3. Mergulho e voo: Grace Bay e Nova Caledônia.
4. Pela metade.
''']
open(A + 'AVISOS-PENDENTES.md', 'w').write('\n'.join(o))
