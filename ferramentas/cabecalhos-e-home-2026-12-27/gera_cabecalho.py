"""Gera v1/site/cabecalho-{o-que-fazemos,was-lives}-1.0.0.css e o sobretítulo opcional. Uso: python3 -B ferramentas/cabecalhos-e-home-2026-12-27/gera_cabecalho.py
Depois de publicado: nunca regravar, mudar VER. Medidas: tela real de Mistérios a 1280 px (v1/teaser/telas-6/misterios-pt.webp) e dossies/ICONES-CABECALHO-2026-12-24.md."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
VER='1.0.0'; W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
K='html:not(#c1):not(#c2):not(#c3):not(#c4):not(#c5):not(#c6)'  # vence o tema automático e a regra do rodapé do site
S=K+' .home-section-default.pgs-sobre'; H=K+' h1.form-header.pgs-sobre'; C=K.replace('html','html[data-tema="claro"]',1)
P={'o-que-fazemos':('#was-verbos','.wv-abre','.wv-abre','o-que-fazemos-1.svg','O que fazemos (/about/what-we-do)',
     ['A WAS · Programas','The WAS · Programmes','La WAS · Programas','La WAS · Programmes']),
   'was-lives':('#was-lives',':is(.wlv-abre,.wlv-av)','.wlv-abre','waslives-1.svg','WAS Lives (/lives)',
     ['Acervo · Conversas de 2020','Archive · Conversations from 2020','Archivo · Conversaciones de 2020','Archives · Conversations de 2020'])}
def css(n):
    b,ab,_,ic,nome,_=P[n]; B=K+' '+b
    return f'''/* WAS cabeçalho padrão {VER} (27/12/2026): {nome} com o quadrado vermelho, o ícone e o título ao lado, como em Mistérios e Tribunal. Só CSS, só nesta página.
   Gerado por ferramentas/cabecalhos-e-home-2026-12-27/gera_cabecalho.py. Nunca editar: versão nova. Desfazer: tirar o <link> do head da página. */
{S}{{padding:0!important;margin-top:0!important}}
{H}{{box-sizing:border-box;display:flex;align-items:center;gap:56px;float:none;position:relative;width:100%;max-width:none;min-height:0;margin:0!important;padding:171px 32px 30px max(0px,(100% - 1440px)/2)!important;border:0;background:#000!important;color:#fff!important;font:700 52px/1.15 Montserrat,system-ui,sans-serif!important;letter-spacing:0;text-align:left!important;text-transform:none;overflow-wrap:anywhere}}
{H}::before{{content:"";flex:none;width:96px;height:96px;background:#b90000 url("{W}icones-cabecalho/{ic}") 50% 50%/62.5% 62.5% no-repeat}}
{C} h1.form-header.pgs-sobre{{background:#efece5!important;color:#1a1d21!important;border-bottom:1px solid #d9d4ca}}
/* o bloco antigo, já vazio, não guarda mais altura entre o título e o texto */
{S}:has({b})>.w-container{{display:none!important}}
{B}{{container-type:inline-size;padding-top:44px!important}}
/* a frase começa na mesma linha do título (152 px), até o texto da página chegar lá sozinho (1440 px) */
{B} {ab}{{box-sizing:border-box;max-width:940px!important;padding-left:max(0px,120px - max(0px,(100vw - 1200px)/2))!important;padding-left:max(0px,120px - max(0px,(100cqw - 1200px)/2))!important}}
@media(min-width:768px){{{B} {P[n][2]}{{font-size:23.4px!important;line-height:36px!important;font-weight:300!important}}}}
@media(max-width:991px){{{H}{{gap:30px;padding-top:140px!important;font-size:42px!important}}{H}::before{{width:66px;height:66px}}{B} {ab}{{padding-left:64px!important}}}}
/* celular: barra de 6 px, sem ícone, como no resto do portal; o título começa abaixo do logo, que vai até 147 px */
@media(max-width:767px){{{H}{{gap:14px;padding:158px 20px 22px 0!important;font-size:36px!important}}{H}::before{{align-self:stretch;width:6px;height:auto;min-height:44px;background-image:none}}{B}{{padding-top:30px!important}}{B} {ab}{{padding-left:0!important}}{K} .home-section-default.pgs-sobre>.sobre-bottom-menu-div{{box-sizing:border-box;max-width:100%;padding-left:20px;padding-right:20px}}}}
@media(max-width:479px){{{H}{{font-size:30px!important}}}}
'''
def sob():
    o=f'/* WAS cabeçalho, OPCIONAL {VER} (27/12/2026): linha pequena entre o título e a frase, como na reportagem do fim do mundo. Entra depois do cabecalho-*.css. Desfazer: tirar o <link>. */\n'
    for n in P:
        b,_,a,_,_,t=P[n]
        o+=f'{K} {b} {a}::before{{display:block;margin-bottom:14px;font:700 13px/1.4 Montserrat,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#ff6b61}}\n{C} {b} {a}::before{{color:#a3180f}}\n'
        for l,x in zip(('pt','en','es','fr'),t): o+=f'{K}:lang({l}) {b} {a}::before{{content:"{x}"}}\n'
    return o
for n in P: open(f'v1/site/cabecalho-{n}-{VER}.css','w').write(css(n))
open(f'v1/site/cabecalho-sobretitulo-{VER}.css','w').write(sob())
for n in list(P)+['sobretitulo']: f=f'v1/site/cabecalho-{n}-{VER}.css'; print(f,os.path.getsize(f))
