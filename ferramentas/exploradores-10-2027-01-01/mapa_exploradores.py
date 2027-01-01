"""Os 10 no mapa dos Grandes exploradores: nascimentos.json, fichas/fichas.json e fichas/vida.json. Só soma. Na raiz:
  python3 -B ferramentas/exploradores-10-2027-01-01/mapa_exploradores.py                 grava a proposta em saida/mapa-exploradores-10.json e confere
  ... mapa_exploradores.py aplicar [A|B]     soma aos 3 arquivos de ferramentas/mapa-exploradores (depois: workflow "Mapa: exploradores")
  ... mapa_exploradores.py desfazer [letras]          tira só os destes lotes"""
import json, os, sys
import comum, mapas
from comum import LG
def L(*x): return dict(zip(LG, x))
def I(x): return L(*[x] * 4)
A = comum.R + '/ferramentas/mapa-exploradores'; ARQ = dict(nasc=A + '/nascimentos.json', fichas=A + '/fichas/fichas.json', vida=A + '/fichas/vida.json'); CONS = comum.DATA
NS = comum.nomes(comum.quais()); Ps = comum.carrega(NS); S = {n: n for n in NS}
def r(prec, pais, lon, lat, ponto, lugar, nota=None, frase=None): return dict(precisao=prec, pais=pais, lon=lon, lat=lat, ponto=ponto, lugar=L(*lugar), nota=L(*nota) if nota else None, frase=frase)
def pp(pt, en, es, fr): return (pt, en, es, fr)
N = {
 'gil-eanes': r('disputado', 'pt', -8.67, 37.10, 'geonames', pp('Lagos, Portugal', 'Lagos, Portugal', 'Lagos, Portugal', 'Lagos, Portugal'), pp('Zurara diz que ele era de Lagos. Não há registro do nascimento.', 'Zurara says he was from Lagos. There is no record of his birth.', 'Zurara dice que era de Lagos. No hay registro de su nacimiento.', 'Zurara le dit de Lagos. Il n’existe pas de trace de sa naissance.'), pp('provavelmente em Lagos, Portugal', 'probably in Lagos, Portugal', 'probablemente en Lagos, Portugal', 'probablement à Lagos, au Portugal')),
 'rene-caillie': r('cidade', 'fr', -0.67, 46.20, 'geonames', pp('Mauzé, França', 'Mauzé, France', 'Mauzé, Francia', 'Mauzé, France')),
 'ludwig-leichhardt': r('disputado', 'de', 14.17, 52.10, 'aproximado', pp('Perto de Trebatsch, Alemanha', 'Near Trebatsch, Germany', 'Cerca de Trebatsch, Alemania', 'Près de Trebatsch, Allemagne'), pp('As fontes dão Trebatsch ou a aldeia ao lado, Sabrodt.', 'The sources give Trebatsch or the neighbouring village, Sabrodt.', 'Las fuentes dan Trebatsch o la aldea de al lado, Sabrodt.', 'Les sources donnent Trebatsch ou le village voisin, Sabrodt.'), pp('perto de Trebatsch, na atual Alemanha', 'near Trebatsch, in present-day Germany', 'cerca de Trebatsch, en la actual Alemania', 'près de Trebatsch, dans l’Allemagne actuelle')),
 'maria-graham': r('cidade', 'gb', -3.38, 54.67, 'geonames', pp('Papcastle, Inglaterra', 'Papcastle, England', 'Papcastle, Inglaterra', 'Papcastle, Angleterre')),
 'johann-baptist-von-spix': r('cidade', 'de', 10.81, 49.70, 'geonames', pp('Höchstadt an der Aisch, Baviera, Alemanha', 'Höchstadt an der Aisch, Bavaria, Germany', 'Höchstadt an der Aisch, Baviera, Alemania', 'Höchstadt an der Aisch, Bavière, Allemagne')),
 'auguste-de-saint-hilaire': r('cidade', 'fr', 1.90, 47.90, 'geonames', pp('Orléans, França', 'Orléans, France', 'Orleans, Francia', 'Orléans, France')),
 'johann-ludwig-burckhardt': r('cidade', 'ch', 6.63, 46.52, 'geonames', pp('Lausanne, Suíça', 'Lausanne, Switzerland', 'Lausana, Suiza', 'Lausanne, Suisse')),
 'hester-stanhope': r('cidade', 'gb', 0.13, 51.30, 'geonames', pp('Chevening, Inglaterra', 'Chevening, England', 'Chevening, Inglaterra', 'Chevening, Angleterre')),
 'alexine-tinne': r('cidade', 'nl', 4.31, 52.08, 'geonames', pp('Haia, Países Baixos', 'The Hague, Netherlands', 'La Haya, Países Bajos', 'La Haye, Pays-Bas')),
 'pytheas': r('cidade', 'fr', 5.37, 43.30, 'geonames', pp('Massália, hoje Marselha, França', 'Massalia, now Marseille, France', 'Masalia, hoy Marsella, Francia', 'Massalia, aujourd’hui Marseille, France'))}
