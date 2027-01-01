#!/usr/bin/env python3
"""Gera o e-mail de boas-vindas da newsletter: boas-vindas-{pt,en,es,fr}.html e .txt (nesta pasta) e worker/boas-vindas-html.js.
Mudou um texto? Mude aqui e rode: python3 gerar.py . Visual igual ao de ferramentas/brevo-2026-12-26/modelo.
{{ saudacao }} e {{ sair }} são trocados pelo Worker antes de a Brevo receber; não apagar."""
import json, os
from html import escape as e
AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://www.worldadventuresociety.org'
IMG = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg'
CAMINHOS = ('/world/adventure-map', '/guias-de-destino', '/world/one-photo-one-story')
ENDERECO = 'Rua Professor Estevão Pinto, 680 / 201-C, Serra, Belo Horizonte, MG, 30220-060, '
N = '\u00a0'
T = {
 'pt': dict(lang='pt-BR', base='', pais='Brasil', assunto='Boas-vindas à newsletter da WAS',
  previa='A sua inscrição está registrada. Veja três caminhos para começar.',
  ola='Olá, %!', oi='Olá!', h1='Que bom ter você nesta aventura',
  p1='Obrigado por se inscrever na newsletter da World Adventure Society. A sua inscrição está registrada, e as nossas mensagens vão chegar em',
  lingua='português', troca='Prefere outra língua? Inscreva-se de novo com este mesmo e-mail e escolha a sua:', trocal='página de inscrição',
  alt='Mapa-múndi com os símbolos do Mapa da aventura', cred='Imagem: Mapa da aventura, World Adventure Society.',
  h2='O que você vai receber', p2='Novidades do portal: destinos de aventura, exploradores e as suas histórias, reportagens, fotos, livros e filmes. E as notícias da própria WAS.',
  botao='Entrar no portal', h3='Três caminhos para começar',
  a=[('Mapa da aventura', 'Um mapa-múndi vivo para girar, aproximar e descobrir.'), ('Guias de destino', 'Parques, montanhas, mares e caminhos pelo mundo.'), ('Uma foto, uma história', 'Fotos de aventureiros e a história por trás de cada uma.')],
  fim='Boas aventuras,', porque='Você recebe este e-mail porque este endereço foi inscrito na newsletter em worldadventuresociety.org. Não foi você? Cancele aqui embaixo e não escrevemos mais.',
  sair='Cancelar a inscrição', priv='Política de Privacidade'),
 'en': dict(lang='en', base='/en', pais='Brazil', assunto='Welcome to the WAS newsletter',
  previa='Your subscription is registered. Here are three ways to start.',
  ola='Hello, %!', oi='Hello!', h1='Great to have you on this adventure',
  p1='Thank you for subscribing to the World Adventure Society newsletter. Your subscription is registered, and our messages will reach you in',
  lingua='English', troca='Prefer another language? Sign up again with this same email address and choose yours:', trocal='sign-up page',
  alt='World map with the symbols of the Adventure Map', cred='Image: Adventure Map, World Adventure Society.',
  h2='What you will receive', p2='News from the website: adventure destinations, explorers and their stories, features, photos, books and films. And news from the WAS itself.',
  botao='Visit the website', h3='Three ways to start',
  a=[('The Adventure Map', 'A living world map to spin, zoom and discover.'), ('Destination guides', 'Parks, mountains, seas and trails around the world.'), ('One photo, one story', 'Photos by adventurers and the story behind each one.')],
  fim='Happy adventures,', porque='You are receiving this email because this address was signed up for the newsletter at worldadventuresociety.org. Wasn’t it you? Unsubscribe below and we will not write again.',
  sair='Unsubscribe', priv='Privacy Policy'),
 'es': dict(lang='es', base='/es', pais='Brasil', assunto='Te damos la bienvenida al boletín de la WAS',
  previa='Tu suscripción está registrada. Aquí tienes tres caminos para empezar.',
  ola='¡Hola, %!', oi='¡Hola!', h1='Qué alegría tenerte en esta aventura',
  p1='Gracias por suscribirte al boletín de la World Adventure Society. Tu suscripción está registrada y nuestros mensajes te llegarán en',
  lingua='español', troca='¿Prefieres otro idioma? Inscríbete de nuevo con este mismo correo y elige el tuyo:', trocal='página de inscripción',
  alt='Mapamundi con los símbolos del Mapa de la aventura', cred='Imagen: Mapa de la aventura, World Adventure Society.',
  h2='Lo que vas a recibir', p2='Novedades del portal: destinos de aventura, exploradores y sus historias, reportajes, fotos, libros y películas. Y las noticias de la propia WAS.',
  botao='Entrar en el portal', h3='Tres caminos para empezar',
  a=[('Mapa de la aventura', 'Un mapamundi vivo para girar, acercar y descubrir.'), ('Guías de destino', 'Parques, montañas, mares y caminos de todo el mundo.'), ('Una foto, una historia', 'Fotos de aventureros y la historia que hay detrás de cada una.')],
  fim='Buenas aventuras,', porque='Recibes este correo porque esta dirección se inscribió en el boletín en worldadventuresociety.org. ¿No fuiste tú? Cancela aquí abajo y no te escribiremos más.',
  sair='Cancelar la suscripción', priv='Política de Privacidad'),
 'fr': dict(lang='fr', base='/fr', pais='Brésil', assunto='Bienvenue dans la newsletter de la WAS',
  previa='Votre inscription est enregistrée. Voici trois pistes pour commencer.',
  ola=f'Bonjour %{N}!', oi=f'Bonjour{N}!', h1='Quelle joie de vous compter dans l’aventure',
  p1='Merci de vous être inscrit à la newsletter de la World Adventure Society. Votre inscription est enregistrée, et nos messages vous parviendront en',
  lingua='français', troca=f'Vous préférez une autre langue{N}? Inscrivez-vous à nouveau avec cette même adresse et choisissez la vôtre{N}:', trocal='page d’inscription',
  alt='Carte du monde avec les symboles de la carte de l’aventure', cred=f'Image{N}: Carte de l’aventure, World Adventure Society.',
  h2='Ce que vous recevrez', p2=f'Les nouveautés du portail{N}: destinations d’aventure, explorateurs et leurs histoires, reportages, photos, livres et films. Et les nouvelles de la WAS elle-même.',
  botao='Découvrir le portail', h3='Trois pistes pour commencer',
  a=[('La carte de l’aventure', 'Une carte du monde vivante à faire tourner, à agrandir et à explorer.'), ('Guides de destination', 'Parcs, montagnes, mers et sentiers du monde entier.'), ('Une photo, une histoire', 'Des photos d’aventuriers et l’histoire de chacune.')],
  fim='Belles aventures,', porque=f'Vous recevez cet e-mail parce que cette adresse a été inscrite à la newsletter sur worldadventuresociety.org. Ce n’était pas vous{N}? Désinscrivez-vous ci-dessous et nous ne vous écrirons plus.',
  sair='Se désinscrire', priv='Politique de confidentialité'),
}
T['fr']['p1'] = T['fr']['p1'].replace('Merci de vous être inscrit à', 'Merci pour votre inscription à')   # sem marcar masculino ou feminino
F = 'font-family:Arial,Helvetica,sans-serif;'

