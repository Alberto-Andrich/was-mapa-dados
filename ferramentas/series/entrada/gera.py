"""Páginas de entrada das séries: textos nas 4 línguas e chamadas prontas para o Webflow (24/12/2026, chat 74).
Uso: python3 -B ferramentas/series/entrada/gera.py  -> grava paginas.json (lido por quem aplica: dossies/series/APLICAR-2026-12-24.md)."""
import json, os
A=os.path.dirname(os.path.abspath(__file__)); L=['pt','en','es','fr']; N='\u00a0'
LOC={'en':'6b084c5316d65d07bf2c66d0','es':'6b084c5316d65d07bf2c66d1','fr':'6b0db0cbbd280a2da6c9d11a'}
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
# elemento (o mesmo id na cópia) -> (nome, molde do HTML nas línguas)
EL={'h1':('029b97b6-9ae0-93fe-d849-21645a9b14f9','<h1 class="pg-avex-head-title">{}</h1>'),
'lead':('f69bc8ee-e7c3-6134-c730-db563fa65c7b','<p class="dw-lead">{}</p>'),
'f1l':('2001dbef-6d57-b7ac-5b24-461fa2a88492','<div class="dw-fact-l">{}</div>'),'f1v':('2001dbef-6d57-b7ac-5b24-461fa2a88494','<div class="dw-fact-v">{}</div>'),
'f2l':('2001dbef-6d57-b7ac-5b24-461fa2a88496','<div class="dw-fact-l">{}</div>'),'f2v':('2001dbef-6d57-b7ac-5b24-461fa2a88498','<div class="dw-fact-v">{}</div>'),
'small':('f69bc8ee-e7c3-6134-c730-db563fa65c8a','<p class="dw-small">{}</p>'),
'h2':('2b556144-7fd2-e8fb-6f0d-a4844208e570','<h2 class="dw-h2">{}</h2>'),
'h2b':('53d54995-70ea-f20a-08ee-b341067213fe','<h2 class="dw-h2">{}</h2>'),'p':('53d54995-70ea-f20a-08ee-b34106721400','<p class="dw-p">{}</p>'),
'b1':('a26f323c-e006-0e20-1564-99293b01376e','<a class="dw-btn" href="{href}">{}</a>'),'b2':('c065ddb3-e4b7-5a62-4315-4507b27fad65','<a class="dw-btn" href="{href}">{}</a>')}
casa={'pt':'Regra da casa','en':'House rule','es':'Regla de la casa','fr':'Règle de la maison'}
PG={
'survivors':{'og':'sobreviventes','botoes':[('/trip-plan','6b2c5f149e124f13db34d015'),('/mishaps','6b0a46f8eddb0b21c3b4a554')],
 'titulo':{'pt':'Sobreviventes: histórias reais de quem voltou vivo | WAS','en':'Survivors: true stories of people who made it back | WAS','es':'Supervivientes: historias reales de quienes volvieron | WAS','fr':f'Survivants{N}: histoires vraies de ceux qui sont revenus | WAS'},
 'desc':{'pt':'Naufrágios, quedas de avião, gelo e deserto: histórias reais de quem sobreviveu, com fontes, o que deu errado e o que cada pessoa fez para voltar.',
  'en':'Shipwrecks, plane crashes, ice and desert: true, sourced stories of people who survived, what went wrong and what each of them did to get back.',
  'es':'Naufragios, accidentes de avión, hielo y desierto: historias reales de quienes sobrevivieron, con fuentes, qué salió mal y qué hizo cada persona.',
  'fr':f'Naufrages, accidents d’avion, glace et désert{N}: histoires vraies et sourcées de ceux qui ont survécu, ce qui a mal tourné et ce qu’ils ont fait.'},
 't':{'h1':{'pt':'Sobreviventes','en':'Survivors','es':'Supervivientes','fr':'Survivants'},
 'lead':{'pt':'Gente comum e grandes exploradores que ficaram sem barco, sem avião ou sem caminho, e voltaram vivos. Em cada história, procuramos três coisas: o que deu errado, o que a pessoa fez e o que fica para quem viaja.',
  'en':'Ordinary people and great explorers who lost their boat, their plane or their way, and came back alive. In each story we look for three things: what went wrong, what the person did and what it leaves for travellers.',
  'es':'Gente común y grandes exploradores que se quedaron sin barco, sin avión o sin camino, y volvieron vivos. En cada historia buscamos tres cosas: qué salió mal, qué hizo la persona y qué te deja si viajas.',
  'fr':f'Des gens ordinaires et de grands explorateurs privés de bateau, d’avion ou de chemin, et revenus vivants. Dans chaque histoire, nous cherchons trois choses{N}: ce qui a mal tourné, ce que la personne a fait et ce qu’il en reste pour les voyageurs.'},
 'f1l':casa,'f1v':{'pt':'quem morreu também tem nome; os fatos são conferidos em fonte, nada inventado','en':'those who died have names too; facts are checked against sources, nothing is made up','es':'quienes murieron también tienen nombre; los hechos se comprueban en las fuentes, nada inventado','fr':f'ceux qui sont morts ont aussi un nom{N}; les faits sont vérifiés à la source, rien n’est inventé'},
 'f2l':{'pt':'Imagens','en':'Images','es':'Imágenes','fr':'Images'},'f2v':{'pt':'fotos, gravuras e pinturas de uso livre, sempre com crédito','en':'free-to-use photos, prints and paintings, always credited','es':'fotos, grabados y pinturas de uso libre, siempre con crédito','fr':'photos, gravures et peintures libres de droits, toujours créditées'},
 'small':{'pt':'Cada história traz as fontes no fim. Algumas moram nos Perrengues da Aventura, e o cartão leva direto para lá. Se achar um erro, escreva para a WAS.','en':'Each story lists its sources at the end. Some live in Adventure Mishaps, and the card takes you straight there. If you find a mistake, write to the WAS.','es':'Cada historia cita sus fuentes al final. Algunas viven en Percances de la Aventura, y la tarjeta te lleva directo allí. Si encuentras un error, escribe a la WAS.','fr':'Chaque histoire cite ses sources à la fin. Certaines se trouvent dans les Galères de l’aventure, et la carte vous y mène directement. Si vous trouvez une erreur, écrivez à la WAS.'},
 'h2':{'pt':'As histórias','en':'The stories','es':'Las historias','fr':'Les histoires'},
 'h2b':{'pt':'Antes da sua viagem','en':'Before your own trip','es':'Antes de tu viaje','fr':'Avant votre voyage'},
 'p':{'pt':'O que mais atrasa um resgate é ninguém saber para onde você foi. Deixe o seu plano com alguém antes de sair, ou siga para as histórias mais leves.','en':'A rescue is slower when nobody knows where you went. Leave your plan with someone before you set out, or carry on to some lighter stories.','es':'Un rescate tarda más cuando nadie sabe adónde fuiste. Deja tu plan a alguien antes de salir, o sigue con historias más ligeras.','fr':'Un sauvetage est plus lent quand personne ne sait où vous êtes parti. Laissez votre plan à quelqu’un avant de partir, ou poursuivez avec des histoires plus légères.'},
 'b1':{'pt':'Deixar o meu plano','en':'Leave my plan','es':'Dejar mi plan','fr':'Laisser mon plan'},'b2':{'pt':'Perrengues da Aventura','en':'Adventure Mishaps','es':'Percances de la Aventura','fr':'Galères de l’aventure'}}},
'unsolved-mysteries':{'og':'misterios','botoes':[('/accidental-discoveries','6b0ad1b84342a0a174743515'),('/survivors','<ID DA PÁGINA /survivors, passo 5>')],
 'titulo':{'pt':'Mistérios sem Resposta: o que ainda não se sabe | WAS','en':'Unsolved Mysteries: what we still don’t know | WAS','es':'Misterios sin Respuesta: lo que aún no se sabe | WAS','fr':f'Mystères sans réponse{N}: ce qu’on ignore encore | WAS'},
 'desc':{'pt':'Aviões, navios e exploradores que sumiram, lugares e escritas sem explicação: o que se sabe, o que se supõe, o que já caiu e o que resolveria cada caso.',
  'en':'Vanished planes, ships and explorers, unexplained places and scripts: what is known, what is guessed, what has been ruled out and what would solve it.',
  'es':'Aviones, barcos y exploradores perdidos, lugares y escrituras sin explicar: qué se sabe, qué se supone, qué se descartó y qué resolvería cada caso.',
  'fr':f'Avions, navires et explorateurs disparus, lieux et écritures inexpliqués{N}: ce qu’on sait, ce qu’on suppose, ce qui est écarté, ce qui trancherait.'},
 't':{'h1':{'pt':'Mistérios sem Resposta','en':'Unsolved Mysteries','es':'Misterios sin Respuesta','fr':'Mystères sans réponse'},
 'lead':{'pt':'Aviões, navios e exploradores que sumiram, cidades que ninguém achou, escritas que ninguém lê. Em cada caso, separamos o que se sabe, o que se supõe e o que já caiu, e dizemos o que resolveria a pergunta.',
  'en':'Planes, ships and explorers that vanished, cities nobody has found, scripts nobody can read. In each case we separate what is known, what is guessed and what has been ruled out, and say what would settle the question.',
  'es':'Aviones, barcos y exploradores que desaparecieron, ciudades que nadie encontró, escrituras que nadie lee. En cada caso separamos lo que se sabe, lo que se supone y lo que ya se descartó, y decimos qué resolvería la pregunta.',
  'fr':'Des avions, des navires et des explorateurs disparus, des cités que personne n’a trouvées, des écritures que personne ne lit. Dans chaque cas, nous séparons ce qu’on sait, ce qu’on suppose et ce qui est écarté, et nous disons ce qui trancherait la question.'},
 'f1l':casa,'f1v':{'pt':'sem sobrenatural; hipótese aparece como hipótese, e a obra de um povo é daquele povo','en':'nothing supernatural; a hypothesis is called a hypothesis, and a people’s work belongs to that people','es':'nada sobrenatural; una hipótesis se presenta como hipótesis, y la obra de un pueblo es de ese pueblo','fr':f'rien de surnaturel{N}; une hypothèse est présentée comme telle, et l’œuvre d’un peuple appartient à ce peuple'},
 'f2l':{'pt':'Selo de cada caso','en':'Label on each case','es':'Sello de cada caso','fr':'Étiquette de chaque cas'},'f2v':{'pt':'em aberto, quase resolvido ou em disputa','en':'open, nearly solved or disputed','es':'abierto, casi resuelto o en disputa','fr':'ouvert, presque résolu ou contesté'},
 'small':{'pt':'Cada caso traz as fontes no fim. Se achar um erro ou uma pista nova, escreva para a WAS.','en':'Each case lists its sources at the end. If you find a mistake or a new lead, write to the WAS.','es':'Cada caso cita sus fuentes al final. Si encuentras un error o una pista nueva, escribe a la WAS.','fr':'Chaque cas cite ses sources à la fin. Si vous trouvez une erreur ou une nouvelle piste, écrivez à la WAS.'},
 'h2':{'pt':'Os casos','en':'The cases','es':'Los casos','fr':'Les cas'},
 'h2b':{'pt':'Mais histórias de aventura','en':'More adventure stories','es':'Más historias de aventura','fr':'Plus d’histoires d’aventure'},
 'p':{'pt':'Algumas respostas apareceram quando ninguém procurava. Outras histórias terminaram com todos de volta.','en':'Some answers turned up when nobody was looking. Other stories ended with everyone back home.','es':'Algunas respuestas aparecieron cuando nadie las buscaba. Otras historias terminaron con todos de vuelta.','fr':'Certaines réponses sont apparues quand personne ne les cherchait. D’autres histoires se sont terminées avec tout le monde de retour.'},
 'b1':{'pt':'Descobertas por Acaso','en':'Accidental Discoveries','es':'Descubrimientos por Casualidad','fr':'Découvertes par hasard'},'b2':{'pt':'Sobreviventes','en':'Survivors','es':'Supervivientes','fr':'Survivants'}}}}
