"""Links de volta: dos guias antigos para os parques novos (01/01/2027).
Uso: python3 -B aplicar.py [corpo-vivo.txt]   (padrão: /home/claude/vizinhos-cms.txt, resposta do list_collection_items)
Lê o corpo vivo, confere tudo e só então escreve vizinhos-parques-2027-01-01.json e LEIA.md ao lado deste arquivo. Se algo não bater, para sem escrever nada.
Não usa rede e não grava no CMS. A fila leva o corpo inteiro: se um destes 11 guias mudar antes da gravação, leia o CMS de novo e rode outra vez."""
import html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = '/home/claude/was-mapa-dados'; NOVOS = REPO + '/ferramentas/destinos/parques-30-2027-01'
COL = '6b0837c81c01a8c7356ac72e'; L = ('pt', 'en', 'es', 'fr')
LOC = dict(zip(L, ('64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f')))
VER = dict(zip(L, ('Conheça o destino ›', 'Explore the destination ›', 'Conoce el destino ›', 'Découvrir la destination ›')))
PERTO = ('O que há por perto', 'Por perto', "What's nearby", 'Nearby attractions', 'Nearby', 'Qué hay cerca', 'Cerca', 'À proximité')
RS_SC = ('Rio Grande do Sul e Santa Catarina', 'Rio Grande do Sul and Santa Catarina', 'Rio Grande do Sul y Santa Catarina', 'Rio Grande do Sul et Santa Catarina')
PR = ('Paraná',) * 4; MA = ('Maranhão',) * 4
# ponto da foto que fica à vista no corte do cartão
FOCO = {'superagui-national-park': '55% 20%'}