def html(t):
    b = SITE + t['base']
    ata = ''.join(f'''
          <tr><td class="ln tx" style="{F}padding:14px 0;border-top:1px solid #dddddd;font-size:16px;line-height:24px;color:#333333;"><a class="lk" href="{b}{c}" style="color:#a80000;font-size:17px;font-weight:bold;text-decoration:underline;">{e(x)}</a><br>{e(y)}</td></tr>''' for (x, y), c in zip(t['a'], CAMINHOS))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>{e(t['assunto'])}</title>
<style>
:root {{ color-scheme: light dark; supported-color-schemes: light dark; }}
@media (max-width: 620px) {{
  .pd {{ padding-left: 20px !important; padding-right: 20px !important; }}
  .h1 {{ font-size: 25px !important; line-height: 32px !important; }}
}}
@media (prefers-color-scheme: dark) {{
  .bg {{ background-color: #0b0e12 !important; }}
  .cx {{ background-color: #161b22 !important; }}
  .tx {{ color: #dfe3e8 !important; }}
  .h1, .h2 {{ color: #ffffff !important; }}
  .lk {{ color: #ff9d94 !important; }}
  .pq {{ color: #b4bcc6 !important; }}
  .ln {{ border-color: #3a424d !important; }}
}}
</style>
</head>
<body class="bg" style="margin:0;padding:0;background-color:#f0efec;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;">{e(t['previa'])}{'&#8199;&#65279;&#847; ' * 40}</div>
<table class="bg" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f0efec" style="background-color:#f0efec;">
<tr><td align="center" style="padding:16px 8px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table class="cx" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="max-width:600px;background-color:#ffffff;border-top:5px solid #b90000;">
  <tr><td class="pd h2" style="{F}padding:18px 32px 0;font-size:15px;line-height:20px;font-weight:bold;color:#1a1d21;">World Adventure Society</td></tr>
  <tr><td class="pd" style="padding:22px 32px 20px;">
    <h1 class="h1" style="{F}margin:0 0 12px;font-size:29px;line-height:37px;font-weight:bold;color:#1a1d21;">{e(t['h1'])}</h1>
    <p class="tx" style="{F}margin:0 0 12px;font-size:16px;line-height:25px;color:#333333;">{{{{ saudacao }}}}</p>
    <p class="tx" style="{F}margin:0;font-size:16px;line-height:25px;color:#333333;">{e(t['p1'])} <strong>{t['lingua']}</strong>.</p>
  </td></tr>
  <tr><td bgcolor="#1d2a36" style="background-color:#1d2a36;"><img src="{IMG}" width="600" alt="{e(t['alt'])}" style="display:block;width:100%;max-width:600px;height:auto;border:0;{F}font-size:15px;line-height:24px;color:#ffffff;"></td></tr>
  <tr><td class="pd pq" style="{F}padding:6px 32px 0;font-size:12px;line-height:18px;color:#555555;">{e(t['cred'])}</td></tr>
  <tr><td class="pd" style="padding:24px 32px 0;">
    <h2 class="h2" style="{F}margin:0 0 10px;font-size:20px;line-height:27px;font-weight:bold;color:#1a1d21;">{e(t['h2'])}</h2>
    <p class="tx" style="{F}margin:0;font-size:16px;line-height:25px;color:#333333;">{e(t['p2'])}</p>
  </td></tr>
  <tr><td class="pd" align="center" style="padding:26px 32px 30px;">
    <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="#b90000" style="background-color:#b90000;border-radius:4px;"><a href="{b}" style="{F}display:inline-block;padding:15px 34px;font-size:18px;line-height:22px;font-weight:bold;color:#ffffff;text-decoration:none;border-radius:4px;">{e(t['botao'])}</a></td></tr></table>
  </td></tr>
  <tr><td class="pd" style="padding:0 32px;">
    <h2 class="h2" style="{F}margin:0 0 12px;font-size:20px;line-height:27px;font-weight:bold;color:#1a1d21;">{e(t['h3'])}</h2>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{ata}
    </table>
  </td></tr>
  <tr><td class="pd" style="padding:0 32px 26px;">
    <p class="ln tx" style="{F}margin:0;padding:16px 0 0;border-top:1px solid #dddddd;font-size:16px;line-height:25px;color:#333333;">{e(t['fim'])}<br><strong>World Adventure Society</strong></p>
  </td></tr>
</table>
<!--[if mso]></td></tr></table><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">
  <tr><td class="pd pq" align="center" style="{F}padding:18px 32px;font-size:13px;line-height:20px;color:#555555;">{e(t['porque'])}<br><br><a class="pq" href="{{{{ sair }}}}" style="color:#555555;text-decoration:underline;">{e(t['sair'])}</a> · <a class="pq" href="{b}/about/privacy" style="color:#555555;text-decoration:underline;">{e(t['priv'])}</a><br><br>{e(t['troca'])} <a class="pq" href="{b}/contact/mailing-list" style="color:#555555;text-decoration:underline;">{e(t['trocal'])}</a>.<br><br>World Adventure Society<br>{ENDERECO}{t['pais']}</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''

def txt(t):
    b = SITE + t['base']; sep = N + ':' if t['lang'] == 'fr' else ':'
    l = [t['h1'].upper(), '', '{{ saudacao }}', '', f"{t['p1']} {t['lingua']}.", '', t['h2'].upper(), t['p2'], '', t['botao'] + sep, b, '', t['h3'].upper()]
    for (x, y), c in zip(t['a'], CAMINHOS): l += ['', x, y, b + c]
    l += ['', t['fim'], 'World Adventure Society', '', '---', t['porque'], '', t['sair'] + sep, '{{ sair }}', '', t['priv'] + sep, b + '/about/privacy', '', t['troca'], b + '/contact/mailing-list', '', 'World Adventure Society', ENDERECO + t['pais'], '']
    return '\n'.join(l)

if __name__ == '__main__':
    o = {}
    for g, t in T.items():
        for ext, c in (('html', html(t)), ('txt', txt(t))): open(f'{AQUI}/boas-vindas-{g}.{ext}', 'w', encoding='utf-8').write(c)
        o[g.upper()] = dict(assunto=t['assunto'], previa=t['previa'], ola=t['ola'], oi=t['oi'], html=html(t), txt=txt(t)); print(g, '|', t['assunto'], '|', t['previa'])
    open(f'{AQUI}/../../worker/boas-vindas-html.js', 'w', encoding='utf-8').write('// Gerado por ferramentas/boas-vindas-2027-01-01/gerar.py. Não mudar à mão.\nexport default ' + json.dumps(o, ensure_ascii=False) + ';\n')
