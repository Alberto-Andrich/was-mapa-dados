"""Página de entrada /court-of-history: textos nas 4 línguas e chamadas prontas (24/12/2026). Uso: python3 -B ferramentas/tribunal/entrada/gera.py -> paginas.json
Os textos principais vêm de ../abertura.json. Molde: cópia de /unsolved-mysteries (PAG_M), que conserva os ids dos elementos."""
import json,os,re
A=os.path.dirname(os.path.abspath(__file__)); L=['pt','en','es','fr']; N='\u00a0'
LOC={'en':'6b084c5316d65d07bf2c66d0','es':'6b084c5316d65d07bf2c66d1','fr':'6b0db0cbbd280a2da6c9d11a'}
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'; PAG_M='6b2ce9ed36a23c8c19255c08'; PAG_S='6b2ce9e2b8c0808bb6630fde'
B=json.load(open(A+'/../abertura.json',encoding='utf8'))
fr=lambda s:re.sub(r' ([;:?!»])',N+r'\1',s).replace('« ','«'+N)
B={k:{l:(fr(v) if l=='fr' else v) for l,v in d.items()} for k,d in B.items()}
def T(p,e,s,f): return {'pt':p,'en':e,'es':s,'fr':fr(f)}
# id do elemento ('SUB' e 'B1' são criados no passo 5; trocar pelo id novo), molde do HTML nas línguas
EL={'h1':('029b97b6-9ae0-93fe-d849-21645a9b14f9','<h1 class="pg-avex-head-title">{}</h1>'),
'sub':('SUB','<p class="dw-p">{}</p>'),
'lead':('f69bc8ee-e7c3-6134-c730-db563fa65c7b','<p class="dw-lead">{}</p>'),
'f1l':('2001dbef-6d57-b7ac-5b24-461fa2a88492','<div class="dw-fact-l">{}</div>'),'f1v':('2001dbef-6d57-b7ac-5b24-461fa2a88494','<div class="dw-fact-v">{}</div>'),
'f2l':('2001dbef-6d57-b7ac-5b24-461fa2a88496','<div class="dw-fact-l">{}</div>'),'f2v':('2001dbef-6d57-b7ac-5b24-461fa2a88498','<div class="dw-fact-v">{}</div>'),
'small':('f69bc8ee-e7c3-6134-c730-db563fa65c8a','<p class="dw-small">{}</p>'),
'h2':('2b556144-7fd2-e8fb-6f0d-a4844208e570','<h2 class="dw-h2">{}</h2>'),
'h2b':('53d54995-70ea-f20a-08ee-b341067213fe','<h2 class="dw-h2">{}</h2>'),'p':('53d54995-70ea-f20a-08ee-b34106721400','<p class="dw-p">{}</p>'),
'b1':('B1','<a class="dw-btn" data-wf-link-page-id="'+PAG_M+'">{}</a>'),'b2':('00d5ac89-429e-99fa-805d-bd696a16b132','<a class="dw-btn" data-wf-link-page-id="'+PAG_S+'">{}</a>')}
X={'h1':B['nome'],'sub':B['subtitulo'],'lead':B['abertura'],
'f1l':T('Regra da casa','House rule','Regla de la casa','Règle de la maison'),
'f1v':T('cada lado fala com os seus melhores argumentos; toda prova tem fonte','each side speaks with its best arguments; every piece of evidence has a source','cada lado habla con sus mejores argumentos; toda prueba tiene fuente','chaque camp parle avec ses meilleurs arguments ; chaque preuve a sa source'),
'f2l':T('A balança de cada caso','The scales in each case','La balanza de cada caso','La balance de chaque affaire'),
'f2v':T('empate, pende para um lado, quase todos de um lado ou depende do critério: é onde os estudos estão hoje, não uma sentença','a tie, tips to one side, almost all on one side or depends on the criterion: it shows where the research stands today, not a verdict','empate, se inclina hacia un lado, casi todos de un lado o depende del criterio: es donde están hoy los estudios, no una sentencia','égalité, penche d’un côté, presque tous du même côté ou dépend du critère : c’est l’état actuel des recherches, pas un verdict'),
'small':T('Cada caso traz no fim as fontes de cada lado. Se você conhece uma fonte melhor, escreva para a WAS.','Each case ends with the sources for each side. If you know a better source, write to the WAS.','Cada caso trae al final las fuentes de cada lado. Si conoces una fuente mejor, escribe a la WAS.','Chaque affaire cite à la fin les sources de chaque camp. Si vous connaissez une meilleure source, écrivez à la WAS.'),
'h2':T('Os casos','The cases','Los casos','Les affaires'),
'h2b':T('Mais histórias de aventura','More adventure stories','Más historias de aventura','Plus d’histoires d’aventure'),
'p':T('Há perguntas que ninguém respondeu ainda. E há histórias de quem ficou sem saída e voltou vivo.','Some questions nobody has answered yet. And some stories are about people who ran out of options and came back alive.','Hay preguntas que nadie ha respondido todavía. Y hay historias de quienes se quedaron sin salida y volvieron vivos.','Il y a des questions auxquelles personne n’a encore répondu. Et des histoires de gens sans issue, revenus vivants.'),
'b1':T('Mistérios sem Resposta','Unsolved Mysteries','Misterios sin Respuesta','Mystères sans réponse'),'b2':T('Sobreviventes','Survivors','Supervivientes','Survivants')}
def tudo():
    assert set(X)==set(EL)
    for l in L:
        a,b=len(B['titulo_seo'][l]),len(B['descricao_seo'][l]); assert a<=65 and 110<=b<=160,(l,a,b)
    pula=('sub','b1','b2')
    return {'court-of-history':{
     'criar':{'site_id':'5c8fb586e1e6032286bcf1ef','title':B['nome']['pt'],'slug':'court-of-history','duplicateOf':PAG_M,'draft':True,'seo':{'title':B['titulo_seo']['pt'],'description':B['descricao_seo']['pt']}},
     'set_text_pt':[{'element':EL[k][0],'text':X[k]['pt']} for k in EL if k not in pula],
     'subtitulo_pt':X['sub']['pt'],'botao1_pt':X['b1']['pt'],
     'head':f'<link rel="stylesheet" href="{W}series/series-1.1.0.css">\n<meta name="was-icone" content="tribunal">\n<meta property="og:image" content="{W}teaser/og/tribunal.jpg">',
     'footer':f'<!-- 24/12/2026 Entrada de O Tribunal da História (chat 74). Guia: ferramentas/tribunal/APLICAR.md. -->\n<script src="{W}series/series-1.1.0.js" defer></script>',
     'linguas':{l:{'localeId':LOC[l],'title':B['nome'][l],'seo':{'title':B['titulo_seo'][l],'description':B['descricao_seo'][l]},'nodes':[{'nodeId':EL[k][0],'text':EL[k][1].format(X[k][l])} for k in EL]} for l in LOC}}}
if __name__=='__main__':
    json.dump(tudo(),open(A+'/paginas.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('paginas.json ok')
