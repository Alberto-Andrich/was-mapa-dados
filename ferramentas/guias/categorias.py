"""Guias de destino: propõe a categoria de cada guia e gera a fila do CMS (24/12/2026).
Só escreve o campo "guias" (referência múltipla da coleção Categorias de guias). Só ACRESCENTA: nunca tira um guia de uma categoria.
Uso: python3 categorias.py destinos.json categorias.json saida-fila.json [--contagem saida2.json]
  destinos.json   = lista de itens pt da coleção 6b0837c81c01a8c7356ac72e (publicados)
  categorias.json = lista de itens das 4 línguas da coleção 6b1a5d8df97222441280ace6
Regra: etiquetas do campo "Categorias" do guia (escritas por quem fez o guia) -> categoria; mais as listas conferidas à mão abaixo."""
import json, re, sys
COL = '6b1a5d8df97222441280ace6'
# número = campo "ordem" da categoria
NOME = {1: 'Parques nacionais e reservas', 2: 'Montanhas e grandes cumes', 3: 'Vulcões', 4: 'Polos e geleiras', 5: 'Mares, ilhas e mergulho', 6: 'Cavernas e mundo subterrâneo',
        7: 'Desertos, dunas e cânions', 8: 'Safáris e vida selvagem', 9: 'Trilhas e trekking', 10: 'Rotas, passagens e portos históricos', 11: 'Cachoeiras e rios', 12: 'Patrimônio Mundial'}
ETIQ = {1: 'parques nacionais|parques marinhos|parques naturais|parques|reservas naturais|reservas de fauna', 2: 'montanhas|grandes cumes|montanhismo|alpinismo', 3: 'vulcões|vulcão', 4: 'polos|geleiras|antártida',
        5: 'mergulho|ilhas|ilha|baleias|recifes|naufrágios|snorkel|vida marinha|praias e ilhas|praias|praia|mar', 6: 'cavernas', 7: 'desertos|cânions|dunas|desfiladeiros',
        8: 'vida selvagem|safáris|safári|aves|observação de aves|observação de fauna|fauna|animais|reservas de fauna', 9: 'trekking|trilhas|trilha|trekkings|caminhadas|longa distância', 11: 'cachoeiras|rios|rio', 12: 'patrimônio mundial'}
# conferidos à mão: 1 = o cabeçalho do guia ou o nome do lugar diz parque ou reserva; 12 = o próprio guia conta a entrada na lista da Unesco (Teotihuacan: conferido em whc.unesco.org/en/soc/273, inscrição de 1987)
MAIS = {
 1: '''aoraki-mount-cook banc-d-arguin-national-park bonaire-marine-park calf-of-man cinque-terre cradle-mountain-tasmania grace-bay huascaran-cordillera-blanca jalapao-state-park kaw-roura-marshland khao-sok-national-park
 lake-malawi-national-park landmannalaugar-laugavegur larvotto-marine-reserve mesa-verde-national-park mlilwane-wildlife-sanctuary phnom-kulen pico-cao-grande picos-de-europa-national-park rapa-nui-easter-island rock-of-gibraltar
 shoal-bay-anguilla sungei-buloh-wetland-reserve tai-national-park tassili-n-ajjer-national-park tayrona-ciudad-perdida the-baths timanfaya-national-park tintamarre trunk-bay tubbataha-reefs-natural-park ulu-temburong-national-park
 vallee-de-mai-nature-reserve volunteer-point''',
 10: 'old-havana belem-lisbon-and-sagres nelsons-dockyard',
 11: 'niagara-falls',
 12: '''angkor antigua-guatemala-and-lake-atitlan anavilhanas aoraki-mount-cook banff-national-park bay-of-kotor borobudur-merapi camino-de-santiago canaima-national-park chapada-dos-veadeiros-national-park cinque-terre cradle-mountain-tasmania
 drakensberg durmitor-national-park everglades-national-park fernando-de-noronha-marine-national-park galapagos-national-park geirangerfjord giants-causeway glacier-national-park-montana grand-canyon-national-park ha-long-bay
 huascaran-cordillera-blanca ilha-grande jasper-national-park jeju-hallasan jungfrau-lauterbrunnen karakul-lake-tajikistan kilimanjaro-national-park kingston-norfolk-island kumano-kodo kyoto-nara lake-baikal lake-district-national-park
 lencois-maranhenses-national-park los-glaciares-national-park luxor-valley-of-the-kings machu-picchu manu-national-park mariposa-monarca marquesas-islands meteora montagne-pelee moremi-game-reserve mount-fuji mount-sinai-saint-catherine
 odzala-kokoua-national-park okavango-delta olympic-national-park pantanal-matogrossense-national-park petar-caves petra piton-de-la-fournaise plitvice-lakes-national-park pyramids-of-giza rapa-nui-easter-island rwenzori-mountains
 sagarmatha-national-park sarek-national-park schiermonnikoog-national-park serengeti-national-park serra-da-capivara-national-park simien-mountains skocjan-caves socotra sossusvlei-deadvlei tijuca-national-park
 teotihuacan tongariro-alpine-crossing tre-cime-di-lavaredo-dolomites tubbataha-reefs-natural-park vatnajokull-national-park wrangel-island yellowstone-national-park yosemite-national-park zanzibar'''}
