#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extrai contatos de avisos de inscrição guardados no Mail do Mac (.mbox ou .eml).

NÃO USA A REDE. Nada sai deste computador: o programa só lê os arquivos
indicados e escreve uma pasta nova ao lado do primeiro. Não altera nem apaga
nada. Só biblioteca padrão; funciona do Python 3.9 em diante.

Uso:
    python3 extrai_contatos.py "Inscricoes.mbox" [outro.mbox] [mensagem.eml]
    (sem nada depois do nome, ele pergunta)

Opções, para não responder a perguntas:
    --origem TEXTO     a mesma origem para todos os arquivos
    --newsletter       todos os arquivos são só de inscrições na newsletter
    --meus a@x,b@y     outros endereços seus, que nunca são contatos

As regras são as mesmas de contatos.html. Mudou aqui, mude lá e rode os testes.
Nunca guarde os resultados no repositório do site: ele é público.
"""
import argparse
import base64
import binascii
import csv
import datetime
import html
import io
import os
import re
import shlex
import sys
import unicodedata
from email.parser import BytesParser

LIMITE_MENSAGEM = 3 * 1024 * 1024   # de cada mensagem, lê só o começo (o resto é anexo)
LIMITE_TEXTO = 200000

# ---------------------------------------------------------------- texto

def fold(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if not 0x300 <= ord(c) <= 0x36f).lower()


def chave(s):
    return re.sub(r'[^a-z]', '', fold(s))


def decodifica(b, charset):
    cs = (charset or '').strip().strip('"\'').lower()
    if cs in ('', 'us-ascii', 'ascii', 'iso-8859-1', 'latin1', 'latin-1', 'utf-8', 'utf8',
              'windows-1252', 'cp1252', 'unknown-8bit', '8bit'):
        try:
            return b.decode('utf-8')
        except UnicodeDecodeError:
            return b.decode('cp1252', 'replace')
    try:
        return b.decode(cs, 'replace')
    except LookupError:
        try:
            return b.decode('utf-8')
        except UnicodeDecodeError:
            return b.decode('cp1252', 'replace')


PALAVRA = re.compile(r'=\?([^?\s]+)\?([bBqQ])\?([^?]*)\?=')


def solta_b64(s):
    s = re.sub(r'[^A-Za-z0-9+/]', '', s)
    if len(s) % 4 == 1:
        s = s[:-1]
    try:
        return base64.b64decode(s + '=' * (-len(s) % 4))
    except (binascii.Error, ValueError):
        return b''


def solta_q(s):
    b = s.replace('_', ' ').encode('latin-1', 'replace')
    return re.sub(rb'=([0-9A-Fa-f]{2})', lambda m: bytes([int(m.group(1), 16)]), b)


def cabecalho(msg, nome):
    """Valor de um cabeçalho, com acentos resolvidos (RFC 2047 e bytes soltos)."""
    bruto = None
    for k, v in msg.raw_items():
        if k.lower() == nome:
            bruto = str(v)
            break
    if bruto is None:
        return ''
    bruto = decodifica(bruto.encode('utf-8', 'surrogateescape'), '')
    bruto = re.sub(r'\r?\n[ \t]*', ' ', bruto)
    bruto = re.sub(r'(\?=)\s+(=\?)', r'\1\2', bruto)
    saida, pos, juntos, cs_ant = [], 0, b'', None
    for m in PALAVRA.finditer(bruto):
        cs = m.group(1).split('*')[0].lower()
        dado = solta_b64(m.group(3)) if m.group(2) in 'bB' else solta_q(m.group(3))
        if cs_ant is not None and (m.start() != pos or cs != cs_ant):
            saida.append(decodifica(juntos, cs_ant))
            juntos, cs_ant = b'', None
        saida.append(bruto[pos:m.start()])
        juntos += dado
        cs_ant = cs
        pos = m.end()
    if cs_ant is not None:
        saida.append(decodifica(juntos, cs_ant))
    saida.append(bruto[pos:])
    return re.sub(r'\s+', ' ', ''.join(saida)).strip()


def de_html(h):
    h = re.sub(r'(?s)<!--.*?-->', ' ', h)
    h = re.sub(r'(?is)<(style|script|head|title)\b.*?</\1\s*>', ' ', h)
    h = re.sub(r'\s+', ' ', h)
    h = re.sub(r'(?i)<br\b[^>]*>|</?(p|div|tr|li|ul|ol|h[1-6]|table|dt|dd|dl|blockquote|section)\b[^>]*>', '\n', h)
    h = re.sub(r'(?i)</t[dh]\s*>', '\t', h)
    h = re.sub(r'<[^>]*>', '', h)
    return html.unescape(h)


def limpa(t):
    t = t[:LIMITE_TEXTO].replace('\r\n', '\n').replace('\r', '\n').replace('\u00a0', ' ')
    return re.sub('[\u200b-\u200d\ufeff\u00ad*]', '', t)


# ---------------------------------------------------------------- endereços

EMAIL = re.compile(r'(?:^|[\s<>"\'(\[,;:=/|])([A-Za-z0-9_][A-Za-z0-9._%+-]*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,24})(?![A-Za-z0-9@-])')
MAQUINA = re.compile(r'^(no[._-]?reply|nao[._-]?responda|do[._-]?not[._-]?reply|mailer-daemon|postmaster|wordpress|webmaster|bounces?|notifications?|notificac(ao|oes)|root|www-data)([._+-]|@)')
SERVICO = re.compile(r'@([a-z0-9-]+\.)*(webflow|webflowmail|formspree|jotform|typeform|wufoo|mailchimp|mcsv|mailchimpapp|wixforms|wix|squarespace|formsubmit|getform|locaweb|hostinger|hostgator|brevo|sendinblue|wordpress)\.(com|io|co|net|org)(\.br)?$')
GERAL = re.compile(r'^(info|contato|contact|contacto|atendimento|comercial|vendas|sales|admin|suporte|support|hello|office|secretaria|imprensa)@')
DA_WAS = re.compile(r'@([a-z0-9-]+\.)*(worldadventuresociety|wasbooks)\.')


def enderecos(t):
    return [m.group(1).lower() for m in EMAIL.finditer(t)]


class Filtro:
    def __init__(self, meus):
        self.meus = set(meus)

    def meu(self, e):
        return bool(DA_WAS.search(e)) or e in self.meus

    def serve(self, e, destinos=()):
        return not (self.meu(e) or MAQUINA.search(e) or SERVICO.search(e) or e in destinos)


# ---------------------------------------------------------------- formulário

def conj(s):
    return set(s.split())


R_NOME = conj('nome nomecompleto seunome name yourname fullname nombre nombrecompleto sunombre nomeesobrenome nomdusage votrenom nomcomplet inputname')
R_PRIMEIRO = conj('primeironome firstname prenom votreprenom fname')
R_SOBRENOME = conj('sobrenome lastname surname apellido apellidos familyname ultimonome lname')
R_NOM = conj('nom')
R_MSG = conj('mensagem suamensagem message yourmessage mensaje messagebody corpodamensagem comentario comentarios comments comment observacao observacoes votremessage')
R_ASSUNTO = conj('assunto subject asunto objet sujet')
R_LINGUA = conj('lingua idioma language langue idiomapreferido')
R_ACEITE = conj('autorizacao aceite aceito consent consentimento acceptance optin gdpr lgpd')
R_DE = conj('de from remetente expediteur')
R_OUTROS = conj('telefone phone celular whatsapp fone tel telephone telefono mobile cidade city ville ciudad estado state pais country pays endereco address cpf rg cep zip empresa company profissao data date enviadoem enviado sent para to cc origem source formulario form formname site page pagina url ip nascimento datadenascimento idade age sexo gender interesse interesses submittedat')
R_TODOS = R_NOME | R_PRIMEIRO | R_SOBRENOME | R_NOM | R_MSG | R_ASSUNTO | R_LINGUA | R_ACEITE | R_DE | R_OUTROS
SINAL = re.compile(r'message body:|corpo da mensagem:|enviad[oa] (de|por|pelo|atraves de) (um |o )?formulario|sent from a contact form|form submission|novo envio de formulario|nova inscricao|new subscri')
ROTULO = re.compile(r'^([^:\t=]{1,40}?)\s*(?:[:\t=]|\s[-\u2013]\s)[\s:]*(.*)$')
EM_LINHA = re.compile(r'(?:e-?mail|correo(?: electr[o\u00f3]nico)?|courriel)\s*[:=]\s*(\S+)', re.I)
NOME_EM_LINHA = re.compile(r'(?:^|\s)(?:nome|name|nombre)(?: completo)?\s*[:=]\s*([^:=]{2,80}?)\s+(?:e-?mail|correo|telefone|phone|celular|mensagem|message|cidade)\s*[:=]', re.I)


def rotulo_email(k):
    return len(k) <= 30 and ('email' in k or k.startswith('correo') or k == 'courriel')


def conhecido(k):
    return k in R_TODOS or rotulo_email(k)


def limpa_nome(n):
    n = re.sub(r'\s+', ' ', n).strip(' "\'.,;<>()-_=+@')
    if len(n) < 2 or len(n) > 80 or re.search(r'[0-9@<>/\\{}\[\]|]|www\.', n) or conhecido(chave(n)):
        return ''
    return n


def le_linha(l):
    """(chave, valor) se a linha é um rótulo conhecido; senão None."""
    m = ROTULO.match(l)
    if m and conhecido(chave(m.group(1))):
        return chave(m.group(1)), m.group(2).replace('\t', ' ').strip()
    k = chave(l)
    if len(l) <= 40 and k != 'de' and k != 'para' and k != 'to' and conhecido(k) and '@' not in l:
        return k, ''
    return None


def campos(texto, filtro, destinos):
    r = {'email': '', 'nome': '', 'primeiro': '', 'sobrenome': '', 'nom': '', 'lingua': '', 'msg': '',
         'assunto': '', 'de': '', 'de_nome': '', 'forma': False, 'rotulos': False, 'invalido': False}
    linhas = [l.strip() for l in texto.split('\n')]
    linhas = [l for l in linhas if l]
    na_msg, msg = False, []
    for i, l in enumerate(linhas):
        par = le_linha(l)
        if not par:
            if na_msg:
                msg.append(l)
            continue
        k, v = par
        na_msg = False
        prox = ''
        if not v and i + 1 < len(linhas) and not le_linha(linhas[i + 1]):
            prox = linhas[i + 1]
        val = v or prox
        if rotulo_email(k):
            achou = enderecos(val)
            bons = [e for e in achou if filtro.serve(e, destinos)]
            if bons and not r['email']:
                r['email'] = bons[0]
            elif not achou and '@' in val:
                r['invalido'] = True
            r['rotulos'] = True
        elif k in R_NOME:
            r['nome'] = r['nome'] or limpa_nome(val)
            r['forma'] = r['rotulos'] = True
        elif k in R_PRIMEIRO:
            r['primeiro'] = r['primeiro'] or limpa_nome(val)
            r['forma'] = r['rotulos'] = True
        elif k in R_SOBRENOME:
            r['sobrenome'] = r['sobrenome'] or limpa_nome(val)
        elif k in R_NOM:
            r['nom'] = r['nom'] or limpa_nome(val)
            r['forma'] = r['rotulos'] = True
        elif k in R_MSG:
            r['forma'] = r['rotulos'] = True
            na_msg = True
            if v:
                msg.append(v)
        elif k in R_ACEITE:
            r['forma'] = r['rotulos'] = True
        elif k in R_ASSUNTO:
            r['assunto'] = r['assunto'] or v
        elif k in R_LINGUA:
            c = chave(val)
            for ini, sigla in (('pt', 'PT'), ('port', 'PT'), ('en', 'EN'), ('ing', 'EN'), ('es', 'ES'), ('fr', 'FR')):
                if c.startswith(ini) and not r['lingua']:
                    r['lingua'] = sigla
        elif k in R_DE and not r['de']:
            bons = [e for e in enderecos(val) if filtro.serve(e, destinos)]
            if bons:
                r['de'] = bons[0]
                r['de_nome'] = limpa_nome(re.split(r'[<\[]', val)[0])
    r['msg'] = ' '.join(msg)
    if not r['email']:
        plano = re.sub(r'\s+', ' ', texto)
        for m in EM_LINHA.finditer(plano):
            bons = [e for e in enderecos(m.group(1)) if filtro.serve(e, destinos)]
            if bons:
                r['email'] = bons[0]
                break
    if r['email'] and (not r['nome'] or not r['forma']):
        m = NOME_EM_LINHA.search(re.sub(r'\s+', ' ', texto))
        if m:
            r['nome'] = limpa_nome(m.group(1)) or r['nome']
            r['forma'] = True
    if r['nom']:
        if r['primeiro']:
            r['sobrenome'] = r['sobrenome'] or r['nom']
        else:
            r['nome'] = r['nome'] or r['nom']
    return r


def separa_nome(c, reserva):
    if c['primeiro']:
        return c['primeiro'], c['sobrenome']
    n = c['nome'] or reserva
    if c['sobrenome'] and c['nome']:
        fim = ' ' + c['sobrenome']
        return (n[:-len(fim)] if n.endswith(fim) else n), c['sobrenome']
    p = n.split(' ', 1)
    return p[0], (p[1] if len(p) > 1 else '')


# ---------------------------------------------------------------- saídas

OBJ = r'(?:listas?|list|inscric(?:ao|oes)|cadastros?|newsletters?|mailing|e-?mails?|assinatura|subscription|receber|receiving|sending|recibir|recevoir|boletim|dados)'
VERBO = r'(?:cancel\w*|remov\w*|retir(?:ar|em|e|ada)|exclu(?:ir|am|a|sao|indo)|delet\w*|sair|apag(?:ar|uem|ue)|stop|par(?:ar|em|e)|leave|dejar|darme de baja|baja)'
TERMO = r'(?:descadastr\w*|unsubscrib\w*|opt[ -]?out|desinscr\w*|desuscri\w*|desabonn\w*)'
S_TERMO = re.compile(r'\b' + TERMO + r'\b')
S_PEDIDO = re.compile(r'\b' + VERBO + r'\b[^.,;!?]{0,50}\b' + OBJ + r'\b')
S_NAO = re.compile(r'\bnao (?:quero|desejo|gostaria de|queremos)(?: mais)? (?:mais )?receber\b|\bnao me (?:mande|envie)m?\b|\b(?:no longer|do not|don.?t) (?:wish|want) to receive\b|\bno (?:quiero|deseo) (?:mas )?recibir\b|\bne (?:veux|souhaite) plus recevoir\b|\bremove me\b|\btake me off\b|\bme (?:remov|retir|descadastr|tir)(?:a|am|e|em)\b')
S_CURTO = re.compile(r'^(?:por favor,? |favor |please,? )?(?:cancelar?|cancelamento|cancel|remover?|remova|sair|stop|remove|baja)(?: me)?(?:,? (?:por favor|please|obrigad[oa]))?[.!]*$')
S_TALVEZ = re.compile(r'\b(?:cancel\w*|remov\w*|' + TERMO[3:-1] + r'|nao quero|sair d[ao] (?:lista|grupo))\b')
CORTE = re.compile(r'\n[^\n]{0,200}(?:escreveu|wrote|escribio|a ecrit)\s*:|\n-{2,} ?(?:mensagem original|original message|mensaje original)|\n_{10,}')
ENCAMINHADA = re.compile(r'forwarded message|mensagem encaminhada|mensagem reencaminhada|mensaje reenviado|message transfere')
PREFIXO = re.compile(r'^\s*(?:(?:re|res|fwd?|enc|tr|rv)\s*:\s*)+', re.I)


def pede_saida(assunto, corpo):
    """2 = pede para sair; 1 = talvez; 0 = não."""
    a = re.sub(r'\s+', ' ', fold(PREFIXO.sub('', assunto))).strip()
    c = re.sub(r'\s+', ' ', fold(corpo)).strip()[:1000]
    if S_TERMO.search(a) or S_PEDIDO.search(a) or S_NAO.search(a) or S_CURTO.search(a):
        return 2
    if S_PEDIDO.search(c) or S_NAO.search(c) or S_CURTO.search(c) or (S_TERMO.search(c) and len(c) < 400):
        return 2
    return 1 if S_TALVEZ.search(a) or S_TALVEZ.search(c) else 0


# ---------------------------------------------------------------- datas

MESES = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}


def valida(a, m, d, hoje):
    if a < 100:
        a += 2000 if a < 70 else 1900
    n = a * 10000 + m * 100 + d
    return n if 1990 <= a and 1 <= m <= 12 and 1 <= d <= 31 and n <= hoje else 0


def data_da(msg, linha_from, hoje):
    m = re.search(r'(\d{1,2})[ -]+([A-Za-z]{3})[a-z]*[ -]+(\d{4}|\d{2})\b', cabecalho(msg, 'date'))
    if m and m.group(2).lower() in MESES:
        n = valida(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1)), hoje)
        if n:
            return n
    m = re.search(r'([A-Z][a-z]{2}) +(\d{1,2}) +\d{1,2}:\d{2}.*?\b((?:19|20)\d{2})\b', linha_from)
    if m and m.group(1).lower() in MESES:
        return valida(int(m.group(3)), MESES[m.group(1).lower()], int(m.group(2)), hoje)
    return 0


def br(n):
    return '%02d-%02d-%04d' % (n % 100, n // 100 % 100, n // 10000) if n else 'sem data'


# ---------------------------------------------------------------- mensagem

def textos(msg):
    """Junta as partes de texto e as de HTML, inclusive de mensagens anexadas."""
    puro, rico, anexada = [], [], False
    for i, parte in enumerate(msg.walk()):
        if i > 200:
            break
        tipo = parte.get_content_type()
        if tipo == 'message/rfc822':
            anexada = True
        if parte.is_multipart() or tipo not in ('text/plain', 'text/html'):
            continue
        if re.match(r'\s*attachment', str(parte.get('content-disposition', '')), re.I):
            continue
        b = parte.get_payload(decode=True) or b''
        t = decodifica(b[:LIMITE_TEXTO * 6], parte.get_param('charset') if isinstance(parte.get_param('charset'), str) else '')
        (puro if tipo == 'text/plain' else rico).append(t if tipo == 'text/plain' else de_html(t))
    return limpa('\n'.join(puro)), limpa('\n'.join(rico)), anexada


def nome_do_cabecalho(v):
    return limpa_nome(v.split('<')[0]) if '<' in v else ''


DICA = re.compile(r'inscri|newsletter|cadastr|contato|contact|formul|\bform\b|subscri|sign.?up|mailing')


def analisa(bruto, linha_from, filtro, hoje):
    msg = BytesParser().parsebytes(bruto)
    assunto = cabecalho(msg, 'subject')
    data = data_da(msg, linha_from, hoje)
    r = {'data': data, 'assunto': assunto, 'id': cabecalho(msg, 'message-id'), 'email': '', 'primeiro': '', 'ultimo': '',
         'lingua': '', 'form': False, 'saida': 0, 'motivo': '', 'notas': []}
    remet = cabecalho(msg, 'from')
    responder = cabecalho(msg, 'reply-to')
    de = enderecos(remet)[:1]
    destinos = set()
    for h in ('to', 'delivered-to', 'x-original-to'):
        destinos.update(enderecos(cabecalho(msg, h)))
    da_casa = bool(de) and not filtro.serve(de[0])
    lista = bool(cabecalho(msg, 'list-unsubscribe') or cabecalho(msg, 'list-id'))
    resposta = bool(re.match(r'\s*(re|res)\s*:', assunto, re.I))

    puro, rico, anexada = textos(msg)
    encaminhada = anexada or bool(re.match(r'\s*(fwd?|enc|tr|rv)\s*:', assunto, re.I)) \
        or bool(ENCAMINHADA.search(fold(puro))) or bool(ENCAMINHADA.search(fold(rico)))
    c = None
    usado = ''
    for t in (puro, rico):
        if encaminhada:
            t = re.sub(r'(?m)^[ \t]*(?:>[ \t]*)+', '', t)
        else:
            t = re.sub(r'(?m)^[ \t]*>.*$', '', t)
        if not t.strip():
            continue
        novo = campos(t, filtro, destinos)
        if c is None or (novo['email'] and not c['email']) or (novo['de'] and not c['de'] and not c['email']):
            c, usado = novo, t
        if c['email']:
            break
    if c is None:
        c = campos('', filtro, destinos)
    sinal = bool(SINAL.search(fold(usado[:20000])))

    # pedido de saída: no formulário só vale a mensagem da pessoa
    if c['forma'] and (c['email'] or c['de'] or da_casa):
        saida = pede_saida(assunto, c['msg'])
        if c['assunto'] and saida < 2:
            saida = max(saida, pede_saida(c['assunto'], ''))
    else:
        corpo = unicodedata.normalize('NFC', '\n' + usado)
        if not encaminhada:
            corte = CORTE.search(fold(corpo))
            if corte:
                corpo = corpo[:corte.start()]
        saida = pede_saida(assunto, corpo)
        if lista and saida and not c['email']:
            saida = 0

    resp = [e for e in enderecos(responder) if filtro.serve(e, destinos)]
    nome = ''
    if c['email']:
        r['email'] = c['email']
        r['form'] = (c['forma'] or sinal) and not resposta
        if resp and resp[0] == r['email']:
            nome = nome_do_cabecalho(responder)
        elif de and de[0] == r['email']:
            nome = nome_do_cabecalho(remet)
    elif resp and not lista and (da_casa or c['forma'] or saida == 2 or DICA.search(fold(assunto))):
        r['email'] = resp[0]
        nome = nome_do_cabecalho(responder)
        r['form'] = c['forma'] and da_casa and not resposta
        r['notas'].append('e-mail veio do campo Responder para')
    elif c['de'] and (sinal or encaminhada):
        r['email'] = c['de']
        nome = c['de_nome']
        r['form'] = sinal and c['forma'] and not resposta
        r['notas'].append('e-mail veio da linha De')
    elif saida == 2 and de and filtro.serve(de[0], destinos):
        r['email'] = de[0]
        nome = nome_do_cabecalho(remet)
    r['saida'] = saida if r['email'] or saida == 2 else 0
    if r['email']:
        r['primeiro'], r['ultimo'] = separa_nome(c, nome)
        r['lingua'] = c['lingua']
        if encaminhada:
            r['form'] = False
            r['notas'].append('encaminhada: a data é a do encaminhamento')
        if saida == 1:
            r['notas'].append('talvez peça para sair: leia a mensagem')
        if GERAL.search(r['email']):
            r['notas'].append('endereço geral, não de uma pessoa')
        if not data:
            r['notas'].append('mensagem sem data')
    elif saida == 2:
        r['motivo'] = 'pede para sair, mas sem e-mail legível'
    elif c['invalido']:
        r['motivo'] = 'e-mail escrito com erro'
    elif c['rotulos']:
        r['motivo'] = 'formulário sem e-mail legível'
    elif not usado.strip():
        r['motivo'] = 'mensagem sem texto'
    elif lista:
        r['motivo'] = 'boletim ou lista de terceiros'
    elif da_casa:
        r['motivo'] = 'mensagem da WAS ou aviso automático'
    else:
        r['motivo'] = 'mensagem comum, não é formulário'
    return r


# ---------------------------------------------------------------- arquivos

SEPARADOR = re.compile(rb'^From .*\b[A-Z][a-z]{2} +\d{1,2} +\d{1,2}:\d{2}.*\b(?:19|20)\d{2}\b')
CABECALHO = re.compile(rb'^>?[A-Za-z][A-Za-z0-9-]*:|^>From ')


def mensagens(caminho):
    """Lê o arquivo aos poucos; devolve (linha From, bytes da mensagem)."""
    with open(caminho, 'rb') as f:
        atual, tam, linha_from, primeira = [], 0, '', True
        linha = f.readline()
        while linha:
            prox = f.readline()
            if linha.startswith(b'From ') and CABECALHO.match(prox) and (primeira or SEPARADOR.match(linha[:1000])):
                if any(x.strip() for x in atual):
                    yield linha_from, b''.join(atual)
                atual, tam = [], 0
                linha_from = linha.decode('latin-1').strip()
            elif tam < LIMITE_MENSAGEM:
                atual.append(linha[:LIMITE_MENSAGEM])
                tam += len(linha)
            primeira = False
            linha = prox
        if any(x.strip() for x in atual):
            yield linha_from, b''.join(atual)


def expande(caminho):
    """Devolve [(rótulo, arquivo)] de um arquivo ou pasta."""
    caminho = os.path.abspath(os.path.expanduser(caminho))
    base = os.path.basename(caminho)
    if os.path.isfile(caminho):
        if base == 'mbox':
            base = os.path.basename(os.path.dirname(caminho))
        return [] if base == 'table_of_contents' else [(base, caminho)]
    saida = []
    for raiz, pastas, nomes in os.walk(caminho):
        pastas.sort()
        for n in sorted(nomes):
            if n == 'mbox' or n.lower().endswith(('.mbox', '.mbx', '.eml')):
                saida.append((os.path.basename(raiz) if n == 'mbox' else n, os.path.join(raiz, n)))
    return saida


# ---------------------------------------------------------------- resultado

def mascara(s):
    """Tira e-mails, telefones e CPF de um assunto."""
    s = EMAIL.sub(' [e-mail]', s)
    s = re.sub(r'\+?\(?\d[\d .()/-]{6,}\d', '[número]', s)
    return re.sub(r'\s+', ' ', s).strip()[:120]


def junta(registros, hoje):
    pessoas = {}
    vistos, copias = set(), 0
    for n, r in enumerate(registros):
        if not r['email']:
            continue
        if r['id']:
            k = (r['id'], r['data'], r['email'])
            if k in vistos:
                copias += 1
                continue
            vistos.add(k)
        r['ordem'] = n
        pessoas.setdefault(r['email'], []).append(r)
    limite = hoje - 20000
    contatos, sairam = [], []
    for e in sorted(pessoas):
        rs = sorted(pessoas[e], key=lambda r: (r['data'], r['ordem']))
        inverso = rs[::-1]
        nome = next((r for r in inverso if r['primeiro']), None)
        primeiro, ultimo = (nome['primeiro'], nome['ultimo']) if nome else ('', '')
        saidas = [r for r in rs if r['saida'] == 2]
        if saidas:
            s = saidas[-1]
            depois = any(r['form'] and r['saida'] < 2 and r['data'] > s['data'] for r in rs)
            sairam.append([e, primeiro, ultimo, br(s['data']) if s['data'] else '',
                           '%s | %s' % (mascara(s['assunto']), br(s['data'])), 'SIM' if depois else 'NAO'])
            continue
        # a data que vale é a do pedido mais recente feito em formulário
        base = next((r for r in inverso if r['form']), inverso[0])
        datas = [r['data'] for r in rs if r['data']]
        origens, notas = [], []
        for r in rs:
            if r['origem'] and r['origem'] not in origens:
                origens.append(r['origem'])
            for x in r['notas']:
                if x not in notas:
                    notas.append(x)
        talvez = any(r['saida'] == 1 for r in rs)
        verde = base['form'] and base['newsletter'] and base['data'] > limite and not talvez and not GERAL.search(e)
        contatos.append({
            'EMAIL': e, 'FIRSTNAME': primeiro, 'LASTNAME': ultimo,
            'LINGUA': next((r['lingua'] for r in inverso if r['lingua']), ''), 'PAIS': '',
            'ORIGEM': ' + '.join(origens), 'DATA_AUTORIZACAO': br(base['data']) if base['data'] else '',
            'TEXTO_AUTORIZACAO': '', 'PROVA': '%s | %s' % (mascara(base['assunto']) or '(sem assunto)', br(base['data'])),
            'GRUPO': 'VERDE' if verde else 'AMARELO', 'REPETIDO': 'SIM (%d vezes)' % len(rs) if len(rs) > 1 else 'NAO',
            'DATA_MAIS_ANTIGA': br(datas[0]) if datas else '', 'DATA_MAIS_RECENTE': br(datas[-1]) if datas else '',
            'CONFERIR': '; '.join(notas), '_ano': base['data'] // 10000, '_assunto': base['assunto'], '_origens': origens})
    return contatos, sairam, copias


COLUNAS = ['EMAIL', 'FIRSTNAME', 'LASTNAME', 'LINGUA', 'PAIS', 'ORIGEM', 'DATA_AUTORIZACAO', 'TEXTO_AUTORIZACAO',
           'PROVA', 'GRUPO', 'REPETIDO', 'DATA_MAIS_ANTIGA', 'DATA_MAIS_RECENTE', 'CONFERIR']
COL_SAIRAM = ['EMAIL', 'FIRSTNAME', 'LASTNAME', 'DATA_SAIDA', 'PROVA', 'REINSCRITO_DEPOIS']
COL_NAO = ['ARQUIVO', 'NUMERO_DA_MENSAGEM', 'DATA', 'ASSUNTO', 'MOTIVO']


def celula(v):
    v = str(v)
    return "'" + v if v[:1] in ('=', '+', '-', '@', '\t') else v     # não vira fórmula na planilha


def texto_csv(colunas, linhas):
    f = io.StringIO()
    w = csv.writer(f, lineterminator='\r\n')
    w.writerow(colunas)
    for l in linhas:
        w.writerow([celula(x) for x in l])
    return '\ufeff' + f.getvalue()


def relatorio(registros, contatos, sairam, copias, arquivos):
    nomes = set()
    for r in registros:
        for p in (r['primeiro'] + ' ' + r['ultimo']).split():
            if len(chave(p)) >= 3:
                nomes.add(chave(p))

    def sem_nome(s):
        s = mascara(PREFIXO.sub('', s))
        s = re.sub(r'\d+', '#', s)
        s = ' '.join('[nome]' if chave(p) in nomes else p for p in s.split(' '))
        s = re.sub(r'\[nome\](?: (?:d[aeo]s? )?\[nome\])+', '[nome]', s)
        return s[:80] or '(sem assunto)'

    def bloco(titulo, conta, chave_ordem):
        L.append('')
        L.append(titulo)
        for k in sorted(conta, key=chave_ordem):
            L.append('  %s: %d' % (k, conta[k]))
        if not conta:
            L.append('  (nada)')

    def soma(itens):
        d = {}
        for i in itens:
            d[i] = d.get(i, 0) + 1
        return d

    L = ['RELATORIO DOS CONTATOS (só contagens, sem nomes nem e-mails)', '',
         'Arquivos lidos: %d' % arquivos,
         'Mensagens lidas: %d' % len(registros),
         'Mensagens com contato: %d' % sum(1 for r in registros if r['email']),
         'Cópias da mesma mensagem, ignoradas: %d' % copias,
         'Pessoas diferentes em TRABALHO: %d' % len(contatos),
         '  VERDE: %d' % sum(1 for c in contatos if c['GRUPO'] == 'VERDE'),
         '  AMARELO: %d' % sum(1 for c in contatos if c['GRUPO'] == 'AMARELO'),
         '  apareceram mais de uma vez: %d' % sum(1 for c in contatos if c['REPETIDO'] != 'NAO'),
         '  sem nome: %d' % sum(1 for c in contatos if not c['FIRSTNAME']),
         '  com algo a conferir: %d' % sum(1 for c in contatos if c['CONFERIR']),
         'Pediram para sair (SAIRAM): %d' % len(sairam),
         'Mensagens sem contato (NAO-LIDOS): %d' % sum(1 for r in registros if not r['email'])]
    bloco('Pessoas por ano da autorização', soma(c['_ano'] or 'sem data' for c in contatos), str)
    bloco('Mensagens com contato, por ano', soma(r['data'] // 10000 or 'sem data' for r in registros if r['email']), str)
    bloco('Pessoas por origem (quem tem duas conta nas duas)',
          soma(sem_nome(o) for c in contatos for o in (c['_origens'] or ['(sem origem)'])), str)
    por = soma(sem_nome(c['_assunto']) for c in contatos)
    grandes = {k: v for k, v in por.items() if v >= 3}
    resto = sum(v for v in por.values() if v < 3)
    bloco('Pessoas por assunto (só os que se repetem em 3 ou mais pessoas)', grandes, lambda k: (-grandes[k], k))
    L.append('  outros assuntos: %d' % resto)
    bloco('Mensagens sem contato, por motivo', soma(r['motivo'] for r in registros if not r['email']), str)
    return '\n'.join(L) + '\n'


# ---------------------------------------------------------------- comando

def dentro_de_repo(p):
    while True:
        if os.path.exists(os.path.join(p, '.git')):
            return True
        pai = os.path.dirname(p)
        if pai == p:
            return False
        p = pai


def pergunta(t):
    try:
        return input(t).strip()
    except EOFError:
        return ''


def main():
    ap = argparse.ArgumentParser(description='Tira contatos de .mbox e .eml, sem usar a rede.')
    ap.add_argument('arquivos', nargs='*')
    ap.add_argument('--origem')
    ap.add_argument('--newsletter', action='store_true')
    ap.add_argument('--meus')
    ap.add_argument('--hoje', help=argparse.SUPPRESS)       # AAAAMMDD, só para os testes
    a = ap.parse_args()
    print('Este programa não usa a rede. Nada sai deste computador.\n')
    entradas = a.arquivos or shlex.split(pergunta('Arraste aqui os arquivos .mbox e aperte Enter: '))
    alvos, vistos = [], set()
    for e in entradas:
        if not os.path.exists(os.path.expanduser(e)):
            print('Não achei: %s' % e)
            continue
        for rot, cam in expande(e):
            if cam not in vistos:
                vistos.add(cam)
                alvos.append((rot, cam))
    if not alvos:
        sys.exit('Nenhum arquivo .mbox ou .eml para ler.')
    lado = os.path.dirname(os.path.abspath(os.path.expanduser(entradas[0])))
    if lado.endswith('.mbox'):
        lado = os.path.dirname(lado)
    if dentro_de_repo(lado):
        sys.exit('Parei: esta pasta faz parte de um repositório. Leve os arquivos para outra pasta; contatos nunca entram lá.')
    meus = a.meus if a.meus is not None else ('' if a.origem else pergunta(
        'Outros e-mails seus, separados por vírgula (os da WAS já ficam de fora): '))
    filtro = Filtro(enderecos(meus))
    hoje = int(a.hoje) if a.hoje else int(datetime.date.today().strftime('%Y%m%d'))

    registros, nao_lidos = [], []
    for rot, cam in alvos:
        origem, news = a.origem, a.newsletter
        if origem is None:
            print('\nArquivo: %s' % rot)
            origem = pergunta('  De onde vêm estas pessoas? (ex.: Newsletter antiga, Associados, Avise-me): ')
            news = news or pergunta('  São só inscrições para receber notícias? (s/n): ').lower().startswith('s')
        n = 0
        for linha_from, bruto in mensagens(cam):
            n += 1
            try:
                r = analisa(bruto, linha_from, filtro, hoje)
            except Exception:       # uma mensagem estragada não para o trabalho
                r = {'data': 0, 'assunto': '', 'id': '', 'email': '', 'primeiro': '', 'ultimo': '', 'lingua': '',
                     'form': False, 'saida': 0, 'motivo': 'mensagem estragada', 'notas': []}
            r['origem'], r['newsletter'] = mascara(origem or ''), news
            registros.append(r)
            if not r['email']:
                nao_lidos.append([rot, n, br(r['data']), mascara(r['assunto']), r['motivo']])
            if n % 1000 == 0:
                print('  %d mensagens...' % n)
        print('  %s: %d mensagens' % (rot, n))

    contatos, sairam, copias = junta(registros, hoje)
    rel = relatorio(registros, contatos, sairam, copias, len(alvos))
    pasta = os.path.join(lado, 'CONTATOS-WAS-' + datetime.datetime.now().strftime('%Y-%m-%d-%Hh%M-%S'))
    os.mkdir(pasta, 0o700)
    for nome, t in (('TRABALHO.csv', texto_csv(COLUNAS, [[c[k] for k in COLUNAS] for c in contatos])),
                    ('SAIRAM.csv', texto_csv(COL_SAIRAM, sairam)),
                    ('NAO-LIDOS.csv', texto_csv(COL_NAO, nao_lidos)),
                    ('RELATORIO.txt', rel)):
        with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
            f.write(t)
    print('\n' + rel + '\nPronto. Resultado na pasta:\n' + pasta)


if __name__ == '__main__':
    main()
