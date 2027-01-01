"""Links deste lote (01/01/2027), somados ao "Por perto" de cada texto: entre os sete, e para Wrangell-St. Elias e Isle Royale, do lote 10d. Os outros links para guias publicados estão nos próprios textos.
PERTO[guia] = [(guia vizinho, [pt, en, es, fr])], cada língua = (linha de cima, nome, frase). gerar.py põe o endereço, com a língua, e pula o que o texto já tiver.
MAIS[guia] = frase somada à abertura do "Por perto", quando a do texto não serve ao cartão novo. Só entra junto com o cartão."""
def q(meta, nome, *frases):
    m = (meta,) * 4 if isinstance(meta, str) else meta; return [(m[i], nome, frases[i]) for i in range(4)]
AK = ('Alasca', 'Alaska', 'Alaska', 'Alaska')
CARTAO = {
 'gates-of-the-arctic-national-park': q(AK, 'Gates of the Arctic', 'A cordilheira Brooks, no norte, sem estrada e sem trilha.', 'The Brooks Range, in the north, with no roads and no trails.', 'La cordillera Brooks, en el norte, sin carreteras ni senderos.', 'La chaîne Brooks, dans le nord, sans route ni sentier.'),
 'lake-clark-national-park': q(AK, 'Lake Clark', 'Ursos na praia e dois vulcões, a sudoeste de Anchorage.', 'Bears on the beach and two volcanoes, southwest of Anchorage.', 'Osos en la playa y dos volcanes, al suroeste de Anchorage.', 'Des ours sur la plage et deux volcans, au sud-ouest d’Anchorage.'),
 'kobuk-valley-national-park': q(AK, 'Kobuk Valley', 'Dunas e caribus ao norte do Círculo Polar. Chega-se por Kotzebue.', 'Dunes and caribou north of the Arctic Circle. You get there through Kotzebue.', 'Dunas y caribúes al norte del Círculo Polar. Se llega por Kotzebue.', 'Des dunes et des caribous au nord du cercle polaire. On y va par Kotzebue.'),
 'cuyahoga-valley-national-park': q('Ohio', 'Cuyahoga Valley', 'Cachoeiras, castores e a trilha de um canal antigo, entre Cleveland e Akron.', 'Waterfalls, beavers and an old canal trail, between Cleveland and Akron.', 'Cascadas, castores y el sendero de un canal antiguo, entre Cleveland y Akron.', 'Des cascades, des castors et le sentier d’un ancien canal, entre Cleveland et Akron.'),
 'indiana-dunes-national-park': q('Indiana', 'Indiana Dunes', 'Dunas, brejos e praia no lago Michigan, perto de Chicago.', 'Dunes, wetlands and beaches on Lake Michigan, near Chicago.', 'Dunas, humedales y playa en el lago Míchigan, cerca de Chicago.', 'Des dunes, des marais et des plages sur le lac Michigan, près de Chicago.'),
 'hot-springs-national-park': q('Arkansas', 'Hot Springs', 'Água termal e casas de banho antigas, no meio de uma cidade.', 'Thermal water and old bathhouses, in the middle of a city.', 'Agua termal y casas de baños antiguas, en medio de una ciudad.', 'De l’eau thermale et d’anciens établissements de bains, au milieu d’une ville.'),
 'gateway-arch-national-park': q('Missouri', 'Gateway Arch', 'Outro parque de cidade: o arco de St. Louis, à beira do Mississippi.', 'Another city park: the St. Louis arch, on the banks of the Mississippi.', 'Otro parque de ciudad: el arco de San Luis, a orillas del Misisipi.', 'Un autre parc en ville : l’arche de Saint-Louis, au bord du Mississippi.'),
 'wrangell-st-elias-national-park': q(AK, 'Wrangell-St. Elias', 'O maior parque do país, com estrada de terra até Kennecott.', 'The largest park in the country, with a dirt road to Kennecott.', 'El mayor parque del país, con un camino de tierra hasta Kennecott.', 'Le plus grand parc du pays, avec une route de terre jusqu’à Kennecott.'),
 'isle-royale-national-park': q('Michigan', 'Isle Royale', 'Outro parque dos Grandes Lagos: uma ilha de alces e lobos. Fecha no inverno.', 'Another Great Lakes park: an island of moose and wolves. Closed in winter.', 'Otro parque de los Grandes Lagos: una isla de alces y lobos. Cierra en invierno.', 'Un autre parc des Grands Lacs : une île d’élans et de loups. Fermée en hiver.'),
}
PARES = [('gates-of-the-arctic', 'kobuk-valley'), ('gates-of-the-arctic', 'lake-clark'), ('lake-clark', 'kobuk-valley'), ('cuyahoga-valley', 'indiana-dunes'), ('hot-springs', 'gateway-arch')]   # nos dois sentidos
SO_IDA = [('gates-of-the-arctic', 'wrangell-st-elias'), ('lake-clark', 'wrangell-st-elias'), ('indiana-dunes', 'isle-royale')]   # a volta está em volta/aplicar.py
P = '-national-park'; PERTO = {}
for a, b in PARES + [(b, a) for a, b in PARES] + SO_IDA: PERTO.setdefault(a + P, []).append((b + P, CARTAO[b + P]))
MAIS = {
 'cuyahoga-valley-national-park': ('Indiana Dunes, mais a oeste, troca a pedra por areia.', 'Indiana Dunes, further west, swaps the rock for sand.', 'Indiana Dunes, más al oeste, cambia la piedra por arena.', 'Plus à l’ouest, Indiana Dunes remplace la roche par le sable.'),
 'lake-clark-national-park': ('Gates of the Arctic e Kobuk Valley ficam no norte e pedem outros voos.', 'Gates of the Arctic and Kobuk Valley are in the north and need other flights.', 'Gates of the Arctic y Kobuk Valley están en el norte y piden otros vuelos.', 'Gates of the Arctic et Kobuk Valley sont dans le nord et demandent d’autres vols.'),
}
