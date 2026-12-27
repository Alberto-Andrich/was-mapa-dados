"""Ligações de volta para as 6 histórias novas (27/12/2026). Não faz rede, não publica. Na raiz do repositório:
  python3 -B ferramentas/series/sobreviventes/ligar-lote2.py confere   -> prova que cada trecho existe UMA vez nas cópias do repositório e escreve LIGAR-LOTE2.md
  python3 -B ferramentas/series/sobreviventes/ligar-lote2.py filas     -> grava lig-sob2-exploradores.json, lig-sob2-destinos.json e lig-sob2-mishaps.json (com trava: o gravar.py para se o texto do CMS mudou) e lig-sob2-livro-ler.json (só leitura)
  python3 -B ferramentas/series/sobreviventes/ligar-lote2.py livro backup-webflow/cms-gravar/lig-sob2-livro-ler-HHMM.json.gz   -> com o texto recém-lido do livro, grava lig-sob2-livro.json
Só depois das 6 histórias no ar: antes, as ligações dariam erro 404."""
import gzip,json,os,sys
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../..')
L=['pt','en','es','fr']; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
EXP,DES,MIS,LIV='6b0837c0a87db1ef502abe95','6b0837c81c01a8c7356ac72e','6b0a4414927d38441aee179b','64deae254b5dc28b318043cb'
POL,KAR,KOD,WAG=['/survivors/'+s for s in ('polaris-ice-floe-drift','karluk-wrangel-island','daikokuya-kodayu','hms-wager')]
q=lambda pt,en,es,fr:dict(zip(L,(pt,en,es,fr)))
LOTE='ferramentas/cms/fila/exploradores-lote1.json'; MB='backup-webflow/cms-gravar/corrige-mishaps-2026-12-24-1732.json.gz'
# página: coleção, item, cópia lida, história, trecho depois do qual entra a frase (tem de existir uma vez), frase com [texto da ligação], correções no mesmo parágrafo
P={
'/explorers/taqulittuq':(EXP,'6b2d4f4a9eec17b8de638b1f',LOTE,POL,
 q('jogando damas com o marido.','playing draughts with her husband.','jugando a las damas con su marido.','jouer aux dames avec son mari.'),
 q('Leia [a história da deriva do Polaris], com os 19 nomes.','Read [the story of the Polaris ice drift], with all 19 names.','Lee [la historia de la deriva del Polaris], con los 19 nombres.','Lire [l’histoire de la dérive du Polaris], avec les 19 noms.'),None),
'/explorers/hans-hendrik':(EXP,'6b2d4f4a9eec17b8de638b1a',LOTE,POL,
 q('mas o grupo dependia dos dois.','but the group depended on both.','pero el grupo dependía de los dos.','mais le groupe dépendait des deux.'),
 q('Veja [como as 19 pessoas sobreviveram à deriva].','See [how all 19 people survived the drift].','Mira [cómo sobrevivieron las 19 personas a la deriva].','Voir [comment les 19 personnes survécurent à la dérive].'),None),
'/explorers/charles-francis-hall':(EXP,'6b0891f325f395eb562c235d','backup-webflow/trafego-corpos-2026-12-20/6b0837c0a87db1ef502abe95.json.gz',POL,
 q('graças à caça dos dois homens inuit.','thanks to the hunting of the two Inuit men.','gracias a la caza de los dos hombres inuit.','grâce à la chasse des deux hommes inuits.'),
 q('A história inteira está em [A deriva do Polaris].','The full story is in [The Polaris Ice Drift].','La historia completa está en [La deriva del Polaris].','L’histoire complète est dans [La dérive du Polaris].'),None),
'/explorers/ada-blackjack':(EXP,'6b2d4f4a9eec17b8de638b10',LOTE,KAR,
 q('navio de outra expedição dele.','a ship from an earlier expedition of his.','barco de otra expedición suya.','navire d’une autre de ses expéditions.'),
 q('Das 25 pessoas a bordo, 14 voltaram: leia [a história do Karluk].','Of the 25 people aboard, 14 came home: read [the story of the Karluk].','De las 25 personas a bordo, volvieron 14: lee [la historia del Karluk].','Des 25 personnes à bord, 14 revinrent : lire [l’histoire du Karluk].'),None),
'/explorers/nakahama-manjiro':(EXP,'6b2d4f4a9eec17b8de638b5b','ferramentas/cms/fila/exploradores-lote1-2.json',KOD,
 q('podia ser condenado à morte.','could be condemned to death.','podía ser condenado a muerte.','risquait la mort.'),
 q('Quase 50 anos antes, outro náufrago japonês tinha voltado, pela Rússia: [Daikokuya Kōdayū].','Almost 50 years earlier, another Japanese castaway had come back, by way of Russia: [Daikokuya Kōdayū].','Casi 50 años antes, otro náufrago japonés había vuelto, por Rusia: [Daikokuya Kōdayū].','Près de 50 ans plus tôt, un autre naufragé japonais était revenu, par la Russie : [Daikokuya Kōdayū].'),None),
'/destinations/wrangel-island':(DES,'6b13ee38f60a8893715ea827','backup-webflow/cms-gravar/exploradores-lote1-lugares-1718.json.gz',KAR,
 q('ia a pé até a Sibéria buscar socorro.','walked to Siberia to get help.','iba a pie hasta Siberia a buscar ayuda.','partait à pied chercher du secours en Sibérie.'),
 q('Três morreram na ilha e 12 foram resgatados: leia [a história do Karluk].','Three died on the island and 12 were rescued: read [the story of the Karluk].','Tres murieron en la isla y 12 fueron rescatados: lee [la historia del Karluk].','Trois sont morts sur l’île et 12 ont été secourus : lire [l’histoire du Karluk].'),
 q(('passaram nove meses na ilha','passaram quase seis meses na ilha'),('spent nine months on the island','spent almost six months on the island'),('pasaron nueve meses en la isla','pasaron casi seis meses en la isla'),('ont passé neuf mois sur l’île','ont passé près de six mois sur l’île'))),
'/destinations/aleutian-islands':(DES,'6b09b2f93727a24864ca7886','backup-webflow/cms-gravar/seg-convites-2-1333.json.gz',KOD,
 q('forçaram os aleútes a caçar lontras para eles.','forcing the Aleuts to hunt otters for them.','obligaron a los aleutianos a cazar nutrias para ellos.','ont forcé les Aléoutes à chasser la loutre pour eux.'),
 q('De 1783 a 1787, náufragos japoneses viveram em Amchitka e contaram o que viram: leia [Daikokuya Kōdayū].','From 1783 to 1787, Japanese castaways lived on Amchitka and told what they saw: read [Daikokuya Kōdayū].','De 1783 a 1787, unos náufragos japoneses vivieron en Amchitka y contaron lo que vieron: lee [Daikokuya Kōdayū].','De 1783 à 1787, des naufragés japonais ont vécu à Amchitka et raconté ce qu’ils avaient vu : lire [Daikokuya Kōdayū].'),None),
'/mishaps/ada-blackjack-wrangel':(MIS,'6b1ee46d2e6bf904e6d52091',MB,KAR,
 q('rumo à Sibéria e nunca mais foram vistos.','towards Siberia and were never seen again.','hacia Siberia y nunca más se supo de ellos.','vers la Sibérie et disparaissent.'),
 q('Um deles, Fred Maurer, já tinha passado meses nessa ilha em 1914, [depois do naufrágio do Karluk].','One of them, Fred Maurer, had already spent months on that island in 1914, [after the loss of the Karluk].','Uno de ellos, Fred Maurer, ya había pasado meses en esa isla en 1914, [tras el naufragio del Karluk].','L’un d’eux, Fred Maurer, avait déjà passé des mois sur cette île en 1914, [après le naufrage du Karluk].'),None),
'/mishaps/manjiro-castaway':(MIS,'6b1ee5a8c854890e51b8437b',MB,KOD,
 q('voltar para casa seria um risco.','going home would be a risk.','volver a casa sería un riesgo.','rentrer serait un risque.'),
 q('Quase 50 anos antes, [Daikokuya Kōdayū] tinha voltado, pela Rússia.','Almost 50 years earlier, [Daikokuya Kōdayū] had come back, by way of Russia.','Casi 50 años antes, [Daikokuya Kōdayū] había vuelto, por Rusia.','Près de 50 ans plus tôt, [Daikokuya Kōdayū] était revenu, par la Russie.'),None),
}
LIVRO=('6b2d3d7345bfe33a0ff3a1af',('ferramentas/cms/fila/livros-lancamento-1.json','ferramentas/cms/fila/livros-lancamento-2.json'),
 q('em tradução de Pedro Maia Soares.','grandfather of the poet.','abuelo del poeta.','grand-père du poète.'),
 q('O capitão só voltou graças ao cacique chono Martín Olleta: leia [Os náufragos do Wager].','The captain got home only thanks to the Chono cacique Martín Olleta: read [The Castaways of the Wager].','El capitán volvió gracias al cacique chono Martín Olleta: lee [Los náufragos del Wager].','Le capitaine ne rentra que grâce au cacique chono Martín Olleta : lire [Les naufragés du Wager].'))