# guia antigo: (quantos cartões existem hoje, [(guia novo, nome, linha de cima, frase)])
CARTOES = {
 'itatiaia-national-park': (4, [('serra-da-bocaina-national-park', 'Serra da Bocaina', ('Rio de Janeiro e São Paulo', 'Rio de Janeiro and São Paulo', 'Río de Janeiro y São Paulo', 'Rio de Janeiro et São Paulo'),
   ('Do outro lado do vale do Paraíba, com a Trilha do Ouro e as praias de Trindade.', 'Across the Paraíba valley, with the Gold Trail and the beaches of Trindade.', 'Al otro lado del valle del Paraíba, con la Trilha do Ouro y las playas de Trindade.', 'De l’autre côté de la vallée du Paraíba, avec la Trilha do Ouro et les plages de Trindade.'))]),
 'jalapao-state-park': (5, [('chapada-das-mesas-national-park', 'Chapada das Mesas', MA,
   ('Duas cachoeiras grandes no fim de mais uma estrada de areia, no sul do Maranhão.', 'Two great waterfalls at the end of another sand road, in southern Maranhão.', 'Dos grandes cascadas al final de otro camino de arena, en el sur de Maranhão.', 'Deux grandes cascades au bout d’une autre piste de sable, dans le sud du Maranhão.'))]),
 'lencois-maranhenses-national-park': (5, [('chapada-das-mesas-national-park', 'Chapada das Mesas', MA,
   ('O outro lado do estado: morros de topo plano e duas cachoeiras grandes no fim de uma estrada de areia.', 'The other end of the state: flat-topped hills and two great waterfalls at the end of a sand road.', 'El otro lado del estado: cerros de cima plana y dos grandes cascadas al final de un camino de arena.', 'L’autre bout de l’État, avec des collines à sommet plat et deux grandes cascades au bout d’une piste de sable.'))]),
 'serra-da-capivara-national-park': (3, [
  ('catimbau-national-park', 'Catimbau', ('Pernambuco', 'Pernambuco', 'Pernambuco', 'Pernambouc'),
   ('Pinturas antigas e paredões, também na Caatinga.', 'Ancient paintings and cliffs, also in the Caatinga.', 'Pinturas antiguas y paredones, también en la Caatinga.', 'Peintures anciennes et parois, elles aussi dans la Caatinga.')),
  ('sete-cidades-national-park', 'Sete Cidades', ('Norte do Piauí', 'Northern Piauí', 'Norte de Piauí', 'Nord du Piauí'),
   ('Pedras com forma de ruína e pinturas rupestres, a muitas horas de estrada.', 'Rocks shaped like ruins, and rock paintings, many hours away by road.', 'Piedras con forma de ruina y pinturas rupestres, a muchas horas de carretera.', 'Des rochers en forme de ruines et des peintures rupestres, à de nombreuses heures de route.'))]),
 'salvador': (6, [
  ('serra-de-itabaiana-national-park', 'Serra de Itabaiana', ('Sergipe',) * 4,
   ('Poços escuros e trilhas perto de Aracaju.', 'Dark pools and trails near Aracaju.', 'Pozas oscuras y senderos cerca de Aracaju.', 'Bassins sombres et sentiers près d’Aracaju.')),
  ('monte-pascoal-national-park', 'Monte Pascoal', ('Sul da Bahia', 'Southern Bahia', 'Sur de Bahía', 'Sud de Bahia'),
   ('A montanha sagrada, cercada de Mata Atlântica, no município de Porto Seguro.', 'The sacred mountain, ringed by Atlantic Forest, in the municipality of Porto Seguro.', 'La montaña sagrada, rodeada de Mata Atlántica, en el municipio de Porto Seguro.', 'La montagne sacrée, entourée de forêt atlantique, dans la commune de Porto Seguro.'))]),
 'iguazu-national-park': (7, [
  ('campos-gerais-national-park', 'Campos Gerais', PR, ('Do outro lado do mesmo estado: cânions, cachoeiras e araucárias.', 'At the other end of the same state: canyons, waterfalls and araucaria pines.', 'En el otro extremo del mismo estado: cañones, cascadas y araucarias.', 'À l’autre bout du même État, avec des canyons, des cascades et des araucarias.')),
  ('superagui-national-park', 'Superagui', PR, ('O outro extremo do estado: ilhas, praia deserta e Mata Atlântica no litoral.', 'The other end of the state: islands, an empty beach and Atlantic Forest on the coast.', 'El otro extremo del estado: islas, playa desierta y Mata Atlántica en la costa.', 'L’autre extrémité de l’État, avec des îles, une plage déserte et la forêt atlantique sur la côte.')),
  ('serra-geral-national-park', 'Serra Geral', RS_SC, ('O Cânion Fortaleza, na borda do mesmo planalto de lava.', 'Fortaleza Canyon, on the edge of the same lava plateau.', 'El cañón Fortaleza, en el borde de la misma meseta de lava.', 'Le canyon Fortaleza, au bord du même plateau de lave.')),
  ('sao-joaquim-national-park', 'São Joaquim', ('Santa Catarina',) * 4, ('A Pedra Furada e o frio, sobre outro trecho da mesma família de lavas.', 'The Pedra Furada arch and real cold, on another part of the same family of lavas.', 'La Pedra Furada y el frío, sobre otro tramo de la misma familia de lavas.', 'La Pedra Furada et le froid, sur une autre partie de la même famille de laves.'))]),
}
SG, SJ, LP = 'serra-geral-national-park', 'sao-joaquim-national-park', 'lagoa-do-peixe-national-park'
PSG = ('Parque Nacional da Serra Geral', 'Serra Geral National Park', 'Parque Nacional da Serra Geral', 'parc national de la Serra Geral')
# nome que já está no texto: (guia novo, seção, texto em volta com [[...]] no que vira link)
NOMES = {
 'paraty-gold-trail': [('serra-da-bocaina-national-park', 'o-que-fazer', ('Fica no [[Parque Nacional da Serra da Bocaina]].', 'It lies in [[Serra da Bocaina National Park]].', 'Está en el [[Parque Nacional da Serra da Bocaina]].', 'Il se trouve dans le [[parc national de la Serra da Bocaina]].'))],
 'bonito': [('serra-da-bodoquena-national-park', 'natureza', ('O [[Parque Nacional da Serra da Bodoquena]] tem', '[[Serra da Bodoquena National Park]] covers', 'El [[Parque Nacional da Serra da Bodoquena]] tiene', 'Le [[parc national da Serra da Bodoquena]] couvre'))],
 'aparados-da-serra-national-park': [
  (SG, 'inicio', ('É vizinho do [[Parque Nacional da Serra Geral, onde fica o Cânion Fortaleza]].', 'Next door is [[Serra Geral National Park, home of the Fortaleza Canyon]].', 'Es vecino del [[Parque Nacional da Serra Geral, donde está el cañón Fortaleza]].', 'Il est voisin du [[parc national de la Serra Geral, où se trouve le canyon Fortaleza]].')),
  (SG, 'seguranca', ('no [[Cânion Fortaleza]],', 'at [[Cânion Fortaleza]],', 'en el [[Cânion Fortaleza]],', 'au [[Cânion Fortaleza]],')),
  (SG, 'historia', ('um vizinho, o [[%s]].' % PSG[0], 'a neighbour, [[%s]].' % PSG[1], 'un vecino, el [[%s]].' % PSG[2], 'un voisin, le [[%s]].' % PSG[3])),
  (SG, 'historia', ('Criação do [[%s]], ao lado' % PSG[0], '[[%s]] is created next door' % PSG[1], 'Creación del [[%s]], al lado' % PSG[2], 'Création du [[%s]], voisin' % PSG[3]))],
}
# frase nova: (seção, modo, texto com [[guia|nome]]); 'fim' = no fim do primeiro parágrafo; 'novo' = parágrafo próprio no fim da seção
FRASES = {
 'jericoacoara-national-park': ('como-chegar', 'novo', (
  'Para juntar praia e serra, o [[ubajara-national-park|Parque Nacional de Ubajara]] fica no outro extremo do Ceará. Reserve um dia só para a estrada.',
  'To combine beach and hills, [[ubajara-national-park|Ubajara National Park]] is on the other side of Ceará. Keep a day just for the road.',
  'Para combinar playa y sierra, el [[ubajara-national-park|Parque Nacional de Ubajara]] está al otro lado de Ceará. Reserva un día solo para la carretera.',
  'Pour combiner plage et montagne, le [[ubajara-national-park|parc national d’Ubajara]] se trouve de l’autre côté du Ceará. Gardez une journée rien que pour la route.')),
 'emas-national-park': ('natureza', 'fim', (
  'Para ver o mesmo cerrado ao lado de uma capital, há o [[brasilia-national-park|Parque Nacional de Brasília]].',
  'To see the same cerrado on a capital city’s doorstep, there is [[brasilia-national-park|Brasília National Park]].',
  'Para ver el mismo cerrado junto a una capital está el [[brasilia-national-park|Parque Nacional de Brasilia]].',
  'Pour voir le même cerrado aux portes d’une capitale, il y a le [[brasilia-national-park|parc national de Brasília]].')),
 'aparados-da-serra-national-park': ('como-chegar', 'novo', (
  f'Para seguir viagem, há mais dois parques nacionais: o [[{SJ}|Parque Nacional de São Joaquim]], em Santa Catarina, mais ao norte, na mesma serra, e o [[{LP}|Parque Nacional da Lagoa do Peixe]], no litoral do Rio Grande do Sul.',
  f'To carry on travelling, there are two more national parks: [[{SJ}|São Joaquim National Park]], in Santa Catarina, further north on the same range, and [[{LP}|Lagoa do Peixe National Park]], on the coast of Rio Grande do Sul.',
  f'Para seguir el viaje hay otros dos parques nacionales: el [[{SJ}|Parque Nacional de São Joaquim]], en Santa Catarina, más al norte, en la misma sierra, y el [[{LP}|Parque Nacional da Lagoa do Peixe]], en el litoral de Rio Grande do Sul.',
  f'Pour continuer le voyage, il y a deux autres parcs nationaux\u00a0: le [[{SJ}|parc national de São Joaquim]], dans l’État de Santa Catarina, plus au nord, sur la même chaîne, et le [[{LP}|parc national de la Lagoa do Peixe]], sur la côte du Rio Grande do Sul.')),
}
FORTALEZA = ('Cânion Fortaleza', 'Fortaleza Canyon', 'Cañón Fortaleza', 'Canyon Fortaleza')   # Aparados: o cartão inteiro vira link
GUIAS = list(CARTOES) + list(NOMES) + [x for x in FRASES if x not in NOMES]

