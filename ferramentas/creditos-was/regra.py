"""Regra do "/WAS" no crédito das fotos (24/12/2026, WAS Inicial 75). Sem rede. Usada por creditos_was.py, levanta.py e testes.py.
Só mexe quando a frase diz que a pessoa É O AUTOR DA FOTO, com rótulo escrito:
  "Foto: Nome"  |  "Foto de abertura e galeria: Nome"  |  "© Nome"  |  "Fotos: galerias, Nome; ..."  |  campo próprio de crédito.
Tudo o que não se encaixa fica como está e sai no relatório com a classe do motivo (ver CLASSES)."""
import html, re
CLASSES = {
 'somar': 'ganha "/WAS"',
 'ja-tem': 'já traz a WAS com barra ("/WAS", "/ WAS", "/ World Adventure Society"); só muda com PADRONIZAR=sim',
 'ja-tem-outra-forma': 'já traz a WAS de outro jeito ("(acervo WAS)", ", da World Adventure Society"); não muda',
 'outra-entidade': 'traz outra entidade depois da barra (Mundo por Terra, Rota Polar, Green Pixel); só muda com OUTRA=somar',
 'misto': 'crédito dividido com alguém fora da lista; não muda',
 'licenca': 'há licença livre ou acervo de terceiros no mesmo crédito; não muda',
 'arquivo': '"Foto: arquivo de Nome": a pessoa guarda a foto, pode não ser a autora; não muda',
 'imagem': 'rótulo "Imagem:" (quadro de filme ou série); não muda',
 'foto-de': '"Foto de Nome" sem dois-pontos: pode ser foto DA pessoa; não muda',
 'credito-generico': '"Créditos: Nome" sem dizer foto; não muda',
 'depois': 'o que vem depois do nome não foi reconhecido; não muda',
 'lista': 'lista de créditos ambígua; não muda',
 'texto': 'texto corrido, nome, título, link; não é crédito; não muda',
}
E = r'[ \t\r\n\u00a0\u202f]'
PESSOAS = {'Alberto Andrich': rf'Alberto{E}+Andrich', 'Ruver Bandeira': rf'Ruver{E}+Bandeira', 'Alexandre Socci': rf'Alexandre{E}+Socci',
           'Valter Patrial': rf'Valter{E}+Patrial', 'Roy Rudnick': rf'Roy{E}+Rudnick', 'Michelle Weiss': rf'Michelle{E}+(?:(?:Francine|F\.){E}+)?Weiss',
           'Arthur Simões': rf'Arthur{E}+Sim[õo]es', 'Igor Bely': rf'Igor{E}+Bell?y', 'Mike O\'Shea': rf'Mike{E}+O(?:[\'’´]|&#39;|&#x27;|&apos;|&rsquo;){E}?Shea'}  # os dois entraram em 24/12/2026, 19h31 (Alberto); "Belly" é grafia errada que aparece no teaser: acha, não corrige
UM = '(?:' + '|'.join(PESSOAS.values()) + ')'
JUNTA = rf'(?:{E}+(?:e|and|y|et|&){E}+(?:d[’\'])?|{E}*,{E}*)'
GRUPO = re.compile(rf'(?<![\w@/-]){UM}(?:{JUNTA}{UM})*(?![\w-])')
FOTO = r'\b(?:fotos?|photos?|fotografias|fotografías|photographs|photographies)\b'
R_DIRETO = re.compile(rf'(?:{FOTO}[^:.;]{{0,90}}:|📷|©){E}*$', re.I)
R_DE = re.compile(rf'{FOTO}{E}+(?:(?:de|by|por|par|do|da){E}+|d[’\']){E}*$', re.I)
R_ROT = re.compile(rf'{FOTO}[^:.;]{{0,90}}:', re.I)
R_ARQ = re.compile(rf'(?:arquivos?|acervos?|archivos?|archives?|collection|cole[cç][aã]o|colecci[oó]n)(?:{E}+(?:pessoal|personal|personnelles?))?{E}+(?:(?:de|do|da|of){E}+|d[’\']){E}*$', re.I)
R_IMG = re.compile(rf'\b(?:imagem|imagens|imagen|imágenes|images?|still|quadros?|fotogramas?|frames)\b[^:.;]{{0,60}}:[^.;]{{0,60}}$|\((?:imagens|imágenes|images|footage|imagem|imagen|image){E}+(?:de|by|por|par|d[’\'])[^.;]{{0,20}}$', re.I)
R_CRED = re.compile(rf'\b(?:cr[eé]ditos?|credits?|crédits?)\b[^:.;]{{0,40}}:{E}*$', re.I)
R_WAS = re.compile(rf'{E}*/{E}*(?:WAS|World{E}+Adventure{E}+Society)(?![\w])')
R_WAS2 = re.compile(rf'^[^.;/]{{0,30}}?\b(?:WAS|World{E}+Adventure{E}+Society)\b')
R_BARRA = re.compile(rf'^{E}*/{E}*[^\s\u00a0]')
R_LIC = re.compile(r'\bCC[ -]?(?:BY|0)|Creative Commons|Wikimedia|Wikipedia|Flickr|dom[ií]nio p[uú]blico|public domain|domaine public|\bGFDL\b', re.I)
MES = r'(?:January|February|March|April|May|June|July|August|September|October|November|December)'
R_FIM = re.compile(rf'^{E}*(?:$|[.;)\]|·•"”»]|\({E}*[a-zà-ÿ0-9]|,{E}*(?:[a-zà-ÿ0-9]|{MES}\b)|[–—]{E}*[a-zà-ÿ0-9])')
R_ARQ_EN = re.compile(rf'^(?:[’\']s?)?{E}+(?:archives?|collection)\b', re.I)
R_MAIS = re.compile(rf'^(?:{E}+(?:e|and|y|et|&|with|com|con|avec){E}+|{E}*,{E}*)(?!{MES})[A-ZÀ-ÖØ-Þ]')
R_MAIS_ANTES = re.compile(rf'[A-ZÀ-ÖØ-Þ][\w.’\'-]+{E}+(?:e|and|y|et|&){E}+(?:d[’\'])?$')
MINUSC_NEUTRA = {'de', 'da', 'do', 'das', 'dos', 'e', 'y', 'et', 'and', 'of', 'la', 'le', 'van', 'von', 'del', 'di', 'du'}

