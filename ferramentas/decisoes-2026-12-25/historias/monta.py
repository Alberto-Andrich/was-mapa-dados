"""Monta as 3 histórias liberadas em 25/12/2026 (decisão do Alberto, 19h37). Só lê o repositório; escreve nesta pasta e a fila do CMS.
Uso: python3 -B ferramentas/decisoes-2026-12-25/historias/monta.py
Sai: ferramentas/cms/fila/historias-liberadas-2026-12-25.json, TEXTOS.md, entrada-1.0.2.json/.js, historia-1.0.3.js.
O texto antigo foi refeito a partir do site de maio (backup-webflow/oficial-antigo-2026-12-22) e só entra em antes_esperado se o SHA-256 bater com o da exportação do CMS."""
import copy, gzip, hashlib, html, itertools, json, os, re
from html.parser import HTMLParser
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); LG = ('pt', 'en', 'es', 'fr')
H, L, D = 'historia', 'leading-de-destaque-do-texto', {}
VOLTA, ONCA, TRILHOS = 'de-volta-as-origens-da-terra', 'onca-pintada', 'nos-trilhos-da-vida'
# (história, campos, {língua: (antes, depois)}). Cada "antes" tem de existir UMA vez em cada campo.
TROCAS = [
 (VOLTA, (H,), {'pt': ('Embora estejam extintos há milênios, a desolação', 'Hoje eles estão adormecidos, e a desolação'),
  'en': ('Although they have been extinct for millennia, the desolation', 'Today they are dormant, and the desolation'),
  'es': ('Aunque llevan milenios extintos, la desolación', 'Hoy están dormidos, y la desolación'),
  'fr': ('Bien qu’ils soient éteints depuis des millénaires, la désolation', 'Aujourd’hui, ils sont en sommeil, et la désolation')}),
 (VOLTA, (H,), {'pt': ('Algumas dessas rochas, após secarem, transformam-se na famosa pedra-pomes.', 'Algumas dessas rochas, cheias de bolhas de gás, são a famosa pedra-pomes.'),
  'en': ('Some of these rocks, after drying, turn into the famous pumice stone.', 'Some of these rocks, full of gas bubbles, are the famous pumice stone.'),
  'es': ('Algunas de esas rocas, después de secarse, se transforman en la famosa piedra pómez.', 'Algunas de esas rocas, llenas de burbujas de gas, son la famosa piedra pómez.'),
  'fr': ('Certaines de ces roches, après avoir séché, deviennent la fameuse pierre ponce.', 'Certaines de ces roches, pleines de bulles de gaz, sont la fameuse pierre ponce.')}),
 (VOLTA, (H,), {'pt': ('Entre eles, destaca-se o majestoso Cerro Payún, também conhecido como Payún Matrú.', 'Entre eles, destacam-se o Cerro Payún e o Payún Matrú.'),
  'en': ('Among them stands the majestic Cerro Payún, also known as Payún Matrú.', 'Among them, Cerro Payún and Payún Matrú stand out.'),
  'es': ('Entre ellos destaca el majestuoso Cerro Payún, también conocido como Payún Matrú.', 'Entre ellos destacan el Cerro Payún y el Payún Matrú.'),
  'fr': ('Parmi eux se dresse le majestueux Cerro Payún, aussi connu sous le nom de Payún Matrú.', 'Parmi eux se distinguent le Cerro Payún et le Payún Matrú.')}),
 (ONCA, (L, H), {'pt': ('Já esteve na lista dos animais ameaçados de extinção e hoje está na lista dos considerados vulneráveis.', 'No Brasil, é classificada como vulnerável, uma das categorias de ameaça de extinção.'),
  'en': ('It was once on the list of animals threatened with extinction and is now on the list of those considered vulnerable.', 'In Brazil it is classified as vulnerable, one of the categories of extinction threat.'),
  'es': ('Ya estuvo en la lista de animales en peligro de extinción y hoy está en la de los considerados vulnerables.', 'En Brasil está clasificado como vulnerable, una de las categorías de amenaza de extinción.'),
  'fr': ('Il a déjà figuré sur la liste des animaux menacés d’extinction et se trouve aujourd’hui sur celle des espèces considérées comme vulnérables.', 'Au Brésil, il est classé vulnérable, l’une des catégories de menace d’extinction.')}),
 (ONCA, (H,), {'pt': ('No Pantanal, as pesquisas estimam que existam cerca de 20 mil indivíduos. É o local de maior densidade desse animal no mundo, e foi para lá que eu fui!', 'O Pantanal é um dos locais de maior densidade desse animal no mundo, e foi para lá que eu fui!'),
  'en': ('In the Pantanal, research puts the number of jaguars at around 20,000. It has the highest density of this animal anywhere in the world, and that is where I went!', 'The Pantanal has one of the highest densities of this animal anywhere in the world, and that is where I went!'),
  'es': ('En el Pantanal, las investigaciones estiman que existen unos 20.000 ejemplares. Es el lugar con mayor densidad de este animal en el mundo, ¡y allí fui!', 'El Pantanal es uno de los lugares con mayor densidad de este animal en el mundo, ¡y allí fui!'),
  'fr': ('Dans le Pantanal, les recherches estiment qu’il existe environ 20\u00a0000 individus. C’est l’endroit où la densité de cet animal est la plus forte au monde, et c’est là que je suis allé\u00a0!', 'Le Pantanal est l’un des endroits où la densité de cet animal est la plus forte au monde, et c’est là que je suis allé\u00a0!')}),
 (ONCA, (H,), {'pt': ('Eu já estava achando que as pesquisas tinham errado quanto à densidade populacional da espécie na região.', 'Eu já estava começando a duvidar de que houvesse mesmo tantas onças na região.'),
  'en': ('I was already starting to think the research had gotten the population density of the species in the region wrong.', 'I was already starting to doubt that there really were so many jaguars in the region.'),
  'es': ('Ya estaba pensando que las investigaciones se habían equivocado sobre la densidad de población de la especie en la región.', 'Ya empezaba a dudar de que hubiera realmente tantos jaguares en la región.'),
  'fr': ('Je commençais à croire que les recherches s’étaient trompées sur la densité de population de l’espèce dans la région.', 'Je commençais à douter qu’il y ait vraiment autant de jaguars dans la région.')}),
]
AVISO = {'pt': ('Aviso da WAS:', 'não deite nem ande em trilhos. A linha pode estar em uso.'),
 'en': ('WAS safety notice:', 'do not lie down or walk on train tracks. The line may be in use.'),
 'es': ('Aviso de la WAS:', 'no te acuestes ni camines sobre las vías del tren. La línea puede estar en uso.'),
 'fr': ('Avertissement de la WAS\u00a0:', 'ne vous allongez pas et ne marchez pas sur les rails. La ligne peut être en service.')}
