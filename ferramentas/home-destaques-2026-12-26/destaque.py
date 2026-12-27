#!/usr/bin/env python3
"""Liga, desliga e confere os Destaques do Plantão (v1/plantao/destaques-1.json). Só mexe no arquivo: subir é com a conversa principal.
  python3 -B destaque.py lista
  python3 -B destaque.py novo <item.json>        entra DESLIGADO, em primeiro
  python3 -B destaque.py confere <slug>          diz o que falta, não grava nada
  python3 -B destaque.py liga <slug> [--data AAAA-MM-DDTHH:MM]   só liga se nada faltar; sem --data usa a hora de agora (Brasília)
  python3 -B destaque.py desliga <slug>
Opção: --arquivo <caminho> para ensaiar numa cópia.
QUEM DIZ O QUE É DESTAQUE É SÓ O ALBERTO: rodar "liga" apenas com a aprovação dele. Nenhuma rotina automática deve chamar este programa."""
import argparse, datetime, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'
CATS = ('terra', 'oceanos', 'espaco', 'aventura', 'historia', 'ciencia')
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('acao', choices=['lista', 'novo', 'confere', 'liga', 'desliga']); a.add_argument('alvo', nargs='?')
a.add_argument('--data'); a.add_argument('--arquivo', default=R + '/v1/plantao/destaques-1.json')
o = a.parse_args()
D = json.load(open(o.arquivo, encoding='utf-8')); L = D['destaques']
NO = {n['id'] for n in json.load(open(R + '/v1/plantao/notas.json', encoding='utf-8'))['notas']}
on = lambda d: d.get('ligado') is not False and d.get('noAr') is not False

def quando(s):
    d = datetime.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=-3)))

def falta(d):
    f = ['pendência anotada: ' + p for p in d.get('pendencias', [])]
    if not d.get('cats') or any(c not in CATS for c in d['cats']): f.append('cats: usar ' + ', '.join(CATS))
    for lg in ('pt', 'en', 'es', 'fr'):
        for k in ('assunto', 'titulo', 'resumo', 'alt', 'credito'):
            if not (d.get('t', {}).get(lg, {}).get(k) or '').strip(): f.append(f'texto {lg}.{k}')
    ft = d.get('foto') or ''
    if not ft.startswith(W + 'v1/'): f.append('foto: endereço do Worker em v1/leves-h, sem o final -800.webp')
    else: f += [f'arquivo {ft[len(W):]}-{n}.webp' for n in (800, 1600) if not os.path.exists(f'{R}/{ft[len(W):]}-{n}.webp')]
    return f

def grava():
    L.sort(key=lambda d: quando(d['data']), reverse=True)  # /news-now usa a ordem do arquivo; a home, a data: aqui as duas ficam iguais
    json.dump(D, open(o.arquivo, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(o.arquivo, 'a').write('\n')

def lista():
    n = 0
    for d in L:
        cima = on(d) and d.get('topo') is not False and n < 2; n += cima
        print(('LIGADO   ' if on(d) else 'desligado'), d['data'][:16], d['slug'], '<- no alto da home' if cima else '')

if o.acao == 'lista': lista(); sys.exit()
if not o.alvo: sys.exit('falta o slug (ou o arquivo do item)')
if o.acao == 'novo':
    i = json.load(open(o.alvo, encoding='utf-8'))
    if any(d['slug'] == i['slug'] for d in L): sys.exit('já existe: ' + i['slug'])
    i['ligado'] = i['noAr'] = False; L.insert(0, i); grava(); lista(); sys.exit()
d = next((x for x in L if x['slug'] == o.alvo), None)
if not d: sys.exit('slug não está no arquivo: ' + o.alvo)
f = falta(d)
if o.acao == 'confere':
    print('nada falta no arquivo' if not f else 'FALTA:\n- ' + '\n- '.join(f))
    v = [i for i in d.get('notas', []) if i not in NO]
    if v: print('aviso: nota(s) que já saíram do Plantão:', ', '.join(v))
    sys.exit(1 if f else 0)
if o.acao == 'liga':
    if f: sys.exit('NÃO LIGUEI. FALTA:\n- ' + '\n- '.join(f))
    if o.data or not on(d): d['data'] = (quando(o.data) if o.data else datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))).isoformat(timespec='seconds')
    d['ligado'] = d['noAr'] = True; d.pop('pendencias', None)
else: d['ligado'] = d['noAr'] = False
grava(); lista()
