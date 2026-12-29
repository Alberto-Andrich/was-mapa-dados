#!/usr/bin/env python3
"""Gera convite-{pt,en,fr,es}.html e .txt (convite aos Exploradores WAS) e previa-pt.html.
Mudou um texto? Mude aqui e rode: python3 gerar.py   (as imagens são feitas por imagens.py)"""
import base64, os
from html import escape
from urllib.parse import quote
from textos import T
AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = AQUI + '/v1-novos/newsletter/convite-1/'
IMG = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/newsletter/convite-1/'
REMETENTE = 'news@worldadventuresociety.org'   # o remetente "WAS Newsletter" da Brevo
CONVITE = '[LINK-DO-CONVITE]'                  # trocar pelo link público do convite completo
ENDERECO = 'Rua Professor Estevão Pinto, 680 / 201-C, Serra, Belo Horizonte, MG, 30220-060, Brasil'                 # o mesmo marcador do e-mail da abertura
F = 'font-family:Arial,Helvetica,sans-serif;'
G = "font-family:Georgia,'Times New Roman',Times,serif;font-weight:normal;"
P, V = '#0e0e10', '#b90000'                    # preto e vermelho
e = lambda s: escape(s, quote=False)
a = lambda s: escape(s, quote=True)
nome = lambda t: '{{ contact.FIRSTNAME|default:"%s" }}' % t['reserva']
mail = lambda t: f"mailto:{REMETENTE}?subject={quote(t['mail_assunto'])}&body={quote(t['mail_corpo'])}"

PARES = [('thor-heyerdahl', 'Thor Heyerdahl', 'beto-pandiani', 'Beto Pandiani'),
         ('roald-amundsen', 'Roald Amundsen', 'igor-bely', 'Igor Bely'),
         ('yuri-gagarin', 'Yuri Gagarin', 'marcos-palhares', 'Marcos Palhares')]

def img(arq, w, h, alt, fundo=P):
    return (f'<img src="{IMG}{arq}" width="{w}" height="{h}" alt="{a(alt)}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;'
            f'background-color:{fundo};{F}font-size:14px;line-height:20px;color:#ffffff;">')

def botao(t, extra=''):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0"{extra}><tr><td align="center" bgcolor="{V}" style="background-color:{V};border-radius:4px;mso-padding-alt:16px 32px;"><a class="bt" href="{a(mail(t))}" style="{F}display:inline-block;padding:17px 32px;font-size:18px;line-height:22px;font-weight:bold;color:#ffffff;text-decoration:none;border-radius:4px;">{e(t['botao'])}</a></td></tr></table>'''

def lista(t):
    s = ''
    for tit, txt, selo in t['itens']:
        sl = f'<span class="em" style="{F}font-size:12px;line-height:18px;font-weight:bold;color:#a80000;white-space:nowrap;">&nbsp;&nbsp;&nbsp;{e(selo)}</span>' if selo else ''
        s += f'''
      <tr><td class="ln" style="border-top:1px solid #dcdad5;padding:17px 0 16px;">
        <h3 class="h2" style="{G}margin:0 0 4px;font-size:21px;line-height:27px;color:#141416;">{e(tit)}{sl}</h3>
        <p class="tx" style="{F}margin:0;font-size:16px;line-height:25px;color:#3a3a3d;">{e(txt)}</p>
      </td></tr>'''
    return s

def par(t, i):
    f1, n1, f2, n2 = PARES[i]
    if i == 2: n1 = t.get('gagarin', n1)
    tit, txt = t['lacos'][i]
    foto = lambda f, n, pad: f'<td width="50%" valign="top" style="padding:{pad};">{img(f + ".jpg", 134, 168, n)}</td>'
    return f'''
  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:0 32px 34px;font-size:0;line-height:0;">
    <!--[if mso]><table role="presentation" width="536" cellpadding="0" cellspacing="0" border="0"><tr><td width="272" valign="top"><![endif]-->
    <div class="cl" style="display:inline-block;width:100%;max-width:272px;vertical-align:middle;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{foto(f1, n1, '0 2px 0 0')}{foto(f2, n2, '0 0 0 2px')}</tr></table>
    </div>
    <!--[if mso]></td><td width="264" valign="top"><![endif]-->
    <div class="cl ct" style="display:inline-block;width:100%;max-width:264px;vertical-align:middle;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td class="lt" style="padding:0 0 0 24px;">
        <h3 style="{G}margin:0 0 6px;font-size:23px;line-height:28px;color:#ffffff;">{e(tit)}</h3>
        <p style="{F}margin:0 0 8px;font-size:14px;line-height:20px;font-weight:bold;color:#ff9d94;">{e(n1)} {e(t['e'])} {e(n2)}</p>
        <p style="{F}margin:0;font-size:15px;line-height:23px;color:#d9d9dc;">{e(txt)}</p>
      </td></tr></table>
    </div>
    <!--[if mso]></td></tr></table><![endif]-->
  </td></tr>'''