FEITA = {}
PRE = {'pt': 'Nasceu ', 'en': 'Born ', 'es': 'Nació ', 'fr': 'Né'}
PT, FR_, AU, GB, DE, EG, LB, LY = (L(*x) for x in (('Portugal', 'Portugal', 'Portugal', 'Portugal'), ('França', 'France', 'Francia', 'France'), ('Austrália', 'Australia', 'Australia', 'Australie'), ('Reino Unido', 'United Kingdom', 'Reino Unido', 'Royaume-Uni'), ('Alemanha', 'Germany', 'Alemania', 'Allemagne'), ('Egito', 'Egypt', 'Egipto', 'Égypte'), ('Líbano', 'Lebanon', 'Líbano', 'Liban'), ('Líbia', 'Libya', 'Libia', 'Libye')))
def m(ano, lugar, pais, aprox=False): return dict(ano=ano, aprox=aprox, lugar=lugar, pais=pais)
DESC = L('desconhecida', 'unknown', 'desconocida', 'inconnue')
FI = {  # nascimento (número, texto nas 4 línguas ou (ano, aprox)), morte (None = vivo; o ano também pode ser texto), grande feito (até 105 letras em português)
 'gil-eanes': (DESC, m(L('depois de 1445', 'after 1445', 'después de 1445', 'après 1445'), None, None), L('Passou o cabo Bojador, na costa do Saara, em 1434', 'Passed Cape Bojador, on the Saharan coast, in 1434', 'Pasó el cabo Bojador, en la costa del Sáhara, en 1434', 'Passa le cap Bojador, sur la côte du Sahara, en 1434')),
 'rene-caillie': (1799, m(1838, I('La Gripperie-Saint-Symphorien'), FR_), L('Primeiro europeu a voltar de Tombuctu com um relato, em 1828', 'First European to return from Timbuktu with an account, in 1828', 'Primer europeo que volvió de Tombuctú con un relato, en 1828', 'Premier Européen revenu de Tombouctou avec un récit, en 1828')),
 'ludwig-leichhardt': (1813, m(L('depois de abril de 1848', 'after April 1848', 'después de abril de 1848', 'après avril 1848'), L('Desaparecido no interior da Austrália', 'Disappeared in inland Australia', 'Desaparecido en el interior de Australia', 'Disparu à l’intérieur de l’Australie'), None), L('Foi por terra até Port Essington, no norte da Austrália, em 1844 e 1845', 'Travelled overland to Port Essington, in northern Australia, in 1844 and 1845', 'Fue por tierra hasta Port Essington, en el norte de Australia, en 1844 y 1845', 'Gagna Port Essington, au nord de l’Australie, par voie de terre en 1844 et 1845')),
 'maria-graham': (1785, m(1842, L('Londres', 'London', 'Londres', 'Londres'), GB), L('Escreveu os diários do Brasil e do Chile, publicados em 1824', 'Wrote the journals of Brazil and Chile, published in 1824', 'Escribió los diarios de Brasil y de Chile, publicados en 1824', 'Écrivit les journaux du Brésil et du Chili, publiés en 1824')),
 'johann-baptist-von-spix': (1781, m(1826, L('Munique', 'Munich', 'Múnich', 'Munich'), DE), L('Estudou a fauna do Brasil, do Rio de Janeiro a Tabatinga', 'Studied the animals of Brazil, from Rio de Janeiro to Tabatinga', 'Estudió la fauna de Brasil, de Río de Janeiro a Tabatinga', 'Étudia la faune du Brésil, de Rio de Janeiro à Tabatinga')),
 'auguste-de-saint-hilaire': (1779, m(1853, None, FR_), L('Percorreu o Brasil por seis anos e descreveu a sua flora', 'Travelled through Brazil for six years and described its flora', 'Recorrió Brasil durante seis años y describió su flora', 'Parcourut le Brésil pendant six ans et décrivit sa flore')),
 'johann-ludwig-burckhardt': (1784, m(1817, L('Cairo', 'Cairo', 'El Cairo', 'Le Caire'), EG), L('Fez a Europa conhecer Petra, em 1812, e Abu Simbel, em 1813', 'Made Petra, in 1812, and Abu Simbel, in 1813, known to Europe', 'Dio a conocer a Europa Petra, en 1812, y Abu Simbel, en 1813', 'Fit connaître à l’Europe Pétra, en 1812, et Abou Simbel, en 1813')),
 'hester-stanhope': (1776, m(1839, I('Joun'), LB), L('Entrou em Palmira com uma escolta beduína, em 1813', 'Entered Palmyra with a Bedouin escort, in 1813', 'Entró en Palmira con una escolta beduina, en 1813', 'Entra à Palmyre avec une escorte bédouine, en 1813')),
 'alexine-tinne': (1835, m(1869, L('A oeste de Murzuq', 'West of Murzuq', 'Al oeste de Murzuq', 'À l’ouest de Mourzouq'), LY), L('Chegou a Gondokoro, no Nilo Branco, em 1862 e fotografou o lugar', 'Reached Gondokoro, on the White Nile, in 1862 and photographed it', 'Llegó a Gondokoro, en el Nilo Blanco, en 1862 y lo fotografió', 'Atteignit Gondokoro, sur le Nil Blanc, en 1862 et le photographia')),
 'pytheas': (L('século 4 a.C.', '4th century BC', 'siglo IV a. C.', 'IVe siècle av. J.-C.'), m(DESC, None, None), L('Fez o mais antigo relato conhecido de uma viagem à Grã-Bretanha', 'Wrote the earliest known account of a voyage to Britain', 'Hizo el relato más antiguo conocido de un viaje a Gran Bretaña', 'Fit le plus ancien récit connu d’un voyage en Grande-Bretagne'))}
