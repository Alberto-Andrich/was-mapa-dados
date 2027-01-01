"""Links deste lote (01/01/2027), somados ao "Por perto" de cada texto. Os outros links, entre os catorze e para guias publicados, já estão nos próprios textos.
PERTO[guia] = [(guia vizinho, [pt, en, es, fr])], cada língua = (linha de cima, nome, frase). gerar.py põe o endereço, com a língua, e pula o que o texto já tiver.
MAIS[guia] = frase somada à abertura do "Por perto", porque a do texto não serve ao cartão novo. Só entra junto com o cartão.
Nada aqui aponta para o Araguaia nem para o Rio Tanaru, que esperam decisão do Alberto."""
def q(meta, nome, *frases):
    m = (meta,) * 4 if isinstance(meta, str) else meta; return [(m[i], nome, frases[i]) for i in range(4)]
CARTAO = {
 'juruena-national-park': q(('Mato Grosso e Amazonas', 'Mato Grosso and Amazonas', 'Mato Grosso y Amazonas', 'Mato Grosso et Amazonas'), 'Juruena',
  'O Salto Augusto e um rio sem barragem. Sem visita organizada.', 'The Salto Augusto falls and a river with no dams. No organised visits.', 'El Salto Augusto y un río sin represas. Sin visitas organizadas.', 'Le Salto Augusto et une rivière sans barrage. Pas de visites organisées.'),
 'acari-national-park': q('Amazonas', 'Acari',
  'Quatro rios de mata fechada, criado em 2016. Sem visita organizada.', 'Four rivers in dense forest, a park created in 2016. No organised visits.', 'Cuatro ríos de selva cerrada, creado en 2016. Sin visitas organizadas.', 'Quatre rivières en pleine forêt, un parc créé en 2016. Pas de visites organisées.'),
 'mapinguari-national-park': q(('Amazonas e Rondônia', 'Amazonas and Rondônia', 'Amazonas y Rondônia', 'Amazonas et Rondônia'), 'Mapinguari',
  'Floresta e savana entre o Madeira e o Purus, sem visita organizada.', 'Forest and savanna between the Madeira and the Purus, with no organised visits.', 'Selva y sabana entre el Madeira y el Purus, sin visitas organizadas.', 'Forêt et savane entre le Madeira et le Purus, sans visites organisées.'),
 'pacaas-novos-national-park': q('Rondônia', 'Pacaás Novos',
  'A serra mais alta de Rondônia, em terra indígena. Só com duas autorizações.', 'The highest range in Rondônia, on Indigenous land. Two permits required.', 'La sierra más alta de Rondônia, en tierra indígena. Solo con dos autorizaciones.', 'La plus haute serra du Rondônia, en terre autochtone. Deux autorisations obligatoires.'),
 'serra-do-pardo-national-park': q('Pará', 'Serra do Pardo',
  'Uma serra pouco estudada na Terra do Meio. Não recebe turistas.', 'A little-studied range in the Terra do Meio. Not open to tourists.', 'Una sierra poco estudiada en la Terra do Meio. No recibe turistas.', 'Une serra peu étudiée dans la Terra do Meio. Fermée aux touristes.'),
 'jamanxim-national-park': q('Pará', 'Jamanxim',
  'O parque que a BR-163 atravessa. Também sem visita organizada.', 'The park crossed by the BR-163 highway. No organised visits either.', 'El parque que cruza la carretera BR-163. Tampoco tiene visitas organizadas.', 'Le parc que traverse la route BR-163. Pas de visites organisées non plus.'),
 'ilhas-dos-currais-marine-national-park': q('Paraná', 'Ilhas dos Currais',
  'Ninhos de fragata e atobá no mar. O passeio é de barco, sem desembarcar.', 'Frigatebird and booby nests out at sea. You go by boat, without landing.', 'Nidos de fragatas y piqueros en el mar. Se visitan en barco, sin desembarcar.', 'Des nids de frégates et de fous en pleine mer. On y va en bateau, sans débarquer.'),
 'serra-das-lontras-national-park': q(('Bahia', 'Bahia', 'Bahía', 'Bahia'), 'Serra das Lontras',
  'Aves raras na mata acima do cacau. Fale antes com o ICMBio.', 'Rare birds in the forest above the cacao. Contact the park agency first.', 'Aves raras en el bosque, por encima del cacao. Habla antes con el ICMBio.', 'Des oiseaux rares dans la forêt, au-dessus du cacao. Contactez d’abord l’ICMBio.'),
}
PARES = [('juruena', 'acari'), ('mapinguari', 'pacaas-novos'), ('serra-do-pardo', 'jamanxim')]   # nos dois sentidos
SO_IDA = [('guaricana', 'ilhas-dos-currais-marine'), ('alto-cariri', 'serra-das-lontras')]   # a volta destes dois está em volta-9br/aplicar.py
P = '-national-park'; PERTO = {}
for a, b in PARES + [(b, a) for a, b in PARES] + SO_IDA: PERTO.setdefault(a + P, []).append((b + P, CARTAO[b + P]))
MAIS = {
 'juruena-national-park': ('O menos distante é o Acari, que também não tem visita organizada.', 'The least distant is Acari, which has no organised visits either.', 'El menos lejano es Acari, que tampoco tiene visitas organizadas.', 'Le moins éloigné est l’Acari, qui n’a pas non plus de visites organisées.'),
 'jamanxim-national-park': ('A Serra do Pardo fica na bacia ao lado, a do Xingu.', 'Serra do Pardo lies in the next basin, that of the Xingu.', 'La Serra do Pardo queda en la cuenca de al lado, la del Xingu.', 'La Serra do Pardo se trouve dans le bassin voisin, celui du Xingu.'),
}
