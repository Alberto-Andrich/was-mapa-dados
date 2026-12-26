#!/usr/bin/env python3
"""Testa extrai_contatos.py e contatos.html com mensagens INVENTADAS (example.com).
Uso: python3 testa.py            (só o Python)
     python3 testa.py --chrome   (também o HTML; precisa de playwright)
     python3 testa.py --chrome --grande 1024   (e um arquivo de 1024 MB)
Tudo é criado numa pasta temporária, fora do repositório."""
import base64, csv, glob, http.server, io, os, quopri, subprocess, sys, tempfile, threading, time

AQUI = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(AQUI, '..', 'extrai_contatos.py')
HTML = os.path.abspath(os.path.join(AQUI, '..', 'contatos.html'))
HOJE = '20261226'
MES = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
SITE = 'WAS <no-reply@worldadventuresociety.org>'
conta = [0]


def m(assunto, corpo, dia=(10, 3, 2019), de=SITE, para='contato@worldadventuresociety.org', cs='utf-8', cte='8bit',
      tipo='text/plain', extra='', id_=None, sem_data=False):
    conta[0] += 1
    d, me, a = dia
    b = corpo.encode(cs)
    if cte == 'base64':
        b = base64.encodebytes(b)
    elif cte == 'quoted-printable':
        b = quopri.encodestring(b)
    h = 'From: %s\nTo: %s\nSubject: %s\n' % (de, para, assunto)
    if not sem_data:
        h += 'Date: Tue, %d %s %d 10:00:00 -0300\n' % (d, MES[me - 1], a)
    h += 'Message-ID: <%s@teste.example.com>\n%s' % (id_ or 'm%d' % conta[0], extra)
    h += 'MIME-Version: 1.0\nContent-Type: %s; charset=%s\nContent-Transfer-Encoding: %s\n\n' % (tipo, cs, cte)
    return ('From remetente@example.com Tue %s %2d 10:00:00 %d\n' % (MES[me - 1], d, a)).encode() + h.encode('utf-8') + b + b'\n\n'


def multi(assunto, partes, dia, extra='', de=SITE):
    conta[0] += 1
    d, me, a = dia
    s = ('From x@example.com Tue %s %2d 10:00:00 %d\nFrom: %s\nTo: contato@worldadventuresociety.org\nSubject: %s\n'
         'Date: %d %s %d 10:00:00 +0000\nMessage-ID: <mm%d@t.example.com>\n%sMIME-Version: 1.0\n'
         'Content-Type: multipart/mixed;\n boundary="=_b_=1"\n\npreambulo\n') % (MES[me-1], d, a, de, assunto, d, MES[me-1], a, conta[0], extra)
    for cab, corpo in partes:
        s += '--=_b_=1\n%s\n\n%s\n' % (cab, corpo)
    return (s + '--=_b_=1--\n\n').encode()