# lugares da vida: índices dos pontos de mapas.py em que a pessoa esteve, sem o de nascimento quando nele nada mais aconteceu. Leichhardt: sem Sturt Creek (só a placa apareceu lá). Píteas: só Massália, o resto é hipótese
VI = {'gil-eanes': [0, 1, 2, 3, 4], 'rene-caillie': [0, 1, 2, 3, 4, 5, 6], 'ludwig-leichhardt': [0, 1, 2, 3, 4], 'maria-graham': [0, 1, 2, 3, 4, 5, 6], 'johann-baptist-von-spix': [0, 1, 2, 3, 4, 5, 6], 'auguste-de-saint-hilaire': list(range(10)),
      'johann-ludwig-burckhardt': list(range(9)), 'hester-stanhope': [0, 1, 2, 3, 4, 5, 6], 'alexine-tinne': [1, 2, 3, 4, 5, 6, 7, 8], 'pytheas': [0]}
EM = {'pt': 'em ', 'en': 'in ', 'es': 'en ', 'fr': ' à '}
def nb(o): return {l: (v.replace(' :', '\u00a0:').replace(' ;', '\u00a0;') if l == 'fr' else v) for l, v in o.items()} if isinstance(o, dict) and set(o) == set(LG) else o
def frase(n):
    if n in FEITA: return L(*FEITA[n])
    x = N[n]; f = Ps[n]['genero'] == 'f'; pre = dict(PRE, fr='Née' if f else 'Né')
    if x['frase']: return {l: pre[l] + (' ' if l == 'fr' else '') + x['frase'][i] + '.' for i, l in enumerate(LG)}
    return {l: pre[l] + EM[l] + x['lugar'][l] + '.' for l in LG}
def reg(n):
    x = N[n]; o = dict(slug=S[n], precisao=x['precisao'])
    if x['pais']: o['pais'] = x['pais']
    o.update(lon=x['lon'], lat=x['lat'])
    if x['ponto']: o['ponto'] = x['ponto']
    o.update(lugar=x['lugar'], frase=nb(frase(n)))
    if x['nota']: o['nota'] = nb(x['nota'])
    return o | dict(fonte=[dict(titulo='Perfil novo da WAS e a página de fontes dele, em ferramentas/' + comum.PASTA + '/perfis', url='', diz=Ps[n]['fatos'][1]['pt'])], consulta=CONS, confirmacao='segunda' if n in ('gil-eanes', 'ludwig-leichhardt', 'pytheas') else 'forte')
