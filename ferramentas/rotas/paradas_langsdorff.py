"""18/12/2026: paradas da rota "Expedição Langsdorff" (id langsdorff) no Mapa da aventura (item técnico do dossiê 2210).
Grava em v1/mapa-paradas.json e v1/rotas-paradas.json (mesmo formato) e acerta np em v1/rotas-indice.json.
Fatos: perfil barao-de-langsdorff (CMS, conferido em 16/12); Santarém em 1/7/1828 e chegada ao Rio em 13/3/1829 (Wikipédia en
"Georg von Langsdorff"); Cuiabá em 30/1/1827 (Revista Brasileira de Geografia, IBGE); saída do Rio em setembro de 1825
(título do "Esboço da viagem" de Hercule Florence, 1875). Local da morte de Taunay no Guaporé: aproximado.
Desfazer: apagar a chave 'langsdorff' dos dois arquivos e voltar np para 0."""
import json
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def N(x): return L(x, x, x, x)
P = [
 [-43.17, -22.91, 'i', L('Rio de Janeiro', 'Rio de Janeiro', 'Río de Janeiro', 'Rio de Janeiro'), L('set. 1825', 'Sep. 1825', 'sep. 1825', 'sept. 1825'),
  L('Saída para São Paulo, onde a expedição preparou a viagem pelos rios.', 'Departure for São Paulo, where the expedition prepared the river journey.',
    'Salida hacia São Paulo, donde la expedición preparó el viaje por los ríos.', 'Départ pour São Paulo, où l’expédition prépara le voyage par les rivières.')],
 [-47.52, -23.21, 'p', N('Porto Feliz'), L('22 jun. 1826', '22 Jun. 1826', '22 jun. 1826', '22 juin 1826'),
  L('Partida de canoa pelo Tietê, com cerca de 40 pessoas, entre cientistas, remadores, guias e auxiliares.', 'Departure by canoe down the Tietê, with about 40 people: scientists, paddlers, guides and helpers.',
    'Salida en canoa por el Tietê, con unas 40 personas entre científicos, remeros, guías y auxiliares.', 'Départ en canoë sur le Tietê, avec une quarantaine de personnes : savants, pagayeurs, guides et aides.')],
 [-56.1, -15.6, 'p', N('Cuiabá'), L('30 jan. 1827', '30 Jan. 1827', '30 ene. 1827', '30 janv. 1827'),
  L('Chegada à capital de Mato Grosso, depois do Paraná, do Pardo, do Taquari e do Paraguai. A expedição ficou quase um ano na região.', 'Arrival in the capital of Mato Grosso, after the Paraná, Pardo, Taquari and Paraguay rivers. The expedition spent almost a year in the region.',
    'Llegada a la capital de Mato Grosso, tras los ríos Paraná, Pardo, Taquari y Paraguay. La expedición pasó casi un año en la región.', 'Arrivée dans la capitale du Mato Grosso, après le Paraná, le Pardo, le Taquari et le Paraguay. L’expédition resta près d’un an dans la région.')],
 [-59.95, -15.0, 'p', L('Rio Guaporé', 'Guaporé River', 'Río Guaporé', 'Rio Guaporé'), L('jan. 1828', 'Jan. 1828', 'ene. 1828', 'janv. 1828'),
  L('No ramo de Riedel e Taunay, o desenhista Adrien Taunay, de 24 anos, morreu afogado no Guaporé. Local aproximado.', 'On the branch of Riedel and Taunay, the artist Adrien Taunay, aged 24, drowned in the Guaporé. Approximate location.',
    'En el ramal de Riedel y Taunay, el dibujante Adrien Taunay, de 24 años, murió ahogado en el Guaporé. Lugar aproximado.', 'Sur la branche de Riedel et Taunay, le dessinateur Adrien Taunay, 24 ans, se noya dans le Guaporé. Lieu approximatif.')],
 [-58.25, -8.9, 'p', N('Salto Augusto'), L('20 mai. 1828', '20 May 1828', '20 may. 1828', '20 mai 1828'),
  L('No Juruena, as febres derrubaram quase todos. Langsdorff anotou que todos à sua volta estavam doentes; a doença lhe tirou a memória e a razão.', 'On the Juruena, fevers struck down almost everyone. Langsdorff noted that everyone around him was ill; the illness took his memory and reason.',
    'En el Juruena, las fiebres abatieron a casi todos. Langsdorff anotó que todos a su alrededor estaban enfermos; la enfermedad le quitó la memoria y la razón.', 'Sur le Juruena, les fièvres frappèrent presque tout le monde. Langsdorff nota que tous autour de lui étaient malades ; la maladie lui ôta la mémoire et la raison.')],
 [-54.71, -2.44, 'p', N('Santarém'), L('1 jul. 1828', '1 Jul. 1828', '1 jul. 1828', '1ᵉʳ juil. 1828'),
  L('Langsdorff, Florence e Rubtsov chegam ao Amazonas pelo Tapajós.', 'Langsdorff, Florence and Rubtsov reach the Amazon by way of the Tapajós.',
    'Langsdorff, Florence y Rubtsov llegan al Amazonas por el Tapajós.', 'Langsdorff, Florence et Rubtsov atteignent l’Amazone par le Tapajós.')],
 [-48.49, -1.46, 'f', N('Belém'), L('1828–1829', '1828–1829', '1828–1829', '1828–1829'),
  L('Os dois grupos se reencontram e voltam de navio ao Rio de Janeiro, onde chegam em 13 de março de 1829.', 'The two groups meet again and return by ship to Rio de Janeiro, arriving on 13 March 1829.',
    'Los dos grupos se reencuentran y vuelven en barco a Río de Janeiro, adonde llegan el 13 de marzo de 1829.', 'Les deux groupes se retrouvent et rentrent en bateau à Rio de Janeiro, où ils arrivent le 13 mars 1829.')],
]
for f, k in (('v1/mapa-paradas.json', 'rotas'), ('v1/rotas-paradas.json', 'paradas')):
    d = json.load(open(f)); d[k]['langsdorff'] = P
    open(f, 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
f = 'v1/rotas-indice.json'; d = json.load(open(f))
for r in d['rotas']:
    if r['id'] == 'langsdorff': r['np'] = len(P)
open(f, 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
print('ok', len(P))
