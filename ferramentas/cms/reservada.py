"""Fila reservada do CMS (26/12/2026): tira um trecho pessoal sem mostrar, na fila, na cópia ou no registro, o que saiu.
Regras e formato: RESERVADA.md. Usado por gravar.py; monta() cria a fila a partir de outra que fica FORA do repositório."""
import hashlib, json
MARCA = '[RETIRADO]'
FORA = '(fora da copia: campo reservado que nao bateu)'
CHAVES = {'pos', 'ate', 'depois'}
SO_COPIA = ('name', 'slug')  # dos campos que nao mudam, a copia de um item reservado so leva estes

def soma(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

def confere_formato(itens):
    """Recusa, sem repetir o conteudo no registro, a fila que mostraria o que sai ou que e ambigua."""
    for n, it in enumerate(itens):
        if MARCA in json.dumps([it.get('fieldData'), it.get('trocas')], ensure_ascii=False): raise SystemExit(f'NADA FOI GRAVADO: item {n} traz {MARCA} como texto (copia mascarada nao volta para o CMS)')
        r = it.get('reservadas')
        if not r:
            if it.get('mascarado_sha256'): raise SystemExit(f'NADA FOI GRAVADO: item {n} tem mascarado_sha256 sem reservadas')
            continue
        erro = None
        if it.get('trocas'): erro = 'reservadas e trocas no mesmo item'
        elif set(r) != set(it.get('mascarado_sha256') or {}): erro = 'mascarado_sha256 nao cobre os mesmos campos'
        elif set(r) & (set(it.get('fieldData') or {}) | set(it.get('antes_sha256') or {})): erro = 'campo reservado repetido em fieldData ou antes_sha256'
        elif not all(ts and all(set(t) == CHAVES and type(t['pos']) is int and t['pos'] >= 0 and isinstance(t['ate'], str) and t['ate'] and isinstance(t['depois'], str) for t in ts) for ts in r.values()): erro = 'troca reservada so pode ter pos, ate e depois'
        elif any(MARCA in t['ate'] + t['depois'] for ts in r.values() for t in ts): erro = 'marca dentro de ate ou depois'
        if erro: raise SystemExit(f'NADA FOI GRAVADO: item {n}: {erro}')

def separa(texto, trocas):
    """Devolve (texto novo, texto mascarado), cada um montado direto do texto verdadeiro; None se algum trecho nao for achado."""
    if MARCA in texto: return None
    novo, masc, fim, tam = [], [], 0, 0  # fim: ate onde o texto verdadeiro ja foi lido; tam: tamanho do mascarado ate aqui
    for t in trocas:
        ini = fim + t['pos'] - tam
        if ini < fim or ini >= len(texto): return None
        f = texto.find(t['ate'], ini + 1)
        if f < 0: return None
        novo += [texto[fim:ini], t['depois']]; masc += [texto[fim:ini], MARCA]
        tam += ini - fim + len(MARCA); fim = f
    return ''.join(novo) + texto[fim:], ''.join(masc) + texto[fim:]

def aplica(itens, antes):
    ruins = []
    for it, bk in zip(itens, antes):
        if not it.get('reservadas') or bk.get('novo'): continue
        it['_masc'] = {}
        for campo, trocas in it['reservadas'].items():
            v = (bk.get('fieldData') or {}).get(campo)
            r = separa(v, trocas) if isinstance(v, str) else None
            if r is None or soma(r[1]) != it['mascarado_sha256'][campo]: ruins.append((it.get('slug'), it.get('lingua'), campo, 'reservado: texto atual diferente')); continue
            it['fieldData'][campo], it['_masc'][campo] = r
    return ruins

def para_copia(it, bk):
    """O que vai para o arquivo publico: trecho mascarado; campo que nao bateu fica fora inteiro; os outros campos que nao mudam ficam fora."""
    if not it.get('reservadas') or 'fieldData' not in bk: return bk
    fd = {k: v for k, v in bk['fieldData'].items() if k in SO_COPIA or (k in it['fieldData'] and k not in it['reservadas'])}
    for campo in it['reservadas']: fd[campo] = it['_masc'].get(campo, FORA)
    return dict(bk, fieldData=fd, reservado=True)

def trechos(texto, pares, volta=60):
    """pares [(antes, depois)] do texto verdadeiro -> trocas reservadas + soma do texto mascarado. Confere a si mesma."""
    achados = []
    for a, d in pares:
        assert texto.count(a) == 1
        i = texto.index(a); achados.append((i, i + len(a), d))
    achados.sort(); trocas, fim, tam = [], 0, 0
    for n, (i, f, d) in enumerate(achados):
        assert i >= fim
        limite = achados[n + 1][0] if n + 1 < len(achados) else len(texto)  # 'ate' e texto que continua no site: nunca entra no trecho seguinte
        ate = next(texto[f:f + q] for q in range(1, min(volta, limite - f) + 1) if q >= min(12, limite - f) and texto.find(texto[f:f + q], i + 1) == f)
        trocas.append({'pos': tam + i - fim, 'ate': ate, 'depois': d}); tam += i - fim + len(MARCA); fim = f
    certo = texto
    for a, d in pares: certo = certo.replace(a, d)
    novo, masc = separa(texto, trocas); assert novo == certo
    return trocas, soma(masc)
