#!/usr/bin/env python3
"""Gera PEDIDOS-DE-IMAGEM.md: um texto pronto por emissora, com a lista dos títulos dela. Rodar depois de pagina/gera.py: python3 -B pedidos.py"""
import collections, html, os, re
D = os.path.dirname(os.path.abspath(__file__)); G = collections.OrderedDict(); T = 0
s = open(sorted(p for p in (os.path.join(D, 'pagina', x) for x in os.listdir(os.path.join(D, 'pagina'))) if re.search(r'corpo-[\d.]+-pt\.html$', p))[-1], encoding='utf8').read()
YT = {'our-planet': 'Nosso Planeta (Silverback Films para a Netflix)', 'human': 'HUMAN', 'earthrise': 'Earthrise', 'mbari-weird-and-wonderful': 'MBARI', 'mbari-octopus-garden': 'MBARI', 'usp-fascinio-do-universo': 'USP', 'usp-serra-do-imeri': 'USP', 'mosaic-of-life': 'Schmidt Ocean Institute'}
JUNTA = {'RTP Arquivos': 'RTP', 'RTP Play': 'RTP', 'TV Brasil': 'TV Brasil (EBC)', 'Sesc Digital': 'SescTV e Sesc Digital', 'SescTV': 'SescTV e Sesc Digital', 'Agência FAPESP': 'FAPESP', 'Pesquisa FAPESP': 'FAPESP', 'Señal Colombia': 'RTVCPlay e Señal Colombia', 'RTVCPlay': 'RTVCPlay e Señal Colombia'}
LIVRE = {'NASA+', 'National Park Service', 'USGS', 'NOAA Ocean Exploration', 'ESO', 'ESA/Hubble'}
for m in re.finditer(r'<article class="fv-c" id="([^"]+)".*?</article>', s, re.S):
    b = m[0]; g = lambda r: html.unescape((re.search(r, b, re.S) or [0, ''])[1]).replace('\u202f', ' '); f = g(r'Onde assistir</dt><dd>(.*?)</dd>'); T += 1
    f = YT.get(m[1], f) if f == 'YouTube' else JUNTA.get(f, f); G.setdefault(f, []).append((g(r'<i(?: lang="[^"]*")?>(.*?)</i>') or g(r'<h3>(.*?)</h3>'), g(r'<dt>Ano</dt><dd>(.*?)</dd>'), g(r'class="fv-as" href="([^"]+)"')))