def para(cond, *m):
    if not cond: raise SystemExit('PAROU, nada foi escrito: ' + ' | '.join(map(str, m)))
def url(slug, l): return ('' if l == 'pt' else '/' + l) + '/destinations/' + slug
def um(c, a, *onde): para(c.count(a) == 1, *onde, f'{c.count(a)} vezes', a[:110]); return c.index(a)
def secao(c, nome, *onde):
    i = um(c, f'<section id="{nome}"', *onde); return i, c.index('</section>', i)
def fecha(c, i):
    """posição do </div> que fecha o <div que começa em i"""
    n = 0
    for m in re.finditer(r'<div\b|</div>', c[i:]):
        n += 1 if m[0] != '</div>' else -1
        if n == 0: return i + m.start()
    para(False, 'div sem fim', i)
def liga(slug, nome, l): return f'<a href="{url(slug, l)}" class="dw-link">{nome}</a>'

def foto(slug, l, _c={}):
    """endereço (800) e texto alternativo da capa do guia novo, no JSON já gerado; confere o arquivo no repositório"""
    if slug not in _c:
        d = json.load(open(f'{NOVOS}/{slug}.json')); d = d if isinstance(d, list) else d['itens']; _c[slug] = {}
        for it in d:
            m = re.search(r'<img src="([^"]+)-1600\.webp"[^>]*? alt="([^"]+)" class="ds-hero-img"', it['fieldData']['corpo']); para(m, slug, 'capa não achada')
            arq = m[1].split('workers.dev/')[1] + '-800.webp'; para('/leves-h/' in arq and os.path.exists(f'{REPO}/{arq}'), slug, 'foto não existe', arq)
            _c[slug][it['cmsLocaleId']] = (m[1] + '-800.webp', html.unescape(m[2]))
    return _c[slug][LOC[l]]

