"""Teste do gravar.py e do confere_trava.py com um CMS de mentira (nada sai para a rede; tudo em pasta temporária). Uso: python3 -B teste_reservada.py
Os dados são inventados. Opcional: teste_reservada.py <gravar.py antigo> compara saída, cópia e envio das filas normais com os da versão antiga."""
import contextlib, gzip, hashlib, io, json, os, re, runpy, subprocess, sys, tempfile, time, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import reservada
TRAVA = os.path.join(AQUI, '..', 'uma-foto', 'confere_trava.py')
h = reservada.soma

class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): pass

def roda(fila, cms, modo, script=os.path.join(AQUI, 'gravar.py')):
    """Devolve (registro, erro, cópia, corpos enviados, caminhos). cms: {(id, lingua): fieldData}, mudado no lugar."""
    enviados, pasta = [], tempfile.mkdtemp(); arq = os.path.join(pasta, 'fila.json'); json.dump(fila, open(arq, 'w'), ensure_ascii=False)
    def abre(q, timeout=0):
        m = re.search(r'/items/([^?]+)\?cmsLocaleId=(.+)', q.full_url)
        if q.get_method() == 'GET': return Resp(json.dumps({'id': m[1], 'isDraft': False, 'fieldData': cms[m[1], m[2]]}).encode())
        its = json.loads(q.data)['items']; enviados.extend(its)
        for i in its:
            fd = cms[i['id'], i['cmsLocaleId']]
            for k, v in i['fieldData'].items(): fd.pop(k, None) if v is None else fd.__setitem__(k, v)
        return Resp(json.dumps({'items': its}).encode())
    antigo = urllib.request.urlopen, time.sleep, time.strftime, sys.argv, os.getcwd(); saida, erro = io.StringIO(), None
    urllib.request.urlopen, time.sleep, time.strftime, sys.argv = abre, lambda s: None, lambda f: '0000', [script, arq, modo]
    os.environ['WEBFLOW_TOKEN_CMS'] = 'de-mentira'; os.chdir(pasta)
    try:
        with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(saida): runpy.run_path(script, run_name='__main__')
    except SystemExit as e: erro = str(e)
    finally: urllib.request.urlopen, time.sleep, time.strftime, sys.argv = antigo[:4]; os.chdir(antigo[4])
    c = os.path.join(pasta, 'backup-webflow/cms-gravar/fila-0000.json.gz')
    return saida.getvalue(), erro, (gzip.open(c, 'rt', encoding='utf-8').read() if os.path.exists(c) else None), enviados, (arq, c)

def trava(cam): return subprocess.run([sys.executable, '-B', TRAVA, *cam], capture_output=True, text=True)
def ok(nome, cond):
    print('ok ' if cond else 'FALHOU', nome)
    if not cond: sys.exit(1)

PT = "<p id='a'>João é geólogo. Nasceu em 29 de fevereiro de 1960 em Avaré 🏔️.</p><p>Ação à noite; e-mail contato@worldadventuresociety.org. Mora na rua Açaí, 7. Fim.</p>"
EN = "<p id='a'>João is a geologist. Born on 29 February 1960 in Avaré 🏔️.</p><p>Night action. Lives at 7 Açaí Street. End.</p>"
PARES = {'pt': [('em 29 de fevereiro de 1960', 'em 1960'), (' Mora na rua Açaí, 7.', '')], 'en': [(' Lives at 7 Açaí Street.', ''), ('on 29 February 1960', 'in 1960')]}  # en fora de ordem, de propósito
CERTO = {'pt': PT.replace('em 29 de fevereiro de 1960', 'em 1960').replace(' Mora na rua Açaí, 7.', ''), 'en': EN.replace('on 29 February 1960', 'in 1960').replace(' Lives at 7 Açaí Street.', '')}
SEGREDO = ['fevereiro', 'February', '29 ', 'Açaí', 'Street', 'Mora na', 'Lives at', h(PT), h(EN), 'nao-listado']
def mundo(): return {('x', 'L' + l): {'name': 'João', 'slug': 'joao', 'corpo': t, 'antigo': 'nao-listado, 29 de fevereiro', 'telefone': '11 99999-0000'} for l, t in (('pt', PT), ('en', EN))}
def fila():
    its = []
    for l, t in (('pt', PT), ('en', EN)):
        tr, m = reservada.trechos(t, PARES[l]); its.append({'id': 'x', 'cmsLocaleId': 'L' + l, 'slug': 'joao', 'lingua': l, 'fieldData': {}, 'reservadas': {'corpo': tr}, 'mascarado_sha256': {'corpo': m}})
    return {'colecao': 'c', 'itens': its}
limpo = lambda *ts: not any(s in (t or '') for s in SEGREDO for t in ts)

