"""Monte Verde: da cópia lida do CMS até a fila com a correção, nas 4 línguas (27/12/2026). Não faz rede, não publica. Na raiz do repositório:
  python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py ver              -> mostra cada frase com a idade, com 2026 ou com Clovis, em cada campo e língua
  python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py gera [com-caso]  -> grava ferramentas/cms/fila/monte-verde-correcao.json, ou para dizendo o que não casou
  python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py ligacao          -> para depois: com a correção já gravada e o caso no ar, só acrescenta a ligação para o caso (ler o CMS de novo antes)
  python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py prova            -> teste com uma página inventada, sem gravar nada
Usa a cópia mais nova backup-webflow/cms-gravar/dados-2026-5-monte-verde-SO-LER-*.json.gz (ou o arquivo dado em copia=...).
decisoes.json: "bloco" "sim" (põe o trecho novo antes das fontes) ou "nao" (o corpo já trata da disputa: a troca vai em "trocas");
"trocas": {"pt": {"corpo": [["antes","depois"]], "resumo": [...]}}, texto exato, com HTML; "pode_ficar": frases com 14.500 já certas (texto sem HTML)."""
import glob,gzip,html,json,os,re,subprocess,sys
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); sys.path.insert(0,A)
import textos as T
L=T.L; N='\u00a0'; COL='6b0aca1b35836e83e4c4dfc8'; ITEM='6b1ee25d884bd409ec94eada'
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
ESP='[ \u00a0\u202f]'; IDADE=re.compile(r'14(?:[.,]|'+ESP+r')?500|14[.,]5'+ESP+r'(?:mil|thousand)|14'+ESP+r'mil\b|14(?:[.,]|'+ESP+r')000')
class Erro(Exception): pass
def fr(s): return re.sub(r'(\d) (\d{3})(?!\d)','\\1'+N+'\\2',re.sub(r' ([;:?!»])',N+r'\1',s).replace('« ','«'+N))
def limpo(s): return html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'</(?:p|h\d|li|div|figcaption)>','\n',s)))
def frases(s): return [x.strip() for x in re.split(r'(?<=[.!?…])\s+|\n',limpo(s)) if x.strip()]
def norma(s): return re.sub(r'\s+',' ',re.sub('[\u00a0\u202f]',' ',s)).strip()
def copia():
    a=[x[6:] for x in sys.argv if x.startswith('copia=')] or glob.glob(R+'/backup-webflow/cms-gravar/dados-2026-5-monte-verde-SO-LER-*.json.gz')
    if not a: raise Erro('ainda não há cópia do CMS: rodar primeiro o comando de leitura do LEIA.md')
    a=max(a,key=lambda f:(subprocess.run(['git','log','-1','--format=%ct',f],cwd=R,capture_output=True,text=True).stdout.strip() or '0',f)); print('cópia:',os.path.relpath(a,R))
    return json.load(gzip.open(a,'rt',encoding='utf8'))
def linguas(d):
    o={LOC[x['cmsLocaleId']]:x['fieldData'] for x in d if x['id']==ITEM and x.get('fieldData')}
    if set(o)!=set(L): raise Erro(f'a cópia não tem as 4 línguas: {sorted(o)}')
    return o
def ver(o):
    for l in L:
        print('\n=====',l,'| campos:',', '.join(o[l]))
        for k,v in o[l].items():
            if not isinstance(v,str): continue
            for f in frases(v):
                if IDADE.search(f) or re.search(r'2026|[Cc]lovis|1997',f): print(f'  [{k}]',f[:600])
        m=fontes(o[l].get('corpo') or ''); print('  parágrafo das fontes:',len(m),'achado(s)')
def fontes(c): return re.findall(r'<p class=["\']dw-small["\']>(?:<strong>)?(?:Fontes|Sources|Fuentes)\b(?:(?!</p>).)*</p>',c,re.S)
def troca(s,a,b,onde,varias=False):
    n=s.count(a)
    if n!=1 and not (varias and n>1): raise Erro(f'{onde}: achei {n} vez(es), tem de ser 1: {a[:120]}')
    return s.replace(a,b)
