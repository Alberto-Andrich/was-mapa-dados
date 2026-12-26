# Estimativa de quantos livros da regra antiga sao fracos. Estantes adivinhadas por palavra; dois perfis usam a resposta real da rota (26/12/2026).
import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from dados_locais import *; from relacoes import R as RR
G=dict(mont='everest|himalai|alpin|montanhi|escalad|cume|k2|aconc|kilimanj|annapurna|avalanch|nanga|denali|torres mais altas|andes',merg='mergulh|submar|naufr|cousteau|recife|coral|oceanogr|baleia',cav='cavern|espeleo|gruta|carste|canions',polar='artic|antart|polar|groenl|svalbard|noroeste|polo',volta='volta ao mundo|sozinho',vela='veleiro|catamar|veleja|navegador',bicho='onca|pantanal|serengeti|chimpanz|mamifer|cerrado',esp='astronaut|cosmonaut|apollo|gagarin|espacial',aer='piloto|voo|voos',sob='sobreviv|resgate|afund',inca='inca|incas|peru',mata='mata atlantica|floresta atlantica',ns='nilo azul|siberia')
P={'al-andrich':'polar mont bicho cav','alcides-falanghe-e-tatiana-zanardi':'merg vela','ale-dupont':'cav merg','alexandre-socci':'polar cav merg','allan-piccinin':'merg','alvanir-jornada-oliveira':'merg','arthur-simoes':'volta ns','beto-pandiani':'polar vela','carolina-schrappe':'merg','celso-cavallini':'mata cav','coronel-leite':'sob aer','cristian-dimitrius':'bicho merg','danilo-espana-e-luah-galvao':'volta inca','fernando-barros':'mont bicho merg','guilherme-kodja':'merg','gustavo-ziller':'mont','igor-bely':'polar vela','karina-oliani':'mont merg','liz-parkinson':'merg','madhusudan-deepak-patidar':'mont','marcio-lisa':'bicho merg','marco-brotto':'polar','marcos-palhares':'esp aer','max-fercondini':'vela aer','maximo-kausch':'mont','mike-oshea':'polar mont','roy-rudnick-e-michelle-weiss':'volta ns','ruver-bandeira':'merg cav','sanner-moraes':'cav bicho','silvio-martins':'polar inca mont bicho','valter-patrial':'bicho','waldemar-niclevicz':'mont'}
SH=[('A','astronaut|cosmonaut|piloto|aviad|voo|voos|lua|espacial'),('M','everest|himalai|alpin|montanh|escalad|cume|k2'),('P','artic|antart|polar|groenl|svalbard|polo'),('S','sertao|indigen|bandeirant|amazonia|rondon|povos'),('O','naveg|navio|oceano|mergulh|naufr|veleiro|catamar|pacifico|atlantico|viagens de colombo'),('D','desert|saara|arabia|travessia')]
def est(b):
    t=norm((B[b]['n'] or '')+' '+(B[b]['pq'] or ''))
    for k,r in SH:
        if re.search(r'(^| )('+r+')',t): return k
    return 'C'
real={'marcos-palhares':'women-in-space-following-valentina missao-cumprida endeavour-moore carrying-the-fire two-sides-of-the-moon prince-henry-the-navigator-a-life explorer-life-of-richard-byrd they-came-to-japan zheng-he-dreyer red-star-in-orbit challenge-to-apollo free-spirit-messner evolutions-captain blue-latitudes with-broadax-and-firebrand conquistadores-y-pobladores'.split(),'waldemar-niclevicz':'the-ascent-of-everest-hunt high-adventure-hillary from-the-alps-to-the-andes free-spirit-messner the-naked-mountain 438-days geology-and-physical-geography-of-brazil travels-in-the-interior-of-brazil-gardner explorer-life-of-richard-byrd blue-latitudes with-broadax-and-firebrand rivers-of-gold alene-over-antarktis island-of-the-blue-foxes scouting-for-boys viagem-fluvial-do-tiete-ao-amazonas'.split()}
CASA={'rota-polar','rota-boreal','rota-austral','travessia-do-drake','travessia-do-pacifico','atlantico-travessias','entre-tropicos','o-mar-e-minha-terra','nas-terras-do-vento','mundo-por-terra','mundo-por-terra-cada-canto-do-mundo','mundo-por-terra-onde-terminam-as-estradas','o-mundo-ao-lado','mar-calmo-nao-faz-bom-marinheiro','passagem-noroeste-2022'}
tot=[]
for s in sorted(A):
    t,r=ana(s)
    L=[(n+(2 if est(b) in t else 0),b) for n,b,w in r if b not in CASA]; L.sort(key=lambda x:-x[0]); L=[b for n,b in L[:16] if n>=4]
    fonte='estimado'
    if s in real: print(s,'acerto da estimativa',len(set(L)&set(real[s])),'/16'); L=real[s]; fonte='rota real'
    rx='|'.join(G[g] for g in P[s].split())
    bom=[b for b in L if re.search(r'(^| )('+rx+')',norm((B[b]['n'] or '')+' '+(B[b]['pq'] or ''))) or b in [x[0] for x in RR[s]]]
    ruim=[b for b in L if b not in bom]
    tot.append((s,len(bom),len(L),fonte)); print(f'{s:38} {len(bom):2}/{len(L):2} ruins: {" ".join(ruim[:5])}')
print('perfis com metade ou mais fraca:',sum(1 for s,b,n,f in tot if n and b*2<=n),'de',len(tot)); print('com algum fraco:',sum(b<n for s,b,n,f in tot)); print('livros',sum(n-b for s,b,n,f in tot),'/',sum(n for s,b,n,f in tot))