def tudo():
    out={}
    for s,p in PG.items():
        for l in L:
            a,b=len(p['titulo'][l]),len(p['desc'][l]); assert a<=65 and 110<=b<=160,(s,l,a,b)
        assert set(p['t'])==set(EL)
        href={'b1':p['botoes'][0][0],'b2':p['botoes'][1][0]}
        out[s]={'criar':{'title':p['t']['h1']['pt'],'slug':s,'duplicateOf':'6b0a46f8eddb0b21c3b4a554','seo':{'title':p['titulo']['pt'],'description':p['desc']['pt']}},
         'set_text_pt':[{'element':EL[k][0],'text':p['t'][k]['pt']} for k in EL],
         'set_link_pt':[{'element':EL[k][0],'linkType':'page','link':p['botoes'][i][1]} for i,k in enumerate(('b1','b2'))],
         'head':f'<link rel="stylesheet" href="{W}series/series-1.0.0.css">\n<meta property="og:image" content="{W}teaser/og/{p["og"]}.jpg">',
         'footer':f'<!-- 24/12/2026 Página de entrada da série (chat 74). Guia: dossies/series/APLICAR-2026-12-24.md. -->\n<script src="{W}series/series-1.0.0.js" defer></script>',
         'linguas':{l:{'localeId':LOC[l],'title':p['t']['h1'][l],'seo':{'title':p['titulo'][l],'description':p['desc'][l]},
           'nodes':[{'nodeId':EL[k][0],'text':EL[k][1].replace('{href}',href.get(k,'')).format(p['t'][k][l])} for k in EL]} for l in LOC}}
    return out
if __name__=='__main__':
    json.dump(tudo(),open(A+'/paginas.json','w'),ensure_ascii=False,indent=1); print('paginas.json ok')
