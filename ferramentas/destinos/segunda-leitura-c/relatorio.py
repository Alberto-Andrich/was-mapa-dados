"""Gera dossies/conferencia-seguranca/SEGUNDA-LEITURA-C1-APLICAR.md a partir das filas."""
import re,os,difflib
from leitor import *; import monta; from segs import segs; from ajustes import E as AJ
C,N,X=monta.tudo(); S=trocas(); t=open(MD,encoding='utf8').read()
US=sum('escriba a la WAS' in C[s+'|es']['fieldData']['corpo'] for s in ORD)
DEC={
'kruger-national-park':'A declaração aduaneira se preenche nas 24 horas antes do último voo (SARS: “no more than 24 hours before departure”). Em português estava “até 24 horas antes”, que parece prazo. O cartão do norte agora aponta para o alerta de Pafuri.',
'cape-town':'Mesma correção da declaração aduaneira. A trilha a pé da Table Mountain ganhou o aviso de ir em grupo.',
'ojos-del-salado':'Os roteiros pela Argentina e “sem ir ao cume” também subiam direto: agora mandam subir em etapas.',
'aconcagua':'Na barra dos meses, março e novembro passaram a “evitar”, porque nesta temporada a subida só vale de 1/12 a 15/2. Rever para 2027/28.',
'villarrica-volcano':'O resumo e a descrição de busca ainda falavam em “alerta amarelo”. O link da notícia de 2017 saiu da lista de fontes.',
'atacama-desert':'Os cartões de El Tatio e das lagunas não diziam para aclimatar antes.',
'hekla':'O número do topo e o cartão da subida davam a entender que sempre há aviso.',
'mount-etna':'O resumo e o roteiro de três dias prometiam as crateras do cume. A fase de pré-alerta de 12/10 só foi achada em sites de operadores.',
'boiling-lake':'A descrição de busca dizia 13 km; agora 9 a 13.',
'kilauea':'O aviso previa o próximo episódio entre 26/12 e 2/1 e envelheceria em dias. Agora manda ver a data provável na página do USGS. O Mauna Kea aparecia em dois cartões sem aviso de altitude.',
'pico-da-neblina-national-park':'Alerta no começo e no resumo, sem trocar o modelo da página.',
'kakadu-national-park':'Os cartões de Gunlom, Maguk, Jim Jim e Twin Falls convidavam a ir sem dizer que estão fechados.',
'the-baths':'A página dizia “do barco, nada-se até a praia”, e um homem morreu assim em 2025. O cartão de entrada virou “nas 72 horas antes de chegar”.',
'grace-bay':'Os dois cartões de snorkel agora apontam para o aviso de tubarões.',
'saba':'O cartão levava “até o cume”, com o ponto mais alto fechado.',
'trunk-bay':'A parte “O que fazer” dizia só “água calma”.',
'itatiaia-national-park':'O roteiro de dois dias punha banho no Lago Azul sem condição.',
}
def dif(a,b):
    A,B=[re.findall(r'.+?(?:[.!?](?=\s|$)\s*|$)',z) or [z] for z in (a,b)]; o=[]
    for op,i,j,m,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': o.append((''.join(A[i:j]).strip(),''.join(B[m:n]).strip()))
    return o
