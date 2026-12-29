#!/usr/bin/env python3
"""Escreve ../FONTES.md a partir de ../TEXTO-PT.md e ../fontes.json. A tabela dos fatos centrais fica aqui, à mão. Rodar: python3 -B fontes_md.py"""
import json,os,re
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=json.load(open(F+'/fontes.json',encoding='utf8')); D={f['id']:f for f in L}
C=[('Pipas chinesas nos séculos 5 e 4 a.C.','pipa pipag grcvoo',''),
('Balão de 1783 com animais e com gente','mont grcvoo','O palácio de Versalhes tem página própria sobre o voo, sem a duração.'),
('Lilienthal: mais de 2 mil voos','lili grcvoo','A Nasa diz mais de 2.500; o texto usa o menor.'),
('Wright, 17/12/1903','grcvoo nps','260 m = 852 pés do National Park Service.'),
('Santos Dumont, 1906: 220 m','fai desenhos','Antes tinha zero fonte. A FAI registra 220 m em 12/11/1906.'),
('Demoiselle: 56 kg','demoiselle','Revista de 14/12/1907: 56 kg o aparelho, 110 kg com o piloto.'),
('Goddard, 16/03/1926','goddard grcfog',''),
('V-2 passa de 100 km','v2alto','A altura varia entre 174,6 e 176 km conforme a fonte.'),
('V-2: prisioneiros e mortos','dora ushmm v2','Neufeld: ao menos 10 mil mortos no programa contra pouco mais de 5 mil atingidos. Um documentário da BBC fala em 12 mil e 9 mil.'),
('Sputnik 1 e Laika','sputnik korolev laika laika2','Uma página antiga da Nasa (grcfog) ainda diz que Laika viveu sete dias.'),
('Apollo: 382 kg em seis missões','lunar','Uma só, primária.'),
('Estação: 2030 ou 2032','issfatos gao isslei','Congresso aprovou em 18/12/2026. Não achamos confirmação oficial da assinatura do presidente até 29/12; um site diz que assinou.'),
('Chang’e 4 e Chang’e 6','ce4 ce6','Mesmo editor.'),('Chandrayaan-3 no polo sul','ch3 ch3isro',''),
('Artemis II, 406.771 km','nenhuma própria','Ligação para a página da WAS. A Nasa publica 252.756 milhas, que dão 406.771 km.'),
('Artemis III em 2027 em órbita; pouso em 2028','art3 art4','A chefia da Nasa falou em verão (do norte) de 2027.'),
('Chang’e 7 adiada para 2027','ce7 ce7b',''),
('Gaganyaan adiada','gagan isro26','A resposta oficial ao Parlamento, de 23/12/2026, diz primeiro trimestre de 2027. Alguns jornais escreveram "abril ou depois".'),
('Alcântara: 312 famílias, 171 comunidades','corte','Documento oficial da Corte.'),
('Alcântara: quase 59% do território regularizado','tjma','Tribunal de Justiça do Maranhão, 10/11/2026: 45,9 mil hectares, 58,8%. As 37 matrículas citadas antes foram entregues já em 11/2024.'),
('Acidente de 2003, 21 mortos','vls vlsf',''),('Hanbit-Nano, 12/2025','hanbit micro','As fontes variam entre 30 segundos e um minuto.'),('Sebit, 29/11/2026','sebit sebitgov',''),
('SCD-1 e CBERS','scd cbers fapesp',''),('Marcos Pontes, 2006','pontes','Data em Brasília: 29/03/2006 à noite; em hora universal, 30/03.'),
('Primeiro foguete lançado da Índia','thumba bispo','O foguete era americano.'),('Uhuru','uhuru','Nasa.'),
('Falcon 9: mais de 660 pousos, 37 voos','f9 f9lista','Só Wikipédia, e as duas páginas contam de jeitos diferentes (669 e 688).'),
('New Glenn, 11/2025, e rede da China, 07/2026','newglenn redemar','Cada um com a sua fonte direta.'),
('Starship: órbita em 28/09; retorno duplo em 21 e 22/12','orbita1 spo16 duplo duplo2','A nave já tinha sido agarrada sozinha no voo 15, em 11/2026.'),
('Starlink: 11.167 funcionando','mcd mcda','A fração (65%) usa números de 18/11/2026. As duas páginas são de McDowell.'),
('Altura dos Starlink e 355 mil desvios','desvios','A Space.com cita o relatório da SpaceX à FCC (06/2025 a 05/2026).'),
('Densidade por latitude','mcd','Conta nossa: montagem/contas.py.'),
('Lixo espacial: 47.620 objetos','esa','Fonte primária.'),('Batida de 2009','iridium iridium2','A Nasa dá 11,6 km/s; outras fontes, 11,7. O texto diz "quase 12".'),
('Satélites nas fotos dos telescópios','nature spherex','39,6% e 96%.'),
('Voyager 1: um dia-luz, falha e volta','v1luz earthsky v1volta','A Nasa anunciou a volta dos dados em 22/12/2026.'),
('Juice e Europa Clipper passam pela Terra em 2026','juice clipper clipfly',''),('BepiColombo em órbita desde 21/11/2026','bepi bepi2',''),
('Huygens, 14/01/2005','huygens cassini',''),('Europa: oceano e gelo','europa junogelo',''),('Encélado: jatos, fósforo, orgânicos','encelado fosforo organ',''),
('Titã sem oceano global?','titalama titanat titagelo','O desenho antigo punha 60 km de gelo; a fonte fala em mais de 150.'),
('6.488 exoplanetas','exo exoc','Mesmo arquivo da Nasa.'),
('Motor iônico, 20 a 41 km/s','nextc isp','41 é o máximo do NEXT-C (4.220 s). O texto antigo dizia "até 30".'),
('Motor nuclear: NERVA, Draco, SR-1','nerva isp draco sr1 sr1ans','8,2 km/s vêm de 841 s.'),
('Detonação rotativa','rde rdre',''),('Orion, 1959','orion orionmus','O relatório da época fala em uns 185 pés (56 m); a Wikipédia, em cerca de 100 m.'),
('Kepler, 1610','vela','A Planetary Society escreve 1608. Um especialista deve ver.'),('Ikaros, 2010','ikaros','JAXA.'),
('Alcubierre','alcub fuchs dobra','O resumo aberto é o da cópia do arXiv (2000); o artigo saiu em 1994.')]
def fontes(s): return '; '.join(D[i]['n'] for i in s.split()) if s.split()[0] in D else s
o=['# Fontes, afirmação por afirmação (29/12/2026, depois da segunda leitura)','`fontes.json` tem a lista completa. Gerado por `montagem/fontes_md.py`. "Trecho da busca": só se leu o que a busca mostrou. As páginas "abertas" foram lidas em resumo automático pelo primeiro assistente, não no original inteiro.','',
'## 1. Fatos centrais e quantas fontes têm','| Fato | Fontes | Quantas | Ressalva |','|---|---|---|---|']
for a,s,r in C: o.append(f"| {a} | {fontes(s)} | {len(s.split()) if s.split()[0] in D else 0} | {r} |")
o+=['','## 2. Todas as afirmações com ligação, na ordem do texto','']
def limpa(t): return re.sub(r'\*\*|\{[FTI]\} ?','',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',t)).strip('- ')
for b in re.split(r'\n\n+',open(F+'/TEXTO-PT.md',encoding='utf8').read()):
    if b.startswith('## '): o+=['','### '+b[3:].split('\n')[0],'| Afirmação | Fonte | Leitura |','|---|---|---|']; continue
    for p in b.split('\n'):
        for fr in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ú"\[*])',p):
            for i in re.findall(r'\(#([a-z0-9]+)\)',fr): f=D[i]; o.append(f"| {limpa(fr)} | [{f['n']}]({f['u']}) | {f['lida']} |")
o+=['','## 3. Contas nossas','Todas em `montagem/contas.py`: Starlink por latitude, tempo da luz, 75 mil anos até a estrela mais próxima, Terra do tamanho de uma ervilha, velocidade do jato a partir do impulso específico e equação do foguete. A parte da Terra que cada satélite vê está em `visto()`, em `info.py`.','',
'## 4. Sem fonte própria aberta','Distâncias mínimas de Marte, Júpiter e Saturno e distância de Proxima (4,24 anos-luz); LVM3 levou a Chandrayaan-3; SLS levou a Artemis II. Os blocos "Quem esteve lá" e "Lugares desta história" usam o que já está nas páginas do portal, lido em `v1/busca/indice.json`.','']
open(F+'/FONTES.md','w',encoding='utf8').write('\n'.join(o))
print(len(L),'fontes, Wikipédia',sum('wikipedia' in f['u'] for f in L),', só no trecho da busca',sum(f['lida']!='aberta' for f in L))