def bloco(l,comcaso):
    f=fr if l=='fr' else (lambda x:x); p=[f(x) for x in T.PAR[l]]
    if comcaso: a,b=T.VEJA[l]; p[-1]+=f' {f(a)}<a href="{"" if l=="pt" else "/"+l}{T.CASO}" class="dw-link">{f(b)}</a>'
    return f'<h2 class="dw-h2">{f(T.TIT[l])}</h2>'+''.join(f'<p class="dw-p">{x}</p>' for x in p)
def gera(o,dec,comcaso=False):
    itens=[]; erros=[]
    for l in L:
        try:
            fd=o[l]; novo={}; passos=[]; c=fd.get('corpo') or ''
            velha,nova=T.DESC[l]
            if norma(fd.get('descricao-seo') or '')!=norma(velha): raise Erro(f'{l} descricao-seo não é o texto esperado: {fd.get("descricao-seo")!r}')
            if len(nova)>160: raise Erro(f'{l} descrição com {len(nova)} letras')
            novo['descricao-seo']=nova.replace(' 500',N+'500') if l=='fr' else nova
            def passo(a,b):
                nonlocal c
                c=troca(c,a,b,l+' corpo'); passos.append({'antes':a,'depois':b})
            for campo,q in dec['trocas'].get(l,{}).items():
                for a,b in q:
                    if campo=='corpo': passo(a,b)
                    else: novo[campo]=troca(novo.get(campo,fd.get(campo) or ''),a,b,f'{l} {campo}')
            if dec['bloco']=='sim':
                if '2026' in ' '.join(x for x in frases(re.sub(r'<script.*?</script>','',c,flags=re.S)) if not re.search(r'WAS|World Adventure|Wikimedia|Publicado|Published|Publié',x)): raise Erro(f'{l}: o corpo já cita 2026. Rodar "ver": se já trata da disputa, pôr "bloco":"nao" e trocar o trecho em decisoes.json')
                m=fontes(c)
                if len(m)!=1: raise Erro(f'{l}: {len(m)} parágrafos de fontes; tem de ser 1')
                mais=''.join(f' · <a href="{u}" class="dw-link" target="_blank" rel="noopener">{n[l]}</a>' for u,n in T.FONTES if u not in m[0])
                passo(m[0],bloco(l,comcaso)+m[0][:-4]+mais+'</p>')
            for a,b in T.PRONTAS[l]:   # a mesma frase no corpo e nos campos curtos
                for v in {a,a.replace(' 500',N+'500'),a.replace(' 500','\u202f500')}:
                    for i in range(c.count(v)):
                        if c.count(v)>1: raise Erro(f'{l} corpo: "{v}" aparece {c.count(v)} vezes; pôr cada uma em decisoes.json com o texto em volta')
                        passo(v,b.replace(' 500',N+'500') if l=='fr' else b); print(f'  {l} corpo: troca pronta "{v}"')
                    for k,x in fd.items():
                        if k in ('corpo','descricao-seo') or not isinstance(x,str): continue
                        x=novo.get(k,x)
                        if v in x: novo[k]=x.replace(v,b); print(f'  {l} {k}: troca pronta "{v}"')
            # guarda: nenhuma frase pode sobrar com a idade, fora as nossas e as liberadas
            livres={norma(f) for t in [bloco(l,comcaso)]+[b for _,b in T.PRONTAS[l]]+[p['depois'] for p in passos if p['antes'] not in fontes(p['antes'])] for f in frases(t)}|{norma(x) for x in dec['pode_ficar'].get(l,[])}
            for k,x in {**{k:v for k,v in fd.items() if isinstance(v,str)},**novo,'corpo':c}.items():
                for f in frases(x):
                    if IDADE.search(f) and norma(f) not in livres and not any(norma(b) in norma(f) for _,b in T.PRONTAS[l]): erros.append(f'{l} [{k}] ainda afirma a idade: {f[:300]}')
            if 'atualizado-em' in fd: novo['atualizado-em']='2026-12-27T15:00:00.000Z'
            itens.append({'id':ITEM,'cmsLocaleId':next(k for k,v in LOC.items() if v==l),'slug':'monte-verde-mastodon','lingua':l,'fieldData':novo,**({'trocas':passos} if passos else {})})
        except Erro as e: erros.append(str(e))
    if erros: raise Erro('NADA FOI GRAVADO\n - '+'\n - '.join(erros))
    return {'colecao':COL,'itens':itens}