def nb(l,x): return x.replace(' :','\u00a0:') if l=='fr' else x
def liga(l,frase,alvo,ini=''): a,b=nb(l,frase[l]).split('['); t,z=b.split(']'); return f' {a}<a href="{PRE[l]}{alvo}"{ini}>{t}</a>{z}'
def abre(f):
    with (gzip.open(R+'/'+f,'rt',encoding='utf8') if f.endswith('.gz') else open(R+'/'+f,encoding='utf8')) as g: return json.load(g)
def campo(f,item,nome):
    d=abre(f); o={}
    for x in (d if isinstance(d,list) else d['itens']):
        if x.get('id')!=item: continue
        l=next((k for k in L if LOC[k]==(x.get('cmsLocaleId') or x.get('loc'))),None)
        c=(x.get('fieldData') or {}).get(nome) or (x.get('valor') if x.get('campo')==nome else None)
        if c: o[l]=c
    return o
def trocas():
    o={}
    for p,(col,item,f,alvo,fim,frase,corr) in P.items():
        cs=campo(f,item,'corpo'); assert set(cs)==set(L),(p,set(cs))
        for l in L:
            t=[(fim[l],fim[l]+liga(l,frase,alvo,' class="dw-link"'))]+([corr[l]] if corr else [])
            for a,_ in t: assert cs[l].count(a)==1,(p,l,cs[l].count(a),a)
            assert alvo not in cs[l]; o[p,l]=(col,item,t)
    return o