ANTIGA = b''.join([
    m('Nova inscrição', 'Nome: João Conceição\nE-mail: Joao.C@Example.com\nTelefone: (21) 99999-1234\nCPF: 123.456.789-09\nMensagem: Adoro viajar!\n', (5, 4, 2016), cs='iso-8859-1'),
    m('=?ISO-8859-1?Q?Nova_inscri=E7=E3o?=', 'Nome completo: Érica Ávila Brandão\r\nE-mail: erica@example.com\r\n', (6, 5, 2017), cs='iso-8859-1', cte='quoted-printable'),
    m('=?UTF-8?B?Tm92YSBpbnNjcmnDpw==?= =?UTF-8?B?w6Nv?=', 'Name: Zoë Müller\nEmail: zoe@example.com\nMessage: hello\n', (7, 6, 2018), cte='base64'),
    m('Nova inscrição', '<html><head><style>p{color:red}</style></head><body><table><tr><td><b>Nome</b></td><td>Lu&iacute;s &amp; Ana</td></tr><tr><td>E-mail</td><td><a href="mailto:luis@example.com">luis@example.com</a></td></tr></table></body></html>', (8, 7, 2019), tipo='text/html'),
    m('Newsletter', 'Seu nome:\nMarta Rosa\n\nSeu e-mail:\nmarta@example.com\n', (9, 8, 2020)),
    m('Newsletter', 'Olá\n\nNome: Tito Lima\nE-mail: tito@example.com\nMensagem: Gosto de rios.\n\nFrom now on I travel more.\nFrom Lisbon to Porto: 3 days\n\nFrom here, bye\n', (1, 9, 2020)),
    # repetida: 2016, 2021 e a mesma mensagem copiada
    m('Newsletter', 'Nome: João Conceição\nE-mail: joao.c@example.com\n', (2, 2, 2021), id_='igual'),
    m('Newsletter', 'Nome: João Conceição\nE-mail: joao.c@example.com\n', (2, 2, 2021), id_='igual'),
    # sem e-mail no corpo: Responder para
    m('Contato pelo site', 'Nome: Rita Alves\nMensagem: oi, telefone 11 98888-7777\n', (3, 3, 2022), extra='Reply-To: Rita Alves <rita@example.com>\n'),
    # Contact Form 7
    m('Site "Fale conosco"', 'From: Paulo Neto <paulo@example.com>\nSubject: Oi\n\nMessage Body:\nBoa tarde\n\n--\nThis e-mail was sent from a contact form on WAS (https://www.worldadventuresociety.org)\n', (4, 4, 2018), de='WordPress <wordpress@worldadventuresociety.org>'),
    # encaminhada pelo Mail do Mac (com >)
    m('Fwd: Nova inscrição', 'Veja.\n\nBegin forwarded message:\n\n> From: WAS <no-reply@worldadventuresociety.org>\n> Subject: Nova inscrição\n> Date: 1 March 2017\n> To: contato@worldadventuresociety.org\n>\n> Nome: Célia Prado\n> E-mail: celia@example.com\n', (5, 11, 2026), de='Alberto <diretor@worldadventuresociety.org>'),
    # numa linha só
    m('Cadastro', '<p>Nome: Ivo Dias E-mail: ivo@example.com Telefone: 1199999999</p>', (5, 5, 2020), tipo='text/html'),
    m('Cadastro', 'First name: Ann\nLast name: O\'Neil\nEmail address: ann@example.com\nLanguage: English\n', (6, 5, 2020)),
    multi('Cadastro', [('Content-Type: multipart/alternative; boundary=dentro', '--dentro\nContent-Type: text/plain; charset=utf-8\n\nver em HTML\n--dentro\nContent-Type: text/html; charset=utf-8\n\n<div>Nombre: Íñigo Paz</div><div>Correo electrónico: inigo@example.com</div>\n--dentro--'),
                       ('Content-Type: text/plain; name=a.txt\nContent-Disposition: attachment', 'E-mail: anexo@example.com\nNome: Anexo')], (7, 5, 2020)),
    # não lidos
    m('Newsletter', 'Nome: Erro\nE-mail: joao@gmail\n', (1, 1, 2020)),
    m('Newsletter', 'Nome: Acento\nE-mail: josé@example.com\n', (1, 1, 2020)),
    m('Newsletter', 'E-mail: contato@worldadventuresociety.org\nNome: Teste\n', (1, 1, 2020)),
    m('Promoção', 'Compre! Para cancelar sua inscrição clique aqui. unsubscribe', (1, 1, 2020), de='Loja <loja@loja.example.com>', extra='List-Unsubscribe: <http://x.example.com>\nReply-To: loja2@loja.example.com\n'),
    m('Almoço', 'Vamos almoçar?', (1, 1, 2020), de='Amigo <amigo@example.com>'),
    # saídas
    m('Re: Newsletter WAS', 'Por favor, quero cancelar minha inscrição.\n\nEm 1 de jan. de 2020, WAS escreveu:\n> Novidades\n', (8, 8, 2021), de='Marta Rosa <marta@example.com>'),
    m('unsubscribe', '', (9, 8, 2021), de='<sai2@example.com>'),
    m('Contato pelo site', 'Name: Bob Stone\nEmail: bob@example.com\nMessage: Please remove me from your mailing list\n', (9, 9, 2021)),
    # não é saída: cancelou a viagem; tirar dúvida; citação com unsubscribe
    m('Contato pelo site', 'Nome: Caio Reis\nE-mail: caio@example.com\nMensagem: Cancelei a viagem ao Peru. Gostaria de tirar uma dúvida, meu e-mail está acima.\n', (9, 9, 2021)),
    m('Contato pelo site', 'Nome: Duda Melo\nE-mail: duda@example.com\nMensagem: Quero me inscrever\n\nPara de receber estes avisos fale com o suporte do site.\n', (9, 9, 2021)),
    m('Newsletter', 'Nome: =HYPERLINK("x")\nE-mail: formula@example.com\n', (9, 9, 2021)),
    m('Contato 11 98765-4321 fulano@example.com', 'Nome: Gil "Gigi" Sá, Jr\nE-mail: gil@example.com\n', (9, 9, 2021)),
    m('Newsletter', 'Nome: Sem Data\nE-mail: semdata@example.com\n', (3, 10, 2015), sem_data=True),
])
NOVA = b''.join([
    m('Avise-me', 'Nome: Lia Nunes\nE-mail: lia@example.com\nAutorizacao: true\n', (20, 12, 2026)),
    m('Avise-me', 'Nome: Tito Lima\nE-mail: tito@example.com\nAutorizacao: true\n', (21, 12, 2026)),
    m('Avise-me', 'Nome: Limite Dentro\nE-mail: dentro@example.com\n', (27, 12, 2024)),
    m('Avise-me', 'Nome: Limite Fora\nE-mail: fora@example.com\n', (26, 12, 2024)),
    m('Avise-me', 'Nome: Marta Rosa\nE-mail: marta@example.com\n', (22, 12, 2026)),
    m('Avise-me', 'Nome: Empresa\nE-mail: contato@example.com\n', (22, 12, 2026)),
    m('Avise-me', 'Nome: Meu Outro\nE-mail: meu@example.com\n', (22, 12, 2026)),
    m('Re: Avise-me', 'Nome: Resposta Viva\nE-mail: resposta@example.com\n', (22, 12, 2026), de='R <resposta@example.com>'),
])
SOLTA = m('Nova inscrição', 'Nome: Solta Só\nE-mail: solta@example.com\n', (4, 4, 2023)).split(b'\n', 1)[1].replace(b'\n', b'\r\n')

