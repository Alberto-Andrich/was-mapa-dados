"""Gera dossies/conferencia-seguranca/SEGUNDA-LEITURA-C2-APLICAR-2026-12-24.md"""
import re,os,difflib,subprocess,sys
sys.dont_write_bytecode=True
from leitor import *; import monta; from segs import segs; from ajustes import E as AJ; from rev import REV
C,N,X=monta.tudo(); S=trocas(); t=open(MD,encoding='utf8').read(); o=[]; w=o.append
O='oficial'; I='imprensa'
# guia: (fonte aberta por mim, dúvidas)
EUA='EUA (travel.state.gov) e Reino Unido (gov.uk)'
BR=f'{EUA} sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12'
F={
'caparao-national-park':('Diário do Comércio 03/12/2026 (orientação do parque); Prensa Mercosur 01/11/2026 (100 pessoas por dia no total); Estado de Minas 25/02/2026; hospitais com soro no Ministério da Saúde; '+BR,'Antecedência mínima da reserva: a leitura dizia 20 dias, mas a fonte usa os 20 dias para mudar ou cancelar. Tirei. Gratuidade: sem tabela oficial de 2026.'),
'serra-dos-orgaos-national-park':('Norma de visitação do ICMBio 01/2025 (abrigos fechados para dormir, 70 vagas por acampamento, horários, resgate com os Bombeiros); Correio 20/12/2026 (morte no Dedo de Deus); Ministério da Saúde (soro); '+BR,'A norma não mostra a data em que entrou em vigor.'),
'chapada-diamantina-national-park':('Correio 21/11/2026 (Fumacinha) e 20/12/2026 (incêndio); Agência Pública 06/2025 (Pati); Olhar Digital 22/12/2026 (feixe de luz de abril a setembro); Ministério da Saúde (soro e nota técnica 86/2026 da febre amarela); '+BR,'Trilhas fechadas pelo fogo de 18/12: nada achado.'),
'chapada-dos-veadeiros-national-park':('Correio Braziliense 25/04/2026 (morte de 2019 no Vale da Lua); Catraca Livre 08/05/2026 (trilha noturna); Ministério da Saúde (soro); '+BR,'Nenhuma além das do arquivo.'),
'aparados-da-serra-national-park':('Folha de Pernambuco 14/07/2025 (morte no Fortaleza); gov.uk (El Niño no sul); Ministério da Saúde (soro); '+BR,'Dias, preço e validade do ingresso só em guia de viagem (Viagens e Caminhos, 21/10/2026), não no site oficial.'),
'salvador':('Correio 03/06/2026 e 21/07/2026 (igreja fechada, reabertura prevista em 2029); Correio com os Bombeiros 10/09/2025 (praias); BNews com o boletim 42/2026 do Inema, de 11/12/2026; gov.uk (não reagir, praia à noite); '+BR,'O boletim das praias muda toda semana.'),
'jalapao-state-park':('Sou de Palmas 23/04/2026, que cita a norma 02/2024 do Naturatins (dunas e serra); Gazeta de S. Paulo e outros, no trecho da busca (banho proibido na Cachoeira da Velha); Saúde do Paraná (cobra); '+BR,'A página do Naturatins não foi achada: a proibição do banho está só na imprensa. Condutor obrigatório na Cachoeira da Velha: sem confirmar.'),
'pantanal-matogrossense-national-park':('ICMBio, página de visitação sem data (sem hotel no parque, estrada quase intransitável a partir de dezembro); Correio do Estado (morte de 2008 numa barraca); Midiamax 07/12/2026 (estudo dos dez ataques); '+BR,'“Não acampe na margem” é conselho da WAS: o ICMBio só diz onde se hospedar. O aviso americano fala do parque nacional; Porto Jofre não é citado.'),
'marajo-island':('Diário do Pará 09/06/2023 com os Bombeiros (mais de 120 acidentes); Saúde de Goiás (água quente, sem soro); Ministério da Saúde (malária, dados de 2024); pousada Solar Encanto, 13/08/2026 (barcos); '+BR,'A leitura dizia que a arraia é comum “em Soure e Salvaterra”; a fonte fala do Marajó. Corrigi. Barcos: nenhum quadro oficial de horários.'),
'serra-da-canastra-national-park':('O Tempo 25/11/2026 e Diário do Comércio 03/12/2026, que citam o protocolo do parque (fechados, última entrada às 16h, documento, obra na MG-341); '+BR,'Página do ICMBio não aberta. Voos em Passos sem conferir.'),
'chapada-dos-guimaraes-national-park':('ICMBio, página de visitação (dias fechados, horários, 150 pessoas, 4,6 km, 15 km, sem resgate); O Matogrossense 23/12/2025 (MT-251); '+BR,'Situação da MT-251 hoje. Mirante da Geodésia não aparece na lista do ICMBio.'),
'aleutian-islands':('Observatório de Vulcões do Alasca (laranja; nota de 27/11/2026) e Smithsonian, semana de 17 a 23/12/2026; Alaska News 30/11/2026 (balsa); KMXT 29/05/2026 (navio de 1964); gov.uk; CDC (formulário do ebola); registro federal (ESTA)','Taxa extra de 250 dólares no visto: as fontes divergem, e o texto diz isso. “Não vá à ilha dele” é conselho da WAS.'),
'montagne-pelee':('TravelHealthPro e INSPQ 26/03/2026 (febre amarela); RCI 14/11/2026 (479 tremores, amarelo); IPGP 31/08/2026 (gás e vegetação); EUA 20/08/2026; gov.uk 23/10/2026','Nível em dezembro: nada achado depois de 14/11.'),
'moremi-game-reserve':('Daily News, do governo de Botsuana, 28/05/2026; EUA 17/06/2026; gov.uk 06/11/2026, entrada e telefones; governo da África do Sul (febre amarela)','Pistas depois de 28/05. Isenção de visto para brasileiros só em agência; o texto manda confirmar. Ambulância: gov.uk diz 997, os EUA dizem 992; ficou o 997, igual ao resto do portal.'),
'mount-kosciuszko':('Parques de Nova Gales do Sul (sinalizador, celular fraco, formulário); embaixada da Austrália (visto 600 e 771, página de 2018); Saúde da Austrália 04/2026 (febre amarela); EUA 18/08/2026; gov.uk 21/12/2026','A obra em Dead Horse Gap até 07/01/2027 não apareceu na cópia que abri (outubro). Tirei a data; o texto manda ver os alertas. Skitube no verão: sem confirmar.'),
'new-caledonia':('Instituto Pasteur (febre amarela); DAN (mergulho e voo); Les Nouvelles Calédoniennes 27/04 e 08/10/2026; EUA 21/05/2026; Canadá 15/10/2026; gov.uk 10/12/2025','O fechamento de outubro foi por um tubarão-lixa, que o jornal diz não ser perigoso: escrevi “por precaução”. Fim da proibição em Magenta e visto de brasileiro: sem confirmar.'),
'pico-do-fogo':('OMS e TravelHealthPro (febre amarela, malária, dengue); gov.uk 28/07/2026 (tremores, barcos, telefones); EUA 18/12/2025 (Proteção Civil, hospital)','Nível atual do vulcão: nenhum boletim achado, e o texto diz isso.'),
'san-salvador-island':('Turismo oficial das Bahamas (febre amarela, visto, passaporte); DAN; EUA 28/07/2026; gov.uk 28/05/2026 e segurança (tubarões e barcos)','“Água da torneira pode não ser segura” não apareceu nas páginas que abri: tirei. Câmara hiperbárica no Club Med só em página comercial, e o texto diz isso.'),
'santa-ana-volcano':('OMS, lista de 2021, e gov.uk (febre amarela); El Diario de Hoy 05/08, 20/11 e 26/11/2026 (horários e vento); El Mundo (estado de exceção de 27/11 a 26/12/2026); EUA 25/06/2026; gov.uk 05/11/2026','O TravelHealthPro diz que não há exigência de febre amarela, contra a OMS e o gov.uk. Fiquei com a regra mais prudente. Horário do nascer do sol: as notícias divergem.'),
'santorini-volcano':('Empresa do teleférico (fechado de 01/12/2026 a 15/04/2027); CNN Grécia 27/04/2026 (regras até 31/03/2027); Naftemporiki, no trecho da busca (subida de 6 para 10 euros); gcaptain e jornais gregos (taxa de cruzeiro); gov.uk 18/12/2026; EUA 23/10/2025; VisasNews 21/12/2026 (ETIAS)','“A decisão pode mudar na hora se houver sismo ou temporal” não está na regra que abri: troquei por “um trecho do porto está interditado”. Tabela oficial de preço é um PDF que não abri.'),
'sint-maarten':('TravelHealthPro (febre amarela, 9 meses); governo dos Países Baixos (visto); Caribbean Journal 25/11/2026 e turismo oficial (formulário); EUA 24/08/2026 (sem câmara hiperbárica); gov.uk 10/12/2025','O formulário abre 7 dias antes; a leitura dizia “até 7 dias antes”. Corrigi.'),
'abrolhos-marine-national-park':('Portaria ICMBio 138/2012 (credencial, menos de 12 m, oxigênio a bordo); DAN; Ministério da Saúde (febre amarela); '+BR,'Ingresso depois de novembro de 2026.'),
'emas-national-park':('ICMBio, página de visitação (duas entradas, 8h às 17h, gratuita, condutor); Saúde do Paraná (cobra); '+BR,'A página do ICMBio não tem data e tem “2013” no endereço. Ela pede condutor para “safári”, sem dizer se vale para carro próprio: o texto manda confirmar.'),
'etosha-national-park':('Ministério do Interior da Namíbia (Brasil sem visto, febre amarela, Port Health); The Namibian (16,3%, 3.746 km²); AllAfrica 17/09/2026 (Halali); Reuters 30/09/2025 (34%); EUA 15/05/2026; gov.uk 10/12/2025','Prazo da estada sem visto: a ficha oficial não diz.'),
'jericoacoara-national-park':('O Povo 15/10/2026 (ingresso e taxa); vários jornais de 2026 (R$ 41,50 e R$ 4,15); '+BR,'Leste e oeste trocados: conferido só pela geografia e pelo plano de manejo citado no arquivo, que não reabri. Taxa de 2027.'),
'piton-de-la-fournaise':('fournaise.info, que reproduz os avisos da prefeitura de 24 e 26/10/2026; Agência de Saúde da Reunião 14/02/2026 (gases); Departamento da Reunião (112 e PGHM); Canadá, INSPQ e TravelHealthPro (sem exigência de febre amarela); gov.uk 22/10/2026; EUA 21/10/2026','Situação em dezembro: nada achado, e o texto diz isso.'),
'sakurajima':('Agência Meteorológica do Japão, boletim 112 de 21/12/2026 e nota de 27/07/2022; Prefeitura de Kagoshima 14/10/2026 (balsa); Chancelaria do Japão (visto); EUA 30/11/2026; gov.uk 19/12/2026','Tirei “avisa que as erupções devem continuar”: não está no boletim, que não registrou erupção de 18 a 21/12.'),
'serra-da-capivara-national-park':('Assembleia do Piauí 18/01/2026 (taxa); Saúde do Paraná (cobra); '+BR,'Horário e guia obrigatório só em guia de viagem. Sinais de insolação: não reabri a fonte.'),
'serra-do-cipo-national-park':('Por Dentro de Minas 21/01/2026 (11 atrativos); Estado de Minas 20/03/2026 (nove portarias) e 07/2025 (travessias); Ministério da Saúde (soro); '+BR,'7 km só de ida até a Farofa: sem medida oficial.'),
'stingray-city':('MedlinePlus (água de 40 a 45 °C, 30 a 90 minutos); Radio Cayman 06/03/2024; Cayman Compass 01/06/2026 (câmara); governo das Cayman (visto); TravelHealthPro; EUA 21/05/2026; gov.uk 29/10/2025','“Não puxe o ferrão” é regra comum de primeiros socorros, sem frase na página aberta.'),
'tijuca-national-park':('Protocolo de visitação do parque 23/02/2026 (horários); Diário do Rio 17/12/2026 (266 resgates); '+BR,'A leitura dizia “vento forte ou temporal”; o protocolo fala em clima extremo. Corrigi.'),
'timanfaya-national-park':('CACT, site e bilheteria (30 e 15 euros, 9h às 15h45, sem troca); governo das Canárias (calima); EUA 01/08/2026 (ondas, Ceuta); gov.uk 18/12/2026; VisasNews 21/12/2026','Nenhuma além das do arquivo.'),
'torres-strait':('Governo de Queensland (águas-vivas); conselho das ilhas, TSIRC; Peddells (barco); embaixada da Austrália; Saúde da Austrália 04/2026; EUA 18/08/2026; gov.uk 21/12/2026','Nenhuma além das do arquivo.'),
'valdes-peninsula':('Chancelaria argentina (seguro); DAN; WCS 2026 (gripe aviária); Cholila Online 11/2026 (hantavírus); EUA 10/07/2026; gov.uk 07/05/2026','Telefone 106 no mar: a página da Armada não abriu; vem dos dados de emergência do portal.'),
'vinson-massif':('CDC (altitude); EUA 23/09/2025; gov.uk 10/04/2025; Adventure Consultants 2026-27 (ALE e visto chileno)','Altitude dos acampamentos: a página diz 2.780 e 3.770 m; a agência, cerca de 2.700 e 3.850 m. Não mexi.'),
'yellowstone-national-park':('Serviço de Parques (inverno e taxas); Departamento do Interior (passe em 2027); Cowboy State Daily 31/12/2023 (escadaria fechada); gov.uk; CDC','“Dias grátis só para residentes”: o site do parque lista os dias sem essa limitação, e um site de turismo diz o contrário. O texto manda confirmar. Carro alugado: não citado na fonte oficial, tirei.'),
}
assert set(F)==set(ORD)
w('# Segunda leitura, terceira rodada, segunda metade: 36 guias prontos para gravar (24/12/2026)\n')
w('**Nada foi gravado no Webflow nem publicado.** São os 36 guias que faltavam dos 72 de `ferramentas/destinos/conta2/segunda-leitura.md`.\n')
w('| Fila (`ferramentas/cms/fila/`) | Guias |\n|---|---|')
for n in range(0,len(ORD),12): w(f'| `seg-leitura2c-{n//12+4}.json` ({4*len(ORD[n:n+12])} itens) | '+', '.join(ORD[n:n+12])+' |')
w('\n## Antes de gravar')
w('- **A base está em dia.** Li os 144 itens no CMS em 24/12, por volta de 11h30, só leitura: todos iguais à cópia das 10h57. As filas dos convites que mexiam em 10 destes guias já estavam gravadas e estão na base.')
w('- A fila troca o campo `corpo` inteiro. Se alguém gravar um destes guias antes, ler de novo e rodar `monta.py`.')
w('- Mudam só `corpo` e, onde ainda não era de hoje, `atualizado-em`. O JSON-LD não muda.')
w('- Refazer: em `ferramentas/destinos/segunda-leitura-c2/`, `python3 monta.py filas` e depois `python3 testa.py`.\n')
w('## Como foi feito')
w(f'- {sum(len(S[s]) for s in ORD)} trocas nas 4 línguas, {len(REV)} delas corrigidas por mim antes de entrar (`rev.py`), e {sum(map(len,AJ.values()))} ajustes para tirar contradição da mesma página (`ajustes.py`).')
w('- Abri as fontes listadas em cada guia. A ferramenta muitas vezes entrega cópia guardada, de dias ou semanas atrás; a data de leitura não garante que a página não mudou hoje.')
w('- Vistas só no trecho da busca, sem abrir a página: nota técnica 86/2026 da febre amarela, CDC sobre o ebola, registro federal da taxa ESTA, visto eletrônico do Brasil, Naftemporiki, gcaptain, Cowboy State Daily, Gazeta de S. Paulo, morte no Dedo de Deus, irmãos do Caparaó e taxa extra do visto americano.')
w('- Vários fatos do Brasil só têm fonte na imprensa ou em guia de viagem. Está dito em cada guia.')
w('- Um programa comparou números e negações das 4 línguas; olhei as diferenças. Não reli por inteiro inglês, espanhol e francês. Em português, reli atividades, roteiros e segurança, mas não a História.')
w('- Espanhol: 24 páginas passaram de “usted” para “tú”. Reli os trechos convertidos.')
w('- Teste automático: 144 itens, 36 guias, 0 erros. Ele não julga se o fato está certo.\n')
w('## Vence logo: reler')
w('''- **santa-ana-volcano:** a prorrogação do estado de exceção acaba em 26/12/2026.
- **salvador:** boletim das praias, que sai toda semana.
- **sakurajima, piton-de-la-fournaise, montagne-pelee, aleutian-islands:** nível do vulcão.
- **yellowstone:** a regra do passe muda em 1º de janeiro.
- **santorini-volcano:** o teleférico deve reabrir depois de 15/04/2027, e as regras valem até 31/03/2027.
- **serra-da-canastra, chapada-diamantina:** trilhas fechadas e fogo.
''')
w('## Achado que vale para outros guias')
w('- **Febre amarela no Brasil:** desde 2019 o país inteiro é área com recomendação de vacina (nota técnica 86/2026 do Ministério da Saúde). A leitura dizia “em partes da Bahia” em dois guias; corrigi. Procurar a frase nos guias que não são desta metade.\n')
w('## Prazos ambíguos (“até X horas antes”)')
import prazos
P=[l for l in subprocess.run([sys.executable,'-B','prazos.py'],capture_output=True,text=True,cwd=AQUI).stdout.split('\n') if l]
nv=P[0].split()[0]
w(f'Só a lista, sem mudança. Varri {nv} guias nas cópias locais: o corpo geral de 22/12 mais as filas e bases de depois. **Não é leitura do CMS de hoje.** Guia fora dessas cópias não foi visto, e outras formas de dizer o prazo podem ter escapado. As mesmas frases existem quase sempre em inglês, espanhol e francês.\n')
L=[l.split(' | ',1) for l in P[1:]]; pt=[(a.split()[0],b) for a,b in L if a.endswith(' pt')]; sl={a for a,_ in pt}
w('**Formulário, venda, vaga ou documento: não se entende se é prazo final ou abertura**\n')
CAN=('troca de horário','só pode ser trocado','cancelar','Devolvem')
for a,b in pt:
    if not any(c in b for c in CAN): w(f'- `{a}`: “{b}”')
