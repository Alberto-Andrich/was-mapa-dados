"""Os 13 no mapa dos Grandes exploradores: nascimentos.json, fichas/fichas.json e fichas/vida.json. Só soma.
  python3 -B ferramentas/exploradores-13-2026-12-27/mapa_exploradores.py            grava os 13 registros em saida/mapa-exploradores-13.json e confere
  python3 -B ferramentas/exploradores-13-2026-12-27/mapa_exploradores.py aplicar    soma aos 3 arquivos de ferramentas/mapa-exploradores (depois: workflow "Mapa: exploradores")
  python3 -B ferramentas/exploradores-13-2026-12-27/mapa_exploradores.py desfazer   tira só os 13"""
import json, os, sys
import comum, mapas13 as mapas
from ajustes import L
def I(x): return L(x, x, x, x)
from comum import LG
A = comum.R + '/ferramentas/mapa-exploradores'; ARQ = dict(nasc=A + '/nascimentos.json', fichas=A + '/fichas/fichas.json', vida=A + '/fichas/vida.json')
CONS = '2026-12-27'
def F(t, u, d): return dict(titulo=t, url=u, diz=d)
def r(prec, pais, lon, lat, ponto, lugar, frase, fonte, conf='forte', nota=None): return dict(precisao=prec, pais=pais, lon=lon, lat=lat, ponto=ponto, lugar=L(*lugar), frase=L(*frase), nota=L(*nota) if nota else None, fonte=fonte, confirmacao=conf)
def em(*a): return ('Nasceu em ' + a[0] + '.', 'Born in ' + a[1] + '.', 'Nació en ' + a[2] + '.', a[3])
PW = 'Perfil novo da WAS, com as fontes na página'
N = {
 'barros': r('cidade', 'br', -48.56, -22.3, 'geonames', ('Jaú, São Paulo, Brasil', 'Jaú, São Paulo, Brazil', 'Jaú, São Paulo, Brasil', 'Jaú, São Paulo, Brésil'), em('Jaú, no interior de São Paulo, Brasil', 'Jaú, inland São Paulo, Brazil', 'Jaú, en el interior de São Paulo, Brasil', 'Né à Jaú, dans l’État de São Paulo, au Brésil.'),
   [F(PW + ' (Câmara Municipal de São Paulo, revista Apartes)', '', '4 de abril de 1900, em Jaú')]),
 'acosta': r('cidade', 'us', -73.98, 40.28, 'geonames', ('Elberon, Nova Jersey, Estados Unidos', 'Elberon, New Jersey, United States', 'Elberon, Nueva Jersey, Estados Unidos', 'Elberon, New Jersey, États-Unis'), em('Elberon, Nova Jersey, Estados Unidos', 'Elberon, New Jersey, United States', 'Elberon, Nueva Jersey, Estados Unidos', 'Née à Elberon, dans le New Jersey, aux États-Unis.'),
   [F('Wikipédia (en)', 'https://en.wikipedia.org/wiki/Aida_de_Acosta', 'Elberon, New Jersey, 28 de julho de 1884')], conf='segunda'),
 'crean': r('cidade', 'ie', -10.06, 52.15, 'aproximado', ('Gortacurraun, perto de Annascaul, Irlanda', 'Gortacurraun, near Annascaul, Ireland', 'Gortacurraun, cerca de Annascaul, Irlanda', 'Gortacurraun, près d’Annascaul, Irlande'), em('Gortacurraun, perto de Annascaul, na Irlanda', 'Gortacurraun, near Annascaul, Ireland', 'Gortacurraun, cerca de Annascaul, Irlanda', 'Né à Gortacurraun, près d’Annascaul, en Irlande.'),
   [F('Dictionary of Irish Biography', 'https://www.dib.ie/biography/crean-thomas-tom-a2175', 'Gortacurraun, Annascaul, condado de Kerry')], nota=('O ponto marca a vila de Annascaul, ao lado.', 'The point marks the nearby village of Annascaul.', 'El punto marca el pueblo vecino de Annascaul.', 'Le point marque le village voisin d’Annascaul.')),
 'octavie': r('cidade', 'fr', .21, 45.78, 'geonames', ('Anais, Charente, França', 'Anais, Charente, France', 'Anais, Charente, Francia', 'Anais, Charente, France'), em('Anais, na Charente, França', 'Anais, in the Charente, France', 'Anais, en la Charente, Francia', 'Née à Anais, en Charente, en France.'),
   [F(PW + ' (registro civil, por genealogia e Wikidata)', 'https://www.wikidata.org/wiki/Q16198098', '30 de abril de 1867, em Anais')], conf='segunda'),
 'nimuendaju': r('cidade', 'de', 11.59, 50.93, 'geonames', ('Jena, Alemanha', 'Jena, Germany', 'Jena, Alemania', 'Iéna, Allemagne'), em('Jena, Alemanha', 'Jena, Germany', 'Jena, Alemania', 'Né à Iéna, en Allemagne.'),
   [F(PW + ' (Peter Schröder, Enciclopédia de Antropologia, USP)', '', '17 de abril de 1883, em Jena')]),
 'manuelurbano': r('regiao', 'br', -60.62, -3.3, 'regiao', ('Região de Manacapuru, Amazonas, Brasil', 'Manacapuru area, Amazonas, Brazil', 'Zona de Manacapuru, Amazonas, Brasil', 'Région de Manacapuru, Amazonas, Brésil'), ('Nasceu na região de Manacapuru, no Amazonas, Brasil.', 'Born in the Manacapuru area, Amazonas, Brazil.', 'Nació en la zona de Manacapuru, en Amazonas, Brasil.', 'Né dans la région de Manacapuru, en Amazonas, au Brésil.'),
   [F(PW + ' (A. A. Isidio Cardoso, USP, 2017)', '', 'por volta de 1805 ou 1808, na região de Manacapuru')], conf='segunda', nota=('Só se conhece a região: o ponto marca a cidade de Manacapuru.', 'Only the area is known: the point marks the town of Manacapuru.', 'Solo se conoce la zona: el punto marca la ciudad de Manacapuru.', 'On ne connaît que la région : le point marque la ville de Manacapuru.')),
 'thomazreis': r('cidade', 'br', -38.42, -12.14, 'geonames', ('Alagoinhas, Bahia, Brasil', 'Alagoinhas, Bahia, Brazil', 'Alagoinhas, Bahía, Brasil', 'Alagoinhas, Bahia, Brésil'), em('Alagoinhas, na Bahia, Brasil', 'Alagoinhas, Bahia, Brazil', 'Alagoinhas, Bahía, Brasil', 'Né à Alagoinhas, dans l’État de Bahia, au Brésil.'),
   [F(PW, '', '1878 ou 1879, em Alagoinhas')], conf='segunda'),
 'guamanpoma': r('regiao', 'pe', -73.95, -14.35, 'regiao', ('Sul de Ayacucho, Peru', 'Southern Ayacucho, Peru', 'Sur de Ayacucho, Perú', 'Sud d’Ayacucho, Pérou'), ('Nasceu no sul de Ayacucho, no Peru, talvez em San Cristóbal de Suntuntu.', 'Born in southern Ayacucho, Peru, perhaps in San Cristóbal de Suntuntu.', 'Nació en el sur de Ayacucho, Perú, quizá en San Cristóbal de Suntuntu.', 'Né dans le sud d’Ayacucho, au Pérou, peut-être à San Cristóbal de Suntuntu.'),
   [F(PW + ' (Rolena Adorno)', '', 'talvez San Cristóbal de Suntuntu, no sul de Ayacucho')], conf='segunda', nota=('Lugar provável, sem documento de nascimento. O ponto é aproximado.', 'A likely place, with no birth record. The point is approximate.', 'Lugar probable, sin documento de nacimiento. El punto es aproximado.', 'Lieu probable, sans acte de naissance. Le point est approximatif.')),
 'mehdi': r('regiao', 'pk', 74.61, 36.31, 'regiao', ('Vale de Hunza, Paquistão', 'Hunza Valley, Pakistan', 'Valle de Hunza, Pakistán', 'Vallée de Hunza, Pakistan'), ('Nasceu no vale de Hunza, no Paquistão.', 'Born in the Hunza Valley, Pakistan.', 'Nació en el valle de Hunza, Pakistán.', 'Né dans la vallée de Hunza, au Pakistan.'),
   [F(PW + ' (BBC, 2014)', 'https://mountainplanet.com/blog/left-out-to-freeze-on-k2-and-forgotten-7522', 'de Hassanabad, em Hunza')], conf='segunda', nota=('O ponto marca Hassanabad, a aldeia onde ele viveu e morreu.', 'The point marks Hassanabad, the village where he lived and died.', 'El punto marca Hassanabad, la aldea donde vivió y murió.', 'Le point marque Hassanabad, le village où il vécut et mourut.')),
 'lizarraga': r('cidade', 'pe', -72.54, -13.51, 'geonames', ('Mollepata, Cusco, Peru', 'Mollepata, Cusco, Peru', 'Mollepata, Cusco, Perú', 'Mollepata, Cusco, Pérou'), em('Mollepata, na região de Cusco, Peru', 'Mollepata, in the Cusco region, Peru', 'Mollepata, en la región de Cusco, Perú', 'Né à Mollepata, dans la région de Cusco, au Pérou.'),
   [F('Wikipédia (en)', 'https://en.wikipedia.org/wiki/Agust%C3%ADn_Liz%C3%A1rraga', '12 de junho de 1865, em Mollepata')], conf='segunda'),
 'reiche': r('cidade', 'de', 13.74, 51.05, 'geonames', ('Dresden, Alemanha', 'Dresden, Germany', 'Dresde, Alemania', 'Dresde, Allemagne'), em('Dresden, Alemanha', 'Dresden, Germany', 'Dresde, Alemania', 'Née à Dresde, en Allemagne.'),
   [F('FemBio', 'https://www.fembio.org/biographie.php/frau/biographie/maria-reiche/', '15 de maio de 1903, em Dresden'), F('Stadtwiki do Frauenstadtarchiv Dresden', 'https://wiki.frauenstadtarchiv.de/index.php/Maria_Reiche', 'Dresden')]),
 'katia': r('disputado', 'fr', 7.23, 47.88, 'geonames', ('Soultz-Haut-Rhin, Alsácia, França', 'Soultz-Haut-Rhin, Alsace, France', 'Soultz-Haut-Rhin, Alsacia, Francia', 'Soultz-Haut-Rhin, Alsace, France'), ('Nasceu em Soultz-Haut-Rhin ou em Guebwiller, cidades vizinhas da Alsácia, na França.', 'Born in Soultz-Haut-Rhin or in Guebwiller, neighbouring towns in Alsace, France.', 'Nació en Soultz-Haut-Rhin o en Guebwiller, ciudades vecinas de Alsacia, Francia.', 'Née à Soultz-Haut-Rhin ou à Guebwiller, villes voisines d’Alsace, en France.'),
   [F('Wikipédia (fr)', 'https://fr.wikipedia.org/wiki/Katia_et_Maurice_Krafft', 'Soultz-Haut-Rhin, 17 de abril de 1942'), F(PW, '', 'outras fontes dizem Guebwiller')], nota=('As duas cidades ficam a poucos quilômetros uma da outra. O ponto marca Soultz.', 'The two towns are a few kilometres apart. The point marks Soultz.', 'Las dos ciudades están a pocos kilómetros una de otra. El punto marca Soultz.', 'Les deux villes sont à quelques kilomètres l’une de l’autre. Le point marque Soultz.')),
 'maurice': r('cidade', 'fr', 7.34, 47.75, 'geonames', ('Mulhouse, Alsácia, França', 'Mulhouse, Alsace, France', 'Mulhouse, Alsacia, Francia', 'Mulhouse, Alsace, France'), em('Mulhouse, na Alsácia, França', 'Mulhouse, in Alsace, France', 'Mulhouse, en Alsacia, Francia', 'Né à Mulhouse, en Alsace, en France.'),
   [F('Encyclopædia Universalis', 'https://www.universalis.fr/encyclopedie/krafft-katia-et-maurice', 'Mulhouse, 25 de março de 1946'), F('Wikipédia (fr)', 'https://fr.wikipedia.org/wiki/Katia_et_Maurice_Krafft', 'Mulhouse')]),
}
BR, US, IE, FR_, PK, PE, JP = (L(*x) for x in (('Brasil', 'Brazil', 'Brasil', 'Brésil'), ('Estados Unidos', 'United States', 'Estados Unidos', 'États-Unis'), ('Irlanda', 'Ireland', 'Irlanda', 'Irlande'), ('França', 'France', 'Francia', 'France'), ('Paquistão', 'Pakistan', 'Pakistán', 'Pakistan'), ('Peru', 'Peru', 'Perú', 'Pérou'), ('Japão', 'Japan', 'Japón', 'Japon')))
def m(ano, aprox, lugar, pais): return dict(ano=ano, aprox=aprox, lugar=lugar, pais=pais)
Ps = comum.carrega(); S = {n: Ps[n]['slug'] for n in comum.ORDEM}; FT = lambda n: Ps[n]['fatos'][4]
UN = L('Monte Unzen', 'Mount Unzen', 'Monte Unzen', 'Mont Unzen')
FI = {  # nasc_ano, aproximado, morte, grande feito (até 105 letras em português; quando cabe, é o da ficha do perfil)
 'barros': (1900, False, m(1947, False, I('Jaú'), BR), FT('barros')), 'acosta': (1884, False, m(1962, False, L('Bedford, Nova York', 'Bedford, New York', 'Bedford, Nueva York', 'Bedford, New York'), US), FT('acosta')),
 'crean': (1877, False, m(1938, False, I('Cork'), IE), FT('crean')), 'octavie': (1867, False, m(1938, False, I('Sonnac'), FR_), FT('octavie')),
 'nimuendaju': (1883, False, m(1945, False, L('Alto Solimões, Amazonas', 'Upper Solimões, Amazonas', 'Alto Solimões, Amazonas', 'Haut Solimões, Amazonas'), BR), L('Fez o Mapa Etno-Histórico do Brasil, em três versões, de 1942 a 1944', 'Made the Ethno-Historical Map of Brazil, in three versions, 1942 to 1944', 'Hizo el Mapa Etnohistórico de Brasil, en tres versiones, de 1942 a 1944', 'Dressa la Carte ethno-historique du Brésil, en trois versions, de 1942 à 1944')),
 'manuelurbano': (1805, True, m(1897, False, L('Manaus', 'Manaus', 'Manaos', 'Manaus'), BR), L('Subiu o Purus e navegou 20 dias pelo rio Acre, em 1861', 'Went up the Purus and 20 days along the Acre River, in 1861', 'Remontó el Purus y navegó 20 días por el río Acre, en 1861', 'Remonta le Purus et navigua 20 jours sur le rio Acre, en 1861')),
 'thomazreis': (1878, True, m(1940, False, L('Rio de Janeiro', 'Rio de Janeiro', 'Río de Janeiro', 'Rio de Janeiro'), BR), L('Filmou Rituais e Festas Bororo, em 1916', 'Filmed Rituais e Festas Bororo, in 1916', 'Filmó Rituais e Festas Bororo, en 1916', 'Filma Rituais e Festas Bororo, en 1916')),
 'guamanpoma': (L('entre os anos 1530 e 1550', 'between the 1530s and 1550s', 'entre los años 1530 y 1550', 'entre les années 1530 et 1550'), False, m(L('depois de 1615', 'after 1615', 'después de 1615', 'après 1615'), False, None, None), L('Escreveu a Primer nueva corónica, com 398 desenhos e um mapa-múndi', 'Wrote the Primer nueva corónica, with 398 drawings and a world map', 'Escribió la Primer nueva corónica, con 398 dibujos y un mapamundi', 'Écrivit la Primer nueva corónica, avec 398 dessins et une mappemonde')),
 'mehdi': (1913, True, m(1999, False, I('Hassanabad, Hunza'), PK), FT('mehdi')), 'lizarraga': (1865, False, m(1912, False, L('Rio Vilcanota, Cusco', 'Vilcanota River, Cusco', 'Río Vilcanota, Cusco', 'Rivière Vilcanota, Cusco'), PE), FT('lizarraga')),
 'reiche': (1903, False, m(1998, False, I('Lima'), PE), FT('reiche')), 'katia': (1942, False, m(1991, False, UN, JP), FT('katia')), 'maurice': (1946, False, m(1991, False, UN, JP), FT('maurice'))}