A, V = 'AMARELO', 'VERDE'
# e-mail: (nome, sobrenome, data, grupo, repetido, mais antiga)
ESPERADO = {
    'joao.c@example.com': ('João', 'Conceição', '02-02-2021', A, 'SIM (2 vezes)', '05-04-2016'),
    'erica@example.com': ('Érica', 'Ávila Brandão', '06-05-2017', A, 'NAO', '06-05-2017'),
    'zoe@example.com': ('Zoë', 'Müller', '07-06-2018', A, 'NAO', '07-06-2018'),
    'luis@example.com': ('Luís', '& Ana', '08-07-2019', A, 'NAO', '08-07-2019'),
    'tito@example.com': ('Tito', 'Lima', '21-12-2026', V, 'SIM (2 vezes)', '01-09-2020'),
    'rita@example.com': ('Rita', 'Alves', '03-03-2022', A, 'NAO', '03-03-2022'),
    'paulo@example.com': ('Paulo', 'Neto', '04-04-2018', A, 'NAO', '04-04-2018'),
    'celia@example.com': ('Célia', 'Prado', '05-11-2026', A, 'NAO', '05-11-2026'),
    'ivo@example.com': ('Ivo', 'Dias', '05-05-2020', A, 'NAO', '05-05-2020'),
    'ann@example.com': ('Ann', "O'Neil", '06-05-2020', A, 'NAO', '06-05-2020'),
    'inigo@example.com': ('Íñigo', 'Paz', '07-05-2020', A, 'NAO', '07-05-2020'),
    'caio@example.com': ('Caio', 'Reis', '09-09-2021', A, 'NAO', '09-09-2021'),
    'duda@example.com': ('Duda', 'Melo', '09-09-2021', A, 'NAO', '09-09-2021'),
    'formula@example.com': ('HYPERLINK("x', '', '09-09-2021', A, 'NAO', '09-09-2021'),
    'gil@example.com': ('Gil', '"Gigi" Sá, Jr', '09-09-2021', A, 'NAO', '09-09-2021'),
    'semdata@example.com': ('Sem', 'Data', '03-10-2015', A, 'NAO', '03-10-2015'),
    'lia@example.com': ('Lia', 'Nunes', '20-12-2026', V, 'NAO', '20-12-2026'),
    'dentro@example.com': ('Limite', 'Dentro', '27-12-2024', V, 'NAO', '27-12-2024'),
    'fora@example.com': ('Limite', 'Fora', '26-12-2024', A, 'NAO', '26-12-2024'),
    'contato@example.com': ('', '', '22-12-2026', A, 'NAO', '22-12-2026'),
    'resposta@example.com': ('Resposta', 'Viva', '22-12-2026', A, 'NAO', '22-12-2026'),
    'solta@example.com': ('Solta', 'Só', '04-04-2023', A, 'NAO', '04-04-2023'),
}
SAIRAM = {'marta@example.com': 'SIM', 'sai2@example.com': 'NAO', 'bob@example.com': 'NAO'}
falhas = []


