"menu 3.70, wasbusca 1.1.7 e RSS com o Duelo de ideias. Rodar na raiz. Desfazer: menu-3.69, wasbusca-1.1.6."
def t(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=open('v1/menu/menu-3.69.js',encoding='utf8').read()
s=t(s,"for(var k in A)DT[k]['Encontros']=A[k]})();","for(var k in A)DT[k]['Encontros']=A[k]})();(function(){var A={en:'Duel of Ideas',es:'Duelo de ideas',fr:'Duel d’idées'};for(var k in A)DT[k]['Duelo de ideias']=A[k]})();")
s=t(s,"['O Tribunal da História','/court-of-history',1],['Encontros'","['O Tribunal da História','/court-of-history',1],['Duelo de ideias','/duel-of-ideas',1],['Encontros'")
open('v1/menu/menu-3.70.js','w',encoding='utf8').write("/* menu 3.70 (28/12/2026): = 3.69 + Duelo de ideias (/duel-of-ideas, marcado novo) em Histórias > Séries, junto do Tribunal, nas 4 línguas. Gerador: ferramentas/duelo-publicar-2026-12-28/gera.py. Desfazer: menu-3.69.js. */\n"+s)
b=open('v1/busca/wasbusca-1.1.6.js',encoding='utf8').read()
a="    'court-of-history': [['O Tribunal da História', 'The Court of History', 'El Tribunal de la Historia', 'Le Tribunal de l’Histoire'], 'rep', 1.0],"
b=t(b,a,a+"\n    'duel-of-ideas': [['Duelo de ideias', 'Duel of Ideas', 'Duelo de ideas', 'Duel d’idées'], 'rep', 1.0],\n    'encounters': [['Encontros', 'Encounters', 'Encuentros', 'Rencontres'], 'rep', 1.0],")
open('v1/busca/wasbusca-1.1.7.js','w',encoding='utf8').write("/* wasbusca 1.1.7 (28/12/2026): = 1.1.6 + seções Duelo de ideias e Encontros, que cairiam em \"A WAS\". Gerador: ferramentas/duelo-publicar-2026-12-28/gera.py. Desfazer: wasbusca-1.1.6.js. */\n"+b)
r=open('ferramentas/rss/gerar.mjs',encoding='utf8').read()
if 'duel-of-ideas' not in r: open('ferramentas/rss/gerar.mjs','w',encoding='utf8').write(t(r,"'court-of-history': 'historia',","'court-of-history': 'historia', 'duel-of-ideas': 'historia', encounters: 'historia',"))