# a etiqueta existe, mas a categoria não é óbvia: fica de fora e vai para a lista de dúvidas
DUVIDA = {
 5: 'anavilhanas alter-do-chao kizhi-island-karelia khor-al-adaid jericoacoara-national-park',
 8: '''postojna-cave skocjan-caves waitomo-caves sotano-de-las-golondrinas bonaire-marine-park grace-bay shoal-bay-anguilla sint-maarten tintamarre trunk-bay saint-barthelemy larvotto-marine-reserve mayotte vavau-tonga baa-atoll-hanifaru-bay''',
 9: 'st-peters-dome-vatican muharraq-pearling-path zona-colonial-santo-domingo port-royal brimstone-hill-fortress'}

def monta(dest, cats):
    F = {i['fieldData']['slug']: i['fieldData'] for i in dest}; ID = {i['fieldData']['slug']: i['id'] for i in dest}
    tem = {s: set() for s in F}; sl = {v: k for k, v in ID.items()}
    for c in cats:
        for g in c['fieldData'].get('guias') or []:
            if g in sl: tem[sl[g]].add(c['fieldData']['ordem'])
    nova = {s: set(v) for s, v in tem.items()}; duv = {}
    for s, f in F.items():
        t = {x.strip().lower() for x in (f.get('categorias') or '').split(',')}
        for o, e in ETIQ.items():
            if t & set(e.split('|')) and o not in tem[s]:
                if s in DUVIDA.get(o, '').split(): duv.setdefault(o, []).append(s)
                else: nova[s].add(o)
    for o, e in MAIS.items():
        for s in e.split():
            if s not in F: raise SystemExit('guia não existe: ' + s)
            nova[s].add(o)
    return F, ID, tem, nova, duv

if __name__ == '__main__':
    dest, cats = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    F, ID, tem, nova, duv = monta(dest, cats)
    loc = lambda c: c['cmsLocaleId'].endswith('84c2') and 0 or 1
    itens, itens2 = [], []
    PAL = {'84c2': 'guias', '66dc': 'guides', '66dd': 'guías', 'd11f': 'guides'}
    for c in sorted(cats, key=lambda c: (c['fieldData']['ordem'], loc(c))):
        o, velho = c['fieldData']['ordem'], c['fieldData'].get('guias') or []
        mais = sorted((s for s in nova if o in nova[s] and ID[s] not in velho))
        guias = velho + [ID[s] for s in mais]
        assert len(guias) == len(set(guias)) and set(velho) <= set(guias)
        itens.append({'id': c['id'], 'cmsLocaleId': c['cmsLocaleId'], 'fieldData': {'guias': guias}})
        itens2.append({'id': c['id'], 'cmsLocaleId': c['cmsLocaleId'], 'fieldData': {'contagem': f"{len(guias)} {PAL[c['cmsLocaleId'][-4:]]}",
            'descricao-seo': re.sub(r'\b\d+ (guias de destino da WAS|WAS destination guides|guías de destino de la WAS|guides de destination de la WAS)\.$', lambda m: m[1][0].upper() + m[1][1:] + '.', c['fieldData']['descricao-seo'])}})
    json.dump({'colecao': COL, 'itens': itens}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
    if '--contagem' in sys.argv: json.dump({'colecao': COL, 'itens': itens2}, open(sys.argv[sys.argv.index('--contagem') + 1], 'w'), ensure_ascii=False, indent=0)
    for o in NOME: print(f"{o:2} {NOME[o]:40} antes {sum(o in v for v in tem.values()):3}  depois {sum(o in v for v in nova.values()):3}  dúvidas: {', '.join(duv.get(o, []))}")
    sem = sorted(s for s in nova if not nova[s])
    print('total', len(F), '| em alguma: antes', sum(map(bool, tem.values())), 'depois', sum(map(bool, nova.values())), '| sem categoria', len(sem), ', '.join(sem))
