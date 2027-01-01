"""Links entre os dez guias deste lote (01/01/2027), somados ao "Por perto" de cada texto. Os links para guias já publicados estão nos próprios textos; Amazônia e Cabo Orange, e Serra do Teixeira e Furna Feia, já se ligam ali.
PERTO[guia] = [(guia vizinho, [pt, en, es, fr])], cada língua = (linha de cima, nome, frase). gerar.py põe o endereço, com a língua, e pula o que o texto já tiver."""
CARTAO = {
 'new-river-gorge-national-park': [('Virgínia Ocidental', 'New River Gorge', 'Um rio velho, paredões e vilas do carvão.'), ('West Virginia', 'New River Gorge', 'An old river, cliffs and coal towns.'), ('Virginia Occidental', 'New River Gorge', 'Un río viejo, paredes de roca y pueblos del carbón.'), ('Virginie-Occidentale', 'New River Gorge', 'Une vieille rivière, des parois et des villages du charbon.')],
 'congaree-national-park': [('Carolina do Sul', 'Congaree', 'Árvores gigantes numa mata que o rio alaga.'), ('South Carolina', 'Congaree', 'Giant trees in a forest the river floods.'), ('Carolina del Sur', 'Congaree', 'Árboles gigantes en un bosque que el río inunda.'), ('Caroline du Sud', 'Congaree', 'Des arbres géants dans une forêt que la rivière inonde.')],
 'pinnacles-national-park': [('Califórnia', 'Pinnacles', 'Outro tipo de caverna: blocos caídos num desfiladeiro.'), ('California', 'Pinnacles', 'Another kind of cave: boulders fallen into a gorge.'), ('California', 'Pinnacles', 'Otro tipo de cueva: bloques caídos en un desfiladero.'), ('Californie', 'Pinnacles', 'Un autre genre de grotte : des blocs tombés dans une gorge.')],
 'wind-cave-national-park': [('Dakota do Sul', 'Wind Cave', 'Outro tipo de caverna: um labirinto debaixo da pradaria.'), ('South Dakota', 'Wind Cave', 'Another kind of cave: a maze beneath the prairie.'), ('Dakota del Sur', 'Wind Cave', 'Otro tipo de cueva: un laberinto debajo de la pradera.'), ('Dakota du Sud', 'Wind Cave', 'Un autre genre de grotte : un labyrinthe sous la prairie.')],
}
PARES = [('new-river-gorge', 'congaree'), ('pinnacles', 'wind-cave')]   # nos dois sentidos
PERTO = {}
for a, b in PARES:
    a += '-national-park'; b += '-national-park'
    PERTO.setdefault(a, []).append((b, CARTAO[b])); PERTO.setdefault(b, []).append((a, CARTAO[a]))