def classifica(t, ini, fim, cru=False):
    """Classe do nome (ou grupo de nomes) em t[ini:fim]; t é o texto de um bloco (parágrafo, legenda, célula)."""
    a, d = t[:ini], t[fim:]
    seg_d = re.split(r'\.(?:\s|$)|;', d)[0]
    direto = bool(R_DIRETO.search(a)) or (cru and not a.strip())
    lista = None
    if not direto:
        if R_ARQ.search(a) and (R_ROT.search(a) or cru): return 'arquivo'
        if R_IMG.search(a): return 'imagem'
        if R_MAIS_ANTES.search(a) and re.search(rf'(?:{FOTO}[^:.;]{{0,90}}:|©)[^.;]*$', a, re.I): return 'misto'
        if R_DE.search(a): return 'foto-de'
        if R_CRED.search(a): return 'credito-generico'
        # lista "Fotos: retrato, Fulano; galerias, Nome; ..."
        rot = [m.end() for m in R_ROT.finditer(a)]
        if rot and re.search(rf',{E}*$', a):
            meio = a[rot[-1]:]
            if not re.search(r'\.\s', meio): lista = re.split(r';', meio)[-1].rstrip().rstrip(',').strip()
        if lista is None: return 'texto'
    if R_WAS.match(d): return 'ja-tem'
    if R_ARQ_EN.match(d): return 'arquivo'
    if R_LIC.search(seg_d): return 'licenca'
    if R_BARRA.match(d): return 'outra-entidade'
    if R_WAS2.match(d): return 'ja-tem-outra-forma'
    if R_MAIS.match(d): return 'misto'
    if lista is not None:  # "Igor Bely, Nome" é gente; "galerias, Nome" é assunto
        pal = re.findall(r'[^\W\d_]+', lista)
        if not any(p[0].islower() and p not in MINUSC_NEUTRA for p in pal): return 'lista'
    if not R_FIM.match(d): return 'depois'
    return 'somar'

INLINE = {'a', 'em', 'strong', 'b', 'i', 'span', 'u', 'small', 'sup', 'sub', 'font', 'mark'}
TOK = re.compile(r'<!--.*?-->|<(script|style|template|svg|noscript)\b.*?</\1\s*>|</?([A-Za-z][\w-]*)(?:"[^"]*"|\'[^\']*\'|[^>"\'])*>', re.S | re.I)
ENT = re.compile(r'&(?:#\d+|#x[0-9a-f]+|[a-z]\w*);', re.I)

def blocos(h):
    """Blocos de texto visível de um HTML: [(texto, [posição de cada letra no HTML], posição do fim)]. Atributos (alt, data-mm), JSON-LD e scripts ficam de fora."""
    sai, t, p = [], [], []
    def fecha():
        if ''.join(t).strip(): sai.append((''.join(t), p[:]))
        t.clear(); p.clear()
    def texto(i, f):
        while i < f:
            m = ENT.match(h, i, f)
            if m:
                c = html.unescape(m.group(0))
                for x in c: t.append(x); p.append((i, m.end()))
                i = m.end()
            else: t.append(h[i]); p.append((i, i + 1)); i += 1
    o = 0
    for m in TOK.finditer(h):
        texto(o, m.start()); o = m.end()
        if not (m.group(2) and m.group(2).lower() in INLINE): fecha()
    texto(o, len(h)); fecha()
    return sai

SEP = ' / WAS'  # Alberto, 24/12/2026, 20h29: "Nome / WAS", com espaços
def pessoas(s): return [n for n, r in PESSOAS.items() if re.search(r, s)]

def aplica(h, cru=False, padronizar=False, outra=False):
    """Devolve (html novo, achados). achado = {classe, pessoas, antes, depois}; depois só quando mudou."""
    ed, ach = [], []
    for t, p in blocos(h):
        for m in GRUPO.finditer(t):
            c = classifica(t, m.start(), m.end(), cru); r = None
            if c == 'somar' or (c == 'outra-entidade' and outra):
                i = p[m.end() - 1][1]
                f = re.match(r'(?:</a\s*>)+', h[i:], re.I)  # nome com link: o "/WAS" fica fora do link
                if f: i += f.end()
                r = (i, i, SEP)
            elif c == 'ja-tem' and padronizar:
                w = R_WAS.match(t, m.end()); i, f = p[m.end() - 1][1], p[w.end() - 1][1]
                if re.sub(r'&nbsp;|[\u00a0\u202f]', ' ', h[i:f]) != SEP and '<' not in h[i:f]: r = (i, f, SEP)
            a, z = max(0, m.start() - 90), min(len(t), m.end() + 60)
            x = {'classe': c, 'pessoas': pessoas(m.group(0)), 'antes': t[a:z].strip()}
            if r:
                ed.append(r); fw = R_WAS.match(t, m.end()) if c == 'ja-tem' else None
                x['depois'] = (t[a:m.end()] + SEP + t[fw.end() if fw else m.end():z]).strip()
            ach.append(x)
    for i, f, s in sorted(ed, reverse=True): h = h[:i] + s + h[f:]
    return h, ach
