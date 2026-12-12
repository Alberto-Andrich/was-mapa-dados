"""Correções manuais de itinerário (partida/chegada/trechos) antes do ajuste automático pelo mar."""
import json,sys
sys.path.insert(0,'/home/claude/work')
from geo import km
SRC,DST=sys.argv[1],sys.argv[2]
d=json.load(open(SRC)); R={r['id']:r for r in d['rotas']}
LONDON_OUT=[[-0.08,51.507],[0.07,51.5],[0.25,51.47],[0.37,51.445],[0.6,51.47],[0.85,51.48],[1.1,51.5]]
AMS_OUT=[[4.9,52.37],[5.08,52.55],[5.1,52.8],[4.85,53.0],[4.65,53.1]]
LOG=[]
def splice(rid,i0,i1,new,why):
    r=R[rid]; P=r['pts']; n=len(P)
    i0=i0%n if i0<0 else i0; i1=i1%n if i1<0 else i1
    old=P[i0:i1+1]
    r['pts']=P[:i0]+new+P[i1+1:]
    if 'pc' in r:
        s=0
        for k,(m,c) in enumerate(r['pc']):
            if s<=i0<s+c:
                assert i1<s+c, (rid,'splice across runs'); r['pc'][k][1]=c-len(old)+len(new); break
            s+=c
        assert sum(c for m,c in r['pc'])==len(r['pts'])
    LOG.append(dict(id=rid,why=why,removed=[old[0],old[-1],len(old)],new=[new[0],new[-1],len(new)]))
# Belgica: saiu de Antuérpia (16/8/1897), escala em Funchal (Madeira) e Rio; o traçado começava perto de Salvador
splice('gerlache-belgica',0,4,[[4.40,51.23],[4.25,51.36],[3.9,51.43],[3.57,51.44],[-16.91,32.63],[-42.9,-23.05]],
       'partida corrigida: Antuérpia (Escalda) e Madeira, em vez de um ponto perto de Salvador (texto: saiu de Antuérpia; desceu pelo Rio)')
# Hudson e Frobisher: saída/chegada pelo Tâmisa em vez de cruzar a Inglaterra por terra
splice('hudson-1607',0,0,LONDON_OUT,'partida: Londres pelo Tâmisa (antes a linha cruzava East Anglia)')
splice('hudson-1607',-1,-1,LONDON_OUT[::-1],'chegada: pelo Tâmisa até Londres (antes terminava no interior de Essex)')
splice('hudson-1608',0,0,LONDON_OUT,'partida: Londres pelo Tâmisa (antes começava em Essex)')
P=R['hudson-1610']['pts']; j=next(i for i,p in enumerate(P) if p[1]>=57.99)
splice('hudson-1610',0,j-1,LONDON_OUT,'partida: Londres pelo Tâmisa e costa leste (antes a linha subia por terra, pelo meio da Inglaterra e da Escócia)')
splice('frobisher-1576',0,6,LONDON_OUT,'partida: Londres pelo Tâmisa (antes cruzava Essex e Suffolk por terra)')
# Amsterdã: saída pelo Zuiderzee e Texel
for rid in ('hudson-1609','pa-willem-barentsz-0-0','pa-willem-barentsz-0-1'):
    splice(rid,0,0,AMS_OUT,'partida: Amsterdã pelo Zuiderzee e Texel (antes cruzava a Holanda do Norte)')
splice('pa-willem-barentsz-0-2',-1,-1,AMS_OUT[::-1],'chegada: por Texel e o Zuiderzee até Amsterdã')
# Polaris: deriva começou no mar, perto da ilha Littleton (estreito de Smith), não no interior da Groenlândia
splice('hall-deriva',0,2,[[-73.1,78.35],[-72.0,77.6]],'início da deriva no mar perto da ilha Littleton (antes no gelo continental)')
# Franklin: subida pela costa oeste da Groenlândia (antes a linha passava sobre o manto de gelo)
splice('franklin',129,157,[[-46.5,60.0],[-48.6,60.9],[-50.6,62.6],[-52.4,64.2],[-53.9,66.0],[-54.2,67.6]],
       'costa oeste da Groenlândia até Disko (antes a linha cortava o manto de gelo)')
# d'Urville em Fiji: ponto no interior de Viti Levu -> Levuka (Ovalau)
P=R['durville']['pts']; j=P.index([178.4,-17.8]); splice('durville',j,j,[[178.83,-17.68]],"Fiji: ponto movido do interior de Viti Levu para Levuka (Ovalau)")
json.dump(d,open(DST,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(LOG,open('/home/claude/work/manual_log.json','w'),ensure_ascii=False,indent=0)
print(len(LOG),'correções manuais')
