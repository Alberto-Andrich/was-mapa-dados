"""Gera dossies/conferencia-seguranca/SEGUNDA-LEITURA-B-APLICAR.md a partir das filas."""
import re,os,difflib
from leitor import *; import monta; from segs import segs; from ajustes import E as AJ
C,N,X=monta.tudo(); S=trocas(); t=open(MD,encoding='utf8').read()
US=sum('escriba a la WAS' in C[s+'|es']['fieldData']['corpo'] for s in ORD)
DEC={
'raja-ampat':'Wayag segue fechada: a tabela de distâncias, o resumo e a descrição de busca ainda a ofereciam. Entrou o certificado de febre amarela, que faltava.',
'mariposa-monarca':'Alerta no começo da página e no resumo. O cartão de Sierra Chincua não trazia o aviso de Michoacán. Cerro Pelón fica na divisa: mandar subir só pelo lado do Estado do México é conselho nosso.',
'barranca-del-cobre':'Alerta no começo e no resumo. O aviso britânico não cita a estrada de Creel ao Divisadero entre as exceções: a página agora sugere o trem ali.',
'komodo-national-park':'O texto falava do fechamento de 21 a 24/12. O aviso da autoridade do porto que achamos cobre 21 a 23; o dia 24 só aparece numa notícia. Virou frase que não envelhece, com os meses de 2026 em que o porto fechou. “Mar calmo” virou “em geral mais calmo”, porque houve fechamento em julho, agosto e setembro.',
'galapagos-national-park':'A proibição de nadar na Playa Brava vem de agências locais, não do parque: o texto agora diz isso.',
'sri-lanka':'A página ainda mandava deixar os trechos longos para o trem. O jipe obrigatório não vale para Horton Plains, que se visita a pé.',
'manu-national-park':'Tres Cruces aparece com 3.800 m e, na dica, “perto de 4.000”. Não achamos altitude oficial: ficou assim.',
'tsingy-de-bemaraha-national-park':'Faltava a RN34 entre Miandrivazo e Malaimbandy, a estrada principal para Morondava, que os EUA põem no nível 3. Entrou alerta no começo. Na barra dos meses, abril passou a “evitar”, maio e novembro a “possível”.',
'lake-malawi-national-park':'A abertura e o cartão do caiaque convidavam a entrar na água sem falar da esquistossomose.',
'masai-mara-national-reserve':'O seguro exigido desde outubro de 2026 tem de ser o do governo do Quênia; o texto da troca não dizia que apólice de fora não serve.',
'cherrapunji':'O guia obrigatório só aparecia em Custos; entrou no cartão da ponte de raízes.',
'ichkeul-national-park':'A página abria com visita simples de um dia; agora avisa ali mesmo da autorização com 7 dias.',
'loango-national-park':'O cartão das baleias ganhou o aviso francês de pirataria. Entrou a suspensão de vistos para americanos, que abri no Departamento de Estado.',
'laguna-san-ignacio':'O cartão das aves oferecia caiaque, proibido na área das baleias. Quem vem de carro do norte cruza a Baixa Califórnia, nível 3 dos EUA.',
'hang-son-doong':'A expedição clássica e o roteiro de teste de 2 dias ficaram separados em todos os trechos.',
'port-royal':'Os cartões do forte, do pico e das cabanas de Holywell não avisavam da dúvida. Entrou o certificado de febre amarela, que faltava.',
'mlilwane-wildlife-sanctuary':'“Sem grandes predadores” contradizia a dica sobre leopardos.',
}
def dif(a,b):
    A,B=[re.findall(r'.+?(?:[.!?](?=\s|$)\s*|$)',z) or [z] for z in (a,b)]; o=[]
    for op,i,j,m,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': o.append((''.join(A[i:j]).strip(),''.join(B[m:n]).strip()))
    return o
