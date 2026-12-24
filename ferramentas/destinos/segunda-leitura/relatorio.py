"""Gera dossies/conferencia-seguranca/SEGUNDA-LEITURA-APLICAR.md a partir das filas."""
import re,os,difflib
from leitor import *; import monta; from segs import segs; from ajustes import E as AJ
C,N,X=monta.tudo(); S=trocas(); t=open(MD,encoding='utf8').read()
bp={x[2] for x in segs(N['broad-peak|pt']['corpo'])}; g=[x[2] for x in segs(N['gasherbrum-i|pt']['corpo'])]; ig=sum(x in bp for x in g)
US=sum('escriba a la WAS' in C[s+'|es']['fieldData']['corpo'] for s in ORD)
DEC={
'mount-bromo':'O limite de 1 km não nasceu da erupção de 5/11: acompanha o nível II. Semeru: a trilha até Ranu Kumbolo está aberta até 31/12, e só o topo é proibido. Mudaram também as etiquetas dos cartões, o dia 2, o resumo e a descrição de busca, que ainda prometiam a cratera.',
'mount-yasur':'O texto “faça duas visitas” virou aviso de que cada ida é mais tempo na zona de perigo. O relatório de 02/12/2026 entrou no lugar do boletim de março de 2025.',
'mount-rinjani':'A segunda leitura dizia que Senaru estava fechada. Reabriu em 03/10/2026; Torean é que seguia fechada. Tudo fecha de 01/01 a 31/03/2027. O link da fonte do Jawa Pos foi trocado pelo da Antara.',
'krakatoa':'A zona de 1 km das novas ilhas só aparecia no aviso do topo; entrou no quadro, no roteiro, nos custos e em “Como chegar”. O texto oferecia desembarque “nos períodos de calma”: agora diz que hoje não há.',
'carstensz-pyramid':'Um roteiro oferecia Wamena e o Vale do Baliem, que ficam em província de nível 4: entrou o aviso.',
'iztaccihuatl-popocatepetl':'O resumo mandava ver o vulcão “do Paso de Cortés”, que fica dentro do raio de 12 km. Corrigido, com aviso na abertura e no cartão do mirante.',
'mount-elbrus':'Fica no modelo comum, com “não recomendamos”. Os roteiros agora dizem que são só registro.',
'sagarmatha-national-park':'A dica “ande com guia ou em grupo” contradizia o guia obrigatório: corrigida.',
'makalu':'A página ainda dizia “seis a oito dias” até o campo-base; o roteiro novo leva cerca de dez. Corrigido em três lugares.',
'manaslu':'A segunda leitura dava o vale de Tsum como bloqueado; reabriu em 25/10/2026, com pontes provisórias. A frase “as regras sobre guia mudam” contradizia a dica nova e saiu.',
'salar-de-uyuni':'A troca do frio juntava refúgio, saco de dormir e flamingos numa frase só: separada em três.',
'k2':'O roteiro não tinha descanso e contradizia a regra nova de altitude: entrou um dia em Paiju. É sugestão nossa, sem fonte aberta: confirmar com uma agência.',
'old-havana':'Alerta no começo da página e no resumo, sem trocar o modelo. O canhonaço das 21h e Viñales ganharam aviso. Entrou o seguro exigido, segundo os EUA.',
'asmara':'Alerta no começo da página e no resumo, sem trocar o modelo. A cidade fica a uns 77 km da fronteira com a Etiópia (medida nossa no mapa, erro de 1 ou 2 km), dentro dos 80 km que os EUA põem em “não viaje”. O texto da conferência dizia “no limite”; escrevi “por pouco, dentro”.',
'tai-national-park':'Alerta no começo da página e no resumo, sem trocar o modelo.',
'bazaruto-archipelago-national-park':'A página dizia ciclones de dezembro a março; agora diz novembro a abril. Entrou o Gezani (fev. 2026). O alerta vermelho de 23 e 24/12 ficou de fora, porque envelhece em um dia: a página manda conferir o INAM antes de sair.',
'mount-karthala':'Ciclones de novembro a maio, como no aviso britânico. A página dizia dezembro a março.',
'broad-peak':f'Quase igual ao gasherbrum-i: {ig} dos {len(g)} trechos de texto do gasherbrum-i ({round(100*ig/len(g))}%) são idênticos aos daqui. Só apontado, não reescrito.',
'gasherbrum-i':'Ver broad-peak.',
}
def dif(a,b):
    A,B=[re.findall(r'.+?(?:[.!?](?=\s|$)\s*|$)',z) or [z] for z in (a,b)]; o=[]
    for op,i,j,m,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': o.append((''.join(A[i:j]).strip(),''.join(B[m:n]).strip()))
    return o