def ficha(n):
    a, mo, fe = FI[n]; a, ap = a if isinstance(a, tuple) else (a, False); f1, f2 = Ps[n]['fatos'][1]['pt'], Ps[n]['fatos'][2]['pt']
    if isinstance(a, int): assert str(a) in f1, (n, f1)
    else: assert not Ps[n]['nasc'], (n, 'o perfil agora tem data de nascimento')
    if mo and isinstance(mo['ano'], int): assert str(mo['ano']) in f2, (n, f2)
    for c in comum.faltam_no_perfil(Ps[n], fe['pt']): print('AVISO', n, 'número do feito que não está mais no perfil:', c)
    return dict(nasc_ano=a, nasc_aprox=ap, morte=mo, vivo=mo is None, feito=nb(fe))
def vida(n): pts = mapas.monta(n, Ps[n])['pts']; return [dict(lon=pts[i][0], lat=pts[i][1], nome=pts[i][2], data=pts[i][4], texto=pts[i][5]) for i in VI[n]]
NOVO = dict(nasc=[reg(n) for n in NS], fichas={S[n]: ficha(n) for n in NS}, vida={S[n]: vida(n) for n in NS})
for n in NS: assert len(FI[n][2]['pt']) <= 105, n
if __name__ == '__main__':
    modo = next((a for a in sys.argv[1:] if a in ('aplicar', 'desfazer')), ''); J = lambda p: json.load(open(p, encoding='utf-8')); X = {k: J(p) for k, p in ARQ.items()}; T = {k: open(p, encoding='utf-8').read() for k, p in ARQ.items()}
    novos = set(S.values()); X['nasc']['itens'] = [r_ for r_ in X['nasc']['itens'] if r_['slug'] not in novos]; [X[k].pop(s, None) for k in ('fichas', 'vida') for s in novos]
    if modo != 'desfazer': X['nasc']['itens'] = sorted(X['nasc']['itens'] + NOVO['nasc'], key=lambda q: q['slug']); X['fichas'] = dict(sorted({**X['fichas'], **NOVO['fichas']}.items())); X['vida'] = dict(sorted({**X['vida'], **NOVO['vida']}.items()))
    if isinstance(X['nasc'].get('n'), int): X['nasc']['n'] = len(X['nasc']['itens'])
    if modo:  # mesmo formato de cada arquivo: nascimentos com um registro por linha; os outros dois, recuo de 1
        ca = json.dumps({k: v for k, v in X['nasc'].items() if k != 'itens'}, ensure_ascii=False, separators=(',', ':'))[:-1]
        open(ARQ['nasc'], 'w', encoding='utf-8').write(ca + ',"itens":[\n' + ',\n'.join(json.dumps(q, ensure_ascii=False) for q in X['nasc']['itens']) + '\n]}' + ('\n' if T['nasc'].endswith('\n') else ''))
        for k in ('fichas', 'vida'): open(ARQ[k], 'w', encoding='utf-8').write(json.dumps(X[k], ensure_ascii=False, indent=1 if '\n' in T[k][:50] else None, separators=None if '\n' in T[k][:50] else (',', ':')) + ('\n' if T[k].endswith('\n') else ''))
    else: os.makedirs(comum.S, exist_ok=True); json.dump(NOVO, open(comum.S + '/mapa-exploradores-10.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(modo or 'proposta em saida/mapa-exploradores-10.json', '| registros', len(X['nasc']['itens']), '| fichas', len(X['fichas']), '| com lugares', len(X['vida']))
    os.chdir(comum.R); a = sys.argv; sys.argv = ['x']; sys.path.insert(0, 'ferramentas/mapa-exploradores')
    import gerar_exploradores as G2
    er = [e for e in G2.conferir(X['nasc']['itens']) if e[0] in novos]; print('conferência dos novos:', er or 'sem erro')
    print('\n'.join(q['frase']['fr'] + ' | ' + q['frase']['pt'] for q in NOVO['nasc']))