def cartao(slug, nome, meta, frase, l, q):
    src, alt = foto(slug, l); foco = f' style={q}object-position:{FOCO[slug]}{q}' if slug in FOCO else ''
    para(not any(x in alt + nome + meta + frase for x in '<>&"\''), slug, l, 'caractere que quebra o HTML')
    return (f'<a href={q}{url(slug, l)}{q} class={q}ds-card ds-card-link{q}><img src={q}{src}{q} loading={q}lazy{q} alt={q}{alt}{q} class={q}ds-card-img{q}{foco}><div class={q}ds-card-body{q}><div class={q}ds-meta{q}>{meta}</div>'
            f'<h3 class={q}dw-card-h{q}>{nome}</h3><p class={q}dw-card-p{q}>{frase}</p><div class={q}ds-more{q}>{VER[l]}</div></div></a>')

def troca(s, l, c, nota):
    k = L.index(l)
    if s in CARTOES:
        tem, novos = CARTOES[s]; hs = [m for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>', c) if html.unescape(m[1]) in PERTO]; para(len(hs) == 1, s, l, 'seção "Por perto"', len(hs))
        m = re.compile(r'<div class=(["\'])dw-cards\1>').search(c, hs[0].end()); h = c.find('<h2', hs[0].end()); para(m and m.start() < h, s, l, 'sem cartões')
        f = fecha(c, m.start()); grade = c[m.start():f]; n = len(re.findall(r'class=["\']ds-card(?: ds-card-link)?["\']', grade)); para(f < h and n == tem, s, l, 'cartões', n, 'esperados', tem)
        total = tem + len(novos); para(total % 3 != 1, s, l, 'cartão sozinho', total)
        c = c[:f] + ''.join(cartao(z, nome, me[k], fr[k], l, m[1]) for z, nome, me, fr in novos) + c[f:]
        for z, nome, me, fr in novos: nota.append((z, f'cartão em "{hs[0][1]}"', f'{nome} ({me[k]}). {fr[k]}'))
    for z, sec, t in NOMES.get(s, []):
        a, n, d = re.fullmatch(r'(.*?)\[\[(.+?)\]\](.*)', t[k]).groups(); i, f = secao(c, sec, s, l); trecho = c[i:f]; um(trecho, a + n + d, s, l, sec)
        c = c[:i] + trecho.replace(a + n + d, a + liga(z, n, l) + d) + c[f:]; nota.append((z, f'link no texto que já existia, seção {sec}', f'{a}[{n}]{d}'))
    if s == 'aparados-da-serra-national-park':
        i, f = secao(c, 'o-que-fazer', s, l); t = c[i:f]
        m = [x for x in re.finditer(r'<div class="ds-card"><div class="ds-card-body">((?:<div class="ds-meta">[^<]*</div>)<h3 class="dw-card-h">([^<]*)</h3><p class="dw-card-p">[^<]*</p>)</div></div>', t) if x[2] == FORTALEZA[k]]; para(len(m) == 1, s, l, 'cartão Fortaleza', len(m)); m = m[0]
        c = c[:i] + t[:m.start()] + f'<a href="{url(SG, l)}" class="ds-card ds-card-link"><div class="ds-card-body">{m[1]}<div class="ds-more">{VER[l]}</div></div></a>' + t[m.end():] + c[f:]
        nota.append((SG, 'o cartão que já existia virou link', f'{m[2]}: {VER[l]}'))
    if s in FRASES:
        sec, modo, t = FRASES[s]; i, f = secao(c, sec, s, l); novo = re.sub(r'\[\[([^|]+)\|([^\]]+)\]\]', lambda m: liga(m[1], m[2], l), t[k])
        if modo == 'fim': p = c.index('</p>', i); para(p < f, s, l, 'parágrafo'); c = c[:p] + ' ' + novo + c[p:]
        else: fim = '</div></div>'; para(c[i:f].endswith(fim), s, l, 'fim da seção'); p = f - len('</div>'); c = c[:p] + f'<p class="dw-p">{novo}</p>' + c[p:]
        nota.append((', '.join(re.findall(r'\[\[([^|]+)\|', t[k])), f'frase nova, seção {sec}', re.sub(r'\[\[[^|]+\|([^\]]+)\]\]', r'[\1]', t[k])))
    return c

def main():
    t = open(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/vizinhos-cms.txt', encoding='utf-8').read(); d = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]; d = d.get('result', d)
    lc = {v: k for k, v in LOC.items()}; vivo = {(x['fieldData']['slug'], lc[x['cmsLocaleId']]): x for x in d['items']}
    para(len(d['items']) == len(vivo) and set(vivo) == {(s, l) for s in GUIAS for l in L}, 'os guias lidos não são os 11 em 4 línguas', len(d['items']))
    fila, notas = [], {}
    for s in GUIAS:
        for l in L:
            x = vivo[s, l]; a = x['fieldData']['corpo']; para(not x['isDraft'] and not x['isArchived'], s, l, 'rascunho')
            alvo = {z[0] for z in CARTOES.get(s, (0, []))[1]} | {z[0] for z in NOMES.get(s, [])} | set(re.findall(r'\[\[([^|]+)\|', FRASES.get(s, ('', '', ('',)))[2][0]))
            for z in alvo: para('/destinations/' + z not in a, s, l, 'já tem link para', z)
            c = troca(s, l, a, notas.setdefault((s, l), []))
            for z in alvo: para(url(z, l) in c and os.path.exists(f'{NOVOS}/{z}.py'), s, l, z)
            for tag in ('div', 'a', 'p', 'section', 'h3'): para(len(re.findall(rf'<{tag}\b', c)) - len(re.findall(rf'<{tag}\b', a)) == c.count(f'</{tag}>') - a.count(f'</{tag}>'), s, l, 'HTML aberto', tag)
            js = lambda y: re.findall(r'<script.*?</script>', y, re.S); para(js(c) == js(a), s, l, 'dados estruturados mudaram')
            fila.append({'id': x['id'], 'cmsLocaleId': LOC[l], 'fieldData': {'corpo': c}})
    with open(f'{AQUI}/vizinhos-parques-2027-01-01.json', 'w', encoding='utf-8') as g: json.dump({'colecao': COL, 'itens': fila}, g, ensure_ascii=False, indent=0)
    with open(f'{AQUI}/LEIA.md', 'w', encoding='utf-8') as g:
        g.write('# Links de volta: dos guias antigos para os parques novos (01/01/2027)\n\n'
                f'{len(GUIAS)} guias, {len(fila)} textos. Fila: `vizinhos-parques-2027-01-01.json` (só o campo `corpo`). Montar de novo: `python3 -B aplicar.py <resposta do CMS>`.\n\n'
                '- Gravar e publicar só depois que os 30 guias novos estiverem no ar: antes disso os links dão erro 404.\n'
                '- A fila leva o corpo inteiro. Se um destes guias mudar antes de gravar, leia o CMS de novo e rode o script.\n'
                '- As relações vêm do "Por perto e parecidos" e das perguntas dos guias novos. Eles não dão distância em km, então nenhuma foi escrita.\n'
                '- Salvador: a Serra de Itabaiana seria o 7º cartão e ficaria sozinha na linha de três. Entrou também o Monte Pascoal, guia novo que cita Salvador (não estava na lista do pedido).\n'
                '- Entre colchetes, o que é link.\n')
        for s in GUIAS:
            g.write(f'\n## {s}\n')
            for l in L:
                g.write(f'\n**{l}**\n'); [g.write(f'- {t}\n  - {onde}, para `{z}`\n') for z, onde, t in notas[s, l]]
    print('ok', len(GUIAS), 'guias,', len(fila), 'textos')
main()
