"""Links entre os dez guias deste lote (01/01/2027), somados ao "Por perto" de cada texto. Os links para guias já publicados estão nos próprios textos; Boa Nova e Descobrimento já se ligam ali.
PERTO[guia] = [(guia vizinho, [pt, en, es, fr])], cada língua = (linha de cima, nome, frase). gerar.py põe o endereço, com a língua, e pula o que o texto já tiver."""
CARTAO = {
 'serra-do-divisor-national-park': [('Acre', 'Serra do Divisor', 'Outra Amazônia: montanhas na fronteira com o Peru.'), ('Acre', 'Serra do Divisor', 'Another Amazon: mountains on the border with Peru.'), ('Acre', 'Serra do Divisor', 'Otra Amazonia: montañas en la frontera con Perú.'), ('Acre', 'Serra do Divisor', 'Une autre Amazonie : des montagnes à la frontière du Pérou.')],
 'virua-national-park': [('Roraima', 'Viruá', 'A Amazônia plana: areia branca e muitas aves.'), ('Roraima', 'Viruá', 'The flat Amazon: white sand and many birds.'), ('Roraima', 'Viruá', 'La Amazonia llana: arena blanca y muchas aves.'), ('Roraima', 'Viruá', 'L’Amazonie plate : du sable blanc et beaucoup d’oiseaux.')],
 'channel-islands-national-park': [('Califórnia', 'Channel Islands', 'Cinco ilhas sem carro, aonde se vai de barco.'), ('California', 'Channel Islands', 'Five islands without cars, reached by boat.'), ('California', 'Channel Islands', 'Cinco islas sin coches, adonde se va en barco.'), ('Californie', 'Channel Islands', 'Cinq îles sans voiture, où l’on va en bateau.')],
 'dry-tortugas-national-park': [('Flórida', 'Dry Tortugas', 'Um forte de tijolo numa ilhota, com recifes ao lado.'), ('Florida', 'Dry Tortugas', 'A brick fort on a small island, with reefs beside it.'), ('Florida', 'Dry Tortugas', 'Un fuerte de ladrillo en un islote, con arrecifes al lado.'), ('Floride', 'Dry Tortugas', 'Un fort de brique sur un îlot, avec des récifs tout près.')],
 'great-basin-national-park': [('Nevada', 'Great Basin', 'Mais a oeste: uma caverna e árvores de milhares de anos.'), ('Nevada', 'Great Basin', 'Further west: a cave and trees thousands of years old.'), ('Nevada', 'Great Basin', 'Más al oeste: una cueva y árboles de miles de años.'), ('Nevada', 'Great Basin', 'Plus à l’ouest : une grotte et des arbres de plusieurs milliers d’années.')],
 'black-canyon-of-the-gunnison-national-park': [('Colorado', 'Black Canyon of the Gunnison', 'Mais a leste: um cânion fundo, estreito e escuro.'), ('Colorado', 'Black Canyon of the Gunnison', 'Further east: a deep, narrow, dark canyon.'), ('Colorado', 'Black Canyon of the Gunnison', 'Más al este: un cañón hondo, estrecho y oscuro.'), ('Colorado', 'Black Canyon of the Gunnison', 'Plus à l’est : un canyon profond, étroit et sombre.')],
}
PARES = [('serra-do-divisor', 'virua'), ('channel-islands', 'dry-tortugas'), ('great-basin', 'black-canyon-of-the-gunnison')]   # nos dois sentidos
PERTO = {}
for a, b in PARES:
    a += '-national-park'; b += '-national-park'
    PERTO.setdefault(a, []).append((b, CARTAO[b])); PERTO.setdefault(b, []).append((a, CARTAO[a]))