# página de entrada e descrição de busca: resumo e texto alternativo
RESUMO = {
 ONCA: {'pt': 'Depois de horas sem avistar onças, Valter Patrial fotografa um casal no Pantanal, com a luz do fim do dia.', 'en': 'After hours without spotting a jaguar, Valter Patrial photographs a pair in the Pantanal in the last light of the day.',
  'es': 'Después de horas sin ver jaguares, Valter Patrial fotografía una pareja en el Pantanal, con la luz del final del día.', 'fr': 'Après des heures sans voir de jaguar, Valter Patrial photographie un couple dans le Pantanal, à la lumière de fin de journée.'},
 TRILHOS: {'pt': 'Era uma piada para os amigos, no Salar de Uyuni. O público viu liberdade, e a foto de Arthur Simões ganhou outro sentido.', 'en': 'It was a joke for friends, at the Salar de Uyuni. People saw freedom, and Arthur Simões’s photo took on another meaning.',
  'es': 'Era una broma para los amigos, en el Salar de Uyuni. El público vio libertad, y la foto de Arthur Simões cobró otro sentido.', 'fr': 'C’était une blague pour les amis, au salar d’Uyuni. Le public y a vu la liberté, et la photo d’Arthur Simões a pris un autre sens.'},
 VOLTA: {'pt': 'Alberto Andrich caminha entre centenas de vulcões em La Payunia, na Argentina, com frio intenso e vento forte.', 'en': 'Alberto Andrich walks among hundreds of volcanoes in La Payunia, Argentina, in intense cold and strong wind.',
  'es': 'Alberto Andrich camina entre cientos de volcanes en La Payunia, Argentina, con frío intenso y viento fuerte.', 'fr': 'Alberto Andrich marche parmi des centaines de volcans à La Payunia, en Argentine, dans un froid intense et un vent fort.'}}