def confere(onde, s):
    trab = {l['EMAIL']: l for l in csv.DictReader(io.StringIO(s['TRABALHO.csv'].lstrip('\ufeff')))}
    sai = {l['EMAIL']: l for l in csv.DictReader(io.StringIO(s['SAIRAM.csv'].lstrip('\ufeff')))}
    esp = dict(ESPERADO)
    for e, x in esp.items():
        l = trab.get(e)
        tem = l and (l['FIRSTNAME'], l['LASTNAME'], l['DATA_AUTORIZACAO'], l['GRUPO'], l['REPETIDO'], l['DATA_MAIS_ANTIGA'])
        if tem != x:
            falhas.append('%s: %s\n   esperado %s\n   veio     %s' % (onde, e, x, tem))
    for e in set(trab) - set(esp):
        falhas.append('%s: a mais em TRABALHO: %s' % (onde, e))
    tem = {k: v['REINSCRITO_DEPOIS'] for k, v in sai.items()}
    if tem != SAIRAM:
        falhas.append('%s: SAIRAM %s' % (onde, tem))
    tudo = ''.join(s.values())
    for ruim in ('99999-1234', '123.456', '98888', '98765', 'Adoro', 'anexo@', 'loja', 'worldadventure', 'meu@example'):
        if ruim in tudo:
            falhas.append('%s: vazou "%s"' % (onde, ruim))
    rel = s['RELATORIO.txt']
    for l in list(trab.values()) + list(sai.values()):
        for p in [l['EMAIL']] + [x for x in (l['FIRSTNAME'], l['LASTNAME']) if len(x) > 3 and x not in ('Data',)]:
            if p in rel:
                falhas.append('%s: relatório mostra "%s"' % (onde, p))
    if '@' in rel:
        falhas.append(onde + ': relatório tem @')
    if s['TRABALHO.csv'][:1] != '\ufeff':
        falhas.append(onde + ': sem BOM')


def le(pasta):
    return {n: open(os.path.join(pasta, n), encoding='utf-8', newline='').read() for n in ('TRABALHO.csv', 'SAIRAM.csv', 'NAO-LIDOS.csv', 'RELATORIO.txt')}


