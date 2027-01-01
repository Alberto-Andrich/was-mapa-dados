#!/usr/bin/env python3
"""Gera abertura-{pt,en,es,fr}.html e .txt (e-mail da abertura). Mudou um texto? Mude aqui e rode: python3 gerar.py"""
import os
from html import escape as e
AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://www.worldadventuresociety.org'
IMG = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg'
MAPA, GUIAS, FOTO = '/world/adventure-map', '/guias-de-destino', '/world/one-photo-one-story'
ENDERECO = 'Rua Professor Estevão Pinto, 680 / 201-C, Serra, Belo Horizonte, MG, 30220-060, Brasil'
PAIS = {'pt': 'Brasil', 'en': 'Brazil', 'es': 'Brasil', 'fr': 'Brésil'}   # 29/12: antes, rodar o gerador punha Brasil no inglês e no francês

T = {
 'pt': dict(lang='pt-BR', base='', assunto='O novo portal da WAS está no ar',
  previa='Mapa da aventura, 500+ destinos e 500+ exploradores e aventureiros, em 4 idiomas.',
  ver='Ver no navegador', h1='O novo portal da WAS está no ar',
  p1='Você pediu o aviso, e o dia chegou: o novo portal da World Adventure Society abriu. É o nosso presente para fechar 10 anos de atividade.',
  alt='Mapa-múndi com os símbolos do Mapa da aventura', cred='Imagem: Mapa da aventura, World Adventure Society.',
  h2='O que você encontra',
  n=['destinos de aventura', 'exploradores e aventureiros', 'rotas e caminhos no mapa'],
  p2='E também reportagens, 500+ livros, 100 perrengues de viagem, 50 mistérios ainda sem resposta, galerias de fotos e filmes.',
  p3='Conteúdo próprio em 4 idiomas: inglês, português, espanhol e francês.',
  botao='Entrar no portal', h3='Três caminhos para começar',
  a=[('Mapa da aventura', 'Um mapa-múndi vivo para girar, aproximar e descobrir.'),
     ('Guias de destino', 'Parques, montanhas, mares e caminhos pelo mundo.'),
     ('Uma foto, uma história', 'Fotos de aventureiros e a história por trás de cada uma.')],
  seg='Antes de partir, confirme as condições com as autoridades e os guias locais. No caminho, respeite a natureza e quem vive ali.',
  fim='Boas aventuras,',
  porque='Você recebe este e-mail porque se inscreveu no site da WAS para receber o aviso do lançamento e as newsletters.',
  sair='Cancelar a inscrição'),
 'en': dict(lang='en', base='/en', assunto='The new WAS website is live',
  previa='The Adventure Map, 500+ destinations and 500+ explorers and adventurers, in 4 languages.',
  ver='View in browser', h1='The new WAS website is live',
  p1='You asked us to let you know, and the day has come: the new World Adventure Society website is open. It is our gift to mark 10 years of activity.',
  alt='World map with the symbols of the Adventure Map', cred='Image: Adventure Map, World Adventure Society.',
  h2='What you will find',
  n=['adventure destinations', 'explorers and adventurers', 'routes and trails on the map'],
  p2='Plus feature stories, 500+ books, 100 travel mishaps, 50 mysteries still unsolved, photo galleries and films.',
  p3='Original content in 4 languages: English, Portuguese, Spanish and French.',
  botao='Visit the website', h3='Three ways to start',
  a=[('The Adventure Map', 'A living world map to spin, zoom and discover.'),
     ('Destination guides', 'Parks, mountains, seas and trails around the world.'),
     ('One photo, one story', 'Photos by adventurers and the story behind each one.')],
  seg='Before you set off, check conditions with local authorities and guides. Along the way, respect nature and the people who live there.',
  fim='Happy adventures,',
  porque='You are receiving this e-mail because you signed up on the WAS website to receive the launch announcement and our newsletters.',
  sair='Unsubscribe'),
 'es': dict(lang='es', base='/es', assunto='El nuevo portal de la WAS ya está en línea',
  previa='Mapa de la aventura, 500+ destinos y 500+ exploradores y aventureros, en 4 idiomas.',
  ver='Ver en el navegador', h1='El nuevo portal de la WAS ya está en línea',
  p1='Nos pediste que te avisáramos y llegó el día: el nuevo portal de la World Adventure Society ya está abierto. Es nuestro regalo para cerrar 10 años de actividad.',
  alt='Mapamundi con los símbolos del Mapa de la aventura', cred='Imagen: Mapa de la aventura, World Adventure Society.',
  h2='Lo que vas a encontrar',
  n=['destinos de aventura', 'exploradores y aventureros', 'rutas y caminos en el mapa'],
  p2='Y también reportajes, 500+ libros, 100 percances de viaje, 50 misterios aún sin respuesta, galerías de fotos y películas.',
  p3='Contenido propio en 4 idiomas: inglés, portugués, español y francés.',
  botao='Entrar en el portal', h3='Tres caminos para empezar',
  a=[('Mapa de la aventura', 'Un mapamundi vivo para girar, acercar y descubrir.'),
     ('Guías de destino', 'Parques, montañas, mares y caminos de todo el mundo.'),
     ('Una foto, una historia', 'Fotos de aventureros y la historia que hay detrás de cada una.')],
  seg='Antes de partir, confirma las condiciones con las autoridades y los guías locales. En el camino, respeta la naturaleza y a quienes viven allí.',
  fim='Buenas aventuras,',
  porque='Recibes este correo porque te inscribiste en el sitio de la WAS para recibir el aviso del lanzamiento y los boletines.',
  sair='Cancelar la suscripción'),
 'fr': dict(lang='fr', base='/fr', assunto='Le nouveau portail de la WAS est en ligne',
  previa='La carte de l’aventure, 500+ destinations, 500+ explorateurs et aventuriers, en 4 langues.',
  ver='Voir dans le navigateur', h1='Le nouveau portail de la WAS est en ligne',
  p1='Vous nous aviez demandé de vous prévenir, et le jour est arrivé\u00a0: le nouveau portail de la World Adventure Society est ouvert. C’est notre cadeau pour clore 10 ans d’activité.',
  alt='Carte du monde avec les symboles de la carte de l’aventure', cred='Image\u00a0: Carte de l’aventure, World Adventure Society.',
  h2='Ce que vous y trouverez',
  n=['destinations d’aventure', 'explorateurs et aventuriers', 'itinéraires et sentiers sur la carte'],
  p2='Et aussi des reportages, 500+ livres, 100 mésaventures de voyage, 50 mystères toujours sans réponse, des galeries de photos et des films.',
  p3='Contenu original en 4 langues\u00a0: anglais, portugais, espagnol et français.',
  botao='Découvrir le portail', h3='Trois pistes pour commencer',
  a=[('La carte de l’aventure', 'Une carte du monde vivante à faire tourner, à agrandir et à explorer.'),
     ('Guides de destination', 'Parcs, montagnes, mers et sentiers du monde entier.'),
     ('Une photo, une histoire', 'Des photos d’aventuriers et l’histoire de chacune.')],
  seg='Avant de partir, vérifiez les conditions auprès des autorités et des guides locaux. En chemin, respectez la nature et ceux qui y vivent.',
  fim='Belles aventures,',
  porque='Vous recevez cet e-mail à la suite de votre inscription sur le site de la WAS, pour recevoir l’annonce du lancement et les newsletters.',
  sair='Se désinscrire'),
}
NUM = ['500+', '500+', '300+']   # 1/1/2027: 589 destinos; 497 grandes exploradores e 24 da WAS; 301 rotas
F = 'font-family:Arial,Helvetica,sans-serif;'

