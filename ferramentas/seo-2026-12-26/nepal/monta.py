"""Guias do Manaslu e do Sagarmatha: Tsum sem confirmação oficial e o novo começo de Langtang (25/12/2026).
Uso, na raiz: python3 ferramentas/seo-2026-12-26/nepal/monta.py  (sem rede; escreve a fila, os corpos e nada mais)
Fatos e frases: dossies/conferencia-seguranca/RELEITURA-2026-12-25-NOITE-SEGUNDA.md e ferramentas/cms/fila/himalaia-2026-12-25.json, já conferidos em 25/12.
Bases: seg-leitura2-2.json (Manaslu) e seg-leitura2-1.json (Sagarmatha), de 24/12, as mais novas do repositório."""
import json, os, re
LG = ['pt', 'en', 'es', 'fr']; LOC = dict(zip(LG, ['64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f']))
AQ = os.path.dirname(os.path.abspath(__file__)); DES = '6b0837c81c01a8c7356ac72e'
MAN, SAG = ('6b09c9a29c4cc2cfdb181095', 'manaslu', 'seg-leitura2-2'), ('6b085441e3b88aa276549b2f', 'sagarmatha-national-park', 'seg-leitura2-1')
nb = lambda s: ''.join(x if x.startswith('<') else re.sub(r' (?=[:;?!%»])|(?<=«) ', '\u00a0', x) for x in re.split(r'(<[^>]+>)', s))
T = {'manaslu': [
 # Como chegar
 (['O vale de Tsum reabriu no mesmo dia, com quatro pontes de madeira provisórias perto de Lokpa. São obras frágeis: pergunte a uma agência registrada como está o caminho antes de pagar.',
   'The Tsum valley reopened the same day, over four temporary wooden bridges near Lokpa. These repairs are fragile: ask a registered agency about the state of the route before you pay.',
   'El valle de Tsum reabrió ese mismo día, con cuatro puentes de madera provisionales cerca de Lokpa. Son obras frágiles: pregunta a una agencia registrada cómo está el camino antes de pagar.',
   'La vallée de Tsum a rouvert le même jour, grâce à quatre ponts de bois provisoires près de Lokpa. Ces réparations sont fragiles : demandez l’état du chemin à une agence agréée avant de payer.'],
  ['Sobre o vale de Tsum, uma agência local diz que ele reabriu em 25 de outubro, com quatro pontes provisórias de madeira, mas no mesmo dia a área de conservação do Manaslu ainda previa de 8 a 10 dias de obras. Não achamos confirmação oficial. São obras frágeis: pergunte a uma agência registrada como está o caminho antes de pagar.',
   'As for the Tsum valley, a local agency says it reopened on 25 October, with four temporary wooden bridges, but on the same day the Manaslu conservation area still expected 8 to 10 more days of work. We found no official confirmation. These repairs are fragile: ask a registered agency about the state of the route before you pay.',
   'Sobre el valle de Tsum, una agencia local dice que reabrió el 25 de octubre, con cuatro puentes provisionales de madera, pero ese mismo día el área de conservación del Manaslu aún preveía de 8 a 10 días de obras. No encontramos confirmación oficial. Son obras frágiles: pregunta a una agencia registrada cómo está el camino antes de pagar.',
   'Quant à la vallée de Tsum, une agence locale dit qu’elle a rouvert le 25 octobre, avec quatre ponts provisoires en bois, mais le même jour l’aire de conservation du Manaslu prévoyait encore 8 à 10 jours de travaux. Nous n’avons pas trouvé de confirmation officielle. Ces réparations sont fragiles : demandez l’état du chemin à une agence agréée avant de payer.']),
 # cartão Vale de Tsum
 (['cortou o caminho, que voltou com pontes provisórias: confirme antes.', 'cut the way in, which reopened with temporary bridges: check first.', 'cortó el camino, que reabrió con puentes provisionales: confírmalo antes.', 'a coupé le chemin, rouvert avec des ponts provisoires : vérifiez avant.'],
  ['cortou o caminho. Uma agência local diz que ele reabriu, com pontes provisórias, mas não achamos confirmação oficial: pergunte antes de pagar.',
   'cut the way in. A local agency says it has reopened, with temporary bridges, but we found no official confirmation: ask before you pay.',
   'cortó el camino. Una agencia local dice que reabrió, con puentes provisionales, pero no encontramos confirmación oficial: pregunta antes de pagar.',
   'a coupé le chemin. Une agence locale dit qu’il a rouvert, avec des ponts provisoires, mais nous n’avons pas trouvé de confirmation officielle : demandez avant de payer.']),
 # Segurança
 (['o caminho de Tsum passa por pontes provisórias: pergunte à agência como ele está.', 'the way to Tsum crosses temporary bridges: ask the agency about its condition.', 'el camino a Tsum pasa por puentes provisionales: pregunta a la agencia cómo está.', 'le chemin de Tsum passe par des ponts provisoires : demandez son état à l’agence.'],
  ['o caminho de Tsum depende de pontes provisórias, e não achamos confirmação oficial de que esteja aberto: pergunte à agência antes de pagar.',
   'the way to Tsum depends on temporary bridges, and we found no official confirmation that it is open: ask the agency before you pay.',
   'el camino a Tsum depende de puentes provisionales, y no encontramos confirmación oficial de que esté abierto: pregunta a la agencia antes de pagar.',
   'le chemin de Tsum dépend de ponts provisoires, et nous n’avons pas trouvé de confirmation officielle de son ouverture : demandez à l’agence avant de payer.']),
 # data da conferência
 (['segurança conferidos em 24 de dezembro de 2026.', 'rules checked on 24 December 2026.', 'seguridad verificados el 24 de diciembre de 2026.', 'sécurité vérifiés le 24 décembre 2026.'],
  ['segurança conferidos em 24 de dezembro de 2026; acesso ao vale de Tsum, em 25 de dezembro.', 'rules checked on 24 December 2026; access to the Tsum valley, on 25 December.', 'seguridad verificados el 24 de diciembre de 2026; acceso al valle de Tsum, el 25 de diciembre.', 'sécurité vérifiés le 24 décembre 2026 ; accès à la vallée de Tsum, le 25 décembre.'])],
 'sagarmatha-national-park': [
 # cartão Langtang
 (['A associação de agências TAAN deu as trilhas como reabertas em outubro de 2026, com acesso por Dhunche e Thulo Syafru. Em Syafrubesi, havia só uma passagem provisória em novembro; a ponte para carros era esperada para dezembro, e não achamos confirmação. Não vá',
   'The agencies\' association TAAN reported the trails reopened in October 2026, with access via Dhunche and Thulo Syafru. In Syafrubesi there was only a temporary crossing in November; the road bridge was expected in December, and we found no confirmation. Do not go',
   'La asociación de agencias TAAN dio los senderos por reabiertos en octubre de 2026, con acceso por Dhunche y Thulo Syafru. En Syafrubesi solo había un paso provisional en noviembre; el puente para coches se esperaba para diciembre, y no encontramos confirmación. No vayas',
   'L’association d’agences TAAN a annoncé la réouverture des sentiers en octobre 2026, avec un accès par Dhunche et Thulo Syafru. À Syafrubesi, il n’y avait qu’un passage provisoire en novembre ; le pont routier était attendu pour décembre, et nous n’avons pas trouvé de confirmation. N’y allez pas'],
  ['O começo da trilha mudou: a associação de agências TAAN, que deu as trilhas como reabertas em outubro de 2026, com pedido de cautela, indica Dhunche ou Thulo Syafru. Syafrubesi, o ponto de sempre, ficou muito danificada, e a ponte para carros dali ainda estava em obras em 24 de dezembro. Não vá',
   'The start of the trek has changed: the agencies\' association TAAN, which reported the trails reopened in October 2026 while urging caution, points to Dhunche or Thulo Syafru. Syafrubesi, the usual start, was badly damaged, and its road bridge was still under construction on December 24. Do not go',
   'El punto de partida cambió: la asociación de agencias TAAN, que dio los senderos por reabiertos en octubre de 2026 con un llamado a la cautela, indica Dhunche o Thulo Syafru. Syafrubesi, el inicio habitual, quedó muy dañada, y su puente para vehículos seguía en obras el 24 de diciembre. No vayas',
   'Le point de départ a changé : l’association d’agences TAAN, qui a annoncé la réouverture des sentiers en octobre 2026 en appelant à la prudence, indique Dhunche ou Thulo Syafru. Syafrubesi, le départ habituel, a été très endommagée, et son pont routier était encore en travaux le 24 décembre. N’y allez pas']),
 (['segurança conferidos em 24 de dezembro de 2026.', 'rules checked on December 24, 2026.', 'seguridad verificados el 24 de diciembre de 2026.', 'sécurité vérifiés le 24 décembre 2026.'],
  ['segurança conferidos em 24 de dezembro de 2026; acesso a Langtang, em 25 de dezembro.', 'rules checked on December 24, 2026; access to Langtang, on December 25.', 'seguridad verificados el 24 de diciembre de 2026; acceso a Langtang, el 25 de diciembre.', 'sécurité vérifiés le 24 décembre 2026 ; accès au Langtang, le 25 décembre.'])]}
