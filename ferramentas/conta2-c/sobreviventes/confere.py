"""Confere as histórias dos Sobreviventes da Conta 2 C e gera FOTOS.md e SEGUNDA-LEITURA.md. Não faz rede, não publica.
Uso: python3 -B ferramentas/conta2-c/sobreviventes/confere.py todos | grafton"""
import importlib,json,os,re,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
L=['pt','en','es','fr']; N='\u00a0'
CASOS=['grafton','polaris','kodayu','wager','karluk','jessop']
IDX={i['p'] for i in json.load(open(R+'/../../../v1/busca/indice.json'))['itens']}
H={'pt':['O que deu errado','O que eles fizeram','Quem morreu e quem voltou','O que fica para quem viaja'],'en':['What went wrong','What they did','Who died and who came home','What it leaves for travellers'],
 'es':['Qué salió mal','Qué hicieron','Quién murió y quién volvió','Qué te deja si viajas'],'fr':['Ce qui a mal tourné','Ce qu’ils ont fait','Qui est mort et qui est revenu','Ce qu’il en reste pour les voyageurs']}
def arruma(p):
    """No arquivo, põe o espaço que não quebra nos textos em francês (tudo que tem espaço antes de : ; ? ! »)."""
    s=open(p).read(); t=re.sub(r' ([:;?!»])',N+r'\1',s).replace('« ','«'+N)
    if t!=s: open(p,'w').write(t)
def confere(d):
    e=[]
    for l in L:
        for k,m in (('seo_t',65),('seo_d',160),('resumo',300)):
            if len(d[k][l])>m: e.append(f'{l} {k} {len(d[k][l])}>{m}')
        if not d['seo_t'][l].endswith('| WAS'): e.append(l+' seo_t sem | WAS')
        b=d['corpo'][l]
        if [t for t,_ in b]!=[t for t,_ in d['corpo']['pt']]: e.append(l+' blocos diferentes do pt')
        hs=[x for t,x in b if t=='h']
        if len(hs)!=4: e.append(f'{l} tem {len(hs)} títulos, são 4')
        for i in (0,1,3):
            if len(hs)==4 and hs[i]!=H[l][i]: e.append(f'{l} título {i+1} fora do padrão: {hs[i]}')
        txt=json.dumps([d[k][l] for k in ('nome','resumo','seo_t','seo_d','lead','onde','quando')]+[b,d['foto']['leg'][l],d['foto']['alt'][l]],ensure_ascii=False)
        if '\u2014' in txt or '\u2013' in txt: e.append(l+' travessão')
        for a in re.findall(r'href=\\"(/[^\\]*)',txt):
            if a not in IDX: e.append('ligação não existe: '+a)
        if set(re.findall(r'href=\\"(/[^\\]*)',txt))!=set(re.findall(r'href=\\"(/[^\\]*)',json.dumps(d['corpo']['pt']))): e.append(l+' ligações diferentes do pt')
        for m in re.findall(r'[“«]([^”»]+)[”»]',txt):
            if len(m.split())>=15: e.append(l+' citação longa: '+m[:40])
        n=len(re.sub('<[^>]+>',' ',' '.join(x for _,x in b)).split())
        if l=='pt' and not 430<=n<=720: e.append(f'pt com {n} palavras no corpo')
    if len(d['fontes'])<4: e.append('menos de 4 fontes')
    for a,u in d['fontes']:
        if not u.startswith('http'): e.append('fonte sem link: '+a)
    if '/survivors/'+d['slug'] in IDX: e.append('endereço já existe')
    for i,f in enumerate([d['foto']]+d.get('reservas',[])):
        for k in ('arquivo','pagina','autor','licenca','tamanho','vista','leg','alt'):
            if k not in f: e.append(f'foto {i+1} sem {k}')
        for k in ('leg','alt'):
            if set(f.get(k,{}))!=set(L): e.append(f'foto {i+1} {k} sem as 4 línguas')
    if not d.get('reservas'): e.append('sem foto de reserva')
    return e
if __name__=='__main__':
    alvo=CASOS if sys.argv[1:] in ([],['todos']) else sys.argv[1:]
    for n in alvo:
        p=f'{R}/historias/{n}.py'
        if not os.path.exists(p): print(n,'ainda não escrita'); continue
        arruma(p); d=importlib.import_module('historias.'+n).D; e=confere(d)
        print(n,'OK' if not e else e,{l:len(re.sub('<[^>]+>',' ',' '.join(x for _,x in d['corpo'][l])).split()) for l in L})
    if alvo is CASOS:
        o=['# Fotos dos Sobreviventes da Conta 2 C','Gerado por confere.py. A Conta 1 baixa e sobe. Nenhuma foto foi baixada aqui.','']
        q=['| História | Veredito |','|---|---|']; c=[]
        for n in CASOS:
            if os.path.exists(f'{R}/historias/{n}.py'):
                d=importlib.import_module('historias.'+n).D; o+=[f"## {n}: {d['nome']['pt']}",f"`/survivors/{d['slug']}`",'']
                for i,f in enumerate([d['foto']]+d.get('reservas',[])):
                    o+=['### '+('abertura' if i==0 else f'reserva {i}'),f"- Arquivo: `{f['arquivo']}`",f"- Página: {f['pagina']}",f"- Autor: {f['autor']}",f"- Licença: {f['licenca']}",f"- Tamanho: {f['tamanho']}",f"- Vista: {f['vista']}"]+[f"- {t} {l}: {f[k][l]}" for k,t in (('leg','Legenda'),('alt','Alt')) for l in L]+['']
            y=f'{R}/leituras/{n}.md'
            if os.path.exists(y):
                t=open(y).read().strip(); q.append(f"| {n} | {re.search(r'^## .*?: *(.+)$',t,re.M).group(1)} |"); c+=[t,'']
        open(R+'/FOTOS.md','w').write('\n'.join(o)+'\n'); open(R+'/SEGUNDA-LEITURA.md','w').write('\n'.join(['# Segunda leitura dos Sobreviventes da Conta 2 C','Quem conferiu não escreveu.','']+q+['']+c)+'\n')