CRED = {ONCA: 'Valter Patrial / WAS', TRILHOS: 'Arthur Simões / WAS', VOLTA: 'Alberto Andrich / WAS'}
ALT_ONCA = {'pt': 'Duas onças-pintadas (Panthera onca) no capim alto, sob a luz do fim do dia, no Pantanal, em Mato Grosso', 'en': 'Two jaguars (Panthera onca) in tall grass in late afternoon light, in the Pantanal, Mato Grosso, Brazil',
 'es': 'Dos jaguares (Panthera onca) entre la hierba alta, con la luz del final del día, en el Pantanal, Mato Grosso, Brasil', 'fr': 'Deux jaguars (Panthera onca) dans les hautes herbes, à la lumière de fin de journée, dans le Pantanal, Mato Grosso, Brésil'}  # olhada na foto, gerar_entrada.py
ORDEM = 'uma-manha-especial porta-aberta-nas-alturas pedalando-na-agua vestidos-e-tubaroes onca-pintada nos-trilhos-da-vida o-arco-de-pedras-secas de-volta-as-origens-da-terra sol-sob-a-agua paepalanthus'.split()

def sha(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
class T(HTMLParser):
    def __init__(s): super().__init__(); s.p = []
    def handle_data(s, d): s.p[-1:] = [(s.p[-1] if s.p else '') + d]
    def handle_starttag(s, t, a):
        if t == 'p': s.p.append('')
def plano(x): t = T(); t.feed(x); return ' '.join(p.strip() for p in t.p)

# ---------- texto antigo, provado pelo SHA-256 da exportação ----------
pag = gzip.open(R + '/backup-webflow/oficial-antigo-2026-12-22/mundo-was_uma-foto-uma-historia.gz', 'rt', encoding='utf-8').read()
velho = {}
for b in re.split(r'(?=<a href="/historias/)', pag)[1:]:
    m = re.search(r'txtdiv-parag">([\s\S]*?)</div>', b)
    if m: velho[re.match(r'<a href="/historias/([a-z0-9-]+)"', b)[1]] = html.unescape(m[1])
def candidatos(slug, campo, novo):
    t = velho.get(slug) or velho['um-amigo-na-fronteira'].replace('O mais curioso que apesar', 'O mais curioso é que apesar')  # o texto de "Um Amigo" é uma cópia do de "Trilhos"
    fixos = {'name': ['Onça Pintada'], 'local-da-foto': ['Pantanal Matogrossense', 'Parque Provincial La Pyunia, Mendoza, Argentina.', 'Salar de Uyuni, Bolívia.']}
    yield from fixos.get(campo, []); yield novo
    ps = re.split(r'(?<=[a-zé][.!?])(?=[A-ZÀ-Ý])', t)
    if campo == 'keywords':
        for f in ('Exploração.\n.', 'Exploração.', 'Exploração.\n\n.', 'Exploração. .', 'Exploração', 'Exploração.\n'):
            for m, r in itertools.product(('Mato Grosso', 'Mato Grasso'), ('Rio Piquiri', 'Rio Piqueri')):
                yield novo.replace('Onça-pintada', 'Onça Pintada').replace('Panthera onca', 'Panthera Onca').replace('Exploração.', f).replace('Mato Grosso', m).replace('Rio Piquiri', r)
    if campo == L: yield ps[0]
    if campo == 'historia-html': yield from (t, t.strip())
    if campo == H:
        for q, em, a in itertools.product((ps, [p.strip() for p in ps]), (0, 1), ('<p>', '<p id="">')):
            c = [p.replace('Panthera onca', '<em>Panthera onca</em>') for p in q] if em else q
            for sep in ('</p>' + a, '<br><br>', ' <br><br>', '</p>' + a + '\u200d</p>' + a):
                for fim in ('</p>', '</p>' + a + '\u200d</p>'):
                    for esp in ('', ' ', '&nbsp;'): yield a + sep.join(c) + esp + fim
                    yield (a + sep.join(c) + fim).replace('.</p>', '. </p>')

base = [copy.deepcopy(x) for x in json.load(open(R + '/ferramentas/uma-foto/historias-2026-12-25-b.json'))['itens'] if x['slug'] in CRED]
assert len(base) == 12
pt = {x['slug']: x for x in base if x['lingua'] == 'pt'}
antes = {}; semtexto = []
for s, x in pt.items():
    for c, soma in x['antes_sha256'].items():
        a = next((v for v in candidatos(s, c, x['fieldData'].get(c)) if sha(v) == soma), None)
        if a is None: semtexto.append((s, c))
        else: antes[s, c] = a
itens, mostra = [], []
for x in base:
    s, l, f = x['slug'], x['lingua'], x['fieldData']
    assert x['antes_sha256'] == pt[s]['antes_sha256'], 'nas 4 línguas o CMS tinha a mesma cópia do português'
    for slug, campos, tr in TROCAS:
        if slug != s: continue
        a, d = tr[l]
        for c in campos:
            u, v = (a, d); assert f[c].count(u) == 1, (s, l, c, u, f[c].count(u)); f[c] = f[c].replace(u, v)
        mostra.append((s, l, a, d))
    if s == TRILHOS:
        n, r = AVISO[l]; assert f[H].endswith('</p>'); f[H] += f'<p><strong>{n}</strong> {r}</p>'; mostra.append((s, l, '(não havia aviso)', f'{n} {r}'))
    f['historia-html'] = plano(f[H])
    tudo = json.dumps(f, ensure_ascii=False); assert not re.search('[—–]', tudo) and '20 mil' not in tudo and '20.000' not in tudo and '20,000' not in tudo and '20\u00a0000' not in tudo
    itens.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': s, 'lingua': l,
      'antes_esperado': {c: antes[s, c] for c in x['antes_sha256'] if (s, c) in antes}, 'antes_sha256': x['antes_sha256'], 'fieldData': f})