def html(t):
    m0, m1, m2 = t['mapa']
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no,date=no,address=no,email=no,url=no">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>{e(t['assuntos'][0][0])}</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
:root {{ color-scheme: light dark; supported-color-schemes: light dark; }}
@media (max-width: 620px) {{
  .fo {{ padding: 0 !important; }}
  .pd {{ padding-left: 22px !important; padding-right: 22px !important; }}
  .cl {{ max-width: 100% !important; }}
  .cl img {{ max-width: 100% !important; }}
  .lt {{ padding: 16px 0 6px !important; }}
  .h1 {{ font-size: 30px !important; line-height: 37px !important; }}
  .hf {{ font-size: 30px !important; line-height: 37px !important; }}
  .bl {{ width: 100% !important; }}
  .bt {{ display: block !important; padding-left: 12px !important; padding-right: 12px !important; }}
}}
@media (max-width: 374px) {{
  .h1, .hf {{ font-size: 27px !important; line-height: 34px !important; }}
}}
@media (prefers-color-scheme: dark) {{
  .bg {{ background-color: #000000 !important; }}
  .cx {{ background-color: #1b1c20 !important; }}
  .cp {{ background-color: #282a30 !important; }}
  .tx {{ color: #dcdde0 !important; }}
  .h2 {{ color: #ffffff !important; }}
  .lk, .em {{ color: #ff9d94 !important; }}
  .pq {{ color: #b6b8bd !important; }}
  .ln {{ border-color: #3b3d43 !important; }}
}}
</style>
</head>
<body class="bg" style="margin:0;padding:0;background-color:#e9e7e2;">
<!-- PRÉVIA: a frase que aparece na caixa de entrada, ao lado do assunto -->
<div style="display:none;max-height:0;max-width:0;overflow:hidden;opacity:0;mso-hide:all;font-size:1px;line-height:1px;color:#e9e7e2;">{e(t['assuntos'][0][1])}{'&#847;&zwnj;&nbsp;' * 50}</div>
<table class="bg" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#e9e7e2" style="background-color:#e9e7e2;">
<tr><td class="fo" align="center" style="padding:20px 8px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table class="cx" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="max-width:600px;background-color:#ffffff;border-top:5px solid {V};">

  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:16px 32px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
      <td width="92" valign="middle"><img src="{IMG}logo-was.png" width="92" height="64" alt="World Adventure Society" style="display:block;border:0;{F}font-size:14px;line-height:18px;font-weight:bold;color:#ffffff;"></td>
      <td align="right" valign="middle" style="{F}font-size:13px;line-height:20px;"><a href="{{{{ mirror }}}}" style="color:#c9c9cd;text-decoration:underline;">{e(t['ver'])}</a></td>
    </tr></table>
  </td></tr>

  <tr><td bgcolor="{P}" style="background-color:{P};">{img('abertura-aconcagua.jpg', 600, 375, t['alt_abertura'])}</td></tr>
  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:6px 32px 38px;">
    <h1 class="h1" style="{G}margin:0;font-size:42px;line-height:49px;letter-spacing:-0.4px;color:#ffffff;">{e(t['h1'][0])}<br><span style="color:#b9b9be;">{e(t['h1'][1])}</span></h1>
    <p style="{F}margin:20px 0 0;font-size:12px;line-height:18px;color:#a3a3a9;">{e(t['cred_abertura'])}</p>
  </td></tr>

  <tr><td class="pd" style="padding:38px 32px 0;">
    <p class="h2" style="{G}margin:0 0 14px;font-size:23px;line-height:30px;color:#141416;">{e(t['ola'])} {nome(t)},</p>
    {''.join(f'<p class="tx" style="{F}margin:0 0 16px;font-size:17px;line-height:27px;color:#3a3a3d;">{e(x)}</p>' for x in t['carta'])}
  </td></tr>
  <tr><td class="pd" style="padding:10px 32px 44px;">
    {botao(t, ' class="bl"')}
    <p class="pq" style="{F}margin:12px 0 0;font-size:14px;line-height:21px;color:#5c5c61;">{e(t['dica'])}</p>
  </td></tr>

  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:44px 32px 40px;">
    <h2 style="{G}margin:0 0 14px;font-size:32px;line-height:38px;color:#ffffff;">{e(t['h_vale'])}</h2>
    <p style="{F}margin:0 0 26px;font-size:17px;line-height:27px;color:#d9d9dc;">{e(t['p_vale'])}</p>
    {''.join(f'<h3 style="{G}margin:0 0 4px;font-size:21px;line-height:27px;color:#ff9d94;">{e(x)}</h3><p style="{F}margin:0 0 20px;font-size:16px;line-height:25px;color:#d9d9dc;">{e(y)}</p>' for x, y in t['vale'])}
    <p style="{F}margin:8px 0 0;font-size:17px;line-height:27px;font-weight:bold;color:#ffffff;">{e(t['f_vale'])}</p>
  </td></tr>

  <tr><td class="pd" style="padding:44px 32px 40px;">
    <h2 class="h2" style="{G}margin:0 0 20px;font-size:32px;line-height:38px;color:#141416;">{e(t['h_seu'])}</h2>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{lista(t)}
    </table>
  </td></tr>

  <tr><td class="pd cp" bgcolor="#f3f1ec" style="background-color:#f3f1ec;padding:40px 32px 26px;">
    <h2 class="h2" style="{G}margin:0 0 14px;font-size:28px;line-height:35px;color:#141416;">{e(t['h_parte'])}</h2>
    {''.join(f'<p class="tx" style="{F}margin:0 0 16px;font-size:17px;line-height:27px;color:#3a3a3d;">{e(x)}</p>' for x in t['p_parte'])}
  </td></tr>

  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:44px 32px 28px;">
    <h2 style="{G}margin:0 0 14px;font-size:32px;line-height:38px;color:#ffffff;">{e(t['h_lacos'])}</h2>
    <p style="{F}margin:0;font-size:17px;line-height:27px;color:#d9d9dc;">{e(t['p_lacos'])}</p>
  </td></tr>{par(t, 0)}{par(t, 1)}{par(t, 2)}
  <tr><td bgcolor="{P}" style="background-color:{P};">{img('mapa-passagem-noroeste.jpg', 600, 200, t['alt_mapa'])}</td></tr>
  <tr><td class="pd" bgcolor="{P}" style="{F}background-color:{P};padding:16px 32px 34px;font-size:14px;line-height:22px;color:#d9d9dc;">{e(m0)} <strong style="color:#ff7a6e;">{e(m1[0])}</strong> {e(m1[1])} <strong style="color:#ffffff;">{e(m2[0])}</strong> {e(m2[1])}
    <p style="{F}margin:14px 0 0;font-size:12px;line-height:18px;color:#a3a3a9;">{e(t['cred_lacos'])}</p>
  </td></tr>

  <tr><td class="pd" style="padding:44px 32px 42px;">
    <h2 class="h2" style="{G}margin:0 0 12px;font-size:28px;line-height:35px;color:#141416;">{e(t['h_ferr'])}</h2>
    <p class="tx" style="{F}margin:0;font-size:17px;line-height:27px;color:#3a3a3d;">{e(t['p_ferr'])}</p>
  </td></tr>

  <tr><td class="pd" bgcolor="{V}" style="background-color:{V};padding:42px 32px 42px;">
    <h2 style="{G}margin:0 0 14px;font-size:32px;line-height:39px;color:#ffffff;">{e(t['h_cons'])}</h2>
    <p style="{F}margin:0;font-size:17px;line-height:27px;color:#ffffff;">{e(t['p_cons'])}</p>
  </td></tr>

  <tr><td class="pd" style="padding:42px 32px 44px;">
    <h2 class="h2" style="{G}margin:0 0 12px;font-size:28px;line-height:35px;color:#141416;">{e(t['h_dono'])}</h2>
    <p class="tx" style="{F}margin:0;font-size:17px;line-height:27px;color:#3a3a3d;">{e(t['p_dono'])}</p>
  </td></tr>

  <tr><td bgcolor="{P}" style="background-color:{P};">{img('fecho-la-payunia.jpg', 600, 385, t['alt_fecho'])}</td></tr>
  <tr><td class="pd" bgcolor="{P}" style="background-color:{P};padding:8px 32px 40px;">
    <p style="{G}margin:0 0 10px;font-size:20px;line-height:29px;color:#c9c9cd;">{e(t['fecho'][0])}</p>
    <p class="hf" style="{G}margin:0 0 28px;font-size:42px;line-height:49px;letter-spacing:-0.4px;color:#ffffff;">{e(t['fecho'][1])}</p>
    {botao(t, ' class="bl"')}
    <p style="{F}margin:20px 0 0;font-size:15px;line-height:22px;"><a href="{CONVITE}" style="color:#ffffff;text-decoration:underline;">{e(t['completo'])}</a></p>
    <p style="{F}margin:30px 0 0;padding:18px 0 0;border-top:1px solid #3b3d43;font-size:15px;line-height:23px;color:#d9d9dc;">{e(t['data'])}</p>
    <p style="{F}margin:16px 0 0;font-size:12px;line-height:18px;color:#a3a3a9;">{e(t['cred_fecho'])}</p>
  </td></tr>
</table>
<!--[if mso]></td></tr></table><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">
  <tr><td class="pd pq" align="center" style="{F}padding:22px 32px 26px;font-size:13px;line-height:20px;color:#55555a;">{e(t['porque'])}<br><br><a class="pq" href="{{{{ unsubscribe }}}}" style="color:#55555a;text-decoration:underline;">{e(t['sair'])}</a><br><br>World Adventure Society<br>{ENDERECO}</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
<!-- NÃO ENVIAR antes da aprovação do jurídico -->
</body>
</html>
'''

def txt(t):
    sep = '\u00a0: ' if t['lang'] == 'fr' else ': '
    m0, m1, m2 = t['mapa']
    l = [t['h1'][0].upper(), t['h1'][1], '', f"{t['ola']} {nome(t)},", '']
    for x in t['carta']: l += [x, '']
    chama = [t['botao'].upper(), f"{t['escreva']} {REMETENTE}", f"{t['assunto_txt']}{sep}{t['mail_assunto']}", '']
    l += chama + ['---', '', t['h_vale'].upper(), '', t['p_vale'], '']
    for x, y in t['vale']: l += [f"* {x}{sep}{y}", '']
    l += [t['f_vale'], '', '---', '', t['h_seu'].upper(), '']
    for tit, x, selo in t['itens']: l += [f"- {tit}{f' ({selo.lower()})' if selo else ''}", f'  {x}']
    l += ['', '---', '', t['h_parte'].upper(), '']
    for x in t['p_parte']: l += [x, '']
    l += ['---', '', t['h_lacos'].upper(), '', t['p_lacos'], '']
    for (tit, x), p in zip(t['lacos'], PARES): l += [f"{tit}{sep}{t.get('gagarin', p[1]) if p[1] == 'Yuri Gagarin' else p[1]} {t['e']} {p[3]}", x, '']
    l += ['---', '', t['h_ferr'].upper(), '', t['p_ferr'], '', t['h_cons'].upper(), '', t['p_cons'], '', t['h_dono'].upper(), '', t['p_dono'], '', '---', '', t['fecho'][0], t['fecho'][1], '']
    l += chama + [t['completo'] + sep, CONVITE, '', t['data'], '', '---', t['porque'], '', t['sair'] + sep, '{{ unsubscribe }}', '', 'World Adventure Society', ENDERECO, '']
    return '\n'.join(l)

def previa(h, t):
    """A mesma página com as imagens embutidas, só para mostrar. Não colar na Brevo."""
    for arq in os.listdir(PASTA):
        tipo = 'png' if arq.endswith('png') else 'jpeg'
        h = h.replace(IMG + arq, f'data:image/{tipo};base64,' + base64.b64encode(open(PASTA + arq, 'rb').read()).decode())
    return h.replace(nome(t), 'Marina').replace('{{ mirror }}', '#').replace('{{ unsubscribe }}', '#').replace(f'href="{CONVITE}"', 'href="#"')

if __name__ == '__main__':
    for g, t in T.items():
        h = html(t)
        open(f'{AQUI}/convite-{g}.html', 'w', encoding='utf-8').write(h)
        open(f'{AQUI}/convite-{g}.txt', 'w', encoding='utf-8').write(txt(t))
        if g == 'pt': open(f'{AQUI}/previa-pt.html', 'w', encoding='utf-8').write(previa(h, t))
        print(g, len(h.encode()) // 1024, 'KB')
        for s, p in t['assuntos']: print('  ', len(s), s, '|', len(p), p); assert len(s) <= 50