F = fila(); ok('fila não mostra o que sai', limpo(json.dumps(F, ensure_ascii=False)))
c = mundo(); s, e, b, env, cam = roda(F, c, 'teste')
ok('teste: não envia, não muda, registro e cópia limpos', e is None and not env and c == mundo() and limpo(s, b) and b.count('[RETIRADO]') == 4 and 'corpo atual' not in s)
ok('confere_trava: PODE GRAVAR pela cópia mascarada', trava(cam).returncode == 0)
s, e, b, env, cam = roda(F, c, 'gravar')
ok('gravar: duas línguas, dois trechos, acentos e emoji; resultado certo', e is None and all(c['x', 'L' + l]['corpo'] == CERTO[l] for l in CERTO) and len(env) == 2 and 'RETIRADO' not in json.dumps(env))
ok("gravar: 'igual' no fim, sem tamanho; só o campo do item é enviado", s.count('igual') == 2 and 'DIFERENTE' not in s and limpo(s, b) and all(set(i['fieldData']) == {'corpo'} for i in env) and not re.search(r'igual \d', s))
s, e, b, env, cam = roda(F, c, 'gravar'); ok('rodar de novo depois de gravado: recusa', 'NADA FOI GRAVADO' in e and not env)
for nome, muda in (('mudança antes do trecho', lambda t: t.replace('geólogo', 'geologo')), ('mudança entre trechos', lambda t: t.replace('Ação', 'Acao')), ('mudança no fim', lambda t: t + ' '), ('fim do trecho sumiu', lambda t: t[:60]), ('campo vazio', lambda t: None)):
    c = mundo(); c['x', 'Lpt']['corpo'] = muda(PT); a = repr(c); s, e, b, env, cam = roda(F, c, 'gravar')
    ok(nome + ': recusa a fila inteira, nada vaza', 'NADA FOI GRAVADO' in (e or '') and not env and repr(c) == a and limpo(s, e, b) and reservada.FORA in b and trava(cam).returncode == 1)
c = mundo(); c['x', 'Lpt']['corpo'] = PT.replace('29 de fevereiro', '28 de fevereiro'); s, e, b, env, _ = roda(F, c, 'gravar'); ok('só o trecho mudou: sai do mesmo jeito', e is None and c['x', 'Lpt']['corpo'] == CERTO['pt'] and 'fevereiro' not in s + b)
def torta(f): F2 = fila(); f(F2['itens'][0]); return F2
for nome, f in (('com len', lambda i: i['reservadas']['corpo'][0].update(len=9)), ('com antes', lambda i: i['reservadas']['corpo'][0].update(antes='x')), ('com antes_sha256', lambda i: i.update(antes_sha256={'corpo': 'x'})), ('com trocas junto', lambda i: i.update(trocas=[{'antes': 'a', 'depois': 'b'}])), ('sem a soma', lambda i: i.pop('mascarado_sha256')), ('com a cópia mascarada como texto', lambda i: (i.pop('reservadas'), i.pop('mascarado_sha256'), i.update(fieldData={'corpo': 'a [RETIRADO] b'})))):
    s, e, b, env, _ = roda(torta(f), mundo(), 'gravar'); ok(f'fila {nome}: recusa antes de ler', 'NADA FOI GRAVADO' in (e or '') and not env and not s and b is None)

# filas normais
MAIL = 'fulano@exemplo.com'
def velho(): return {('n', 'Lpt'): {'name': 'N', 'corpo': f'Olá, {PT} {MAIL}', 'resumo': 'r', 'telefone': '11 98888-7777'}}
atual = velho()['n', 'Lpt']['corpo']; base = {'id': 'n', 'cmsLocaleId': 'Lpt', 'slug': 'n', 'lingua': 'pt'}
NORMAIS = {'trocas': dict(base, fieldData={}, trocas=[{'antes': 'geólogo', 'depois': 'escritor'}, {'antes': 'Ação', 'depois': 'Vida'}]), 'campo direto': dict(base, fieldData={'resumo': 'novo', 'telefone': None}), 'marca de e-mail': dict(base, fieldData={'corpo': 'Oi {{EMAIL_ATUAL}}'}, antes_sha256={'corpo': h(atual)}), 'troca que não bate': dict(base, fieldData={}, trocas=[{'antes': 'nada disso', 'depois': 'x'}]), 'marca com soma errada': dict(base, fieldData={'corpo': '{{EMAIL_ATUAL}}'}, antes_sha256={'corpo': 'x'})}
for nome, it in NORMAIS.items():
    for modo in ('teste', 'gravar'):
        c = velho(); r = roda({'colecao': 'c', 'itens': [it]}, c, modo); recusa = nome in ('troca que não bate', 'marca com soma errada')
        ok(f'normal, {nome}, {modo}', bool(r[1]) == recusa and bool(r[3]) == (modo == 'gravar' and not recusa) and MAIL not in r[2] and '98888' not in r[2] and 'corpo atual:' in r[0])
        if len(sys.argv) > 1: c2 = velho(); r2 = roda({'colecao': 'c', 'itens': [it]}, c2, modo, sys.argv[1]); ok('   igual à versão antiga (registro, erro, cópia, envio)', r[:4] == r2[:4] and c == c2)
s, e, b, env, _ = roda({'colecao': 'c', 'itens': F['itens'] + [NORMAIS['trocas']]}, {**mundo(), **velho()}, 'gravar'); ok('fila mista: reservados e normal juntos', e is None and len(env) == 3 and limpo(s) and s.count('igual') == 3)
print('TUDO CERTO')