# lugares da vida: até 6 pontos do mapa do perfil (mapas13.py), sem repetir o lugar de nascimento; índices na ordem do mapa
VI = {'barros': [1, 4, 5, 6, 8, 9], 'acosta': [0, 1, 3, 4], 'crean': [1, 2, 3, 4, 5, 6], 'octavie': [1, 2, 4, 5, 6, 7], 'nimuendaju': [1, 2, 3, 4, 5, 6], 'manuelurbano': [1, 2, 3, 4], 'thomazreis': [1, 2, 3, 4, 5, 6],
      'guamanpoma': [0, 1, 2, 5, 6, 7], 'mehdi': [1, 2, 3, 4, 5], 'lizarraga': [1, 2, 3], 'reiche': [1, 2, 3, 4], 'katia': [1, 2, 3, 4, 5], 'maurice': [1, 2, 3, 4, 5, 6]}
def nb(o): return {l: (v.replace(' :', '\u00a0:').replace(' ;', '\u00a0;') if l == 'fr' else v) for l, v in o.items()} if isinstance(o, dict) and set(o) == set(LG) else o
def reg(n):
    x = N[n]; o = dict(slug=S[n], precisao=x['precisao'])
    if x['pais']: o['pais'] = x['pais']
    o.update(lon=x['lon'], lat=x['lat'])
    if x['ponto']: o['ponto'] = x['ponto']
    o.update(lugar=x['lugar'], frase=nb(x['frase']))
    if x['nota']: o['nota'] = nb(x['nota'])
    return o | dict(fonte=x['fonte'], consulta=CONS, confirmacao=x['confirmacao'])