json.dump({'colecao': '64deae254b5dc28b318043ce', 'aviso': 'Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py com o backup; gravar só com PODE GRAVAR. antes_esperado foi provado pelo SHA-256 da exportação; campo ausente dali tem só antes_sha256.', 'itens': itens},
  open(R + '/ferramentas/cms/fila/historias-liberadas-2026-12-25.json', 'w'), ensure_ascii=False, indent=1)

# ---------- página de entrada e script das histórias ----------
e = json.load(open(R + '/v1/uma-foto/entrada-1.0.1.json')); alt = json.load(open(R + '/ferramentas/uma-foto/historias-2026-12-25-alt.json'))['itens']
por = {x['s']: x for x in e['itens']}
for s in CRED:
    o = {'s': s, 'pronta': True, 'c': CRED[s]}
    for l in LG:
        it = next(i for i in itens if i['slug'] == s and i['lingua'] == l); fo = next(i for i in alt if i['slug'] == s and i['lingua'] == l)['fieldData']
        o['f'], o['g'] = fo['thumb-principal']['url'], fo['foto-para-tela-cheia']['url']
        o[l] = {'t': it['fieldData']['name'], 'r': RESUMO[s][l], 'a': ALT_ONCA[l] if s == ONCA else fo['thumb-principal']['alt'], 'h': ('' if l == 'pt' else '/' + l) + '/historias/' + s}
        assert len(RESUMO[s][l]) <= 155, (s, l, len(RESUMO[s][l]))
    if s == ONCA:
        w = [n[:-9] for n in os.listdir(R + '/v1/leves') if n.startswith('6b0870164471991e841d1030') and n.endswith('-960.webp')]; assert len(w) == 1
        o['pos'], o['w'] = '40% 50%', w[0]; assert all(os.path.exists(f'{R}/v1/leves/{w[0]}-{n}.webp') for n in (480, 960, 1600))
    assert set(o) - {'pos', 'w'} == set(por['paepalanthus']) - {'pos', 'w'}, set(o) ^ set(por['paepalanthus'])
    por[s] = o
