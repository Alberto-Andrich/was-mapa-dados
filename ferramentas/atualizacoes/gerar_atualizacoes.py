#!/usr/bin/env python3
"""Gera atualizacoes/atualizacoes.json a partir de ENTRADAS-NO-SITE.md.

Lido pelo widget "Atualizações WAS" da Tela de Início do iPhone do Alberto (19/12/2026).
Roda sozinho pelo workflow .github/workflows/atualizacoes.yml sempre que ENTRADAS-NO-SITE.md muda,
então basta continuar registrando cada entrada lá (regra que já vale para todo assistente).

Uso: python3 ferramentas/atualizacoes/gerar_atualizacoes.py [ENTRADAS] [SAIDA]
"""
import json, re, sys
from datetime import datetime, timezone, timedelta

ENTRADAS = sys.argv[1] if len(sys.argv) > 1 else "ENTRADAS-NO-SITE.md"
SAIDA = sys.argv[2] if len(sys.argv) > 2 else "atualizacoes/atualizacoes.json"
BASE = "https://was-mirror.webflow.io"
MAX_ITENS = 40
BRT = timezone(timedelta(hours=-3))

# "- 18/12 23h36 · ..." | "- 13/12/2026 · ..." | "- 2026-12-13 · ..."
LINHA = re.compile(
    r"^- (?:(?P<d>\d{1,2})/(?P<m>\d{1,2})(?:/(?P<a>\d{4}))?|(?P<iso>\d{4}-\d{2}-\d{2}))"
    r"(?:\s+(?P<h>\d{1,2})h(?P<min>\d{2}))?\s*(?:·|:|-)\s*(?P<resto>.+)$"
)
CAMINHO = re.compile(r"(?<![\w./-])(/[a-z][a-z0-9-]*(?:/[a-z0-9][a-z0-9-]*)?)(?![\w.]*\.(?:js|json|html|md|svg))")
NAO_PAGINA = ("/v1", "/tmp", "/home")
SECAO_LINK = {
    "grandes exploradores": "/explorers", "heróis invisíveis": "/explorers",
    "destinos": "/destinations", "expedições históricas": "/historic-expeditions",
    "descobertas por acaso": "/accidental-discoveries", "alerta was": "/alerta-was",
    "radar was": "/radar", "recordes": "/records", "jornais e revistas": "/conteudo/jornais-e-revistas",
    "acervo": "/conteudo/jornais-e-revistas",
}


def limpa(t):
    t = re.sub(r"\*\*|`", "", t).strip(" .;·")
    return re.sub(r"\s+", " ", t)


def titulo(desc):
    # primeira oração da descrição: corta em ":", " (", ";", " · ", ". "
    t = re.split(r":\s| \(|;\s| · |\.\s", desc, maxsplit=1)[0]
    t = limpa(t)
    # o widget mostra até 56 caracteres inteiros: corta numa palavra, sem reticências, e tira a palavra solta do fim
    if len(t) > 56:
        t = t[:57].rsplit(" ", 1)[0]
        while True:
            fim = t.rsplit(" ", 1)
            if len(fim) == 2 and fim[1].lower() in {"de", "do", "da", "dos", "das", "e", "com", "no", "na", "nos", "nas", "para", "a", "o", "os", "as", "em", "ao", "à", "por", "sem", "que"}:
                t = fim[0]
            else:
                break
        t = t.rstrip(",;:·-– ")
    return t[:1].upper() + t[1:]


def main():
    agora = datetime.now(BRT)
    itens, vistos = [], set()
    for bruta in open(ENTRADAS, encoding="utf-8"):
        m = LINHA.match(bruta.strip())
        if not m:
            continue
        if m["iso"]:
            a, mes, d = map(int, m["iso"].split("-"))
        else:
            d, mes = int(m["d"]), int(m["m"])
            a = int(m["a"]) if m["a"] else agora.year
        try:
            quando = datetime(a, mes, d, int(m["h"] or 12), int(m["min"] or 0), tzinfo=BRT)
        except ValueError:
            continue
        if quando > agora + timedelta(days=1):  # "18/12" lido em janeiro é do ano anterior
            quando = quando.replace(year=quando.year - 1)
        partes = [p.strip() for p in m["resto"].split(" · ")]
        if len(partes) >= 2:
            secao, desc = limpa(partes[0]), partes[1]
        else:
            sec, _, desc = m["resto"].partition(": ")
            secao, desc = (limpa(sec), desc) if desc else ("Site", sec)
        secao = secao.split(" › ")[-1]
        if len(secao) > 40:
            secao = secao[:38].rsplit(" ", 1)[0] + "…"
        caminho = next((c for c in CAMINHO.findall(m["resto"]) if not c.startswith(NAO_PAGINA)), None)
        if not caminho:
            caminho = next((v for k, v in SECAO_LINK.items() if k in secao.lower()), "/")
        item = {
            "t": quando.isoformat(timespec="minutes"),
            "hora": bool(m["h"]),
            "secao": secao,
            "titulo": (lambda t: f"{secao} {t}" if not t or t[0].isdigit() else t)(titulo(desc)),
            "link": BASE + caminho,
            "publicado": "espelho publicado" in m["resto"].lower() or "espelho." in m["resto"].lower(),
        }
        chave = (item["t"], item["titulo"])
        if chave in vistos:
            continue
        vistos.add(chave)
        itens.append(item)
    itens.sort(key=lambda i: i["t"], reverse=True)
    # entradas por dia nos últimos 14 dias (as barras do widget), contadas em todas as linhas, não só nas 40 do widget
    dias = {}
    for k in range(14):
        d = (agora - timedelta(days=k)).date().isoformat()
        dias[d] = sum(1 for i in itens if i["t"].startswith(d))
    itens = itens[:MAX_ITENS]
    hoje = agora.date().isoformat()
    saida = {
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fonte": "ENTRADAS-NO-SITE.md",
        "site": BASE,
        "hoje": sum(1 for i in itens if i["t"].startswith(hoje)),
        "dias": dias,
        "itens": itens,
    }
    with open(SAIDA, "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)
    print(f"{len(itens)} itens, {saida['hoje']} de hoje -> {SAIDA}")


if __name__ == "__main__":
    main()