# fontes, logo depois da última fonte da lista (Wikipedia). Mesmos endereços e rótulos do Radar.
F = {'manaslu': [('https://kathmandupost.com/national/2026/10/25/tourism-resumes-in-manaslu-after-budhi-gandaki-floods', None), ('https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/', None)],
     'sagarmatha-national-park': [('https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html', None), ('https://accessnepaltour.com/langtang-trek-after-flood', None), ('https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days', None)]}
radar = {l: open(f'ferramentas/radar-himalaia-2026-12-25/corpos/himalaya-trekking-disasters-2026-{l}.html').read() for l in LG}
its = []; os.makedirs(AQ + '/corpos', exist_ok=True)
for id_, slug, fila in (MAN, SAG):
    base = {i['cmsLocaleId']: i['fieldData'] for i in json.load(open(f'ferramentas/cms/fila/{fila}.json'))['itens'] if i['id'] == id_}
    for k, l in enumerate(LG):
        c0 = c = base[LOC[l]]['corpo']; tr = [{'antes': a[k], 'depois': d[k]} for a, d in T[slug]]
        q = "'" if slug.startswith('sag') else '"'
        if l == 'fr':
            for t in tr: # o francês da base pode usar espaço comum ou o que não quebra
                a = [x for x in (t['antes'], nb(t['antes'])) if c0.count(x) == 1]; assert a, (slug, t['antes'][:50]); t['antes'] = a[0]; t['depois'] = nb(t['depois'])
        ult = re.findall(r'<p class=.dw-small.><a href=.https://en\.wikipedia\.org/wiki/(?:Tsum_Valley|Sagarmatha_National_Park).[^>]*>[^<]*</a></p>', c0); assert len(ult) == 1, (slug, l, len(ult))
        novas = ''
        for u, _ in F[slug]:
            rot = re.findall(r'<a href="' + re.escape(u) + r'"[^>]*>([^<]+)</a>', radar[l]); assert rot, (l, u)
            r = rot[0].replace('Syabru', 'Syafru') if slug.startswith('sag') else rot[0]
            novas += f'<p class={q}dw-small{q}><a href={q}{u}{q} class={q}dw-link{q} target={q}_blank{q} rel={q}noopener{q}>{r}</a></p>'
        tr.append({'antes': ult[0], 'depois': ult[0] + novas})
        for t in tr:
            assert c0.count(t['antes']) == 1 and c.count(t['antes']) == 1, (slug, l, c0.count(t['antes']), t['antes'][:60]); assert '—' not in t['depois']
            c = c.replace(t['antes'], t['depois'])
        tags = lambda s: re.findall(r'<(/?\w+)', s); n = len(F[slug])
        assert len(tags(c)) == len(tags(c0)) + 4 * n and re.findall('<img[^>]*>', c) == re.findall('<img[^>]*>', c0)
        open(f'{AQ}/corpos/{slug}-{l}.html', 'w').write(c)
        its.append({'id': id_, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'base': f'ferramentas/cms/fila/{fila}.json', 'antes_esperado': {'atualizado-em': base[LOC[l]]['atualizado-em']}, 'fieldData': {'atualizado-em': '2026-12-25T12:00:00.000Z'}, 'trocas': tr})
        print(slug, l, len(tr), 'trocas', len(c0), '->', len(c), [t for t in re.findall(r'>([^<]+)</a>', novas)])
json.dump({'colecao': DES, 'aviso': 'Rodar gravar.py em modo TESTE antes: se um "antes" não bater, nada é gravado. Fatos conferidos em 25/12/2026.', 'itens': its}, open('ferramentas/cms/fila/nepal-guias-2026-12-26.json', 'w'), ensure_ascii=False, indent=1)
