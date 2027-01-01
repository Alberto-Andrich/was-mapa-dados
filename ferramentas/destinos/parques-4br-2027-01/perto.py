"""Links deste lote (01/01/2027), somados ao "Por perto" de cada texto: entre Nascentes do Rio Parnaíba e Boqueirão da Onça, e para Albardão e Grande Sertão Veredas, já publicados. Os outros links para guias publicados estão nos próprios textos.
PERTO[guia] = [(guia vizinho, [pt, en, es, fr])], cada língua = (linha de cima, nome, frase). gerar.py põe o endereço, com a língua, e pula o que o texto já tiver.
MAIS[guia] = frase somada à abertura do "Por perto", porque a do texto não serve ao cartão novo. Só entra junto com o cartão.
Nada aqui aponta para o Araguaia, que espera decisão do Alberto."""
def q(meta, nome, *frases):
    m = (meta,) * 4 if isinstance(meta, str) else meta; return [(m[i], nome, frases[i]) for i in range(4)]
CARTAO = {
 'nascentes-do-rio-parnaiba-national-park': q(('Piauí, Maranhão, Tocantins e Bahia', 'Piauí, Maranhão, Tocantins and Bahia', 'Piauí, Maranhão, Tocantins y Bahía', 'Piauí, Maranhão, Tocantins et Bahia'), 'Nascentes do Rio Parnaíba',
  'As onças do Cerrado, na terra onde nasce um grande rio. Só com autorização.', 'The jaguars of the Cerrado, where a great river begins. Permit only.', 'Los jaguares del Cerrado, donde nace un gran río. Solo con autorización.', 'Les jaguars du Cerrado, là où naît un grand fleuve. Sur autorisation seulement.'),
 'boqueirao-da-onca-national-park': q(('Bahia', 'Bahia', 'Bahía', 'Bahia'), 'Boqueirão da Onça',
  'As onças da Caatinga e a volta da arara-azul-de-lear. Sem visita organizada.', 'The jaguars of the Caatinga and the return of Lear’s macaw. No organised visits.', 'Los jaguares de la Caatinga y el regreso del guacamayo de Lear. Sin visitas organizadas.', 'Les jaguars de la Caatinga et le retour de l’ara de Lear. Pas de visites organisées.'),
 'grande-sertao-veredas-national-park': q(('Minas Gerais e Bahia', 'Minas Gerais and Bahia', 'Minas Gerais y Bahía', 'Minas Gerais et Bahia'), 'Grande Sertão Veredas',
  'Outras veredas de buriti, na terra dos livros de Guimarães Rosa.', 'More palm-lined wetlands, in the country of Guimarães Rosa’s books.', 'Otras veredas de palma buriti, en la tierra de los libros de Guimarães Rosa.', 'D’autres veredas à palmiers buriti, au pays des livres de Guimarães Rosa.'),
 'albardao-national-park': q('Rio Grande do Sul', 'Albardão',
  'Outro parque de mar, criado em 2026 no extremo sul. Ainda sem visita.', 'Another marine park, created in 2026 in the far south. No visits yet.', 'Otro parque de mar, creado en 2026 en el extremo sur. Aún sin visitas.', 'Un autre parc marin, créé en 2026 à l’extrême sud. Pas encore de visites.'),
}
PARES = [('nascentes-do-rio-parnaiba', 'boqueirao-da-onca')]   # nos dois sentidos
SO_IDA = [('nascentes-do-rio-parnaiba', 'grande-sertao-veredas'), ('ilhas-dos-currais-marine', 'albardao')]   # a volta de Grande Sertão está em volta/aplicar.py; Albardão fica sem volta
P = '-national-park'; PERTO = {}
for a, b in PARES + [(b, a) for a, b in PARES] + SO_IDA: PERTO.setdefault(a + P, []).append((b + P, CARTAO[b + P]))
MAIS = {
 'nascentes-do-rio-parnaiba-national-park': ('Boqueirão da Onça e Grande Sertão Veredas ficam longe: entram aqui para comparar.', 'Boqueirão da Onça and Grande Sertão Veredas are far away: they are here for comparison.', 'Boqueirão da Onça y Grande Sertão Veredas quedan lejos: están aquí para comparar.', 'Boqueirão da Onça et Grande Sertão Veredas sont loin : ils figurent ici pour comparer.'),
 'boqueirao-da-onca-national-park': ('Nascentes do Rio Parnaíba é a exceção: lá só se entra com autorização.', 'Nascentes do Rio Parnaíba is the exception: you can only enter with a permit.', 'Nascentes do Rio Parnaíba es la excepción: allí solo se entra con autorización.', 'Nascentes do Rio Parnaíba est l’exception : on n’y entre que sur autorisation.'),
}