BASE,_=monta.aplica(C,S); o=[]; w=o.append
w('# Segunda leitura: 34 guias prontos para gravar (24/12/2026)\n')
w('**Nada foi gravado no Webflow nem publicado.** São 34 dos 35 guias da primeira parte de `ferramentas/destinos/conta2/segunda-leitura.md`; `tassili-n-ajjer-national-park` ficou com outro assistente. Os 29 guias que entraram no arquivo às 9h40 ficam para a segunda rodada (`seg-leitura2b-*.json`).\n')
w('| Fila (`ferramentas/cms/fila/`) | Guias |\n|---|---|')
for n in range(0,len(ORD),12): w(f'| `seg-leitura2-{n//12+1}.json` ({4*len(ORD[n:n+12])} itens) | '+', '.join(ORD[n:n+12])+' |')
w('\n## Antes de gravar')
w('- A fila troca o campo `corpo` inteiro. A base foi lida do CMS na manhã de 24/12, só para leitura (`base-cms.json.gz`). Se alguém gravou um destes guias depois, a fila apaga a mudança. Últimas gravações vistas na leitura: 22/12 e 23/12.')
w('- Mudam `corpo` e `atualizado-em`; em mount-bromo, também `resumo` e `descricao-seo`; em iztaccihuatl-popocatepetl, mount-elbrus, old-havana, asmara e tai-national-park, também `resumo`.')
w('- A data do JSON-LD (`dateModified`) não mudou, como nos lotes anteriores.')
w('- Refazer: na pasta `ferramentas/destinos/segunda-leitura/`, `python3 monta.py filas` e depois `python3 testa.py`.')
w('- **Vence logo:** Semeru, trilha aberta só até 31/12; Rinjani fecha em 01/01; aviso de combustível em Cuba vai até 01/01. Níveis da Indonésia (MAGMA) e do Popocatépetl (CENAPRED): uma pessoa precisa olhar no dia, porque ninguém conseguiu abrir essas páginas aqui.\n')
w('## Como foi feito')
w(f'- {sum(len(S[s]) for s in ORD)} trocas, {sum(len(q["pares"]) for s in ORD for q in S[s])} trechos, nas 4 línguas. Todos os textos antigos foram achados uma única vez na versão atual, depois de ignorar negrito, link e espaço fixo.')
w('- A conferência independente (`VULCOES-E-AVISOS-2026-12-24.md`) corrigiu ou completou 16 dessas trocas; vale o texto dela, menos nas frases explicadas em asmara e bazaruto.')
w(f'- Ao todo, {sum(map(len,AJ.values()))} ajustes em `ajustes.py`: as correções dessa conferência, os alertas no topo e as frases que contradiziam a correção.')
w('- Cada página foi lida em português depois das trocas. **Não reli:** “Lugares parecidos”, legendas de foto e as rotas históricas de broad-peak e do fim de nanga-parbat.')
w('- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças uma a uma. Só parte dos trechos em inglês, espanhol e francês foi lida por inteiro.')
w(f'- **Espanhol: “tú” na página inteira.** {US} páginas estavam em “usted”; revi uma a uma as frases convertidas. Uma busca final não achou “usted” restante.')
w('- Inglês: as datas novas foram escritas por extenso, porque 09/11/2026 confunde leitor americano.')
w('- Fim de cada página: “Avisos e regras de segurança conferidos em 24 de dezembro de 2026.”')
w('- Teste automático (`testa.py`): 136 itens, 34 guias, 0 erros. Confere 4 línguas, tags fechadas, JSON-LD igual, texto antigo ausente e palavras novas sempre com origem numa troca ou num ajuste.\n')
w('## Não casou de primeira')
w('- Rótulo em negrito ou link dentro da frase: mount-bromo 5 e 7, mount-yasur 3, krakatoa 1, mount-elbrus 1, cho-oyu 1, mount-everest 7, kawah-ijen 3. Resolvido, com negrito e link mantidos.\n- Espaço fixo em francês: krakatoa 1 e annapurna-i 1.\n- old-havana 3 usava uma frase que a troca 2 já tinha mudado: a 3 foi aplicada antes.\n- carstensz-pyramid 5 trazia “(sem mudança)” em pt, en e es. Só o francês mudou.\n- A troca 4 dos guias mount-everest, makalu, dhaulagiri, kangchenjunga, lhotse, annapurna-i e manaslu traz dois cartões (helicóptero e água): entraram os dois.\n')
w('## Decidir ou conferir')
w('- asmara: com a medida de 77 km, passa para o modelo de guerra?\n- mount-elbrus: modelo comum ou de guerra?\n- old-havana e tai-national-park: basta o alerta no topo?\n- As fontes novas estão em `segunda-leitura.md`, mas não entraram como links no fim das páginas, fora a do Rinjani.\n- Cartões para lugares perigosos sem aviso no próprio cartão (Erta Ale, em mount-yasur): não mexi, o assistente dos convites cuida disso.\n- Concordia: broad-peak e gasherbrum-i dizem que o nome veio de Aleister Crowley (1902); k2 diz Martin Conway (1892). Não é segurança; não mexi.\n- Não vi a página montada nos temas claro e escuro nem no celular. As classes usadas já existem nos guias.\n')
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
open(os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','SEGUNDA-LEITURA-APLICAR.md'),'w',encoding='utf8').write('\n'.join(o)); print('linhas',len(o),'bp/g1',ig,len(g),'usted',US)
