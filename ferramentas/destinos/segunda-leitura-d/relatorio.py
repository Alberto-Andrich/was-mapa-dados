"""Gera dossies/conferencia-seguranca/SEGUNDA-LEITURA-D-APLICAR.md a partir das trocas e dos ajustes."""
import re,os,difflib
from leitor import *; import monta,corrige; from segs import segs; from ajustes import E as AJ
C,N,X=monta.tudo(); S=trocas(); t=open(MD,encoding='utf8').read(); BASE,_=monta.aplica(C,S)
def dif(a,b):
    A,B=[re.findall(r'.+?(?:[.!?](?=\s|$)\s*|$)',z) or [z] for z in (a,b)]; o=[]
    for op,i,j,m,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': o.append((''.join(A[i:j]).strip(),''.join(B[m:n]).strip()))
    return o
def mudou(c): return ', '.join(s for s in ORD if N[s+'|pt'].get(c)!=C[s+'|pt']['fieldData'].get(c))
o=[]; w=o.append
w('# Segunda leitura, quarta rodada: 58 guias prontos para gravar (24/12/2026)\n')
w('**Nada foi gravado no Webflow nem publicado.** As filas 1 a 4 têm os 38 guias com troca GRAVE. As filas 5 e 6 têm os 20 que só têm trocas leves.\n')
w('| Fila (`ferramentas/cms/fila/`) | Guias |\n|---|---|')
for n,L in enumerate(LOTES): w(f'| `seg-leitura2d-{n+1}.json` ({4*len(L)} itens, {len(L)} guias) | '+', '.join(L)+' |')
w(f'''
## Antes de gravar
- A base foi lida do CMS por volta das 11h30 de 24/12 (`base-cms-d.json.gz`) e já traz as filas `seg-convites-*`. **Se alguém gravou um destes guias depois disso, a fila apaga a mudança:** ler a base de novo e rodar `monta.py`.
- Mudam `corpo` e `atualizado-em`; também `resumo` em {mudou('resumo') or 'nenhum'}; e `descricao-seo` em {mudou('descricao-seo')}. O JSON-LD não muda.
- Refazer: em `ferramentas/destinos/segunda-leitura-d/`, `python3 -B monta.py filas`, `python3 -B testa.py` e `python3 -B relatorio.py`.

## Vence logo: reler
- **le-morne-brabant:** estado da trilha. **banff, torres-del-paine, death-valley, milford-track:** avalanche, trilhas e estradas.
- **mammoth-cave:** a balsa parada em 9/12. **zhangjiajie:** o teleférico longo da Tianmen parado desde 13/10.
- **waitomo-caves, cavernas em geral:** horários de Natal e Ano-Novo.
- **caves-of-drach, blue-grotto-capri, eisriesenwelt, frasassi, postojna, skocjan:** a data do ETIAS (hoje, segundo trimestre de 2027).
- Avisos dos EUA e do Reino Unido: todos levam a data no texto.

## Como foi feito
- {sum(len(S[s]) for s in ORD)} trocas da segunda leitura, nas 4 línguas, e {sum(map(len,AJ.values()))} ajustes meus para tirar contradições da mesma página (`ajustes.py`).
- Reli cada página em português depois das trocas. **Não reli** a natureza e a história da maioria, nem “Lugares parecidos”, legendas e créditos.
- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte foi lida por inteiro.
- Espanhol: tirei também o “usted” que restava em páginas já escritas em “tú” (lista `RESTO` em `es_tu.py`).
- `testa.py`: 232 itens, 58 guias, 0 erros. O teste não julga se o fato está certo.

## Mudei o texto que a outra conta sugeriu
''')
for g,T,por in corrige.COR: w(f"- **{', '.join(g)}:** “{next(v for v in (T['pt'],T['en']) if v)[1]}” Motivo: {por}.")
w('''
## Fontes reabertas por mim em 24/12/2026
A ferramenta de leitura muitas vezes entrega cópia guardada, de alguns dias antes. A data que vai no texto é a da página.

- **Páginas oficiais ou de saúde:** avisos dos EUA (travel.state.gov) e do Reino Unido (gov.uk) de todos os países citados; Nova Zelândia (DOC, imigração, MBIE); Turquia (aviação civil); Polinésia (service-public.pf e boletim de saúde); DAN (mergulho e voo); Austrália (embaixada, parque, meteorologia); Canadá (Parks Canada, imigração, alfândega); parque de Plitvice; NPS (Death Valley, Carlsbad, Cumberland Gap, Denali, Mammoth); boletim 2026-27 de Torres del Paine; CDC (frio, calor, altitude); governador de Svalbard; turismo de Aruba; christoffelpark.org; serviço florestal em El Yunque; TravelHealthPro (febre amarela); Barbados e Antígua (listas de visto); Santa Helena; Seicheles; waitomo.com; Alasca (geologia, meteorologia, Juneau); Tratado da Antártida e IAATO; OMS; museus de Capri; prefeitura de Rocha; Australis; Eisriesenwelt; Frasassi; parques da Argentina; resgate da Groenlândia; UKAHT; naturkartan (ponte de Skárjá).
- **Só imprensa, site local ou guia (fato mais fraco):** trilha do Le Morne; queda da chaminé em Göreme; tubarões nas Marquesas; Johnston Canyon; protocolo do passo John Gardner; limite das 9h no Christoffel (2023); Dos Playa e quadriciclos em Aruba; formulário de Sint Maarten; Slaughter Canyon; grade de inverno do Historic Tour; preço do ESTA e data do ETIAS; teleférico da Tianmen; mortes no Vinciguerra; Cala Varques; a taxa de 250 dólares dos EUA.

## Dúvidas
1. **le-morne-brabant:** não achei página oficial com o estado da trilha hoje. A data do fechamento diverge entre os sites.
2. **Visto de brasileiro** em Santa Lúcia, Costa Rica, Panamá e Suriname: só achei em listas de viagem, e o texto diz isso. Na Polinésia, a base é uma resposta do governo francês de 2014.
3. **christoffelpark:** não sei se o limite das 9h, de 2023, ainda vale.
4. **kaieteur:** ambulância 913 (Reino Unido) ou 912 (EUA). O texto dá os dois.
5. **panama-canal:** as fontes divergem sobre febre amarela, e não confirmei se há trem de passageiros.
6. **waitomo-caves:** a ponte de Mangapohue fechou em outubro de 2022 e não achei reabertura (a página da trilha no DOC não abriu). A Ruakuri aparece com 1h30 no site e 2 horas no guia. O fechamento da Aranui em 25/12 vem da outra conta; por isso o texto só manda confirmar.
7. **cappadocia:** o limite de 10 nós de vento só aparece em site comercial. Não confirmei se o museu de Göreme está aberto.
8. **defensores-del-chaco:** posto de gasolina e distância de terra; a reportagem da Última Hora é de 2023, e o guia a cita como de julho de 2026. Corrigir a data na lista de fontes.
9. **central-suriname:** taxa de 50 ou 54 dólares.
10. **torres-del-paine:** “W fechado em junho e julho” não está no boletim oficial, que só fala em guia obrigatório.
11. **harrisons-cave:** horário e preço não confirmados. **blue-grotto-capri:** barquinho a 12 ou 13 euros.
12. **port-lockroy:** o guia cita 604 ovos e 876 filhotes, mais filhotes que ovos. É o que o UKAHT publica; não mexi.
13. **sarek:** não sei se o boletim de avalanche cobre o parque, e o texto diz isso.
14. **Câmaras hiperbáricas do Caribe e das Marquesas:** nenhuma confirmada.
15. **cape-horn:** a fonte do cruzeiro de 7 noites não aparece mais na tabela da empresa.
16. As fontes novas não entraram como links no fim das páginas.

## Por guia
''')
for s in ORD:
    b=re.search(r'^## '+re.escape(s)+r' \((.*?)\)\n(.*?)(?=^## |\Z)',t,re.M|re.S); w(f'### {s} ({b[1]})')
    x_=[x[2] for x in segs(C[s+'|pt']['fieldData']['corpo'])]
    for x in S[s]: w(f"- Troca {x['n']} ({x['grave']}): {x['titulo'].split(' (texto comum')[0]}")
    x0=[x[2] for x in segs(BASE[s+'|pt']['corpo'])]; x1=[x[2] for x in segs(N[s+'|pt']['corpo'])]; assert len(x0)==len(x1),s
    if s in AJ:
        w('- **Ajustado depois das trocas (pt):**')
        for p,q in zip(x0,x1):
            if p!=q and 'Avisos e regras de segurança conferidos em 24' not in q:
                for a_,n_ in dif(p,q): w('  - '+(f'Antes: {a_} → ' if a_ else 'Acrescentado: ')+n_)
        for c in('resumo','descricao-seo'):
            if N[s+'|pt'].get(c)!=C[s+'|pt']['fieldData'].get(c): w(f'  - {c}: {N[s+"|pt"][c]}')
    f=re.search(r'^\*\*Fontes?[^\n]*:\*\* (.*)$',b[2],re.M)
    m=re.search(r'^\*\*Não confirmado:\*\* (.*)$',b[2],re.M)
    if m: w('- **Sem confirmar, segundo a outra conta:** '+m[1])
    F=sorted(set(re.findall(r'^- Fontes?: (.*)$',b[2],re.M)))
    if F: w('- **Fontes das trocas (com data):** '+' / '.join(F))
    w('')
open(os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','SEGUNDA-LEITURA-D-APLICAR.md'),'w',encoding='utf8').write('\n'.join(o)); print('linhas',len(o))