def html(t):
    b = SITE + t['base']
    nums = ''.join(f'''
              <td class="tx" width="33%" valign="top" align="center" style="{F}padding:0 4px;font-size:14px;line-height:19px;color:#333333;"><strong class="nu" style="font-size:28px;line-height:36px;color:#a80000;">{n}</strong><br>{e(x)}</td>''' for n, x in zip(NUM, t['n']))
    ata = ''.join(f'''
          <tr><td class="ln tx" style="{F}padding:14px 0;border-top:1px solid #dddddd;font-size:16px;line-height:24px;color:#333333;"><a class="lk" href="{b}{c}" style="color:#a80000;font-size:17px;font-weight:bold;text-decoration:underline;">{e(x)}</a><br>{e(y)}</td></tr>''' for (x, y), c in zip(t['a'], (MAPA, GUIAS, FOTO)))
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
  .nu, .lk {{ color: #ff9d94 !important; }}
  .pq {{ color: #b4bcc6 !important; }}
  .ln {{ border-color: #3a424d !important; }}
}}
</style>
</head>
<body class="bg" style="margin:0;padding:0;background-color:#f0efec;">
<table class="bg" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f0efec" style="background-color:#f0efec;">
<tr><td align="center" style="padding:16px 8px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table class="cx" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="max-width:600px;background-color:#ffffff;border-top:5px solid #b90000;">
  <tr><td class="pd" style="padding:18px 32px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
      <td class="h2" style="{F}font-size:15px;line-height:20px;font-weight:bold;color:#1a1d21;">World Adventure Society</td>
      <td align="right" style="{F}font-size:13px;line-height:20px;"><a class="pq" href="{{{{ mirror }}}}" style="color:#555555;text-decoration:underline;">{e(t['ver'])}</a></td>
    </tr></table>
  </td></tr>
  <tr><td class="pd" style="padding:22px 32px 20px;">
    <h1 class="h1" style="{F}margin:0 0 12px;font-size:29px;line-height:37px;font-weight:bold;color:#1a1d21;">{e(t['h1'])}</h1>
    <p class="tx" style="{F}margin:0;font-size:16px;line-height:25px;color:#333333;">{e(t['p1'])}</p>
  </td></tr>
  <tr><td bgcolor="#1d2a36" style="background-color:#1d2a36;"><img src="{IMG}" width="600" alt="{e(t['alt'])}" style="display:block;width:100%;max-width:600px;height:auto;border:0;{F}font-size:15px;line-height:24px;color:#ffffff;"></td></tr>
  <tr><td class="pd pq" style="{F}padding:6px 32px 0;font-size:12px;line-height:18px;color:#555555;">{e(t['cred'])}</td></tr>
  <tr><td class="pd" style="padding:24px 32px 0;">
    <h2 class="h2" style="{F}margin:0 0 14px;font-size:20px;line-height:27px;font-weight:bold;color:#1a1d21;">{e(t['h2'])}</h2>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{nums}
    </tr></table>
    <p class="tx" style="{F}margin:18px 0 0;font-size:16px;line-height:25px;color:#333333;">{e(t['p2'])}</p>
    <p class="tx" style="{F}margin:12px 0 0;font-size:16px;line-height:25px;font-weight:bold;color:#333333;">{e(t['p3'])}</p>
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
    <p class="ln tx" style="{F}margin:0;padding:16px 0 0;border-top:1px solid #dddddd;font-size:16px;line-height:25px;color:#333333;">{e(t['seg'])}</p>
    <p class="tx" style="{F}margin:18px 0 0;font-size:16px;line-height:25px;color:#333333;">{e(t['fim'])}<br><strong>World Adventure Society</strong></p>
  </td></tr>
</table>
<!--[if mso]></td></tr></table><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">
  <tr><td class="pd pq" align="center" style="{F}padding:18px 32px;font-size:13px;line-height:20px;color:#555555;">{e(t['porque'])}<br><br><a class="pq" href="{{{{ unsubscribe }}}}" style="color:#555555;text-decoration:underline;">{e(t['sair'])}</a><br><br>World Adventure Society<br>{ENDERECO}</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''

def txt(t):
    b = SITE + t['base']
    sep = '\u00a0: ' if t['lang'] == 'fr' else ': '
    linhas = [t['h1'].upper(), '', t['p1'], '', t['h2'].upper()]
    linhas += [f'- {n} {x}' for n, x in zip(NUM, t['n'])]
    linhas += ['', t['p2'], t['p3'], '', t['botao'] + sep, b, '', t['h3'].upper()]
    for (x, y), c in zip(t['a'], (MAPA, GUIAS, FOTO)): linhas += ['', x, y, b + c]
    linhas += ['', t['seg'], '', t['fim'], 'World Adventure Society', '', '---', t['porque'], '', t['sair'] + sep, '{{ unsubscribe }}', '', 'World Adventure Society', ENDERECO, '']
    return '\n'.join(l.rstrip() for l in linhas)

if __name__ == '__main__':
    for g, t in T.items():
        open(f'{AQUI}/abertura-{g}.html', 'w', encoding='utf-8').write(html(t).replace(ENDERECO, ENDERECO[:-6] + PAIS[g]))
        open(f'{AQUI}/abertura-{g}.txt', 'w', encoding='utf-8').write(txt(t).replace(ENDERECO, ENDERECO[:-6] + PAIS[g]))
        print(g, len(t['assunto']), len(t['previa']), t['assunto'], '|', t['previa'])