BASE,_=monta.aplica(C,S); o=[]; w=o.append
w('# Segunda leitura, segunda rodada: 29 guias prontos para gravar (24/12/2026)\n')
w('**Nada foi gravado no Webflow nem publicado.** São os 29 guias que entraram depois em `ferramentas/destinos/conta2/segunda-leitura.md`.\n')
w('| Fila (`ferramentas/cms/fila/`) | Guias |\n|---|---|')
for n in range(0,len(ORD),12): w(f'| `seg-leitura2b-{n//12+1}.json` ({4*len(ORD[n:n+12])} itens) | '+', '.join(ORD[n:n+12])+' |')
w('\n## Antes de gravar')
w('- A fila troca o campo `corpo` inteiro. A base foi lida do CMS em 24/12, só para leitura (`base-cms-b.json.gz`). Nenhuma outra fila da pasta mexe nestes 29 guias (conferido em 24/12). Se alguém gravou um destes guias depois, a fila apaga a mudança. Últimas gravações vistas: 22/12.')
res=[s for s in ORD if N[s+'|pt']['resumo']!=C[s+'|pt']['fieldData']['resumo']]; dsc=[s for s in ORD if N[s+'|pt']['descricao-seo']!=C[s+'|pt']['fieldData']['descricao-seo']]
w(f'- Mudam `corpo` e `atualizado-em`; em {", ".join(res)}, também `resumo`; em {", ".join(dsc)}, também `descricao-seo`. O JSON-LD não muda.')
w('- Refazer: em `ferramentas/destinos/segunda-leitura-b/`, `python3 monta.py filas` e depois `python3 testa.py`.\n')
w('## Vence logo: reler')
w('- **sri-lanka:** o governo prevê a linha de trem normal até 15/01/2027. Cota de combustível conferida em 23/12.\n- **masai-mara:** fim do surto de ebola esperado para 23/12, sem confirmação achada.\n- **komodo:** fechamento do porto depois de 23/12.\n- **lake-malawi:** racionamento de combustível sem data para acabar.\n- **galapagos:** estado de exceção em sete províncias da costa, 60 dias desde 15/12.\n- **manu:** estado de emergência em Madre de Dios, prorrogado em junho por 60 dias; não achamos a situação atual.\n- **hang-son-doong:** vagas e roteiro de teste de 2027.\n')
w('## Como foi feito')
w(f'- {sum(len(S[s]) for s in ORD)} trocas nas 4 línguas e {sum(map(len,AJ.values()))} ajustes meus (`ajustes.py`), quase todos para tirar contradições da mesma página.')
w('- Li cada página em português depois das trocas. **Não reli:** a seção História, “Lugares parecidos”, legendas e rotas históricas.')
w('- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte desses trechos foi lida por inteiro.')
w(f'- **Espanhol em “tú”:** {US} páginas estavam em “usted”. Revi uma a uma as frases convertidas; a busca final não achou “usted” restante. Em bali e sri-lanka, só os botões estavam em “usted”.')
w('- Teste automático (`testa.py`): 116 itens, 29 guias, 0 erros. Confere 4 línguas, tags fechadas, JSON-LD igual, texto antigo ausente e palavras novas com origem numa troca ou num ajuste. Não julga se o fato está certo.\n')
w('## Fontes oficiais que eu reabri em 24/12/2026')
w('A ferramenta de leitura muitas vezes entrega cópia guardada, de até alguns dias antes.\n')
w("""- **México:** avisos dos EUA (29/05/2026) e do Reino Unido (24/11/2026). Confirmados.
- **Equador:** EUA (18/08/2026) e Reino Unido, com seguro de saúde e reserva para Galápagos. Confirmados.
- **Indonésia:** Reino Unido (7/12/2026), com Papua, febre amarela e declaração All Indonesia; TravelHealthPro (certificado a partir de 9 meses). Wayag: operadoras, Greenpeace e imprensa; o aviso do governo aparece na busca, mas a página não abriu. Komodo: aviso do porto visto pela imprensa.
- **Sri Lanka:** Reino Unido (23/12/2026) e EUA (14/10/2025). Trens e deslizamentos: imprensa que cita o governo.
- **Peru:** EUA (04/09/2026). **Altitude:** CDC.
- **Madagascar:** EUA (05/12/2025) e Reino Unido. Faltava a RN34 na troca. Ataque de Bekopaka: imprensa local.
- **Malaui, Quênia, Índia, Tunísia, Malásia, Lesoto, São Tomé, Serra Leoa, República Dominicana, Senegal e Gâmbia:** entrada, saúde ou segurança, na página do Reino Unido, dos EUA ou do próprio país.
- **Gabão:** Reino Unido e EUA (nível 2, vistos suspensos para americanos).
- **Jamaica:** Reino Unido (entrada) e Ministério da Saúde jamaicano (Brasil na lista), este só no trecho mostrado pela busca.
- **Mergulho e voo:** DAN (12, 18 horas ou mais).
""")
w('**Não reabri, vale a leitura da outra equipe:** avisos de segurança de Vietnã, Trinidad, Jamaica e Essuatíni; aviso dos EUA para Serra Leoa, Senegal, Gâmbia, Malásia e República Dominicana; aviso francês de pirataria no Gabão; Oxalis; furacão Melissa; norma mexicana das baleias; acidentes em Nusa Penida; regras do parque da Masai Mara; preços.\n')
w('## Não casou de primeira')
w('- Rótulos em negrito, cartões novos e a barra de meses pediram regra própria no programa.\n- galapagos 2: em inglês, a frase antiga aparecia duas vezes; troquei só a do quadro, e o parágrafo ganhou uma frase com os documentos que faltavam.\n- kaziranga 1: a troca não trazia título; usei “Avisos oficiais”.\n- hang-son-doong 3: o negrito dos meses foi mantido.\n- bali e sri-lanka: a linha de conferência tem outro texto; a data nova entrou no fim dela.\n')
w('## Decidir ou conferir')
w("""- **Febre amarela na Indonésia:** estes três guias não falavam do certificado, exigido de quem chega do Brasil. Conferir os guias da Indonésia da primeira rodada (mount-bromo, mount-rinjani, krakatoa, kawah-ijen, carstensz-pyramid) e o resto do site.
- **mariposa-monarca e barranca-del-cobre:** basta o alerta no topo, ou devem sair das listas de sugestão?
- **“Até 72 horas antes”** (cartão da Índia, formulário de Serra Leoa) podia ser lido como prazo final. Aqui virou “nas 72 horas antes”. Conferir a mesma frase em outros guias.
- As fontes novas estão em `segunda-leitura.md`, mas não entraram como links no fim das páginas.
- A data do JSON-LD continua a antiga, como nos lotes anteriores.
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
open(os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','SEGUNDA-LEITURA-B-APLICAR.md'),'w',encoding='utf8').write('\n'.join(o)); print('linhas',len(o),'usted',US)