for l in LG: assert all(por['paepalanthus'][l].keys() == por[s][l].keys() for s in CRED)
json.dump({'v': '1.0.2', 'itens': [por[s] for s in ORDEM]}, open(A + '/entrada-1.0.2.json', 'w'), ensure_ascii=False, separators=(',', ':'))
def uma(t, a, d): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, d)
j = open(R + '/v1/uma-foto/entrada-1.0.1.js').read()
j = uma(j, "var VERSAO = '1.0.1'", "var VERSAO = '1.0.2'")
j = uma(j, '   1.0.1 (25/12/2026) =', '   1.0.2 (25/12/2026) = mais 3 histórias liberadas pelo Alberto (10 ao todo): De Volta às Origens da Terra, Onça-pintada e Nos Trilhos da Vida. Desfazer: 1.0.1.\n   1.0.1 (25/12/2026) =')
open(A + '/entrada-1.0.2.js', 'w').write(j)
j = open(R + '/v1/uma-foto/historia-1.0.2.js').read()
j = uma(j, 'uma-foto/entrada-1.0.1.json', 'uma-foto/entrada-1.0.2.json'); j = uma(j, '(/historias/...). v1.0.2, 25/12/2026.', '(/historias/...). v1.0.3, 25/12/2026.\n   1.0.3 = lê a lista de 10 histórias (entrada-1.0.2.json). Desfazer: 1.0.2.')
open(A + '/historia-1.0.3.js', 'w').write(j)

md = ['# Textos das 3 histórias liberadas (25/12/2026)', '', 'Gerado por `monta.py`. As trocas do campo `historia` valem também para `historia-html`.', '', '## O que mudou, nas 4 línguas']
for s in CRED:
    md += ['', '### ' + pt[s]['fieldData']['name'], '| Língua | Antes | Depois |', '|---|---|---|'] + [f'| {l} | {a} | {d} |' for t, l, a, d in mostra if t == s]
md += ['', '## Texto final']
for i in itens:
    f = i['fieldData']; md += ['', f"### {f['name']} ({i['lingua']})", *(['*Destaque:* ' + f[L], ''] if L in f else ['']), re.sub(r'</?(strong)>', '**', re.sub(r'</?em>', '*', f[H].replace('</p><p>', '\n\n').replace('<p>', '').replace('</p>', '')))]
md += ['', '## Cartões da página de entrada (novos)', '| História | Língua | Resumo | Texto alternativo |', '|---|---|---|---|'] + [f"| {por[s][l]['t']} | {l} | {por[s][l]['r']} | {por[s][l]['a']} |" for s in CRED for l in LG]
open(A + '/TEXTOS.md', 'w').write('\n'.join(md) + '\n')
print(len(itens), 'itens na fila; antes_esperado provado em', len(antes), 'de', sum(len(x['antes_sha256']) for x in pt.values()), 'campos; só com SHA:', semtexto)