def ficha(n): a, ap, mo, fe = FI[n]; return dict(nasc_ano=a, nasc_aprox=ap, morte=mo, vivo=False, feito=nb(fe))
def vida(n): pts = mapas.monta(n, Ps[n])['pts']; return [dict(lon=pts[i][0], lat=pts[i][1], nome=pts[i][2], data=pts[i][4], texto=pts[i][5]) for i in VI[n]]
NOVO = dict(nasc=[reg(n) for n in comum.ORDEM], fichas={S[n]: ficha(n) for n in comum.ORDEM}, vida={S[n]: vida(n) for n in comum.ORDEM})
for n in comum.ORDEM: assert len(FI[n][3]['pt']) <= 105, n
if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else ''; J = lambda p: json.load(open(p, encoding='utf-8')); X = {k: J(p) for k, p in ARQ.items()}; T = {k: open(p, encoding='utf-8').read() for k, p in ARQ.items()}
    novos = set(S.values()); X['nasc']['itens'] = [r_ for r_ in X['nasc']['itens'] if r_['slug'] not in novos]; [X[k].pop(s, None) for k in ('fichas', 'vida') for s in novos]
    if modo != 'desfazer': X['nasc']['itens'] = sorted(X['nasc']['itens'] + NOVO['nasc'], key=lambda q: q['slug']); X['fichas'] = dict(sorted({**X['fichas'], **NOVO['fichas']}.items())); X['vida'] = dict(sorted({**X['vida'], **NOVO['vida']}.items()))
    if isinstance(X['nasc'].get('n'), int): X['nasc']['n'] = len(X['nasc']['itens'])
    if modo in ('aplicar', 'desfazer'):  # mesmo formato de cada arquivo: nascimentos com um registro por linha; os outros dois, recuo de 1
        ca = json.dumps({k: v for k, v in X['nasc'].items() if k != 'itens'}, ensure_ascii=False, separators=(',', ':'))[:-1]
        open(ARQ['nasc'], 'w', encoding='utf-8').write(ca + ',"itens":[\n' + ',\n'.join(json.dumps(q, ensure_ascii=False) for q in X['nasc']['itens']) + '\n]}' + ('\n' if T['nasc'].endswith('\n') else ''))
        for k in ('fichas', 'vida'): open(ARQ[k], 'w', encoding='utf-8').write(json.dumps(X[k], ensure_ascii=False, indent=1 if '\n' in T[k][:50] else None, separators=None if '\n' in T[k][:50] else (',', ':')) + ('\n' if T[k].endswith('\n') else ''))
    else: os.makedirs(comum.B + '/saida', exist_ok=True); json.dump(NOVO, open(comum.B + '/saida/mapa-exploradores-13.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(modo or 'proposta em saida/mapa-exploradores-13.json', '| registros', len(X['nasc']['itens']), '| fichas', len(X['fichas']), '| com lugares', len(X['vida']))
    os.chdir(comum.R); a = sys.argv; sys.argv = ['x']; sys.path.insert(0, 'ferramentas/mapa-exploradores')
    import gerar_exploradores as G2
    er = [e for e in G2.conferir(X['nasc']['itens']) if e[0] in novos]; print('conferência dos 13:', er or 'sem erro')