t = tempfile.mkdtemp(prefix='contatos-teste-')
os.makedirs(t + '/Exportado/Antiga.mbox'); os.makedirs(t + '/Exportado/Avise-me.mbox')
open(t + '/Exportado/Antiga.mbox/mbox', 'wb').write(ANTIGA)
open(t + '/Exportado/Antiga.mbox/table_of_contents', 'wb').write(b'\0lixo')
open(t + '/Exportado/Avise-me.mbox/mbox', 'wb').write(NOVA)
open(t + '/Exportado/solta.eml', 'wb').write(SOLTA)
r = subprocess.run([sys.executable, '-I', PY, t + '/Exportado', '--origem', 'Teste', '--newsletter', '--meus', 'meu@example.com', '--hoje', HOJE], capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr or r.stdout)
sp = le(glob.glob(t + '/CONTATOS-WAS-*')[0])
confere('Python', sp)
print(sp['RELATORIO.txt'])
if '-v' in sys.argv:
    print(sp['TRABALHO.csv'], sp['SAIRAM.csv'], sp['NAO-LIDOS.csv'])

if '--chrome' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(args=['--enable-precise-memory-info'])
        pg = nav.new_page()
        erros, pedidos = [], []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        pg.on('request', lambda q: pedidos.append(q.url))
        pg.clock.set_fixed_time('2026-12-26T12:00:00')
        pg.goto('file://' + HTML)

        def roda(nome):
            for i in pg.locator('#lista input[type=text]').all():
                i.fill('Teste')
            for i in pg.locator('#lista input[type=checkbox]').all():
                i.check()
            pg.fill('#meus', 'meu@example.com')
            pg.click('#ler')
            pg.wait_for_selector('#s3:not([hidden])', timeout=600000)
            s = {}
            for n in sp:
                with pg.expect_download() as d:
                    pg.click('text=Baixar ' + n)
                s[n] = open(d.value.path(), encoding='utf-8', newline='').read()
            confere(nome, s)
            for n in sp:
                if s[n] != sp[n]:
                    falhas.append('%s: %s difere do Python' % (nome, n))
                    a, b = sp[n].splitlines(), s[n].splitlines()
                    falhas.extend('   py %s\n   js %s' % (x, y) for x, y in zip(a, b) if x != y)
            print(nome, 'ok, igual ao Python' if not falhas else 'com falhas')

        pg.set_input_files('#pasta', t + '/Exportado')
        roda('Chrome, botão da pasta')
        pg.click('#limpar')
        # arrastar de verdade: pastas .mbox e um .eml
        cdp = pg.context.new_cdp_session(pg)
        cx = pg.locator('#alvo').bounding_box()
        dados = {'items': [], 'files': [t + '/Exportado/Antiga.mbox', t + '/Exportado/Avise-me.mbox', t + '/Exportado/solta.eml'], 'dragOperationsMask': 1}
        for tipo in ('dragEnter', 'dragOver', 'drop'):
            cdp.send('Input.dispatchDragEvent', {'type': tipo, 'x': cx['x'] + 50, 'y': cx['y'] + 30, 'data': dados})
        try:
            pg.wait_for_selector('#s2:not([hidden])', timeout=5000)
            roda('Chrome, arrastar')
        except Exception as e:
            falhas.append('arrastar: %s | %s' % (pg.text_content('#aviso'), str(e)[:200]))
        # a rede está mesmo bloqueada? Um servidor local conta as visitas; uma página sem a regra serve de controle
        visitas = []

        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                visitas.append(self.path); self.send_response(200); self.end_headers()
            do_POST = do_GET

            def log_message(self, *a):
                pass
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        tenta = """async b=>{try{await fetch(b+'/fetch',{mode:'no-cors'})}catch(e){}
            const i=new Image();i.src=b+'/img';try{navigator.sendBeacon(b+'/beacon','x')}catch(e){}
            try{new WebSocket(b.replace('http','ws')+'/ws')}catch(e){}
            const f=document.createElement('iframe');f.src=b+'/iframe';document.body.append(f);
            const s=document.createElement('script');s.src=b+'/script';document.body.append(s);
            await new Promise(r=>setTimeout(r,1500));f.remove();s.remove()}"""
        base = 'http://127.0.0.1:%d' % srv.server_port
        fora = [u for u in pedidos if not u.startswith(('file:', 'blob:'))]
        pg.evaluate(tenta, base)
        com_regra = list(visitas); visitas.clear()
        open(t + '/controle.html', 'w').write('<body>')
        p2 = nav.new_page(); p2.goto('file://' + t + '/controle.html'); p2.evaluate(tenta, base); p2.close()
        print('Visitas ao servidor: com a regra', com_regra, '| controle', sorted(visitas))
        if com_regra or len(visitas) < 5:
            falhas.append('prova da rede falhou')
        if fora:
            falhas.append('pedido à rede durante o uso: %s' % fora)
        if '--fotos' in sys.argv:
            for tema in ('light', 'dark'):
                pg.emulate_media(color_scheme=tema)
                for larg in (1000, 390):
                    pg.set_viewport_size({'width': larg, 'height': 900})
                    pg.screenshot(path='%s/%s-%d.png' % (t, tema, larg), full_page=True)
        if '--grande' in sys.argv:
            alvo_mb = int(sys.argv[sys.argv.index('--grande') + 1])
            g = t + '/grande.mbox'
            anexo = '\n'.join(['QUJD' * 19] * 40000)
            n = 0
            with open(g, 'wb') as f:
                f.write(ANTIGA)
                while f.tell() < alvo_mb * 1048576:
                    f.write(b''.join(m('Newsletter', 'Nome: Pessoa Numero\nE-mail: p%d@example.com\n' % (n + i), (1, 1, 2020)) for i in range(500)))
                    f.write(multi('Foto', [('Content-Type: text/plain', 'Nome: Foto\nE-mail: f%d@example.com' % n), ('Content-Type: image/jpeg\nContent-Transfer-Encoding: base64', anexo)], (1, 1, 2020)))
                    n += 500
            q = t + '/gpy'; os.mkdir(q); os.rename(g, q + '/grande.mbox'); g = q + '/grande.mbox'
            ini = time.time()
            subprocess.run([sys.executable, '-I', PY, g, '--origem', 'Teste', '--newsletter', '--meus', 'meu@example.com'], capture_output=True, check=True)
            print('Python, %d MB: %.0f s' % (alvo_mb, time.time() - ini))
            gp = le(glob.glob(q + '/CONTATOS-WAS-*')[0])
            pg = nav.new_page()             # página com relógio de verdade
            pg.goto('file://' + HTML)
            pg.set_input_files('#arq', g)
            pg.fill('#meus', 'meu@example.com')
            pg.fill('#lista input[type=text]', 'Teste'); pg.check('#lista input[type=checkbox]')
            pg.evaluate("window.maior=0;window.pausa=0;let a=performance.now();setInterval(()=>{const b=performance.now();window.pausa=Math.max(window.pausa,b-a);a=b;window.maior=Math.max(window.maior,performance.memory.usedJSHeapSize)},50)")
            ini = time.time()
            pg.click('#ler'); pg.wait_for_selector('#s3:not([hidden])', timeout=240000)
            print('Chrome, %d MB, %d contatos: %.0f s; memória JS máxima %d MB; maior pausa da tela %.1f s' % (
                alvo_mb, n, time.time() - ini, pg.evaluate('maior') / 1048576, pg.evaluate('pausa') / 1000))
            for k in gp:
                if pg.evaluate('k=>ultimo[k]', k) != gp[k]:
                    falhas.append('arquivo grande: %s difere' % k)
            os.remove(g)
        falhas.extend('erro na página: ' + e for e in erros)
        nav.close()
print('\nPasta do teste:', t)
print('FALHAS:\n' + '\n'.join(falhas) if falhas else 'TUDO CERTO')
sys.exit(bool(falhas))