w('\n**Troca ou cancelamento: entende-se melhor, mas “pelo menos X antes” seria mais claro**\n')
for a,b in pt:
    if any(c in b for c in CAN): w(f'- `{a}`: “{b}”')
so=sorted({a.split()[0] for a,_ in L}-sl)
if so: w('\nSó em outra língua: '+', '.join(so))
w('\n## Por guia\n')
def dif(a,b):
    A,B=[re.findall(r'.+?(?:[.!?](?=\s|$)\s*|$)',z) or [z] for z in (a,b)]; r=[]
    for op,i,j,m,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': r.append((''.join(A[i:j]).strip(),''.join(B[m:n]).strip()))
    return r
BASE,_=monta.aplica(C,S)
for s in ORD:
    b=re.search(r'^## '+re.escape(s)+r' \((.*?)\)\n(.*?)(?=^## |\Z)',t,re.M|re.S); w(f'### {s} ({b[1]})')
    w('- **O que mudou:**')
    for x in S[s]: w(f"  - {x['titulo'].split(' (bloco comum')[0]}{' (GRAVE)' if x['grave']=='GRAVE' else ''}{'; texto corrigido por mim' if s+'|'+str(x['n']) in REV else ''}")
    if s in AJ:
        x0=[x[2] for x in segs(BASE[s+'|pt']['corpo'])]; x1=[x[2] for x in segs(N[s+'|pt']['corpo'])]; assert len(x0)==len(x1),s
        for p,q in zip(x0,x1):
            if p!=q and 'escreva para a WAS' not in q:
                for a_,n_ in dif(p,q): w('  - Ajuste: '+(f'“{a_}” virou ' if a_ else 'acrescentado ')+f'“{n_}”')
    w('- **Fonte aberta em 24/12/2026:** '+F[s][0]+'.')
    w('- **Dúvidas:** '+F[s][1])
    m=re.search(r'^\*\*Não confirmado:\*\* (.*)$',b[2],re.M)
    if m: w('- **Sem confirmar, segundo a segunda leitura:** '+m[1])
    w('')
p=os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','SEGUNDA-LEITURA-C2-APLICAR-2026-12-24.md')
open(p,'w',encoding='utf8').write('\n'.join(o)); print('linhas',len(o))