BASE,_=monta.aplica(C,S); o=[]; w=o.append
J=outras(); JG={}
for k,(p,f) in J.items(): JG.setdefault(p,set()).add(k.split('|')[0])
O=cms()
w('# Segunda leitura, terceira rodada, primeira metade: 36 guias prontos para gravar (24/12/2026)\n')
w('**Nada foi gravado no Webflow nem publicado.** São os 36 mais graves dos 72 guias novos de `ferramentas/destinos/conta2/segunda-leitura.md`, na ordem do arquivo.\n')
w('| Fila (`ferramentas/cms/fila/`) | Guias |\n|---|---|')
for n in range(0,len(ORD),12): w(f'| `seg-leitura2c-{n//12+1}.json` ({4*len(ORD[n:n+12])} itens) | '+', '.join(ORD[n:n+12])+' |')
w('\n## Antes de gravar')
w('- **Ordem com a fila dos convites.** Estes guias também estão em filas de outro assistente, e juntei a mudança dele na minha:')
for p in sorted(JG): w(f'  - `{p}`: '+', '.join(sorted(JG[p])))
w('- Se a fila dos convites for gravada DEPOIS da minha, ela apaga as minhas correções nesses guias. Gravar a dele antes, ou tirar esses guias da dele. Se ele refizer a fila, rodar o `monta.py` de novo.')
w('- A base foi lida do CMS na manhã de 24/12, só para leitura (`base-cms-c.json.gz`). Se alguém gravou um destes guias depois, a fila apaga a mudança.')
def mudou(c): return ', '.join(s for s in ORD if N[s+'|pt'][c]!=O[s+'|pt']['fieldData'][c])
w(f'- Mudam `corpo` e `atualizado-em`; também `resumo` em {mudou("resumo")}; e `descricao-seo` em {mudou("descricao-seo")}. O JSON-LD não muda.')
w('- Refazer: em `ferramentas/destinos/segunda-leitura-c/`, `python3 monta.py filas` e depois `python3 testa.py`.\n')
w('## Vence logo: reler')
w("""- **villarrica-volcano:** nível do SERNAGEOMIN (último dado achado: 29/10) e regra da CONAF.
- **mount-etna, stromboli, kilauea, la-soufriere-guadeloupe, azores:** nível do vulcão.
- **vatnajokull:** fase de incerteza em Svínafellsheiði, desde 16/12.
- **boiling-lake:** reabertura da trilha.
- **kakadu:** boletim de acesso de 24/12.
- **yosemite e grand-canyon:** trilhas, água e pontes; o passe de 250 dólares muda em 1º de janeiro.
- **fernando-de-noronha:** taxa de 2027.
- **aconcagua:** subida só até 15 de fevereiro.
- **mount-vesuvius:** terremotos nos Campos Flégreos.
""")
w('## Como foi feito')
w(f'- {sum(len(S[s]) for s in ORD)} trocas nas 4 línguas e {sum(map(len,AJ.values()))} ajustes meus (`ajustes.py`), quase todos para tirar contradições da mesma página.')
w('- Li cada página em português depois das trocas. **Não reli:** a seção História, “Lugares parecidos”, legendas e rotas históricas.')
w('- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte desses trechos foi lida por inteiro.')
w(f'- **Espanhol em “tú”:** {US} páginas estavam em “usted”. Revi as frases convertidas; a busca final não achou “usted” restante.')
w('- Teste automático (`testa.py`): 144 itens, 36 guias, 0 erros. Não julga se o fato está certo.\n')
w('## Fontes que eu reabri em 24/12/2026')
w('A ferramenta de leitura muitas vezes entrega cópia guardada, de até alguns dias antes.\n')
w("""- **Confirmadas em página oficial:** África do Sul (Reino Unido e SARS); Svínafellsjökull (Defesa Civil da Islândia); Hekla (instituto meteorológico, página de 2016); Fimmvörðuháls (órgão de turismo da Islândia); Boiling Lake (Discover Dominica); Yosemite e Grand Canyon (NPS); La Soufrière de São Vicente (parques nacionais); Kīlauea (USGS) e altitude do Mauna Kea (Universidade do Havaí); Pico (Portaria 64/2023: resgate, avisos do IPMA, horário e GPS); Teide com neve (Tenerife ON); Vesúvio (parque); Stromboli (alerta amarelo, proibição de 2 milhas, dois toques de sirene); Noronha (avisos do parque e protocolo do capacete); fronteira do Brasil (EUA e Reino Unido); Itatiaia (norma do parque: corda, guia, horários); Kakadu (acesso de 24/12 e segurança); febre amarela na Austrália; Chile (Reino Unido, só a emergência em Cautín); Zimbábue, Zâmbia, Ilhas Virgens Britânicas e Granada (Reino Unido, entrada); Turks e Caicos (EUA e Reino Unido).
- **Confirmadas só por imprensa ou trecho de busca:** avalanche do Toubkal; datas do Aconcágua (Los Andes, 27/11); escala nova do Villarrica (La Tercera, 29/10); febre amarela em Sint Maarten, Statia e Bonaire (TravelHealthPro, no trecho da busca).
- **Procurei e não confirmei:** a fase do Etna depois de agosto em página oficial; o boletim de trilhas de Saba, que não abriu.
""")
w('**Não reabri, vale a leitura da outra equipe:** mortes em The Baths, Grace Bay, Trunk Bay, Lençóis, Noronha, cataratas Vitória e Bonaire; Pafuri; Guadalupe (ordem da prefeitura e boletim); regra de guia fora do horário no Pico; níveis dos Açores; Campos Flégreos; Dominica e São Vicente (febre amarela); medusas da Austrália; minas no Atacama; vistos e taxas; avisos gerais dos EUA fora do Brasil e de Turks e Caicos.\n')
w('## Não casou de primeira')
w("""- Valor curto repetido na página (villarrica 2 e 8, boiling-lake 4, mount-pico 5): troquei só o elemento inteiro indicado em “Onde”.
- aconcagua 1: o texto antigo tinha meses em negrito, que saíram com ele.
- villarrica 1: o negrito passou para a primeira frase nova. villarrica 10: troca de texto e de link.
- fernando-de-noronha 11: acréscimo no meio de um valor do quadro.
""")
w('## Decidir ou conferir')
w("""- **tassili-n-ajjer** não entrou: está com outro assistente.
- **“Até 24 (ou 72) horas antes”:** procurar a frase em outros guias da África do Sul e da Índia.
- **pico-da-neblina:** basta o alerta no topo, ou deve sair das sugestões de viagem?
- As fontes novas não entraram como links no fim das páginas, fora a do Villarrica.
- **Falta a segunda metade:** 36 guias, os menos graves.
""")
w('## Por guia\n')
for s in ORD:
    b=re.search(r'^## '+re.escape(s)+r' \((.*?)\)\n(.*?)(?=^## |\Z)',t,re.M|re.S); w(f'### {s} ({b[1]})')
    for x in S[s]: w(f"- Troca {x['n']} ({x['grave']}): {x['titulo'].split(' (texto comum')[0]}")
    x0=[x[2] for x in segs(BASE[s+'|pt']['corpo'])]; x1=[x[2] for x in segs(N[s+'|pt']['corpo'])]
    if s in AJ:
        w('- **Ajustado depois das trocas (pt):**')
        if len(x1)==len(x0)+1: i=next(i for i in range(len(x0)) if x0[i]!=x1[i]); w(f'  - Alerta novo no topo: {x1[i]}'); x1=x1[:i]+x1[i+1:]
        assert len(x0)==len(x1),s
        for p,q in zip(x0,x1):
            if p!=q and 'escreva para a WAS' not in q:
                for a_,n_ in dif(p,q): w('  - '+(f'Antes: {a_} → ' if a_ else 'Acrescentado: ')+n_)
        for c in('resumo','descricao-seo'):
            if N[s+'|pt'][c]!=C[s+'|pt']['fieldData'][c]: w(f'  - {c}: {N[s+"|pt"][c]}')
    if s in DEC: w('- **Decisão:** '+DEC[s])
    m=re.search(r'^\*\*Não confirmado:\*\* (.*)$',b[2],re.M)
    if m: w('- **Sem confirmar, segundo a segunda leitura'+(' (a conferência dos vulcões pode ter respondido):** ' if s in('mount-bromo','mount-yasur','mount-rinjani','manaslu','carstensz-pyramid') else ':** ')+m[1])
    w('')
open(os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','SEGUNDA-LEITURA-C1-APLICAR.md'),'w',encoding='utf8').write('\n'.join(o)); print('linhas',len(o),'usted',US)