def livro(fs):
    i,_,fim,frase=LIVRO; o={}
    for f in fs: o.update(campo(f,i,'analise'))
    assert set(o)==set(L),set(o); r={}
    for l in L: assert o[l].count(fim[l]+'</p>')==1 and WAG not in o[l],(l,'análise mudou'); r[l]=o[l].replace(fim[l]+'</p>',fim[l]+liga(l,frase,WAG)+'</p>')
    return r
def grava(n,col,its): json.dump({'colecao':col,'itens':its},open(f'{R}/ferramentas/cms/fila/{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('gravado',n,len(its))
if __name__=='__main__':
    m=(sys.argv[1:] or ['?'])[0]
    if m=='confere':
        T=trocas(); livro(LIVRO[1]); h=open(A+'/ligar-lote2-cabeca.md',encoding='utf8').read()
        for p,(col,item,f,alvo,fim,frase,corr) in P.items():
            h+=f'\n## {p} → {alvo}\nItem `{item}`, coleção `{col}`. Lido em `{f}`.\n\n| Língua | Logo depois de | Entra |\n|---|---|---|\n'
            for l in L: h+=f'| {l} | {fim[l]} | {nb(l,frase[l])} |\n'
            if corr: h+='\n**Correção no mesmo parágrafo** (de 12 de março a 7 de setembro de 1914 não chega a seis meses):\n'+''.join(f'- {l}: "{corr[l][0]}" → "{corr[l][1]}"\n' for l in L)
        h+=f'\n## /indicacoes-de-literatura/the-wager → {WAG}\nItem `{LIVRO[0]}`, coleção `{LIV}`, campo `analise`, no fim do parágrafo.\n\n| Língua | Logo depois de | Entra |\n|---|---|---|\n'+''.join(f'| {l} | {LIVRO[2][l]} | {nb(l,LIVRO[3][l])} |\n' for l in L)
        open(A+'/LIGAR-LOTE2.md','w',encoding='utf8').write(h); print('LIGAR-LOTE2.md escrito;',len(T)+4,'trechos conferidos')
    elif m=='filas':
        T=trocas()
        for n,c in (('exploradores',EXP),('destinos',DES),('mishaps',MIS)): grava('lig-sob2-'+n,c,[{'id':i,'cmsLocaleId':LOC[l],'slug':p.split('/')[-1],'lingua':l,'fieldData':{},'trocas':[{'antes':a,'depois':b} for a,b in t]} for (p,l),(col,i,t) in T.items() if col==c])
        grava('lig-sob2-livro-ler',LIV,[{'id':LIVRO[0],'cmsLocaleId':LOC[l],'fieldData':{}} for l in L])
    elif m=='livro': grava('lig-sob2-livro',LIV,[{'id':LIVRO[0],'cmsLocaleId':LOC[l],'fieldData':{'analise':v}} for l,v in livro(sys.argv[2:]).items()])
    else: print(__doc__)