# onde pedir; vazio = a busca não trouxe página segura. (língua, página, o que saber, frase só desta emissora)
O = {
 'RTP': ('pt', '[condições de licenciamento da RTP](https://arquivos.rtp.pt/wp-content/uploads/2017/02/condicoes_gerais.pdf) e [RTP Arquivos](https://arquivos.rtp.pt/)', 'O uso de imagens passa por licença. Perguntar se há custo.', 'Muitos destes programas contam viagens que ligam Portugal e o Brasil, e o nosso público é sobretudo brasileiro. Se houver custo de licença, digam-nos por favor o valor antes de qualquer passo.'),
 'NZ On Screen': ('en', '[Rights](https://nzonscreen.com/about/rights_clearance)', 'Os filmes têm donos próprios: pedir também o contato de cada um.', 'We know that NZ On Screen does not own most of these works. If you cannot give permission yourselves, could you pass this on, or tell us who holds the rights to each title?'),
 'TV Brasil (EBC)': ('pt', '[norma de cessão de acervo, NOR 503](https://www.ebc.com.br/sites/_institucional/files/atoms/files/nor_503_-_norma_de_consulta_e_cessao_de_acervo_da_ebc_-_direx_no_31_de_28.03.2024.pdf)', 'Há um caminho formal para o público. Ler a norma antes de enviar.', 'Vimos que a EBC tem norma própria para a cessão de acervo ao público (NOR 503). Se este pedido precisar de formulário, digam qual e nós preenchemos.'),
 'Patagonia': ('en', '[Press inquiries](https://www.patagoniaworks.com/pressinquiries)', 'Canal de imprensa: apresentar a WAS como portal editorial. Conferir se a página aceita este tipo de pedido.', 'On our page these films are clearly labelled as brand films, next to the title. The stills would be used for editorial purposes only, never as advertising.'),
 'Red Bull TV': ('en', '[Red Bull Content Pool](https://redbullmediahouse.com/en/red-bull-content-pool)', 'Banco com conteúdo sem custo para uso editorial e de notícias. Procurar cada filme lá antes de enviar.', 'If stills from these films are already in the Red Bull Content Pool, please point us to them and confirm that a page like ours counts as editorial use. On our page the films are clearly labelled as brand films.'),
 'HHMI BioInteractive': ('en', '[Terms of Use](https://www.hhmi.org/node/2736)', 'A licença muda por recurso: conferir a de cada filme.', 'Some of your resources carry their own licence. If the stills from these films are already covered by one, a short confirmation is all we need.'),
 'Fiocruz': ('pt', '[VideoSaúde Distribuidora](https://www.icict.fiocruz.br/print/601)', 'Exige autorização expressa da VideoSaúde.', 'O pedido vale para os títulos da VideoSaúde Distribuidora. Se algum depender da equipe do filme, agradecemos a indicação.'),
 'Itaú Cultural Play': ('pt', '[termos do Itaú Cultural](https://www.itaucultural.org.br/arquivos/instituto-itau-cultural-termos-e-politica.pdf), com contato no site', 'Os direitos podem ser de cada direção.', 'Se os direitos forem da direção ou da produtora de cada filme, agradecemos que encaminhem o pedido ou nos indiquem o contato.'),
 'SescTV e Sesc Digital': ('pt', '[SescTV](https://sesctv.org.br/)', 'Página de direitos não achada.', ''),
 'Canal-U': ('en', '', 'Pedir ao produtor citado em cada vídeo.', 'If the rights belong to the university or research body that made each film, please tell us whom to ask.'),
 'FAPESP': ('pt', '[Agência FAPESP](https://agencia.fapesp.br/30159) e [Pesquisa FAPESP](https://revistapesquisa.fapesp.br/republicacao/)', 'O texto pode ser republicado; foto e vídeo pedem autorização à parte.', 'Lemos a política de republicação. Como ela trata fotos e vídeos à parte, preferimos perguntar.'),
 'RTVCPlay e Señal Colombia': ('en', '', '', ''),
 'Royal Institution': ('en', '[Copyright](https://www.rigb.org/copyright)', 'Republicar sem permissão não pode. As palestras antigas podem envolver a BBC.', 'We understand that the older lectures may also involve the BBC. If so, please tell us whom to ask.'),
 'WHOI': ('en', '[Copyright & Image Licensing](https://www.whoi.edu/press-room/copyright-image-licensing/)', 'Usar o formulário deles; só vale com resposta por escrito.', ''),
 'ESA': ('en', '[Terms and conditions](https://www.esa.int/ESA_Multimedia/Terms_and_Conditions)', 'Uso editorial e educativo permitido com crédito, salvo imagem de terceiro. Talvez baste confirmar.', 'Your terms allow informational and educational use with credit. We would like to confirm that this covers one still from each of these videos and that no third-party rights apply.'),
 'CERN': ('en', '[Terms of Use for CERN Audiovisual Media](https://copyright.web.cern.ch/)', 'Uso educativo e informativo sem custo, com crédito. Talvez baste confirmar.', 'Your terms allow educational and informational use with credit to CERN. We would like to confirm that this covers one still from each of these films.'),
 'MBARI': ('en', '[Requesting video and images](https://www.mbari.org/requesting_video_and_images/)', 'Só pelo formulário deles.', ''),
 'Schmidt Ocean Institute': ('en', '[Image requests](https://schmidtocean.org/?p=42891)', 'Licença CC BY-NC-SA: só sem fim comercial. "A Mosaic of Life" está no YouTube: conferir se o canal é o deles.', 'We read that your media is shared under CC BY-NC-SA 4.0. Please confirm that a free page like ours fits those terms.'),
 'Inrap': ('en', '[Contact](https://inrap.fr/contact)', '', ''),
 'USP': ('pt', '', 'Pedir ao canal que publicou cada vídeo.', ''),
 'TV Senado': ('pt', '[Política de uso](https://www12.senado.leg.br/assessoria-de-imprensa/politica-de-uso)', 'Crédito obrigatório, manter a marca, consultar antes de tirar trecho.', 'Lemos a política de uso: daremos o crédito à TV Senado e manteremos a marca na imagem. Perguntamos antes porque o programa pode ter imagens de terceiros.'),
 'Cornell Lab of Ornithology': ('en', '[Web credits](https://www.birdsofparadiseproject.org/web-credits/)', 'As gravações ficam na Macaulay Library.', ''),
}
def pt(l, x):
    u = len(l) == 1
    return f'''Assunto: autorização para usar {"uma imagem do filme" if u else "uma imagem de cada filme"}, com crédito e link

Olá, tudo bem?

A World Adventure Society mantém uma página gratuita que indica filmes, séries e vídeos de aventura, exploração e história natural. Cada cartão leva o visitante para assistir no site ou canal de vocês. Não copiamos nem hospedamos o vídeo.

{"Um título de vocês está" if u else f"{len(l)} títulos de vocês estão"} na página (lista abaixo). Pedimos autorização para mostrar no cartão uma imagem parada {"dele" if u else "de cada um"}: uma tela do próprio filme ou uma foto de divulgação da época, em tamanho pequeno, com o crédito que vocês indicarem e o link para a página de vocês.

O uso é só nessa página, sem fim comercial. Tiramos a imagem do ar quando vocês pedirem.{chr(10) + chr(10) + x if x else ""}

Se concordarem, digam por favor qual imagem usar e como escrever o crédito.

A página: https://www.worldadventuresociety.org/content/film-library

{"Título" if u else "Títulos"}:'''
def en(l, x):
    u = len(l) == 1
    return f'''Subject: permission to use one still from {"your film" if u else "each film"}, with credit and link

Hello,

The World Adventure Society runs a free page that recommends films, series and videos about adventure, exploration and natural history. Each card sends the visitor to watch on your own site or channel. We do not copy or host the video.

{"One of your titles is" if u else f"{len(l)} of your titles are"} on the page (listed below). May we show one still image {"from it" if u else "from each"} on its card? It could be a frame from the film itself or a publicity photo from the time, shown at small size, with the credit you prefer and a link to your page.

We would use it only on that page, not commercially, and we would remove it whenever you ask.{chr(10) + chr(10) + x if x else ""}

If you agree, please tell us which image to use and how to word the credit.

The page: https://www.worldadventuresociety.org/en/content/film-library

{"Title" if u else "Titles"}:'''
ord_ = sorted((k for k in G if k not in LIVRE), key=lambda k: (-len(G[k]), k.lower())); q = [f'''# Pedidos de imagem (28/12/2026)
Para mostrar no cartão uma tela do próprio filme, com autorização. O Alberto aprovou fazer os pedidos. **Nada foi enviado por aqui.** Cada texto está pronto para colar no formulário ou contato da página oficial; falta só a assinatura de quem envia. Este arquivo é público: não pôr aqui e-mail, telefone nem nome de contato.

- São {len(ord_)} pedidos, para {sum(len(G[k]) for k in ord_)} dos {T} títulos. Começar pelos cinco primeiros.
- A tela do próprio filme também resolve a época: filme antigo aparece com a cara dele.
- As páginas de contato vieram de busca em 28/12/2026 e não foram abertas uma a uma. Onde está "a achar", a busca não trouxe página segura.
- "Sem fim comercial" precisa ser verdade. Se a página tiver anúncio ou venda, mudar o texto antes de enviar.
- Só trocar a imagem com o "sim" por escrito, guardado fora do repositório.
- Não precisam de pedido, com crédito: {", ".join(f"{k} ({len(G[k])})" for k in sorted(LIVRE) if k in G)}. Conferir se a legenda não aponta foto de terceiro.
- Este arquivo sai de `pedidos.py`. Corrigir lá e gerar de novo.

| Nº | Para quem | Títulos | Língua | Onde pedir |
|---|---|---|---|---|''']
for n, k in enumerate(ord_, 1): o = O.get(k, ('en', '', '', '')); q.append(f'| {n} | {k} | {len(G[k])} | {"português" if o[0] == "pt" else "inglês"} | {o[1] or "a achar"} |')
for n, k in enumerate(ord_, 1):
    l = G[k]; o = O.get(k, ('en', '', '', '')); q.append(f'\n## {n}. {k}\nOnde pedir: {o[1] or "a achar"}.' + (f' {o[2]}' if o[2] else '') + '\n\n```text\n' + (pt if o[0] == 'pt' else en)(l, o[3]) + '\n' + '\n'.join(f'- {a}{f" ({y})" if y and re.fullmatch(r"[0-9]{4}", y) else ""}: {u}' for a, y, u in l) + '\n```')
t = '\n'.join(q) + '\n'; assert not re.search('[—–]', t.replace(''.join(a for l in G.values() for a, _, _ in l), '')) or print('ver travessão'); assert '<' not in t and not re.search(r'[\w.]+@[\w.]+', t)
open(os.path.join(D, 'PEDIDOS-DE-IMAGEM.md'), 'w', encoding='utf8').write(t); print(len(ord_), 'pedidos;', sum(len(G[k]) for k in ord_), 'títulos;', T, 'no total;', len(t) // 1024, 'KB')