def ligacao(o):
    itens=[]
    for l in L:
        a=bloco(l,False).split('<p class="dw-p">')[-1]; b=bloco(l,True).split('<p class="dw-p">')[-1]; c=o[l].get('corpo') or ''
        if T.CASO in c: raise Erro(f'{l}: a ligação já existe')
        troca(c,a,b,l+' corpo'); itens.append({'id':ITEM,'cmsLocaleId':next(k for k,v in LOC.items() if v==l),'slug':'monte-verde-mastodon','lingua':l,'fieldData':{},'trocas':[{'antes':a,'depois':b}]})
    return {'colecao':COL,'itens':itens}
def prova():
    F={'pt':'Fontes','en':'Sources','es':'Fuentes','fr':'Sources'+N}
    def pag(extra): return {l:{'name':'x','resumo':'y '+T.PRONTAS[l][0][0]+'.','descricao-seo':T.DESC[l][0],'corpo':f'<div class="dw-wrap"><p class="dw-p">a</p>{extra}<p class="dw-small">{F[l]}: <a href="https://x.org">x</a></p></div>'} for l in L}
    dec={'bloco':'sim','trocas':{},'pode_ficar':{}}
    f=gera(pag(''),dec,True); assert len(f['itens'])==4 and all('14' not in i['fieldData']['descricao-seo'] for i in f['itens'])
    for i,l in zip(f['itens'],L):   # repete o que o gravar.py faz
        c=pag('')[l]['corpo']
        for t in i['trocas']: assert c.count(t['antes'])==1; c=c.replace(t['antes'],t['depois'])
        assert c.count(T.CASO)==1 and c.count('<p')==c.count('</p>') and c.count('<a ')==c.count('</a>') and '—' not in c,l
    assert len(ligacao({l:{'corpo':'<div>'+bloco(l,False)+'</div>'} for l in L})['itens'])==4
    for extra,txt in (('<p class="dw-p">O lugar tem 14.500 anos.</p>','ainda afirma'),('<p class="dw-p">Em 2026 um estudo mudou tudo.</p>','já cita 2026'),('<p class="dw-small">Fontes: b. Sources: c. Fuentes: d.</p>','parágrafos de fontes')):
        try: gera(pag(extra),dec); raise SystemExit('a trava falhou: '+txt)
        except Erro as e: assert txt in str(e),(txt,e)
    print('prova OK: descrição, bloco, fontes, ligação e as 3 travas. Letras da descrição:',{l:len(T.DESC[l][1]) for l in L})
if __name__=='__main__':
    m=(sys.argv[1:] or ['?'])[0]
    try:
        if m=='ver': ver(linguas(copia()))
        elif m in ('gera','ligacao'):
            f=ligacao(linguas(copia())) if m=='ligacao' else gera(linguas(copia()),json.load(open(A+'/decisoes.json',encoding='utf8')),'com-caso' in sys.argv); s=R+f'/ferramentas/cms/fila/monte-verde-{"ligacao" if m=="ligacao" else "correcao"}.json'
            json.dump(f,open(s,'w',encoding='utf8'),ensure_ascii=False,indent=1); print('fila pronta:',os.path.relpath(s,R),{i['lingua']:(sorted(i['fieldData']),len(i.get('trocas',[]))) for i in f['itens']})
        elif m=='prova': prova()
        else: print(__doc__)
    except Erro as e: sys.exit(str(e))
